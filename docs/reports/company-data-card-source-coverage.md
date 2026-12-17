# Source coverage of the company data cards

Date: 2026-12-17. For each of the eleven companies in
`corpus/reference/company-data-cards.md`, count the cells that carry a
value against those marked `n.d.` (not disclosed in the cited source),
`n.v.` (not verifiable in this pass) or `n.c.` (not calculated), and
list the gaps by company and data type. No gap was filled and no value
was estimated.

## 1. Main series table (per company, 3 years)

Each company has one table with columns: Year, Scope 3, Scope 1+2
market, Scope 2 location, Total market, Scope 3 share, Locator. There are
5 data cells per row and 3 rows per company (15 cells per company,
165 in total). Every row carries a Locator (source and page).

| Company | Rows | Data cells | Value | n.d. | n.v. | n.c. | Empty |
|---|---:|---:|---:|---:|---:|---:|---:|
| Deutsche Telekom | 3 | 15 | 15 | 0 | 0 | 0 | 0 |
| Vodafone | 3 | 15 | 12 | 3 | 0 | 0 | 0 |
| Telefónica | 3 | 15 | 15 | 0 | 0 | 0 | 0 |
| Orange | 3 | 15 | 15 | 0 | 0 | 0 | 0 |
| BT Group | 3 | 15 | 12 | 3 | 0 | 0 | 0 |
| TIM | 3 | 15 | 15 | 0 | 0 | 0 | 0 |
| AT&T | 3 | 15 | 15 | 0 | 0 | 0 | 0 |
| Verizon | 3 | 15 | 15 | 0 | 0 | 0 | 0 |
| T-Mobile US | 3 | 15 | 13 | 0 | 2 | 0 | 0 |
| Cellnex | 3 | 15 | 15 | 0 | 0 | 0 | 0 |
| Equinix | 3 | 15 | 15 | 0 | 0 | 0 | 0 |
| Total | 33 | 165 | 157 | 6 | 2 | 0 | 0 |

Gaps by data type (main table):
- Scope 2 location, n.d.: Vodafone (3 years), BT Group (3 years) — the
  cited sources print location-based Scope 2 only for a region or a wider
  perimeter, not for the card series.
- Scope 2 location, n.v.: T-Mobile US (2 years) — the cited edition
  could not be retrieved for that figure.

## 2. GSMA comparison table (category shares)

Each company has 4 category cells (Cat. 1, Cat. 2, Cat. 1+2, Cat. 15).

| Company | Cat. 1 | Cat. 2 | Cat. 1+2 | Cat. 15 | Gaps |
|---|---|---|---|---|---|
| Deutsche Telekom | 36.0% | 21.6% | 57.6% | 1.3% | 0 |
| Vodafone | n.d. | n.d. | n.d. | 23.0% | 3 (n.d.) |
| Telefónica | 65.4% | 14.0% | 79.4% | 0.8% | 0 |
| Orange | 52.0% | 22.4% | 74.4% | n.d. | 1 (n.d.) |
| BT Group | n.v. | n.v. | n.v. | n.v. | 4 (n.v.) |
| TIM | 71.0% | 14.1% | 85.1% | 1.0% | 0 |
| AT&T | 36.2% | 28.3% | 64.5% | 0.2% | 0 |
| Verizon | 71.0% | 4.3% | 75.3% | n.c. | 1 (n.c.) |
| T-Mobile US | 32.4% | 20.8% | 53.2% | 0.6% | 0 |
| Cellnex | 9.0% | 64.0% | 73.0% | 0.3% | 0 |
| Equinix | n.d. | n.d. | n.d. | n.d. | 4 (n.d.) |
| Total gaps | | | | | 13 |

Gaps by type: n.d. = 8 (Vodafone 3, Orange 1, Equinix 4); n.v. = 4
(BT Group); n.c. = 1 (Verizon).

## 3. Category completeness matrix (15 categories)

Code meaning: R = reported separately; A = assessed, no separate value;
S = reported separately but excluded from the headline total; T = total
only, no category table; X = excluded as not relevant; N = not reported
or not calculated.

| Company | R | A | S | T | X | N |
|---|---:|---:|---:|---:|---:|---:|
| Deutsche Telekom | 12 | 0 | 0 | 0 | 3 | 0 |
| Vodafone | 1 | 14 | 0 | 0 | 0 | 0 |
| Telefónica | 9 | 1 | 3 | 0 | 2 | 0 |
| Orange | 10 | 0 | 0 | 0 | 5 | 0 |
| BT Group | 11 | 0 | 0 | 0 | 4 | 0 |
| TIM | 13 | 0 | 0 | 0 | 2 | 0 |
| AT&T | 9 | 2 | 0 | 0 | 0 | 4 |
| Verizon | 10 | 0 | 0 | 0 | 4 | 1 |
| T-Mobile US | 11 | 0 | 0 | 0 | 0 | 4 |
| Cellnex | 8 | 0 | 0 | 0 | 0 | 7 |
| Equinix | 0 | 0 | 0 | 15 | 0 | 0 |

Equinix reports only a Scope 3 total with no category table (T = 15).
Vodafone assesses all 15 categories but publishes a separate value for
only one (Investments).

## Summary

- Companies: 11
- Main-table data cells: 165 (157 with values, 6 n.d., 2 n.v., 0 empty);
  every row carries a Locator.
- GSMA comparison table cells with gaps: 13 (8 n.d., 4 n.v., 1 n.c.).
- Category completeness: 15 categories per company; reported separately
  (R) ranges from 0 (Equinix) to 13 (TIM).
- No cell was filled, estimated or derived.
