#!/usr/bin/env python3
"""Guard the key-sources lint: its document list and its three rules.

`tools/lint_key_sources.py` replaces a manual reading of every document that
carries a `key_sources` list: each must name only registered keys, must list
every key its body cites, and must not list a key the body never uses. These
tests are offline and fast: the rule checks run on a document built in a
temporary directory, the flag test runs on synthetic findings, and the
whole-corpus check reads files only.
"""

import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import lint_key_sources as tool  # noqa: E402

DOC = """---
id: S3-TEL-99
title: "Test document"
key_sources: [GHGP-S3, GHGP-S2]
---

# Test document

The guidance names a category `[GHGP-S3, §5.5]` and a method `[GHGP-S2]`.
"""


def write_doc(text):
    handle = tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8")
    handle.write(text)
    handle.close()
    return handle.name


class DocumentListTest(unittest.TestCase):
    def test_the_list_is_written_out_and_has_no_glob(self):
        for relative in tool.DOCUMENTS:
            self.assertNotIn("*", relative, "the list must not use a glob: " + relative)
            self.assertRegex(relative, r"^corpus/[a-z0-9-]+\.md$",
                             "the list must hold a corpus document path: " + relative)

    def test_every_listed_document_exists_and_is_listed_once(self):
        self.assertEqual(len(tool.DOCUMENTS), len(set(tool.DOCUMENTS)),
                         "a document is listed twice")
        for relative in tool.DOCUMENTS:
            self.assertTrue((ROOT / relative).exists(), "listed but missing: " + relative)

    def test_every_corpus_chapter_with_a_list_is_in_the_check(self):
        on_disk = sorted(
            path.relative_to(ROOT).as_posix()
            for path in (ROOT / "corpus").glob("*.md")
            if re.search(r"^key_sources:", path.read_text(encoding="utf-8"), re.MULTILINE)
        )
        self.assertEqual(sorted(tool.DOCUMENTS), on_disk,
                         "a corpus document carries a key_sources list and the check does not name it")


class RuleTest(unittest.TestCase):
    def tearDown(self):
        pass

    def lint(self, text, bibliography=("GHGP-S3", "GHGP-S2"), cards=("GHGP-S3", "GHGP-S2")):
        path = write_doc(text)
        try:
            findings = tool.lint_document(path, set(bibliography),
                                          {key: "card-" + key for key in cards}, {})
        finally:
            os.unlink(path)
        return findings

    def test_a_clean_document_has_no_finding(self):
        self.assertEqual([str(f) for f in self.lint(DOC)], [])

    def test_a_body_key_missing_from_the_list_is_a_rule_2_violation(self):
        findings = self.lint(DOC.replace("`[GHGP-S2]`", "`[GHGP-S2]` and `[ITU-SUP57]`"),
                             bibliography=("GHGP-S3", "GHGP-S2", "ITU-SUP57"),
                             cards=("GHGP-S3", "GHGP-S2", "ITU-SUP57"))
        self.assertEqual([(f.rule, f.key) for f in findings], [(2, "ITU-SUP57")])

    def test_a_listed_key_the_body_never_cites_is_a_rule_3_finding(self):
        findings = self.lint(DOC.replace(" and a method `[GHGP-S2]`", ""))
        self.assertEqual([(f.rule, f.key) for f in findings], [(3, "GHGP-S2")])

    def test_a_listed_key_with_no_bibliography_entry_is_a_rule_1_violation(self):
        findings = self.lint(DOC, bibliography=("GHGP-S3",), cards=("GHGP-S3",))
        self.assertEqual([(f.rule, f.key) for f in findings], [(1, "GHGP-S2")])

    def test_a_listed_key_with_no_card_is_a_rule_1_violation(self):
        findings = self.lint(DOC, cards=("GHGP-S3",))
        self.assertEqual([(f.rule, f.key) for f in findings], [(1, "GHGP-S2")])

    def test_each_finding_names_the_file_the_line_and_the_key(self):
        findings = self.lint(DOC.replace(" and a method `[GHGP-S2]`", ""))
        line = str(findings[0])
        self.assertRegex(line, r"\.md:4: rule 3: GHGP-S2:",
                         "the finding must carry the file, the list line and the key")


class ExemptionTest(unittest.TestCase):
    def test_the_one_exempt_key_still_says_so_in_its_bibliography_entry(self):
        text = (ROOT / "corpus/reference/bibliography.md").read_text(encoding="utf-8")
        for key in tool.NO_CARD_REASONS:
            body = re.search(r"^### " + re.escape(key) + r"\s*$(.*?)(?=^### |\Z)",
                             text, re.MULTILINE | re.DOTALL)
            self.assertIsNotNone(body, "the exempt key has no bibliography entry: " + key)
            self.assertIn("no source card", body.group(1).lower(),
                          "the exemption for " + key + " is no longer justified by its entry")


class WholeCorpusTest(unittest.TestCase):
    def test_every_document_passes_rules_1_and_2(self):
        findings, documents, listed = tool.lint_tree(str(ROOT))
        hard = [str(f) for f in findings if f.rule in (1, 2)]
        self.assertEqual(hard, [],
                         "a document cites a key its list omits, or lists a key with no card")
        self.assertEqual(documents, len(tool.DOCUMENTS))
        self.assertGreater(listed, 0)

    def test_the_committed_corpus_lists_no_key_its_body_never_cites(self):
        findings, _documents, _listed = tool.lint_tree(str(ROOT))
        unused = [str(f) for f in findings if f.rule == 3]
        self.assertEqual(unused, [],
                         "a document lists a key its body never cites; trim it or cite it")

    def test_the_committed_corpus_passes_the_check_the_workflow_runs(self):
        self.assertEqual(tool.main(["--check", "--fail-on-unused", "--root", str(ROOT)]), 0,
                         "the check the workflow runs must pass on the committed corpus")

    def test_an_unused_key_fails_only_when_asked(self):
        unused = [tool.Finding(3, "corpus/12-network-energy-efficiency.md", 8, "GHGP-FAQ",
                               "the list names this key and the body never cites it")]
        self.assertEqual(tool.exit_code(unused, check=True, fail_on_unused=True), 1,
                         "an unused key must fail the build when --fail-on-unused is given")
        self.assertEqual(tool.exit_code(unused, check=True, fail_on_unused=False), 0,
                         "an unused key alone must not fail the plain check")

    def test_a_cited_key_missing_from_the_list_still_fails_the_plain_check(self):
        hard = [tool.Finding(2, "corpus/12-network-energy-efficiency.md", 12, "GHGP-FAQ",
                             "the body cites this key and the key-sources list omits it")]
        self.assertEqual(tool.exit_code(hard, check=True, fail_on_unused=False), 1,
                         "rule 2 must fail under --check whether or not the unused flag is set")
        self.assertEqual(tool.exit_code(hard, check=False, fail_on_unused=True), 0,
                         "without --check the tool reports rule 2 and does not fail")


if __name__ == "__main__":
    unittest.main()
