# Oil Shock Transmission and Policy Design in Malaysia

[简体中文](README.zh-CN.md)

This macro-financial policy assessment examines the first half of 2026, when disruption in the Strait of Hormuz raised global oil costs and tested Malaysia's fuel pricing, monetary policy and social protection. It follows the shock from landed costs to the consumer basket, firm cash flow and the public budget.

![Two aligned panels show monthly Brent peaking in April and Malaysian transport inflation increasing more than headline inflation between February and April 2026.](figures/oil-and-inflation.png)

Brent rose from USD 70.89 per barrel in February to USD 117.29 in April. Over the same period, Malaysia's transport inflation moved from −0.7% to 4.1% year on year, while headline inflation increased from 1.4% to 1.9%. The Ministry of Finance reported roughly RM7.5 billion in April RON95 and diesel subsidies. Eligible users paid RM1.99 per litre for subsidised RON95 in the ministry's March and June pricing releases. [Data and sources](docs/sources.md)

The report evaluates who absorbs the shock under five policy instruments. Fuel subsidies absorb part of the immediate price increase through the budget. Targeted transfers protect purchasing power, and working-capital finance helps viable firms bridge temporary cash shortfalls. The policy rate addresses wider inflation and demand conditions. Petroleum reserve design and transport electrification address the exposure to future disruptions.

- [Policy assessment](docs/policy-assessment.md)
- [Observed monthly series](data/monthly_observations.csv) and [source notes](docs/sources.md)
- [Pass-through sensitivity results](data/pass_through_scenarios.csv)

## Reproduce the figure and scenarios

Run from the repository root with Python 3.10 or newer.

```sh
python -m pip install -r requirements.txt
python reproduce.py
```

The script reads the bundled monthly observations, redraws the figure and recomputes 27 illustrative combinations of Brent prices, exchange rates and direct fuel-price protection. It runs offline after installing Pillow.
