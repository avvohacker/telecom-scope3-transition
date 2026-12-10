# All number-page rows: verdicts

Date: 2026-12-10

## Result

The 18 number pages hold **155 rows**. Every row now has a status in
`docs/numbers/verification-summary.md`; **0 rows are silent**.

| Status | Rows | Meaning |
|---|---:|---|
| ok | 124 | The value was read from text, OCR, a workbook cell, or a declared formula. |
| mismatch | 3 | The value was checked and does not match. |
| not-verifiable | 28 | No extracted text exists for the card. |
| **Total** | **155** | |

Of the 155 rows, **127 have a read or arithmetic verdict**. The other 28 have
a named `not-verifiable` reason. `not-verifiable` is a status, not a pass.

## Evidence type

| Evidence | Rows |
|---|---:|
| value read | 108 |
| ocr | 7 |
| arithmetic declared | 16 |
| archive only | 24 |
| **Total** | **155** |

Four of the 16 arithmetic rows have no source text. They are included in the
28 `not-verifiable` rows: their source cards have no extracted text, so the
arithmetic cannot be tied to the source.

## By page group

The 8 pages with published numbers hold 128 rows; the other 10 pages hold 27.

| Group | Rows | ok | mismatch | not-verifiable |
|---|---:|---:|---:|---:|
| 8 pages with published numbers | 128 | 98 | 3 | 27 |
| 10 other number pages | 27 | 26 | 0 | 1 |
| **Total** | **155** | **124** | **3** | **28** |

The 75 published rows were already judged. The 53 rows on the 8 pages that
were not published now split into 25 ok, 1 mismatch and 27 not-verifiable.
The 27 rows on the other 10 pages now split into 26 ok and 1 not-verifiable.

## The three mismatches

| Row | What happens |
|---|---|
| `eq-18` | The published `100 tCO2e` is a rounding precision; no official Equinix document prints `100`. |
| `bib-02` | The same `100 tCO2e` rounding precision in the bibliography page. |
| `vr-09` | The extracted DESNZ text does not carry the row's `0.16591`; the row stays visible and is not changed. |

## The 28 not-verifiable rows

All 28 name a card and a page or cell, but the card has no extracted text in
the workspace. They are not "source absent": the archive holds the card, but a
reader cannot check the number from it.

| Card | Rows |
|---|---:|
| `bt-cdp-climate-response-2025` | 6 |
| `ihs-towers-sustainability-report-2025` | 4 |
| `bt-ar-2026` | 3 |
| `att-crkpi-2025` | 3 |
| `gsmai-going-green-4e-2025` | 3 |
| `iea-key-ai-2026` | 2 |
| `telefonica-aenor-2025` | 2 |
| `tmobile-2025` | 2 |
| `cordella-2021` | 2 |
| `bt-ar-2025` | 1 |
| **Total** | **28** |

The full reason for every row is in the summary's `Reason` column.

## What is left

- The 28 rows cannot be checked until an extracted text or a readable file is
  available for their cards.
- `vr-09` needs a source review; the text does not carry the value.
- `eq-18` and `bib-02` are known rounding findings and stay mismatches.

No value was changed to make a row pass.

## Test

`tests/test_published_summary_links.py` now checks 155 unique summary anchors,
one status per row, and a reason for every `not-verifiable` row. It still
checks the 75 published links.
