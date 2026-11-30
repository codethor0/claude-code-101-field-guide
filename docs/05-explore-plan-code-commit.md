# 5. The Explore, Plan, Code, Commit workflow

Last reviewed: 2026-11-29

## The pattern

A dependable way to make a change with any coding agent is four steps in order. The official docs recommend letting Claude explore first and planning before editing; this guide groups that advice into a named pattern.

| Step | Mode | You do | The agent does | Exit when |
|---|---|---|---|---|
| Explore | `plan` or `default` | Ask questions | Reads files, searches, explains | You can describe the relevant code yourself |
| Plan | `plan` | Review and correct the plan | Proposes files, changes, and tests | You approve a plan you understand |
| Code | `default` or `acceptEdits` | Watch edits, answer prompts | Edits files, runs tests | Tests pass and the diff matches the plan |
| Commit | `default` | Read the diff, approve the commit | Writes a commit message | The commit contains only the planned change |

Skipping Explore produces plans built on guesses. Skipping Plan produces large diffs that are hard to review. Skipping review before Commit is how weakened tests get merged.

## Plan Mode in practice

Enter Plan Mode with Shift+Tab until the status bar shows it, by starting a prompt with `/plan`, or with `claude --permission-mode plan`. With permission bypass disabled, Claude reads files, runs exploratory commands, and proposes a plan before editing your source. Shell commands can still run during planning. When you approve the plan, you choose how edits are handled next. Ctrl+G opens the plan in your editor so you can change it before approving.

## Example: the fee cap, step by step

1. **Explore.** "Where is the late fee calculated, and which tests cover it?"
2. **Plan.** "Plan a per-item cap of 1000 cents. List the files you will change and the new tests. Do not edit yet."
   A good plan adds `MAX_FEE_CENTS = 1000`, applies `min()` to the fee in cents (not to the days), adds a test where the uncapped fee would exceed the cap and one just below it, and updates the report test's expected total from 1975 to 1125 with the reason.
3. **Code.** Approve, let it edit and run `python3 -m unittest -v`.
4. **Commit.** Run `/diff`, check every changed line against the plan, then ask for a commit.

Exercises [2](../exercises/02-plan-before-editing.md) and [3](../exercises/03-minimal-change-and-test.md) walk through this.

## When to shorten it

For a typo or a one-line fix you can describe exactly, ask for the change directly in `default` mode and approve the single edit. Keep the full pattern for anything that touches more than one file or changes behavior.

## Practical takeaway

Do not approve a plan you could not explain to a colleague, and do not commit a diff you have not read.

## Official reference

- [Common workflows](https://code.claude.com/docs/en/common-workflows)
- [Permission modes](https://code.claude.com/docs/en/permission-modes)
- [Quickstart](https://code.claude.com/docs/en/quickstart)
