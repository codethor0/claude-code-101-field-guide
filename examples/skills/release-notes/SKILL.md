---
name: release-notes
description: Drafts user-facing release notes from the commits since the last tag. Use when asked for release notes, a changelog entry, or a summary of what changed for users.
disable-model-invocation: true
---

# Release notes

Produce release notes for people who use the project, not for its developers.

## Steps

1. Read commits and their patches since the most recent tag with `git log -p <tag>..HEAD`. If there is no tag, ask which commit to start from.
2. Group changes under: Added, Changed, Fixed. Skip internal refactors and test-only commits.
3. Write one plain sentence per change describing the effect for a user.
4. If a change alters an amount, a limit, or a default, state the old and new value.

## Output format

```text
## <version>

### Added
- ...

### Changed
- ...

### Fixed
- ...
```

## Rules

- Do not invent changes that are not in the commit list.
- Do not run commands other than `git log` and `git tag`.
