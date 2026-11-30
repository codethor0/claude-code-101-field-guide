# Sources and verification

Last reviewed: 2026-11-29

## Method

1. Each product claim in `docs/` was checked against the official Claude Code documentation on the review date.
2. Claims are paraphrased. No text was copied from Claude Academy lessons, quizzes, or media.
3. Claims that could not be confirmed were left out or are labeled as such below.
4. Version-specific behavior is stated with the version the documentation gave.

## Verified claims

| Claim | Where used | Source |
|---|---|---|
| Surfaces: terminal, VS Code, JetBrains, desktop app, web; CI via GitHub Actions or GitLab | Lesson 1 | [Overview](https://code.claude.com/docs/en/overview) |
| Eligible account types; free Claude.ai plan excluded | Lesson 1 | [Setup](https://code.claude.com/docs/en/setup) |
| Agentic loop: gather context, take action, verify; tool categories; what fills the context window | Lesson 2 | [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works) |
| Six permission modes, Shift+Tab cycling, auto mode does not guarantee safety, deny rules apply in every mode | Lessons 2, 4 | [Permission modes](https://code.claude.com/docs/en/permission-modes) |
| Recent versions start interactive sessions in auto mode | Lesson 2 | [Permission modes](https://code.claude.com/docs/en/permission-modes) (v2.1.283 per the page) |
| System requirements and install methods; npm needs Node.js 22+ and no sudo; Git for Windows recommendation | Lesson 3 | [Setup](https://code.claude.com/docs/en/setup) |
| `claude --version` and `claude doctor` | Lesson 3 | [Setup](https://code.claude.com/docs/en/setup) |
| Esc stops a response; queued corrections | Lesson 4 | [Interactive mode](https://code.claude.com/docs/en/interactive-mode) |
| Checkpoint scope and limits; `/rewind` options | Lessons 4, 7 | [Checkpointing](https://code.claude.com/docs/en/checkpointing) |
| Plan Mode entry points; Ctrl+G opens the plan | Lesson 5 | [Permission modes](https://code.claude.com/docs/en/permission-modes), [Common workflows](https://code.claude.com/docs/en/common-workflows) |
| `/context`, `/compact [instructions]`, `/clear`, `/resume`, `/diff`, `/code-review` and `/review`, `/init`, `/memory`, `/agents`, `/mcp`, `/hooks`, `/usage` | Lessons 6 to 12 | [Built-in commands](https://code.claude.com/docs/en/commands) |
| Auto-compaction may lose detailed early instructions | Lesson 6 | [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works) |
| Ways to reduce token usage | Lesson 6 | [Costs](https://code.claude.com/docs/en/costs) |
| CLAUDE.md locations, load order, imports, under 200 lines, context not enforcement, `.claude/rules/` | Lesson 8 | [Memory](https://code.claude.com/docs/en/memory) |
| Subagent locations, own context, required fields, `tools` allowlist, built-in Explore and Plan | Lesson 9 | [Subagents](https://code.claude.com/docs/en/sub-agents) |
| Skill locations, `/skill-name`, body loads on use, `disable-model-invocation`, commands merged into skills | Lesson 10 | [Skills](https://code.claude.com/docs/en/skills), [Features overview](https://code.claude.com/docs/en/features-overview) |
| MCP transports (HTTP recommended, SSE deprecated), scopes and precedence, project approval, `${VAR}` expansion, `claude mcp add/list/get/remove`, prompt injection warning, tool search | Lesson 11 | [MCP](https://code.claude.com/docs/en/mcp), [Features overview](https://code.claude.com/docs/en/features-overview) |
| Hook locations, matcher syntax, JSON on stdin, `tool_input.file_path`, exit codes 0 and 2, other codes non-blocking, parallel execution, `$CLAUDE_PROJECT_DIR`, default 600-second timeout | Lesson 12 | [Hooks](https://code.claude.com/docs/en/hooks), [Hooks guide](https://code.claude.com/docs/en/hooks-guide) |
| Failed or timed-out `PreToolUse` hooks do not block unless `onFailure` is `"block"` (v2.1.295+) | Lesson 12 | [Hooks](https://code.claude.com/docs/en/hooks) |
| Settings files are reloaded when edited | Lesson 12 | [Settings](https://code.claude.com/docs/en/settings) |
| Permission rule syntax: `Read(./.env)` matches from the current directory only, `**/` patterns match at any depth, Edit rules cover the file-editing tools, and the space form for Bash prefixes | Lesson 12, examples | [Permissions](https://code.claude.com/docs/en/permissions) |
| Comparison of CLAUDE.md, skills, subagents, MCP, hooks, plugins | Choosing an extension | [Features overview](https://code.claude.com/docs/en/features-overview) |

## Not confirmed, or deliberately left out

| Topic | Status |
|---|---|
| "Explore, Plan, Code, Commit" as an official named workflow | Not found as a single named workflow. The docs advise exploring first and planning before editing. Lesson 5 presents the four steps as this guide's grouping. |
| A dedicated security warning section for hooks | Not read in full. Lesson 12's advice to review hook scripts is this guide's own guidance. |
| Prices and plan limits | Left out on purpose. They change often; see the official pricing page. |
| Exact auto-mode model and version requirements | Left out. They vary by provider and version; see [Permission modes](https://code.claude.com/docs/en/permission-modes). |

## Link review

All links in the tables above were opened on 2026-11-29. An HTTP 200 response shows that a page exists, not that this guide matches it. Re-check the content, not only the link, at each review.
