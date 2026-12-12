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

## The ten cards to check first: the check and the file it needs

Each check below is one read of a held file. None of them was run this turn.

1. `american-tower-energy-ghg-data-supplement-2025`. Read the 2025 Scope 1,
   Scope 2 location and Scope 2 market totals on the 5-page supplement and
   compare them with the figures chapter 20 attributes to the key. The file is
   the held download of the card, 155,679 bytes.
2. `att-ghg-2025`. Read the AT&T Scope 1, Scope 2 and Scope 3 category totals
   in the Basis of Calculations and compare them with the company cards page.
   The file is `ATT-GHG-Basis-of-Calculations-2025.pdf`, 254,358 bytes.
3. `cisco-8011-lca-2023`. Read the cradle-to-gate global warming potential per
   unit from the report's results table, and confirm it against the recorded
   SHA-256 and page count. The file is
   `cisco-iso-aligned-lca-report-comparative-8011-public.pdf`, 41 pages.
4. `cisco-8201-sys-lca-2024`. The same read on
   `cisco-iso-aligned-lca-report-8201-sys-public.pdf`, 38 pages.
5. `cisco-c8300-1n1s-6t-lca-2024`. The same read on
   `cisco-iso-aligned-lca-report-c8300-1n1s-6t-public.pdf`, 37 pages.
6. `cisco-c9300-48p-lca-2024`. The same read on
   `c9300-48p-switch-iso-aligned-lca-report-full-report.pdf`, 42 pages.
7. `cisco-c9500-48y4c-lca-2024`. The same read on
   `c9500-48y4c-iso-aligned-lca-report.pdf`, 38 pages.
8. `cisco-ir1101-k9-lca-2024`. The same read on
   `cisco-iso-aligned-lca-report-ir1101-k9-public.pdf`, 40 pages.
9. `cisco-mds-9148v-pcf-2025`. Read the product carbon footprint total and its
   declared scope from `paia-report-cisco-mds-9148v-switch.pdf`, 3 pages.
10. `cisco-n9324c-se1u-lca-2025`. The same read on
    `cisco-iso-aligned-lca-report-n9324c-se1u-public.pdf`, 42 pages.

For the eight Cisco cards the check settles only whether a usable number is in
hand. No chapter, table or bibliography entry uses these cards today, so after
the read the choice is to cite one or to retire the card.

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

## Count

| End state | Count | Cards |
|---|---|---|
| `retire` | 1 | `belkhir-elmeligi-ict-footprint-2018` |
| `keep-as-unverified` | 10 | `adem-arcep`, `american-tower-sustainability-report-2025`, `att-2025`, `bieser-2024`, `ckh-ghg`, `connect-europe-2026`, `cordella-2021`, `csrd-2022-2464`, `csrd-2026-470`, `oecd-networks` |
| `verify-first` | 10 | `american-tower-energy-ghg-data-supplement-2025`, `att-ghg-2025`, and the 8 `cisco-*` cards |
| `unknown` | 0 | none: every row is settled by a key, a citation, the bibliography or the held file |
