# Retirement candidates: the facts behind the 21 cards

The page now computes the list: 35 cards, by the rule that nothing in the corpus rests on them — no `key_sources` entry, no citation, no bibliography entry and no numbers ledger row. The only judgement left is removal, which belongs to the owner; a card a decision keeps off the list is written in `docs/sources/retirement-decisions.json` with the date it was made and who keeps it, and that file holds no entry today.

Date: 2026-12-12. Question: for each of the 21 source cards the register listed
as retirement candidates on 2026-12-12, what does the repository say about its
use, its file and its last check, and what end state follows? The body below is
the record of that hand-kept list; the page now prints what the data says.

The register line this report answers is in
[`docs/sources/verification.md`](../sources/verification.md). The 21 came from
`docs/sources/card-classification.json`, a hand-kept file of 2026-12-08 that was
removed on 2026-12-12, when `tools/build_verification.py` began to compute the
list from the corpus.

## What the list was, and what replaced it

The list was a hand-kept file, written on 2026-12-08. No tool wrote it:
`tools/build_verification.py` read it and printed it as it stood, so the number
21 was not recomputed on a build. On 2026-12-12 the tool began to derive the
list from the corpus and the page prints 35 cards.

The register's own table has 139 cards, and 18 of these 21 now carry a verdict
from the 2026-12-12 run: 8 `ok` and 10 `ok-external`. Three carry `unreachable`
(`belkhir-elmeligi-ict-footprint-2018`, `bieser-2024`, `cordella-2021`).

The 21 share one narrower property, read from the evidence column: none of them
has a page-level value check recorded today. Their evidence is `archive only`
for 6, `hash+bytes` for 10, `value` for 2 and `none` for 3. A card whose
evidence is `page` or `ocr` is not on the list. The file does not state its
criterion, so this paragraph is a reading of the data, not a quotation.

Consequence: the old heading, "without active verification", overstated the
case for 18 of the 21. The file is intact and its hash matches. What was
missing is a read of a number, not the file.

## How each column was read

- **Cited in `key_sources`**: the key is in the front matter of this file.
- **Cited in text**: a citation `[KEY, ...]` appears in the file body. Case is
  ignored, because cards use lower case ids and the corpus uses upper case keys.
- **In bibliography**: `corpus/reference/bibliography.md` has a `### KEY` entry.
- **File held**: the card has `status: downloaded`, a `sha256` and a byte count.
  `metadata-only` means no file.
- **Last verification**: the verdict, the evidence and the date from
  `docs/sources/verification-state.json` (run of 2026-12-12), including the
  external download date where the verdict is `ok-external`.

## The 21 cards

| Card | Source | In `key_sources` | In text | Bibliography | File held | Last verification | End state | Reason |
|---|---|---|---|---|---|---|---|---|
| `adem-arcep` | ADEME and Arcep digital footprint study, 2023, 131 pp | ch00 | ch00 | yes | yes, 4,023,320 B | 2026-12-12, `ok`, `archive only` | `keep-as-unverified` | Chapter 00 cites it, so the card must stay, but no published number was read from it and its status stays open. |
| `american-tower-energy-ghg-data-supplement-2025` | American Tower energy and GHG data supplement, 2025, 5 pp | ch20 | ch20 | yes | yes, 155,679 B | 2026-12-12, `ok`, `value` | `verify-first` | Chapter 20 cites it and the register says a number was found near its anchor, so one read of the 5 pages settles whether that still holds. |
| `american-tower-sustainability-report-2025` | American Tower Sustainability Executive Report, 2025, 14 pp | ch20 | ch20 | yes | yes, 3,598,123 B | 2026-12-12, `ok`, `archive only` | `keep-as-unverified` | Chapter 20 cites it for context, and the file matches, but no number was read, so the card stays with its status open. |
| `att-2025` | AT&T 2025 Sustainability Update, 2026, 26 pp | company cards page | company cards page | yes | yes, 8,486,397 B | 2026-12-12, `ok`, `archive only` | `keep-as-unverified` | The company data cards page cites it for the Scope 1 and 2 table, so the card must stay, but no number was read from the file itself. |
| `att-ghg-2025` | AT&T Basis of Calculations for GHG data, 2026, 10 pp | company cards page | company cards page | yes | yes, 254,358 B | 2026-12-12, `ok`, `value` | `verify-first` | The company cards page cites it and the evidence says a number was found, so one read of the 10 pages confirms the basis of calculations. |
| `belkhir-elmeligi-ict-footprint-2018` | Belkhir and Elmeligi, ICT emissions to 2040, Elsevier, 2018 | none | none | no | no, `metadata-only` | 2026-12-12, `unreachable`, `none` | `retire` | No corpus key, no bibliography entry, no citation in any file and no file held, so nothing is lost if the card goes. |
| `bieser-2024` | Bieser et al., GHG reduction potential of ICT, 2024, 15 pp | ch21 | ch21 | yes | yes, 632,575 B | 2026-12-12, `unreachable`, `none` | `keep-as-unverified` | Chapter 21 prints a finding from it in a full sentence, so the card must stay even though the publisher answers 403 and no number was read. |
| `cisco-8011-lca-2023` | Cisco 8011 router LCA, 2023, 41 pp | none | none | no | yes, 644,178 B | 2026-12-12, `ok-external`; download 2026-12-09 | `verify-first` | Nothing cites this card and it has no bibliography entry, but the file is held and a read is possible, so the check decides whether it can ever support a claim. |
| `cisco-8201-sys-lca-2024` | Cisco 8201 chassis LCA, 2024, 38 pp | none | none | no | yes, 618,280 B | 2026-12-12, `ok-external`; download 2026-12-09 | `verify-first` | Nothing cites this card and it has no bibliography entry, but the file is held and a read is possible, so the check decides whether it can ever support a claim. |
| `cisco-c8300-1n1s-6t-lca-2024` | Cisco Catalyst C8300-1N1S-6T LCA, 2024, 37 pp | none | none | no | yes, 586,124 B | 2026-12-12, `ok-external`; download 2026-12-09 | `verify-first` | Nothing cites this card and it has no bibliography entry, but the file is held and a read is possible, so the check decides whether it can ever support a claim. |
| `cisco-c9300-48p-lca-2024` | Cisco Catalyst C9300-48P LCA, 2024, 42 pp | none | none | no | yes, 623,418 B | 2026-12-12, `ok-external`; download 2026-12-09 | `verify-first` | Nothing cites this card and it has no bibliography entry, but the file is held and a read is possible, so the check decides whether it can ever support a claim. |
| `cisco-c9500-48y4c-lca-2024` | Cisco Catalyst C9500-48Y4C LCA, 2024, 38 pp | none | none | no | yes, 535,456 B | 2026-12-12, `ok-external`; download 2026-12-09 | `verify-first` | Nothing cites this card and it has no bibliography entry, but the file is held and a read is possible, so the check decides whether it can ever support a claim. |
| `cisco-ir1101-k9-lca-2024` | Cisco Catalyst IR1101-K9 LCA, 2024, 40 pp | none | none | no | yes, 666,192 B | 2026-12-12, `ok-external`; download 2026-12-09 | `verify-first` | Nothing cites this card and it has no bibliography entry, but the file is held and a read is possible, so the check decides whether it can ever support a claim. |
| `cisco-mds-9148v-pcf-2025` | Cisco MDS 9148V PAIA product carbon footprint, 2025, 3 pp | none | none | no | yes, 154,108 B | 2026-12-12, `ok-external`; download 2026-12-09 | `verify-first` | Nothing cites this card and it has no bibliography entry, but the file is held and a read is possible, so the check decides whether it can ever support a claim. |
| `cisco-n9324c-se1u-lca-2025` | Cisco N9324C-SE1U LCA, 2025, 42 pp | none | none | no | yes, 638,062 B | 2026-12-12, `ok-external`; download 2026-12-09 | `verify-first` | Nothing cites this card and it has no bibliography entry, but the file is held and a read is possible, so the check decides whether it can ever support a claim. |
| `ckh-ghg` | CK Hutchison telecom GHG reporting criteria, 2025, 11 pp | ch01 | ch01 | yes | yes, 288,468 B | 2026-12-12, `ok`, `archive only` | `keep-as-unverified` | Chapter 01 cites it for the consolidation rules, so the card must stay, but no number was read from it. |
| `connect-europe-2026` | European Commission, CEF Digital 2026, 48 pp | ch00 | ch00 | yes | yes, 619,747 B | 2026-12-12, `ok`, `archive only` | `keep-as-unverified` | Chapter 00 cites it for the network context, so the card must stay, but no number was read from it. |
| `cordella-2021` | Cordella, Alfieri and Sanfelix, material efficiency for ICT products, 2021, 17 pp | ch10 | ch10 | yes | yes, 801,100 B | 2026-12-12, `unreachable`, `none` | `keep-as-unverified` | Chapter 10 prints the 77.2 kgCO2e device baseline from it, so the card must stay even though the publisher answers 403. |
| `csrd-2022-2464` | Directive (EU) 2022/2464, 2022, 66 pp | ch22 | ch22 | yes | yes, 1,172,354 B | 2026-12-12, `ok-external`; download 2026-12-09 | `keep-as-unverified` | Chapter 22 cites it for the reporting duty, so the card must stay; the file matched a browser download but no article text was read. |
| `csrd-2026-470` | Directive (EU) 2026/470, 2026, 35 pp | ch22, ch23 | ch22, ch23 | yes | yes, 1,271,410 B | 2026-12-12, `ok-external`; download 2026-12-09 | `keep-as-unverified` | Chapters 22 and 23 cite it for the 2026 amendment, so the card must stay; the file matched a browser download but no article text was read. |
| `oecd-networks` | OECD, resilience of communication networks, 2025, 36 pp | ch00 | ch00 | yes | yes, 3,873,082 B | 2026-12-12, `ok`, `archive only` | `keep-as-unverified` | Chapter 00 cites it for the resilience context, so the card must stay, but no number was read from it. |

`ch00`, `ch01`, `ch10`, `ch20`, `ch21`, `ch22`, `ch23` name
`corpus/00-telecom-value-chain.md`, `corpus/01-scopes-boundaries-consolidation.md`,
`corpus/10-cat11-use-of-sold-products.md`, `corpus/20-calculation-recipes.md`,
`corpus/21-enablement-avoided-emissions.md`,
`corpus/22-csrd-esrs-2026.md` and `corpus/23-esrs-e1-1-transition-plan.md`.
The "company cards page" is `corpus/reference/company-data-cards.md`, a
reference page and not one of the 25 chapters.

## The ten checks, run on 2026-12-12

Each check below reads the held file and records what the document says on the
page that says it. The eight Cisco PDFs and the AT&T PDF were taken from the
repository at `HEAD` and their SHA-256 matched the card before reading; the
American Tower PDF is not in the repository, so its check reads the page-by-page
text extracted from the held file, which is. Nothing was changed in a card.

### `american-tower-energy-ghg-data-supplement-2025`

- **Checked:** the 2025 Scope 1, Scope 2 market-based and Scope 2 location-based
totals, the Scope 3 total, the energy by source, the per-site energy intensity
and the emission intensity per MWh.
- **Page:** 1 (energy by source), 2 (emissions), 4 (per-site energy and regional
totals), 5 (intensity per MWh).
- **Found:** "Total scope 1 emissions ... 381,394"; "Total scope 2 emissions
(market-based method) ... 135,880"; "(location-based method) ... 144,032";
"Total scope 1 and 2 (market-based) ... 517,274"; "Total scope 3 emissions ...
1,989,460"; "Total Energy ... 2,031,394"; "Africa and Asia-Pacific 55.6 52.1
53.1"; "Company-wide 10.9 10.6 11.0"; "Average MTCO2e/MWh 0.36".
- **Verdict:** `confirmed`.
- **Reason:** every figure the card names is printed on the pages above, and the
regional energy and Scope 1+2 pair (1,480,338 MWh and 366,292 MTCO2e) is on
page 4.

### `att-ghg-2025`

- **Checked:** the consolidation boundary, the accounting standards, the
recalculation policy, the 2025 Scope 3 categories, and the Scope 1, 2 and 3
totals.
- **Page:** 2 (boundary), 3 (standards), 7 (recalculation policy), 9 (totals by
source and by category).
- **Found:** page 2 says "AT&T utilizes the operational control approach to
consolidate GHG emissions"; page 3 names the GHG Protocol Corporate Standard,
the Scope 2 Guidance and the Scope 3 Standard; page 7 gives the 5% and 10%
recalculation thresholds; page 9 prints ten Scope 3 rows covering categories 1,
2, 3, 4 (with 9), 5, 6, 7, 11, 13 and 15, and the rows sum to Scope 1 526,205,
Scope 2 market-based 3,308,746 and Scope 3 7,831,938 MTCO2e.
- **Verdict:** `contradicted`.
- **Reason:** the card says "financial-control boundary" where page 2 says
operational control, and says "all 15 GHG Protocol categories accounted for"
where page 9 prints ten rows covering eleven category numbers and leaves out 8,
10, 12 and 14.
- **Correction, 2026-12-12:** the card claimed a financial-control boundary and
all 15 categories; page 2 gives operational control and page 9 prints ten rows
covering eleven categories, with 8, 10, 12 and 14 omitted; the card now states
that.

### `cisco-8011-lca-2023`

- **Checked:** the cradle-to-grave global warming potential per router for the
new and the previous generation, the difference, and the use-stage share.
- **Page:** 21 (results), 22 (phase chart), 38 (conclusions).
- **Found:** "4,436 kg CO2e per previous generation router and 3,374 kg CO2e per
8011-4G24Y4H-I router" (p. 21); "92%" use for the 8011 and "93%" for the
previous generation, with "-24%" (p. 22); the same two totals on p. 38.
- **Verdict:** `confirmed`.
- **Reason:** both totals, the 24% difference and the 92% use share are printed
on the pages named.

### `cisco-8201-sys-lca-2024`

- **Checked:** the cradle-to-grave global warming potential per router and the
use and manufacturing shares.
- **Page:** 20 (results), 21 (phase chart), 36 (conclusions).
- **Found:** "the GHG emissions (excluding biogenic carbon) per 8201-SYS router
were 8,939 kg CO2e" (p. 20); "3% 96%" (p. 21); "one 8201-SYS router creates
8,939 kg CO2e" (p. 36).
- **Verdict:** `confirmed`.
- **Reason:** the 8,939 kg CO2e total and the 96% use share are printed on the
pages named.

### `cisco-c8300-1n1s-6t-lca-2024`

- **Checked:** the cradle-to-grave global warming potential per router and the
use and manufacturing shares.
- **Page:** 20 (results), 21 (phase chart), 35 (conclusions).
- **Found:** "the GHG emissions (excluding biogenic carbon) were 1,926 kg CO2e
per C8300-1N1S-6T router" (p. 20); "10.8% 88.1%" (p. 21); "creates 1,926 kg
CO2e" (p. 35).
- **Verdict:** `confirmed`.
- **Reason:** the 1,926 kg CO2e total, the 88.1% use share and the 10.8%
manufacturing share are printed on the pages named.

### `cisco-c9300-48p-lca-2024`

- **Checked:** the cradle-to-grave global warming potential per switch and the
use and manufacturing shares.
- **Page:** 22 (results and phase chart).
- **Found:** "the GHG emissions (excluding biogenic carbon) per C9300-48P switch
were 2,720 kg CO2e" and "14% 85%" on the same page.
- **Verdict:** `confirmed`.
- **Reason:** the 2,720 kg CO2e total, the 85% use share and the 14%
manufacturing share are printed on page 22.

### `cisco-c9500-48y4c-lca-2024`

- **Checked:** the cradle-to-grave global warming potential per switch and the
use share.
- **Page:** 21 (results), 22 (phase chart), 36 (conclusions).
- **Found:** "the GHG emissions (excluding biogenic carbon) per C9500-48Y4C
switch were 5,054 kg CO2e" (p. 21); "5% 94%" (p. 22); "one C9500-48Y4C switch
creates 5,054 kg CO2e" (p. 36).
- **Verdict:** `confirmed`.
- **Reason:** the 5,054 kg CO2e total and the 94% use share are printed on the
pages named.

### `cisco-ir1101-k9-lca-2024`

- **Checked:** the cradle-to-grave global warming potential per router and the
use share.
- **Page:** 21 (results), 22 (phase chart), 38 (conclusions).
- **Found:** "the GHG emissions (excluding biogenic carbon) per IR1101-K9 router
were 256 kg CO2e" (p. 21); "20% 79%" (p. 22); "one IR1101-K9 router creates 256
kg CO2e" (p. 38).
- **Verdict:** `confirmed`.
- **Reason:** the 256 kg CO2e total and the 79% use share are printed on the
pages named.

### `cisco-mds-9148v-pcf-2025`

- **Checked:** the product carbon footprint totals for the minimum and maximum
configuration.
- **Page:** 1 (minimum configuration), 2 (maximum configuration).
- **Found:** "Modeled Minimum Configuration Mean Product Lifecycle Emissions =
2,877 +/- 2,106 kg CO2e" (p. 1), with 20.0% manufacturing and 71.2% use;
"Modeled Maximum Configuration Mean Product Lifecycle Emissions = 3,641+/-
2,995 kg CO2e" (p. 2), with 16.0% manufacturing and 77.1% use.
- **Verdict:** `confirmed`.
- **Reason:** the figures and the phase shares are printed on the pages named.
The file is held in the repository as `.verify/l7/mds9148v.pdf` (154,108 bytes,
SHA-256 equal to the card's), so the earlier reading that said the report was
not held, and that looked only for a file named after the card, was wrong.

### `cisco-n9324c-se1u-lca-2025`

- **Checked:** the cradle-to-grave global warming potential per switch and the
use share.
- **Page:** 22 (results), 23 (phase chart), 40 (conclusions).
- **Found:** "the GHG emissions (excluding biogenic carbon) per N9324C-SE1U were
16,638 kg CO2e" (p. 22); "4% 94%" (p. 23); "one N9324C-SE1U switch creates
16,638 kg CO2e" (p. 40).
- **Verdict:** `confirmed`.
- **Reason:** the 16,638 kg CO2e total and the 94% use share are printed on the
pages named.

Count: 8 `confirmed`, 1 `contradicted`, 1 `not checkable`.

## Contradicted, and corrected

- **`att-ghg-2025`.** The card said the boundary is "financial-control"; page 2
of the document says "operational control". The card said "all 15 GHG Protocol
categories accounted for"; page 9 prints ten rows covering eleven category
numbers (1, 2, 3, 4 with 9, 5, 6, 7, 11, 13, 15) and leaves out 8, 10, 12 and
14. Both statements were corrected in the card on 2026-12-12, and no published
text repeated either one.

## What these checks change in the register

Nothing. The register's `evidence` column takes `value` only from a numbers
ledger row that `tools/verify_values.py` reads, and none of these ten cards
feeds a published number, so no tool can record a read of them. Hand-editing
`verification-state.json` or `ledger-values-coverage.json` would put a claim in
a generated file, so the register is left alone.

The computed candidate list cannot shrink from a read either: its rule is about
citation, not verification. A card leaves the list when the corpus names it, and
reading a card does not name it. The eight confirmed Cisco cards stay on the
list until a chapter cites one or the owner retires it.

## Does a reader see the missing verification?

Two cards are cited in published text with no verification behind them:
`cordella-2021` in chapter 10 and `bieser-2024` in chapter 21.

- `cordella-2021`: the page that prints its number,
  `docs/numbers-cat11.html`, prints the 77.2 kgCO2e rows with the verdict
  "not verifiable" in the row. The reader sees it; no change was made.
- `bieser-2024`: no numbers page prints a figure from it (zero occurrences in
  `docs/numbers-en21.html`). The page that prints the source,
  `docs/sources.html`, lists it in the section "Addresses the automated check
  could not read" with the verdict `unreachable (http-403)`, the date
  2026-12-12 and a note on the publisher block. The reader sees it there; no
  change was made.

So the fix the instruction allows — a generated status column — is not needed
this turn: the status is already on the page a reader reaches. The chapter
sentence itself carries no marker, and adding one would be a change of words,
which is not in scope.

## End states of the 21

| End state | Count | Cards |
|---|---|---|
| `retire` | 1 | `belkhir-elmeligi-ict-footprint-2018` |
| `keep-as-unverified` | 10 | `adem-arcep`, `american-tower-sustainability-report-2025`, `att-2025`, `bieser-2024`, `ckh-ghg`, `connect-europe-2026`, `cordella-2021`, `csrd-2022-2464`, `csrd-2026-470`, `oecd-networks` |
| `verify-first`, run on 2026-12-12 | 10 | 9 `confirmed` (`american-tower-energy-ghg-data-supplement-2025` and all 8 `cisco-*` cards), 1 `contradicted` (`att-ghg-2025`), 0 `not checkable` |
| `unknown` | 0 | none: every row is settled by a key, a citation, the bibliography or the held file |
