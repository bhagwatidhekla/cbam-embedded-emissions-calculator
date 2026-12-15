# Methodology: EU CBAM cost of aluminium from Hindalco

## 1. Question

An EU importer buys primary ingot (CN 7601 10), rolled sheet (7606) and foil (7607) from Hindalco. From 2026 it must buy CBAM certificates for the emissions embedded in those goods. What will that cost each year to 2034, and how much does actual data save against default values?

## 2. Rules

- **Regulation (EU) 2023/956 (CBAM), as amended by Regulation (EU) 2025/2083 (Omnibus, 8 Oct 2025)**: Scope, Annex II direct-only rule for aluminium, 50 t de minimis (Art. 2a), Article 31 adjustment.
- **Implementing Regulation (EU) 2025/2547 (16 Dec 2025)**: How embedded emissions are calculated in the definitive period.
- **Implementing Regulation (EU) 2025/2621 (16 Dec 2025), corrected by (EU) 2026/1740 (20 Jul 2026)**: Default values by country and the 10%, 20%, 30% mark-up.
- **Implementing Regulation (EU) 2025/2620 (16 Dec 2025)**: Benchmarks and the free allocation adjustment.
- **Implementing Regulation (EU) 2025/2548 and Commission price notices (Apr, Jul, Oct 2026)**: Certificate price: quarterly in 2026, weekly from 2027.
- **Directive 2003/87/EC, Art. 10a(1a), and Implementing Decision (EU) 2026/1862**: CBAM factor 2026 to 2034 and cross-sectoral correction factor.
- **Commission proposal COM(2026) 616 (17 Jul 2026)**: Slower phase-out, as a scenario only (not law).
- **IAI Aluminium Sector GHG Protocol (Oct 2006)**: Tier 1 prebake anode factor and Tier 2 cross-check.
- **SMM analysis of 2026 CBAM exposure for HS 7601 by country; Argus on the final aluminium benchmarks (Dec 2025)**: Independent cross-check of default values and benchmarks.
- **GTRI estimate reported by Business Standard (31 Dec 2025)**: Comparison with the published headline for Indian exporters.

## 3. Formula

For each good and year:

- Specific embedded emissions (SEE): actual data, or the India default value x (1 + mark-up). The mark-up is 10% in 2026, 20% in 2027 and 30% from 2028.
- Free allocation adjustment (FAA) per tonne = CBAM factor x cross-sectoral correction factor (100%) x benchmark.
- Net certificates per tonne = max(0, SEE - FAA - carbon price paid / CBAM price). India's carbon price paid is zero (A14).
- Cost = net certificates x CBAM price x tonnes.

Aluminium goods carry direct emissions only (Regulation 2023/956, Annex II). Electricity, including Hindalco's captive coal power, is indirect and outside scope.

## 4. Actual emissions

| Part | tCO2e/t | Source |
|---|---:|---|
| Anode CO2 (prebake, Tier 1) | 1.600 | IAI 2006, Table 1; includes pitch volatiles and packing coke |
| PFC | 0.176 | Hindalco IAR FY2025-26, p.187 |
| Other fuels | 0.080 | Assumption A4 |
| **Ingot (7601 10)** | **1.856** | Sum |
| Sheet (7606) | 2.099 | 0.15 process + 1.05 x ingot |
| Foil (7607) | 2.304 | 0.1 process + 1.05 x sheet |

Cross-check: the IAI Tier 2 equation with a net anode consumption of 0.41 t C per t, 2% sulphur and 0.4% ash, plus 0.1 t for baking, gives 1.567 t, within 10% of the Tier 1 factor.

## 5. Prices

2026 uses the average of the published quarterly prices (EUR 75.36, 75.28, 82.32) and Q3 again for Q4 (A8): EUR 78.82. From 2027 the central case is EUR 85, with EUR 65 and EUR 130 as low and high cases.

## 6. Scenarios

| Scenario | Ingot 2026 (EUR/t) | Ingot 2030 | Ingot 2034 | Importer 2026-2034 |
|---|---:|---:|---:|---:|
| Actual data, current law | 36.93 | 95.47 | 157.76 | EUR 23,571,474 |
| Default values with mark-up | 52.78 | 144.34 | 206.63 | EUR 47,721,444 |
| Actual data, proposed slower phase-out | 36.93 | 86.40 | 139.62 | EUR 21,564,202 |
| Actual data, low price (EUR 65) | 36.93 | 73.01 | 120.64 | EUR 18,287,935 |
| Actual data, high price (EUR 130) | 36.93 | 146.01 | 241.28 | EUR 35,459,439 |
| Actual data, indirect added from 2030 (hypothetical) | 36.93 | 1,290.55 | 1,352.84 | EUR 187,626,144 |

The indirect case adds 14.06 t per t from 2030: 14.0 MWh per t x 1.004 tCO2 per MWh. The factor comes from Hindalco's captive heat rate of 2496 kcal per kWh and the IPCC default for sub-bituminous coal (96.1 kg CO2 per GJ). It is hypothetical.

## 7. Sensitivity (2030 importer cost, base EUR 2,730,156)

| Driver | Low | High |
|---|---:|---:|
| Default values instead of actual | +0 | +2,885,335 |
| CBAM price 2027 on (EUR 65 to 130) | -642,390 | +1,445,377 |
| Anode factor (+/-10%) | -373,388 | +373,388 |
| PFC intensity (+/-50%) | -205,363 | +205,363 |
| Other fuels (0 to 0.16) | -186,694 | +186,694 |
| Phase-out schedule (proposed vs current) | -248,835 | +0 |
| Benchmark (+/-5%) | -85,433 | +85,433 |

## 8. Assumptions

| ID | Item | Value | Why |
|---|---|---|---|
| A1 | eu_volume_7601 | 20000 t per year | Illustrative: a fictional EU importer buys 20,000 t of Hindalco primary ingot a year. Hindalco does not publish EU volumes. |
| A2 | eu_volume_7606 | 5000 t per year | Illustrative volume of rolled sheet bought from Hindalco. |
| A3 | eu_volume_7607 | 2000 t per year | Illustrative volume of foil bought from Hindalco. |
| A4 | other_fuel_direct | 0.08 tCO2/t Al | Fuel for cell preheating and casthouse holding furnaces. Not published by Hindalco; typical small share of smelter direct emissions. |
| A5 | net_anode_consumption | 0.41 t C/t Al | Typical modern prebake net anode consumption, used only to cross-check the Tier 1 factor (Tier 2 method). |
| A6 | anode_baking_extra | 0.10 tCO2/t Al | Pitch volatiles and packing coke on top of Tier 2 anode consumption, for the cross-check only. |
| A7 | price_2027_on_central | 85 EUR/t | Close to the Q3 2026 price of EUR 82.32, held flat in real terms. |
| A8 | price_2026_q4 | 82.32 EUR/t | Q4 2026 price is published on 4 Jan 2027; assumed equal to Q3 2026. |
| A9 | rolling_direct | 0.15 tCO2/t | Fuel for remelting, homogenising, reheating and annealing in a rolling mill. Not published by Hindalco. |
| A10 | foil_direct | 0.10 tCO2/t | Fuel for annealing foil. Not published by Hindalco. |
| A11 | precursor_ratio | 1.05 t per t | Net metal input per tonne of rolled product or foil, after own scrap is remelted. |
| A12 | price_low | 65 EUR/t | Low price case for 2027 onward. |
| A13 | price_high | 130 EUR/t | High price case for 2027 onward. |
| A14 | carbon_price_paid_india | 0 EUR/t | India has no explicit carbon price that CBAM can deduct today. The CCTS trades credits from 2026-27 but does not set a price per tonne paid. See the India CCTS case study. |
| A15 | smelter_sec | 14.0 MWh/t Al | Typical AC power use of a modern prebake smelter, used only in the hypothetical indirect case. |
| A16 | benchmark_actual_same | 1 flag | Column A and Column B benchmarks assumed equal for aluminium, as 2025/2620 point 5.2.4 sets no specific rules for aluminium (see DI2). |
| A17 | indirect_from_year | 2030 year | Hypothetical: indirect emissions added to aluminium from 2030. Not law; the Commission review COM(2025)783 asked whether to extend scope. |
| A18 | coal_type | sub-bituminous label | Indian thermal coal treated as sub-bituminous for the IPCC default factor. |

## 9. How it compares with real CBAM analysis

| Origin (2026, default values) | Net certificates per tonne of ingot |
|---|---:|
| India | 0.670 |
| UAE, Bahrain, Egypt, Kazakhstan, UK | 0.670 |
| Australia, Brazil, Saudi Arabia, US and others | 0.483 |
| Canada | 0.769 |
| Russia | 0.989 |
| South Africa | 1.207 |
| China | 1.913 |
| Mozambique | 2.130 |
| Hindalco ingot, actual data (this model) | 0.469 |

- **Default values and benchmarks cross-checked.** SMM's country table gives India 0.670 certificates per tonne in 2026. My default case gives 0.670 (1.870 x 1.10 minus 0.975 x 1.423). Argus's December 2025 report on the approved benchmarks gives 1.423 for primary aluminium, plus 0.056 for sheet and 0.166 for foil, the values in goods.csv. The EUR-Lex text confirms point 5.2.4 sets no specific rules for aluminium, which supports A16.
- **Where Hindalco stands.** With actual data, Hindalco's ingot needs 0.469 certificates a tonne in 2026, just under the lowest default group and a quarter of China's. Other producers can use actual data too.
- **Against the headline estimates.** GTRI's widely reported estimate is that Indian steel and aluminium exporters may need to cut prices by 15% to 22%. It does not give an aluminium-only figure or its assumptions. For primary ingot, the direct-only rule keeps the 2026 cost near EUR 37 a tonne, about 3% of Hindalco's upstream EBITDA per tonne. The real risk is indirect emissions entering scope, shown in the hypothetical case.
- **Phase-out proposal cross-checked.** COM(2026) 616 keeps 91.5% in 2028 and 15% from 2034 to 2037, ending in 2038. The model's proposed schedule matches for 2028 and 2034. It stops at 2034, so the extra years to 2037 are outside its range.

## 10. Checks

The workbook calculates every scenario, good and year with live formulas. The Checks sheet compares 80 values with `cbam.py`, including the published default values with mark-up (2.057, 2.244, 2.431). All pass. `cbam.checks()` runs 11 more tests in Python.
