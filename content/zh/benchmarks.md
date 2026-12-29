本页收录 15 套评测基准。下表选取其中 4 套的 13 道代表题，列出作者公布的结果或通过条件。SIGVoid 另用两款模型测试了 [105 道题](runs.md#questions)，其中 5 道来自 ATLAS，100 道来自 CADAgentBench。

| 评测与时间 | 代表题 | 作者公布的结果或通过条件 |
| --- | --- | --- |
| [ATLAS Mechanical Engineering](#atlas) · 2026.12.21 | [发射载荷](#atlas-meche-launch-structural-response)、[汽车风洞](#atlas-meche-wind-tunnel-cfd)、[喷嘴选位](#atlas-meche-slot-burner) | 汽车风洞题中，Gemini 4 Neon 三次作答的均分为 **77.5%**。 |
| [CADAgentBench](#cadagentbench) · 2026.12.03 | [后轮轴支架](#design-axle-carrier)、[飞机前轮叉](#design-nose-wheel-fork)、[太阳翼铰链](#lightweight-solar-wing-hinge) | 在 100 道结构设计题上，GPT-6.1 Sol 的可行率从公开工况的 **98%** 降至加入预留工况后的 **70%**。 |
| [CFDLLMBench V2](#foambench) · 2026.10 | [双正方柱](#double-square-sa)、[超声速楔形](#wedge-sa)、[偏置圆柱](#cylinder-les) | Gemini 3.1 Pro 搭配 Foam-Agent 2.0 跑完 16 道高级题，**15 道通过**。 |
| [Terminal-Bench Science](#constitutive) · 2026.08 首发 | [材料本构](#inelastic-constitutive-discovery)、[损伤定位](#guided-wave-localization)、[支架减重](#machined-bracket-lightweighting)、[钢筒弯曲](#steel-shell-bending) | 损伤定位题逐次检查 7 次检测结果，每次误差均须在 **20 mm** 以内。 |

[对比 GPT-6.2 Sol 与 GPT-6.3 Astra 的逐轮成绩](runs.md#questions) · [批量下载轨迹和答卷](runs.md#downloads)

<details class="run-trace" id="coverage">
<summary>这 13 道题覆盖了哪些工程环节？</summary>

| 工程任务与题目 | 评分器检查什么 | 用于实际设计时还要验证什么 |
| --- | --- | --- |
| 确定载荷并写报告 · [望远镜发射](#atlas-meche-launch-structural-response) | 是否计入重力，支脚反力是否正确，报告是否列出网格质量指标。 | 用网格文件复算这些指标，区分[网格超限和报告漏项](runs.md#launch)。 |
| 比较流动方案 · [风洞抽吸](#atlas-meche-wind-tunnel-cfd)、[喷嘴选位](#atlas-meche-slot-burner) | 风洞开启和关闭抽吸时的动量损失和[两者之差](runs.md#wind)。喷嘴题还查测点速度和压降。 | 用实测数据核对改动带来的收益，比较收益与测量误差的大小。 |
| 设计承载零件 · [后轮轴支架](#design-axle-carrier)、[前轮叉](#score-fork) | 在公开和预留载荷下检查零件。前轮叉的预留工况包括反向侧载。 | 用实际载荷随时间的变化，评估零件反复受力后的疲劳寿命。 |
| 减轻零件重量 · [太阳翼铰链](#lightweight-solar-wing-hinge)、[作动器支架](#score-bracket) | 铰链减重后销孔位移是否达标。支架还要通过单个螺栓失效检查。 | 对试制件测量质量、孔位偏差和加载后的位移。 |
| 搭建流体算例 · [双正方柱](#score-wake)、[楔形](#wedge-sa)、[偏置圆柱](#cylinder-les) | 求解器是否正常结束，接近指定时刻的流场与参考解相差多少。 | 以双正方柱为例，若要评估振动，还需比较柱子受力随时间的变化。 |
| 预测材料与结构响应 · [材料本构](#inelastic-constitutive-discovery)、[钢筒弯曲](#steel-shell-bending) | 新加载方式下的应力曲线，以及钢筒卸载后换轴弯曲的承载力。 | 更换材料批次或钢筒制造工艺后，用新试件复核预测。 |
| 检测损伤 · [复合材料板](#guided-wave-localization) | 7 次检测中，每次定位误差是否都在 20 mm 以内。 | 若要决定是否维修，还需测量损伤范围和剩余承载力。 |

这 13 道题都只考了工程流程中的一部分。例如，[赛车尾翼设计](guide.md#wing-loads)需要把气流产生的载荷传给支架模型，再检查支架变形后的安装间隙。这组题里没有一道连续检查这两个环节。
</details>

<details class="run-trace" id="compare-models">
<summary>ATLAS 作者公布的三款模型成绩</summary>

在[汽车风洞题](#atlas-meche-wind-tunnel-cfd)上，GPT-6.3 Astra 的三轮均分为 64.6%，Claude Sonnet 5.5 为 76.1%，Gemini 4 Neon 为 77.5%。[三道题的完整对照表](#atlas)列出了每款模型在同一评分表下的成绩。[发射载荷失分案例](#score-launch)来自 Claude Fable 5.2 的另一次作答。

SIGVoid 在 ATLAS v1.0.0 上独立运行了这道风洞题。GPT-6.3 Astra 使用 `medium` 推理档位，三轮分别得 32.8%、42.1% 和 57.2%，均分为 **44.0%**。[查看三轮答卷和评分明细](runs.md#atlas-meche-wind-tunnel-cfd)
</details>

逐项复核评分　[发射载荷](#score-launch) · [前轮叉](#score-fork) · [双正方柱](#score-wake) · [支架减重](#score-bracket) · [在本地给结构题评分](harbor.md)

<h2 id="atlas">ATLAS Mechanical Engineering · 工程仿真报告的评分标准</h2>

SIGVoid 还评测了[喷嘴热应力](runs.md#atlas-meche-heated-nozzle-thermal-stress)和[电机支架改型](runs.md#atlas-meche-motor-mount-redesign)。[对比 5 道 ATLAS 题的三轮成绩](runs.md?benchmark=atlas#questions)

在 Handshake 公布的望远镜发射载荷题中，Claude Fable 5.2 将 4 g 发射加速度当作全部载荷，漏计了重力，得到 2,211 N。题包评分表要求四个支脚的总竖向反力为 2,768.2 ± 10 N。[官方失分分析](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#h_gd-21)

完整评测有 50 道题。Handshake 于 2026 年 12 月 21 日[公开了其中 10 道](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/tree/v1.0.0/task-packs)。下表是 Handshake 公布的 3 道仿真题成绩。每项取同一模型在该题上独立作答 3 次的均分。点击[官方图 3](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/)中模型与工作类型交叉的单元格，可查看逐题数据。专家用时为估计值。

| 题目与官方预览 | 专家用时 | GPT-6.3 Astra | Gemini 4 Neon | Claude Sonnet 5.5 |
| --- | ---: | ---: | ---: | ---: |
| [03 望远镜发射载荷](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#task-mechanical-engineering-tasks:task-03) | 约 16 小时 | 77.3% | 81.0% | 84.5% |
| [05 带抽吸的汽车风洞](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#task-mechanical-engineering-tasks:task-05) | 约 16 小时 | 64.6% | 77.5% | 76.1% |
| [06 狭缝燃烧器内流](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#task-mechanical-engineering-tasks:task-06) | 约 12 小时 | 55.8% | 69.6% | 59.4% |

<h3 id="atlas-meche-launch-structural-response">03 · 望远镜发射时的支脚反力</h3>

[结构静力题包 ↓](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/resolve/v1.0.0/task-packs/atlas-meche-launch-structural-response.zip) 的 `launch-structural-response_input.zip` 含一套由五个零件组成的装配体 STEP 文件，以及铝、铜的材料参数图。固定四个支脚，在结构自重之外计入副镜（1 kg）和相机与传感器组件（合计 5 kg）。提交 PDF，说明约束、网格与网格质量，列表给出应力与等效应变的极值、最大位移和各自位置。31 项评分权重合计 163。最大合位移的目标值为 0.000091 m，允许偏差 ±2%。位移大小和发生位置分别计分。 [两款模型的 6 份报告与轨迹](runs.md#atlas-meche-launch-structural-response)

<details class="run-trace" id="score-launch">
<summary>漏计重力对第 9 项和第 27 项评分的影响</summary>
<p>题包 <code>tests/rubric.json</code> 的评分项从 1 开始计数。第 5 项给出五件结构的标称总质量 50.44 kg。第 9、10 项分别要求计入重力和向上发射的加速度。计入两件附件后，按竖向力平衡计算四个支脚的合反力。</p>
<p><strong>(50.44 + 1 + 5) kg × (9.81 + 39.24) m/s² ≈ 2,768.4 N</strong>，落在第 27 项的允许范围 2,758.2 至 2,778.2 N 内。</p>
<p><a href="https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#h_gd-21">作者披露的失分案例</a>给出 2,211 N，比评分目标低 557.2 N。按<a href="https://github.com/Handshake-AI-Research/gandalf-the-grader/blob/v1.0.2/src/gandalf/orchestrator.py#L633-L662">评分程序</a>，若漏计重力和反力超差两项都失分，第 9 项少 5 分，第 27 项少 9 分，合计占总分的 <strong>14/163 ≈ 8.59%</strong>。</p>
<p><code>solution/reference/</code> 中的压缩包包含专家参考报告。该次运行的 <code>verifier/info.json</code> 保存逐项判定。作者未公开该文件，实际总分无法从案例中确定。</p>
</details>

<h3 id="atlas-meche-wind-tunnel-cfd">05 · 汽车风洞试验的最低离地间隙</h3>

[外流题包 ↓](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/resolve/v1.0.0/task-packs/atlas-meche-wind-tunnel-cfd.zip) 给出 `wind-tunnel-cfd_schematic.pdf`。按题意忽略传热，对比开启和关闭抽吸时的流动。PDF 需说明数值模型与收敛情况，列出试验段入口处 10 个高度的流向速度。55 项评分权重合计 299。评分表以入口处的边界层厚度确定最低离地间隙，目标为 33.1 ± 5 mm。无抽吸时的边界层动量损失减去有抽吸时的值，目标为 0.0421 ± 0.001 N/m。 [两款模型的 6 份报告与轨迹](runs.md#atlas-meche-wind-tunnel-cfd)

<h3 id="atlas-meche-slot-burner">06 · 狭缝燃烧器的喷嘴位置</h3>

[内流题包 ↓](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/resolve/v1.0.0/task-packs/atlas-meche-slot-burner.zip) 给出 `slot-burner_schematic.pdf`。根据流场为上下两个喷嘴选位。PDF 需说明网格与收敛情况，列出 8 个测点的流向速度和附加压降。44 项评分权重合计 272。评分表检查上下壁面剪切应力的过零位置、湍动能分布和质量加权平均总压降。压降目标为 61.2 ± 1 Pa。题目采用简化流动模型。 [两款模型的 6 份报告与轨迹](runs.md#atlas-meche-slot-burner)

**评分方法。** 题面见 `instruction.md`，评分项及权重见 `tests/rubric.json`。三题均用通过项的权重之和除以总权重计分。未交付得 0 分。[官方运行说明](https://github.com/Handshake-AI-Research/ATLAS-Mechanical-Engineering)要求 Harbor 0.28 或更新版本。智能体在 4 个 CPU 核心、16 GiB 内存下独立作答，限时 12 小时，作答期间无法浏览互联网。判卷另限 2 小时，默认使用 `gpt-5.6-sol`。逐项判定见 `verifier/info.json`。

<h2 id="cadagentbench">CADAgentBench · 零件设计与轻量化</h2>

[查看 100 道结构设计题的 200 份答卷](runs.md?benchmark=cad#questions) · [质量得分与诊断分如何改变排名](runs.md#hinge) · [77 份异常初评如何复核](runs.md#cad-review)

[CADAgentBench 首版论文](https://arxiv.org/abs/2612.06015v1)于 2026 年 12 月 3 日提交。结构设计组有 100 道题，57 道从零件接口和载荷出发设计新件，43 道给现有零件减重。智能体提交 `/app/submission.py`，其中的 `build(PARAMS_DEFAULT)` 要返回一个封闭实体。[评分程序](https://github.com/cadagentbench/cadagentbench/blob/main/cadagentbench/guardrail.py#L204-L227)检查几何、接口、公开和预留工况。可行方案的[质量效率得分](https://github.com/cadagentbench/cadagentbench#evaluation--metrics)等于参考质量除以提交件质量。减重题用原设计的质量作参考。未通过检查得 0 分。

**可行率**指满足全部指定条件的方案占比。智能体可用公开载荷反复试算。评分器还会施加预留载荷，检查应力和挠度等指标。下表来自[论文表 8](https://arxiv.org/html/2612.06015v1)，两列使用同一批提交。[评测代码](https://github.com/cadagentbench/cadagentbench)

| 智能体 | 公开工况通过率 | 加入预留工况后的通过率 |
| --- | ---: | ---: |
| GPT-6.1 Sol | 98% | 70% |
| Gemini 4 Argon | 84% | 61% |
| DeepSeek V4.1 Flash | 64% | 48% |

<h3 id="design-axle-carrier">汽车 · 后轮轴支架的转弯载荷与位移限值</h3>

[`design-axle-carrier`](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/instruction.md) 要求设计单侧支承的后轮轴支架。按 `interfaces.csv` 保留两个轴承座和四个车架安装孔，避开制动盘扫过的空间。[转弯工况](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/environment/axle_carrier/loads.csv)下，两个轴承座合计承受 Y 向力 −260.9 N、Z 向力 652.4 N 和绕 X 轴的力矩 −132,430.1 N·mm。[题目要求](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/environment/axle_carrier/limits.csv)轴承座相对安装处的最大位移不超过 1.44 mm。计入附件质量后，一阶固有频率至少为 120 Hz。[参考件](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/tests/reference.json)重 519.0 g。 [两款模型的代码与验收结果](runs.md#design-axle-carrier)

<h3 id="design-nose-wheel-fork">航空 · 前轮叉两侧的轴孔载荷</h3>

[`design-nose-wheel-fork`](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-nose-wheel-fork/instruction.md) 要求用 7075-T6 铝合金设计轻型飞机前轮叉。按 `tyre.step` 给轮胎留出空间。[侧向载荷工况 LC3](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-nose-wheel-fork/environment/nose_wheel_fork/loads.csv)在 `loads.csv` 中占两行。两个轴孔同时受力，左孔的 Z 向力为 +5,569.14 N，右孔为 −714.84 N。[论文附录 F、图 11](https://arxiv.org/html/2612.06015v1#A6.F11)记录了 Gemini 4 Argon 的双拱形前轮叉。方案通过 4 个公开工况和 6 个预留工况。参考件重 1,505.9 g，提交件重 587.5 g，质量效率得分为 **2.56**。 [两款模型的代码与验收结果](runs.md#design-nose-wheel-fork)

<details class="run-trace" id="score-fork">
<summary>反向侧载下的轴孔受力与质量效率评分</summary>
<p>打开<a href="https://huggingface.co/datasets/Leoxx/CADAgentBench/tree/7e0cc7fd7e81eb6e3a3ec5711c47fb14e9863a58/tasks/design-nose-wheel-fork/environment/nose_wheel_fork">前轮叉的 STEP 文件和载荷表</a>。将 <code>loads.csv</code> 中 LC3 的两行与<a href="https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/7e0cc7fd7e81eb6e3a3ec5711c47fb14e9863a58/tasks/design-nose-wheel-fork/tests/requirements.json#L463-L519">预留工况</a>中的 <code>hv_side_right</code> 对照。左右孔的 Z 向力互换，合力仍为 4,854.30 N。两个孔的 Y 向力同时反向，合力从 −3,398 N 变为 +3,398 N。</p>
<p>评分器先检查 4 个公开工况，再检查 6 个预留工况。其中 4 个把对应公开工况的载荷提高 10%，其余 2 个分别反转侧载和转向载荷的方向。<a href="https://arxiv.org/html/2612.06015v1/fig_workspace.png">图 11(g–h)</a>展示 Gemini 的成品与判定。按<a href="https://github.com/cadagentbench/cadagentbench/blob/8a327bfb4a78d666751ab00a1a80aa91d150df62/cadagentbench/guardrail.py#L204-L227">计分代码</a>，任一强制检查失败，整题得 0 分。图中方案通过检查，用<a href="https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/7e0cc7fd7e81eb6e3a3ec5711c47fb14e9863a58/tasks/design-nose-wheel-fork/tests/reference.json">参考质量</a>复算得 <strong>1,505.863 ÷ 587.5 ≈ 2.56</strong>。</p>
<p>公开题包提供建模输入和评分器。独立复算图中方案的应力需要 Gemini 当次提交的 <code>submission.py</code>，该文件未随题包发布。</p>
</details>

<h3 id="lightweight-solar-wing-hinge">航天 · 太阳翼铰链的减重要求与销孔位移</h3>

[`lightweight-solar-wing-hinge`](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/instruction.md) 提供了 3U 航天器的[原设计脚本](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/submission.py)。[变更单 ECR-0118](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/wing_hinge/ecr-0118.md)要求在 A 版约 17.9 g 的基础上减重至少 32%，保留四个安装孔和销孔。[载荷表](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/wing_hinge/loads.csv)规定沿 X、Y、Z 轴分别施加 368 N。[设计限值](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/wing_hinge/limits.csv)规定成品质量不超过 12.2 g。在 Y 向载荷下，销孔相对安装处的最大位移不得超过 0.30 mm。A 版在同一工况下的位移为 0.1299 mm。 [两款模型的代码与验收结果](runs.md#lightweight-solar-wing-hinge)

<h2 id="foambench">CFDLLMBench V2 · OpenFOAM 流场与参考解的误差</h2>

[官方流场对比图](https://nithinsomu.github.io/cfdllmbench_v2/#geometry)的第三行显示两根方柱之间的低速区和第二根方柱后方的尾流。Gemini 3.1 Pro 搭配 Foam-Agent 2.0 使用 2,475 个网格单元，参考算例使用 4,200 个。模型的流场归一化均方误差（NMSE）为 **0.044**，通过了图中的算例。

[2026 年 10 月的 V2 评测](https://nithinsomu.github.io/cfdllmbench_v2/#results)中，这一组合用 OpenFOAM 10 跑完了 FoamBench 的 16 道高级题，其中 **15 道通过**。另有 110 道基础题。下表选取三道高级题。每个链接都指向原题及参考算例，题面在 `usr_requirement` 字段中。

| 原题 | 工况与限制 | 参考文件与核对项 |
| --- | --- | --- |
| [Double_Square_SA](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json#L2-L17) · 双正方柱绕流 | 入口速度 1 m/s。用 `pimpleFoam` 算到 5 s，最多 5,000 个单元。 | 在 `system/blockMeshDict` 中核对两根方柱的中心坐标。两者的 x 坐标为 1.5 和 3.5，y 坐标均为 1.25。 |
| [wedge_SA](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json#L18-L33) · 超声速楔形绕流 | 采用归一化气体参数和 Spalart–Allmaras 模型。用 `rhoCentralFoam` 算到 0.2 s，最多 4,800 个单元。 | 在 `0/U` 中查楔面的滑移条件 `slip`。在 `system/controlDict` 中查时间步长 0.0001 s 和输出间隔 0.02 s。 |
| [Cylinder_LES](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json#L34-L48) · 偏置圆柱绕流 | 用大涡模拟计算 2 s，时间步长 0.0025 s，最多 1,800 个单元。 | 核对 `constant/momentumTransport` 中的 `dynamicKEqn`。在 `0/k` 中检查入口湍动能是否为 2 × 10⁻⁵ m²/s²。 |

官方图按几何形状标注。题库中只有一道双正方柱题，几何尺寸和参考网格数与图中一致。圆柱题有两种湍流模型，图中没有标明采用哪一种。图中也未列出楔形题成绩。

**通过条件。** 智能体生成算例文件，划分网格并运行求解器。复核时保留算例目录、求解日志和流场文件。[运行检查](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/execution_report.py#L69-L84)读取日志中的 `End`。[误差程序](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/nmse_report.py#L38-L85)选取最接近参考解结束时刻的输出，从速度、压力、密度和温度中选出双方都有的场，逐场计算 NMSE 后取平均。[通过条件](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/score_calculation.py#L12-L28)是求解器正常结束，且平均 NMSE **小于 0.1**。

<details class="run-trace" id="score-wake">
<summary>双正方柱的几何建模与尾流误差</summary>
<p><a href="https://nithinsomu.github.io/cfdllmbench_v2/img/advanced_geometry.webp">官方原图第三行</a>的中图对应 2025 年的 Sonnet 3.5 与 Foam-Agent 1.0。网格含 5,000 个单元，几何中遗漏了两根方柱，NMSE 为 0.76。右图的 Gemini 3.1 Pro 与 Foam-Agent 2.0 保留了两根柱和尾流，NMSE 为 0.044。两次评测的提示词和智能体版本也有变化。</p>
<p>下载<a href="https://raw.githubusercontent.com/NLR-Theseus/cfdllmbench/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json">高级题原文件</a>，在文件所在目录用 Python 3.8 或更高版本运行以下示例，统计参考网格的单元数。</p>
<pre><code>import json, math, re
with open("FoamBench_advanced.json", encoding="utf-8") as f:
    mesh = json.load(f)["Double_Square_SA"]["system/blockMeshDict"]
blocks = re.findall(r"hex\s*\([^)]+\)\s*\(([\d\s]+)\)", mesh)
print(sum(math.prod(map(int, b.split())) for b in blocks))  # 4200</code></pre>
<p><a href="https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/nmse_report.py#L57-L85">误差程序</a>在单元数不同时先插值。<a href="https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/score_calculation.py#L12-L28">评分程序</a>把 0.76 和 0.044 分别换成 0 分和 1 分。中间档 0.1 ≤ NMSE &lt; 0.3 得 0.5 分，仍判失败。图中的 NMSE 可用于核对判分。独立重算 NMSE 需要两次运行生成的流场文件，公开图中仅有流场图像和误差值。</p>
</details>

<h2 id="constitutive">Terminal-Bench Science · 材料、损伤与结构设计</h2>

[2026 年 8 月发布的 v0.1.0](https://github.com/harbor-framework/terminal-bench-science/releases/tag/v0.1.0)包含材料本构和导波损伤定位两道题。支架减重与钢筒弯曲题来自[后续开发版本](https://github.com/harbor-framework/terminal-bench-science/tree/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering)。

<h3 id="inelastic-constitutive-discovery">新加载历程下的材料应力预测</h3>

[材料本构题](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/inelastic-constitutive-discovery/instruction.md)给出 18 种软固体的模拟单轴试验曲线。模型要识别非线性黏弹性、Mullins 效应和 Payne 效应，再预测新加载历程下的名义应力，单位为 MPa。

| 提交文件 | 通过条件 |
| --- | --- |
| `mechanisms.json` | 每种材料分别判断三种机制是否存在。18 种材料共 54 项判断，至少答对 49 项。 |
| `predictions.csv` | 72 条预测曲线中至少 62 条达到各自的误差要求。 |

[评分程序](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/inelastic-constitutive-discovery/tests/test_outputs.py)用每条参考曲线上应力绝对值的最大值归一化均方根误差。还要检查文件格式、数值是否有限、初始应力和全程净功。四项测试全部通过得 **1 分**。

<h3 id="guided-wave-localization">复合材料板的导波损伤定位</h3>

[导波定位题](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/guided-wave-localization/instruction.md)给出一块完好板的实测信号 `healthy_reference.npz`，以及 12 个传感器的位置和 132 条收发路径。待测板的尺寸和传感器布置都可能改变。提交 `solution.py`，返回损伤中心的平面坐标，单位为米。

[评分程序](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/guided-wave-localization/tests/test_outputs.py)逐次计算预测点与实测点的直线距离。7 次检测的误差都要在 **20 mm** 以内，约为一个传感器的直径。[试验与验证说明](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/guided-wave-localization/README.md)

<h3 id="machined-bracket-lightweighting">四款作动器支架的强度与质量限制</h3>

[作动器叉耳支架题](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/instruction.md)要求提交 `design.py`。程序读取各型号的 `spec.json`，为每个型号生成单个实体的 STEP 文件。评分器检查接口、三轴加工条件、应力、挠度和质量。受力分析覆盖螺栓完好和任一安装螺栓失效的情况。[四个型号都要通过](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/README.md)。

[作者记录的一次 GPT-6 Astra 试验](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/authoring/evidence/astra-2026-10-29/README.md)中，四件都通过了几何、加工和力学检查。BRK-7764 重 205.851 g，限值为 159.3 g。BRK-7795 重 310.377 g，限值为 267.2 g。作者恢复中断的评分后，这次提交得 **0 分**。

<details class="run-trace" id="score-bracket">
<summary>按 STEP 体积复算 BRK-7764 的超重比例</summary>
<p>在<a href="https://github.com/harbor-framework/terminal-bench-science/blob/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/tests/hidden/BRK-7764.json">型号参数</a>中读出材料密度，在<a href="https://github.com/harbor-framework/terminal-bench-science/blob/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/authoring/evidence/astra-2026-10-29/verifier/evaluation-BRK-7764.json">评分器的逐件记录</a>中查 <code>volume_mm3</code>。按记录复算，73,256.57 mm³ × 0.00281 g/mm³ ≈ 205.851 g，比限值多 46.551 g，超重 <strong>29.2%</strong>。单个螺栓失效时，销轴挠度最大约 0.274 mm，低于 0.300 mm 限值。<code>failures</code> 只列出质量超限。</p>
<p><a href="https://github.com/harbor-framework/terminal-bench-science/blob/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/authoring/evidence/astra-2026-10-29/results.csv">四件汇总表</a>中，BRK-7753 和 BRK-7709 通过，BRK-7795 超重 16.2%。<a href="https://github.com/harbor-framework/terminal-bench-science/blob/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/authoring/evidence/astra-2026-10-29/verifier/test-stdout.txt">原始测试日志</a>记录 7 项通过、2 项失败。<a href="https://github.com/harbor-framework/terminal-bench-science/blob/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/tests/test.sh#L39-L48">评分脚本</a>要求全部通过才给 1 分。</p>
<p>作者用原提交恢复了中断的评分，公开了记录。模型的设计程序和 STEP 文件保存在作者本地。复核记录时，下载<a href="https://github.com/harbor-framework/terminal-bench-science/tree/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting">与该次评分匹配的版本</a>，在题目目录运行<a href="https://github.com/harbor-framework/terminal-bench-science/blob/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/authoring/evidence/astra-2026-10-29/check_evidence.py">作者的核查脚本</a>。</p>
<pre><code>python3 authoring/evidence/astra-2026-10-29/check_evidence.py</code></pre>
</details>

<h3 id="steel-shell-bending">焊接钢筒卸载后的抗弯承载力</h3>

[焊接钢筒题](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/steel-shell-bending/instruction.md)用实测初始形状、各筒段壁厚与材料参数建立模型。按 `model.md` 和 `load_case.json` 施加轴向与弯曲组合载荷，卸载后保留残余应力、变形和塑性状态，再换轴弯曲。

提交 `response.json`。[评分程序](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/steel-shell-bending/tests/test_response.py)核对循环功、卸载后的反力、弯矩与轴力曲线和局部凹陷量。报告首个达到规定降幅的弯矩峰值和峰后下降证据。若搜完整个指定区间仍未找到符合条件的峰值，将 `first_peak.status` 设为 `not_detected`。[数值验证方法](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/steel-shell-bending/README.md)

<h2 id="cadworld">CADWorld · FreeCAD 中的 200 N 静力分析</h2>

在 [freecad-fem-001](https://github.com/Zdong104/CADWORLD/blob/main/evaluation_examples/examples/fem/freecad-fem-001.json) 中，智能体根据零件和载荷示意图，通过 FreeCAD 界面指定 AlMg3F24 材料，固定一端，在另一端沿 Y 轴施加 200 N 的力。用 Gmsh 划分三维网格，尺寸范围为 0.5 至 2 mm，再用 CalculiX 求解。

[评分程序](https://github.com/Zdong104/CADWORLD/blob/main/desktop_env/evaluators/metrics/freecad_fem.py)检查 `.FCStd` 内的分析对象、约束、网格和结果文件，再核对 `result.csv` 的行数与指定位移、应力统计量。该题设置的相对容差为 5%。[论文](https://arxiv.org/html/2609.16251v1)报告，7 个受测智能体在 3 道有限元题上的通过率均为 **0%**。

<h2 id="carcrashnet">CarCrashNet · 整车碰撞中的节点位置预测</h2>

**输入整车网格和碰撞工况，预测各节点随时间的位置。** 作者改变撞击速度和部分构件的板厚，用有限元结果核对预测。下表列出 [CrashSolver 在各车型测试集上的平均误差](https://arxiv.org/html/2605.07098v1)。每款车单独划分训练和测试工况。

| 车型 | 测试工况数 | 位置均方根误差 | 位移相对 L2 误差 |
| --- | ---: | ---: | ---: |
| Toyota Yaris | 50 | 21.769 mm | 0.09043 |
| Dodge Neon | 25 | 32.763 mm | 0.08837 |
| Chevrolet Silverado | 15 | 61.536 mm | 0.17069 |

在 Yaris 上，GeoTransolver 的位置均方根误差为 21.773 mm，与 CrashSolver 相差 0.004 mm。论文将两者在该指标上的表现判为相近。[项目仓库](https://github.com/Mohamedelrefaie/CarCrashNet)列出了成绩和数据发布计划。

<h3 id="crashdefnet">CrashDefNet · 防撞梁撞柱时的峰值力</h3>

[公开回放](https://stofe94.github.io/crash-def-net/results/bumper-beam-doe/)中的测试轨迹 127 对应数据集的 [`run4`](https://huggingface.co/datasets/stofe94/OpenRadioss-BumperBeam-DoE135/blob/main/RAW_DATA/TEST/run4.zip)。`run4` 采用[原始几何](https://arxiv.org/html/2612.18233v1#S2)，四组壳单元的厚度均乘以 0.7。防撞梁和代表车身的 500 kg 刚体以 5 m/s 向固定圆柱运动，撞击点在梁中央。按[图 10](https://arxiv.org/html/2612.18233v1#S5.F10)将刚体质量乘以其纵向加速度，求 10 ms 滑动平均，再取最大值。[补充表 S2](https://arxiv.org/html/2612.18233v1#Sx1.T2)列出了两个峰值。OpenRadioss 算得 **21 kN**，模型预测 **29 kN**。

[135 组仿真](https://huggingface.co/datasets/stofe94/OpenRadioss-BumperBeam-DoE135)中，108 组用于训练，13 组用于验证，14 组用于测试。测试工况把训练中出现过的几何、速度、板厚和柱位置重新组合。模型从初始几何出发，每次用上一步的预测结果推算 2 ms 后的状态。[预印本表 5](https://arxiv.org/html/2612.18233v1#S5.T5)按节点的三维位置偏差计算均方根误差。14 组测试中，50 步的平均误差为 **11.5 mm**，第 50 步为 **18.6 mm**。

<h2 id="fem-bench-v2">FEM-Bench v2 · 有限元函数与测试用例的正确率</h2>

**分别要求模型编写有限元函数和测试用例。** 17 道题涵盖弹塑性材料、薄板弯曲和结构动力学等问题。一个有效的测试用例要让参考实现通过，同时检出该题预设的全部错误实现。

按[论文式 2 和式 3](https://arxiv.org/html/2611.21176v1#S3.SS3)，函数按每次提交是否通过计分。每轮测试的得分为成功用例占比，空提交记 0。两项指标均按每题 5 轮的均值计算，17 道题等权平均。[表 4](https://arxiv.org/html/2611.21176v1#A1.T4)的每轮只生成一次代码，模型看不到执行反馈。Claude Fable 5.1 的函数正确率为 **87.1%**，测试用例成功率为 **49.9%**。GPT-6 Astra 的两项成绩分别为 **82.4%** 和 **82.6%**。[公开仓库](https://github.com/erfanhamdi/FEM-Bench-v2)提供框架和 33 道旧题。复现论文全套结果还需作者保留的新题与实验数据。

<h2 id="cadfem-bench">CADFEM-Bench · 一阶屈曲模态识别</h2>

**提交一个可以从头运行的 Python 脚本。** 脚本读入或建立几何、划分网格并求解，输出数值、网格、场变量和收敛记录。[v1.9 题库](https://huggingface.co/datasets/Conditiondark/cadfem-bench)包含 82 道专门检查一阶屈曲系数小于 1 的题目。

作者在[失败案例](https://huggingface.co/datasets/Conditiondark/astra-cadfem-failures)中列出 43 次屈曲题失败。GPT-6 Astra 有 30 次把较高阶结果当成第一阶，另 13 次脚本中止。该轮每题只生成一次代码。作者说明，多数容差仍为暂定值。

<h2 id="carbench">CarBench · 跨车型的车身表面压力预测</h2>

**输入是车身几何，输出是表面各点的压力。** 11 种模型在 DrivAerNet++ 的同一批车辆上测试。[项目页](https://web.mit.edu/decode/www/carbench/)展示了车身侧面和车轮附近的压力分布。跨车型测试按车身类型分组。

[论文表 1](https://arxiv.org/html/2512.07847v2#Sx2.T1) 和[表 11](https://arxiv.org/html/2512.07847v2#Ax1.T11)给出了同一模型使用两套权重的结果。在 1,154 个测试外形上，AB-UPT 原作者权重的相对 L2 误差为 **0.1358**，CarBench 团队重新训练的权重为 **0.1539**。该指标衡量整组压力值与参考值的偏差，越小越好。复现时要核对权重来源。[评测代码与权重说明](https://github.com/Mohamedelrefaie/CarBench)

**用两类车身训练，预测第三类车身的表面压力。** [表 2 前三行](https://arxiv.org/html/2512.07847v2#Sx2.T2)中，作者将两类车身的外形样本按 8∶2 划分为训练集和验证集。第三类外形全部用于测试，两个模型均未用这类外形微调。下表最后两列是表面压力的相对 L2 误差。

| 训练车型 | 测试车型 | 训练外形数 | 测试外形数 | Transolver | Transolver++ |
| --- | --- | ---: | ---: | ---: | ---: |
| 溜背车和三厢车 | 旅行车 | 5,388 | 1,386 | 0.2391 | 0.2182 |
| 旅行车和溜背车 | 三厢车 | 5,374 | 1,403 | 0.1725 | 0.1729 |
| 旅行车和三厢车 | 溜背车 | 2,231 | 5,332 | 0.4894 | 0.4988 |

在旅行车上，Transolver++ 的误差比 Transolver 低 0.0209。在三厢车上，Transolver 的误差低 0.0004。若推理速度也影响选型，可在同一硬件上比较两者的耗时。

两种模型在溜背车上的误差都接近 0.5。这一组只用 2,231 个外形训练，另两组各用了 5,000 多个。要单独考查车身类型的影响，还需控制训练集大小。

<h2 id="aerozoo">AeroZoo · 边界条件对速度预测误差的影响</h2>

**给定边界网格、边界值和流体属性，预测域内或边界上的物理量。** [AeroZoo](https://huggingface.co/datasets/nvidia/AeroZoo) 提供 22 种固定划分。可把某类外形、某种计算域或某段雷诺数留给测试，观察误差在哪些条件下增加。

[论文第 3 版](https://arxiv.org/abs/2611.17152v3)于 2026 年 12 月 24 日更新。作者在随机划分上比较了 3 种预测。下表用入口速度归一化，列出**速度误差的平均值**。

| 预测方法 | 平均速度误差 |
| --- | ---: |
| GeoTransolver，输入中省略边界条件 | 89.8% |
| 整个流场取均匀来流 | 44.0% |
| GeoTransolver，输入包含边界条件 | 15.2% |

<h2 id="ground-wing">Ground-Wing · 新翼型的阻力系数误差</h2>

**模型先预测表面压力系数与壁面剪切应力。** 评分程序对翼面积分，得到升力和阻力系数。对比同一翼面在不同离地高度的结果时，保持翼型和迎角一致。

[论文表 5 与表 7](https://arxiv.org/html/2611.04571v1#S5.T5)显示，AB-UPT 在主测试集上的阻力系数平均百分比误差为 **0.89%**。换成训练时未见的插值翼型后，误差为 **4.51%**。两个实验使用相同的训练集和验证集。[数据与划分文件](https://huggingface.co/datasets/andreacenzato/Ground-Wing)

<h2 id="wingbench">WingBench · 有限 CFD 查询次数下的机翼优化</h2>

**目标是在指定升力系数下提高升阻比。** 智能体用 38 个参数修改机翼。每轮搜索最多可调用代理模型 4,096 次，在线查询计算流体力学（CFD）结果的上限为 32 次。即使网格生成或求解失败，这次查询也计入上限。

每次查询提交一版机翼。评分程序检查马赫数 0.7853、0.8195 和 0.8530 下的计算结果。三个工况都通过，才取三个升阻比的几何平均值作为该机翼的得分。

[论文表 5](https://arxiv.org/html/2611.28418v2#S6.T5)比较三种方法在第 4 次查询后的推荐结果，分别统计有效推荐占比和有效方案的均分。目标升力系数为 0.66 时，开放式搜索的 10 轮推荐全部有效，均分为 **27.83**。[论文与评分协议](https://arxiv.org/html/2611.28418v2) · [逐步回放](https://davidxia3.github.io/wingbench/) · [代码和记录](https://github.com/davidxia3/wingbench)

**A065 是其中一轮搜索。** 第 1 次查询得 **23.97**，第 3 次因网格生成失败而未得分。第 4 次查询后，推荐方案得 **25.34**。

作者选取 A065 展示延长搜索后的得分增幅。第 5 至 32 次查询属于延长实验，第 32 次得 **31.70**。全部 32 次查询涉及 31 种不同的机翼几何。其中 26 次有得分，1 次网格生成失败，3 次超时，2 次因计算环境问题未能判定。

<a href="../../assets/examples/wingbench.zip" download>下载 A065 的机翼参数、分工况结果和复算脚本 ↓</a>。解压后进入 `wingbench` 目录，运行 `python3 replay.py`。脚本根据各工况记录的升力系数和阻力系数复算得分。`results.csv` 的 `score` 是单次得分，空白表示该次没有得分。`best_so_far` 是截至该次的最高分，`reason` 记录求解状态。

<h2 id="hiliftaeroml">HiLiftAeroML · 失速附近的表面压力预测</h2>

**以机翼增升构型和迎角为输入，预测表面与空间流场。** 在[官方划分](https://huggingface.co/datasets/nvidia/HiLiftAeroML/blob/main/splits/README.md)中，`geometry` 测试新几何，`aoa` 测试从低迎角向高迎角外推，`stall` 测试从失速前向失速后外推。

[论文表 6](https://arxiv.org/html/2605.19565v2#A4.T6)另列了固定迎角实验。每组各有 36 个测试算例。GeoTransolver 在 12° 组的表面压力平均相对 L2 误差为 **3.00%**，在 22° 组为 **11.65%**。作者用每个算例的完整表面计算误差，再对算例等权平均。

<h2 id="extfoambench">ExtFoamBench · 求解状态、数值质量与物理量验收</h2>

**100 道题分别检查执行、数值质量和指定物理量。** 数值质量检查包括求解稳定性。物理量检查将流量、近壁参数或气泡几何量与参考值对照。三项都合格才计入通过数。

[EasyFoam 论文表 1](https://arxiv.org/html/2611.14525v1#S4.T1)使用 DeepSeek-V4-Flash 和 OpenFOAM Foundation v13。每一列都以 100 道题为分母。以使用初始技能库的 EasyFoam 为例，7 道题的指定物理量合格，其中 6 道还同时通过了执行和数值质量检查。

| 智能体 | 执行完成 | 数值合格 | 指定物理量合格 | 全部合格 |
| --- | ---: | ---: | ---: | ---: |
| MetaOpenFOAM 2.0 | 8 | 6 | 0 | 0 |
| Foam-Agent | 27 | 21 | 0 | 0 |
| ChatCFD | 13 | 11 | 0 | 0 |
| EasyFoam | 72 | 62 | 7 | **6** |

<h2 id="cae-bench">CAE-Bench · 预留流动工况下的求解程序评分</h2>

**RC7 的流体力学分项有 43 道题、43 个公开算例和 297 个预留算例。** 智能体为每道题提交一份程序。以二维稳态不可压缩流动为例，算例可以改变流体区域、黏度和边界条件，也可以要求输出指定位置的压力或某个区域的平均速度。

评分器用加权归一化均方根误差检查各组数值。每道题取各算例的均分。43 道题等权平均，满分 100。[论文表 4](https://arxiv.org/html/2611.21273v2#S4.T4)中，GPT-6.2 Astra（medium）得 **40.75**，DeepSeek V4.1 Flash（high）得 **26.15**，Qwen3.8-Flash（medium）得 **14.13**。这些分数仅对应流体力学分项。[RC7 题包和评分代码](https://github.com/AXeonV/CAE-Bench)
