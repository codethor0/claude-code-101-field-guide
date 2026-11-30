# 10. Skills

Last reviewed: 2026-11-29

## What a skill is

A skill is a folder with a `SKILL.md` file that teaches Claude Code a repeatable procedure: how to write release notes, how to run a migration checklist, how to format an incident summary. The folder can also hold supporting files the procedure needs.

By default, Claude sees each skill's short description so it knows the skill exists, and the body loads only when the skill is used. A skill with `disable-model-invocation: true` loads nothing until you invoke it yourself. Either way, skills are a good home for long procedures that would bloat CLAUDE.md.

## Where skills live

| Scope | Location |
|---|---|
| Project | `.claude/skills/<skill-name>/SKILL.md` |
| Personal | `~/.claude/skills/<skill-name>/SKILL.md` |

The folder name, or the `name` field if set, becomes the command you type: a skill called `release-notes` runs with `/release-notes`. Custom commands in `.claude/commands/` were merged into skills and still work.

## Anatomy

```markdown
---
name: release-notes
description: Drafts user-facing release notes from commits since the last tag. Use when asked for release notes or a changelog entry.
disable-model-invocation: true
---

# Release notes
(steps, output format, rules)
```

- `description` decides when Claude reaches for the skill. Name the task, the trigger, and the output.
- `disable-model-invocation: true` means only you can start it, with its slash command. Use it for procedures with side effects or ones you want to run deliberately.
- Other documented fields include `allowed-tools`, `model`, and `paths`.

The complete example is in [examples/skills/release-notes/SKILL.md](../examples/skills/release-notes/SKILL.md).

## Writing and testing a skill

1. Write down the procedure as you do it today.
2. Turn it into steps, an output format, and rules about what not to do.
3. Write a description that would match the requests you expect.
4. Test with two prompts that should use it, one that should not, and one with missing input. Write down the expected result before each run.

## Skill or something else?

A skill adds content to your current context. A subagent runs separately and returns a summary. CLAUDE.md is always loaded. See [Choosing an extension](choosing-an-extension.md).

## Practical takeaway

Move any multi-step procedure you repeat into a skill with a precise description, and test it with prompts that should and should not trigger it.

## Official reference

- [Extend Claude with skills](https://code.claude.com/docs/en/skills)
- [Features overview](https://code.claude.com/docs/en/features-overview)
