# telecom-scope3-transition

LLM-ready research corpus for Scope 3 measurement methods and transition plans to decarbonize telecom value chains. Covers upstream and downstream emissions, purchased goods and services, capital goods and equipment, asset energy efficiency, renewables (including self-generation), and circular practices to cut waste and recover resources.

## Purpose

This repository is a structured knowledge base of 28 indexed documents and a supporting bibliography, not a report. It is written to be read by people and retrieved by large language models (LLMs): every document is self-contained, uses one citation scheme, and carries machine-readable frontmatter.

It answers three practical questions:

1. How are telecom value-chain emissions measured, category by category?
2. Which methods and data sources are defensible, and where do they fail?
3. How does a measurement baseline become a transition plan with targets, levers, financing and governance?

## Human-readable site

A static site is in [`docs/`](docs/index.html). It provides a summary of findings, the verification register, the estimate inventory, the method note, an index of the corpus, the machine-readable data contract, the gaps register, citation guidance, generated bibliography and glossary pages, and a client-side search by category, telecom segment and company with URL-addressable filters and a coverage matrix. The site is plain HTML, CSS and vanilla JavaScript; no build step is required.

For GitHub Pages, set **Settings → Pages → Source** to **GitHub Actions**. The workflow uploads `docs/` as the Pages artifact and publishes it with `actions/deploy-pages`, so Pages does not serve the folder straight from `main`. A root [`index.html`](index.html) redirects to `docs/` when the repository root is opened with a static file server instead.

## Who this is for

- Sustainability and climate teams at mobile, fixed and converged operators.
- Tower companies, equipment vendors, device OEMs, distributors and recyclers in the telecom value chain.
- Analysts, investors, auditors and regulators reviewing telecom climate claims.
- LLM and RAG (retrieval-augmented generation) builders who need clean, cited source material.

## Corpus map

| Document | Topic | Main Scope 3 categories |
|---|---|---|
| [Telecom value chain](corpus/00-telecom-value-chain.md) | Actors, emission hotspots and materiality profile | All |
| [Scopes, boundaries and consolidation](corpus/01-scopes-boundaries-consolidation.md) | Organizational and operational boundaries; towers, sharing, leases | All |
| [Scope 3 categories](corpus/02-scope3-categories.md) | The 15 categories, minimum boundaries and telecom relevance | 1-15 |
| [Data quality and uncertainty](corpus/03-data-quality-uncertainty.md) | Data quality indicators, primary vs secondary data, uncertainty | All |
| [Emission factors](corpus/04-emission-factors.md) | Factor hierarchies, sources, matching rules and common errors | 1-7, 11 |
| [Category 1: purchased goods and services](corpus/05-cat1-purchased-goods-services.md) | Network equipment, CPE, devices, services and outsourcing | 1 |
| [Category 2: capital goods](corpus/06-cat2-capital-goods.md) | Network rollout, fibre, data centres and infrastructure | 2 |
| [Category 3: fuel- and energy-related activities](corpus/07-cat3-fuel-energy-related.md) | Well-to-tank, transmission and distribution losses | 3 |
| [Other upstream categories](corpus/08-other-upstream.md) | Transport, waste, business travel, commuting, leased assets | 4-8 |
| [Downstream categories other than use](corpus/09-downstream-non-use.md) | Downstream transport, processing, end-of-life, leased assets, franchises | 9, 10, 12-14 |
| [Category 11: use of sold products](corpus/10-cat11-use-of-sold-products.md) | Devices, customer premises equipment and services | 11 |
| [Category 15: investments](corpus/11-cat15-investments.md) | Joint ventures, associates, infrastructure funds and financed emissions | 15 |
| [Network energy efficiency](corpus/12-network-energy-efficiency.md) | RAN, data centres, energy intensity metrics and levers | 2, 3, 11 |
| [Renewables and self-generation](corpus/13-renewables-self-generation.md) | PPAs, certificates, on-site generation and Scope 2 accounting | 1-3 |
| [Circular economy](corpus/14-circular-economy.md) | Take-back, refurbishment, reuse, recycling and lifetime extension | 1, 2, 5, 12 |
| [Supplier engagement](corpus/15-supplier-engagement.md) | Data requests, product carbon footprints and engagement targets | 1-2 |
| [Target setting with the SBTi](corpus/16-target-setting-sbti.md) | SBTi criteria V1.3.1 and V2.0, coverage and pathways | All |
| [Transition plan frameworks](corpus/17-transition-plan-frameworks.md) | TPT, IFRS S2 and disclosure expectations | All |
| [Transition plan components](corpus/18-transition-plan-components.md) | Levers, capex, governance, engagement and adaptation | All |
| [Measurement workflow](corpus/19-measurement-workflow.md) | Annual inventory cycle, roles, controls and assurance | All |
| [Calculation recipes](corpus/20-calculation-recipes.md) | Step-by-step formulas with worked, clearly labelled examples | 1-8, 11, 12, 15 |
| [Enablement and avoided emissions](corpus/21-enablement-avoided-emissions.md) | Enabling effects, baselines, rebound and separate reporting | Outside the inventory |
| [CSRD/ESRS (2026)](corpus/22-csrd-esrs-2026.md) | E1-6 targets, E1-8 gross emissions, value-chain cap, assurance and phase-in | 1-3, 11, 15 |
| [ESRS E1-1 transition plan](corpus/23-esrs-e1-1-transition-plan.md) | Transition plan disclosure: ambition, levers, capex, governance, locked-in emissions and progress | 1-3, 11, 15 |
| [Data centres and AI demand](corpus/24-data-centres-ai-demand.md) | Scope 3 boundary, PUE, embodied emissions, cloud allocation and AI reporting | 1-3, 11 |
| [Glossary](corpus/reference/glossary.md) | Terms and acronyms | - |
| [Bibliography](corpus/reference/bibliography.md) | All 87 cited sources with identifiers and links | - |
| [Verification register](corpus/reference/verification.md) | Corrections, verified figures and the estimate inventory | - |
| [Sources verification](docs/sources/verification.md) | 136 source cards with card state, verdict and file | - |
| [Company data cards](corpus/reference/company-data-cards.md) | Deutsche Telekom, Vodafone, Telefónica, Orange, BT, TIM, AT&T, Verizon, T-Mobile US, Cellnex and Equinix: Scope 3 2023-2025, perimeter, method, sources and GSMA comparison | All |

## Verification

Version 0.6 checks the corpus's quantitative claims against primary sources and records the limits where a primary document could not be retrieved. The register is [`corpus/reference/verification.md`](corpus/reference/verification.md). It records:

- thirty-three corrections, each with the source and locator that justify it;
- the verified figures, with the locator used in the text;
- the numbers that remain modelled, derived, illustrative or rule-based, and why.

Every citation now carries a page, section, table, box or criterion locator. The build script rejects a citation that has only a key. The bibliography contains 87 entries, and every entry is cited in the corpus.

## How to use this corpus with an LLM

The corpus is designed for retrieval-augmented generation (RAG). Four entry points work well:

1. **Whole-corpus ingest.** Load `dist/corpus.jsonl`, one JSON object per chunk. Each document begins with a summary chunk. Every chunk carries a stable `doc_id`, a stable `section_id`, a compatibility `chunk_id`, a `content_sha256`, a structured `citations` array, a `has_source_heading` flag that is false on the synthetic summary chunk, and the document's `summary` and `questions`. The positional `chunk_id` (`DOC-ID#NN`) can change when a section is inserted or removed; to retrieve an excerpt later, record the corpus version, the `doc_id` and the `section_id`, and optionally the content hash.
2. **Document routing.** Load `dist/routing.json` and select a document from its summary and questions before loading the document's chunks. `index.md` remains the human-readable version of the same routing map.
3. **Question answering.** Retrieve the top chunks by embedding similarity, then require the model to cite source keys exactly as written, with a locator (for example `[GHGP-S3, §5.4]`). The chunk's `citations` array separates the key from the locator, so a client does not have to parse the bracket. `dist/bibliography.json` resolves every key to its reference, publication year, bibliography section and URL, so a consumer that loads only the corpus does not need the repository.
4. **Correction-aware answers.** Load `dist/corrections.json` before answering a question about a changed figure. The export records the original text, the correction, the release and the source locator, and it lets a client avoid repeating a superseded number.

Recommended prompt constraint:

> Answer only from the retrieved sections. Keep the distinction between Scope 1, 2 and 3. State the method tier used (supplier-specific, average-data, spend-based or hybrid). If the corpus does not establish a number, say so instead of estimating.

## Conventions

- **Units.** Emissions are in metric tonnes of carbon dioxide equivalent (`tCO2e`) unless a section states otherwise; intensities use `kgCO2e` per functional unit. Energy is in `kWh`, `MWh`, `GWh` or `TWh`; data volumes in `GB`, `TB` or `PB`.
- **GWP basis.** Figures are quoted as published. When building an inventory, use one consistent IPCC Assessment Report set (AR5 or AR6) and disclose it; do not mix sets across years.
- **Scope terminology.** Scope 1 covers direct emissions from owned or controlled sources; Scope 2 covers purchased electricity, heat, steam and cooling; Scope 3 covers all other value-chain emissions, split into the 15 GHG Protocol categories.
- **Citations.** Square-bracket keys with a locator, such as `[GHGP-S3, §5.4]`, refer to entries in the [bibliography](corpus/reference/bibliography.md). The locator is a printed page, section, table, box, criterion or worksheet. A citation without a locator fails the build. Sources are primary standards, sector guidance, peer-reviewed studies or company disclosures, in that order of preference.
- **Bibliography years.** Every bibliography entry states its publication year in a `Published: YYYY.` line under its heading. That line is the only source of `source_year`; an entry with a missing, repeated or malformed line fails the table export. Where an entry describes an update, the line records the edition the corpus cites.
- **Illustrative numbers.** Worked examples use round, explicitly labelled illustrative inputs. They show the arithmetic, not a benchmark.
- **Dates.** "Current" means the state of the source on the corpus review date, 2026-12-05.

## Machine-readable frontmatter

Every document starts with a block like:

```yaml
---
id: S3-TEL-05
title: "Scope 3 Category 1: purchased goods and services"
level: applied
scope3_categories: [1]
telecom_segments: [mobile network operator, fixed network operator, equipment vendor]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [GHGP-S3, ITU-SUP57, GSMA-MNZ-2026]
last_reviewed: 2026-12-04
status: v0.6
part: categories
order: 1
summary: "Covers Category 1 purchased goods and services: network equipment, services, cloud, devices and the methods used to estimate their cradle-to-gate emissions."
questions: ["What belongs in Category 1 for a telecom?", "How should purchased cloud and data-centre services be treated?", "When should a supplier-specific factor replace a spend-based estimate?"]
---
```

`id` is unique and stable within a release. `level` is one of `foundational`, `applied` or `reference`. `part` and `order` place the document in the editorial sequence. `summary` and `questions` give a retrieval system a document-level orientation before it loads any chunk. `status` is `v0.6` for this release. The build script validates these fields, the citation keys and the uniqueness of the editorial order. The v0.5 renumbering changed two identifiers; `dist/manifest.json` records the old-to-new map under `aliases` so a v0.4 client can migrate without guessing.

## Build and validate

The corpus is plain Markdown, so no build is required to read it. To regenerate the retrieval artefacts:

```bash
python3 tools/build_corpus.py
python3 tools/export_tables.py
```

This validates frontmatter, citation keys, locators, editorial order and bibliography coverage, then writes `dist/corpus.jsonl` (one JSON object per chunk), `dist/bibliography.json` (citation keys mapped to their references), `dist/manifest.json` (document inventory with checksums), `dist/routing.json` (document-level routing) and `dist/corpus.md` (the single-file corpus). It fails if a bibliography entry is never cited, if an editorial `part`/`order` pair is duplicated, or if the document, chunk or bibliography counts in `README.md`, `docs/index.html`, `docs/corpus.html`, `index.md`, `corpus/reference/bibliography.md` or `corpus/reference/verification.md` disagree with the corpus. In check mode it compares all five outputs with what a build would write, so a stale build fails; the manifest's `generated_at` timestamp records the build time and is not compared.

The table exporter covers the 12 quantitative tables in the verification register (sections 3.1-3.8 and 4.1-4.4) and the eleven company data cards. The card tables are normalised into one 33-row table, one row per company and year, with `company`, `scope3_tco2e`, `scope3_share_pct`, `scope1_2_tco2e`, `scope2_location_tco2e`, `scope2_location_reported`, `total_tco2e`, `scope2_basis`, perimeter, method, source and page. The company cards carry a Scope 2 location column: a value only where the cited source prints one, `n.d.` when the cited source prints no location-based figure, and `n.v.` when the cited edition could not be retrieved; never an estimate, a sum of regional cells or a figure derived from the market-based number. Vodafone's values are converted from MtCO2e to tCO2e; the reported value remains in `reported_scope3`. The export contains 162 rows across 13 tables. It writes `dist/tables.csv`, one row per value or company-year observation, and `dist/tables.json`, nested by table. Both carry the year, perimeter, method, source and page fields; the CSV also keeps the original row as JSON in `cells_json`. `year` is the data year or target year stated in or for the row, or the table default; `year_basis` records whether that year is a data year (`data`), a target year (`target`), a rule or standard year (`rule`) or the table default (`default`). `source_year` is the publication year stated in the entry's `Published: YYYY.` line. When a row cites more than one source, it is the year of the first key, the primary reference for that row. `page` is blank when the source uses a section, table, box, criterion or worksheet instead of a printed page: the full reference remains in `locator`. For derived and illustrative rows, `source` is `derived` or `illustrative` and `locator` points to the corpus document. `tables.json` also has a top-level `scope` block listing the included tables and the excluded tables with the reason for each exclusion. `dist/tables.sha256` contains the SHA-256 checksums of the CSV, the JSON and the three source files. Verify them from the repository root with:

```bash
sha256sum -c dist/tables.sha256
```

`dist/tables.schema.json` is a JSON Schema (draft 2020-12) for the JSON export. `dist/tables.json` names it in its top-level `$schema` field and records the contract version in `schema_version` (currently `1.3`). Validate the fields and the match between the JSON and the CSV with:

```bash
python3 tools/check_tables.py
python3 tools/validate_corpus_exports.py
python3 tools/check_site_structure.py
python3 tools/lint_citations.py
python3 -m unittest discover -s tests
node --test "tests/**/*.js"
```

The checks need no third-party package. `python3 tools/lint_citations.py` reads the Markdown sources, the site pages, the single-file corpus and the JSON exports, reports the file and line of a citation that names a key the bibliography does not have or a number outside the register, and reports a bibliography key that nothing cites. The Node command uses the quoted glob `tests/**/*.js`, which the Node test runner expands recursively; the quotes stop the shell from expanding it first, and the pattern also matches files directly under `tests/`. The Node test loads the published v0.6 chunks and the same source-URL helper used by `docs/search.html`, then checks that synthetic Summary chunks omit `#summary` and the real company-cards Summary keeps it. `test_company_card_arithmetic.py` recomputes the 33 Scope 3 shares from the card tables, checks the summary and comparison Scope 3 columns against those rows, and checks every published category percentage, including the comparison bullets, against the absolute source values in `tests/fixtures/company_card_sources.json`. `test_target_table.py` validates the target table's source and year fields, recomputes TIM's −3.4% total reduction from the 2026 plan's 2,223.5/2,302.8 ktCO2e values, and checks that the plan perimeter excludes Sparkle and is not mixed with the annual-report inventory. `test_e1_1_reconciliation.py` recomputes both illustrative tables in the E1-1 document: row projections, subtotals, pro-rata target allocations, residual gaps, perimeter coverage and the removals gap. `test_calculation_recipes.py` recomputes the fourteen worked examples in the calculation-recipes document, including the kilogram-to-tonne conversions, the three totals, the commuting modal split and the unit-conversion factors. `test_table_exports.py` parses every Markdown table in `corpus/`, compares the exported register and company tables cell by cell with `dist/tables.json`, reconciles the three total rows against the component rows declared for them (an undeclared total row fails rather than passing unchecked), and requires every table outside the export to be declared in its scope block, with no table in the verification register or the company cards left to the wildcard alone. The site-structure test builds a temporary fixture with a broken local link, a missing fragment, invalid JSON-LD and duplicate IDs, then asserts the checker's exit status and messages. The table check validates every field against the schema, rejects any schema keyword the validator does not enforce, so a misspelt keyword cannot disable a rule silently, and then confirms that the CSV header, row order, row counts, per-row values and recorded SHA-256 checksum agree with the JSON. The corpus check applies the same standard-library validator to `corpus.jsonl`, `manifest.json`, `routing.json` and `bibliography.json` against the definitions in `dist/corpus.schema.json`, and checks the cross-export counts.

The site publishes a versioned snapshot of twelve export files under `docs/dist/v0.6/`, so a cited URL keeps working after a later corpus release. The snapshot is committed; a new version adds a new `docs/dist/vX.Y/` directory and leaves the old one in place. The Pages workflow checks that the current snapshot's generated files match `dist/` byte for byte before deploying. It also extracts the export URLs from the JSON-LD block in `docs/corpus.html` and from `docs/llms.txt` and requires each list to equal the snapshot's file set, so a removed JSON-LD entry cannot hide behind a visible link. To refresh the v0.6 snapshot locally:

```bash
python3 tools/build_corpus.py
python3 tools/build_corrections.py
python3 tools/export_tables.py
python3 tools/build_reference_pages.py
mkdir -p docs/dist/v0.6
cp dist/corpus.jsonl dist/manifest.json dist/routing.json dist/bibliography.json dist/corrections.json dist/corpus.md dist/tables.csv dist/tables.json dist/tables.schema.json dist/tables.sha256 dist/corpus.schema.json docs/dist/v0.6/
cp dist/corpus.md docs/llms-full.txt
cd docs/dist/v0.6 && find . -maxdepth 1 -type f ! -name checksums.sha256 -printf '%f\n' | sort | xargs sha256sum | sed 's#  #  docs/dist/v0.6/#' > checksums.sha256
```

Use `--check` on the generators in continuous integration (CI) to validate without writing, then run the corpus-schema check, the table check, the site structure check and the site export check. `tables.sha256` and `checksums.sha256` are deterministic, so a stale export or a changed source file fails the check. The workflow compares the eleven generated files with `dist/` byte for byte, checks `docs/llms-full.txt` against `dist/corpus.md`, and verifies the snapshot's own `checksums.sha256`; a snapshot that diverges from the build fails the run. The workflow has five jobs. `validate` runs the corpus, export, table, reference-page, site-structure and snapshot checks listed above; `test-python` and `test-node` run the two suites, and those three jobs run in parallel. `build` needs all three, checks out the repository, configures Pages and uploads `docs/` as the `github-pages` artifact; `deploy` needs `build` and publishes that artifact with `actions/deploy-pages` in the `github-pages` environment, so the upload and the publication never share a job and the artifact exists before the deployment looks for it. Artifacts belong to the run and not to the attempt, so `build` deletes any `github-pages` artifact already present in the run before uploading: that step needs `actions: write`, which only `build` declares, and it leaves a single artifact when the failed jobs are re-run. `deploy` holds `pages: write` and `id-token: write`; the three check jobs and `build` read the repository and nothing else. Pull requests run the three check jobs without uploading or publishing, and deployment runs only for pushes to `main` and manual dispatches. `python3 tools/validate_corpus_exports.py` validates `corpus.jsonl`, `manifest.json`, `routing.json` and `bibliography.json` against `dist/corpus.schema.json` with the standard-library validator, so the machine contract is enforced rather than merely described. `python3 tools/check_site_structure.py` parses every page under `docs/` and fails on a broken local link or `#fragment`, invalid JSON-LD, or a duplicate or empty HTML `id`. `python3 tools/check_site_exports.py` parses the JSON-LD block and the Markdown links in `llms.txt`, compares each list with the files in `docs/dist/<version>/`, and fails on a missing, extra or duplicate entry. `python3 tools/check_bibliography_access.py` reads every entry of `corpus/reference/bibliography.md`, resolves each cited key to the card that declares it, and fails when a cited key has an `unreachable`, `wrong-endpoint`, `no-file` or `no-url` card, or no card at all, and the entry names no access condition; it also fails on a stale condition beside a card that already has evidence. `python3 tools/check_numbers.py` answers the question after that one: is the figure in the corpus the figure in the document? The evidence is a ledger under `docs/numbers/`, one row per quantity with the value, the page or worksheet cell, the unit and the card; the tool fails when a quantity of the chapter has no row, when a row quotes a sentence the chapter does not contain, when a `matches` row disagrees with its source value or its own formula, or when a cell read from the evidence file disagrees with the row. It writes `docs/numbers.html` from the ledger, and `--check` fails when the committed page and the ledger drift apart. `docs/numbers/emission-factors.json` covers S3-TEL-04: 18 rows, 14 matches, 3 differ, 1 not verifiable. The same tool checks a record file: `docs/numbers/scope3-totals.json` covers the five operator Scope 3 totals in `docs/values.json`, one row per record, each resting on the printed line quoted from the page of the report in `docs/numbers/scope3-totals.evidence.json`; the tool fails when a record has no row, when the quoted line is not in the recorded page text, or when that page text comes from a file whose hash is not the one the card declares. Five rows, all matching. `docs/numbers/renewables.json` covers S3-TEL-13 (12 unit-bearing figures): 12 rows, 6 matches, 0 differs, 6 not verifiable, with 1 autonomous figure (54 TWh bought from renewables in 2023, read on page 33 of the GSMA Mobile Net Zero 2025 report), 5 derived and 6 invented. `docs/numbers/data-centres.json` covers S3-TEL-24 (19 unit-bearing figures): 27 rows, 15 matches, 0 differs, 12 not verifiable, with 3 autonomous figures, 12 derived and 12 invented; the two market figures from the IEA report are read on page 63 of the PDF, whose hash is the card's. `docs/numbers/company-data-cards.json` covers the reference document S3-TEL-REF-04, the eleven company cards (64 unit-bearing figures): 72 rows, 27 matches, 4 differs, 41 not verifiable, with 68 autonomous figures, 1 derived and 3 arithmetic rows whose formula carries the addends printed on the page; eight of the eleven reports were not on disk in the pass, so their figures are declared with the reason rather than read. `docs/numbers/verification.json` `docs/numbers/cat3.json` and `docs/numbers/cat1.json` cover the next three documents by the scanner's count, S3-TEL-REF-03, S3-TEL-07 and S3-TEL-05: 46, 10 and 9 rows. Every row that quotes a page names the line of the page text, and `python3 tools/check_numbers.py` fails when that line does not carry the quotation; `require_page_line` makes the line mandatory for a whole ledger. `docs/numbers/cat2.json`, `docs/numbers/cat11.json` and `docs/numbers/net12.json` cover S3-TEL-06, S3-TEL-10 and S3-TEL-12 (7, 10 and 5 rows), and a row can carry a `chain`, one line that gives the cells, the formula, the result and the origin of a difference; the two differing rows of the register use it. `docs/numbers/en21.json`, `docs/numbers/dn09.json` and `docs/numbers/in11.json` cover S3-TEL-21, S3-TEL-09 and S3-TEL-11 (5, 3 and 2 rows), all cases where the chapter invents its inputs and the tool rebuilds the results from the rows the formula names. `docs/numbers/es22.json` and `docs/numbers/bib.json` cover S3-TEL-22 and the bibliography (3 and 2 rows). The coverage page gives, next to the verdict, the reason a document is not covered (`invented factors`, `unread source`, `no row` or `mixed`) and the number of its quantities that only an invented row carries. The scanner reads a rate with a short denominator (`/km`, `/L`, `/t`, `/t-km`, `/passenger-km`, `/EUR`) as the same quantity the ledger records, so one figure written two ways is one quantity and not two. Two figures of the register differ from the DESNZ 2026 workbook: the consumed electricity factor is 0.14396 where the two cells sum to 0.14395, and the average-car factor 0.16591 is absent, the 2026 value being 0.17265. `docs/numbers-coverage.html` is the single table of the whole corpus: one row per document, with the quantity count, the number checked, the number no source settles and the chapter verdict. It is built by `tools/check_numbers.py --coverage` from `docs/numbers/ledgers.json`, so a document with figures and no ledger shows the verdict `none`, and a document with no unit-bearing quantity shows `no figures`, instead of staying invisible. The sweep is closed: 17 documents are `partial`, 12 have `no figures`, and none is waiting for a ledger. No chapter is `covered` yet: every ledger so far holds at least one unsourced figure. `docs/numbers/esrs-e1-1.json` covers S3-TEL-23, the next chapter by the same count (40 unit-bearing figures): 26 rows, 8 matches, 0 differs, 18 not verifiable. Each row says whether its number is autonomous (read in a source) or derived (calculated by us). A derived row gives its formula in row references, and the tool rebuilds the result from the rows it names, so a changed input breaks the check. `docs/numbers/calculation-recipes.json` covers S3-TEL-20, the chapter with the most unit-bearing figures after S3-TEL-04 by the tool's own scanner: 79 rows, 55 matches, 1 differs, 23 not verifiable. The rows say what each quantity rests on: a workbook cell, a quoted page of a report, a formula, or nothing, when the chapter invents the factor. `docs/substitutions.html` lists every invented figure of the corpus: 23 have a published value (20 cells of the DESNZ workbook and three printed in registered reports), with the fold difference and the example result a substitution would change, and 76 have a reason, split into 57 that no document can state (unit identities and inputs of a hypothetical example) and 19 that are published but not registered. It changes no verdict, and `python3 tools/check_numbers.py --substitutions docs/substitutions.html --check` keeps it from drifting and fails when a figure has neither a value nor a reason.

## Status and limitations

- Version `v0.6`, assembled on 2026-12-04; the quantitative claims were checked against primary sources on 2026-12-03, 2026-12-04 and 2026-12-05. Three GHG Protocol progress updates and the ISO consolidation announcement were added on 2026-12-05. v0.4 added the CSRD/ESRS (2026) document, the E1-6/E1-8 crosswalk, the value-chain cap, assurance and phase-in guidance, and five company data cards. v0.5 added the ESRS E1-1 transition plan document, the editorial renumbering (22 CSRD, 23 E1-1, 24 data centres), summaries and questions in every document, stable section identifiers and content hashes, structured citations, a routing table, a structured correction log, the Data/Gaps/Cite pages, generated bibliography and glossary pages, and a checksummed v0.5 snapshot. v0.6 adds the independent E1-1 and IFRS S2 check, the company-card cross-check with its Scope 2 location column, the expanded site visual layer, the site structure check and a separate v0.6 snapshot; the v0.5 snapshot remains in place.
<!-- source-status:start -->
- The source archive holds 136 cards in 7 domains: 120 with a downloaded and hashed file and 16 metadata-only, covering the operators' transition plans and CDP responses, the tower companies' reports, the network vendors' product declarations, the academic estimates and the sector standards. The verification state of 2026-12-09 records 101 ok, 19 ok-external, 1 ok-page, 9 unreachable, 3 wrong-endpoint and 3 no-file. Of the 87 bibliography keys, 82 rest on a card with evidence, which is 794 of the 811 citation references in `dist/corpus.jsonl`; the ranked list of the remaining 5 and the state of the cycle are in [`sources/cycle-index.md`](sources/cycle-index.md).
<!-- source-status:end -->
- The corpus synthesises public standards and guidance. It is not audited, not legal advice and not a substitute for a verifier's opinion.
- Sector data changes every year. Figures from the GSMA, DESNZ and SBTi are dated in the text; refresh them before using a number in a filing.
- Coverage is global, with European and United Kingdom examples where disclosure rules are most developed.

## Rights and reuse

No licence is granted. All rights reserved. See [LICENSE](LICENSE).
