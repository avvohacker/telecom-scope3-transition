# Claim replacements: review page

Date: 2026-12-14.

`claim-replacements.md` holds 61 proposals that await approval. This page
groups them by the kind of defect, so a reader can sign off a group without
reading 61 sections. It adds no proposal, no sentence and no number. Every
row points to the section of the same number in `claim-replacements.md`,
which holds the old sentence, the proposed sentence and the page that
decides it.

The four group counts add to 61, the number of `awaiting approval` sections
in `claim-replacements.md`. `tests/test_claim_replacements_review.py` fails
when the two files disagree.

## Group 1 — Citation points to the wrong place (19)

The claim stands and the document prints it; only the reference moves.

| Row | Old sentence, three words | What changes |
|---:|---|---|
| 13 | wrong standard named | `Scope 3 Standard` becomes `Corporate Standard`; the citation moves to GHGP-CORP ch. 9 |
| 22 | supplier Scope 1-2 | Citation moves from §5.4 to ch. 1; the text is unchanged |
| 24 | Category 3 chapter | Citation moves from ch. 6 to Appendix B, p. 96 |
| 25 | Category 15 citation | Citation moves from PCAF p. 41 to GHGP-S3 §5.5, Category 15 |
| 31 | dual reporting requirement | Citation moves from §7.4 to §1.5.1, p. 8 |
| 71 | solar battery categories | Citation moves from GHGP-S2 §7.4 to GHGP-S3 §5.5, Categories 1 and 2 |
| 72 | location-based reality | A second citation is added: GHGP-S2 §1.5.1, p. 8 |
| 75 | ITU lifetime page | Page 26 becomes printed p. 20 |
| 79 | SBTi version 1.3.1 | Version 1.3.1 becomes 1.3.2; the citation moves to C23 |
| 84 | IFRS takeover 2024 | Citation moves from TPT p. 21 to the IFRS guidance, p. 2 |
| 85 | transition plan page | Page 11 becomes p. 9; TPT p. 38 is added |
| 86 | IFRS guidance page | Page 11 becomes p. 2 |
| 98 | IHS tower count | Citation becomes pp. 4, 31 |
| 106 | CSRD application date | The Art. 5(2) citation becomes recital 31 |
| 122 | annual category refresh | AR 24(e)-(f) becomes AR 24(e) |
| 160 | customer purchase category | Category 11 becomes Category 1 |
| 166 | capital goods box | Box 5.4 becomes Box 5.3 |
| 198 | Telefónica Category 15 | pp. 113 becomes pp. 113-114 |
| 200 | Orange 79% page | pp. 382-392 becomes pp. 381-392 |

## Group 2 — Document supports the claim only in part (31)

The document prints part of the sentence. The proposal keeps that part and
drops or narrows the rest.

| Row | Old sentence, three words | What changes |
|---:|---|---|
| 15 | contract clause split | `should state who measures` becomes `can state the split`; the ITU citation is dropped |
| 30 | WTT scope label | `Category 3` becomes `Scope 3` |
| 41 | resold electricity limit | Adds `by a utility company or energy retailer` |
| 49 | lessor lessee split | `emissions can disappear` becomes `the lease does not state the split` |
| 58 | ICT sold equipment | Drops `which is the right frame when equipment is sold` |
| 65 | efficiency main driver | Drops `efficiency is the main reason`; keeps the 13% cut and names renewables |
| 70 | residual mix proxy | Discloses the missing factor instead of the proxy used |
| 81 | Scope 3 trigger | `almost every operator` becomes the industry share plus the 40% rule |
| 89 | L.1420 aggregation warning | Cites §7.2 and keeps the §8.8.5 warning; drops the `summed` inference |
| 99 | American Tower boundary | Rests the clause on the supplement; drops the tenant clause |
| 100 | project finance denominator | `total project cost` becomes `total equity and debt` |
| 105 | CSRD two deadlines | Splits 19 March 2027 and 26 July 2028 |
| 123 | screening method source | Adds GDR-M para. 49(a) for the method and data sources |
| 126 | AR 24(c) screening | Drops the screening method from the AR 24(c) clause |
| 127 | estimate documentation | Cites AR 24(e) and GDR-M; drops AR 24(f) |
| 128 | transition allows requires | `allows` becomes `requires` |
| 136 | financial control documented | Drops `should be documented`; keeps what AR 19 states |
| 137 | Scope 2 dual items | Keeps gross Scope 2 and contractual instruments; drops the other items |
| 155 | E1-1 milestones | `milestones` becomes `key actions and investments` |
| 163 | data-centre utilisation | Drops `utilisation` from the list |
| 164 | instrument boundary | Drops `its boundary` |
| 165 | backup generation omission | Drops `easy to omit`; keeps the observation |
| 167 | colocation contract PCF | Drops the contract and PCF clause |
| 170 | cloud allocation key | Replaces the list with what §7.3 requires |
| 177 | cloud category clauses | Keeps only the Category 1 clause |
| 183 | procurement levers | Keeps the renewable-electricity clause; drops concrete, steel and PCF |
| 184 | six pitfalls | Keeps three pitfalls; drops three |
| 217 | TIM restatement clause | Drops `the five original categories were not restated`; states the adjustment |
| 243 | Equinix boundary year | Drops `in 2025`; uses the page's words |
| 259 | seven gas basket | Six gases; NF3 becomes an additional gas |
| 262 | minimum boundary exclusion | Allows a disclosed exclusion; the citation moves to §5.4 |

## Group 3 — Document does not support the claim (8)

No held page prints the sentence. The proposal removes the citation, or
rewrites the sentence to what the page prints.

| Row | Old sentence, three words | What changes |
|---:|---|---|
| 28 | Box 7.2 grades | Corrects the worst grade: a different technology and area are `Fair`, not the worst |
| 44 | instrument boundary losses | Removes the citation; the sentence stays as a recommendation |
| 171 | shared megawatt-hour | Removes the citation; the sentence stays as a recommendation |
| 173 | cloud allocation citations | Removes both citations |
| 175 | AI metric assumptions | Removes the citation |
| 180 | AI disclosure list | Removes both citations |
| 182 | hardware lifetime citation | Removes the citation |
| 185 | reporting separation citations | Removes all three citations |

## Group 4 — To review (3)

These proposals no longer look right to me. Do not sign them as they stand.

| Row | Old sentence, three words | Why it needs a decision |
|---:|---|---|
| 101 | Product Standard FAQ | The proposal changes nothing: the sentence still rests on GHGP-PRODUCT, which we do not hold |
| 103 | ESRS headings | The proposal changes nothing: the sentence still rests on ESRS-2023-2772, which we do not hold |
| 181 | PUE limits citation | It removes the EU-DC citation but leaves ISO-IEC-30134-2, which we do not hold, so no verified source remains |

## How to apply a group

- **Group 1:** move each citation as the row says; no sentence text changes.
- **Group 2:** replace each sentence with the proposed sentence in `claim-replacements.md`; the proposal already drops the unsupported part.
- **Group 3:** replace each sentence with the proposed sentence in `claim-replacements.md`; the proposal already removes the citation or rewrites the claim.
- **Group 4:** decide each one first; do not apply it as written.

**Total:** 19 + 31 + 8 + 3 = 61 awaiting proposals.
