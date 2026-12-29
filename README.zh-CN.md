<h1 align="center"><img src="assets/cae-mark.svg" width="38" height="38" alt=""> Roadbook AI4CAE</h1>

车身减重后，正碰时的侵入量和加速度怎样变化？机翼换了外形，哪些飞行条件下的阻力会降低？SIGVoid 从中国汽车和航空航天工业的设计问题出发，整理 AI 在结构力学、流体力学中的研究和应用。

<p align="center"><a href="README.md">English</a> · <strong>中文</strong> &nbsp; | &nbsp; <a href="https://sig-void.github.io/Roadbook-AI4CAE/zh/">访问中文网站 ↗</a></p>

[评测基准](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/benchmarks/) · [评测轨迹与答卷下载](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/benchmarks/runs/) · [论文精选](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/papers/) · [数据集](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/datasets/) · [模型权重](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/models/) · [智能体与插件](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/agents/) · [中国工业案例](https://sig-void.github.io/Roadbook-AI4CAE/zh/design/cases/)

<p align="center"><a href="https://sig-void.github.io/Roadbook-AI4CAE/zh/guide/#teams"><img src="assets/cae-workflow-zh.svg" width="690" alt="机翼的承力结构、表面网格和绕翼流线示意"></a></p>

## 哪些任务能交给 AI？

| 工程问题 | 评测 | 打开什么文件复核 |
| --- | --- | --- |
| 发射载荷下，望远镜结构怎样响应？ | [ATLAS Mechanical Engineering](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/benchmarks/#atlas) | 对照任务附件中的工况与评分细则，核对约束、载荷和分析结果。 |
| 轻型飞机的前轮叉能减轻多少？ | [CADAgentBench](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/benchmarks/#cadagentbench) | 从载荷表和限值表开始，比较质量与各工况下的应力和挠度。 |
| 自动生成的 OpenFOAM 算例能复现尾流吗？ | [CFDLLMBench V2](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/benchmarks/#foambench) | 检查障碍物、边界条件与最终流场误差。 |
| 能用单轴试验预测新的加载曲线吗？ | [Terminal-Bench Science](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/benchmarks/#constitutive) | 同时核对材料机制判断和应力曲线。 |

## 下载算例并复算

从仓库根目录执行下表中的命令。铝杆拉伸和风阻筛选使用 Python 3.9 或更高版本。风阻筛选还需要 NumPy，脚本会重新生成 `predictions.csv`。

| 算例 | 命令 | 可以核对的结果 |
| --- | --- | --- |
| [铝杆拉伸](https://sig-void.github.io/Roadbook-AI4CAE/assets/examples/bar.zip) | `python3 assets/examples/bar/solve.py` | [追踪节点 11](https://sig-void.github.io/Roadbook-AI4CAE/zh/guide/#node)，核对 0.10 mm 伸长量和 70 MPa 应力。 |
| [整车风阻筛选](https://sig-void.github.io/Roadbook-AI4CAE/assets/examples/drag-screen.zip) | `python3 assets/examples/drag-screen/train.py` | 用 400 个车形训练。对照[50 个测试车形的误差和入选顺序](https://sig-void.github.io/Roadbook-AI4CAE/zh/blog/drag-screening/)。 |
| [WingBench A065](https://sig-void.github.io/Roadbook-AI4CAE/assets/examples/wingbench.zip) | `python3 assets/examples/wingbench/replay.py` | 从 32 次查询中复算 26 个得分，检查其余 6 次的状态。 |
| [CHN-T1 风洞](https://sig-void.github.io/Roadbook-AI4CAE/assets/examples/chn-t1.zip) | `python3 assets/examples/chn-t1/polar.py` | 在相近迎角下比较三次扫描的升阻比。 |
| [赛车气动平衡](https://sig-void.github.io/Roadbook-AI4CAE/assets/examples/racing.zip) | `python3 assets/examples/racing/balance.py` | 用车队公布的整车 CLA 和前轴占比计算两轴的等效 CLA。 |
| [吸能盒压溃](https://sig-void.github.io/Roadbook-AI4CAE/assets/harbor/crash-peak.zip) | `python3 assets/harbor/crash-peak/solution/peak.py` | 复算两种壁厚下前 6 ms 的峰值力及对应时刻。 |
| [方管压溃力预测](https://sig-void.github.io/Roadbook-AI4CAE/assets/examples/tubes.zip) | `python3 assets/examples/tubes/fit.py` | 用 24 组工况训练，比较插值和外推误差。 |

[Harbor 题面](assets/harbor/crash-peak/instruction.md) · [容器评分方法](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/harbor-examples/) · [训练集和测试集怎样划分](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/training/) · [检查原始数据](https://sig-void.github.io/Roadbook-AI4CAE/zh/research/datasets/procurement/)

## 从设计修改到试验复核

- [吉利车身和商飞机身壁板](https://sig-void.github.io/Roadbook-AI4CAE/zh/design/cases/)分别展示如何用仿真核对预测、用试验核对仿真。
- [马自达与 OpenAI](https://sig-void.github.io/Roadbook-AI4CAE/zh/blog/mazda-openai/)追踪车头改形对整车阻力的影响。
- [赛车尾翼](https://sig-void.github.io/Roadbook-AI4CAE/zh/guide/#teams)说明怎样将气动载荷传给结构工程师，核对支架的变形和间隙。

## 贡献与合作

欢迎提交附有原始出处的论文、评测和工程算例。请注明可以用哪份文件、在哪个工况下复核结果。[参与研究与评测](https://sig-void.github.io/Roadbook-AI4CAE/zh/about/)

[字体许可](assets/fonts/)随仓库提供。各算例的 README 列出数据来源与加工方法。使用原始资料时请查阅相应来源的许可。
