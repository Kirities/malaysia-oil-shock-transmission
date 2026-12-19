# Inflation and Fiscal Exposure under an Oil Supply Shock:

*Fuel Price Pass-Through under Malaysia’s Subsidy Regime, January–June 2026*

[Overview](../README.md) · [简体中文](policy-assessment.zh-CN.md)

**Keywords**  Fuel subsidies · Price transmission · Fiscal exposure

## Executive assessment

Between January and April 2026, Malaysia’s reported monthly subsidies for RON95 and diesel rose from about RM0.7 billion to RM7.5 billion. Subsidies limited what eligible motorists paid at the pump, but higher freight and service costs could still reach households. In an illustrative scenario with a 40% Brent price increase and a fixed exchange rate, raising protection against direct fuel costs from 25% to 75% reduces the modelled CPI increase from 1.02 to 0.66 points. The indirect component stays at 0.48 points by assumption. Applying the same coefficients to the observed Brent path shows why the timing of relief matters. With 50% protection, spreading indirect costs over three months shifts the simulated peak from April to May.

## 1. From a shipping disruption to a domestic price shock

The U.S. Energy Information Administration estimates that oil flows through the Strait of Hormuz fell from 21.6 million barrels per day in the fourth quarter of 2025 to 5.1 million in the second quarter of 2026, a decline of about 76%. The flow series covers crude, condensate and petroleum products. Shipping disruptions affect Malaysian buyers through both physical availability and the international prices paid for replacement cargoes. Local production provides some supply, while crude grades, refinery requirements and trade in finished products also shape exposure. [Transit and crude-supply sources](sources.md#event-and-policy-evidence)

Brent rose by 65.5% between February and April, then fell to USD 85.40 per barrel in June. Transport inflation increased by 4.8 percentage points between February and April, compared with 0.5 percentage points for headline inflation. By June, the two rates were 2.8% and 1.9%, respectively. The series are aligned by month and retain their original units. [Monthly observations](../data/monthly_observations.csv)

| Benchmark | February 2026 | April 2026 | June 2026 |
| --- | ---: | ---: | ---: |
| Brent spot price, USD per barrel | 70.89 | 117.29 | 85.40 |
| Malaysia headline CPI, year on year | 1.4% | 1.9% | 1.9% |
| Malaysia transport CPI, year on year | −0.7% | 4.1% | 2.8% |

## 2. Distribution of oil price exposure

**Households.** Administered fuel prices can limit the immediate increase faced by eligible motorists. Households that drive little may experience the shock through food distribution, services or public transport. The purchasing-power effect depends on each household's spending mix and actual access to subsidies and transfers. Sumbangan Tunai Rahmah (STR) provides cash support. Sumbangan Asas Rahmah (SARA) provides MyKad-based credit for essentials. The 2026 programme includes eligible STR recipients beyond the eKasih poor and extremely poor groups, with benefit levels varying by status. [Household programme source](sources.md#event-and-policy-evidence)

**Firms and lenders.** Fuel, freight and imported inputs can increase working-capital needs before a firm can raise prices or collect receivables. Bank Negara Malaysia's RM5 billion SME Stabilisation Relief Facility provides eligible firms with up to RM750,000 in working-capital financing, at a rate of up to 3.75% per year including the guarantee fee, with guarantee coverage up to 80%. These are facility terms. To evaluate delivery, track the elapsed time from a complete application to disbursement, sector coverage, arrears and guarantee claims. Faster processing is particularly valuable when cash is needed before the next payroll or supplier settlement. [Facility source](sources.md#event-and-policy-evidence)

**Public finances.** The Ministry of Finance reported RON95 and diesel subsidies of about RM0.7 billion in January, nearly RM5 billion in March and RM7.5 billion in April. Its 10 June notice listed RM1.99 per litre for eligible BUDI95 purchases and RM3.72 for unsubsidised RON95 for 11–17 June. At those prices, the retail bill differs by RM346 for 200 litres. The budget effect should be calculated separately using eligible volumes, the reimbursable price gap and programme rules. [Fuel-pricing and subsidy sources](sources.md#event-and-policy-evidence)

**Monetary and market conditions.** Bank Negara Malaysia held the Overnight Policy Rate at 2.75% on 7 May. The case for a hold is strongest when the increase remains concentrated in fuel-related prices and expectations are stable. A broader rise in core prices, wages or expectations would change that assessment. A weaker ringgit raises the local-currency cost of a given USD oil price, although the ringgit's response to an oil shock depends on broader trade and financial conditions. Lending spreads and credit availability can also change while the policy rate stays fixed. [May monetary policy statement](https://www.bnm.gov.my/-/monetary-policy-statement-07052026)

## 3. Transmission and sensitivity

The sensitivity analysis examines how exchange-rate movements and fuel-price protection change the response of consumer prices to a given Brent shock. It separates the direct fuel-price contribution from the indirect contribution through other goods and services.

Let `p` be the proportional increase in the USD Brent price and `e` the proportional increase in MYR per USD. Positive `e` represents ringgit depreciation. Ignoring changes in freight, insurance and grade differentials, the proportional change in a benchmark input cost is `m = (1 + p)(1 + e) − 1`.

The scenario model approximates the resulting change in the headline CPI **level**, in index points on a base of 100, as `100 × m × [w × a × (1 − θ) + k]`. The direct term uses a stylised fuel basket weight `w = 0.03`, retail pass-through before additional protection `a = 0.60`, and insulation `θ` of 25%, 50% or 75%. The aggregate indirect coefficient `k = 0.012` applies to non-fuel components such as goods affected by freight costs and stays fixed across scenarios. It captures only indirect effects, so direct fuel effects are counted once. All coefficients are illustrative.

| Ringgit change under 40% higher Brent | 25% direct insulation | 50% direct insulation | 75% direct insulation |
| --- | ---: | ---: | ---: |
| 5% appreciation | 0.84 | 0.69 | 0.54 |
| Unchanged | 1.02 | 0.84 | 0.66 |
| 5% depreciation | 1.20 | 0.99 | 0.78 |

At unchanged exchange rates and 50% insulation, a 40% oil increase adds 0.36 points directly and 0.48 points indirectly. With 5% depreciation the same oil increase raises the benchmark input cost by 47%. The contribution then rises from 0.84 to about 0.99 points. The 27-case grid also covers Brent shocks of 20% and 60%. It isolates the price channel under fixed assumptions. [Full sensitivity results](../data/pass_through_scenarios.csv)

### Timing of indirect transmission

The static comparison holds the indirect coefficient fixed. A separate experiment holds its long-run value fixed and changes the speed of adjustment. Suppose retail prices respond immediately but firms reprice deliveries in staggered contracts. If equal shares update each month over a cycle of $L$ months, the cost entering non-fuel prices is a trailing average. Compare immediate adjustment ($L=1$) with a three-month cycle ($L=3$).

$$
m_t=B_t/B_{\mathrm{Feb}}-1,\qquad
G_t(L)=100\left[wa(1-\theta)m_t+\frac{k}{L}\sum_{j=0}^{L-1}m_{t-j}\right].
$$

Here $B_t$ denotes observed monthly Brent, the exchange rate is held fixed and $G_t$ measures the modelled gap in index points relative to a flat February baseline of 100. Set earlier gaps to zero to isolate the post-February path. January is excluded from the initial conditions. A permanent shock produces the same response under either rule after three months. A temporary shock can leave a larger residual under slower repricing.

![At 50% protection immediate adjustment peaks in April. A three-month indirect response peaks in May and remains higher in June.](../figures/response-paths.png)

**Simulated responses.** Direct protection changes the contemporaneous component only. [Monthly components under all six specifications](../data/response_paths.csv)

| Direct protection | Immediate April peak | Three-month May peak | June, immediate | June, three-month |
| --- | ---: | ---: | ---: | ---: |
| 25% | 1.669 | 1.339 | 0.522 | 0.825 |
| 50% | 1.375 | 1.108 | 0.430 | 0.732 |
| 75% | 1.080 | 0.878 | 0.338 | 0.640 |

With 50% protection, the June direct contribution is 0.184 points under either rule. The indirect contribution rises from 0.246 to 0.548 when April and May remain in the pricing window. The June difference of 0.303 points (before rounding components) is invariant to protection because the direct term cancels. By contrast, peak timing depends on the relative strength of the two channels. At 25% protection, May exceeds April by only 0.011 points under gradual repricing.

The timing condition follows by subtracting the April response from May’s. With three-month averaging, the indirect change is $100k(m_{May}-m_{Feb})/3$, while the direct change is $100wa(1-\theta)(m_{May}-m_{Apr})$. May exceeds April when protection is above roughly 20.6% at the stated coefficients. This threshold depends on the observed price path and the assumed weights. The small margin at 25% makes the peak month sensitive to calibration.

A fiscal review tied only to falling spot prices could therefore miss continuing pressure on delivery costs. Weekly freight invoices and contract reset dates would help distinguish these paths. Six monthly observations cannot identify a lag distribution, and comparing simulated index gaps directly with observed year-on-year rates would mix different baselines.

### Retail protection and delayed indirect costs

In June the three-month scenario leaves 0.548 index points of indirect pressure at every protection level. Raising direct protection from 25% to 75% reduces the total simulated CPI gap from 0.825 to 0.640 points. The indirect share consequently rises from about 66% to 86%. Even when the direct component is small, earlier freight costs can dominate the remaining gap. For a review of subsidy timing, contract renewal dates therefore provide information beyond the prevailing fuel price. [Underlying estimates](../data/response_paths.csv)

## 4. Policy sequence

| Horizon | Decision | Measures to track |
| --- | --- | --- |
| Immediate | Keep the policy rate responsive to underlying inflation and demand. Use a sustained Brent threshold, such as USD 100 per barrel over a 30-day calendar average, to trigger a joint fiscal review. Include the MYR benchmark, fuel volumes and projected budget exposure. | Core inflation, expectations, weekly price gaps, eligible volume and subsidy costs |
| Immediate | Pilot a five-business-day decision target for complete applications from demonstrably affected viable SMEs. Preserve viability assessment and track disbursement separately from approval. | Median and upper-tail wait times, sector coverage, arrears and guarantee claims |
| Medium term | Use existing STR and SARA delivery to test a temporary top-up linked to the cost of essentials. Set an expiry, publish eligibility and measure both missed eligible households and payments outside the target population. | Coverage, reporting-to-payment lag, transfer adequacy and targeting error |
| Medium term | Assess public and industry-held petroleum stocks using release scenarios, product-level drawdown rates, storage costs and terminal access. Test 30-, 60- and 90-day coverage cases against a consistent denominator. | Days of usable stock cover, release lead time, delivery capacity and holding cost |
| Long term | Prioritise transport efficiency, electrification and complementary charging and grid investment. The National Energy Transition Roadmap targets 70% renewable installed power capacity by 2050. Track avoided petroleum use alongside progress toward the power-sector target. | Petroleum use in transport, fleet uptake, charging availability and grid readiness |

The proposed Brent review uses the mean of published daily observations in a trailing 30-calendar-day window. A trigger initiates a review of coverage, cost sharing and expiry. The stock cases can use daily net oil imports for comparison with the IEA member-country benchmark, with product availability and regional logistics assessed separately. [Energy roadmap and IEA stock definitions](sources.md#event-and-policy-evidence)

## 5. Scope and evaluation

The evidence is a descriptive case study of January–June 2026 using published monthly series and dated policy records. The sensitivity model represents a price-level shift relative to a scenario baseline. Year-on-year inflation also depends on shock timing, historical prices and base effects. The observed movements combine changes in oil prices and multiple domestic factors. Identifying an incremental policy effect would require variation in exposure or eligibility and a credible comparison.

A follow-up evaluation could combine weekly retail and benchmark prices with fuel eligibility and sales volumes, use item-level CPI and input-output data to investigate indirect transmission, and link anonymised disbursement records to arrears and business outcomes. A fuller fiscal comparison would quantify household support per ringgit of expenditure and reconcile subsidies with eligible fuel volumes. Together these measures would show which instruments protect real incomes, which preserve productive capacity, and how much fiscal flexibility remains for a longer disruption.
