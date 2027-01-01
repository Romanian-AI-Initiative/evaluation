"""Compare the pilot archive and a fresh run on the identical reviewed input."""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path

from diacritics.pilot import CONDITIONS, measure, prepare, read_pairs
from diacritics.report import validate_row

INPUT = Path("minimal_pairs/pairs.jsonl")
CONFIGS = Path("diacritics/results/pilot10/config.json")
FRESH = "fresh-bf16-qwen-small"
REVISION = "7ae557604adf67be50417f59c2c2f167def9a775"
RULES = ("margin", "margin_per_byte")


def main():
    archive_path, fresh_path = map(Path, sys.argv[1:])
    pairs = read_pairs(INPUT)
    expected = {(row["pair_id"], row["condition"]): row for pair in pairs for row in prepare(pair)}
    configs = json.loads(CONFIGS.read_bytes())
    fresh = json.loads(fresh_path.read_bytes())
    fresh_config = fresh["config"]
    configs[FRESH] = fresh_config
    digest = hashlib.sha256(INPUT.read_bytes()).hexdigest()
    if fresh["pairs"] != pairs or any(c["input_sha256"] != digest for c in configs.values()):
        raise ValueError("Different input")
    if (fresh_config["model"], fresh_config["model_revision"], fresh_config["tokenizer_revision"],
            fresh_config["dtype"], fresh_config["device_map"], fresh_config["attention"]) != (
            "Qwen/Qwen2.5-0.5B-Instruct", REVISION, REVISION,
            "torch.bfloat16", {"": "cpu"}, "eager"):
        raise ValueError("Unexpected fresh inference configuration")

    rows = [json.loads(line) for line in archive_path.read_bytes().splitlines()]
    if any(row["run"] == FRESH for row in rows):
        raise ValueError("Fresh run in archive")
    rows.extend(dict(row, run=FRESH) for row in fresh["rows"])
    results = {run: {} for run in configs}
    for row in rows:
        run = row["run"]
        key = row["pair_id"], row["condition"]
        ref = expected[key]
        if key in results[run] or "reason" in ref or ref["unchanged_without_diacritics"]:
            raise ValueError(f"{run} {key}: duplicate or ineligible")
        if run == FRESH:
            if row["status"] != "valid":
                raise ValueError(f"{run} {key}: {row['status']}")
            validate_row(row, ref.copy())
        values = {"run": run, "pair_id": key[0], "condition": key[1],
                  "family": ref["family"], "label": ref["label"]}
        for side, column in (("correct", ref["label"]), ("incorrect", "b" if ref["label"] == "a" else "a")):
            obs = row[side]
            logp = obs["logp"]
            length = len(ref["texts"][column].encode("utf-8"))
            if (not logp or obs["tokens"] != len(logp) or obs["bytes_utf8"] != length
                    or any(not math.isfinite(x) or x > 0 for x in logp)
                    or obs["logp_sum"] != math.fsum(logp)):
                raise ValueError(f"{run} {key}: invalid {side} token score")
            values.update({f"{side}_tokens": len(logp), f"{side}_bytes": length,
                           f"{side}_sum": obs["logp_sum"], f"{side}_per_byte": obs["logp_sum"] / length})
        margins = measure(row["correct"], row["incorrect"])
        if any(margins[rule] != row[rule] for rule in RULES):
            raise ValueError(f"{run} {key}: incoherent margin")
        results[run][key] = dict(values, **margins)

    for run, scores in results.items():
        config = configs[run]
        scope = {(pair_id, condition) for pair_id, condition in expected
                 if pair_id in config.get("selected_ids", [p["id"] for p in pairs])
                 and condition in config.get("conditions", CONDITIONS)}
        if scores.keys() != scope:
            raise ValueError(f"{run}: missing or extra rows")

    records = [row for scores in results.values() for row in scores.values()]
    with fresh_path.with_suffix(".csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)

    print("| Run | Rule | Original | Stripped | Correct → incorrect | Incorrect → correct | Tie transitions |")
    print("|---|---|---:|---:|---|---|---|")
    for run, scores in results.items():
        if len(scores) != len(expected):
            continue
        for suff, title in (("sum", "Raw"), ("per_byte", "Per byte")):
            field = "preference_" + suff
            changes = {}
            totals = [0, 0]
            ties = [0, 0]
            for pair in pairs:
                uid = pair["id"]
                before, after = (scores[uid, condition][field] for condition in CONDITIONS)
                for index, choice in enumerate((before, after)):
                    totals[index] += choice == "correct"
                    ties[index] += choice == "tie"
                if before != after:
                    changes.setdefault((before, after), []).append(uid)
            losses = ", ".join(changes.get(("correct", "incorrect"), ())) or "—"
            gains = ", ".join(changes.get(("incorrect", "correct"), ())) or "—"
            tie_ids = ", ".join(uid for choices, ids in changes.items() if "tie" in choices for uid in ids) or "—"
            a, b = [f"{total}/{len(pairs)}" + (f" ({tie} tied)" if tie else "")
                    for total, tie in zip(totals, ties)]
            print(f"| {run} | {title} | {a} | {b} | {losses} | {gains} | {tie_ids} |")


if __name__ == "__main__":
    main()
