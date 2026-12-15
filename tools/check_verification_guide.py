#!/usr/bin/env python3
"""Guardian: the verification guide agrees with the repository, check_all.sh and the nightly family.

Reads docs/verification-guide.md and checks:

1. Every `tools/<name>.py` reference in the guide points to a file that exists
   in tools/. A guide that names a renamed or deleted tool fails.
2. Every tool that check_all.sh runs is cited in the guide. A check that runs
   in the offline suite but is missing from the guide fails.
3. For a tool present in both the guide and check_all.sh, the command in the
   guide matches the command in check_all.sh. A stale flag or argument fails.
4. Every tool that the nightly family (run_external_checks.py) runs is cited
   in the guide. A nightly check missing from the guide fails.
5. For a tool present in both the guide and the nightly family, the command in
   the guide matches the nightly command (flags the guide uses that are not in
   the nightly command, apart from --check, fail).

Usage:
    python3 tools/check_verification_guide.py           # exit 1 on a mismatch
    python3 tools/check_verification_guide.py --check   # same
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs" / "verification-guide.md"
TOOLS_DIR = ROOT / "tools"
CHECK_ALL = ROOT / "check_all.sh"
EXTERNAL_RUNNER = ROOT / "tools" / "run_external_checks.py"

# Flags that a reader may add to any command without changing its meaning.
OPTIONAL_FLAGS = {"--check"}

NAME_RE = re.compile(r"\btools/([A-Za-z0-9_.-]+\.py)\b")
CMD_RE = re.compile(r"python3 (tools/([A-Za-z0-9_.-]+\.py)\s*(.*))")


def guide_citations(text):
    """Return {tool_name: set of arg-strings} cited in the guide."""
    cited = {}
    # fenced code blocks
    for block in re.findall(r"```\n(.*?)```", text, re.S):
        for line in block.splitlines():
            line = line.strip()
            m = CMD_RE.match(line)
            if m:
                name = m.group(2)
                args = m.group(3).strip()
                cited.setdefault(name, set()).add(args)
    # inline code spans
    for span in re.findall(r"`[^`]*`", text):
        s = span.strip("`").strip()
        m = CMD_RE.match(s)
        if m:
            name = m.group(2)
            args = m.group(3).strip()
            cited.setdefault(name, set()).add(args)
    # also record bare tool names (no command) so existence can be checked
    for name in NAME_RE.findall(text):
        cited.setdefault(name, set())
    return cited


def check_all_tools(text):
    """Return {tool_name: set of arg-strings} run by check_all.sh."""
    run = {}
    for m in CMD_RE.finditer(text):
        name = m.group(2)
        args = m.group(3).strip().rstrip("\\").strip()
        run.setdefault(name, set()).add(args)
    return run


def external_tools():
    """Return {tool_name: set of arg-strings} run by the nightly family."""
    run = {}
    if not EXTERNAL_RUNNER.is_file():
        return run
    # Import the runner module to read its CHECKS list (single source of truth).
    import importlib.util
    spec = importlib.util.spec_from_file_location("_external_runner", EXTERNAL_RUNNER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for name, command in getattr(mod, "CHECKS", []):
        # command is a list like ["python3", "tools/x.py", "--flag", ...]
        tool_name = None
        args_tokens = []
        for tok in command:
            if tok.startswith("tools/") and tok.endswith(".py"):
                tool_name = tok.split("/")[-1]
            elif tool_name is not None:
                args_tokens.append(tok)
        if tool_name:
            run.setdefault(tool_name, set()).add(" ".join(args_tokens))
    return run


def find_stale_names(text, tools_dir=TOOLS_DIR):
    """Return sorted list of tool names named in the guide but missing on disk."""
    names = set(NAME_RE.findall(text))
    stale = sorted(n for n in names if not (tools_dir / n).is_file())
    return stale


def find_issues(guide_text, tools_dir, check_all_text, external_run=None):
    issues = []
    cited = guide_citations(guide_text)
    # 1. cited tool does not exist
    for name in sorted(cited):
        if not (tools_dir / name).is_file():
            issues.append("missing tool: tools/%s" % name)
    # 2. check_all tool not cited in guide
    run = check_all_tools(check_all_text)
    for name in sorted(run):
        if name not in cited:
            issues.append("uncited check_all tool: tools/%s" % name)
    # 3. command mismatch for shared tools: every flag the guide uses must
    # also appear in at least one check_all.sh invocation of that tool, or in
    # the nightly family's invocation of the same tool.
    for name in sorted(set(cited) & set(run)):
        if not cited[name] or cited[name] == {""}:
            continue
        guide_flags = set()
        for a in cited[name]:
            guide_flags |= set(re.findall(r"--[A-Za-z0-9_-]+", a))
        run_flags = set()
        for a in run[name]:
            run_flags |= set(re.findall(r"--[A-Za-z0-9_-]+", a))
        if external_run and name in external_run:
            for a in external_run[name]:
                run_flags |= set(re.findall(r"--[A-Za-z0-9_-]+", a))
        run_flags |= OPTIONAL_FLAGS
        extra = guide_flags - run_flags
        if extra:
            issues.append("command mismatch for tools/%s: guide uses %s not in check_all.sh or nightly run"
                          % (name, sorted(extra)))
    # 4. nightly check not cited in guide
    if external_run is None:
        external_run = external_tools()
    for name in sorted(external_run):
        if name not in cited:
            issues.append("uncited nightly check: tools/%s" % name)
    # 5. command mismatch for nightly checks: every flag the guide uses must
    # also appear in the nightly command (apart from --check, which is always
    # allowed because the nightly runner omits it).
    for name in sorted(set(cited) & set(external_run)):
        if not cited[name] or cited[name] == {""}:
            continue
        guide_flags = set()
        for a in cited[name]:
            guide_flags |= set(re.findall(r"--[A-Za-z0-9_-]+", a))
        run_flags = set()
        for a in external_run[name]:
            run_flags |= set(re.findall(r"--[A-Za-z0-9_-]+", a))
        run_flags |= OPTIONAL_FLAGS
        extra = guide_flags - run_flags
        if extra:
            issues.append("command mismatch for tools/%s: guide uses %s not in nightly run"
                          % (name, sorted(extra)))
    return issues


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", default=str(ROOT))
    args = parser.parse_args(argv)

    root = Path(args.root)
    guide = root / "docs" / "verification-guide.md"
    tools_dir = root / "tools"
    check_all = root / "check_all.sh"

    guide_text = guide.read_text(encoding="utf-8")
    check_all_text = check_all.read_text(encoding="utf-8") if check_all.is_file() else ""
    ext = external_tools()

    issues = find_issues(guide_text, tools_dir, check_all_text, ext)
    if issues:
        print("Verification guide issues: %d" % len(issues))
        for issue in issues:
            print("  %s" % issue)
        return 1
    print("OK: verification guide agrees with the repository, check_all.sh and the nightly family")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
