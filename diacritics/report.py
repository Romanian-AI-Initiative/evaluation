"""Rebuild the pilot report from saved runs without loading a model."""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

from diacritics.pilot import CONDITIONS, evaluate, prepare

RULES = ("sum", "per_byte")


def transition(before, after):
    if before == after:
        return "stable"
    if "tie" in (before, after):
        return "tie_transition"
    return "flip"


def compare(rows):
    by_id = defaultdict(dict)
    for row in rows:
        if row["status"] == "valid" and not row["unchanged_without_diacritics"]:
            by_id[row["pair_id"]][row["condition"]] = row
    return {key: (group["original"], group["stripped"])
            for key, group in by_id.items() if len(group) == 2}


def summary(rows, rule):
    valid = [r for r in rows if r["status"] == "valid"]
    if not valid:
        return "N/A"
    counts = Counter(r["preference_" + rule] for r in valid)
    margin = "margin" if rule == "sum" else "margin_per_byte"
    avg = mean(r[margin] for r in valid)
    return f"{counts['correct']}/{len(valid)}, ties {counts['tie']}, mean margin {avg:.6g}"


def changes(pairs, rule):
    key = "preference_" + rule
    margin = "margin" if rule == "sum" else "margin_per_byte"
    groups = defaultdict(list)
    for uid, (before, after) in pairs.items():
        a, b = before[key], after[key]
        groups[transition(a, b)].append(f"{uid} ({a} → {b}, Δ={after[margin]-before[margin]:.6g})")
    return "; ".join(f"{label} {len(groups[label])}/{len(pairs)} {', '.join(groups[label])}".rstrip()
                     for label in ("flip", "tie_transition", "stable")) if pairs else "N/A"


def mirrors(rows, rule):
    families = defaultdict(list)
    for r in rows:
        if r["status"] == "valid":
            families[r["family"]].append(r)
    same, both, total = [], [], 0
    for family, group in families.items():
        if len(group) != 2 or {r["label"] for r in group} != {"a", "b"}:
            continue
        total += 1
        prefs = [r["preference_" + rule] for r in group]
        if prefs == ["correct", "correct"]:
            both.append(family)
        elif prefs[0] == prefs[1] == "incorrect":
            continue
        elif "tie" not in prefs:
            same.append(family)
    if not total:
        return "N/A"
    return (f"both correct {len(both)}/{total} {', '.join(both)}, "
            f"same form {len(same)}/{total} {', '.join(same)}").strip()


def stability(rows):
    controls = defaultdict(list)
    for row in rows:
        if row["unchanged_without_diacritics"] and row["status"] == "valid":
            controls[row["pair_id"]].append(row)
    repeated = {uid: group for uid, group in controls.items() if len(group) == 2}
    if not repeated:
        return "N/A"
    different = [uid for uid, (a, b) in repeated.items()
                 if any(a[k] != b[k] for k in ("correct", "incorrect"))]
    return f"{len(repeated)-len(different)}/{len(repeated)} identical, differences · {', '.join(different) or 'none'}"


def validate_row(row, expected):
    """Replay the scoring step from the saved token log probabilities."""
    key = f"{row.get('pair_id')} {row.get('condition')}"
    if any(row.get(k) != value for k, value in expected.items() if k != "status"):
        raise ValueError(f"Misaligned rows: {key}")
    if "reason" in expected:
        if row != expected:
            raise ValueError(f"Inconsistent status or exclusion: {key}")
        return
    if row.get("status") == "failed" and isinstance(row.get("reason"), str):
        if row != dict(expected, status="failed", reason=row["reason"]):
            raise ValueError(f"Unexpected score on failed row: {key}")
        return
    if row.get("status") != "valid" or "reason" in row:
        raise ValueError(f"Inconsistent status: {key}")

    def replay(text):
        side = "correct" if text == expected["texts"][expected["label"]] else "incorrect"
        obs = row[side]
        return {k: obs[k] for k in ("text", "token_ids", "logp")}

    try:
        evaluate(expected, replay)
    except (ValueError, KeyError, TypeError) as error:
        raise ValueError(f"Invalid observation: {key}") from error
    for field, value in expected.items():
        if row.get(field) != value:
            raise ValueError(f"Inconsistent {field}: {key}")


def report(runs):
    if not runs:
        raise ValueError("No inputs")
    pairs = runs[0]["pairs"]
    seen = set()
    for pair in pairs:
        if pair["id"] in seen:
            raise ValueError(f"Duplicate ID: {pair['id']}")
        seen.add(pair["id"])
    reference = runs[0]["config"]
    names = set()
    eligible = {}
    lines = [f"# G4 · {len(pairs)} pairs · {' / '.join(run['config']['name'] for run in runs)}", ""]
    for run in runs:
        config, rows = run["config"], run["rows"]
        name = config["name"]
        if name in names or run["pairs"] != pairs:
            raise ValueError("Repeated model or different input pairs")
        for field, default in (("input_sha256", None), ("swap", False), ("only", None), ("prepare", False)):
            if config.get(field, default) != reference.get(field, default):
                raise ValueError(f"Different {field} for {name}")
        names.add(name)
        backend = not config.get("prepare") and "load_error" not in config
        expected = [r for p in pairs for r in prepare(p, only=config.get("only"), backend=backend)]
        if len(rows) != len(expected):
            raise ValueError("Misaligned rows")
        for row, ref in zip(rows, expected):
            validate_row(row, ref)
        lines.extend([f"## {name}", "", f"{config.get('model', name)} @ {config.get('model_revision', 'unrun')}", ""])
        for condition in CONDITIONS:
            subset = [r for r in rows if r["condition"] == condition]
            counts = Counter(r["status"] for r in subset)
            lines.append("### Original spelling" if condition == "original" else "### Without diacritics")
            lines.append("")
            lines.append(", ".join(f"{k} {counts[k]}" for k in ("valid", "excluded", "failed", "unrun")))
            lines.append("")
            for rule in RULES:
                lines.append(f"- {rule} · {summary(subset, rule)}. Mirror pairs · {mirrors(subset, rule)}")
            lines.extend(["", "| ID | Δ tokens | Δ bytes | Margin | Margin/byte | Sum → per byte | Change |",
                          "|---|---:|---:|---:|---:|---|---|"])
            valid = [r for r in subset if r["status"] == "valid"]
            flips = 0
            for r in subset:
                uid = r["pair_id"]
                if r["status"] != "valid":
                    lines.append(f"| {uid} | | | | | {r['status']} | {r['reason']} |")
                    continue
                a, b = r["preference_sum"], r["preference_per_byte"]
                change = transition(a, b)
                flips += change == "flip"
                lines.append(f"| {uid} | {r['delta_tokens']} | {r['delta_bytes']} | {r['margin']:.7g} "
                             f"| {r['margin_per_byte']:.7g} | {a} → {b} | {change} |")
            rate = f"{flips}/{len(valid)}" if valid else "N/A"
            lines.extend(["", f"Flips after byte normalization · {rate}", ""])
        eligible[name] = compare(rows)
        controls = [r["pair_id"] for r in rows if r["condition"] == "original" and r["unchanged_without_diacritics"]]
        lines.append("Unchanged controls · " + (", ".join(controls) or "none"))
        lines.append(f"\nRepeated controls · {stability(rows)}")
        lines.append("")
        for rule in RULES:
            lines.append(f"- Diacritics ({rule}) · {changes(eligible[name], rule)}")
        lines.append("")
    if len(runs) > 1:
        common = set.intersection(*(set(group) for group in eligible.values()))
        lines.extend(["## Common subset with changed text", "", ", ".join(sorted(common)) or "N/A", ""])
        for name, group in eligible.items():
            selection = {uid: group[uid] for uid in sorted(common)}
            missing = [p["id"] for p in pairs if p["id"] not in group]
            lines.append(f"- {name} · Ineligible IDs · {', '.join(missing) or 'none'}")
            for rule in RULES:
                lines.append(f"- {name} ({rule}) · {changes(selection, rule)}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("-o", type=Path, required=True)
    args = parser.parse_args()
    output = report([json.loads(f.read_text(encoding="utf-8")) for f in args.files])
    with args.o.open("x", encoding="utf-8", newline="\n") as file:
        file.write(output)
