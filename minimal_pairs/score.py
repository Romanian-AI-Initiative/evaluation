"""Score minimal pairs by summed log-likelihood, following docs/protocol.md section 3.

Independent of the scorer in #4, so the two can be compared on the same pair.
Only loading a model needs torch; everything else uses the standard library.
"""
import argparse
import hashlib
import json
import math
import platform
import unicodedata
from pathlib import Path

MODEL = "Qwen/Qwen2.5-7B-Instruct"
REVISION = "a09a35458c702b33eeacc393d103063234e8bc28"
PREFIX = "<|endoftext|>"
CEDILLA_TO_COMMA = str.maketrans("şţŞŢ", "șțȘȚ")
REVIEW_STATES = {"valid", "pending", "ambiguous", "invalid"}


def normalize(text):
    return unicodedata.normalize("NFC", text).translate(CEDILLA_TO_COMMA)


def read_pairs(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    pairs = [json.loads(line) for line in lines if line.strip()]
    ids = [p["id"] for p in pairs]
    if not pairs or len(ids) != len(set(ids)):
        raise ValueError("Expected at least one pair and unique IDs")
    for p in pairs:
        review = p["review"]["original"]
        if review not in REVIEW_STATES:
            raise ValueError(f"{p['id']}: unknown review state {review!r}")
        if review in ("valid", "pending") and p["correct"] not in ("a", "b"):
            raise ValueError(f"{p['id']}: 'correct' must be 'a' or 'b'")
        if review != "valid" and not p.get("reason"):
            raise ValueError(f"{p['id']}: a pair that is not valid needs a reason")
    return pairs


def swap(pair):
    """Exchange columns A and B; the label stays with its sentence."""
    other = {"a": "b", "b": "a"}
    return {**pair, "a": pair["b"], "b": pair["a"], "correct": other.get(pair["correct"])}


def pick_logps(logp, token_ids):
    """Read the log-probability of each text token.

    The model input is [prefix, t0, t1, ...]. Row i predicts input i + 1, so row 0
    (the prefix) scores t0 and the last row, which predicts past the text, is unused.
    """
    if len(logp) != len(token_ids) + 1:
        raise ValueError("Expected one row for the prefix and one per text token")
    return [float(logp[i][token]) for i, token in enumerate(token_ids)]


def preference(margin):
    return "tie" if margin == 0 else "correct" if margin > 0 else "incorrect"


def describe(text, token_ids, logps):
    if not logps or len(token_ids) != len(logps) or not all(math.isfinite(x) for x in logps):
        raise ValueError("Missing or non-finite log-probabilities")
    return {"text": text, "tokens": len(token_ids), "bytes_utf8": len(text.encode("utf-8")),
            "logp_sum": math.fsum(logps), "token_ids": token_ids, "logp": logps}


def compare(correct, incorrect):
    """Margins are always correct minus incorrect, compared before any rounding."""
    margin = correct["logp_sum"] - incorrect["logp_sum"]
    per_byte = (correct["logp_sum"] / correct["bytes_utf8"]
                - incorrect["logp_sum"] / incorrect["bytes_utf8"])
    return {
        "delta_tokens": correct["tokens"] - incorrect["tokens"],
        "delta_bytes": correct["bytes_utf8"] - incorrect["bytes_utf8"],
        "margin": margin,
        "margin_per_byte": per_byte,
        "preference_sum": preference(margin),
        "preference_per_byte": preference(per_byte),
    }


def score_pair(pair, observe, allow_pending=False):
    """observe(text) returns (token_ids, log-probabilities) for one sentence."""
    review = pair["review"]["original"]
    row = {"pair_id": pair["id"], "family": pair["family"], "condition": "original",
           "review": review, "provisional": review == "pending"}
    texts = {side: normalize(pair[side]) for side in ("a", "b")}
    if review in ("ambiguous", "invalid"):
        return {**row, "status": "excluded", "reason": pair["reason"]}
    if texts["a"] == texts["b"]:
        return {**row, "status": "excluded", "reason": "Identical sentences"}
    if review == "pending" and not allow_pending:
        return {**row, "status": "unrun", "reason": pair["reason"]}
    try:
        scored = {side: describe(texts[side], *observe(texts[side])) for side in ("a", "b")}
    except (ValueError, RuntimeError) as error:
        return {**row, "status": "failed", "reason": str(error)}
    correct = scored[pair["correct"]]
    incorrect = scored["b" if pair["correct"] == "a" else "a"]
    return {**row, "status": "valid", "correct": correct, "incorrect": incorrect,
            **compare(correct, incorrect)}


def aggregate(scored):
    """Pairwise accuracy is wins / scored pairs. Ties count in the denominator only."""
    result = {}
    for rule, margin in (("sum", "margin"), ("per_byte", "margin_per_byte")):
        prefs = [r["preference_" + rule] for r in scored]
        result[rule] = {
            "wins": prefs.count("correct"),
            "ties": prefs.count("tie"),
            "accuracy": prefs.count("correct") / len(prefs) if prefs else None,
            "mean_margin": math.fsum(r[margin] for r in scored) / len(scored) if scored else None,
        }
    return result


def summarize(rows):
    """Aggregate confirmed pairs; pairs awaiting review are kept apart under "provisional"."""
    scored = [r for r in rows if r["status"] == "valid"]
    confirmed = [r for r in scored if not r["provisional"]]
    provisional = [r for r in scored if r["provisional"]]
    summary = {"valid": len(confirmed)}
    for status in ("excluded", "failed", "unrun"):
        summary[status] = sum(r["status"] == status for r in rows)
    summary.update(aggregate(confirmed))
    summary["provisional"] = {"scored": len(provisional), **aggregate(provisional)}
    return summary


def compute_in_fp32(model):
    """Run a BF16 model in FP32, converting one module at a time to save memory.

    BF16 to FP32 is exact, so this matches loading the whole checkpoint in FP32.
    """
    import torch

    def widen(module, args):
        module.float()

    def restore(module, args, output):
        module.to(torch.bfloat16)

    base = model.model
    base.embed_tokens.register_forward_hook(lambda module, args, output: output.float())
    for module in (*base.layers, base.norm, model.lm_head):
        module.register_forward_pre_hook(widen)
        module.register_forward_hook(restore)


def load_model(precision):
    import torch
    import transformers

    tokenizer = transformers.AutoTokenizer.from_pretrained(MODEL, revision=REVISION)
    model = transformers.AutoModelForCausalLM.from_pretrained(
        MODEL, revision=REVISION, dtype=torch.bfloat16, attn_implementation="eager").eval()
    compute_dtype = torch.float32 if precision == "fp32" else torch.bfloat16
    if precision == "fp32":
        compute_in_fp32(model)
    prefix_ids = tokenizer.encode(PREFIX, add_special_tokens=False)
    if len(prefix_ids) != 1:
        raise ValueError("The prefix must be a single token")

    def observe(text):
        ids = tokenizer.encode(text, add_special_tokens=False)
        inputs = tokenizer.encode(PREFIX + text, add_special_tokens=False)
        if inputs != prefix_ids + ids:
            raise ValueError("The prefix changes how the text is tokenized")
        if set(ids) & set(tokenizer.all_special_ids):
            raise ValueError("The text contains a special token")
        if len(inputs) > model.config.max_position_embeddings:
            raise ValueError("The text exceeds the model context")
        with torch.no_grad():
            logits = model(input_ids=torch.tensor([inputs]), use_cache=False).logits[0]
        if logits.dtype != compute_dtype:
            raise RuntimeError(f"Expected {compute_dtype} logits, got {logits.dtype}")
        return ids, pick_logps(torch.log_softmax(logits.float(), dim=-1), ids)

    config = {"model": MODEL, "model_revision": REVISION, "tokenizer_revision": REVISION,
              "prefix": PREFIX, "precision": precision,
              "storage_dtype": "torch.bfloat16", "device": str(model.device),
              "attention": "eager", "torch": torch.__version__,
              "transformers": transformers.__version__}
    return config, observe


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pairs", type=Path)
    parser.add_argument("output", type=Path, help="new JSON file; existing files are kept")
    parser.add_argument("--only", metavar="ID", help="score a single pair")
    parser.add_argument("--precision", choices=("fp32", "bf16"), default="fp32",
                        help="fp32 is the reference; bf16 is faster but varies by machine")
    parser.add_argument("--swap", action="store_true", help="exchange columns A and B first")
    parser.add_argument("--allow-pending", action="store_true",
                        help="also score pairs awaiting review, marked provisional")
    args = parser.parse_args()
    if args.output.exists():
        parser.error(f"{args.output} already exists")
    pairs = read_pairs(args.pairs)
    if args.only:
        pairs = [p for p in pairs if p["id"] == args.only]
        if not pairs:
            parser.error(f"No pair with ID {args.only}")
    if args.swap:
        pairs = [swap(p) for p in pairs]

    config, observe = load_model(args.precision)
    config.update(python=platform.python_version(), system=platform.system(),
                  machine=platform.machine(), swap=args.swap, only=args.only,
                  input_sha256=hashlib.sha256(args.pairs.read_bytes()).hexdigest())
    rows = [score_pair(p, observe, args.allow_pending) for p in pairs]
    result = {"config": config, "summary": summarize(rows), "rows": rows}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as out:
        json.dump(result, out, ensure_ascii=False, allow_nan=False, indent=2)
        out.write("\n")
    for r in rows:
        if r["status"] == "valid":
            note = " (provisional)" if r["provisional"] else ""
            print(f"{r['pair_id']}: margin {r['margin']:+.6f} ({r['preference_sum']}), "
                  f"per byte {r['margin_per_byte']:+.8f} ({r['preference_per_byte']}){note}")
        else:
            print(f"{r['pair_id']}: {r['status']} - {r['reason']}")
    raise SystemExit(any(r["status"] == "failed" for r in rows))


if __name__ == "__main__":
    main()
