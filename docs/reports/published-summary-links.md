# Published numbers: links to the verification summary

Date: 2026-12-10

## Result

All 75 published numbers on the 8 number pages now link to their row in
`docs/numbers/verification-summary.md`. The summary has one stable anchor for
each of its 75 data rows.

| Page | Published links | Data rows |
|---|---:|---:|
| `docs/numbers.html` | 1 | 11 |
| `docs/numbers-renewables.html` | 1 | 1 |
| `docs/numbers-recipes.html` | 8 | 17 |
| `docs/numbers-data-centres.html` | 2 | 3 |
| `docs/numbers-company-cards.html` | 52 | 68 |
| `docs/numbers-verification.html` | 9 | 24 |
| `docs/numbers-net12.html` | 1 | 2 |
| `docs/numbers-bib.html` | 1 | 2 |
| **Total** | **75** | **128** |

The other 53 table rows on those pages are not published values. They have no
summary link because the summary covers only the 75 published rows.

## The route

- The summary row has `<a id="row-<id>"></a>` in its first cell. The row id is
  the ledger id, so the anchor is stable across regeneration.
- Each published value has a superscript `note` link beside it. The link opens
  the GitHub-rendered summary file at the row anchor. GitHub prefixes raw HTML
  anchors with `user-content-`; the link uses that rendered form, for example
  `.../verification-summary.md#user-content-row-ef-03`.
- The target file is served as raw Markdown on the site because `docs/.nojekyll`
  is present. That is why the link opens the GitHub view: a relative `.md` link
  from the site would download the source text and would not render the table.

## Reachable summary rows

**75 of 75 data rows** in `docs/numbers/verification-summary.md` are reachable
from a published number. The summary also has its totals table; those totals
are not data rows and are not linked from the number pages.

## HTML form of the 8 pages

Static HTML checks passed on all 8 pages:

- each page has one data table with a `<thead>`;
- every `<th>` has `scope="col"` (8 tables, 56 header cells);
- no table is nested and every table tag is closed;
- all 75 superscript notes contain a link to a `#` anchor;
- all 128 data rows have 7 table cells, and every value is in a `<td>` with a
  `<code>` value cell;
- no `<code>` value sits outside a table cell.

The check also found that the generated pages with a `page.title` had lost the
`<title>` tag: the renderer replaced the whole element with the plain title
text. The renderer now writes `<title>...</title>`. All 18 number pages have a
title after regeneration.

These are static checks. I did not open the pages in a browser, so I did not see
the visual rendering, the click behaviour, or the scroll position after a link.
The GitHub anchor form was checked through the GitHub Markdown API, not by a
browser click.

## Test

`tests/test_published_summary_links.py` has 7 tests:

1. the summary has 75 unique anchors;
2. every published row has exactly one link to its own summary row;
3. a page with a removed link fails;
4. a link to a missing summary anchor fails;
5. all 8 published pages keep the form above;
6. a table without `<thead>` fails;
7. an unclosed table fails.

The test is offline and static. It uses the committed HTML and Markdown only.

## Commands run

```text
python3 -m unittest discover -s tests -p 'test_published_summary_links.py' -v
python3 -m unittest discover -s tests -p 'test_page_ledger_provenance.py' -q
python3 -m unittest discover -s tests -q
python3 tools/build_verification_summary.py --check
```

Result: 7 link tests pass, 8 provenance tests pass, and the full Python suite
passes 230 tests. All 18 committed number pages match their ledgers under
`check_numbers.py --check`; `build_verification_summary.py --check` is current.
The source-status and declared-count checks are unchanged by this work.
