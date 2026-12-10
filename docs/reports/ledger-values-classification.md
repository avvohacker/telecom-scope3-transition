# Ledger value mismatches — classification (2026-12-10)

This report classifies the 20 rows that the raw check in
[`ledger-values.md`](ledger-values.md) marks `mismatch`. It changes no
published value. It uses the source text in `.verify/text` and the source
cards in `sources/`.

**Owner decisions: none.** No source contradicts a published number. The
closest case is the DESNZ total: its printed components sum to 0.14395,
while the page and the site print 0.14396 (difference 0.00001). The page
prints 0.14396, so the site matches the page; the difference is the
source's own five-decimal rounding, not a site error. The 100 tCO2e in the
two Equinix rows is a precision note, not a data value; the official
documents do not print it.

## Counts

| Group | Rows |
|---|---:|
| (a) rounding from a declared precision | 4 |
| (b) derived number, recalculated | 7 |
| (c) wrong page mapping | 0 |
| (d) source not readable | 9 |
| Total | 20 |

There is no page-mapping error in the 20. The Verizon total looked like a
page error; it is a derived sum. The two DESNZ rows had a wrong **anchor**,
not a wrong page; they are in group (b).

## (a) Rounding from a declared precision — 4 rows

All four are TIM rows. The table below gives the printed source value, the
published value and the difference. The tolerance is half of the last
printed place: 0.5 tCO2e for whole tonnes. It is not an invented
threshold.

| Row | Card | Page | Published | Source prints | Precision source | Difference | Verdict |
|---|---|---|---:|---:|---|---:|---|
| tim-03 | tim-ar-2025 | PDF 188 | 350,081 | 350,081.45 | E1-6 table, two decimals; the card prints whole tonnes (for example 31,853 and 2,170,925) | 0.45 | ok |
| tim-04 | tim-ar-2025 | PDF 188 | 302,249 | 302,249.37 | same table and card precision | 0.37 | ok |
| tim-05 | tim-ar-2025 | PDF 188 | 31,853 | 31,853.30 | the card itself prints `31,853 tCO2e (2025)` | 0.30 | ok |
| tim-08 | tim-sr-2023 | PDF 138 | 408,431 | 408,430.773 t (408,430,773 kg) | the [305-2] table prints kg; the row label declares `rounded to the tonne` | 0.227 | ok |

For `tim-08` the source card gives the unit but not the rounding wording;
the only declaration is the row label `rounded to the tonne`. The
tolerance is still the declared tonne (0.5), not a new threshold. If the
rule must use the card alone, this row is the one exception to note.

The four Cellnex values look like rounding in the ledger
(`456,936.04`, `346,206.87`), but PDF page 186 has no text layer. They are
in group (d), not here: the page cannot show the decimal.

## (b) Derived numbers — 7 rows

The totals were recalculated from the components. Five return exactly.
Two DESNZ rows do not return exactly; the source page itself prints the
published total.

| Row | Components | Recalculated | Source total | Returns? |
|---|---|---:|---:|---|
| tef-05 | Scope 3 1,970,583 + Category 15 35,060 (p. 113 and p. 114) | 2,005,643 | 2,005,643 | yes |
| att-04 | ten printed Scope 3 categories: 2,836,562 + 2,214,103 + 989,006 + 745,741 + 463,597 + 325,923 + 105,733 + 78,884 + 54,746 + 17,643 | 7,831,938 | 7,831,938 | yes |
| vz-06 | Scope 1 283,397 + market Scope 2 878,832 (PDF 3) | 1,162,229 | 1,162,229 | yes |
| vz-07 | Scope 1 283,397 + market Scope 2 878,832 + Scope 3 11,999,234 (PDF 3) | 13,161,463 | 13,161,463 | yes |
| tim-06 | 408,430,773 kg / 1,000 kg per tonne | 408,430.773 t | 408,430.773 t | yes (unit conversion) |
| ef-03 | electricity generated 0.13096 + losses 0.01299 (DESNZ PDF 35) | 0.14395 | 0.14396 | **no**; difference 0.00001 |
| vr-02 | same two components; the workbook has no consumed cell | 0.14395 | 0.14396 | **no**; difference 0.00001 |

The DESNZ page 35 prints the 2025 row as `0.13096` generated, `0.01299`
losses and `0.14396` consumed. The two components add to `0.14395`; the
page's consumed total is `0.14396`. The site prints the page's total. The
0.00001 is the source's own rounding at five decimals. No published
number is corrected; the owner can decide whether to add a note about the
source-internal difference, but the site value is the page value.

## (c) Wrong page mapping — 0 rows

No row has a printed-page/PDF-page error. The pages in the ledger are the
PDF pages that hold the data. The Verizon rows were not a page error: PDF
page 3 prints the components and the totals are derived. The DESNZ rows
were an anchor error: page 35 is right, but the checker anchored to the
card's summary sentence instead of the table row.

## (d) Source not readable — 9 rows

These stay `not-verifiable`. The number is not guessed and no value is
changed.

| Rows | Source | Why not verifiable |
|---|---|---|
| ora-01, ora-02, ora-03 | Orange URD 2025, PDF page 383 | The page has no text layer (0 characters). The E1-6 table is an image; the three values cannot be read from the text. |
| cx-01, cx-02, cx-03, cx-04 | Cellnex 2024, PDF page 186 | PDF pages 185-187 have no text layer (2 characters each). The E1-6 table is an image. |
| eq-18, bib-02 | Equinix 2025, PDF page 3 | `100` is the card's declared rounding precision, not a data value. The page prints `Due to rounding, some of the totals and breakouts may differ` but not `100`. The card's second pass records that no official document prints `nearest 100 tCO2e`. |

## The ledgers with no `ok`

The four named in the request are not the ones without `ok`. The raw check
has 20 ledger cards with at least one `ok`. `cellnex-2025` has 4 `ok` rows
(plus 2 not-locatable and 1 never-verified); `iea-energy-ai` has 2 `ok`;
`gsma-mnz-2025` has 2 `ok`. Before the anchor fix the cards without `ok` were
`cellnex-2024`, `desnz-2026-methodology`, `att-ghg-2025` and
`orange-urd-2025`; the DESNZ methodology card now has two `ok`.

- **cellnex-2024** — four rows; PDF page 186 has no text layer, so the E1-6 table is an image. The card and rows are right; the text is not readable. Verdict: `not-verifiable`; no `ok`.
- **desnz-2026-methodology** — two rows; page 35 prints `0.14396` and the card is right. The anchor was the card's summary sentence, not the table row. The anchor is now the printed row `2025** 0.12943 ... 0.14396 15.5%`; both rows are `ok`. Before: `mismatch`; after: `ok`. The value did not change.
- **att-ghg-2025** — one row; page 9 prints the ten categories and their sum is `7,831,938`. The card and page are right; the row is a derived sum and the checker had no sum rule. The total returns; the row is `ok`.
- **orange-urd-2025** — three rows; PDF page 383 has no text layer and the E1-6 table is an image. The card and rows are right; the text is not readable. Verdict: `not-verifiable`; no `ok`.

After the classification the cards with a value reading are
**28 of 94**: the 6 value cards plus 22 ledger cards (the 20 raw plus
`att-ghg-2025` and `desnz-2026-methodology`). The raw tool reads 27 of the
94, because `att-ghg-2025` has no single printed total, only the sum of ten
categories that was accepted above; the register counts that card as a
value reading.

The three real categories of the 94 are:

| Category | Cards |
|---|---:|
| hash+bytes (file checked, no value read) | 66 |
| value read | 28 |
| OCR | 0 |

The nine image-only rows (`ora-01..03`, `cx-01..04`, and the four
`cellnex-2024` rows) stay `not-verifiable`, inside the 66 hash+bytes cards.
OCR is not available in this workspace on 2026-12-10: `tesseract` is not
installed, `apt-get` cannot write `/var/lib/apt/lists/partial` as the
unprivileged user, and `sudo -n` fails with `The "no new privileges" flag is
set`. No OCR text was produced and no OCR verdict is claimed. The two
cards without `ok` are `cellnex-2024` and `orange-urd-2025`, both unreadable
tables; their files are still hash-checked.
