# 12. Hooks

Last reviewed: 2026-11-29

## What a hook is

A hook is a command (or another handler type) that Claude Code runs automatically at a specific point in a session: before a tool runs, after it runs, when a prompt is submitted, when a session starts, and more. CLAUDE.md asks the model to follow a rule. A hook runs code that checks the rule every time the event fires.

A command hook is a program on your machine. Review it as you would any script before adding it, especially one that came with a cloned repository.

## Lifecycle events

The reference lists many events. The ones a beginner uses most:

| Event | Fires | Typical use |
|---|---|---|
| `SessionStart` | When a session starts | Print project status, load context |
| `UserPromptSubmit` | When you submit a prompt | Add context, reject prompts with secrets |
| `PreToolUse` | Before a tool runs | Block or allow a specific action |
| `PostToolUse` | After a tool succeeds | Run a formatter or linter |
| `Stop` | When Claude finishes responding | Check that tests were run |
| `PreCompact` | Before compaction | Save notes that must survive |

See the reference for the full, current list. Events are added between versions.

## Configuration

Hooks are configured in settings files: `~/.claude/settings.json` (you, every project), `.claude/settings.json` (shared with the project), `.claude/settings.local.json` (you, this project), or managed policy. Each event holds matcher groups; each group holds handlers.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          { "type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block_env_edits.py", "timeout": 10 }
        ]
      }
    ]
  }
}
```

`matcher` here is an exact list of tool names. `$CLAUDE_PROJECT_DIR` is set for command hooks so the path works from any directory. `/hooks` shows what is configured.

## How a command hook decides

The hook receives the event as JSON on standard input, including `tool_name` and `tool_input`. For file edits, `tool_input.file_path` holds the path.

| Exit code | Effect on `PreToolUse` |
|---|---|
| 0 | No decision; the normal permission flow continues |
| 2 | Blocks the call; standard error is shown to Claude |
| Any other | Non-blocking error; the call proceeds |

Hooks can also print JSON for finer control, such as a `permissionDecision` of allow, deny, or ask.

## Failure handling: hooks can fail open

Read this before relying on a hook for safety. With `onFailure` unset, a `PreToolUse` command hook that crashes, exits with an unexpected code, or times out usually lets the action proceed. On native Windows without Git Bash, some shell-form hook failures can block instead. Examples:

- `python3` is not on the PATH where Claude Code runs.
- The script has a syntax error after an edit.
- The hook takes longer than its timeout (the documented default for command hooks is 600 seconds).

Newer versions add an `onFailure` field; setting it to `"block"` makes failures block the call. The docs list it as requiring Claude Code v2.1.295 or later, so check your version with `claude --version` before depending on it.

Defense in depth for the sample project:

1. Permission deny rules for `.env` files, which apply in every mode. For built-in file tools, the example denies both `**/.env` and `**/.env.*`, covering variants such as `config/.env.production`. These rules do not control what arbitrary subprocesses do.
2. The hook in [examples/hooks](../examples/hooks/block_env_edits.py), which blocks malformed input instead of allowing it and has its own tests.
3. A CLAUDE.md line explaining the rule, so the model does not keep trying.

## Other limits

- Matching hooks for one event run in parallel; do not depend on their order.
- Settings files are watched and reloaded, but confirm a change took effect with `/hooks` before trusting it.
- A hook sees only what the event passes to it. A `Write|Edit` matcher does not see a shell command that writes the same file.

## Practical takeaway

Use hooks to check rules automatically, test them like code, and use permission rules alongside them. Check the failure behavior on the platform where the hook runs.

## Official reference

- [Hooks reference](https://code.claude.com/docs/en/hooks)
- [Get started with hooks](https://code.claude.com/docs/en/hooks-guide)
- [Settings](https://code.claude.com/docs/en/settings)
