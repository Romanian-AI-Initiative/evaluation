import json
import unittest
from pathlib import Path

from diacritics.audit import auxiliary_and_no_period, check_order, token_deltas
from diacritics.inference import MODELS
from diacritics.pilot import read_pairs, run, swap

ROOT = Path(__file__).resolve().parents[1] / "diacritics"
RESULTS = ROOT / "results"


class OrderChecks(unittest.TestCase):
    def test_scoring_order_and_label(self):
        pairs = read_pairs(ROOT / "protocol.jsonl")
        reversed_pairs = [swap(p) for p in pairs]
        self.assertEqual([p["correct"] for p in reversed_pairs], ["b", "a", None])
        self.assertEqual([swap(p) for p in reversed_pairs], pairs)
        seen = []

        def observe(text):
            seen.append(text)
            return dict(text=text, token_ids=[1], logp=[-1.0])

        run(reversed_pairs, observe)
        self.assertEqual(seen, [p[k] for p in pairs[:2] for _ in range(2) for k in ("b", "a")])

    def test_real_observations(self):
        for model in MODELS:
            for tag, valid, excluded in [("", 4, 2), ("tech-", 2, 0)]:
                with self.subTest(model=model, suite=tag):
                    file = f"{tag}{model}.json"
                    original = json.loads((RESULTS / file).read_bytes())
                    swapped = json.loads((RESULTS / "swapped" / file).read_bytes())
                    counts = check_order(original, swapped)
                    self.assertEqual(counts["valid"], valid)
                    self.assertEqual(counts["excluded"], excluded)

    def test_preference_alone_cannot_hide_drift(self):
        original = json.loads((RESULTS / "tech-qwen.json").read_bytes())
        reversed_run = json.loads((RESULTS / "swapped/tech-qwen.json").read_bytes())
        reversed_run["rows"][0]["correct"]["logp"][0] -= 1e-5
        with self.assertRaisesRegex(ValueError, "Order mismatch"):
            check_order(original, reversed_run)

    def test_reject_relabelled_copy(self):
        original = json.loads((RESULTS / "tech-qwen.json").read_bytes())
        fake = dict(original, config=dict(original["config"], swap=True))
        with self.assertRaisesRegex(ValueError, "swapped texts"):
            check_order(original, fake)

    def test_shared_prefix_and_period(self):
        class Tokens:
            parts = ["X", " a", " au", "."]

            def encode(self, text, add_special_tokens):
                self.ids = [0, 1 if text == "X a." else 2, 3]
                return self

            def decode(self, ids):
                return self.parts[ids[0]]

        row = dict(
            correct=dict(text="X a.", token_ids=[0, 1, 3], logp=[-6., -1., -2.], bytes_utf8=4),
            incorrect=dict(text="X au.", token_ids=[0, 2, 3], logp=[-6., -3., -1.], bytes_utf8=5),
            margin=1., margin_per_byte=-0.25,
        )
        pieces = token_deltas(row, Tokens())
        prefix, auxiliary, period = pieces
        self.assertEqual(prefix[-2], 0)
        self.assertAlmostEqual(prefix[-1], -0.3)
        self.assertEqual(auxiliary[-2], 2)
        self.assertEqual(period[-2], -1)
        aux, raw, per_byte = auxiliary_and_no_period(row, pieces)
        self.assertEqual(aux, 2)
        self.assertEqual(raw, 2)
        self.assertAlmostEqual(per_byte, -7 / 3 + 9 / 4)
        row["incorrect"]["logp"][0] -= 0.1
        with self.assertRaisesRegex(ValueError, "contexts differ"):
            auxiliary_and_no_period(row, pieces)
