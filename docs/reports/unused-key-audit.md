# Audit of the 29 key-sources entries that no chapter cites

*Written on 2026-12-12. This is an audit only: no corpus text changed and no key was removed in this pass. The owner ruled on all 29 rows the same day, and the outcome is recorded under "What was applied" at the end of this report.*

`tools/lint_key_sources.py` reports, under rule 3, a key that a document lists and never cites. It found 29 such entries in the 25 chapters that carry a key-sources list. The tool did not fail on them at the time of this audit, because
removing a key changes what a document says it rests on.

## How each row was found

- **History.** `git log -S "<key>" -- <chapter>` for every commit that changed the number of times the key appears in the file, and `git log -G "\[<key>" -- <chapter>` for every commit whose diff carries a citation of the key at the start of a bracket. For 28 of the 29 entries the only commit is `ab5c699`, the import that created the file on 2026-12-03, and no revision of the body ever cited the key. For one entry, `NGMN-ESR` in chapter 12, commit `8c17409` deleted the only sentence that cited it.
- **Where the key is cited today.** The same citation scan the lint uses, over every file under `corpus/`, front matter and fenced blocks excluded.
- **The bibliography.** Every one of the 29 keys has an entry, so none of them is an unregistered name; the question for each is only whether the chapter uses it.

## The four end states

- **`move`**: the key belongs in another chapter's list and should leave this one.
- **`cite`**: the chapter makes the claim the source owns and should cite it.
- **`trim`**: the key should leave this chapter's list; nothing else changes.
- **`keep-and-explain`**: the key stays and the chapter says why it is listed though it is not cited.

## The 29 rows

| Key | Chapter that lists it | What the history says | Where the key is cited today | End state | Why |
|---|---|---|---|---|---|
| `GSMA-MNZ-2025` | `corpus/00-telecom-value-chain.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 13 (1) | `trim` | Chapter 00 is the value-chain overview, never names the 2025 GSMA report, and chapter 13 already lists the key that cites it, so removing the entry here changes no claim. |
| `GHGP-FAQ` | `corpus/03-data-quality-uncertainty.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 00 (1), 02 (1), 21 (1) | `trim` | The data-quality chapter never refers to the Scope 3 FAQ, which three other chapters cite and list, so the entry is a leftover from the plan written at import. |
| `ITU-SUP57` | `corpus/03-data-quality-uncertainty.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 00 (2), 01 (3), 02 (1), 07 (2), 09 (1), 10 (1), 18 (1), 20 (1), 24 (1) | `trim` | The chapter makes no claim that belongs to the ITU telecom Scope 3 supplement, which nine other chapters cite and list. |
| `GHGP-ICT` | `corpus/04-emission-factors.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 05 (1), 10 (1), 24 (3) | `trim` | The Main sources table of chapter 04 names the factor sources it uses and does not name the ICT sector guidance, so nothing in the chapter rests on it. |
| `ITU-SUP57` | `corpus/05-cat1-purchased-goods-services.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 00 (2), 01 (3), 02 (1), 07 (2), 09 (1), 10 (1), 18 (1), 20 (1), 24 (1) | `trim` | Chapter 05 cites the Scope 3 Standard, the calculation guide, the GSMA report and the ICT guidance, so the supplement adds nothing the text uses. |
| `ITU-SUP57` | `corpus/06-cat2-capital-goods.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 00 (2), 01 (3), 02 (1), 07 (2), 09 (1), 10 (1), 18 (1), 20 (1), 24 (1) | `trim` | Chapter 06 treats purchased capital goods and never uses the operator supplement, which nine other chapters cite and list. |
| `DESNZ-2026` | `corpus/08-other-upstream.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 04 (4), 07 (2), 20 (6) | `trim` | Chapter 08 names no conversion factor and cites the GHG Protocol Standard and the NGMN report instead, so the entry is a leftover from the plan written at import. |
| `ITU-SUP57` | `corpus/08-other-upstream.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 00 (2), 01 (3), 02 (1), 07 (2), 09 (1), 10 (1), 18 (1), 20 (1), 24 (1) | `trim` | Chapter 08 cites the Scope 3 Standard, the ITU Sup.64 and the NGMN report, and never uses the telecom Scope 3 supplement. |
| `GSMA-CIRC` | `corpus/09-downstream-non-use.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 14 (1) | `trim` | The word circularity appears once in passing in chapter 09, while the circular-economy chapter 14 both cites and lists the source, so this entry adds nothing. |
| `ITU-L1037` | `corpus/09-downstream-non-use.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 14 (1) | `trim` | The chapter makes no claim from L.1037, and the circular-economy chapter 14 already cites and lists it. |
| `ITU-SUP64` | `corpus/09-downstream-non-use.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 01 (1), 06 (1), 08 (1) | `trim` | Chapter 09 never uses the ITU Sup.64 although it is cited and listed in chapters 01, 06 and 08, so this list entry overstates the text. |
| `GSMA-MNZ-2026` | `corpus/10-cat11-use-of-sold-products.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 00 (6), 02 (1), 05 (1), 06 (1), 11 (1), 12 (5), 13 (1), 15 (2), 16 (2), 18 (1), company (23) | `trim` | Chapter 10 on use of sold products never refers to the sector report that eleven other chapters cite and list. |
| `ITU-SUP57` | `corpus/11-cat15-investments.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 00 (2), 01 (3), 02 (1), 07 (2), 09 (1), 10 (1), 18 (1), 20 (1), 24 (1) | `trim` | Chapter 11 cites the Scope 3 Standard, the ITU guidance on financed emissions and the PCAF standard, and never uses the telecom Scope 3 supplement. |
| `NGMN-ESR` | `corpus/12-network-energy-efficiency.md` | Cited once in the first import; commit `8c17409` (2026-12-03) removed that sentence as an unsupported claim, so the key lost the text it was listed for. | Chapters 01 (1), 08 (1), 09 (1) | `trim` | Commit 8c17409 (2026-12-03) removed the only sentence that cited it, the unsupported claim that cooling can be up to 40% of RAN energy, so the key goes with the sentence it lost. |
| `GHGP-S3` | `corpus/13-renewables-self-generation.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 01 (2), 02 (5), 03 (3), 05 (1), 06 (3), 07 (1), 08 (5), 09 (5), 10 (2), 11 (1), 19 (1), 20 (1), 22 (1), 24 (22), glossary (8) | `trim` | The renewables chapter rests on the Scope 2 guidance and the sector report and cites the Scope 3 Standard nowhere, so the entry is a plan leftover. |
| `ITU-SUP57` | `corpus/13-renewables-self-generation.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 00 (2), 01 (3), 02 (1), 07 (2), 09 (1), 10 (1), 18 (1), 20 (1), 24 (1) | `trim` | The chapter cites the Scope 2 guidance and the sector report and never uses the telecom Scope 3 supplement. |
| `GHGP-S3` | `corpus/15-supplier-engagement.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 01 (2), 02 (5), 03 (3), 05 (1), 06 (3), 07 (1), 08 (5), 09 (5), 10 (2), 11 (1), 19 (1), 20 (1), 22 (1), 24 (22), glossary (8) | `trim` | Chapter 15 cites the SBTi net-zero standard and its 2026 revision for supplier targets and never uses the Scope 3 Standard, so the entry is a plan leftover. |
| `GHGP-S3-GUIDE` | `corpus/15-supplier-engagement.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 03 (1), 04 (1), 05 (1), 24 (1), glossary (2) | `trim` | The calculation guide is used in chapters 03, 04, 05 and 24 and not in chapter 15, which is about engagement rather than calculation. |
| `ITU-SUP57` | `corpus/15-supplier-engagement.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 00 (2), 01 (3), 02 (1), 07 (2), 09 (1), 10 (1), 18 (1), 20 (1), 24 (1) | `trim` | The chapter cites the SBTi standard and the sector report for supplier targets and never uses the telecom Scope 3 supplement. |
| `GSMA-MNZ-2026` | `corpus/17-transition-plan-frameworks.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 00 (6), 02 (1), 05 (1), 06 (1), 11 (1), 12 (5), 13 (1), 15 (2), 16 (2), 18 (1), company (23) | `trim` | The chapter neither names nor cites the sector report, so the entry claims a source the text does not use; if the telecom expectations table is meant to rest on it, the table needs the citation instead. |
| `SBTI-CNZS` | `corpus/17-transition-plan-frameworks.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 01 (1), 15 (1), 16 (2), glossary (1) | `cite` | The chapter names the SBTi Corporate Net-Zero Standard in its object table and in the bullet on targets and carries no citation at either place, so a citation is the missing sentence. |
| `IFRS-S2` | `corpus/18-transition-plan-components.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 17 (2), 23 (3) | `trim` | The components chapter states no disclosure requirement from IFRS S2, which chapter 17 handles and lists. |
| `SBTI-CNZS` | `corpus/18-transition-plan-components.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 01 (1), 15 (1), 16 (2), glossary (1) | `trim` | Chapter 18 discusses targets without citing the net-zero standard, which chapter 16 owns and lists. |
| `TPT` | `corpus/18-transition-plan-components.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 17 (2), 23 (3), glossary (1) | `trim` | Chapter 18 builds its own ten-part anatomy, and chapter 17 records that the TPT framework has five elements and nineteen sub-elements, so this chapter does not use the TPT list. |
| `GHGP-S2` | `corpus/19-measurement-workflow.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 01 (1), 02 (1), 04 (3), 07 (2), 12 (1), 13 (4), 20 (1), 22 (1), 24 (5), glossary (5) | `trim` | The workflow chapter cites the Corporate Standard revision and ITU L.1420 and makes no market-based or location-based Scope 2 claim, so the Scope 2 guidance is unused. |
| `ITU-SUP57` | `corpus/19-measurement-workflow.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 00 (2), 01 (3), 02 (1), 07 (2), 09 (1), 10 (1), 18 (1), 20 (1), 24 (1) | `keep-and-explain` | The chapter cites L.1420, the recommendation that the supplement extends, and never cites the supplement itself, so the list should say the supplement is followed for the Scope 3 step. |
| `SBTI-CNZS` | `corpus/19-measurement-workflow.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 01 (1), 15 (1), 16 (2), glossary (1) | `trim` | The workflow chapter makes no target-setting claim and chapter 16 owns the standard. |
| `TPT` | `corpus/19-measurement-workflow.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 17 (2), 23 (3), glossary (1) | `trim` | The workflow chapter cites no transition-plan framework, and chapter 17 owns the TPT framework. |
| `GSMA-MNZ-2026` | `corpus/21-enablement-avoided-emissions.md` | Added with the file in `ab5c699` (2026-12-03) and never cited in the body in any revision, so no sentence was cut. | Chapters 00 (6), 02 (1), 05 (1), 06 (1), 11 (1), 12 (5), 13 (1), 15 (2), 16 (2), 18 (1), company (23) | `trim` | The enablement chapter cites ITU L.1480, the Product Standard, the FAQ and Bieser for its method and never names the sector report. |

## Counts

| End state | Rows |
|---|---:|
| `move` | 0 |
| `cite` | 1 |
| `trim` | 27 |
| `keep-and-explain` | 1 |
| **Total** | **29** |

## What each group would change

- **`cite`** is the only group that would change a published claim: the chapter would gain a citation where it now names a standard without one.
- **`keep-and-explain`** adds a sentence about provenance and changes no claim.
- **`trim`** removes a list entry and no sentence of published text.
- **`move`** has no rows: after the rule-2 fixes of 2026-12-12 every chapter that cites a key already lists it, so no key needs to change chapter.

## What was applied on 2026-12-12

The owner ruled on all 29 rows, and the rulings were applied in one commit:

- **27 `trim` rows:** the entry left that chapter's list and nothing else changed. The 27 removals came from 16 chapters: 00, 03 (two), 04, 05, 06, 08 (two), 09 (three), 10, 11, 12, 13 (two), 15 (three), 17, 18 (three), 19 (three) and 21. `NGMN-ESR` left chapter 12 the same way, with the sentence it lost in `8c17409`.
- **1 `cite` row:** chapter 17 now cites `SBTI-CNZS` in the object table, at the row that already names the SBTi Corporate Net-Zero Standard, with the locator `§1.2, p. 8`, the purpose section that says the standard supports corporates in setting net-zero targets for validation. No sentence was added and no claim widened.
- **1 `keep-and-explain` row:** chapter 19 now carries one provenance sentence after the L.1420 paragraph: the ITU-T Scope 3 guidance for telecommunication operators sits under that recommendation, with the locator `Introduction, p. 5`.
- The listed keys went from 167 to 140, and rule 3 now reports 0 unused keys in 25 documents.
- The workflow runs the check with `--fail-on-unused`, so an unused key fails the build. The check was seen to fail on a key that no sentence cites, and then seen to pass once the key was removed.

## How to replay this

```
python3 tools/lint_key_sources.py --check
git log -S "ITU-SUP57" -- corpus/03-data-quality-uncertainty.md
git show 8c17409 -- corpus/12-network-energy-efficiency.md | grep -n NGMN
```
