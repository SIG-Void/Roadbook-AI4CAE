车身减重后，正碰侵入量和加速度怎样变化？机翼换了外形，在哪些飞行条件下能减少阻力？Roadbook AI4CAE 从[中国汽车与航空航天工业](cases.md)的工程问题出发，整理 **AI 辅助结构力学与流体力学仿真**的论文、评测、数据集和工具。

<h2 id="downloads">模型作答记录与工程算例下载</h2>

<div class="trace-downloads">
<section>
<h3><a href="crush.md">汽车结构 · 吸能盒压溃</a></h3>
<p>从两份冲量记录算出前 6 ms 内的峰值力。再用 24 组工况训练模型，测试壁厚增大或压板速度提高后的预测误差。</p>
<ul>
<li><a href="../../assets/harbor/crash-peak.zip" download>时间历程、参考程序与 Harbor 评分器 ↓</a></li>
<li><a href="../../assets/examples/tubes.zip" download>48 组工况、训练脚本与测试结果 ↓</a></li>
</ul>
</section>
<section>
<h3><a href="wing.md">空气动力学 · 机翼与赛车</a></h3>
<p>回看 <a href="benchmarks.md#wingbench">WingBench A065</a> 的 32 次机翼设计记录。用两支中国车队公布的前轴占比，计算前后轴各自的等效 CLA。</p>
<ul>
<li><a href="../../assets/examples/wingbench.zip" download>WingBench A065 作答记录与逐次得分 ↓</a></li>
<li><a href="../../assets/examples/chn-t1.zip" download>CHN-T1 原始风洞数据与计算脚本 ↓</a></li>
<li><a href="../../assets/examples/racing.zip" download>赛车气动数据、脚本与结果 ↓</a></li>
</ul>
</section>
</div>

## AI × CAE 评测精选

[ATLAS Mechanical Engineering](benchmarks.md#atlas-meche-wind-tunnel-cfd) 的风洞题要求算出车辆的最低离地间隙。[CADAgentBench](benchmarks.md#design-nose-wheel-fork) 的飞机前轮叉在侧向工况下，两侧轴孔的竖向受力方向相反。想检查求解结果，可以从 [CFDLLMBench V2](benchmarks.md#foambench) 的尾流或 [Terminal-Bench Science](benchmarks.md#inelastic-constitutive-discovery) 的材料曲线入手。

[查看 13 道工程题和评分依据 →](benchmarks.md)

## AI × CAE 论文精选

- [车身板厚与轻量化](https://www.journalase.com/CN/10.3969/j.issn.1674-8484.2025.01.003)（2025）吉利团队用神经网络筛选板厚组合。整车仿真显示，车身减轻 7.5 kg，正碰侵入量减少 1.9 mm，正碰加速度增加 2.0 g。[对照原方案、预测与复算](cases.md#geely)
- [CrashDefNet](https://arxiv.org/html/2612.18233v1#S5.T5)（2026 年 12 月，预印本）从初始形状连续预测防撞梁撞柱的 50 个时间步。14 组测试中，节点位置误差在第 50 步达到 18.6 mm。[回放撞击过程，核对受力峰值](benchmarks.md#crashdefnet)
- [UniDrag](https://proceedings.mlr.press/v306/liu26cn.html)（ICML 2026）把整车阻力沿车长展开。工程师能看到阻力在哪一段增加最快，再结合压力和流场判断该改哪块曲面。[对比 904 款轮辋的局部和整车阻力](rims.md)
- [WingBench](https://arxiv.org/abs/2611.28418)（2026）给智能体有限的气动计算次数。智能体要选择哪些机翼送去求解，在三个马赫数下检查升阻比。[评测方法](benchmarks.md#wingbench)

[查看全部论文 →](papers.md)

## 从哪里开始

| 想解决的问题 | 建议先看 | 可以动手做什么 |
| --- | --- | --- |
| 一辆车换了尾翼，结构和气动工程师各算什么？ | [CAE 仿真流程](workflow.md) | [比较两辆赛车的气动平衡](race.md) |
| 智能体跑完了求解器，结果有多可靠？ | [OpenFOAM 的三项验收](benchmarks.md#extfoambench) | [检查求解设置和交付文件](design-review.md) |
| 想训练代理模型，数据够用吗？ | [公开数据集](data.md)与[模型权重](models.md) | [用 CPU 训练一个方管模型](training.md) |
| 想验证智能体对结构分析的理解 | [有限元建模题](benchmarks.md#cadworld) | [运行 Harbor 示例](harbor.md) |
| 想在现有流程中尝试 AI | [仿真智能体与插件](agents.md) | [选择对应的软件和文件](tools.md) |

## 阅读路线

### 车身外形改在哪里？

[智己汽车与宁波东方理工大学](cases.md#im)用预测流场寻找值得复算的局部区域。[马自达与 OpenAI](mazda.md)改了车头面板后，在车尾发现了新增的阻力。把两项工作放在一起看，可以判断什么时候需要从局部分析转向整车复核。

### 怎样验证一个结构预测？

[商飞的机身壁板试验](cases.md#comac)中，壁板在 1,264 kN 时开始屈曲，在 1,492 kN 时破坏。核对屈曲预测时，用 1,264 kN 作参考。[原始数据质量](data-procurement.md)列出了把计算结果追溯到输入、工况和测量值的方法。

## 工程博客

[吸能盒压溃力](crush.md) · [轮辋与整车风阻](rims.md) · [赛车气动平衡](race.md) · [机翼与风洞](wing.md) · [马自达与 OpenAI](mazda.md) · [查看全部工程博客 →](blog.md)

[贡献资料与合作 →](about.md)
