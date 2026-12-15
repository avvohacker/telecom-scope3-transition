#!/usr/bin/env python3
"""Guard exact punctuation matching in the proposal quote checker.

Whitespace from PDF extraction may differ, but case, commas, hyphens, periods
and other punctuation must match.  A punctuation-only difference is reported
as its own verdict with both versions, never as an exact match.
"""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import check_proposal_quotes as checker


class NormaliseTest(unittest.TestCase):
    def test_line_breaks_and_repeated_spaces_collapse(self):
        self.assertEqual(
            checker.normalise("  one\n\n two\tthree  "),
            "one two three",
        )

    def test_punctuation_and_case_are_kept(self):
        text = "Companies’ “scope 2” take-back, 50% — end."
        self.assertEqual(checker.normalise(text), text)


class ExactMatchTest(unittest.TestCase):
    def test_line_breaks_match_after_normalisation(self):
        pieces = checker.split_pieces("take-back, scope 2.")
        self.assertTrue(
            checker.match_pieces(
                checker.normalise("take-back, scope\n2."),
                pieces,
            )
        )

    def test_comma_change_is_not_exact(self):
        pieces = checker.split_pieces("chosen including, the approach.")
        self.assertFalse(
            checker.match_pieces(
                checker.normalise("chosen, including the approach."),
                pieces,
            )
        )

    def test_hyphen_to_space_is_not_exact(self):
        pieces = checker.split_pieces("take-back")
        self.assertFalse(checker.match_pieces(checker.normalise("take back"), pieces))

    def test_case_change_is_not_exact(self):
        pieces = checker.split_pieces("Criteria 5")
        self.assertFalse(checker.match_pieces(checker.normalise("criteria 5"), pieces))


class PunctuationMatchTest(unittest.TestCase):
    def test_comma_move_returns_the_source_version(self):
        self.assertEqual(
            checker.match_pieces_punctuation(
                checker.normalise("chosen, including the approach."),
                checker.split_pieces("chosen including, the approach."),
            ),
            "chosen, including the approach.",
        )

    def test_hyphen_and_space_differ_only_by_punctuation(self):
        self.assertEqual(
            checker.match_pieces_punctuation(
                checker.normalise("take-back"),
                checker.split_pieces("take back"),
            ),
            "take-back",
        )

    def test_quote_style_differs_only_by_punctuation(self):
        self.assertEqual(
            checker.match_pieces_punctuation(
                checker.normalise("termed “scope 2” now"),
                checker.split_pieces('termed "scope 2" now'),
            ),
            "termed “scope 2” now",
        )

    def test_period_difference_is_punctuation_only(self):
        self.assertEqual(
            checker.match_pieces_punctuation(
                checker.normalise("an indirect emissions source (along"),
                checker.split_pieces("an indirect emissions source."),
            ),
            "an indirect emissions source",
        )

    def test_case_change_is_not_punctuation_only(self):
        self.assertIsNone(
            checker.match_pieces_punctuation(
                checker.normalise("criteria 5"),
                checker.split_pieces("Criteria 5"),
            )
        )

    def test_word_change_is_not_punctuation_only(self):
        self.assertIsNone(
            checker.match_pieces_punctuation(
                checker.normalise("chosen, including the approach."),
                checker.split_pieces("chosen, including a approach."),
            )
        )

    def test_extra_word_is_not_punctuation_only(self):
        self.assertIsNone(
            checker.match_pieces_punctuation(
                checker.normalise("chosen, including the approach."),
                checker.split_pieces("chosen, including the old approach."),
            )
        )


class CheckerCliTest(unittest.TestCase):
    def run_sheet(self, page_text, passage):
        sheet = (
            "| ID | Location | Exiting text | Entering text | SHA-256 (exiting) | "
            "SHA-256 (entering) | Kind | Source passage (verbatim, with page) |\n"
            "|---:|---|---|---|---|---|---|---|\n"
            f"| 1 | loc | old | new `[GHGP-S2, p. 5]` | x | y | mechanical | {passage} |\n"
        )
        page = checker.ArchivePage(
            printed=5,
            marker=None,
            text=page_text,
            source=Path("/tmp/check-proposal-quotes-fixture.txt"),
        )
        out = io.StringIO()
        with tempfile.TemporaryDirectory() as tmp, (
            mock.patch.object(
                checker, "source_files_for_key", return_value=[page.source]
            )
        ), mock.patch.object(checker, "load_pages", return_value=[page]):
            sheet_path = Path(tmp) / "sheet.md"
            sheet_path.write_text(sheet, encoding="utf-8")
            with contextlib.redirect_stdout(out):
                rc = checker.main(["--sheet", str(sheet_path), "--check"])
        return rc, out.getvalue()

    def test_exact_match_with_pdf_line_break_is_found(self):
        rc, out = self.run_sheet(
            "The quick, brown\n fox jumps.",
            "The quick, brown fox jumps. (p. 5)",
        )
        self.assertEqual(rc, 0, out)
        self.assertIn("Found at named page: 1", out)
        self.assertIn("Found with different punctuation: 0", out)

    def test_comma_difference_is_reported_separately_with_both_versions(self):
        rc, out = self.run_sheet(
            "The quick, brown fox jumps.",
            "The quick brown, fox jumps. (p. 5)",
        )
        self.assertEqual(rc, 1, out)
        self.assertIn("Found at named page: 0", out)
        self.assertIn("Found with different punctuation: 1", out)
        self.assertIn("proposal: The quick brown, fox jumps.", out)
        self.assertIn("source  : The quick, brown fox jumps.", out)
        self.assertIn("1 with different punctuation", out)

    def test_hyphen_to_space_is_reported_as_different_punctuation(self):
        rc, out = self.run_sheet(
            "A take-back scheme works.",
            "A take back scheme works. (p. 5)",
        )
        self.assertEqual(rc, 1, out)
        self.assertIn("Found with different punctuation: 1", out)
        self.assertIn("proposal: A take back scheme works.", out)
        self.assertIn("source  : A take-back scheme works.", out)

    def test_case_difference_is_not_found_not_punctuation_difference(self):
        rc, out = self.run_sheet(
            "criteria 5 applies.",
            "Criteria 5 applies. (p. 5)",
        )
        self.assertEqual(rc, 1, out)
        self.assertIn("Not found: 1", out)
        self.assertIn("Found with different punctuation: 0", out)


if __name__ == "__main__":
    unittest.main()
