# Ledger value check — Verification register: figures, locators and residual estimates

Ledger: `docs/numbers/verification.json`  
Page: `docs/numbers-verification.html`

| ID | Card | Row | Value | Page | Verdict | Citation | Detail |
|---|---|---|---:|---|---|---|---|
| vr-02 | desnz-2026-methodology | UK grid electricity, consumed, as printed in the methodology paper | 0.14396 | DESNZ 2026 methodology paper, PDF page 35, historical table, 2025 row, total under 'For electricity CONSUMED (includes grid losses)'; the workbook prints no consumed cell (UK electricity!E25 = 0.13096 plus Transmission and distribution!E22 = 0.01299 = 0.14395) | mismatch | 0.14396 kgCO2e | value 0.14396 found in page 35 but not near the anchor: - Page 35, historical table, 2025 row, prints the consumed total as 0.14396 kgCO2e per kWh, in the column headed "For electricity CONSUMED (includes grid losses |
| vr-12 | gsma-mnz-2025 | Electricity use, 2023, GSMA Mobile Net Zero 2025 | 290 | PDF page 6, Executive summary | ok | 290 TWh | value 290.0 found in page 6 near the anchor: Electricity use, 2023, GSMA Mobile Net Zero 2025 TWh TWh |
| vr-13 | gsma-mnz-2026 | Electricity use, 2024, GSMA Mobile Net Zero 2026 | 300 | PDF page 5, Executive summary | ok | 300 TWh | value 300.0 found in page 5 near the anchor: Electricity use, 2024, GSMA Mobile Net Zero 2026 TWh TWh |
| vr-14 | gsma-mnz-2025 | Renewable electricity purchased, 2023 | 54 | PDF page 33, figure on renewable purchases | ok | 54 TWh | value 54.0 found in page 33 near the anchor: Renewable electricity purchased, 2023 TWh TWh |
| vr-15 | iea-energy-ai | Data-centre electricity, 2024, IEA | 415 | PDF page 63, chapter 2 | ok | 415 TWh | value 415.0 found in page 63 near the anchor: Data-centre electricity, 2024, IEA TWh TWh |
| vr-16 | iea-energy-ai | Data-centre electricity, 2030 Base Case, IEA | 945 | PDF page 63, chapter 2 | ok | 945 TWh | value 945.0 found in page 63 near the anchor: Data-centre electricity, 2030 Base Case, IEA TWh TWh |
| vr-18 | equinix-2025 | Equinix Scope 1+2 subtotal, 2023 | 273970 | PDF page 3, Section 1: Environment | ok | 273,970 tCO2e | value 273970.0 found in page 3 near the anchor: Equinix Scope 1+2 subtotal, 2023 tCO2e tCO2e |
| vr-19 | equinix-2025 | Equinix Scope 1+2 subtotal, 2024 | 273263 | PDF page 3, Section 1: Environment | ok | 273,263 tCO2e | value 273263.0 found in page 3 near the anchor: Equinix Scope 1+2 subtotal, 2024 tCO2e tCO2e |
| vr-20 | equinix-2025 | Equinix Scope 1+2 subtotal, 2025 | 264179 | PDF page 3, Section 1: Environment | ok | 264,179 tCO2e | value 264179.0 found in page 3 near the anchor: Equinix Scope 1+2 subtotal, 2025 tCO2e tCO2e |

## Summary

- ok: 8
- mismatch: 1
- not-locatable: 0
- never-verified: 0
