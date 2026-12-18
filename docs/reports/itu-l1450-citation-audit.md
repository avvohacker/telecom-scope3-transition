# ITU-L1450 citation audit

Date: 2026-12-18.

Base `main` SHA: `83802f2c6d78e872877186a66cdd038c510a9df0`.

Source: the 1 bracketed citation to `ITU-L1450` in `corpus/` at the base SHA (`corpus/01-scopes-boundaries-consolidation.md:47`); the held file `.verify/sources/itu-l1450.pdf` (104 pages, 4,009,826 bytes, SHA-256 `6b616b22ea9053c7c925afc9297ddf7218371e396fb015dbfac51e120b4cf218`); the extracted text `.verify/text/itu-l1450.txt`; the source card `sources/itu/itu-l1450.md` (*Recommendation ITU-T L.1450 (12/2025) — Methodologies for the assessment of the environmental impact of the information and communication technology sector*); the bibliography entry `ITU-L1450` (`corpus/reference/bibliography.md`). `corpus/reference/verification.md` contains no register row naming `ITU-L1450`.

## Method

Edition. The held PDF is *Recommendation ITU-T L.1450 (12/2025)*, approved December 2025, 104 pages, SHA-256 `6b616b22…4cf218`, served by the ITU download script at `https://www.itu.int/rec/dologin_pub.asp?id=T-REC-L.1450-202512-I!!PDF-E&lang=e` without form or login. The card's 104 pages and hash match the held copy. The copy was already present in the local web archive (`.web-archive/itu-l1450.html`, 4,009,826 bytes, SHA-256 `6b616b22…4cf218`) and was copied to `.verify/sources/itu-l1450.pdf`; the hash was recomputed locally and matches. The file starts with `%PDF-`, confirming a valid PDF.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the running head. For the cited section, **printed page N = PDF page N − 8** (front matter of 8 unnumbered pages): PDF p. 9 prints `1`, PDF p. 10 prints `2`.

Sections. Clause 1, "Scope", printed p. 1 (PDF p. 9), states that this Recommendation specifies methodologies for assessing the environmental impact of ICT at a sector level including its future development, and that it consists of two parts: Part I, the methodology for calculating the footprint of the ICT sector with respect to life cycle environmental impact including GHG emissions; Part II, the methodology for defining a GHG emissions budget for the ICT sector considering a 2 °C or lower trajectory. The detailed treatment of imports and exports of ICT goods and services (consumption-based vs. territorial) is defined in §3.2.6 and §3.2.11 (printed pp. 3-4, PDF pp. 11-12). The two allocation mechanisms — strictly proportional contraction, and contraction taking into account the sector's positive second-order effects — are set out in clause 9.2.5 (printed p. 31, PDF p. 39).

Claim-check record. The claim-check queue contains no record keyed `ITU-L1450`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The verification register contains no row naming `ITU-L1450`. The bibliography entry names the file and was checked and left unchanged.

The table has one row per bracketed citation to `ITU-L1450` in `corpus/` (1 row). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section the corpus writes at the base SHA. "Reference where the passage is" is the section, printed page and PDF page in the held copy. "Source text" is copied from the printed page, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/01-scopes-boundaries-consolidation.md:47` | ITU-T L.1450 defines both a sector footprint method (Part I) and a sector budget method (Part II): Part I is the method for the environmental footprint of the ICT sector, built from national and organisational data with explicit treatment of imports, exports and life cycle stages; Part II turns a global carbon budget into a sector budget and a trajectory, using proportional contraction or an adjustment for the sector's net second-order effects. | §1 Scope, p. 1 | §1 Scope, printed p. 1 (PDF p. 9) | printed p. 1 (PDF p. 9), §1 Scope: "This Recommendation specifies methodologies for assessing the environmental impact of information and communication technology (ICT) at a sector level including its future development. It consists of two parts: 1) Part I: The methodology for calculating the footprint of the ICT sector with respect to life cycle environmental impact including greenhouse gas (GHG) emissions; 2) Part II: The methodology for defining a GHG emissions budget for the ICT sector considering a 2ºC or lower trajectory." | ok | The cited section prints the two-part framework that the citation supports (Part I footprint with life cycle impact, Part II budget on a 2 °C or lower trajectory). The elaborating detail is printed elsewhere: imports/exports and national vs. territorial ICT emissions in §3.2.6 and §3.2.11 (printed pp. 3-4, PDF pp. 11-12); proportional contraction and second-order effects in clause 9.2.5 (printed p. 31, PDF p. 39). The printed page p. 1 matches the cited p. 1 (PDF p. 9). No locator corrected. |

## Register locators checked the same way

No register row names `ITU-L1450`, so none was checked.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **1** |

References corrected in this turn: **0**. The bracketed citation at `corpus/01-scopes-boundaries-consolidation.md:47` keeps its locator `[ITU-L1450, §1 Scope, p. 1]`. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged. No new proposal was opened: the two-part framework the citation supports is printed in §1 Scope on printed p. 1 (PDF p. 9); the elaborating detail (imports/exports, proportional contraction, second-order effects) is printed in §3.2.6/§3.2.11 and clause 9.2.5 respectively.

Files touched: `docs/reports/itu-l1450-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `.verify/sources/itu-l1450.pdf` (retrieved, copied from the local web archive), `.verify/text/itu-l1450.txt` (extracted).
