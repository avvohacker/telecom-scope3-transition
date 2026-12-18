# TELEFONICA-AENOR-2025 citation audit

Date: 2026-12-18.

Base `main` SHA: `b296c32f7265c28d116929561bdaf14264605487`.

Source: the 2 bracketed citations to `TELEFONICA-AENOR-2025` in `corpus/` at the base SHA; the held file `.verify/ten/telefonica-aenor-2025.pdf` (1,979,105 bytes, SHA-256 `3771e46c0ce4332d6e044653a543448151f0ef635ccaa5e71446d6f2a870dd39`); the extracted text `.verify/text/telefonica-aenor-2025.txt` (2,463 lines); the bibliography entry `TELEFONICA-AENOR-2025` (`corpus/reference/bibliography.md`). The held file is the AENOR Confía verification statement for the Telefónica 2025 GHG inventory, dated 4 March 2026, 17 pages. No source card exists for this key.

## Method

Edition. The held PDF is the only edition (4 March 2026), 17 pages, SHA-256 `3771e46c…0dd39`; the bibliography entry describes the same file. The PDF has no bookmark outline; the table of contents is absent.

Page rule. The extracted text marks each PDF page as `===== PAGE n =====`. The PDF carries a printed page number in the footer as "Page X of 17". PDF page 1 prints "Page 1 of 17"; PDF pages 2 through 17 print "Page 1 of 17" through "Page 16 of 17" respectively, i.e. **printed page = PDF page − 1** for PDF pages 2-17, and printed page 1 = PDF page 1. Both cited pages (p. 2 and p. 9) fall in the PDF 2-17 range, so printed page = PDF page − 1 applies to both (printed p. 2 = PDF p. 3; printed p. 9 = PDF p. 10). All 17 pages were checked.

Sections. The statement has no numbered clauses; it is organized by headings (Introduction, Scope of Verification, Organizational and geographical boundaries, Scope 1, 2 and 3 Emissions table, etc.). Both cited passages are table/running text. No cited fragment relies on a figure.

Claim-check record. The claim-check queue contains no record keyed `TELEFONICA-AENOR-2025`. The signature sheet contains no row. The proposal sheet contains no row. The bibliography entry (`corpus/reference/bibliography.md`) names the file and was checked and left unchanged. `corpus/reference/verification.md` contains no register row naming `TELEFONICA-AENOR-2025`.

The table has one row for each bracketed citation to `TELEFONICA-AENOR-2025` in `corpus/`: 2 rows. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the page the corpus writes at the base SHA. "Reference where the passage is" is the printed page (and PDF page) in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the page is right and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/company-data-cards.md:142` | The 2025 inventory uses financial control (and nine significant categories: 1, 2, 3, 4, 6, 7, 11, 13 and 15). | p. 2 | printed p. 2 (PDF p. 3) | printed p. 2 (PDF p. 3), Scope of Verification: "For the verification process, a control approach is considered, under which Telefónica accounts for emissions attributable to the operations and facilities over which it exercises financial control." | ok | The cited page prints the financial-control boundary. The category counts come from the Telefónica annual report, cited separately. |
| `corpus/reference/company-data-cards.md:150` | The 2025 headline excludes 17,830 tCO2e in categories 5, 12 and 14; including them gives a gross Scope 3 of 2,817,939 tCO2e and a total of 2,947,371 tCO2e. | p. 9 | printed p. 9 (PDF p. 10) | printed p. 9 (PDF p. 10), Scope 1, 2 and 3 Emissions table: "Gross Scope 3 emissions ... 2,817,938.96" and "Not significant ... 17,829.54" (Category 5: Waste Management, Category 12: End-of-life treatment of sold products, Category 14: Franchises). | ok | The cited page prints gross Scope 3 of 2,817,938.96 tCO2e (≈2,817,939) including the 17,829.54 tCO2e (≈17,830) in categories 5, 12 and 14, and a total of 2,947,371 tCO2e (Scope 1 + market-based Scope 2 + gross Scope 3). |

## Register locators checked the same way

`corpus/reference/verification.md` contains no register row naming `TELEFONICA-AENOR-2025`, so no register locator was checked.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 2 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **2** |

References corrected in this turn: **0**. Both bracketed citations keep their locators. The corpus was not edited and its exports were not regenerated. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged.

## Open proposals

None opened. Both citations are supported by the cited pages (printed p. 2 and p. 9). No new proposal is needed.

Files touched: `docs/reports/telefonica-aenor-2025-citation-audit.md` (new) and `docs/reports/INDEX.md` (one row added).
