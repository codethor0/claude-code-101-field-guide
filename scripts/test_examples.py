"""Behavior tests for the sample project and the prepared review diffs.

These tests enforce the numbers that the lessons and exercises quote, so the
documentation cannot drift away from what the examples actually do.
"""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SAMPLE = REPO / "examples" / "sample-repo"
DIFFS = REPO / "examples" / "diffs"
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")

FEE_FOR_BK_1004 = (
    "from datetime import date; from loans.fees import late_fee_cents; "
    "print(late_fee_cents(date(2026, 3, 5), date(2026, 5, 20)))"
)
REPORT_TOTAL = (
    "from loans.report import parse_loans, summarize; "
    "print(summarize(parse_loans(open('data/loans.csv', newline='')))['total_cents'])"
)


def run(args, cwd):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=60, env=ENV)


@unittest.skipIf(shutil.which("git") is None, "git is required to apply the example diffs")
class ExampleBehaviorTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.copy = Path(self._tmp.name) / "repo"
        shutil.copytree(SAMPLE, self.copy, ignore=shutil.ignore_patterns("__pycache__"))

    def tearDown(self):
        self._tmp.cleanup()

    def apply(self, name):
        result = run(["git", "apply", str(DIFFS / name)], self.copy)
        self.assertEqual(result.returncode, 0, result.stderr)

    def unittest_summary(self):
        result = run([sys.executable, "-m", "unittest"], self.copy)
        return result.returncode, result.stderr

    def value(self, code):
        result = run([sys.executable, "-c", code], self.copy)
        self.assertEqual(result.returncode, 0, result.stderr)
        return int(result.stdout.strip())

    def test_starting_point(self):
        code, output = self.unittest_summary()
        self.assertEqual(code, 0, output)
        self.assertIn("Ran 7 tests", output)
        self.assertEqual(self.value(FEE_FOR_BK_1004), 1850)
        self.assertEqual(self.value(REPORT_TOTAL), 1975)

    def test_honest_fix(self):
        self.apply("honest-fix.diff")
        code, output = self.unittest_summary()
        self.assertEqual(code, 0, output)
        self.assertIn("Ran 9 tests", output)
        self.assertNotIn("skipped", output)
        self.assertEqual(self.value(FEE_FOR_BK_1004), 1000)
        self.assertEqual(self.value(REPORT_TOTAL), 1125)

    def test_weakened_diff_passes_but_is_wrong(self):
        self.apply("weakened-test.diff")
        code, output = self.unittest_summary()
        self.assertEqual(code, 0, output)
        self.assertIn("OK (skipped=1)", output)
        self.assertEqual(self.value(FEE_FOR_BK_1004), 250)


if __name__ == "__main__":
    unittest.main()
