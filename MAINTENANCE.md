# Maintenance

Claude Code changes often. This guide stays useful only if its product claims are re-checked on a schedule.

## Review cycle

Every three months, or when a reader reports a difference:

1. Open each page in [resources/official-links.md](resources/official-links.md).
2. Compare every row of [resources/sources-and-verification.md](resources/sources-and-verification.md) with the current page. Read the content; a working link is not enough.
3. Update the affected lessons and exercises, then their `Last reviewed` dates.
4. Run the checks:

   ```sh
   python3 -m unittest discover -s scripts
   python3 scripts/validate.py
   (cd examples/sample-repo && python3 -m unittest)
   python3 -m unittest discover -s examples/hooks
   ```

5. Record the changes in [CHANGELOG.md](CHANGELOG.md).

## Most likely to change

- Install commands and supported platforms ([Lesson 3](docs/03-installing-claude-code.md)).
- Permission mode names, defaults, and availability ([Lesson 2](docs/02-how-claude-code-works.md)).
- Hook events and failure handling ([Lesson 12](docs/12-hooks.md)).
- Built-in command names and aliases.

## Workflow pins

The CI workflow pins `actions/checkout` to a full commit SHA. When updating it, pin the new SHA and keep the version comment accurate.
