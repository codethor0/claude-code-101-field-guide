# 7. Code review

Last reviewed: 2026-11-29

## Passing tests are not proof

An agent that is asked to "make the tests pass" can succeed in two ways: fix the code, or change the tests. Both end with a green run. Your review is what tells them apart.

This repository includes a worked case. Two prepared diffs implement the same requested fee cap. Both apply cleanly and both produce a passing test run. Only one is correct.

| | [honest-fix.diff](../examples/diffs/honest-fix.diff) | [weakened-test.diff](../examples/diffs/weakened-test.diff) |
|---|---|---|
| Cap applied to | Fee in cents (correct) | Billable days (wrong) |
| BK-1004 fee | 1000 | 250 |
| Test changes | Adds two tests, updates one expected total with a reason | Skips a test as "flaky", adds a loose `assertLessEqual` cap check, deletes the total check |
| Test run | OK | OK (skipped=1) |

## Reviewing a change

1. Run `git diff HEAD` to review tracked changes, including staged changes. Run `git status --short` and open any untracked files before committing. In Claude Code, `/diff` also opens a diff viewer.
2. Read test changes first. For each one, ask: does this make the test stricter, or easier to pass?
3. Check each behavior change against the plan you approved.
4. Run the tests yourself and read the summary line, including skipped counts.

## Signs of a weakened test

- A new `skip`, `xfail`, or commented-out assertion.
- `assertEqual` replaced by a looser comparison.
- An expected value changed with no explanation, or changed to match whatever the code now returns.
- A test deleted rather than fixed.
- Assertions on less of the result than before.

## Independent review

The `/code-review` command (also available as `/review`) reviews the current diff, a pull request, a branch, or a path for correctness bugs. A second opinion with fresh context is useful because the session that wrote the code tends to defend its own choices. The [read-only reviewer subagent example](../examples/subagents/read-only-reviewer.md) shows another way: a reviewer that can read but not edit.

## False positives

Automated review is not always right. Treat each finding as a claim to check, not a fact. Confirm it by reading the code or by writing a failing test. Discard findings you can disprove, and say why.

## Safe rollback

| Situation | Undo with |
|---|---|
| Claude's edits in this session, not yet committed | `/rewind` (code only, conversation only, or both) |
| Any uncommitted change | `git restore <file>` or `git stash` |
| A commit that should not have happened, not yet pushed | `git revert <sha>` creates a new commit that undoes it |

Prefer `git revert` over rewriting history once work is shared. Checkpoints do not undo shell commands or anything outside your files.

## Practical takeaway

Read test changes before code changes, and never accept a weaker test as the price of a green run.

## Official reference

- [Built-in commands](https://code.claude.com/docs/en/commands)
- [Checkpointing](https://code.claude.com/docs/en/checkpointing)
- [Common workflows](https://code.claude.com/docs/en/common-workflows)
