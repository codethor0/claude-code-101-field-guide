# Changelog

Notable changes to this repository. Dates are ISO 8601.

## Unreleased

### Added

- Twelve lessons in `docs/` matching the Claude Code 101 topics, plus a guide to choosing between CLAUDE.md, skills, subagents, MCP, and hooks, and a troubleshooting page.
- Eight original exercises in `exercises/` built on one synthetic sample project.
- `examples/sample-repo`, a small standard-library Python project with tests, and two prepared diffs for the code-review exercise.
- Inert examples of CLAUDE.md files, a read-only subagent, a skill, an MCP configuration, and a tested `PreToolUse` hook.
- Official links and a verification log in `resources/`.
- `scripts/validate.py` with unit tests, and a read-only GitHub Actions workflow.
- MIT license for code, CC BY 4.0 for written content, and a notice describing scope.

### Fixed

- The quick start now says to clone the guide first, and its copy step is safe to run twice.
- Exercise 4 commits a baseline in each copy, so `git diff` and `/diff` show the change under review.
- Exercise 7 installs its examples in the practice copy only and no longer contains a literal shell placeholder.
- Exercises 6 and 7 start sessions in an explicit permission mode and no longer assume a particular last commit.
- Lesson 2 lists `rm` among the commands `acceptEdits` approves; Lesson 12 explains the `.env` deny patterns correctly.
- CONTRIBUTING and MAINTENANCE list all four check commands that CI runs.
- Practice setup stops on errors, and review instructions cover staged and untracked changes.
- Permission, hook, and MCP guidance reflects the documented limits. The security policy leads with the available contact route.

Content reviewed against official sources on 2026-11-29.
