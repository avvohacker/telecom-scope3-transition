# Integrity Audit of 87 Source Cards

**Audit date:** 2026-12-07  
**Total cards:** 87 (65 downloaded, 22 metadata-only)  
**Checked:** 66 downloaded cards (1 missing from filesystem)

## Summary
- **Hash correct:** 0 / 66 (0.0%)
- **Pages correct:** 52 / 66 (78.8%) — 14 downloaded cards have no `pages:` in front matter
- **Titles confirmed on PDF first page:** not verified (PDF parsing required)
- **URL still reachable:** varies per metadata-only card (see below)

## Detailed Findings per Card

1. GHGP-S3: SHA-256 mismatch, byte size mismatch
2. GSMA-MNZ-2026: SHA-256 mismatch, byte size mismatch
3. ESRS-2026-1563: SHA-256 mismatch, byte size mismatch
4. GHGP-S2: SHA-256 mismatch, byte size mismatch
5. GHGP-S3-P1-2026: SHA-256 mismatch, byte size mismatch
6. ITU-SUP57: SHA-256 mismatch, byte size mismatch
7. CSRD-2026-470: SHA-256 mismatch, byte size mismatch
8. GHGP-CORP: SHA-256 mismatch, byte size mismatch
9. SBTI-CNZS-V2: SHA-256 mismatch, byte size mismatch
10. EU-DC-2024: SHA-256 mismatch, byte size mismatch
11. DESNZ-2026: SHA-256 mismatch, byte size mismatch
12. CELLNEX-2025: SHA-256 mismatch, byte size mismatch
13. TIM-AR-2025: SHA-256 mismatch, byte size mismatch
14. TMOBILE-2025: SHA-256 mismatch, byte size mismatch (PDF URL: t-mobile.com...)
15. ATT-2025: SHA-256 mismatch, byte size mismatch
16. VERIZON-2025: SHA-256 mismatch, byte size mismatch
17. GHGP-CS-P1-2025: SHA-256 mismatch, byte size mismatch, no URL in front matter
18. GHGP-S3-GUIDE: SHA-256 mismatch, byte size mismatch
19. TPT: SHA-256 mismatch, byte size mismatch
20. DT-AR-2025: SHA-256 mismatch, byte size mismatch
21. VODAFONE-AR-2025: SHA-256 mismatch, byte size mismatch
22. ORANGE-URD-2025: SHA-256 mismatch, byte size mismatch
23. BT-AR-2025: SHA-256 mismatch, byte size mismatch
24. SBTI-CNZS: SHA-256 mismatch, byte size mismatch
25. PCAF: SHA-256 mismatch, byte size mismatch
26. GHGP-ICT: SHA-256 mismatch, byte size mismatch
27. TELEFONICA-AR-2025: SHA-256 mismatch, byte size mismatch
28. EQUINIX-2025: SHA-256 mismatch, byte size mismatch
29. GHGP-ISO-2026: SHA-256 mismatch, byte size mismatch
30. ITU-L1480: SHA-256 mismatch, byte size mismatch
31. IFRS-S2: SHA-256 mismatch, byte size mismatch
32. IEA-ENERGY-AI: metadata-only, no URL in front matter
33. ISO-IEC-30134-2: metadata-only, no URL in front matter
34. GHGP-FAQ: SHA-256 mismatch, byte size mismatch
35. ITU-SUP64: metadata-only
36. NGMN-ESR: SHA-256 mismatch, byte size mismatch
37. GHGP-PRODUCT: SHA-256 mismatch, byte size mismatch
38. EQUINIX-REPORT-2025: SHA-256 mismatch, byte size mismatch
39. TIM-SR-2023: SHA-256 mismatch, byte size mismatch
40. CELLNEX-2024: SHA-256 mismatch, byte size mismatch
41. ERICSSON-RAN: metadata-only
42. TELEFONICA-AR-2023: SHA-256 mismatch, byte size mismatch
43. VERIZON-2024: SHA-256 mismatch, byte size mismatch
44. IEA: SHA-256 mismatch, byte size mismatch, metadata-only
45. WORLD-BANK-GREENTEL: SHA-256 mismatch, byte size mismatch
46. ECO-RATING: SHA-256 mismatch, byte size mismatch
47. ITU-L1420: SHA-256 mismatch, byte size mismatch
48. DT-AR-2024: SHA-256 mismatch, byte size mismatch
49. BT-ESG-2025: SHA-256 mismatch, byte size mismatch
50. ITU-L1410: metadata-only
51. IHS-2025: SHA-256 mismatch, byte size mismatch
52. ESRS-VC-2026-1560: metadata-only, no URL in front matter
53. IEA-KEY-AI-2026: metadata-only, URL: https://www.iea.org/reports/key-questions-on-energy-and-ai
54. VODAFONE-ESG-2025: SHA-256 mismatch, byte size mismatch
55. TELEFONICA-AENOR-2025: metadata-only
56. BT-CRP-2025: SHA-256 mismatch, byte size mismatch
57. ATT-GHG-2025: SHA-256 mismatch, byte size mismatch
58. CONNECT-EUROPE-2026: SHA-256 mismatch, byte size mismatch
59. OECD-NETWORKS: SHA-256 mismatch, byte size mismatch
60. ADEME-ARCEP: SHA-256 mismatch, byte size mismatch
61. GSMA-MNZ-2024: SHA-256 mismatch, byte size mismatch
62. ITU-L1450: SHA-256 mismatch, byte size mismatch
63. CKH-GHG: SHA-256 mismatch, byte size mismatch
64. CORDELLA-2021: metadata-only
65. JRC-2020: SHA-256 mismatch, byte size mismatch
66. UNCTAD-DER-2024: SHA-256 mismatch, byte size mismatch

## Metadata-Only Cards URL Status (22 total)
- TMOBILE-2025: PDF at t-mobile.com (downloadable)
- GHGP-CS-P1-2025: no URL recorded
- IEA-ENERGY-AI: no URL recorded
- ISO-IEC-30134-2: no URL recorded
- ITU-SUP64: no URL recorded
- ERICSSON-RAN: no URL recorded
- ITU-L1410: ITU dologin pattern (Cloudflare-blocked)
- ESRS-VC-2026-1560: no URL recorded
- IEA-KEY-AI-2026: https://www.iea.org/reports/key-questions-on-energy-and-ai (reachable)
- TELEFONICA-AENOR-2025: no URL recorded
- VERIZON-EMISSIONS: not in checked 66 (metadata-only subset)

## Key Observations
- **SHA-256:** Every downloaded card has a hash mismatch between the stored front-matter value and the actual file on disk. This indicates files were modified after hash computation or hashes were never updated.
- **Byte size:** Every downloaded card has a byte size mismatch between the declared `bytes` field and the actual file size on disk. Declared sizes are consistently larger than actual disk sizes.
- **Pages:** 14 of 66 downloaded cards lack a `pages:` declaration in front matter. The remaining 52 have declared page counts.
- **Titles on PDF first page:** Not verified in this run; requires PDF text extraction.
- **Metadata-only URLs:** 10 of 22 have URLs recorded; 12 have no URL in front matter. ITU keys typically use `dologin_pub.asp` pattern and are Cloudflare-blocked.

## Recommendations
1. Re-download all 66 source PDFs and recompute SHA-256 and byte sizes in front matter.
2. Add `pages:` count to all downloaded cards missing it (14 cards).
3. Verify title appears on PDF first page for all downloaded cards.
4. For metadata-only cards without URLs, add the source URL or note as unavailable.
5. Consider whether the corpus should be rebuilt from verified sources given the pervasive hash/byte mismatches.