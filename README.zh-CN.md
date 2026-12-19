# 石油供应冲击下的通胀与财政风险：

*马来西亚燃油补贴机制下的价格传导（2026 年上半年）*

[English](README.md) · [研究报告](docs/policy-assessment.zh-CN.md) · [分析代码](reproduce.py)

燃油补贴改变了国际油价冲击在居民支出和公共财政之间的分布。研究对照布伦特原油价格、零售油价、交通类物价和政府补贴支出，再通过情景模拟考察直接成本补贴比例与企业转嫁运费的速度如何影响消费价格。

![2026 年上半年马来西亚交通类通胀率于 4 月达到 4.1%](overview.svg)

[导读图数据](data/monthly_observations.csv) · [绘图代码](tools/render_overview.py)

## 零售定价与公共支出

2026 年 6 月 11 日至 17 日，马来西亚 RON95 汽油的补贴价为每升 1.99 令吉，未补贴价为每升 3.72 令吉。按这一价差计算，符合资格的车主购买 200 升汽油可节省 346 令吉。政府实际承担的支出还取决于补贴油品的销量和结算规则。

![上下两幅图使用相同的月份刻度。布伦特油价在四月见顶，马来西亚交通类通胀在二月至四月的升幅高于整体通胀。](figures/oil-and-inflation.png)

霍尔木兹海峡运输受阻期间，布伦特原油价格从 2 月的每桶 70.89 美元升至 4 月的 117.29 美元。同期，马来西亚交通类价格同比涨幅扩大 4.8 个百分点，总体通胀率上升 0.5 个百分点。财政部公布的 4 月 RON95 汽油和柴油补贴合计约为 75 亿令吉。[数据与来源](docs/sources.zh-CN.md)

到 6 月，布伦特原油价格已回落至每桶 85.40 美元，交通类价格同比涨幅收窄至 2.8%。总体通胀率仍为 1.9%，与 4 月持平。报告分析了即使家庭能够购买补贴燃油，运费上涨仍会如何影响其日常开支。

- [政策评估报告](docs/policy-assessment.zh-CN.md)
- [月度观测数据](data/monthly_observations.csv)及[来源说明](docs/sources.zh-CN.md)
- [传导敏感性分析结果](data/pass_through_scenarios.csv)

[传导时滞分析](data/response_paths.csv)显示，在直接保护比例为 50% 时，若间接成本分三个月传导，6 月模拟 CPI 相对 2 月基准的差距从 0.430 点增至 0.732 点。[比较模拟路径](figures/response-paths.png)

## 复现图表和情景结果

在仓库根目录使用 Python 3.10 或更新版本运行以下命令。

```sh
python -m pip install -r requirements.txt
python reproduce.py
python -m unittest discover -s tests -v
```

脚本读取仓库内的月度观测值，重绘两幅图，生成六条响应路径，并计算由布伦特油价、汇率和直接燃油价格保护设定构成的 27 种示例情景。安装 Pillow 后即可离线运行。

重建结果表后，运行 `python tools/render_overview.py` 更新导读图。
