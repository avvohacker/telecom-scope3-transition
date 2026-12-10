# Research source audit — `docs/research/`

Date: 2026-12-10

## Unresolved first

The only research document, `docs/research/operators-scope3-2025.md`, has no
source and no page for any of its five operator rows. The five operator cards
exist in `sources/`, but the document does not cite them.

| # | File:line | Row claim | Numeric values | Why it is unresolved |
|---:|---|---|---|---|
| 1 | `docs/research/operators-scope3-2025.md:5` | Telenor 2025 Scope 3 | `1 097 573`; coverage `10`; categories `1–2`, `3`, `5`, `9–14`, `8` | No card and no page in the document |
| 2 | `docs/research/operators-scope3-2025.md:6` | Telia 2025 Scope 3 | `579 277`; coverage `12`; categories `1–2`, `3–5`, `6–7`, `8` | No card and no page in the document |
| 3 | `docs/research/operators-scope3-2025.md:7` | KDDI 2025 Scope 3 | `5 060 794` and `10 370 447`; coverage `15`; category `15` reported as `0` | No card and no page in the document |
| 4 | `docs/research/operators-scope3-2025.md:8` | Tele2 2025 Scope 3 | `240 827`; coverage `9`; categories `1`, `2`, `3–7`, `8–15` | No card and no page in the document |
| 5 | `docs/research/operators-scope3-2025.md:9` | Chunghwa 2025 Scope 3 | `1 787 620` and `1 706 690`; coverage `13`; categories `1–2`, `3–5`, `6–9`, `10–15`, `8` | No card and no page in the document |

There are 17 values to read in these five rows: five years, seven Scope 3
totals and five coverage counts. The category ranges describe the method; they
are not additional totals.

There are no quoted citations in the file. The inline code `not reported`
appears twice as a status label, not as a quotation with a source.

## Four counts

The claim unit is one operator row. All five rows are unresolved because the
document gives no source or page.

| Result | Claims |
|---|---:|
| Confirmed | 0 |
| Wrong page | 0 |
| Source absent | 5 |
| Text not found | 0 |
| **Total** | **5** |

`Wrong page` is zero because there is no page reference to correct. `Text not
found` is zero because there is no cited page to search. The candidate check
below is separate and does not turn a source-absent row into a confirmed one.

## Candidate evidence, not a citation

I checked the five operator cards and the page-marked text in `.verify/text/`.
These pages exist, but the research document does not name them.

| Row | Candidate card | Pages that exist | Total in the text |
|---|---|---:|---|
| Telenor | `telenor-2025` (299 pages) | PDF 94 and 95 | `1,097,573` found |
| Telia | `telia-ar-2025` (272 pages) | PDF 86 | `579,277` found |
| KDDI | `kddi-2025` (89 pages) | PDF 86 | `5,060,794` found; `10,370,447` not found on any page |
| Tele2 | `tele2-2025` (178 pages) | PDF 74 and 75 | `240,827` found |
| Chunghwa | `chunghwa-2025` (107 pages) | PDF 30, 32 and 95 | `1,706,690.1409` found; `1,787,620` not found; the integer `1,706,690` appears only inside the decimal |

The pages exist in the extracted text. The two absent totals are the KDDI group
figure and the Chunghwa Tracenable figure. The source cards already record both
as unverified. This audit does not add a page or a source to the research file.

## Page corrections

None. The research file has no `[card, p. N]` reference, so there was no wrong
page to correct. I did not invent a source or a page for any row.

## Test

`tests/test_research_citations.py` scans every Markdown file under
`docs/research/` for citations of the form `[CARD-OR-KEY, p. N]` or
`[CARD-OR-KEY, PDF p. N]`. A range such as `pp. 94–95` is checked at both ends.

The test fails when:

- the cited card or corpus key does not exist;
- the page is zero or negative;
- the page is greater than the number of pages in the cited card.

The committed research file has zero citations, so the live check passes. Four
fixture tests prove that a missing card, a page beyond the card and a range whose
end is beyond the card fail, and that a valid citation passes.

The test is offline and reads the committed cards only. It does not need the
`.verify/text/` directory, so it also runs in continuous integration.
