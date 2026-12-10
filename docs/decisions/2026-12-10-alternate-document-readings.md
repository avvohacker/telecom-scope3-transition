# Alternate-document readings: four rows settled in a document other than the one first expected

Date: 2026-12-10. Scope: the 13 `not verifiable` rows of the number ledgers
after the official and archived recoveries. Each stuck quantity was searched
in the other documents already held in the repository, for the same company
and the same quantity, before any new download was considered. Four rows
close; the other nine are in the decision table
`docs/decisions/2026-12-10-not-verifiable-remnant-decisions.md`.

## tef-04 — Telefónica Category 15, 2023, 35,060 tCO2e (`matches`, read on the page)

First expected place: Annual Report 2023, p. 113. That page was read and
prints no Category 15 value; its footnote names only the material
categories. The value is printed one page later, in the same document:

- PDF p. 114, line 13 (evidence `tef-114`): "Investments", which in 2023
  amounted to 35,060 tCO2e. — under "Category 15."

Row: card `telefonica-ar-2023`, `via: page`, evidence `tef-114`, pdf_page
114, page_line 13, source_value 35060. The source is a different page of
the document first expected, and the row note records that difference.

## tef-05 — Telefónica Scope 3 including Category 15, 2023, 2,005,643 tCO2e (`matches`, derived)

No line of the report prints the total including Category 15. The printed
addends are: the p. 113 Scope 3 headline 1,970,583 tCO2e (without
Category 15) and the p. 114 Category 15 value 35,060 tCO2e (tef-04).
1,970,583 + 35,060 = 2,005,643. Row: `kind: arithmetic`, `origin: derived`,
formula `1970583 + {tef-04}`, the `(D)` mark in the corpus stays.

## bt-04 and vr-21 — BT Categories 1+2 together, FY25, 2,087,363 tCO2e (`matches`, derived)

First expected documents: Carbon Reduction Plan 2025 pp. 7-8 (read; they
state no Scope 3 category value) and the whole 12-page plan (read; no
page prints 2,087,363 in any separator form). The two addends are printed
in the BT 2025 CDP Corporate Questionnaire 2025, card
`bt-cdp-climate-response-2025` (SHA-256
`cc17ab3c05a5764a3b62becbe6b2c0b2cc9118ef07063422431f793ff7cf0b0a`),
reporting year ended 30 March 2025 (PDF p. 4):

- PDF p. 158, question 7.8.2: Category 1 (Purchased goods and services)
  1862225 (evidence `bt-158`, row bt-02 `matches`).
- PDF p. 159, question 7.8.2: Category 2 (Capital goods) 225138
  (evidence `bt-159`, row bt-03 `matches`).

1,862,225 + 225,138 = 2,087,363. Rows bt-04 and vr-21 are `arithmetic`
rebuilds of that sum (`{bt-02} + {bt-03}` in the company ledger; the
literal printed addends in the verification ledger, which holds no
bt-02/bt-03 rows of its own). The source is a different document from
the one first expected, and both row notes record that difference.

## Searched, not found

- Telefónica tef-06 (17,830 tCO2e) and tef-08 (2,947,371 tCO2e), 2025:
  searched in the AENOR statement (the document first expected), the
  Climate Action Plan July 2026 on p. 11 (2025 inventory: Scope 1 61,860,
  Scope 2 market-based 17,864, Scope 3 2,373,258, total 2,452,982; the
  nine significant categories only, no Category 5/12/14 lines and no
  2,947,371), and the CDP response (reporting year ended 31 December
  2024, so no 2025 inventory). Neither total is printed as one number in
  any document held; the AENOR addends (Categories 5, 12, 14 and Scopes
  1, 2, 3 on printed p. 9) remain unrebuildable here because the ledger
  holds no rows for them. See the decision table.
- Equinix bib-02/eq-18 (rounding to the nearest 100 tCO2e): searched in
  the Data Summary (p. 3 prints only "Due to rounding, some of the totals
  and breakouts may differ.") and in the 2025 Sustainability Report card,
  whose file is not held locally. No held page prints the precision.
- GSMA bib-01/c12-05/vr-23 (0.13 kWh per GB): searched in the GSMA
  documents held (Mobile Net Zero 2025/2026 and the 2024 report). They
  print kWh/GB ranges and trends, never the 0.13 benchmark of the fourth
  edition, whose file stays behind a free GSMA Intelligence account.
- Cordella c11-10/vr-22 (77.2 kgCO2e over 4.5 years): the JRC files held
  locally are rejected-download pages, and JRC116106 (2020) is a different
  work from the 2021 article in any case. No held document prints 77.2
  for this quantity; coincidental 77.2 strings (e.g. grams per euro in
  the Deutsche Telekom CDP response) are a different quantity and were
  not used.
