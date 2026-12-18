# ITU-L1390 citation audit

Date: 2026-12-18.

Base `main` SHA: `dd76a7c09a2426ed0c40cd45036a516dd74ea8b7`.

Source: the 1 bracketed citation to `ITU-L1390` in `corpus/` at the base SHA (`corpus/12-network-energy-efficiency.md:67`); the held file `.verify/sources/itu-l1390.pdf` (30 pages, 1,487,891 bytes, SHA-256 `0b43373fe5ea01254053a1782c437d893c0165d5127bc44248ab4ae3d9c38862`); the extracted text `.verify/text/itu-l1390.txt`; the source card `sources/itu/itu-l1390.md` (*Recommendation ITU-T L.1390 (08/2022) — Energy saving technologies and best practices for 5G radio access network (RAN) equipment*); the bibliography entry `ITU-L1390` (`corpus/reference/bibliography.md`). `corpus/reference/verification.md` contains no register row naming `ITU-L1390`.

## Method

Edition. The held PDF is *Recommendation ITU-T L.1390 (08/2022)*, approved August 2022, 30 pages, SHA-256 `0b4337…9c38862`, served by the ITU download script at `https://www.itu.int/rec/dologin_pub.asp?lang=e&id=T-REC-L.1390-202208-I!!PDF-E&type=items`. The card's 30 pages and hash match the held copy.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the running head. For the cited sections, **printed page N = PDF page N − 6** (front matter of 6 unnumbered pages): PDF p. 10 prints `4`, PDF p. 12 prints `6`, PDF p. 14 prints `8`.

Sections. Clause 6 (printed pp. 3-4 = PDF pp. 9-10) covers the overview of energy consumption of 5G. Clause 7, "Energy saving design principles", printed pp. 4-5 (PDF pp. 10-11), carries §7.1 "Dynamic scaling" (printed p. 4 = PDF p. 10), which defines dynamic scaling of resources with real-time changes of service loads. Clause 8, "Energy saving technologies for 5G RAN", printed pp. 6-7 (PDF pp. 12-13), covers time-, spatial-, frequency- and power-domain saving. Clause 9, "AI-based energy saving for 5G RAN", printed pp. 8-9 (PDF pp. 14-15), covers AI-based control.

Claim-check record. The claim-check queue contains no record keyed `ITU-L1390`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The verification register contains no row naming `ITU-L1390`. The bibliography entry names the file and was checked and left unchanged.

The table has one row per bracketed citation to `ITU-L1390` in `corpus/` (1 row). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section the corpus writes at the base SHA. "Reference where the passage is" is the section, printed page and PDF page in the held copy. "Source text" is copied from the printed page, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/12-network-energy-efficiency.md:67` | ITU-T L.1390 describes 5G RAN energy-saving technologies, including dynamic scaling of resources to demand and AI-based control. | §7.1, §8, §9 | §7.1 printed p. 4 (PDF p. 10); §8 printed p. 6 (PDF p. 12); §9 printed p. 8 (PDF p. 14) | printed p. 4 (PDF p. 10), §7.1: "Dynamic scaling. The dynamic capability is the capability of scaling power consumption with real-time changes of service loads." printed p. 6 (PDF p. 12), §8: "Energy saving technologies for 5G RAN. 5G will add many new functionalities to the RAN … there are also large opportunities for energy saving technologies." printed p. 8 (PDF p. 14), §9: "AI-based energy saving for 5G RAN." | ok | Each cited section prints its part of the fragment: §7.1 dynamic scaling, §8 energy-saving technologies, §9 AI-based control. No locator corrected. |

## Register locators checked the same way

No register row names `ITU-L1390`, so none was checked.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **1** |

References corrected in this turn: **0**. The bracketed citation at `corpus/12-network-energy-efficiency.md:67` keeps its locator `[ITU-L1390, §7.1, §8, §9]`. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged. No new proposal was opened: the passage is printed in §7.1, §8 and §9.

Files touched: `docs/reports/itu-l1390-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `.verify/sources/itu-l1390.pdf` (retrieved), `.verify/text/itu-l1390.txt` (extracted).
