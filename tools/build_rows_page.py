#!/usr/bin/env python3
"""Publish the verification summary as a page of the site, with row anchors.

The published number pages carry 75 superscript links of the form
`#row-<id>`. They pointed at the GitHub rendering of
`docs/numbers/verification-summary.md`, so no page of the site carried the
anchor. This tool writes `docs/rows.html`: one table row per ledger row of the
18 number pages, each row carrying `id="row-<id>"` exactly as the link names
it, beside the row identifier, the value as published, the unit, the source
card and locator, and the row's state.

The state is the status the summary gives the row. A row without a status is
printed `unclassified`; the tool never invents one.

The page reports. It decides nothing and corrects no claim: it reads the
committed summary and the committed ledgers, and writes nothing else.

Usage:
    python3 tools/build_rows_page.py            # write docs/rows.html
    python3 tools/build_rows_page.py --check    # exit 1 if the page is stale
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUMMARY = ROOT / "docs" / "numbers" / "verification-summary.md"
REGISTRY = ROOT / "docs" / "numbers" / "ledgers.json"
EXTRA_LEDGER = ROOT / "docs" / "numbers" / "scope3-totals.json"
PAGE = ROOT / "docs" / "rows.html"

ROW_RE = re.compile(
    r'^\|?\s*<a id="row-(?P<id>[^"]+)" data-published="(?P<published>true|false)"></a>'
    r"\s+(?P<row_id>[^|]+?)\s*\|(?P<value>[^|]*)\|(?P<card>[^|]*)\|"
    r"(?P<page>[^|]*)\|(?P<evidence>[^|]*)\|(?P<status>[^|]*)\|"
    r"(?P<published_col>[^|]*)\|(?P<reason>[^|]*)\|"
)

STATE = {
    "ok": "ok",
    "mismatch": "mismatch",
    "not-verifiable": "not verifiable",
}


def esc(text: str) -> str:
    return html.escape(text.strip(), quote=True)


def ledger_units() -> dict[str, str]:
    """Return {row id: unit} from the 18 number ledgers."""
    units: dict[str, str] = {}
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    paths = [ROOT / item["ledger"] for item in registry["ledgers"]]
    paths.append(EXTRA_LEDGER)
    for path in paths:
        data = json.loads(path.read_text(encoding="utf-8"))
        for row in data.get("rows") or []:
            row_id = row.get("id")
            if row_id:
                units[str(row_id)] = str(row.get("unit") or "")
    return units


def summary_rows() -> list[dict[str, str]]:
    """Return one record per row line of the summary, in file order."""
    rows = []
    for line in SUMMARY.read_text(encoding="utf-8").splitlines():
        match = ROW_RE.match(line.strip())
        if not match:
            continue
        rows.append({key: value.strip() for key, value in match.groupdict().items()})
    return rows


def build() -> str:
    rows = summary_rows()
    units = ledger_units()
    published = [row for row in rows if row["published"] == "true"]
    states: dict[str, int] = {}
    lines = [
        "<!doctype html>",
        '<html lang="en">',
        "<head>",
        '  <meta charset="utf-8">',
        '  <meta name="viewport" content="width=device-width, initial-scale=1">',
        "  <title>Row verification summary · Scope 3 in Telecommunications</title>",
        '  <meta name="description" content="Every ledger row behind the number pages: its anchor, the value as published, the unit, the source card and locator, and its state.">',
        '  <link rel="canonical" href="https://avvohacker.github.io/telecom-scope3-transition/rows.html">',
        '  <meta property="og:type" content="website">',
        '  <meta property="og:title" content="Row verification summary">',
        '  <meta property="og:url" content="https://avvohacker.github.io/telecom-scope3-transition/rows.html">',
        '  <link rel="stylesheet" href="assets/style.css?v=20261209a">',
        "</head>",
        "<body>",
        '  <header class="site-header">',
        '    <a class="site-title" href="index.html">Scope 3 in Telecommunications</a>',
        "    <nav>",
        '      <a href="findings.html">Findings</a>',
        '      <a href="verification.html">Verification</a>',
        '      <a href="estimates.html">Estimates</a>',
        '      <a href="method.html">Method</a>',
        '      <a href="corpus.html">Corpus</a>',
        '      <a href="sources.html">Sources</a>',
        '      <a href="data.html">Data</a>',
        '      <a href="gaps.html">Gaps</a>',
        '      <a href="search.html">Search</a>',
        '      <a href="about.html">About</a>',
        "    </nav>",
        "  </header>",
        "",
        "  <main>",
        '    <p class="kicker">Numbers · Row summary</p>',
        "    <h1>The verification summary, row by row</h1>",
        '    <p class="lede">The number pages link a published value to a row with a fragment of the form <code>#row-&lt;id&gt;</code>. This page carries every one of those anchors, so the fragment lands on the row instead of leaving the site. Each row prints the identifier, the value as the ledger publishes it, the unit, the source card and the locator, and the state the summary records.</p>',
        "",
        "    <section>",
        "      <h2>What this page is</h2>",
        f"      <p>{len(rows)} rows, one per ledger row of the eighteen number pages; {len(published)} published rows carry a value on a page. This page reports; it decides nothing and corrects no claim.</p>",
        '      <p class="small">The source is <a href="https://github.com/avvohacker/telecom-scope3-transition/blob/main/docs/numbers/verification-summary.md">docs/numbers/verification-summary.md</a>, rebuilt by <code>tools/build_rows_page.py</code>. A row whose summary line carries no status is printed <code>unclassified</code>.</p>',
        "    </section>",
        "",
        "    <section>",
        "      <h2>Rows</h2>",
        '      <div class="table-scroll">',
        '        <table class="company-table" id="rows-table">',
        "          <thead>",
        "            <tr>",
        '              <th scope="col">Row</th>',
        '              <th scope="col">Value as published</th>',
        '              <th scope="col">Unit</th>',
        '              <th scope="col">Source document</th>',
        '              <th scope="col">Page or cell</th>',
        '              <th scope="col">State</th>',
        "            </tr>",
        "          </thead>",
        "          <tbody>",
    ]
    for row in rows:
        state = STATE.get(row["status"], "unclassified")
        if state not in states:
            states[state] = 0
        states[state] += 1
        unit = units.get(row["id"], "")
        locator = row["page"]
        if re.fullmatch(r"\d+", locator):
            locator = "p. " + locator
        lines.append(
            '            <tr id="row-%s">'
            "<td><code>%s</code></td><td><code>%s</code></td><td>%s</td>"
            "<td><code>%s</code></td><td>%s</td><td>%s</td></tr>"
            % (
                esc(row["id"]),
                esc(row["id"]),
                esc(row["value"]),
                esc(unit),
                esc(row["card"]),
                esc(locator),
                esc(state),
            )
        )
    lines += [
        "          </tbody>",
        "        </table>",
        "      </div>",
        "    </section>",
        "",
        "    <footer>",
        '      <p>Version 0.6 · 11 December 2026 · <a href="https://github.com/avvohacker/telecom-scope3-transition/blob/main/LICENSE">All rights reserved</a>.</p>',
        '      <p><a href="verification.html">Verification register</a> · <a href="numbers.html">Number checks</a> · <a href="method.html">Method</a></p>',
        "    </footer>",
        "  </main>",
        "</body>",
        "</html>",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="exit 1 if docs/rows.html is not the current render")
    args = parser.parse_args()
    rendered = build()
    if args.check:
        if not PAGE.is_file() or PAGE.read_text(encoding="utf-8") != rendered:
            print(f"{PAGE.relative_to(ROOT)} is stale; run python3 tools/build_rows_page.py",
                  file=sys.stderr)
            return 1
        print(f"OK: {PAGE.relative_to(ROOT)} is current")
        return 0
    PAGE.write_text(rendered, encoding="utf-8")
    rows = summary_rows()
    print("Wrote %s: %d rows, %d published anchors"
          % (PAGE.relative_to(ROOT), len(rows),
             sum(1 for row in rows if row["published"] == "true")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
