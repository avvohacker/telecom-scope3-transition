# Claim groups review — 2026-12-14

Source: the 60 `overstated` and `unsupported` rows of [`claim-triage-2026-12-14.md`](claim-triage-2026-12-14.md), recorded in `docs/reports/claim-check-queue.json` at commit `ed33910` (the queue record is unchanged). The 4 `not checkable` rows and the 3 `covered` rows are outside this review.

## How the groups were made

A group is the cause of the mismatch, not the chapter. The 60 rows were read one by one, and each was put with the rows that need the same repair. Six causes came out of the data. Two boundaries decide them:

- **The page says something different, narrower or broader** (group 4). The sentence must be rewritten, because keeping it would keep a wrong statement.
- **The page says nothing on the point** (group 6). The sentence is our own reading, and the repair is to remove the citation, not the sentence.

Each sentence is in one group only. The total is checked by `tools/check_claim_groups.py`, which reads the `Rows` line of every group and compares it with the queue record.

## Groups

| Group | Defect | Rows | Repair for every sentence |
|---|---|---:|---|
| 1 | the citation points at a page, section, box or category that does not carry the words | 16 | change the locator only; the sentence stays |
| 2 | the citation points at a document that does not carry the words; another held document does | 4 | cite the document that carries them |
| 3 | a figure, date, version or count that the document prints differently, or does not print | 5 | put the printed value, or drop the value |
| 4 | the clause says more, less or other than the page: force, scope or content | 10 | rewrite the clause in the page's own words |
| 5 | the sentence adds an element (indicator, field, gas, label, pitfall) the page does not name | 10 | drop the added element |
| 6 | the sentence is our inference, evaluation or recommendation; the page says nothing on it | 15 | keep the sentence, drop the citation, so it reads as our reading |
| | **Total** | **60** | |

## Group 1 — the locator points at the wrong place (16)

**Defect.** The words are in the document, but not where the citation says: the page, the section, the box or the category number is wrong. Nothing in the sentence is wrong.

**Repair, the same for all 16.** Change the locator only. Two rows also lose one of two citations that carries nothing.

**Example 1 — row 77.** `corpus/14-circular-economy.md:66`

- Corpus: "ITU-T L.1024 estimates that extending the lifetime of desktops, laptops and Wi-Fi modems by five years could avoid 80–160 MtCO2e globally … `[ITU-L1024, Tables 29-30, p. 26]`"
- Document: the passage is on printed p. 20; p. 26 is the PDF page.
- Repair: `[ITU-L1024, Tables 29-30, p. 20]`.

**Example 2 — row 168.** `corpus/24-data-centres-ai-demand.md:55`

- Corpus: "The GHG Protocol does not permit depreciating those emissions over the asset's useful life; the emissions are counted once, in the year of acquisition. `[GHGP-S3, §5.5, Category 2, Box 5.4]`"
- Document: Box 5.3, printed p. 39, prints the rule; Box 5.4 is the BASF example.
- Repair: `[GHGP-S3, §5.5, Category 2, Box 5.3]`.

Rows (16): 26, 33, 77, 87, 88, 100, 108, 124, 125, 128, 129, 162, 168, 173, 200, 202

## Group 2 — the citation names the wrong document (4)

**Defect.** The statement is right and a held document prints it, but not the one cited.

**Repair, the same for all 4.** Cite the document that prints the words, and name that document in the sentence where the sentence names a standard.

**Example 1 — row 73.** `corpus/13-renewables-self-generation.md:66`

- Corpus: "The embodied emissions of panels, inverters, structures and batteries belong in Category 2 if capitalised, or Category 1 if expensed. `[GHGP-S2, §7.4]`"
- Document: §7.4 of the Scope 2 Guidance is "Dual reporting" and contains no category rule. The placement rule is in the Scope 3 Standard, §5.5 Categories 1 and 2.
- Repair: `[GHGP-S3, §5.5, Categories 1-2]`.

**Example 2 — row 86.** `corpus/17-transition-plan-frameworks.md:32`

- Corpus: "The IFRS Foundation assumed responsibility for the TPT's disclosure-specific materials in 2024. `[TPT, p. 21]`"
- Document: TPT p. 21 describes the TPT framework and does not mention the IFRS Foundation. The IFRS S2 June 2025 guidance, p. 2, states the 2024 takeover.
- Repair: `[IFRS-S2, June 2025 guidance, p. 2]`.

Rows (4): 15, 73, 86, 179

## Group 3 — a value the document prints differently (5)

**Defect.** A figure, date, version or count differs from the printed one, or is not printed at all.

**Repair, the same for all 5.** Put the printed value. Where the page prints no value, drop ours.

**Example 1 — row 107.** `corpus/22-csrd-esrs-2026.md:36`

- Corpus: "Member States must transpose the Directive by 19 March 2027, so the national text and any transitional option should be checked … `[CSRD-2026-470, Art. 5(1)]`"
- Document: Art. 5(1) sets 19 March 2027 for Articles 1-3 and 26 July 2028 for Article 4.
- Repair: "Member States must transpose Articles 1-3 by 19 March 2027 and Article 4 by 26 July 2028 …"

**Example 2 — row 245.** `corpus/reference/company-data-cards.md:290`

- Corpus: "The company updated its GHG boundary in 2025, and the adjustments explain small differences from earlier editions. `[EQUINIX-2025, p. 3]`"
- Document: p. 3 states the boundary update and the discrepancies; it gives no year for the update.
- Repair: drop "in 2025": "The company updated its GHG boundary, and the adjustments explain small differences from earlier editions."

Rows (5): 81, 102, 107, 245, 261

## Group 4 — the clause says more, less or other than the page (10)

**Defect.** The page states the rule, but with another force (may, shall, should), another scope (utility companies, the industry average) or another content. Keeping the clause would keep a wrong statement.

**Repair, the same for all 10.** Rewrite the clause in the page's own words: restore its force, its scope and its nouns. The citation stays where the page is right.

**Example 1 — row 43.** `corpus/07-cat3-fuel-energy-related.md:26`

- Corpus: "Upstream emissions of electricity sold to tenants or customers, where the company resells electricity. `[GHGP-S3, §5.5, Category 3]`"
- Document: Table 5.5 row d applies to "utility company or energy retailer" only.
- Repair: "Upstream emissions of purchased electricity that the reporting company resells to end users, a scope for utility companies and energy retailers. `[GHGP-S3, §5.5, Category 3]`"

**Example 2 — row 130.** `corpus/22-csrd-esrs-2026.md:93`

- Corpus: "The ESRS transition allows an undertaking, in its first three years of reporting, to explain the efforts made to obtain missing value-chain information … `[ESRS-2026-1563, ESRS 1, para. 123]`"
- Document: para. 123 says the undertaking "shall explain" in those years.
- Repair: replace "allows … to explain" with "requires the undertaking, in its first three financial years, to explain …"

Rows (10): 17, 30, 43, 67, 72, 83, 101, 130, 219, 264

## Group 5 — an element the page does not name (10)

**Defect.** The sentence adds an item to a list, a definition or a requirement that the cited page does not name: an indicator, a field, a gas, a category label or a pitfall.

**Repair, the same for all 10.** Drop the added element and keep the rest of the sentence and its citation.

**Example 1 — row 165.** `corpus/24-data-centres-ai-demand.md:47`

- Corpus: "Report PUE with IT energy, utilisation, the renewable energy factor (REF), the energy reuse factor (ERF) and, where relevant, water usage effectiveness (WUE). `[EU-DC-2024, Annex II]` `[EU-DC-2024, Annex III]`"
- Document: Annex III defines PUE, WUE, ERF and REF; Annex II defines EDC and EIT. No annex defines "utilisation".
- Repair: "Report PUE with IT energy, the renewable energy factor (REF), the energy reuse factor (ERF) and, where relevant, water usage effectiveness (WUE)."

**Example 2 — row 139.** `corpus/22-csrd-esrs-2026.md:121`

- Corpus: "**Scope 2 dual reporting.** The location-based factor, the contractual instruments, the residual mix and the reconciliation between the two bases `[ESRS-2026-1563, ESRS E1-8, AR 23]`."
- Document: AR 23 requires information about the contractual instruments. It does not name the location-based factor, the residual mix or a reconciliation.
- Repair: "**Scope 2 dual reporting.** The contractual instruments and the information about the market-based total `[ESRS-2026-1563, ESRS E1-8, AR 23]`."

Rows (10): 32, 138, 139, 149, 157, 165, 166, 172, 185, 186

## Group 6 — our reading, with the document's name on it (15)

**Defect.** The sentence is our inference, our evaluation or our recommendation. The cited page says nothing on the point and does not contradict it. The sentence is not false; it is not the document's.

**Repair, the same for all 15.** Keep the sentence and remove the citation, so the reader sees it as our reading. No sentence is removed.

**Example 1 — row 51.** `corpus/08-other-upstream.md:112`

- Corpus: "Without it, emissions can disappear between lessor and lessee. `[NGMN-ESR, §2.2, p. 15]`"
- Document: p. 15 says the split can be in the contract and that the emissions go to the operator's Category 8. It does not say they can disappear.
- Repair: "Without it, emissions can disappear between lessor and lessee." No citation.

**Example 2 — row 74.** `corpus/13-renewables-self-generation.md:80`

- Corpus: "The share is rising, but most electricity is still grid electricity, so location-based emissions remain the physical reality. `[GSMA-MNZ-2026, Executive summary, p. 3]`"
- Document: p. 3 gives the 24% share and names renewable energy as the main driver. It does not call location-based emissions the physical reality.
- Repair: "The share is rising, but most electricity is still grid electricity, so location-based emissions remain the physical reality." No citation.

Rows (15): 24, 27, 46, 51, 60, 74, 91, 167, 169, 175, 177, 182, 183, 184, 187

## Totals

| Group | Rows |
|---|---:|
| 1 locator | 16 |
| 2 wrong document | 4 |
| 3 value | 5 |
| 4 clause rewritten | 10 |
| 5 element dropped | 10 |
| 6 our reading | 15 |
| **Total** | **60** |

## Verification

`python3 tools/check_claim_groups.py` reads the `Rows` line of each group, compares the ids with the 60 `overstated` and `unsupported` rows of `docs/reports/claim-check-queue.json`, and fails when an id is missing, repeated or counted twice. It printed 60 rows in 6 groups, each id once, on 2026-12-14.

What this review does not do: it does not touch `corpus/`, and it does not decide the wording of group 4 beyond the two examples. Those 10 sentences need their own page's words, and the repair for each is recorded in the queue's `reason` field.
