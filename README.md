# telecom-scope3-transition

LLM-ready research corpus for Scope 3 measurement methods and transition plans to decarbonize telecom value chains. Covers upstream and downstream emissions, purchased goods and services, capital goods and equipment, asset energy efficiency, renewables (including self-generation), and circular practices to cut waste and recover resources.

## Purpose

This repository is a structured knowledge base of 27 documents, not a report. It is written to be read by people and retrieved by large language models (LLMs): every document is self-contained, uses one citation scheme, and carries machine-readable frontmatter.

It answers three practical questions:

1. How are telecom value-chain emissions measured, category by category?
2. Which methods and data sources are defensible, and where do they fail?
3. How does a measurement baseline become a transition plan with targets, levers, financing and governance?

## Human-readable site

A static site is in [`docs/`](docs/index.html). It provides a summary of findings, the verification register, the estimate inventory, the method note, an index of the corpus and a client-side search by category, telecom segment and company with URL-addressable filters and a coverage matrix. The site is plain HTML, CSS and vanilla JavaScript; no build step is required.

For GitHub Pages, set **Settings → Pages → Source** to **Deploy from a branch**, branch `main`, folder `/docs`. A root [`index.html`](index.html) redirects to `docs/` if the repository root is used instead.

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
| [Emission factors](corpus/04-emission-factors.md) | Factor hierarchies, sources, matching rules and common errors | 1-3, 11 |
| [Category 1: purchased goods and services](corpus/05-cat1-purchased-goods-services.md) | Network equipment, CPE, devices, services and outsourcing | 1 |
| [Category 2: capital goods](corpus/06-cat2-capital-goods.md) | Network rollout, fibre, data centres and infrastructure | 2 |
| [Category 3: fuel- and energy-related activities](corpus/07-cat3-fuel-energy-related.md) | Well-to-tank, transmission and distribution losses | 3 |
| [Other upstream categories](corpus/08-other-upstream.md) | Transport, waste, business travel, commuting, leased assets | 4-8 |
| [Downstream categories other than use](corpus/09-downstream-non-use.md) | Downstream transport, processing, end-of-life, leased assets, franchises | 9, 10, 12-14 |
| [Category 11: use of sold products](corpus/10-cat11-use-of-sold-products.md) | Devices, customer premises equipment and services | 11 |
| [Category 15: investments](corpus/11-cat15-investments.md) | Joint ventures, associates, infrastructure funds and financed emissions | 15 |
| [Network energy efficiency](corpus/12-network-energy-efficiency.md) | RAN, data centres, energy intensity metrics and levers | 2, 3, 11 |
| [Renewables and self-generation](corpus/13-renewables-self-generation.md) | PPAs, certificates, on-site generation and Scope 2 accounting | 1-3 |
| [Circular economy](corpus/14-circular-economy.md) | Take-back, refurbishment, reuse, recycling and lifetime extension | 1, 5, 12 |
| [Supplier engagement](corpus/15-supplier-engagement.md) | Data requests, product carbon footprints and engagement targets | 1-2 |
| [Target setting with the SBTi](corpus/16-target-setting-sbti.md) | SBTi criteria V1.3.1 and V2.0, coverage and pathways | All |
| [Transition plan frameworks](corpus/17-transition-plan-frameworks.md) | TPT, IFRS S2 and disclosure expectations | All |
| [Transition plan components](corpus/18-transition-plan-components.md) | Levers, capex, governance, engagement and adaptation | All |
| [Measurement workflow](corpus/19-measurement-workflow.md) | Annual inventory cycle, roles, controls and assurance | All |
| [Calculation recipes](corpus/20-calculation-recipes.md) | Step-by-step formulas with worked, clearly labelled examples | 1-7, 11, 15 |
| [Enablement and avoided emissions](corpus/21-enablement-avoided-emissions.md) | Enabling effects, baselines, rebound and separate reporting | Outside the inventory |
| [Data centres and AI demand](corpus/22-data-centres-ai-demand.md) | Scope 3 boundary, PUE, embodied emissions, cloud allocation and AI reporting | 1-3, 11 |
| [CSRD/ESRS (2026)](corpus/23-csrd-esrs-2026.md) | E1-6 targets, E1-8 gross emissions, value-chain cap, assurance and phase-in | 1-3, 11, 15 |
| [Glossary](corpus/reference/glossary.md) | Terms and acronyms | - |
| [Bibliography](corpus/reference/bibliography.md) | All 77 cited sources with identifiers and links | - |
| [Verification register](corpus/reference/verification.md) | Corrections, verified figures and the estimate inventory | - |
| [Company data cards](corpus/reference/company-data-cards.md) | Deutsche Telekom, Vodafone, Telefónica, Orange, BT, TIM, AT&T, Verizon, T-Mobile US, Cellnex and Equinix: Scope 3 2023-2025, perimeter, method, sources and GSMA comparison | All |

## Verification

Version 0.4 checks the corpus's quantitative claims against primary sources and records the limits where a primary document could not be retrieved. The register is [`corpus/reference/verification.md`](corpus/reference/verification.md). It records:

- thirteen corrections, each with the source and locator that justify it;
- the verified figures, with the locator used in the text;
- the numbers that remain modelled, derived, illustrative or rule-based, and why.

Every citation now carries a page, section, table, box or criterion locator. The build script rejects a citation that has only a key. The bibliography contains 77 entries, and every entry is cited in the corpus.

## How to use this corpus with an LLM

The corpus is designed for retrieval-augmented generation (RAG). Three entry points work well:

1. **Whole-corpus ingest.** Load `dist/corpus.jsonl`, one JSON object per section, with positional `chunk_id`, document metadata, heading path and estimated token count. Chunk ids are numbered in section order within each document (`DOC-ID#NN`). They are valid only for the commit that produced the export, because editing a document can renumber the sections after it. To retrieve an excerpt later, record the commit and the `chunk_id` together.
2. **Document routing.** Give the model `index.md` first and let it select documents by question, then load only those files.
3. **Question answering.** Retrieve the top chunks by embedding similarity, then require the model to cite source keys exactly as written, with a locator (for example `[GHGP-S3, §5.4]`). `dist/bibliography.json` resolves every key to its reference, publication year, bibliography section and URL, so a consumer that loads only the corpus does not need the repository.

Recommended prompt constraint:

> Answer only from the retrieved sections. Keep the distinction between Scope 1, 2 and 3. State the method tier used (supplier-specific, average-data, spend-based or hybrid). If the corpus does not establish a number, say so instead of estimating.

## Conventions

- **Units.** Emissions are in metric tonnes of carbon dioxide equivalent (`tCO2e`) unless a section states otherwise; intensities use `kgCO2e` per functional unit. Energy is in `kWh`, `MWh`, `GWh` or `TWh`; data volumes in `GB`, `TB` or `PB`.
- **GWP basis.** Figures are quoted as published. When building an inventory, use one consistent IPCC Assessment Report set (AR5 or AR6) and disclose it; do not mix sets across years.
- **Scope terminology.** Scope 1 covers direct emissions from owned or controlled sources; Scope 2 covers purchased electricity, heat, steam and cooling; Scope 3 covers all other value-chain emissions, split into the 15 GHG Protocol categories.
- **Citations.** Square-bracket keys with a locator, such as `[GHGP-S3, §5.4]`, refer to entries in the [bibliography](corpus/reference/bibliography.md). The locator is a printed page, section, table, box, criterion or worksheet. A citation without a locator fails the build. Sources are primary standards, sector guidance, peer-reviewed studies or company disclosures, in that order of preference.
- **Bibliography years.** Every bibliography entry states its publication year in a `Published: YYYY.` line under its heading. That line is the only source of `source_year`; an entry with a missing, repeated or malformed line fails the table export. Where an entry describes an update, the line records the edition the corpus cites.
- **Illustrative numbers.** Worked examples use round, explicitly labelled illustrative inputs. They show the arithmetic, not a benchmark.
- **Dates.** "Current" means the state of the source on the corpus review date, 2026-12-04.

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
status: v0.4
---
```

`id` is unique and stable. `level` is one of `foundational`, `applied` or `reference`. `status` is `v0.4` for the verified release. The build script validates these fields and the citation keys.

## Build and validate

The corpus is plain Markdown, so no build is required to read it. To regenerate the retrieval artefacts:

```bash
python3 tools/build_corpus.py
python3 tools/export_tables.py
```

This validates frontmatter, citation keys, locators and bibliography coverage, then writes `dist/corpus.jsonl` (one JSON object per section), `dist/bibliography.json` (citation keys mapped to their references) and `dist/manifest.json` (document inventory). It fails if a bibliography entry is never cited or if the document, section or bibliography counts in `README.md`, `docs/index.html`, `docs/corpus.html`, `index.md`, `corpus/reference/bibliography.md` or `corpus/reference/verification.md` disagree with the corpus. In check mode it also compares `dist/corpus.jsonl`, `dist/bibliography.json` and `dist/manifest.json` with what a build would write, so a stale build fails; the manifest's `generated_at` timestamp records the build time and is not compared.

The table exporter covers the 12 quantitative tables in the verification register (sections 3.1-3.8 and 4.1-4.4) and the eleven company data cards. The card tables are normalised into one 33-row table, one row per company and year, with `company`, `scope3_tco2e`, `scope3_share_pct`, `scope1_2_tco2e`, `total_tco2e`, `scope2_basis`, perimeter, method, source and page. Vodafone's values are converted from MtCO2e to tCO2e; the reported value remains in `reported_scope3`. The export contains 162 rows across 13 tables. It writes `dist/tables.csv`, one row per value or company-year observation, and `dist/tables.json`, nested by table. Both carry the year, perimeter, method, source and page fields; the CSV also keeps the original row as JSON in `cells_json`. `year` is the data year or target year stated in or for the row, or the table default; `year_basis` records whether that year is a data year (`data`), a target year (`target`), a rule or standard year (`rule`) or the table default (`default`). `source_year` is the publication year stated in the entry's `Published: YYYY.` line. When a row cites more than one source, it is the year of the first key, the primary reference for that row. `page` is blank when the source uses a section, table, box, criterion or worksheet instead of a printed page: the full reference remains in `locator`. For derived and illustrative rows, `source` is `derived` or `illustrative` and `locator` points to the corpus document. `tables.json` also has a top-level `scope` block listing the included tables and the excluded tables with the reason for each exclusion. `dist/tables.sha256` contains the SHA-256 checksums of the CSV, the JSON and the three source files. Verify them from the repository root with:

```bash
sha256sum -c dist/tables.sha256
```

`dist/tables.schema.json` is a JSON Schema (draft 2020-12) for the JSON export. `dist/tables.json` names it in its top-level `$schema` field and records the contract version in `schema_version` (currently `1.2`). Validate the fields and the match between the JSON and the CSV with:

```bash
python3 tools/check_tables.py
```

The check needs no third-party package. It validates every field against the schema, rejects any schema keyword the validator does not enforce, so a misspelt keyword cannot disable a rule silently, and then confirms that the CSV header, row order, row counts, per-row values and recorded SHA-256 checksum agree with the JSON.

The site publishes a versioned snapshot of the seven export files under `docs/dist/v0.4/`, so a cited URL keeps working after a later corpus release. The snapshot is committed; a new version adds a new `docs/dist/vX.Y/` directory and leaves the old one in place. The Pages workflow checks that the current snapshot matches `dist/` byte for byte before deploying. It also extracts the export URLs from the JSON-LD block in `docs/corpus.html` and from `docs/llms.txt` and requires each list to equal the snapshot's file set, so a removed JSON-LD entry cannot hide behind a visible link. To refresh the v0.4 snapshot locally:

```bash
mkdir -p docs/dist/v0.4
cp dist/corpus.jsonl dist/bibliography.json dist/manifest.json dist/tables.csv dist/tables.json dist/tables.schema.json dist/tables.sha256 docs/dist/v0.4/
```

Use `--check` on both generators in continuous integration (CI) to validate without writing, then run the table check and the site export check. `tables.sha256` is deterministic, so a stale export or a changed source file fails the check. The workflow also compares the seven versioned files with `dist/`, so a snapshot that diverges from the build fails the run. `python3 tools/check_site_exports.py` parses the JSON-LD block and the Markdown links in `llms.txt`, compares each list with the files in `docs/dist/<version>/`, and fails on a missing, extra or duplicate entry.

## Status and limitations

- Version `v0.4`, first assembled on 2026-12-03 and expanded on 2026-12-04; quantitative claims were verified against primary sources on both dates. v0.4 adds the CSRD/ESRS (2026) document, the E1-6/E1-8 crosswalk and the value-chain cap, assurance and phase-in guidance, and five company data cards for AT&T, Verizon, T-Mobile US, Cellnex and Equinix.
- The corpus synthesises public standards and guidance. It is not audited, not legal advice and not a substitute for a verifier's opinion.
- Sector data changes every year. Figures from the GSMA, DESNZ and SBTi are dated in the text; refresh them before using a number in a filing.
- Coverage is global, with European and United Kingdom examples where disclosure rules are most developed.

## Rights and reuse

No licence is granted. All rights reserved. See [LICENSE](LICENSE).
