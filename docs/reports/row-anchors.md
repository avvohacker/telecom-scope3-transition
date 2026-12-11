# Row anchors on the served site

Date: 2026-12-11. Question: do the `row-<id>` links on the published pages
reach a row anchor on the served site, and does the row exist in the register?
No site page and no value was changed by this audit.

## Method

The audit read the live site, not the local files. It fetched all 34 pages from
`https://avvohacker.github.io/telecom-scope3-transition/<page>.html` (every
fetch returned HTTP 200), then extracted:

- every `id` attribute on those pages: 143 in total;
- every `href` whose fragment is `#row-...` or `#user-content-row-...`.

For each link it checked three things: the target page, the fragment on that
page, and the row id in the register (`docs/numbers/*.json`, 155 row ids). It
also fetched the actual destination page, the GitHub-rendered
`docs/numbers/verification-summary.md`, and extracted its 155
`user-content-row-...` ids.

## What the links are

All 75 links are absolute links to
`https://github.com/avvohacker/telecom-scope3-transition/blob/main/docs/numbers/verification-summary.md#user-content-row-<id>`.
None points to a page of the site. The served pages carry 0 `row-` ids: the
only ids are page-structure ids such as `numbers-table`. The summary page that
holds the anchors is a Markdown file in the register, and it is not published
as a site page.

GitHub renders the raw `<a id="row-<id>">` anchors of that Markdown file with a
`user-content-` prefix, so `#user-content-row-<id>` is the correct fragment for
the destination.

## Counts

| Item | Count |
|---|---:|
| pages fetched from the live site | 34 |
| `id` attributes on those pages | 143 |
| `row-` ids on those pages | 0 |
| row links found | 75 |
| unique row ids in those links | 75 |
| pages that carry them | 8 |
| internal row links (same page or another site page) | 0 |
| resolve on the served site | 0 |
| do not resolve because the id is missing on a site page | 0 |
| do not resolve because the destination page is not on the site | 75 |
| resolve at the actual destination (GitHub) | 75 |
| do not resolve at the destination because the id is missing | 0 |
| links whose row id exists in the register | 75 |
| publication gaps (row exists, anchor not on the site) | 75 |
| register errors (row id absent) | 0 |

Every counted link is in [row-anchors.json](row-anchors.json), with its page,
its fragment, the destination answer, the site answer and the register file.

## The 5 + 5 sample

Five links that resolve at the destination, and five that do not resolve on
the site. The same 75 links are in both groups: every link resolves at the
GitHub destination, and every link fails on the site because the site has no
row anchor and no target page.

| # | Page | Row id | Destination anchor | Site anchor | Register row | Outcome |
|---|---|---|---|---|---|---|
| 1 | `numbers-bib.html` | bib-02 | present | absent | `docs/numbers/bib.json`, 100 tCO2e | publication gap |
| 2 | `numbers-company-cards.html` | dt-01 | present | absent | `docs/numbers/company-data-cards.json`, 10,141,734 tCO2e | publication gap |
| 3 | `numbers-company-cards.html` | dt-02 | present | absent | `docs/numbers/company-data-cards.json`, 9,733,536 tCO2e | publication gap |
| 4 | `numbers-company-cards.html` | dt-03 | present | absent | `docs/numbers/company-data-cards.json`, 3,979,565 tCO2e | publication gap |
| 5 | `numbers-company-cards.html` | dt-04 | present | absent | `docs/numbers/company-data-cards.json`, 4,002,218 tCO2e | publication gap |
| 6 | `numbers-company-cards.html` | tim-05 | present | absent | `docs/numbers/company-data-cards.json`, 31,853 tCO2e | publication gap |
| 7 | `numbers-company-cards.html` | tim-06 | present | absent | `docs/numbers/company-data-cards.json`, 408,430.773 tCO2e | publication gap |
| 8 | `numbers-company-cards.html` | tim-07 | present | absent | `docs/numbers/company-data-cards.json`, 408,430,773 kgCO2e | publication gap |
| 9 | `numbers-company-cards.html` | tim-08 | present | absent | `docs/numbers/company-data-cards.json`, 408,431 tCO2e | publication gap |
| 10 | `numbers-company-cards.html` | att-04 | present | absent | `docs/numbers/company-data-cards.json`, 7,831,938 tCO2e | publication gap |

All 10 rows exist in the register with the same id. None is a register error.
Each is a publication gap only if the intent is an anchor on the site: the
served page does not carry the anchor, and the row is reached through GitHub.

## Pages deployment

The served site is not behind `main`. The last successful Pages run is
`568f290` (2026-12-11 01:57Z, run 48693613693), which is the current `main`.
All 34 served pages are byte-identical to `docs/` at `main` (SHA-256). The root
URL serves the site index.

## Conclusion

The row links are not internal anchors. They are working links from the site to
the GitHub-rendered summary page: 75 of 75 resolve there, and 75 of 75 row ids
exist in the register, so there are no register errors. The site itself
publishes no `row-` id and no summary page, so an on-site anchor resolves 0 of
75 times. If the intent is that a reader stays on the site, all 75 links are
publication gaps; if the intent is a pointer to the register on GitHub, they
work as written.

## Published on the site, 2026-12-11

The owner chose the first option: publish the summary as a site page with the
anchors. `docs/rows.html` now carries one table row per ledger row of the
eighteen number pages, and each row carries `id="row-<id>"` exactly as the
links name it. The page prints the row identifier, the value as published,
the unit, the source card and locator, and the row's state; a row without a
status prints `unclassified`. The page is rebuilt by
`python3 tools/build_rows_page.py`, and the verification page links to it.

Resolution check against [row-anchors.json](row-anchors.json), read as built:
75 links, 75 unique row ids, **75 of 75 resolve** to an `id` on the page, and
163 unique ids stand on the page. No id was renamed and no link was changed.
The counts stand: 163 summary rows, 75 published values, no ledger row added
or removed. The site number census reports 0 orphans.
