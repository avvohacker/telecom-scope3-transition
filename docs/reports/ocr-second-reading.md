# Second reading of the seven OCR values, and arithmetic checks

Written 2026-12-10, extended the same day. Question: the seven
ledger values that rest on machine reading (OCR, optical character
recognition: reading text from a page image) — can each one be read
again by an independent method and come out identical, digit for
digit; does the page itself contain a printed total or partial
that lets the reading be checked by arithmetic (addition of the
printed components, or subtraction back to a printed cell); and
can a completely different reader engine confirm them?

This follows `docs/reports/clean-clone-reproduction.md` (which
flagged the `ok-ocr 7` claim as unreproducible) and the commit that
pinned the OCR stack and committed the OCR texts.

## The four readings now available for each value

| Reading | Engine | Rendering |
|---|---|---|
| 1 (committed) | RapidOCR 1.4.4 | 300 dpi (dots per inch: how many image dots make one printed inch) |
| 2 | RapidOCR 1.4.4 | 200 dpi |
| 3 | RapidOCR 1.4.4 | 400 dpi |
| 4 | EasyOCR 1.7.2 (a different engine: a different detector and a different recogniser, installed from pip alone, no system packages) | 300 dpi |

The two pages are image-only: they carry no embedded text to
extract, so the "other extraction path" alternative does not exist
for these two pages. A 150 dpi pass agrees on all seven as well; it
is not counted as a confirmation because at that resolution the
reader is expected to be weaker, not stronger.

## Confirmations per value

Every OCR value in the ledger is confirmed by **4 readings from 2
different engines and 3 different renderings**, i.e. **3 independent
confirmations** in addition to the committed reading:

| Row | RapidOCR 300 (committed) | RapidOCR 200 | RapidOCR 400 | EasyOCR 300 | Independent confirmations |
|---|---|---|---|---|---|
| ora-01 | 1,063,777 | 1,063,777 | 1,063,777 | 1,063,777 | 3 |
| ora-02 | 1,104,385 | 1,104,385 | 1,104,385 | 1,104,385 | 3 |
| ora-03 | 1,025,455 | 1,025,455 | 1,025,455 | 1,025,455 | 3 |
| cx-01 | 456,936.04 | 456,936.04 | 456,936.04 | 456,936.04 | 3 |
| cx-02 | 346,206.87 | 346,206.87 | 346,206.87 | 346,206.87 | 3 |
| cx-03 | 414,708.87 | 414,708.87 | 414,708.87 | 414,708.87 | 3 |
| cx-04 | 297,577.28 | 297,577.28 | 297,577.28 | 297,577.28 | 3 |

- **Confirmed by independent re-readings: 7 of 7** (three each).
- **Readings that differ: 0 of 7.** There is no value on which
  the owner must choose between two readings, and nothing is added
  to the owner decisions for this reason.
- **Second reading impossible: 0 of 7.**

## The two `ocr` cases in source coverage

`docs/reports/ledger-values-coverage.json` classifies exactly two
cards as `ocr` — `orange-urd-2025` and `cellnex-2024` — and the
note in that file says they are the two OCR cards behind the seven
rows. There are no other `ocr` cases. Both cards were re-read at
200 dpi and 400 dpi (readings 2 and 3 above) and with EasyOCR
(reading 4); all nine pages involved (Orange p. 383; Cellnex
pp. 185–187 in the note, of which the seven rows cite p. 186) read
identically at every resolution and by both engines on every
ledger value.

## Arithmetic checks: which pages print a total to check against

### Cellnex, PDF p. 186 (cx-01 … cx-04): checks possible, all pass

The Cellnex table prints its own totals on the same page. Four
independent identities involve the seven values (all figures
tCO<sub>2</sub>eq, as read, identical in all four readings):

1. Location-based total 2023, printed on the page: **766,003.77**.
   Components: Scope 1 5,088.03 + location Scope 2 **346,206.87**
   (cx-02) + Scope 3 **414,708.87** (cx-03)
   = 5,088.03 + 346,206.87 + 414,708.87 = **766,003.77**.
   Difference: **0.00**.
2. Location-based total 2024, printed: **643,355.32**.
   4,979.96 + 340,798.08 + **297,577.28** (cx-04)
   = **643,355.32**. Difference: **0.00**.
3. Market-based total 2023 (= cx-01), printed: **456,936.04**.
   Scope 1 5,088.03 + market Scope 2 37,139.14 (printed cell) +
   Scope 3 **414,708.87** (cx-03)
   = **456,936.04**. Difference: **0.00**.
4. Market-based total 2024, printed: 319,086.58. Backwards:
   319,086.58 − 4,979.96 − **297,577.28** (cx-04)
   = **16,529.34**, which is the printed market Scope 2 cell for
   2024. Difference: **0.00**.

Four checks possible, four done, four pass with difference 0.00.
A one-digit slip in cx-02, cx-03, cx-04 or in the printed totals
cx-01 is built on would break at least one of them.

### Orange, PDF p. 383 (ora-01 … ora-03): no printed total to sum to

The Orange table prints, for each *segment* (France, Rest of
Europe, MEA, Corporate, Group), the three year columns. The three
ledger values are the **Group** totals for 2023, 2024 and 2025.
The segment cells are printed too, but machine reading at any
resolution isolates only some of them (the 2025 column reads:
France 76,778; Rest of Europe 12,124; MEA 112; Corporate not
isolated), and the 2024/2023 segment cells are merged into long
digit strings the reader cannot split reliably. So no column sum
can be formed from the readings: a check of the form
France + Rest of Europe + MEA + Corporate = Group is **not
possible** from what the readers isolate, and is not claimed.

What does exist is the printed year-change column, and it works
only one way:

- The change printed beside the Group row is **−7 %** for
  2025 against 2024. From the readings:
  1,025,455 (ora-03) ÷ 1,104,385 (ora-02) − 1 = **−7.15 %**,
  which rounds to the printed −7 %. **Consistent.**
- The same column reads −7 % beside the 2024/2023 pair as the
  reader lays the block out, but the readings give
  1,104,385 ÷ 1,063,777 − 1 = **+3.82 %**. The printed −7 %
  therefore belongs to the 2025/2024 comparison, not to
  2024/2023: the OCR line order (2025 value, 2024 value, then
  "−7 % 2023 value" on one line) places the change next to the
  wrong pair. This is a layout artefact of the reading, recorded
  here so nobody "checks" ora-01/ora-02 against −7 % later.
  It is not a value disagreement: all four readings print the
  same three values.

So for Orange: **one arithmetic check possible** (the printed
percentage change, ora-03 against ora-02), **done, consistent**
(−7.15 % computed, −7 % printed). The column-sum check is not
possible from the readings.

## Totals for this report

- Arithmetic checks possible: **5** (4 on the Cellnex page, 1 on
  the Orange page).
- Arithmetic checks done: **5**, **all consistent** (four exact
  sums with difference 0.00; one percentage change −7.15 %
  computed against −7 % printed).
- Confirmation by a second engine: **yes**. EasyOCR 1.7.2,
  installed from pip alone with no system packages, re-read both
  pages and printed the identical seven values. Every value now
  carries 3 independent confirmations (two re-renderings under
  RapidOCR, one re-reading under EasyOCR).

## What this does and does not prove

It proves the committed readings are stable under re-rendering at
three very different resolutions, reproducible by a second,
unrelated reader engine, and — on the Cellnex page — exactly
consistent with the totals the page itself prints, which a
one-digit misread in any of the four values would break. It does
not prove a reader cannot misread the same glyph the same way in
both engines; only a human look at the page image closes that last
step. EasyOCR is a proof run, not a pinned dependency: nothing in
`requirements.txt` changed, and the ledger guard still asserts the
RapidOCR counts only.
