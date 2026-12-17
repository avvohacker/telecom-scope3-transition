# CELLNEX-2024 citation audit

Date: 2026-12-17.

Base `main` SHA: `569bf90c97bc3012bac0888c508b563dd2aafea3`.

Source: the 7 bracketed citations to `CELLNEX-2024` in `corpus/` at the base SHA; the held PDF `.verify/lotto8/cellnex-iar-2024.pdf` (44,150,766 bytes, 569 pages, SHA-256 `34f0e67e141d562095f368a7373d0948c2a4f731195b5303a7d09701fe2aede8`), described by the card `sources/cellnex/cellnex-2024.md`; and the extracted PDF text. The key `CELLNEX-2024` resolves to one card: the 569-page *Cellnex Telecom, S.A. 2024 Integrated Annual Report* (financial year 2024, published 2025). The rights notice is unchanged: the card records that the document prints no rights statement in the pages read; this audit copies only short quotations.

`CELLNEX-2024` is the source with the most bracketed citations in `corpus/` that has no citation audit in `docs/reports/INDEX.md` and a held PDF, tied at 8 with the next candidate; it is taken first in alphabetical order. The earlier count that included YAML `key_sources` lines is not a citation count; this audit counts only bracketed citations in the body text. The seven sit in `corpus/reference/company-data-cards.md` lines 266, 270, 274 (three), 276 and 280. Lines 270, 274 (third), 276 and 280 are combined brackets that also cite `CELLNEX-2025`; the `CELLNEX-2025` audit of 2026-12-17 already checked those combined brackets against the 2025 report. This audit checks the `CELLNEX-2024` p. 186 part of each bracket.

## Method

Edition. The held PDF is the 569-page *Cellnex Telecom, S.A. 2024 Integrated Annual Report*, SHA-256 `34f0e67e141d562095f368a7373d0948c2a4f731195b5303a7d09701fe2aede8`; the card records the same bytes, pages and hash.

Page rule. The PDF has 569 pages. Every numbered page prints its own number in the footer as `Cellnex ... 2024 Integrated Annual Report` followed by the number; printed page = PDF page. There is no offset. All seven citations cite p. 186, which is in the numbered run, so the rule is constant and unambiguous.

Sections. Printed p. 186 is `E1-6/AR 48` and the Scope 1, Scope 2 and Scope 3 tables: it prints Gross Scope 1 GHG emissions 5,088.03 tCO2eq for 2023; Gross location-based Scope 2 GHG emissions 346,206.87 tCO2eq for 2023; market-based Scope 2 37,139.14 tCO2eq for 2023; Total Gross indirect (Scope 3) GHG emissions 414,708.87 tCO2eq for 2023; and the Scope 3 category breakdown (3.1 Purchased goods and services 43,860.11; 3.2 Capital goods 46,462.44; 3.3 Fuel and energy-related activities 53,574.30; 3.6 Business traveling 1,020.90; 3.7 Employee commuting 2,889.31; 3.8 Upstream leased assets 103,999.57; 3.13 Downstream leased assets 162,737.27; 3.15 Investments 164.97) for 2023. It also prints 297,577.28 tCO2eq for 2024 Scope 3 (first-published value). It prints no perimeter statement, no Scope 3 share percentage and no total-market figure.

Claim-check record. No claim-check queue record names `CELLNEX-2024`; the queue was not edited. No register row in `corpus/reference/verification.md` names `CELLNEX-2024`.

Signature sheet and proposals. No row of `docs/reports/signature-sheet.md` names `CELLNEX-2024` or lines 266, 270, 274, 276 or 280; no signature-sheet row was changed. No row of `docs/reports/proposal-sheet.md` or section of `docs/reports/claim-replacements.md` names `CELLNEX-2024` or these lines; no proposal text was changed. No row prose needs a rewrite in this turn. Open proposals: none new.

The table has one row for each of the 7 bracketed citations to `CELLNEX-2024` in `corpus/`: line 266 (one), line 270 (one), line 274 (three), line 276 (one) and line 280 (one). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the locator the corpus writes at the base SHA. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 20 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the cited section is right for part and another page of the source prints the missing passage; `section wrong` = another section, table or box replaces the cited wrong section; `figure not printed` = a figure of the fragment is printed on no page of this source, including sums and shares; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/company-data-cards.md:266` | 2023 row: Scope 3 414,709 tCO2e; Scope 1+2 market 42,227 tCO2e; Scope 2 location 346,207 tCO2e; Total market 456,936 tCO2e (derived); Scope 3 share 90.76% | p. 186 | p. 186 prints Scope 3 414,708.87, Scope 2 location 346,206.87, Scope 1 5,088.03 and market-based Scope 2 37,139.14 | "Total Gross indirect (Scope 3) GHG emissions (tCO2eq) ... 414,708.87"; "Gross location-based Scope 2 GHG emissions (tCO2eq) ... 346,206.87"; "Gross Scope 1 GHG emissions (tCO2eq) ... 5,088.03" | figure not printed | Page 186 prints the four input values. Total market 456,936 is the sum of 414,708.87, 5,088.03 and 37,139.14, arithmetic not printed. Scope 3 share 90.76% is 414,708.87 / 456,936.04 = 90.76%, arithmetic not printed. No locator change. |
| `corpus/reference/company-data-cards.md:270` | Perimeter: Cellnex Telecom, S.A. Group, a tower and telecom-infrastructure company, on a calendar year; 2025 report excludes Austria, Ireland and MBA Datacenters and restates 2024 and 2020; 2023 is the 2024-report value and is not restated; Scope 3 covers Categories 1, 2, 3, 6, 7, 8, 13 and 15; it does not report Category 11 | pp. 101 (plus `CELLNEX-2024` p. 186) | `CELLNEX-2024` p. 186 prints the Scope 3 category breakdown (3.1, 3.2, 3.3, 3.6, 3.7, 3.8, 3.13, 3.15) but no perimeter statement | "3.1 Purchased goods and services ... 43,860.11"; "3.2 Capital goods ... 46,462.44"; "3.13 Downstream leased assets ... 162,737.27"; "3.15 Investments ... 164.97" | ok | For `CELLNEX-2024`, p. 186 prints the category coverage (Categories 1, 2, 3, 6, 7, 8, 13 and 15, with no Category 11). The perimeter statement, the calendar-year basis and the 2025 exclusions are printed by `CELLNEX-2025` p. 101. The combined bracket cites both sources. No locator change to the `CELLNEX-2024` part. |
| `corpus/reference/company-data-cards.md:274` (first citation) | Source and page: 2023 values come from `CELLNEX-2024` p. 186 | p. 186 | p. 186 prints the 2023 Scope 1, Scope 2 and Scope 3 values | "Gross Scope 1 GHG emissions (tCO2eq) ... 5,088.03"; "Gross location-based Scope 2 GHG emissions (tCO2eq) ... 346,206.87"; "Total Gross indirect (Scope 3) GHG emissions (tCO2eq) ... 414,708.87" | ok | The cited page prints the 2023 values. No locator change. |
| `corpus/reference/company-data-cards.md:274` (second citation) | Location-based Scope 2 is 346,207 tCO2e for 2023 (346,206.87 printed) | p. 186 | p. 186 prints 346,206.87 for 2023 | "Gross location-based Scope 2 GHG emissions (tCO2eq) ... 346,206.87" | ok | The cited page prints the value. No locator change. |
| `corpus/reference/company-data-cards.md:274` (third citation) | The 2024 report first published 297,577.28 tCO2e for 2024; the 2025 report restates it to 803,745 tCO2e | pp. 186 and 101 | `CELLNEX-2024` p. 186 prints 297,577.28 for 2024 Scope 3 | "Total Gross indirect (Scope 3) GHG emissions (tCO2eq) ... 297,577.28" | ok | Page 186 prints the first-published 2024 value 297,577.28. The restated 803,745 is printed by `CELLNEX-2025` p. 101. The combined bracket cites both sources. No locator change to the `CELLNEX-2024` part. |
| `corpus/reference/company-data-cards.md:276` | Restatement: 297,577.28 tCO2e is the original 2024 value published in the 2024 report; 803,745 tCO2e is the restatement published in the 2025 report | pp. 186 and 101 | `CELLNEX-2024` p. 186 prints 297,577.28 for 2024 Scope 3 | "Total Gross indirect (Scope 3) GHG emissions (tCO2eq) ... 297,577.28" | ok | Page 186 prints the original 2024 value. The restated value is printed by `CELLNEX-2025` p. 101. The combined bracket cites both sources. No locator change to the `CELLNEX-2024` part. |
| `corpus/reference/company-data-cards.md:280` | Caveat: the three rows are not a like-for-like series; 2023 is on the 2024-report perimeter; 2024 is the 2025-report restatement; 2025 is on the 2025 perimeter; the jump from 456,936 tCO2e in 2023 to 824,286 tCO2e in 2024 is a boundary and method change; the 2023 share is 90.8% | pp. 101 (plus `CELLNEX-2024` p. 186) | `CELLNEX-2024` p. 186 prints 456,936.04 total market for 2023 and 414,708.87 Scope 3 (90.76% share) | "Total GHG emissions (market based) (tCO2eq) ... 456,936.04" | ok | For `CELLNEX-2024`, p. 186 prints the 2023 total market 456,936.04 tCO2e and Scope 3 414,708.87 tCO2e, which give the 90.76% share (rounded to 90.8%). The 824,286 figure and the 2025 perimeter are printed by `CELLNEX-2025` p. 101. The combined bracket cites both sources. No locator change to the `CELLNEX-2024` part. |

## Register locators checked the same way

`corpus/reference/verification.md` names no row for `CELLNEX-2024`. The bibliography entry `CELLNEX-2024` (lines 127-132) cites the PDF URL `https://informeanualintegrado.cellnex.com/files/2024/Informe_Anual_Integrado_2024_EN.pdf` and records 569 pages, matching the held PDF; no bibliography edit was made.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 6 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 1 |
| `passage not found` | 0 |
| **Total** | **7** |

References corrected in this turn: **0**.

No locator was corrected: every `CELLNEX-2024` p. 186 citation points to the page that prints the 2023 values or category breakdown it supports. The 1 `figure not printed` row keeps its locator because the cited page prints the input values and the unprinted figure is a derived share. No row has `page wrong`, `section wrong` or `passage not found`. Open proposals: none new; `docs/reports/proposal-sheet.md`, `docs/reports/claim-replacements.md`, `docs/reports/signature-sheet.md` and `docs/reports/claim-check-queue.json` were not edited.

Files touched: `docs/reports/cellnex-2024-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added). `corpus/` was not touched. The claim-check queue, proposal files, signature sheet, source cards and bibliography were checked and left unchanged.
