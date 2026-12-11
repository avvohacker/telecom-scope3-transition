"""Guard for the table/prose coherence report (tools/check_table_prose.py).

The report must always be the current output of the tool, it must list
zero diverging quantities today, and every quantity whose summary row is
the reference must name that row. The deliberate-break test edits a copy
of the corpus, never the originals.
"""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_table_prose as tp  # noqa: E402


class TestTableProseCoherence(unittest.TestCase):

    def test_report_matches_tool_output(self):
        result = tp.run_comparison()
        self.assertEqual(result["counts"]["diverging"], 0,
                         "diverging quantities found: %s" %
                         [e.get("label") for e in result["diverging"]])
        committed = (ROOT / "docs/reports/table-prose-coherence.md")\
            .read_text(encoding="utf-8")
        self.assertEqual(committed, tp.render_report(result),
                         "regenerate docs/reports/table-prose-coherence.md "
                         "with: python3 tools/check_table_prose.py")
        self.assertIn("Coincides (table and prose, same value) | %d |"
                      % result["counts"]["coincides"], committed)
        self.assertIn("Diverges (table and prose, different values) | 0 |",
                      committed)

    def test_header_unit_rule_moves_quantities(self):
        # Rule H: a cell whose unit stands in the header joins its prose
        # restatement (ora-01: table cell 1,063,777 vs prose "1,063,777 tCO2e").
        result = tp.run_comparison()
        moved = [e for e in result["coincides"] if e.get("rule") == "header-unit"]
        self.assertGreaterEqual(len(moved), 31)
        ora = [e for e in moved if e["label"].startswith("1063777")]
        self.assertEqual(len(ora), 1)
        self.assertEqual(ora[0]["rows"], ["ora-01"])
        self.assertTrue(any(o.get("rule") == "header-unit"
                            for o in ora[0].get("table", [])))
        # Rule E: exact token pair with no ledger row. A printed range has
        # no quantity of its own, so 10-20 and 80-160 leave 7 rows, not 9.
        exact = [e for e in result["coincides"] if e.get("rule") == "exact-token"]
        self.assertGreaterEqual(len(exact), 7)
        self.assertTrue(all(e.get("table") and e.get("prose") for e in exact))
        # Before/after is pinned: the first pass counts stay in the report.
        self.assertEqual(tp.PREVIOUS_COUNTS,
                         {"coincides": 115, "diverging": 0, "not_comparable": 274})

    def test_taxonomy_splits_table_only_and_unit_unknown(self):
        # Fifth pass: the 234 mixed two things. 135 live only in card
        # tables with no prose counterpart (nothing to compare, not a
        # defect); 6 have no unit word next to the printed value
        # (unit unknown, a true scan limit, each with its full line);
        # 88 stay truly not comparable. The five counts sum to 385.
        result = tp.run_comparison()
        table_only, unit_unknown, true_nc = tp.taxonomy_counts(result)
        self.assertEqual(len(table_only), 135)
        self.assertEqual(len(unit_unknown), 6)
        self.assertEqual(len(true_nc), 88)
        total = (result["counts"]["coincides"] + result["counts"]["diverging"]
                 + len(true_nc) + len(table_only) + len(unit_unknown))
        self.assertEqual(total, 385)
        for entry in unit_unknown:
            self.assertTrue(entry.get("unit_search"))
            self.assertFalse(entry["unit_search"].get("found"))
        # Sixth pass: four of the six quantities whose unit stands
        # next to the value are now joined by the shared-clause rule;
        # two (the site and tower counts) stay unjoined, for the
        # reason the rule states
        found = [e for e in result["not_comparable"]
                 if tp.reason_group(e.get("reason", "")).startswith("unit found")]
        self.assertEqual(len(found), 2)
        committed = (ROOT / "docs/reports/table-prose-coherence.md")\
            .read_text(encoding="utf-8")
        self.assertIn("Table only, no prose counterpart | 135 |", committed)
        self.assertIn("Unit unknown | 6 |", committed)
        self.assertIn("Not comparable (true) | 88 |", committed)
        self.assertIn("Total | 385 |", committed)
        self.assertIn("## Unit unknown quantities", committed)

    def test_shared_clause_rule_joins_regional_intensities(self):
        # Rule C (sixth pass): a bare regional value takes the single
        # unit expression of its clause run. "2.0 in Europe" after
        # "11.0 MWh per communications site" joins as MWh per site;
        # the counts "113,801 sites" and "37,590 towers" refuse,
        # because an energy unit stands in the same sentence.
        clauses = tp.collect_sentence_occurrences(tp.corpus_files())
        self.assertIn(("2", "mwh per site"), clauses)
        self.assertIn(("1.9", "mwh per site"), clauses)
        self.assertIn(("0.5", "mwh per site"), clauses)
        self.assertIn(("53.1", "mwh per site"), clauses)
        self.assertNotIn(("113801", "sites"), clauses)
        self.assertNotIn(("37590", "towers"), clauses)
        result = tp.run_comparison()
        joined = [e for e in result["not_comparable"]
                  if tp.reason_group(e.get("reason", ""))
                  .startswith("unit joined")]
        self.assertEqual(len(joined), 4)
        counts = result["counts"]
        self.assertEqual(counts["coincides"] + counts["diverging"]
                         + counts["not_comparable"], 385)
        committed = (ROOT / "docs/reports/table-prose-coherence.md")\
            .read_text(encoding="utf-8")
        self.assertIn("## Factor gaps closed", committed)
        for marker in ("520.58", "9.00687", "0.07835", "0.15282",
                       "DESNZ 2026"):
            self.assertIn(marker, committed)

    def test_named_factor_must_print_its_value(self):
        # Seventh pass: a fenced formula that multiplies by a named
        # factor is judged; descriptive formulas are not. Every DESNZ
        # workbook factor kind the ledger registers must print its
        # (value, unit) in the corpus. The owner decided on 2026-12-11
        # that the last four, printed in Recipes 7, 8 and 9, are no
        # longer gaps; the unregistered factors (supplier footprints,
        # EEIO values) have no fixed value to print.
        lines = tp.formula_factor_lines()
        self.assertGreaterEqual(len(lines), 30)
        for relative, number, text in lines:
            self.assertTrue(
                any(w in text.lower()
                    for w in ("factor", "footprint", "eeio")),
                "%s:%d names no factor: %s" % (relative, number, text))
        printed, gaps = tp.factor_value_gaps()
        self.assertEqual(gaps, [],
                         "a published DESNZ factor the recipes multiply by "
                         "must print its value in the corpus: %r"
                         % [g["label"] for g in gaps])
        labels = {p["label"] for p in printed}
        for label in ("0.13096 kgco2e per kwh", "0.03682 kgco2e per kwh",
                      "2.58354 kgco2e per litre",
                      "0.17265 kgco2e per vehicle-kilometre",
                      "0.07835 kgco2e per tonne-kilometre",
                      "520.58 kgco2e per tonne",
                      "9.00687 kgco2e per tonne",
                      "0.15282 kgco2e per passenger-kilometre"):
            self.assertIn(label, labels)
        committed = (ROOT / "docs/reports/table-prose-coherence.md")\
            .read_text(encoding="utf-8")
        self.assertIn("## Factor gaps", committed)
        for label in labels:
            if label.split()[0] in ("0.13096", "0.03682", "2.58354", "0.17265",
                                    "0.07835", "520.58", "9.00687", "0.15282"):
                self.assertIn(label.split()[0], committed)

    def test_range_bounds_are_not_quantities(self):
        # Rule E reads a printed range as one expression: neither bound is
        # a quantity of its own, on either side of the dash, hyphen or "to".
        # 20 MtCO2e is the upper bound of 10-20 and 160 MtCO2e of 80-160.
        for text in (
            "L.1024 modem reuse avoids about 10-20 MtCO2e per year.",
            "L.1024 lifetime extension avoids 80-160 MtCO2e globally.",
            "L.1024 modem reuse avoids about 10 to 20 MtCO2e per year.",
            "| Scope | 80-160 MtCO2e |",
            "| Scope | 10\u201320 MtCO2e |",
            "| Scope | 20 MtCO2e to 30 MtCO2e |",
        ):
            self.assertEqual(tp.scan_line_tokens(text), [],
                             "a range bound was counted as a quantity: %r" % text)
        standalone = tp.scan_line_tokens("L.1024 modem reuse avoids 20 MtCO2e per year.")
        self.assertEqual(len(standalone), 1,
                         "a standalone 20 MtCO2e must stay a quantity")
        self.assertEqual(standalone[0][0], "20")
        # A time series is not a range: the year does not make the value a bound.
        self.assertEqual(
            len(tp.scan_line_tokens("It fell from 2023 to 8.540 MtCO2e in 2024.")),
            1, "a year before 'to' must not turn the value into a range bound")

    def test_same_sentence_guard_refuses_noun_measures(self):
        # Rule S guard: "113,801 sites" must not take the sentence's MWh.
        occurrences = tp.collect_sentence_occurrences(tp.corpus_files())
        self.assertNotIn(("113801", "mwh"), occurrences)
        self.assertNotIn(("37590", "mwh"), occurrences)

    def test_unprovenanced_guard(self):
        # Every prose-only quantity carries a summary row, and every
        # unanchored quantity is either anchored (Rule A, or found in
        # the declared source text) or listed in the dedicated
        # register with its search outcome. A new prose number with
        # neither must fail here.
        result = tp.run_comparison()
        self.assertEqual(tp.unprovenanced_gaps(result), [])
        register = (ROOT / "docs/reports/unprovenanced-numbers.md")\
            .read_text(encoding="utf-8")
        _, _, unanchored = result["parts"]["unanchored"]
        anchored = [e for e in unanchored if e.get("anchor")]
        self.assertEqual(len(anchored), 4)
        self.assertEqual({e["anchor"] for e in anchored},
                         {"tim-05", "eq-09", "eq-15", "vz-05"})
        # Fourth pass: of the 24 listed in the third pass, 22 are found
        # in their declared source document; 2 were searched there and
        # not found, with pages checked recorded in the register.
        source_anchored = [e for e in unanchored if e.get("source_anchor")]
        self.assertEqual(len(source_anchored), 22)
        for entry in source_anchored:
            rec = entry["source_anchor"]
            self.assertIn(rec["document"], register)
            self.assertIn(entry["label"], register)
        unprov = [e for e in unanchored
                  if e.get("disposition") == "unprovenanced"]
        self.assertEqual(len(unprov), 2)
        self.assertEqual({e["label"] for e in unprov},
                         {"0.005 mtco2e", "2.193 mtco2e"})
        for entry in unprov:
            self.assertIn(entry["label"], register)
            self.assertIn("pages checked", register)
            searched = entry.get("source_search") or {}
            self.assertGreater(searched.get("pages_checked", 0), 0)
        # Eighth pass: the 20 table-only quantities with no ledger row
        # were re-searched in every ledger at scale and re-checked in
        # their declared source text. 4 anchor by register row (Rule
        # A), 14 in the source text, 2 searched everywhere and not
        # found; all 20 stay table-only in the taxonomy, total 385.
        twenty = [e for e in result["not_comparable"]
                  if str(e.get("reason", "")).startswith(
                      "table only, and no ledger row")]
        self.assertEqual(len(twenty), 20)
        self.assertEqual({e["label"] for e in twenty if e.get("anchor")},
                         {"0.032 mtco2e", "0.264 mtco2e", "1.624 mtco2e",
                          "11.999 mtco2e"})
        self.assertEqual(len([e for e in twenty if e.get("source_anchor")]), 14)
        self.assertEqual(
            {e["label"] for e in twenty
             if e.get("disposition") == "unprovenanced"},
            {"0.005 mtco2e", "2.193 mtco2e"})
        for entry in twenty:
            if entry.get("disposition") == "unprovenanced":
                searched = entry.get("source_search") or {}
                self.assertGreater(searched.get("pages_checked", 0), 0,
                                   entry["label"])
                self.assertIn(entry["label"], register)
        prose_only = result["prose_only"]
        self.assertEqual(len(prose_only), 32)
        self.assertTrue(all(e.get("rows") for e in prose_only),
                        "prose-only quantity without a summary row: %s"
                        % [e["label"] for e in prose_only if not e.get("rows")])

    def test_unprovenanced_guard_catches_a_new_prose_number(self):
        # Deliberate break on a copy: a new prose-only MtCO2e figure with
        # no anchor and no register entry must be reported as a gap.
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "repo"
            ignore = shutil.ignore_patterns(".git", ".verify", "__pycache__",
                                            "*.pyc", "node_modules")
            shutil.copytree(ROOT, work, ignore=ignore)
            cards = work / "corpus/reference/company-data-cards.md"
            text = cards.read_text(encoding="utf-8")
            cards.write_text(text + "\nA new prose figure of 9.876 MtCO2e "
                             "with no ledger row.\n", encoding="utf-8")
            saved_root = tp.ROOT
            try:
                tp.ROOT = work
                result = tp.run_comparison()
                gaps = tp.unprovenanced_gaps(
                    result, work / "docs/reports/unprovenanced-numbers.md")
                self.assertIn("9.876 mtco2e", gaps)
            finally:
                tp.ROOT = saved_root

    def test_token_coincidences_name_summary_rows(self):
        result = tp.run_comparison()
        token_entries = [e for e in result["coincides"] if e.get("rows")]
        self.assertTrue(token_entries)
        for entry in token_entries:
            for row_id in entry["rows"]:
                self.assertIn(row_id, tp.parse_summary(),
                              "summary row %s missing" % row_id)

    def test_deliberate_divergence_is_caught(self):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "repo"
            ignore = shutil.ignore_patterns(".git", ".verify", "__pycache__",
                                            "*.pyc", "node_modules")
            shutil.copytree(ROOT, work, ignore=ignore)
            cards = work / "corpus/reference/company-data-cards.md"
            text = cards.read_text(encoding="utf-8")
            # Break the prose restatement of one printed total only
            # (AT&T location-based Scope 2, 2025: table 4,553,005 tCO2e).
            broken = text.replace("4,553,005 tCO2e for 2025",
                                  "4,653,005 tCO2e for 2025", 1)
            self.assertNotEqual(broken, text)
            cards.write_text(broken, encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, "tools/check_table_prose.py", "--check"],
                cwd=work, capture_output=True, text=True, timeout=120)
            self.assertNotEqual(proc.returncode, 0,
                                "check passed on a broken corpus:\n%s%s"
                                % (proc.stdout, proc.stderr))
            regen = subprocess.run(
                [sys.executable, "tools/check_table_prose.py"],
                cwd=work, capture_output=True, text=True, timeout=120)
            self.assertEqual(regen.returncode, 0, regen.stderr)
            report = (work / "docs/reports/table-prose-coherence.md")\
                .read_text(encoding="utf-8")
            self.assertIn("AT&T, 2025, Scope 2 location", report)
            self.assertIn("Diverges (table and prose, different values) | 1 |",
                          report)


if __name__ == "__main__":
    unittest.main()
