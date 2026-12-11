import unittest
from demo import analyze


class AnalyzeTest(unittest.TestCase):
    def test_missing_not_disagreement(self):
        rows = [{"id": "x", "answers": {"en": "yes", "de": "no"}}, {"id": "y", "answers": {"en": "yes"}}]
        out = analyze({"baseline_locale": "en", "locales": ["de"], "cases": rows})["de"]
        self.assertEqual((out["compared"], out["disagreements"], out["missing_locale"]), (1, ["x"], ["y"]))

    def test_empty_overlap(self):
        self.assertIsNone(analyze({"baseline_locale": "en", "locales": ["de"], "cases": []})["de"]["agreement"])

    def test_duplicate_case(self):
        with self.assertRaises(ValueError):
            analyze({"baseline_locale": "en", "locales": ["de"], "cases": [{"id": "x"}] * 2})
