# Corpus link and citation check

Date: 2026-12-17. This report records two checks: an offline closure check
of the source archive on 2026-12-17, and the earlier online check of the
corpus URLs and bibliography keys. No corpus value and no source-card text
was changed.

## Offline archive closure check, 2026-12-17

No network was used. A Python standard-library script read the 187 source
cards under `sources/` (the Markdown files other than `README.md` and
`cycle-index.md`), the source index JSON files, the generated HTML pages,
and the named index and verification pages. It compared frontmatter
statuses with every register, checked local links and fragments, and
checked local paths cited in cards. External HTTP(S) URLs were not
requested in this pass.

Scope of the link check: 230 files — 187 source cards, the two source
index pages, `README.md`, `index.md`, `docs/reports/INDEX.md`,
`docs/sources/verification.md`, this report, and 36 `docs/*.html` pages.
Links were resolved relative to the file that contains them; `?query`
suffixes were stripped; fragments were resolved to Markdown headings or
HTML `id` values.

### Before and after

| Item | Before repair | After repair |
|---|---:|---:|
| Cards on disk under `sources/` | 187 | 187 |
| Downloaded / metadata-only cards | 174 / 13 | 174 / 13 |
| Cards missing from `sources/index.json` | 0 | 0 |
| Cards missing from `docs/sources/index.json` | 0 | 0 |
| Cards missing from `docs/sources.html` | 0 | 0 |
| Cards missing from `docs/sources/verification.md` | 0 | 0 |
| Stale `136` totals in `sources/cycle-index.md` | 4 | 0 |
| Type-table coverage and tower-company row | 59 of 136; tower row 7 | 70 of 187; tower row 18 |
| Report-index row describing only the online pass | 1 | 0 |
| Broken local or asset links (1,088 checked) | 0 | 0 |
| Broken anchors (78 checked) | 0 | 0 |
| Missing repo-rooted paths in cards (27 checked) | 0 | 0 |
| Missing relative Markdown links in cards (6 checked) | 0 | 0 |
| Report files missing from `docs/reports/INDEX.md` (91 files) | 0 | 0 |

### Register and count results

- `sources/index.json` and `docs/sources/index.json` both hold **187 rows**
  and the totals **187 sources, 174 downloaded, 13 metadata-only, 7
  domains**; the two files are byte-for-byte identical.
- `docs/sources.html` holds **187 table rows**, 187 links to the 187 card
  paths, and the same **174 downloaded / 13 metadata-only** split.
- `docs/sources/verification.md` holds **187 card rows**: 169 `complete`, 5
  `incomplete` and 13 `metadata-only`; the 174 downloaded cards are the 169
  complete plus 5 incomplete cards. The summary states **187** in total.
- `README.md` states **187 cards**, **174** with a downloaded and hashed
  file and **13** metadata-only. `docs/method.html` states **187** source
  cards. The marker block at the top of `sources/cycle-index.md` states
  **187 cards**, **174** with a downloaded and hashed file and **13**
  metadata-only.
- `sources/cycle-index.md` carried stale section counts before repair:
  **By domain** and **By year** each totalled **136**; **By type** said it
  classified **59 of the 136** cards (77 untyped) with **7** tower-company
  disclosures; and the "Done in this cycle" line said **136 cards**.
  The archive marker block itself already said **187**. After repair, the
  domain and year tables total **187**, the type table classifies **70 of
  187** cards (117 untyped) with **18** tower-company disclosures, and the
  Done line says **187**.
- `docs/reports/INDEX.md` lists all **91** report files under
  `docs/reports/` (excluding the index itself) and all **148** local links
  in the index resolve. Its row for this report was updated to include the
  offline archive pass.

### Link, anchor and cited-path results

- **1,088** local file or asset links were checked across the 230 files;
  **0** targets were missing. This includes the CSS and JavaScript links in
  the 36 HTML pages after their `?v=...` query strings are stripped.
- **78** links carried a fragment; **78** fragments resolved to an existing
  Markdown heading or HTML `id`; **0** were missing.
- **27** repo-rooted path tokens in source cards (`sources/`, `docs/`,
  `dist/`, `tools/`, `tests/`, `.verify/`, `corpus/` or `reports/`) were
  checked against the repository: **0** missing.
- **6** relative Markdown links inside source cards were checked: **0**
  missing.
- External HTTP(S) URLs were not tested in this offline pass; their
  earlier online result is recorded below.

### Repairs made

- `sources/cycle-index.md`: updated the By domain table, the By year table,
  the By type coverage and tower-company row, the Done-line card count, the
  date note and the audit-pass bullet for this report.
- `docs/reports/INDEX.md`: updated the outcome and sources columns for
  `corpus-link-citation-check.md`.
- `docs/reports/corpus-link-citation-check.md`: added this offline check and
  its before/after numbers.
- No source card was edited. No corpus value or corpus text was changed.
- No broken local link, anchor or cited path needed a repair.

## Online corpus check: method

- **URLs.** 92 unique HTTP(S) URLs were extracted from `corpus/**/*.md`
  (angle-bracket form `<https://...>` stripped). Each URL was requested
  with HTTP HEAD (falling back to GET on 405/403), 20 s timeout, one
  retry on network error, and a minimum 1 s delay between requests to the
  same host. A network timeout is recorded as a network error, distinct
  from an HTTP 404.
- **Bibliography keys.** `tools/lint_citations.py` checks that every
  bracketed citation key in the corpus resolves to an entry in
  `corpus/reference/bibliography.md` and that every entry is cited.
  `tools/check_bibliography_access.py` checks that every entry rests on
  evidence or names its access condition.

## Online URL results

- URLs checked: 92
- HTTP 200 (reachable): 79
- HTTP 403 (Forbidden, likely bot-blocked; not confirmed dead): 12
- HTTP 404 (dead): 0
- Network error (timeout): 1

### Non-200 URLs

| URL | Result | Note |
|---|---|---|
| https://doi.org/10.1111/jiec.13119 | 403 | bot-blocked (DOI resolver) |
| https://doi.org/10.1111/jiec.13524 | 403 | bot-blocked (DOI resolver) |
| https://doi.org/10.1787/d1cb2210-en | 403 | bot-blocked (OECD) |
| https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/breaking-the-energy-curve-in-ran | 403 | bot-blocked |
| https://www.gsma.com/solutions-and-impact/connectivity-for-good/external-affairs/wp-content/uploads/2025/07/The_GSMA-Mobile-Net-Zero-2025-State-of-the-Industry-on-Climate-Action.pdf | 403 | bot-blocked (PDF serves in browser; archived copy hash matches) |
| https://www.iea.org/data-and-statistics/data-product/emissions-factors-2025 | 403 | bot-blocked |
| https://www.iea.org/reports/energy-and-ai | 403 | bot-blocked |
| https://www.iea.org/reports/key-questions-on-energy-and-ai | 403 | bot-blocked |
| https://www.ihstowers.com/sustainability/our-reports | 403 | bot-blocked |
| https://www.iso.org/standard/30134-2 | 403 | bot-blocked |
| https://www.t-mobile.com/content/dam/digx/tmobile/us/en/pdf/T-Mobile_2025_Corporate_Responsibility_Report.pdf | 403 | bot-blocked |
| https://www.t-mobile.com/content/dam/digx/tmobile/us/en/pdf/t-mobile-2025-corporate-responsibility-data-tables.pdf | 403 | bot-blocked |
| https://unctad.org/publication/digital-economy-report-2024 | network error (timeout) | not a 404; host did not answer within 20 s |

The 403 responses are treated as "not confirmed dead": the hosts serve the
pages to browsers but reject the check client. The timeout is a network
failure, not a dead link. The GSMA mobile-net-zero-2025 landing page was
replaced by the PDF URL above on 2026-12-17; the PDF is the same document
(title, June 2025, 68 pages) and its SHA-256 matches the archived copy.

## Online bibliography key results

- Bibliography keys cited in the corpus: 89
- `tools/lint_citations.py`: OK (every citation resolves; all 89 keys cited)
- `tools/check_bibliography_access.py`: OK (89 entries; 84 rest on a card with
  evidence, 5 name their access condition)
- Unresolved keys: 0

## Online summary

- URLs checked: 92 (79 OK, 12 HTTP 403, 0 HTTP 404, 1 network timeout)
- Bibliography keys checked: 89 (0 unresolved)
- Dead or unresolved: 0 dead URLs, 1 network timeout (UNCTAD), 12
  bot-blocked 403s not confirmed dead. The GSMA mobile-net-zero-2025 URL
  was replaced by its PDF URL (same document, hash verified).
- Offline archive closure, 2026-12-17: 187 cards (174 downloaded, 13
  metadata-only); 0 broken local links, anchors or cited paths; stale count
  entries repaired in `sources/cycle-index.md` and `docs/reports/INDEX.md`.
