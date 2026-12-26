智能体重跑 FreeCAD 有限元分析时，可从求解记录中核对载荷和位移。在 OpenFOAM 中，智能体可以检查边界条件、重跑算例并提取流量。部分工具通过模型上下文协议（MCP）连接 AI 客户端和工程软件。

<h2 id="decisions">谁决定下一步改哪里</h2>

马自达的吸能盒项目中，团队把设计和仿真规则写进 Codex Skill。Astra 调用 Siemens NX 改形，用 HyperMesh 划分网格，再根据碰撞仿真里的折叠形态修改下一版。[工程记录](https://openai.com/index/mazda-openai-automotive-design-astra/)

设计规则能说明哪些安装点要保留、该检查哪些载荷。知识库可以按材料和工况查找历史方案。要给新设计报出一个阻力系数，代理模型可以根据已有数据估算，求解器则按设定的物理模型计算。工程师决定哪些方案值得复算，以及能否接受结果。[比较两种选型方法](screen.md#budget) · [核对求解设置](guide.md#solver)

评测智能体能否配置算例时，可以给它[铝杆的输入文件](guide.md#node)，要求把总拉力加倍，提交修改后的输入和计算结果。检查右端四个节点是否各受 3,500 N，再复算左端合反力和右端位移。这样能分清错误发生在载荷设置、求解还是结果提取。

## 在零件上施加载荷

- [FreeCAD MCP](https://github.com/neka-nat/freecad-mcp) — 重跑有限元分析前，先保存工程副本。插件会清除所选分析的旧结果。启动插件后，用 `run_fem_analysis` 调用 CalculiX。检查返回的 `applied_loads`，核对固定面、受力面、力的大小和方向，再读最大等效应力和位移。例如，在 FreeCAD 原生脚本中写 `ConstraintForce.Force = 1000`，实际载荷为 1 N。要施加 1,000 N，请写 `"1000 N"`。插件的创建和编辑接口要求显式单位，已有工程仍需核对。悬臂梁示例将 100 N 端部载荷下的计算结果与梁理论对照。 [接口说明](https://github.com/neka-nat/freecad-mcp/blob/main/docs/tools.md#fem-analysis) · [悬臂梁示例](https://github.com/neka-nat/freecad-mcp/blob/main/examples/cantilever_fem.py) · [FreeCAD 受力分析评测](benchmarks.md#cadworld)

- [AgentFEM MCP](https://github.com/haoming-luo/agentfem-mcp) — 在本地安装 AgentFEM 运行环境。用 `create_project` 从模板建立结构分析项目，打开 `case.py` 核对模型。用 `validate_project` 检查输入，再用 `submit_run` 提交计算。`get_result_summary` 返回结果摘要和检查状态。 [线弹性算例](https://haoming-luo.github.io/agentfem/examples/ai_assisted_fem/)

- [mcp-fea](https://github.com/benchwire/mcp-fea) — 选择 STEP 模型的安装面时，用 `inspect_geometry` 查看各面的编号、中心和法向。指定材料和约束后，可做线性静力或模态分析，查看挠度、应力或固有频率。默认部署方案在 Modal 云端计算，上传前请核对工程文件的使用权限。 [参考算例与适用范围](https://github.com/benchwire/mcp-fea/blob/main/docs/validation.md)

## 建立和检查 OpenFOAM 算例

- [EasyFoam](https://github.com/CAS-CLab/EasyFoam) — 编程智能体需要文件读写和命令执行权限。EasyFoam 主要支持 OpenFOAM Foundation v13 的单区域算例。运行前读 `case_spec.json` 核对边界条件。运行后读 `evidence_summary.json`，逐项核对网格、残差、守恒和目标物理量。 [物理量检查规则](https://github.com/CAS-CLab/EasyFoam/blob/main/skills/workflow/postprocess/physics-validation/SKILL.md) · [ExtFoamBench 成绩](benchmarks.md#extfoambench)

- [Foam-Agent](https://github.com/csml-rpi/Foam-Agent) — 修改已有算例前，先配置语言模型。默认 Docker 环境使用 OpenFOAM Foundation v10。用 `--case_path` 指向目录或 ZIP，程序在 `original/` 保留原件，在 `work/` 中修改和求解。打开 `OUTPUT/report/workflow_report.html` 回看过程。 [已有算例的运行方法](https://github.com/csml-rpi/Foam-Agent/blob/main/docs/usage.md#existing-cases) · [串列翼网格与工况](https://github.com/csml-rpi/Foam-Agent/tree/main/examples/tandem-wing)

## 计算翼型的升阻力

- [xfoil-mcp](https://github.com/Three-Little-Birds/xfoil-mcp) — 扫描迎角前，先安装 XFOIL。示例读取 NACA 2412 翼型，在雷诺数 120 万、马赫数 0.08 下，从 −2° 到 12° 每隔 0.5° 计算一次。打开 `polar.csv`，核对各迎角是否都有升力、阻力和力矩系数。 [翼型坐标](https://github.com/Three-Little-Birds/xfoil-mcp/blob/main/examples/naca2412.dat) · [对照 NeuralFoil 的预测](models.md#neuralfoil)

## 从结构图生成仿真脚本

- [VFEAgent](https://arxiv.org/html/2605.28978v1) — 论文中的系统把结构图和文字条件转成节点、连接、材料、支承和载荷记录，再生成 Abaqus Python 等仿真脚本。对照图中的载荷箭头，检查脚本里的作用点和方向。[CADWorld 的受力题](benchmarks.md#cadworld)可用于练习这些建模步骤。
