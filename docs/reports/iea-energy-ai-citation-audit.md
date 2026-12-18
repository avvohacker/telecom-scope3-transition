# IEA Energy and AI citation audit

Date: 2026-12-18.

Base `main` SHA: `cde6f895403fc3659a7ac324665e499599d511f3`.

Source: the 5 bracketed citations to `IEA-ENERGY-AI` in `corpus/` at the base SHA; the held text `.verify/text/iea-energy-ai.txt` (304 pages, extracted from `.verify/.../EnergyandAI.pdf`, SHA-256 `3956b80152d4aac6b659a09d0cd7671a4bd53efeeb067e4d50df4230701b33e4`); the source card `sources/iea/iea-energy-ai.md`. No held PDF is present in the checkout; the extracted text was used.

## Method

Edition. The held text is the International Energy Agency (IEA), *Energy and AI*, Special Report, World Energy Outlook, 10 April 2025, 304 pages, SHA-256 `3956b80152d4aac6b659a09d0cd7671a4bd53efeeb067e4d50df4230701b33e4`. The source card describes the same file.

Page rule. The extracted text marks each PDF page as `===== PDFPAGE n =====`. The held copy prints the page number in the running header or footer on its numbered pages (for example PDF p. 63 prints `Chapter 2 | Energy for AI 63`, PDF p. 246 prints `246 International Energy Agency | Energy and AI`). In this copy the printed page equals the PDF page (printed p. n = PDF p. n). The cover and unnumbered opening pages print no number.

Sections. The held copy names its chapters and sections in the running header and in headings (for example `Chapter 2 | Energy for AI`, `2.3 Outlook for electricity consumption from data centres`, `2.3.1 Outlook in the Base Case`, `5.8.1 Contextualising emissions growth from data centres`, `5.2.2 The security of energy sector supply chains for AI`, and the subsection `Critical mineral supply chains for AI`). The corpus cites these section and chapter references. The table below records the section name the corpus writes and the section and printed page where the passage is.

The table has one row for each bracketed citation to `IEA-ENERGY-AI` in `corpus/`: 5 rows. Citations to other sources are not in the table. "Fragment" is the phrase or claim the citation supports. "Reference cited" is the section name the corpus writes. "Reference where the passage is" is the section, figure or page in the held copy. "Source text" is copied from the printed page, up to 25 words, in double quotes. Outcome: `ok` = the cited section prints the fragment; `page wrong` = the section is right and another page prints the passage; `section wrong` = another section, box or table prints the passage; `figure not printed` = a figure of the fragment is printed on no page; `passage not found` = no passage prints it.

| File and line | Fragment the citation supports | Reference cited | Reference where the passage is | Source text | Outcome | Note |
|---|---|---|---|---|---|---|
| `corpus/24-data-centres-ai-demand.md:29` | AI factories follow the same boundary test. A purpose-built facility controlled by the reporting company is an operational asset; the same facility used through a cloud contract is a purchased service. What changes with AI is the weight of accelerated servers, the power and cooling they require, and the speed at which they are replaced | `Ch. 2, "Energy for AI"` | not printed anywhere in the report | "Chapter 2 | Energy for AI" (printed pp. 49-107) | passage not found | The report prints accelerated servers, power density and energy demand (pp. 62-63) but prints no "AI factories", "purpose-built facility", "cloud contract", "purchased service", "power and cooling" or "speed at which they are replaced" wording. The boundary-test framing is editorial. New open proposal 1. |
| `corpus/24-data-centres-ai-demand.md:33` | The International Energy Agency (IEA) estimated data-centre electricity consumption at 415 TWh in 2024, about 1.5% of global electricity consumption, and projected 945 TWh by 2030 in its Base Case, just under 3% of global electricity | `Ch. 2, "Energy for AI"` | `Ch. 2, §2.3.1`, printed p. 63 | "This is more than double the estimated approximately 415 TWh for 2024 (Figure 2.10), which accounted for around 1.5% of today's global electricity demand." / "Global electricity consumption by data centres is projected to reach around 945 TWh by 2030 in the Base Case, representing just under 3% of total global electricity consumption in 2030." | ok | The cited chapter prints both figures and both shares on p. 63. |
| `corpus/24-data-centres-ai-demand.md:37` | The IEA estimated 180 MtCO2 of indirect emissions from data-centre electricity in 2024, about 0.5% of fuel-combustion CO2. That estimate excludes backup generation and all embodied or upstream emissions | `§5.8.1, Figure 5.28, p. 246` | `§5.8.1, Figure 5.28, printed p. 246` | "Data centres account for around 180 Mt of indirect CO2 emissions today from the consumption of electricity, not including any emissions from backup power generation... 0.5% of combustion emissions today (Figure 5.28)." | ok | The cited section and figure print 180 Mt, 0.5% and the backup-generation exclusion. The "embodied or upstream emissions" wording is editorial; the report prints "embodied" only on pp. 30, 39, 157, 158 and "upstream" on pp. 120, 141, 142, 169, 194, 210, none in §5.8.1. The register row `corpus/reference/verification.md:221` carries the same "embodied emissions" wording and was left unchanged. |
| `corpus/24-data-centres-ai-demand.md:39` | AI also changes the hardware mix. Accelerated servers have higher embodied emissions per unit, shorter useful lives in some deployments, and supply chains concentrated in a small number of countries; the IEA flags critical-mineral concentration as an energy-security and supply-chain issue | `§5.2.2, "Critical mineral supply chains for AI"` | not printed anywhere in the report | "5.2.2 The security of energy sector supply chains for AI" / "Critical mineral supply chains for AI" (printed p. 213) | passage not found | The subsection prints critical minerals (copper, aluminium, silicon, gallium, rare earths, battery minerals) for data centres and their overlap with energy-technology minerals, but prints no "higher embodied emissions per unit", "shorter useful lives", "concentrated in a small number of countries" or "energy-security and supply-chain issue" wording. New open proposal 2. |
| `corpus/24-data-centres-ai-demand.md:95` | The common pitfalls are treating PUE as a target rather than a diagnostic, claiming renewable electricity without the contractual chain, ignoring embodied emissions because they are hard to measure, double counting a provider's electricity in the customer's Scope 2, using spend-based factors for AI hardware whose price is volatile, and assuming that efficiency reduces total demand when it may lower the cost of consuming more | `Ch. 2, "Energy for AI"` | not printed anywhere in the report | "Chapter 2 | Energy for AI" (printed pp. 49-107) | passage not found | None of the listed pitfalls ("PUE as a target", "spend-based factors", "volatile", "efficiency reduces total demand", "lower the cost of consuming") is printed anywhere in the report; the list is editorial. New open proposal 3. |

## Register locators checked the same way

`corpus/reference/verification.md` names `IEA-ENERGY-AI` with locators in 3 rows:

- Row 217 (`Data-centre electricity consumption, 2024`, `415 TWh, about 1.5% of global electricity`, `IEA-ENERGY-AI, Ch. 2, "Energy for AI"`, status `M`): the cited chapter prints 415 TWh and 1.5% on p. 63. Locator ok; row left unchanged.
- Row 218 (`Data-centre electricity consumption, 2030`, `945 TWh in the Base Case, just under 3% of global electricity`, `IEA-ENERGY-AI, Ch. 2, "Energy for AI"`, status `M`): the cited chapter prints 945 TWh and just under 3% on p. 63. Locator ok; row left unchanged.
- Row 221 (`Indirect CO2 from data-centre electricity, 2024`, `180 MtCO2, about 0.5% of fuel-combustion CO2; excludes backup generation and embodied emissions`, `IEA-ENERGY-AI, §5.8.1, Figure 5.28, p. 246`, status `M`): the cited section and figure print 180 Mt, 0.5% and the backup-generation exclusion on p. 246, but print no "embodied emissions" exclusion. The locator is ok; the "embodied emissions" wording is not printed. Row left unchanged (the register is not edited in this turn).

The claim-check queue, proposal sheet, signature sheet, bibliography and source cards were checked and left unchanged.

## Summary

| Outcome | Rows |
|---|---:|
| `ok` | 2 |
| `page wrong` | 0 |
| `section wrong` | 0 |
| `figure not printed` | 0 |
| `passage not found` | 3 |
| **Total** | **5** |

References corrected in this turn: **0** (the 2 `ok` rows keep their locators; the 3 `passage not found` rows keep their locators because the report prints no passage for them).

## Open proposals (text before and after; no existing proposal text was changed in this turn)

1. `corpus/24-data-centres-ai-demand.md:29`, new open proposal (the report prints no "AI factories"/"purpose-built facility"/"cloud contract"/"purchased service" passage):
   Before: `AI factories follow the same boundary test. A purpose-built facility controlled by the reporting company is an operational asset; the same facility used through a cloud contract is a purchased service. What changes with AI is the weight of accelerated servers, the power and cooling they require, and the speed at which they are replaced. [IEA-ENERGY-AI, Ch. 2, "Energy for AI"]`
   After: `AI factories follow the same boundary test. A purpose-built facility controlled by the reporting company is an operational asset; the same facility used through a cloud contract is a purchased service. What changes with AI is the weight of accelerated servers, the power and cooling they require, and the speed at which they are replaced.` (drop the `IEA-ENERGY-AI` citation)

2. `corpus/24-data-centres-ai-demand.md:39`, new open proposal (the report prints no "higher embodied emissions per unit"/"shorter useful lives"/"concentrated in a small number of countries"/"energy-security and supply-chain issue" passage in §5.2.2):
   Before: `AI also changes the hardware mix. Accelerated servers have higher embodied emissions per unit, shorter useful lives in some deployments, and supply chains concentrated in a small number of countries; the IEA flags critical-mineral concentration as an energy-security and supply-chain issue. [IEA-ENERGY-AI, §5.2.2, "Critical mineral supply chains for AI"] For Scope 3, that means Category 2 and Category 1 data become more important, not less.`
   After: `AI also changes the hardware mix. Accelerated servers have higher embodied emissions per unit, shorter useful lives in some deployments, and supply chains concentrated in a small number of countries; the IEA flags critical-mineral concentration as an energy-security and supply-chain issue. For Scope 3, that means Category 2 and Category 1 data become more important, not less.` (drop the `IEA-ENERGY-AI` citation)

3. `corpus/24-data-centres-ai-demand.md:95`, new open proposal (the report prints no "common pitfalls" list):
   Before: `The common pitfalls are treating PUE as a target rather than a diagnostic, claiming renewable electricity without the contractual chain, ignoring embodied emissions because they are hard to measure, double counting a provider's electricity in the customer's Scope 2, using spend-based factors for AI hardware whose price is volatile, and assuming that efficiency reduces total demand when it may lower the cost of consuming more. [GHGP-S2, §7.5] [IEA-ENERGY-AI, Ch. 2, "Energy for AI"]`
   After: `The common pitfalls are treating PUE as a target rather than a diagnostic, claiming renewable electricity without the contractual chain, ignoring embodied emissions because they are hard to measure, double counting a provider's electricity in the customer's Scope 2, using spend-based factors for AI hardware whose price is volatile, and assuming that efficiency reduces total demand when it may lower the cost of consuming more. [GHGP-S2, §7.5]` (drop the `IEA-ENERGY-AI` citation)

Files touched: `docs/reports/iea-energy-ai-citation-audit.md` (new), `docs/reports/INDEX.md` (one row added). The corpus, the verification register, the claim-check queue, the proposal sheet, the signature sheet, the bibliography and the source cards were checked and left unchanged. The corpus exports were not regenerated (no value changed).
