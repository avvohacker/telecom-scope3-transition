# TPT citation audit

Date: 2026-12-18.

Base `main` SHA: `b2c0f3a6e9c89fa928b00067d7e0150673e1150f`.

Source: the 5 bracketed citations to `TPT` in `corpus/` at the base SHA; the held file `.verify/sources/tpt-framework.pdf` (45 pages, SHA-256 `8749b172c99037e1b192b1f3f508327f631126831b931a7df4dfd910342981da`); the source card `sources/tpt/tpt-disclosure-framework-2023.md`.

## Method

Edition. The held file is the Transition Plan Taskforce (TPT) Disclosure Framework, October 2023, 45 pages, SHA-256 `8749b172c99037e1b192b1f3f508327f631126831b931a7df4dfd910342981da`. The source card describes the same file.

Page rule. The held copy prints the page number in the running header or footer on its numbered pages (for example PDF p. 15 prints `15`, PDF p. 16 prints `16`, PDF p. 21 prints `21`). In this copy the printed page equals the PDF page (printed p. n = PDF p. n). PDF p. 8 prints no number (it carries a full-page photograph).

Sections. The held copy names its sections in the headings (for example `2. DEFINING A GOOD PRACTICE TRANSITION PLAN`, `2.1 TRANSITION PLAN DEFINITION`, `2.2 GUIDING PRINCIPLES`, `4. THE TPT DISCLOSURE FRAMEWORK`). The corpus cites page references only. The table below records the page reference the corpus writes and the printed page where the passage is.

The table has one row for each bracketed citation to `TPT` in `corpus/`: 5 rows. Citations to other sources are not in the table. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the page reference the corpus writes. "Reference where the passage is" is the section and printed page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited page prints the fragment; `page wrong` = the page is right and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/17-transition-plan-frameworks.md:50` | Five elements and 19 sub-elements: foundations, implementation strategy, engagement, metrics and targets, governance. | `p. 21` | `p. 21` | "Building on the definition and principles set out, the TPT has drawn on the transition plan components identified by GFANZ to set out the five key Elements of a good practice transition plan." / "The TPT's Disclosure Framework breaks these Elements down into 19 Sub-Elements, each of which is supported by a series of Disclosure Recommendations." | ok | The cited page prints all five elements and the count of 19 sub-elements. |
| `corpus/23-esrs-e1-1-transition-plan.md:23` | The TPT Disclosure Framework and IFRS S2 describe how a credible plan can be organised and governed. | `pp. 15-16, 21` | `pp. 15, 16, 21` | p. 15: "The IFRS S2 Standard defines a climate-related transition plan as follows: 'A climate-related transition plan is an aspect of an entity's overall strategy that lays out the entity's targets, actions or resources for its transition towards a lower-carbon economy...'" / p. 16: "The three guiding principles of Ambition, Action and Accountability that underpin the TPT Disclosure Framework are elaborated below." / p. 21: "Building on the definition and principles set out, the TPT has drawn on the transition plan components identified by GFANZ to set out the five key Elements..." | ok | The cited pages print the definition (p. 15), the guiding principles (p. 16) and the five elements (p. 21). |
| `corpus/23-esrs-e1-1-transition-plan.md:56` | The TPT framework is organised around three guiding principles and five elements. The principles are ambition, action and accountability. The five elements cover foundations, implementation strategy, engagement, metrics and targets, and governance. | `pp. 15-16, 21` | `pp. 16, 21` | p. 16: "The three guiding principles of Ambition, Action and Accountability that underpin the TPT Disclosure Framework are elaborated below." / p. 21: "1. Foundations... 2. Implementation Strategy... 3. Engagement Strategy... 4. Metrics & Targets... 5. Governance..." | ok | The cited pages print the three principles (p. 16) and the five elements with their names (p. 21). |
| `corpus/23-esrs-e1-1-transition-plan.md:96` | The presentation follows the TPT implementation-strategy logic of actions, investment and milestones. | `pp. 15-16, 21` | `p. 21` | p. 21: "2. Implementation Strategy: An entity shall disclose the actions it is taking within its business operations, products and services, and policies and conditions to achieve its Strategic Ambition, as well as the resulting implications for its financial position, financial performance, and cash flows." | ok | The cited pages print the implementation strategy element, which covers actions and financial implications, on p. 21. |
| `corpus/reference/glossary.md:97` | Transition plan. An entity's time-bound plan for how it will adapt its strategy, operations and value chain to a low-carbon economy, including targets, actions, investment and governance. | `pp. 15-16, 21` | `pp. 15, 21` | p. 15: "A climate-related transition plan is an aspect of an entity's overall strategy that lays out the entity's targets, actions or resources for its transition towards a lower-carbon economy, including actions such as reducing its greenhouse gas emissions." / p. 21: "5. Governance: An entity shall disclose how it is embedding its transition plan within its governance structures and organisational arrangements..." | ok | The cited pages print the IFRS S2 definition (p. 15) and the governance element (p. 21). |

## Register locators checked the same way

`corpus/reference/verification.md` names `TPT` with locators in 2 rows:

- Row 77 (`TPT principles`, `Five principles and 19 sub-elements` → `Three guiding principles (ambition, action, accountability), five elements and 19 sub-elements`, `TPT, pp. 15-16, 21`, status ` `): the cited pages print three guiding principles (p. 16), five elements (p. 21) and 19 sub-elements (p. 21). Locator ok; row left unchanged.
- Row 180 (`TPT framework`, `three guiding principles, five elements and 19 sub-elements`, `TPT, pp. 15-16, 21`, status `R`): the cited pages print three guiding principles (p. 16), five elements (p. 21) and 19 sub-elements (p. 21). Locator ok; row left unchanged.

The claim-check queue, proposal sheet, signature sheet, bibliography and source cards were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 5 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 0 |
| **Total** | **5** |

References corrected in this turn: **0** (all 5 rows keep their locators).

## Open proposals

None opened: every cited passage is printed in the held copy.

Files touched: `docs/reports/tpt-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added). The corpus, the verification register, the claim-check queue, the proposal sheet, the signature sheet, the bibliography and the source cards were checked and left unchanged. The corpus exports were not regenerated (no value changed).
