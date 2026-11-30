# 11. MCP

Last reviewed: 2026-11-29

## What MCP is

The Model Context Protocol (MCP) is an open standard for connecting Claude Code to external tools and data: an issue tracker, a database, a design tool, internal documentation. An MCP server exposes tools; Claude Code calls them like its built-in tools.

Every server you connect extends what the agent can read and do, so connecting one is a security decision.

## Transports

| Transport | Runs where | Notes |
|---|---|---|
| HTTP | Remote service | Recommended by the docs for remote servers |
| stdio | A local process on your machine | Runs a program with your user's permissions |
| SSE | Remote service | Deprecated; use HTTP where available |

## Scopes

| Scope | Stored in | Shared with |
|---|---|---|
| Local (default) | Your user configuration for this project | Only you |
| Project | `.mcp.json` at the project root, committed | Everyone who clones the repo |
| User | Your user configuration | Only you, in every project |

When the same server is defined in more than one scope, local wins over project, and project over user. Interactive sessions normally ask you to approve servers from a project's `.mcp.json`. That approval step matters, but it is not universal: per the docs, non-interactive runs (`claude -p`), the Agent SDK, and cloud sessions outside a Claude Project thread cannot show the prompt and load project-scoped servers without asking. Before running Claude Code non-interactively in a repository you did not write, read its `.mcp.json`. The docs describe the `disabledMcpjsonServers` setting for blocking a specific project server in every mode.

## Adding and inspecting servers

These examples show command syntax. The endpoint and local server script are illustrative, so use them only as a reference.

```sh
claude mcp add --transport http issue-tracker https://mcp.issues.example/mcp
claude mcp add --scope project local-docs -- python3 tools/docs_server.py --read-only
claude mcp list
claude mcp get issue-tracker
claude mcp remove issue-tracker
```

The `--` separates Claude Code's options from the server's own command. Inside a session, `/mcp` shows connections and handles sign-in.

## Credentials

- Never put a token directly in `.mcp.json`. The file is meant to be committed.
- Use environment variable expansion instead: `${ISSUES_TOKEN}`, or `${DOCS_ROOT:-./docs}` with a default. See [examples/mcp/project-mcp.example.json](../examples/mcp/project-mcp.example.json).
- Use the narrowest token the service offers, ideally read-only and limited to one project.

## Security checks before connecting a server

1. Who publishes it, and can you read its source or documentation?
2. What tools does it expose, and do any write, delete, or send?
3. Does it fetch external content? The docs warn that such servers can expose you to prompt injection.
4. What credentials does it need, and what else could those credentials reach?
5. Which scope is right? Prefer local while you evaluate it.

## Context cost

Tool search is on by default, so tools from idle servers use little context until needed. Tool results still enter the context window, and very large outputs are capped and saved to a file. Disable servers you are not using with `/mcp`.

## Practical takeaway

Connect only servers you trust, with the narrowest credentials, kept out of committed files.

## Official reference

- [Connect Claude Code to tools via MCP](https://code.claude.com/docs/en/mcp)
- [Features overview](https://code.claude.com/docs/en/features-overview)
