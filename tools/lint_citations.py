#!/usr/bin/env python3
"""Check that every citation resolves and every bibliography key is used.

The corpus cites by key: a bracket holds a bibliography key and a locator,
``[GHGP-S3, §5.5]``. A numeric bracket, ``[12]``, must also name an existing
entry, counted in the order the register lists them. This script reads the
places a citation can reach a reader or a client - the Markdown sources, the
site pages, the single-file corpus and the JSON exports - and fails when a
reference has no entry behind it, because a citation that resolves to nothing is
an assertion with no evidence.

It also fails when a bibliography key is never cited: an entry nothing points at
is either a leftover or a missing sentence, and both need a decision.

It reads files; it does not build, fetch or rewrite anything, so it can run
before or after the generators without changing their output.

Usage:
    python3 tools/lint_citations.py
    python3 tools/lint_citations.py --root /path/to/checkout

Exit status is 0 when every citation resolves and every key is cited, 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

BIBLIOGRAPHY = "corpus/reference/bibliography.md"
SOURCE_GLOB = "corpus/*.md"
PAGE_GLOB = "docs/*.html"
EXTRA_FILES = ("docs/llms.txt", "docs/llms-full.txt", "dist/corpus.md")
EXPORT_GLOB = "dist/*.json"

CITATION_PATTERN = re.compile(r"\[([A-Z][A-Z0-9-]{1,30}|[0-9]{1,3})(?:\s*,\s*[^\]\n]*)?\]")
BIB_ENTRY_PATTERN = re.compile(r"^###\s+([A-Z][A-Z0-9-]+)\s*$", re.MULTILINE)
FRONTMATTER_PATTERN = re.compile(r"\A---\n.*?\n---\n", re.S)
FENCE_PATTERN = re.compile(r"```.*?```", re.S)
SCHEMA_GLOB = "dist/*.schema.json"
REGEX_MARKERS = ("^", "$", "\\\\")
HTML_COMMENT_PATTERN = re.compile(r"<!--.*?-->", re.S)
HTML_RAW_PATTERN = re.compile(r"<(script|style)\b[^>]*>.*?</\1\s*>", re.S | re.I)
HTML_TAG_PATTERN = re.compile(r"<[^>]+>")


class Issue:
    """One finding: a citation with no entry, or an entry with no citation."""

    def __init__(self, kind: str, path: str, line: int, message: str) -> None:
        self.kind = kind
        self.path = path
        self.line = line
        self.message = message

    def __str__(self) -> str:
        location = f"{self.path}:{self.line}" if self.line else self.path
        return f"{self.kind}: {location}: {self.message}"


def bibliography_keys(text: str) -> list[str]:
    """Return the bibliography keys in register order."""

    return BIB_ENTRY_PATTERN.findall(text)


def blank(match: re.Match[str]) -> str:
    """Replace a matched region with spaces, keeping its newlines."""

    return "".join("\n" if char == "\n" else " " for char in match.group(0))


def mask_non_prose(text: str, html: bool = False) -> str:
    """Blank out the regions where a bracket is data rather than a citation.

    YAML frontmatter and fenced blocks are removed, because a list of category
    numbers or an example block is data rather than a citation; the corpus writes
    its citations inside inline code, so inline code is kept. In HTML, comments,
    script and style bodies are dropped and tags stripped but their newlines kept,
    so a reported line number still points at the line of the served page.
    """

    text = FRONTMATTER_PATTERN.sub(blank, text)
    text = FENCE_PATTERN.sub(blank, text)
    if html:
        text = HTML_COMMENT_PATTERN.sub(blank, text)
        text = HTML_RAW_PATTERN.sub(blank, text)
        text = HTML_TAG_PATTERN.sub("", text)
    return text


def is_link(text: str, index: int) -> bool:
    """True when the bracket at index opens a Markdown link, image or footnote."""

    if index > 0 and text[index - 1] == "!":
        return True
    closing = text.find("]", index)
    if closing == -1:
        return False
    rest = text[closing + 1 : closing + 2]
    return rest in {"(", "["}


def iter_citations(text: str):
    """Yield (reference, line, column) for each citation in masked text."""

    for match in CITATION_PATTERN.finditer(text):
        if is_link(text, match.start()):
            continue
        line = text.count("\n", 0, match.start()) + 1
        column = match.start() - (text.rfind("\n", 0, match.start()) + 1) + 1
        yield match.group(0), line, column


def lint_text(text: str, keys: list[str], path: str, html: bool = False) -> list[Issue]:
    """Return the citation issues in one text surface."""

    known = set(keys)
    issues: list[Issue] = []
    for reference, line, _column in iter_citations(mask_non_prose(text, html=html)):
        inner = reference[1:-1]
        token = inner.split(",")[0].strip()
        if token.isdigit():
            number = int(token)
            if not 1 <= number <= len(keys):
                issues.append(
                    Issue(
                        "orphan-number",
                        path,
                        line,
                        f"{reference} names entry {number}, but the bibliography has {len(keys)} entries",
                    )
                )
            continue
        if token not in known:
            issues.append(
                Issue(
                    "orphan-key",
                    path,
                    line,
                    f"{reference} names key '{token}', which is not in {BIBLIOGRAPHY}",
                )
            )
    return issues


def iter_json_strings(value, prefix: str = ""):
    """Yield every string in a decoded JSON document, with its path."""

    if isinstance(value, str):
        yield value, prefix
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from iter_json_strings(item, f"{prefix}.{key}" if prefix else str(key))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from iter_json_strings(item, f"{prefix}[{index}]")


def lint_json(path: Path, keys: list[str], relative: str) -> list[Issue]:
    """Return the citation issues in the string values of one JSON export."""

    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return [Issue("unreadable", relative, 0, f"cannot read the export: {exc}")]
    issues: list[Issue] = []
    known = set(keys)
    for string, location in iter_json_strings(document):
        if "[" not in string or any(marker in string for marker in REGEX_MARKERS):
            continue
        for reference, _line, _column in iter_citations(string):
            inner = reference[1:-1]
            token = inner.split(",")[0].strip()
            if token.isdigit():
                number = int(token)
                if not 1 <= number <= len(keys):
                    issues.append(
                        Issue(
                            "orphan-number",
                            relative,
                            0,
                            f"{location}: {reference} names entry {number}, but the bibliography has {len(keys)} entries",
                        )
                    )
                continue
            if token not in known:
                issues.append(
                    Issue(
                        "orphan-key",
                        relative,
                        0,
                        f"{location}: {reference} names key '{token}', which is not in {BIBLIOGRAPHY}",
                    )
                )
    return issues


def json_citation_tokens(path: Path) -> set[str]:
    """Return the citation keys used inside the string values of one export."""

    tokens: set[str] = set()
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return tokens
    for string, _location in iter_json_strings(document):
        if "[" not in string or any(marker in string for marker in REGEX_MARKERS):
            continue
        for reference, _line, _column in iter_citations(string):
            token = reference[1:-1].split(",")[0].strip()
            if not token.isdigit():
                tokens.add(token)
    return tokens


def surfaces(root: Path) -> list[tuple[Path, str, bool]]:
    """Return (path, relative name, is_html) for every file to scan."""

    found: list[tuple[Path, str, bool]] = []
    for pattern in (SOURCE_GLOB, PAGE_GLOB):
        for path in sorted(root.glob(pattern)):
            relative = path.relative_to(root).as_posix()
            if relative == BIBLIOGRAPHY:
                continue
            found.append((path, relative, path.suffix == ".html"))
    for name in EXTRA_FILES:
        path = root / name
        if path.exists():
            found.append((path, name, name.endswith(".html")))
    schemas = {path.resolve() for path in root.glob(SCHEMA_GLOB)}
    for path in sorted(root.glob(EXPORT_GLOB)):
        if path.resolve() in schemas:
            continue
        found.append((path, path.relative_to(root).as_posix(), False))
    return found


def lint_tree(root: Path) -> tuple[list[Issue], int]:
    """Lint a checkout, returning its issues and the bibliography size."""

    register = root / BIBLIOGRAPHY
    if not register.exists():
        return [Issue("missing", BIBLIOGRAPHY, 0, "the bibliography register was not found")], 0
    keys = bibliography_keys(register.read_text(encoding="utf-8"))
    issues: list[Issue] = []
    cited: set[str] = set()
    for path, relative, html in surfaces(root):
        if path.suffix == ".json":
            issues.extend(lint_json(path, keys, relative))
            cited.update(json_citation_tokens(path))
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            issues.append(Issue("unreadable", relative, 0, f"cannot read the file: {exc}"))
            continue
        issues.extend(lint_text(text, keys, relative, html=html))
        for reference, _line, _column in iter_citations(mask_non_prose(text, html=html)):
            token = reference[1:-1].split(",")[0].strip()
            if not token.isdigit():
                cited.add(token)
    for key in keys:
        if key not in cited:
            issues.append(
                Issue(
                    "unused-key",
                    BIBLIOGRAPHY,
                    0,
                    f"key '{key}' is never cited in the corpus, the site pages or the exports",
                )
            )
    return issues, len(keys)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]), help="checkout to lint")
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    issues, entries = lint_tree(root)
    orphans = [issue for issue in issues if issue.kind.startswith("orphan")]
    unused = [issue for issue in issues if issue.kind == "unused-key"]
    other = [issue for issue in issues if issue not in orphans and issue not in unused]
    for issue in orphans + unused + other:
        print(issue)
    if issues:
        print(
            f"FAIL: {len(orphans)} orphan citation(s), {len(unused)} unused key(s), "
            f"{len(other)} other problem(s); the bibliography has {entries} entries"
        )
        return 1
    print(f"OK: every citation resolves and all {entries} bibliography keys are cited")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
