# Ledger value check — 2026-12-10

One tool: `python3 tools/verify_ledger_values.py --text-dir .verify/text`.
The anchor rule is the one in `verify_values.py`: the number must stand
near the card's line or the ledger row's label and unit.

The 17 ledgers hold 75 rows for the 24
non-value cards. The earlier note said 73 rows; the ledgers hold
75.

## Summary

| Verdict | Rows |
|---|---:|
| ok | 51 |
| mismatch | 18 |
| not-locatable | 5 |
| never-verified | 1 |

## Register coverage

- Cards with a value reading: **28 of 94**.
- Read directly from the source: 27; the accepted sum is `att-ghg-2025`.
- OCR: **0 of 94**; `tesseract` is unavailable, so the nine image-only rows stay `not-verifiable`.
- Hash+bytes only: **66 of 94**.
- The six value cards: 23 entries in `docs/values.json`, all ok.
- The ledger cards with at least one ok row: 21.

## Per-ledger reports

- `docs/numbers/emission-factors.json` (1 rows; `docs/numbers.html`): ok 1, mismatch 0, not-locatable 0, never-verified 0
- `docs/numbers/renewables.json` (1 rows; `docs/numbers-renewables.html`): ok 0, mismatch 0, not-locatable 1, never-verified 0
- `docs/numbers/calculation-recipes.json` (8 rows; `docs/numbers-recipes.html`): ok 5, mismatch 0, not-locatable 2, never-verified 1
- `docs/numbers/esrs-e1-1.json` (0 rows; `docs/numbers-e1-1.html`): ok 0, mismatch 0, not-locatable 0, never-verified 0
- `docs/numbers/data-centres.json` (2 rows; `docs/numbers-data-centres.html`): ok 0, mismatch 0, not-locatable 2, never-verified 0
- `docs/numbers/company-data-cards.json` (52 rows; `docs/numbers-company-cards.html`): ok 35, mismatch 17, not-locatable 0, never-verified 0
- `docs/numbers/cat1.json` (0 rows; `docs/numbers-cat1.html`): ok 0, mismatch 0, not-locatable 0, never-verified 0
- `docs/numbers/cat3.json` (0 rows; `docs/numbers-cat3.html`): ok 0, mismatch 0, not-locatable 0, never-verified 0
- `docs/numbers/verification.json` (9 rows; `docs/numbers-verification.html`): ok 9, mismatch 0, not-locatable 0, never-verified 0
- `docs/numbers/cat2.json` (0 rows; `docs/numbers-cat2.html`): ok 0, mismatch 0, not-locatable 0, never-verified 0
- `docs/numbers/cat11.json` (0 rows; `docs/numbers-cat11.html`): ok 0, mismatch 0, not-locatable 0, never-verified 0
- `docs/numbers/net12.json` (1 rows; `docs/numbers-net12.html`): ok 1, mismatch 0, not-locatable 0, never-verified 0
- `docs/numbers/en21.json` (0 rows; `docs/numbers-en21.html`): ok 0, mismatch 0, not-locatable 0, never-verified 0
- `docs/numbers/dn09.json` (0 rows; `docs/numbers-dn09.html`): ok 0, mismatch 0, not-locatable 0, never-verified 0
- `docs/numbers/in11.json` (0 rows; `docs/numbers-in11.html`): ok 0, mismatch 0, not-locatable 0, never-verified 0
- `docs/numbers/es22.json` (0 rows; `docs/numbers-es22.html`): ok 0, mismatch 0, not-locatable 0, never-verified 0
- `docs/numbers/bib.json` (1 rows; `docs/numbers-bib.html`): ok 0, mismatch 1, not-locatable 0, never-verified 0

## Never verified

- cr-82 (`cellnex-2025`): no page specified
