# 3. Installing Claude Code

Last reviewed: 2026-11-29

Installation commands change. The table below records what the official setup page listed on the review date. Always copy commands from the [official setup page](https://code.claude.com/docs/en/setup), not from a third-party guide, including this one.

## System requirements (as documented)

- macOS 13.0 or later; Windows 10 1809 or later, or Windows Server 2019 or later; Ubuntu 20.04+, Debian 10+, or Alpine 3.19+.
- 4 GB of RAM or more, x64 or ARM64, and an internet connection.
- A supported account (see [Lesson 1](01-what-is-claude-code.md#who-can-use-it)).

## Install options

| Method | Platforms | Updates | Notes |
|---|---|---|---|
| Native installer (recommended by the docs) | macOS, Linux, WSL, Windows | Automatic in the background | Shell script on macOS and Linux, PowerShell script on Windows |
| Homebrew cask | macOS, Linux | Manual | Stable and latest casks exist |
| WinGet | Windows | Manual | |
| Package managers (apt, dnf, apk) | Linux | Through your package manager | |
| npm | Supported native platforms with Node.js 22 or later | Can update automatically | Do not install with `sudo` |

On native Windows, the docs recommend Git for Windows so the Bash tool works. WSL does not need it.

## Before you run an install script

A `curl ... | bash` or `irm ... | iex` command runs code from the internet with your user's permissions. Before running one:

1. Confirm the URL matches the official setup page exactly.
2. Prefer a package manager if your organization requires reviewed packages.
3. Never run an install command you found in an issue, comment, or chat message without checking it against the official page.

## Check the installation

```sh
claude --version
claude doctor
```

`claude doctor` runs a diagnostic of your setup. Once you have created the practice copy in the [README quick start](../README.md#quick-start-for-a-complete-beginner), start there with Plan Mode selected:

```sh
cd ~/cc101-practice && claude --permission-mode plan
```

The first start asks you to sign in. Claude Code works in the folder you start it from, so always start it from the project you mean to work on. Recent versions can start in `auto` mode when you omit the flag; see [Lesson 2](02-how-claude-code-works.md#permission-modes).

## Example: choosing a method

A learner on a company laptop with Homebrew already approved by IT uses the Homebrew cask and accepts that updates are manual. A learner on a personal Linux machine uses the native installer for automatic updates. Both verify with `claude --version` before the first exercise.

## Practical takeaway

Install from the official page, verify with `claude --version`, and start Claude Code from inside the project folder.

## Official reference

- [Set up Claude Code](https://code.claude.com/docs/en/setup)
- [Quickstart](https://code.claude.com/docs/en/quickstart)
