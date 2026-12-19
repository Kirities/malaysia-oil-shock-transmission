# Evidence and data provenance

[English report](policy-assessment.md) · [中文报告](policy-assessment.zh-CN.md)

## Monthly observations

The [input CSV](../data/monthly_observations.csv) transcribes six published observations per series, covering January–June 2026. Brent is the calendar-month average spot price in USD per barrel. CPI rates are national year-on-year percentage changes. The transport division includes more than motor fuels. Calendar months align the observations for comparison. The figure preserves the published values and uses separate axes for the two units.

| Series or period | Publisher and source |
| --- | --- |
| Brent, January–June | U.S. Energy Information Administration, [Europe Brent Spot Price FOB, monthly](https://www.eia.gov/dnav/pet/hist/leafhandler.ashx?f=m&n=pet&s=rbrte) |
| CPI, January–February | Department of Statistics Malaysia, [February 2026 CPI bulletin, transport and headline comparisons](https://storage.dosm.gov.my/cpi/cpi_2026-02.pdf#page=41) |
| CPI, March–April | Department of Statistics Malaysia, [April 2026 CPI bulletin, national overview](https://storage.dosm.gov.my/cpi/cpi_2026-04.pdf#page=36) |
| CPI, May–June | Department of Statistics Malaysia, [June 2026 CPI release, pp. 1–2](https://www.dosm.gov.my/site/downloadrelease?id=consumer-price-index-june2026&lang=English) |

## Event and policy evidence

| Topic | Primary record and locator |
| --- | --- |
| Hormuz transit volumes | U.S. Energy Information Administration, [Global Energy Security Data, November 2026, Table 4](https://www.eia.gov/outlooks/steo/report/energysecurity/article.php), based on Vortexa tanker tracking. Data are in million barrels per day and cover crude, condensate and petroleum products. |
| Malaysia's crude-supply exposure | Malaysian Ministry of Finance, [18 April 2026 account of its crude supply statement](https://mof.gov.my/portal/ms/berita/akhbar/malaysia-guna-700-000-tong-minyak-sehari-melebihi-pengeluaran-350-000-tong-sehari-mof). The composition lists 38% of crude supply through Hormuz, whereas the same account describes nearly 40% of imports. The two shares use different stated bases and do not reconcile within the release. This report leaves the import-route share unquantified. |
| Policy rate | Bank Negara Malaysia, [7 May 2026 monetary policy statement](https://www.bnm.gov.my/-/monetary-policy-statement-07052026). |
| SME Stabilisation Relief Facility | Bank Negara Malaysia, [facility FAQ, 15 May 2026, questions 1–5 and 11](https://www.bnm.gov.my/documents/20124/6025157/smesrf-faq-en-15526.pdf). |
| Retail prices and subsidy burden | Malaysian Ministry of Finance, [4 March price notice](https://www.mof.gov.my/portal/images/2026/03/04/Press-Release-Government-Raises-RON97-RON95-And-Diesel-Retail-Prices-From-5-March-2026-To-11-March-2026.pdf) and [10 June price notice, pp. 1–2](https://mof.gov.my/portal/images/2026/06/10/Siaran-Media-Harga-Petroleum-10062026.pdf). The June notice reports approximately RM0.7 billion in January, nearly RM5 billion in March and RM7.5 billion in April for RON95 and diesel combined. Its June figure of RM3.5 billion per month is a projection at then-prevailing prices. |
| Household relief | Government of Malaysia, [SARA 2026 programme information](https://sara.gov.my/en/home.html), including MyKad delivery and different benefit levels for STR recipients according to eKasih status. |
| Energy transition | Ministry of Economy, [National Energy Transition Roadmap, PDF p. 19](https://www.st.gov.my/en/contents/files/download/188/National_Energy_Transition_Roadmap.pdf#page=19). |
| Emergency stock benchmark | International Energy Agency, [Oil Stocks of IEA Countries](https://www.iea.org/data-and-statistics/data-tools/oil-stocks-of-iea-countries), including eligible stock and net-import definitions. |

The [scenario CSV](../data/pass_through_scenarios.csv) is generated from stated assumptions in [the method](policy-assessment.md#3-transmission-and-sensitivity). All rows are illustrative calculations.

## Scope of verification

All [18 monthly observations](../data/monthly_observations.csv) agree with the releases. The 2026 row of EIA's monthly table supplies six prices. Each Malaysian bulletin compares current and preceding year-on-year rates. For January and February see [February PDF page 35 for headline inflation](https://storage.dosm.gov.my/cpi/cpi_2026-02.pdf#page=35) and page 41 for transport. Both rates appear on April PDF page 36 for March and April and June release page 2 for May and June.

EIA Table 4's total oil row excludes LNG and gives a 76.4% decline from 2025 Q4 to 2026 Q2. The underlying Vortexa vessel records were unavailable for independent review. The two ministry notices establish dated retail prices. Page 1 of the June notice distinguishes reported subsidies from forecasts. The central bank statement and FAQ confirm the rate and lending limits. Actual disbursements remain unverified. [STR cash assistance](https://www.malaysia.gov.my/en/topics/rahmah-cash-contribution-str) is distinct from SARA purchase credits. The roadmap's 70% refers to installed capacity. The IEA benchmark of 90 days of net imports cannot establish Malaysia's stock level. Both simulation tables use assumptions. The six months were not used to estimate pass-through coefficients.
