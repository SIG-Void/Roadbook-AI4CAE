通用模型可以调用工程软件，修改几何、划分网格、运行求解器。代理模型根据已有仿真结果，预测新工况下的应力、位移或压力。想在本地训练一个代理模型，可以从[方管压溃力预测](training.md)开始。

## 通用模型怎样使用仿真软件？

- [OpenAI Astra](https://openai.com/index/mazda-openai-automotive-design-astra/) — **修改吸能盒和车头面板。** 在马自达的碰撞项目中，Astra 用 Siemens NX 修改吸能盒，用 HyperMesh 划分网格，再根据仿真中的折叠形态调整设计。在气动项目中，Astra 用 OpenFOAM 比较车头面板。马自达用 STAR-CCM+ 复算整车，发现车尾新增的阻力超过了车头减少的阻力。[两项设计的复核过程](mazda.md)

- [DeepSeek-V4-Flash](https://arxiv.org/html/2611.14525v1) — **编写和检查 OpenFOAM 算例。** EasyFoam 团队让四套智能体使用同一款语言模型和 OpenFOAM Foundation v13。如果题目要求计算流量，智能体要运行求解器并提取流量。评分程序再将计算值与参考值比较。[EasyFoam 的检查记录](agents.md#easyfoam) · [ExtFoamBench 分项成绩](benchmarks.md#extfoambench)

## 碰撞预测的预训练权重

- [GeoPT](https://huggingface.co/GeoPT/GeoPT_Pretrained_Models) — **微调后预测碰撞峰值应力。** 下载 `GeoPT_8layers.pt`。碰撞示例固定车辆几何，改变撞击角度，预测每个单元在碰撞期间的最大等效应力。微调脚本默认使用 100 个训练样本和 30 个测试样本。运行前请按[数据集里的实际文件](data.md#geopt-car-crash)核对划分。 [预训练权重](https://huggingface.co/GeoPT/GeoPT_Pretrained_Models/tree/main) · [碰撞微调脚本](https://github.com/Physics-Scaling/GeoPT/blob/main/scripts/finetune/GeoPT_crash.sh)

- [GMP-Net](https://huggingface.co/thuerey-group/GMP) — **比较碰撞末态和变形过程。** 作者提供预训练权重和两种微调配置。一种从初始几何与碰撞参数预测末态位移和应力，另一种逐步预测 12 个时间步。登录 Hugging Face 并同意访问条款后，可以查看 SHIFT-Crash 的 100 例样本。样本许可为 CC BY-NC 4.0。 [模型与训练配置](https://github.com/tum-pbs/GMP) · [100 例样本](https://huggingface.co/datasets/luminary-shift/SHIFT-Crash-sample)

## 汽车外气动的预测模型

- [DoMINO DrivAerML](https://huggingface.co/nvidia/domino_drivaerml) — **按预测位置下载权重。** 要看车尾表面压力和壁面剪切应力，选 `domino_drivaerml_surface_checkpoint`。要看车后尾流的速度、压力和湍流黏度，选 `domino_drivaerml_volume_checkpoint`。按对应目录的 `config.yaml` 和 `global_stats.json` 配置模型与归一化参数。 [两套权重](https://huggingface.co/nvidia/domino_drivaerml/tree/main) · [PhysicsNeMo 示例](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/domino)

- [CarBench](https://github.com/Mohamedelrefaie/CarBench) — **用同一批车身比较表面压力预测。** `checkpoints/` 提供 10 种模型的权重。用 `MANIFEST.json` 对照论文中的成绩。`abupt` 对应补充表 6，正文表 1 的 `AB-UPT*` 使用原作者的另一份权重。 [权重与结果对照](https://github.com/Mohamedelrefaie/CarBench/tree/main/checkpoints) · [两套权重的预测误差](benchmarks.md#carbench)

## 二维翼型与三维机翼

- [NeuralFoil](https://github.com/peterdsharpe/NeuralFoil) — **用 Python 比较二维翼型。** 调用 `get_aero_from_dat_file`，传入翼型坐标文件、迎角和雷诺数。输出包括升力系数 `CL`、阻力系数 `CD` 和力矩系数 `CM`。`analysis_confidence` 可帮助筛选需要复算的工况。要量化误差，请与相同工况的参考结果比较。 [随包权重](https://github.com/peterdsharpe/NeuralFoil/tree/main/neuralfoil/models) · [从翼型到机翼](wing.md)

- [AeroTransformer](https://huggingface.co/thuerey-group/AeroTransformer) — **预测跨声速机翼表面流场。** `ATsurf_S`、`ATsurf_M` 和 `ATsurf_L` 各含权重与模型配置。作者用 SuperWing 预训练，再用 NASA 通用研究模型机翼的局部改形样本微调。可对照表面压力分布与积分得到的升阻力系数。 [权重目录](https://huggingface.co/thuerey-group/AeroTransformer/tree/main) · [训练与后处理](https://github.com/tum-pbs/AeroTransformer)

## 结构求解代码与模型预览

- [PFEM](https://github.com/yizheng-wang/PFEM) — **提供数据生成和训练代码。** 带孔板示例改变孔形、材料和边界载荷。用模型预测的位移作为有限元求解的初值，再从零位移开始求解一次。对照两次的迭代次数和最终位移，判断初值的作用。 [带孔板数据生成脚本](https://github.com/yizheng-wang/PFEM/blob/main/data/elasticity/data_generate_E_nu_boundary.py)

- [Crashtral](https://mistral.ai/news/mistral-crash-dynamics/) — **整车正面碰撞模型预览。** 输入有限元网格，预测节点位移、等效应力和塑性应变。Mistral 在 2026 年 12 月发布的说明中，计划于 2027 年 1 月公开权重。现有论文比较了换车型和细化网格后的预测误差。 [发布说明](https://docs.mistral.ai/resources/release-notes/2026-12-03-mistral-crash-dynamics-crashtral-early-preview) · [论文](https://arxiv.org/abs/2612.04257)
