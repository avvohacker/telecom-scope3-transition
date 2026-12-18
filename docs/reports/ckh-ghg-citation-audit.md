# CKH-GHG citation audit

Date: 2026-12-18.

Base `main` SHA: `318581f902ecd5d4d98cc03e69c906d8191afeb1`.

Source: the 1 bracketed citation to `CKH-GHG` in `corpus/` at the base SHA; the held file `.verify/sources/ckh.pdf` (11 pages, SHA-256 `2d915722f859e1bf413315c0857db20c268ff52d8800b910b13973a055bd535f`); the extracted text `.verify/text/ckh.txt`; the source card `sources/ckh/ckh-ghg.md`; the bibliography entry `CKH-GHG`.

## Method

Edition. The held file is CK Hutchison Group Telecom, *Greenhouse Gas Reporting Criteria (2025)*, 11 pages, SHA-256 `2d915722f859e1bf413315c0857db20c268ff52d8800b910b13973a055bd535f`. The source card and bibliography entry describe the same file.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The held copy carries page labels 1 to 11 (PDF page labels `1` to `11`), with the running head `CK Hutchison Group Telecom`. Printed page equals PDF page (printed p. n = PDF p. n). Verified on the cited pages 1 and 2.

Sections. The held copy carries no section numbers; it uses named blocks: Purpose and reporting period (p. 1), Organisational boundary (p. 1), Operational boundary – scope 1 and 2 (p. 2). The corpus cites a page only (no section symbol). The table below records the page the corpus writes and the page where the passage is.

The table has one row for the single bracketed citation to `CKH-GHG` in `corpus/`. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the page the corpus writes. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/01-scopes-boundaries-consolidation.md:55` | CK Hutchison includes fuel and electricity attributable to TowerCo-managed passive assets in Scope 1-2 where it has operational control, and its share of shared-site consumption by sub-metering or commercial agreement. | p. 2 | p. 2 (Operational boundary – scope 1 and 2) | p. 2: "CKHGT applies the default position outlined in the Scope 3 Guidance ... whereby it includes all fuel consumption and electricity consumption associated with these assets and attributable to CKHGT, within its scope 1 and scope 2 emissions reporting. In cases where a tower is shared ... actual data (e.g. where CKHGT consumption is sub-metered) or a proportional share reflecting underlying commercial agreements." | ok | The cited page 2 prints the TowerCo treatment and the sub-metering or commercial-agreement share. |

## Register locators checked the same way

`corpus/reference/verification.md:186` carries the locator `CKH-GHG, pp. 1-2` for the CK Hutchison tower treatment (operational control; TowerCo passive assets in Scope 1-2 where controlled). Printed pp. 1-2 = PDF pp. 1-2. p. 1 prints the operational-control organisational boundary; p. 2 prints the TowerCo treatment above. Outcome: `ok`. No correction needed.

The claim-check queue, the proposal sheet, the signature sheet, the bibliography and the source card were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 (plus 1 register locator `ok`) |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **1** |

References corrected in this turn: **0**. The cited page (printed p. 2 = PDF p. 2) and the register locator (printed pp. 1-2 = PDF pp. 1-2) are already correct; no locator was wrong.

## Open proposals

None. The bracketed citation and the register locator are supported by the held copy, so no new open proposal is opened. The claim-check queue, the proposal sheet, the signature sheet, the bibliography, the source card and the verification register were checked and left unchanged. The corpus was not edited in this turn and its exports were not regenerated (no locator changed).

Files touched: `docs/reports/ckh-ghg-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added).
