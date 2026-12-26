通用模型接入工程软件后，可以修改几何、划分网格、运行求解器。代理模型从已有的仿真数据中学习，直接预测新工况下的应力、位移或压力。两个可在本地训练的例子分别用[方管壁厚和压板速度预测峰值力](training.md)，用[车身外形参数预测风阻](screen.md#surrogate)。

## 通用模型怎样使用仿真软件？

- [OpenAI Astra](https://openai.com/index/mazda-openai-automotive-design-astra/) — 马自达用 Astra 改进吸能盒和车头面板。在碰撞项目中，Astra 用 Siemens NX 修改吸能盒，用 HyperMesh 划分网格，再根据仿真中的折叠形态调整设计。在气动项目中，Astra 用 OpenFOAM 比较车头面板。马自达用 STAR-CCM+ 复算整车，发现车尾新增的阻力超过了车头减少的阻力。[两项设计的复核过程](mazda.md)

- [DeepSeek-V4-Flash](https://arxiv.org/html/2611.14525v1) — EasyFoam 团队用同一款语言模型和 OpenFOAM Foundation v13，比较四套智能体编写和检查算例的能力。如果题目要求计算流量，智能体要运行求解器并提取流量。评分程序再将计算值与参考值比较。[EasyFoam 的检查记录](agents.md#easyfoam) · [ExtFoamBench 分项成绩](benchmarks.md#extfoambench)

## 碰撞预测的预训练权重

- [GeoPT](https://huggingface.co/GeoPT/GeoPT_Pretrained_Models) — 微调碰撞模型时，先下载 `GeoPT_8layers.pt`。碰撞示例固定车辆几何，改变撞击角度，预测每个单元在碰撞期间的最大等效应力。微调脚本默认读取 100 个训练样本和 30 个测试样本。[公开数据集](data.md#geopt-car-crash)的两个目录分别有 97 和 34 个 VTK 文件。运行前，按各目录中能与撞击角度配对的文件数设置训练和测试样本量。 [预训练权重](https://huggingface.co/GeoPT/GeoPT_Pretrained_Models/tree/main) · [碰撞微调脚本](https://github.com/Physics-Scaling/GeoPT/blob/main/scripts/finetune/GeoPT_crash.sh)

- [GMP-Net](https://huggingface.co/thuerey-group/GMP) — 作者提供预训练权重和两种碰撞预测的微调配置。一种从初始几何与碰撞参数预测末态位移和应力，另一种逐步预测 12 个时间步。登录 Hugging Face 并同意访问条款后，可以查看 SHIFT-Crash 的 100 例样本。样本许可为 CC BY-NC 4.0。 [模型与训练配置](https://github.com/tum-pbs/GMP) · [100 例样本](https://huggingface.co/datasets/luminary-shift/SHIFT-Crash-sample)

## 汽车外气动的预测模型

- [DoMINO DrivAerML](https://huggingface.co/nvidia/domino_drivaerml) — 预测车身表面压力和壁面剪切应力，选 `domino_drivaerml_surface_checkpoint`。预测车后尾流的速度、压力和湍流黏度，选 `domino_drivaerml_volume_checkpoint`。按对应目录的 `config.yaml` 和 `global_stats.json` 配置模型与归一化参数。 [两套权重](https://huggingface.co/nvidia/domino_drivaerml/tree/main) · [PhysicsNeMo 示例](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/domino)

- [CarBench](https://github.com/Mohamedelrefaie/CarBench) — `checkpoints/` 提供 10 种模型的权重，可在同一批车身上比较表面压力预测。用 `MANIFEST.json` 对照论文中的成绩。`abupt` 对应补充表 6，正文表 1 的 `AB-UPT*` 使用原作者的另一份权重。 [权重与结果对照](https://github.com/Mohamedelrefaie/CarBench/tree/main/checkpoints) · [两套权重的预测误差](benchmarks.md#carbench)

## 二维翼型与三维机翼

- [NeuralFoil](https://github.com/peterdsharpe/NeuralFoil) — 在 Python 中比较二维翼型时，调用 `get_aero_from_dat_file`，传入翼型坐标文件、迎角和雷诺数。输出包括升力系数 `CL`、阻力系数 `CD` 和力矩系数 `CM`。`analysis_confidence` 表示模型对预测结果的置信程度。置信度低的工况可优先复算。要计算预测误差，还需同一翼型在相同工况下的参考值。 [随包权重](https://github.com/peterdsharpe/NeuralFoil/tree/main/neuralfoil/models) · [从翼型到机翼](wing.md)

- [AeroTransformer](https://huggingface.co/thuerey-group/AeroTransformer) — `ATsurf_S`、`ATsurf_M` 和 `ATsurf_L` 各含一套预测跨声速机翼表面流场的权重与模型配置。作者用 SuperWing 预训练，再用 NASA 通用研究模型机翼的局部改形样本微调。比较预测与仿真结果时，可分别核对翼面各处的压力和积分得到的整翼升阻力系数。 [权重目录](https://huggingface.co/thuerey-group/AeroTransformer/tree/main) · [训练与后处理](https://github.com/tum-pbs/AeroTransformer)

## 结构求解代码与模型预览

- [PFEM](https://github.com/yizheng-wang/PFEM) — 带孔板示例提供数据生成和训练代码。算例改变孔形、材料和边界载荷。用模型预测的位移作为有限元求解的初值，再从零位移开始求解一次。对照两次的迭代次数和最终位移，判断初值的作用。 [带孔板数据生成脚本](https://github.com/yizheng-wang/PFEM/blob/main/data/elasticity/data_generate_E_nu_boundary.py)

- [Crashtral](https://mistral.ai/news/mistral-crash-dynamics/) — 这款整车正面碰撞模型以有限元网格为输入，预测节点位移、等效应力和塑性应变。Mistral 在 2026 年 12 月发布的说明中，计划于 2027 年 1 月公开权重。现有论文比较了换车型和细化网格后的预测误差。 [发布说明](https://docs.mistral.ai/resources/release-notes/2026-12-03-mistral-crash-dynamics-crashtral-early-preview) · [论文](https://arxiv.org/abs/2612.04257)
