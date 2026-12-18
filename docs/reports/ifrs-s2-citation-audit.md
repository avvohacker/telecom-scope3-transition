# IFRS-S2 citation audit

Date: 2026-12-18.

Base `main` SHA: `d38388905451707e0987f7d6fb2b18d1d893c8cf`.

Source: the 6 bracketed citations to `IFRS-S2` in `corpus/` at the base SHA; the held file `.verify/lotto10/ifrs-test.bin` (IFRS S2 Climate-related Disclosures, June 2023, 46 pages, SHA-256 `a9b07bef9e2d899615d3a093b1e86deff625567ce6274bc73117d1c2b67d15a4`); the held file `.verify/lotto10/ifrs-transition-guidance-2025.pdf` (IFRS Foundation guidance, Disclosing information about an entity's climate-related transition, including information about transition plans, in accordance with IFRS S2, June 2025, 66 pages, SHA-256 `c90027041817e2e9bbaa7510843c29649e5e454cfce891718512e03bc2a39e8c`); the source cards `sources/eu/ifrs-s2.md` and `sources/eu/ifrs-transition-guidance.md`.

## Method

Edition. Two documents share the key `IFRS-S2`: the IFRS S2 Climate-related Disclosures standard, issued June 2023 (held file `.verify/lotto10/ifrs-test.bin`, 46 pages, SHA-256 `a9b07bef9e2d899615d3a093b1e86deff625567ce6274bc73117d1c2b67d15a4`), and the IFRS Foundation guidance "Disclosing information about an entity's climate-related transition, including information about transition plans, in accordance with IFRS S2", June 2025 (held file `.verify/lotto10/ifrs-transition-guidance-2025.pdf`, 66 pages, SHA-256 `c90027041817e2e9bbaa7510843c29649e5e454cfce891718512e03bc2a39e8c`). The source cards describe the same two files. The standard carries paragraph 14(a)(i)-(v) and the June 2025 guidance carries the passage about the IFRS Foundation assuming the TPT disclosure-specific material.

Page rule. For the standard, the held copy prints the page number at the foot of each numbered page: PDF p. 4 prints `3`, PDF p. 5 prints `4`, and so on through PDF p. 45 printing `44`; PDF pp. 1-3 and 46 print no number (cover, title, disclaimer, colophon). Printed page = PDF page − 1 for PDF pp. 4-45. For the June 2025 guidance, PDF p. 1 is an unnumbered cover and PDF pp. 2-66 print their own number (`2` on PDF p. 2, `3` on PDF p. 3, up to `66` on PDF p. 66); printed page = PDF page for PDF pp. 2-66.

Sections. The standard cites paragraph numbers (para. 14(a)(i), (iv), (v)) and the guidance cites page numbers only. The table below records the reference the corpus writes and the printed page where the passage is.

The table has one row for each bracketed citation to `IFRS-S2` in `corpus/`: 6 rows. Citations to other sources are not in the table. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the locator the corpus writes. "Reference where the passage is" is the printed page (and paragraph, where the corpus writes one) in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the page is wrong and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/17-transition-plan-frameworks.md:32` | The IFRS Foundation assumed responsibility for the TPT's disclosure-specific materials in 2024. | `June 2025 guidance, p. 2` | `June 2025 guidance, p. 2` | "The IFRS Foundation assumed responsibility for this material in 2024 to reduce fragmentation in disclosures..." | ok | The cited page prints the sentence. |
| `corpus/17-transition-plan-frameworks.md:54` | IFRS S2 requires disclosure of any climate-related transition plan the entity has, including key assumptions and dependencies, in paragraph 14(a)(iv). | `para. 14(a)(iv), p. 9` | `para. 14(a)(iv), p. 9` | "(iv) any climate-related transition plan the entity has, including information about key assumptions used in developing its transition plan, and dependencies on which the entity's transition plan relies; and" | ok | The cited page prints paragraph 14(a)(iv). |
| `corpus/17-transition-plan-frameworks.md:56` | In June 2025 the IFRS Foundation published guidance that builds on the TPT disclosure materials and adapts them for global application. | `June 2025 guidance, p. 2` | `June 2025 guidance, p. 2` | "This document builds on the disclosure-specific material authored by the Transition Plan Taskforce (TPT)." | ok | The cited page prints the sentence. |
| `corpus/23-esrs-e1-1-transition-plan.md:23` | Frameworks such as the TPT Disclosure Framework and IFRS S2 describe how a credible plan can be organised and governed. | `para. 14(a)(iv), p. 11` | `para. 14(a)(iv), p. 9` | "(iv) any climate-related transition plan the entity has, including information about key assumptions used in developing its transition plan, and dependencies on which the entity's transition plan relies; and" | page wrong | Paragraph 14(a)(iv) prints on p. 9, not p. 11. Locator corrected to `p. 9`. |
| `corpus/23-esrs-e1-1-transition-plan.md:58` | IFRS S2 requires disclosure of any climate-related transition plan the entity has, including key assumptions used and the dependencies on which the plan relies. | `para. 14(a)(iv), p. 11` | `para. 14(a)(iv), p. 9` | "(iv) any climate-related transition plan the entity has, including information about key assumptions used in developing its transition plan, and dependencies on which the entity's transition plan relies; and" | page wrong | Paragraph 14(a)(iv) prints on p. 9, not p. 11. Locator corrected to `p. 9`. |
| `corpus/23-esrs-e1-1-transition-plan.md:58` | The adjacent strategy disclosures cover current and anticipated changes to the business model and how the entity plans to achieve its targets. | `para. 14(a)(i), (v), p. 11` | `para. 14(a)(i), (v), p. 9` | "(i) current and anticipated changes to the entity's business model... (v) how the entity plans to achieve any climate-related targets..." | page wrong | Paragraphs 14(a)(i) and 14(a)(v) print on p. 9, not p. 11. Locator corrected to `p. 9`. |

## Register locators checked the same way

`corpus/reference/verification.md` names `IFRS-S2` with locators in 2 rows:

- Row 86 (`IFRS S2 transition plan`, `IFRS S2 14(a)(iv) described as requiring targets and actions, or a statement that no plan exists`, locator `IFRS-S2, para. 14(a)(ii)-(v), p. 11`, status blank): paragraphs 14(a)(ii)-(v) print on p. 9, not p. 11. The register row was not edited (register out of scope for this audit).
- Row 181 (`IFRS S2 transition plan`, `paragraph 14(a)(iv)`, locator `IFRS-S2, para. 14(a)(iv), p. 11`, status `R`): paragraph 14(a)(iv) prints on p. 9, not p. 11. The register row was not edited (register out of scope for this audit).

The claim-check queue, proposal sheet, signature sheet, bibliography and source cards were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 3 |
| `page wrong` | 3 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **6** |

References corrected in this turn: **3** (the three `p. 11` locators in `corpus/23-esrs-e1-1-transition-plan.md` changed to `p. 9`). No register row, queue record, proposal or signature-sheet entry was changed.

## Open proposals

None opened: every cited passage is printed in the held copy.

Files touched: `corpus/23-esrs-e1-1-transition-plan.md` (3 locators corrected), `docs/reports/ifrs-s2-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added). The verification register, the claim-check queue, the proposal sheet, the signature sheet, the bibliography and the source cards were checked and left unchanged. The corpus exports were not regenerated (no value changed).
