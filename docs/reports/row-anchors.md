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

## Measured on the served page, 2026-12-11

This pass reads the site from the outside. It requests the served page, then
follows each fragment as a browser does. The counts below are the counts of
the served page, not of the file on disk.

`GET https://avvohacker.github.io/telecom-scope3-transition/rows.html` returned
HTTP 200, 35,809 bytes, SHA-256
`e02ec05f1dd4f9cffb7e27bb388253cf7f3f7c9e7897f7b1ed4be94143735972`. The file `docs/rows.html` has the same SHA-256
(`e02ec05f1dd4f9cffb7e27bb388253cf7f3f7c9e7897f7b1ed4be94143735972`), so the served page and the local file are the same
bytes, and no anchor differs between them. The count measured on the served
page is **163 `row-` ids**; the local file also holds 163.

| Item | Served page |
|---|---:|
| `row-` ids in the served document | 163 |
| the 75 anchors named by the links, element present | 75 |
| anchors that hold (element present, row matches the card, target answers) | 75 |
| anchors missing | 0 |
| anchors on the wrong row | 0 |
| anchors whose link target answered HTTP 200 | 75 |
| origin pages fetched (the 8 number pages that carry the links) | 8 |
| origin pages byte-identical to `docs/` | 8 |
| fragments followed in a real browser, on the served page | 163 |
| fragments that scrolled to a `tr` with that id | 163 |

The browser pass set `location.hash` to each of the 163 ids of the served
page. Every time, `document.getElementById(id)` returned a `tr` and the row
scrolled into view. The 75 link anchors are a subset of those 163 ids.

Each anchor was also checked against its card: the row id cell equals the
anchor id, the printed value equals the register value, and the source card,
unit and location equal the ledger row. All 75 agree.

One fact was recorded at the time of that pass, not corrected: the served
number pages still linked to `docs/numbers/verification-summary.md` on GitHub
with a `#user-content-row-<id>` fragment. The anchors stood and answered on
`rows.html`, but a reader who clicked a superscript on a number page left the
site. That gap is closed in the next section.

### Retargeted to the on-site row anchors, 2026-12-11

The 75 superscript links now stay on the site. The target is
`rows.html#row-<id>`. The number pages sit in `docs/`, beside
`docs/rows.html`, so the relative path a browser resolves from a number page
is `rows.html`: one step, no `../`. The generator computes it from the page's
own directory (`os.path.relpath` between `docs/rows.html` and the directory
of the page being written), so a rebuild writes the same target, and a page
moved to a subdirectory would still reach the table. The link text (`note`)
and the title are unchanged. `tools/check_numbers.py` emits the link, and
`tests/test_published_summary_links.py` fails when a link leaves the site or
names an anchor the summary does not hold.

**75 links changed**, on 8 pages: `numbers-company-cards.html` 52,
`numbers-verification.html` 9, `numbers-recipes.html` 8,
`numbers-data-centres.html` 2, `numbers.html` 1, `numbers-bib.html` 1,
`numbers-net12.html` 1, `numbers-renewables.html` 1. All 75 now read
`href="rows.html#row-<id>"`. No link to
`docs/numbers/verification-summary.md` with a `#user-content-row-<id>`
fragment remains in `docs/*.html`.

The site was built locally (`docs/` served over HTTP) and every superscript
link was clicked in a browser (Chromium 160, headless) from its number page:
**75 of 75 landed on `/rows.html`**, each time on a `tr` whose `id` is the
fragment, each time with the row in the viewport. 0 left the site, 0 landed on
a row of another id, 0 fragments failed. The row-level record is
[row-anchors.json](row-anchors.json), key `served.retarget`.

### Every one of the 75 anchors, as served

| # | Page | Anchor | Element on served page | Row for the card | Link target | Verdict |
|---|---|---|---|---|---|---|
| 1 | `numbers-bib.html` | `row-bib-02` | present | yes | HTTP 200 | holds |
| 2 | `numbers-company-cards.html` | `row-dt-01` | present | yes | HTTP 200 | holds |
| 3 | `numbers-company-cards.html` | `row-dt-02` | present | yes | HTTP 200 | holds |
| 4 | `numbers-company-cards.html` | `row-dt-03` | present | yes | HTTP 200 | holds |
| 5 | `numbers-company-cards.html` | `row-dt-04` | present | yes | HTTP 200 | holds |
| 6 | `numbers-company-cards.html` | `row-dt-05` | present | yes | HTTP 200 | holds |
| 7 | `numbers-company-cards.html` | `row-vod-01` | present | yes | HTTP 200 | holds |
| 8 | `numbers-company-cards.html` | `row-tef-01` | present | yes | HTTP 200 | holds |
| 9 | `numbers-company-cards.html` | `row-tef-02` | present | yes | HTTP 200 | holds |
| 10 | `numbers-company-cards.html` | `row-tef-03` | present | yes | HTTP 200 | holds |
| 11 | `numbers-company-cards.html` | `row-tef-04` | present | yes | HTTP 200 | holds |
| 12 | `numbers-company-cards.html` | `row-tef-05` | present | yes | HTTP 200 | holds |
| 13 | `numbers-company-cards.html` | `row-tef-06` | present | yes | HTTP 200 | holds |
| 14 | `numbers-company-cards.html` | `row-ora-01` | present | yes | HTTP 200 | holds |
| 15 | `numbers-company-cards.html` | `row-ora-02` | present | yes | HTTP 200 | holds |
| 16 | `numbers-company-cards.html` | `row-ora-03` | present | yes | HTTP 200 | holds |
| 17 | `numbers-company-cards.html` | `row-tim-01` | present | yes | HTTP 200 | holds |
| 18 | `numbers-company-cards.html` | `row-tim-02` | present | yes | HTTP 200 | holds |
| 19 | `numbers-company-cards.html` | `row-tim-03` | present | yes | HTTP 200 | holds |
| 20 | `numbers-company-cards.html` | `row-tim-04` | present | yes | HTTP 200 | holds |
| 21 | `numbers-company-cards.html` | `row-tim-05` | present | yes | HTTP 200 | holds |
| 22 | `numbers-company-cards.html` | `row-tim-06` | present | yes | HTTP 200 | holds |
| 23 | `numbers-company-cards.html` | `row-tim-07` | present | yes | HTTP 200 | holds |
| 24 | `numbers-company-cards.html` | `row-tim-08` | present | yes | HTTP 200 | holds |
| 25 | `numbers-company-cards.html` | `row-att-04` | present | yes | HTTP 200 | holds |
| 26 | `numbers-company-cards.html` | `row-vz-01` | present | yes | HTTP 200 | holds |
| 27 | `numbers-company-cards.html` | `row-vz-02` | present | yes | HTTP 200 | holds |
| 28 | `numbers-company-cards.html` | `row-vz-03` | present | yes | HTTP 200 | holds |
| 29 | `numbers-company-cards.html` | `row-vz-04` | present | yes | HTTP 200 | holds |
| 30 | `numbers-company-cards.html` | `row-vz-05` | present | yes | HTTP 200 | holds |
| 31 | `numbers-company-cards.html` | `row-vz-06` | present | yes | HTTP 200 | holds |
| 32 | `numbers-company-cards.html` | `row-vz-07` | present | yes | HTTP 200 | holds |
| 33 | `numbers-company-cards.html` | `row-cx-01` | present | yes | HTTP 200 | holds |
| 34 | `numbers-company-cards.html` | `row-cx-02` | present | yes | HTTP 200 | holds |
| 35 | `numbers-company-cards.html` | `row-cx-03` | present | yes | HTTP 200 | holds |
| 36 | `numbers-company-cards.html` | `row-cx-04` | present | yes | HTTP 200 | holds |
| 37 | `numbers-company-cards.html` | `row-cx-05` | present | yes | HTTP 200 | holds |
| 38 | `numbers-company-cards.html` | `row-cx-06` | present | yes | HTTP 200 | holds |
| 39 | `numbers-company-cards.html` | `row-cx-07` | present | yes | HTTP 200 | holds |
| 40 | `numbers-company-cards.html` | `row-cx-08` | present | yes | HTTP 200 | holds |
| 41 | `numbers-company-cards.html` | `row-eq-01` | present | yes | HTTP 200 | holds |
| 42 | `numbers-company-cards.html` | `row-eq-02` | present | yes | HTTP 200 | holds |
| 43 | `numbers-company-cards.html` | `row-eq-03` | present | yes | HTTP 200 | holds |
| 44 | `numbers-company-cards.html` | `row-eq-07` | present | yes | HTTP 200 | holds |
| 45 | `numbers-company-cards.html` | `row-eq-08` | present | yes | HTTP 200 | holds |
| 46 | `numbers-company-cards.html` | `row-eq-09` | present | yes | HTTP 200 | holds |
| 47 | `numbers-company-cards.html` | `row-eq-11` | present | yes | HTTP 200 | holds |
| 48 | `numbers-company-cards.html` | `row-eq-12` | present | yes | HTTP 200 | holds |
| 49 | `numbers-company-cards.html` | `row-eq-13` | present | yes | HTTP 200 | holds |
| 50 | `numbers-company-cards.html` | `row-eq-14` | present | yes | HTTP 200 | holds |
| 51 | `numbers-company-cards.html` | `row-eq-15` | present | yes | HTTP 200 | holds |
| 52 | `numbers-company-cards.html` | `row-eq-16` | present | yes | HTTP 200 | holds |
| 53 | `numbers-company-cards.html` | `row-eq-18` | present | yes | HTTP 200 | holds |
| 54 | `numbers-data-centres.html` | `row-dc-01` | present | yes | HTTP 200 | holds |
| 55 | `numbers-data-centres.html` | `row-dc-02` | present | yes | HTTP 200 | holds |
| 56 | `numbers-net12.html` | `row-c12-01` | present | yes | HTTP 200 | holds |
| 57 | `numbers-recipes.html` | `row-cr-58` | present | yes | HTTP 200 | holds |
| 58 | `numbers-recipes.html` | `row-cr-59` | present | yes | HTTP 200 | holds |
| 59 | `numbers-recipes.html` | `row-cr-60` | present | yes | HTTP 200 | holds |
| 60 | `numbers-recipes.html` | `row-cr-61` | present | yes | HTTP 200 | holds |
| 61 | `numbers-recipes.html` | `row-cr-62` | present | yes | HTTP 200 | holds |
| 62 | `numbers-recipes.html` | `row-cr-63` | present | yes | HTTP 200 | holds |
| 63 | `numbers-recipes.html` | `row-cr-64` | present | yes | HTTP 200 | holds |
| 64 | `numbers-recipes.html` | `row-cr-82` | present | yes | HTTP 200 | holds |
| 65 | `numbers-renewables.html` | `row-rn-01` | present | yes | HTTP 200 | holds |
| 66 | `numbers-verification.html` | `row-vr-02` | present | yes | HTTP 200 | holds |
| 67 | `numbers-verification.html` | `row-vr-12` | present | yes | HTTP 200 | holds |
| 68 | `numbers-verification.html` | `row-vr-13` | present | yes | HTTP 200 | holds |
| 69 | `numbers-verification.html` | `row-vr-14` | present | yes | HTTP 200 | holds |
| 70 | `numbers-verification.html` | `row-vr-15` | present | yes | HTTP 200 | holds |
| 71 | `numbers-verification.html` | `row-vr-16` | present | yes | HTTP 200 | holds |
| 72 | `numbers-verification.html` | `row-vr-18` | present | yes | HTTP 200 | holds |
| 73 | `numbers-verification.html` | `row-vr-19` | present | yes | HTTP 200 | holds |
| 74 | `numbers-verification.html` | `row-vr-20` | present | yes | HTTP 200 | holds |
| 75 | `numbers.html` | `row-ef-03` | present | yes | HTTP 200 | holds |

