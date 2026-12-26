四套评测中的 13 道工程题，覆盖结构力学、空气动力学与内流。每道题都可以查阅原始要求和评分依据。

| 评测与时间 | 工程题 | 公开结果或通过条件 |
| --- | --- | --- |
| [ATLAS Mechanical Engineering](#atlas) · 2026.12.21 | [发射载荷](#atlas-meche-launch-structural-response)、[汽车风洞](#atlas-meche-wind-tunnel-cfd)、[喷嘴选位](#atlas-meche-slot-burner) | 在风洞抽吸题上，Gemini 4 Neon 三次作答的平均分为 **77.5%**。 |
| [CADAgentBench](#cadagentbench) · 2026.12.03 | [后轮轴支架](#design-axle-carrier)、[飞机前轮叉](#design-nose-wheel-fork)、[太阳翼铰链](#lightweight-solar-wing-hinge) | 在 100 道结构设计题上，GPT-6.1 Sol 的可行率从公开工况的 **98%** 降至加入预留工况后的 **70%**。 |
| [CFDLLMBench V2](#foambench) · 2026.10 | [双正方柱](#double-square-sa)、[超声速楔形](#wedge-sa)、[偏置圆柱](#cylinder-les) | Gemini 3.1 Pro 搭配 Foam-Agent 2.0 跑完 16 道高级题，**15 道通过**。 |
| [Terminal-Bench Science](#constitutive) · 2026.08 首发 | [材料本构](#inelastic-constitutive-discovery)、[损伤定位](#guided-wave-localization)、[支架减重](#machined-bracket-lightweighting)、[钢筒弯曲](#steel-shell-bending) | 损伤定位题逐次检查 7 次检测结果，每次误差均须在 **20 mm** 以内。 |

[在本地给一道结构题评分](harbor.md)

<h2 id="atlas">ATLAS Mechanical Engineering · 仿真报告能回答设计问题吗？</h2>

**望远镜发射时，四个支脚合计承受多大反力？** 在 Handshake 公布的一次作答中，Claude Fable 5.2 将 4 g 发射加速度当作全部载荷，漏计了重力，得到 2,211 N。题包评分表要求总竖向反力为 2,768.2 ± 10 N。[官方失分分析](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/)

完整评测有 50 道题。Handshake 于 2026 年 12 月 21 日[公开了其中 10 道](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/tree/v1.0.0/task-packs)。下表选取 3 道仿真题。每个分数是同一模型在该题上独立运行 3 次的平均得分。点击[官方图 3](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/)中模型与工作类型交叉的单元格，可查看逐题数据。专家用时为估计值。

| 题目与官方预览 | 专家用时 | GPT-6.3 Astra | Gemini 4 Neon | Claude Sonnet 5.5 |
| --- | ---: | ---: | ---: | ---: |
| [03 望远镜发射载荷](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#task-mechanical-engineering-tasks:task-03) | 约 16 小时 | 77.3% | 81.0% | 84.5% |
| [05 带抽吸的汽车风洞](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#task-mechanical-engineering-tasks:task-05) | 约 16 小时 | 64.6% | 77.5% | 76.1% |
| [06 狭缝燃烧器内流](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#task-mechanical-engineering-tasks:task-06) | 约 12 小时 | 55.8% | 69.6% | 59.4% |

<h3 id="atlas-meche-launch-structural-response">03 · 望远镜支脚怎样承载？</h3>

[结构静力题包 ↓](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/resolve/v1.0.0/task-packs/atlas-meche-launch-structural-response.zip) 的 `launch-structural-response_input.zip` 含五件装配体的 STEP 文件和铝、铜材料参数图。固定四个支脚，计入 1 kg 副镜和 5 kg 相机与传感器组件。提交 PDF，说明约束、网格与网格质量，列表给出应力与等效应变的极值、最大位移和各自位置。31 项评分权重合计 163。最大合位移的目标值为 0.000091 m，允许偏差 ±2%。位移大小和发生位置分别计分。

<h3 id="atlas-meche-wind-tunnel-cfd">05 · 车辆在风洞中至少要离地多高？</h3>

[外流题包 ↓](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/resolve/v1.0.0/task-packs/atlas-meche-wind-tunnel-cfd.zip) 给出 `wind-tunnel-cfd_schematic.pdf`。按题意忽略传热，对比开启和关闭抽吸时的流动。PDF 需说明数值模型与收敛情况，列出试验段入口处 10 个高度的流向速度。55 项评分权重合计 299。评分表以入口处的边界层厚度确定最低离地间隙，目标为 33.1 ± 5 mm。无抽吸时的边界层动量损失减去有抽吸时的值，目标为 0.0421 ± 0.001 N/m。

<h3 id="atlas-meche-slot-burner">06 · 两个喷嘴应放在哪儿？</h3>

[内流题包 ↓](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/resolve/v1.0.0/task-packs/atlas-meche-slot-burner.zip) 给出 `slot-burner_schematic.pdf`。根据流场为上下两个喷嘴选位。PDF 需说明网格与收敛情况，列出 8 个测点的流向速度和附加压降。44 项评分权重合计 272。评分表检查上下壁面剪切应力的过零位置、湍动能分布和质量加权平均总压降。压降目标为 61.2 ± 1 Pa。题目采用简化流动模型。

**怎样复核得分？** 打开题包的 `instruction.md` 和 `tests/rubric.json`。这三题的得分均为满足的评分项权重之和除以总权重。未交付得 0 分。[官方运行说明](https://github.com/Handshake-AI-Research/ATLAS-Mechanical-Engineering)要求 Harbor 0.28 或更新版本。智能体在 4 个 CPU 核心、16 GiB 内存下独立作答，限时 12 小时，作答期间无法浏览互联网。判卷另限 2 小时，默认使用 `gpt-5.6-sol`。逐项判定见 `verifier/info.json`。

<h2 id="cadagentbench">CADAgentBench · 零件减重后能承受新载荷吗？</h2>

[CADAgentBench 首版论文](https://arxiv.org/abs/2612.06015v1)于 2026 年 12 月 3 日提交。结构设计组有 100 道题，57 道从零件接口和载荷出发设计新件，43 道给现有零件减重。智能体提交 `/app/submission.py`，其中的 `build(PARAMS_DEFAULT)` 要返回一个封闭实体。[评分程序](https://github.com/cadagentbench/cadagentbench/blob/main/cadagentbench/guardrail.py#L204-L227)检查几何、接口、公开和预留工况。可行方案的[质量效率得分](https://github.com/cadagentbench/cadagentbench#evaluation--metrics)等于参考质量除以提交件质量。减重题用原设计的质量作参考。未通过检查得 0 分。

**可行率**指满足全部指定条件的方案占比。智能体可用公开载荷反复试算。评分器还会施加预留载荷，检查应力和挠度等指标。通过检查后，评分器再按质量给分。下表来自[论文表 8](https://arxiv.org/html/2612.06015v1)，两列使用同一批提交。[评测代码](https://github.com/cadagentbench/cadagentbench)

| 智能体 | 只检查公开工况 | 加入预留工况 |
| --- | ---: | ---: |
| GPT-6.1 Sol | 98% | 70% |
| Gemini 4 Argon | 84% | 61% |
| DeepSeek V4.1 Flash | 64% | 48% |

<h3 id="design-axle-carrier">汽车 · 后轮轴支架在转弯时能偏移多少？</h3>

[`design-axle-carrier`](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/instruction.md) 要求设计单侧支承的后轮轴支架。按 `interfaces.csv` 保留两个轴承座和四个车架安装孔，避开制动盘扫过的空间。[转弯工况](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/environment/axle_carrier/loads.csv)下，两个轴承座合计承受 Y 向力 −260.9 N、Z 向力 652.4 N 和绕 X 轴的力矩 −132,430.1 N·mm。[题目要求](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/environment/axle_carrier/limits.csv)轴承座相对安装处的最大位移不超过 1.44 mm。计入附件质量后，一阶固有频率至少为 120 Hz。[参考件](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/tests/reference.json)重 519.0 g。

<h3 id="design-nose-wheel-fork">航空 · 前轮叉两侧的受力方向一样吗？</h3>

[`design-nose-wheel-fork`](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-nose-wheel-fork/instruction.md) 要求用 7075-T6 铝合金设计轻型飞机前轮叉。按 `tyre.step` 给轮胎留出空间。[侧向载荷工况 LC3](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-nose-wheel-fork/environment/nose_wheel_fork/loads.csv)在 `loads.csv` 中占两行。两个轴孔同时受力，左孔的 Z 向力为 +5,569.14 N，右孔为 −714.84 N。[论文附录 F、图 11](https://arxiv.org/html/2612.06015v1#A6.F11)记录了 Gemini 4 Argon 的双拱形前轮叉。方案通过 4 个公开工况和 6 个预留工况。参考件重 1,505.9 g，提交件重 587.5 g，质量效率得分为 **2.56**。

<h3 id="lightweight-solar-wing-hinge">航天 · 太阳翼铰链减重后，销轴能移动多少？</h3>

[`lightweight-solar-wing-hinge`](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/instruction.md) 提供了 3U 航天器的[原设计脚本](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/submission.py)。[变更单 ECR-0118](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/wing_hinge/ecr-0118.md)要求在 A 版约 17.9 g 的基础上减重至少 32%，保留四个安装孔和销孔。[载荷表](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/wing_hinge/loads.csv)规定沿 X、Y、Z 轴分别施加 368 N。[设计限值](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/wing_hinge/limits.csv)规定成品质量不超过 12.2 g。在 Y 向载荷下，销孔相对安装处的最大位移不得超过 0.30 mm。A 版在同一工况下的位移为 0.1299 mm。

<h2 id="foambench">CFDLLMBench V2 · OpenFOAM 算出的尾流和参考结果一致吗？</h2>

**两根正方柱前后排列，第一根的尾流会怎样影响第二根？** 在[官方流场对比图](https://nithinsomu.github.io/cfdllmbench_v2/#geometry)的第三行，先看两根方柱之间的低速区，再看第二根后方的尾流。Gemini 3.1 Pro 搭配 Foam-Agent 2.0 使用 2,475 个网格单元，参考算例使用 4,200 个。模型的流场归一化均方误差（NMSE）为 **0.044**，通过了图中的算例。

[2026 年 10 月的 V2 评测](https://nithinsomu.github.io/cfdllmbench_v2/#results)中，这一组合用 OpenFOAM 10 跑完了 FoamBench 的 16 道高级题，其中 **15 道通过**。另有 110 道基础题。下表选取三道高级题。每个链接都指向原题及参考算例，题面在 `usr_requirement` 字段中。

| 原题 | 工况与限制 | 复核时先看什么 |
| --- | --- | --- |
| [Double_Square_SA](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json#L2-L17) · 双正方柱绕流 | 入口速度 1 m/s。用 `pimpleFoam` 算到 5 s，最多 5,000 个单元。 | 在 `system/blockMeshDict` 中核对两根方柱的中心坐标。两者的 x 坐标为 1.5 和 3.5，y 坐标均为 1.25。 |
| [wedge_SA](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json#L18-L33) · 超声速楔形绕流 | 采用归一化气体参数和 Spalart–Allmaras 模型。用 `rhoCentralFoam` 算到 0.2 s，最多 4,800 个单元。 | 在 `0/U` 中查楔面的滑移条件 `slip`。在 `system/controlDict` 中查时间步长 0.0001 s 和输出间隔 0.02 s。 |
| [Cylinder_LES](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json#L34-L48) · 偏置圆柱绕流 | 用大涡模拟计算 2 s，时间步长 0.0025 s，最多 1,800 个单元。 | 核对 `constant/momentumTransport` 中的 `dynamicKEqn`。在 `0/k` 中检查入口湍动能是否为 2 × 10⁻⁵ m²/s。 |

官方图按几何形状标注。题库中只有一道双正方柱题，几何尺寸和参考网格数与图中一致。圆柱题有两种湍流模型，图中没有标明采用哪一种。图中也未列出楔形题成绩。

**怎样判定通过？** 智能体生成算例文件，划分网格并运行求解器。复核时保留算例目录、求解日志和流场文件。[运行检查](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/execution_report.py#L69-L84)读取日志中的 `End`。[误差程序](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/nmse_report.py#L38-L85)选取最接近参考解结束时刻的输出，从速度、压力、密度和温度中选出双方都有的场，逐场计算 NMSE 后取平均。[通过条件](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/score_calculation.py#L12-L28)是求解器正常结束，且平均 NMSE **小于 0.1**。

<h2 id="constitutive">Terminal-Bench Science · 材料、损伤与结构设计</h2>

[2026 年 8 月发布的 v0.1.0](https://github.com/harbor-framework/terminal-bench-science/releases/tag/v0.1.0) 包含前两道题。后两道题来自[后续开发版本](https://github.com/harbor-framework/terminal-bench-science/tree/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering)。

<h3 id="inelastic-constitutive-discovery">材料换一种加载方式，应力会怎样变化？</h3>

[材料本构题](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/inelastic-constitutive-discovery/instruction.md)给出 18 种软固体的模拟单轴试验曲线。模型要识别非线性黏弹性、Mullins 效应和 Payne 效应，再预测新加载历程下的名义应力，单位为 MPa。

| 提交文件 | 通过条件 |
| --- | --- |
| `mechanisms.json` | 54 项机制判断中至少答对 49 项。 |
| `predictions.csv` | 72 条预测曲线中至少 62 条达到各自的误差要求。 |

[评分程序](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/inelastic-constitutive-discovery/tests/test_outputs.py)用每条参考曲线上应力绝对值的最大值归一化均方根误差。还要检查文件格式、数值是否有限、初始应力和全程净功。四项测试全部通过得 **1 分**。

<h3 id="guided-wave-localization">换一块复合材料板，还能定位损伤吗？</h3>

[导波定位题](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/guided-wave-localization/instruction.md)给出一块完好板的实测信号 `healthy_reference.npz`，以及 12 个传感器的位置和 132 条收发路径。待测板的尺寸和传感器布置都可能改变。提交 `solution.py`，返回损伤中心的平面坐标，单位为米。

[评分程序](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/guided-wave-localization/tests/test_outputs.py)逐次计算预测点与实测点的直线距离。7 次检测的误差都要在 **20 mm** 以内，约为一个传感器的直径。[试验与验证说明](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/guided-wave-localization/README.md)

<h3 id="machined-bracket-lightweighting">四件支架都通过强度检查，为什么得了零分？</h3>

[作动器叉耳支架题](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/instruction.md)要求提交 `design.py`。程序读取各型号的 `spec.json`，为每个型号生成单个实体的 STEP 文件。评分器检查接口、三轴加工条件、应力、挠度和质量。受力分析覆盖螺栓完好和任一安装螺栓失效的情况。[四个型号都要通过](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/README.md)。

[作者记录的一次 GPT-6 Astra 试验](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/authoring/evidence/astra-2026-10-29/README.md)中，四件都通过了几何、加工和力学检查。BRK-7764 重 205.851 g，限值为 159.3 g。BRK-7795 重 310.377 g，限值为 267.2 g。作者恢复评分后，这次提交得 **0 分**。

<h3 id="steel-shell-bending">钢筒卸载后，还能承受多大的弯矩？</h3>

[焊接钢筒题](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/steel-shell-bending/instruction.md)用实测初始形状、各筒段壁厚与材料参数建立模型。按 `model.md` 和 `load_case.json` 施加轴向与弯曲组合载荷，卸载后保留残余应力、变形和塑性状态，再换轴弯曲。

提交 `response.json`。[评分程序](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/steel-shell-bending/tests/test_response.py)核对循环功、卸载后的反力、弯矩与轴力曲线和局部凹陷量。报告首个达到规定降幅的弯矩峰值和峰后下降证据。若搜完整个指定区间仍未找到符合条件的峰值，将 `first_peak.status` 设为 `not_detected`。[数值验证方法](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/steel-shell-bending/README.md)

<h2 id="cadworld">CADWorld · 用 FreeCAD 做 200 N 受力分析</h2>

**给定零件和载荷示意图。** 在 [freecad-fem-001](https://github.com/Zdong104/CADWORLD/blob/main/evaluation_examples/examples/fem/freecad-fem-001.json) 中，智能体通过 FreeCAD 界面指定 AlMg3F24 材料，固定一端，在另一端沿 Y 轴施加 200 N 的力。用 Gmsh 划分三维网格，尺寸范围为 0.5 至 2 mm，再用 CalculiX 求解。

**工程和结果表要一起检查。** [评分程序](https://github.com/Zdong104/CADWORLD/blob/main/desktop_env/evaluators/metrics/freecad_fem.py)检查 `.FCStd` 内的分析对象、约束、网格和结果文件，再核对 `result.csv` 的行数与指定位移、应力统计量。该题设置的相对容差为 5%。[论文](https://arxiv.org/html/2609.16251v1)报告，7 个受测智能体在 3 道有限元题上的通过率均为 **0%**。

<h2 id="carcrashnet">CarCrashNet · 整车撞击时各部件怎样变形？</h2>

**输入整车网格和碰撞工况，预测各节点随时间的位置。** 作者改变撞击速度和部分构件的板厚，用有限元结果核对预测。下表列出 [CrashSolver 在各车型测试集上的平均误差](https://arxiv.org/html/2605.07098v1)。每款车单独划分训练和测试工况。

| 车型 | 测试工况数 | 位置均方根误差 | 位移相对 L2 误差 |
| --- | ---: | ---: | ---: |
| Toyota Yaris | 50 | 21.769 mm | 0.09043 |
| Dodge Neon | 25 | 32.763 mm | 0.08837 |
| Chevrolet Silverado | 15 | 61.536 mm | 0.17069 |

**先看同一车型、同一指标。** 在 Yaris 上，GeoTransolver 的位置均方根误差为 21.773 mm，两者只差 0.004 mm。论文将两者在该指标上的表现判为相近。[项目仓库](https://github.com/Mohamedelrefaie/CarCrashNet)列出了成绩和数据发布计划。

<h3 id="crashdefnet">CrashDefNet · 防撞梁撞柱时，模型能预测受力峰值吗？</h3>

[公开回放](https://stofe94.github.io/crash-def-net/results/bumper-beam-doe/)中的测试轨迹 127 对应数据集的 [`run4`](https://huggingface.co/datasets/stofe94/OpenRadioss-BumperBeam-DoE135/blob/main/RAW_DATA/TEST/run4.zip)。`run4` 采用[原始几何](https://arxiv.org/html/2612.18233v1#S2)，四组壳单元的厚度均乘以 0.7。防撞梁和代表车身的 500 kg 刚体以 5 m/s 向固定圆柱运动，撞击点在梁中央。按[图 10](https://arxiv.org/html/2612.18233v1#S5.F10)将刚体质量乘以其纵向加速度，求 10 ms 滑动平均，再取最大值。[补充表 S2](https://arxiv.org/html/2612.18233v1#Sx1.T2)列出了两个峰值。OpenRadioss 算得 **21 kN**，模型预测 **29 kN**。

[135 组仿真](https://huggingface.co/datasets/stofe94/OpenRadioss-BumperBeam-DoE135)中，108 组用于训练，13 组用于验证，14 组用于测试。测试工况把训练中出现过的几何、速度、板厚和柱位置重新组合。模型从初始几何出发，每次用上一步的预测结果推算 2 ms 后的状态。[预印本表 5](https://arxiv.org/html/2612.18233v1#S5.T5)按节点的三维位置偏差计算均方根误差。14 组测试中，50 步的平均误差为 **11.5 mm**，第 50 步为 **18.6 mm**。

<h2 id="fem-bench-v2">FEM-Bench v2 · 有限元程序和测试谁写得好？</h2>

**分别要求模型编写有限元函数和测试用例。** 17 道题涵盖弹塑性材料、薄板弯曲和结构动力学等问题。一个有效的测试用例要让参考实现通过，同时检出该题预设的全部错误实现。

按[论文式 2 和式 3](https://arxiv.org/html/2611.21176v1#S3.SS3)，函数按每次提交是否通过计分。测试先算每轮成功用例占比，空提交记 0。两项成绩都先对每题 5 轮取平均，再对 17 道题取平均。[表 4](https://arxiv.org/html/2611.21176v1#A1.T4)的每轮只生成一次代码，模型看不到执行反馈。Claude Fable 5.1 的函数正确率为 **87.1%**，测试用例成功率为 **49.9%**。GPT-6 Astra 的两项成绩分别为 **82.4%** 和 **82.6%**。[公开仓库](https://github.com/erfanhamdi/FEM-Bench-v2)提供框架和 33 道旧题。复现论文全套结果还需作者保留的新题与实验数据。

<h2 id="cadfem-bench">CADFEM-Bench · 求解器返回的是第一阶屈曲载荷吗？</h2>

**提交一个可以从头运行的 Python 脚本。** 脚本读入或建立几何、划分网格并求解，输出数值、网格、场变量和收敛记录。[v1.9 题库](https://huggingface.co/datasets/Conditiondark/cadfem-bench)包含 82 道专门检查一阶屈曲系数小于 1 的题目。

**先看返回的模态序号。** 作者在[失败案例](https://huggingface.co/datasets/Conditiondark/astra-cadfem-failures)中列出 43 次屈曲题失败。GPT-6 Astra 有 30 次把较高阶结果当成第一阶，另 13 次脚本中止。该轮每题只生成一次代码。作者说明，多数容差仍为暂定值。

<h2 id="carbench">CarBench · 换一种车尾，表面压力还能预测准吗？</h2>

**输入是车身几何，输出是表面各点的压力。** 11 种模型在 DrivAerNet++ 的同一批车辆上测试。先在[项目页](https://web.mit.edu/decode/www/carbench/)对照车身侧面和车轮附近的压力图，再看按车身类型分组的结果。

[论文表 1](https://arxiv.org/html/2512.07847v2#Sx2.T1) 和[表 11](https://arxiv.org/html/2512.07847v2#Ax1.T11)给出了同一模型使用两套权重的结果。在 1,154 个测试外形上，AB-UPT 原作者权重的相对 L2 误差为 **0.1358**，CarBench 团队重新训练的权重为 **0.1539**。该指标衡量整组压力值与参考值的偏差，越小越好。复现时要核对权重来源。[评测代码与权重说明](https://github.com/Mohamedelrefaie/CarBench)

**用两类车身训练，直接预测第三类。** [表 2 前三行](https://arxiv.org/html/2512.07847v2#Sx2.T2)中，作者将两类车身的外形样本按 8∶2 划分为训练集和验证集。第三类外形全部用于测试，两个模型均未用这类外形微调。下表最后两列是表面压力的相对 L2 误差。

| 训练车型 | 测试车型 | 训练外形数 | 测试外形数 | Transolver | Transolver++ |
| --- | --- | ---: | ---: | ---: | ---: |
| 溜背车和三厢车 | 旅行车 | 5,388 | 1,386 | 0.2391 | 0.2182 |
| 旅行车和溜背车 | 三厢车 | 5,374 | 1,403 | 0.1725 | 0.1729 |
| 旅行车和三厢车 | 溜背车 | 2,231 | 5,332 | 0.4894 | 0.4988 |

**先找到目标车型，再在同一行选基线。** 预测旅行车时，可先试误差较低的 Transolver++。预测三厢车时，两者只差 0.0004，可再比较本机推理耗时。预测溜背车时，两者的误差都接近 0.5。这一组的训练外形也最少。要单独考查车身类型的影响，可固定训练数量再做比较。

<h2 id="aerozoo">AeroZoo · 同一辆车，换了边界条件会怎样？</h2>

**给定边界网格、边界值和流体属性，预测域内或边界上的物理量。** [AeroZoo](https://huggingface.co/datasets/nvidia/AeroZoo) 提供 22 种固定划分。可把某类外形、某种计算域或某段雷诺数留给测试，观察误差在哪些条件下增加。

[论文第 3 版](https://arxiv.org/abs/2611.17152v3)于 2026 年 12 月 24 日更新。作者在随机划分上比较了 3 种预测。下表用入口速度归一化，列出**速度误差的平均值**。

| 预测方法 | 平均速度误差 |
| --- | ---: |
| GeoTransolver，输入中省略边界条件 | 89.8% |
| 整个流场取均匀来流 | 44.0% |
| GeoTransolver，输入包含边界条件 | 15.2% |

<h2 id="ground-wing">Ground-Wing · 改了赛车翼型，阻力误差有多大？</h2>

**模型先预测表面压力系数与壁面剪切应力。** 评分程序对翼面积分，得到升力和阻力系数。对比同一翼面在不同离地高度的结果时，保持翼型和迎角一致。

[论文表 5 与表 7](https://arxiv.org/html/2611.04571v1#S5.T5)显示，AB-UPT 在主测试集上的阻力系数平均百分比误差为 **0.89%**。换成训练时未见的插值翼型后，误差为 **4.51%**。两个实验使用相同的训练集和验证集。[数据与划分文件](https://huggingface.co/datasets/andreacenzato/Ground-Wing)

<h2 id="wingbench">WingBench · 手里只有几次 CFD 计算机会，该试哪版机翼？</h2>

**目标是在指定升力系数下提高升阻比。** 智能体用 38 个参数修改机翼。每轮设计最多可调用代理模型 4,096 次、在线查询 CFD 32 次。网格生成失败或求解失败也会消耗查询次数。

每版机翼要在马赫数 0.7853、0.8195 和 0.8530 下分别求解。三项均通过检查后，评分程序取三个升阻比的几何平均值。比较方法时，先看推荐方案的有效率，再看有效方案的平均得分。[论文表 5](https://arxiv.org/html/2611.28418v2#S6.T5)在第 4 次查询后比较三种方法。目标升力系数为 0.66 时，开放式搜索交付了 10 个有效方案。[论文与评分协议](https://arxiv.org/html/2611.28418v2) · [逐步回放](https://davidxia3.github.io/wingbench/) · [代码和记录](https://github.com/davidxia3/wingbench)

**A065 的第 3 次查询为什么没有得分？** 这版机翼的网格生成失败。第 4 次查询后，A065 的推荐方案得 **25.34**。同一目标升力系数下，10 轮推荐方案的平均分为 **27.83**。

作者选取 A065 展示得分增幅较大的一轮搜索。第 5 至 32 次查询属于延长实验。32 次查询中有 26 次得到有效结果，首次得分为 **23.97**，末次为 **31.70**。

<a href="../../assets/examples/wingbench.zip" download>下载 A065 的机翼参数、分工况结果和复算脚本 ↓</a>。解压后进入 `wingbench` 目录，运行 `python3 replay.py`。脚本按次列出得分、截至当次的最高分和求解状态。

<h2 id="hiliftaeroml">HiLiftAeroML · 飞机接近失速时，压力预测有多准？</h2>

**以机翼增升构型和迎角为输入，预测表面与空间流场。** 在[官方划分](https://huggingface.co/datasets/nvidia/HiLiftAeroML/blob/main/splits/README.md)中，`geometry` 测试新几何，`aoa` 测试从低迎角向高迎角外推，`stall` 测试从失速前向失速后外推。

[论文表 6](https://arxiv.org/html/2605.19565v2#A4.T6)另列了固定迎角实验。每组各有 36 个测试算例。GeoTransolver 在 12° 组的表面压力平均相对 L2 误差为 **3.00%**，在 22° 组为 **11.65%**。作者用每个算例的完整表面计算误差，再对算例等权平均。

<h2 id="extfoambench">ExtFoamBench · 运行结束后，有多少算例通过验收？</h2>

**100 道题分别检查执行、数值质量和指定物理量。** 例如，求解结束后还要检查数值稳定性，再将题目要求的流量、近壁参数或气泡几何量与参考值对照。三项都合格才计入通过数。

[EasyFoam 论文表 1](https://arxiv.org/html/2611.14525v1#S4.T1)使用 DeepSeek-V4-Flash 和 OpenFOAM Foundation v13。下表的前三列计数分别统计各项检查，每项的分母都是 100。EasyFoam 使用初始技能库。

| 智能体 | 执行完成 | 数值合格 | 指定物理量合格 | 全部合格 |
| --- | ---: | ---: | ---: | ---: |
| MetaOpenFOAM 2.0 | 8 | 6 | 0 | 0 |
| Foam-Agent | 27 | 21 | 0 | 0 |
| ChatCFD | 13 | 11 | 0 | 0 |
| EasyFoam | 72 | 62 | 7 | **6** |

<h2 id="cae-bench">CAE-Bench · 同一份求解程序能处理新工况吗？</h2>

**RC7 的流体力学分项有 43 道题、43 个公开算例和 297 个预留算例。** 智能体为每道题提交一份程序。以二维稳态不可压缩流动为例，算例可以改变流体区域、黏度和边界条件，也可以要求输出指定位置的压力或某个区域的平均速度。

评分器用加权归一化均方根误差检查各组数值。先求每道题的算例平均分，再对 43 道题等权平均，满分 100。[论文表 4](https://arxiv.org/html/2611.21273v2#S4.T4)中，GPT-6.2 Astra（medium）得 **40.75**，DeepSeek V4.1 Flash（high）得 **26.15**，Qwen3.8-Flash（medium）得 **14.13**。这些分数仅对应流体力学分项。[RC7 题包和评分代码](https://github.com/AXeonV/CAE-Bench)
