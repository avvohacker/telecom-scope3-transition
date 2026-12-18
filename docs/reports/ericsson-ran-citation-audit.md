# ERICSSON-RAN citation audit

Date: 2026-12-18.

Base `main` SHA: `f53519f884b78c75ae8232a4891ec2657d014940`.

Source: the 2 bracketed citations to `ERICSSON-RAN` in `corpus/` at the base SHA (both `[ERICSSON-RAN, "Breaking the energy curve in RAN"]` on `corpus/12-network-energy-efficiency.md:33`); the source card `sources/ericsson/ericsson-ran.md` (*Ericsson. Breaking the Energy Curve in RAN*, Ericsson Technology Review, June 2026, 8 pp.); the bibliography entry `ERICSSON-RAN` (`corpus/reference/bibliography.md`). `corpus/reference/verification.md` contains no register row naming `ERICSSON-RAN`.

## Retrieval attempt

The source card records the file as downloaded on 2026-12-09 from a browser session (HTTP 200, 268,831 bytes, 8 pages, SHA-256 `151e0d77…0922d9`), but the file is **not** in `.verify/` (no `.verify/sources/ericsson-ran.pdf` and no `.verify/text/ericsson-ran.txt` were found at the base SHA). The download address is `https://www.ericsson.com/49cbbd/assets/local/reports-papers/ericsson-technology-review/docs/2026/breaking-the-energy-curve-in-ran.pdf`.

Attempted on 2026-12-18:

- Direct `curl` GET of the file URL: HTTP 403 (text/html, 5,594 bytes).
- Direct `curl` GET with a browser User-Agent: HTTP 403 (5,594 bytes).
- Wayback Machine CDX query for the file URL: no snapshot returned.
- Wayback Machine CDX query for `ericsson.com/*breaking-the-energy-curve-in-ran*`: no snapshot returned.

The article page and the PDF are behind an edge that answers HTTP 403 to scripted clients, and no archived copy is available. The held file could not be retrieved, so the citations could not be checked against the document.

## Method

No page rule could be established because no held file exists. The citation gives only a quoted title (`"Breaking the energy curve in RAN"`), no page number, section or figure. No verification of the quoted title or of the two fragments was possible.

Outcome categories used for the rows below: `ok`, `page wrong`, `section wrong`, `figure not printed`, `passage not found`. Because the document was not retrieved, none of the five outcomes can be determined; the rows are reported as `not verified (source unavailable)`.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/12-network-energy-efficiency.md:33` | RAN accounts for about 80% of mobile network energy. | `"Breaking the energy curve in RAN"` (no page, section or figure) | not checked — source unavailable | not available | not verified (source unavailable) | Document not retrieved (HTTP 403; no archive). Cannot confirm or refute the 80% figure. |
| `corpus/12-network-energy-efficiency.md:33` | Radios account for about 92% of the combined radio and baseband energy in one field study. | `"Breaking the energy curve in RAN"` (no page, section or figure) | not checked — source unavailable | not available | not verified (source unavailable) | Document not retrieved (HTTP 403; no archive). Cannot confirm or refute the 92% figure. |

## Register locators checked the same way

No register row names `ERICSSON-RAN`, so none was checked.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 0 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| not verified (source unavailable) | 2 |
| **Total** | **2** |

References corrected in this turn: **0**. No locator was checked, so none was corrected. The corpus was not edited and its exports were not regenerated. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged. No new proposal was opened: the source is unavailable, so it cannot be determined whether the passages are printed.

## Open proposals

None opened. The source could not be retrieved, so no passage-not-printed determination was possible. No `.verify/` file was added.

Files touched: `docs/reports/ericsson-ran-citation-audit.md` (new) and `docs/reports/INDEX.md` (one row added).
