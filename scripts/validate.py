#!/usr/bin/env python3
"""Validate repository structure, links, metadata, examples, and hygiene.

Uses only the Python standard library and makes no network requests.
Usage: python3 scripts/validate.py [repo_root]  (default: the repository containing this script)
Exit status is 0 when all checks pass and 1 otherwise.
"""

import ast
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote

LESSONS = [
    ("docs/01-what-is-claude-code.md", "What is Claude Code?"),
    ("docs/02-how-claude-code-works.md", "How Claude Code works"),
    ("docs/03-installing-claude-code.md", "Installing Claude Code"),
    ("docs/04-your-first-prompt.md", "Your first prompt"),
    ("docs/05-explore-plan-code-commit.md", "Explore, Plan, Code, Commit"),
    ("docs/06-context-management.md", "Context management"),
    ("docs/07-code-review.md", "Code review"),
    ("docs/08-claude-md.md", "CLAUDE.md"),
    ("docs/09-subagents.md", "Subagents"),
    ("docs/10-skills.md", "Skills"),
    ("docs/11-mcp.md", "MCP"),
    ("docs/12-hooks.md", "Hooks"),
]

REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "CONTENT_LICENSE.md",
    "NOTICE.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "MAINTENANCE.md",
    "CHANGELOG.md",
    ".gitignore",
    ".github/workflows/validate.yml",
    ".github/ISSUE_TEMPLATE/documentation-issue.yml",
    "docs/choosing-an-extension.md",
    "docs/troubleshooting.md",
    "exercises/README.md",
    "resources/official-links.md",
    "resources/sources-and-verification.md",
    "examples/sample-repo/README.md",
    "examples/sample-repo/loans/fees.py",
    "examples/sample-repo/loans/report.py",
    "examples/sample-repo/data/loans.csv",
    "examples/diffs/honest-fix.diff",
    "examples/diffs/weakened-test.diff",
    "examples/claude-md/project-CLAUDE.md",
    "examples/claude-md/user-CLAUDE.md",
    "examples/subagents/read-only-reviewer.md",
    "examples/skills/release-notes/SKILL.md",
    "examples/mcp/project-mcp.example.json",
    "examples/hooks/settings.example.json",
    "examples/hooks/block_env_edits.py",
    "examples/hooks/test_block_env_edits.py",
] + [path for path, _ in LESSONS]

DISCLAIMER = (
    "Independent educational resource. Not affiliated with, sponsored by, or "
    "endorsed by Anthropic or Claude Academy. Claude and associated product "
    "names belong to their respective owners."
)

EXERCISE_HEADINGS = [
    "Objective",
    "Prerequisites",
    "Input data",
    "Copy-ready prompt",
    "Expected result characteristics",
    "Verification checklist",
    "Common failure modes",
    "Follow-up",
]
MIN_EXERCISES = 8

ALLOWED_SUFFIXES = {".md", ".py", ".yml", ".yaml", ".csv", ".txt", ".json", ".diff", ""}
ALLOWED_NO_SUFFIX = {"LICENSE", ".gitignore"}

# Files that would be loaded or executed by Claude Code if they appeared in a
# project. Examples must use other names so cloning this repository activates nothing.
ACTIVE_CONFIG_NAMES = {"CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", ".mcp.json", "settings.json", "settings.local.json"}
ACTIVE_CONFIG_DIRS = {".claude"}

FORBIDDEN_NAMES = {".DS_Store", "Thumbs.db"}
FORBIDDEN_NAME_PATTERNS = [re.compile(r"^\.env(\..+)?$"), re.compile(r".*\.(pem|key|p12|pfx)$")]

# Patterns are written so that this file does not match its own checks.
HYGIENE_PATTERNS = {
    "private key block": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}"),
    "Anthropic API key": re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}"),
    "AWS access key id": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "Slack token": re.compile(r"\bxox[abposr]-[A-Za-z0-9-]{10,}"),
    "home directory path": re.compile(r"/(?:Users|home)/[a-z][a-z0-9_.-]+/", re.I),
    "Windows user path": re.compile(r"[A-Za-z]:\\Users\\[A-Za-z]", re.I),
    "AI co-author trailer": re.compile(r"Co-Authored-[B]y:", re.I),
    "AI generation attribution": re.compile(r"Generated (?:with|by) \[?Claude", re.I),
    "personal email address": re.compile(
        r"\b[A-Za-z0-9._-]+@(?:gmail|icloud|outlook|hotmail|yahoo)\.com\b"
    ),
}

PLACEHOLDER = re.compile(r"\b(?:TODO|TBD|FIXME|XXX)\b|lorem ipsum|\(insert [^)]*\)", re.I)
SENSITIVE_KEY = re.compile(r"token|secret|password|passwd|api[_-]?key|authorization|credential", re.I)

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache"}
EM_DASH = "\u2014"
PROSE_EXEMPT = {"CONTENT_LICENSE.md"}
FENCE = re.compile(r"^\s*```")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
REF_DEF = re.compile(r"^\s{0,3}\[[^\]]+\]:\s*(\S+)", re.M)
TEXT_SUFFIXES = {".md", ".py", ".yml", ".yaml", ".csv", ".txt", ".json", ".diff"}
DATE = re.compile(r"^Last reviewed: \d{4}-\d{2}-\d{2}\s*$", re.M)
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def _git_files(root: Path):
    """Tracked plus untracked-but-not-ignored files, or None outside a checkout."""
    if not (root / ".git").exists():
        return None
    try:
        out = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            capture_output=True, check=True, timeout=30,
        ).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    return [root / n for n in out.decode("utf-8").split("\0") if n]


def list_candidates(root: Path):
    listed = _git_files(root)
    if listed is None:
        listed = root.rglob("*")
    return [
        path for path in sorted(listed)
        if not (set(path.relative_to(root).parts) & SKIP_DIRS)
    ]


def list_files(root: Path):
    return (path for path in list_candidates(root) if not path.is_symlink() and path.is_file())


def rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def strip_fences(text: str) -> str:
    out, inside = [], False
    for line in text.splitlines():
        if FENCE.match(line):
            inside = not inside
            continue
        if not inside:
            out.append(line)
    return "\n".join(out)


def strip_inline_code(text: str) -> str:
    return re.sub(r"`[^`\n]*`", "", text)


def heading_slugs(text: str) -> set:
    """GitHub-style anchors, including the -1, -2 suffixes for repeated headings."""
    slugs = set()
    for line in strip_fences(text).splitlines():
        m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            s = re.sub(r"[^\w\- ]", "", m.group(1).lower()).strip().replace(" ", "-")
            slug, suffix = s, 0
            while slug in slugs:
                suffix += 1
                slug = f"{s}-{suffix}"
            slugs.add(slug)
    return slugs


def parse_frontmatter(text: str):
    """Return a dict of simple 'key: value' frontmatter lines, or None when absent."""
    m = FRONTMATTER.match(text)
    if not m:
        return None
    fields = {}
    for line in m.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep and key.strip() and not key.startswith((" ", "\t")):
            fields[key.strip()] = value.strip()
    return fields


def check_required_files(root: Path, required=REQUIRED_FILES):
    return [f"missing required file: {f}" for f in required if not (root / f).is_file()]


def check_disclaimer(root: Path):
    errors = []
    for name in ("README.md", "NOTICE.md"):
        path = root / name
        if path.is_file():
            flat = " ".join(path.read_text(encoding="utf-8").split())
            if DISCLAIMER not in flat:
                errors.append(f"{name}: disclaimer text missing or altered")
    return errors


def check_licenses(root: Path):
    errors = []
    checks = [("LICENSE", "MIT License"), ("CONTENT_LICENSE.md", "Attribution 4.0 International")]
    for name, marker in checks:
        path = root / name
        if path.is_file() and marker not in path.read_text(encoding="utf-8"):
            errors.append(f"{name}: expected license text '{marker}' not found")
    return errors


def check_lessons(root: Path):
    errors = []
    readme = root / "README.md"
    readme_text = readme.read_text(encoding="utf-8") if readme.is_file() else ""
    for number, (path_name, title) in enumerate(LESSONS, 1):
        path = root / path_name
        if not path.is_file():
            continue  # reported by required files
        text = path.read_text(encoding="utf-8")
        first = text.splitlines()[0] if text else ""
        if first != f"# {number}. {title}" and not first.startswith(f"# {number}. The {title}"):
            errors.append(f"{path_name}: first line should be '# {number}. {title}'")
        if "## Practical takeaway" not in text:
            errors.append(f"{path_name}: missing '## Practical takeaway' section")
        if f"]({path_name})" not in readme_text:
            errors.append(f"README.md: does not link lesson {path_name}")
    return errors


def check_links(root: Path):
    root = root.resolve()
    errors = []
    for path in list_files(root):
        if path.suffix != ".md":
            continue
        text = path.read_text(encoding="utf-8")
        body = strip_fences(text)
        for target in LINK.findall(body) + REF_DEF.findall(body):
            target = target.strip("<>")
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                continue  # external or mailto; not checked offline
            file_part, _, anchor = target.partition("#")
            file_part = unquote(file_part)
            if file_part.startswith("/"):
                dest = (root / file_part.lstrip("/")).resolve()
            else:
                dest = path if not file_part else (path.parent / file_part).resolve()
            if file_part and not dest.is_relative_to(root):
                errors.append(f"{rel(path, root)}: link leaves the repository {target}")
                continue
            if file_part and not dest.exists():
                errors.append(f"{rel(path, root)}: broken link {target}")
                continue
            if anchor and dest.suffix == ".md" and dest.is_file():
                if unquote(anchor).lower() not in heading_slugs(dest.read_text(encoding="utf-8")):
                    errors.append(f"{rel(path, root)}: missing anchor {target}")
    return errors


def check_prose_style(root: Path):
    """Reject the em dash in authored text files. Third-party license text is exempt."""
    errors = []
    for path in list_files(root):
        if path.suffix not in TEXT_SUFFIXES or path.name in PROSE_EXEMPT:
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if EM_DASH in line:
                errors.append(f"{rel(path, root)}:{number}: em dash; use a period, comma, colon, or parentheses")
    return errors


def check_placeholders(root: Path):
    errors = []
    for path in list_files(root):
        if path.suffix != ".md" or path.name in PROSE_EXEMPT:
            continue
        body = strip_inline_code(strip_fences(path.read_text(encoding="utf-8")))
        m = PLACEHOLDER.search(body)
        if m:
            errors.append(f"{rel(path, root)}: placeholder text '{m.group(0)}'")
    return errors


def check_review_dates(root: Path):
    errors = []
    paths = []
    for folder in ("docs", "exercises", "resources"):
        paths += sorted((root / folder).glob("*.md"))
    paths.append(root / "examples/sample-repo/README.md")
    for path in paths:
        if path.is_file() and not DATE.search(path.read_text(encoding="utf-8")):
            errors.append(f"{rel(path, root)}: missing 'Last reviewed: YYYY-MM-DD' line")
    return errors


def check_docs_have_reference(root: Path):
    errors = []
    for path in sorted((root / "docs").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        section = text.partition("## Official reference")[2]
        if not section:
            errors.append(f"{rel(path, root)}: missing '## Official reference' section")
        elif "https://code.claude.com/docs/" not in section:
            errors.append(f"{rel(path, root)}: official reference has no link to the Claude Code docs")
    return errors


def check_exercises(root: Path):
    errors = []
    files = sorted(p for p in (root / "exercises").glob("[0-9][0-9]-*.md"))
    if len(files) < MIN_EXERCISES:
        errors.append(f"exercises: found {len(files)}, need at least {MIN_EXERCISES}")
    for path in files:
        text = path.read_text(encoding="utf-8")
        for heading in EXERCISE_HEADINGS:
            if not re.search(rf"^##\s+{re.escape(heading)}\b", text, re.M):
                errors.append(f"{rel(path, root)}: missing section '{heading}'")
    index = root / "exercises" / "README.md"
    if index.is_file():
        body = index.read_text(encoding="utf-8")
        for path in files:
            if f"]({path.name})" not in body:
                errors.append(f"exercises/README.md: does not link {path.name}")
    return errors


def check_duplicates(root: Path):
    errors = []
    seen = {}
    paragraphs = {}
    for path in list_files(root):
        if path.suffix != ".md" or path.name in PROSE_EXEMPT:
            continue
        data = path.read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        if digest in seen:
            errors.append(f"duplicate file content: {rel(path, root)} == {seen[digest]}")
        seen[digest] = rel(path, root)
        for para in strip_fences(data.decode("utf-8")).split("\n\n"):
            norm = " ".join(para.split())
            if len(norm) >= 200 and not norm.startswith("|"):
                first = paragraphs.setdefault(norm, rel(path, root))
                if first != rel(path, root):
                    errors.append(
                        f"duplicated paragraph in {rel(path, root)} and {first}: {norm[:50]}..."
                    )
    return errors


def check_code(root: Path):
    errors = []
    for path in list_files(root):
        name = rel(path, root)
        if path.suffix == ".py":
            try:
                ast.parse(path.read_text(encoding="utf-8"), filename=name)
            except SyntaxError as exc:
                errors.append(f"{name}: Python syntax error: {exc}")
        elif path.suffix == ".json":
            try:
                json.loads(path.read_text(encoding="utf-8"))
            except ValueError as exc:
                errors.append(f"{name}: invalid JSON: {exc}")
        elif path.suffix == ".md":
            lines = path.read_text(encoding="utf-8").splitlines()
            lang, buf, start = None, [], 0
            for i, line in enumerate(lines, 1):
                if FENCE.match(line):
                    if lang is None:
                        info = line.strip()[3:].strip().lower().split()
                        lang = info[0] if info else ""
                        buf, start = [], i
                    else:
                        errors += _check_block(name, lang, "\n".join(buf), start)
                        lang = None
                elif lang is not None:
                    buf.append(line)
            if lang is not None:
                errors.append(f"{name}:{start}: unclosed code fence")
    return errors


def _check_block(name, lang, code, line):
    try:
        if lang in ("python", "py"):
            ast.parse(code)
        elif lang == "json":
            json.loads(code)
    except (SyntaxError, ValueError) as exc:
        return [f"{name}:{line}: invalid {lang} block: {exc}"]
    return []


def _walk_json(value, path=""):
    if isinstance(value, dict):
        for key, item in value.items():
            yield from _walk_json(item, f"{path}.{key}" if path else str(key))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from _walk_json(item, f"{path}[{index}]")
    else:
        yield path, value


def check_example_configs(root: Path):
    """Example JSON must not hold literal credentials; sensitive values must be ${VAR} references."""
    errors = []
    folder = root / "examples"
    for path in sorted(folder.rglob("*.json")) if folder.is_dir() else []:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue  # reported by the code check
        for key_path, value in _walk_json(data):
            last_key = re.split(r"[.\[]", key_path)[-1]
            if isinstance(value, str) and SENSITIVE_KEY.search(last_key) and "${" not in value:
                errors.append(f"{rel(path, root)}: {key_path} looks like a literal credential; use a ${{VAR}} reference")
    return errors


def check_example_definitions(root: Path):
    errors = []
    for path in sorted((root / "examples/skills").glob("*/SKILL.md")):
        fields = parse_frontmatter(path.read_text(encoding="utf-8"))
        name = rel(path, root)
        if fields is None:
            errors.append(f"{name}: missing YAML frontmatter")
            continue
        if not fields.get("description"):
            errors.append(f"{name}: frontmatter needs a description")
        if fields.get("name") and fields["name"] != path.parent.name:
            errors.append(f"{name}: name '{fields['name']}' does not match folder '{path.parent.name}'")
    for path in sorted((root / "examples/subagents").glob("*.md")):
        fields = parse_frontmatter(path.read_text(encoding="utf-8"))
        name = rel(path, root)
        if fields is None:
            errors.append(f"{name}: missing YAML frontmatter")
            continue
        for key in ("name", "description", "tools"):
            if not fields.get(key):
                errors.append(f"{name}: frontmatter needs '{key}' (an explicit tools allowlist is required)")
        tools = {t.strip() for t in fields.get("tools", "").split(",") if t.strip()}
        writers = tools & {"Edit", "Write", "Bash", "NotebookEdit", "PowerShell"}
        if "read-only" in path.stem and writers:
            errors.append(f"{name}: read-only subagent grants {', '.join(sorted(writers))}")
    return errors


def check_example_diffs(root: Path):
    """Each prepared diff must apply cleanly to the sample repository."""
    errors = []
    sample = root / "examples" / "sample-repo"
    diffs = sorted((root / "examples" / "diffs").glob("*.diff"))
    if not sample.is_dir() or not diffs:
        return ["examples: sample-repo or diffs missing"]
    if shutil.which("git") is None:
        return ["examples/diffs: git is required to check that the diffs apply"]
    for diff in diffs:
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "repo"
            shutil.copytree(sample, copy, ignore=shutil.ignore_patterns("__pycache__"))
            result = subprocess.run(
                ["git", "apply", "--check", str(diff)],
                cwd=copy, capture_output=True, text=True, timeout=30,
            )
            if result.returncode != 0:
                errors.append(f"{rel(diff, root)}: does not apply to examples/sample-repo: {result.stderr.strip()}")
    return errors


def check_symlinks(root: Path):
    return [
        f"{rel(path, root)}: symbolic links are not allowed"
        for path in list_candidates(root)
        if path.is_symlink()
    ]


def check_inactive_config(root: Path):
    """No file that Claude Code would load or run may exist anywhere in the repository."""
    errors = []
    for path in list_candidates(root):
        parts = path.relative_to(root).parts
        if set(parts) & ACTIVE_CONFIG_DIRS:
            errors.append(f"{rel(path, root)}: active Claude Code configuration directory is not allowed")
        elif path.name in ACTIVE_CONFIG_NAMES:
            errors.append(f"{rel(path, root)}: active configuration file name; rename it as an example")
    return errors


def check_hygiene(root: Path):
    errors = check_symlinks(root)
    for path in list_files(root):
        name = rel(path, root)
        if path.name in FORBIDDEN_NAMES or any(p.match(path.name) for p in FORBIDDEN_NAME_PATTERNS):
            errors.append(f"{name}: file must not be committed")
            continue
        if path.suffix not in ALLOWED_SUFFIXES or (
            path.suffix == "" and path.name not in ALLOWED_NO_SUFFIX
        ):
            errors.append(f"{name}: file type not allowed in this repository")
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"{name}: not valid UTF-8 text")
            continue
        for label, pattern in HYGIENE_PATTERNS.items():
            if pattern.search(text):
                errors.append(f"{name}: possible {label}")
    return errors


def check_workflow(root: Path):
    errors = []
    folder = root / ".github/workflows"
    files = sorted(folder.glob("*.y*ml")) if folder.is_dir() else []
    if not files:
        errors.append(".github/workflows: no workflow found")
    for path in files:
        name = rel(path, root)
        text = path.read_text(encoding="utf-8")
        if "pull_request_target" in text:
            errors.append(f"{name}: pull_request_target is not allowed")
        top = re.search(r"^permissions:[ \t]*\n((?:[ \t]+\S.*\n?)+)", text, re.M)
        if not top or [ln.strip() for ln in top.group(1).splitlines() if ln.strip()] != ["contents: read"]:
            errors.append(f"{name}: top-level permissions must be exactly 'contents: read'")
        if text.count("permissions:") > 1:
            errors.append(f"{name}: job-level permissions are not allowed")
        if re.search(r":\s*write\b", text):
            errors.append(f"{name}: write permission is not allowed")
        if "persist-credentials: false" not in text:
            errors.append(f"{name}: checkout must set persist-credentials: false")
        if "timeout-minutes:" not in text:
            errors.append(f"{name}: timeout-minutes required")
        if not re.search(r"^concurrency:", text, re.M):
            errors.append(f"{name}: concurrency group required")
        for trigger in ("pull_request:", "push:", "workflow_dispatch:"):
            if not re.search(rf"^\s+{trigger}", text, re.M):
                errors.append(f"{name}: trigger '{trigger.rstrip(':')}' missing")
        for use in re.findall(r"uses:\s*(\S+)", text):
            if not re.search(r"@[0-9a-f]{40}$", use):
                errors.append(f"{name}: action not pinned to a full commit SHA: {use}")
        if re.search(r"\b(curl|wget)\b|\|\s*(ba)?sh\b", text):
            errors.append(f"{name}: network downloads or piped shells are not allowed")
    return errors


CHECKS = [
    ("required files", check_required_files),
    ("disclaimer", check_disclaimer),
    ("licenses", check_licenses),
    ("lessons", check_lessons),
    ("relative links", check_links),
    ("prose style", check_prose_style),
    ("placeholders", check_placeholders),
    ("review dates", check_review_dates),
    ("official reference sections", check_docs_have_reference),
    ("exercises", check_exercises),
    ("duplicates", check_duplicates),
    ("code blocks and syntax", check_code),
    ("example configs", check_example_configs),
    ("example definitions", check_example_definitions),
    ("example diffs", check_example_diffs),
    ("inactive configuration", check_inactive_config),
    ("hygiene", check_hygiene),
    ("workflow security", check_workflow),
]


def main(argv):
    root = Path(argv[1]).resolve() if len(argv) > 1 else Path(__file__).resolve().parent.parent
    symlink_errors = check_symlinks(root)
    if symlink_errors:
        print("FAIL  hygiene")
        for error in symlink_errors:
            print(f"      {error}")
        return 1

    failed = 0
    for label, fn in CHECKS:
        errors = fn(root)
        status = "PASS" if not errors else "FAIL"
        print(f"{status}  {label}")
        for err in errors:
            print(f"      {err}")
        failed += bool(errors)
    print(f"\n{len(CHECKS) - failed}/{len(CHECKS)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
