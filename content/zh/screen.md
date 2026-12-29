在 DrivAerML 的 50 个测试方案中，472 号的仿真阻力系数最低。按预测风阻从低到高排序，核岭回归将它排在第 2 位，五近邻法排在第 5 位。

<h2 id="budget">筛选多少款车身才能找到风阻最低的方案？</h2>

每格代表一个车身方案，按预测阻力系数（Cd）从小到大排列。拖动滑块可调整入选方案数。下方列出每份名单中仿真 Cd 最低的方案，数值来自已有的计算流体力学（CFD）仿真结果。

<div data-lesson="screen"></div>

<h2 id="error">两种模型预测的风阻与仿真值相差多少？</h2>

两种模型都用 16 个车身外形参数预测 Cd。选择方案编号后，表中会显示两个预测值和一个仿真值。三者都以 2.17 m² 为参考面积，排名第 1 表示该列的 Cd 最低。

<div data-lesson="screen" data-part="prediction"></div>

<p id="error-example"><span data-calc="run">472</span> 号方案的核岭回归预测值为 <span data-calc="predicted">0.2367780</span>，仿真值为 <span data-calc="ref">0.2336048</span>。两者相差约 <span data-calc="delta">0.0031732</span>。将绝对差除以仿真值，得到绝对百分比误差 <strong data-calc="percent">1.358%</strong>。</p>

误差按舍入前的数值计算。对 50 个方案的绝对百分比误差取平均，得到平均绝对百分比误差（MAPE）。五近邻法的 MAPE 为 **5.646%**，核岭回归为 **0.953%**。评估仿真与实车之间的偏差还需要同一工况下的风洞或道路测量数据。

[OpenAI 与马自达](mazda.md)在另一项研究中报告了 0.95% 的平均预测误差。该研究未披露完整的误差计算公式。

<h2 id="area">同一辆车，为什么有两个 Cd？</h2>

[472 号方案的原始文件](https://huggingface.co/datasets/neashton/drivaerml/tree/5d448b209bf654503c64ce7261c34fa125f46392/run_472)中，同一次仿真有两份阻力系数记录，分别使用本车迎风面积和统一参考面积。

根据[阻力公式](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-equation/)，阻力等于动压乘以 Cd 和参考面积 A。两份记录采用相同的动压和阻力值。参考面积改变时，Cd 随之改变，Cd × A 保持不变。

| 472 号方案的文件 | 参考面积 A | Cd | Cd × A |
| --- | ---: | ---: | ---: |
| `force_mom_472.csv` | 本车迎风面积 1.936 m² | 0.2618401 | 0.5069224 m² |
| `force_mom_constref_472.csv` | 统一面积 2.17 m² | 0.2336048 | 0.5069224 m² |

`geo_ref_472.csv` 记录这两个面积。筛选时统一用 2.17 m²，在相同动压下，按 Cd 排序就等同于按阻力排序。混用两种参考面积，会把系数定义的差异算进预测误差。

<h2 id="surrogate">两种代理模型如何预测风阻</h2>

**代理模型**根据已有的仿真数据估计新方案的性能。两种模型使用相同的 400 个训练样本，每个样本包含 16 个车身外形参数和一个仿真 Cd。

- **五近邻法（KNN）**按 16 个标准化参数的欧氏距离，找出与待测方案最接近的 5 个训练样本。它们的 Cd 均值就是预测值。
- **核岭回归**用高斯核衡量待测方案与 400 个训练样本的相似度。训练时根据已知 Cd 拟合权重。预测时把相似度与权重相乘求和，再加回训练集均值。

两种模型都只预测一个整车 Cd。若要查找阻力增加的位置，可以比较相同工况下两版车身的表面压力和壁面剪应力。[车身表面文件](https://huggingface.co/datasets/neashton/drivaerml) `boundary_472.vtp` 记录车身表面的物理量。周围空气的体网格和流场保存在 `volume_472.vtu`。下载时按 `.00.part`、`.01.part` 的顺序合并两段，合计约 45.3 GB。

复现这次风阻筛选，只需下载下方的算例包。训练脚本读取其中的数据表和样本划分。预测表面压力这类分布量时，还要保留各位置的参考值。[铝杆算例](guide.md#handoff)展示了同一次仿真如何分别为伸长量和位移场提供训练数据。

<h2 id="test">复现 50 款车身的风阻筛选结果</h2>

<p><a href="../../assets/examples/drag-screen.zip" download>下载公开数据表、训练代码和 50 个方案的预测结果 ↓</a></p>

解压后进入 `drag-screen` 目录。使用 Python 3.9 或更高版本，安装 NumPy 后运行 `python3 train.py`。脚本会重新生成包内的 `predictions.csv`。脚本用 [DrivAerML 的 full 划分](https://huggingface.co/datasets/neashton/drivaerml/tree/5d448b209bf654503c64ce7261c34fa125f46392)，400 例训练、34 例验证、50 例测试。输入列是[相对基准车的形变参数](https://arxiv.org/html/2408.11969v1#Sx3.F2)，方案编号用于关联记录。

脚本按编号从 `geo_parameters_all.csv` 读取外形参数，从 `force_mom_constref_all.csv` 读取仿真 Cd。472 号的 16 个参数与单车文件 `geo_parameters_472.csv` 一致。

去掉方案编号后，训练集的输入表有 400 行、16 列。第一项外形参数 `Vehicle_Length` 表示相对基准车的长度变化。在 400 个训练方案中，这一列的均值约为 51.534，标准差约为 116.233。

472 号属于测试集。它的 `Vehicle_Length` 原始值是 154.044。沿用训练集的均值和标准差，换算后得到 **(154.044 − 51.534) / 116.233 ≈ 0.882**。其余 15 列各用自己的训练集均值和标准差做同样的换算。

核岭回归在验证集上比较 42 组参数，按平均绝对误差选定核宽度 16、正则化系数 0.0001。选定参数后，用测试集计算预测误差并比较筛选结果。

在 `predictions.csv` 中找到 `run` 为 472 的行。`neighbors` 列列出五个训练方案的编号，依次是 168、111、344、101、232。用这五个编号在 `data/force_mom_constref_all.csv` 中找到对应的行，取 `cd` 列的平均值，得到 0.25961674。这就是五近邻法对 472 号的预测值。

`predictions.csv` 的 `reference` 列是仿真 Cd。分别按五近邻法的 `knn` 列和核岭回归的 `krr` 列从小到大排序，就能核对两份入选名单。

| 每种方法入选的方案数 | 五近邻法 | 核岭回归 |
| --- | --- | --- |
| 2 | 188、207 号，最低仿真 Cd 为 0.2356931 | 207、472 号，最低仿真 Cd 为 0.2336048 |
| 5 | 仿真排名前五的方案中，除 284 号外均入选 | 仿真排名前五的方案中，除 222 号外均入选 |

结果适用于 DrivAerML 的基准外形和仿真条件。机翼设计中也有类似的计算次数限制，见 [WingBench](benchmarks.md#wingbench)。

数据来自 Neil Ashton 等人的 DrivAerML。原始数据及衍生结果表采用 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 许可。

<h2 id="rims">换装 904 款轮辋，局部风阻能筛出好方案吗？</h2>

前面的实验用模型预测整车阻力，再选出少量车身复算。工程师有时还会用局部阻力做初筛。下面换一套数据，直接用仿真值检验筛选规则，单独看选错指标会漏掉多少方案。

在 904 款轮辋的仿真对比中，Rim0589 的车轮区域阻力最低，整车阻力并列第 314。Rim0265 的整车阻力最低，车轮区域阻力排第 4。两项排名都按阻力从小到大排列。

<h3 id="都取第-90-名-会选中哪些轮辋">按车轮和整车风阻筛选，有多少款轮辋同时入选？</h3>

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

<h3 id="从两款轮辋查起">两款轮辋的局部风阻与整车风阻</h3>

| 轮辋 | 车轮区域 CD | 整车 CD |
| --- | ---: | ---: |
| Rim0589 | 0.0578 | 0.2409 |
| Rim0265 | 0.0616 | 0.2334 |

从 Rim0589 换成 Rim0265，车轮区域 CD 增加 0.0038，整车 CD 降低 0.0075。用 `Cd_Accumulated_Combined.csv` 中两款轮辋的数据，沿车长绘制两条累计阻力曲线。在曲线开始分开的区段，比较两组仿真的表面压力分布。

[论文图 1 和表 3](https://arxiv.org/html/2611.08842v1#Sx3.T3)定义了各个部件。按[作者的计算脚本](https://github.com/Beyond0619/DrivAerRim/blob/2fa74d5246bfdc3bd141e729dff23d9b07150b97/Codes/plot_rim_aero_analysis.py#L308-L318)，车轮区域包括车轮总成、轮罩和悬架。把左前、左后各三项按原符号相加，再乘 2 计入右侧。由旋转力矩折算的通风阻力单列。整车直接读 `Cd` 列。

<h3 id="用原始数据复算">复算 904 款轮辋的风阻排名</h3>

下载[作者的系数表 ↓](https://huggingface.co/datasets/BeyondXia1212/DrivAerRim/resolve/5785345d66b63409df6057cf94635a2a5f129b2a/NumData/Force_Coefficients_Combined.csv)和<a href="../../assets/examples/rims.py" download>复算脚本 ↓</a>，放在同一个目录中。原表采用 [CC BY-NC 4.0 许可](https://huggingface.co/datasets/BeyondXia1212/DrivAerRim#license-and-provenance)。两次排序都保留表中精度下的全部并列项。

```bash
python3 rims.py
python3 rims.py --rank 180 --target 90
```

第二条命令将车轮区域排名上限改为第 180 名，整车排名上限仍为第 90 名。计入并列项后，入选的 196 款中有 59 款达到整车阻力目标。

<h3 id="风洞里还要核对什么">风洞实测的减阻幅度与仿真相差多少？</h3>

这 904 个算例采用光滑底板和开放道路条件，来流速度 140 km/h，偏航角 0°。研究团队用稳态仿真计算气动力，对最后 500 次迭代取平均。

研究团队另做了一组风洞试验，比较加装前轮导流板前后的整车阻力。试验使用[带底部细节和固定支柱的模型，地面采用五带系统](https://arxiv.org/html/2611.08842v1#Sx2.F1)。在[图 11 的风洞对照试验](https://arxiv.org/html/2611.08842v1#Sx5.F11)中，加装前轮导流板后，实测整车 CD 降低约 0.007。四种湍流模型都预测阻力会降低，预测降幅约为 0.010 至 0.014。

轮辋改形也有单独的风洞对照。[比亚迪丰田 bZ3 研究的图 33](https://castjournals.cast.org.cn/joweb/qcgcxb/CN/1154016882916057679)记录了油泥模型阶段的风洞对照结果。部分下车身改动在仿真和试验中得到的阻力变化方向相反。对于轮辋改动，采用滑移网格的瞬态计算更接近实测值。两组计算同时改变了求解方法和车轮旋转的处理方式。

[马自达与 OpenAI 怎样复核整车阻力](mazda.md) · [换一种车尾，表面压力还能预测准吗？](benchmarks.md#carbench)
