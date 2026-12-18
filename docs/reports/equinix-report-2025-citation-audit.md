# EQUINIX-REPORT-2025 citation audit

Date: 2026-12-18.

Base `main` SHA: `fbe4c6a84f34c83019f46190e35dffd1e57bdd42`.

Source: the 5 bracketed citations to `EQUINIX-REPORT-2025` in `corpus/` at the base SHA; the held extracted text `.verify/text/equinix-report-2025.txt` (187,871 bytes, SHA-256 `9aefbaa366efe483618cc74c64d9454351084deb740e3b3f81a21ef0e06c57fa`), 70 pages, from the held PDF *Equinix, Inc. 2025 Sustainability Report*, 2026. The card is `corpus/reference/company-data-cards.md` (Equinix row and the Equinix method note); the bibliography entry is `corpus/reference/bibliography.md` (`EQUINIX-REPORT-2025`). The report is the full 2025 Sustainability Report; the companion source `EQUINIX-2025` is the 20-page 2025 Sustainability Data Summary, already audited separately. The rights notice is unchanged: copyright Equinix, Inc.; this audit copies only short quotations.

`EQUINIX-REPORT-2025` has 5 bracketed citations in the body text (4 first-key, 1 combined-bracket entry sharing a bracket with `EQUINIX-2025`): lines 68, 292, 294, 296 and 298 of `corpus/reference/company-data-cards.md`.

## Method

Edition. The held text is the extraction of the 70-page 2025 Sustainability Report (Equinix, Inc., 2026). The card records the same title, edition and pages; the bibliography entry matches.

Page rule. The extracted text carries 70 page markers (`===== PDFPAGE n =====` for n = 1..70). Pages 2, 4-5, 7-11, 13-14, 16-20, 22-23, 26, 28, 30-50, 52-53, 55-56, 58-59, 61-62, 64-69 print their own number in the running header as `N Equinix 2025 Sustainability Report`. Pages 1, 3, 6, 12, 15, 21, 24-25, 27, 29, 51, 54, 57, 60, 63, 67 and 70 are section dividers, the cover or unnumbered pages and carry no printed number. The three cited page numbers (12, 14, 20) are among the numbered pages and each prints its own number, so for every cited page **printed page = PDF page** (the PDFPAGE number in the extracted text). No cited page is unnumbered.

Sections. Printed p. 12 (PDF p. 12) carries the climate targets: net-zero GHG emissions across the value chain by 2040; a 90% reduction in absolute Scope 1 and 2 emissions and a 90% reduction in Scope 3 emissions by 2040 from a 2019 base year (footnote 6); a 50% reduction in absolute Scope 1 and 2 emissions by 2030; a 50% reduction in absolute Scope 3 emissions from fuel- and energy-related activities by 2030; and the 66% supplier science-based-target goal. Printed p. 14 (PDF p. 14) carries the 2025 emissions: 1,888,096 MTCO2e total, comprising 30,161 MTCO2e Scope 1, 234,018 MTCO2e Scope 2 market-based and 1,623,917 MTCO2e Scope 3, with Scope 3 up 24% against the 2019 baseline, plus the ISO 14064-3:2019 assurance note (footnote 9) and the 2023-2025 chart. Printed p. 20 (PDF p. 20) carries the Scope 3 description and the statement that approximately 46% of Scope 3 emissions result from upstream supplier activities related to the goods and services purchased. No cited fragment relies on a figure beyond those printed on these pages.

Claim-check record. No queue record in `docs/reports/claim-check-queue.json` names `EQUINIX-REPORT-2025`; none was edited in this turn. No signature-sheet row names `EQUINIX-REPORT-2025`.

The table has one row for each of the 5 bracketed citations to `EQUINIX-REPORT-2025` in `corpus/`. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the locator the corpus writes at the base SHA. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 20 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the cited question is right for part and another page of the source prints the missing passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure or value of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/company-data-cards.md:68` | Net zero by 2040; −90% Scopes 1-3 by 2040; −50% Scope 1+2 and fuel/energy Scope 3 by 2030; 2025 Scope 3 1.624 MtCO2e; +24% vs 2019 | pp. 12, 14 | printed pp. 12 and 14 (PDF pp. 12 and 14) | p. 12: "Reach net-zero GHG emissions across the value chain by 2040"; footnote 6: "reduce absolute Scope 1 and 2 emissions 90% and Scope 3 emissions 90% by 2040"; "Reduce absolute Scope 3 GHG emissions from fuel- and energy-related activities 50% by 2030". p. 14: "1,623,917 MTCO2e of Scope 3 emissions"; "value-chain (Scope 3) emissions increased by 24% from our 2019 baseline" | ok | Both cited pages print their part of the fragment. |
| `corpus/reference/company-data-cards.md:292` | Method: GHG Protocol; emissions assured to ISO 14064-3:2019; about 46% of Scope 3 is upstream supplier activity; more precise 2025 values than the rounded Data Summary | pp. 14, 20 | printed pp. 14 and 20 (PDF pp. 14 and 20) | p. 14, footnote 9: "Energy and emissions are assured to ISO 14064-3:2019 standards for the quantification and reporting of GHG emissions." p. 20: "approximately 46% of Scope 3 emissions result from upstream supplier activities related to the goods and services we purchase" | ok | Each page prints its part of the fragment. |
| `corpus/reference/company-data-cards.md:294` | 30,161 tCO2e Scope 1, 234,018 tCO2e Scope 2 market-based, 1,623,917 tCO2e Scope 3 and 1,888,096 tCO2e total for 2025 | p. 14 | printed p. 14 (PDF p. 14) | "Our total GHG footprint in 2025 was 1,888,096 metric tons of carbon dioxide equivalent (MTCO2e), comprising 30,161 MTCO2e of Scope 1 emissions, 234,018 MTCO2e of Scope 2 market-based emissions and 1,623,917 MTCO2e of Scope 3 emissions." | ok | The printed total and components match the cited values. |
| `corpus/reference/company-data-cards.md:296` | The 2025 report's 46% upstream supplier share is not a Category 1+2 share | p. 20 | printed p. 20 (PDF p. 20) | "For Equinix, approximately 46% of Scope 3 emissions result from upstream supplier activities related to the goods and services we purchase." | ok | The printed share is "approximately 46%", not a Category 1+2 share; the card's note stands. |
| `corpus/reference/company-data-cards.md:298` | The series is on the 2025 boundary; the 2023 and 2024 component values are rounded; no category table is disclosed in this source | EQUINIX-2025 p. 3; EQUINIX-REPORT-2025 p. 14 | printed p. 14 (PDF p. 14) for EQUINIX-REPORT-2025 | p. 14 prints the 2025 emissions and the 2023-2025 chart and no category table; the rounding of the 2023 and 2024 component values is printed on EQUINIX-2025 p. 3 | ok | Combined bracket; each source prints its part. |

## Register locators checked the same way

No register row in `corpus/reference/verification.md` names `EQUINIX-REPORT-2025`; none was checked or changed.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 5 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **5** |

Locators corrected in this turn: **0**.

No proposal text was changed and no new proposal was opened: every cited passage is printed on the cited page, and the 46% upstream share is printed as "approximately 46%" on printed p. 20. The bibliography entry `EQUINIX-REPORT-2025` (lines 432-436) matches the card and the held edition; no bibliography edit was made. The source card was checked and left unchanged.

Files touched: `docs/reports/equinix-report-2025-citation-audit.md` (new) and `docs/reports/INDEX.md` (one row added). The corpus, claim-check queue, proposal sheet, signature sheet, bibliography and source cards were checked and left unchanged.
