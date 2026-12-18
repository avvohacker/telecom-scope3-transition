# ITU-L1410 citation audit

Date: 2026-12-18.

Base `main` SHA: `9252e629b5f1dc9e8582948bb90b6744093a0474`.

Source: the 2 bracketed citations to `ITU-L1410` in `corpus/` at the base SHA (both in `corpus/19-measurement-workflow.md`); the held file `.verify/sources/itu-l1410.pdf` (164 pages, 5,129,958 bytes, SHA-256 `34bb02a27c428c460950811cc45f43ba0a26c7956d3c71454efece7a43061d2a`); the extracted text `.verify/text/itu-l1410.txt`; the source card `sources/itu/itu-l1410.md` (ITU-T L.1410 (11/2024), edition 3.0, *Methodology for environmental life cycle assessments of ICT goods, networks and services*); the bibliography entry `ITU-L1410` (`corpus/reference/bibliography.md`). `corpus/reference/verification.md` contains no register row naming `ITU-L1410`.

## Method

Edition. The held PDF is ITU-T L.1410 (11/2024), edition 3.0, approved 6 November 2024, 164 pages, SHA-256 `34bb02a2…061d2a`, the file the source card and the bibliography entry name (downloaded from the ITU download script as `T-REC-L.1410-202411-I`). The source card records the same hash, byte count and page count.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the running head. For the cited pages:

- PDF p. 31 prints `19` (Rec. ITU-T L.1410 (11/2024) 19, where clause 7.2 "Goal and scope definition" begins). Thus **printed page 19 = PDF page 31**.
- PDF p. 10 prints `viii` (Rec. ITU-T L.1410 (11/2024) viii, the Introduction page that states the two parts). Thus **printed page viii = PDF page 10**.

The supplement's front matter uses roman numerals (i–xvi) for the first 12 PDF pages, then arabic numbering starting at 1 on PDF p. 13.

Sections. The document is organized in clauses (6-11 Part I framework and guidance, 12-15 Part II comparative analysis). Clause 7.2 (goal and scope definition) and 7.3 (life cycle inventory) carry the boundary and allocation rules; the Introduction, p. viii, states the two parts.

Claim-check record. The claim-check queue contains no record keyed `ITU-L1410`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The bibliography entry names the file and was checked and left unchanged.

The table has one row per bracketed citation to `ITU-L1410` in `corpus/` (2 rows). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the clause and page the corpus writes at the base SHA. "Reference where the passage is" is the clause, printed page and PDF page in the held copy. "Source text" is copied from the printed page, in double quotes. Outcome: `ok` = the cited clause and page print the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/19-measurement-workflow.md:96` | ITU-T L.1410 sets the four phases (goal and scope, inventory, impact assessment, interpretation), the boundary that decides which processes belong to the system, and the allocation between a network and the services it carries. | cl. 7.2-7.3, p. 19 | cl. 7.2, printed p. 19 (PDF p. 31), where "7.2 Goal and scope definition" begins; the boundary rules follow in 7.2.2-7.2.4 and the allocation rules in 7.3.3 (printed p. 39 = PDF p. 51) | printed p. 19 (PDF p. 31): "7.2 Goal and scope definition / 7.2.1 Goal and scope of the study / In accordance with [ISO 14040], the goal of an LCA states: …" and (later, cl. 7.2.4/7.3.3) the boundary and allocation rules. | ok | The cited page is where clause 7.2 starts; the boundary/allocation details are in 7.2.2-7.2.4 and 7.3.3 on later pages. No locator corrected. |
| `corpus/19-measurement-workflow.md:98` | Part II of the recommendation covers the comparison with a reference product system, which is the framework behind any claim that a service avoids emissions elsewhere. | Introduction, p. viii | Introduction, printed p. viii (PDF p. 10) | printed p. viii (PDF p. 10): "Part II (clauses 12-15) – Comparative analysis between an ICT product system and a reference product system (baseline scenario): framework and guidance. This part deals with comparative analysis based on LCA results of the ICT goods, networks and services product system and the reference product system." | ok | The cited page prints the Part II statement verbatim. No locator corrected. |

## Register locators checked the same way

No register row names `ITU-L1410`, so none was checked.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 2 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **2** |

References corrected in this turn: **0**. The bracketed citations keep their locators. The corpus was not edited and its exports were not regenerated. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged.

## Open proposals

None opened. The citations are supported by the cited clauses and pages. No new proposal is needed.

Files touched: `docs/reports/itu-l1410-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `.verify/sources/itu-l1410.pdf` (retrieved), `.verify/text/itu-l1410.txt` (extracted).
