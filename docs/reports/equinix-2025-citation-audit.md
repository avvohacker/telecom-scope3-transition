# EQUINIX-2025 citation audit

Date: 2026-12-17.

Base `main` SHA: `650ae6b9161b962741a89c845ac6507ce5a96eff`.

Source: the 8 bracketed citations to `EQUINIX-2025` in `corpus/` at the base SHA; the held PDF `.verify/ten/equinix-2025.pdf` (1,928,530 bytes, 20 pages, SHA-256 `671918e33325970f031d4e610446ca245d28b0e4f00d9e417a74155a2e95e049`), described by the card `sources/equinix/equinix-2025.md`; and the extracted PDF text. The key `EQUINIX-2025` resolves to one card: the 20-page *Equinix 2025 Sustainability Data Summary*. The rights notice is unchanged: the card records `All rights reserved`; this audit copies only short quotations.

`EQUINIX-2025` is the source with the most bracketed citations in `corpus/` that has no citation audit in `docs/reports/INDEX.md` and a held PDF, after `ORANGE-URD-2025`. The earlier count that included YAML `key_sources` lines is not a citation count; this audit counts only bracketed citations in the body text. All eight sit in `corpus/reference/company-data-cards.md` (lines 50, 286, 287, 288, 290, 294 twice and 298); no other chapter cites the key.

## Method

Edition. The held PDF is the 20-page *Equinix 2025 Sustainability Data Summary*, SHA-256 `671918e33325970f031d4e610446ca245d28b0e4f00d9e417a74155a2e95e049`; the card records the same bytes, pages and hash.

Page rule. The PDF has 20 pages. Every numbered page prints its own number in the header (PDF 3 prints `3`, PDF 4 prints `4`); printed page = PDF page. There is no offset. The front matter and section openers are unnumbered. Every cited page in this audit is in the numbered run, so the rule is constant and unambiguous.

Sections. Printed p. 3 is `Section 1: Environment`: it prints the boundary-update sentence ("To better reflect the climate impact of our operational footprint, we have updated our GHG boundary, and the resulting adjustments explain the minor discrepancies between current figures and historical values."), the rounding caveat ("Due to rounding, some of the totals and breakouts may differ."), and the table with Scope 1 (27,600 tCO2e in 2023, 25,100 in 2024, 30,200 in 2025), Scope 2 location-based (2,536,000; 2,482,200; 2,478,700), Scope 2 market-based (246,400; 248,100; 234,000), Subtotal Scope 1 + Scope 2 (market-based) (273,970; 273,263; 264,179), Scope 3 (market-based) (1,234,100; 1,441,900; 1,623,900) and Total (1,508,100; 1,715,200; 1,888,100). The page prints no Scope 3 category table and no Scope 3 share percentage.

Claim-check record. No claim-check queue record names `EQUINIX-2025`; the queue was not edited. No register row in `corpus/reference/verification.md` names `EQUINIX-2025`. (The register does contain a row for the Equinix printed subtotals and total, keyed to `EQUINIX-2025, p. 3`; it was not edited.)

Signature sheet and proposals. No row of `docs/reports/signature-sheet.md` names `EQUINIX-2025` or lines 50, 286, 287, 288, 290, 294 or 298; no signature-sheet row was changed. No row of `docs/reports/proposal-sheet.md` or section of `docs/reports/claim-replacements.md` names `EQUINIX-2025` or these lines; no proposal text was changed. No row prose needs a rewrite in this turn. Open proposals: none new.

The table has one row for each of the 8 bracketed citations to `EQUINIX-2025` in `corpus/`: line 50 (one), lines 286, 287 and 288 (one each), line 290 (one), line 294 (two) and line 298 (one). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the locator the corpus writes at the base SHA. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 20 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the cited section is right for part and another page of the source prints the missing passage; `section wrong` = another section, table or box replaces the cited wrong section; `figure not printed` = a figure of the fragment is printed on no page of this source, including sums and shares; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/company-data-cards.md:50` | Summary row: FY25 Scope 3 1.624 MtCO2e, Scope 1+2 0.264 MtCO2e (market), share 86.0% | p. 3 | p. 3 prints Scope 3 (market-based) 1,623,900 tCO2e and Subtotal Scope 1 + Scope 2 (market-based) 264,179 tCO2e | "Scope 3 (market-based) ... 1,623,900"; "Subtotal Scope 1 + Scope 2 (market-based) ... 264,179" | figure not printed | Page 3 prints the two values at tonne precision, which round to 1.624 Mt and 0.264 Mt. It prints no percentage for the Scope 3 share; 86.0% is 1,623,900 / 1,888,100 = 86.01%, arithmetic not printed. No locator change. |
| `corpus/reference/company-data-cards.md:286` | 2023 row: Scope 3 1,234,100; Scope 1+2 273,970; total 1,508,100; share 81.83% | p. 3 | p. 3 prints Scope 3 (market-based) 1,234,100 tCO2e, Subtotal 273,970 tCO2e and Total 1,508,100 tCO2e | "Scope 3 (market-based) ... 1,234,100"; "Subtotal Scope 1 + Scope 2 (market-based) ... 273,970"; "Total emissions ... 1,508,100" | figure not printed | Page 3 prints the three addends at tonne precision. The share 81.83% is 1,234,100 / 1,508,100 = 81.83%, arithmetic not printed. No locator change. |
| `corpus/reference/company-data-cards.md:287` | 2024 row: Scope 3 1,441,900; Scope 1+2 273,263; total 1,715,200; share 84.07% | p. 3 | p. 3 prints Scope 3 (market-based) 1,441,900 tCO2e, Subtotal 273,263 tCO2e and Total 1,715,200 tCO2e | "Scope 3 (market-based) ... 1,441,900"; "Subtotal Scope 1 + Scope 2 (market-based) ... 273,263"; "Total emissions ... 1,715,200" | figure not printed | Page 3 prints the three addends at tonne precision. The share 84.07% is 1,441,900 / 1,715,200 = 84.07%, arithmetic not printed. No locator change. |
| `corpus/reference/company-data-cards.md:288` | 2025 row: Scope 3 1,623,900; Scope 1+2 264,179; total 1,888,100; share 86.01% | p. 3 | p. 3 prints Scope 3 (market-based) 1,623,900 tCO2e, Subtotal 264,179 tCO2e and Total 1,888,100 tCO2e | "Scope 3 (market-based) ... 1,623,900"; "Subtotal Scope 1 + Scope 2 (market-based) ... 264,179"; "Total emissions ... 1,888,100" | figure not printed | Page 3 prints the three addends at tonne precision. The share 86.01% is 1,623,900 / 1,888,100 = 86.01%, arithmetic not printed. No locator change. |
| `corpus/reference/company-data-cards.md:290` | Perimeter note: Equinix, Inc., global colocation and data-centre operations, on a calendar year; the 2025 Data Summary reports Scope 1, Scope 2 location-based and market-based, and Scope 3 market-based; it does not publish a Scope 3 category table; values are rounded to the nearest 100 tCO2e; the company updated its GHG boundary in 2025 | p. 3 | p. 3 prints the boundary-update sentence and the rounding caveat, and the table with no category breakdown | "To better reflect the climate impact of our operational footprint, we have updated our GHG boundary, and the resulting adjustments explain the minor discrepancies between current figures and historical values."; "Due to rounding, some of the totals and breakouts may differ." | figure not printed | Page 3 prints the boundary update and a general rounding caveat. It does not state the rounding unit (nearest 100 tCO2e) and does not state that no Scope 3 category table is published; the absence of a category table is observed from the page. No locator change. |
| `corpus/reference/company-data-cards.md:294` (first citation) | The three-year table is on p. 3; it prints location-based Scope 2 of 2,536,000 tCO2e for 2023, 2,482,200 tCO2e for 2024 and 2,478,700 tCO2e for 2025 | p. 3 | p. 3 prints location-based Scope 2 2,536,000 tCO2e for 2023, 2,482,200 tCO2e for 2024 and 2,478,700 tCO2e for 2025 | "Scope 2 Location-based ... 2,536,000 ... 2,482,200 ... 2,478,700" | ok | The citation is correct. No locator change. |
| `corpus/reference/company-data-cards.md:294` (second citation) | The Data Summary prints Scope 1+2 subtotals of 273,970 tCO2e (2023), 273,263 tCO2e (2024) and 264,179 tCO2e (2025), and a 2024 total of 1,715,200 tCO2e; the table states those printed values | p. 3 | p. 3 prints Subtotal Scope 1 + Scope 2 (market-based) 273,970 tCO2e (2023), 273,263 tCO2e (2024) and 264,179 tCO2e (2025), and Total 1,715,200 tCO2e for 2024 | "Subtotal Scope 1 + Scope 2 (market-based) ... 273,970 ... 273,263 ... 264,179"; "Total emissions ... 1,715,200" | ok | The citation is correct. No locator change. |
| `corpus/reference/company-data-cards.md:298` | Caveat: the data summary rounds each component independently while the subtotal and total are printed at tonne precision; the 2025 report is more precise | p. 3 (and EQUINIX-REPORT-2025, p. 14) | p. 3 prints the rounding caveat and the subtotal and total at tonne precision | "Due to rounding, some of the totals and breakouts may differ." | ok | The EQUINIX-2025 part of the citation is correct. No locator change. |

## Register locators checked the same way

`corpus/reference/verification.md` contains a row for the Equinix printed subtotals and total, keyed to `EQUINIX-2025, p. 3`; its text matches the held PDF and no edit was made. The bibliography entry `EQUINIX-2025` (lines 425-431) cites the PDF URL `https://delivery-p112322-e1154416.adobeaemcloud.com/adobe/assets/deliver/urn:aaid:aem:39ee2b33-ca04-460f-a97b-1e92ef62ec05/Equinix-Inc_2025_Data-Summary.pdf` and records 20 pages, matching the held PDF; no bibliography edit was made.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 3 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 5 |
| `passage not found` | 0 |
| **Total** | **8** |

References corrected in this turn: **0**.

No locator was corrected: every cited page prints the passage or its inputs, and the unprinted figures are arithmetic shares or an unstated rounding unit. Open proposals: none new; `docs/reports/proposal-sheet.md`, `docs/reports/claim-replacements.md`, `docs/reports/signature-sheet.md` and `docs/reports/claim-check-queue.json` were not edited.

Files touched: `docs/reports/equinix-2025-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added). `corpus/reference/company-data-cards.md` was checked and left unchanged. The claim-check queue, proposal files, signature sheet, source cards and bibliography were checked and left unchanged.
