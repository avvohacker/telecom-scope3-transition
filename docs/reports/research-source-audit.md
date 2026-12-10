# Research source audit — `docs/research/`

Date: 2026-12-10

## Unresolved first

Two totals remain without a source page. They are not removed and not replaced
by the other total in the same row.

| # | File:line | Value | What the citations say |
|---:|---|---|---|
| 1 | `docs/research/operators-scope3-2025.md:9` | KDDI `10 370 447` (group) | Not printed in the source document; checked `[kddi-2025, p. 86]` |
| 2 | `docs/research/operators-scope3-2025.md:11` | Chunghwa `1 787 620` (Tracenable) | Not printed in the source document; checked `[chunghwa-2025, p. 30]` and `[chunghwa-2025, p. 32]` |

The KDDI card records 5,060,794 and 5,392,175 at p. 86 and says the group total
10,370,447 does not occur in the PDF. The Chunghwa card records 1,706,690.1409
at pp. 30, 32 and 95, and says 1,787,620 never occurs. The research file keeps
both unverified totals visible.

## Four counts

The claim unit is one operator row. Coverage counts and category ranges are
method descriptions, not total claims, so they are outside these four counts.

| Result | Claims |
|---|---:|
| Confirmed | 3 |
| Wrong page | 0 |
| Source absent | 0 |
| Text not found | 2 |
| **Total** | **5** |

At the level of the seven Scope 3 totals, the split is 5 confirmed and 2 text
not found. KDDI and Chunghwa contain one confirmed total and one total that is
not printed. The row-level table counts each of those rows once as text not
found, so it does not double-count the confirmed value.

`Wrong page` is zero because the five rows had no page reference to correct; I
added the verified pages. `Source absent` is zero for the five row claims
because every row now names a card.

## Citations added

| Row | Citation added | Result |
|---|---|---|
| Telenor | `[telenor-2025, p. 94]` and `[telenor-2025, p. 95]` | Confirmed |
| Telia | `[telia-ar-2025, p. 86]` | Confirmed |
| KDDI | `[kddi-2025, p. 86]` for 5,060,794; `[kddi-2025, p. 86]` for the checked group value | Confirmed / text not found |
| Tele2 | `[tele2-2025, p. 74]` | Confirmed |
| Chunghwa | `[chunghwa-2025, p. 30]` and `[chunghwa-2025, p. 32]` for each value | Confirmed / text not found |

The header note in the research file now says:

> Coverage counts and category ranges describe the method. They are not Scope 3
> totals and have no page citation.

No page number was changed. No source was invented for the two totals that are
not printed.

## Test

`tests/test_research_citations.py` now checks 10 committed citations. It passes
6 tests:

- the committed research file cites only cards and pages that exist;
- the scanner reads a page citation;
- a missing card fails;
- a page beyond the card fails;
- a range whose end is beyond the card fails;
- a valid citation passes.

The test runs offline and reads the committed source cards. It does not need
the `.verify/text/` directory.

## Commands run

```text
python3 -m unittest discover -s tests -p 'test_research_citations.py' -v
python3 -m unittest discover -s tests -q
python3 tools/build_status.py --check
python3 tools/build_corpus.py --check
python3 tools/export_tables.py --check
python3 tools/check_site_structure.py
git diff --check
```

The six citation tests pass. The full Python suite passes 236 tests. The
source-status, corpus, table-export and site-structure checks pass.
