# UNCTAD-DER-2024 citation audit

Date: 2026-12-18.

Base `main` SHA: `743c491d4af83064ec012c37f789b6d63dec374d`.

Source: the 1 bracketed citation to `UNCTAD-DER-2024` in `corpus/` at the base SHA; the held text `.verify/sources/unctad-der-2024.txt` extracted from `.verify/sources/unctad-der-2024.pdf` (288 pages, 12,405,084 bytes, SHA-256 `122eba07e8727dc1f973a71a6601a08acd51936f271aeb055bac5f44b42f9fe4`); the source card `sources/unctad/unctad-der-2024.md` (UNCTAD *Digital Economy Report 2024*, 288 pp.); the bibliography entry `UNCTAD-DER-2024` (`corpus/reference/bibliography.md`).

## Method

Edition. The held file is the UNCTAD *Digital Economy Report 2024*, 288 pages, SHA-256 `122eba07…f9fe4`, the file the bibliography entry and the source card name (`https://unctad.org/system/files/official-document/der2024_en.pdf`). The extracted text carries the same byte count (12,405,084) and page count (288) and states that “page N is the PDF page”.

Page rule. The extracted text marks each PDF page as `=== p.N ===`, and the number printed on that page appears as the first token of the page body. For the cited page, PDF p. 102 prints `72` in its running head (“72 / Digital Economy Report 2024 / Shaping an environmentally sustainable and inclusive digital future”), so **printed page 72 = PDF page 102**. The printed page number is the locator used in the citation; the PDF page number is the physical offset. The cited passage was read from the extracted text.

Sections. The document is organized in chapters (Chapter I “Digitalization and environmental sustainability”, Chapter II “Digitalization trends and the material footprint”, Chapter III …). The cited passage is running text with figure III.1.a in Chapter III. No cited fragment relies on a figure.

Claim-check record. The claim-check queue contains no record keyed `UNCTAD-DER-2024`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The bibliography entry names the file and was checked and left unchanged. `corpus/reference/verification.md` contains 3 register rows naming `UNCTAD-DER-2024` (lines 189-191), all with verdict `V`, which were checked the same way.

The table has one row for the single bracketed citation to `UNCTAD-DER-2024` in `corpus/`, plus three rows for the register locators. “Fragment” is the phrase or claim the citation supports. “Reference cited” is the chapter and page the corpus writes at the base SHA. “Reference where the passage is” is the chapter, printed page and PDF page in the held copy. “Source text” is copied from the printed page, in double quotes. Outcome: `ok` = the cited locator prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/10-cat11-use-of-sold-products.md:76` | UNCTAD notes that around 80% of a smartphone's lifecycle impact comes from manufacturing. | ch. III, p. 72 | ch. III, figure III.1.a, printed p. 72 (PDF p. 102) | printed p. 72 (PDF p. 102): “Around 80 per cent of the life cycle energy and GHG impact of a smartphone comes from the manufacturing stage (Clément et al., 2020; Ercan et al., 2016).” | ok | The cited chapter and printed page match; the passage uses “manufacturing stage”, which is the manufacturing share the sentence states. |
| `corpus/reference/verification.md:189` (register locator) | UNCTAD smartphone manufacturing share: around 80%. | ch. III, p. 72 | ch. III, figure III.1.a, printed p. 72 (PDF p. 102) | same as above. | ok | Register locator checked; no edit made to the register. |
| `corpus/reference/verification.md:190` (register locator) | UNCTAD ICT electricity share: about 4% of global electricity in the use stage, 2020. | ch. III, p. 72 | ch. III, printed p. 72 (PDF p. 102) | printed p. 72 (PDF p. 102): “According to Malmodin et al. (2024), the ICT sector used about 4 per cent of global electricity in the use stage and accounted for about 1.4 per cent of global GHG emissions in 2020.” | ok | Register locator checked; no edit made to the register. |
| `corpus/reference/verification.md:191` (register locator) | UNCTAD ICT GHG share: about 1.4% of global GHG emissions, 2020. | ch. III, p. 72 | ch. III, printed p. 72 (PDF p. 102) | same as above. | ok | Register locator checked; no edit made to the register. |

## Register locators checked the same way

`corpus/reference/verification.md` lines 189-191 name `UNCTAD-DER-2024, ch. III, p. 72`; the passage prints on printed p. 72 (PDF p. 102), in Chapter III, so the register locators are `ok` and were left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 4 (1 bracketed citation + 3 register locators) |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **4** |

References corrected in this turn: **0**. The bracketed citation keeps its locator. The corpus was not edited and its exports were not regenerated. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged.

## Open proposals

None opened. The citation is supported by the cited page (printed p. 72 = PDF p. 102). No new proposal is needed.

Files touched: `docs/reports/unctad-der-2024-citation-audit.md` (new) and `docs/reports/INDEX.md` (one row added).
