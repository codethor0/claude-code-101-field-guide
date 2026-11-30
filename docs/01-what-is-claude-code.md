# 1. What is Claude Code?

Last reviewed: 2026-11-29

## In one paragraph

Claude Code is an AI coding agent. A chat assistant answers questions about code you paste in. An agent works inside your project: it reads files, searches the codebase, edits files, and runs commands such as your test suite, then reports what it did. You describe the goal; it decides which steps to take, within the permissions you give it.

## Chat assistant versus coding agent

| | Chat assistant | Coding agent |
|---|---|---|
| Sees your code | Only what you paste | The project folder it was started in |
| Changes files | No, you copy the answer | Yes, if you allow it |
| Runs tests | No | Yes, if you allow it |
| Checks its own work | Only by reasoning | By running commands and reading the results |
| Main risk | A wrong answer you copy | A wrong change it makes for you |

The last row is the important one. An agent saves effort because it acts, and it needs supervision for the same reason.

## Where it runs

Per the official overview, Claude Code is available as a terminal CLI, an extension for VS Code (and Cursor), a JetBrains plugin, the Claude desktop app, and on the web. It can also run in CI through GitHub Actions or GitLab CI/CD. The surfaces share one engine, so project instructions, settings, and MCP servers carry across them. This guide uses the terminal because every exercise can be done there.

## Who can use it

The setup page lists Pro, Max, Ultra, Team, Enterprise, and Console accounts, plus cloud providers such as Amazon Bedrock, Google Cloud, and Microsoft Foundry. The free Claude.ai plan does not include Claude Code. Plans and prices change; check the official pages before you buy.

## Example: the same request, two ways

Request: "Late fees in the sample project should be capped at 10.00 per item."

- A chat assistant explains how to write `min(fee, 1000)` and you edit the file yourself.
- Claude Code reads `loans/fees.py` and the tests, proposes the change, edits the file after approval, runs `python3 -m unittest`, and shows you the diff.

The agent version is faster only if you still read the plan and the diff. [Lesson 7](07-code-review.md) shows what happens when you do not.

## Practical takeaway

Treat Claude Code as a capable collaborator with access to your project. Decide what it may do before you ask it to do anything.

## Official reference

- [Claude Code overview](https://code.claude.com/docs/en/overview)
- [Set up Claude Code](https://code.claude.com/docs/en/setup)
