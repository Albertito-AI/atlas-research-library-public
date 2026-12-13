import unittest

from domain import EXAMPLE, analyse


class TestEvidence(unittest.TestCase):
    def test_match_does_not_establish_review(self):
        result = analyse(EXAMPLE)
        self.assertEqual(result["comparison"], "match")
        self.assertIn("review", result["issues"][0])

    def test_exact_line_endings(self):
        result = analyse(dict(EXAMPLE, status="integrity-checked", text="abc\n"))
        self.assertEqual(result["comparison"], "mismatch")
        self.assertIn("line endings", result["next"])

    def test_link_only(self):
        source = {"location": "external", "rights_basis": "link-only", "status": "reference"}
        self.assertFalse(analyse(source)["issues"])
        self.assertEqual(len(analyse(dict(source, location="local"))["issues"]), 2)
        self.assertEqual(len(analyse(dict(source, status="integrity-checked"))["issues"]), 1)

    def test_no_measurement(self):
        data = {k: v for k, v in EXAMPLE.items() if k != "text"}
        self.assertEqual(analyse(data)["comparison"], "unmeasured")
        with self.assertRaises(ValueError):
            analyse(dict(EXAMPLE, sha256="x" * 64))
