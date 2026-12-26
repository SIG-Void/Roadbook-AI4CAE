在 DrivAerML 的 50 个测试方案中，472 号的仿真阻力系数最低。按预测风阻从低到高排序，核岭回归将它排在第 2 位，五近邻法排在第 5 位。

<h2 id="budget">入选方案数与筛选结果</h2>

每格代表一个车身方案，按预测阻力系数（Cd）从小到大排列。拖动滑块可调整入选方案数。下方列出每份名单中仿真 Cd 最低的方案，数值来自已有的计算流体力学（CFD）仿真结果。

<div data-lesson="screen"></div>

<h2 id="error">预测值与仿真值相差多少？</h2>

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

<h2 id="test">训练数据与复算方法</h2>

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
