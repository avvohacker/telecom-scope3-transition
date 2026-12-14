# Coverage proof audit — 2026-12-14

First run of `tools/check_coverage_proof.py` on `docs/reports/evidence-coverage.md`,
before completing any row.

## Defects by type (first run)

| Defect type | Rows |
|---|---:|
| positive without page and exact quote | 7 |
| negative without what the passage treats | 0 |
| not verifiable without the missing document | 0 |
| **Total** | **7** |

All 7 are the `GHGP-S3-ISO-2026` citations on `corpus/01-scopes-boundaries-consolidation.md:101`,
declared supported in `docs/reports/draft-citation-audit.md` but carrying no page or quote in
the register.

## Completion

The 7 rows were completed with the page and the exact quote from the held presentation
(`sources/ghgp/ghgp-s3-twg-2026-10-08.md`, 840,018 bytes, SHA `544b8e6f...`),
via `tools/build_evidence_coverage.py`. The 9 not-verifiable citations are left as they are:
they need documents the repository does not hold (IEA account, JRC edition decision,
Ericsson 403, GSMA Intelligence account, ISO standard sold).

## Final

After completion: 0 defects of every type.
