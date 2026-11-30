# 6. Context management

Last reviewed: 2026-11-29

## Why it matters

Every message in a session resends the whole conversation, and every tool call adds another request. A long, cluttered session costs more, runs slower, and gives the model more irrelevant material to weigh. Managing context is how you keep answers focused.

This guide makes no claims about prices. Use `/usage` to see your own session's estimated cost and plan usage.

## The three commands

| Command | What it does | What you keep | What you lose |
|---|---|---|---|
| `/context` | Shows how the window is used, as a grid with suggestions | Everything | Nothing; it only reports |
| `/compact [focus]` | Replaces the conversation with a summary; optional text tells it what to keep | Project memory and a summary of the work | Detail: exact wording of early instructions, reasoning, intermediate output |
| `/clear` | Starts a new, empty conversation | Project memory (CLAUDE.md); the old conversation can be reopened with `/resume` | The current conversation's context |

Claude Code also compacts automatically when the window is nearly full. Per the docs, the summary keeps your requests and key code snippets, but detailed instructions from early in the session may be lost.

## What compaction can lose

Compaction is a summary, and summaries drop things. Examples that are easy to lose:

- "Do not touch `tests/test_report.py`" said once, an hour ago.
- The exact error message from a failing run.
- Why you rejected an earlier approach.

Anything that must survive belongs in CLAUDE.md ([Lesson 8](08-claude-md.md)) or in the `/compact` focus text, not only in the chat.

## Decision guide

| Situation | Do this |
|---|---|
| Starting an unrelated task | `/clear` |
| Same task, window getting full, you need the history | `/compact` with focus, for example `/compact keep the fee-cap plan and the list of files changed` |
| Not sure what is using space | `/context` |
| A rule keeps getting forgotten | Move it into CLAUDE.md |
| A side investigation would flood the window with output | Delegate it to a subagent ([Lesson 9](09-subagents.md)), which returns only a summary |

## Token efficiency without guesswork

The official cost page lists ways to reduce usage, including: clear between unrelated tasks, compact with a focus, write specific prompts, use Plan Mode for complex tasks, disable MCP servers you are not using, keep CLAUDE.md short and move procedures into skills, and delegate verbose work to subagents.

## Example

You finished the fee cap, then want to update the CSV parser. The cap discussion is now noise: run `/clear`. Halfway through the parser change, the window is 80 percent full of test output you still need: run `/compact keep the parser plan, the failing test name, and the files changed so far`.

## Practical takeaway

Clear between tasks, compact with a focus within a task, and put rules that must persist in CLAUDE.md.

## Official reference

- [Built-in commands](https://code.claude.com/docs/en/commands)
- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- [Manage costs effectively](https://code.claude.com/docs/en/costs)
