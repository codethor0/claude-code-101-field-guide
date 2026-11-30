# Exercises

Last reviewed: 2026-11-29

Eight original exercises that build on one synthetic project, [examples/sample-repo](../examples/sample-repo/README.md). Do them in order: each one starts where the previous one ended.

Each exercise has an objective, prerequisites, input data, a copy-ready prompt, expected result characteristics, a verification checklist, common failure modes, and a follow-up. Generated output varies between runs, so the exercises describe what to look for, not exact text.

| # | Exercise | Lesson | Needs Claude Code |
|---|---|---|---|
| 1 | [Explore a codebase read-only](01-explore-read-only.md) | [4](../docs/04-your-first-prompt.md) | Yes |
| 2 | [Plan before editing](02-plan-before-editing.md) | [5](../docs/05-explore-plan-code-commit.md) | Yes |
| 3 | [Make a minimal change and test it](03-minimal-change-and-test.md) | [5](../docs/05-explore-plan-code-commit.md) | Yes |
| 4 | [Review diffs and catch weakened tests](04-review-diff-weakened-tests.md) | [7](../docs/07-code-review.md) | No, offline |
| 5 | [Make context management decisions](05-context-decisions.md) | [6](../docs/06-context-management.md) | Optional |
| 6 | [Write a CLAUDE.md](06-write-claude-md.md) | [8](../docs/08-claude-md.md) | Optional |
| 7 | [Design a read-only subagent and a skill](07-read-only-subagent-and-skill.md) | [9](../docs/09-subagents.md), [10](../docs/10-skills.md) | Yes |
| 8 | [Compare MCP and hook configurations](08-compare-mcp-and-hooks.md) | [11](../docs/11-mcp.md), [12](../docs/12-hooks.md) | No, offline |

"Needs Claude Code" means a supported paid plan or Console account (see [Lesson 1](../docs/01-what-is-claude-code.md#who-can-use-it)). Offline exercises need only Python 3 and git.

## Safety rules for every exercise

- Work on a copy of the sample project, never on a real codebase. Step 4 of the [README quick start](../README.md#quick-start-for-a-complete-beginner) creates it in `~/cc101-practice`.
- Choose the permission mode when you start a session: `claude --permission-mode plan` to explore, `claude --permission-mode default` to approve each edit. Recent versions can start in `auto` mode, which does not ask before each edit.
- Commit a baseline before you start so you can always compare and undo.
- Never use real credentials, personal data, or production systems.
- Nothing in this repository activates itself when cloned. Every configuration example is inert until you copy and rename it yourself, in your practice copy.
