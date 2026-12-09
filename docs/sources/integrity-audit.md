# Integrity Audit of 131 Source Cards (Updated with Full Coverage)

**Audit date:** 2026-12-08, counts refreshed 2026-12-09
**Total cards:** 131 (all source Markdown files under `sources/` that declare an `id` in their front matter)
**Note:** The previous version of this audit covered only 87 cards as cited in `coverage.md`. This updated version includes all 131 source cards in the repository, providing complete coverage.

## Key Finding: 131 Source Cards Total

The repository contains **131 source cards** under `sources/`, organized in subdirectories by vendor/organization, plus two index files (`README.md`, `cycle-index.md`) that are not cards because they have no front matter. This is the complete set, superseding the prior 87-card audit that only covered keys cited in `coverage.md`.

## Full Coverage Breakdown

- **Total source cards:** 131
- **Keys cited in `coverage.md`:** 87 (subset of the 131)
- **Uncited cards:** 44 (sources present but not referenced in the coverage table)
  - **Retirement candidates:** 10 of the 44 appear in `docs/sources/card-classification.json`, a list of 21 cards (one entry, `cycle-index`, is not a card)
  - **Other uncited cards:** 34

## Two-Column Verification Register

The verification register (`docs/sources/verification.md`) uses two distinct columns:

| Column | Source | Description |
|--------|--------|-------------|
| **card** | Front-matter | State derived from card front-matter: complete, incomplete, metadata-only, no-url |
| **verdict** | `verification-state.json` | Verdict from verification state file: ok, mismatch, unreachable, wrong-endpoint, no-url, never-verified |

Verdict counts (2026-12-07 run, 131 cards): ok: 70, mismatch: 8, unreachable: 20, wrong-endpoint: 15, no-url: 18, never-verified: 0, total: 131.

## Citation Key Coverage (`coverage.md`)

`coverage.md` tracks 87 cited keys out of 131 total source cards. The remaining 44 cards are uncited but may represent legitimate source data not included in the citation tracking system.

## Verification State (`verification-state.json`)

Contains per-card verdicts derived from PDF download verification (or front-matter inference when downloads are not possible). Cards without verified verdicts are marked `never-verified`.

## Recommendations

1. **Review uncited cards:** the 44 uncited cards are listed for the owner; 10 of them are already named as retirement candidates, the other 34 are not.

2. **Update `coverage.md`:** Consider adding keys for legitimate support cards if they should be tracked, or remove residual cards if they are deemed unnecessary.

3. **Maintain verification-state.json:** Re-run `tools/verify_sources.py --output-state docs/sources/verification-state.json` periodically to keep verdicts current.

4. **No cards deleted:** Per requirements, no source cards are removed; uncited cards are listed for owner decision.

## Verification Tool: `tools/build_verification.py`

Generates `docs/sources/verification.md` from source card front matter and the verification state file. Supports `--check` mode to exit 0 if content unchanged, 1 if drifted.

## Appendix: Verdict Distribution

| Verdict | Count |
|---------|-------|
| ok | 70 |
| mismatch | 8 |
| unreachable | 20 |
| wrong-endpoint | 15 |
| no-url | 18 |
| never-verified | 0 |
| **Total** | **131** |
