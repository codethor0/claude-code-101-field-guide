# 4. Your first prompt

Last reviewed: 2026-11-29

## Start read-only

Use the synthetic practice copy for your first session. Start in Plan Mode and ask questions before approving edits. Keep permission bypass disabled and review any shell commands that ask for approval.

```sh
claude --permission-mode plan
```

## What makes a prompt work

| Part | Weak | Strong |
|---|---|---|
| Goal | "Fix fees" | "Late fees should never exceed 1000 cents per item" |
| Scope | (none) | "Only `loans/fees.py` and its tests" |
| Constraints | (none) | "Standard library only. Do not change other tests." |
| Done means | (none) | "All tests pass and a new test covers the cap" |

Specific prompts also use fewer tokens, because the agent spends less effort guessing.

## Choosing a mode for the task

| Task | Mode |
|---|---|
| Understand the code | `default` or `plan` |
| Design a change | `plan` |
| Apply an approved one-file change | `default`, approving each edit |
| Apply many small edits you already reviewed in a plan | `acceptEdits` |
| Long task, sandboxed environment, you accept reduced guarantees | `auto` |

Leave `bypassPermissions` for disposable, isolated environments.

## Steering while it works

- Press Esc to stop the current response. Finished work is kept.
- Type a correction and press Enter to queue it.
- Press Esc twice on an empty prompt, or run `/rewind`, to restore an earlier checkpoint.

Checkpoints track edits made by Claude's file-editing tools. They do not undo shell side effects, remote actions, or changes made outside Claude Code, and they are not a replacement for git. Commit a baseline before you start.

## Example: a first exploration prompt

```text
Read this project and explain, in under 10 bullets:
what it does, where the fee rules live, how to run the tests,
and anything that looks inconsistent between the code and the tests.
Do not edit any files.
```

A good answer names `loans/fees.py`, the grace period of 2 days, the 25-cent daily fee, the command `python3 -m unittest -v`, and reports no inconsistency.

## Practical takeaway

State the goal, the scope, the constraints, and what "done" means. Start without edit permission until you trust the plan.

## Official reference

- [Quickstart](https://code.claude.com/docs/en/quickstart)
- [Interactive mode](https://code.claude.com/docs/en/interactive-mode)
- [Checkpointing](https://code.claude.com/docs/en/checkpointing)
