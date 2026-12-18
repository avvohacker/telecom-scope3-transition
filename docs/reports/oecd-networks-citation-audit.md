# OECD-NETWORKS citation audit

Date: 2026-12-18.

Base `main` SHA: `df5ca856112e2b50518a1e42848b097c028b44dd`.

Source: the 1 bracketed citation to `OECD-NETWORKS` in `corpus/` at the base SHA; the held file `.verify/sources/oecd-networks.pdf` (57 pages, SHA-256 `97382ec57f0a610ba20d05ac9ea25ceffd28f5bb5c2d056fd7e978e481209338`); the extracted text `.verify/text/oecd-networks.txt`; the source card `sources/oecd/oecd-networks.md` (OECD Digital Economy Papers, No. 372, *The environmental sustainability of communication networks*, 28 February 2025); the bibliography entry `OECD-NETWORKS` (`corpus/reference/bibliography.md`).

## Method

Edition. The held PDF is OECD Digital Economy Papers, No. 372, *The environmental sustainability of communication networks*, published 28 February 2025, 57 pages, SHA-256 `97382ec5…209338`. The source card (`sources/oecd/oecd-networks.md`) describes the same file and records the same hash, byte count (4,494,357) and page count. The card also records that until 2026-12-14 it described a different publication (Paper No. 374), corrected to Paper No. 372; the key is unchanged. The bibliography entry names the same paper.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the running head: PDF p. 17 prints `17` (header “ENVIRONMENTAL SUSTAINABILITY OF COMMUNICATION NETWORKS | 17”). Thus **printed page = PDF page** for the cited page. The cited passage was read from the extracted text and confirmed against the PDF page.

Sections. The document is organized in numbered sections with a Foreword and chapters. The cited passage is running text in the chapter on the environmental footprint of communication networks, on printed p. 17. No cited fragment relies on a figure.

Claim-check record. The claim-check queue contains no record keyed `OECD-NETWORKS`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The bibliography entry names the file and was checked and left unchanged. `corpus/reference/verification.md` contains 1 register row naming `OECD-NETWORKS` (line 182, “OECD network footprint | 57% devices, 26% networks, 16% data centres; France 79/16/5 | OECD-NETWORKS, p. 17 | M”), which was checked the same way.

The table has one row for the single bracketed citation to `OECD-NETWORKS` in `corpus/`, plus one row for the register locator. “Fragment” is the phrase or claim the citation supports. “Reference cited” is the page the corpus writes at the base SHA. “Reference where the passage is” is the printed page (and PDF page) in the held copy. “Source text” is copied from the printed page, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the cited page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/00-telecom-value-chain.md:68` | An OECD paper reports that, in a global assessment, the production and use of end-user devices represent about 57% of the annual carbon footprint of the ICT sector, compared with 26% for networks and 16% for data centres; a 2022 French study put devices at 79%, data centres at 16% and networks at 5%. | p. 17 | printed p. 17 (PDF p. 17) | printed p. 17 (PDF p. 17): “the production and use of end-user devices has been assessed in a global context to represent about 57% of the annual carbon footprint of the ICT sector compared to 26% for networks and 16% data centres … In France … end-user devices constituted about 79% of the carbon footprint of ICTs compared to 16% for data centres and 5% for networks” | ok | The cited page prints both the global (57/26/16) and the French (79/16/5) shares. |
| `corpus/reference/verification.md:182` (register locator) | OECD network footprint: 57% devices, 26% networks, 16% data centres; France 79/16/5. | p. 17 | printed p. 17 (PDF p. 17) | same as above. | ok | Register locator checked; no edit made to the register. |

## Register locators checked the same way

`corpus/reference/verification.md` line 182 names `OECD-NETWORKS, p. 17`; the passage prints on printed p. 17 (PDF p. 17), so the register locator is `ok` and was left unchanged. (The register row carries verdict `M`; that verdict concerns the value, not the locator, and was not altered.)

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 2 (1 bracketed citation + 1 register locator) |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **2** |

References corrected in this turn: **0**. The bracketed citation keeps its locator. The corpus was not edited and its exports were not regenerated. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged.

## Open proposals

None opened. The citation is supported by the cited page (printed p. 17). No new proposal is needed.

Files touched: `docs/reports/oecd-networks-citation-audit.md` (new) and `docs/reports/INDEX.md` (one row added).
