# Claim-queue proof audit — 2026-12-14

First run of `tools/check_claim_queue_proof.py` on `docs/reports/claim-check-queue.json`
(272 recorded checks).

## Defects by type (first run)

| Defect type | Rows |
|---|---:|
| positive without page or source page | 0 |
| positive without exact quote | 0 |
| negative without what the passage treats | 0 |
| not checkable without the missing document | 0 |
| **Total** | **0** |

## Closing

No row needed closing. Every positive verdict (205 rows: 191 supported, 14 locator
wrong) already carries a proof page in `source_page` (or in `page`) plus the exact
quote; every negative verdict (63 rows: 45 overstated, 18 unsupported) carries the
sentence that says what the cited passage actually treats in `reason`; every
not-checkable verdict (4 rows) carries the missing document in `reason`.

The 108 rows whose derived `page` field is empty are not defects: their inline
citation names a chapter or a section, not a page, so the derived field is empty
by design, and the proof page is recorded in `source_page`. The guardian accepts
either field for the page requirement.

## Final

After the audit: 0 defects of every type. Guardian passes.
