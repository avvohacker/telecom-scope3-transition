# DESNZ consumed electricity: the methodology paper prints 0.14396, the workbook cells sum to 0.14395

No corpus value changes in this decision. Both figures are already in the
corpus; this note records why they are not the same quantity.

Source cards: `desnz-2026` (workbook, SHA-256
`b5c4f2f86cdc74707337b2fb013b44ded189a1b528f5e29ea99856ba65ae0205`) and
`desnz-2026-methodology` (methodology paper, SHA-256
`e15e575e3d54c75a723e32b7aebcbd4e294abe39267d585d6daa231fc5cbd7d7`).

## Printed forms

- Workbook, "UK electricity"!E25 = 0.13096 kgCO2e per kWh (generated).
- Workbook, "Transmission and distribution"!E22 = 0.01299 kgCO2e per kWh
  (grid losses). Their sum is 0.14395.
- Methodology paper, PDF p. 34, defines the consumed factor as generated
  plus losses. PDF p. 35, historical table, 2025 row, prints the total
  under "For electricity CONSUMED (includes grid losses)" as 0.14396
  (line: `0.14227 0.00074 0.00095 0.14396 15.5%`). The same total is
  printed on PDF p. 150.

The corpus keeps 0.14396 as the published consumed figure and records
the sum of the two workbook cells as 0.14395. The one-unit gap in the
fifth decimal is between a printed total in the methodology paper and a
sum of two printed workbook cells.
