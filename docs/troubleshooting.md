# Troubleshooting and common mistakes

Last reviewed: 2026-11-29

## Troubleshooting

| Symptom | Likely cause | What to try |
|---|---|---|
| `claude: command not found` | Install did not finish, or the install location is not on your PATH | Re-run the official installer, open a new terminal, then `claude --version` |
| Something seems misconfigured | Settings, install, or environment issue | `claude doctor` |
| Claude edits files you did not expect | Mode allows edits | Check the status bar; switch to `plan` or `default` with Shift+Tab |
| A rule from earlier is ignored | It was lost in compaction, or it is too vague | Move it into CLAUDE.md and make it checkable |
| Answers drift or slow down | Context is full of old material | `/context`, then `/clear` or `/compact` with focus |
| A project MCP server does not connect | It is waiting for approval, or a variable is unset | Start an interactive session and approve it; check `claude mcp get <name>` |
| A hook does not block | Wrong matcher, the script failed, or it exited with a code other than 2 | `/hooks` to confirm it loaded; run the script by hand with sample JSON |
| A subagent changed files | Its `tools` line was omitted, so it inherited edit tools | Add an explicit `tools` allowlist |

## Common mistakes

1. **Starting in the wrong folder.** Claude Code works in the folder you launch it from. Check before the first prompt.
2. **Approving plans without reading them.** A plan you do not understand becomes a diff you cannot review.
3. **Treating green tests as proof.** Read the test changes first. See [Lesson 7](07-code-review.md).
4. **Letting one session do everything.** Clear between unrelated tasks.
5. **Putting secrets in prompts or committed config.** Use environment variables and deny rules.
6. **Trusting a hook as a guarantee.** A crashing or timed-out hook can let an action proceed.
7. **Using `bypassPermissions` outside a disposable environment.**
8. **Relying on checkpoints instead of git.** Checkpoints do not cover shell commands or remote actions.

## Practical takeaway

When something behaves unexpectedly, check the folder, the mode, and the context before changing anything else.

## Official reference

- [Set up Claude Code](https://code.claude.com/docs/en/setup)
- [Built-in commands](https://code.claude.com/docs/en/commands)
- [Checkpointing](https://code.claude.com/docs/en/checkpointing)
