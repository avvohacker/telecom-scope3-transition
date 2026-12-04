# Changelog

All notable changes to the telecom Scope 3 transition corpus are recorded in this file. The project uses a versioned corpus and a versioned export snapshot. Corrections are listed in [`corpus/reference/verification.md`](corpus/reference/verification.md) and, in machine-readable form, in `dist/corrections.json`.

## 0.5 — 2026-12-04

### Added

- ESRS E1-1 transition plan document (`S3-TEL-23`), covering ambition, levers, investment, governance, locked-in emissions, fossil-fuel capital expenditure and progress.
- Editorial sequence and renumbering: CSRD/ESRS is document 22, E1-1 is document 23, and data centres and AI demand is document 24.
- `summary`, `questions`, `part` and `order` fields in every document.
- Stable `section_id` and `content_sha256` on every retrieval chunk, plus a structured `citations` array.
- `dist/routing.json` for document-level routing and `dist/corpus.md` for single-file reading.
- `dist/corrections.json`, generated from the verification register.
- `dist/corpus.schema.json`, a JSON Schema for the chunk, manifest, routing and bibliography exports.
- `docs/data.html`, `docs/gaps.html`, `docs/cite.html`, `docs/bibliography.html` and `docs/glossary.html`.
- `CITATION.cff`, `CHANGELOG.md`, `docs/robots.txt` and `docs/sitemap.xml`.
- A v0.5 snapshot with twelve files and a snapshot-level `checksums.sha256`.

### Changed

- Retrieval chunks now include a summary chunk per document and no longer emit heading-only H1 chunks.
- The manifest records the indexed document count, the Markdown file count, the auxiliary bibliography, word and token totals, file checksums and the editorial order.
- The site navigation, metadata, counts and export lists now describe v0.5.
- The bibliography and glossary pages are generated from the Markdown registers by `tools/build_reference_pages.py`.

### Fixed

- The Transition Plan Taskforce framework is described as three guiding principles, five elements and 19 sub-elements, not five principles.
- The SBTi V2 optional exclusions are described with their disclosure and justification conditions.
- Two sentences that read “A operator” now read “An operator”.
- The 2026 CSRD/ESRS changes are recorded as corrections: scope, E1-6/E1-8 numbering, target intensity and coverage, Scope 3 screening, global warming potentials, disaggregation, the value-chain cap, limited assurance and the FY2026 routes.

## 0.4 — 2026-12-04

### Added

- CSRD/ESRS (2026) document: E1-6 targets, E1-8 gross emissions, value-chain cap, assurance and phase-in.
- Five company data cards for AT&T, Verizon, T-Mobile US, Cellnex and Equinix.
- 162-row table export and the v0.4 snapshot.
- Client-side search with a coverage matrix.

## 0.3 — 2026-12-04

### Added

- Data centre and AI demand document.
- TIM company data card.
- 139-row table export and the v0.3 snapshot.

## 0.2 — 2026-12-03

### Added

- Verification register, estimate inventory, locators on every citation and the static site.

### Fixed

- Thirteen statements corrected against primary sources.

## 0.1 — 2026-12-03

### Added

- First assembled corpus: 23 documents, a glossary, a bibliography and a retrieval build.
