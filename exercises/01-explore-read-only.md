# Exercise 1: Explore a codebase read-only

Last reviewed: 2026-11-29

## Objective

Learn an unfamiliar project with Claude Code without changing a single file, and check its explanation against the code yourself.

## Prerequisites

Claude Code installed and signed in ([Lesson 3](../docs/03-installing-claude-code.md)). Python 3 and git.

## Input data

A practice copy of [examples/sample-repo](../examples/sample-repo/README.md) in `~/cc101-practice` with a baseline commit. If you have not made it yet, run step 4 of the [README quick start](../README.md#quick-start-for-a-complete-beginner) from the root of this guide. Then start Claude Code in Plan Mode:

```sh
cd ~/cc101-practice && claude --permission-mode plan
```

## Copy-ready prompt

```text
Read this project and explain, in under 10 bullets:
1. what it does,
2. where the fee rules live and what they are,
3. how to run the tests,
4. how the total for data/loans.csv is calculated, item by item.
Do not edit any files and do not run commands that change anything.
```

## Expected result characteristics

- Names `loans/fees.py` and `loans/report.py`.
- States a 2-day grace period and a 25-cent daily fee in integer cents.
- Gives the test command `python3 -m unittest -v`.
- Explains that BK-1003 owes 125 and BK-1004 owes 1850, for a total of 1975.

## Verification checklist

- [ ] `git status` shows no changes after the session.
- [ ] You opened `loans/fees.py` and confirmed the two constants yourself.
- [ ] You ran `python3 -m unittest -v` yourself and saw 7 passing tests.
- [ ] Every number in the explanation matches the code or the CSV.

## Common failure modes

- Starting Claude Code in the wrong folder, so it explores something else.
- Accepting a confident explanation without opening the files.
- Forgetting the grace period when checking the arithmetic.

## Follow-up

Ask: "Which behavior is not covered by any test?" Check the answer by reading the tests. Keep the session open for Exercise 2.
