# Signature reconciliation

Date: 2026-12-15.

Base `main` SHA: `c29385d4484d3501da29b551fcbb7ac9772953ff`.

## Question and method

The proposal sheet (`proposal-sheet.md`) and the review page (`claim-replacements-review.md`) disagree as identifiers: 68 sheet rows and 43 page rows share 14 numbers, leaving 54 sheet rows and 29 page rows unmatched. The request is to explain those 83 rows, not to join or alter either list.

- The sheet rows equal the current `order` numbers in `claim-check-queue.json`; all 68 have verdict `overstated` (49) or `unsupported` (19). The queue has 296 checks: 217 `supported`, 49 `overstated`, 19 `unsupported`, 11 `locator wrong`.
- The page rows point to sections of `claim-replacements.md`. The 64 section bodies carry `**State:**` values of 43 `awaiting approval`, 16 `applied`, 3 `to decide` and 2 `discarded`. The file’s own introduction and top table are stale: they say 61 awaiting and 3 applied, and 18 rows disagree with their section body. The page header also says 61 proposals, but its four groups contain 43 rows, equal to the 43 `awaiting approval` sections. This report uses the section body states.
- Section presence and state are matched to a row by `Chapter and line` and sentence, not by the number, because the two number series differ. All 64 sections match exactly one current queue row; all 43 page rows match a sheet row by content. The 14 numbers shared by the two lists are 0 pairs of the same proposal: by content they are 11 `awaiting approval`, 2 `applied` and 1 `to decide`. Content overlap is 43 of 43 page rows present in the sheet under another number. For example, sheet row 24 (`corpus/02-scope3-categories.md:76`) is section 22 of `claim-replacements.md`; section 24 is a different proposal at line 78.
- The numbering diverged after the page was generated. `bdf8981` (2026-12-14) built the page against the 270-row queue; `fdbca35` added two queue rows (270 to 272), moving later order numbers (for example, `corpus/01-scopes-boundaries-consolidation.md:65` moved from 15 to 17). `c8d0d7a` regenerated the sheet from the current queue using the new order numbers, while the page and `claim-replacements.md` kept their section numbers. `117b025` later renumbered 253 queue orders but did not align the page.
- No row, state, sentence, page, sheet or check tool was changed to produce this report. All inputs are read-only.

## Table 1 — Sheet rows absent from the page (54)

Queue verdicts: 41 `overstated`, 13 `unsupported`. `claim-replacements.md` by content: 32 `awaiting approval`, 11 `applied`, 2 `to decide`, 9 no section.

| Sheet row | Queue verdict | claim-replacements.md section | Why it is not on the page |
|---:|---|---|---|
| 17 | `unsupported` | `§15` — `awaiting approval` | Same proposal is page row 15; only the identifier differs. |
| 24 | `unsupported` | `§22` — `awaiting approval` | Same proposal is page row 22; only the identifier differs. |
| 26 | `unsupported` | `§24` — `applied` | State `applied`; page lists `awaiting approval` only; queue still gives `unsupported`. |
| 27 | `unsupported` | `§25` — `awaiting approval` | Same proposal is page row 25; only the identifier differs. |
| 32 | `overstated` | `§30` — `awaiting approval` | Same proposal is page row 30; only the identifier differs. |
| 33 | `overstated` | `§31` — `applied` | State `applied`; page lists `awaiting approval` only; queue still gives `overstated`. |
| 43 | `overstated` | `§41` — `awaiting approval` | Same proposal is page row 41; only the identifier differs. |
| 46 | `unsupported` | `§44` — `awaiting approval` | Same proposal is page row 44; only the identifier differs. |
| 51 | `overstated` | `§49` — `to decide` | State `to decide`; page lists `awaiting approval` only; queue still gives `overstated`. |
| 60 | `overstated` | `§58` — `awaiting approval` | Same proposal is page row 58; only the identifier differs. |
| 67 | `overstated` | `§65` — `awaiting approval` | Same proposal is page row 65; only the identifier differs. |
| 69 | `overstated` | no section | No section; queue reason says covered by section 31. |
| 73 | `unsupported` | `§71` — `applied` | State `applied`; page lists `awaiting approval` only; queue still gives `unsupported`. |
| 74 | `overstated` | `§72` — `awaiting approval` | Same proposal is page row 72; only the identifier differs. |
| 77 | `overstated` | `§75` — `applied` | State `applied`; page lists `awaiting approval` only; queue still gives `overstated`. |
| 83 | `overstated` | `§81` — `awaiting approval` | Same proposal is page row 81; only the identifier differs. |
| 86 | `unsupported` | `§84` — `applied` | State `applied`; page lists `awaiting approval` only; queue still gives `unsupported`. |
| 87 | `overstated` | `§85` — `awaiting approval` | Same proposal is page row 85; only the identifier differs. |
| 88 | `overstated` | `§86` — `applied` | State `applied`; page lists `awaiting approval` only; queue still gives `overstated`. |
| 91 | `overstated` | `§89` — `awaiting approval` | Same proposal is page row 89; only the identifier differs. |
| 94 | `overstated` | no section | No section; queue reason says covered by section 31. |
| 101 | `overstated` | `§99` — `awaiting approval` | Same proposal is page row 99; only the identifier differs. |
| 102 | `overstated` | `§100` — `awaiting approval` | Same proposal is page row 100; only the identifier differs. |
| 107 | `overstated` | `§105` — `awaiting approval` | Same proposal is page row 105; only the identifier differs. |
| 108 | `overstated` | `§106` — `awaiting approval` | Same proposal is page row 106; only the identifier differs. |
| 123 | `overstated` | no section | No section; queue reason says covered by section 31. |
| 124 | `overstated` | `§122` — `awaiting approval` | Same proposal is page row 122; only the identifier differs. |
| 125 | `overstated` | `§123` — `applied` | State `applied`; page lists `awaiting approval` only; queue still gives `overstated`. |
| 129 | `overstated` | `§127` — `awaiting approval` | Same proposal is page row 127; only the identifier differs. |
| 130 | `overstated` | `§128` — `awaiting approval` | Same proposal is page row 128; only the identifier differs. |
| 138 | `overstated` | `§136` — `awaiting approval` | Same proposal is page row 136; only the identifier differs. |
| 139 | `overstated` | `§137` — `awaiting approval` | Same proposal is page row 137; only the identifier differs. |
| 149 | `overstated` | no section | No section — see Da capire below. |
| 157 | `overstated` | `§155` — `awaiting approval` | Same proposal is page row 155; only the identifier differs. |
| 162 | `unsupported` | `§160` — `applied` | State `applied`; page lists `awaiting approval` only; queue still gives `unsupported`. |
| 166 | `overstated` | `§164` — `awaiting approval` | Same proposal is page row 164; only the identifier differs. |
| 168 | `unsupported` | `§166` — `applied` | State `applied`; page lists `awaiting approval` only; queue still gives `unsupported`. |
| 169 | `overstated` | `§167` — `awaiting approval` | Same proposal is page row 167; only the identifier differs. |
| 172 | `unsupported` | `§170` — `awaiting approval` | Same proposal is page row 170; only the identifier differs. |
| 177 | `unsupported` | `§175` — `awaiting approval` | Same proposal is page row 175; only the identifier differs. |
| 179 | `overstated` | `§177` — `to decide` | State `to decide`; page lists `awaiting approval` only; queue still gives `overstated`. |
| 186 | `overstated` | `§184` — `awaiting approval` | Same proposal is page row 184; only the identifier differs. |
| 187 | `unsupported` | `§185` — `awaiting approval` | Same proposal is page row 185; only the identifier differs. |
| 200 | `overstated` | `§198` — `applied` | State `applied`; page lists `awaiting approval` only; queue still gives `overstated`. |
| 201 | `overstated` | no section | No section; verdict changed to `overstated` on 2026-12-15 (5678eef), after the page. |
| 202 | `overstated` | `§200` — `applied` | State `applied`; page lists `awaiting approval` only; queue still gives `overstated`. |
| 215 | `overstated` | no section | No section; verdict changed to `overstated` on 2026-12-15 (df07b5f), after the page. |
| 219 | `overstated` | `§217` — `awaiting approval` | Same proposal is page row 217; only the identifier differs. |
| 245 | `overstated` | `§243` — `awaiting approval` | Same proposal is page row 243; only the identifier differs. |
| 254 | `overstated` | no section | No section; verdict changed to `overstated` on 2026-12-15 (df07b5f), after the page. |
| 261 | `overstated` | `§259` — `awaiting approval` | Same proposal is page row 259; only the identifier differs. |
| 264 | `overstated` | `§262` — `awaiting approval` | Same proposal is page row 262; only the identifier differs. |
| 275 | `unsupported` | no section | No section; queue row added on 2026-12-15 (ea6c06c), after the page. |
| 278 | `overstated` | no section | No section; queue row added on 2026-12-15 (ea6c06c), after the page. |

## Table 2 — Page rows absent from the sheet (29)

All 29 page rows are `awaiting approval` sections in `claim-replacements.md`. Page groups among these 29: Group 1: 6, Group 2: 19, Group 3: 4, Group 4: 0. The page does not print a separate state column; it presents all listed rows as awaiting proposals and groups them by kind of defect. Queue rows are matched by content: all 29 still exist and all 29 are in the sheet under the queue row shown. A direct lookup of the old page number in the current queue finds a different sentence in every case (28 `supported`, 1 `locator wrong`), not the page proposal.

| Page row | State in page | Queue row (matched by content) | Queue verdict | Why it is not in the sheet |
|---:|---|---:|---|---|
| 22 | `awaiting approval` — Group 1 — Citation points to the wrong place | 24 | `unsupported` | Same proposal is sheet row 24; only the identifier differs. |
| 25 | `awaiting approval` — Group 1 — Citation points to the wrong place | 27 | `unsupported` | Same proposal is sheet row 27; only the identifier differs. |
| 28 | `awaiting approval` — Group 3 — Document does not support the claim | 30 | `overstated` | Same proposal is sheet row 30; only the identifier differs. |
| 41 | `awaiting approval` — Group 2 — Document supports the claim only in part | 43 | `overstated` | Same proposal is sheet row 43; only the identifier differs. |
| 44 | `awaiting approval` — Group 3 — Document does not support the claim | 46 | `unsupported` | Same proposal is sheet row 46; only the identifier differs. |
| 58 | `awaiting approval` — Group 2 — Document supports the claim only in part | 60 | `overstated` | Same proposal is sheet row 60; only the identifier differs. |
| 65 | `awaiting approval` — Group 2 — Document supports the claim only in part | 67 | `overstated` | Same proposal is sheet row 67; only the identifier differs. |
| 70 | `awaiting approval` — Group 2 — Document supports the claim only in part | 72 | `overstated` | Same proposal is sheet row 72; only the identifier differs. |
| 79 | `awaiting approval` — Group 1 — Citation points to the wrong place | 81 | `overstated` | Same proposal is sheet row 81; only the identifier differs. |
| 85 | `awaiting approval` — Group 1 — Citation points to the wrong place | 87 | `overstated` | Same proposal is sheet row 87; only the identifier differs. |
| 89 | `awaiting approval` — Group 2 — Document supports the claim only in part | 91 | `overstated` | Same proposal is sheet row 91; only the identifier differs. |
| 99 | `awaiting approval` — Group 2 — Document supports the claim only in part | 101 | `overstated` | Same proposal is sheet row 101; only the identifier differs. |
| 105 | `awaiting approval` — Group 2 — Document supports the claim only in part | 107 | `overstated` | Same proposal is sheet row 107; only the identifier differs. |
| 106 | `awaiting approval` — Group 1 — Citation points to the wrong place | 108 | `overstated` | Same proposal is sheet row 108; only the identifier differs. |
| 122 | `awaiting approval` — Group 1 — Citation points to the wrong place | 124 | `overstated` | Same proposal is sheet row 124; only the identifier differs. |
| 126 | `awaiting approval` — Group 2 — Document supports the claim only in part | 128 | `overstated` | Same proposal is sheet row 128; only the identifier differs. |
| 127 | `awaiting approval` — Group 2 — Document supports the claim only in part | 129 | `overstated` | Same proposal is sheet row 129; only the identifier differs. |
| 136 | `awaiting approval` — Group 2 — Document supports the claim only in part | 138 | `overstated` | Same proposal is sheet row 138; only the identifier differs. |
| 137 | `awaiting approval` — Group 2 — Document supports the claim only in part | 139 | `overstated` | Same proposal is sheet row 139; only the identifier differs. |
| 155 | `awaiting approval` — Group 2 — Document supports the claim only in part | 157 | `overstated` | Same proposal is sheet row 157; only the identifier differs. |
| 163 | `awaiting approval` — Group 2 — Document supports the claim only in part | 165 | `overstated` | Same proposal is sheet row 165; only the identifier differs. |
| 164 | `awaiting approval` — Group 2 — Document supports the claim only in part | 166 | `overstated` | Same proposal is sheet row 166; only the identifier differs. |
| 170 | `awaiting approval` — Group 2 — Document supports the claim only in part | 172 | `unsupported` | Same proposal is sheet row 172; only the identifier differs. |
| 171 | `awaiting approval` — Group 3 — Document does not support the claim | 173 | `unsupported` | Same proposal is sheet row 173; only the identifier differs. |
| 180 | `awaiting approval` — Group 3 — Document does not support the claim | 182 | `unsupported` | Same proposal is sheet row 182; only the identifier differs. |
| 217 | `awaiting approval` — Group 2 — Document supports the claim only in part | 219 | `overstated` | Same proposal is sheet row 219; only the identifier differs. |
| 243 | `awaiting approval` — Group 2 — Document supports the claim only in part | 245 | `overstated` | Same proposal is sheet row 245; only the identifier differs. |
| 259 | `awaiting approval` — Group 2 — Document supports the claim only in part | 261 | `overstated` | Same proposal is sheet row 261; only the identifier differs. |
| 262 | `awaiting approval` — Group 2 — Document supports the claim only in part | 264 | `overstated` | Same proposal is sheet row 264; only the identifier differs. |

## Causes

1. **Same proposal, different identifier — 61 of the 83 rows** (32 in Table 1 and 29 in Table 2). These are `awaiting approval` proposals present in the other list under another number. The cause is the queue growth in `fdbca35` and the sheet regeneration in `c8d0d7a`; the page and `claim-replacements.md` kept the old section numbers. They are not missing proposals.
2. **Section state not `awaiting approval` — 13 of the 83 rows, all in Table 1** (11 `applied`, 2 `to decide`). The page lists only the 43 `awaiting approval` sections, so these rows are not on it. They remain in the sheet because the queue still carries `overstated` or `unsupported`; for the 11 `applied` rows the queue reason says the correction was applied. They are out of the page, not out of the sheet.
3. **No section in `claim-replacements.md` — 9 of the 83 rows, all in Table 1**: 3 covered by section 31 (69, 94, 123), 3 with verdict changed after the page (201, 215, 254), 2 added to the queue after the page (275, 278), and 1 in **Da capire** (149). **Discarded: 0 of the 83**; the 2 discarded sections (101, 103) are in neither list and their queue verdict is `supported`.

## Da capire (1 row)

- **149** — `corpus/23-esrs-e1-1-transition-plan.md:50`, queue verdict `overstated`, no section in `claim-replacements.md`. The queue has carried `overstated` since `588c910` (2026-12-14), before the review page (`bdf8981`, 2026-12-14; last page change `64fab4a`, 2026-12-15), and its reason does not say it is covered by another section. Commit `588c910` records one overstated row among rows 141-150 and adds sections 136 and 137; the data does not say why row 149 has no section. It is missing from the page because it has no section, and it is in the sheet because the queue verdict is `overstated`.
