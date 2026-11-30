# Exercise 5: Make context management decisions

Last reviewed: 2026-11-29

## Objective

Decide when to use `/context`, `/compact`, or `/clear`, and predict what compaction would lose.

## Prerequisites

[Lesson 6](../docs/06-context-management.md). Claude Code is optional: you can answer on paper, then check in a session.

## Input data

Six synthetic moments from one working day on the sample project:

1. You finished and committed the fee cap. Next: rename a CSV column.
2. The CSV change is half done; the window is mostly test output you still need.
3. Claude keeps forgetting "integer cents only", which you said once early on.
4. Answers feel slow and you do not know why.
5. You want a 200-file search for every date parser in a large monorepo.
6. You are about to compact and must keep the name of a failing test.

## Copy-ready prompt

If you use Claude Code, for moment 2:

```text
/compact keep the CSV column rename plan, the failing test name, and the list of files changed so far
```

## Expected result characteristics

| Moment | Best choice |
|---|---|
| 1 | `/clear` |
| 2 | `/compact` with a focus |
| 3 | Add the rule to CLAUDE.md |
| 4 | `/context` first, then decide |
| 5 | A subagent, so only the summary returns |
| 6 | Put the test name in the `/compact` focus text |

## Verification checklist

- [ ] For each moment, you wrote what would be kept and what could be lost.
- [ ] You did not choose `/clear` where the history was still needed.
- [ ] You moved at least one rule out of the chat and into CLAUDE.md.

## Common failure modes

- Compacting without a focus and losing the one detail that mattered.
- Using one session for a whole day of unrelated tasks.
- Assuming compaction keeps every instruction verbatim.

## Follow-up

In a real session, run `/context` before and after `/compact` and note the difference.
