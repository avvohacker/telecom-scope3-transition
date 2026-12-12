#!/usr/bin/env python3
"""Guard the choice between several PDFs on one page.

The selector used to take the first address out of a `set`, so the same card
could be read from a different file on the same page on two runs: on
2026-12-12 a DESNZ card that holds the methodology report was read from the
major-changes report and answered `mismatch`. These tests pin the three rules
that replace it, offline and without a download:

1. the candidates come back sorted, so the same page gives the same list;
2. a link that names another document ranks behind one that does not, and the
   measure is the words in the file name that the card title lacks;
3. a page with no PDF link says so instead of returning a silent None.

The tests call the pure functions only. `choose_pdf` adds a content-type check,
which needs the network, so it is not called here.
"""

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

import verify_sources as tool  # noqa: E402

GOVUK_PAGE = b"""
<a href="https://assets.publishing.service.gov.uk/media/6a294054/2026-GHG-conversion-factors-methodology-report.pdf">Methodology</a>
<a href="https://assets.publishing.service.gov.uk/media/6a294065/2026-GHG-conversion-factors-major-changes-report.pdf">Major changes</a>
<a href="https://assets.publishing.service.gov.uk/media/6a29392b/ghg-conversion-factors-2026-full-set.xlsx">Full set</a>
"""

TITLE = "DESNZ Greenhouse Gas Reporting: Conversion Factors 2026, Methodology Paper"


def base(url):
    return url.rsplit("/", 1)[-1]


class CandidateListTest(unittest.TestCase):
    def test_the_list_is_sorted_and_holds_only_pdf_links(self):
        candidates = tool.pdf_candidates(GOVUK_PAGE)
        self.assertEqual(candidates, sorted(candidates), "the list must be sorted")
        self.assertEqual(len(candidates), 2, "the spreadsheet is not a PDF")
        self.assertTrue(all(url.endswith(".pdf") for url in candidates))

    def test_the_same_address_twice_is_listed_once(self):
        page = GOVUK_PAGE + b'<a href="https://example.org/a.pdf">again</a>' * 2
        self.assertEqual(tool.pdf_candidates(page).count("https://example.org/a.pdf"), 1)

    def test_a_page_with_no_pdf_link_offers_nothing(self):
        self.assertEqual(tool.pdf_candidates(b"<p>no files here</p>"), [])


class RankingTest(unittest.TestCase):
    def test_the_link_that_does_not_name_another_document_comes_first(self):
        candidates = tool.pdf_candidates(GOVUK_PAGE)
        ranked = [base(url) for url in tool.rank_pdf_candidates(candidates, TITLE)]
        self.assertEqual(
            ranked[0], "2026-GHG-conversion-factors-methodology-report.pdf",
            "the methodology report must rank before the major-changes report")

    def test_the_measure_counts_the_words_the_title_lacks(self):
        methodology = "https://example.org/2026-GHG-conversion-factors-methodology-report.pdf"
        major = "https://example.org/2026-GHG-conversion-factors-major-changes-report.pdf"
        self.assertLess(tool.extra_words(methodology, TITLE),
                        tool.extra_words(major, TITLE))

    def test_the_order_is_the_same_whatever_order_the_page_gives(self):
        candidates = tool.pdf_candidates(GOVUK_PAGE)
        forwards = tool.rank_pdf_candidates(candidates, TITLE)
        backwards = tool.rank_pdf_candidates(list(reversed(candidates)), TITLE)
        self.assertEqual(forwards, backwards,
                         "the ranking must not depend on the input order")

    def test_a_tie_falls_back_to_the_sorted_address(self):
        a = "https://example.org/a/report.pdf"
        b = "https://example.org/b/report.pdf"
        ranked = tool.rank_pdf_candidates([b, a], TITLE)
        self.assertEqual(ranked, [a, b], "a tie is broken by the sorted address")


class CallSiteTest(unittest.TestCase):
    def test_the_old_first_of_a_set_selector_is_gone(self):
        with open(os.path.join(ROOT, "tools", "verify_sources.py"),
                  encoding="utf-8") as handle:
            source = handle.read()
        self.assertNotIn("def find_pdf_in_html", source,
                         "the set-order selector must not come back")
        self.assertIn("rank_pdf_candidates", source)


if __name__ == "__main__":
    unittest.main()
