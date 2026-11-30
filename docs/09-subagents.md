# 9. Subagents

Last reviewed: 2026-11-29

## What a subagent is

A subagent is a separate helper that Claude Code can hand a task to. Each subagent runs in its own context window, with its own instructions, its own tool access, and its own permissions. It does the work and returns a summary. The main conversation sees the summary, not every file the helper read.

That separation is the point: a search across 200 files can happen in a subagent without filling your main window.

## Built-in and custom subagents

The docs list built-in subagents including Explore (fast, read-only search), Plan (read-only research during Plan Mode), and a general-purpose agent. You can define your own:

| Scope | Location |
|---|---|
| Project | `.claude/agents/<name>.md` |
| User | `~/.claude/agents/<name>.md` |

A definition is a Markdown file with YAML frontmatter. Only `name` and `description` are required. The body becomes the subagent's instructions.

## Restricting tools

The `tools` field is an allowlist. If you omit it, the subagent inherits the tools available to the main session, which is usually more than it needs. A reviewer that should never change code gets read and search tools only:

```yaml
---
name: read-only-reviewer
description: Reviews a diff for correctness and weakened tests without changing files.
tools: Read, Grep, Glob
---
```

The full example is in [examples/subagents/read-only-reviewer.md](../examples/subagents/read-only-reviewer.md). `disallowedTools` works the other way, as a denylist.

## When to use one

| Use a subagent when | Do not, when |
|---|---|
| The task reads a lot but the answer is short | The task needs the full conversation history |
| You want an independent view, such as a review | A single quick lookup is enough |
| Different steps need different tool access | You want the reasoning visible in your main window |

Each subagent carries its own context, so running several at once uses more tokens in total even as it keeps your main window clean.

## Managing them

Running `/agents` points you to the agent folders, and you can ask Claude to create or edit a subagent for you. Check the result: confirm the `tools` line says what you expect.

## Practical takeaway

Give a subagent one job and the fewest tools that job needs, and read its summary as a report to verify, not as a verdict.

## Official reference

- [Subagents](https://code.claude.com/docs/en/sub-agents)
- [Features overview](https://code.claude.com/docs/en/features-overview)
