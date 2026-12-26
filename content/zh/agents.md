仿真智能体可以调用工程软件，修改算例并读取结果。例如，它可以在 FreeCAD 中调整零件的受力面，重新计算位移，也可以在 OpenFOAM 中修改入口条件，计算出口流量。部分插件通过模型上下文协议（MCP）把这些操作提供给 AI 客户端。

<h2 id="decisions">智能体如何使用设计规则</h2>

在[马自达与 OpenAI 的吸能盒项目](https://openai.com/index/mazda-openai-automotive-design-astra/)中，团队把设计和仿真规则写成一份可供智能体反复调用的操作说明（Codex Skill）。Astra 在 Siemens NX 中修改吸能盒的形状，用 HyperMesh 划分网格，再根据碰撞仿真中吸能盒的折叠形态调整下一版设计。

| 工程问题 | 工具及依据 |
| --- | --- |
| 哪些安装点需要保留？要检查哪些载荷？ | Skill 记录项目的设计约束和计算步骤。 |
| 哪些历史方案可供参考？ | 知识库可按材料和工况检索已有方案及其仿真结果。 |
| 哪些方案优先复算？ | 代理模型根据历史仿真数据估算新方案的性能。例如，[两种风阻预测方法](screen.md#budget)按预测阻力系数筛选车身方案。 |
| 方案能否满足设计要求？ | 求解器按指定材料、载荷和边界条件计算。工程师将计算结果与设计限值对照。 |

<details class="run-trace" id="load-check">
<summary>铝杆拉力加倍后的输入与结果核对</summary>
<p>评测智能体能否修改载荷时，可要求它将<a href="guide.md#node">铝杆的总拉力</a>从 7,000 N 增至 14,000 N，并提交修改后的输入文件和求解结果。</p>
<p><code>bar.inp</code> 中，<code>RIGHT</code> 包含四个节点。<code>*CLOAD</code> 应为每个节点指定 3,500 N 的 x 向拉力。</p>
<p><code>bar.dat</code> 中，左端 x 向合反力应为 −14,000 N，右端轴向位移应为 0.20 mm。<a href="guide.md#solver">载荷设置和计算依据</a></p>
</details>

## 在零件上施加载荷

- [FreeCAD MCP](https://github.com/neka-nat/freecad-mcp) — 重跑有限元分析前，先保存工程副本。插件会清除所选分析的旧结果。启动插件后，用 `run_fem_analysis` 调用 CalculiX。返回的 `applied_loads` 列出固定面、受力面、力的大小和方向。核对这些载荷后，再读最大等效应力和位移。插件要求创建或编辑载荷时写明单位。打开已有工程时尤其要核对力值。在 FreeCAD 原生脚本中，`ConstraintForce.Force = 1000` 对应 1 N。要施加 1,000 N，应写 `ConstraintForce.Force = "1000 N"`。悬臂梁示例将 100 N 端部载荷下的计算结果与梁理论对照。 [接口说明](https://github.com/neka-nat/freecad-mcp/blob/main/docs/tools.md#fem-analysis) · [悬臂梁示例](https://github.com/neka-nat/freecad-mcp/blob/main/examples/cantilever_fem.py) · [FreeCAD 受力分析评测](benchmarks.md#cadworld)

- [AgentFEM MCP](https://github.com/haoming-luo/agentfem-mcp) — 在本地安装 AgentFEM 运行环境。用 `create_project` 从模板建立结构分析项目，打开 `case.py` 核对模型。用 `validate_project` 检查输入，再用 `submit_run` 提交计算。`get_result_summary` 返回结果摘要和检查状态。 [线弹性算例](https://haoming-luo.github.io/agentfem/examples/ai_assisted_fem/)

- [mcp-fea](https://github.com/benchwire/mcp-fea) — 选择 STEP 模型的安装面时，用 `inspect_geometry` 查看各面的编号、中心和法向。指定材料和约束后，可通过模态分析计算固有频率。要计算静载下的挠度和应力，还需指定载荷并运行线性静力分析。默认部署方案在 Modal 云端计算，上传前请核对工程文件的使用权限。 [参考算例与适用范围](https://github.com/benchwire/mcp-fea/blob/main/docs/validation.md)

## 建立和检查 OpenFOAM 算例

- [EasyFoam](https://github.com/CAS-CLab/EasyFoam) — 编程智能体需要文件读写和命令执行权限。EasyFoam 主要支持 OpenFOAM Foundation v13 的单区域算例。运行前读 `case_spec.json` 核对边界条件。运行后读 `evidence_summary.json`，逐项核对网格、残差、守恒和目标物理量。 [物理量检查规则](https://github.com/CAS-CLab/EasyFoam/blob/main/skills/workflow/postprocess/physics-validation/SKILL.md) · [ExtFoamBench 成绩](benchmarks.md#extfoambench)

- [Foam-Agent](https://github.com/csml-rpi/Foam-Agent) — 修改已有算例前，先配置语言模型。默认 Docker 环境使用 OpenFOAM Foundation v10。用 `--case_path` 指向目录或 ZIP，程序在 `original/` 保留原件，在 `work/` 中修改和求解。打开 `OUTPUT/report/workflow_report.html` 回看过程。 [已有算例的运行方法](https://github.com/csml-rpi/Foam-Agent/blob/main/docs/usage.md#existing-cases) · [串列翼网格与工况](https://github.com/csml-rpi/Foam-Agent/tree/main/examples/tandem-wing)

## 计算翼型的升阻力

- [xfoil-mcp](https://github.com/Three-Little-Birds/xfoil-mcp) — 扫描迎角前，先安装 XFOIL。示例读取 NACA 2412 翼型，在雷诺数 120 万、马赫数 0.08 下，从 −2° 到 12° 每隔 0.5° 计算一次。打开 `polar.csv`，核对各迎角是否都有升力、阻力和力矩系数。 [翼型坐标](https://github.com/Three-Little-Birds/xfoil-mcp/blob/main/examples/naca2412.dat) · [对照 NeuralFoil 的预测](models.md#neuralfoil)

## 从结构图生成仿真脚本

- [VFEAgent](https://arxiv.org/html/2605.28978v1) — 论文中的系统把结构图和文字条件转成节点、连接、材料、支承和载荷记录，再生成 Abaqus Python 等仿真脚本。对照图中的载荷箭头，检查脚本里的作用点和方向。[CADWorld 的受力题](benchmarks.md#cadworld)可用于练习这些建模步骤。
