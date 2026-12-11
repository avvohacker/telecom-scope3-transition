# Site numbers — register, text, build shape or orphan

Date: 2026-12-11. One tool: `python3 tools/check_site_numbers.py`. It reads every published page under `docs/`, extracts each number in the body and in the tables, and asks five questions in order.

1. **Register.** Does the number equal a registered value, with the same precision or inside the rounding the card declares?
2. **Text.** Is the number inside a block that the page attributes to a source (a `Sources:` line, a link to the sources or bibliography page, a page or section locator, a source-card key, a bibliography entry key or a named publisher)?
3. **Shape.** Does a declared rule show that the build wrote the number, or that it repeats a quoted or illustrative number, rather than a value? The rules are listed below.
4. **Declared structural.** Does the owner's declaration say the number is a formula value or a definition, so that it needs no source? The declarations are listed below.
5. **Orphan.** None of the above. This is the set that needs a decision. No value is changed.

Structural numbers are excluded from every list: years, page and section locators, legal and standard references, corpus and document identifiers, versions, hashes, HTTP status codes and list or category ordinals.

## Counts

| List | Numbers |
|---|---:|
| in the register | 761 |
| declared text | 819 |
| declared structural | 0 |
| excluded by shape | 167 |
| orphans | 0 |
| structural, excluded | 4367 |
| number tokens read | 1747 |

Pages read: 35.

## Before and after

The previous report (`beeb0ac`) listed 624 orphans. The same 624 occurrences now fall into:

| Where the number went | Numbers |
|---|---:|
| excluded by a shape rule | 165 |
| moved to declared text, because a locator, a card key, a bibliography key or a publisher names the source | 295 |
| now structure, because a new identifier or locator rule masks it | 158 |
| still an orphan | 6 |

The register list also fell from 638 to 761: 19 identifier tokens such as a corpus path, `S3-TEL-23` or `11 categories` used to equal a register value by accident and are now masked as structure.

The four lists are in `site-numbers.json`: `register`, `text`, `shapes` and `orphans`, one entry per number with its page and sentence. The shape and orphan lists are printed here in full.

## Shapes and their rules

| Shape | Numbers | Rule |
|---|---:|---|
| build summary | 53 | the block carries a tally the build writes over the ledgers (`N rows: X match the source, Y differ`), so all its numbers are counts, not values. |
| build count | 53 | the number is immediately followed by a count noun that names a build output (row, document, chunk, correction, citation key, source card, worksheet, table, entry, section, question), by a bibliographic page count in parentheses, or it sits in the run of bare counts of a coverage table row. |
| quoted earlier claim | 1 | the number sits inside quotation marks, or the block says it removed or replaced the earlier statement, so it repeats a claim instead of asserting a value. |
| version history | 0 | the block names a `Version 0.x` release, so its numbers are release counts. |
| category ordinal | 35 | the number is part of a list or count of taxonomy members (`Categories 1-14`, `13 categories`), or the whole block is a cell of ordinals no larger than 20. |
| worked-example input | 25 | the page declares an estimate key and the block says `example`, `illustrative` or `Calculation recipes`, so the number is an invented input to show arithmetic. |

Every rule lives in `tools/check_site_numbers.py` (`shape_of`, `BUILD_SUMMARY`, `COUNT_NOUN`, `BIB_PAGES`, `COVERAGE_ROW`, `VERSION_HISTORY`, `TAXONOMY_COUNT`, `ORDINAL_CELL`, `ORDINAL_TAIL`, `EXAMPLE_HINT`, `RETRACTED`), and `tests/test_site_numbers.py` checks each rule on a matching block and on a block that must not match.

## Excluded by shape

| Page | Number | Unit | Shape | Sentence |
|---|---:|---|---|---|
| `bibliography.html` | 88 |   | build count | The 88 sources cited in the corpus. |
| `bibliography.html` | 88 |   | build count | This page renders the 88 entries in the bibliography register. |
| `corpus.html` | 28 |   | build summary | The corpus contains 28 indexed documents, 339 retrieval chunks and 88 sources; all 88 are cited in the text. |
| `corpus.html` | 339 |   | build summary | The corpus contains 28 indexed documents, 339 retrieval chunks and 88 sources; all 88 are cited in the text. |
| `corpus.html` | 88 |   | build summary | The corpus contains 28 indexed documents, 339 retrieval chunks and 88 sources; all 88 are cited in the text. |
| `corpus.html` | 88 |   | build summary | The corpus contains 28 indexed documents, 339 retrieval chunks and 88 sources; all 88 are cited in the text. |
| `corpus.html` | 1 |   | category ordinal | 1–15 |
| `corpus.html` | 15 |   | category ordinal | 1–15 |
| `corpus.html` | 1 |   | category ordinal | 1–7, 11 |
| `corpus.html` | 7, |   | category ordinal | 1–7, 11 |
| `corpus.html` | 1 |   | category ordinal | 1 |
| `corpus.html` | 3 |   | category ordinal | 3 |
| `corpus.html` | 4 |   | category ordinal | 4–8 |
| `corpus.html` | 8 |   | category ordinal | 4–8 |
| `corpus.html` | 9, |   | category ordinal | 9, 10, 12–14 |
| `corpus.html` | 10, |   | category ordinal | 9, 10, 12–14 |
| `corpus.html` | 12 |   | category ordinal | 9, 10, 12–14 |
| `corpus.html` | 14 |   | category ordinal | 9, 10, 12–14 |
| `corpus.html` | 15 |   | category ordinal | 15 |
| `corpus.html` | 3, |   | category ordinal | 2, 3, 11 |
| `corpus.html` | 1 |   | category ordinal | 1–3 |
| `corpus.html` | 3 |   | category ordinal | 1–3 |
| `corpus.html` | 1, |   | category ordinal | 1, 2, 5, 12 |
| `corpus.html` | 5, |   | category ordinal | 1, 2, 5, 12 |
| `corpus.html` | 12 |   | category ordinal | 1, 2, 5, 12 |
| `corpus.html` | 1 |   | category ordinal | 1–2 |
| `corpus.html` | 1 |   | category ordinal | 1–8, 11, 12, 15 |
| `corpus.html` | 8, |   | category ordinal | 1–8, 11, 12, 15 |
| `corpus.html` | 12, |   | category ordinal | 1–8, 11, 12, 15 |
| `corpus.html` | 15 |   | category ordinal | 1–8, 11, 12, 15 |
| `corpus.html` | 1 |   | category ordinal | 1–3, 11, 15 |
| `corpus.html` | 3, |   | category ordinal | 1–3, 11, 15 |
| `corpus.html` | 15 |   | category ordinal | 1–3, 11, 15 |
| `corpus.html` | 1 |   | category ordinal | 1–3, 11, 15 |
| `corpus.html` | 3, |   | category ordinal | 1–3, 11, 15 |
| `corpus.html` | 15 |   | category ordinal | 1–3, 11, 15 |
| `corpus.html` | 1 |   | category ordinal | 1–3, 11 |
| `corpus.html` | 3, |   | category ordinal | 1–3, 11 |
| `corpus.html` | 88 |   | build count | Bibliography The 88 bibliography entries, all cited in the corpus, with identifiers and links. |
| `corpus.html` | 33 |   | build count | The cards become 33 rows, one per company and year, with Scope 3, share, Scope 2 basis and normalised values. |
| `data.html` | 339 |   | build count | corpus.jsonl 339 retrieval chunks. |
| `data.html` | 28 |   | build count | manifest.json The 28 indexed documents, their editorial order, summary, questions, categories, chunk counts, word counts and file checksums; the bibliography is listed as an auxiliary, non-indexed document. |
| `data.html` | 87 |   | build count | bibliography.json The 87 citation keys with reference text, publication year, bibliography section and URL. |
| `data.html` | 33 |   | build count | corrections.json The 33 corrections recorded in the verification register, with the original text, the correction, the version and the source locator. |
| `data.html` | 149 |   | build count | tables.csv 149 quantitative rows across 12 tables, one row per value or company-year observation. |
| `data.html` | 12 |   | build count | tables.csv 149 quantitative rows across 12 tables, one row per value or company-year observation. |
| `estimates.html` | 45 | kgCO2e | worked-example input | 45 kgCO2e per router; EUR 0.18 per euro of services; 100,000 routers; EUR 20 million services Category 1 worked example |
| `estimates.html` | 0.18 |   | worked-example input | 45 kgCO2e per router; EUR 0.18 per euro of services; 100,000 routers; EUR 20 million services Category 1 worked example |
| `estimates.html` | 100,000 |   | worked-example input | 45 kgCO2e per router; EUR 0.18 per euro of services; 100,000 routers; EUR 20 million services Category 1 worked example |
| `estimates.html` | 20 | million | worked-example input | 45 kgCO2e per router; EUR 0.18 per euro of services; 100,000 routers; EUR 20 million services Category 1 worked example |
| `estimates.html` | 12 | tCO2e | worked-example input | 12 tCO2e per macro site; 1.5 tCO2e per km of fibre; 0.28 tCO2e per m³ of concrete; 500 sites; 2,000 km; 8,000 m³ Category 2 worked example |
| `estimates.html` | 1.5 | tCO2e | worked-example input | 12 tCO2e per macro site; 1.5 tCO2e per km of fibre; 0.28 tCO2e per m³ of concrete; 500 sites; 2,000 km; 8,000 m³ Category 2 worked example |
| `estimates.html` | 0.28 | tCO2e | worked-example input | 12 tCO2e per macro site; 1.5 tCO2e per km of fibre; 0.28 tCO2e per m³ of concrete; 500 sites; 2,000 km; 8,000 m³ Category 2 worked example |
| `estimates.html` | 500 |   | worked-example input | 12 tCO2e per macro site; 1.5 tCO2e per km of fibre; 0.28 tCO2e per m³ of concrete; 500 sites; 2,000 km; 8,000 m³ Category 2 worked example |
| `estimates.html` | 2,000 | km | worked-example input | 12 tCO2e per macro site; 1.5 tCO2e per km of fibre; 0.28 tCO2e per m³ of concrete; 500 sites; 2,000 km; 8,000 m³ Category 2 worked example |
| `estimates.html` | 8,000 |   | worked-example input | 12 tCO2e per macro site; 1.5 tCO2e per km of fibre; 0.28 tCO2e per m³ of concrete; 500 sites; 2,000 km; 8,000 m³ Category 2 worked example |
| `estimates.html` | 0.548 | kgCO2e | worked-example input | 0.548 kgCO2e/litre WTT diesel and the other WTT values in the table Category 3 example |
| `estimates.html` | 8 |   | worked-example input | 8 W set-top box; 24 hours/day; 5-year life; 0.25 kgCO2e/kWh; 100,000 units Category 11 worked example |
| `estimates.html` | 24 |   | worked-example input | 8 W set-top box; 24 hours/day; 5-year life; 0.25 kgCO2e/kWh; 100,000 units Category 11 worked example |
| `estimates.html` | 5 |   | worked-example input | 8 W set-top box; 24 hours/day; 5-year life; 0.25 kgCO2e/kWh; 100,000 units Category 11 worked example |
| `estimates.html` | 0.25 | kgCO2e | worked-example input | 8 W set-top box; 24 hours/day; 5-year life; 0.25 kgCO2e/kWh; 100,000 units Category 11 worked example |
| `estimates.html` | 100,000 |   | worked-example input | 8 W set-top box; 24 hours/day; 5-year life; 0.25 kgCO2e/kWh; 100,000 units Category 11 worked example |
| `estimates.html` | 2,000 | PB | worked-example input | 2,000 PB; 260 GWh Network intensity example |
| `estimates.html` | 260 | GWh | worked-example input | 2,000 PB; 260 GWh Network intensity example |
| `estimates.html` | 10,000 | MWh | worked-example input | 10,000 MWh; 0.40 kgCO2e/kWh grid; 6,000 MWh PPA; 0.55 kgCO2e/kWh residual mix Scope 2 market-based example |
| `estimates.html` | 0.40 | kgCO2e | worked-example input | 10,000 MWh; 0.40 kgCO2e/kWh grid; 6,000 MWh PPA; 0.55 kgCO2e/kWh residual mix Scope 2 market-based example |
| `estimates.html` | 6,000 | MWh | worked-example input | 10,000 MWh; 0.40 kgCO2e/kWh grid; 6,000 MWh PPA; 0.55 kgCO2e/kWh residual mix Scope 2 market-based example |
| `estimates.html` | 0.55 | kgCO2e | worked-example input | 10,000 MWh; 0.40 kgCO2e/kWh grid; 6,000 MWh PPA; 0.55 kgCO2e/kWh residual mix Scope 2 market-based example |
| `estimates.html` | 0.17 | kgCO2e | worked-example input | 0.17 kgCO2e/km average car; 0.15 tCO2e/t waste; 0.5 tCO2e/t e-waste; 1.5% refrigerant leakage Calculation recipes |
| `estimates.html` | 0.15 | tCO2e | worked-example input | 0.17 kgCO2e/km average car; 0.15 tCO2e/t waste; 0.5 tCO2e/t e-waste; 1.5% refrigerant leakage Calculation recipes |
| `estimates.html` | 1.5 |   | worked-example input | 0.17 kgCO2e/km average car; 0.15 tCO2e/t waste; 0.5 tCO2e/t e-waste; 1.5% refrigerant leakage Calculation recipes |
| `index.html` | 28 |   | build count | The corpus contains 28 indexed documents and 339 retrieval chunks; all 88 bibliography entries are cited in the text. |
| `index.html` | 339 |   | build count | The corpus contains 28 indexed documents and 339 retrieval chunks; all 88 bibliography entries are cited in the text. |
| `index.html` | 88 |   | build count | The corpus contains 28 indexed documents and 339 retrieval chunks; all 88 bibliography entries are cited in the text. |
| `method.html` | 138 |   | build count | The sources verification register is documented at docs/sources/verification.md, which contains a table of 138 source cards with verdicts, hash status, and verification reasons. |
| `numbers-bib.html` | 0 |   | build summary | 2 rows: 0 match the source, 0 differ, 2 cannot be verified. |
| `numbers-bib.html` | 0 |   | build summary | 2 rows: 0 match the source, 0 differ, 2 cannot be verified. |
| `numbers-cat11.html` | 1 |   | build summary | 1 rows: 1 match the source, 0 differ, 0 cannot be verified. |
| `numbers-cat11.html` | 1 |   | build summary | 1 rows: 1 match the source, 0 differ, 0 cannot be verified. |
| `numbers-cat11.html` | 0 |   | build summary | 1 rows: 1 match the source, 0 differ, 0 cannot be verified. |
| `numbers-cat11.html` | 0 |   | build summary | 1 rows: 1 match the source, 0 differ, 0 cannot be verified. |
| `numbers-cat2.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-cat2.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-cat2.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-cat2.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-coverage.html` | 6 |   | build summary | 6 covered out of 10 with figures (4 partial, 0 with no ledger), and 19 documents of method or context with no unit-bearing quantity at all. |
| `numbers-coverage.html` | 10 |   | build summary | 6 covered out of 10 with figures (4 partial, 0 with no ledger), and 19 documents of method or context with no unit-bearing quantity at all. |
| `numbers-coverage.html` | 4 |   | build summary | 6 covered out of 10 with figures (4 partial, 0 with no ledger), and 19 documents of method or context with no unit-bearing quantity at all. |
| `numbers-coverage.html` | 0 |   | build summary | 6 covered out of 10 with figures (4 partial, 0 with no ledger), and 19 documents of method or context with no unit-bearing quantity at all. |
| `numbers-coverage.html` | 19 |   | build summary | 6 covered out of 10 with figures (4 partial, 0 with no ledger), and 19 documents of method or context with no unit-bearing quantity at all. |
| `numbers-coverage.html` | 125 |   | build summary | Across the corpus the scanner finds 125 unit-bearing quantities, 120 of them checked, 5 with no source that settles them, and 0 that stand on an example of our own and on nothing else. |
| `numbers-coverage.html` | 120 |   | build summary | Across the corpus the scanner finds 125 unit-bearing quantities, 120 of them checked, 5 with no source that settles them, and 0 that stand on an example of our own and on nothing else. |
| `numbers-coverage.html` | 5 |   | build summary | Across the corpus the scanner finds 125 unit-bearing quantities, 120 of them checked, 5 with no source that settles them, and 0 that stand on an example of our own and on nothing else. |
| `numbers-coverage.html` | 0 |   | build summary | Across the corpus the scanner finds 125 unit-bearing quantities, 120 of them checked, 5 with no source that settles them, and 0 that stand on an example of our own and on nothing else. |
| `numbers-coverage.html` | 10 |   | build summary | These 10 documents carry unit-bearing quantities, so a ledger can check them. |
| `numbers-coverage.html` | 6 |   | build summary | 6 are covered and 4 are partial. |
| `numbers-coverage.html` | 4 |   | build summary | 6 are covered and 4 are partial. |
| `numbers-coverage.html` | 0 |   | build count | corpus/04-emission-factors.md 11 11 0 0 — covered |
| `numbers-coverage.html` | 0 |   | build count | corpus/04-emission-factors.md 11 11 0 0 — covered |
| `numbers-coverage.html` | 3 |   | build count | corpus/07-cat3-fuel-energy-related.md 3 3 0 0 — covered |
| `numbers-coverage.html` | 3 |   | build count | corpus/07-cat3-fuel-energy-related.md 3 3 0 0 — covered |
| `numbers-coverage.html` | 0 |   | build count | corpus/07-cat3-fuel-energy-related.md 3 3 0 0 — covered |
| `numbers-coverage.html` | 0 |   | build count | corpus/07-cat3-fuel-energy-related.md 3 3 0 0 — covered |
| `numbers-coverage.html` | 1 |   | build count | corpus/10-cat11-use-of-sold-products.md 1 1 0 0 — covered |
| `numbers-coverage.html` | 1 |   | build count | corpus/10-cat11-use-of-sold-products.md 1 1 0 0 — covered |
| `numbers-coverage.html` | 0 |   | build count | corpus/10-cat11-use-of-sold-products.md 1 1 0 0 — covered |
| `numbers-coverage.html` | 0 |   | build count | corpus/10-cat11-use-of-sold-products.md 1 1 0 0 — covered |
| `numbers-coverage.html` | 1 |   | build count | corpus/12-network-energy-efficiency.md 2 1 1 0 unread source partial |
| `numbers-coverage.html` | 1 |   | build count | corpus/12-network-energy-efficiency.md 2 1 1 0 unread source partial |
| `numbers-coverage.html` | 0 |   | build count | corpus/12-network-energy-efficiency.md 2 1 1 0 unread source partial |
| `numbers-coverage.html` | 1 |   | build count | corpus/13-renewables-self-generation.md 1 1 0 0 — covered |
| `numbers-coverage.html` | 1 |   | build count | corpus/13-renewables-self-generation.md 1 1 0 0 — covered |
| `numbers-coverage.html` | 0 |   | build count | corpus/13-renewables-self-generation.md 1 1 0 0 — covered |
| `numbers-coverage.html` | 0 |   | build count | corpus/13-renewables-self-generation.md 1 1 0 0 — covered |
| `numbers-coverage.html` | 13 |   | build count | corpus/20-calculation-recipes.md 13 13 0 0 — covered |
| `numbers-coverage.html` | 13 |   | build count | corpus/20-calculation-recipes.md 13 13 0 0 — covered |
| `numbers-coverage.html` | 0 |   | build count | corpus/20-calculation-recipes.md 13 13 0 0 — covered |
| `numbers-coverage.html` | 0 |   | build count | corpus/20-calculation-recipes.md 13 13 0 0 — covered |
| `numbers-coverage.html` | 3 |   | build count | corpus/24-data-centres-ai-demand.md 3 3 0 0 — covered |
| `numbers-coverage.html` | 3 |   | build count | corpus/24-data-centres-ai-demand.md 3 3 0 0 — covered |
| `numbers-coverage.html` | 0 |   | build count | corpus/24-data-centres-ai-demand.md 3 3 0 0 — covered |
| `numbers-coverage.html` | 0 |   | build count | corpus/24-data-centres-ai-demand.md 3 3 0 0 — covered |
| `numbers-coverage.html` | 0 |   | build count | corpus/reference/bibliography.md 2 0 2 0 unread source partial |
| `numbers-coverage.html` | 0 |   | build count | corpus/reference/bibliography.md 2 0 2 0 unread source partial |
| `numbers-coverage.html` | 62 |   | build count | corpus/reference/company-data-cards.md 62 61 1 0 unread source partial |
| `numbers-coverage.html` | 61 |   | build count | corpus/reference/company-data-cards.md 62 61 1 0 unread source partial |
| `numbers-coverage.html` | 1 |   | build count | corpus/reference/company-data-cards.md 62 61 1 0 unread source partial |
| `numbers-coverage.html` | 0 |   | build count | corpus/reference/company-data-cards.md 62 61 1 0 unread source partial |
| `numbers-coverage.html` | 27 |   | build count | corpus/reference/verification.md 27 26 1 0 unread source partial |
| `numbers-coverage.html` | 26 |   | build count | corpus/reference/verification.md 27 26 1 0 unread source partial |
| `numbers-coverage.html` | 1 |   | build count | corpus/reference/verification.md 27 26 1 0 unread source partial |
| `numbers-coverage.html` | 0 |   | build count | corpus/reference/verification.md 27 26 1 0 unread source partial |
| `numbers-coverage.html` | 19 |   | build count | These 19 documents carry no unit-bearing quantity and print no operator total for 2025, so no ledger can check them and they are not part of the coverage figure above. |
| `numbers-coverage.html` | 3 |   | category ordinal | corpus/01-scopes-boundaries-consolidation.md Method (boundaries) No Definitions of Scopes 1 to 3 and consolidation approaches; no company figure. |
| `numbers-dn09.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-dn09.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-dn09.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-dn09.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-e1-1.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-e1-1.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-e1-1.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-e1-1.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-en21.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-en21.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-en21.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-en21.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-es22.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-es22.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-es22.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-es22.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-in11.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-in11.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-in11.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-in11.html` | 0 |   | build summary | 0 rows: 0 match the source, 0 differ, 0 cannot be verified. |
| `numbers-scope3.html` | 23 |   | build summary | 23 rows: 23 match the source, 0 differ, 0 cannot be verified. |
| `numbers-scope3.html` | 23 |   | build summary | 23 rows: 23 match the source, 0 differ, 0 cannot be verified. |
| `numbers-scope3.html` | 0 |   | build summary | 23 rows: 23 match the source, 0 differ, 0 cannot be verified. |
| `numbers-scope3.html` | 0 |   | build summary | 23 rows: 23 match the source, 0 differ, 0 cannot be verified. |
| `numbers-scope3.html` | 18 |   | build summary | 18 rows name a worksheet cell; the rest are arithmetic on the factors above them, or an input the chapter marks illustrative. |
| `numbers.html` | 40 |   | build count | The evidence file is a workbook of 40 worksheets, so the locator is a worksheet and a cell rather than a page number. |
| `rows.html` | 163 |   | build count | 163 rows, one per ledger row of the eighteen number pages; 75 published rows carry a value on a page. |
| `rows.html` | 75 |   | build count | 163 rows, one per ledger row of the eighteen number pages; 75 published rows carry a value on a page. |
| `substitutions.html` | 3 |   | build summary | 3 figures have a published value beside them: 2 in the workbook and 1 in a registered report. |
| `substitutions.html` | 1 |   | build summary | 3 figures have a published value beside them: 2 in the workbook and 1 in a registered report. |
| `verification.html` | 40 |   | quoted earlier claim | NGMN cooling Removed the statement that cooling can be up to 40% of RAN energy; the cited report contains no such share. |
| `verification.html` | 8 |   | category ordinal | TIM 2023 covers categories 1, 2 and 11 on the pre-NetCo perimeter; 2024 is the 2025-report restatement to 13 categories; 2025 covers 13 categories and excludes 8 and 10. |
| `verification.html` | 10 |   | category ordinal | TIM 2023 covers categories 1, 2 and 11 on the pre-NetCo perimeter; 2024 is the 2025-report restatement to 13 categories; 2025 covers 13 categories and excludes 8 and 10. |

## Registered prose

Two prose numbers carry a document and a page in the site's normal form, so each is registered for its own page. The entry is page-scoped on purpose: the register matches by value and unit, and a global row for a share as common as 37% would mark twelve unrelated occurrences as covered.

| Page | Number | Unit | Document and page | What the page prints |
|---|---:|---|---|---|
| `numbers-cat1.html` | 37 | % | GSMA-MNZ-2026, printed p. 33 (PDF p. 35) | Category 1 share of operators' Scope 3 emissions, Mobile Net Zero 2026, printed p. 33 (PDF p. 35): "with Category 1 accounting for 37% and Category 2 for 15%." |
| `numbers-coverage.html` | 29.5 | MtCO2e | ADEME-ARCEP, printed p. 4 (PDF p. 4) | Carbon footprint of digital technology in France in 2022, 2025 update, p. 4: "or 29.5 Mt CO2eq". |

## Declared structural

Two numbers need no source because of what they are, not because of what they say. The owner ruled on 2026-12-11 that a number that is a definition or a structural part of a formula needs no source. Each is marked on its page with the note the site uses for such remarks, and each is declared here, so a census no longer asks for a source and counts it as declared:

| Page | Number | Unit | Kind | Declaration |
|---|---:|---|---|---|
| `numbers-in11.html` | 30 | % | formula value | The joint-venture stake is carried in the formula of the worked example, not in a row of its own, so it needs no source. |
| `numbers-renewables.html` | 1 | MWh | definition | The instruments table defines a certificate as one megawatt-hour; a definition needs no source. |

Neither page prints the digits today: each writes the value in words, so the rule matches no number token in this run and the count is 0.

## Removed for want of a source

A number that says something about the world needs a source, or it leaves the site. The owner ruled on 2026-12-11 that the sentence goes, not only the number. One sentence was removed:

| Page | Sentence removed | What was searched | What answered |
|---|---|---|---|
| `glossary.html` | The RAN accounts for most of a mobile network's energy use. | The Ericsson card sources/ericsson/ericsson-ran.md and the two addresses it records; the Wayback index (CDX query); a web search; and the held text extracts in .verify/text. | The card's PDF answered HTTP 403 and the article page answered HTTP 403 on 2026-12-11; the Wayback index returned no snapshot; no held document prints a RAN share of network energy. The sentence was removed from corpus/reference/glossary.md, its citation stays with the definition, and the page was rebuilt. |

## Orphans

None.

## Per page

| Page | Register | Text | Shapes | Orphans |
|---|---:|---:|---:|---:|
| `about.html` | 1 | 11 | 0 | 0 |
| `bibliography.html` | 10 | 36 | 2 | 0 |
| `corpus.html` | 13 | 16 | 38 | 0 |
| `data.html` | 0 | 2 | 6 | 0 |
| `estimates.html` | 20 | 93 | 25 | 0 |
| `findings.html` | 11 | 64 | 0 | 0 |
| `glossary.html` | 3 | 11 | 0 | 0 |
| `index.html` | 4 | 27 | 3 | 0 |
| `method.html` | 0 | 5 | 1 | 0 |
| `numbers-bib.html` | 19 | 16 | 2 | 0 |
| `numbers-cat1.html` | 1 | 4 | 0 | 0 |
| `numbers-cat11.html` | 4 | 7 | 4 | 0 |
| `numbers-cat2.html` | 0 | 0 | 4 | 0 |
| `numbers-cat3.html` | 6 | 5 | 0 | 0 |
| `numbers-company-cards.html` | 169 | 102 | 0 | 0 |
| `numbers-coverage.html` | 6 | 5 | 49 | 0 |
| `numbers-data-centres.html` | 10 | 5 | 0 | 0 |
| `numbers-dn09.html` | 0 | 0 | 4 | 0 |
| `numbers-e1-1.html` | 0 | 0 | 4 | 0 |
| `numbers-en21.html` | 0 | 0 | 4 | 0 |
| `numbers-es22.html` | 0 | 0 | 4 | 0 |
| `numbers-in11.html` | 0 | 0 | 4 | 0 |
| `numbers-net12.html` | 21 | 45 | 0 | 0 |
| `numbers-recipes.html` | 65 | 45 | 0 | 0 |
| `numbers-renewables.html` | 3 | 4 | 0 | 0 |
| `numbers-scope3.html` | 83 | 49 | 5 | 0 |
| `numbers-verification.html` | 88 | 41 | 0 | 0 |
| `numbers.html` | 41 | 28 | 1 | 0 |
| `rows.html` | 120 | 26 | 2 | 0 |
| `sources.html` | 1 | 33 | 0 | 0 |
| `substitutions.html` | 18 | 5 | 2 | 0 |
| `verification.html` | 44 | 134 | 3 | 0 |
