# Claim replacements awaiting approval

Date: 2026-12-12.

This file holds the three chapter sentences that the first ten claim checks found
`unsupported` at the page they name. No chapter sentence has been changed. Each
section gives the sentence as it stands, the exact replacement proposed, the
page that decides it, and the evidence. The state of every section is
`awaiting approval`.

| # | Chapter and line | Verdict | State |
|---:|---|---|---|
| 2 | `corpus/20-calculation-recipes.md:141` | `unsupported` at p. 101 | `awaiting approval` |
| 7 | `corpus/00-telecom-value-chain.md:66` | `unsupported` at p. 33 | `awaiting approval` |
| 8 | `corpus/00-telecom-value-chain.md:80` | `unsupported` at p. 3 | `awaiting approval` |

## 2. Cellnex energy per site: change the page citation

**Chapter and line:** `corpus/20-calculation-recipes.md:141`

**Sentence as it stands:**

```text
Cellnex reports **1,421,442 MWh** of total energy consumption over **113,801 sites**, which is **12.5 MWh per site** by the arithmetic of this document, not a figure the company states `[CELLNEX-2025, p. 101]`.
```

**Proposed sentence:**

```text
Cellnex reports **1,421,442 MWh** of total energy consumption over **113,801 sites**, which is **12.5 MWh per site** by the arithmetic of this document, not a figure the company states `[CELLNEX-2025, pp. 67, 100]`.
```

**Page that decides it:** Cellnex Integrated Annual Report 2025, printed p. 100
(PDF p. 100) for the energy total, and printed p. 67 (PDF p. 67) for the site
count. The cited p. 101 prints the Scope 1, 2 and 3 table, not these values.

**Evidence:**

- p. 100: `Total energy consumption 1,421,442 1,431,744 1,160,230`
- p. 67: `With a portfolio of 113,801 sites (112,105 in 2024), Cellnex conducts its operations across Europe, with its headquarters based in Spain.`
- p. 67: `Total 2,511 113,801`

**Why the replacement:** The numbers are correct, but the cited page is wrong.
The energy total is on p. 100 and the site count is on p. 67. The quotient is
1,421,442 / 113,801 = 12.49, so 12.5 is arithmetic and not a company figure.

**State:** `awaiting approval`

## 7. GSMA six categories and disclosure: split the citation

**Chapter and line:** `corpus/00-telecom-value-chain.md:66`

**Sentence as it stands:**

```text
Six categories (1, 2, 3, 8, 11 and 15) account for about 92% of Scope 3, and around 60% of operators disclose at least ten categories. `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]`
```

**Proposed sentence:**

```text
Six categories (1, 2, 3, 8, 11 and 15) account for about 92% of Scope 3 `[GSMA-MNZ-2026, p. 14]`, and around 60% of operators disclose at least ten categories `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]`.
```

**Page that decides it:** GSMA Mobile Net Zero 2026, printed p. 14 (PDF p. 16)
for the 92% clause, and printed p. 33 (PDF p. 35) for the 60% clause. The cited
p. 33 does not print 92%.

**Evidence:**

- p. 14: `92% of Scope 3 emissions came from six categories: 1) Purchased goods and services; 2) Capital goods; 3) Fuel- and energy-related activities; 8) Upstream leased assets; 11) Use of sold products; and 15) Investments.`
- p. 33: `nearly 60% of operators disclosing 10 or more categories`
- p. 33 also prints: `More than 70% of operators’ Scope 3 emissions came from just four categories`.

**Why the replacement:** The sentence joins two claims that sit on two pages.
The 92% clause belongs to p. 14; the 60% clause belongs to p. 33. One p. 33
citation cannot cover both.

**State:** `awaiting approval`

## 8. GSMA coverage and the single-operator recommendation

**Chapter and line:** `corpus/00-telecom-value-chain.md:80`

**Sentence as it stands:**

```text
A single operator should use its own activity data and its own boundary. `[GSMA-MNZ-2026, Executive summary, p. 3]` `[ITU-SUP57, §6]`
```

**Proposed sentence:**

```text
The GSMA figures are an industry aggregate covering 116 operators and 85% of mobile connections `[GSMA-MNZ-2026, Executive summary, p. 3]`; a single operator should use its own activity data and its own boundary.
```

**Page that decides it:** GSMA Mobile Net Zero 2026, printed p. 3 (PDF p. 5).

**Evidence:**

- p. 3: `This report analyses climate disclosure data from 116 operators representing 85% of all mobile connections.`
- p. 3 does not say that a single operator should use its own activity data or
  its own boundary. A search of the report for `own activity`, `own boundary`
  and `single operator` finds no such statement.
- The `ITU-SUP57` file is not held, so its §6 could not be checked.

**Why the replacement:** The cited page gives the coverage of the GSMA
analysis. The recommendation is the chapter's, not the GSMA's. The replacement
states the aggregate explicitly and leaves the recommendation uncited.

**State:** `awaiting approval`
