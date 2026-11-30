"""Summarize a CSV of returned loans."""

import csv
from datetime import date

from loans.fees import late_fee_cents


def parse_loans(lines):
    """Parse CSV lines with columns item_id, due, returned (ISO dates)."""
    rows = []
    for row in csv.DictReader(lines):
        rows.append(
            {
                "item_id": row["item_id"],
                "due": date.fromisoformat(row["due"]),
                "returned": date.fromisoformat(row["returned"]),
            }
        )
    return rows


def summarize(loans):
    """Return total fees in cents and the ids of items that owe a fee."""
    total = 0
    owing = []
    for loan in loans:
        fee = late_fee_cents(loan["due"], loan["returned"])
        if fee:
            total += fee
            owing.append(loan["item_id"])
    return {"total_cents": total, "owing": owing}
