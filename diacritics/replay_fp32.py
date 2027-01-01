"""Repeat the two original-text CPU checks against the published token scores."""
import argparse
import hashlib
import json
from pathlib import Path

from diacritics.inference import load
from diacritics.pilot import evaluate, prepare, read_pairs

RESULTS = Path(__file__).parent / "results" / "pilot10"
RUN = "cpu-fp32-qwen"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pairs", type=Path)
    args = parser.parse_args()
    config = json.loads((RESULTS / "config.json").read_bytes())[RUN]
    if hashlib.sha256(args.pairs.read_bytes()).hexdigest() != config["input_sha256"]:
        parser.error("Expected the pilot10 version of pairs.jsonl (use LF)")
    pairs = {p["id"]: p for p in read_pairs(args.pairs)}
    scores = [json.loads(line) for line in (RESULTS / "scores.jsonl").read_bytes().splitlines()]
    saved = [r for r in scores if r["run"] == RUN]
    if [r["pair_id"] for r in saved] != config["selected_ids"]:
        raise ValueError("Unexpected FP32 sample")

    metadata, observe = load("qwen", "cpu", fp32=True)
    print(json.dumps(metadata))
    for key in ("model_revision", "tokenizer_revision", "prefix_id", "threads", "matmul"):
        if metadata[key] != config[key]:
            raise ValueError(f"Different {key}")
    for ref in saved:
        row = next(r for r in prepare(pairs[ref["pair_id"]]) if r["condition"] == "original")
        evaluate(row, observe)
        print(row["pair_id"], row["margin"], row["margin_per_byte"], flush=True)
        for side in ("correct", "incorrect"):
            for key, value in ref[side].items():
                if row[side][key] != value:
                    raise ValueError(f"{row['pair_id']}: mismatch in {side}.{key}")
        for key in ("condition", "margin", "margin_per_byte"):
            if row[key] != ref[key]:
                raise ValueError(f"{row['pair_id']}: mismatch in {key}")


if __name__ == "__main__":
    main()
