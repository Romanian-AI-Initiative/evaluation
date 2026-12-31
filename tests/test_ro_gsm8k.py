import unittest

from scripts.ro_gsm8k import cases, marker_counts, split_reference


class RomanianReferences(unittest.TestCase):
    def test_baseline_preserves_the_romanian_string(self):
        english = [{"answer": "work\n#### 5,600"}] * 2
        labels = ["5,600", "5.600"]
        romanian = [
            {"id": i, "answer": "calcul\n#### " + label}
            for i, label in enumerate(labels)
        ]
        for i, reference, formats in cases(romanian, english):
            with self.subTest(i=i):
                self.assertEqual(reference, romanian[i]["answer"])
                self.assertEqual(formats["reference"], labels[i])
                self.assertEqual(formats["digits"], "5600")
                self.assertEqual(formats["commas"], "5,600")
                self.assertEqual(formats["dots"], "5.600")
                self.assertEqual(formats["wrong_by_one"], "5601")

    def test_only_the_final_line_sets_the_marker(self):
        work = "calcul\n### subtotal"
        records = [
            {"id": i, "question": "Q", "answer": work + "\n" + marker + " 42"}
            for i, marker in enumerate(["###", "####", "####"])
        ]
        self.assertEqual(marker_counts(records), {"###": 1, "####": 2})
        self.assertEqual(split_reference(records[1]["answer"]), (work, "####", "42"))

    def test_invalid_finals_and_misaligned_sources(self):
        for suffix in ("42", "##### 42", "####  "):
            with self.subTest(suffix=suffix), self.assertRaises(ValueError):
                split_reference("calcul\n" + suffix)
        ro = [{"id": 0, "answer": "calcul\n#### 5.600"}]
        for en in ([], [{"answer": "work\n#### 5,601"}]):
            with self.subTest(en=en), self.assertRaises(ValueError):
                list(cases(ro, en))
