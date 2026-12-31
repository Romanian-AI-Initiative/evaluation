"""Verify the ten-pair archive without model weights or optional packages."""
import hashlib
import json
import math
import unittest
from pathlib import Path

from diacritics.pilot import prepare, read_pairs

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "diacritics/results/pilot10"
INPUT = ROOT / "minimal_pairs/pairs.jsonl"


class PilotArchiveTests(unittest.TestCase):
    def test_saved_scores(self):
        configs = json.loads((ARCHIVE / "config.json").read_bytes())
        # Windows checkouts can translate the archived LF input to CRLF.
        digest = hashlib.sha256(INPUT.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        for config in configs.values():
            self.assertEqual(config["input_sha256"], digest)
        pairs = {(r["pair_id"], r["condition"]): r for p in read_pairs(INPUT) for r in prepare(p)}
        self.assertEqual(len(pairs), 20)
        choices = {}
        for line in (ARCHIVE / "scores.jsonl").read_bytes().splitlines():
            row = json.loads(line)
            key = row["run"], row["pair_id"], row["condition"]
            self.assertNotIn(key, choices)
            with self.subTest(key=key):
                pair = pairs[key[1:]]
                self.assertNotIn("reason", pair)
                a, b = row["correct"], row["incorrect"]
                label = pair["label"]
                for side, column in ((a, label), (b, "b" if label == "a" else "a")):
                    self.assertEqual(side["bytes_utf8"], len(pair["texts"][column].encode("utf-8")))
                    self.assertEqual(len(side["logp"]), side["tokens"])
                    self.assertTrue(all(math.isfinite(x) and x <= 0 for x in side["logp"]))
                    self.assertEqual(math.fsum(side["logp"]), side["logp_sum"])
                x, y = a["logp_sum"], b["logp_sum"]
                self.assertEqual(x - y, row["margin"])
                self.assertEqual(x / a["bytes_utf8"] - y / b["bytes_utf8"], row["margin_per_byte"])
                self.assertNotEqual(row["margin"], 0)
                self.assertNotEqual(row["margin_per_byte"], 0)
                choices[key] = (row["margin"] > 0, row["margin_per_byte"] > 0)

        self.assertEqual(len(choices), 82)
        for model, totals in (("neurograf", [(7, 8), (5, 5)]), ("qwen", [(9, 7), (6, 7)])):
            for uid, condition in pairs:
                self.assertEqual(choices[f"cpu-bf16-{model}", uid, condition],
                                 choices[f"t4-bf16-{model}", uid, condition], (model, uid, condition))
            for condition, expected in zip(("original", "stripped"), totals):
                results = [choices[f"cpu-bf16-{model}", uid, cond] for uid, cond in pairs if cond == condition]
                raw, per_byte = zip(*results)
                self.assertEqual((sum(raw), sum(per_byte)), expected, (model, condition))
        self.assertEqual(choices["cpu-fp32-qwen", "pos-01", "original"], (False, False))
        self.assertEqual(choices["cpu-fp32-qwen", "pers-01", "original"], (True, False))
