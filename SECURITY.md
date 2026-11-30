# Security policy

This repository contains documentation, a small synthetic Python project, inert configuration examples, and standard-library validation scripts. It has no server, accounts, or credentials, and nothing in it runs automatically when cloned.

## Reporting a problem

Report a security concern privately using GitHub's "Report a vulnerability" option under the repository's Security tab. If that option is unavailable, open an issue that says only that you have a private security report, without details, and the maintainer will arrange a private channel.

Relevant reports include:

- A secret, personal data, or confidential material committed to the repository or its history.
- A vulnerability in `scripts/`, `examples/`, or the GitHub Actions workflow.
- Guidance that would lead readers to an unsafe configuration, such as over-broad permissions, credentials in committed files, or relying on a hook as a guarantee.

## Response

This is a solo-maintained project. Reports are handled on a best-effort basis with no guaranteed response time.

## Scope

Vulnerabilities in Claude Code or other Anthropic products are out of scope. Report those to Anthropic through its official channels listed at <https://www.anthropic.com/legal>.
