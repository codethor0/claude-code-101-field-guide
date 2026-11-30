# Exercise 7: Design a read-only subagent and a skill

Last reviewed: 2026-11-29

## Objective

Define a reviewer subagent that cannot edit files, and a skill for a repeatable procedure, then test both.

## Prerequisites

Lessons [9](../docs/09-subagents.md) and [10](../docs/10-skills.md). The practice copy with the committed fee cap.

## Input data

- [examples/subagents/read-only-reviewer.md](../examples/subagents/read-only-reviewer.md)
- [examples/skills/release-notes/SKILL.md](../examples/skills/release-notes/SKILL.md)

Install them in the practice copy only:

```sh
mkdir -p .claude/agents .claude/skills/release-notes
cp <guide>/examples/subagents/read-only-reviewer.md .claude/agents/
cp <guide>/examples/skills/release-notes/SKILL.md .claude/skills/release-notes/
git tag v0.1.0 "$(git rev-list --max-parents=0 HEAD)"
```

The tag marks your first commit, so the release notes cover everything since the starting point.

Replace `<guide>` with the path to your clone of this guide.

## Copy-ready prompt

```text
Run git show HEAD, then pass that diff to the read-only-reviewer subagent and ask it to review it.
```

The reviewer has only read and search tools, so it cannot run `git` itself. The main session runs the command and hands over the diff; the reviewer reads it and the files it mentions.

```text
/release-notes
```

## Expected result characteristics

- The reviewer reports findings with file, line, and confidence, and changes nothing.
- The release notes list the fee cap under Changed, with old and new behavior, and nothing that is not in the commit list.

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

Apply the weakened diff from Exercise 4 in a fresh copy, run the reviewer on it, and score its findings: confirmed, false positive, or missed.
