# BT-SCOPE3-2025 citation audit

Date: 2026-12-18.

Base `main` SHA: `7a889bb6942680ac4b02c6d20a1ac3b7b33df712`.

Source: the 3 bracketed citations to `BT-SCOPE3-2025` in `corpus/` at the base SHA; the held file `.verify/sources/bt-scope3-2025.pdf` (7 pages, SHA-256 `f8921e9ac02632c5c80e637271eeb323430bfe6700b39b0b211c0f3f07ab79fc`); the bibliography entry `BT-SCOPE3-2025`.

## Method

Edition. The held file is BT Group plc, *Value Chain Scope 3: Greenhouse Gas Protocol Accounting and Reporting*, June 2025, 7 pages, SHA-256 `f8921e9ac02632c5c80e637271eeb323430bfe6700b39b0b211c0f3f07ab79fc`. The bibliography entry describes the same file.

Page rule. The held copy prints no page number on any of its 7 pages (only the running header `BT Group Value Chain Scope 3 Reporting` on PDF pp. 2-7 and the title block on PDF p. 1). In this copy the printed page equals the PDF page by default (printed p. n = PDF p. n), with no offset. This was verified page by page on all 7 pages.

Sections. The held copy names its sections in headings: `1.1 2024/25 results`, `1.2 BT Group's Scope 3 carbon emissions`, category blocks 1-15, and the footnote block on PDF p. 7. The corpus cites page references only. The table below records the page reference the corpus writes and the printed page where the passage is.

The table has one row for each bracketed citation to `BT-SCOPE3-2025` in `corpus/`: 3 rows. Citations to other sources are not in the table. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the page reference the corpus writes. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/company-data-cards.md:178` | Categories 9 and 10 are not applicable; Category 14 is excluded as too small; Category 15 is excluded because most investee emissions are already in Scopes 1 and 2. | `p. 5` | `pp. 5-6` | p. 5: "9. Downstream transportation and distribution N/A An activity not applicable to BT Group." / p. 6: "14. Franchises Excluded An activity not applicable to BT Group as it does not operate any franchises that are considered to be large enough for consideration." / p. 6: "15. Investments Excluded Where material, we include this in our Scope 1 and 2 reporting. A study carried out by the Carbon Trust found that 99% of BT Group's investments were accounted for under Scopes 1 and 2." | page wrong | The cited page prints categories 9 and 10 (N/A) but not 14 and 15, which are on p. 6. Corrected to `pp. 5-6`. |
| `corpus/reference/company-data-cards.md:180` | Category 1 and 2 are primarily spend-based EEIO estimates refined with supplier CDP data and product life-cycle assessments; the other categories use process or hybrid methods. | `pp. 2-5` | `pp. 3-5` (passage on p. 3) | p. 3: "1. Purchased goods and services EEIO BT Group has used Environmentally Extended Economic Input Output (EEIO) analysis based on BT Group spend data... Where suppliers' scope 1 and 2 emissions intensities have been reported to the CDP, these have been used to refine the analysis... PBLCA..." / p. 3: "2. Capital goods EEIO BT Group has used EEIO analysis based on BT Group spend data." | ok | The cited range includes p. 3, where categories 1 and 2 are described. The lower bound p. 2 carries no category description but does not make the locator wrong. |
| `corpus/reference/company-data-cards.md:182` | BT says Scope 3 is 81% of its end-to-end footprint. | `p. 2` | `p. 3` | p. 3: "Our Scope 3 emissions constitute 81% of our end-to-end net carbon footprint." | page wrong | The cited page prints the methodology intro; the 81% statement is on p. 3. Corrected to `p. 3`. |

## Register locators checked the same way

`corpus/reference/verification.md` names `BT-SCOPE3-2025` in 0 rows. No register locator to check.

The claim-check queue, proposal sheet, signature sheet, bibliography and source cards were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 |
| `page wrong` | 2 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **3** |

References corrected in this turn: **2** (`corpus/reference/company-data-cards.md:178` `p. 5` to `pp. 5-6`; `:182` `p. 2` to `p. 3`). The locator at `:180` (`pp. 2-5`) is unchanged.

## Open proposals

None opened: every cited passage is printed in the held copy (the two defects are locator errors, not missing passages).

Files touched: `docs/reports/bt-scope3-2025-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `corpus/reference/company-data-cards.md` (two locators corrected). The verification register, the claim-check queue, the proposal sheet, the signature sheet, the bibliography and the source cards were checked and left unchanged. The corpus exports were not regenerated (no value changed).
