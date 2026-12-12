# Integrity Audit of 136 Source Cards (Updated with Full Coverage)

**Audit date:** 2026-12-08, counts refreshed 2026-12-09
**Total cards:** 136 (all source Markdown files under `sources/` that declare an `id` in their front matter)
**Note:** The previous version of this audit covered only 87 cards as cited in `coverage.md`. This updated version includes all 136 source cards in the repository, providing complete coverage.

## Key Finding: 136 Source Cards Total

The repository contains **136 source cards** under `sources/`, organized in subdirectories by vendor/organization, plus two index files (`README.md`, `cycle-index.md`) that are not cards because they have no front matter. This is the complete set, superseding the prior 87-card audit that only covered keys cited in `coverage.md`.

## Full Coverage Breakdown

- **Total source cards:** 136
- **Keys cited in `coverage.md`:** 87 (subset of the 136)
- **Uncited cards:** 49 (sources present but not referenced in the coverage table)
  - **Retirement candidates:** 10 of the 49 appeared in `docs/sources/card-classification.json`, a hand-kept list of 21 cards (one entry, `cycle-index`, is not a card) that was removed on 2026-12-12; the register now computes the list from the corpus
  - **Other uncited cards:** 39

## Two-Column Verification Register

The verification register (`docs/sources/verification.md`) uses two distinct columns:

| Column | Source | Description |
|--------|--------|-------------|
| **card** | Front-matter | State derived from card front-matter: complete, incomplete, metadata-only, no-url |
| **verdict** | `verification-state.json` | Verdict from verification state file: ok, mismatch, unreachable, wrong-endpoint, no-url, never-verified |

Verdict counts (2026-12-09 run, 136 cards): ok: 74, mismatch: 6, unreachable: 23, wrong-endpoint: 15, no-url: 18, never-verified: 0, total: 136.

## Citation Key Coverage (`coverage.md`)

`coverage.md` tracks 87 cited keys out of 136 total source cards. The remaining 49 cards are uncited but may represent legitimate source data not included in the citation tracking system.

## Verification State (`verification-state.json`)

Contains per-card verdicts derived from PDF download verification (or front-matter inference when downloads are not possible). Cards without verified verdicts are marked `never-verified`.

## Recommendations

1. **Review uncited cards:** the 49 uncited cards are listed for the owner; 10 of them are already named as retirement candidates, the other 39 are not.

2. **Update `coverage.md`:** Consider adding keys for legitimate support cards if they should be tracked, or remove residual cards if they are deemed unnecessary.

3. **Maintain verification-state.json:** Re-run `tools/verify_sources.py --output-state docs/sources/verification-state.json` periodically to keep verdicts current.

4. **No cards deleted:** Per requirements, no source cards are removed; uncited cards are listed for owner decision.

## Verification Tool: `tools/build_verification.py`

Generates `docs/sources/verification.md` from source card front matter and the verification state file. Supports `--check` mode to exit 0 if content unchanged, 1 if drifted.

## Appendix: Verdict Distribution

| Verdict | Count |
|---------|-------|
| ok | 74 |
| mismatch | 6 |
| unreachable | 23 |
| wrong-endpoint | 15 |
| no-url | 18 |
| never-verified | 0 |
| **Total** | **136** |
