import subprocess
import sys
import unittest
from pathlib import Path
from demo import review


class DemoTests(unittest.TestCase):
    def test_open_and_resolved(self):
        path = Path(__file__).resolve().parents[1] / "demo.py"
        for sample, expected_code, expected_text in (
            ("before", 1, "DEMO-001 | OPEN"),
            ("after", 0, "DEMO-001 | RESOLVED"),
        ):
            with self.subTest(sample=sample):
                run = subprocess.run(
                    [sys.executable, "-B", str(path), sample],
                    capture_output=True, text=True, check=False,
                )
                self.assertEqual(run.returncode, expected_code)
                self.assertIn(expected_text, run.stdout)
                self.assertIn("fixtures/" + sample + ".json", run.stdout)

    def test_invalid_not_marked_clean(self):
        for config in ({}, {"debug": "false"}, {"debug": 0}, [], None):
            with self.subTest(config=config), self.assertRaises(ValueError):
                review(config)
