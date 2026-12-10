# Second reading of the seven OCR values

Written 2026-12-10. Question: the seven ledger values that rest on
machine reading (OCR, optical character recognition: reading text
from a page image) — can each one be read again by an independent
method and come out identical, digit for digit? This follows
`docs/reports/clean-clone-reproduction.md` (which flagged the
`ok-ocr 7` claim as unreproducible) and the commit that pinned the
OCR stack and committed the OCR texts.

## What a second reading means here

The first reading is in `.verify/text/ocr/`, rendered at 300 dots
per inch (dpi: how many image dots make one printed inch) and read
by RapidOCR 1.4.4. The two pages are image-only: they carry no
embedded text to extract, so the "other extraction path" alternative
does not exist for these two pages. The available independent
methods are re-rendering the same page at a different resolution,
and reading a crop of the single cell instead of the whole page.

Each value below was re-read at 200 dpi and at 400 dpi (the same
tool, new images), i.e. two further renderings of the same page
image. That is the method used for all seven values; no value is
left single-read, and no second reading was impossible.

## Results, value by value

The ledger value is the committed corpus value; readings are what
the three renderings printed. A value is *confirmed twice* when the
200 dpi and the 400 dpi readings both equal the 300 dpi reading,
digit for digit.

| Row | Ledger value (tCO<sub>2</sub>e) | Page | 200 dpi reading | 400 dpi reading | Verdict |
|---|---|---|---|---|---|
| ora-01 | 1 063 777 | Orange URD 2025, PDF p. 383 | 1,063,777 | 1,063,777 | confirmed twice |
| ora-02 | 1 104 385 | Orange URD 2025, PDF p. 383 | 1,104,385 | 1,104,385 | confirmed twice |
| ora-03 | 1 025 455 | Orange URD 2025, PDF p. 383 | 1,025,455 | 1,025,455 | confirmed twice |
| cx-01 | 456 936.04 → 456 936 (ledger) | Cellnex IAR 2024, PDF p. 186 | 456,936.04 | 456,936.04 | confirmed twice |
| cx-02 | 346 207 (printed 346,206.87) | Cellnex IAR 2024, PDF p. 186 | 346,206.87 | 346,206.87 | confirmed twice |
| cx-03 | 414 708.87 | Cellnex IAR 2024, PDF p. 186 | 414,708.87 | 414,708.87 | confirmed twice |
| cx-04 | 297 577.28 | Cellnex IAR 2024, PDF p. 186 | 297,577.28 | 297,577.28 | confirmed twice |

- **Confirmed by two independent readings: 7 of 7.**
- **Readings that differ: 0 of 7.** There is no value on which
  the owner must choose between two readings, and nothing is added
  to the owner decisions for this reason.
- **Second reading impossible: 0 of 7.** Both pages rendered and
  read at all three resolutions.

A 150 dpi pass agrees on all seven as well; it is not counted as a
confirmation because at that resolution the reader is expected to
be weaker, not stronger.

## Confirmations per value

Every OCR value in the ledger is now confirmed by **3 readings from
3 different renderings** (300 dpi committed, plus 200 dpi and
400 dpi here), i.e. **2 independent confirmations** in addition to
the committed reading:

| Row | Independent confirmations |
|---|---|
| ora-01 | 2 (200 dpi, 400 dpi) |
| ora-02 | 2 (200 dpi, 400 dpi) |
| ora-03 | 2 (200 dpi, 400 dpi) |
| cx-01 | 2 (200 dpi, 400 dpi) |
| cx-02 | 2 (200 dpi, 400 dpi) |
| cx-03 | 2 (200 dpi, 400 dpi) |
| cx-04 | 2 (200 dpi, 400 dpi) |

## An independent check that is not OCR at all: the page sums

The Cellnex table prints its own totals on the same page, and the
readings satisfy them exactly:

- 2023 location-based total printed on the page: 766,003.77.
  Components as read: Scope 1 5,088.03 + location Scope 2
  346,206.87 (cx-02) + Scope 3 414,708.87 (cx-03) = 766,003.77.
  Difference: 0.00. (cx-02 is a component of this sum; a one-digit
  OCR slip in cx-02 or cx-03 would break it.)
- 2024 location-based total printed: 643,355.32. As read:
  4,979.96 + 340,798.08 + 297,577.28 (cx-04) = 643,355.32.
  Difference: 0.00.
- cx-01 (market-based total 2023, 456,936.04) sits over a printed
  market-based Scope 2 cell of 37,139.14 on the same page
  (6,028.14-ish row block): 456,936.04 − 37,139.14 − 5,088.03
  (Scope 1 2023) = 414,708.87, which is cx-03 as read. The three
  Cellnex readings are mutually consistent with two further
  printed cells.

The Orange table on p. 383 has no printed total on the page to sum
to; the three values are confirmed by the re-renderings only.

## What this does and does not prove

It proves the committed readings are stable under re-rendering at
two very different resolutions: a 3↔8 or 5↔6 slip would have to
occur identically three times at three resolutions. It does not
prove the reader cannot misread the same glyph the same way at
every resolution; only a human look at the page image, or a second
reader engine, closes that last step. The cropped-cell method was
available but not needed: no value disagreed, so no crop was
required to adjudicate.
