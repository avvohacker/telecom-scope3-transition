# BIESER-2024 citation audit

Date: 2026-12-18.

Base `main` SHA: `b41aebc83ac03f9d76c04403951362c26e9e06bc`.

Source: the 1 bracketed citation to `BIESER-2024` in `corpus/` at the base SHA (`corpus/21-enablement-avoided-emissions.md:81`); the held file `.verify/sources/bieser-2024.pdf` (15 pages, 632,575 bytes, SHA-256 `5c193ea37b183ca6d1cb9049bf6dada26e7ad8157f6af3a02ca3771a45e91b00`); the extracted text `.verify/text/bieser-2024.txt`; the source card `sources/bieser/bieser-2024.md` (*Bieser et al., "The greenhouse gas (GHG) reduction potential of ICT: A critical review of telecommunication companies' GHG enablement assessments", Journal of Industrial Ecology, 2024*); the bibliography entry `BIESER-2024` (`corpus/reference/bibliography.md`). `corpus/reference/verification.md` contains no register row naming `BIESER-2024`.

## Method

Edition. The held PDF is the *Journal of Industrial Ecology* article "The greenhouse gas (GHG) reduction potential of ICT: A critical review of telecommunication companies' GHG enablement assessments", Bieser, J. C. T. et al., 2024, 15 pages, 632,575 bytes, SHA-256 `5c193ea3…45e91b00`, DOI 10.1111/jiec.13524. The card's 15 pages, byte count and hash match the held copy.

Retrieval. The publisher (Wiley, onlinelibrary.wiley.com) blocks scripted clients (HTTP 403, Cloudflare "Just a moment…" challenge) on both the DOI and the PDF address; the JRC repository serves only a stub. The held copy was recovered from the Internet Archive (Wayback Machine) snapshot of 2024-07-13 20:00:54 UTC: `https://web.archive.org/web/20240713200054id_/https://onlinelibrary.wiley.com/doi/pdf/10.1111/jiec.13524`. The snapshot is 632,575 bytes and its SHA-256 is `5c193ea37b183ca6d1cb9049bf6dada26e7ad8157f6af3a02ca3771a45e91b00`, identical to the card. The file starts with `%PDF-`, confirming a valid PDF. The recovery mode (alternate storage, because the primary site blocks scripted clients) is recorded here, as for CORDELLA-2021, JRC-2020 and IEA-KEY-AI-2026.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The PDF carries a printed page number in the running head. For the cited section, **printed page N = PDF page N** for the body (PDF p. 1 prints `1`, PDF p. 2 prints `2`, PDF p. 12 prints `12`); the abstract is on printed p. 1 (PDF p. 1).

Sections. The abstract (printed p. 1, PDF p. 1) states that the authors systematically analyze TNO GHG enablement claims and the underlying methodological approaches and find several methodological shortcomings and inconsistencies, such as different sets of TNO services considered, inconsistent system boundaries, potential double counting of GHG reductions, and a disregard for rebound effects. §5.9, "GHG footprint of TNO operations" (printed p. 12, PDF p. 12), states that while most TNOs include all three scopes (GHG Scopes 1−3) in the GHG footprint, some exclude Scope 3, that excluding Scope 3 significantly reduces the GHG footprint (in the denominator) and should imply a higher enablement factor, and that the enablement factors of many TNOs are of the same order of magnitude although they included different scopes. §6, "Conclusion and recommendations" (printed p. 13, PDF p. 13), concludes that the GHG enablement assessments encounter several methodological challenges, leading to inconsistent estimations and limited validity of results.

Claim-check record. The claim-check queue contains no record keyed `BIESER-2024`. The signature sheet contains no row for it. The proposal sheet contains no row for it. The verification register contains no row naming `BIESER-2024`. The bibliography entry names the file and was checked and left unchanged.

The table has one row per bracketed citation to `BIESER-2024` in `corpus/` (1 row). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section the corpus writes at the base SHA. "Reference where the passage is" is the section, printed page and PDF page in the held copy. "Source text" is copied from the printed page, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section prints the passage and the cited one does not; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

## Table

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/21-enablement-avoided-emissions.md:81` | A 2024 review of telecommunication operators' enablement assessments found inconsistency in denominators, scope coverage and methods, which limits comparability. Some operators excluded Scope 3 from the footprint used to calculate the enablement factor, which mechanically raises the ratio. | abstract | abstract, printed p. 1 (PDF p. 1); §5.9 "GHG footprint of TNO operations", printed p. 12 (PDF p. 12) | printed p. 1 (PDF p. 1), abstract: "In this paper, we systematically analyze TNO GHG enablement claims and the underlying methodological approaches. We find several methodological shortcomings and inconsistencies, such as different sets of TNO services considered, inconsistent system boundaries, potential double counting of GHG reductions, and a disregard for rebound effects." printed p. 12 (PDF p. 12), §5.9: "While most TNOs include all three scopes (GHG Scopes 1−3) in the GHG footprint, some exclude Scope 3. Excluding Scope 3 significantly reduces the GHG footprint (in the denominator) and should imply a higher enablement factor." | ok | The cited section (abstract) prints the general inconsistency claim (methodological shortcomings and inconsistencies, inconsistent system boundaries). The more specific claim that some operators excluded Scope 3 from the footprint, mechanically raising the ratio, is printed in §5.9 on printed p. 12 (PDF p. 12), not in the abstract. The citation is summary-level and the abstract supports the primary claim, so no locator correction is applied; the §5.9 location is noted for the Scope 3 detail. The citation carries no page number, so no page correction applies. No new proposal opened: the inconsistency claim is printed in the abstract and the Scope 3 exclusion detail is printed in §5.9. |

## Register locators checked the same way

No register row names `BIESER-2024`, so none was checked.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 1 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **1** |

References corrected in this turn: **0**. The bracketed citation at `corpus/21-enablement-avoided-emissions.md:81` keeps its locator `[BIESER-2024, abstract]`. The bibliography entry, the claim-check queue, the proposal sheet, the signature sheet and the verification register were checked and left unchanged. No new proposal was opened: the inconsistency claim is printed in the abstract on printed p. 1 (PDF p. 1) and the Scope 3 exclusion detail is printed in §5.9 on printed p. 12 (PDF p. 12).

Files touched: `docs/reports/bieser-2024-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added), `.verify/sources/bieser-2024.pdf` (retrieved from the Internet Archive, SHA `5c193ea3…45e91b00`), `.verify/text/bieser-2024.txt` (extracted).
