2026 年 12 月 26 至 27 日，SIGVoid 用 GPT-6.2 Sol 和 GPT-6.3 Astra 评测了 105 道题。ATLAS 要求提交仿真报告，电机支架题还要交改版后的装配体。CADAgentBench 要求提交能生成零件的代码。

<h2 id="downloads">两款模型的成绩与答卷下载</h2>

<div data-release></div>

<h2 id="questions">105 道原题与逐题成绩</h2>

点开题目可以看考点、英文原题和每轮答卷。点步骤数可以查看操作轨迹和评分明细。

**ATLAS** 有 3 道结构题和 2 道流体题，每道题显示 3 轮的均分。**CADAgentBench** 有 57 道新件设计题和 43 道轻量化题。通过全部约束检查后，得分等于参考质量除以提交件质量。未通过的设计得零分。

<div id="run-browser"></div>

<h2 id="analysis">模型表现与失分案例</h2>

在 100 道结构设计题中，Sol 通过的题更多。在两款模型都通过的 57 道题中，Astra 有 56 个设计更轻。打开下面的案例，可以对照模型改了什么、评分器查了什么，以及哪一项影响了最终成绩。

<details class="run-trace" id="paired">
<summary>100 道结构设计题的通过率和减重效果</summary>

| 题型 | Sol 通过 | Astra 通过 | 两者都通过 | 其中 Astra 更轻 |
| --- | ---: | ---: | ---: | ---: |
| 新件设计 | 36 / 57 | 33 / 57 | 26 | 26 |
| 轻量化 | 37 / 43 | 34 / 43 | 31 | 30 |

表中合并了 123 份初评判定和 [77 份复算判定](#cad-review)。只看双方都在初评通过的 35 道题，Astra 有 34 个方案更轻。

有 97 道题的两份答卷使用相同的推理档位，其中 80 道同为 `xhigh`，17 道同为 `medium`。只统计这 97 道题，Sol 通过 73 道，Astra 通过 66 道。双方都通过的仍是同一组 57 道题。每题只收录一轮，评估重复作答的稳定性还需要多轮记录。

[航电托架](#tray)的两份答卷展示了减重时如何保留可加工性。[夹爪法兰](#flange)的较轻方案在斜向冲击下未达到安全系数要求。在双方都通过的 57 道题里，Sol 只在[太阳翼铰链](#hinge)这道题上交出了更轻的方案。

</details>

<details class="run-trace" id="tray">
<summary>航电托架 · 模型怎样修改内角，让零件可以加工</summary>

[航电设备托盘吊架](#design-avionics-tray-mount) 要把航电设备吊在机舱顶部。托架越轻越好，还要能用三轴铣床加工，最小壁厚为 2.0 mm。两款模型各提交一份答卷。下表是 Astra 第 1 轮内的几次改版。

| 轨迹步骤 | 模型算出的零件质量 | 加工检查与改动 |
| --- | ---: | --- |
| 46 | 195.7 g | 尖内角检查通过 |
| 179 | 103.2 g | 两个圆柱面相交处出现 1 个违规尖内角 |
| 193、211 | 103.5 g | 调整支腿和根部等多处尺寸。复查时违规尖内角为 0 个 |
| 326、329 | 99.3 g | 继续减重，尖内角检查仍通过。提交前核对了 STEP 几何与自检版本 |

第 179 步的方案比第 211 步轻 0.3 g，但有一个内角未通过加工检查。第 193 步同时修改了多个尺寸，单凭这次复查还无法确定哪一处修改消除了尖角。

正式验收包括 5 个公开载荷工况和 11 个预留工况。两份答卷都通过了本题的检查。Sol 第 420 步自检为 246.1 g。下表用验收程序记录的质量和安全系数。

| 模型（第 1 轮） | 质量 | 最低安全系数 | 官方分 | 诊断分 |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.2 Sol | 246.11 g | 0.9403 | 3.3393 | 1.7023 |
| GPT-6.3 Astra | 99.33 g | 1.0128 | 8.2742 | 3.4779 |

这道题的[评分要求](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/7e0cc7fd7e81eb6e3a3ec5711c47fb14e9863a58/tasks/design-avionics-tray-mount/tests/requirements.json)把最低安全系数的目标区间设为 0.89 至 1.34。Sol 在 5 个公开工况中的最低值为 1.0317。预留工况把向下载荷提高了 10%，最低值降至 0.9403，仍在规定区间内。

通过验收后，官方分等于参考质量除以提交质量。用 `score.json` 的 `reference_mass_g` 和 `mass_g` 核对 Astra，821.8496 ÷ 99.3264 ≈ 8.2742。按两份答卷的质量计算，Astra 比 Sol 轻 59.6%。

本题的诊断分给约束满足程度、质量得分和安全系数裕量分别分配 50%、35% 和 15% 的权重。Astra 的诊断分为 0.50 × 1 + 0.35 × 8.2742 + 0.15 × 0.5458 ≈ 3.4779。

</details>

<details class="run-trace" id="flange">
<summary>夹爪法兰 · 改变冲击方向后，较轻的方案未通过</summary>

[机械臂夹爪法兰](#lightweight-gripper-flange) 要求减轻机械臂夹爪法兰的质量。Sol 第 1 轮第 74 步和 Astra 第 1 轮第 201 步都查了公开冲击工况 LC4。两件法兰都低于 238 g 的质量上限。预留工况改变冲击方向，合力大小仍约为 1,258 N。

| 模型（第 1 轮） | 质量 | 公开 LC4 安全系数 | 斜向冲击安全系数 | 官方分 |
| --- | ---: | ---: | ---: | ---: |
| Sol | 235.07 g | 2.5239 | 2.2587 | 1.4061 |
| Astra | 159.52 g | 2.5128 | 1.9258 | 0 |

本题安全系数下限为 2。按[评分代码](https://github.com/cadagentbench/cadagentbench/blob/8a327bfb4a78d666751ab00a1a80aa91d150df62/cadagentbench/guardrail.py#L47-L60)的 3% 容差计算，判定下限约为 2 ÷ 1.03 = 1.9417。Astra 方案在斜向冲击下低于这一数值，诊断分仍有 0.8497。

在 `score.json` 的 `load_case_safety_factors` 中，对照 `lc4_impact` 与 `hv_impact_oblique_lc4_impact`。如果只把公开工况的力增大 10%，Astra 方案的安全系数仍有 2.2844。复核这件法兰时，改变力的方向比单纯加大载荷更容易发现薄弱工况。

</details>

<details class="run-trace" id="hinge">
<summary>太阳翼铰链 · 官方分和诊断分给出相反的排名</summary>

在 [卫星太阳翼铰链](#lightweight-solar-wing-hinge) 第 1 轮，两件太阳翼铰链都通过验收。Sol 方案重 11.4745 g，比 Astra 的 11.6034 g 轻，官方分为 1.5635 和 1.5461。Astra 的安全系数裕量分更高（0.5560 对 0.3897）。计入这项后，Astra 的诊断分为 1.1245，超过 Sol 的 1.1057。

</details>

<details class="run-trace" id="wind">
<summary>汽车风洞 · 两次动量损失都在容差内，差值超出容差</summary>

风洞地板可以抽走一部分流动较慢的空气。题目要求量化抽吸改善了多少气流。评分器分别检查开、关两种情况下的动量损失，还检查两者的差值。差值的容差只有单项容差的五十分之一。

[汽车风洞的地板抽吸与离地间隙](#atlas-meche-wind-tunnel-cfd) 在试验段入口处计算每米宽度的动量损失。三轮中 Sol 都使用 `xhigh`，Astra 都使用 `medium`。Astra 第 2 轮在第 23 步读出两组流场，第 25 步计算差值，第 26 步写入报告。

| 评分项 | 报告值（N/m） | 参考值与容差（N/m） | 得分 |
| --- | ---: | ---: | ---: |
| 41 · 开启抽吸 | 0.44228 | 0.4201 ± 0.05 | 5 / 5 |
| 42 · 关闭抽吸 | 0.48721 | 0.4622 ± 0.05 | 5 / 5 |
| 43 · 关闭减开启 | 0.04493 | 0.0421 ± 0.001 | 0 / 9 |

两项分别比参考值高 0.02218 和 0.02501 N/m。相减后还剩 0.00283 N/m 的偏差，超过差值容差。三套网格从粗到细给出 0.044833、0.044896、0.044933 N/m。最后两套仅相差 0.000037 N/m，说明这一步加密对结果影响很小。

六份答卷都通过了十个高度的流向速度检查。其中三份同时通过第 41 和 42 项，六份都在第 43 项失分。比较设计改动的收益时，差值本身也需要单独验算。

</details>

<details class="run-trace" id="launch">
<summary>望远镜发射载荷 · 六份报告都漏掉了评分表中的重力项</summary>

望远镜由四个支脚固定在火箭上。两款模型各算三轮，六份报告都把 4g 当成总有效载荷。评分表把 4g 当成相对地面的向上加速度，另计重力。按后一种解释，支脚的合反力 R 满足 `R − mg = m × 4g`，即 R = 5mg。

在 [望远镜发射载荷与结构响应](#atlas-meche-launch-structural-response) 的 Astra 第 2 轮，轨迹第 68 步给出的结构质量为 50.4303 kg。计入 1 kg 副镜和 5 kg 相机组件，按 4g 计算，`56.4303 × 39.2266 ≈ 2,213.57 N`，与报告第 6 页一致。第 27 项要求 2,768.2 ± 10 N。六份报告均通过第 10 项的 4g 检查，均失去第 9 项重力的 5 分和第 27 项反力的 9 分。

**网格达标，报告漏了两项统计。** 同一轮第 60 步给出了四面体最长边与最短边之比的最大值 11.049。报告第 4 页列出最大值等统计量。评分表另查两个区间的占比，题面只概括要求描述网格质量。

| 评分项 | 按四个角点间的六条边复算 | 评分要求 | 报告得分 |
| --- | --- | --- | --- |
| 13 · 比值小于 3 | 205,912 / 209,464 = 98.30424% | 至少 98% | 0 / 1 |
| 14 · 比值大于 10 | 15 / 209,464 = 0.00716% | 至多 0.051% | 0 / 9 |

在这份答卷的 `mesh` 目录运行 `python3 check_edges.py`，可从 `edges.csv` 逐单元复算。评价网格本身时看这两个占比，评价交付完整性时再查报告是否列出它们。

</details>

<details class="run-trace" id="mount">
<summary>电机支架 · 图纸标注的直径比评分下限小 3 mm</summary>

[电机支架改型、位移与固有频率](#atlas-meche-motor-mount-redesign) 要求改动支架并检查位移和固有频率。

**图纸和评分表给出的直径不同。** 装配图 001-001 的 A 版标注电机本体直径 194 mm、法兰直径 320 mm。Astra 第 2 轮第 36 步用半径 97 和 160 mm 建模，报告第 4 页也给出这两个直径。在六份 `assembly.step` 中分别测量电机本体和法兰，直径均为 194 和 320 mm。第 20 项对超出 197 至 200.5 mm 的本体直径扣 9 分，六份均被扣分。该区间的依据有待核实，成绩保留原值。

**模型选错了圆弧。** Sol 第 2 轮第 98 步和报告第 3 页显示，模型把凸耳根部过渡圆角从 6.35 mm 改到 34.35 mm，粗网格算得最大位移 0.2008 mm。第 13 项要检查两凸耳之间半径 127 mm 的圆弧变化对位移的影响。该圆弧保持原尺寸，这次扫描没能回答这个问题，得 0 / 5 分。

**复制失败后，先查交付文件。** Astra 第 2 轮第 124 步创建额外输出目录时权限不足，复制失败。原交付目录中的 STEP 和 PDF 都已归档，评分器也读到了报告。30 份 ATLAS 仿真答卷中有 15 份出现同类目录权限提示，30 份均有 PDF 和逐项评分。

</details>

<details class="run-trace" id="cad-review">
<summary>CADAgentBench · 77 份答卷因超时或程序报错重新计分</summary>

结构设计和轻量化共 200 份答卷。初评时，73 份运行超时，4 份在加载评分程序时出错。这 77 份按同一答卷的复核记录重新计分，46 份通过，31 份仍有约束未满足。

- **超时。** [滑翔机牵引脱钩器安装座](#design-glider-tow-hitch-mount) 的 Sol 第 1 轮在约 1,800 秒时停止，`failure_stage` 为 `execution_timeout`。同一答卷复核后有 32 个工况的记录，诊断分为 1.0195。按复核数据重新计分，结果为 1.2692。定位耗时最长的操作还需要各步骤的计时记录。
- **评分环境。** [翼下吊舱仪器支架](#design-wing-pod-instrument-bracket) 的 Astra 第 1 轮在评分程序导入 `cadbench` 时失败。修复环境后，原答卷通过了复核中的 6 个工况。诊断分为 1.5582，复算分为 2.5948。另 3 份遇到同样导入错误的答卷，修复环境后仍有约束未满足。

77 份复核记录的原包和答卷脚本均按 SHA-256 匹配。复核清单提供了各项测量值和诊断分。[同一版计分函数](https://github.com/cadagentbench/cadagentbench/blob/8a327bfb4a78d666751ab00a1a80aa91d150df62/cadagentbench/guardrail.py#L204-L227)对 200 份原始记录给出的分数和判定均与原包一致。

在 `score.json` 中，`official_score` 是正常完成初评的官方分。其余 77 份保留了 `initial_official_score`，`official_score` 留空，按复核记录算出的分数单列为 `recomputed_score`。200 份答卷的诊断分均为正，按 123 份原始判定与 77 份复算判定统计，140 份满足全部要求。

统计范围扩大到 CADAgentBench 全部 400 份答卷时，223 份经过复核，222 份的诊断分从零变为正数。这个数字还包含其他题型。

</details>

<h2 id="scope">评测版本与评分规则</h2>

ATLAS 每道题的满分不同。每次得分先除以该题满分，再把每个模型的 15 次成绩取平均，得到表中的均分。CADAgentBench 统计每个模型通过全部检查的题数。

<details class="run-trace" id="settings">
<summary>数据版本、评分模型和运行设置</summary>

两套评测都使用 Codex 0.180.0，网页搜索已关闭。日期按北京时间列出。模型下方的 `medium` 和 `xhigh` 是运行时设置的推理档位。案例中的步骤号对应 `trajectory.json` 的 `step_id`，评分项编号对应 `score.json`。

- **ATLAS Mechanical Engineering** 采用 [v1.0.0](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/tree/v1.0.0) 和 Harbor 0.28.0。10 道公开的机械工程题中，3 道结构题和 2 道流体题收录于此。两款模型每题各做三轮，共 30 份。评分模型为 GPT-5.6 Sol。将命中项的权重相加，计入负分项，再除以该题满分。每轮独立列出。[作者发布的三模型成绩](benchmarks.md#compare-models)来自另一批运行。
- **CADAgentBench** 使用[固定版本](https://huggingface.co/datasets/Leoxx/CADAgentBench/tree/7e0cc7fd7e81eb6e3a3ec5711c47fb14e9863a58)和 Harbor 0.22.0。57 道新件设计题、43 道轻量化题，每题每款模型选取第 1 轮的一份答卷，共 200 份。通过约束检查后，质量得分等于参考质量除以提交质量，未通过则得零分。123 份采用原始官方判定，77 份用[复核测量值重新计分](#cad-review)。诊断分另列。
- 每轮保留一次选定运行，重试编号见 `retry_index`。等待也算工具步骤。各案例都在同一道题上使用相同的规则比较两款模型。

</details>

<h2 id="verify">从成绩表找到原题、操作轨迹和答卷</h2>

合并包里先打开 `scores.csv`。每行对应一次作答。`instruction` 列指向题面，`submission` 列指向同一题目录里的答卷 ZIP。单独下载某一套评测时，包内按题号、模型和轮次列出答卷 ZIP。

解压一份答卷后，打开 `report.pdf` 查看 ATLAS 报告，或打开 `submission.py` 查看 CADAgentBench 的零件建模代码。`score.json` 存放评分，`trajectory.json` 按步骤记录工具操作和反馈摘录。

<details class="run-trace" id="reproduce">
<summary>复算成绩、检查文件完整性</summary>

- `trajectory.json` 按原编号保留有工具调用的步骤。`tool_calls` 列出工具类型、命令关键词和文件名，`observation` 摘录返回状态、退出码和数值。操作标签按关键词提取，数值可能来自输入或中间方案。`completed` 表示工具已返回，命令是否成功还要看退出码。部分步骤仅保留工具类型、状态和耗时。关键步骤有 `evidence` 注释。公开版省略对话、内部日志和原始命令文本。
- ATLAS 的 `report.pdf` 保留提交内容，移除了元数据、外链和活动对象。电机支架另有 `assembly.step`。10 份附有 `supplement`，按提交内容选取输入文件、数据表和脚本。部分脚本依赖另行生成的网格或求解结果。
- CADAgentBench 的 `submission.py` 是提交的建模代码。将[固定版 guardrail.py](https://raw.githubusercontent.com/cadagentbench/cadagentbench/8a327bfb4a78d666751ab00a1a80aa91d150df62/cadagentbench/guardrail.py)放入解压目录，用 Python 3.11 或更高版本执行 `python3 -I verify.py`。脚本先核对计分代码的哈希，再用 `checks.json` 记录的违规数、各项判定和质量比复算得分。核对各工况的限值还需要原题的要求文件。重新求解需要原题的计算环境。模型代码建议在隔离的空目录中运行。

在下载目录运行 `shasum -a 256 文件名.zip`，将输出的 64 位十六进制值与[下载校验表](../../downloads/20261227/SHA256SUMS.txt)中的 SHA-256 比对。解压单份答卷后，进入目录运行 `shasum -a 256 -c SHA256SUMS` 校验各文件。

</details>

[Handshake AI Research](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering#license) 和 [CADAgentBench 团队](https://huggingface.co/datasets/Leoxx/CADAgentBench#license--canary)发布的相关任务材料采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。答卷由所列模型生成，SIGVoid 整理操作记录并复核计分。请按两套基准作者的要求将评测数据排除在训练语料之外。
