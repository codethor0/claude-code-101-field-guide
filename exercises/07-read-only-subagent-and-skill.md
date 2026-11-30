# Exercise 7: Design a read-only subagent and a skill

Last reviewed: 2026-11-29

## Objective

Define a reviewer subagent that cannot edit files, and a skill for a repeatable procedure, then test both.

## Prerequisites

Lessons [9](../docs/09-subagents.md) and [10](../docs/10-skills.md). The practice copy with the committed fee cap.

## Input data

- [examples/subagents/read-only-reviewer.md](../examples/subagents/read-only-reviewer.md)
- [examples/skills/release-notes/SKILL.md](../examples/skills/release-notes/SKILL.md)

Run this from the root of your clone of this guide. It installs both examples in the practice copy only, never in the guide itself:

```sh
(
  set -e
  guide="$PWD"
  test -f "$guide/examples/subagents/read-only-reviewer.md"
  test -f "$guide/examples/skills/release-notes/SKILL.md"
  cd ~/cc101-practice
  test -d .git
  test -f loans/fees.py
  git tag v0.1.0 "$(git rev-list --max-parents=0 HEAD)"
  mkdir -p .claude/agents .claude/skills/release-notes
  cp "$guide/examples/subagents/read-only-reviewer.md" .claude/agents/
  cp "$guide/examples/skills/release-notes/SKILL.md" .claude/skills/release-notes/
  git log --oneline
)
```

The tag marks your first commit, so the release notes cover everything since the starting point. In the log, note the hash of the fee-cap commit from Exercise 3.

## Copy-ready prompt

Start Claude Code with `claude --permission-mode default` in `~/cc101-practice`, then replace `<fee-cap commit>` with the hash you noted:

```text
Run git show <fee-cap commit>, then pass that diff to the read-only-reviewer subagent and ask it to review it.
```

The reviewer has only read and search tools, so it cannot run `git` itself. The main session runs the command and hands over the diff; the reviewer reads it and the files it mentions.

```text
/release-notes
```

## Expected result characteristics

- The reviewer reports findings with file, line, and confidence, and changes nothing.
- The release notes list the fee cap under Changed, with old and new behavior, plus any other commits you made, and nothing that is not in the commit list.

## Verification checklist

- [ ] The subagent definition has an explicit `tools:` line with read and search tools only.
- [ ] `git status` is unchanged after the review.
- [ ] The skill ran only when you invoked it, because `disable-model-invocation: true` is set.
- [ ] Every release-note line maps to a real commit.

## Common failure modes

- Omitting `tools:`, so the reviewer inherits edit tools.
- A skill description so broad it would match unrelated requests if model invocation were enabled.
- Release notes that describe internal test changes as user features.

## Follow-up

Use the weakened copy from Exercise 4. Run `git diff HEAD` there, give the reviewer that uncommitted diff, and score its findings: confirmed, false positive, or missed.
