"""Run one model per process, retaining excluded, failed and unrun rows."""
import argparse
import hashlib
import json
import math
import platform
import sys
import unicodedata
from pathlib import Path

from diacritics.inference import MODELS, load

CEDILLA = str.maketrans("şţŞŢ", "șțȘȚ")
ROMANIAN = str.maketrans("ăâîșțĂÂÎȘȚ", "aaistAAIST")
CONDITIONS = ("original", "stripped")
SIDES = ("a", "b")


def read_pairs(path):
    pairs = []
    seen = set()
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        p = json.loads(line)
        for key in ("id", "family", *SIDES):
            if not isinstance(p[key], str) or not p[key].strip():
                raise ValueError(f"Empty {key}")
        if p["id"] in seen:
            raise ValueError(f"Duplicate ID: {p['id']}")
        seen.add(p["id"])
        for condition in CONDITIONS:
            if not isinstance(p.get("review"), dict) or condition not in p["review"]:
                raise ValueError(f"Missing review.{condition} for {p['id']}")
            review = p["review"][condition]
            if review not in ("valid", "ambiguous", "invalid", "pending"):
                raise ValueError(f"Unknown review for {p['id']}")
            if review == "valid" and p["correct"] not in SIDES:
                raise ValueError(f"Missing label: {p['id']}")
            if review != "valid" and not p.get("reason"):
                raise ValueError(f"Missing review reason: {p['id']}")
        pairs.append(p)
    if not pairs:
        raise ValueError("No pairs")
    return pairs


def swap(pair):
    """Keep the grammatical label attached to its text when exchanging A and B."""
    label = {"a": "b", "b": "a", None: None}[pair["correct"]]
    return dict(pair, a=pair["b"], b=pair["a"], correct=label)


def prepare(p, *, only=None, backend=True):
    original = {k: unicodedata.normalize("NFC", p[k]).translate(CEDILLA) for k in SIDES}
    stripped = {k: value.translate(ROMANIAN) for k, value in original.items()}
    for condition, texts in zip(CONDITIONS, (original, stripped)):
        review = p["review"][condition]
        row = dict(pair_id=p["id"], family=p["family"], condition=condition,
                   unchanged_without_diacritics=original == stripped, texts=texts,
                   label=p["correct"], status="unrun")
        if texts["a"] == texts["b"]:
            row.update(status="excluded", reason="collision")
        elif review != "valid":
            row.update(status="unrun" if review == "pending" else "excluded",
                       reason=review, detail=p["reason"])
        elif only and p["id"] != only:
            row["reason"] = "outside_smoke_test"
        elif not backend:
            row["reason"] = "no_backend"
        yield row


def preference(margin):
    if margin == 0:
        return "tie"
    return "correct" if margin > 0 else "incorrect"


def measure(a, b):
    raw = a["logp_sum"] - b["logp_sum"]
    per_byte = a["logp_sum"] / a["bytes_utf8"] - b["logp_sum"] / b["bytes_utf8"]
    return dict(delta_tokens=a["tokens"] - b["tokens"], delta_bytes=a["bytes_utf8"] - b["bytes_utf8"],
                margin=raw, margin_per_byte=per_byte,
                preference_sum=preference(raw), preference_per_byte=preference(per_byte))


def evaluate(row, observe):
    observations = {}
    for side in SIDES:
        text = row["texts"][side]
        obs = observe(text)
        if obs["text"] != text or not obs["token_ids"] or len(obs["token_ids"]) != len(obs["logp"]):
            raise ValueError("Mismatched observation")
        if any(not math.isfinite(x) or x > 0 for x in obs["logp"]):
            raise ValueError("Invalid log probability")
        observations[side] = dict(**obs, tokens=len(obs["token_ids"]),
                                  bytes_utf8=len(text.encode("utf-8")), logp_sum=math.fsum(obs["logp"]))
    correct = observations[row["label"]]
    incorrect = observations["b" if row["label"] == "a" else "a"]
    row.update(status="valid", correct=correct, incorrect=incorrect, **measure(correct, incorrect))


def run(pairs, observe, only=None):
    rows = []
    for pair in pairs:
        for row in prepare(pair, only=only, backend=observe is not None):
            rows.append(row)
            if "reason" in row:
                continue
            try:
                evaluate(row, observe)
            except (ValueError, RuntimeError) as error:
                row.update(status="failed", reason=str(error))
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("pairs", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--model", choices=MODELS, required=True)
    parser.add_argument("--device", choices=["cpu", "cuda"], default="cpu")
    parser.add_argument("--only")
    parser.add_argument("--swap", action="store_true", help="Reverse A/B before independent scoring")
    parser.add_argument("--prepare", action="store_true")
    args = parser.parse_args()
    pairs = read_pairs(args.pairs)
    if args.swap:
        pairs = [swap(pair) for pair in pairs]
    if args.only and args.only not in {p["id"] for p in pairs}:
        parser.error("Unknown pair ID")
    if args.output.exists():
        parser.error("Choose a new output file")
    metadata = dict(name=args.model, python=platform.python_version(), system=platform.system(),
                    input_sha256=hashlib.sha256(args.pairs.read_bytes()).hexdigest(),
                    only=args.only, prepare=args.prepare, swap=args.swap)
    observe = None
    if not args.prepare:
        try:
            settings, observe = load(args.model, args.device)
            metadata.update(settings)
        except (ImportError, OSError, RuntimeError, ValueError) as error:
            print(error, file=sys.stderr)
            metadata["load_error"] = type(error).__name__
    rows = run(pairs, observe, args.only)
    args.output.parent.mkdir(exist_ok=True, parents=True)
    with args.output.open("x", encoding="utf-8", newline="\n") as out:
        json.dump(dict(config=metadata, pairs=pairs, rows=rows), out, ensure_ascii=False,
                  allow_nan=False, indent=2)
    for row in rows:
        print(row["pair_id"], row["condition"], row["status"], row.get("reason", ""))
    if "load_error" in metadata or any(row["status"] == "failed" for row in rows):
        sys.exit(1)


if __name__ == "__main__":
    main()
