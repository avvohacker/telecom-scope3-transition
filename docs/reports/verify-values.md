# Numerical value check — 2026-12-10

Command: `python3 tools/verify_values.py --text-dir .verify/text`

The check is anchored to the source card. A value away from its anchor is a mismatch, not an `ok`. A missing text file is `never-verified`.

| ID | Citation key | Value | Page | Verdict | Detail |
|---|---|---:|---:|---|---|
| telenor-2025-s3-total | TELENOR-2025 | 1097573 | 94 | ok | value 1097573 found in page 94 near the anchor: - The emissions tables of the sustainability statement. Scope 3 totals 1,097,573 tCO2e for 2025, against 1,011,614 for 2024 and 1,137,140 for 2023 (PDF p. 94);  |
| telia-2025-s3-total | TELIA-AR-2025 | 579277 | 86 | ok | value 579277 found in page 86 near the anchor: - The ESRS E1-6 table of gross Scopes 1, 2 and 3 with a 2018 base year, 2024, 2025 and the 2028 and 2030 target years in the same row (PDF p. 86). Scope 3 is 57 |
| tele2-2025-s3-total | TELE2-2025 | 240827 | 74 | ok | value 240827 found in page 74 near the anchor: - The Scope 3 inventory by category for 2025, 2024 and 2019, with the share of each category (PDF p. 74). Scope 3 totals 240,827 tCO2e in 2025, 244,385 in 2024  |
| kddi-2025-s3-non-consolidated | KDDI-2025 | 5392175 | 86 | ok | value 5392175 found in page 86 near the anchor: - Non-consolidated: Scope 1 5,350, Scope 2 632,623 and Scope 3 5,392,175 tCO2e for FY25.3, against Scope 3 of 4,974,398 tCO2e for FY24.3. |
| chunghwa-2025-s3-total | CHUNGHWA-2025 | 1706690.1409 | 30 | ok | value 1706690.1409 found in page 30 near the anchor: - Scope 1, Scope 2 and Scope 3 in one place: 18,253.1898, 578,527.4177 and 1,706,690.1409 tCO2e for 2025, and a Scope 1+2 total of 596,780.6075 tCO2e (PDF pp. 3 |
| desnz-2026-cr-78-i59 | DESNZ-2026 | 9.00687 | 59 | ok | value 9.00687 found in page 59 near the anchor: Waste disposal row 59, WEEE - mixed, column I (Landfill) kgCO2e per tonne |
| desnz-2026-vr-38-i59 | DESNZ-2026 | 9.00687 | 59 | ok | value 9.00687 found in page 59 near the anchor: Waste disposal row 59, WEEE - mixed, column I (Landfill) kgCO2e per tonne |
| desnz-2026-dn-01-i59 | DESNZ-2026 | 9.00687 | 59 | ok | value 9.00687 found in page 59 near the anchor: Waste disposal row 59, WEEE - mixed, column I (Landfill) kgCO2e per tonne |
| desnz-2026-rn-06-e25 | DESNZ-2026 | 0.13096 | 25 | ok | value 0.13096 found in page 25 near the anchor: \| UK electricity \| Electricity generated \| 0.13096 \| kgCO2e per kWh \| |
| desnz-2026-vr-34-e25 | DESNZ-2026 | 0.13096 | 25 | ok | value 0.13096 found in page 25 near the anchor: \| UK electricity \| Electricity generated \| 0.13096 \| kgCO2e per kWh \| |
| desnz-2026-cr-42-i52 | DESNZ-2026 | 520.58 | 52 | ok | value 520.58 is 520.58023 rounded to 2 decimal places (source prints 5) in page 52 near the anchor: Waste disposal row 52, Commercial and industrial waste, column I (Landfill) kgCO2e per tonne |
| desnz-2026-vr-35-i52 | DESNZ-2026 | 520.58 | 52 | ok | value 520.58 is 520.58023 rounded to 2 decimal places (source prints 5) in page 52 near the anchor: Waste disposal row 52, Commercial and industrial waste, column I (Landfill) kgCO2e per tonne |
| desnz-2026-cr-55-e25 | DESNZ-2026 | 0.13096 | 25 | ok | value 0.13096 found in page 25 near the anchor: \| UK electricity \| Electricity generated \| 0.13096 \| kgCO2e per kWh \| |
| desnz-2026-vr-33-e25 | DESNZ-2026 | 0.13096 | 25 | ok | value 0.13096 found in page 25 near the anchor: \| UK electricity \| Electricity generated \| 0.13096 \| kgCO2e per kWh \| |
| desnz-2026-rn-04-e25 | DESNZ-2026 | 0.13096 | 25 | ok | value 0.13096 found in page 25 near the anchor: \| UK electricity \| Electricity generated \| 0.13096 \| kgCO2e per kWh \| |
| desnz-2026-cr-76-e25 | DESNZ-2026 | 0.13096 | 25 | ok | value 0.13096 found in page 25 near the anchor: \| UK electricity \| Electricity generated \| 0.13096 \| kgCO2e per kWh \| |
| desnz-2026-c11-03-e25 | DESNZ-2026 | 0.13096 | 25 | ok | value 0.13096 found in page 25 near the anchor: \| UK electricity \| Electricity generated \| 0.13096 \| kgCO2e per kWh \| |
| desnz-2026-vr-32-e25 | DESNZ-2026 | 0.13096 | 25 | ok | value 0.13096 found in page 25 near the anchor: \| UK electricity \| Electricity generated \| 0.13096 \| kgCO2e per kWh \| |
| desnz-2026-cr-40-d57 | DESNZ-2026 | 0.07835 | 57 | ok | value 0.07835 found in page 57 near the anchor: Freighting goods row 57, Articulated (>33t), column D kgCO2e per tonne-kilometre |
| desnz-2026-cr-52-d54 | DESNZ-2026 | 0.17265 | 54 | ok | value 0.17265 found in page 54 near the anchor: \| Passenger vehicles \| Average car \| 0.17265 \| kgCO2e per vehicle-kilometre \| |
| desnz-2026-vr-36-d54 | DESNZ-2026 | 0.17265 | 54 | ok | value 0.17265 found in page 54 near the anchor: \| Passenger vehicles \| Average car \| 0.17265 \| kgCO2e per vehicle-kilometre \| |
| desnz-2026-en-01-d54 | DESNZ-2026 | 0.17265 | 54 | ok | value 0.17265 found in page 54 near the anchor: \| Passenger vehicles \| Average car \| 0.17265 \| kgCO2e per vehicle-kilometre \| |
| desnz-2026-cr-45-e27 | DESNZ-2026 | 0.15282 | 27 | ok | value 0.15282 found in page 27 near the anchor: Business travel- air row 27, Long-haul, Average passenger, column E (with radiative forcing) kgCO2e per passenger-kilometre |

## Summary

- ok: 23
- mismatch: 0
- not-locatable: 0
- never-verified: 0

## Missing source texts

None: every entry had an extracted text file.

A missing text is not a value finding. It means the repository has no extracted text for that source, so the value was not checked.

