[吉利](cases.md#geely)用神经网络筛选车身板厚，[商飞](cases.md#comac)用压缩试验验证壁板的屈曲载荷。<br><span class="quick-examples">[仿真文件入门](guide.md) · [风阻筛选实验](screen.md) · [车架碰撞](workflow.md#impact) · [翼型流场](wing.md#airfoil) · [翼盒应力](wing.md#wingbox) · [预测误差](training.md#comparison)</span>

<h2 id="downloads"><a href="runs.md">230 份模型答卷与操作轨迹</a></h2>

[望远镜随火箭向上加速](runs.md#launch)时，支脚承受的载荷该按 4g 还是 5g 算？[航电托架](runs.md#tray)多了 0.3 g，为什么加工检查反而通过了？可按题目、模型和轮次查看操作记录，下载报告、建模代码和评分明细。

[ATLAS · 5 道仿真题](runs.md#atlas-meche-launch-structural-response)　[CADAgentBench · 100 道结构题](runs.md#design-avionics-tray-mount)

<details class="run-trace"><summary>工程算例与复算脚本（7 个下载包）</summary>
<div class="trace-downloads">
<section>
<h3><a href="crush.md">汽车结构 · 吸能盒压溃</a></h3>
<ul>
<li><a href="../../assets/harbor/crash-peak.zip" download>时间历程、参考程序与 Harbor 评分器 ↓</a></li>
<li><a href="../../assets/examples/tubes.zip" download>48 组工况、训练脚本与测试结果 ↓</a></li>
</ul>
</section>
<section>
<h3><a href="wing.md">空气动力学 · 机翼与赛车</a></h3>
<ul>
<li><a href="../../assets/examples/wingbench.zip" download>WingBench A065 查询记录与评分结果 ↓</a></li>
<li><a href="../../assets/examples/chn-t1.zip" download>CHN-T1 原始风洞数据与计算脚本 ↓</a></li>
<li><a href="../../assets/examples/racing.zip" download>赛车气动数据、脚本与结果 ↓</a></li>
</ul>
</section>
<section>
<h3><a href="guide.md#node">结构力学 · 铝杆拉伸</a></h3>
<ul><li><a href="../../assets/examples/bar.zip" download>输入文件、求解结果与网格导出脚本 ↓</a></li></ul>
</section>
<section>
<h3><a href="screen.md#budget">汽车气动 · 风阻筛选</a></h3>
<ul><li><a href="../../assets/examples/drag-screen.zip" download>DrivAerML 数据表、训练脚本与预测结果 ↓</a></li></ul>
</section>
</div>
</details>

## AI × CAE 评测精选

[ATLAS Mechanical Engineering](benchmarks.md#score-launch) 中，Handshake 公布的 Claude Fable 5.2 作答漏计了重力，四个支脚的合反力比评分目标低 557.2 N。[CADAgentBench](benchmarks.md#score-fork) 的前轮叉题还要反转侧向力、互换两个轴孔的竖向载荷，再校核同一件设计。

[CFDLLMBench V2](benchmarks.md#score-wake) 对比了两次双正方柱绕流仿真。2025 年的解答用满了 5,000 个网格单元，却遗漏了两根方柱。V2 示例用 2,475 个单元保留了两根方柱和下游尾流。

[Terminal-Bench Science](benchmarks.md#score-bracket) 的支架减重题要求四件支架全部达标。一次提交中，四件都通过了强度检查，两件超重，整题得零分。

[查看 13 道工程题和评分依据 →](benchmarks.md)

## AI × CAE 论文精选

- [车身板厚与轻量化](https://doi.org/10.3969/j.issn.1674-8484.2025.01.003)（2025）吉利团队用神经网络筛选板厚组合。相较原方案，车身减轻 7.5 kg。正碰复算中，制动踏板处的前围板最大侵入量减少 1.9 mm，B 柱下端加速度峰值增加 2.0 g。[对照原方案、预测与复算](cases.md#geely)
- [CrashDefNet](https://arxiv.org/html/2612.18233v1#S5.T5)（2026 年 12 月，预印本）从初始形状连续预测防撞梁撞柱的 50 个时间步。14 组测试中，第 50 步的节点位置均方根误差为 18.6 mm。[回放撞击过程，核对受力峰值](benchmarks.md#crashdefnet)
- [UniDrag](https://proceedings.mlr.press/v306/liu26cn.html)（ICML 2026）预测沿车长的累积阻力、车身表面压力和周围流场，便于定位阻力增加的部位。另一项研究 [DrivAerRim](rims.md) 比较了同一辆旅行车换装 904 款轮辋时的车轮区域阻力和整车阻力。
- [WingBench](https://arxiv.org/abs/2611.28418)（2026）给智能体有限的气动计算次数。智能体要选择哪些机翼送去求解，在三个马赫数下检查升阻比。[评测方法](benchmarks.md#wingbench)

[查看全部论文 →](papers.md)

## 从哪里开始

| 工程任务 | 方法 | 算例与工具 |
| --- | --- | --- |
| 核对节点位移 | [输入、网格与物理场](guide.md#mesh) | [同一节点在四份文件中的记录](guide.md#node) |
| 用代理模型筛选车身方案 | [风阻预测误差](screen.md#error) | [对比两种方法的入选方案](screen.md#budget) |
| 换装尾翼，计算气动力和支架变形 | [CAE 仿真流程](workflow.md) | [比较两辆赛车的气动平衡](race.md) |
| 验收智能体提交的仿真结果 | [OpenFOAM 的三项验收](benchmarks.md#extfoambench) | [检查求解设置和交付文件](design-review.md) |
| 为代理模型选择训练数据 | [公开数据集](data.md)与[模型权重](models.md) | [用 CPU 训练一个方管模型](training.md) |
| 评测智能体的结构分析能力 | [有限元建模题](benchmarks.md#cadworld) | [用 Harbor 给峰值力计算题评分](harbor.md) |
| 在现有仿真软件中接入 AI | [仿真智能体与插件](agents.md) | [选择对应的软件和文件](tools.md) |

## 阅读路线

<h3 id="车身外形改在哪里">车头改形与整车风阻</h3>

[智己汽车与宁波东方理工大学等](cases.md#im)用预测流场定位阻力来源，再用整车仿真复核入选方案。[马自达与 OpenAI](mazda.md) 修改车头面板后，局部总压亏损降低了 12.8%。车尾新增的阻力超过了车头节省的阻力。

<h3 id="怎样验证一个结构预测">机身壁板的屈曲与破坏</h3>

[商飞的壁板压缩试验](cases.md#comac)中，载荷达到 1,264 kN 时，应变片 B-8 的曲线最先出现拐点，表明局部屈曲开始。继续加载到 1,492 kN，壁板才发生破坏。评估模型预测的初始屈曲载荷时，参照值取 1,264 kN。[核对工况和原始测量记录](data-procurement.md)

## 工程博客

[吸能盒压溃力](crush.md) · [轮辋与整车风阻](rims.md) · [赛车气动平衡](race.md) · [机翼与风洞](wing.md) · [马自达与 OpenAI](mazda.md) · [查看全部工程博客 →](blog.md)

[贡献资料与合作 →](about.md)
