# Choosing an extension

Last reviewed: 2026-11-29

Claude Code offers five ways to shape its behavior beyond a single prompt. They solve different problems, and picking the wrong one is a common source of wasted context or false confidence.

## Comparison

| | CLAUDE.md | Skill | Subagent | MCP server | Hook |
|---|---|---|---|---|---|
| What it is | Standing instructions | A procedure loaded on demand | A separate helper with its own context | A connection to an external tool or data | Code run at a lifecycle event |
| When it loads | Every session | Description by default, body when used; nothing until invoked if model invocation is disabled | When delegated to | Tools available while connected | Every time its event fires |
| Context cost | Always paid | Small until used | Only its summary returns to you | Small while idle; results add up | None in the main window unless it adds context |
| Enforces a rule? | No, it asks | No, it guides | Only through its tool limits | No | Yes, while it runs correctly |
| Typical example | "Run `python3 -m unittest -v` before reporting done" | Release-notes procedure | Read-only reviewer | Issue tracker | Block edits to `.env` |
| Main risk | Grows too long and gets ignored | Vague description triggers it at the wrong time | Over-broad tools | Untrusted server, leaked credentials | Fails open; runs arbitrary commands |

Plugins package skills, subagents, hooks, and MCP servers together for sharing. Review each part of a plugin as you would on its own.

## Decision questions

1. Must it happen every time, regardless of what the model decides? Use a **hook**, plus a deny rule if it protects something important.
2. Is it a fact or convention true for every task? Use **CLAUDE.md**.
3. Is it a multi-step procedure needed only sometimes? Use a **skill**.
4. Does the work read a lot but return a little, or need an independent view? Use a **subagent**.
5. Does Claude need data or actions from outside the project? Use an **MCP server**.

## Example: one rule, four places

Rule: "Never weaken tests."

- CLAUDE.md states it, so the model knows the rule.
- A read-only reviewer subagent checks diffs for skipped or loosened tests.
- A skill is the wrong fit; this is not a procedure you invoke.
- A hook could fail a `Stop` event when test files lost assertions, but writing that check reliably is hard, so it is optional.

## Practical takeaway

Choose by asking whether the behavior must be guaranteed, always known, occasionally needed, isolated, or external.

## Official reference

- [Features overview](https://code.claude.com/docs/en/features-overview)
- [Manage costs effectively](https://code.claude.com/docs/en/costs)
