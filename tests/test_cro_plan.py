import json
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import cro_plan as tp  # noqa: E402

AUDIT = json.loads((pathlib.Path(__file__).resolve().parents[1] / "audit.json").read_text())


class SampleSize(unittest.TestCase):
    def test_matches_published_calculator_range(self):
        # 10% -> 15%, 95% / 80%: public calculators give ~680-690 per arm.
        self.assertTrue(670 <= tp.sample_size_per_arm(0.10, 0.5) <= 700)

    def test_smaller_lift_needs_more_traffic(self):
        self.assertGreater(tp.sample_size_per_arm(0.03, 0.1), tp.sample_size_per_arm(0.03, 0.5))

    def test_rejects_impossible_inputs(self):
        with self.assertRaises(ValueError):
            tp.sample_size_per_arm(0.7, 0.5)


class Ranking(unittest.TestCase):
    def test_every_coframe_idea_is_planned_and_ranked(self):
        rows = tp.rank(AUDIT)
        self.assertEqual(len(rows), len(AUDIT["ideas_from_coframe"]))
        self.assertEqual([r["score"] for r in rows], sorted((r["score"] for r in rows), reverse=True))

    def test_missing_metric_is_an_error(self):
        bad = json.loads(json.dumps(AUDIT))
        del bad["plan"]["1"]["metric"]
        with self.assertRaises(ValueError):
            tp.rank(bad)

    def test_report_labels_the_split(self):
        text = tp.render(AUDIT, 0.03, 0.5)
        self.assertIn("From Coframe", text)
        self.assertIn("Added by me (not from Coframe)", text)
        self.assertIn("19/100", text)


if __name__ == "__main__":
    unittest.main()
