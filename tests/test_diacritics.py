import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from diacritics.inference import score_tokens
from diacritics.pilot import main, measure, read_pairs, run
from diacritics.report import changes, compare, mirrors, report, summary, transition

ROOT = Path(__file__).resolve().parents[1]
CONTROLS = read_pairs(ROOT / "diacritics/protocol.jsonl")


def fixed(text):
    return {"text": text, "token_ids": [2], "logp": [-1.0]}


class PilotTests(unittest.TestCase):
    def test_sprint_coverage_and_intersection(self):
        pairs = [dict(CONTROLS[0], id=f"p-{i}", family=f"family-{i}",
                      a=f"Fetița {i} a venit.", b=f"Fetița {i} au venit.") for i in range(10)]

        def simulate(name, failing_text):
            def observe(text):
                if text == failing_text:
                    raise RuntimeError("synthetic failure")
                return fixed(text)

            return dict(config={"name": name}, rows=run(pairs, observe), pairs=pairs)

        runs = [simulate("one", pairs[0]["a"]), simulate("two", pairs[1]["a"])]
        self.assertEqual(sum(len(item["rows"]) for item in runs), 40)
        output = report(runs)
        self.assertIn("stable 8/8", output)
        self.assertIn("stable 9/9", output)
        self.assertIn("- one · Ineligible IDs · p-0\n", output)
        self.assertIn("- two · Ineligible IDs · p-1\n", output)

    def test_protocol(self):
        rows = run(CONTROLS, fixed)
        self.assertEqual(len(rows), 6)
        self.assertEqual(rows[0]["correct"]["text"], "Elevul a venit.")
        self.assertEqual(rows[2]["correct"]["text"], "Elevii au venit.")
        self.assertEqual(rows[4]["reason"], "ambiguous")
        self.assertEqual(rows[5]["reason"], "collision")
        self.assertEqual(rows[5]["texts"], {"a": "fata", "b": "fata"})
        self.assertEqual(compare(rows), {})
        self.assertIn("ties 4", summary(rows, "sum"))
        self.assertEqual(summary(rows[4:], "sum"), "N/A")

    def test_fixture_and_swap(self):
        example = json.loads((ROOT / "examples/pair-result.json").read_text(encoding="utf-8"))

        def synthetic(text):
            v = next(example[k] for k in ("correct", "incorrect") if example[k]["text"] == text)
            return dict(text=text, token_ids=list(range(v["tokens"])),
                        logp=[v["logp_sum"] / v["tokens"]] * v["tokens"])

        p = CONTROLS[0]
        swapped = dict(p, a=p["b"], b=p["a"], correct="b")
        result = run([p], synthetic)[0]
        self.assertEqual(result, run([swapped], synthetic)[0] | {"texts": result["texts"], "label": "a"})
        reverse = measure(result["incorrect"], result["correct"])
        for key in ("margin", "margin_per_byte", "delta_tokens", "delta_bytes"):
            self.assertAlmostEqual(result[key], -reverse[key])
        self.assertAlmostEqual(result["margin"], example["margin"])
        self.assertAlmostEqual(result["margin_per_byte"], example["margin_per_byte"])
        self.assertEqual(result["preference_sum"], "correct")
        self.assertEqual(result["preference_per_byte"], "incorrect")

    def test_changed_text_and_transitions(self):
        p = dict(CONTROLS[0], a="S\u0327ŢĂâÎé", b="ț")
        rows = run([p], lambda text: dict(fixed(text), logp=[-2.0 if text in ("ț", "STAaIé") else -1.0]))
        self.assertEqual(rows[0]["texts"]["a"], "ȘȚĂâÎé")
        self.assertEqual(rows[1]["texts"]["a"], "STAaIé")
        self.assertEqual(rows[0]["correct"]["bytes_utf8"], 12)
        self.assertIn("flip 1/1", changes(compare(rows), "sum"))
        self.assertEqual(transition("tie", "incorrect"), "tie_transition")
        self.assertEqual(transition("incorrect", "incorrect"), "stable")
        self.assertTrue(changes({}, "sum") == "N/A")

    def test_failure_pending_and_unrun(self):
        def broken(text):
            return dict(fixed(text), logp=[float("nan")])

        rows = run(CONTROLS, broken, "aux-01")
        self.assertEqual(rows[0]["status"], "failed")
        self.assertEqual(rows[2]["status"], "unrun")
        self.assertEqual(run(CONTROLS, None)[0]["status"], "unrun")
        p = dict(CONTROLS[0], review={"original": "valid", "stripped": "pending"}, reason="review")
        self.assertEqual(run([p], fixed)[1]["status"], "unrun")

    def test_report_rejects_duplicate_pair_ids(self):
        path = ROOT / "diacritics/results/acord/cpu/qwen.json"
        saved = json.loads(path.read_bytes())
        self.assertIn("stable 2/2", report([saved]))
        saved["pairs"][1]["id"] = "acord-01"
        for row in saved["rows"]:
            if row["pair_id"] == "acord-02":
                row["pair_id"] = "acord-01"
        with self.assertRaisesRegex(ValueError, "Duplicate ID: acord-01"):
            report([saved])

    def test_report_rejects_inconsistent_scores(self):
        pairs = read_pairs(ROOT / "diacritics/results/tech.jsonl")
        rows = run(pairs, lambda text: dict(fixed(text), logp=[-2.0 if " au " in text else -1.95]))
        saved = dict(config={"name": "qwen"}, pairs=pairs, rows=rows)
        row = rows[1]
        self.assertLess(row["margin_per_byte"], 0)
        self.assertIn("correct → incorrect", report([saved]))
        for field in ("preference_per_byte", "preference_sum", "margin", "margin_per_byte",
                      "delta_tokens", "delta_bytes"):
            with self.subTest(field=field):
                bad = dict(row)
                if field.startswith("preference"):
                    bad[field] = "incorrect" if row[field] == "correct" else "correct"
                else:
                    bad[field] = row[field] + 1
                with self.assertRaisesRegex(ValueError, field):
                    report([dict(saved, rows=[rows[0], bad])])
        for field in ("tokens", "bytes_utf8", "logp_sum", "logp"):
            with self.subTest(field=field):
                obs = row["correct"].copy()
                obs[field] = [-3.0] if field == "logp" else obs[field] + 1
                with self.assertRaisesRegex(ValueError, "correct"):
                    report([dict(saved, rows=[rows[0], dict(row, correct=obs)])])

    def test_report_rejects_relabelled_scores(self):
        rows = run(CONTROLS, fixed)
        saved = dict(config={"name": "qwen"}, pairs=CONTROLS, rows=rows)
        for status in ("excluded", "unrun", "failed"):
            with self.subTest(status=status), self.assertRaisesRegex(ValueError, "aux-01 original"):
                edited = dict(rows[0], status=status, reason="edited")
                report([dict(saved, rows=[edited, *rows[1:]])])
        omitted = run(CONTROLS, None)
        for status in ("excluded", "unrun"):
            with self.subTest(status=status), self.assertRaisesRegex(ValueError, "aux-01 original"):
                edited = dict(omitted[0], status=status)
                report([dict(saved, rows=[edited, *rows[1:]])])
        with self.assertRaisesRegex(ValueError, "pair-01 stripped"):
            report([dict(saved, rows=[*rows[:-1], dict(rows[-1], status="unrun")])])

    def test_report_checks_run_settings(self):
        config = dict(name="one", input_sha256="a" * 64)
        saved = dict(config=config, pairs=CONTROLS, rows=run(CONTROLS, fixed))
        for field, value in (("input_sha256", "b" * 64), ("swap", True), ("only", "aux-01"), ("prepare", True)):
            other = dict(config, name="two", **{field: value})
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, field):
                report([saved, dict(saved, config=other)])

    def test_report_accepts_preparation_and_smoke_test(self):
        for config, rows in [(dict(prepare=True), run(CONTROLS, None)),
                             (dict(only="aux-01"), run(CONTROLS, fixed, "aux-01"))]:
            self.assertIn("unrun", report([dict(config=dict(config, name="one"), pairs=CONTROLS, rows=rows)]))

    def test_missing_review_identifies_pair_and_condition(self):
        pair = CONTROLS[0].copy()
        del pair["review"]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "pairs.jsonl"
            for condition in ("original", "stripped"):
                path.write_text(json.dumps(pair), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, f"review[.]{condition}.*aux-01"):
                    read_pairs(path)
                pair["review"] = {"original": "valid"}

    def test_cuda_unavailable_records_load_failure(self):
        torch = SimpleNamespace(cuda=SimpleNamespace(is_available=lambda: False))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "result.json"
            args = ["pilot", str(ROOT / "diacritics/protocol.jsonl"), str(path),
                    "--model", "qwen", "--device", "cuda"]
            with (
                patch.dict(sys.modules, torch=torch),
                patch.object(sys, "argv", args),
                patch("sys.stderr", new_callable=io.StringIO) as errors,
                patch("sys.stdout", new_callable=io.StringIO),
            ):
                with self.assertRaises(SystemExit) as exit_code:
                    main()
            self.assertEqual(exit_code.exception.code, 1)
            self.assertIn("CUDA is unavailable", errors.getvalue())
            saved = json.loads(path.read_bytes())
            self.assertEqual(saved["config"]["load_error"], "RuntimeError")
            self.assertEqual(saved["rows"], run(CONTROLS, None))
            self.assertIn("unrun 2", report([saved]))

    def test_duplicate(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "pairs.jsonl"
            path.write_text((json.dumps(CONTROLS[0]) + "\n") * 2, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                read_pairs(path)

    def test_common_subset(self):
        pairs = [dict(CONTROLS[0], a="Băiatul a venit.", b="Băiatul au venit.")]
        full = dict(config={"name": "one"}, rows=run(pairs, fixed), pairs=pairs)
        missing = dict(config={"name": "two", "load_error": "RuntimeError"}, rows=run(pairs, None), pairs=pairs)
        self.assertIn("Common subset with changed text\n\nN/A", report([full, missing]))
        with self.assertRaises(ValueError):
            report([full, full])
        with self.assertRaises(ValueError):
            report([full, dict(missing, rows=[])])

    def test_mirror(self):
        rows = run(CONTROLS, lambda text: dict(fixed(text), logp=[-2.0 if " au " in text else -1.0]))
        self.assertIn("same form 1/1 aux", mirrors(rows[::2], "sum"))
        self.assertIn("ties 0", summary(rows[::2], "sum"))

    def test_first_and_last_text_token(self):
        try:
            import torch
        except ImportError:
            self.skipTest("Optional model runtime")

        class Model:
            device = "cpu"
            config = SimpleNamespace(max_position_embeddings=3)

            def __call__(self, input_ids, use_cache):
                self.inputs = input_ids.tolist()
                return SimpleNamespace(logits=torch.tensor([[[0., 1., 0.], [0., 0., 2.], [9., 0., 0.]]]))

        model = Model()
        values = score_tokens(model, 0, [1, 2])
        self.assertEqual(model.inputs, [[0, 1, 2]])
        self.assertEqual(len(values), 2)
        for value, target in zip(values, (1., 2.)):
            expected = target - torch.logsumexp(torch.tensor([0., 0., target]), 0).item()
            self.assertAlmostEqual(value, expected, delta=1e-6)
        with self.assertRaises(ValueError):
            score_tokens(model, 0, [1, 2, 1])
