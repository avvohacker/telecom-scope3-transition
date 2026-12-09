# Operator totals read back in the source

Checked on 2026-12-09. Five card totals had no printed line behind them: they were taken from a table or a spreadsheet and never re-read in the page. Each row below names the total, where the source prints it, the value printed there, and the value in the card.

| Ledger row | Total | Where it is printed | Printed value | Card value | Result |
| --- | --- | --- | --- | --- | --- |
| `dt-01` | Deutsche Telekom, total Scope 3, 2024 column, first published | `entire-dtag-ar24.pdf`, 3,935,632 bytes, 376 pages, SHA-256 `4062b3a48b145ff91077d99f99e17e0e1f968d493f2b807bb66336340e62fa66`; printed p. 135 = PDF p. 135, line 21, `t CO2e emissions Scope 3 (total) 10,141,734 10,360,124`; repeated on printed p. 138, line 24, `Total gross indirect Scope 3 GHG emissions 11,353,367 10,360,124 10,141,734` | 10,141,734 tCO2e | 10,141,734 tCO2e | coincides |
| `tef-08` | Telefónica, total market-based footprint, 2025, gross (marked D) | `AENOR-verification-statement-2025.pdf`, 1,979,105 bytes, 17 pages, SHA-256 `3771e46c0ce4332d6e044653a543448151f0ef635ccaa5e71446d6f2a870dd39`; printed p. 9 = PDF p. 10, TOTAL column, `Gross Scope 1 greenhouse gas emissions … 80,176.83`, `Gross market-based Scope 2 greenhouse gas emissions … 49,255.10`, `Gross Scope 3 emissions … 2,817,938.96`; no grand-total row is printed | 2,947,370.89 tCO2e, the sum of the three printed rows | 2,947,371 tCO2e | coincides, rounded to the tonne |
| `bt-09` | BT Group, total footprint, FY25 restated | `2026-bt-group-annual-report.pdf`, 21,576,240 bytes, 222 pages, SHA-256 `42f0f92b9d245108422ef4946954871559823958b8449f4e0f18d92b0b9d565c`; printed p. 71 = PDF p. 65, line `Total emissions (Scopes 1,2,3) Tonnes CO2e 3,027,197 3,345,937` | 3,345,937 tCO2e | 3,345,937 tCO2e | coincides |
| `vz-07` | Verizon, total market-based footprint, 2025 (marked D) | `Verizon-EY-independent-Accountants-Report-2025.pdf`, 283,941 bytes, 18 pages, SHA-256 `8ddb98911eec4c358628b7798472098dcc9290089fd3e68e586d16de898365bf`; printed p. 1 of 16 = PDF p. 3, `Scope 1 greenhouse gas (GHG) emissions … 283,397`, `Scope 2 GHG emissions (market-based) … 878,832`, `Scope 3 GHG emissions … 11,999,234`; no total row is printed | 13,161,463 tCO2e, the sum of the three printed rows | 13,161,463 tCO2e | coincides |
| `tmus-02` | T-Mobile US, total market-based footprint, 2023, printed | `t-mobile-2025-corporate-responsibility-data-tables.pdf`, 219,398 bytes, 5 pages, SHA-256 `9dc3380bcf904ad9973ef8bd586c212f906712a0a94126fc3e840ef52d6144a5`; p. 3, line `Total Scope 1, 2, and 3 emissions (using market-based Scope 4) 5,085,464 5,324,973 6,037,157 7,236,962 9,525,178` | 6,037,157 tCO2e | 6,037,157 tCO2e | coincides |

No row differs, so no row waits for a decision. Two of the five totals are marked D in the cards and are not printed as totals: for `tef-08` and `vz-07` the source prints the Scope 1, market-based Scope 2 and Scope 3 rows, and the printed rows add to the card value.

Two side findings, not corrected here:

- The `bt-ar-2026` card records 372 pages; the file behind its hash has 222 pages. Bytes and SHA-256 match the card.
- The `dt-ar-2024` card id belongs to a Telefónica report in `sources/telefonica/dt-ar-2024.md`, so the Deutsche Telekom Annual Report 2024 has no card of its own. Its file was taken on 2026-12-09 from `https://report.telekom.com/annual-report-2024/_assets/downloads/entire-dtag-ar24.pdf`.
