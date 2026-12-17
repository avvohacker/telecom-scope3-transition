# GHGP-ISO-2026 citation audit

Date: 2026-12-17.

Base `main` SHA: `9be76cc5bb4c8eb7860baccfb678b6f4bbf2d654`.

Source: the 6 bracketed citations to `GHGP-ISO-2026` in `corpus/` at the base SHA; the held PDF `.verify/sources/ghgp-iso-2026.pdf` (678,721 bytes, 30 pages, SHA-256 `46c27c7dab0980c831de7f7175034d975278e1081b0ea4519362ffb2f31d5184`), described by the card `sources/ghgp/ghgp-iso-2026.md`; and the extracted PDF text. The key `GHGP-ISO-2026` resolves to one card: the 30-page *GHG Protocol Standard Development Plan* (version 2.0, 29 July 2026). The rights notice is unchanged: the card records `© World Resources Institute and World Business Council for Sustainable Development, 2026. All rights reserved.`; this audit copies only short quotations.

`GHGP-ISO-2026` is the source with the most bracketed citations in `corpus/` that has no citation audit in `docs/reports/INDEX.md` and a held PDF, tied with `GHGP-CS-P1-2025`. The earlier count that included YAML `key_sources` lines is not a citation count; this audit counts only bracketed citations in the body text. The six sit in `corpus/01-scopes-boundaries-consolidation.md` (lines 105, twice), `corpus/17-transition-plan-frameworks.md` (line 90, twice) and `corpus/19-measurement-workflow.md` (line 175, twice); no other chapter cites the key.

## Method

Edition. The held PDF is the 30-page *GHG Protocol Standard Development Plan* (version 2.0, 29 July 2026), SHA-256 `46c27c7dab0980c831de7f7175034d975278e1081b0ea4519362ffb2f31d5184`; the card records the same bytes, pages and hash.

Page rule. The PDF has 30 pages. Every numbered page prints its own number in the header (`Corporate Standard – Standard Development Plan` then the number); printed page = PDF page. There is no offset. The front matter and section openers are unnumbered. Every cited section in this audit is in the numbered run, so the rule is constant and unambiguous.

Sections. Printed p. 3 is `1. Introduction`: it states that the document outlines the objectives, scope of work, standard development process and work plan for producing a consolidated GHG Protocol Corporate Standard (Version 3.0), which integrates and consolidates GHG Protocol's existing entity-level standards (Corporate Standard, Scope 2 Guidance and Scope 3 Standard) and outputs from the Actions and Market Instruments workstream with ISO 14064-1. Printed p. 10 is `6. Deliverables`: it states that the consolidated Corporate Standard (Version 3.0) will integrate and consolidate those standards and workstream outputs into a single standard with multiple parts. Printed p. 13 is `9. Workplan and timeline`: it states that the consolidated draft standard for public consultation is estimated for the second quarter of 2027 and the published revised standard for the fourth quarter of 2028.

Claim-check record. No claim-check queue record names `GHGP-ISO-2026`; the queue was not edited. No register row in `corpus/reference/verification.md` names `GHGP-ISO-2026`.

Signature sheet and proposals. No row of `docs/reports/signature-sheet.md` names `GHGP-ISO-2026` or lines 105, 90 or 175; no signature-sheet row was changed. No row of `docs/reports/proposal-sheet.md` or section of `docs/reports/claim-replacements.md` names `GHGP-ISO-2026` or these lines; no proposal text was changed. No row prose needs a rewrite in this turn. Open proposals: none new.

The table has one row for each of the 6 bracketed citations to `GHGP-ISO-2026` in `corpus/`: lines 105 (two), 90 (two) and 175 (two). "Fragment" is the phrase or claim the citation supports. "Reference cited" is the locator the corpus writes at the base SHA. "Reference where the passage is" is the printed page in the held copy. "Source text" is copied from the printed page, up to 20 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the cited section is right for part and another page of the source prints the missing passage; `section wrong` = another section, table or box replaces the cited wrong section; `figure not printed` = a figure of the fragment is printed on no page of this source, including sums and shares; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/01-scopes-boundaries-consolidation.md:105` (first citation) | The consolidated Corporate Standard (version 3.0) will integrate the Corporate Standard, Scope 2 Guidance, Scope 3 Standard and the Actions and Market Instruments workstream with ISO 14064-1 into a single standard with multiple parts | §1; §6 | pp. 3 and 10 print the integration statement | "produce a consolidated GHG Protocol Corporate Standard (Version 3.0), which integrates and consolidates GHG Protocol's existing entity-level standards ... with ISO 14064-1"; "The updated Corporate Standard will integrate and consolidate GHG Protocol's existing entity-level standards ... and outputs from the Actions and Market Instruments workstream" | ok | The cited sections print the passage. No locator change. |
| `corpus/01-scopes-boundaries-consolidation.md:105` (second citation) | The plan estimates a consolidated draft for public consultation in the second quarter of 2027 and publication in the fourth quarter of 2028 | §9 | p. 14 prints the milestones | "Consolidated draft standard for public consultation (estimated Q2 2027)"; "Published revised standard (estimated Q4 2028)" | ok | The cited section prints the passage. No locator change. |
| `corpus/17-transition-plan-frameworks.md:90` (first citation) | On 29 July 2026 GHG Protocol and ISO announced that they will consolidate ISO 14064-1 with the GHG Protocol Corporate Standard, Scope 2 Guidance, Scope 3 Standard and Actions and Market Instruments workstream into one co-branded corporate standard | §1; §6 | pp. 3 and 10 print the consolidation statement | "produce a consolidated GHG Protocol Corporate Standard (Version 3.0), which integrates and consolidates ... with ISO 14064-1"; "The updated Corporate Standard will integrate and consolidate GHG Protocol's existing entity-level standards" | ok | The cited sections print the passage. No locator change. |
| `corpus/17-transition-plan-frameworks.md:90` (second citation) | The plan estimates a consultation draft for the second quarter of 2027 and publication in the fourth quarter of 2028 | §9 | p. 14 prints the milestones | "Consolidated draft standard for public consultation (estimated Q2 2027)"; "Published revised standard (estimated Q4 2028)" | ok | The cited section prints the passage. No locator change. |
| `corpus/19-measurement-workflow.md:175` (first citation) | The planned consolidation with ISO 14064-1 | §1 | p. 3 prints the consolidation statement | "produce a consolidated GHG Protocol Corporate Standard (Version 3.0), which integrates and consolidates GHG Protocol's existing entity-level standards ... with ISO 14064-1" | ok | The cited section prints the passage. No locator change. |
| `corpus/19-measurement-workflow.md:175` (second citation) | The consolidated standard is estimated for publication in the fourth quarter of 2028, after a consultation draft in the second quarter of 2027 | §9 | p. 14 prints the milestones | "Consolidated draft standard for public consultation (estimated Q2 2027)"; "Published revised standard (estimated Q4 2028)" | ok | The cited section prints the passage. No locator change. |

## Register locators checked the same way

`corpus/reference/verification.md` names no row for `GHGP-ISO-2026`. The bibliography entry `GHGP-ISO-2026` (lines 109-115) cites the Standard Development Plan PDF URL `https://ghgprotocol.org/sites/default/files/2026-07/Consolidated-StandardDevelopmentPlan%28SDP%29-2026.07.29.pdf` and records 30 pages, matching the held PDF; no bibliography edit was made.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 6 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **6** |

References corrected in this turn: **0**.

No locator was corrected: every cited section prints its passage. Open proposals: none new; `docs/reports/proposal-sheet.md`, `docs/reports/claim-replacements.md`, `docs/reports/signature-sheet.md` and `docs/reports/claim-check-queue.json` were not edited.

Files touched: `docs/reports/ghgp-iso-2026-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added). `corpus/` was not touched. The claim-check queue, proposal files, signature sheet, source cards and bibliography were checked and left unchanged.
