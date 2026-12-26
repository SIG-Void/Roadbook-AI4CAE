有 FreeCAD 工程时，可以让智能体重跑有限元分析，核对载荷和位移。有 OpenFOAM 算例时，可以让智能体检查边界条件、重跑并提取流量。部分工具通过模型上下文协议（MCP）连接 AI 客户端和工程软件。

## 在零件上施加载荷

- [FreeCAD MCP](https://github.com/neka-nat/freecad-mcp) — **复核已有有限元分析。** 求解前先保存工程副本。插件会清除所选分析的旧结果。启动插件后，用 `run_fem_analysis` 调用 CalculiX。检查返回的 `applied_loads`，核对固定面、受力面、力的大小和方向，再读最大等效应力和位移。例如，在 FreeCAD 原生脚本中写 `ConstraintForce.Force = 1000`，实际载荷为 1 N。要施加 1,000 N，请写 `"1000 N"`。插件的创建和编辑接口要求显式单位，已有工程仍需核对。悬臂梁示例将 100 N 端部载荷下的计算结果与梁理论对照。 [接口说明](https://github.com/neka-nat/freecad-mcp/blob/main/docs/tools.md#fem-analysis) · [悬臂梁示例](https://github.com/neka-nat/freecad-mcp/blob/main/examples/cantilever_fem.py) · [FreeCAD 受力分析评测](benchmarks.md#cadworld)

- [AgentFEM MCP](https://github.com/haoming-luo/agentfem-mcp) — **从模板建立结构分析。** 本地需要 AgentFEM 运行环境。用 `create_project` 建立项目，打开 `case.py` 核对模型。用 `validate_project` 检查输入，再用 `submit_run` 提交计算。`get_result_summary` 返回结果摘要和检查状态。 [线弹性算例](https://haoming-luo.github.io/agentfem/examples/ai_assisted_fem/)

- [mcp-fea](https://github.com/benchwire/mcp-fea) — **从 STEP 文件选择安装面。** `inspect_geometry` 列出各面的编号、中心和法向。指定材料和约束后，可做线性静力或模态分析，查看挠度、应力或固有频率。默认部署方案在 Modal 云端计算，上传前请核对工程文件的使用权限。 [参考算例与适用范围](https://github.com/benchwire/mcp-fea/blob/main/docs/validation.md)

## 建立和检查 OpenFOAM 算例

- [EasyFoam](https://github.com/CAS-CLab/EasyFoam) — **按工况检查计算依据。** 这套技能面向能读写文件和运行命令的编程智能体，主要支持 OpenFOAM Foundation v13 的单区域算例。运行前读 `case_spec.json` 核对边界条件。运行后读 `evidence_summary.json`，逐项核对网格、残差、守恒和目标物理量。 [物理量检查规则](https://github.com/CAS-CLab/EasyFoam/blob/main/skills/workflow/postprocess/physics-validation/SKILL.md) · [ExtFoamBench 成绩](benchmarks.md#extfoambench)

- [Foam-Agent](https://github.com/csml-rpi/Foam-Agent) — **修改已有的算例。** 运行需要配置语言模型。默认 Docker 环境使用 OpenFOAM Foundation v10。用 `--case_path` 指向目录或 ZIP，程序在 `original/` 保留原件，在 `work/` 中修改和求解。打开 `OUTPUT/report/workflow_report.html` 回看过程。 [已有算例的运行方法](https://github.com/csml-rpi/Foam-Agent/blob/main/docs/usage.md#existing-cases) · [串列翼网格与工况](https://github.com/csml-rpi/Foam-Agent/tree/main/examples/tandem-wing)

## 计算翼型的升阻力

- [xfoil-mcp](https://github.com/Three-Little-Birds/xfoil-mcp) — **扫描多个迎角。** 需要安装 XFOIL。示例读取 NACA 2412 翼型，在雷诺数 120 万、马赫数 0.08 下，从 −2° 到 12° 每隔 0.5° 计算一次。打开 `polar.csv`，核对各迎角是否都有升力、阻力和力矩系数。 [翼型坐标](https://github.com/Three-Little-Birds/xfoil-mcp/blob/main/examples/naca2412.dat) · [对照 NeuralFoil 的预测](models.md#neuralfoil)

## 从结构图生成仿真脚本

- [VFEAgent](https://arxiv.org/html/2605.28978v1) — **论文示例。** 系统把结构图和文字条件转成节点、连接、材料、支承和载荷记录，再生成 Abaqus Python 等仿真脚本。读示例时，可沿图中的载荷箭头检查脚本里的作用点和方向。想直接动手，可用 [CADWorld 的受力题](benchmarks.md#cadworld)检查同类建模步骤。
