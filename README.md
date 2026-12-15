# CBAM embedded emissions calculator

What will the EU Carbon Border Adjustment Mechanism (CBAM) cost an importer of Indian aluminium, year by year to 2034, and how much does actual emissions data save against the EU's default values?

The worked example is **Hindalco Industries**, India's largest primary aluminium maker, using its public FY2025-26 Integrated Annual Report and BRSR. The EU importer and its volumes are illustrative. This is an independent learning project on public data. No client or employer data is used.

![Cost per tonne of ingot](outputs/fig1_ingot_cost.png)

## Headline results

| Item | Result |
|---|---|
| Ingot direct emissions, actual data | 1.856 tCO2e/t |
| India default value for unwrought aluminium | 1.870 tCO2e/t (plus 10%, 20%, 30% mark-up) |
| Share of Hindalco's reported 19.2 t/t that CBAM covers | 10% |
| Ingot cost, actual data | EUR 37/t in 2026, EUR 95/t in 2030, EUR 158/t in 2034 |
| Importer bill 2026-2034 (27,000 t a year) | EUR 23.6 m with actual data, EUR 47.7 m with defaults |
| Checks, Excel against Python | 80 of 80 pass |

### By good (2030)

| CN | Good | Actual (tCO2e/t) | India default | Cost actual (EUR/t) | Cost default (EUR/t) |
|---|---|---:|---:|---:|---:|
| 7601 10 | Unwrought aluminium (primary ingot) | 1.856 | 1.870 | 95.47 | 144.34 |
| 7606 | Plates sheets and strip over 0.2 mm | 2.099 | 4.126 | 113.65 | 391.18 |
| 7607 | Aluminium foil up to 0.2 mm | 2.304 | 4.126 | 126.26 | 386.36 |

The full list, with what would change each answer, is in [outputs/findings.md](outputs/findings.md).

## What's inside

| Path | What it is |
|---|---|
| `model/Hindalco_CBAM_calculator.xlsx` | Workbook with live formulas: inputs, assumptions, rules, emissions, calculations for six scenarios, outputs, sensitivity, data issues and 80 checks against Python |
| `cbam.py`, `charts.py` | Python engine and charts that give the same numbers |
| `hindalco_cbam.ipynb` | Notebook that runs the calculation step by step |
| `data/` | Inputs with sources, goods, phase-out schedule and labelled assumptions |
| `report/Hindalco_CBAM_Methodology_Report.docx` and `.pdf` | Methodology report |
| `report/Hindalco_CBAM_Deck.pptx` and `.pdf` | 13-slide summary deck |
| `outputs/` | Result tables (CSV), six charts and findings |

## How to run

```bash
pip install -r requirements.txt
python cbam.py      # rebuilds outputs/*.csv and prints the checks
python charts.py    # rebuilds the six charts
jupyter notebook hindalco_cbam.ipynb
```

Open the workbook in Excel. Blue cells are inputs. Change a value and every sheet updates.

## Rules and standards

| Source | Used for |
|---|---|
| Regulation (EU) 2023/956 (CBAM), as amended by Regulation (EU) 2025/2083 (Omnibus, 8 Oct 2025) | Scope, Annex II direct-only rule for aluminium, 50 t de minimis (Art. 2a), Article 31 adjustment |
| Implementing Regulation (EU) 2025/2547 (16 Dec 2025) | How embedded emissions are calculated in the definitive period |
| Implementing Regulation (EU) 2025/2621 (16 Dec 2025), corrected by (EU) 2026/1740 (20 Jul 2026) | Default values by country and the 10%, 20%, 30% mark-up |
| Implementing Regulation (EU) 2025/2620 (16 Dec 2025) | Benchmarks and the free allocation adjustment |
| Implementing Regulation (EU) 2025/2548 and Commission price notices (Apr, Jul, Oct 2026) | Certificate price: quarterly in 2026, weekly from 2027 |
| Directive 2003/87/EC, Art. 10a(1a), and Implementing Decision (EU) 2026/1862 | CBAM factor 2026 to 2034 and cross-sectoral correction factor |
| Commission proposal COM(2026) 616 (17 Jul 2026) | Slower phase-out, as a scenario only (not law) |
| IAI Aluminium Sector GHG Protocol (Oct 2006) | Tier 1 prebake anode factor and Tier 2 cross-check |
| SMM analysis of 2026 CBAM exposure for HS 7601 by country; Argus on the final aluminium benchmarks (Dec 2025) | Independent cross-check of default values and benchmarks |
| GTRI estimate reported by Business Standard (31 Dec 2025) | Comparison with the published headline for Indian exporters |

## Note

This is an independent learning project built on Hindalco Industries' public FY2025-26 disclosures. It is not affiliated with or endorsed by Hindalco, it is not legal advice, and the EU volumes are illustrative.
