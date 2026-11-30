# 2. How Claude Code works

Last reviewed: 2026-11-29

## The agentic loop

The official docs describe work as a cycle of three overlapping phases: gather context, take action, and verify results. You can interrupt at any point.

```text
your prompt
   |
   v
gather context  ->  take action  ->  verify  --+
   ^                                            |
   +-------------- not done yet ----------------+
   |
   v
answer and summary
```

Each pass through the loop uses tools. The documented built-in tool categories are file operations, search, execution (shell commands, tests, git), web access, and code intelligence (which needs plugins).

## What fills the context window

Everything the model can see in a session sits in one context window: the conversation, file contents it read, command output, your CLAUDE.md files, auto memory, loaded skills, and system instructions. The window fills as you work. Large command output and many file reads fill it fastest. [Lesson 6](06-context-management.md) covers what to do about that.

A new session starts with a fresh window. Sessions are saved locally, so you can resume one.

## Permission modes

Before an action runs, Claude Code checks what the current permission mode allows. The documented modes are:

| Mode | What it allows without asking | Good for |
|---|---|---|
| `default` (shown as Manual) | Reading and other actions that need no approval | Learning, unfamiliar code |
| `acceptEdits` | Also file edits and common filesystem commands such as `mkdir`, `mv`, `cp`, and `rm` | Iterating on a change you already approved |
| `plan` | Reading and proposing. Shell commands may run after classifier review or require your approval. | Exploring before editing |
| `auto` | A classifier reviews actions in the background and blocks risky ones | Longer tasks where you accept that safety is reduced, not guaranteed |
| `dontAsk` | Only pre-approved tools; everything else is denied | Scripted, non-interactive runs |
| `bypassPermissions` | Everything | Isolated containers or VMs only |

Press Shift+Tab to cycle modes in the terminal. Per the docs, recent versions start interactive sessions in `auto` mode where the account and model support it, so check the status bar before your first prompt. The docs state plainly that auto mode reduces prompts but does not guarantee safety. Deny rules in your settings still apply in every mode.

## Human oversight

You stay responsible for what the agent does. Three habits keep that real:

1. Read the plan before approving it.
2. Read the diff before committing it.
3. Never give an agent credentials or access you would not give a new colleague on day one.

## Example: one loop on the sample project

Prompt: "Why does BK-1004 owe 18.50?"

1. Gather: reads `data/loans.csv` and `loans/fees.py`.
2. Act: runs a one-line Python calculation to confirm.
3. Verify: compares the result with `tests/test_report.py`.
4. Answers: 76 days late, minus 2 grace days, times 25 cents.

No file changed, so `default` mode was enough.

## Practical takeaway

Know which mode you are in before every task, and pick the least permissive mode that lets the work finish.

## Official reference

- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- [Permission modes](https://code.claude.com/docs/en/permission-modes)
- [Configure permissions](https://code.claude.com/docs/en/permissions)
