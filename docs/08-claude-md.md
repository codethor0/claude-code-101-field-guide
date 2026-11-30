# 8. The CLAUDE.md file

Last reviewed: 2026-11-29

## What it is

CLAUDE.md is a Markdown file of standing instructions that Claude Code loads into context at the start of a session. Use it for facts and rules that are true for every task in a project: how to run the tests, conventions, and things to avoid. It saves you from repeating yourself in every prompt.

CLAUDE.md is context, not enforcement. The docs say so directly: for hard limits, use permission deny rules or a hook ([Lesson 12](12-hooks.md)).

## Where it lives

| Scope | Location | Shared with |
|---|---|---|
| Managed policy | A system-wide path set by your organization | Everyone on that machine |
| User | `~/.claude/CLAUDE.md` | Only you, in every project |
| Project | `./CLAUDE.md` or `./.claude/CLAUDE.md` | Everyone who clones the repo |
| Local | `./CLAUDE.local.md` | Only you, in this project; add it to `.gitignore` |

Files from your working directory and every parent directory load at launch. They are combined, not overridden, and files closer to your working directory are read later. Files in subdirectories load when Claude works with files there.

**Project or user?** Ask "is this true for everyone on this project, or only for me?" Test commands and code conventions go in the project file. Your preferred explanation style goes in the user file.

## Writing a good one

- Keep it short. The docs suggest staying under 200 lines per file; longer files cost more context and are followed less reliably.
- Write instructions that can be checked: "Run `python3 -m unittest -v` before reporting done" beats "test thoroughly".
- Use `@path/to/file` to import another file when needed. Imports do not reduce context cost; the imported text still loads.
- Move long procedures into skills ([Lesson 10](10-skills.md)), which load only when needed.
- Path-specific rules can go in `.claude/rules/` with a `paths:` list so they load only for matching files.

## Commands

- `/init` analyzes the project and drafts a CLAUDE.md, or suggests improvements to an existing one.
- `/memory` lists and opens your CLAUDE.md files and manages auto memory.

## Example

The [project example](../examples/claude-md/project-CLAUDE.md) for the sample repo states the test command, the integer-cents rule, and "never weaken, skip, or delete an existing test." The [user example](../examples/claude-md/user-CLAUDE.md) holds only personal preferences. Neither file is active in this repository; copy one into a practice copy and rename it to `CLAUDE.md` to use it.

## Practical takeaway

Put durable project facts in a short, checkable CLAUDE.md, and use deny rules or hooks for anything that must never happen.

## Official reference

- [Manage Claude's memory](https://code.claude.com/docs/en/memory)
- [Features overview](https://code.claude.com/docs/en/features-overview)
