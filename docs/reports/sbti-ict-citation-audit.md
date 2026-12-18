# SBTI-ICT citation audit

Date: 2026-12-18.

Base `main` SHA: `184ccf6f4deb43fdd8e1f238e60142d14e5a1ca9`.

Source: the 1 bracketed citation to `SBTI-ICT` in `corpus/` at the base SHA (`corpus/16-target-setting-sbti.md:78`); the held file `.verify/sources/sbti-ict.pdf` (25 pages, 2,808,840 bytes, SHA-256 `ac4b76e94bdae2536183f19b2a3e2ae639286531b714c92de14e79ce5da10a44`); the extracted text `.verify/text/sbti-ict.txt`; the source card `sources/sbti/sbti-ict-2020.md` (*ITU, GeSI, GSMA and SBTi, "Guidance for ICT companies setting science based targets", 2020 edition*); the bibliography entry `SBTI-ICT` (`corpus/reference/bibliography.md`). `corpus/reference/verification.md` contains no register row naming `SBTI-ICT`.

## Method

Edition. The held PDF is the ICT sector guidance "Guidance for ICT companies setting science based targets", jointly developed by the International Telecommunication Union (ITU), the Global Enabling Sustainability Initiative (GeSI), the GSMA and the Science Based Targets initiative (SBTi), 2020 edition, 25 pages, 2,808,840 bytes, SHA-256 `ac4b76e9…5da10a44`. The card's 25 pages, byte count and hash match the held copy.

Retrieval. The document was downloaded from the SBTi file host without registration; the hash was computed locally with `sha256sum`. No alternate storage or recovery was needed.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the running head. For the cited section, **printed page N = PDF page N** (PDF p. 13 prints `13`, PDF p. 14 prints `14`).

Sections. §3.2, "SETTING A TARGET FOR SCOPE 3 EMISSIONS" (printed p. 13, PDF p. 13), states that the criteria for setting Scope 3 targets are as described in the most recent SBTi criteria document, that this ICT sector guidance does not set any additional criteria for Scope 3 beyond the standard SBTi criteria, that it encourages companies to refer to the ICT sector trajectories in section 2.2 for associated Scope 3 categories, that SBTi criteria require a Scope 3 target when Scope 3 emissions are 40% or more of total Scope 1, 2 and 3 emissions, that the Scope 3 target must cover at least 2/3 of total Scope 3 emissions, and that companies can set either a Scope 3 emissions reduction target, or a supplier or customer engagement target, or a combination of the two. Page 14 (printed p. 14, PDF p. 14) adds that the ICT sectoral target-setting method follows an absolute contraction approach.

Claim-check record. The claim-check queue contains no record keyed `SBTI-ICT`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The verification register contains no row naming `SBTI-ICT`.

The table has one row per bracketed citation to `SBTI-ICT` in `corpus/` (1 row). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section the corpus writes at the base SHA. "Reference where the passage is" is the section, printed page and PDF page in the held copy. "Source text" is copied from the printed page, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/16-target-setting-sbti.md:78` | The SBTi, ITU, GeSI and GSMA guidance for ICT companies covers mobile network operators, fixed network operators and data-centre operators. It provides decarbonisation pathways for the electricity and diesel used in ICT operations, and encourages companies to use the cross-sector absolute contraction approach for Scope 3, or, under V1.3.1, a supplier engagement target where appropriate; V2.0 replaces that option with supplier or customer alignment pathways. | "Scope 3" | §3.2 "SETTING A TARGET FOR SCOPE 3 EMISSIONS", printed p. 13 (PDF p. 13) | printed p. 13 (PDF p. 13), §3.2: "The criteria for setting Scope 3 targets are as described in the most recent SBTi criteria document. This ICT sector guidance does not set any additional criteria for Scope 3 beyond the standard SBTi criteria. However, it encourages companies to refer to the ICT sector trajectories in section 2.2 for associated Scope 3 categories. ... Companies can set either a Scope 3 emissions reduction target, or a supplier or customer engagement target, or a combination of the two." (printed p. 14 (PDF p. 14) adds: "the ICT sectoral target-setting method follows an absolute contraction approach") | ok | The cited section prints the supplier or customer engagement target option ("Companies can set either a Scope 3 emissions reduction target, or a supplier or customer engagement target, or a combination of the two"), which supports the "supplier engagement target" part of the fragment. The claims that the guidance uses the cross-sector absolute contraction approach for Scope 3, and that V1.3.1 allowed a supplier engagement target while V2.0 replaces it with supplier or customer alignment pathways, are not printed in this 2020 document: the absolute contraction approach is described on printed p. 14 as the ICT sectoral method, not as a Scope 3 approach, and the V1.3.1/V2.0 version-specific points come from later SBTi criteria cited separately as SBTI-CNZS-V2. The citation carries no page number, so no page correction applies. No new proposal opened: the engagement target option is printed in §3.2 on printed p. 13 (PDF p. 13). |

## Register locators checked the same way

No register row names `SBTI-ICT`, so none was checked.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **1** |

References corrected in this turn: **0**. The bracketed citation at `corpus/16-target-setting-sbti.md:78` keeps its locator `[SBTI-ICT, "Scope 3"]`. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged. No new proposal was opened: the engagement target option is printed in §3.2 on printed p. 13 (PDF p. 13).

Files touched: `docs/reports/sbti-ict-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `.verify/text/sbti-ict.txt` (extracted; `.verify/sources/sbti-ict.pdf` already held).
