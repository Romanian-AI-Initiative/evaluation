import json
import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def preference(value):
    if value == 0:
        return "tie"
    return "correct" if value > 0 else "incorrect"


class PilotChecks(unittest.TestCase):
    def setUp(self):
        self.pair = json.loads((EXAMPLES / "pair-result.json").read_text(encoding="utf-8"))
        self.rows = [
            json.loads(line)
            for line in (EXAMPLES / "controls.jsonl").read_text(encoding="utf-8").splitlines()
        ]

    def test_control_ids_and_required_fields(self):
        fields = {
            "numeric": ["reference", "prediction", "rule"],
            "overlap": ["train", "eval"],
            "accent_collision": ["a", "b"],
        }
        seen = set()
        for row in self.rows:
            with self.subTest(case=row.get("id")):
                self.assertIn(row["type"], fields)
                for key in ["id", "expected", *fields[row["type"]]]:
                    self.assertIsInstance(row[key], str)
                    self.assertTrue(row[key].strip(), key)
                self.assertNotIn(row["id"], seen)
                seen.add(row["id"])
        self.assertTrue(set(fields) <= {r["type"] for r in self.rows})

    def test_accent_collision_control(self):
        table = str.maketrans("ăâîșțĂÂÎȘȚ", "aaistAAIST")
        for row in self.rows:
            if row["type"] == "accent_collision":
                self.assertNotEqual(row["a"], row["b"])
                self.assertEqual(row["a"].translate(table), row["b"].translate(table))
                self.assertEqual(row["expected"], "exclude_stripped_pair")

    def test_overlap_controls(self):
        for row in self.rows:
            if row["type"] != "overlap":
                continue
            left, right = row["train"], row["eval"]
            if row["expected"] == "exact_question_overlap":
                self.assertEqual(left, right)
            if row["expected"] == "normalized_question_overlap":
                self.assertNotEqual(left, right)
                self.assertEqual(left.split(), right.split())
            if row["expected"] == "no_contamination_verdict_from_answer_alone":
                self.assertNotEqual(left, right)
                self.assertTrue(row["common_answer"])

    def test_pair_units(self):
        self.assertIs(self.pair["synthetic"], True)
        for key in ("correct", "incorrect"):
            row = self.pair[key]
            self.assertTrue(row["text"])
            self.assertEqual(row["bytes_utf8"], len(row["text"].encode("utf-8")))
            self.assertIs(type(row["tokens"]), int)
            self.assertGreater(row["tokens"], 0)
            self.assertTrue(math.isfinite(row["logp_sum"]))
            self.assertLessEqual(row["logp_sum"], 0)

    def test_pair_scores(self):
        p = self.pair
        a, b = p["correct"], p["incorrect"]
        self.assertEqual(p["delta_tokens"], a["tokens"] - b["tokens"])
        self.assertEqual(p["delta_bytes"], a["bytes_utf8"] - b["bytes_utf8"])
        raw = a["logp_sum"] - b["logp_sum"]
        normalized = a["logp_sum"] / a["bytes_utf8"] - b["logp_sum"] / b["bytes_utf8"]
        self.assertAlmostEqual(raw, p["margin"])
        self.assertAlmostEqual(normalized, p["margin_per_byte"])
        self.assertEqual(preference(raw), p["preference_sum"])
        self.assertEqual(preference(normalized), p["preference_per_byte"])

    def test_local_readme_links(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^\s)]+)", readme):
            if link.startswith(("#", "/", "mailto:")) or "://" in link:
                continue
            with self.subTest(link=link):
                self.assertTrue((ROOT / link.split("#")[0]).exists(), link)


if __name__ == "__main__":
    unittest.main()
