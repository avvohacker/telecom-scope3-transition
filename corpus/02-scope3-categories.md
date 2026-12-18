---
id: S3-TEL-02
title: "The 15 Scope 3 categories and their telecom relevance"
level: foundational
scope3_categories: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
telecom_segments: [mobile network operator, fixed network operator, equipment vendor, device OEM]
methods: []
key_sources: [GHGP-S3, GHGP-S3-P1-2026, GHGP-FAQ, ITU-SUP57, GSMA-MNZ-2026, GHGP-S2, PCAF]
last_reviewed: 2026-12-05
status: v0.6
part: foundations
order: 3
summary: "Explains the 15 GHG Protocol Scope 3 categories and the telecom activities that typically fall into each, including where double counting can occur."
questions: ["Which Scope 3 categories matter most for a telecom?", "How do the 15 categories differ from the three scopes?", "When can one activity appear in more than one category?"]
---

# The 15 Scope 3 categories and their telecom relevance

## Structure

The Scope 3 Standard divides value-chain emissions into 15 categories. Categories 1–8 are upstream (before the company's operations); categories 9–15 are downstream (after its goods and services leave its control). The categories are intended to be mutually exclusive for one reporting company, so the same emission is not counted twice within an inventory. `[GHGP-S3, §5.4, Table 5.4]`

The boundary between categories follows the financial transaction: a purchased service is upstream, a sold product is downstream. `[GHGP-FAQ, Q4, p. 7]`

## Upstream categories

| # | Category | Minimum boundary | Telecom relevance |
|---|---|---|---|
| 1 | Purchased goods and services | Cradle-to-gate emissions of goods and services purchased in the reporting year, not included in Categories 2–8 | Very high. Network equipment, CPE, devices for resale, IT, content, outsourced operations, cloud |
| 2 | Capital goods | Cradle-to-gate emissions of capital goods purchased or acquired in the reporting year | High. Radio sites, fibre and civil works, data-centre equipment, vehicles, buildings |
| 3 | Fuel- and energy-related activities | Extraction, production and transport of fuels consumed; transmission and distribution losses; upstream emissions of purchased electricity | Medium to high. Depends on grid intensity and diesel use |
| 4 | Upstream transportation and distribution | Transport of purchased products between tier-1 suppliers and own operations, plus third-party logistics and warehousing | Low to medium. Inbound equipment logistics, warehousing |
| 5 | Waste generated in operations | Disposal and treatment of operational waste in facilities not owned or controlled | Low. Packaging, network scrap, construction waste |
| 6 | Business travel | Employee travel in third-party vehicles | Low. Air travel is usually the largest component |
| 7 | Employee commuting | Commuting and, optionally, teleworking | Low to medium. Large workforces, fleet and office footprint |
| 8 | Upstream leased assets | Operation of assets leased by the company and not included in Scope 1-2; cradle-to-gate optional | Medium to high. Leased towers, leased IT, leased offices, leased data-centre capacity |

## Downstream categories

| # | Category | Minimum boundary | Telecom relevance |
|---|---|---|---|
| 9 | Downstream transportation and distribution | Transport of sold products between own operations and the end consumer, paid by third parties; warehousing | Low. Device and CPE distribution, retail |
| 10 | Processing of sold products | Processing of intermediate products by third parties | Negligible for most telecom companies |
| 11 | Use of sold products | Direct use-phase emissions of sold products over their expected lifetime | High. Devices, routers, set-top boxes, IoT, equipment sold to other operators |
| 12 | End-of-life treatment of sold products | Waste disposal and treatment of sold products at end of life | Low but visible. E-waste, take-back |
| 13 | Downstream leased assets | Operation of assets owned by the company and leased to others, not in Scope 1-2 | Low to medium. Tower capacity, colocation, space and fibre leased to others |
| 14 | Franchises | Scope 1-2 emissions of franchisees | Low. Retail franchise stores |
| 15 | Investments | Scope 1-2 emissions of investees, proportional to the investment | Medium where material. Joint ventures, associates, infrastructure funds |

## Proposed Category 16 (draft, not in force)

The March 2026 Scope 3 progress update proposes a sixteenth category for "other value chain activities" that do not satisfy the required or optional boundaries of Scope 1, Scope 2 or categories 1 to 15. The category covers facilitated activities, where the reporting company earns direct transactional income from a third-party activity but never buys, sells or owns it, and it includes a licensing subcategory. All subcategories except 16.5 (distribution of fuel and/or energy) would be optional; 16.5 is the proposed required exception, and it covers distributors such as pipeline operators and oil and gas distributors. Insurance, underwriting and other financial services would move out of Category 15 into optional Category 16, leaving Category 15 to financed emissions. `[GHGP-S3-P1-2026, §3.15, §4.4-§4.5; Revisions B11, C3-C4]` The draft does not prescribe calculation methods for Category 16 and would require optional emissions to be reported separately from required emissions. `[GHGP-S3-P1-2026, Annex C; Revisions B7, B12]`

The 15 categories remain the current standard. A telecom group that earns transactional income from activities it does not own — a marketplace, device financing arranged by a partner, insurance sold with a handset, or licensed content and technology — should track the proposal, because those activities currently have no clear home in categories 1 to 15.

## Relevance criteria

The standard does not require every category to be quantified in detail, but it does require a relevance assessment and disclosure of exclusions. Criteria include size, influence, risk, stakeholder concern, outsourcing and sector guidance. `[GHGP-S3, Table 6.1]`

For telecom, sector guidance narrows the priority: ITU-T Supplement 57 identifies six most significant categories: 1, 2, 3, 8, 11 and 13. `[ITU-SUP57, §6, p. 8]` GSMA data confirm that Categories 1, 2, 3 and 11 account for more than 70% of operator Scope 3, with 8 and 15 material where applicable. `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]`

## A practical materiality band

The bands below are starting points for screening, not benchmarks. Every company must test them against its own data.

| Band | Categories | Action |
|---|---|---|
| Very high | 1, 2, 11 | Supplier-specific or average-data methods; annual data collection; targets |
| High | 3, 8, 15 (where applicable) | Activity-based calculation; contractual data for leases and investments |
| Medium | 4, 7, 13 | Estimate with average data; refine if the estimate exceeds the materiality threshold |
| Low | 5, 6, 9, 12, 14 | Estimate, disclose method, review annually |
| Negligible | 10 | Screen out with justification unless the company sells intermediate components |

## Category rules that are often missed

- **No double counting inside the inventory.** A service purchased from a supplier belongs in Category 1, not also in Category 4 or 5. The supplier reports its own operational emissions in its Scope 1-2. `[GHGP-S3, §5.4]`
- **Capital goods are counted once, in the year of acquisition.** The GHG Protocol does not allow depreciating capital goods emissions over their useful life. `[GHGP-S3, §5.5, Category 2, Box 5.4]`
- **Category 3 excludes the combustion emissions already in Scope 1 or 2.** It covers the upstream fuel chain and grid losses only. `[GHGP-S2, Appendix B, p. 96]`
- **Category 11 covers use, not the operator's own network.** A network operator's own electricity is Scope 2; the use of devices and CPE it sells is Category 11. See [Category 11](10-cat11-use-of-sold-products.md).
- **Category 15 follows the money.** Equity and debt in joint ventures and funds belong there, not in Category 1. `[PCAF, Part A, "Attribution of emissions", p. 41]`

## What must be reported

For each category, the Scope 3 Standard requires:

1. Emissions in tonnes of CO2e.
2. A description of the method, data sources and allocation assumptions.
3. A description of data quality.
4. Any categories or activities excluded, with justification.
5. The percentage of emissions calculated using primary versus secondary data. `[GHGP-S3, ch. 11]`

This is the minimum. Sector guidance and assurance providers usually ask for more: a method statement per category, a data lineage trail and a comparison with the prior year.

## Category selection decision tree

```text
Does the company purchase the good or service?
  yes -> is it a capital asset with a life over one year?
           yes -> Category 2
           no  -> Category 1
  no  -> does the company sell a product that consumes energy?
           yes -> Category 11
           no  -> is the asset leased rather than owned?
                    as lessee -> Category 8
                    as lessor -> Category 13
                    neither  -> assess Categories 3-7, 9-10, 12, 14, 15 by activity
```

## Links

- Category 1: [Purchased goods and services](05-cat1-purchased-goods-services.md)
- Category 2: [Capital goods](06-cat2-capital-goods.md)
- Category 3: [Fuel- and energy-related activities](07-cat3-fuel-energy-related.md)
- Categories 4–8: [Other upstream](08-other-upstream.md)
- Categories 9–14: [Downstream other than use](09-downstream-non-use.md)
- Category 11: [Use of sold products](10-cat11-use-of-sold-products.md)
- Category 15: [Investments](11-cat15-investments.md)
