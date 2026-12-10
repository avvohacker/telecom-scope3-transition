# What keeps each `partial` document from `covered`

Date: 2026-12-10. The `covered` rule is unchanged: a document is `covered`
only when every quantity the scanner finds in it is checked and its ledger
holds no unsourced (`not verifiable`) row (`tools/check_numbers.py`,
`coverage_table`). No row of
`docs/decisions/2026-12-10-not-verifiable-remnant-decisions.md` is decided
here; that table stands as it is.

Reason kinds, per blocked row:

- **File not held**: the document that should carry the value is not in the
  repository in readable form (never downloaded, blocked, or only a
  rejected-download page is held).
- **Value not printed**: the document was read and it prints no value for
  the quantity (components only, a range only, or a sentence without the
  figure).

| Document (ledger) | Rows | Verified (`matches`) | Blocked rows and why | Reason kind |
|---|---|---|---|---|
| `corpus/10-cat11-use-of-sold-products.md` (`cat11`) | 1 | 0 | `c11-10` 77.2 kgCO2e: file not read (Cordella 2021, card `cordella-2021`; DOI/Wiley HTTP 403, Springer consent page, no Wayback PDF snapshot; the JRC files held are 244-byte rejected-download pages, and JRC116106 (2020) is a different work) | File not held |
| `corpus/12-network-energy-efficiency.md` (`net12`) | 2 | 1 (`c12-01`) | `c12-05` 0.13 kWh/GB: file not downloaded (GSMA Intelligence Going Green 4th ed. 2025, card `gsmai-going-green-4e-2025`, behind a free account; no account created) | File not held |
| `corpus/reference/bibliography.md` (`bib`) | 2 | 0 | `bib-01` 0.13 kWh/GB: same file-not-held reason as `c12-05`. `bib-02` nearest 100 tCO2e (Equinix rounding): Data Summary p. 3 was read and prints only "Due to rounding, some of the totals and breakouts may differ." | `bib-01` file not held; `bib-02` value not printed |
| `corpus/reference/company-data-cards.md` (`company-data-cards`) | 68 | 65 | `tef-06` 17,830 tCO2e and `tef-08` 2,947,371 tCO2e (Telefónica 2025): AENOR statement printed p. 9 was read; it prints the addends (Categories 5/12/14; Scopes 1, 2, 3) and no such total. `eq-18` 100 tCO2e (Equinix rounding): same read-page reason as `bib-02` | `tef-06`, `tef-08`, `eq-18` value not printed |
| `corpus/reference/verification.md` (`verification`) | 24 | 21 `matches` (+1 `differs`, `vr-09`, a closed historical row) | `vr-22` 77.2 kgCO2e: same file-not-held reason as `c11-10`. `vr-23` 0.13 kWh/GB: same file-not-held reason as `c12-05` | File not held (both) |

Scanner counts on the coverage page (quantities found, checked) are a
different cut from ledger rows: chapter 10 has 1 quantity and 0 checked,
chapter 12 has 2 quantities and 1 checked, bibliography has 2 and 0,
company cards have 62 and 59, verification has 23 and 21 (the `differs`
row `vr-09` counts as checked there). The table above counts ledger rows,
as the gap to `covered` is defined by unsourced rows.

## Closest to `covered`: chapter 12, attempted and not closed

Chapter 10 and chapter 12 each hold exactly one blocked row. Chapter 12
is taken here because one of its two rows is already verified, so closing
`c12-05` alone would make it `covered`; chapter 10 would also need its
sole row closed.

Attempt (same method as the four rows closed on 2026-12-10 in an alternate
document): search the same quantity, 0.13 kWh per GB, in other documents
of the same publisher (GSMA) already held, with unit conversion
(0.13 kWh/GB = 130 MWh/PB). The search swept every readable PDF held
(87 PDFs over 10,000 bytes under `.verify/`; script and log in
`.verify/partial/search.py` and `.verify/partial/search.log`).

Verifiable result: no held document prints 0.13 kWh/GB or 130 MWh/PB.

- Mobile Net Zero 2025 (card `gsma-mnz-2025`, SHA-256
  `4dc1fa012ed6169c029f1bd8056f1324a970f5a01c1c90a1024c9cb820bd766b`),
  PDF p. 28: GSMA Intelligence Energy Efficiency Benchmark 2024 average
  100 MWh/PB; ranges 25-170 MWh/PB and 26-490 MWh/PB. PDF p. 29,
  Table 1: 25-500 MWh/PB.
- Mobile Net Zero 2026 (card `gsma-mnz-2026`, SHA-256
  `e229a2f82965cf65960abdc8442e4ae560712a847426855e31db26c5d97f4e30`),
  PDF p. 27: average 80 MWh/PB; ranges 23-297 MWh/PB and 25-450 MWh/PB.
- The only other exact `0.13` strings in the sweep are different
  quantities (a media-player table, percentages, a start-up cost), and
  the only other kWh/GB point values are the GHG Protocol ICT range
  0.0064-136 kWh/GB, not this benchmark.

The nearest printed averages (100 and 80 MWh/PB = 0.10 and 0.08 kWh/GB)
are different values from different benchmark years; a range is not the
benchmark value. Closing `c12-05` on either would change the corpus
figure, which this turn does not do. The row therefore stays
`not verifiable`, and chapter 12 stays `partial`. The search is recorded
in the row's `reason` in `docs/numbers/net12.json` so the failure is
checkable, not a formula. Coverage is unchanged: 5 `covered`, 5
`partial`.
