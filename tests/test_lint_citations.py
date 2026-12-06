#!/usr/bin/env python3
"""Contract tests for the citation linter.

Each test writes a miniature checkout into a temporary directory, so the lint
runs on known input rather than on the repository it ships with.
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import lint_citations  # noqa: E402

REGISTER = """# Bibliography

## Standards

### GHGP-S3

Published: 2011.

Corporate Value Chain (Scope 3) Accounting and Reporting Standard.
<https://example.org/scope-3>

### GHGP-S2

Published: 2015.

Scope 2 Guidance.
<https://example.org/scope-2>
"""

GOOD_DOCUMENT = """---
id: S3-TEL-99
scope3_categories: [1, 2]
key_sources: [GHGP-S3, GHGP-S2]
---

# Fixture

Category 1 is cradle-to-gate. `[GHGP-S3, §5.5]`

| Rule | Source |
|---|---|
| Dual reporting | `[GHGP-S2, §7.4]` |
"""


def write_tree(root: Path, register: str = REGISTER, documents: dict[str, str] | None = None) -> None:
    """Write a bibliography and the given corpus documents into root."""

    reference = root / "corpus" / "reference"
    reference.mkdir(parents=True, exist_ok=True)
    (reference / "bibliography.md").write_text(register, encoding="utf-8")
    for name, body in (documents or {"corpus/fixture.md": GOOD_DOCUMENT}).items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")


def issues_for(documents: dict[str, str], register: str = REGISTER):
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        write_tree(root, register=register, documents=documents)
        return lint_citations.lint_tree(root)[0]


class ConsistentTreeTest(unittest.TestCase):
    def test_every_citation_resolves_and_every_key_is_cited(self) -> None:
        issues = issues_for({"corpus/fixture.md": GOOD_DOCUMENT})
        self.assertEqual([str(issue) for issue in issues], [])

    def test_frontmatter_lists_are_not_citations(self) -> None:
        issues = issues_for({"corpus/fixture.md": GOOD_DOCUMENT})
        self.assertEqual(issues, [])

    def test_command_succeeds_on_a_consistent_tree(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_tree(root)
            self.assertEqual(lint_citations.main(["--root", str(root)]), 0)


class OrphanReferenceTest(unittest.TestCase):
    def test_key_without_an_entry_is_reported_with_file_and_line(self) -> None:
        document = GOOD_DOCUMENT + "\nA made-up rule. `[GHGP-XX, p. 1]`\n"
        issues = issues_for({"corpus/fixture.md": document})
        orphans = [issue for issue in issues if issue.kind == "orphan-key"]
        self.assertEqual(len(orphans), 1, [str(issue) for issue in issues])
        rendered = str(orphans[0])
        self.assertIn("corpus/fixture.md:", rendered)
        self.assertIn("GHGP-XX", rendered)
        expected_line = document[: document.index("[GHGP-XX")].count("\n") + 1
        self.assertIn(f":{expected_line}:", rendered)

    def test_number_outside_the_register_is_reported(self) -> None:
        document = GOOD_DOCUMENT + "\nSee entry `[42]`.\n"
        issues = issues_for({"corpus/fixture.md": document})
        numbers = [issue for issue in issues if issue.kind == "orphan-number"]
        self.assertEqual(len(numbers), 1, [str(issue) for issue in issues])
        self.assertIn("42", str(numbers[0]))

    def test_command_fails_when_a_reference_is_orphaned(self) -> None:
        document = GOOD_DOCUMENT + "\nA made-up rule. `[GHGP-XX, p. 1]`\n"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            write_tree(root, documents={"corpus/fixture.md": document})
            self.assertEqual(lint_citations.main(["--root", str(root)]), 1)


class UnusedKeyTest(unittest.TestCase):
    def test_entry_nobody_cites_is_reported(self) -> None:
        document = """---
id: S3-TEL-99
---

# Fixture

Only one rule is used here. `[GHGP-S3, §5.5]`
"""
        issues = issues_for({"corpus/fixture.md": document})
        unused = [issue for issue in issues if issue.kind == "unused-key"]
        self.assertEqual(len(unused), 1, [str(issue) for issue in issues])
        self.assertIn("GHGP-S2", str(unused[0]))
        self.assertIn("never cited", str(unused[0]))


if __name__ == "__main__":
    unittest.main()
