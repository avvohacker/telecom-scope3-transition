# Claim-check sample re-check (20 supported rows)

Date: 2026-12-15.

This report re-checks a sample of twenty rows that currently carry the verdict
`supported`, as if they were new. The original verdict was not consulted before
the re-check; it was compared only afterwards.

## Extraction criterion (reproducible)

Population: the rows of `docs/reports/claim-check-queue.json` whose `verdict`
field equals `"supported"` (216 rows at the date above).

Selection (Python 3, standard library only):

```python
import json, random
d = json.load(open("docs/reports/claim-check-queue.json"))
supported = [c["order"] for c in d["checks"] if c.get("verdict") == "supported"]
random.seed(42)
sample = sorted(random.sample(supported, 20))
```

Anyone running this exact snippet against the same input file obtains the same
twenty order numbers:

`7, 8, 9, 29, 31, 36, 38, 47, 71, 76, 79, 84, 97, 150, 199, 215, 228, 238, 254, 255`

The rows are listed below in ascending order. For each row the source was
opened at the cited locator and the passage was read before the verdict below
was written.

## Results

Counts: 18 confirm the prior verdict `supported`; 2 diverge (orders 215 and 254).

| # | Order | Verdict | Notes |
|---:|---:|---|---|
| 1 | 7 | confirm | GSMA-MNZ-2026 p. 3 (116 operators, 85% of mobile connections) and p. 33 (more than 70% from four categories) print the sentence verbatim. |
| 2 | 8 | confirm | p. 14 prints the six categories at 92% of Scope 3; p. 33 prints "nearly 60% of operators disclosing 10 or more categories". |
| 3 | 9 | confirm | OECD p. 17 prints both shares (57% global, 79% France) and attributes the gap to the electricity mix, which is the boundary effect the sentence names. |
| 4 | 29 | confirm | GHGP-S3 §7.3 prints the representativeness indicators and Box 7.2 rates each one separately, i.e. not a single score. |
| 5 | 31 | confirm | GHGP-S3 ch. 6 prints "Companies shall account for all scope 3 emissions ... and disclose and justify any exclusions." |
| 6 | 36 | confirm | GSMA-MNZ-2026 p. 33 prints Category 1 at 37% of operators' Scope 3, the largest of the four categories that together exceed 70%. |
| 7 | 38 | confirm | GHGP-S3 §5.5 Category 2 prints "all upstream (i.e., cradle-to-gate) emissions". |
| 8 | 47 | confirm | GHGP-S3 §5.5 Category 4 prints inbound logistics, outbound logistics and third-party transport between a company's own facilities. |
| 9 | 71 | confirm | GHGP-S2 §7.5 prints the residual-mix requirement and the double-counting disclosure. |
| 10 | 76 | confirm | World Bank green telecom p. 13 lists basebands, radio modules, batteries, rectifiers and power equipment as refurbished-equipment examples for mobile operators. |
| 11 | 79 | confirm | ITU-T L.1037 §8 lists collection, transport, storage, dismantling, valorisation and final disposal; §8.3 covers transboundary movements and environmentally sound management. |
| 12 | 84 | confirm | GSMA-MNZ-2026 p. 33 prints Category 1 at 37% and Category 2 at 15%, a sum of 52%, and the four categories together above 70%. |
| 13 | 97 | confirm | DESNZ-2026 "Freighting goods" row 57 prints 0.07835 kgCO2e per tonne-kilometre for an articulated lorry over 33 tonnes. |
| 14 | 150 | confirm | ESRS-2026-1563 ESRS E1-6 para. 24(b) prints the coverage requirement where the target boundary diverges from the inventory; AR 16 prints the consistency requirement with E1-8. |
| 15 | 199 | confirm | GSMA-MNZ-2026 p. 33 prints "Category 1 accounting for 37% and Category 2 for 15", i.e. the approximate 52% the sentence uses. |
| 16 | 215 | DIVERGE | See below. |
| 17 | 228 | confirm | GSMA-MNZ-2026 p. 33 prints Category 1 at 37% and Category 2 at 15%, the GSMA side of the sentence; the AT&T shares are arithmetic on the KPI table and print identically on the Basis of Calculations p. 9. |
| 18 | 238 | confirm | CELLNEX-2025 printed p. 101 prints the table head "Retrospective Base year 2020 2025 2024 ..." with the restated 2024 note. |
| 19 | 254 | DIVERGE | See below. |
| 20 | 255 | confirm | GHGP-CORP ch. 3 prints the equity share and control (operational and financial) approaches as the consolidation rule. |

## Divergences

### Order 215

Sentence (corpus/reference/company-data-cards.md:200):

> The 2024 and 2025 reports follow the Corporate Sustainability Reporting
> Directive (CSRD), Italian Legislative Decree 125/24 and the European
> Sustainability Reporting Standards applicable to those years, which are the
> 2023 set; the revised ESRS (2026) apply from FY2027 and do not retroactively
> change these figures `[ESRS-2026-1563, Art. 3]`.

Passage read (ESRS-2026-1563, Article 3, Entry into force and application,
printed p. 3 / PDF p. 3):

> "This Regulation shall enter into force on 10 November 2026. It shall apply
> to the financial years beginning on or after 1 January 2027."

Why it does not hold: the cited locator (Art. 3) supports only the clause
"the revised ESRS (2026) apply from FY2027". The same sentence also asserts
that the reports follow the CSRD, Italian Legislative Decree 125/24 and the
2023 ESRS set, and that the revised ESRS "do not retroactively change these
figures"; none of those clauses are stated in Article 3. The cited source
says less than the sentence claims, so the verdict should be `overstated`,
not `supported`. The sentence itself is left unchanged; only the verdict and
the citation would change.

### Order 254

Sentence (corpus/reference/glossary.md:31):

> In telecom: radio sites, fibre, data-centre equipment, vehicles, buildings.
> `[GHGP-S3, §5.5]`

Passage read (GHGP-S3 §5.5, Category 2, Capital goods, printed p. 39 /
PDF p. 41):

> "Capital goods are final products that have an extended life and are used
> by the company to manufacture a product, provide a service, or sell, store,
> and deliver merchandise... Examples of capital goods include equipment,
> machinery, buildings, facilities, and vehicles."

Why it does not hold: the cited locator supports the definition of capital
goods and its generic examples (equipment, machinery, buildings, facilities,
vehicles) but does not name the telecom-specific items the sentence lists
(radio sites, fibre, data-centre equipment). Those are an application of the
definition, not a statement in the source. The cited source says less than
the sentence, so the verdict should be `overstated`, not `supported`. The
sentence itself is left unchanged.

## Summary

- Sample size: 20
- Confirm `supported`: 18
- Diverge: 2 (orders 215 and 254), both towards `overstated`
- Divergence rate: 2/20 = 10%, not above the two-in-twenty threshold, so no
  wholesale re-run of the 216 `supported` verdicts is required by this sample.
- The two divergent rows (215 and 254) have been changed from `supported` to
  `overstated` in `docs/reports/claim-check-queue.json`, and the queue counts
  updated (supported 214, overstated 45). The sentences themselves are left
  unchanged, per the project rules.
- No published sentence was changed by this report.
