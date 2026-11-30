# Claude Code 101 Field Guide

Independent educational resource. Not affiliated with, sponsored by, or endorsed by Anthropic or Claude Academy. Claude and associated product names belong to their respective owners.

A hands-on companion for learning Claude Code: twelve short lessons, eight exercises on one small synthetic project, and examples of CLAUDE.md, subagents, skills, MCP, and hooks that you can inspect and test safely.

## Who this is for

| You are | Start with |
|---|---|
| New to coding agents | [Lesson 1](docs/01-what-is-claude-code.md), then the exercises in order |
| Already using Claude Code | [Lesson 7](docs/07-code-review.md), [Choosing an extension](docs/choosing-an-extension.md), [Lesson 12](docs/12-hooks.md) |
| Reviewing team practices | [Lesson 2](docs/02-how-claude-code-works.md) on permission modes, [Lesson 11](docs/11-mcp.md) on MCP security |

## Prerequisites

- A POSIX shell such as Bash or Zsh (Git Bash or WSL on Windows) and Git with a configured commit identity.
- Python 3.9 or later for the sample project and the offline exercises.
- For exercises that use Claude Code: a supported plan or Console account. Exercises 4 and 8 run fully offline. Exercises 5 and 6 also have offline options.

## Quick start for a complete beginner

1. Read [Lesson 1](docs/01-what-is-claude-code.md) and [Lesson 2](docs/02-how-claude-code-works.md).
2. Install Claude Code from the [official setup page](https://code.claude.com/docs/en/setup) and verify with `claude --version` ([Lesson 3](docs/03-installing-claude-code.md)).
3. Clone this guide and work from its root:

   ```sh
   git clone https://github.com/codethor0/claude-code-101-field-guide.git &&
     cd claude-code-101-field-guide
   ```

4. Create a fresh practice folder and commit a baseline. If `~/cc101-practice` already contains a copy with a baseline commit, continue to step 5. To start fresh, move that folder aside first. If setup fails before making the baseline, fix the reported error and move the partial copy aside before retrying.

   ```sh
   (
     set -e
     practice="$HOME/cc101-practice"
     test -f examples/sample-repo/loans/fees.py
     mkdir "$practice"
     cp -R examples/sample-repo/. "$practice/"
     cd "$practice"
     git init -q
     git add -A
     git commit -qm "Starting point"
     python3 -m unittest -v
   )
   ```

   Expect seven passing tests. The command leaves your terminal at the guide root.

5. Do [Exercise 1](exercises/01-explore-read-only.md) in Plan Mode.

## Lessons

| # | Lesson | Key idea |
|---|---|---|
| 1 | [What is Claude Code?](docs/01-what-is-claude-code.md) | An agent acts in your project; that is why it needs supervision |
| 2 | [How Claude Code works](docs/02-how-claude-code-works.md) | The agentic loop, tools, context, and permission modes |
| 3 | [Installing Claude Code](docs/03-installing-claude-code.md) | Official install options and how to verify |
| 4 | [Your first prompt](docs/04-your-first-prompt.md) | Goal, scope, constraints, and "done" |
| 5 | [Explore, Plan, Code, Commit](docs/05-explore-plan-code-commit.md) | Understand, plan, change, then review before committing |
| 6 | [Context management](docs/06-context-management.md) | `/context`, `/compact`, `/clear`, and what compaction loses |
| 7 | [Code review](docs/07-code-review.md) | Passing tests are not proof; catch weakened tests |
| 8 | [The CLAUDE.md file](docs/08-claude-md.md) | Project versus user instructions; context, not enforcement |
| 9 | [Subagents](docs/09-subagents.md) | Separate context, restricted tools |
| 10 | [Skills](docs/10-skills.md) | Procedures that load only when used |
| 11 | [MCP](docs/11-mcp.md) | External tools, scopes, and credentials |
| 12 | [Hooks](docs/12-hooks.md) | Lifecycle automation and why hooks can fail open |

Also: [Choosing an extension](docs/choosing-an-extension.md) and [Troubleshooting](docs/troubleshooting.md).

## Hands-on learning path

The [exercises](exercises/README.md) follow one feature, a late-fee cap in the [sample project](examples/sample-repo/README.md), from exploration to review:

1. Explore read-only. 2. Plan the change. 3. Implement and test it. 4. Review two versions and catch the one that weakened its tests. 5. Manage context. 6. Write a CLAUDE.md. 7. Build a read-only reviewer subagent and a skill. 8. Review MCP and hook configurations.

## Running the checks

From the repository root:

```sh
python3 -m unittest discover -s scripts -v
python3 scripts/validate.py
(cd examples/sample-repo && python3 -m unittest -v)
python3 -m unittest discover -s examples/hooks -v
```

The validator checks structure, lesson coverage, links and anchors, exercise sections, review dates, the disclaimer, duplicate and placeholder text, code blocks, the example diffs, secret-like strings, inactive configuration, and workflow security. It uses only the Python standard library and makes no network requests.

## Security notes and known limitations

- Nothing here runs when you clone it. Configuration examples live in `examples/` under non-active names; copy them only into a practice copy.
- The hook example blocks malformed input it can read. A command hook that crashes or times out can let the action proceed under the default settings. Read [Lesson 12](docs/12-hooks.md) before relying on any hook.
- Product details change. Every page has a `Last reviewed` date, and [resources/sources-and-verification.md](resources/sources-and-verification.md) lists what was verified and what was not.
- Exercises describe expected characteristics, not exact output, because model output varies between runs.
- This guide does not cover pricing, enterprise administration, or every command and setting.

## Official documentation

- [Claude Code 101 course](https://academy.claude.com/courses/claude-code-101)
- [Claude Code documentation](https://code.claude.com/docs/en/overview)
- [All official links used by this guide](resources/official-links.md)

## Author background

The maintainer completed Claude Academy's Claude Code 101 on 2026-11-29. [Verify the completion badge](https://academy.claude.com/verify/15eabb90b2098c433accc969ba70d8e8). The badge shows course completion only. It is not a professional certification, and it does not mean Anthropic reviewed or endorses this repository.

## Licensing and attribution

Code is under the [MIT License](LICENSE). Original written content is under [CC BY 4.0](CONTENT_LICENSE.md). See [NOTICE.md](NOTICE.md) for scope, attribution, and what the licenses do not cover. The course structure inspired the lesson topics; all explanations, examples, and exercises are original.

## Contributing

Corrections with an official source are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and report security issues as described in [SECURITY.md](SECURITY.md).

Maintainer: [codethor0](https://github.com/codethor0)
