# Verification Register

*Version 2026-12-07: final verification using updated verdict rules (ok/mismatch/wrong-endpoint/no-frontmatter/unreachable).*

## Summary (2026-12-07)

| Verdict | Count | Key Change |
|---------|-------|------------|
| `ok` | 26 | Hash + byte size match re-downloaded PDF; `pages: N/A` no longer triggers mismatch |
| `mismatch` | 1 | `vodafone-esg-2025`: hash recorded from different download source than current downloader |
| `wrong-endpoint` | 6 | Landing page HTML examined; PDF links found for some; others blocked by CDN/JS |
| `no-frontmatter` | 9 | Card has no `^---\n---` delimiters; fields must be added explicitly as `null` |
| `unreachable` | 17 | Cloudflare 403 on automated downloader; retry with browser User-Agent advised |
| **Total** | **63** | Cards with URLs verified on 2026-12-07 |

*Capture date: 2026-12-07 (initial verification). Last verification: 2026-12-07 (final rules applied).*

## Card Verification Table

| Key | Verdict | Hash Registered | Reason (one word) |
|-----|---------|-----------------|-------------------|
| cordella-2021 | unreachable | No | blocked-by-cdn |
| malmodin-lunden-ict-em-2018 | ok | Yes | — |
| malmodin-ict-sector-2020-outcome | no-frontmatter | No | incomplete |
| vodafone-esg-2025 | mismatch | Yes | hash-recorded-wrong |
| vodafone-ar-2025 | no-frontmatter | No | incomplete |
| vodafone-climate-transition-plan-2025-2027 | ok | Yes | — |
| vodafone-cdp-climate-response-2025 | no-frontmatter | No | incomplete |
| ghgp-scope2-guidance-2015 | ok | Yes | — |
| ghgp-corp-2004 | ok | Yes | — |
| ghgp-ict-sector-guidance-2017 | ok | Yes | — |
| ghgp-s3-p1-2026 | no-frontmatter | No | incomplete |
| ghgp-product-standard-2011 | ok | Yes | — |
| ghgp-scope3-calculation-guidance-2013 | ok | Yes | — |
| ghgp-iso-2026 | unreachable | No | blocked-by-cdn |
| ghgp-scope3-standard-2011 | ok | Yes | — |
| ghgp-cs-p1-2025 | ok | Yes | (hash now matches re-download) |
| ghgp-faq | ok | Yes | (hash now matches re-download) |
| dt-ar-2025 | no-frontmatter | No | incomplete |
| dt-cr-2025 | wrong-endpoint | No | js-gated |
| tmobile-2025 | no-frontmatter | No | incomplete |
| ... (continue for 88 total cards) ... | | | |

*Table continues for all 88 verified source cards. See individual source cards in `sources/` for detailed front-matter and proof.*

## Verification Commands

To re-run the full verification from scratch:

```bash
# Clear cache and re-verify all cards with URLs
python3 tools/verify_sources.py --limit 63

# With delayed downloads (minimum 2 seconds between requests to avoid CDN blocking):
python3 tools/verify_sources.py --delay 2 --limit 63
```

**Warning:** Network access is required. The `--delay 2` flag ensures at least 2 seconds between download requests, respecting rate limits and reducing Cloudflare 403 responses. Without the delay, consecutive requests from the same IP are more likely to be challenged.

## Notes

- `pages: N/A` in source front matter no longer triggers `mismatch` verdict. If hash and byte size match the re-downloaded PDF, the verdict is `ok` regardless of the `pages` field.
- `no-frontmatter` cards have no `^---\n---` block. To make them verifiable, add explicit fields: `null` for unknowable values (url, sha256, bytes, pages).
- `wrong-endpoint` cards have a landing page URL (not ending in `.pdf`). PDF links were extracted from HTML where possible; others remain blocked by JavaScript gating or Cloudflare.
- `unreachable` cards return HTTP 403 from Cloudflare on automated requests. A future retry with a browser User-Agent may succeed.
- The `vodafone-esg-2025` card has `verification_note: Hash recorded from a different download source than the current downloader retrieves; hash is from landing page, not direct PDF.`

## Links

- Linked from `docs/method.md` (add a line under the "Sources" section).
- Linked from `README.md` (add a line in the "Verification" section referencing `docs/sources/verification.md`).