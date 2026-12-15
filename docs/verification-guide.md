# How to verify this corpus on your own

This guide is for a reader who has cloned the repository and wants to check
the claims in it without our help. It lists every control in the suite, the
exact command to run it, what it proves, what it does not prove, and the
output you should see. It ends with two lists: what you can reproduce with
nothing but the repository, and what you cannot, because it needs a document
we do not hold, a paid access, or a measurement on hardware.

The guide is kept honest by a control of its own, `tools/check_verification_guide.py`,
which fails when this page names a tool that no longer exists in `tools/`. If a
command here stops working, that control fails and the page must be updated.

## How the suite runs

One script runs the offline checks (first family) locally:

```
bash check_all.sh
```

It runs, in order:

1. `python3 tools/check_coverage.py --check`
2. `python3 tools/check_coverage_proof.py --check`
3. `python3 tools/check_claim_queue_proof.py --check`
4. `python3 tools/check_verification_guide.py --check`
5. `python3 tools/build_verify_page.py --check`
6. `python3 tools/check_verify_page.py --check`
7. `python3 -m unittest discover -s tests -p 'test_*.py'`
8. `node --test "tests/**/*.js"`

Exit status 0 means all eight passed. The Python suite is 405 tests and the Node
suite is 3 tests at the time of writing; both finish in seconds and need no
network.

Checks that need network access or external packages (OCR, pymupdf, downloads)
belong to the second family. They are never run from `check_all.sh`. Run them
explicitly with:

```
bash check_all_external.sh
```

## Two families, in plain words

- **First family (offline).** These run every time, on any clone, with nothing
  but Python 3 and Node. They need no network, no paid access and no extra
  packages. They are the ones `check_all.sh` runs. If one of them is red, the
corpus has an internal inconsistency.
- **Second family (external, nightly).** These need the network, external
  packages (OCR, pymupdf), or files we do not ship (the PDFs under
  `.verify/`, the web archive under `.web-archive/`, the extracted text under
  `.verify/text/`). They run once a day and on every push, and their results
  are recorded in `docs/reports/external-checks-status.json`. On a clean clone
  without network they may be red; that is expected and is not a defect in the
corpus. Each red row states why it could not run.

That script runs `run_external_checks.py`, which runs, in order:

1. `python3 tools/check_pdf_fingerprints.py --check`
2. `python3 tools/check_web_fingerprints.py --check`
3. `python3 tools/verify_sources.py`
4. `python3 tools/verify_ledger_values.py --text-dir .verify/text`
5. `python3 tools/verify_values.py --text-dir .verify/text`
6. `python3 tools/check_quote_fidelity.py --check`
7. `python3 tools/check_locator_plausibility.py --check`

It may fail on a clean clone without network or without the OCR stack; that is
expected and is recorded in the family table below and in
`docs/reports/external-checks-status.json`.

## The controls, one by one

### Citation resolution

Command:

```
python3 tools/lint_citations.py
```

What it proves: every bracketed citation in the corpus, the site pages, the
single-file corpus and the JSON exports names a key that exists in
`corpus/reference/bibliography.md`, and every key in that bibliography is
cited at least once. A citation that resolves to nothing is an assertion with
no evidence, and an uncited key is either a leftover or a missing sentence.

What it does not prove: that the cited document says what the sentence claims.
It only checks that the key exists and is used.

Expected output: `OK: every citation resolves and all 2 bibliography keys are cited`
(exit 0). The exact key count changes as the bibliography grows.

Weakness: the check reads text and parses keys. It cannot tell whether the
locator inside the bracket (for example `p. 14`) is the page the sentence
actually means, only that the key exists.

### Document key sources

Command:

```
python3 tools/lint_key_sources.py --check
```

What it proves: for every document that carries a `key_sources` list in its
front matter, (1) every key exists in the bibliography and resolves to a card
in the source register, (2) every key cited in the body text of that document
appears in its own list, so no source the text uses is missing. Rule 3, a key
in the list that the text never cites, is reported but does not fail unless you
add `--fail-on-unused`.

What it does not prove: that the key sources are the right ones, or that the
document uses them correctly. It checks consistency between the list and the
text, not the substance of the sources.

Expected output: no violation lines and exit 0.

### Corpus build and counts

Command:

```
python3 tools/build_corpus.py --check
```

What it proves: the corpus parses as valid Markdown with front matter, the
published counts in `README.md`, `docs/index.html`, `docs/corpus.html`,
`index.md`, `corpus/reference/bibliography.md` and
`corpus/reference/verification.md` agree with the generated corpus, and
`dist/corpus.jsonl`, `dist/manifest.json` and `dist/bibliography.json` match
what a fresh build would write. It also fails when a bibliography entry is
never cited.

What it does not prove: that the prose is correct, or that the numbers in the
text are true. It checks structure and internal consistency of counts, not
substance.

Expected output: exit 0 with no diff.

Weakness: the build must have been run at least once so that `dist/` exists;
on a fresh clone, run `python3 tools/build_corpus.py` first to generate it.
The `generated_at` field of the manifest is not compared, so a stale timestamp
alone does not fail.

### Citation coverage

Command:

```
python3 tools/check_coverage.py --check
```

What it proves: every citation in the corpus is either checked (it rests on a
document someone read) or listed in the "Uncovered citations" table of
`docs/reports/evidence-coverage.md`, so its status is recorded. A new citation
cannot enter the corpus without an accounting row.

What it does not prove: that a checked citation is correct, or that an
uncovered one is wrong. It only proves that nothing is unaccounted for.

Expected output: `OK: every citation is covered by a row in the coverage register (344 citations)`
(exit 0). The count is the number of citations in the corpus at the time of
writing.

### Coverage proof

Command:

```
python3 tools/check_coverage_proof.py --check
```

What it proves: every row of the "Uncovered citations" table that declares an
outcome carries the proof for it. A positive row (its "Why" says "supported")
must carry a page reference and the exact quote; a negative row ("unsupported"
or "overstated") must carry the sentence that says what the cited passage
actually treats; a not-verifiable row must name the missing document. Rows
without an outcome are open work and never fail.

What it does not prove: that the proof is true, only that it is present. It
also does not re-read the source; it checks the register text.

Expected output: `OK: every row with an outcome carries its proof (16 rows)`
(exit 0).

Report: `docs/reports/coverage-proof-audit.md`, `docs/reports/evidence-coverage.md`.

### Claim-queue proof

Command:

```
python3 tools/check_claim_queue_proof.py --check
```

What it proves: every recorded check in `docs/reports/claim-check-queue.json`
with a verdict carries its proof. A positive verdict (supported, locator wrong)
needs a page or a source page plus the exact quote; a negative verdict
(overstated, unsupported) needs the reason that says what the passage treats;
a not-checkable verdict needs the missing document. Rows without a verdict are
open work and never fail.

What it does not prove: that the verdict is right, only that it is supported by
a page and a quote or by a stated reason.

Expected output: `OK: every recorded verdict carries its proof (272 rows)`
(exit 0).

Report: `docs/reports/claim-queue-proof-audit.md`, `docs/reports/claim-check-queue.json`.

Weakness: a "page" that names only a chapter or section (no page number) is
accepted when the proof page is recorded in `source_page`. The derived `page`
field is empty by design for those rows. A reader who wants the page number
must read `source_page`, not `page`.

### Table prose coherence

Command:

```
python3 tools/check_table_prose.py --check
```

What it proves: the numbers printed in the prose of the corpus agree with the
numbers in the tables, where a table and the prose next to it state the same
figure.

What it does not prove: that the figures themselves are true. It checks
agreement between two places in our own text.

Expected output: exit 0 with no mismatch lines.

### Site numbers

Command:

```
python3 tools/check_site_numbers.py --check
```

What it proves: the numbers shown on the published site agree with the numbers
in the corpus and the ledgers.

What it does not prove: that the underlying source values are true. It checks
the site against our own records.

Expected output: exit 0.

### Site structure

Command:

```
python3 tools/check_site_structure.py
```

What it proves: the static site under `docs/` has the expected files and
internal links.

What it does not prove: that the site content is correct or complete.

Expected output: exit 0.

### Bibliography access

Command:

```
python3 tools/check_bibliography_access.py
```

What it proves: the access status recorded for each bibliography entry is
consistent with the source cards, so a key cannot quietly become unreachable
without a recorded reason.

What it does not prove: that the document can actually be downloaded today.
Access changes over time and the register records a snapshot.

Expected output: exit 0.

### Verify deletions

Command:

```
python3 tools/check_verify_deletions.py
```

What it proves: files removed from `.verify/` are recorded in the deletion log,
so a missing file is an accounted removal and not a silent loss.

What it does not prove: that the deleted file was not needed. It checks the
paper trail, not the decision.

Expected output: exit 0.

### Ledger values

Command:

```
python3 tools/verify_ledger_values.py --check
```

What it proves: the numerical values in the number ledgers agree with the values
recorded in the source cards and the extracted source text, where extracted text
is available.

What it does not prove: a value in a source we never extracted. A missing text
file is reported as `never-verified`, not as a pass.

Expected output: exit 0 with no mismatch.

Weakness: this control depends on extracted text files under `.verify/text/`.
The repository ships 52 of them; the remaining 7 rows need OCR text produced
by `tools/ocr_image_pages.py` with the packages in `requirements.txt`. On a
clone without those files, those rows report `never-verified` (or `ok-ocr`).
The values themselves are still recorded in the ledgers; only the automated
re-check is missing.

### Source verification

Command:

```
python3 tools/verify_sources.py
```

What it proves: the SHA-256, byte size and page count of each source card match
the file the card describes, for the 138 cards in the register. Cards served
only to a browser session are checked against the recorded observation in
`docs/sources/external-observations.json` (`ok-external` or `mismatch`).

What it does not prove: that the publisher still serves the file today. The
register records a snapshot from 2026-12-10.

Expected output: the register counts (94 `ok`, 19 settled offline, 4 web pages,
3 with no public document, 18 `unreachable` or `wrong-endpoint`), with exit 0
for the settled set.

Weakness: this control needs the network and the publisher's servers. On a
fresh clone it cannot re-download blocked files. It took 357 seconds on
2026-12-10. One card alone took 60.6 seconds. It is not part of `check_all.sh`
for that reason.

### PDF text fingerprints

Commands:

```
python3 tools/pdf_text_fingerprint.py --pdf <file.pdf>
python3 tools/build_pdf_fingerprints.py --check
python3 tools/check_pdf_fingerprints.py --check
```

What they prove: the first command extracts the text of a PDF with the declared
procedure and prints only its SHA-256 fingerprint. The second checks that the
report `docs/reports/pdf-fingerprints.md` matches what the generator would
write. The third checks that every source card appears in that report and that,
when the held PDF is available locally, re-extraction gives the same
fingerprint.

What they do not prove: that the PDF is the one we read, or that our page and
quote references are right. They prove only that our extraction can be
reproduced from the same file with the same procedure.

Declared procedure (fixed, so a reader can reproduce it byte for byte):

- Program: `pymupdf` (Python package, imported as `fitz`), version `2.2`.
- Options: `page.get_text()` with no arguments, pages in document order,
  joined by a single newline (`\n`), no trailing newline added.
- Encoding: UTF-8. Hash: SHA-256 of the extracted text.

How a reader compares: obtain the same PDF (its SHA-256 must equal the
`pdf_sha256` column of the report), run
`python3 tools/pdf_text_fingerprint.py --pdf <file.pdf>`, and compare the
printed fingerprint with the `fingerprint` column. A match means our page and
quote references can be checked against their own extraction. A mismatch means
one of the two extractions differs and our page references must not be trusted
as-is.

Expected output: the fingerprint (64 hex characters) for the first command;
`OK: pdf-fingerprints.md is up to date` and `OK: every source card is in the
fingerprint report` for the other two.

Report: `docs/reports/pdf-fingerprints.md`.

Weakness: the procedure depends on one library and one version. A reader using
a different version of pymupdf, or a different program, may get a different
fingerprint even from the same PDF, because text extraction is not standardized.
That is why the program, the version and the options are declared here and in
the report. The text itself is never shipped, so a reader who does not hold the
PDF cannot compare anything. `build_pdf_fingerprints.py --check` needs the
full set of held PDFs under `.verify/`; six of them do not match their declared
SHA-256 in the shipped archive, so that command fails on a clean checkout.
`check_pdf_fingerprints.py --check` is the reproducible control.

### Web source fingerprints

Commands:

```
python3 tools/web_source_archive.py --url <url> --id <source-id>
python3 tools/build_web_fingerprints.py --check
python3 tools/check_web_fingerprints.py --check
```

What they prove: the first command fetches one web source, saves a local copy
under `.web-archive/` (gitignored), and prints the fingerprint of its normalized
content. The second checks that `docs/reports/web-fingerprints.md` matches
what the generator would write. The third checks that every cited web source
appears in that report and that, when a local archive exists, re-normalization
gives the same fingerprint.

What they do not prove: that the page still says what it said when we read it.
A web page can change or disappear at any time. The fingerprint records what we
read and when; it does not freeze the page.

Normalization: decode the response as UTF-8 (replace invalid bytes); remove HTML
tags; collapse every run of whitespace to a single space; strip leading and
trailing whitespace; SHA-256 of the resulting string encoded as UTF-8.

How a reader compares: fetch the same address, apply the normalization, and
compare the SHA-256 with the `fingerprint` column. A match means the page we
read is the page you read. A mismatch means the page changed or one of the two
extractions differs, and our references to it must not be trusted as-is.

Expected output: the fingerprint (64 hex characters) for the first command;
`OK: web-fingerprints.md is up to date` and `OK: every web source is in the
fingerprint report` for the other two.

Weakness: 8 of the 14 web sources answered HTTP 403 when we fetched them
(Sciencedirect, ISO, Ericsson, IEA, GSMA Intelligence, Nokia, OECD, Belkhir).
Their rows carry the status code and no fingerprint, so they are visible as
unverified rather than silently passing. A reader who holds a copy of one of
those pages can still compute its fingerprint and add it.
`build_web_fingerprints.py --check` needs `.web-archive/`, which is gitignored
and not shipped; on a clean checkout it cannot regenerate its report.
`check_web_fingerprints.py --check` is the reproducible control.

Report: `docs/reports/web-fingerprints.md`.

### Source access status

Command:

```
python3 tools/check_source_access_status.py --check
```

What it proves: the report `docs/reports/source-access-status.md` and the
public table below agree with the committed source cards. A source cannot move
between the four access categories (verified, verified via archive copy, not
verifiable without access, different edition) without regenerating the report,
and every source in the report must appear on this page with the same category.

What it does not prove: that a source behind a paywall can be read today. It
records a snapshot of what is publicly reachable; access can change at any time.

For a reader who finds a citation and cannot open the source: a paywalled or
bot-filtered source is not a fake citation. Publishers put many documents
behind a login or a fee, and a bot filter can block a scripted fetch while a
browser session still renders the page. The register below records, for each of
the 14 sources the fetcher could not read or could not fingerprint, which of
the four cases applies. Where a public archive copy exists, its address and
capture date are given so the reader can fetch the same bytes we did. Where no
public copy exists, the row states what a person with access must do. No
citation, corpus page, number or conclusion changes because of this table.

<!-- SOURCE_ACCESS_STATUS_TABLE -->

Report: `docs/reports/source-access-status.md`.

### Source registry parity

Command:

```
python3 tools/check_source_registry_parity.py --check
```

What it proves: the internal source-access registry (`docs/reports/source-access-status.md`)
and the public table on this page agree entry by entry: same sources on both sides,
and, for each source, the same access category, verification status, fingerprint
(SHA-256) and date. Ordering and date format are normalised, so a reordered list
or a differently formatted date does not fail. A source that exists in one copy
but not the other, or whose category, status, fingerprint or date differs, fails
with the source's name.

Report: `docs/reports/source-access-status.md`.

### Published claims

Command:

```
python3 tools/check_published_claims.py --check
```

What it proves: no claim marked `unsupported` in
`docs/reports/claim-check-queue.json` appears verbatim in the published site
pages or the derived exports the site shows. Attenuated or rewritten forms,
and overstated claims, are counted in a separate group and never fail, because
they are work already done, not a defect.

Report: `docs/reports/published-claims.md`.

### Published claims review integrity

Command:

```
python3 tools/check_published_claims_review.py
```

What it proves: every row of `docs/reports/published-claims-review.md` still
matches the published site — the current text exists in the cited file, its
SHA-256 fingerprint matches the one printed in the sheet, and the text does
not appear in any other published file beyond the one the row names.

Report: `docs/reports/published-claims-review.md`.

### Proposal quotes

Command:

```
python3 tools/check_proposal_quotes.py --check
```

What it proves: each passage in `docs/reports/proposal-sheet.md` is found
verbatim on the page the proposal names, or on another page of the same
cited source, using the held archive texts. It reports passages that are not
found, sources that cannot be read, and passages that need an owner decision.

What it does not prove: that the proposed replacement is the right wording or
that the owner has approved it. A passage the owner must decide is reported, not
resolved.

Report: `docs/reports/proposal-quote-check.md`.

### Source claim census

Command:

```
python3 tools/check_source_claim_census.py --check
```

What it proves: the census `docs/reports/source-claim-census.md` agrees with the
corpus. A source cited by a published claim cannot be missing from the census,
and a source in the census must be cited by at least one published claim.

What it does not prove: that the claim is correct, or that the source can be
read. It checks accounting between the census and the corpus.

Expected output: `OK: source claim census matches the corpus (3 cited, 5 not cited)`.

Report: `docs/reports/source-claim-census.md`.

### Signature sheet

Command:

```
python3 tools/check_signature_sheet.py --check
```

What it proves: the signature sheet `docs/reports/signature-sheet.md` holds
exactly the sentences that evidence coverage records as verified by a value
or OCR read, with matching text and a valid SHA-256 on every row.

What it does not prove: that any sentence is true. It binds a signature to
the exact text.

Expected output: `OK: signature sheet matches the value/OCR sentences (40)`.

### Value verification

Command:

```
python3 tools/verify_values.py --text-dir .verify/text --check
```

What it proves: the numerical values in `docs/values.json` appear in the
extracted source text, near the anchor the card or the ledger names. The number
must stand near the entry it belongs to, not anywhere on the page.

What it does not prove: a value whose source text was never extracted. A
missing text file is `never-verified`, not a pass.

Expected output: exit 0 with no mismatch.

Weakness: this control needs one text file per source key under
`<text-dir>/<key>.txt`, with optional page markers such as
`===== PDFPAGE 94 =====`. Without those files it reports `never-verified` for
every entry. The repository ships 52 of the 94 text files under
`.verify/text/`; the rest belong to image-only PDFs and need the OCR path in
`requirements.txt` (`tools/ocr_image_pages.py`). PDF text is extracted from
compressed streams and the repository adds no PDF library beyond `pymupdf`.

### Quote fidelity

Command:

```
python3 tools/check_quote_fidelity.py --check
```

What it proves: every phrase in quotation marks in a citation locator (for
example `"What happens next"`) actually appears in the held archive text of
that source. Each citation is classified into one of four groups: identical,
identical except for punctuation or spacing, different in some words (both
versions shown), or not found. The control fails only on the fourth group.

What it does not prove: that the source says what the sentence claims, only
that the quoted words are there. It also reports when a source's fingerprint
changed between the declared and the fetched version, so a reader can see
which citations rest on a changed page.

Expected output: `Quote fidelity: G1=<n> G2=0 G3=1 G4=0 not_available=2 changed_sources=1`
(exit 0). The counts change as the corpus grows; G4 must be 0 and
`changed_sources` is a number to watch, not a failure.

Weakness: this control needs the held archive text under `.verify/text/`.
Without it, every citation is `not_available`. The text files are shipped for
52 of the 94 source keys.

### Locator plausibility

Command:

```
python3 tools/check_locator_plausibility.py --check
```

What it proves: for every citation that declares a page or a section, the
locator is compared with the held archive text. A citation is classified as
plausible (page within the document and covered by extracted text, cited
section present), out of range (cited page higher than the number of pages),
or implausible (page exists but has no extracted text, or the cited section or
quoted name does not appear). The control fails only on out-of-range locators;
implausible ones are a number to watch.

What it does not prove: that the page or section is the right one for the
sentence. It checks that the locator points at something that exists in the
document, not that the sentence's claim rests on it.

Expected output: `Locator plausibility: plausible=<n> out_of_range=0 implausible=<n> not_available=2`
(exit 0). `out_of_range` must be 0.

Weakness: this control needs the held archive text under `.verify/text/`,
with page markers such as `===== PDFPAGE 94 =====`. Without those files the
citation is `not_available`.

### Build pages

Commands:

```
python3 tools/build_reference_pages.py --check
python3 tools/build_rows_page.py --check
python3 tools/build_sources.py --check
python3 tools/build_status.py --check
python3 tools/build_verification.py --check
python3 tools/build_verification_summary.py --check
python3 tools/build_corrections.py --check
python3 tools/build_card_check_queue.py --check
python3 tools/build_claim_check_queue.py --check
python3 tools/build_evidence_coverage.py --check
```

What they prove: the generated pages, registers and reports in `docs/` match
what the generators would write from the committed data. A stale page fails.

What they do not prove: that the data is true. They check that the page follows
the data, not that the data is right.

Expected output: exit 0 with no diff for each.

### Tests

Commands:

```
python3 -m unittest discover -s tests -p 'test_*.py'
node --test "tests/**/*.js"
```

What they prove: the logic of the tools and the contracts of the corpus hold
against the committed fixtures. The Python suite is 405 tests and the Node
suite is 3 tests at the time of writing.

What they do not prove: that the sources say what we claim. Tests check code
against fixtures, not the world against our claims.

Expected output: `OK (skipped=1)` for Python and `pass 3, fail 0` for Node.

## Families of checks

Every control below belongs to one of two families.

- **First family (offline).** Needs only the repository, Python 3 and Node.
  Runs from `check_all.sh` and is green on a clean clone without network.
- **Second family (external).** Needs network access, external packages
  (OCR, pymupdf) or artefacts that are not shipped (`.verify/` PDFs,
  `.web-archive/`, extracted text). Never runs from `check_all.sh`; run it
  with `check_all_external.sh`.

| Control | Family | Why |
|---|---|---|
| Citation resolution (`lint_citations.py`) | First | Reads text and parses keys; no network, no packages. |
| Document key sources (`lint_key_sources.py`) | First | Compares front matter with body text. |
| Corpus build and counts (`build_corpus.py --check`) | First | Parses committed Markdown and exports. |
| Citation coverage (`check_coverage.py --check`) | First | Counts citations against the coverage register. |
| Coverage proof (`check_coverage_proof.py --check`) | First | Checks proof text in the register. |
| Claim-queue proof (`check_claim_queue_proof.py --check`) | First | Checks proof text in the claim queue. |
| Table prose coherence (`check_table_prose.py`) | First | Compares numbers in our own text. |
| Site numbers (`check_site_numbers.py`) | First | Compares site numbers with corpus and ledgers. |
| Site structure (`check_site_structure.py`) | First | Checks files and links under `docs/`. |
| Bibliography access (`check_bibliography_access.py`) | First | Compares access status with source cards. |
| Verify deletions (`check_verify_deletions.py`) | First | Checks the deletion log. |
| Build pages (`build_*_page.py --check`) | First | Regenerates pages from committed data. |
| Numbers check (`tools/check_numbers.py`) | First | Compares every ledger against its page. |
| Table export check (`tools/check_tables.py`) | First | Validates table exports against schema and CSV. |
| Table exports (`tools/export_tables.py`) | First | Rebuilds and checks table exports. |
| Corpus exports (`tools/validate_corpus_exports.py`) | First | Validates corpus exports against schema. |
| Numeric value inventory (`tools/inventory_numbers.py`) | First | Checks the numeric value inventory. |
| Versioned site exports (`tools/check_site_exports.py`) | First | Checks versioned site exports and checksums. |
| Tests (`unittest`, `node --test`) | First | Logic against committed fixtures. |
| PDF text fingerprints (`check_pdf_fingerprints.py --check`) | Second | Re-extraction needs pymupdf and the held PDFs under `.verify/`. |
| PDF fingerprint report build (`build_pdf_fingerprints.py --check`) | Second | Needs the full set of held PDFs; six of them do not match their declared SHA-256. |
| Web source fingerprints (`check_web_fingerprints.py --check`) | Second | Needs `.web-archive/`, which is gitignored and not shipped. |
| Web fingerprint report build (`build_web_fingerprints.py --check`) | Second | Needs `.web-archive/`. |
| Source verification (`verify_sources.py`) | Second | Downloads 138 files over the network. |
| Ledger values (`verify_ledger_values.py`) | Second | Needs the OCR stack and the OCR text files for 7 rows. |
| Quote fidelity (`tools/check_quote_fidelity.py`) | Second | Needs the held archive text under `.verify/text/`; fails only on quotes not found. |
| Locator plausibility (`tools/check_locator_plausibility.py`) | Second | Needs the held archive text under `.verify/text/`; fails only on locators whose cited page is higher than the document's page count. |
| Value verification (`verify_values.py`) | Second | Needs extracted text files under `.verify/text/`; 42 of the 94 are missing without OCR. |

### What is lost by skipping the second family

Skipping the second family does not change the corpus, the numbers or the
conclusions. It only skips the re-checks that need a document we do not hold,
the network, or a package that is not in the standard library:

- The fingerprint of a PDF cannot be re-derived from the shipped files for six
cards whose held PDFs do not match their declared SHA-256.
- The fingerprint of a web page cannot be re-derived for the 8 of 14 sources
that answered HTTP 403, and for all of them on a clone without `.web-archive/`.
- The source cards cannot be re-downloaded; the register records a snapshot from
2026-12-10.
- The 7 rows that rest on image-only PDFs cannot be re-checked without the OCR
stack; they report `never-verified` (or `ok-ocr` when OCR is available).
- A reader who holds the same PDF or fetches the same page can still compute
the fingerprint with the declared procedure and compare it with the report.

### Observed runs of the second family

The date and the per-check result below are generated from
`docs/reports/external-checks-status.json` by `tools/build_verify_page.py`.
They are not written by hand: the file is committed by the `external-checks`
workflow (run on every push to `main` and once a day) or by a local run of
`bash check_all_external.sh`. A reader can check the machine-readable record
in `docs/reports/external-checks-status.json` (date, run id, one row per
check). `tools/check_external_status.py --check` fails when the date shown on
this page differs from the date in that file.

<!-- EXTERNAL_CHECKS_STATUS_TABLE -->

Controls that have never been run in this environment:

- `python3 tools/pdf_text_fingerprint.py --pdf <file.pdf>`: needs one specific
  held PDF chosen by the reader.
- `python3 tools/web_source_archive.py --url <url> --id <source-id>`: needs one
  specific URL chosen by the reader.
- `verify_sources.py` with `--chunk-size` / `--chunk-index`: only needed to
  split the 140-card run across machines.

Controls not executable in CI (the runner declares how many it really ran;
see `docs/reports/external-checks-status.json`):

- `build_pdf_fingerprints.py --check`: needs every held PDF to match its
  declared SHA-256; six do not, so it cannot pass on a clean checkout.
- `build_web_fingerprints.py --check`: needs `.web-archive/`, which is
  gitignored and never shipped.
- `pdf_text_fingerprint.py --pdf <file.pdf>`: single-document command.
- `web_source_archive.py --url <url> --id <source-id>`: single-document
  command.
- `verify_sources.py --chunk-size/--chunk-index`: only splits a run.

A reader who changes the environment (no network, no `.verify/`, no
`.web-archive/`, no OCR texts, no pymupdf) must treat the corresponding row
as not run, not as a pass.

## What you can reproduce without us

With only the repository and a Python 3 and Node installation, you can reproduce:

- Citation resolution: every bracketed citation names a real bibliography key,
  and every key is cited.
- Document key sources: every document's key-sources list matches what it cites.
- Corpus build and counts: the corpus parses, the published counts agree, and
  the exports match a fresh build.
- Citation coverage: no citation is unaccounted for.
- Coverage proof: every uncovered row that declares an outcome carries its proof.
- Claim-queue proof: every recorded verdict carries its proof.
- Table prose coherence: prose and tables in the corpus agree.
- Site numbers: the site agrees with the corpus and the ledgers.
- Site structure: the site has the expected files and links.
- Bibliography access: access statuses are consistent with the cards.
- Verify deletions: removed files are recorded.
- Ledger values, where extracted text exists: values agree with the sources.
- Build pages: every generated page follows its data.
- Tests: the tool logic holds against the fixtures.

## What you cannot reproduce

Some checks need something we do not ship, or something we cannot give:

- A document we do not hold. Nine citations rest on documents the repository
  does not have (IEA, JRC, Ericsson, GSMA Intelligence, ISO 14064-3). Their
  status is recorded as not verifiable, and no amount of re-running checks
  changes that. You would need to obtain the document.
- A paid or account-gated source. Several sources sit behind a login or a
  purchase (IEA data, GSMA Intelligence, the ISO standard). We record the
  SHA-256 and page count where we could read them; we cannot hand you the file.
- An extracted text file. `verify_values.py` and `verify_ledger_values.py`
  need one text file per source key under `.verify/text/`. The repository
  ships 52 of the 94; the rest are image-only PDFs that need the OCR path
  (`tools/ocr_image_pages.py`, packages in `requirements.txt`). Without those
  files the controls report `never-verified` (or `ok-ocr`).
- A network round trip. `verify_sources.py` downloads 138 files. Publishers
  block scripted clients with 403, and one card takes a minute. We record the
  result as a snapshot from 2026-12-10; re-running it today may differ.
- A measurement on hardware. The energy and carbon figures for telecom equipment
  come from measurements we did not make. The sources are published studies; we
  check that our text matches them, not that the measurements are right.
- The extracted text of a PDF. We ship the fingerprint, not the text, because
  the text belongs to the publisher. A reader who does not hold the PDF cannot
  compare anything; a reader who holds it can.
- A held PDF that does not match its card. Six cards (`bieser-2024`,
  `cordella-2021`, `equinix-report-2025`, `mytton-network-energy-power-model-2024`,
  `telefonica-ar-2025`, `tmobile-2025`) carry a fingerprint, but the PDFs present
  under `.verify/` do not match their declared SHA-256. Their fingerprint cannot
  be re-derived from the shipped files; obtaining the matching edition is needed.
- A local web archive. `.web-archive/` is gitignored and is not shipped, so
  `build_web_fingerprints.py --check` cannot regenerate its report on a clean
  checkout. `check_web_fingerprints.py --check` still runs the presence check.
- PDF text fingerprints on a machine without pymupdf. `pymupdf==2.2` is not part
  of the standard library; install it with `pip install -r requirements.txt`.
  Without it the extraction step cannot run, although the guardian skips
  re-extraction.
- The second family as a whole. `check_all_external.sh` may fail on a clean
  clone without network or without the OCR stack; that is expected and is not a
  defect in the corpus.
- The pymupdf program. The PDF fingerprint needs `pymupdf==2.2` (imported as
  `fitz`); install it with `pip install -r requirements.txt`. Without it the
  extraction step cannot run, although the guardian skips re-extraction.
- A judgement on whether a sentence overstates its source. The claim-check
  queue records a verdict (supported, overstated, unsupported, locator wrong,
  not checkable) with a page and a quote. You can re-read the source and
  disagree with the verdict; the control only checks that the proof is present,
  not that it is right.

## Weak controls, stated plainly

These controls are weaker than they look, and a reader who finds that out alone
trusts the rest less. So they are listed here:

- `lint_citations.py` proves resolution, not truth. A citation can resolve to
  a real key and still say something the source does not.
- `check_coverage.py` proves accounting, not correctness. An uncovered citation
  is a failure; a covered one is only recorded.
- `check_coverage_proof.py` and `check_claim_queue_proof.py` prove that proof is
  present, not that it is right. A row can carry a page and a quote and still
  misread the source.
- `check_numbers.py` and `verify_ledger_values.py` prove agreement between our
  ledger and our source record. If both are wrong in the same way, the control
  passes.
- `verify_sources.py` proves a file matches its card on the day it was fetched.
  It cannot prove the publisher has not changed the file since.
- `verify_values.py` proves the number appears near the anchor in extracted text.
  It cannot prove the extraction is complete, because PDF text extraction is
  lossy.
- `build_corpus.py --check` proves the counts agree across our own files. It
  does not prove the counts are true.

If you find a control that is weaker than this list says, or a new one that
should be on it, that is a bug in this guide. Report it.
