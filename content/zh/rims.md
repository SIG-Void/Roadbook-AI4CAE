在 904 款轮辋的仿真对比中，Rim0589 的车轮区域阻力最低，整车阻力并列第 314。Rim0265 的整车阻力最低，车轮区域阻力排第 4。两项排名都按阻力从小到大排列。

## 都取第 90 名，会选中哪些轮辋？

同济大学和查尔姆斯理工大学的 [DrivAerRim](https://arxiv.org/abs/2611.08842) 团队在同一辆旅行车上更换轮辋，保持车身、轮胎和来流条件不变。车轮区域包括车轮总成、轮罩和悬架。下面用[公开仿真数据](https://huggingface.co/datasets/BeyondXia1212/DrivAerRim/tree/5785345d66b63409df6057cf94635a2a5f129b2a/NumData)中的车轮区域阻力系数和整车阻力系数（CD）分别排序，以各自第 90 名的数值为入选上限。

| 排序依据 | 第 90 名的阻力系数 | 保留并列后入选 |
| --- | ---: | ---: |
| 车轮区域 | 0.0662 | 97 款 |
| 整车 | 0.2385 | 92 款 |

**两份名单中有 39 款重合。** 整车 CD 达标的轮辋有 92 款。按车轮区域 CD 初筛、只复算入选的 97 款时，会漏掉其中 53 款。滑块调整车轮区域的排名上限，整车筛选条件保持为 CD ≤ 0.2385。

<div id="rim-selection" hidden>
<label for="region-rank">车轮区域排名上限</label>
<output for="region-rank"></output>
<input id="region-rank" type="range" min="1" max="904" value="90">
<div class="rim-bar" aria-hidden="true"></div>
<div class="rim-counts" aria-live="polite"></div>
</div>

车轮区域的排名上限放宽到第 511 名时，整车名单中的 92 款全部入选。计入并列项后，需要复算 **527 款**。这里用仿真得到的车轮区域 CD 做初筛。若改用代理模型的预测值筛选，可以固定整车阻力上限和复算预算，统计各模型漏选的方案数。

## 从两款轮辋查起

| 轮辋 | 车轮区域 CD | 整车 CD |
| --- | ---: | ---: |
| Rim0589 | 0.0578 | 0.2409 |
| Rim0265 | 0.0616 | 0.2334 |

从 Rim0589 换成 Rim0265，车轮区域 CD 增加 0.0038，整车 CD 降低 0.0075。用 `Cd_Accumulated_Combined.csv` 中两款轮辋的数据，沿车长绘制两条累计阻力曲线。在曲线开始分开的区段，比较两组仿真的表面压力分布。

[论文图 1 和表 3](https://arxiv.org/html/2611.08842v1#Sx3.T3)定义了各个部件。按[作者的计算脚本](https://github.com/Beyond0619/DrivAerRim/blob/2fa74d5246bfdc3bd141e729dff23d9b07150b97/Codes/plot_rim_aero_analysis.py#L308-L318)，车轮区域包括车轮总成、轮罩和悬架。把左前、左后各三项按原符号相加，再乘 2 计入右侧。由旋转力矩折算的通风阻力单列。整车直接读 `Cd` 列。

## 用原始数据复算

下载[作者的系数表 ↓](https://huggingface.co/datasets/BeyondXia1212/DrivAerRim/resolve/5785345d66b63409df6057cf94635a2a5f129b2a/NumData/Force_Coefficients_Combined.csv)和<a href="../../assets/examples/rims.py" download>复算脚本 ↓</a>，放在同一个目录中。原表采用 [CC BY-NC 4.0 许可](https://huggingface.co/datasets/BeyondXia1212/DrivAerRim#license-and-provenance)。两次排序都保留表中精度下的全部并列项。

```bash
python3 rims.py
python3 rims.py --rank 180 --target 90
```

第二条命令将车轮区域排名上限改为第 180 名，整车排名上限仍为第 90 名。计入并列项后，入选的 196 款中有 59 款达到整车阻力目标。

## 风洞里还要核对什么？

这 904 个算例采用光滑底板和开放道路条件，来流速度 140 km/h，偏航角 0°。研究团队用稳态仿真计算气动力，对最后 500 次迭代取平均。

研究团队另做了一组风洞试验，比较加装前轮导流板前后的整车阻力。试验使用[带底部细节和固定支柱的模型，地面采用五带系统](https://arxiv.org/html/2611.08842v1#Sx2.F1)。在[图 11 的风洞对照试验](https://arxiv.org/html/2611.08842v1#Sx5.F11)中，加装前轮导流板后，实测整车 CD 降低约 0.007。四种湍流模型都预测阻力会降低，预测降幅约为 0.010 至 0.014。

轮辋改形也有单独的风洞对照。[比亚迪丰田 bZ3 研究的图 33](https://castjournals.cast.org.cn/joweb/qcgcxb/CN/1154016882916057679)记录了油泥模型阶段的风洞对照结果。部分下车身改动在仿真和试验中得到的阻力变化方向相反。对于轮辋改动，采用滑移网格的瞬态计算更接近实测值。两组计算同时改变了求解方法和车轮旋转的处理方式。

[马自达与 OpenAI 怎样复核整车阻力](mazda.md) · [换一种车尾，表面压力还能预测准吗？](benchmarks.md#carbench)
