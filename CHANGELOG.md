# Changelog

All notable changes to the telecom Scope 3 transition corpus are recorded in this file. The project uses a versioned corpus and a versioned export snapshot. Corrections are listed in [`corpus/reference/verification.md`](corpus/reference/verification.md) and, in machine-readable form, in `dist/corrections.json`.

## 0.6 — 2026-12-04, updated 2026-12-09

### Added

- `docs/substitutions.html`, the page of choices for the invented figures that have a published value: each row gives the cell or page, the fold difference and the example result the substitution would produce, and `tools/check_numbers.py --substitutions` rebuilds the page and fails when the example's arithmetic does not reproduce the printed result with the printed figure. It reads two kinds of source, the DESNZ workbook (20 values) and a registered report (American Tower's per-site energy, 1 value), and it lists the 78 figures with no candidate, each with a reason: 57 are unit identities or inputs of a hypothetical example that no document can state, and 21 are values published in the world that the register does not hold. The tool fails when an invented figure has neither a candidate nor a line. It edits no ledger and moves no document to `covered`.
- A separate `v0.6` snapshot with the refreshed exports: 339 retrieval chunks and 33 corrections. The `v0.5` snapshot and its checksums remain in place.
- `tools/validate_corpus_exports.py`, which validates the four corpus exports against `dist/corpus.schema.json` and checks their cross-export counts, and a matching step in the Pages workflow.
- `tools/check_site_structure.py`, which checks local links and fragments, JSON-LD syntax and duplicate or empty HTML IDs in every page under `docs/`, and a matching step in the Pages workflow.
- CSS-only visual summaries for the Scope 3 split, concentration thresholds, corrections by pass, company shares, renewable procurement, network energy, data-centre demand, the corpus map and the estimate status scale.
- Three GHG Protocol sources: the Corporate Standard Phase 1 Progress Update (December 2025), the Scope 3 Phase 1 Progress Update (March 2026), and the 29 July 2026 GHG Protocol–ISO consolidation announcement with Standard Development Plan version 2.0. The corpus now has 339 retrieval chunks and 83 bibliography entries; each source is flagged as draft or announced, not in force.
- Recursive Node test discovery in the Pages workflow (`tests/**/*.js`), so tests in subdirectories of `tests/` run.

### Changed

- The site navigation, metadata, citation formats, JSON-LD and export lists now describe v0.6; historical v0.5 references remain where they describe the previous release.
- ESRS E1-1 was checked against the Official Journal and IFRS S2; four unsupported statements were corrected and added to the register.
- The company cards were cross-checked against their sources: four more corrections were added to the register, the cards gained a Scope 2 location column (a value only where the cited source prints one, `n.d.` otherwise), and the table export contract moved to schema version 1.3 with `scope2_location_tco2e` and `scope2_location_reported`.
- A source pass filled the Scope 2 location column company by company: 23 more company-year cells now carry a printed value with its exact page, two T-Mobile US cells are `n.v.` because the publisher returned HTTP 403, and six cells stay `n.d.` because BT and Vodafone print only regional or wider-perimeter figures. The export and schema description treat `n.v.` as null, and no cell is estimated or summed from regional cells.

### Fixed

- The Pages workflow uploaded the site artifact and deployed it from the same job, so the deployment could list the run's artifacts before the upload had become visible; a re-run then left two `github-pages` artifacts in the run and the deployment stopped. The upload moved to a `build` job that deletes any earlier `github-pages` artifact before uploading, and `deploy` now needs it.
- The `v0.6` snapshot's `checksums.sha256` was regenerated with bare file names, which the workflow's `sha256sum -c` cannot resolve from the repository root: the check failed after the push and the deployment was skipped. The file now carries the `docs/dist/v0.6/` paths produced by the README recipe, and `tests/test_site_checksums.py` pins the prefix, the coverage of the snapshot and every digest, so the same slip fails in the test suite instead of in the deployment.
- The numbers of `corpus/24-data-centres-ai-demand.md` were checked on 2026-12-09, with the same `origin` field as S3-TEL-23: 27 rows covering the 19 unit-bearing figures, 14 match, 0 differ, 13 cannot be verified. Three figures are autonomous: 415 TWh and 945 TWh are read on page 63 of *Energy and AI* (IEA, 2025), whose file hash is the card's, and 485 TWh comes from the 2026 update, whose PDF answers a scripted client with HTTP 403 as its card records, so that row says the page could not be read instead of guessing it. Twelve rows are derived, each rebuilt by the tool from the rows its formula names. The other twelve are the illustrative inputs of the worked example, which the chapter labels as such.
- The numbers of `corpus/13-renewables-self-generation.md` were checked on 2026-12-09: 12 rows for the 12 unit-bearing figures, 6 match, 0 differ, 6 cannot be verified. One figure is autonomous, the 54 TWh that operators bought from renewables in 2023, read on page 33 of the GSMA Mobile Net Zero 2025 report; the five results of the worked example are derived and rebuilt by formula, and its six inputs are invented, as the chapter says.
- The 2026 IEA update that carries the 485 TWh figure for 2025 was obtained on 2026-12-09 from the IEA storage host instead of `iea.org/files`, which answers a scripted client with HTTP 403. The storage address carries the same identifier, the file is 6,135,548 bytes over 138 pages, and its SHA-256 is the hash the card declares. The figure is printed on page 10, so the row that said the page could not be read is now a match, and the card records the address and the date of that attempt.
- `docs/numbers-coverage.html` has an `Invented` column: per document, the number of quantities that only an invented row carries. Across the corpus the scanner now finds 288 unit-bearing quantities, 170 checked, 117 that no source settles and 72 that rest on an example of our own.
- The scanner reads a rate written with a short denominator (`kgCO2e/km`, `/L`, `/t`, `/t-km`, `/passenger-km`, `/EUR`) as the same quantity the ledger records, and a ledger unit is split on ` per ` so `km` and `kilometre` reach one key. Nine rows now quote the denominator they carry, and two rows were added to the recipes ledger (12.5 MWh per site and 102.0 MWh per tower, arithmetic on the published totals and site counts) and one to the verification register (the second spelling of 0.17265).
- One quantity still has no row: the 11.0 MWh per site that American Tower discloses at page 4. No page of that report is in the evidence register, so no card can be named, and a card that cannot be named must not be claimed. The chapter's own citation carries it.
- No invented factor was replaced. No corpus figure equals a published cell, and substituting one rewrites the example. The DESNZ 2026 counterparts are `Passenger vehicles!D54` 0.17265 for the car, `Business travel- land` row 87 0.03092 for rail, `Freighting goods` row 57 0.07835 for the tonne-kilometre, `Waste disposal` row 52 0.52058 for mixed waste and row 59 0.00901 for WEEE; the e-waste example is 55 times the landfill factor for WEEE.
- A document with no unit-bearing quantity now gets the verdict `no figures` on `docs/numbers-coverage.html`, instead of the `none` that also meant a ledger nobody had started. The scanner finds no document without a ledger any more: 17 `partial`, 12 `no figures`, 0 pending. A ledger of zero rows is not an option: `tools/check_numbers.py` rejects it, and an empty ledger would prove nothing.
- A row whose kind is `illustrative` now counts as an invented figure in the reason column, so the 1,200,000 kWh input of S3-TEL-04 stops being reported as an unread source: the chapter chooses it for the example.
- Access probe of the sources behind the documents marked `unread source`, 9 December 2026: 18 of the 19 official addresses answered with a document (15 of the 16 company reports; T-Mobile answered 403 and its copy archived on 28 July 2026 downloaded), the Equinix Data Summary downloaded and printed no rounding figure, and the GSMA Intelligence report stayed behind its account wall. The unread rows are our reading workload, not a wall, except the one behind the account.
- The coverage page of the number ledgers (`docs/numbers-coverage.html`) has a `Reason` column next to the verdict. It says, in a short phrase, why a document is not covered: `invented factors` for a worked example of our own, `unread source` for a document no one could open, `no row` for a figure the ledger has not reached, and `mixed` for more than one of the three. Of the 17 partial documents, 8 are held back by invented factors, 6 are mixed and 3 by an unread source, so a reader can tell our gaps from a PDF that does not open.
- Two more number ledgers in the order of the scanner: `docs/numbers/es22.json` (3 rows, 1 match, 2 invented) and `docs/numbers/bib.json` (2 rows, 0 matches, 2 unread sources).
- Three more number ledgers in the order of the scanner: `docs/numbers/en21.json` (5 rows, 2 matches, 3 invented), `docs/numbers/dn09.json` (3 rows, 1 match, 2 invented) and `docs/numbers/in11.json` (2 rows, 1 match, 1 invented). The chain of the average-car row now names the two columns of the DESNZ 2026 workbook: the Unknown-fuel column holds 0.16591 and supports the description "average car", the Diesel column holds 0.17265 and supports "average diesel car" only.
- Three more number ledgers in the order of the scanner: `docs/numbers/cat2.json` (7 rows, 4 matches, 3 invented), `docs/numbers/cat11.json` (10 rows, 5 matches, 4 invented and one declared) and `docs/numbers/net12.json` (5 rows, 3 matches, one declared benchmark). A row can now carry a one-line `chain`, which shows the cells, the formula, the result and where a difference comes from; the two differing rows of the verification register use it.
- Three number ledgers for the documents that had none, in the order of the scanner: `docs/numbers/verification.json` (46 rows, 24 matches, 2 differs, 20 not verifiable), `docs/numbers/cat3.json` (10 rows, 8 matches, 5 derived) and `docs/numbers/cat1.json` (9 rows, 5 matches, 5 derived). Every row that quotes a page now names the line of the page text, and `tools/check_numbers.py` fails when that line does not carry the quotation; a ledger sets `require_page_line` to make the line mandatory. Two figures of the register differ from the DESNZ 2026 workbook: the consumed electricity factor is 0.14396 where the two cells sum to 0.14395, and the average-car factor 0.16591 is not in the 2026 workbook, which gives 0.17265.
- The number ledger for the eleven company data cards, `docs/numbers/company-data-cards.json`, published as `docs/numbers-company-cards.html`: 72 rows over the 64 unit-bearing figures the scanner finds, 27 matching a source page, 4 differing, 41 not verifiable, with 68 autonomous figures and 1 derived. Eight of the eleven companies' reports were not on disk in the pass of 2026-12-09, and neither were the AT&T KPI table and Verizon's 2024 update, so those figures are declared with the reason instead of read. In the Verizon file the schedule numbers two pages less than the PDF, and the offset is written beside every page.
- A coverage table was added on 2026-12-09: `docs/numbers-coverage.html`, one row per document of the corpus, with the number of unit-bearing quantities, the number checked against a source, the number no source settles and the verdict of the document, `covered`, `partial` or `none`. It is generated by `tools/check_numbers.py --coverage` from `docs/numbers/ledgers.json` and checked by the same `--check`, so a document with figures and no ledger is visible at once. The first run covers 29 documents (25 chapters and 4 reference documents): 0 covered, 4 partial, 25 with no ledger. No chapter is `covered`, because each of the four ledgers still holds at least one unsourced figure; an invented figure is enough to keep a chapter at `partial`.
- The numbers of `corpus/23-esrs-e1-1-transition-plan.md` were checked on 2026-12-09, with a new field: every row declares its `origin` as `autonomous` (read in a source), `derived` (calculated by us) or `invented` (an example figure with no source). A derived row writes its formula as row references, such as `{es-01} - {es-02}`, and the tool rebuilds the number from the rows it names: an unknown reference, a missing source or a different result fails the check, so the written number is never trusted on its own. The chapter was chosen by the scanner again, after S3-TEL-20: 40 unit-bearing figures against 19 for S3-TEL-24. It has 26 rows, 8 matches, 0 differs, 18 not verifiable, and no autonomous figure at all, because both worked examples are invented and the chapter says so; the 18 invented inputs are named one by one. The ledger is `docs/numbers/esrs-e1-1.json` and the page is `docs/numbers-e1-1.html`.
- The numbers of `corpus/20-calculation-recipes.md` were checked on 2026-12-09. The chapter was chosen by a measurement, not by eye: with the tool's own scanner it holds 63 unit-bearing figures, the most of any chapter after S3-TEL-04; the ledger has 79 rows covering the 60 distinct quantities and 19 more for figures the scanner does not separate, such as the per-site energy of the tower companies. 55 match, 1 differs, 23 cannot be verified. The one that differs: the conversion table prints 10.0 kWh per litre for diesel, while the DESNZ fuel-properties sheet gives 9.909 for the average biofuel blend, a 0.9 % difference the chapter already calls approximate. Two pages in the corpus are wrong and the ledger records the right ones: the Cellnex energy total is on page 100, not 101, and the IHS tower count on page 4, not 31. The 11 arithmetic rows on the DESNZ factors are checked against their formulas; the 16 invented inputs and factors are recorded as illustrative, with the chapter's own warning, and cannot rest on a source. The ledger is `docs/numbers/calculation-recipes.json`, its page text is in `docs/numbers/calculation-recipes.evidence.json`, and the page is `docs/numbers-recipes.html`.
- The five operator Scope 3 totals in `docs/values.json` were compared with the text of the reports on 2026-12-09: Telenor 1,097,573 on PDF page 94, Telia 579,277 on page 86, Tele2 240,827 on page 74, KDDI 5,392,175 on page 86 and Chunghwa 1,706,690.1409 on page 30. All five match the printed figure, and each row records the line it rests on. The four decimals of the Chunghwa figure are printed by the source, not computed here. Two rows need care and say so: Tele2 prints the years as 2025, 2024, 2019, so the first figure is the latest, and Telenor prints a second total for continuing operations, 1,025,889, which the corpus does not use. The ledger is `docs/numbers/scope3-totals.json`, its page text is in `docs/numbers/scope3-totals.evidence.json`, the page is `docs/numbers-scope3.html`, and `tools/check_numbers.py` checks all three; `docs/values.json` is unchanged.
- The numbers of `corpus/04-emission-factors.md` were checked against the workbook that its card holds, on 2026-12-09. Eighteen quantities, three outcomes: fourteen match the source, three differ and one cannot be verified. The record is `docs/numbers/emission-factors.json`, one row per quantity with the value, the worksheet and cell, the unit and the card; `tools/check_numbers.py` renders `docs/numbers.html` from it, reads the named cells out of the workbook when the file is in the workspace, and refuses a ledger that leaves a quantity unchecked. Two findings: the chapter's consumed factor, 0.14396 kgCO2e/kWh, is not in the workbook, whose two published factors sum to 0.14395, and the worked example inherits the error, 172,752 kgCO2e where the source factors give 172,740, that is 172.7 tCO2e and not 172.8. The chapter is not edited: the correction is recorded on the page and left for the next release.
- Six files were measured in a browser session on 2026-12-09 and recorded as `ok-external` with method `manual-browser`: the CSRD PDF, the Omnibus I directive, the two ESRS delegated acts and the Ericsson RAN article. The four EU acts needed the right CELEX letter: a directive ends in `L`, a regulation in `R`, and the `legal-content/EN/TXT/PDF/?uri=CELEX:` route then serves the PDF, while the ELI page stays behind a check that answers 202. The Ericsson file is the address behind the article's "Download PDF" link; the edge answers 403 to `curl`. The Telefónica AENOR card pointed at a dead address and now names the verification statement the bibliography already cited, 1,979,105 bytes and 17 pages, whose printed page numbers run one behind the PDF page.
- A card whose source is a page now says so with `source_type: web-page`, and the register gives it the new verdict `ok-page`: the tool reads the page, records its byte count and hashes nothing, because a page changes without notice. `verizon-emissions` is the first such card: the page redirects to its `/feed/` rendering, 249,113 bytes, and carries the four targets the corpus cites.
- `tools/check_bibliography_access.py` joins the bibliography to the register. It reads the 87 entries of `corpus/reference/bibliography.md`, resolves each cited key to the card that declares it, and fails when a cited key has an `unreachable`, `wrong-endpoint`, `no-file`, `no-url` or missing card and the entry names no access condition; a condition beside a card that already has evidence fails as well, because it would mislead the reader in the other direction. Five entries carry the condition a reader needs: the GSMA Intelligence account wall, the IEA data product, the ISO standard and the two Wiley articles behind a subscription. The check runs in the validation job and has its own test.
- The eighteen cards the register marked `no-url` were given the address of their document on 2026-12-09. The cause was a parser defect: `tools/verify_sources.py` read a quoted `url:` only when no space followed the colon, so fifteen cards that carried a correct address were reported as having none. After the fix, fifteen cards carry the byte count and the page count of the file, and three carry the reason no public file exists or the exact block: `ISO-IEC-30134-2` is sold by ISO, the Ericsson article and the ESRS delegated act are behind a bot manager, and the BT report was downloaded once and the host has answered 403 since. Two other cards named the wrong address and now name the file: the ITU supplement is served by the recommendation database, timestamped `T-REC-L.Sup64-202606-I`, and the GHG Protocol Phase 1 progress update is `CS-Phase1-ProgressUpdate.pdf`, not the 2011 Corporate Value Chain Standard.
- `tools/verify_sources.py` now keeps cookies across redirects, because the BT host answers the first request with a 302 to the same URL and a cookie pair; without the jar, the second request looked like a loop and a reachable file was called unreachable.
- The five cards the register marked `mismatch` were settled on 2026-12-09 by reading the files. `PCAF` and `DESNZ-2026` were pointed at a landing page instead of the document, and their declared hashes were right all along: the cards now carry the file address, the byte count and the pages, and the figures the corpus cites were read back from the workbook and the standard. `GSMA-CIRC` had no file, so the script hashed the first PDF on the operator page; the card now records the definitions document behind the page button. `nokia-epd-no-public-declaration` and `orange-cdp-climate-response-2026` declare that no public document exists, and a new `no-file` verdict stops the script from comparing a page with a hash that was never declared.
- The `v0.6` snapshot was refreshed on 2026-12-09 after three citation locators were corrected by reading the files: `ITU-L1390` now cites §7.1, §8 and §9 instead of §6, `ITU-L1410` cites clause 7.2-7.3 and the Introduction at p. viii instead of §1 at p. 1, and `DT-CR-2025` and `ITU-L1024` carry the page that holds each figure (p. 58 and p. 26). `docs/data.html` now says 87 bibliography keys, the number in the export.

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
