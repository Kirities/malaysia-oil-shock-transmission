# 证据与数据来源

[中文报告](policy-assessment.zh-CN.md) · [English](sources.md)

## 月度观测值

[输入数据](../data/monthly_observations.csv)覆盖 2026 年 1 月至 6 月。布伦特价格是按自然月计算的平均现货价格，单位为美元/桶。CPI 使用马来西亚全国同比涨幅，交通类 CPI 涵盖车用燃油以外的项目。图中各指标按月份对齐，保留原值和各自的计量轴。

| 指标或时段 | 发布机构及来源 |
| --- | --- |
| 1–6 月布伦特油价 | 美国能源信息署，[布伦特原油月度现货价格](https://www.eia.gov/dnav/pet/hist/leafhandler.ashx?f=m&n=pet&s=rbrte) |
| 1–2 月 CPI | 马来西亚统计局，[2026 年 2 月 CPI 公报，整体和交通类同比对照](https://storage.dosm.gov.my/cpi/cpi_2026-02.pdf#page=41) |
| 3–4 月 CPI | 马来西亚统计局，[2026 年 4 月 CPI 公报，全国概况](https://storage.dosm.gov.my/cpi/cpi_2026-04.pdf#page=36) |
| 5–6 月 CPI | 马来西亚统计局，[2026 年 6 月 CPI 公报，第 1–2 页](https://www.dosm.gov.my/site/downloadrelease?id=consumer-price-index-june2026&lang=English) |

## 事件与政策依据

| 主题 | 原始资料与定位 |
| --- | --- |
| 霍尔木兹海峡运输量 | 美国能源信息署，[《全球能源安全数据》，2026 年 11 月，表 4](https://www.eia.gov/outlooks/steo/report/energysecurity/article.php)。依据 Vortexa 油轮追踪数据计算，以百万桶/日计，涵盖原油、凝析油及石油产品。 |
| 马来西亚原油供应暴露 | 马来西亚财政部，[2026 年 4 月 18 日原油供应声明相关报道](https://mof.gov.my/portal/ms/berita/akhbar/malaysia-guna-700-000-tong-minyak-sehari-melebihi-pengeluaran-350-000-tong-sehari-mof)。同一材料一处按原油总供应给出 38%，另一处按进口量给出接近 40%。两个口径在材料内无法核对，因此报告未采用确定的经海峡进口占比。 |
| 政策利率 | 马来西亚国家银行，[2026 年 5 月 7 日货币政策声明](https://www.bnm.gov.my/-/monetary-policy-statement-07052026)。 |
| 中小企业稳定纾困融资 | 马来西亚国家银行，[2026 年 5 月 15 日计划问答，第 1–5、11 题](https://www.bnm.gov.my/documents/20124/6025157/smesrf-faq-en-15526.pdf)。 |
| 燃油零售价与补贴 | 马来西亚财政部，[3 月 4 日定价公告](https://www.mof.gov.my/portal/images/2026/03/04/Press-Release-Government-Raises-RON97-RON95-And-Diesel-Retail-Prices-From-5-March-2026-To-11-March-2026.pdf)及[6 月 10 日定价公告，第 1–2 页](https://mof.gov.my/portal/images/2026/06/10/Siaran-Media-Harga-Petroleum-10062026.pdf)。后者披露 1 月、3 月和 4 月 RON95 与柴油的合计补贴，分别约为 7 亿、近 50 亿及约 75 亿令吉。6 月公告所列每月 35 亿令吉是基于当时价格的预测。 |
| 家庭援助 | 马来西亚政府，[2026 年 SARA 计划说明](https://sara.gov.my/en/home.html)，包括 MyKad 发放途径及 STR 领取者按 eKasih 资格确定的不同额度。 |
| 能源转型 | 马来西亚经济部，[《国家能源转型路线图》，PDF 第 19 页](https://www.st.gov.my/en/contents/files/download/188/National_Energy_Transition_Roadmap.pdf#page=19)。 |
| 紧急石油储备基准 | 国际能源署，[成员国石油库存](https://www.iea.org/data-and-statistics/data-tools/oil-stocks-of-iea-countries)，包括合资格库存与净进口口径。 |

[情景数据](../data/pass_through_scenarios.csv)依据[方法部分](policy-assessment.zh-CN.md#3-传导机制与敏感性分析)的设定计算，各行对应一组示例假设。

## 核对范围

逐月核对 [18 个观测值](../data/monthly_observations.csv)，均与发布值一致。EIA 月表 2026 年行提供六个油价。马来西亚统计局每份公报同时给出当月和上月的同比率。1–2 月总体见 [2 月公报 PDF 第 35 页](https://storage.dosm.gov.my/cpi/cpi_2026-02.pdf#page=35)，交通见第 41 页。3–4 月两项均见 4 月公报第 36 页，5–6 月见 6 月新闻稿第 2 页。

EIA 表 4 采用石油合计行，不含液化天然气。2025 年第四季度至 2026 年第二季度降幅为 76.4%。未独立核查 Vortexa 船舶记录。财政部两份价格公告提供特定日期的零售价，6 月公告第 1 页区分已报告补贴和预测。央行声明及问答确认政策利率及贷款上限，实际放款额未知。[STR 现金援助](https://www.malaysia.gov.my/en/topics/rahmah-cash-contribution-str)与 SARA 购物额度分属不同项目。路线图的 70% 指装机容量占比。国际能源署的 90 天净进口基准不能用于推断马来西亚实际库存。两张模拟表均由假设计算，未以这六个月估计传导系数。
