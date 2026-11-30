# Exercise 8: Compare MCP and hook configurations

Last reviewed: 2026-11-29

## Objective

Review an MCP configuration and a hook configuration for security, and prove the hook's behavior, including how it can fail open.

## Prerequisites

Lessons [11](../docs/11-mcp.md) and [12](../docs/12-hooks.md). Python 3. This exercise works offline.

## Input data

- [examples/mcp/project-mcp.example.json](../examples/mcp/project-mcp.example.json)
- [examples/hooks/settings.example.json](../examples/hooks/settings.example.json)
- [examples/hooks/block_env_edits.py](../examples/hooks/block_env_edits.py)

## Copy-ready prompt

Run the hook by hand with sample events from the repository root:

```sh
echo '{"tool_name":"Edit","tool_input":{"file_path":"/w/loans/fees.py"}}' | python3 examples/hooks/block_env_edits.py; echo "exit $?"
echo '{"tool_name":"Write","tool_input":{"file_path":"/w/.env"}}' | python3 examples/hooks/block_env_edits.py; echo "exit $?"
echo 'not json' | python3 examples/hooks/block_env_edits.py; echo "exit $?"
python3 -m unittest discover -s examples/hooks -v
```

## Expected result characteristics

- Exit 0 for the normal edit, exit 2 with a reason for `.env`, exit 2 for malformed input.
- 13 hook tests pass.
- Your MCP review notes: the token comes from `${ISSUES_TOKEN}`, not the file; the HTTP server is remote and needs trust; the stdio server runs a local program; project scope means approval is required in interactive sessions, but non-interactive runs (`claude -p`), the Agent SDK, and cloud sessions outside a Claude Project thread load project servers without asking.

## Verification checklist

- [ ] No real token or secret appears in either JSON file.
- [ ] You can name three ways the hook fails open: Python missing, script crash, timeout.
- [ ] You can explain why the settings example also contains deny rules.
- [ ] You noted that a `Write|Edit` matcher does not see a shell command such as `echo X > .env`.

## Common failure modes

- Assuming a hook is a guarantee.
- Committing a token directly in `.mcp.json`.
- Approving a project MCP server without checking what its tools can do.

## Follow-up

Find in the [hooks reference](https://code.claude.com/docs/en/hooks) how `onFailure` changes failure behavior and which version it needs. Decide whether your own setup should use it.
