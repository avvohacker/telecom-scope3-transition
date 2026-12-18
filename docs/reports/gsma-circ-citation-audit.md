# GSMA-CIRC citation audit

Date: 2026-12-18.

Base `main` SHA: `a7d0c24a2ea3762d5870102f75ae53973984a39d`.

Source: the 1 bracketed citation to `GSMA-CIRC` in `corpus/` at the base SHA; the held file `.verify/sources/gsma-circ.pdf` (4 pages, SHA-256 `378e1857e25fabd9d5db7651d18cc143d626533b168f23ed2ac28d9d0b8f24eb`); the extracted text `.verify/text/gsma-circ.txt`; the source card `sources/gsma/gsma-circ.md`; the bibliography entry `GSMA-CIRC`.

## Method

Edition. The held file is GSMA, *Mobile Device Circularity Targets: Background and Definitions*, last updated 14 March 2025, 4 pages, SHA-256 `378e1857e25fabd9d5db7651d18cc143d626533b168f23ed2ac28d9d0b8f24eb`. The source card and bibliography entry describe the same file.

Page rule. The extracted text marks each PDF page as `===== PAGE n =====`. The held copy carries page labels 1 to 4 (PDF page labels `1`, `2`, `3`, `4`), with the running head `Mobile Device Circularity Targets: Background and Definitions`. Printed page equals PDF page (printed p. n = PDF p. n). Verified on the cited page 2.

Sections. The held copy carries no section numbers; it uses named blocks and headings. The corpus cites the section "Targets". The table below records the section the corpus writes and the place where the passage is.

The table has one row for the single bracketed citation to `GSMA-CIRC` in `corpus/`. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the locator the corpus writes. "Reference where the passage is" is the printed page and section in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited locator prints the fragment; `page wrong` = another page prints it; `section wrong` = another section, box or table prints it; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/14-circular-economy.md:47` | 100% of devices collected through take-back schemes must be repaired, reused or transferred to controlled recycling organisations. | "Targets" | p. 2, "What are the proposed targets?", target 2 | p. 2: "By 2030, 100% of used mobile devices collected through operator take-back schemes are repaired, reused or recycled." | passage not found | The 100% figure and the repaired/reused/recycled clause are printed on p. 2, but the phrase "transferred to controlled recycling organisations" is not printed by the definitions document (it uses "recycled"; the operator commitment page uses "transferred to controlled recycling organisations"). The target is also voluntary, not an obligation. |

## Register locators checked the same way

`corpus/reference/verification.md` does not name `GSMA-CIRC` (no bracketed locator row, no prose mention). No register locator to check.

The claim-check queue (order 277), the proposal sheet, the signature sheet, the bibliography and the source card were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 0 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 1 |
| **Total** | **1** |

References corrected in this turn: **0**. The cited section ("Targets", printed p. 2) is the right place for the 100% target, but the fragment's wording is not printed by the held copy, so no locator was corrected.

## Open proposals

One new open proposal: reword the sentence at `corpus/14-circular-economy.md:47` so that it reads "repaired, reused or recycled" (the wording printed by the definitions document), or replace the citation with the operator commitment page that uses "transferred to controlled recycling organisations"; and change "must" to reflect the voluntary nature of the target. No existing proposal, queue, verification-register, bibliography, proposal-sheet or signature-sheet text was changed.

Files touched: `docs/reports/gsma-circ-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added).
