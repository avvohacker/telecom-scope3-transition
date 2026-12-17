# Corpus link and citation check

Date: 2026-12-17. Check of every URL and every bibliography key cited in
the corpus (`corpus/`). No corpus value was changed.

## Method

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

## URL results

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

## Bibliography key results

- Bibliography keys cited in the corpus: 89
- `tools/lint_citations.py`: OK (every citation resolves; all 89 keys cited)
- `tools/check_bibliography_access.py`: OK (89 entries; 84 rest on a card with
  evidence, 5 name their access condition)
- Unresolved keys: 0

## Summary

- URLs checked: 92 (79 OK, 12 HTTP 403, 0 HTTP 404, 1 network timeout)
- Bibliography keys checked: 89 (0 unresolved)
- Dead or unresolved: 0 dead URLs, 1 network timeout (UNCTAD), 12
  bot-blocked 403s not confirmed dead. The GSMA mobile-net-zero-2025 URL
  was replaced by its PDF URL (same document, hash verified).
