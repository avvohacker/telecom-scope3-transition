# WORLD-BANK-GREENTEL citation audit

Date: 2026-12-18.

Base `main` SHA: `094532e09c6c6514965061acb30360d1c5409481`.

Source: the 2 bracketed citations to `WORLD-BANK-GREENTEL` in `corpus/` at the base SHA; the held file `.verify/sources/worldbank.pdf` (45 pages, SHA-256 `4cbac1bc4e55e5a57935516e8eec052554b3d5bf02a36c5ae2e1f1df3ef7026b`); the extracted text `.verify/text/worldbank.txt` (45 pages); the bibliography entry `WORLD-BANK-GREENTEL` (`corpus/reference/bibliography.md`). The held file is the World Bank practitioner's guide *Green telecommunications: Policies and practices for more sustainable networks*, 2024, 45 pp. No source card exists for this key.

## Method

Edition. The held PDF is the 2024 practitioner's guide, 45 pages, SHA-256 `4cbac1bc…f7026b`; the bibliography entry describes the same file ("The refurbished-equipment and secondary-market passage is on p. 13"). The PDF has no bookmark outline.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the header; for the cited pages the printed number is the PDF page number minus 4 (PDF p. 13 → printed p. 9, PDF p. 14 → printed p. 10, PDF p. 17 → printed p. 13, PDF p. 39 → printed p. 35). Thus **printed page = PDF page − 4** for all 45 pages. All 45 pages were checked.

Sections. The document is organized by numbered parts (Sector context, Green procurement, Greening telecom, Enabling environment, Conclusion) with an Annex A. The cited passage is running text in the "Circularity and e-waste" subsection of the Sector context part on printed p. 13. No cited fragment relies on a figure.

Claim-check record. The claim-check queue contains 2 records referencing `WORLD-BANK-GREENTEL` (sentences in `corpus/06-cat2-capital-goods.md` and `corpus/14-circular-economy.md`); they are records and were not edited. The signature sheet contains no row. The proposal sheet contains no row. The bibliography entry names the file and was checked and left unchanged. `corpus/reference/verification.md` contains 1 register row naming `WORLD-BANK-GREENTEL` (line 185, "World Bank refurbished equipment … WORLD-BANK-GREENTEL, p. 13"), which was checked the same way and is `ok`.

The table has one row for each of the 2 bracketed citations to `WORLD-BANK-GREENTEL` in `corpus/`, plus one row for the register locator. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the page the corpus writes at the base SHA. "Reference where the passage is" is the printed page (and PDF page) in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the page is right and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/06-cat2-capital-goods.md:102` | A growing secondary market for refurbished network equipment, including basebands, radio modules, batteries, rectifiers and power equipment. | p. 13 | printed p. 13 (PDF p. 17) | printed p. 13 (PDF p. 17), "Circularity and e-waste": "Refurbished network equipment can be a cost-effective alternative to new equipment. … For mobile operators, examples include basebands, radio modules, batteries, rectifiers, and power equipment." | ok | The cited page prints the passage. |
| `corpus/14-circular-economy.md:55` | Refurbished network equipment is a growing secondary market; operators procure used or remanufactured basebands, radio modules, batteries, rectifiers and power equipment. | p. 13 | printed p. 13 (PDF p. 17) | same as above. | ok | The cited page prints the passage. |
| `corpus/reference/verification.md:185` (register locator) | World Bank refurbished equipment: basebands, radio modules, batteries, rectifiers, power equipment. | p. 13 | printed p. 13 (PDF p. 17) | same as above. | ok | Register locator checked; no edit made to the register. |

## Register locators checked the same way

`corpus/reference/verification.md` line 185 names `WORLD-BANK-GREENTEL, p. 13`; the passage prints on printed p. 13 (PDF p. 17), so the register locator is `ok` and was left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 3 (2 bracketed citations + 1 register locator) |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **3** |

References corrected in this turn: **0**. Both bracketed citations keep their locators. The corpus was not edited and its exports were not regenerated. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged.

## Open proposals

None opened. The citation is supported by the cited page (printed p. 13). No new proposal is needed.

Files touched: `docs/reports/world-bank-greentel-citation-audit.md` (new) and `docs/reports/INDEX.md` (one row added).
