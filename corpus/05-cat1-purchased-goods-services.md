---
id: S3-TEL-05
title: "Scope 3 Category 1: purchased goods and services"
level: applied
scope3_categories: [1]
telecom_segments: [mobile network operator, fixed network operator, MVNO, equipment vendor]
methods: [supplier-specific, average-data, spend-based, hybrid]
key_sources: [GHGP-S3, GHGP-S3-GUIDE, ITU-SUP57, GSMA-MNZ-2026, GHGP-ICT]
last_reviewed: 2026-12-03
status: v0.5
part: categories
order: 1
summary: "Covers Category 1 purchased goods and services: network equipment, services, cloud, devices and the methods used to estimate their cradle-to-gate emissions."
questions: ["What belongs in Category 1 for a telecom?", "How should purchased cloud and data-centre services be treated?", "When should a supplier-specific factor replace a spend-based estimate?"]
---

# Scope 3 Category 1: purchased goods and services

## Definition

Category 1 covers the extraction, production and transportation of goods and services purchased or acquired by the reporting company in the reporting year, not already included in Categories 2–8. The minimum boundary is cradle-to-gate: everything up to the point where the good or service is delivered. `[GHGP-S3, §5.5, Category 1]`

For a telecom operator, Category 1 is usually the largest single category, at about 37% of Scope 3 in the GSMA 2026 analysis. `[GSMA-MNZ-2026, "Emissions from supply chains and customers", p. 33]`

## What belongs in Category 1 for telecom

| Purchase | Typical treatment | Notes |
|---|---|---|
| Network equipment not capitalised (spares, repairs, consumables) | Supplier-specific or average-data | Capitalised equipment goes to Category 2 |
| Customer premises equipment (CPE) purchased for resale or lease | Supplier-specific | Routers, set-top boxes, optical network terminals, small cells |
| Mobile devices purchased for resale | Supplier-specific product carbon footprint | Handsets, tablets, wearables |
| IT hardware and software licences | Supplier-specific or spend-based | Laptops, servers, SaaS |
| Cloud and hosting services | Supplier-specific or spend-based | Allocate by usage or spend; avoid double counting with Category 2 data-centre equipment |
| Outsourced network operations and field services | Spend-based or supplier-specific | The supplier's own Scope 1-2, allocated to the contract |
| Call centres, marketing, professional services | Spend-based | Usually small but easy to include |
| Content and media rights | Spend-based | Material for pay-TV and streaming operators |
| Energy purchased for resale (for example to tenants) | Activity-based | The upstream emissions of the electricity sold; see Category 3 |
| Packaging and logistics materials | Average-data | Often counted with the product or in Category 5 |

**Boundary rule.** The decision between Category 1 and Category 2 follows the company's capitalisation policy, not the size of the invoice. If the asset is capitalised and has a useful life over one year, it is Category 2. Document the policy and apply it consistently. See [Category 2](06-cat2-capital-goods.md).

## Methods

### Supplier-specific

Use a product carbon footprint (PCF), a supplier-level allocation or a verified environmental product declaration (EPD).

```text
Category 1 emissions = sum over goods (quantity purchased x PCF per unit)
                     + sum over services (supplier emissions allocated to the contract)
```

Supplier-level allocation:

```text
allocated emissions = supplier Scope 1+2 (+ agreed upstream)
                      x (spend with supplier / supplier total revenue)
```

The allocation ratio is a proxy. Prefer product-level data where the purchase is concentrated.

### Average-data

Use an industry average factor per equipment class or material.

```text
emissions = quantity x average factor (kgCO2e per unit or per kg)
```

Average-data is appropriate when the supplier cannot provide a footprint and the category is not among the largest. It is weaker on technological representativeness.

### Spend-based

Use an environmentally extended input-output (EEIO) factor per unit of expenditure.

```text
emissions = spend in the reporting year x EEIO factor (kgCO2e per currency unit)
```

Spend-based methods are quick and complete but insensitive to supplier choice and efficiency. Use them for screening and for small, heterogeneous spend. `[GHGP-S3-GUIDE, "Spend-based method"]`

### Hybrid

Combine supplier-specific data for the largest suppliers with average or spend-based data for the tail. Report the share covered by each method. This is the normal end state for a mature telecom inventory.

## Choosing a method

```text
Is the purchase more than 5% of Category 1, or a strategic supplier?
  yes -> request a product carbon footprint or supplier allocation
           available and credible? -> supplier-specific
           not available? -> average-data + engagement plan
  no  -> is physical quantity available?
           yes -> average-data
           no  -> spend-based
```

## Product carbon footprint request checklist

Ask suppliers for:

1. **Boundary**: cradle-to-gate, with a list of included life-cycle stages.
2. **Functional unit**: one unit of the model sold, with configuration.
3. **Allocation**: how shared manufacturing and overheads are allocated.
4. **GWP set**: AR5 or AR6, 100-year horizon.
5. **Geography**: manufacturing locations and grid factors used.
6. **Vintage**: model year and data year.
7. **Verification**: internal review, third-party verification or none.
8. **Data quality**: primary versus secondary data share.

Reject or flag footprints that omit upstream mining, use a different functional unit or do not state the GWP set.

The GHG Protocol ICT Sector Guidance complements the Product Standard with a method for telecommunications network services, including a functional unit and a boundary for the service. `[GHGP-ICT, ch. 2, §2.3]`

## Data collection in practice

- Build a **spend cube** from accounts payable, tagged by category, supplier, country and business unit.
- Map the top 20 suppliers, which usually cover most of the spend.
- Add **physical quantities** for equipment, devices and CPE from procurement systems.
- Store PCFs in a supplier data register with model, year and verification status.
- Reconcile the Category 1 boundary with finance: excluded spend (taxes, salaries, intercompany) and capitalised spend.
- Keep invoices and contracts as evidence for assurance.

## Worked example (illustrative)

An operator buys 100,000 routers for resale. Each has a supplier footprint of 45 kgCO2e cradle-to-gate. It also spends EUR 20 million on outsourced field services, with an EEIO factor of 0.18 kgCO2e per euro.

```text
Routers       = 100,000 x 45 kgCO2e = 4,500,000 kgCO2e = 4,500 tCO2e
Services      = 20,000,000 x 0.18 kgCO2e/EUR = 3,600,000 kgCO2e = 3,600 tCO2e
Category 1    = 4,500 + 3,600 = 8,100 tCO2e
```

The numbers are invented to show the arithmetic. The service factor is a spend proxy, so it would be flagged as low quality in the data quality register.

## Supplier engagement

Category 1 is reduced by changing what is bought, not only by asking suppliers to decarbonise. Four levers:

1. **Specification**: efficiency, repairability, recycled content, design for disassembly.
2. **Supplier targets**: prefer suppliers with validated science-based targets and a transition plan.
3. **Product choice**: refurbished or remanufactured equipment where performance allows.
4. **Demand reduction**: longer refresh cycles, device-as-a-service, fewer SKUs.

See [Supplier engagement](15-supplier-engagement.md) and [Circular economy](14-circular-economy.md).

## Pitfalls

- **Double counting with Category 2** when capitalised equipment is also included in Category 1.
- **Double counting devices**: a device sold by the operator is Category 1 only if the operator purchases it; the OEM's manufacturing emissions and the operator's Category 1 are the same emissions seen from two companies, which is expected.
- **Cloud services**: purchased cloud is Category 1; owned servers are Category 2; do not count both for the same workload.
- **Content**: streaming rights and content production are often the largest Category 1 line for media-heavy operators, not network equipment.
- **Currency**: spend-based factors are currency- and year-specific. Convert consistently and state the base year.
- **EEIO coverage**: input-output factors include margins and are sector averages; they cannot show that one supplier is cleaner than another.
- **Intercompany purchases**: eliminate transactions within the consolidated boundary.

## Related documents

- [Category 2](06-cat2-capital-goods.md)
- [Emission factors](04-emission-factors.md)
- [Calculation recipes](20-calculation-recipes.md)
- [Supplier engagement](15-supplier-engagement.md)
