<h2 id="downloads">下载两套 CAE 评测的轨迹与答卷</h2>

<div data-release></div>

<h2 id="research">AI × CAE 论文精选</h2>

**结构力学**

- [吉利车身轻量化](papers.md#pick-geely)　车身减重 7.5 kg 后，两个侧碰测点的变形量都朝着模型预测的相反方向变化。原文给出了改版前、模型预测和整车仿真三组数值。
- [CrashDefNet](papers.md#pick-crashdefnet)　用连续多帧训练后，模型预测的碰撞力曲线更平滑。检查每一帧的几何位置，能看到防撞梁穿入刚性柱的误差反而增大了。
- [PFEM](papers.md#pick-pfem)　让神经网络先估计位移，再由有限元求解器迭代。在 150 个超弹性算例中，达到指定精度平均需要的迭代次数从 8.38 次降至 1.55 次。

**流体力学与空气动力学**

- [UniDrag](https://proceedings.mlr.press/v306/liu26cn.html)　除了整车风阻，模型还预测沿车长逐段累积的阻力、表面压力和周围流场。三种结果可以用来查找阻力增加的位置。
- [CarBench](papers.md#pick-carbench)　用同一批 1,154 个车身外形比较两款模型。在 88.6% 的外形上，AB-UPT 预测表面压力的相对误差更小。
- [NASA CRM](papers.md#pick-crm)　研究团队先把风洞测点与机翼网格对齐，再用模型修正翼面压力。论文分别测出了这两步给预测精度带来的变化。
- [WingBench](papers.md#pick-wingbench)　智能体每轮只能计算有限个机翼方案。根据上次仿真结果调整下一批设计后，10 轮搜索中找到有效方案的轮数从 4 轮增至 10 轮。

[查看 10 篇重点论文与实验依据](papers.md#reading) · [全部论文](papers.md)

<h2 id="quick-links">全站导航</h2>

| 主题 | 快速入口 |
| --- | --- |
| 仿真入门 | [仿真流程](guide.md) · [输入和输出文件](guide.md#node) · [从仿真到训练样本](guide.md#handoff) |
| 研究与评测 | [论文](papers.md) · [评测基准与代表题](benchmarks.md) · [原题与成绩](runs.md#questions) · [模型失分案例](runs.md#analysis) |
| 数据与模型 | [数据集对比](data.md#compare) · [划分训练集和测试集](data-procurement.md) · [模型权重](models.md) · [智能体与插件](agents.md) |
| 动手实验 | [训练模型预测方管压溃力](training.md) · [筛选低风阻车身](screen.md) · [用 Harbor 给仿真题评分](harbor.md) |
| 工业应用 | [中国工业案例](cases.md) · [工程博客](blog.md) · [马自达与 OpenAI](mazda.md) |
| 社区 | [加入微信群](about.md#wechat-group) · [贡献资料](about.md#collaborate) |
