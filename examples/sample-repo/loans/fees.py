"""Late-fee rules for the synthetic Maple Street Library.

All amounts are integer cents to avoid floating point rounding.
"""

from datetime import date

DAILY_FEE_CENTS = 25
GRACE_DAYS = 2


def days_late(due: date, returned: date) -> int:
    """Return how many days after the due date an item came back (never negative)."""
    return max(0, (returned - due).days)


def late_fee_cents(due: date, returned: date) -> int:
    """Return the late fee in cents.

    The first GRACE_DAYS late days are free. Each later day costs DAILY_FEE_CENTS.
    """
    billable = days_late(due, returned) - GRACE_DAYS
    return max(0, billable) * DAILY_FEE_CENTS
