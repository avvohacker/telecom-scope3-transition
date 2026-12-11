# Not-verifiable triage, 2026-12-11

Date: 2026-12-11. Scope: the 28 rows whose status in
[verification-summary.md](../numbers/verification-summary.md) is
`not-verifiable`. The status says that the value was not checked, but not
why. For each row this report returns to the declared page, row or table and
reads the held file. The ledger status and the values are unchanged; the dated
outcome is in [not-verifiable-triage.json](not-verifiable-triage.json).

## Result

| Class | Rows |
|---|---:|
| `tool-limit` | 21 |
| `missing-in-source` | 4 |
| `unresolved` | 3 |
| **Total** | **28** |

No row needed OCR, an image read or a rotated table. Every readable page has
selectable text, and a direct page read found the figure. The three causes are:
a missing card text extract (21), a total that the source does not print (4),
and a locked file (3).

## The 28 rows

| Row | Value | Source page | Class | What the page shows |
|---|---|---|---|---|
| cr-66 | 3,833,903 | IHS p. 31 | tool-limit | Row Total, last column: `3,915,085 3,991,324 3,869,806 3,819,455 3,833,903` |
| cr-67 | 37,590 | IHS p. 4 | tool-limit | `of 37,590 positions us as one of the largest` |
| cr-69 | 3,426,268 | IHS p. 31 | tool-limit | Row Diesel (tower), last column: `... 3,427,040 3,426,268` |
| cr-83 | 102.0 | arithmetic | missing-in-source | 3,833,903 / 37,590 = 101.99, printed as 102.0; `102.0` is not printed |
| dc-03 | 485 | IEA p. 10 | tool-limit | `from 485 TWh in 2025 to 950 TWh in 2030` |
| tef-07 | 2,817,939 | AENOR PDF p. 10 | tool-limit | `Gross Scope 3 emissions tCO2e ... 2,817,938.96` |
| tef-08 | 2,947,371 | arithmetic | missing-in-source | 80,176.83 + 49,255.10 + 2,817,938.96 = 2,947,370.89; this total is not printed |
| bt-01 | 59,111 | BT AR 2025 PDF p. 73 | tool-limit | Scope 2 block, FY25 non-UK: `... 2,123 443,863 182 59,111` |
| bt-02 | 1,862,225 | BT CDP PDF p. 158 | tool-limit | Category 1 row, question 7.8.2: `1862225` |
| bt-03 | 225,138 | BT CDP PDF p. 159 | tool-limit | Category 2 row: `225138` |
| bt-04 | 2,087,363 | arithmetic | missing-in-source | 1,862,225 + 225,138 = 2,087,363; no held document prints the sum |
| bt-05 | 207,907 | BT CDP PDF p. 166 | tool-limit | Category row: `207907` |
| bt-06 | 220,544 | BT CDP PDF p. 167 | tool-limit | Category row: `220544` |
| bt-07 | 2,691,172 | BT AR 2026 PDF p. 65 | tool-limit | `Total Scope 3 ... 2,504,064 2,691,172` |
| bt-08 | 654,765 | BT AR 2026 PDF p. 65 | tool-limit | `Total Scopes 1 & 2 (Location-based) ... 654,765` |
| bt-09 | 3,345,937 | BT AR 2026 PDF p. 65 | tool-limit | `Total emissions (Scopes 1,2,3) ... 3,345,937` |
| att-01 | 4,816,513 | KPI page, 2023 | tool-limit | Row `Scope 2 location-based GHG emissions`: 4,816,513 |
| att-02 | 4,479,117 | KPI page, 2024 | tool-limit | Same row: 4,479,117 |
| att-03 | 4,553,005 | KPI page, 2025 | tool-limit | Same row: 4,553,005 |
| tmus-01 | 2,618,452 | T-Mobile p. 3 | tool-limit | `Location-based Scope 2 emissions 2,618,452 ...` |
| tmus-02 | 6,037,157 | T-Mobile p. 3 | tool-limit | `Total Scope 1, 2, and 3 emissions ... 6,037,157 ...` |
| vr-17 | 485 | IEA p. 10 | tool-limit | Same page and line as dc-03 |
| vr-21 | 2,087,363 | arithmetic | missing-in-source | Same rows as bt-04; the sum is not printed |
| vr-22 | 77.2 | Cordella PDF p. 8 | tool-limit | `A CF of 77.2 kg CO2,eq over 4.5 years (equivalent to 17.2 kg CO2,eq/year)` |
| vr-23 | 0.13 | GSMA, locked | unresolved | Official asset HTTP 403; archived catalogue copy has no PDF |
| c11-10 | 77.2 | Cordella PDF p. 8 | tool-limit | Same page and line as vr-22 |
| c12-05 | 0.13 | GSMA, locked | unresolved | Same as vr-23; no held GSMA document prints 0.13 kWh/GB |
| bib-01 | 0.13 | GSMA, locked | unresolved | Same as vr-23 |

## `tool-limit` (21 rows)

The figure is printed on the declared page and a direct read finds it. What
was missing is the card's extracted text, not the number. The page reads were
done on the held file: the IHS report PDF, the IEA page 10 text, the AENOR
statement PDF, the BT 2025 and 2026 annual report PDFs, the BT CDP PDF, the
T-Mobile text, the AT&T live KPI table and the Cordella archive PDF.

Two notes. The BT CDP pages return only the bare number to the text extract,
so the row label comes from the question heading (7.8.2) and the ledger page.
The AENOR statement prints 2,817,938.96 and the ledger rounds it to
2,817,939. Neither note changes the class: the figure is on the page.

## `missing-in-source` (4 rows)

The source prints the parts, not the total:

- **cr-83, 102.0**: 3,833,903 MWh over 37,590 towers is 101.99; the report
  does not print the ratio.
- **bt-04 and vr-21, 2,087,363**: 1,862,225 (p. 158) plus 225,138 (p. 159) is
  exact; no held document prints the combined total.
- **tef-08, 2,947,371**: 2,817,938.96 plus 80,176.83 plus 49,255.10 is
  2,947,370.89; the AENOR statement prints the three rows, not the total.

These are declared arithmetic, and the sums are exact. They are
`missing-in-source` only in the literal sense: the total is not a printed
figure. The owner decides whether to keep them as declared sums or to drop
them from the printed-value set.

## `unresolved` (3 rows)

`vr-23`, `c12-05` and `bib-01` all carry **0.13 kWh/GB** from the GSMA
Intelligence report *Going green*, fourth edition. The official asset answers
HTTP 403, the dated archive is the catalogue page only and has no PDF, and the
report needs a free GSMA Intelligence account. A search of the held GSMA
documents finds 100 and 80 MWh/PB for other benchmark years, not 0.13 kWh/GB.
To decide, the owner must sign in with a free account, download the PDF and
lodge it with its hash.

## The two gravest rows

1. **c12-05, 0.13 kWh/GB**: a benchmark value that no readable document in
   the repository prints. The published page already marks it not verifiable;
   the same value appears twice more in the ledger. This is the only group
   where the source itself cannot be reached.
2. **tef-08, 2,947,371 tCO2e**: a company-level total that no held document
   prints. It is the exact sum of three printed AENOR rows, but a reader
   cannot find the total in the source. `bt-04`/`vr-21` (2,087,363) have the
   same shape.

## Decision

No status and no value changed. The owner decides whether to record the 21
direct page reads as verification evidence, whether to keep the 4 derived
totals as declared arithmetic, and whether to obtain the GSMA PDF or leave
0.13 unsourced.

## The 21 page reads, recorded (2026-12-11)

The owner asked for the 21 `tool-limit` reads to be recorded where the row
lives. Each ledger row now carries a `page_read` line: the date, the page,
the figure as the page prints it, and the words "page read; the card's text
extract was missing the figure".

The pages were opened again on 2026-12-11. The held copies served the IHS
report, the AENOR statement, the BT annual reports of 2025 and 2026, the BT
CDP response and the T-Mobile data tables. The AT&T KPI page answered 200
live. The IEA report and the Cordella article answered 403 at their
registered addresses to a scripted client, so their dated Wayback copies
were read instead; both carry the SHA-256 the card declares
(`a3a47f07…f4858` and `a6cb9601…d21ca`). All 21 pages were readable; none
is left out.

| Row | Page read | Figure as the page prints it |
|---|---|---|
| cr-66 | IHS p. 31 | `3,833,903`, Total row, 2025 column |
| cr-67 | IHS p. 4 | `37,590`, "of 37,590 positions us as one of the largest" |
| cr-69 | IHS p. 31 | `3,426,268`, Diesel (tower) row, 2025 column |
| dc-03 | IEA p. 10 | `485 TWh`, "from 485 TWh in 2025 to 950 TWh in 2030" |
| tef-07 | AENOR p. 10 | `2,817,938.96`, Gross Scope 3 emissions, TOTAL column |
| bt-01 | BT AR 2025 p. 73 | `59,111`, Total consumption (LBM), FY25 non-UK CO2e column |
| bt-02 | BT CDP p. 158 | `1862225`, question 7.8.2 |
| bt-03 | BT CDP p. 159 | `225138`, question 7.8.2 |
| bt-05 | BT CDP p. 166 | `207907`, question 7.8.2 |
| bt-06 | BT CDP p. 167 | `220544`, question 7.8.2 |
| bt-07 | BT AR 2026 p. 65 | `2,691,172`, Total Scope 3, FY25 non-UK column |
| bt-08 | BT AR 2026 p. 65 | `654,765`, Total Scopes 1 & 2 (Location-based), FY25 non-UK column |
| bt-09 | BT AR 2026 p. 65 | `3,345,937`, Total emissions (Scopes 1,2,3), FY25 non-UK column |
| att-01 | KPI page, 2023 | `4,816,513`, Scope 2 location-based GHG emissions (MT CO2e) |
| att-02 | KPI page, 2024 | `4,479,117`, same row |
| att-03 | KPI page, 2025 | `4,553,005`, same row |
| tmus-01 | T-Mobile p. 3 | `2,618,452`, Location-based Scope 2 emissions, 2025 column |
| tmus-02 | T-Mobile p. 3 | `6,037,157`, Total Scope 1, 2, and 3 emissions, 2023 column |
| vr-17 | IEA p. 10 | `485 TWh`, same line as dc-03 |
| vr-22 | Cordella p. 8 | `77.2`, "A CF of 77.2 kg CO2,eq over 4.5 years" |
| c11-10 | Cordella p. 8 | `77.2`, same line as vr-22 |

These reads are recorded as evidence, not merged into the count of verified
rows: the 124 of 155 in [number-row-verdicts.md](number-row-verdicts.md)
stays 124. No ledger status and no value changed. The GSMA report was not
pursued, so `vr-23`, `c12-05` and `bib-01` stay `unresolved`.
