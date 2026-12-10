# Decision table: the nine remaining `not verifiable` quantities

Date: 2026-12-10. This table decides nothing. It puts, for every quantity
that is still `not verifiable` after the official and archived recoveries
and after the search of the other documents already held (see
`docs/decisions/2026-12-10-alternate-document-readings.md`, which closed
tef-04, tef-05, bt-04 and vr-21), the two open roads in front of the
person who owns the corpus: remove the row, or keep it declared
`not verifiable` with its reason. The four closed rows are listed at the
end for the record.

Roads, per row: **R** = remove the row from the ledger (and the figure
from the corpus text that carries it); **K** = keep the row declared
`not verifiable`, with the reason already recorded in the ledger.

| Id | Company | Quantity | Year | Document that should carry it | What the page prints instead | Road R: remove | Road K: keep declared |
|---|---|---|---|---|---|---|---|
| bib-01 | GSMA Intelligence | Energy per gigabyte, 0.13 kWh (annotation) | 2025 (4th ed.) | `gsmai-going-green-4e-2025`, p. 11 — file never downloaded | Nothing: the official page requires a free account ("Create a free account or sign in…", HTTP 200, 2026-12-10; Wayback 2025-03-23 has the same wording). Held GSMA documents print kWh/GB ranges (Mobile Net Zero 2025, Table 1: 25–500 MWh/PB), never 0.13 | Removes the 0.13 kWh/GB annotation from the bibliography entry; the benchmark then leaves the corpus entirely | Keeps 0.13 in the corpus with the ledger reason naming the official address, the account step, and the owner who must download the PDF with its hash |
| bib-02 | Equinix | Rounding precision of the Data Summary, nearest 100 tCO2e | 2025 | `equinix-2025`, p. 3 (read) | Only "Due to rounding, some of the totals and breakouts may differ." No precision figure on the page; the Sustainability Report card (`equinix-report-2025`) file is not held locally | Removes the "nearest 100 tCO2e" precision claim (and nothing else: every printed value stays) | Keeps a precision the source never states, declared not verifiable; the 100 tCO2e tolerance used for printed totals keeps resting on observation, not on a printed line |
| eq-18 | Equinix | Rounding precision of the components, 100 tCO2e | 2025 | `equinix-2025`, p. 3 (read) | Same line as bib-02. The components on the page are visibly rounded to the hundred, but the precision is not printed | Same removal as bib-02, in the company card | Same keep as bib-02, in the company card |
| c12-05 | GSMA Intelligence | Energy-per-gigabyte benchmark, 0.13 kWh/GB | 2025 (4th ed.) | `gsmai-going-green-4e-2025`, p. 11 — file never downloaded | Nothing; same blocked page as bib-01 | Removes the 0.13 kWh/GB benchmark from the network-efficiency chapter | Keeps it declared, with the same account step and owner named in the reason |
| c11-10 | Cordella et al. (JRC) | Smartphone footprint over 4.5 years, 77.2 kgCO2e | 2021 (article) | `cordella-2021` (DOI 10.1111/jiec.13119) — no readable copy obtained | Nothing readable: Wiley pdfdirect HTTP 403, Springer PDF a 3,038-byte consent page, Wayback has no PDF snapshot. JRC116106 (2020) is a different work and its local files are rejected-download pages | Removes the 77.2 kg figure and the smartphone-lifetime claim it supports in the chapter | Keeps 77.2 declared not verifiable until an official readable copy (or an official archived PDF snapshot) exists |
| vr-22 | Cordella et al. (JRC) | Smartphone footprint, 77.2 kgCO2e | 2021 (article) | `cordella-2021` — same blocked file as c11-10 | Same as c11-10 | Same removal as c11-10, in the verification register | Same keep as c11-10, in the verification register |
| vr-23 | GSMA Intelligence | Energy-per-gigabyte benchmark, 0.13 kWh/GB | 2025 (4th ed.) | `gsmai-going-green-4e-2025`, p. 11 — same blocked file as bib-01/c12-05 | Same as bib-01 | Same removal as bib-01, in the verification register | Same keep as bib-01, in the verification register |
| tef-06 | Telefónica | Categories 5, 12 and 14 outside the 2025 headline, 17,830 tCO2e (sum) | 2025 | `telefonica-aenor-2025`, printed p. 9 (PDF p. 10) (read) | The three categories printed separately: Cat. 5 1,086.79, Cat. 12 6,436.13, Cat. 14 10,306.63 tCO2e; no total of 17,830. Alternates held: Climate Action Plan p. 11 (nine significant categories only, no Cat. 5/12/14 lines); CDP response (reporting year 2024) | Removes the 17,830 subtotal sentence; the three printed addends stay where the corpus already shows them | Keeps the subtotal declared with its reason. Note: the addends are printed, so a future pass could rebuild the sum from ledger rows for the three categories — a ledger change, not a new source |
| tef-08 | Telefónica | Total market-based footprint, gross, 2,947,371 tCO2e (marked D) | 2025 | `telefonica-aenor-2025`, printed p. 9 (PDF p. 10) (read) | Gross Scope 1 80,176.83, Gross market-based Scope 2 49,255.10, Gross Scope 3 2,817,938.96; no total. Alternates held print a different 2025 inventory (Climate Action Plan total 2,452,982 tCO2e) or none for 2025 (CDP 2024, Annual Report 2024 file not held locally) | Removes the 2,947,371 total (D); the three printed gross scopes stay | Keeps the (D) total declared not verifiable. Same note as tef-06: printed addends exist, so a rebuild from new ledger rows is possible without any new document |

## Closed in this pass, for the record (not part of the decision)

| Id | Quantity | Settled by | How |
|---|---|---|---|
| tef-04 | Telefónica Category 15, 2023, 35,060 tCO2e | Same document, different page: Annual Report 2023 p. 114 line 13 (evidence `tef-114`), not p. 113 | `matches`, `via: page`; row note records the different page |
| tef-05 | Telefónica Scope 3 incl. Category 15, 2023, 2,005,643 tCO2e | Printed addends on pp. 113–114 of the same report | `matches`, derived: 1,970,583 + {tef-04} |
| bt-04 | BT Categories 1+2, FY25, 2,087,363 tCO2e | Different document held: BT CDP Corporate Questionnaire 2025, PDF pp. 158–159 (bt-02, bt-03) | `matches`, derived: {bt-02} + {bt-03}; source document differs from the Carbon Reduction Plan first expected, recorded in the row note |
| vr-21 | BT absolute category values, FY25, 2,087,363 tCO2e | Same CDP response, same two pages | `matches`, arithmetic from the two printed addends; the verification ledger holds no bt-02/bt-03 rows, so the formula carries the printed literals |

## Counts after this pass

155 rows: 145 `matches`, 1 `differs` (vr-09, the historical Unknown-column
value), 9 `not verifiable` (the rows of this table). Company ledger: 68
rows, 65 `matches`, 0 `differs`, 3 `not verifiable` (tef-06, tef-08,
eq-18).
