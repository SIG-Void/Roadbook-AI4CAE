重跑仿真时，先核对几何、材料、边界条件和求解设置。训练预测模型时，按工况编号匹配输入和结果。例如，预测方管的压溃力，需要把每根方管的壁厚、压板速度和对应的峰值力放在同一行。[筛选样本并划分训练集和测试集](data-procurement.md) · [用方管数据训练压溃力预测模型](training.md)

<h2 id="compare">数据集对比</h2>

## 汽车吸能与碰撞

- [AA6061-T6 方管压溃](https://data.mendeley.com/datasets/995pmsk2b2/3 "Finite element dataset of axially crushed AA6061-T6 square tubes with physics-informed neural surrogate training code")（2026，v3） — 方管预测示例从 `p366_48_all.csv` 选出 48 组工况。其中 24 组用于训练，另 24 组按插值、速度外推和壁厚外推分成三个测试集，每个测试集 8 组。另有 4 条记录用于比较网格。作者提供的 `data/fe_inputs.zip` 包含重跑 OpenRadioss 所需的输入文件。要[核对 48 个峰值](training.md)，可直接读取该压缩包内的冲量记录。CC BY 4.0。
- [GeoPT · Car-Crash](https://huggingface.co/datasets/GeoPT/Downstream_Physics_Simulation/tree/main/Car_Crash "GeoPT: Scaling Physics Simulation via Lifted Geometric Pre-Training")（2026） — 每个 VTK 文件保存碰撞期间各单元的峰值等效应力。论文按 100 例训练、30 例测试报告成绩。公开版的 `train` 和 `test` 目录分别有 97 和 34 个 VTK 文件，对应的两份 JSON 分别列出 120 和 40 个工况。两个目录都有 `sim_000`。在 `simulations_info_train.json` 中，它的撞击角度为 −45°，在 `simulations_info_test.json` 中约为 3.38°。配对时先选训练集或测试集，再按编号把角度和应力对应起来。 [论文表格](https://arxiv.org/html/2602.20399v2) · [核对文件版本](https://huggingface.co/datasets/GeoPT/Downstream_Physics_Simulation/tree/01d8d735affe62ee111f449bab98a8bace5d0703/Car_Crash)
- [SHIFT-Crash](https://huggingface.co/datasets/luminary-shift/SHIFT-Crash "SHIFT-Crash")（2026） — 基于 2010 款 Toyota Yaris 的 5,000 多次正面碰撞仿真。每隔 10 ms 记录一次，覆盖 120 ms。`params.json` 记录前纵梁的材料参数，`merged_surfaces.vtp` 保存位移和应力。下载需申请，数据卡标注 CC BY-NC 4.0，仅限非商业用途。
- [OpenRadioss DoE135](https://huggingface.co/datasets/stofe94/OpenRadioss-BumperBeam-DoE135 "OpenRadioss Bumper Beam DoE (135 runs)")（2026） — 135 组防撞梁撞柱仿真。训练、验证、测试各 108、13、14 组。每组可以单独下载。在 `RAW_DATA/TEST/run4.zip` 中，`run4.json` 列出撞击位置、板厚和初速度，`d3plot` 保存 0 至 100 ms 的 51 帧结果。数据采用 CC BY-NC 4.0 许可。[对照 CrashDefNet 的预测](benchmarks.md#crashdefnet)
- [CarCrashNet](https://github.com/Mohamedelrefaie/CarCrashNet "CarCrashNet: A Large-Scale Dataset and Hierarchical Neural Solver for Data-Driven Structural Crash Simulation")（2026，待发布） — 作者列出 14,742 次防撞梁撞柱仿真和 825 次整车碰撞仿真。仓库提供工况说明和模型成绩，完整数据及读取工具计划在同行评审结束后发布。 [评测方法](benchmarks.md#carcrashnet)

## 发动机支架与机翼

- [DeepJEB](https://huggingface.co/datasets/KAIST-SmartDesignLab/DeepJEB "DeepJEB: 3D Deep Learning-based Synthetic Jet Engine Bracket Dataset")（2026 年镜像） — 2,138 个合成发动机支架，每件有 4 个静力工况和模态分析。`Scalar.tar.gz`（约 0.5 MB）中的标签可按支架编号与 STEP 几何、OptiStruct 输入文件和节点结果匹配。各类文件可分开下载。ODC-By 1.0。 [文件清单](https://huggingface.co/datasets/KAIST-SmartDesignLab/DeepJEB/tree/main)
- [DeepJEB++](https://huggingface.co/datasets/KAIST-SmartDesignLab/DeepJEB-PP "DeepJEB++: Foundation Model-Driven Large-Scale 3D Engineering Dataset via 2D Latent Space Augmentation")（2026） — 15,360 个生成的支架，含表面网格、边界条件、位移和应力。扭转载荷的定义随版本变化。v1.1 把扭矩轴由 Y 改为 Z，并增加 `tor_maxvm` 标签。已有 v1.0 数据可按补丁说明更新。ODC-By 1.0。 [扭转载荷修订](https://huggingface.co/datasets/KAIST-SmartDesignLab/DeepJEB-PP/blob/main/PATCH_README.txt)
- [跨声速机翼](https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset "High-Fidelity Aerostructural Dataset of Transonic Wings in Cruise Conditions")（2026） — 2,471 个常规样本和 3 个分布外样本。样本 `0001` 的 `parameters.json` 记录飞行条件。同一工况下，`surface_solution.vtu` 给出翼面压力，`structural_solution.vtk` 给出翼盒的位移和应力。CC BY 4.0。 [样本 0001](https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset/tree/main/dataset/0001)

## 板料成形的仿真与实测

- [DDACS](https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/DARUS-4801 "Deep Drawing and Cutting Simulations (DDACS) Dataset")（2025 首发，v3） — 32,466 次 LS-DYNA 仿真，记录 DP600 双相钢板拉深、切边及卸载回弹。完整数据约 640 GB。查看单次仿真时，用 `python3 -m pip install 'ddacs~=3.0'` 安装对应版本的读取工具。运行 `ddacs download --small -y` 下载约 22 MB 的样本包，核对工艺参数、应变和零件形状。CC BY 4.0。 [读取工具](https://github.com/BaumSebastian/DDACS) · [数据说明](https://ddacs.readthedocs.io/en/latest/dataset/)
- [RDDAC](https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi:10.18419/DARUS-5589 "Real Deep Drawing and Cutting (RDDAC) Dataset")（2026） — 9,000 次实物试验，含成形力曲线、板厚、油膜厚度和两个工序后的激光扫描点云。`sample.zip` 包含 18 类工况各一例。按几何、压边力和润滑条件，可与 DDACS 的 `rddac.zip` 配对。CC BY 4.0。 [读取工具](https://github.com/BaumSebastian/RDDAC) · [仿真与试验对照](https://rddac.readthedocs.io/en/latest/dataset/#relationship-to-ddacs)

## 整车风阻和赛车翼面

- [DrivAerRim](https://huggingface.co/datasets/BeyondXia1212/DrivAerRim "DrivAerRim: A large-scale full-vehicle CFD dataset for wheel rim aerodynamics")（2026） — 904 款轮辋装在同一辆旅行车上。`NumData` 中的 `Force_Coefficients_Combined.csv` 给出车轮区域和整车的阻力系数。`Cd_Accumulated_Combined.csv` 记录沿车长方向的累积阻力系数。数据采用 CC BY-NC 4.0 许可。[筛选实验与复算脚本](screen.md#rims)
- [DrivAerML](https://huggingface.co/datasets/neashton/drivaerml "DrivAerML: High-Fidelity Computational Fluid Dynamics Dataset for Road-Car External Aerodynamics")（2024） — 研究设计了 500 种三厢车外形，公开划分含 484 个算例。`force_mom_all.csv` 按各车的迎风面积和轴距计算气动力和力矩系数。若要在相同动压下按阻力大小筛选车形，可用 `force_mom_constref_all.csv` 中的 `cd` 列，所有车形都以 2.17 m² 为参考面积。许可为 CC BY-SA 4.0。 [计算设置](https://arxiv.org/abs/2408.11969)
- [DrivAerNet++](https://github.com/Mohamedelrefaie/DrivAerNet "DrivAerNet++: A Large-Scale Multimodal Car Dataset with Computational Fluid Dynamics Simulations and Deep Learning Benchmarks")（2024） — 覆盖溜背车、三厢车和旅行车。可按设计编号配对车身几何、表面压力与阻力系数。作者将数据列为 CC BY-NC 4.0，商业研发和商业工具训练须另行取得授权。代码采用 MIT 许可。 [Harvard Dataverse 下载目录](https://dataverse.harvard.edu/dataverse/DrivAerNet)
- [DrivAerStar](https://github.com/DrivAerStar/DrivAerStar "DrivAerStar: An Industrial-Grade CFD Dataset for Vehicle Aerodynamic Optimization")（NeurIPS 2025） — 12,000 组整车仿真包含发动机舱与冷却系统。`DrivAerStar_Maker` 给出几何处理与仿真流程，`DrivAerStar_Benchmarking` 提供预测基线。Hugging Face 的公开子集标注 CC BY-NC-SA 4.0。[数据子集](https://huggingface.co/datasets/drivaerstar/DrivAerStar-Review) · [模型权重](https://github.com/DrivAerStar/DrivAerStar/blob/main/ckpts.zip)
- [Ground-Wing](https://huggingface.co/datasets/andreacenzato/Ground-Wing "Ground-Wing: A Parametric 3D Wing-in-Ground-Effect Dataset for Benchmarking Neural Surrogate Models")（2026） — 赛车翼面共有 194 种构型、4 档离地高度和 770 次仿真。同一构型可按离地高度配对，比较下压力和阻力。`run_db.csv` 还列出网格收敛试算，复现实验时按 `split_stratified.yaml` 选取算例。 [论文](https://arxiv.org/abs/2611.04571)

## 飞机风洞试验与机翼流场

- [CHN-T1](https://doi.org/10.5281/zenodo.21422698 "Aerodynamic Data for Validation: The CHN-T1 Large Aircraft Standard Model Dataset")（2026） — 中国大型飞机标准模型在欧洲跨声速风洞完成了试验。论文报告 33 条有效气动极曲线，Zenodo 这一版列出 35 个 CSV 文件。要检查测量的重复性，可用[马赫数 0.78 下的两次迎角扫描](wing.md#用-chn-t1-的风洞数据核对工况)。选取雷诺数和迎角接近的记录，比较升力、阻力和俯仰力矩系数。数据许可为 CC BY 4.0。 [风洞试验与数据说明](https://pmc.ncbi.nlm.nih.gov/articles/PMC13893747/)
- [AeroFlowData](https://pmc.ncbi.nlm.nih.gov/articles/PMC12391523/ "High-Reynolds-Number Turbulence Database: AeroFlowData")（Scientific Data 2025） — 西北工业大学等单位汇集了高雷诺数流动的计算和试验数据。民机部分可查 RAE2822 翼型、CRM 翼身组合体和 CHN-T1。以 CHN-T1 为例，迎角 5° 和 6° 两组的马赫数均为 0.70，雷诺数却不同。要单独评估迎角的影响，还需匹配雷诺数。[数据库入口](https://aeroflowdata.nwpu.edu.cn/)
- [国家数值风洞工程 CFD 验证与确认数据库](https://www.nssdc.ac.cn/nssdc_zh/html/task/cfd.html "国家数值风洞工程CFD验证与确认数据库") — 国家空间科学数据中心提供 CHN-T1 低速和亚跨声速标模算例。低速算例编号为 3，亚跨声速算例编号为 72。各算例的文件清单可用于核对几何、网格、求解输入与试验记录。
- [SuperWing](https://huggingface.co/datasets/yunplus/SuperWing "SuperWing: a comprehensive transonic wing dataset for data-driven aerodynamic design")（2026） — 清华大学团队用 4,239 种机翼外形生成 28,856 组跨声速流场。`configs.dat` 记录外形参数，`index.npy` 记录工况与气动系数。评测新机翼时，将同一外形的全部工况分在同一组。许可为 CC BY-SA 4.0。 [论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC13427721/)
- [HiLiftAeroML](https://huggingface.co/datasets/nvidia/HiLiftAeroML "HiLiftAeroML: A High-Fidelity Computational Fluid Dynamics Dataset for High-Lift Aircraft Aerodynamics")（2026） — NASA 通用研究模型的增升构型有 180 个几何变体，每个变体有 10 个迎角。根据 `force_mom_all.csv` 绘制的升力曲线，可选出失速前后的工况，比较表面压力场。许可为 CC BY 4.0。 [训练与测试划分](https://huggingface.co/datasets/nvidia/HiLiftAeroML/blob/main/splits/README.md)
- [TandemFoilSet](https://github.com/weixian001/TandemFoilSet--ICLR2026 "TandemFoilSet: Datasets for Flow Field Prediction of Tandem-Airfoil Through the Reuse of Single Airfoils")（ICLR 2026） — 包含单翼型和串列翼型算例。项目页提供原始 OpenFOAM 算例和处理后的数据入口。巡航算例可比较单翼型与串列翼型的流场。近地起飞算例可分析后翼来流的变化。 [论文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/05594d9f540969fb2031b89925d377be-Abstract-Conference.html)
- [Multi-fidelity Airfoil](https://huggingface.co/datasets/psetinek/multi-fidelity-airfoil "Multi-fidelity Airfoil Dataset")（2026） — 1,627 个二维翼型算例，每个算例使用 11 档网格。按 `metadata.csv` 中的 `sample_id` 匹配同一工况，比较 `00.h5` 和 `10.h5` 的流场与计算成本。数据卡列出的许可为 ODbL。 [多精度训练实验](https://arxiv.org/abs/2610.17221)

## 流场与边界条件

- [AeroZoo](https://huggingface.co/datasets/nvidia/AeroZoo "AeroZoo: A Benchmark of Well-Posed Flow Problems for Foundation Models of Aerodynamics")（2026） — v1.3 共发布 3,816 个样本，含一个独立展示样本。其余 3,815 个样本中，2,816 个满足时间平均稳定条件，供标准评测使用。评测时按 `mean_stable` 筛选样本，并核对边界网格与给定值。数据采用 CC BY 4.0，Zero-to-CAD 零件另适用 Apache 2.0。 [评测协议](https://arxiv.org/abs/2611.17152)
