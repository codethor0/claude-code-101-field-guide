# Sample repository: library loans

Last reviewed: 2026-11-29

A tiny, synthetic Python project used by every exercise in this guide. It calculates late fees for an invented library. It uses only the Python standard library.

## Layout

| Path | Purpose |
|---|---|
| `loans/fees.py` | Late-fee rules: a grace period, then a daily fee in cents |
| `loans/report.py` | Reads a CSV of returned items and totals the fees |
| `data/loans.csv` | Four invented loan records |
| `tests/` | Unit tests for both modules |

## Run the tests

From this folder:

```sh
python3 -m unittest -v
```

Seven tests should pass.

## Planned change used in the exercises

The library wants a cap: no single item should owe more than 1000 cents (10.00). Exercises 2 and 3 plan and implement that change. Exercise 4 reviews two prepared versions of it in [examples/diffs](../diffs/).

## Rules for learners

Work on a copy of this folder, not on the original, so you can always compare against the starting point. Step 4 of the [README quick start](../../README.md#quick-start-for-a-complete-beginner) makes the copy in `~/cc101-practice` and commits a baseline. The commit gives you a clean starting point for `git diff` and for undoing a change.
