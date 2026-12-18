# GSMAI-EE citation audit

Date: 2026-12-18.

Base `main` SHA: `ba7b606` (after the external-verification record; audit base is the state of `main` at the start of this turn, `06787b70fa83f597412bdc7b183fb4f9c6afa751` plus `ba7b606`).

Source: the 1 bracketed citation to `GSMAI-EE` in `corpus/` at the base SHA (`corpus/12-network-energy-efficiency.md:35`); the held file `.verify/sources/gsmai-ee.pdf` (25 pages, 1,428,525 bytes, SHA-256 `bfe243edd495a674d129aa7f6c2ad300533119c8b20401bbdce520f931672c3c`); the extracted text `.verify/text/gsmai-ee.txt`; the source card `sources/gsma/gsmai-going-green-2e-2023.md` (*Going green: benchmarking the energy efficiency of mobile networks*, second edition, GSMA Intelligence, February 2023); the bibliography entry `GSMAI-EE` (`corpus/reference/bibliography.md`). `corpus/reference/verification.md` contains no register row naming `GSMAI-EE`.

## Method

Edition. The held PDF is *Going green: benchmarking the energy efficiency of mobile networks (second edition)*, GSMA Intelligence, February 2023, 25 pages, SHA-256 `bfe243…72c3c`. It was recovered from the GSMA Intelligence CMS endpoint `https://prod-cms.gsmaintelligence.com/research-file-download?assetId=18922&reportId=52377` (the public research page `https://www.gsmaintelligence.com/research/going-green-benchmarking-the-energy-efficiency-of-mobile-networks-second-edition` is metadata-only and requires a free account; the CMS endpoint served the PDF directly, 200, `application/pdf`). The card's 25 pages match the held copy.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the running head. For the cited pages, **printed page N = PDF page N** (no offset): PDF p. 4 prints `4`, PDF p. 11 prints `11`.

Sections. The passage the corpus quotes — "87% of network energy in the RAN" and "an average of 0.13 kWh per GB transferred in the RAN in 2021" — is printed twice in the held copy: in the Executive summary "Highlights" on printed p. 4 (PDF p. 4) and in "Findings" on printed p. 11 (PDF p. 11), where Figure 3 ("Where mobile operators use energy in their network operations") accompanies it. The citation `[GSMAI-EE, p. 11]` therefore points at the page that prints the passage.

Claim-check record. The claim-check queue contains no record keyed `GSMAI-EE`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The verification register contains no row naming `GSMAI-EE`. The bibliography entry names the file and was checked and left unchanged.

The table has one row per bracketed citation to `GSMAI-EE` in `corpus/` (1 row). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the page the corpus writes at the base SHA. "Reference where the passage is" is the printed page and PDF page in the held copy. "Source text" is copied from the printed page, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/12-network-energy-efficiency.md:35` | A GSMA Intelligence benchmark found 87% of network energy in the RAN and an average of 0.13 kWh per GB transferred in the RAN in 2021. | p. 11 | printed p. 11 (PDF p. 11), "Findings" with Figure 3 | printed p. 11 (PDF p. 11): "The majority of energy (87%) is consumed in the RAN. Providing coverage across thousands of square kilometres, transforming energy into radio waves, and receiving and processing incoming signals are still energy-intensive functions." and "operators used on average 0.13 kWh of energy to transfer 1 GB of data in their RAN network." (also printed p. 4 (PDF p. 4), "Highlights": "87% of the energy of the participating operators is consumed in the radio access network (RAN)" and "operators used on average 0.13 kWh of energy to transfer 1 GB of data across their RAN networks.") | ok | The cited page prints the passage (Figure 3). The same figures also appear in the Executive summary "Highlights" on printed p. 4. No locator corrected. |

## Register locators checked the same way

No register row names `GSMAI-EE`, so none was checked.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **1** |

References corrected in this turn: **0**. The bracketed citation at `corpus/12-network-energy-efficiency.md:35` keeps its locator `[GSMAI-EE, p. 11]`. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged. No new proposal was opened: the passage is printed on printed p. 11 (PDF p. 11). The source card `sources/gsma/gsmai-going-green-2e-2023.md` was updated from metadata-only to downloaded (file URL, SHA-256, bytes, pages).

Files touched: `docs/reports/gsmai-ee-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `sources/gsma/gsmai-going-green-2e-2023.md` (card updated to downloaded), `.verify/sources/gsmai-ee.pdf` (retrieved), `.verify/text/gsmai-ee.txt` (extracted).
