"""Offline regression tests for ro_gsm8k extraction, strict scoring and the numeric diagnostic."""

import json
import unittest
from pathlib import Path

from scripts.ro_gsm8k import make_extractor, make_scorer, numeric_verdict

CONTROLS = Path(__file__).resolve().parents[1] / "examples" / "controls.jsonl"
INTEGER = "integer_dot_groups_thousands"

# Scoring fields copied from _ro_gsm8k.yaml at OpenLLM-Ro/lm-evaluation-harness@6bc56cf.
# scripts/ro_gsm8k.py checks the digest of the full file when it runs online.
CONFIG = {
    "metric_list": [{
        "metric": "exact_match",
        "ignore_case": True,
        "ignore_punctuation": False,
        "regexes_to_ignore": [",", "\\$", "(?s).*#### ", "\\.$"],
    }],
    "filter_list": [{
        "name": "strict-match",
        "filter": [
            {"function": "regex", "regex_pattern": "#### (\\-?[0-9\\.\\,]+)"},
            {"function": "take_first"},
        ],
    }],
}

# Test ID, RO reference, integer confirmed by the EN source. See docs/ro-gsm8k.md.
CASES = [
    (230, "276.000", 276000),
    (249, "5.600", 5600),
    (505, "1.600", 1600),
    (610, "65.960", 65960),
    (611, "1.450.000", 1450000),
    (640, "43.500", 43500),
    (829, "14.000", 14000),
    (997, "6.600", 6600),
    (1206, "40.000", 40000),
]


class ScoringRegression(unittest.TestCase):
    def setUp(self):
        self.extract = make_extractor(CONFIG)
        self.strict = make_scorer(CONFIG)

    def check(self, output, reference, extracted, strict, numeric, rule=INTEGER):
        self.assertEqual(self.extract(output), extracted)
        # The evaluator receives the full reference solution, not only the final value.
        self.assertIs(self.strict(output, "calcul\n#### " + reference), strict)
        self.assertEqual(numeric_verdict(extracted, reference, rule), numeric)

    def test_nine_ids(self):
        for uid, reference, value in CASES:
            wrong = value + 1
            for text, strict, numeric in (
                (str(value), False, "equal"),
                (f"{value:,}", False, "equal"),
                (reference, True, "equal"),
                (str(wrong), False, "different"),
                (f"{wrong:,}", False, "different"),
                (f"{wrong:,}".replace(",", "."), False, "different"),
            ):
                with self.subTest(id=uid, output=text):
                    self.check("#### " + text, reference, text, strict, numeric)

    def test_period_grouping_against_ungrouped_reference(self):
        # ID 2 represents the 122 references rejected with period grouping.
        self.check("#### 70.000", "70000", "70.000", False, "equal")
        self.check("#### 70.001", "70000", "70.001", False, "different")

    def test_strict_score_ignores_commas_and_a_trailing_period(self):
        for text in ("5600", "5,600", "5600.", "5,600."):
            with self.subTest(output=text):
                self.check("#### " + text, "5600", text, True, "equal")

    def test_extraction(self):
        for output, extracted in (
            ("56 × 100 = 5600\n#### 5600", "5600"),
            ("#### 5600\n\nÎntrebare\n#### 7", "5600"),
            ("#### -5.600 lei", "-5.600"),
            ("Răspunsul este 5600", "[invalid]"),
            ("### 5600", "[invalid]"),
            ("####5600", "[invalid]"),
            ("#### $5600", "[invalid]"),
            ("", "[invalid]"),
        ):
            with self.subTest(output=output):
                self.assertEqual(self.extract(output), extracted)
        self.check("Răspunsul este 5600", "5600", "[invalid]", False, "different")


class NumericDiagnostic(unittest.TestCase):
    def test_shared_format_controls(self):
        rows = [json.loads(line) for line in CONTROLS.read_text(encoding="utf-8").splitlines()]
        rows = {row["id"]: row for row in rows if row["type"] == "numeric"}
        self.assertLessEqual({"format-01", "format-02", "format-03", "format-04"}, set(rows))
        strict = make_scorer(CONFIG)
        for uid, row in rows.items():
            with self.subTest(id=uid):
                self.assertEqual(
                    numeric_verdict(row["prediction"], row["reference"], row["rule"]),
                    row["expected"],
                )
                self.assertFalse(strict("#### " + row["prediction"], row["reference"]))

    def test_malformed_grouping_is_rejected_under_every_rule(self):
        strict = make_scorer(CONFIG)
        for prediction, reference in (
            ("12.34.567", "1234567"),
            ("1.234,567.890", "1234567890"),
            ("1234.567.890", "1234567890"),
            ("0.600", "600"),
        ):
            self.assertFalse(strict("#### " + prediction, reference))
            for rule in (INTEGER, "dot_is_decimal", "unspecified"):
                with self.subTest(prediction=prediction, rule=rule):
                    self.assertEqual(numeric_verdict(prediction, reference, rule), "different")

    def test_unspecified_rule_needs_agreement(self):
        for prediction, reference, expected in (
            ("5600", "5.600", "review"),
            ("1450000", "1.450.000", "review"),
            ("5.600", "5.600", "equal"),
            ("5601", "5.600", "different"),
        ):
            with self.subTest(prediction=prediction, reference=reference):
                self.assertEqual(numeric_verdict(prediction, reference, "unspecified"), expected)

    def test_decimals_and_signs(self):
        for prediction, reference, rule, expected in (
            ("5.6", "5.600", "dot_is_decimal", "equal"),
            ("1,234.50", "1234.5", "dot_is_decimal", "equal"),
            ("5.6", "5600", INTEGER, "different"),
            ("-5.600", "-5600", INTEGER, "equal"),
            ("-5.600", "5600", INTEGER, "different"),
        ):
            with self.subTest(prediction=prediction, reference=reference):
                self.assertEqual(numeric_verdict(prediction, reference, rule), expected)

    def test_unreadable_reference_and_unknown_rule(self):
        self.assertEqual(numeric_verdict("1234567", "12.34.567", INTEGER), "review")
        with self.assertRaises(ValueError):
            numeric_verdict("5.600", "5600", "other")


if __name__ == "__main__":
    unittest.main()
