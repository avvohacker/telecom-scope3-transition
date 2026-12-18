# BT-AR-2026 citation audit

Date: 2026-12-18.

Base `main` SHA: `667a2839e1cc8e5430cd0b1635f7781a9f24ca1d`.

Source: the 1 bracketed citation to `BT-AR-2026` in `corpus/` at the base SHA; the held file `.verify/ten2/bt-ar-2026.pdf` (222 pages, SHA-256 `42f0f92b9d245108422ef4946954871559823958b8449f4e0f18d92b0b9d565c`); the bibliography entry `BT-AR-2026` (`corpus/reference/bibliography.md`). The held file is BT Group plc *Annual Report 2026*, 4 June 2026. No extracted text file exists in `.verify/text/`; the PDF was read page by page with PyMuPDF.

## Method

Edition. The held PDF is BT Group plc *Annual Report 2026*, 222 pages, SHA-256 `42f0f92b…b0b9d565c`; the bibliography entry describes the same file ("The FY26 report restates FY25; the Scope 1-3 table and the restatement footnote are on p. 71"). The PDF has no bookmark outline usable for page numbers; the printed page number sits in the footer.

Page rule. The PDF carries a printed page number in the footer on the numbered body pages. The cited page prints `71` on PDF page 65, so **printed page 71 = PDF page 65** for that page. The front matter and section dividers are unnumbered. All 222 pages were scanned; the cited page was read in full.

Sections. The cited passage is the "Our worldwide energy use and greenhouse gas emissions" table, a Scope 1/2/3 inventory for years ending 31 March, with a restatement footnote. No cited fragment relies on a figure.

Claim-check record. The claim-check queue contains no record referencing `BT-AR-2026`. The signature sheet contains no row. The proposal sheet contains no row. The bibliography entry names the file and was checked and left unchanged. `corpus/reference/verification.md` contains no register row naming `BT-AR-2026`.

The table has one row for the single bracketed citation to `BT-AR-2026` in `corpus/`. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the page the corpus writes at the base SHA. "Reference where the passage is" is the printed page (and PDF page) in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the page is right and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/reference/company-data-cards.md:186` | BT's FY26 report restates FY25 to 2,691,172 tCO2e Scope 3, 654,765 tCO2e Scope 1+2 location-based and 3,345,937 tCO2e total. | p. 71 | printed p. 71 (PDF p. 65) | printed p. 71 (PDF p. 65), "Our worldwide energy use and greenhouse gas emissions": "Total Scope 3 Tonnes CO2e 2,504,064 2,691,172"; "Total Scopes 1 & 2 (Location-based) Tonnes CO2e … 654,765"; "Total emissions (Scopes 1,2,3) Tonnes CO2e 3,027,197 3,345,937". | ok | The cited page prints all three restated FY25 figures (Scope 3 2,691,172; Scope 1+2 location-based 654,765; total 3,345,937). |

## Register locators checked the same way

No register row in `corpus/reference/verification.md` names `BT-AR-2026`; none was checked.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 (1 bracketed citation) |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **1** |

References corrected in this turn: **0**. The bracketed citation keeps its locator. The corpus was not edited and its exports were not regenerated. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged.

## Open proposals

None opened. The citation is supported by the cited page (printed p. 71). No new proposal is needed.

Files touched: `docs/reports/bt-ar-2026-citation-audit.md` (new) and `docs/reports/INDEX.md` (one row added).
