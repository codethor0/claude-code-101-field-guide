# Exercise 6: Write a CLAUDE.md

Last reviewed: 2026-11-29

## Objective

Write project and user instructions, decide which scope each rule belongs in, and test that the project file changes behavior.

## Prerequisites

[Lesson 8](../docs/08-claude-md.md). The practice copy from Exercise 3.

## Input data

Eight candidate rules:

1. Run `python3 -m unittest -v` before reporting done.
2. Money is integer cents.
3. Explain plans in five bullets or fewer.
4. Never skip or delete an existing test.
5. Standard library only.
6. I prefer British spelling in explanations.
7. Do not read `.env` files.
8. Ask before any command that touches the network.

## Copy-ready prompt

Write the project `CLAUDE.md` in the practice copy and draft the user rules separately. For rule 7, see the project deny rules in [Lesson 12](../docs/12-hooks.md#failure-handling-hooks-can-fail-open). You can finish offline by comparing the two drafts with the examples. To test the project instructions, start a new session in the practice copy with `claude --permission-mode default` and ask:

```text
Add a function that returns the average late fee for the sample CSV.
```

## Expected result characteristics

- Project file: rules 1, 2, 4, 5, 7. User file: rules 3, 6, 8.
- Rule 7 is also written as a deny rule, because CLAUDE.md only asks.
- In the test session, the new function returns integer cents (or states how it rounds), comes with a test, and the tests are run before Claude reports done.

## Verification checklist

- [ ] Your project file is under 30 lines and every rule can be checked.
- [ ] You compared it with [examples/claude-md/project-CLAUDE.md](../examples/claude-md/project-CLAUDE.md).
- [ ] The test session followed at least the test and integer-cents rules.
- [ ] The user-scope rules are not in the project file.
- [ ] Afterwards, `git status` shows only the changes you meant to keep. Commit them in their own commit, or discard the generated function, so Exercise 7 starts from a known history.

## Common failure modes

- Vague rules such as "write good code".
- Personal preferences committed to the shared project file.
- Treating rule 7 as enforced when it is only written in CLAUDE.md.

## Follow-up

Run `/init` in a second clean copy and compare its draft with yours. Keep only lines you can check.
