## Mutation check

On 2026-12-10 I copied the workspace to `/tmp/mutation` and multiplied the card value by ten for two random entries among the 16 whose card states the value (seed `20261210`). The two entries are `desnz-2026-rn-04-e25` and `desnz-2026-cr-55-e25`; both are copies of `0.13096 kgCO2e per kWh`, so the mutation changed one card row from `0.13096` to `1.3096`.

- Before the fix both verdicts were `ok`: the checker fell back to the workbook locator and found `0.13096` in the page text.
- After the fix both verdicts are `mismatch`: `source card table states a different value for UK electricity: | UK electricity | Electricity generated | 1.3096 | kgCO2e per kWh |`.
- The fix: when a workbook card has a table row for the entry's worksheet and unit, that row must state the expected value. A different number is a `mismatch`; the workbook fallback no longer hides it. `CardTableConflictTest` is the permanent guard; the 30 `verify_values` tests pass.
- The other seven entries have no value in the card: they use the workbook locator, so there is no card value to change. The sample is therefore among the 16 card-declared entries, not all 23.

## Published-number dependency of the 88 hash+bytes cards

The 23 entries in `docs/values.json` use six cards: Telenor, Telia, Tele2, KDDI, Chunghwa and DESNZ. They are not part of the 88. `docs/research/operators-scope3-2025.md` uses the five operator cards and no card from the 88. The published numbers that depend on the 88 are the 75 rows of the 17 number ledgers behind the site pages. Twenty-four of the 88 cards feed at least one of those rows; 64 feed none.

Priority is the number of ledger rows that depend on the card. The first four are extracted; the next 17 still need a text; three already have a text in `.verify/text` under the name in the table.

| Priority | Card | Ledger rows | Site pages | Text archive |
|---:|---|---:|---|---|
| 1 | equinix-2025 | 13 | numbers-bib, numbers-company-cards, numbers-verification | extracted: `equinix-2025.txt` |
| 2 | cellnex-2025 | 7 | numbers-company-cards, numbers-recipes | extracted: `cellnex-2025.txt` |
| 3 | american-tower-energy-ghg-data-supplement-2025 | 5 | numbers-recipes | extracted: `american-tower-energy-ghg-data-supplement-2025.txt` |
| 4 | verizon-2025 | 5 | numbers-company-cards | extracted: `verizon-2025.txt` |
| 5 | cellnex-2024 | 4 | numbers-company-cards | missing |
| 6 | equinix-report-2025 | 4 | numbers-company-cards | missing |
| 7 | iea-energy-ai | 4 | numbers-data-centres, numbers-verification | missing |
| 8 | tim-ar-2025 | 4 | numbers-company-cards | missing |
| 9 | gsma-mnz-2025 | 3 | numbers-renewables, numbers-verification | present: `gsma-2025.txt` |
| 10 | orange-urd-2025 | 3 | numbers-company-cards | missing |
| 11 | telefonica-ar-2023 | 3 | numbers-company-cards | missing |
| 12 | tim-sr-2023 | 3 | numbers-company-cards | missing |
| 13 | desnz-2026-methodology | 2 | numbers-verification, numbers | present: `desnz-methodology.txt` |
| 14 | gsma-mnz-2026 | 2 | numbers-net12, numbers-verification | present: `gsma-2026.txt` |
| 15 | telefonica-cdp-climate-response-2026 | 2 | numbers-company-cards | missing |
| 16 | telekom-climate-transition-plan-2025 | 2 | numbers-company-cards | missing |
| 17 | verizon-2024 | 2 | numbers-company-cards | missing |
| 18 | att-ghg-2025 | 1 | numbers-company-cards | missing |
| 19 | dt-ar-2024 | 1 | numbers-company-cards | missing |
| 20 | dt-ar-2025 | 1 | numbers-company-cards | missing |
| 21 | telefonica-ar-2025 | 1 | numbers-company-cards | missing |
| 22 | telekom-cdp-climate-response-2025 | 1 | numbers-company-cards | missing |
| 23 | tim-ar-2024 | 1 | numbers-company-cards | missing |
| 24 | vodafone-cdp-climate-response-2025 | 1 | numbers-company-cards | missing |

The top four downloads returned HTTP 200. Byte count and SHA-256 match the card:

| Card | Bytes | SHA-256 | Pages |
|---|---:|---|---:|
| equinix-2025 | 1,928,530 | `671918e33325970f031d4e610446ca245d28b0e4f00d9e417a74155a2e95e049` | 20 |
| cellnex-2025 | 37,540,740 | `cceb70e0ed013d448a24c04cc45c960fe501b1cf27aa121f73089a01f3cff14d` | 424 |
| american-tower-energy-ghg-data-supplement-2025 | 155,679 | `686ebc9ee091a613580e52d837e40dba5e9781a3d09f00fbc37eca6ad76bf922` | 5 |
| verizon-2025 | 283,941 | `8ddb98911eec4c358628b7798472098dcc9290089fd3e68e586d16de898365bf` | 18 |

## What remains, in priority order

1. Extract the 17 cards at priorities 5–8 and 10–12 and 15–24. Use the card's declared URL, hash and byte count; if a source is not downloadable, record the URL and the HTTP code and do not mark it verified. Prefer the next four: `cellnex-2024`, `equinix-report-2025`, `iea-energy-ai`, `tim-ar-2025`.
2. The three cards at priorities 9, 13 and 14 already have a text in `.verify/text`; no new extraction is needed. Confirm that the archive name matches the card before adding a value entry.
3. The 64 cards with no ledger row have no published number in this pass. They are not in the extraction queue: `adem-arcep`, `american-tower-sustainability-report-2025`, `att-2025`, `cellnex-climate-transition-plan-2026`, `cellnex-integrated-annual-report-2024`, `cellnex-integrated-annual-report-2025`, `ckh-ghg`, `connect-europe-2026`, `dt-cr-2025`, `ecorating-methodology`, `esrs-2023-2772`, `eu-dc-2024`, `ghgp-corp-2004`, `ghgp-cs-p1-2025`, `ghgp-faq`, `ghgp-ict-sector-guidance-2017`, `ghgp-iso-2026`, `ghgp-product-standard-2011`, `ghgp-s3-p1-2026`, `ghgp-scope2-guidance-2015`, `ghgp-scope3-calculation-guidance-2013`, `ghgp-scope3-standard-2011`, `gsma-circ`, `gsma-esg-metrics-2024`, `gsma-mnz-2024`, `gsmai-true-north-2024`, `ifrs-s2`, `ifrs-transition-guidance`, `itu-e-2025`, `itu-l1024`, `itu-l1037`, `itu-l1390`, `itu-l1410`, `itu-l1420-2012`, `itu-l1450`, `itu-l1450-2025`, `itu-l1470-2020`, `itu-l1480`, `itu-sup57-2023`, `itu-sup64`, `jrc-2020`, `lunden-european-telecom-operators-2022`, `malmodin-lunden-ict-em-2018`, `ngmn-esr`, `oecd-networks`, `orange-climate-transition-plan-2025`, `pcaf-2025`, `sba-sustainability-report-2025`, `sbti-cnzs-2026`, `sbti-cnzs-criteria-2026`, `sbti-cnzs-v2-2026`, `sbti-ict-2020`, `sbti-near-term-criteria-2026`, `telefonica-ar-2024`, `telefonica-climate-action-plan-2026`, `tim-brasil-cdp-climate-response-2026`, `tim-climate-transition-plan-2026`, `tpt-disclosure-framework-2023`, `unctad-der-2024`, `vantage-towers-sustainability-report-fy25`, `vodafone-ar-2025`, `vodafone-climate-transition-plan-2025-2027`, `vodafone-esg-2025`, `world-bank-greentel`.
4. The 23 value entries and the six operator cards are done. The register keeps the 94 `ok` cards on hash+bytes; the six value cards also have a value reading. The four new texts do not add a value reading; they are inputs for a future number check.

## Validation run 48612696968

Final API state: `completed success`. `verify-sources`, `build`, `deploy`, `validate`, `test-python` and `test-node` all completed with `success`. This is the run for commit `8a02dfa`; the next commit starts a new run.
