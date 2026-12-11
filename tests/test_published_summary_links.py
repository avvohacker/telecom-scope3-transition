"""Guard the route from a published number to its verification-summary row.

The eight pages that carry the 75 published numbers must put a superscript
link beside every published value. The link must stay on the site: a relative
path to ``docs/rows.html`` with a fragment that names an existing stable
anchor of ``docs/numbers/verification-summary.md``. The same pages must keep
the table form the reader needs: a header, scoped header cells, no nested or
unclosed table, and the published value inside a table cell.

The tests are static and offline. They read committed HTML and Markdown; no
browser, server or network is used.
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUMMARY = ROOT / "docs" / "numbers" / "verification-summary.md"
ROWS = ROOT / "docs" / "rows.html"

ANCHOR_RE = re.compile(
    r'<a id="row-([^"]+)" data-published="(true|false)"></a>'
)
ROW_RE = re.compile(
    r'<tr\b[^>]*data-ledger-row="([^"]+)"[^>]*>(.*?)</tr>', re.DOTALL
)
LINK_RE = re.compile(
    r'<sup class="summary-link">\s*'
    r'<a href="([^"]+)"[^>]*>note</a>\s*</sup>',
    re.DOTALL,
)


def page_paths():
    """Return the committed number pages, including the extra Scope 3 page."""
    registry = json.loads(
        (ROOT / "docs" / "numbers" / "ledgers.json").read_text(encoding="utf-8")
    )
    paths = [ROOT / item["page"] for item in registry["ledgers"]]
    paths.append(ROOT / "docs" / "numbers-scope3.html")
    return paths


def summary_anchors():
    """Return every stable row anchor in the summary."""
    return ["row-" + value for value, _ in ANCHOR_RE.findall(
        SUMMARY.read_text(encoding="utf-8")
    )]


def published_anchors():
    """Return only the anchors for the 75 published numbers."""
    return ["row-" + value for value, published in ANCHOR_RE.findall(
        SUMMARY.read_text(encoding="utf-8")
    ) if published == "true"]


def data_rows(page_text):
    """Return (row id, row HTML) for every data row of every number table."""
    return ROW_RE.findall(page_text)


def link_problems(page_texts, anchors, required_anchors=None, require_all=True):
    """Return missing or broken summary links, plus required rows no page reaches."""
    problems = []
    seen = set()
    required = set(required_anchors if required_anchors is not None else anchors)
    for page_path, page_text in page_texts.items():
        for row_id, row_html in data_rows(page_text):
            anchor = "row-" + row_id
            if anchor not in anchors or anchor not in required:
                continue
            first_cell = re.search(r"<td\b[^>]*>(.*?)</td>", row_html, re.DOTALL)
            links = LINK_RE.findall(first_cell.group(1) if first_cell else "")
            if len(links) != 1:
                problems.append(
                    "%s: row %s has %d summary links, expected one"
                    % (page_path.name, row_id, len(links))
                )
                continue
            href = links[0]
            target, _, fragment = href.partition("#")
            # The href must resolve, from the page's own directory, to the row
            # table of the site, so a click cannot take the reader off the site.
            if not target or (page_path.parent / target).resolve() != ROWS.resolve():
                problems.append(
                    "%s: row %s links to %r, not to the on-site row table"
                    % (page_path.name, row_id, href)
                )
                continue
            if not fragment:
                problems.append(
                    "%s: row %s links to %r with no fragment"
                    % (page_path.name, row_id, href)
                )
                continue
            if fragment not in anchors:
                problems.append(
                    "%s: row %s links to unknown anchor %r"
                    % (page_path.name, row_id, fragment)
                )
            elif fragment != anchor:
                problems.append(
                    "%s: row %s links to %r, not %r"
                    % (page_path.name, row_id, fragment, anchor)
                )
            seen.add(anchor)
    if require_all:
        for anchor in sorted(required):
            if anchor not in seen:
                problems.append("summary row %s is not reachable from a page" % anchor)
    return problems


def form_problems(page_text):
    """Return table-form defects in one number page."""
    problems = []
    if not re.search(r"<title>[^<]+</title>", page_text):
        problems.append("missing title")
    if page_text.count("<table") != page_text.count("</table>"):
        problems.append("unclosed or extra table tag")
    tables = re.findall(r"<table\b[^>]*>(.*?)</table>", page_text, re.DOTALL)
    if len(tables) != 1:
        problems.append("expected one data table, found %d" % len(tables))
    for table in tables:
        if "<table" in table:
            problems.append("nested table")
        if "<thead" not in table:
            problems.append("table has no thead")
        for header in re.findall(r"<th\b[^>]*>", table):
            if not re.search(r"\bscope=\"(?:col|row)\"", header):
                problems.append("table header without scope: %s" % header)
    for sup in re.findall(r"<sup\b.*?</sup>", page_text, re.DOTALL):
        if not re.search(r'<a\b[^>]*href="[^"]+#[^"]+"', sup):
            problems.append("superscript note without an anchor link")
    for row_id, row_html in data_rows(page_text):
        cells = re.findall(r"<td\b[^>]*>(.*?)</td>", row_html, re.DOTALL)
        if len(cells) != 7:
            problems.append("row %s has %d cells, expected 7" % (row_id, len(cells)))
        elif "<code>" not in cells[0]:
            problems.append("row %s has no identified value cell" % row_id)
    if tables:
        outside_cells = re.sub(r"<td\b.*?</td>", "", tables[0], flags=re.DOTALL)
        if "<code>" in outside_cells:
            problems.append("a value code sits outside a table cell")
    return problems


class PublishedSummaryLinksTest(unittest.TestCase):
    """Published values and summary rows must be one connected graph."""

    @classmethod
    def setUpClass(cls):
        cls.pages = page_paths()
        cls.texts = {path: path.read_text(encoding="utf-8") for path in cls.pages}
        cls.anchors = summary_anchors()
        cls.published = published_anchors()

    def test_summary_has_one_anchor_for_each_of_the_163_rows(self):
        self.assertEqual(len(self.anchors), 163, "the summary must have 163 row anchors")
        self.assertEqual(len(set(self.anchors)), 163, "summary anchors must be unique")
        self.assertEqual(len(self.published), 75, "75 rows are published")
        self.assertEqual(len(set(self.published)), 75, "published anchors must be unique")

    def test_every_row_has_a_verdict_or_a_not_verifiable_reason(self):
        text = SUMMARY.read_text(encoding="utf-8")
        rows = [line for line in text.splitlines() if line.startswith("| <a id=\"row-")]
        self.assertEqual(len(rows), 163, "every row needs a summary line")
        for line in rows:
            self.assertTrue(
                "| ok |" in line or "| mismatch |" in line or "| not-verifiable |" in line,
                "row has no status: " + line[:120],
            )
            if "| not-verifiable |" in line:
                self.assertTrue("No extracted text" in line, "missing reason: " + line[:160])

    def test_every_published_number_links_to_its_summary_row(self):
        problems = link_problems(self.texts, self.anchors, self.published)
        self.assertEqual(problems, [], "\n".join(problems))

    def test_a_missing_summary_link_is_rejected(self):
        page_path = next(path for path in self.pages
                         if LINK_RE.search(self.texts[path]))
        broken = self.texts[page_path]
        match = LINK_RE.search(broken)
        broken = broken[:match.start()] + broken[match.end():]
        problems = link_problems({page_path: broken}, self.anchors,
                                  self.published, require_all=False)
        self.assertTrue(
            any("summary links" in problem for problem in problems),
            "a published value without a link must fail: %r" % problems,
        )

    def test_a_link_to_a_missing_summary_row_is_rejected(self):
        page_path = next(path for path in self.pages
                         if LINK_RE.search(self.texts[path]))
        broken = self.texts[page_path].replace(
            "rows.html#row-", "rows.html#row-does-not-exist-", 1
        )
        problems = link_problems({page_path: broken}, self.anchors,
                                  self.published, require_all=False)
        self.assertTrue(
            any("unknown anchor" in problem for problem in problems),
            "a link to a row not in the summary must fail: %r" % problems,
        )

    def test_a_link_to_the_github_summary_is_rejected(self):
        page_path = next(path for path in self.pages
                         if LINK_RE.search(self.texts[path]))
        broken = self.texts[page_path].replace(
            'href="rows.html#row-',
            'href="https://github.com/avvohacker/telecom-scope3-transition/'
            'blob/main/docs/numbers/verification-summary.md#user-content-row-',
            1,
        )
        problems = link_problems({page_path: broken}, self.anchors,
                                  self.published, require_all=False)
        self.assertTrue(
            any("not to the on-site row table" in problem for problem in problems),
            "an absolute link to the GitHub summary must fail: %r" % problems,
        )

    def test_the_eight_published_pages_keep_the_table_form(self):
        with_links = [
            path for path in self.pages
            if "summary-link" in self.texts[path]
        ]
        self.assertEqual(len(with_links), 8, "the 8 published pages must carry links")
        problems = []
        for path in with_links:
            for problem in form_problems(self.texts[path]):
                problems.append("%s: %s" % (path.name, problem))
        self.assertEqual(problems, [], "\n".join(problems))

    def test_a_table_without_a_header_is_rejected(self):
        page_path = next(path for path in self.pages
                         if "summary-link" in self.texts[path])
        broken = self.texts[page_path].replace("<thead>", "<tbody>", 1)
        problems = form_problems(broken)
        self.assertTrue(
            any("no thead" in problem for problem in problems),
            "a data table without a header must fail: %r" % problems,
        )

    def test_an_unclosed_table_is_rejected(self):
        page_path = next(path for path in self.pages
                         if "summary-link" in self.texts[path])
        broken = self.texts[page_path].replace("</table>", "", 1)
        problems = form_problems(broken)
        self.assertTrue(
            any("unclosed" in problem or "expected one" in problem for problem in problems),
            "an unclosed table must fail: %r" % problems,
        )


if __name__ == "__main__":
    unittest.main()
