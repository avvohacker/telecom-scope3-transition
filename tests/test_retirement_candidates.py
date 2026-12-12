#!/usr/bin/env python3
"""Guard the derived retirement list on the verification register.

The register computes the list from the corpus. Two guards keep it honest: the
printed list must equal the derived set, and the hand-kept decision file must
not be older than the verdicts it was read against.
"""

import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import build_verification

REGISTER = os.path.join(ROOT, "docs", "sources", "verification.md")
HEADING = "## Cards the corpus never names ("


def printed_files(page):
    """Return the card paths the register prints in its retirement section."""
    start = page.find(HEADING)
    if start == -1:
        raise AssertionError("the register has no section that starts with %r" % HEADING)
    start = page.find("\n", start) + 1
    end = page.find("\n## ", start)
    section = page[start:] if end == -1 else page[start:end]
    section = section.split("### Recorded judgement")[0]
    files = []
    for line in section.splitlines():
        match = re.match(r"^- \*\*(.+?)\*\*", line)
        if match:
            files.append(match.group(1))
    return files


def card_row(key, corpus_keys=(), status="downloaded"):
    """Build one card row of the shape gather_verdicts() returns."""
    return {
        "key": key,
        "corpus_keys": list(corpus_keys),
        "status": status,
        "card_state": "metadata-only" if status == "metadata-only" else "complete",
        "file": key + ".md",
    }


class PageMatchesDerivedSetTest(unittest.TestCase):
    def setUp(self):
        with open(REGISTER, "r", encoding="utf-8") as handle:
            self.page = handle.read()
        results = build_verification.gather_verdicts(
            build_verification.gather_card_data(),
            build_verification.load_verification_state(),
            build_verification.load_report_verdicts()[0],
        )
        decisions = build_verification.load_retirement_decisions() or {}
        kept = {entry.get("key") for entry in decisions.get("entries", []) if isinstance(entry, dict)}
        self.derived = sorted(
            card["file"]
            for card in build_verification.retirement_candidates(
                results,
                build_verification.corpus_named_keys(),
                build_verification.ledger_card_keys(),
            )
            if card["key"] not in kept
        )

    def test_the_page_list_equals_the_derived_list(self):
        printed = sorted(printed_files(self.page))
        missing = [path for path in self.derived if path not in printed]
        extra = [path for path in printed if path not in self.derived]
        self.assertEqual(
            (missing, extra),
            ([], []),
            "the register list and the derived list differ: missing from the page %r, on the page only %r"
            % (missing, extra),
        )

    def test_the_page_prints_the_count_it_lists(self):
        count = len(printed_files(self.page))
        self.assertIn(
            HEADING + str(count) + ",",
            self.page,
            "the heading must print the number of cards the section lists (%d)" % count,
        )

    def test_the_page_quotes_the_rule_it_applies(self):
        self.assertIn(
            build_verification.RETIREMENT_RULE,
            self.page,
            "the register must print the retirement rule word for word, so a reader can check it",
        )

    def test_the_page_says_what_stays_a_recorded_judgement(self):
        self.assertIn(
            "Recorded judgement",
            self.page,
            "the register must say that a kept card is a recorded judgement, not a computation",
        )
        self.assertIn(
            "docs/sources/retirement-decisions.json",
            self.page,
            "the register must name the decision file",
        )


class DecisionFileDateTest(unittest.TestCase):
    def test_the_decision_file_is_not_older_than_the_newest_verdict(self):
        decisions = build_verification.load_retirement_decisions()
        self.assertIsNotNone(
            decisions, "docs/sources/retirement-decisions.json is missing")
        recorded_on = decisions.get("recorded_on")
        self.assertTrue(
            re.fullmatch(r"\d{4}-\d{2}-\d{2}", recorded_on or ""),
            "the decision file must carry a recorded_on date in YYYY-MM-DD form, got %r" % (recorded_on,),
        )
        state = build_verification.load_verification_state() or {}
        _report, report_date = build_verification.load_report_verdicts()
        verdict_dates = [date for date in (state.get("generated"), report_date) if date]
        self.assertTrue(verdict_dates, "no verdict date is recorded, so the decision file cannot be dated")
        newest = max(verdict_dates)
        self.assertGreaterEqual(
            recorded_on,
            newest,
            "docs/sources/retirement-decisions.json was read on %s, older than the newest verdict of %s: "
            "read the decisions again and update recorded_on" % (recorded_on, newest),
        )


class RuleTest(unittest.TestCase):
    def test_a_card_a_chapter_lists_is_not_a_candidate(self):
        self.assertEqual(
            build_verification.retirement_candidates([card_row("a", ["A-KEY"])], {"A-KEY"}, set()),
            [],
        )

    def test_a_card_a_citation_quotes_is_not_a_candidate(self):
        named = build_verification.corpus_named_keys()
        self.assertIn("ITU-L1480", named, "a key cited in a chapter must be in the named set")

    def test_a_card_the_ledger_uses_is_not_a_candidate(self):
        self.assertEqual(
            build_verification.retirement_candidates([card_row("a", ["A-KEY"])], {"A-KEY"}, {"a"}),
            [],
        )

    def test_a_card_nothing_names_is_a_candidate(self):
        rows = build_verification.retirement_candidates([card_row("a", ["A-KEY"])], set(), set())
        self.assertEqual([row["key"] for row in rows], ["a"])

    def test_a_recorded_decision_takes_a_card_off_the_list(self):
        decisions = {
            "recorded_on": "2026-12-12",
            "kept_by": "the repository owner",
            "entries": [{"key": "b", "reason": "the chapter will cite it next month"}],
        }
        section = build_verification.retirement_section(
            [card_row("a"), card_row("b")], decisions, named_keys=set(), ledger_cards=set())
        self.assertIn(HEADING + "1,", section, "one card stays on the list")
        self.assertIn("### Recorded judgement (1)", section)
        self.assertIn("the chapter will cite it next month", section)

    def test_a_decision_file_without_entries_says_so(self):
        section = build_verification.retirement_section(
            [card_row("a")],
            {"recorded_on": "2026-12-12", "kept_by": "the repository owner", "entries": []},
            named_keys=set(),
            ledger_cards=set(),
        )
        self.assertIn("Recorded judgement: none", section)


if __name__ == "__main__":
    unittest.main()
