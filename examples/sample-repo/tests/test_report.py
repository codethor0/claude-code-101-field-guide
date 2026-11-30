import unittest
from pathlib import Path

from loans.report import parse_loans, summarize

DATA = Path(__file__).resolve().parent.parent / "data" / "loans.csv"


class ReportTest(unittest.TestCase):
    def test_parses_sample_file(self):
        with DATA.open(newline="") as handle:
            loans = parse_loans(handle)
        self.assertEqual([loan["item_id"] for loan in loans], ["BK-1001", "BK-1002", "BK-1003", "BK-1004"])

    def test_summary_of_sample_file(self):
        with DATA.open(newline="") as handle:
            summary = summarize(parse_loans(handle))
        # BK-1003: 7 days late -> 125. BK-1004: 76 days late -> 74 billable days -> 1850.
        self.assertEqual(summary, {"total_cents": 1975, "owing": ["BK-1003", "BK-1004"]})


if __name__ == "__main__":
    unittest.main()
