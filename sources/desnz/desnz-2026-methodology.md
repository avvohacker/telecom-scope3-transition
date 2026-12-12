---
id: desnz-2026-methodology
title: "DESNZ Greenhouse Gas Reporting: Conversion Factors 2026, Methodology Paper"
publisher: "Department for Energy Security and Net Zero (DESNZ)"
domain: methodology
year: 2026
version: "Final Report, 2026 edition"
url: https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2026
file_url: https://assets.publishing.service.gov.uk/media/6a2940543b15d05a7ce3202e/2026-GHG-conversion-factors-methodology-report.pdf
accessed: 2026-12-07
status: downloaded
link_status: "2026-12-07 held in the repository as .verify/sources/desnz-methodology.pdf; SHA-256 e15e575e3d54c75a723e32b7aebcbd4e294abe39267d585d6daa231fc5cbd7d7 (matches the card). 2026-12-12 the check read `mismatch` because `file_url` was the publication page, which links two PDF reports, and the fetcher took the major-changes report (270,986 bytes, SHA-256 2561b841ee8004a4a6d2de34e6599bda8b4bf92c379f6dc376acbfd2ffafcd4d) instead of the methodology report. Two fetches of the methodology report, 89 seconds apart, were byte-identical to the held copy (e15e575e..., 1,761,487 bytes, Last-Modified 10 June 2026): no document changed and no hash is replaced. `file_url` now names the methodology PDF."
sha256: e15e575e3d54c75a723e32b7aebcbd4e294abe39267d585d6daa231fc5cbd7d7
bytes: 1761487
pages: 152
licence: "© Crown copyright 2026. Licensed under the Open Government Licence v3.0."
corpus_keys: [DESNZ-2026]
---

# DESNZ — Greenhouse Gas Reporting: Conversion Factors 2026, Methodology Paper

**Publisher.** Department for Energy Security and Net Zero (DESNZ), United Kingdom; produced by Ricardo Energy & Environment, Aether Ltd and WRAP for DESNZ.

**Year and version.** 2026 Government Greenhouse Gas Conversion Factors for Company Reporting, Methodology Paper, Final Report, 2026 edition.

**Official URL.** <https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2026>. The methodology paper is the report that accompanies the full-set workbook recorded in the sibling card `desnz-2026`; that card records the workbook, this card records the paper.

**Accessed.** 2026-12-07.

**File.** `desnz-methodology.pdf`, held at `.verify/sources/desnz-methodology.pdf`, 1,761,487 bytes, 152 pages, SHA-256 `e15e575e3d54c75a723e32b7aebcbd4e294abe39267d585d6daa231fc5cbd7d7`. The hash was computed locally over the file in the repository.

**Rights.** `© Crown copyright 2026. Licensed under the Open Government Licence v3.0.` Page 2 of the paper states the licence.

## What it contains that the corpus needs

The methodology behind the 2026 conversion factors. Two readings matter here:

- Page 34 defines the consumed factor: "Emission Factor (Electricity CONSUMED) = Emission Factor (Electricity GENERATED) + Emission Factor (Electricity LOSSES)".
- Page 35, historical table, 2025 row, prints the consumed total as 0.14396 kgCO2e per kWh, in the column headed "For electricity CONSUMED (includes grid losses)". The same total is printed again on page 150.

The workbook `desnz-2026` publishes the generated and losses factors but no consumed cell, so the consumed figure is read here, on the page, not in a worksheet.

## Retrieval, 2026-12-12

Two fetches of the methodology report, 89 seconds apart on 2026-12-12 (11:14:06 and 11:15:45 UTC), each answered HTTP 200 with `application/pdf`, 1,761,487 bytes, and the `Last-Modified` header of Wed, 10 Jun 2026 10:45:40 GMT. Both copies are byte for byte the copy the card holds, SHA-256 `e15e575e3d54c75a723e32b7aebcbd4e294abe39267d585d6daa231fc5cbd7d7`, and the two copies are identical to each other. **The document did not change.** The hash in this card is not replaced.

**Why the automated check read `mismatch` on 2026-12-12.** The card's `file_url` was the publication page, not the report. That page carries two PDF attachments: the methodology report recorded here, 1,761,487 bytes with SHA-256 `e15e575e…`, and the major-changes report, 270,986 bytes with SHA-256 `2561b841ee8004a4a6d2de34e6599bda8b4bf92c379f6dc376acbfd2ffafcd4d`. The fetcher collects the PDF addresses into a Python `set` and takes the first one it can download, and the order of a `set` of text changes from process to process. In the run of 2026-12-12 it picked the major-changes report, so it compared 270,986 bytes against a hash of 1,761,487 bytes and reported `bytes-differ`. Neither report changed; the target of the check was not fixed. The card therefore now gives `file_url` as the methodology PDF itself, so the check reads one document. The publication page stays as `url`.

**The choice is now made by rule.** `choose_pdf` in `tools/verify_sources.py` replaces the old first-of-a-`set` selector. It ranks the page's links and states the rule in the report: first the link whose file name adds no word that the card title lacks, then the link that answers `application/pdf`, then the first in sorted order. On this page that rule takes the methodology report, and the unit tests in `tests/test_verify_sources_choice.py` pin it, including the same choice whatever order the page gives the links. With `file_url` naming the file, the check no longer reads the page.

## Links

- Publication page: <https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2026>
- Companion workbook card: `sources/desnz/desnz-2026.md`
- Corpus bibliography entry: `DESNZ-2026`.
