import unittest
from datetime import date

from loans.fees import days_late, late_fee_cents


class DaysLateTest(unittest.TestCase):
    def test_early_return_is_not_late(self):
        self.assertEqual(days_late(date(2026, 3, 2), date(2026, 3, 1)), 0)

    def test_counts_calendar_days(self):
        self.assertEqual(days_late(date(2026, 3, 2), date(2026, 3, 9)), 7)


class LateFeeTest(unittest.TestCase):
    def test_on_time_is_free(self):
        self.assertEqual(late_fee_cents(date(2026, 3, 2), date(2026, 3, 2)), 0)

    def test_grace_period_is_free(self):
        self.assertEqual(late_fee_cents(date(2026, 3, 2), date(2026, 3, 4)), 0)

    def test_charges_after_grace_period(self):
        # 7 days late, 2 free days, 5 billable days at 25 cents.
        self.assertEqual(late_fee_cents(date(2026, 3, 2), date(2026, 3, 9)), 125)


if __name__ == "__main__":
    unittest.main()
