# Proposal quote check — page repairs and three-group review

Date: 2026-12-15.

Scope: the 16 findings of `tools/check_proposal_quotes.py` on
`docs/reports/proposal-sheet.md`: six passages found on another page and ten
passages not found. No exiting or entering sentence was rewritten. Only page
labels in the passage column and in `docs/reports/claim-check-queue.json`
(and its generated `.md`) were changed; the six passage quotations are
unchanged.

## Counts before and after

| Outcome | Baseline run | After this pass |
|---|---:|---:|
| Found at named page | 52 (19 with no page named) | 62 (22 with no page named) |
| Found on another page | 6 | 0 |
| Not found (quoted text absent from readable source) | 0 separate count; included in the 10 below | 3 |
| Source unreadable (no extractable text) | 0 separate count; included in the 10 below | 0 |
| Passage to decide (absence claim, owner decision) | 0 separate count | 3 |
| Original “not found” rows | 10 | 0 (the 10 are split into the three groups above and four verified passages) |

The original ten were split as follows, without mixing the groups:

* group 1, source without extractable text: 60, 91, 173 — all three were
  verified after the held PDFs were checked for a text layer (see below), so
  the source-unreadable count falls from 3 to 0;
* group 2, readable source but passage absent at the named page: 32, 73, 77,
  129 — 32 was found verbatim in the workbook itself, leaving 3 in the tool’s
  `not found` count (73, 77, 129);
* group 3, passage that seems not to exist in the cited source: 175, 177,
  182 — all three remain for the owner’s decision (`passage to decide`).

The tool now prints separate `Not found`, `Source unreadable` and `Passage to
decide` counts. It reads held PDF text layers and XLSX worksheet text directly
when the extracted `.txt` archive is missing or incomplete; it writes nothing
under `.verify/`.

## Six page references corrected

The page search used `check_proposal_quotes.load_pages` on the held archive
text and looked for each exact phrase below. A reproducible example:

```bash
python3 - <<'PY'
import sys
from pathlib import Path
sys.path.insert(0, "tools")
import check_proposal_quotes as c
pages = c.load_pages(Path(".verify/text/ghgp-s2.txt"))
needle = "Dual reporting allows companies to compare"
print([(p.printed, p.marker) for p in pages
       if c.normalise(needle).lower() in c.normalise(p.text).lower()])
PY
```

| ID | Old page reference | New page reference | Search used to find the true page |
|---:|---|---|---|
| 69 | p. 8 (PDF p. 10), the entering sentence’s §1.5.1 citation | printed p. 62 (PDF p. 64), §7.4 | Search `.verify/text/ghgp-s2.txt` for `Dual reporting allows companies to compare`; only printed p. 62 (PDF p. 64). Added the missing §7.4 page label to the passage column and ledger quote; §1.5.1 p. 8 stays in the entering citation because it is correct for that sentence. |
| 94 | p. 8 (PDF p. 10), the entering sentence’s §1.5.1 citation | printed p. 62 (PDF p. 64), §7.4 | Same search and same result as row 69; added the §7.4 p. 62 label to the passage column and ledger quote. |
| 102 | p. 41 | p. 43 (PDF p. 43) | Search `.verify/text/pcaf.txt` for `This principle defines that the attribution factor`; page marker printed p. 43. |
| 166 | printed p. 62 (PDF p. 64) | printed p. 12 (PDF p. 14) | Search `.verify/text/ghgp-s2.txt` for `Companies should disclose key features of contractual instruments` and `Companies shall specify which method is used`; both sentences are on printed p. 12 (PDF p. 14). |
| 172 | printed p. 74 (PDF p. 76) | printed p. 75 (PDF p. 77) | Search `.verify/text/ghgp-s3.txt` for `Companies are required to report a description of the types and sources of data` and `Companies are required to report a description of the data quality`; both are on printed p. 75 (PDF p. 77). |
| 186 | printed pp. 60-62 (PDF pp. 62-64) | printed p. 63 (PDF p. 65) | Search `.verify/text/ghgp-s2.txt` for `The environmental integrity of the market-based method`, `Criteria 1. Conveying GHG emission rate claims` and `weakens the ability for consumer decisions to influence market supply`; all are on printed p. 63 (PDF p. 65). The separate residual-mix clause `may result in double counting between electricity consumers` also prints on p. 60 and p. 65; the ledger source note records p. 65 (PDF p. 67). |

The proposal sheet labels and the ledger quote/source-page labels were changed
accordingly. The ledger `page` fields that mirror the sentence citations were
left untouched (for example row 102 still names p. 41 in the sentence).

## Group 1 — source without extractable text: 60, 91, 173

The three rows were marked source-unreadable only because the `.verify/text/`
extract was missing. A textual version exists: the held PDFs themselves carry
selectable text layers. The tool now reads those layers directly.

| ID | Source | Textual version found? | Passage verification |
|---:|---|---|---|
| 60 | GHGP-ICT, `.verify/sources/ghgp-ict.pdf` | Yes, PDF text layer | `This chapter forms part of the ICT Sector Guidance...` is on printed p. 2-5 (PDF p. 43), §2.1.1. Verified; no longer in a failure group. |
| 91 | ITU-L1420, `.verify/sources/itu-l1420.pdf` | Yes, native PDF text layer | `If reported emissions including scope 3 are intended to be used for aggregation purposes...` is on printed p. 16 (PDF p. 22), §8.8.5 (`Aggregation of emissions between organizations`). Verified; no longer in a failure group. |
| 173 | GHGP-ICT, `.verify/sources/ghgp-ict.pdf` | Yes, PDF text layer | `2.3 Establishing the scope of a TNS GHG inventory`, `2.3.1 Defining the functional unit` and `In defining the TNS functional unit...` are on printed p. 2-7 (PDF p. 45); the headings also appear in the contents on p. 2-2 (PDF p. 40). Verified; no longer in a failure group. |

No passage is marked `non verificabile con gli strumenti attuali` (not
verifiable with current tools): for each of the three, a text layer of the
same source exists and yields the passage. `ISO-IEC-30134-2` is still a
metadata-only source with no full text held, but proposals 183 and 187 also
cite readable GHGP-S3 pages, so no proposal rests on it alone.

## Group 2 — readable source, passage absent at the named page: 32, 73, 77, 129

A tolerant whole-document search (collapsed spaces and line breaks, hyphen
and token matching) was run on the held source, including the XLSX workbook
cells.

| ID | Source and named location | Result of whole-document search | Outcome |
|---:|---|---|---|
| 32 | DESNZ-2026, worksheets `WTT- UK electricity` and `WTT- fuels` rows 4-7 | Both quoted sentences are verbatim in the workbook: each sheet has `A6` = `Scope:`, `B6` = `Scope 3`, and `A8` carries the WTT guidance sentence. The extracted `.verify/text/desnz-2026.txt` had omitted rows 8 and the guidance cells. | **Elsewhere in the source, verbatim** (not paraphrased). The tool now reads the workbook and row 32 is found; it leaves the `not found` group. |
| 73 | GHGP-S3, §5.5 Categories 1-2 | `Category 2: Capital goods...` is verbatim on printed p. 39 (PDF p. 41); `Category 1: Purchased goods and services...` is verbatim on printed p. 38 (PDF p. 40). The sheet quote puts Category 2 before Category 1 and truncates Category 1 at `Pu...`; no contiguous passage joins them. | **Elsewhere in the same document**, two separate sentences in reverse page order; not paraphrased, but the combined quotation is not a contiguous source passage; remains `not found`. |
| 77 | ITU-L1024, Tables 29-30, p. 20 | Both sentences are verbatim on printed p. 20 (PDF p. 26). The source prints `As shown in Table 29...` first, then `In summary...`; the sheet quote reverses that order and joins them. | **Elsewhere on the same cited page**, reordered; not paraphrased, but the combined quotation is not contiguous; remains `not found`. |
| 129 | ESRS-2026-1563, ESRS E1-8 AR 24(e); ESRS 2 GDR-M para. 49(a) | AR 24(e) appears verbatim (with its continuation about the three-year inventory update) on printed p. 74; GDR-M para. 49(a) appears verbatim (with the metric, unit and methodology wording) on printed p. 51. The sheet quote splices `(e)` and `49(a)` with `...` and drops surrounding words. | **Elsewhere in the same document**, two pages p. 74 and p. 51; the combined passage is assembled/truncated, not a verbatim contiguous quotation; remains `not found`. No rewriting was done. |

## Group 3 — passages awaiting the owner’s decision: 175, 177, 182

These are absence claims, not verbatim quotations. The tool now separates them
as `passage to decide`; none was rewritten or replaced.

### 175

Current sentence and citations:

> For cloud services, add the provider's allocation method and the share of the service used. `[EU-DC-2024, Annex II]` `[GHGP-S3, §7.3]`

Why the cited source does not say it: EU-DC-2024 Annex II (printed pp. 8-14)
lists data-centre KPIs (energy, water, ICT capacity, traffic) and does not
address cloud-service allocation methods; GHGP-S3 §7.3 (printed pp. 75-77)
defines primary and secondary data and data-quality indicators, without a
requirement for a provider's allocation method or a share of service used.

### 177

Current sentence and citations:

> A company can report such a metric internally, but should state those assumptions before comparing it across operators. `[GHGP-S3, §7.3]`

Why the cited source does not say it: GHGP-S3 §7.3 (printed pp. 75-77) covers
data-quality indicators and primary/secondary data; it does not address AI
workload metrics, training versus inference, or cross-operator comparison of
such metrics.

### 182

Current sentence and citations:

> For AI, it also states the hardware mix, the assumed lifetime and whether training and inference are separated. `[GHGP-S3, ch. 11]` `[EU-DC-2024, Annex IV]`

Why the cited source does not say it: GHGP-S3 chapter 11 (printed
pp. 118-123) lists scope 3 reporting requirements and does not mention AI
hardware mix, assumed lifetime, or training versus inference; EU-DC-2024
Annex IV (printed pp. 16-17) lists publicly available data-centre indicators
and does not mention AI.

## Tool and check results

`python3 tools/check_proposal_quotes.py --check` now reports:

```text
Proposals read: 68
Found at named page: 62 (includes 22 with no page named, found in the cited source)
Found on another page: 0
Not found: 3
Source unreadable: 0
Passage to decide: 3
FAIL: 3 not found, 0 source unreadable, 3 passage(s) to decide.
```

Exit status: 1.

`bash check_all.sh` was run in full in this workspace. It exited with status 1
at the pre-existing `table exports` check, before reaching the proposal-quotes
step, because `dist/tables.json` and `dist/tables.sha256` are stale against the
bibliography source hash from an earlier commit (`export_tables.py --check`
reports the same two errors). Its actual output:

```text
OK: 28 documents, 339 chunks, 89 bibliography keys, all cited; dist/corpus.jsonl, dist/bibliography.json, dist/manifest.json, dist/routing.json and dist/corpus.md are current.
CHECK: corpus build — exit 0 — 0s
OK: dist/corpus.jsonl, manifest.json, routing.json and bibliography.json validate against dist/corpus.schema.json; 339 chunks, 28 documents, 89 bibliography entries.
CHECK: corpus exports — exit 0 — 1s
OK: 33 corrections in /workspace/chats/754f3e1d005b0aef4ed683cd/dist/corrections.json.
CHECK: correction log — exit 0 — 0s
ERROR: /workspace/chats/754f3e1d005b0aef4ed683cd/dist/tables.json: stale; run python3 tools/export_tables.py
ERROR: /workspace/chats/754f3e1d005b0aef4ed683cd/dist/tables.sha256: stale; run python3 tools/export_tables.py
CHECK: table exports — exit 1 — 0s
```

`python3 tools/build_claim_check_queue.py --check` passed
(`claim-check-queue.md is up to date`) and
`python3 tools/check_claim_check_consistency.py` passed (`OK: claim-check
queue consistent with proposal sheet, signature sheet and corpus`).
