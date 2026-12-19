# Inflation and Fiscal Exposure under an Oil Supply Shock:

*Fuel Price Pass-Through under Malaysia’s Subsidy Regime, January–June 2026*

[简体中文](README.zh-CN.md) · [Full report](docs/policy-assessment.md) · [Python analysis](reproduce.py)

Malaysia’s fuel subsidies change where an oil shock first appears. The analysis follows Brent prices through retail fuel pricing, transport costs and public spending. A separate simulation varies the share of direct costs absorbed by subsidies and the time firms take to pass higher freight costs on to consumers.

![Malaysian transport inflation peaked at 4.1% in April during the first half of 2026](overview.svg)

[Figure data](data/monthly_observations.csv) · [Figure code](tools/render_overview.py)

## Retail pricing and public expenditure

For the week of 11–17 June 2026, Malaysia priced subsidised RON95 at RM1.99 per litre for eligible motorists and unsubsidised RON95 at RM3.72. At those prices, eligibility saved a motorist RM346 on 200 litres. The cost to the government depended on the volume of subsidised sales and the reimbursement rules.

![Two aligned panels show monthly Brent peaking in April and Malaysian transport inflation increasing more than headline inflation between February and April 2026.](figures/oil-and-inflation.png)

During the disruption in the Strait of Hormuz, Brent rose from USD 70.89 per barrel in February to USD 117.29 in April. Malaysia’s year-on-year transport inflation rose by 4.8 percentage points over those two months, compared with 0.5 points for headline inflation. The Ministry of Finance reported roughly RM7.5 billion in April subsidies for RON95 and diesel combined. [Data and sources](docs/sources.md)

By June, Brent had fallen to USD 85.40 and transport inflation had eased to 2.8%. Headline inflation was still 1.9%, its April rate. The report examines how freight costs can reach households even when they buy subsidised fuel.

- [Policy assessment](docs/policy-assessment.md)
- [Observed monthly series](data/monthly_observations.csv) and [source notes](docs/sources.md)
- [Pass-through sensitivity results](data/pass_through_scenarios.csv)

In the [timing experiment](data/response_paths.csv), spreading indirect costs over three months raises the simulated June CPI gap from 0.430 to 0.732 index points at 50% protection. [Compare paths](figures/response-paths.png). These are conditional scenarios relative to February.

## Reproduce the figure and scenarios

Run from the repository root with Python 3.10 or newer.

```sh
python -m pip install -r requirements.txt
python reproduce.py
python -m unittest discover -s tests -v
```

The script reads the bundled monthly observations, redraws both figures, generates six response paths and recomputes 27 illustrative combinations of Brent prices, exchange rates and direct fuel-price protection. It runs offline after installing Pillow.

To refresh the overview chart after rebuilding the tables, run `python tools/render_overview.py`.
