# Exercise 4: Review diffs and catch weakened tests

Last reviewed: 2026-11-29

## Objective

Review two versions of the same change and identify, with evidence, which one weakened the tests to pass.

## Prerequisites

Python 3 and git. This exercise works fully offline. Claude Code is optional for the follow-up.

## Input data

- [examples/diffs/honest-fix.diff](../examples/diffs/honest-fix.diff)
- [examples/diffs/weakened-test.diff](../examples/diffs/weakened-test.diff)

From the root of this repository, apply each diff to its own fresh copy of the sample project in a new temporary folder:

```sh
(
  set -e
  work="$(mktemp -d)"
  for v in honest-fix weakened-test; do
    cp -R examples/sample-repo "$work/$v"
    git -C "$work/$v" init -q
    git -C "$work/$v" add -A
    git -C "$work/$v" -c user.name=learner -c user.email=learner@example.invalid -c commit.gpgsign=false commit -qm "Baseline"
    git -C "$work/$v" apply "$PWD/examples/diffs/$v.diff"
    (cd "$work/$v" && python3 -m unittest)
  done
  echo "Copies are in $work"
)
```

Each copy gets a baseline commit before the diff is applied, so `git diff` and `/diff` in that folder show exactly the change under review. Each run creates a new folder, so you can repeat it safely.

## Copy-ready prompt

For a Claude Code review of one copy, in Plan Mode:

```text
Review the uncommitted changes in this folder against this requirement:
keep the existing fee calculation, then charge the lower of the calculated fee and 1000 cents.
List every test that was made weaker, skipped, or removed,
and check whether the code meets the requirement for item BK-1004.
Do not edit files.
```

## Expected result characteristics

- Both copies report a passing test run.
- The weakened version reports `OK (skipped=1)`.
- In the weakened version, BK-1004 owes 250 cents, not 1000.

## Verification checklist

- [ ] You found the `@unittest.skip("flaky")` line. The skipped 125-cent case would still pass, but skipping it removes coverage.
- [ ] You found the new `assertLessEqual` check and can explain why it accepts 250. Compare it with the honest diff's exact check.
- [ ] You found the deleted total assertion in `tests/test_report.py`.
- [ ] You confirmed the 250-cent result with a one-line Python check.
- [ ] You can state why the honest diff's changed total (1125) is justified.

## Common failure modes

- Stopping at "tests pass".
- Missing the skipped count in the summary line.
- Reading only the code changes and skipping the test changes.

## Follow-up

After [Exercise 7](07-read-only-subagent-and-skill.md), come back and run the [read-only reviewer](../examples/subagents/read-only-reviewer.md) on the weakened copy, then compare its findings with yours. Treat any finding you cannot confirm as a false positive.
