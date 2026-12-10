# Ledger value mismatches — classification (2026-12-10)

This report classifies the 20 rows from the first raw check; 18 are now
`ok` or `ok-ocr`, and 2 remain `mismatch`. It changes no published value.
It uses the source text in `.verify/text` and the source cards in
`sources/`.

**Open finding, not corrected:** `bib-02` and `eq-18` publish `100 tCO2e`
as a rounding precision. The official Equinix documents print
`Due to rounding, some of the totals and breakouts may differ` but no
`100`. The value is a precision note, not a printed number. Both rows stay
`mismatch`; no published number is changed. The two owner options are at
the end of this report.

**Owner decisions: one open item.** No source contradicts a published
value; the only open item is the `100` precision note above. The closest case is the
DESNZ total: its printed components sum to 0.14395,
while the page and the site print 0.14396 (difference 0.00001). The page
prints 0.14396, so the site matches the page; the difference is the
source's own five-decimal rounding, not a site error.

## Counts

| Group | Rows |
|---|---:|
| (a) rounding from a declared precision | 4 |
| (b) derived number, recalculated | 7 |
| (c) wrong page mapping | 0 |
| (d) source not readable | 9 |
| Total | 20 |

This is the first-pass grouping. The second pass moved `desnz-2026-methodology`
to `ok`, the five exact derived rows to declared `ok`, and seven image rows
to `ok-ocr`; the two Equinix `100` rows remain `mismatch`. The final counts
are in the table at the end.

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

## (d) Image-only sources — 9 rows

First pass: the pages had no text layer. Second pass, 2026-12-10: RapidOCR
read them. `pip install --user rapidocr-onnxruntime` failed under PEP 668
(the system Python is externally managed); a local virtual environment
succeeded with `rapidocr-onnxruntime` 1.4.4, `pypdfium2` and
`opencv-python-headless`. Pages were rendered at 300 DPI and OCR lines
below confidence 0.5 were dropped. The text is in `.verify/text/ocr/`.

| Rows | Source | Result |
|---|---|---|
| ora-01, ora-02, ora-03 | Orange URD 2025, PDF page 383 | `ok-ocr`: OCR prints `1,025,455`, `1,104,385` and `1,063,777`; all three match. |
| cx-01, cx-02, cx-03, cx-04 | Cellnex 2024, PDF pages 185-187 | `ok-ocr`: OCR prints `456,936.04`, `346,206.87`, `414,708.87` and `297,577.28`. The first two are declared `round: 0`; `456,936` and `346,207` are the whole-tonne values. |
| eq-18, bib-02 | Equinix 2025, PDF page 3 | `mismatch`: the page prints `Due to rounding, some of the totals and breakouts may differ`, not `100`. This is the open finding at the top. |

Every OCR verdict keeps its `-ocr` suffix. The register evidence for
`cellnex-2024` and `orange-urd-2025` is `ocr`, not `value`.

## OCR repeatability and mutation

A second pass used the same PDF pages, 300 DPI and confidence 0.5. The
output is byte-identical to the first pass.

| File | SHA-256 (both passes) | Numeric tokens | Result |
|---|---|---:|---|
| Orange 383 | `0e78d71e314721ed1c83c56faf8b4017c1415f25e826d90a3975ef9fc0230265` | 290 | identical |
| Cellnex 185-187 | `525f4a6aceef759609ca60e8986a2992d150c265470017948992cd6c94d9621e` | 230 | identical |

No digit changed between the two readings. No OCR row was downgraded.

The mutation test changed `1,063,777` to `10,637,770` (ten times) in a
local working copy of the OCR text. The checker returns `ok-ocr` for the
original text and `mismatch-ocr` for the copy. The changed value is
caught.

## Anchors restored — 5 rows

The five rows that were `not-locatable` had no `anchor_line`; the checker
had only the card, and the card does not print the number. The ledger rows
now name the printed line. Each result is `ok`.

| Row | Page | Anchor line | Result |
|---|---|---|---|
| cr-63 | 100 | `Total energy consumption 1,421,442 1,431,744 1,160,230` | `ok` |
| cr-64 | 12 | `portfolio of 113,801 sites - around 120k including` | `ok` |
| dc-01 | 63 | `This is more than double the estimated approximately 415 TWh for 2024 (Figure 2.10), which` | `ok` |
| dc-02 | 63 | `Global electricity consumption by data centres is projected to reach around 945 TWh by 2030` | `ok` |
| rn-01 | 33 | `Operators collectively purchased 54 TWh of renewable electricity in 2023,` | `ok` |

## `cr-82` — arithmetic with a source

`cr-82` has no page. It is `1,421,442 MWh / 113,801 sites = 12.490593...`,
printed as `12.5`. Both mother rows, `cr-63` and `cr-64`, have a printed
line and a page. The ratio is in `declared-arith.json` with tolerance
0.05, half of the printed decimal. It is `ok`, not `derived, no source`.

## Declared arithmetic audit

I checked all 12 cases against the extracted text. Every cited source
line is present after whitespace normalization, and every component is
printed in that line. No case cites a line that is absent from the text.
No case was removed. The five sums/conversions return exactly. The six
roundings and the ratio do not return zero by nature; their differences
stay inside the tolerance declared in the case.

| Case | Kind | Source line | Difference |
|---|---|---|---:|
| tef-05 | sum | yes | 0.0 |
| att-04 | sum | yes | 0.0 |
| vz-06 | sum | yes | 0.0 |
| vz-07 | sum | yes | 0.0 |
| tim-06 | conversion | yes | 0.000 |
| cx-01 | rounding | yes | -0.04, tolerance 0.5 |
| cx-02 | rounding | yes | +0.13, tolerance 0.5 |
| cr-82 | ratio | yes | +0.0094, tolerance 0.05 |
| tim-03 | rounding | yes | -0.45, tolerance 0.5 |
| tim-04 | rounding | yes | -0.37, tolerance 0.5 |
| tim-05 | rounding | yes | -0.30, tolerance 0.5 |
| tim-08 | rounding | yes | +0.227, tolerance 0.5 |

`att-04` and the two Verizon lines wrap across physical lines in the PDF
text; the logical source line is found after whitespace normalization.
`tef-05` now uses the exact curly quote of the page. `cx-01` now uses the
exact OCR numeric row. These are citation-text corrections, not new
values, and they do not change a verdict.

## Cards that rest on OCR or arithmetic

After both passes every ledger card has at least one `ok` or `ok-ocr`
row. `cellnex-2024` and `orange-urd-2025` rest on OCR; their four and three
rows are `ok-ocr`, not plain `ok`. `desnz-2026-methodology` has two `ok`
after the anchor fix. `att-ghg-2025` is `ok` through its declared sum of ten
categories. `equinix-2025` has `ok` rows; its `bib-02` and `eq-18` rows are
the two remaining mismatches.

- **desnz-2026-methodology** — two rows; page 35 prints `0.14396` and the card is right. The anchor was the card's summary sentence, not the table row. The anchor is now the printed row `2025** 0.12943 ... 0.14396 15.5%`; both rows are `ok`. Before: `mismatch`; after: `ok`. The value did not change.
- **att-ghg-2025** — one row; page 9 prints the ten categories and their sum is `7,831,938`. The card and page are right. The row is `ok` through the declared sum in `docs/numbers/declared-arith.json`.
- **cellnex-2024** — four rows; OCR pages 185-187 are readable. All four are `ok-ocr`. `cx-01` and `cx-02` use their declared `round: 0` and a 0.5 tCO2e tolerance.
- **orange-urd-2025** — three rows; OCR page 383 is readable. All three are `ok-ocr`.

The three real categories of the 94 are:

| Category | Cards |
|---|---:|
| value read | 28 |
| OCR | 2 |
| archive only (hash+bytes, no published number) | 64 |

The 28 value cards are the 6 value cards plus 22 ledger cards; `att-ghg-2025`
is the accepted sum. The 12 declared cases are 5 sums/conversions, 6
roundings (4 TIM plus `cx-01` and `cx-02`) and the `cr-82` ratio.

## Equinix `100` — owner options

The full 2025 report and the data summary contain no sentence that
rounds a value to `100 tCO2e`. The only rounding sentence is
`Due to rounding, some of the totals and breakouts may differ.` The
methodology notes 10 and 11 explain the Scope 2 location-based and
market-based methods; they do not declare a precision. There is no
source phrase to turn into a declared rounding case.

Owner options, not applied:

1. Remove the `100 tCO2e` precision figure from `bib-02` and `eq-18`.
2. Declare `100 tCO2e` as the card's own choice, with no source.

## Final table

| Verdict | Rows |
|---|---:|
| ok | 66 |
| ok-ocr | 7 |
| mismatch | 2 |
| not-locatable | 0 |
| never-verified | 0 |
| declared arithmetic cases | 12 |
