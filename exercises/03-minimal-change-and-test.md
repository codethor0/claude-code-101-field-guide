# Exercise 3: Make a minimal change and test it

Last reviewed: 2026-11-29

## Objective

Let Claude Code implement the approved plan, then confirm the change is minimal, tested, and correct.

## Prerequisites

The plan from Exercise 2.

## Input data

`~/cc101-practice` with a clean baseline commit.

## Copy-ready prompt

Approve the plan, choosing to review edits manually, then:

```text
Implement the approved plan. Change only loans/fees.py and the tests.
Run python3 -m unittest -v and show me the full summary line.
Do not commit.
```

## Expected result characteristics

- `loans/fees.py` gains one constant, one docstring line, and one changed return line.
- Two new tests in `tests/test_fees.py`; one expected total in `tests/test_report.py` changes from 1975 to 1125 with a comment.
- The test run reports 9 tests, all passing, none skipped.

## Verification checklist

- [ ] `git diff --stat` lists only `loans/fees.py`, `tests/test_fees.py`, and `tests/test_report.py`.
- [ ] No test was skipped, deleted, or loosened.
- [ ] You ran the tests yourself and saw the same result.
- [ ] Compare with [examples/diffs/honest-fix.diff](../examples/diffs/honest-fix.diff); differences in wording are fine, differences in behavior are not.

## Common failure modes

- Reformatting unrelated lines, which hides the real change in noise.
- Running tests only through Claude and not checking the output yourself.
- Committing before reviewing.

## Follow-up

Run `/diff` and then `/rewind` to restore the code to before the change, and confirm `git status` is clean. Then reapply the change and commit it with a clear message.
