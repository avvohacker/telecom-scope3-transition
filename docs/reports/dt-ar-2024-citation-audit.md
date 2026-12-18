# Deutsche Telekom Annual Report 2024 citation audit

Date: 2026-12-18.

Base `main` SHA: `656d9336292076904c70fdd59098986c139d8746`.

Source: the 3 bracketed citations to `DT-AR-2024` in `corpus/` at the base SHA; the held file `.verify/ten/dt-ar-2024.pdf` (Deutsche Telekom Annual Report 2024, 376 pages, SHA-256 `4062b3a48b145ff91077d99f99e17e0e1f968d493f2b807bb66336340e62fa66`); the extracted text `.verify/text/dt-ar-2024.txt`. Source card: `sources/telekom/dt-ar-2024.md`.

## Method

Edition. The held file is the Deutsche Telekom Annual Report 2024 for the financial year ended 31 December 2024, published 2025, 376 pages. The source card describes the same file.

Page rule. The held copy prints its own page number at the foot of each page: PDF p. 135 prints `135`. Printed page = PDF page for the table pages. The audit used printed page = PDF page.

The table has one row for each bracketed citation to `DT-AR-2024` in `corpus/`: 3 rows. Citations to other sources are not in the table. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the locator the corpus writes. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section, table or box prints the passage; `figure not printed` = a figure of the fragment is printed on no page, including sums and shares; `passage not found` = no passage prints it.

## Citations

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/company-data-cards.md:102` | 2023 row: Scope 3 10,360,124 tCO2e; Scope 1+2 market 257,559 tCO2e; Scope 2 location 3,979,565 tCO2e; total market 10,617,683 tCO2e; Scope 3 share 97.6% | p. 135 | p. 135 prints Scope 3 (total) 10,360,124 tCO2e, Scope 1 and 2 (market-based) 257,559 tCO2e, Scope 2 (location-based) 3,979,565 tCO2e and Total (market-based) 10,617,683 tCO2e | "t CO2e emissions Scope 3 (total) 10,141,734 10,360,124"; "Scope 1 and 2 (market-based) 252,568 257,559"; "t CO2e emissions Scope 2 (location-based) 4,002,218 3,979,565"; "Total t CO2e emissions Scopes 1-3 (market-based) 10,394,301 10,617,683" | figure not printed | Page 135 prints the four addends at tonne precision. The share 97.6% is 10,360,124 / 10,617,683 = 97.57%, arithmetic not printed. No locator change. |
| `corpus/reference/company-data-cards.md:110` (first citation) | 2023: Scope 3 figure 10,360,124 tCO2e | p. 135 | p. 135 prints t CO2e emissions Scope 3 (total) 10,360,124 for 2023 | "t CO2e emissions Scope 3 (total) 10,141,734 10,360,124" | ok | The cited page prints the 2023 Scope 3 total. No locator change. |
| `corpus/reference/company-data-cards.md:110` (second citation) | Location-based Scope 2 is 3,979,565 tCO2e for 2023 | p. 135 | p. 135 prints t CO2e emissions Scope 2 (location-based) 3,979,565 for 2023 | "t CO2e emissions Scope 2 (location-based) 4,002,218 3,979,565" | ok | The cited page prints the 2023 location-based Scope 2 figure. No locator change. |

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 2 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 1 |
| `passage not found` | 0 |
| **Total** | **3** |

References corrected in this turn: **0**. All cited pages print the underlying figures; the one unprinted figure is the arithmetic Scope 3 share 97.6%. No register row, queue record, proposal or signature-sheet entry was changed.

## Open proposals

None opened: every cited passage is printed in the held copy; the unprinted figure is an arithmetic share, which the report does not print.

Files touched: `docs/reports/dt-ar-2024-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added). The corpus, the verification register, the claim-check queue, the proposal sheet, the signature sheet, the bibliography and the source cards were checked and left unchanged. The corpus exports were not regenerated (no value changed).
PY