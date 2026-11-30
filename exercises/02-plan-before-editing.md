# Exercise 2: Plan before editing

Last reviewed: 2026-11-29

## Objective

Use Plan Mode to design a small feature, and judge the plan before any file changes.

## Prerequisites

Exercise 1 completed in `~/cc101-practice`, still in Plan Mode.

## Input data

The requested feature: "No single item may owe more than 1000 cents."

## Copy-ready prompt

```text
Plan this change, but do not edit anything yet:
no single item may owe more than 1000 cents in late fees.
List every file you would change, the exact new constant,
the tests you would add (one where the uncapped fee is above the cap, one just below it),
and any existing test whose expected value must change, with the reason.
```

## Expected result characteristics

- Adds a constant such as `MAX_FEE_CENTS = 1000` in `loans/fees.py`.
- Applies the cap to the fee in cents, after the grace period and daily rate.
- Adds a test where the uncapped fee would exceed 1000 and one just below the cap.
- Says the report total for the sample CSV changes from 1975 to 1125, because BK-1004 drops from 1850 to 1000.

## Verification checklist

- [ ] The plan caps cents, not days. Capping days at 40 would also give 1000 here by coincidence, but it is a different rule.
- [ ] Every changed expected value comes with a reason you can check by hand.
- [ ] No file changed yet: `git status` is clean.
- [ ] You could explain the plan to a colleague without reading it aloud.

## Common failure modes

- Approving a plan that only says "update tests" without naming values.
- A plan that edits the CSV data instead of the rule.
- A plan that removes the report test instead of updating it.

## Follow-up

Ask for one alternative design (for example, a cap per borrower instead of per item) and compare the two. Do not approve either yet.
