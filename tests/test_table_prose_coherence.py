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
        # Rule E: exact token pair with no ledger row.
        exact = [e for e in result["coincides"] if e.get("rule") == "exact-token"]
        self.assertGreaterEqual(len(exact), 9)
        self.assertTrue(all(e.get("table") and e.get("prose") for e in exact))
        # Before/after is pinned: the first pass counts stay in the report.
        self.assertEqual(tp.PREVIOUS_COUNTS,
                         {"coincides": 115, "diverging": 0, "not_comparable": 274})

    def test_same_sentence_guard_refuses_noun_measures(self):
        # Rule S guard: "113,801 sites" must not take the sentence's MWh.
        occurrences = tp.collect_sentence_occurrences(tp.corpus_files())
        self.assertNotIn(("113801", "mwh"), occurrences)
        self.assertNotIn(("37590", "mwh"), occurrences)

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
