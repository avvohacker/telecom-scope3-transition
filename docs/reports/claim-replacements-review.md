# Claim replacements: review page

Date: 2026-12-14.

`claim-replacements.md` holds 43 proposals that await approval. This page
groups them by the kind of defect, so a reader can sign off a group without
reading 43 sections. It adds no proposal, no sentence and no number. Every
row points to the section of the same number in `claim-replacements.md`,
which holds the old sentence, the proposed sentence and the page that
decides it.

The four group counts add to 43, the number of `awaiting approval` sections
in `claim-replacements.md`. `tests/test_claim_replacements_review.py` fails
when the two files disagree.

## Group 1 — Citation points to the wrong place (7)

The claim stands and the document prints it; only the reference moves.

| Row | Old sentence, three words | What changes |
|---:|---|---|
| 24 | supplier Scope 1-2 | Citation moves from §5.4 to ch. 1; the text is unchanged |
| 27 | Category 15 citation | Citation moves from PCAF p. 41 to GHGP-S3 §5.5, Category 15 |
| 74 | location-based reality | A second citation is added: GHGP-S2 §1.5.1, p. 8 |
| 81 | SBTi version 1.3.1 | Version 1.3.1 becomes 1.3.2; the citation moves to C23 |
| 87 | transition plan page | Page 11 becomes p. 9; TPT p. 38 is added |
| 108 | CSRD application date | The Art. 5(2) citation becomes recital 31 |
| 124 | annual category refresh | AR 24(e)-(f) becomes AR 24(e) |

## Group 2 — Document supports the claim only in part (28)

The document prints part of the sentence. The proposal keeps that part and
drops or narrows the rest.

| Row | Old sentence, three words | What changes |
|---:|---|---|
| 17 | contract clause split | `should state who measures` becomes `can state the split`; the ITU citation is dropped |
| 32 | WTT scope label | `Category 3` becomes `Scope 3` |
| 43 | resold electricity limit | Adds `by a utility company or energy retailer` |
| 60 | ICT sold equipment | Drops `which is the right frame when equipment is sold` |
| 67 | efficiency main driver | Drops `efficiency is the main reason`; keeps the 13% cut and names renewables |
| 72 | residual mix proxy | Discloses the missing factor instead of the proxy used |
| 83 | Scope 3 trigger | `almost every operator` becomes the industry share plus the 40% rule |
| 91 | L.1420 aggregation warning | Cites §7.2 and keeps the §8.8.5 warning; drops the `summed` inference |
| 101 | American Tower boundary | Rests the clause on the supplement; drops the tenant clause |
| 102 | project finance denominator | `total project cost` becomes `total equity and debt` |
| 107 | CSRD two deadlines | Splits 19 March 2027 and 26 July 2028 |
| 128 | AR 24(c) screening | Drops the screening method from the AR 24(c) clause |
| 129 | estimate documentation | Cites AR 24(e) and GDR-M; drops AR 24(f) |
| 130 | transition allows requires | `allows` becomes `requires` |
| 138 | financial control documented | Drops `should be documented`; keeps what AR 19 states |
| 139 | Scope 2 dual items | Keeps gross Scope 2 and contractual instruments; drops the other items |
| 157 | E1-1 milestones | `milestones` becomes `key actions and investments` |
| 165 | data-centre utilisation | Drops `utilisation` from the list |
| 166 | instrument boundary | Drops `its boundary` |
| 167 | backup generation omission | Drops `easy to omit`; keeps the observation |
| 169 | colocation contract PCF | Drops the contract and PCF clause |
| 172 | cloud allocation key | Replaces the list with what §7.3 requires |
| 185 | procurement levers | Keeps the renewable-electricity clause; drops concrete, steel and PCF |
| 186 | six pitfalls | Keeps three pitfalls; drops three |
| 219 | TIM restatement clause | Drops `the five original categories were not restated`; states the adjustment |
| 245 | Equinix boundary year | Drops `in 2025`; uses the page's words |
| 261 | seven gas basket | Six gases; NF3 becomes an additional gas |
| 264 | minimum boundary exclusion | Allows a disclosed exclusion; the citation moves to §5.4 |

## Group 3 — Document does not support the claim (8)

No held page prints the sentence. The proposal removes the citation, or
rewrites the sentence to what the page prints.

| Row | Old sentence, three words | What changes |
|---:|---|---|
| 30 | Box 7.2 grades | Corrects the worst grade: a different technology and area are `Fair`, not the worst |
| 46 | instrument boundary losses | Removes the citation; the sentence stays as a recommendation |
| 173 | shared megawatt-hour | Removes the citation; the sentence stays as a recommendation |
| 175 | cloud allocation citations | Removes both citations |
| 177 | AI metric assumptions | Removes the citation |
| 182 | AI disclosure list | Removes both citations |
| 184 | hardware lifetime citation | Removes the citation |
| 187 | reporting separation citations | Removes all three citations |

## Group 4 — To review (0)

These proposals no longer look right to me. Do not sign them as they stand.

| Row | Old sentence, three words | Why it needs a decision |
|---:|---|---|

## How to apply a group

- **Group 1:** move each citation as the row says; no sentence text changes.
- **Group 2:** replace each sentence with the proposed sentence in `claim-replacements.md`; the proposal already drops the unsupported part.
- **Group 3:** replace each sentence with the proposed sentence in `claim-replacements.md`; the proposal already removes the citation or rewrites the claim.
- **Group 4:** decide each one first; do not apply it as written.

**Total:** 7 + 28 + 8 + 0 = 43 awaiting proposals.
