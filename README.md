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

## Oil price reversal through June

The fall from April to June removed USD 31.89 of the USD 46.40 increase since February. About 69% of the increase in dollars had unwound, leaving Brent roughly one fifth above its February level. A freight operator renewing a contract in June might still have to recover costs incurred when prices were considerably higher. A motorist buying fuel that week faced a different calculation, governed by the applicable retail price and the litres qualifying for support.

The difference is visible in the domestic series. In February transport inflation ran 2.1 percentage points below the headline rate. In April it ran 2.2 points above it. By June that premium had narrowed to 0.9 points. These comparisons describe the changing position of transport in the price distribution. Calculating how much transport added to headline inflation would require its expenditure weight and the underlying price indices.

## Transmission under staggered price adjustment

The [monthly experiment](data/response_paths.csv) uses February as a common starting point. The first specification lets higher input prices reach both retail fuel and other goods immediately. The second keeps the same direct response but spreads the indirect effect evenly across three months. This could arise if three groups of suppliers reset their prices at different dates. Each supplier group then carries its most recent price forward until the next reset.

At half protection, the gradual response lowers the April gap by about 0.342 index points. It raises the June gap by about 0.303 points. The first result describes relief during the initial price rise. The second measures pressure that persists as oil prices retreat. A household budgeting for April and a treasury deciding in June whether to extend support would therefore draw different lessons from the same delay.

There is also a measurable amount of pressure beyond the observation window. If the benchmark were to return immediately to February's level after June and stay there, the gradual rule would still carry about 0.286 points into July and 0.082 into August. These conditional calculations follow directly from the May and June contributions in the experiment. They show why a lower peak can coexist with the same cumulative exposure once firms finish adjusting prices.

## Coverage of household relief

At the quoted June prices, a household purchasing fifty eligible litres saves RM86.50 compared with buying the same amount without the discount. A household purchasing two hundred eligible litres saves four times as much. A household with no vehicle receives no direct saving at the pump, even if it spends a large share of its income on groceries delivered by road. The retail price gap determines the saving per litre. Travel needs and eligibility determine how much of that saving reaches each household.

The [policy assessment](docs/policy-assessment.md) compares this benefit with support for essentials and short-term business finance. Cash or purchasing credit can reach families whose main exposure is through delivered goods. Working-capital finance can help a viable supplier pay a fuel bill before receiving payment from a customer. Evaluating either instrument requires a date as well as an amount. A payment arriving after a household has already cut food purchases or a firm has missed payroll may leave costs that later reimbursement cannot fully reverse.

## A fiscal review during a retreat in spot prices

The reported April subsidy bill covers both diesel and RON95. Estimating the effect of changing one administered price requires a separate volume for each product and the price difference the government actually reimburses. A review should also separate the cost incurred on current sales from payments against claims accumulated earlier. Otherwise a rise in cash spending could be mistaken for a renewed increase in exposure on newly purchased fuel.

Currency movements add another reason to examine domestic procurement costs. A forty percent rise in the dollar oil price accompanied by a five percent increase in ringgit per dollar raises the local benchmark by forty-seven percent. The extra two percentage points beyond simple addition arise because the currency change applies to the higher oil price. In the [scenario grid](data/pass_through_scenarios.csv), that interaction affects the cost entering both direct and indirect channels.

The practical implication is to compare three sets of records at each review. Product-level claims show where public spending is concentrated. Freight invoices indicate how much of the earlier shock is still entering retail prices. Household expenditure and benefit records show who is absorbing the remaining burden. A retreat in Brent can support a smaller fuel commitment while leaving a case for temporary assistance with essentials.

## Reproduce the figure and scenarios

Run from the repository root with Python 3.10 or newer.

```sh
python -m pip install -r requirements.txt
python reproduce.py
python -m unittest discover -s tests -v
```

The script reads the bundled monthly observations, redraws both figures, generates six response paths and recomputes 27 illustrative combinations of Brent prices, exchange rates and direct fuel-price protection. It runs offline after installing Pillow.

To refresh the overview chart after rebuilding the tables, run `python tools/render_overview.py`.
