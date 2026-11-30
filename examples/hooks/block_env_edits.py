#!/usr/bin/env python3
"""Example PreToolUse hook: block Write and Edit calls that target .env files.

Claude Code passes the hook event as JSON on standard input. This script:

- exits 0 (no decision) when the call is allowed to continue through the
  normal permission flow;
- exits 2 with a reason on standard error to block the call;
- also exits 2 when the input cannot be read or has an unexpected shape, so a
  malformed event is blocked rather than silently allowed.

File names are compared case-insensitively, because `.ENV` and `.env` are the
same file on the default macOS and Windows file systems.

Limits: if Python is missing, the script crashes before main() runs, or the
hook times out, Claude Code treats that as a non-blocking error by default and
the edit proceeds. A hook is a guard, not a guarantee. Pair it with permission
deny rules for files that must never be touched.
"""

import json
import sys
from pathlib import PurePath

GUARDED_TOOLS = {"Write", "Edit"}


def is_env_file(path: str) -> bool:
    name = PurePath(path).name.lower()
    return name == ".env" or name.startswith(".env.")


def decide(event: dict):
    """Return (exit_code, message) for one hook event."""
    tool_name = event.get("tool_name")
    if not isinstance(tool_name, str):
        return 2, "Blocked: tool_name missing or not a string."
    if tool_name not in GUARDED_TOOLS:
        return 0, ""
    tool_input = event.get("tool_input")
    if not isinstance(tool_input, dict):
        return 2, "Blocked: tool input missing or not an object."
    path = tool_input.get("file_path")
    if not isinstance(path, str) or not path:
        return 2, "Blocked: no file_path in tool input."
    if is_env_file(path):
        return 2, f"Blocked: {PurePath(path).name} files hold secrets and must be edited by a person."
    return 0, ""


def main(stdin=sys.stdin, stderr=sys.stderr) -> int:
    try:
        event = json.load(stdin)
    except (json.JSONDecodeError, UnicodeDecodeError):
        print("Blocked: hook input was not valid JSON.", file=stderr)
        return 2
    if not isinstance(event, dict):
        print("Blocked: hook input was not a JSON object.", file=stderr)
        return 2
    try:
        code, message = decide(event)
    except Exception:  # Any unexpected input shape blocks instead of failing open.
        print("Blocked: hook could not evaluate the event.", file=stderr)
        return 2
    if message:
        print(message, file=stderr)
    return code


if __name__ == "__main__":
    sys.exit(main())
