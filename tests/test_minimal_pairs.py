import json
import unittest
from collections import defaultdict
from pathlib import Path

from minimal_pairs.score import (compare, describe, normalize, pick_logps, read_pairs,
                                 score_pair, summarize, swap)

ROOT = Path(__file__).resolve().parents[1]
STRIP = str.maketrans("ăâîșțĂÂÎȘȚ", "aaistAAIST")
PAIR = {"id": "x", "family": "x", "a": "Da.", "b": "Nuu.", "correct": "a",
        "review": {"original": "valid"}}

# Expected correct column per ID. Update together with the JSONL files.
LABELS = {
    "acord-01": "a", "acord-02": "b",
    "fi-01": "a", "fi-02": "b",
    "adj-01": "a", "adj-02": "b",
    "pos-01": "a", "pos-02": "b",
    "pers-01": "a", "pers-02": "b",
    "dem-01": "a", "dem-02": "b",
}


def fake_observe(text):
    return [1, 2], ([-1.0, -2.0] if text == "Da." else [-1.0, -4.0])


class ScoringTests(unittest.TestCase):
    def test_matches_synthetic_example(self):
        example = json.loads((ROOT / "examples/pair-result.json").read_text(encoding="utf-8"))
        result = compare(example["correct"], example["incorrect"])
        self.assertAlmostEqual(result["margin"], 0.2)
        self.assertAlmostEqual(result["margin_per_byte"], -0.025)
        for key in ("delta_tokens", "delta_bytes", "preference_sum", "preference_per_byte"):
            self.assertEqual(result[key], example[key])

    def test_exchanging_sentences_flips_the_sign(self):
        a, b = describe("Da.", [1], [-1.0]), describe("Nuu.", [2], [-3.0])
        for key in ("margin", "margin_per_byte", "delta_bytes"):
            self.assertEqual(compare(a, b)[key], -compare(b, a)[key])

    def test_column_order_does_not_change_the_result(self):
        self.assertEqual(score_pair(PAIR, fake_observe), score_pair(swap(PAIR), fake_observe))

    def test_identical_text_is_a_tie(self):
        side = describe("Da.", [1], [-1.3])
        result = compare(side, side)
        self.assertEqual((result["margin"], result["margin_per_byte"]), (0, 0))
        self.assertEqual((result["preference_sum"], result["preference_per_byte"]), ("tie", "tie"))

    def test_first_and_last_token_alignment(self):
        # Rows: prefix, token 2, token 0. The last row must never be read.
        table = [[-9, -9, -0.5], [-0.25, -9, -9], [-99, -99, -99]]
        self.assertEqual(pick_logps(table, [2, 0]), [-0.5, -0.25])
        with self.assertRaises(ValueError):
            pick_logps(table[:-1], [2, 0])

    def test_status_and_accuracy(self):
        pending = {**PAIR, "review": {"original": "pending"}, "reason": "wait"}
        ambiguous = {**PAIR, "review": {"original": "ambiguous"}, "reason": "unclear"}

        def broken(text):
            raise RuntimeError("no memory")

        self.assertEqual(score_pair(pending, broken)["status"], "unrun")
        self.assertEqual(score_pair(ambiguous, broken)["status"], "excluded")
        self.assertEqual(score_pair({**PAIR, "b": "Da."}, broken)["status"], "excluded")
        self.assertEqual(score_pair(PAIR, broken)["status"], "failed")
        self.assertTrue(score_pair(pending, fake_observe, allow_pending=True)["provisional"])

        win = score_pair(PAIR, fake_observe)
        tie = {**win, "margin": 0, "preference_sum": "tie"}
        failed = score_pair(PAIR, broken)
        summary = summarize([win, tie, failed])
        self.assertEqual(summary["sum"], {"wins": 1, "ties": 1, "accuracy": 0.5, "mean_margin": 1.0})
        self.assertEqual((summary["valid"], summary["failed"]), (2, 1))
        self.assertIsNone(summarize([failed])["sum"]["accuracy"])

    def test_provisional_pairs_do_not_change_the_validated_summary(self):
        win = score_pair(PAIR, fake_observe)
        pending = {**PAIR, "correct": "b", "review": {"original": "pending"}, "reason": "wait"}
        loss = score_pair(pending, fake_observe, allow_pending=True)
        alone, mixed = summarize([win]), summarize([win, loss])
        for key in ("valid", "sum", "per_byte"):
            self.assertEqual(mixed[key], alone[key])
        self.assertEqual(mixed["sum"]["accuracy"], 1.0)
        self.assertEqual(mixed["provisional"]["scored"], 1)
        self.assertEqual(mixed["provisional"]["sum"]["accuracy"], 0.0)
        self.assertIsNone(summarize([loss])["sum"]["accuracy"])


class PairFileTests(unittest.TestCase):
    def test_pairs(self):
        families = defaultdict(list)
        example = read_pairs(ROOT / "minimal_pairs/example.jsonl")
        benchmark = read_pairs(ROOT / "minimal_pairs/pairs.jsonl")
        self.assertEqual(len(benchmark), 10)
        pairs = example + benchmark
        self.assertEqual(len({p["id"] for p in pairs}), len(pairs))
        self.assertEqual({p["id"]: p["correct"] for p in pairs}, LABELS)
        for p in pairs:
            with self.subTest(pair=p["id"]):
                a, b = p["a"], p["b"]
                self.assertEqual((a, b), (normalize(a), normalize(b)))
                # Catches look-alikes such as ǎ (caron) typed instead of ă (breve).
                self.assertTrue((a + b).translate(STRIP).isascii(), "Non-Romanian letter")
                self.assertNotEqual(a.translate(STRIP), b.translate(STRIP))
                self.assertNotEqual(a, a.translate(STRIP))
                for key in ("phenomenon", "justification", "source"):
                    self.assertTrue(p[key].strip())
            families[p["family"]].append(p["correct"])
        for family, labels in families.items():
            self.assertEqual(sorted(labels), ["a", "b"], family)


if __name__ == "__main__":
    unittest.main()
