"""Check fresh B/A observations against A/B and inspect the synthetic auxiliary contrast."""
import argparse
import json
import math
from collections import Counter
from pathlib import Path

from diacritics.inference import MODELS
from diacritics.pilot import evaluate, prepare, swap


def check_order(baseline, reversed_run):
    config = baseline["config"]
    if config.get("swap") or reversed_run["config"] != dict(config, swap=True):
        raise ValueError("Configuration mismatch")
    mirrored = [swap(p) for p in baseline["pairs"]]
    if reversed_run["pairs"] != mirrored:
        raise ValueError("Expected swapped texts and labels")

    counts = Counter()
    expected = (r for pair in baseline["pairs"] for r in prepare(pair))
    swapped = (r for pair in mirrored for r in prepare(pair))
    rows = zip(expected, swapped, baseline["rows"], reversed_run["rows"], strict=True)
    for ref, rev, before, after in rows:
        key = (ref["pair_id"], ref["condition"])
        if ref["status"] == "excluded":
            counts["excluded"] += 1
        else:
            if before["status"] != "valid" or after["status"] != "valid":
                raise ValueError(f"Missing score for {key}")
            by_text = {before[k]["text"]: before[k] for k in ("correct", "incorrect")}

            def replay(text):
                return {k: by_text[text][k] for k in ("text", "token_ids", "logp")}

            evaluate(ref, replay)
            evaluate(rev, replay)
            counts["valid"] += 1

        # The scores follow the sentence, while its letter and position change.
        if before != ref or after != rev:
            raise ValueError(f"Order mismatch for {key}")
    return counts


def token_deltas(row, tokenizer):
    """Align the single-token a/au contrast in tech-01, including the final period."""
    a, b = row["correct"], row["incorrect"]
    for obs in (a, b):
        if tokenizer.encode(obs["text"], add_special_tokens=False).ids != obs["token_ids"]:
            raise ValueError("Tokenizer mismatch")
    pieces = []
    for left, right, x, y in zip(a["token_ids"], b["token_ids"], a["logp"], b["logp"], strict=True):
        ta, tb = tokenizer.decode([left]), tokenizer.decode([right])
        per_byte = x / a["bytes_utf8"] - y / b["bytes_utf8"]
        pieces.append((ta, tb, x, y, x - y, per_byte))
    if [(a, b) for a, b, *_ in pieces if a != b] != [(" a", " au")]:
        raise ValueError("Expected exactly one aligned auxiliary contrast")
    for column, metric in [(-2, "margin"), (-1, "margin_per_byte")]:
        total = math.fsum(p[column] for p in pieces)
        if not math.isclose(total, row[metric], rel_tol=0, abs_tol=1e-12):
            raise ValueError(f"Token differences do not recover {metric}")
    return pieces


def auxiliary_and_no_period(row, pieces):
    """Isolate the aligned auxiliary and rescore the two prefixes before the period."""
    i = next(i for i, p in enumerate(pieces) if p[0] != p[1])
    a, b = row["correct"], row["incorrect"]
    if a["token_ids"][:i] != b["token_ids"][:i] or a["logp"][:i] != b["logp"][:i]:
        raise ValueError("Auxiliary contexts differ")
    if pieces[-1][:2] != (".", "."):
        raise ValueError("Expected standalone final periods")
    scores = []
    for obs in (a, b):
        length = len(obs["text"].removesuffix(".").encode("utf-8"))
        raw = math.fsum(obs["logp"][:-1])
        scores.append((raw, raw / length))
    return pieces[i][4], scores[0][0] - scores[1][0], scores[0][1] - scores[1][1]


def main():
    from huggingface_hub import hf_hub_download
    from tokenizers import Tokenizer

    parser = argparse.ArgumentParser()
    parser.add_argument("results", type=Path)
    parser.add_argument("--swapped", type=Path, help="Override the directory of B/A runs")
    args = parser.parse_args()
    directory = args.swapped or args.results / "swapped"
    for name in MODELS:
        for tag in ("", "tech-"):
            path = args.results / f"{tag}{name}.json"
            baseline = json.loads(path.read_bytes())
            reverse = json.loads((directory / path.name).read_bytes())
            print(path.name, check_order(baseline, reverse))
            if not tag:
                continue
            config = baseline["config"]
            tokenizer = Tokenizer.from_file(hf_hub_download(
                config["model"], "tokenizer.json", revision=config["tokenizer_revision"]
            ))
            for row in baseline["rows"]:
                print(row["pair_id"], row["condition"], "correct, incorrect, delta, delta/byte")
                pieces = token_deltas(row, tokenizer)
                for a, b, x, y, delta, per_byte in pieces:
                    print(f"{a!r} / {b!r}  {x:.7f}  {y:.7f}  {delta:+.7f}  {per_byte:+.7f}")
                print(f"sum {row['margin']:+.7f}, per byte {row['margin_per_byte']:+.7f}")
                aux, raw, normalized = auxiliary_and_no_period(row, pieces)
                print(f"auxiliary {aux:+.7f}, without period {raw:+.7f}, per byte {normalized:+.7f}")


if __name__ == "__main__":
    main()
