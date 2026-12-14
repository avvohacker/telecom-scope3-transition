#!/usr/bin/env python3
"""The evidence-coverage page must equal the data and add up.

The page is generated, so a hand edit or a stale run is a failure. The guard
the report promises is explicit here: every total at the top of the page must
equal the sum of the chapter rows under it, and every chapter row must equal the
sum of its four classes. A difference is a failure, not a rounding.

Offline. The test reads committed files and runs the tool; it fetches nothing.
"""

import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import build_evidence_coverage as coverage

TOOL = ROOT / "tools" / "build_evidence_coverage.py"
PAGE = ROOT / "docs" / "reports" / "evidence-coverage.md"


def card(key, status="downloaded", card_state="complete", corpus_keys=()):
    return {
        "key": key,
        "file": key + ".md",
        "status": status,
        "card_state": card_state,
        "corpus_keys": list(corpus_keys),
    }


def context(cards, kinds, entries=None):
    return {
        "cards": cards,
        "index": coverage.card_index(cards),
        "kinds": kinds,
        "entries": entries or {},
        "by_key": {item["key"]: item for item in cards},
    }


class EvidenceCoveragePageTest(unittest.TestCase):
    def setUp(self):
        self.text = PAGE.read_text(encoding="utf-8")

    def test_the_page_matches_the_data(self):
        run = subprocess.run([sys.executable, str(TOOL), "--check"],
                             cwd=str(ROOT), capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)

    def test_the_totals_equal_the_sum_of_the_chapter_rows(self):
        self.assertEqual(
            coverage.sum_problems(self.text), [],
            "a total at the top of docs/reports/evidence-coverage.md does not "
            "equal the sum of the chapter rows: " + " | ".join(coverage.sum_problems(self.text)))

    def test_the_page_prints_every_chapter(self):
        rows = coverage.parse_chapters(self.text)
        self.assertEqual(len(rows), 25,
                         "the page must print one row per numbered chapter, found %d" % len(rows))

    def test_a_changed_total_fails_the_guard(self):
        totals = coverage.parse_totals(self.text)
        label = coverage.LABELS["checked"]
        self.assertIn(label, totals)
        broken = self.text.replace("| %s | %d |" % (label, totals[label]),
                                   "| %s | %d |" % (label, totals[label] + 1), 1)
        problems = coverage.sum_problems(broken)
        self.assertTrue(problems, "a changed total must be reported")
        self.assertIn(label, problems[0])
        self.assertIn("chapter rows sum to", problems[0])

    def test_a_dropped_chapter_row_fails_the_guard(self):
        rows = coverage.parse_chapters(self.text)
        chapter = rows[0]["chapter"]
        broken = "\n".join(line for line in self.text.splitlines()
                           if not line.startswith("| `%s` " % chapter))
        problems = coverage.sum_problems(broken)
        self.assertTrue(problems, "a missing chapter row must be reported")
        self.assertTrue(any(chapter in problem or "chapter rows" in problem for problem in problems),
                        problems)

    def test_the_reconciliation_record_decides_exactly_the_uncovered_keys(self):
        decided = {item["key"] for item in coverage.load_record()["decisions"]}
        uncovered = {row["key"] for row in coverage.parse_uncovered(self.text)}
        self.assertEqual(decided, uncovered,
                         "the record must decide exactly the uncovered keys: "
                         "decided %s, uncovered %s" % (sorted(decided), sorted(uncovered)))

    def test_the_uncovered_list_names_every_uncovered_citation(self):
        totals = coverage.parse_totals(self.text)
        uncovered = coverage.parse_uncovered(self.text)
        expected = (totals[coverage.LABELS["unopened"]]
                    + totals[coverage.LABELS["no-document"]]
                    + totals[coverage.LABELS["unresolvable"]])
        self.assertEqual(len(uncovered), expected,
                         "the list of uncovered citations must hold %d rows, found %d"
                         % (expected, len(uncovered)))
        self.assertEqual([row["number"] for row in uncovered],
                         list(range(1, expected + 1)))
        for row in uncovered:
            with self.subTest(chapter=row["chapter"], line=row["line"]):
                self.assertTrue(row["key"], "an uncovered citation needs a key")
                self.assertTrue(row["why"], "an uncovered citation needs a reason")


def citation_row(chapter, line, key, reference, cls="unresolvable"):
    return {"chapter": chapter, "line": line, "key": key,
            "reference": reference, "class": cls}


def decision(key, kind, card_file="alpha.md", citations=1):
    return {"key": key, "card": card_file, "decision": kind, "citations": citations}


class RecordTest(unittest.TestCase):
    """The reconciliation record must name the cards and the citations that exist."""

    def setUp(self):
        self.index = coverage.card_index([card("alpha")])

    def test_a_missing_decision_is_reported(self):
        rows = [citation_row("corpus/01-x.md", 7, "ALPHA", "[ALPHA, p. 1]")]
        problems = coverage.record_problems(rows, {"decisions": [], "to_correct": []}, self.index)
        self.assertTrue(any("no decision" in problem for problem in problems), problems)

    def test_a_same_document_decision_must_name_the_card_that_declares_the_key(self):
        rows = [citation_row("corpus/01-x.md", 7, "ALPHA", "[ALPHA, p. 1]")]
        good = coverage.record_problems(
            rows, {"decisions": [decision("ALPHA", "same-document")], "to_correct": []}, self.index)
        self.assertEqual(good, [])
        wrong = coverage.record_problems(
            rows, {"decisions": [decision("ALPHA", "same-document", "other.md")], "to_correct": []},
            self.index)
        self.assertTrue(any("does not declare the key" in problem for problem in wrong), wrong)

    def test_a_different_document_decision_needs_one_row_per_citation(self):
        rows = [citation_row("corpus/01-x.md", 7, "ALPHA", "[ALPHA, p. 1]"),
                citation_row("corpus/01-x.md", 7, "ALPHA", "[ALPHA, p. 2]")]
        partial = coverage.record_problems(
            rows,
            {"decisions": [decision("ALPHA", "different-document", citations=2)],
             "to_correct": [{"chapter": "corpus/01-x.md", "line": 7, "key": "ALPHA",
                             "reference": "[ALPHA, p. 1]"}]},
            {})
        self.assertTrue(any("the to-correct list has 1" in problem for problem in partial), partial)
        complete = coverage.record_problems(
            rows,
            {"decisions": [decision("ALPHA", "different-document", citations=2)],
             "to_correct": [{"chapter": "corpus/01-x.md", "line": 7, "key": "ALPHA",
                             "reference": "[ALPHA, p. 1]"},
                            {"chapter": "corpus/01-x.md", "line": 7, "key": "ALPHA",
                             "reference": "[ALPHA, p. 2]"}]},
            {})
        self.assertEqual(complete, [])

    def test_a_to_correct_entry_must_name_a_real_citation(self):
        rows = [citation_row("corpus/01-x.md", 7, "ALPHA", "[ALPHA, p. 1]")]
        problems = coverage.record_problems(
            rows,
            {"decisions": [decision("ALPHA", "different-document")],
             "to_correct": [{"chapter": "corpus/01-x.md", "line": 9, "key": "ALPHA",
                             "reference": "[ALPHA, p. 1]"}]},
            {})
        self.assertTrue(any("no citation at corpus/01-x.md:9" in problem for problem in problems), problems)

    def test_a_decision_for_a_checked_key_is_stale(self):
        rows = [citation_row("corpus/01-x.md", 7, "ALPHA", "[ALPHA, p. 1]", cls="checked")]
        problems = coverage.record_problems(
            rows, {"decisions": [decision("ALPHA", "same-document")], "to_correct": []}, self.index)
        self.assertTrue(any("stale" in problem for problem in problems), problems)


class ClassificationTest(unittest.TestCase):
    def test_a_read_card_is_checked(self):
        cards = [card("read")]
        cls, why, kind = coverage.classify("READ", context(cards, {"read": "page"}))
        self.assertEqual((cls, kind), ("checked", "page"))

    def test_a_value_or_ocr_read_is_checked(self):
        cards = [card("valued")]
        cls, _why, kind = coverage.classify("VALUED", context(cards, {"valued": "value"}))
        self.assertEqual((cls, kind), ("checked", "value"))

    def test_a_held_file_with_no_read_is_never_opened(self):
        cards = [card("unread")]
        cls, _why, _kind = coverage.classify("UNREAD", context(cards, {"unread": "open"}))
        self.assertEqual(cls, "unopened")

    def test_a_card_that_records_no_file_is_no_document(self):
        cards = [card("meta", status="metadata-only", card_state="metadata-only")]
        cls, why, _kind = coverage.classify("META", context(cards, {"meta": "nofile"}))
        self.assertEqual(cls, "no-document")
        self.assertIn("metadata-only", why)

    def test_a_blocked_record_gives_its_own_reason(self):
        cards = [card("blocked")]
        entries = {"blocked": {"key": "blocked", "state": "blocked",
                               "reason": "the site answered 403 to a browser"}}
        cls, why, _kind = coverage.classify(
            "BLOCKED", context(cards, {"blocked": "blocked"}, entries))
        self.assertEqual(cls, "no-document")
        self.assertEqual(why, "the site answered 403 to a browser")

    def test_a_key_no_card_declares_is_not_resolvable(self):
        cls, why, _kind = coverage.classify("GHOST", context([], {}))
        self.assertEqual(cls, "unresolvable")
        self.assertIn("no card declares this key", why)

    def test_a_corpus_key_on_another_card_resolves(self):
        cards = [card("other", corpus_keys=["SHARED"])]
        cls, _why, _kind = coverage.classify("SHARED", context(cards, {"other": "page"}))
        self.assertEqual(cls, "checked")


if __name__ == "__main__":
    unittest.main()
