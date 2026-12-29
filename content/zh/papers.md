[吉利车身减重研究](#pick-geely)把模型预测与整车仿真逐点对照。两个侧碰测点的侵入量变化方向都与预测相反。[WingBench](#pick-wingbench) 中，两种搜索方法推荐的有效机翼方案平均升阻比相近。每种方法各运行 10 轮，固定候选集时有 4 轮给出有效方案，根据仿真反馈更新候选集时有 10 轮。

<h2 id="reading">10 篇重点论文</h2>

<details class="paper-pick" id="pick-geely">
<summary><b>吉利车身减重</b> · 两个侧碰测点的侵入量变化与预测方向相反</summary>
<p>浙江大学与吉利的研究中，侧碰第 4 个测点的原始侵入量为 38.7 mm。优化模型预测降到 37.6 mm，整车仿真复核得到 39.1 mm，比原方案多 0.4 mm。</p>
<p>第 1 个测点的变化也与预测相反。原方案为 58.0 mm，模型预测增至 58.4 mm，仿真验证降至 57.0 mm。按图 4 找到测点，再把表 4 的优化值和验证值分别减去基础值，比较两次计算的符号。</p>
<p><a href="https://doi.org/10.3969/j.issn.1674-8484.2025.01.003">图 4 与表 4</a> · <a href="cases.md#geely">正碰结果对照</a></p>
</details>

<details class="paper-pick" id="pick-crashdefnet">
<summary><b>CrashDefNet</b> · 受力曲线更平滑，节点穿入刚性柱更深</summary>
<p>作者用 14 组撞柱仿真比较两种模型预测的受力曲线。论文用受力相对其 10 ms 滑动均值的均方根偏差来衡量波动。仿真参考值为 3.1 kN，CDN-B135 预测为 4.7 kN，用连续 4 个时间步训练的 CDN-B135-RT 预测为 2.4 kN。</p>
<p>对每组仿真，作者还检查了模型预测的节点位置。按每组中节点穿入刚性柱的最大深度取平均，CDN-B135 为 5.1 mm，CDN-B135-RT 为 7.2 mm。测试使用训练中已有的几何，考查的是工况的新组合。</p>
<p><a href="https://arxiv.org/html/2612.18233v1#S5.T6">表 6</a> · <a href="https://huggingface.co/datasets/stofe94/OpenRadioss-BumperBeam-DoE135/tree/main/RAW_DATA/TEST">14 组测试数据</a> · <a href="https://github.com/stofe94/crash-def-net/tree/main/examples/bumper_beam_doe">训练与预测配置</a></p>
</details>

<details class="paper-pick" id="pick-transonic-wing">
<summary><b>跨声速机翼</b> · 新翼形上的表面压力与翼盒失效指标预测</summary>
<p>作者用 10 个随机种子分别训练模型，再在同分布测试集上比较结果。预测翼盒失效指标分布时，自编码器的决定系数 R² 中位数为 0.8339，本征正交分解模型为 0.7641。</p>
<p>换成训练范围外的翼形，模型仍能捕捉局部压力特征，翼盒失效指标的预测却出现明显偏差。图 9 展示了第一个新翼形。作者对 3 个新算例只做了图形对照。</p>
<p><a href="https://arxiv.org/html/2610.36442v1#S5.F9">图 9</a> · <a href="wing.md#wingbox">查看翼盒应力</a> · <a href="https://github.com/ComputationalDesignLab/transonic-wing-aerostruct-data/blob/main/runscript_struct_auto_nirom.py">自编码器脚本</a> · <a href="https://github.com/ComputationalDesignLab/transonic-wing-aerostruct-data/blob/main/runscript_struct_pod_nirom.py">本征正交分解脚本</a></p>
</details>

<details class="paper-pick" id="pick-pfem">
<summary><b>PFEM</b> · 位移初值对牛顿迭代次数的影响</summary>
<p>在 150 个超弹性 Cook 膜算例中，几何、材料和边界条件同时变化。相对误差达到 10⁻³ 时，从零位移开始平均需要 8.38 次牛顿迭代，从神经算子预测的位移开始需要 1.55 次。</p>
<p>表 1 的 PFEM 耗时 0.122 秒只计入模型预测。比较总耗时时，还要计入后续有限元求解。复算时查找位移相对误差 <code>rel_err</code> 首次达到 10⁻³ 的迭代步。脚本参数 <code>--tol</code> 控制的是残差范数。</p>
<p><a href="https://arxiv.org/html/2601.03086v3#S5.T1">表 1</a> · <a href="https://arxiv.org/html/2601.03086v3#S5.F18">图 18</a> · <a href="https://github.com/yizheng-wang/PFEM/blob/08e1d5668728bf44f1a923481e957f08b8bf8164/practical_problems/Hyper_cook/cook_PINO_transolver_finetune.py">两种初值的对照脚本</a></p>
</details>

<details class="paper-pick" id="pick-cadagentbench">
<summary><b>CADAgentBench</b> · 98 件通过公开工况的设计中，70 件通过预留工况</summary>
<p>GPT-6.1 Sol 提交的 100 件设计中，98 件通过了公开工况。评分器对同一批设计增加预留工况后，70 件通过。按表 8 复算，最终失败的 30 件中，有 28 件通过了全部公开检查。</p>
<p>作者共设置 310 组预留工况，主要把载荷增加 10%，或改变方向和作用位置。复核时应按每件设计是否通过全部工况计数。</p>
<p><a href="https://arxiv.org/html/2612.06015v1#A4.T8">表 8</a> · <a href="https://arxiv.org/html/2612.06015v1#A2.SS3">预留载荷规则</a> · <a href="https://github.com/cadagentbench/cadagentbench">题目与评分程序</a></p>
</details>

<details class="paper-pick" id="pick-drivaerrim">
<summary><b>DrivAerRim</b> · 4 种湍流模型都高估了前轮导流板的减阻效果</summary>
<p>同济大学与查尔姆斯理工大学用沃尔沃风洞试验核对 4 种湍流模型。封闭轮辋后，RKE 和 LagEB 都预测整车阻力系数下降约 0.006，与实测接近。</p>
<p>加装前轮导流板时，实测降幅为 0.007。4 种模型都高估了降幅，RKE 最接近实测值，约为 0.010，LagEB 约为 0.014。图 11 的验证车采用详细底板，公开的 904 个算例采用光滑底板。</p>
<p><a href="https://arxiv.org/html/2611.08842v1#Sx2.F1">底板构型</a> · <a href="https://arxiv.org/html/2611.08842v1#Sx5.F10">两组改形</a> · <a href="https://arxiv.org/html/2611.08842v1#Sx5.F11">图 11 风洞对照</a></p>
</details>

<details class="paper-pick" id="pick-carbench">
<summary><b>CarBench</b> · 1,154 个车身外形的表面压力预测对比</summary>
<p>作者对 1,154 个车身外形逐一计算表面压力预测的相对 L2 误差。使用原作者发布的权重时，AB-UPT 在 88.6% 的外形上的误差低于 TransolverLarge。两种模型在全部测试外形上的平均误差相差 0.0099。</p>
<p>作者按车身类型分层，保留两种模型对同一车辆的配对结果，重复抽样 10,000 次。差值的 95% 置信区间为 0.0082 至 0.0115，只反映单次训练后测试样本变化的影响。</p>
<p><a href="https://arxiv.org/html/2512.07847v2#Sx2.T1">表 1</a> · <a href="https://arxiv.org/html/2512.07847v2#Sx2.SSx7">配对统计方法</a> · <a href="https://github.com/Mohamedelrefaie/CarBench">评测代码与权重说明</a></p>
</details>

<details class="paper-pick" id="pick-crm">
<summary><b>NASA CRM</b> · 测点配准和模型校正对翼面压力预测精度的影响</summary>
<p>研究团队把风洞压敏漆数据映射到计算网格，再训练模型修正预测。马赫数为 0.85、迎角为 1.5° 时，单靠配准就让插值结果的 R² 提高 0.106。模型校正又提高了 0.094。</p>
<p>迎角改为 3°，两步的增量分别为 0.101 和 0.196。用表 2 后一列的 R² 减去前一列即可复算。两组测试都在同一构型上留出迎角，检验迎角插值。</p>
<p><a href="https://arxiv.org/html/2609.04267v1#S3.T2">表 2</a> · <a href="https://arxiv.org/html/2609.04267v1#A1.F4">图 4 配准流程</a> · <a href="https://huggingface.co/datasets/luminary-shift/WING">预训练仿真数据</a></p>
</details>

<details class="paper-pick" id="pick-wingbench">
<summary><b>WingBench</b> · 固定候选机翼时搜索成功率为 40%，按仿真结果更新候选机翼时为 100%</summary>
<p>目标升力系数为 0.41 时，每轮搜索可查询 32 次计算流体力学（CFD）结果。CMA-ES 从固定的候选机翼中选择方案时，10 轮搜索有 4 轮给出有效推荐。这 4 个方案的平均升阻比约为 33.22。</p>
<p>根据 CFD 结果更新候选机翼时，10 轮都有有效推荐。这 10 个方案的平均升阻比为 33.04。</p>
<p>在原始记录中筛选 <code>task=nominal</code>、<code>checkpoint=32</code>，按方法统计成功次数，再对成功行的 <code>ld</code> 求平均。</p>
<p><a href="https://arxiv.org/html/2611.28418v2#S6.F3">图 3</a> · <a href="https://github.com/davidxia3/wingbench/blob/main/data/recommendations.csv">逐轮推荐记录</a></p>
</details>

<details class="paper-pick" id="pick-cfd-forge">
<summary><b>CFD Forge</b> · 平均阻力漂移 0.075%，侧向力振幅仍在增长</summary>
<p>立方体绕流计算的最后一个检查窗口内，平均阻力系数为 1.412，漂移低于 2% 的限值。把窗口分为两半，后半段侧向力绝对值的均值是前半段的 2.10 倍，超过 1.25 的限值。</p>
<p>作者事后检查这次独立计算，将流动判为仍在发展。复算时选取 59.98 &lt; t ≤ 79.98 的 500 个点。以无量纲时间 69.98 为界，将该时刻归入后段。对 <code>fz</code> 取绝对值，再分段求均值。</p>
<p><a href="https://arxiv.org/html/2610.14104v1#S5.F8">图 8</a> · <a href="https://github.com/aakashoza31/physics-constrained-cfd-agent/blob/main/cases/cube/drifting_wake/reference/force_history.json">力的时间历程</a> · <a href="https://github.com/aakashoza31/physics-constrained-cfd-agent/blob/main/evidence/cube/drifting_wake/evidence/stationarity.json">判定记录</a></p>
</details>

## 汽车结构与碰撞

- [车身板厚与轻量化](https://doi.org/10.3969/j.issn.1674-8484.2025.01.003 "基于神经网络代理模型的车身多学科轻量化优化设计")（2025） — 浙江大学与吉利用神经网络筛选板厚，再用整车仿真复核。表 4 中，车身减轻 7.5 kg，正碰侵入量比原方案少 1.9 mm，比优化时预测的多 1.6 mm。[原方案、预测与复算](cases.md#geely)
- [侧气帘展开形状](https://doi.org/10.3969/j.issn.1674-8484.2026.03.003 "基于机器学习的汽车侧气帘性能预测方法")（2026） — 奥托立夫上海团队用仿真数据分别预测充气体积和展开轮廓。看展开图时，把预测区域与参考区域叠加。测试集中，93.3% 的样本交并比大于 0.8。
- [CrashDefNet](https://arxiv.org/abs/2612.18233 "CrashDefNet: Autoregressive Crash Prediction on Finite Element Meshes with Contact and Material State in the Loop")（2026 年 12 月，预印本） — 防撞梁撞柱时，模型每隔 2 ms 预测一次变形和应力。表 5 中，等效应力的均方根误差从单步预测的 26.1 MPa 增至连续预测全程的 99.9 MPa。[135 组仿真](data.md#openradioss-doe135) · [模型代码](https://github.com/stofe94/crash-def-net) · [碰撞回放](benchmarks.md#crashdefnet)
- [Crashtral](https://arxiv.org/abs/2612.04257 "Crashtral: A Foundation Model for Full-Vehicle Crash Simulation")（2026 年 12 月，预印本） — 用 10 个 Pickup 3 训练算例，微调后的测试集位移相对 L2 误差为 5.3%，同架构从头训练为 11.4%。微调 M 版模型时，每批有一半样本来自预训练用过的 8 款车型。[图 11 与微调设置](https://arxiv.org/html/2612.04257v1#S5.F11) · [权重发布计划](models.md#crashtral)
- [CarCrashNet](https://arxiv.org/abs/2605.07098 "CarCrashNet: A Large-Scale Dataset and Hierarchical Neural Solver for Data-Driven Structural Crash Simulation")（2026） — 从防撞梁撞柱到三款车型的整车碰撞，模型分部件预测变形。在 Yaris 算例中，作者用碰撞试验和 LS-DYNA 结果检查 OpenRadioss 的计算。 [成绩与数据发布状态](https://github.com/Mohamedelrefaie/CarCrashNet)
- [整车侧柱碰撞](https://arxiv.org/abs/2605.11784 "Crash Assessment via Mesh-Based Graph Neural Networks and Physics-Aware Attention")（2026） — 车辆侧面撞柱后，乘员舱还剩多少空间？在 25 个整车测试样本上，表现最好的混合模型按时间平均的均方根误差为 3.20 mm。论文还用侧视图检查局部变形。
- [GeoPT](https://arxiv.org/abs/2602.20399 "GeoPT: Scaling Physics Simulation via Lifted Geometric Pre-Training")（2026） — 固定车身几何，改变碰撞角度。模型预测每个单元在整个碰撞过程中达到的最大二维 von Mises 等效应力。图 19 给出了 26.93° 工况的应力分布。 [碰撞数据](https://huggingface.co/datasets/GeoPT/Downstream_Physics_Simulation/tree/main/Car_Crash)

## 航空航天结构与强度试验

- [翼面结构强度试验的数据驱动虚实融合方法](https://www.sciopen.com/article/10.7527/S1000-6893.2026.33068 "翼面结构强度试验的数据驱动虚实融合方法")（《航空学报》2026 年第 16 期） — 成飞民机与南京航空航天大学先用仿真训练模型，再用测点偏差修正翼盒响应。测试集决定系数 R² 约为 0.97。单看翼盒危险区域，作者报告的预测误差小于 10%。
- [面向飞机多钉铆接结构轻量化设计的 CGAN 快速优化方法](https://www.sciopen.com/article/10.7527/S1000-6893.2026.33252 "面向飞机多钉铆接结构轻量化设计的CGAN快速优化方法")（《航空学报》2026 年第 20 期） — 上海交通大学等单位用拉伸试验校准有限元模型，把各铆钉分担的载荷、剪切破坏和制造约束纳入设计。在论文的拉伸工况下，满足强度要求的方案减重至少 5%。文中的 300 ms 是生成方案的耗时。
- [火箭贮箱极限承载](https://doi.org/10.21656/1000-0887.450210 "模型数据混合驱动的火箭贮箱结构极限承载数字孪生技术")（2025） — 北京强度环境研究所从有限元模型提取与试验测点对应的结果，结合历次强度试验数据，训练长短期记忆网络预测贮箱的极限承载能力。
- [跨声速机翼的翼盒失效指标](https://arxiv.org/abs/2610.36442 "High-Fidelity Aerostructural Dataset of Transonic Wings in Cruise Conditions")（2026） — 在巡航工况下预测铝合金翼盒的失效指标分布。模型用不同随机种子训练 10 次。在同分布测试集上，自编码器与本征正交分解模型的归一化均方根误差中位数分别为 0.1138 和 0.1189。按[附录 C](https://arxiv.org/html/2610.36442v1#A3.E1)，先用各网格点的真值极差归一化该点跨样本的误差，再对网格点取平均。另有 3 个分布外样本供看图比较。[图 9 的新翼形](https://arxiv.org/html/2610.36442v1#S5.F9) · [训练和评估代码](https://github.com/ComputationalDesignLab/transonic-wing-aerostruct-data) · [配对算例](data.md#跨声速机翼)
- [DeepJEB++](https://arxiv.org/abs/2606.12994 "DeepJEB++: Foundation Model-Driven Large-Scale 3D Engineering Dataset via 2D Latent Space Augmentation")（2026） — 作者从发动机支架图像生成新几何，自动定位安装面和吊耳，再计算位移与应力。检查生成样本时，可先看安装接口识别和网格筛选环节。 [支架数据与修订记录](https://huggingface.co/datasets/KAIST-SmartDesignLab/DeepJEB-PP)

## 材料本构与板料成形

- [非弹性材料的加载与卸载](https://arxiv.org/abs/2605.16837 "Learning inelastic constitutive models from stress-strain data under hard thermodynamic constraints")（2026） — 从应力与应变记录中学习材料规律。模型在结构上保证能量平衡和非负耗散。测试时换一组加载路径，检查模型能否重现材料随加载历史变化的响应。
- [PANO / CANO](https://arxiv.org/abs/2607.15049 "Neural operators solve inverse problems for constitutive model discovery")（2026） — 给出全场位移和合反力，反推出描述超弹性材料的应变能密度函数。论文用仿真样本训练神经算子，并研究位移测量噪声对识别的影响。
- [RDDAC](https://link.springer.com/article/10.1007/s12666-026-03870-5 "Statistical Analysis of Simulation-to-Reality Deviation in Deep Drawing with a Benchmark Dataset")（2026） — 同一类板料拉深工况反复试验，零件形状会有多大差别？研究者把 18 类工况下的 9,000 次实测与有限元结果对照，分析成形几何对预测偏差的影响。 [仿真与试件配对](https://rddac.readthedocs.io/en/latest/dataset/#relationship-to-ddacs) · [试验数据](https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/DARUS-5589)

## 有限元建模、求解与校验

- [CADAgentBench](https://arxiv.org/abs/2612.06015 "CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows")（2026） — 智能体按载荷和安装接口设计零件，也可以给已有零件减重。设计时能反复调用求解器。提交后，独立评分器再用预留载荷检查结构。 [题目与评分程序](https://github.com/cadagentbench/cadagentbench)
- [PFEM](https://arxiv.org/abs/2601.03086 "Pretrain Finite Element Method: A Pretraining and Warm-start Framework for PDEs via Physics-Informed Neural Operators")（2026） — 神经算子给出位移初值，有限元求解器继续迭代。在带孔板上，用相同网格、载荷和停止条件比较零初值与预测初值，再用非线性 Cook 膜算例检查牛顿迭代。[数据生成和训练代码](models.md#pfem)
- [FEM-Bench v2](https://arxiv.org/abs/2611.21176 "Scientific Coding with Large Language Models: Evidence from Finite Element Analysis")（2026） — 作者分别评估模型编写的有限元程序是否正确，以及模型生成的测试能否检出程序错误。17 道题涉及非线性、加载历史和结构动力学。 [评测框架](https://github.com/erfanhamdi/FEM-Bench-v2)
- [CADWorld](https://arxiv.org/abs/2609.16251 "CADWorld: Computer-Use Benchmark for Long-Horizon Computer-Aided Design")（2026） — 智能体通过 FreeCAD 界面完成有限元分析。以 200 N 受力题为例，评分器同时检查保存的工程对象和导出的数值，能定位建模与结果导出两个环节的问题。 [200 N 受力题](https://github.com/Zdong104/CADWORLD/blob/main/evaluation_examples/examples/fem/freecad-fem-001.json)
- [VFEAgent](https://arxiv.org/abs/2605.28978 "VFEAgent: A Multimodal Agent Framework for End-to-End Automated Finite Element Analysis")（2026） — 输入结构图和文字条件。系统先把节点、连接关系、材料、支承和载荷写成结构化记录，再生成仿真脚本。审查时可以逐项核对力的方向和作用位置。

## 汽车风阻预测与局部改形

- [UniDrag](https://proceedings.mlr.press/v306/liu26cn.html "UniDrag: Unified Multi-Field Prediction and Robust Shape Optimization for Vehicle Aerodynamics")（ICML 2026） — 模型沿车长给出阻力累积曲线，同时预测车身压力和周围流场。工程师可以定位阻力增长较快的位置，改变局部曲面，再用计算流体力学（CFD）复核候选方案。
- [DrivAerRim](https://arxiv.org/abs/2611.08842 "DrivAerRim: A large-scale full-vehicle CFD dataset for wheel rim aerodynamics")（2026 年 11 月，预印本） — 固定整车，只换轮辋，能否用局部阻力筛选整车方案？同济大学和查尔姆斯理工大学公开 904 组整车仿真。图 11 另用风洞试验检查导流板和轮辋封闭对阻力的影响。[改变门槛，比较两份名单](screen.md#rims)
- [AeroAgent](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_AeroAgent_A_Vision-Physics-Decision_Framework_for_Aerodynamic_Vehicle_Design_CVPR_2026_paper.pdf "AeroAgent: A Vision-Physics-Decision Framework for Aerodynamic Vehicle Design")（CVPR 2026） — 论文用同一辆车演示怎样依次修改车轮附近、车尾和车头。每次保留可编辑的三维外形，对比修改前后的压力分布和风阻系数。宁波东方理工大学另介绍了与十沣科技、智己汽车的合作。 [团队介绍](https://www.eitech.edu.cn/2026/0416/c126a5648/page.htm)
- [DragSolver](https://proceedings.mlr.press/v267/liu25c.html "DragSolver: A Multi-Scale Transformer for Real-World Automotive Drag Coefficient Estimation")（ICML 2025） — 面对网格疏密各异的车身模型，算法同时提取整车轮廓和局部几何。除风阻系数外，模型还估计预测的不确定性，便于挑选需要优先复算的车型。
- [CarBench](https://arxiv.org/abs/2512.07847 "CarBench: A Comprehensive Benchmark for Neural Surrogates on High-Fidelity 3D Car Aerodynamics")（Communications Engineering 2026） — 11 种模型在同一批车辆上预测表面压力。表 2 把整类车身留作测试，训练样本量也随之变化。同一测试车型下，可对照 Transolver 和 Transolver++ 的压力预测误差。[期刊版](https://www.nature.com/articles/s44172-026-00805-2) · [评测代码和权重](https://github.com/Mohamedelrefaie/CarBench) · [跨车型结果](benchmarks.md#carbench)
- [DrivAerStar](https://arxiv.org/abs/2510.16857 "DrivAerStar: An Industrial-Grade CFD Dataset for Vehicle Aerodynamic Optimization")（NeurIPS 2025） — 改变车身外形时，发动机舱和冷却气流也会影响整车阻力。作者以三种车尾为基础，用 20 个参数生成 12,000 个算例。表 2 可查基准构型的风洞对照。[会议论文](https://neurips.cc/virtual/2025/loc/san-diego/poster/121752) · [数据与模型](data.md#drivaerstar)
- [GeoReplay](https://arxiv.org/abs/2611.24843 "Measuring and Improving Transfer of Neural Surrogates for Vehicle Aerodynamics")（2026） — 在 DrivAerML 上预训练的 5 个模型分别迁移到 4 套数据。作者同时检查新车型的预测误差和原测试集的精度，研究微调时保留哪些旧算例能减少精度损失。

## 赛车近地气动与翼型相互作用

- [Ground-Wing](https://arxiv.org/abs/2611.04571 "Ground-Wing: A Parametric 3D Wing-in-Ground-Effect Dataset for Benchmarking Neural Surrogate Models")（2026） — 赛车翼面离地高度变化时，压力分布和下压力如何变化？作者把预测的表面压力与壁面剪切应力积分，检查 6 个模型能否判断两次改形之间的气动力变化方向。 [算例和评分脚本](https://huggingface.co/datasets/andreacenzato/Ground-Wing)
- [TandemFoilSet](https://proceedings.iclr.cc/paper_files/paper/2026/hash/05594d9f540969fb2031b89925d377be-Abstract-Conference.html "TandemFoilSet: Datasets for Flow Field Prediction of Tandem-Airfoil Through the Reuse of Single Airfoils")（ICLR 2026） — 前翼改变了后翼的来流。作者将单翼型流场用于串列翼型预测。论文汇总 8,104 次 CFD 仿真，其中 4,152 次为串列翼型。 [原始算例与提取脚本](https://github.com/weixian001/TandemFoilSet--ICLR2026)

## 飞机风洞试验与机翼设计

- [CHN-T1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13893747/ "Aerodynamic Data for Validation: The CHN-T1 Large Aircraft Standard Model Dataset")（Scientific Data 2026） — 中国空气动力研究与发展中心在欧洲跨声速风洞测量中国大型飞机标准模型，马赫数覆盖 0.20 至 0.90。配套算例用同一批风洞数据做了两种比较。一种比较迎角在 1.9° 至 2.1° 范围内的平均阻力系数，另一种用插值求出升力系数为 0.50 时的阻力系数。[风洞数据](https://doi.org/10.5281/zenodo.21422698) · [固定 CL 复算](wing.md#fixed-cl)
- [NASA CRM](https://arxiv.org/abs/2609.04267 "A Data Fusion Framework for Grounding Aerospace Surrogate Model via Experimental Wind-Tunnel Observations")（2026，预印本） — 用 2,300 组 CFD 仿真训练代理模型，再用风洞压敏漆数据校正。在同一构型下，马赫数 0.70、0.85 各留出迎角 1.5° 和 3°，共 4 组工况，考查迎角插值。以马赫数 0.85、迎角 3° 为例，表面压力系数的 R² 在直接插值、配准后插值、模型校正三种方法下分别为 0.655、0.756、0.952。[表 2 与图 3](https://arxiv.org/html/2609.04267v1#S3.T2) · [数值算例](https://huggingface.co/datasets/luminary-shift/WING)
- [SuperWing](https://arxiv.org/abs/2512.14397 "SuperWing: a comprehensive transonic wing dataset for data-driven aerodynamic design")（Scientific Data 2026） — 清华大学团队分别改变机翼外形和来流条件。读者可以检查同一机翼在多个工况下的压力分布，再看模型迁移到 DLR-F6 和 NASA 通用研究模型机翼时的误差。 [几何与流场](https://huggingface.co/datasets/yunplus/SuperWing)
- [AeroTransformer](https://arxiv.org/abs/2604.18062 "Towards a Foundation-Model Paradigm for Aerodynamic Prediction in Three-dimensional Design")（2026） — 先用 SuperWing 的多种机翼训练，再用 NASA 通用研究模型的局部改形数据微调。论文比较不同样本量下的预测结果，可用来判断增加训练样本后误差还能下降多少。 [模型和训练代码](https://github.com/tum-pbs/AeroTransformer)
- [WingBench](https://arxiv.org/abs/2611.28418 "WingBench: Benchmarking How AI Agents Search for Better Designs")（2026） — 智能体先用代理模型筛选机翼，再挑选少量方案做 CFD 计算。项目页可逐步回放一次含 32 次 CFD 查询的设计过程，查看每版机翼的形状、升阻比和求解状态。 [设计过程回放](https://davidxia3.github.io/wingbench/)
- [HiLiftAeroML](https://arxiv.org/abs/2605.19565 "HiLiftAeroML: A High-Fidelity Computational Fluid Dynamics Dataset for High-Lift Aircraft Aerodynamics")（2026） — 研究团队用风洞测量复核着陆构型的整体载荷和截面压力，再用不同迎角的仿真评测流场预测。大迎角下，可检查模型能否预测分离区的变化。 [流场与载荷](https://huggingface.co/datasets/nvidia/HiLiftAeroML)
- [OptiWing3D](https://arxiv.org/abs/2512.12867 "OptiWing3D: A Diverse Dataset of Optimized Wing Designs")（2025） — 论文给出 776 个机翼设计。多数三维机翼有相同工况下优化的二维翼型可供配对。沿翼展对照截面形状，作者观察到翼尖附近的差异最大。

## 流场预测与训练数据选择

- [AeroZoo](https://arxiv.org/abs/2611.17152 "AeroZoo: A Benchmark of Well-Posed Flow Problems for Foundation Models of Aerodynamics")（2026） — 车身几何和参考来流速度相同，改变计算域和边界条件，受力会怎样变？研究团队把边界网格和给定值一并输入模型，分别比较流场内部与边界上的预测。 [数据及输入规范](https://huggingface.co/datasets/nvidia/AeroZoo)
- [ISLA](https://arxiv.org/abs/2611.17141 "ISLA: A Coordinate-Free, Measure-Weighted Transformer for Boundary-Driven PDEs")（2026） — 旋转整个流动问题，或用更多三角形划分同一边界，模型的预测会变多少？作者用距离、相对角度和面元面积表示几何与边界信息，在 AeroZoo 上比较速度和压力误差。
- [CANTO](https://arxiv.org/abs/2609.36806 "CANTO: CAD-Native Transformer Operators for AI-Aided Engineering")（2026） — 模型直接读取 CAD 曲面的控制点、节点矢量和权重，预测表面和空间流场。作者在 AhmedML 上约束体积与升力，调整外形后再用 CFD 复核阻力。
- [Transolver-3](https://arxiv.org/abs/2602.04940 "Transolver-3: Scaling Up Transformer Solvers to Industrial-Scale Geometries")（2026） — 论文研究怎样把汽车和飞机的高分辨率网格送入模型。训练时随机选取部分网格，预测时缓存中间结果。作者报告处理的网格超过 1.6 亿个单元。 [训练和预测代码](https://github.com/thuml/Transolver-3)
- [多精度训练](https://arxiv.org/abs/2610.17221 "Compute-optimal data scaling for neural surrogates via multi-fidelity training")（NeurIPS 2026） — 给定生成数据的算力预算，粗网格和细网格各算多少次？作者在六类偏微分方程问题上比较训练数据的组合。配套翼型数据提供同一工况的 11 档网格。 [翼型数据](https://huggingface.co/datasets/psetinek/multi-fidelity-airfoil)

## 流体求解器与 OpenFOAM 智能体

- [CAE-Bench](https://arxiv.org/abs/2611.21273 "CAE-Bench: Benchmarking AI Agents for Reusable CAE Solver Development")（2026） — 流体力学分项要求智能体为每道题编写一个求解器。评分程序改变几何、黏度或入口条件，再检查同一份程序给出的速度、压力等结果。 [RC7 题包和评分程序](https://github.com/AXeonV/CAE-Bench)
- [EasyFoam](https://arxiv.org/abs/2611.14525 "EasyFoam: Skill-Oriented OpenFOAM Agents with Evidence-Driven Evolution")（2026） — 智能体根据求解日志和物理量检查结果定位错误，再修改对应的建模或计算步骤。作者另设 ExtFoamBench，逐题记录执行、数值质量和目标物理量三项检查。
- [CFD Forge](https://arxiv.org/abs/2610.14104 "CFD Forge: A Physics-Constrained Agentic Framework for Autonomous CFD")（2026） — 作者回看一组立方体绕流结果，平均阻力已经稳定，侧向力振幅仍在增长。论文用这个例子说明怎样选择监测量，并把验收规则写进程序。 [代码与检测规则](https://github.com/aakashoza31/physics-constrained-cfd-agent)
- [CFDLLMBench](https://openreview.net/forum?id=kTcH1MnkjY "CFDLLMBench: A Benchmark Suite for Evaluating Large Language Models in Computational Fluid Dynamics")（DMLR 2026） — 论文分别考查数值方法知识、求解程序编写和完整 OpenFOAM 算例。2026 年 10 月更新的 V2 提供障碍物绕流对比图，能直接检查网格中障碍物的形状与位置。 [V2 结果和流场图](https://nithinsomu.github.io/cfdllmbench_v2/)
- [ChatCFD](https://arxiv.org/abs/2506.02019 "ChatCFD: An LLM-Driven Agent for End-to-End CFD Automation with Structured Knowledge and Reasoning")（2025） — 作者选取 205 个教程算例，另构造 110 个变体，检查边界条件、初始值和求解设置。可对照同一算例在条件改变前后的配置文件，定位设置错误。
