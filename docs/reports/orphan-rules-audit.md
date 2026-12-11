# Audit of the two rules that moved 43 quantities

Date: 2026-12-11. Question: did the `header-unit` and `exact-token` rules move
the right quantities, for the reason they declare? No rule was changed and no
value was edited by this audit.

## Method

The 43 moved quantities are the table in
[table-prose-coherence.md](table-prose-coherence.md), section "Change since the
first pass": 9 `exact-token` rows, then 34 `header-unit` rows. The sample takes
every fourth row in that order, starting with the first: positions 1, 5, 9, 13,
17, 21, 25, 29, 33 and 37. That is 3 `exact-token` rows and 7 `header-unit`
rows.

Each row was checked as if no rule existed, against the source document and
page named in the ledger row, and against the two corpus places in the report:

1. **Register.** Is the printed value the value in the register row, at the
   printed precision?
2. **Reason.** For `header-unit`: is the unit in the column header or the table
   title, and not taken from a cell? For `exact-token`: is the token the whole
   number, not a part of another number?
3. **Verdict.** After the move, is the row in "coincides" while the two places
   print different values?

Outcomes: **right**, **wrong** (with the page, line and exact text), or **not
decidable** (with the reason).

## Sample

| # | Quantity | Rule | Register row and source page | 1. Register | 2. Reason | 3. Verdict | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | 1.162 MtCO2e | exact-token | `vz-06` 1,162,229 tCO2e; Verizon 2025 review report, printed p. 1 = PDF p. 3: "283,397" and "878,832" | right: 283,397 + 878,832 = 1,162,229, and 1.162 Mt is that value at 3 decimals | right: the token is the whole number, not a part of 11.999 | right: table and prose both print 1.162 MtCO2e | right |
| 2 | 20 MtCO2e | exact-token | no register row; ITU-L1024, Tables 29-30, p. 26 | not decidable: the register has no 20 MtCO2e row | **wrong**: the token is the upper bound of "10-20 MtCO2e", not a quantity | right: both places print the same range, so they are not different | **wrong** |
| 3 | 7.832 MtCO2e | exact-token | `att-04` 7,831,938 tCO2e; AT&T KPI table, 2025 column, prints 7,831,937 | right: 7,831,938 is 62 t from 7,832,000 and rounds to 7.832 Mt | right: the token is the whole number, not a part of 11.005 or 8.540 | right: table and prose both print 7.832 MtCO2e | right |
| 4 | 1,104,385 tCO2e | header-unit | `ora-02` 1,104,385 tCO2e; Orange URD 2025, printed p. 381 = PDF p. 383: "Gross GHG emissions from scope 2 (location based) ... 1,025,455 / 1,104,385 / -7% 1,063,777" | right: the source prints 1,104,385 in the 2024 column | right: the cell is a bare number in the column headed "Scope 2 location (tCO2e)" | right: the prose prints 1,104,385 tCO2e | right |
| 5 | 2,536,000 tCO2e | header-unit | `eq-01` 2,536,000 tCO2e; Equinix 2025 Data Summary, p. 3: "Location-based 2,074,300 2,536,000 2,482,200 2,478,700" | right: the source prints 2,536,000 in the 2023 column | right: the cell is a bare number in the column headed "Scope 2 location (tCO2e)" | right: the prose prints 2,536,000 tCO2e | right |
| 6 | 273,970 tCO2e | header-unit | `eq-07` 273,970 tCO2e; Equinix 2025 Data Summary, p. 3: "Subtotal Scope 1 + Scope 2 (market-based) 348,314 273,970 273,263 264,179" | right: the source prints 273,970 in the 2023 column | right: the cell is a bare number in the column headed "Scope 1+2 market (tCO2e)" | right: the prose prints 273,970 tCO2e | right |
| 7 | 331,703 tCO2e | header-unit | `cx-05` 331,703 tCO2e; Cellnex Integrated Annual Report 2025, p. 101: "Gross location-based Scope 2 GHG emissions 327,251 288,926 331,703 (13) % (12) %" | right: the source prints 331,703 in the 2024 column | right: the cell is a bare number in the column headed "Scope 2 location (tCO2e)" | right: the prose prints 331,703 tCO2e | right |
| 8 | 3,511,076 tCO2e | header-unit | `vz-01` 3,511,076 tCO2e; Verizon 2024 Responsible Business Update, p. 18: "Scope 2 (location-based) 4,006,874 3,511,076 3,596,917 10%" | right: the source prints 3,511,076 in the 2023 column | right: the cell is a bare number in the column headed "Scope 2 location (tCO2e)" | right: the prose prints 3,511,076 tCO2e | right |
| 9 | 4,002,218 tCO2e | header-unit | `dt-04` 4,002,218 tCO2e; Deutsche Telekom Annual Report 2025, p. 133: "t CO2e emissions Scope 2 (location-based) 4,002,218 3,979,565" | right: the source prints 4,002,218 in the 2024 column | right: the cell is a bare number in the column headed "Scope 2 location (tCO2e)" | right: the prose prints 4,002,218 tCO2e | right |
| 10 | 4,816,513 tCO2e | header-unit | `att-01` 4,816,513 tCO2e; AT&T Corporate Responsibility KPIs, GHG table: "Scope 2 location-based GHG emissions (MT CO2e) 4,962,516 4,816,513 4,479,117 4,553,005" | right: the source prints 4,816,513 in the 2023 column | right: the cell is a bare number in the column headed "Scope 2 location (tCO2e)" | right: the prose prints 4,816,513 tCO2e | right |

## The wrong row

Row 2, `20 MtCO2e`, `exact-token`. The rule found the pair (20, MtCO2e) in a
table and in prose and moved the row to "coincides". Both places print a range,
not a quantity:

- `corpus/reference/verification.md:177`: "| L.1024 modem reuse | about 10-20
  MtCO2e per year | ITU-L1024, Tables 29-30 | M |"
- `corpus/reference/verification.md:253`: "| 80-160 MtCO2e and 10-20 MtCO2e
  from lifetime extension | Doc 14 | ... |"
- `corpus/14-circular-economy.md:66`: "reusing all Wi-Fi modems produced could
  avoid around 10–20 MtCO2e per year."

The token `20` is the upper bound of `10-20`, so it is a part of another number
expression. The rule's declared reason ("exact (value, unit) pair in both
places") is satisfied only because the tokenizer splits the range. The row
should not be a quantity, and the move to "coincides" hides that.

## Extension

The same error can hit any `exact-token` row whose token is a range bound. Of
the 9 `exact-token` rows, 2 are range bounds:

- `20 MtCO2e` (row 2 above), from `10-20 MtCO2e`;
- `160 MtCO2e`, from `80-160 MtCO2e`, at `corpus/reference/verification.md:176`
  and `:253`, with the same prose at `corpus/14-circular-economy.md:66`.

The other 7 `exact-token` rows print a standalone number. No `header-unit` row
in the sample is wrong: in all 7, the unit is in the column header and the cell
is a bare number in that column. The sample covers 7 of the 34 `header-unit`
rows; the remaining 27 were not re-read here.

No correction was applied. The owner decides whether to exclude range bounds
from `exact-token`, and whether to re-read the 27 `header-unit` rows not in the
sample.

## Unsamples header-unit rows

Date: 2026-12-11. This section reads the 27 `header-unit` rows that the
sample above did not cover, as the owner asked. Nothing was fixed: the
verdicts are readings, and the fixes come after the owner sees them.

Question for each row: does the unit written in the source table's header
(or table title) justify moving this number, yes or no, and what exactly
does the header print? The page is the one the ledger row cites, read in
the recorded page text (`docs/numbers/company-data-cards.evidence.json`).

The range-bound rule changed on 2026-12-11: a number inside a printed
range is no longer a quantity, so the two `exact-token` range rows
(`20 MtCO2e`, `160 MtCO2e`) have left the moved list and the report now
lists 41 moved quantities (7 `exact-token`, 34 `header-unit`).

| Row | Header as the source prints it | Verdict | Page read |
|---|---|---|---|
| `ora-03` | `Gross GHG emissions scopes 1+2+3` / `Sector` / `Units` / `2025` / `2024 comparable basis`; the unit `All tons CO2eq` stands in a cell of each row | No: the header names a `Units` column, but the unit is a row cell, not the header | Orange URD 2025, printed p. 381 (PDF p. 383) |
| `tef-01` | `GHG emissions` / `Unit` / `2015` ... `2023` / `Performance, base year/2023`; the unit `tCO2e` stands in the `Unit` cell of each row | No: the header prints `Unit`, and the unit itself is a cell | Telefonica Annual Report 2023, p. 113 |
| `ora-01` | Same table as `ora-03`, `2023 comparable basis` column | No: unit in a row cell, not the header | Orange URD 2025, printed p. 381 (PDF p. 383) |
| `eq-11` | `Greenhouse gas (GHG) emissions` / `2019 (baseline) 2023 2024 2025 GRI`; no unit in the table header | No: the header prints no unit; the only unit on the page is the chart title `(mtCO2e)` | Equinix 2025 Sustainability Data Summary, p. 3 |
| `eq-03` | Same header as `eq-11`, row `Scope 2` / `Location-based` | No: the header prints no unit | Equinix 2025 Sustainability Data Summary, p. 3 |
| `eq-02` | Same header as `eq-11`, `2024` column | No: the header prints no unit | Equinix 2025 Sustainability Data Summary, p. 3 |
| `tmus-01` | `Emissions (MT CO₂e)` then `2025 2024 2023 2022 2020`; row `Location-based Scope 2 emissions` | Yes: the table header prints the unit, `MT CO₂e` | T-Mobile US 2025 Data Tables, p. 3 (archived copy) |
| `eq-09` | `Greenhouse gas (GHG) emissions` / `2019 (baseline) 2023 2024 2025 GRI`; row `Subtotal Scope 1 + Scope 2 (market-based)` | No: the header prints no unit | Equinix 2025 Sustainability Data Summary, p. 3 |
| `eq-08` | Same header as `eq-09`, `2023` column | No: the header prints no unit | Equinix 2025 Sustainability Data Summary, p. 3 |
| `cx-08` | Table title `Gross Scopes 1, 2, 3 and total GHG emissions (tCO2e)`, then `Base year 2020 2025 2024` | Yes: the table title prints the unit, `(tCO2e)` | Cellnex Integrated Annual Report 2025, p. 101 |
| `tim-04` | Header `UOM 2025 2024`; the unit `tCO2eq` stands in the `UOM` cell of each row | No: the header prints `UOM`, and the unit itself is a cell | TIM Annual Report 2025, p. 188 |
| `tim-05` | Same header as `tim-04`, row `Gross Scope 1 GHG emissions` | No: the header prints `UOM`, not a unit | TIM Annual Report 2025, p. 188 |
| `vz-03` | `Indicator Name` / `Unit` / `Amount`; the unit `MT of CO2e` stands in the `Unit` cell of each row | No: the header prints `Unit`, and the unit itself is a cell | Verizon 2025 review report, Appendix A p. 1 = PDF p. 3 |
| `cx-02` | Header `2020 (Base year) 2023 2024 % 2024 / 2023 % 2024 / 2020`; the unit `(tCO2eq)` stands in each row label | No: the header prints years only; the unit is in the row label | Cellnex Integrated Annual Report 2024, p. 186 |
| `tim-03` | Same header as `tim-04`, row `Gross Scope 2 Location-Based GHG emissions` | No: the header prints `UOM`, not a unit | TIM Annual Report 2025, p. 188 |
| `vz-02` | `GHG emissions` / `Metric tons (MT) CO2e` / `2019 2023 2024` / `% Reduction 2019 vs. 2024` | Yes: the header line prints the unit, `Metric tons (MT) CO2e` | Verizon 2024 Responsible Business Update, p. 18 |
| `dt-05` | Header `2025 2024 2023 2022`; the unit `t CO2e` stands in each row label (`t CO2e emissions (Scope 2, "location-based")`) | No: the header prints years only; the unit is in the row label | Deutsche Telekom Corporate Responsibility Report 2025, p. 39 |
| `dt-03` | Same header as `dt-05`, `2023` column | No: the header prints years only | Deutsche Telekom Corporate Responsibility Report 2025, p. 39 |
| `att-02` | `Corporate Responsibility KPIs` / a `GHG table` with columns `2022 2023 2024 2025`; the unit `(MT CO2e)` stands in each row label | No: the header prints years only; the unit is in the row label | AT&T Corporate Responsibility KPIs page, p. 1 |
| `att-03` | Same table as `att-02`, `2025` column | No: the header prints years only | AT&T Corporate Responsibility KPIs page, p. 1 |
| `cx-01` | Header `2020 (Base year) 2023 2024 % 2024 / 2023 % 2024 / 2020`; row `Total GHG emissions (market based) (tCO2eq)` | No: the header prints years only; the unit is in the row label | Cellnex Integrated Annual Report 2024, p. 186 |
| `tmus-02` | `Emissions (MT CO₂e)`, then the years; row `Total Scope 1, 2, and 3 emissions (using market-based Scope)` | Yes: the table header prints the unit, `MT CO₂e` | T-Mobile US 2025 Data Tables, p. 3 (archived copy) |
| `tef-03` | Column header `Reporting year`; the unit `(metric tons CO2e)` stands in the question label `(7.7.1) Gross global Scope 2, location-based emissions` | No: the header prints no unit; the unit is in the row label | Telefonica CDP Corporate Questionnaire 2026, PDF p. 152 |
| `tef-02` | Same question label as `tef-03`, past year 1 (2024) | No: the header prints no unit; the unit is in the row label | Telefonica CDP Corporate Questionnaire 2026, PDF p. 153 |
| `cx-06` | Table title `Gross Scopes 1, 2, 3 and total GHG emissions (tCO2e)`, section `Significant Scope 3 GHG emissions`, `Base year 2020 2025 2024` | Yes: the table title prints the unit, `(tCO2e)` | Cellnex Integrated Annual Report 2025, p. 101 |
| `cx-07` | Same title as `cx-06`, section `Total GHG emissions`, `Base year 2020 2025 2024` | Yes: the table title prints the unit, `(tCO2e)` | Cellnex Integrated Annual Report 2025, p. 101 |
| `dt-02` | Table title `Gross Scopes 1, 2, 3 and total GHG emissions`, then `t CO2e` above the year header `2025 2024` | Yes: the unit `t CO2e` stands in the table header, above the years | Deutsche Telekom Annual Report 2025, p. 133 |

All 27 pages were read; none was unreadable. Seven rows hold up (7 yes,
20 no). The 20 `no` rows are not corrections of the values: each source
still prints the value and a unit for it, in a row-label cell, a `Unit`/
`UOM` column cell, or a chart title. They are corrections of the rule's
declared reason only, and no value was changed here.
