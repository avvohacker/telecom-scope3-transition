---
id: S3-TEL-12
title: "Network energy efficiency: where energy goes and how to measure it"
level: applied
scope3_categories: [2, 3, 11]
telecom_segments: [mobile network operator, fixed network operator, tower company]
methods: [metering, benchmarking, energy intensity metrics]
key_sources: [GSMA-MNZ-2026, GSMAI-EE, ERICSSON-RAN, NGMN-ESR, ITU-L1390, GHGP-S2]
last_reviewed: 2026-12-03
status: v0.6
part: levers
order: 1
summary: "Explains where network energy goes and how to measure efficiency, traffic, intensity and the difference between total and per-unit energy."
questions: ["Where does a telecom network use the most energy?", "Which intensity metric should be used?", "How can efficiency gains be separated from traffic growth?"]
---

# Network energy efficiency

## Scale

Mobile operators consumed around 300 TWh of electricity in 2024, about 1% of global electricity use. `[GSMA-MNZ-2026, "Emissions from mobile operators", p. 22]` For most operators, networks account for the majority of electricity use; on average, around three-quarters of operators' electricity use is consumed in fixed and mobile access networks. `[GSMA-MNZ-2026, "Emissions from mobile operators", p. 22]` Data transmission energy intensity fell by an average of 15% per year between 2019 and 2025 across 18 operators, even as traffic grew. `[GSMA-MNZ-2026, "Emissions from mobile operators", p. 25]`

Efficiency is the main reason operational emissions have decoupled from traffic growth: between 2019 and 2024, mobile connections rose 10% and data traffic more than quadrupled, while operational emissions fell 13%. `[GSMA-MNZ-2026, Executive summary, p. 3]`

## Where the energy goes

| Network element | Share of network energy | Notes |
|---|---|---|
| Radio access network (RAN) | About 80% | Radio units, baseband, antennas, site power |
| Core network and data centres | Most of the remainder | Increasingly converged with IT |
| Operations, offices, retail, logistics | Small | Disclose whether they sit inside the network boundary |

RAN accounts for about 80% of mobile network energy. `[ERICSSON-RAN, "Breaking the energy curve in RAN"]` Within the RAN, radio units and baseband dominate equipment consumption; radios account for about 92% of the combined radio and baseband energy in one field study. `[ERICSSON-RAN, "Breaking the energy curve in RAN"]`

A GSMA Intelligence benchmark found 87% of network energy in the RAN and an average of 0.13 kWh per GB transferred in the RAN in 2021. `[GSMAI-EE, p. 11]`

## Metrics

| Metric | Formula | Use | Caveat |
|---|---|---|---|
| Energy per data volume | kWh / GB, MWh / PB | Compare transmission efficiency | Traffic definitions differ; busy-hour vs total |
| Energy per connection | kWh / connection | Compare networks with different traffic | Ignores data growth |
| Energy per revenue | kWh / currency | Financial benchmarking | Distorted by prices and inflation |
| Power usage effectiveness (PUE) | total facility energy / IT energy | Data centres | Does not capture IT efficiency |
| Renewable electricity share | renewable MWh / total MWh | Procurement progress | Depends on instrument quality |
| Scope 1+2 per subscriber | tCO2e / connection | Customer-facing intensity | Grid mix dominates |

Choose one primary metric and keep the definition stable. The GSMA recommends measuring energy per unit of data and per connection, and warns that definitions vary across operators. `[GSMA-MNZ-2026, "Emissions from mobile operators", p. 25]`

## Reading the intensity metric

Energy intensity is energy consumed divided by data carried, expressed in the same energy and data units on both sides of the division. Data volumes convert by the decimal identities between the storage and transfer units, and energy by the identities between its units, before the division. The benchmark in the Scale section is stated for its own network and year; compare a network's intensity with it only after aligning the traffic definition and the boundary.

## Levers

| Lever | Mechanism | Caveats |
|---|---|---|
| Sleep modes and cell shutdown | Turn off capacity when traffic is low | Coverage obligations; wake-up latency |
| Massive MIMO and beamforming | Direct energy to where it is needed | Higher idle power; benefits depend on load |
| Network modernisation | Newer radios use less energy per bit | Embodied emissions rise; net effect needs life-cycle check |
| Site consolidation | Fewer, more efficient sites | Coverage and resilience constraints |
| Free cooling and liquid cooling | Reduce cooling energy | Climate and site design |
| Voltage and power optimisation | Reduce losses in power systems | Requires equipment upgrades |
| Renewable electricity | Decarbonise the kWh that remains | Does not reduce energy use; instrument quality matters |
| Decommissioning legacy | Remove 2G/3G equipment | Service migration and customer impact |

ITU-T L.1390 describes 5G RAN energy-saving technologies, including dynamic scaling of resources to demand and AI-based control. `[ITU-L1390, §7.1, §8, §9]`

## The efficiency paradox

Efficiency gains can be offset by growth in traffic, devices and services. This is the rebound effect at network level. Two implications:

1. **Absolute targets** are needed alongside intensity metrics. The SBTi requires absolute reduction pathways for near-term targets.
2. **Embodied emissions** rise with faster equipment refresh. A site that is 20% more energy-efficient but replaced every three years may not reduce lifecycle emissions. See [Category 2](06-cat2-capital-goods.md).

## Measurement guidance

- Meter at the site or at least at the facility level; use OSS (operations support system) counters for equipment-level estimates.
- Define the boundary: network only, or network plus offices, retail and logistics.
- Define traffic: total bytes, busy-hour bytes, or downlink plus uplink.
- Normalise weather and site mix when comparing years.
- Reconcile energy invoices with meter data; bill variance is a common assurance finding.
- Report Scope 2 both location-based and market-based. `[GHGP-S2, §7.4]`

## Related documents

- [Renewables and self-generation](13-renewables-self-generation.md)
- [Category 2](06-cat2-capital-goods.md)
- [Target setting](16-target-setting-sbti.md)
- [Measurement workflow](19-measurement-workflow.md)
