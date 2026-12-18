# ATT-GHG-2025 citation audit

Date: 2026-12-18.

Base `main` SHA: `0d84a29b6c2b57da2a1e79da218e34ebba9f3046`.

Source: the 2 bracketed citations to `ATT-GHG-2025` in `corpus/` at the base SHA; the held file `.verify/ten3/att-ghg-2025.pdf` (10 pages, SHA-256 `eabc39f970de6cfcf911d1291e4f12a309b4dd1ac44b12861635f8344198b460`); the extracted text `.verify/text/att-ghg-2025.txt`; the source card `sources/att/att-ghg-2025.md`; the bibliography entry `ATT-GHG-2025`.

## Method

Edition. The held file is AT&T Inc., *Basis of Calculations for Greenhouse Gas Emissions Data: 2025*, published 2026, 10 pages, SHA-256 `eabc39f970de6cfcf911d1291e4f12a309b4dd1ac44b12861635f8344198b460`. The source card and bibliography entry describe the same file.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The held copy prints the page number in the footer on every page (`Basis of Calculations for Greenhouse Gas Emissions | n`). Printed page equals PDF page (printed p. n = PDF p. n). Verified on the cited pages 2, 3, 4 and 9.

Sections. The held copy carries no section numbers; it uses named blocks: Executive Summary / Scope and Boundaries / Emissions Sources (p. 2), Calculation Methodologies (p. 3), Data Collection and Management (p. 4), Table 1 (pp. 5-6), Changes in Methodology / Uncertainties and Limitations / Verification and Assurance (p. 7), Context and Narrative (p. 8), the Scope 3 breakdown table (p. 9), Exclusions (p. 10). The corpus cites pages only (no section symbol). The table below records the page the corpus writes and the page where the passage is.

The table has one row for each bracketed citation to `ATT-GHG-2025` in `corpus/`: 2 rows. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the page the corpus writes. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/company-data-cards.md:216` | The 2025 Scope 3 table covers Categories 1, 2, 3, 4+9, 5, 6, 7, 11, 13 and 15; Categories 8, 10, 12 and 14 are not in the 2025 table. | pp. 2, 9 | p. 9 (Scope 3 Emissions by Reporting Category) | p. 9: "Category 1: Purchased Goods & Services 2,836,562" ... "Category 15: Investments 17,643 10 100.0% 0.2%"; ten rows, 1, 2, 3, 4(9), 5, 6, 7, 11, 13, 15 present; 8, 10, 12, 14 absent. p. 2 carries the scope/boundaries and operational-control context. | ok | The cited page 9 prints the category table that supports both halves of the fragment. p. 2 carries the operational-control boundary context. The claim-check queue records this citation as supported (order 223). |
| `corpus/reference/company-data-cards.md:218` | Operational control; Scope 2 market-based; Scope 3 uses supplier-specific, spend-based and activity data; the inventory applies IPCC AR6 global warming potentials where available and AR5 otherwise. | pp. 2-4 | pp. 2-4 | p. 2: "AT&T utilizes the operational control approach to consolidate GHG emissions." p. 3: "GHG Protocol Scope 2 Guidance ... for Scope 2 Market-Based emissions"; "2024 CDP supplier-specific self-reported emissions factors"; "Supply Chain Greenhouse Gas Emission Factors v1.4.0, Cornerstone, 2025"; "AT&T applies 100-year global warming potential (GWP) values from the Intergovernmental Panel on Climate Change (IPCC) Sixth Assessment Report (AR6) by default. Where AR6 values are unavailable ... AR5 value." p. 4: data collection and management. | ok | Each clause of the fragment is printed on one of the cited pages. The claim-check queue records this citation as supported (order 224). |

## Register locators checked the same way

`corpus/reference/verification.md` does not name `ATT-GHG-2025` (no bracketed locator row, no prose mention). No register locator to check.

The claim-check queue (orders 223 and 224), the proposal sheet, the signature sheet, the bibliography and the source card were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 2 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **2** |

References corrected in this turn: **0**. The cited pages (printed pp. 2-4 and 9 = PDF pp. 2-4 and 9) are already correct; no locator was wrong.

## Open proposals

None. Both bracketed citations are supported by the held copy, so no new open proposal is opened. The claim-check queue, the proposal sheet, the signature sheet, the bibliography, the source card and the verification register were checked and left unchanged. The corpus was not edited in this turn and its exports were not regenerated (no locator changed).

Files touched: `docs/reports/att-ghg-2025-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added).
