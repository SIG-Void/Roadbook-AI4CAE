带 ↓ 的权重文件和安装包均可免登录下载。[翼型升阻力示例](#airfoil-example)能直接在 CPU 上运行。[整车碰撞预测](#impact)需要先用碰撞数据微调模型。

<h2 id="wings">二维翼型与三维机翼</h2>

- [NeuralFoil](https://github.com/peterdsharpe/NeuralFoil) · MIT<br>输入翼型名称或轮廓坐标，再给出迎角、雷诺数和马赫数。模型返回这个截面的升力、阻力和力矩系数。Python 安装包自带五套权重。<br>[下载 0.4.9 安装包 · 6.8 MB ↓](https://files.pythonhosted.org/packages/88/a1/2f5666bbfb9e3f4d057ee8db793d1ce413b4bc0619b2065c6ccbdb9fc66f/neuralfoil-0.4.9-py3-none-any.whl)　[单独下载 large 权重 · 1.3 MB ↓](https://raw.githubusercontent.com/peterdsharpe/NeuralFoil/main/neuralfoil/models/nn-large.npz)

<details class="run-trace" id="airfoil-example">
<summary>用 CPU 计算 NACA 2412 翼型的升阻力</summary>
<p>在 Python 3.13 环境中运行 <code>python -m pip install neuralfoil==0.4.9</code>。下面的例子把迎角设为 4°，雷诺数设为 100 万，马赫数设为 0.1。</p>
<pre><code>import neuralfoil as nf
aero = nf.get_aero_from_airfoil(
    "naca2412", alpha=4,
    Re=1_000_000, mach=0.1,
    model_size="large"
)
for key in ("CL", "CD", "CM"):
    print(key, aero[key])</code></pre>
<p>这组输入的预测结果为升力系数 0.71765、阻力系数 0.00704、力矩系数 −0.05659。三个数都对应二维截面。<a href="wing.md">从翼型到机翼</a>介绍展长和翼尖气流如何影响整翼阻力。</p>
</details>

- [AeroTransformer](https://huggingface.co/thuerey-group/AeroTransformer) · MIT<br>输入三维机翼的表面网格、马赫数和迎角，预测跨声速飞行时翼面的压力系数和表面摩擦系数分布。三套权重都叫 `best_model_weights`。下载时配套保存同一目录的 `model_config`。<br>[S · 4.3 MB ↓](https://huggingface.co/thuerey-group/AeroTransformer/resolve/698d70095a00d6f4a25f870e8de0772fc12b68f7/ATsurf_S/best_model_weights?download=true)　[M · 15.2 MB ↓](https://huggingface.co/thuerey-group/AeroTransformer/resolve/698d70095a00d6f4a25f870e8de0772fc12b68f7/ATsurf_M/best_model_weights?download=true)　[L · 58.2 MB ↓](https://huggingface.co/thuerey-group/AeroTransformer/resolve/698d70095a00d6f4a25f870e8de0772fc12b68f7/ATsurf_L/best_model_weights?download=true)　[模型配置](https://huggingface.co/thuerey-group/AeroTransformer/tree/698d70095a00d6f4a25f870e8de0772fc12b68f7) · [代码](https://github.com/tum-pbs/AeroTransformer) · [论文](https://arxiv.org/html/2604.18062v1)

<h2 id="impact">结构应力与整车碰撞</h2>

- [LinearNO · 带孔材料](https://huggingface.co/Efradeca/transolver-linearno-elasticity) · MIT<br>算例固定试样底边，在顶边施加拉力。不同试样的孔洞形状各异。模型读入 972 个点的二维坐标，输出每个点的无量纲等效应力（von Mises）。运行作者的推理示例时，保留仓库中的 `model.py` 和 `stress_operator/` 文件夹。将 `model.safetensors` 与 `config.json` 放在同一目录。<br>[下载权重 · 2.3 MB ↓](https://huggingface.co/Efradeca/transolver-linearno-elasticity/resolve/6c9249b6df49641ceb3641b90c4c3595f05deafb/model.safetensors?download=true)　[配置与推理代码](https://huggingface.co/Efradeca/transolver-linearno-elasticity/tree/6c9249b6df49641ceb3641b90c4c3595f05deafb)

- [GeoPT](https://huggingface.co/GeoPT/GeoPT_Pretrained_Models) · MIT · 需微调<br>[碰撞算例](https://arxiv.org/html/2602.20399v1)固定车身几何，改变撞击角度。[预处理脚本](https://github.com/Physics-Scaling/GeoPT/blob/3e61acfea9dffb18439ce46e1c4dcc66da5a1c2d/data_preprocess/CarCrash_process.py#L172-L194)把各单元的峰值等效应力换算到车身表面的网格点上。微调后，模型预测每个点的应力峰值。将权重保存到 `./checkpoints/GeoPT_8layers.pt`。<br>[下载权重 · 15.6 MB ↓](https://huggingface.co/GeoPT/GeoPT_Pretrained_Models/resolve/45df8bd3d02f9ab36a25d86d0a048e9d72572fd3/GeoPT_8layers.pt?download=true)　[微调脚本](https://github.com/Physics-Scaling/GeoPT/blob/main/scripts/finetune/GeoPT_crash.sh) · [碰撞数据](data.md#geopt-car-crash)

<details class="run-trace" id="crash-split">
<summary>用 GeoPT 公开数据微调时，怎样保留原来的训练集和测试集？</summary>
<p><a href="https://huggingface.co/datasets/GeoPT/Downstream_Physics_Simulation/tree/01d8d735affe62ee111f449bab98a8bace5d0703/Car_Crash">公开数据</a>有 97 个训练样本和 34 个测试样本。按作者的<a href="https://github.com/Physics-Scaling/GeoPT/blob/3e61acfea9dffb18439ce46e1c4dcc66da5a1c2d/data_preprocess/README.md#car-crash">预处理示例</a>把 VTK 转成 NPY 后，训练样本编号为 0–96，测试样本为 97–130。</p>
<p><a href="https://github.com/Physics-Scaling/GeoPT/blob/3e61acfea9dffb18439ce46e1c4dcc66da5a1c2d/data_provider/data_loader.py#L307-L333">数据加载器</a>只读前 130 个样本。<a href="https://github.com/Physics-Scaling/GeoPT/blob/3e61acfea9dffb18439ce46e1c4dcc66da5a1c2d/scripts/finetune/GeoPT_crash.sh#L18-L19">微调脚本</a>用前 100 个训练、后 30 个测试。按这套配置运行，97–99 号会进入训练集，130 号会被跳过。</p>
<p>要沿用公开数据的划分，先确认已生成 131 组 <code>x</code>、<code>y</code> 和 <code>cond</code> 文件。把 <code>Car_Crash.get_loader</code> 中的 <code>range(130)</code> 改成 <code>range(131)</code>，再把微调参数改成 <code>--ntrain 97 --ntest 34</code>。只改微调参数会让训练集和测试集都包含 96 号。</p>
</details>

- [GMP-Net](https://huggingface.co/thuerey-group/GMP) · Apache 2.0 · 需微调<br>输入车辆初始形状和碰撞条件。只关心碰撞结束时的位移和应力，选几何预训练权重。要连续预测 12 个时刻的变化，选瞬态预训练权重。[SHIFT-Crash 的 100 个样本](https://huggingface.co/datasets/luminary-shift/SHIFT-Crash-sample)需要登录并接受数据条款。<br>[几何 · 362.5 MB ↓](https://huggingface.co/thuerey-group/GMP/resolve/8ed8ff8735609002f8346eee0157fc425312e13d/gmpnet/epoch-200.pth?download=true)　[瞬态 · 181.6 MB ↓](https://huggingface.co/thuerey-group/GMP/resolve/8ed8ff8735609002f8346eee0157fc425312e13d/gmpnet_physics/epoch-199-EMA.ckpt?download=true)　[微调代码](https://github.com/tum-pbs/GMP)

<h2 id="vehicle">汽车外形与风阻</h2>

- [CarBench](https://huggingface.co/DeCoDELab/CarBench) · MIT<br>给出同一个车身的表面点云，比较不同模型预测的压力分布。作者在 DrivAerNet++ 的 1,154 个测试车形上报告了相对 L2 误差。Transolver-Large 为 0.1457，Transolver 为 0.1503。这里的压力值是压力除以密度，单位为 m²/s²。<br>[Transolver-Large · 30.4 MB ↓](https://huggingface.co/DeCoDELab/CarBench/resolve/8a09bc9d9c6ad8dcafb7868b856df38e1e7e5a9c/checkpoints/transolver_large.pth?download=true)　[Transolver · 9.9 MB ↓](https://huggingface.co/DeCoDELab/CarBench/resolve/8a09bc9d9c6ad8dcafb7868b856df38e1e7e5a9c/checkpoints/transolver.pth?download=true)　[更多权重](https://huggingface.co/DeCoDELab/CarBench/tree/8a09bc9d9c6ad8dcafb7868b856df38e1e7e5a9c/checkpoints) · [代码](https://github.com/Mohamedelrefaie/CarBench)

以下五款模型都用 DrivAerML 训练，权重采用 [NVIDIA Open Model Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/)。比较车身不同位置的压力和壁面剪切应力，下载**表面**权重。查看车后尾流的速度和压力，下载**流场**权重。

下载 DoMINO、Transolver 或 GeoTransolver 时，请把表面权重和流场权重分开存放。每个模型的两套权重文件同名，归一化参数文件也都叫 `global_stats.json`。请把每套权重和原目录中的参数文件放在一起。

- [DoMINO DrivAerML](https://huggingface.co/nvidia/domino_drivaerml) · 输入车身外形和采样点坐标，预测车身表面和周围空气的流动状态。流场模型还输出湍流黏度。<br>[表面 · 40.4 MB ↓](https://huggingface.co/nvidia/domino_drivaerml/resolve/35b1bf1edafdaa2600d16182825890cd51c07427/domino_drivaerml_surface_checkpoint/DoMINO.0.501.mdlus?download=true)　[流场 · 48.2 MB ↓](https://huggingface.co/nvidia/domino_drivaerml/resolve/35b1bf1edafdaa2600d16182825890cd51c07427/domino_drivaerml_volume_checkpoint/DoMINO.0.501.mdlus?download=true)　[配置](https://huggingface.co/nvidia/domino_drivaerml/tree/35b1bf1edafdaa2600d16182825890cd51c07427) · [代码](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/domino)

- [Transolver](https://huggingface.co/nvidia/transolver_drivaerml) · 输入网格点坐标和几何特征。两套权重分别预测车身表面和车外空间的物理量。<br>[表面 · 39.2 MB ↓](https://huggingface.co/nvidia/transolver_drivaerml/resolve/96477aeb86d24c26ccf0797bca1b3851268017d0/transolver_drivaerml_surface_checkpoint/Transolver.0.501.mdlus?download=true)　[流场 · 39.2 MB ↓](https://huggingface.co/nvidia/transolver_drivaerml/resolve/96477aeb86d24c26ccf0797bca1b3851268017d0/transolver_drivaerml_volume_checkpoint/Transolver.0.501.mdlus?download=true)　[配置](https://huggingface.co/nvidia/transolver_drivaerml/tree/96477aeb86d24c26ccf0797bca1b3851268017d0) · [代码](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/transformer_models)

- [GeoTransolver](https://huggingface.co/nvidia/geotransolver_drivaerml) · 输入待预测点的位置，并提供车身表面的法向、曲率等几何信息。<br>[表面 · 118.2 MB ↓](https://huggingface.co/nvidia/geotransolver_drivaerml/resolve/626c1158e14f6994382924055aa871f863ff8a8c/geotransolver_drivaerml_surface_checkpoint/GeoTransolver.0.501.mdlus?download=true)　[流场 · 118.2 MB ↓](https://huggingface.co/nvidia/geotransolver_drivaerml/resolve/626c1158e14f6994382924055aa871f863ff8a8c/geotransolver_drivaerml_volume_checkpoint/GeoTransolver.0.501.mdlus?download=true)　[配置](https://huggingface.co/nvidia/geotransolver_drivaerml/tree/626c1158e14f6994382924055aa871f863ff8a8c) · [代码](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/transformer_models)

- [FIGConvNet](https://huggingface.co/nvidia/figconvnet_drivaerml_surface) · 从车身表面点云预测每个点的压力和三个方向的剪切应力。<br>[表面 · 26.4 MB ↓](https://huggingface.co/nvidia/figconvnet_drivaerml_surface/resolve/49afb15f873c31134896f2e81fa8a3bff9c54790/model_00999.pth?download=true)　[配置](https://huggingface.co/nvidia/figconvnet_drivaerml_surface/tree/49afb15f873c31134896f2e81fa8a3bff9c54790) · [代码](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/figconvnet)

- [XMeshGraphNet](https://huggingface.co/nvidia/xmgn_drivaerml_surface) · 从 STL 网格读取车身形状。模型用网格坐标、法向和连接关系预测表面压力和剪切应力。<br>[表面 · 39.2 MB ↓](https://huggingface.co/nvidia/xmgn_drivaerml_surface/resolve/33909568711c0f60bd5fa6f8809e6d51c117f821/final_model_checkpoint.pth?download=true)　[配置](https://huggingface.co/nvidia/xmgn_drivaerml_surface/tree/33909568711c0f60bd5fa6f8809e6d51c117f821) · [代码](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/xaeronet/surface)

<h2 id="availability">PFEM 训练代码与 Crashtral 权重发布计划</h2>

<p id="pfem"><a href="https://github.com/yizheng-wang/PFEM">PFEM</a> 提供训练代码。用<a href="https://github.com/yizheng-wang/PFEM/blob/main/data/elasticity/data_generate_E_nu_boundary.py">带孔板脚本</a>生成数据后，可以训练位移预测模型，把预测值用作有限元求解的初始位移。</p>

<p id="crashtral"><a href="https://docs.mistral.ai/resources/release-notes/2026-12-03-mistral-crash-dynamics-crashtral-early-preview">Crashtral 发布说明</a>列出整车正面碰撞模型的三项输出，分别为节点位移、等效应力和塑性应变。Mistral 计划于 2027 年 1 月公开权重。</p>

<h2 id="openai-astra">马自达如何验证 OpenAI Astra 的车头减阻方案</h2>

马自达用 Astra 修改格栅与发动机盖之间的面板，再用 OpenFOAM 计算气流。新方案让车头局部总压亏损降低了 12.8%。马自达用 STAR-CCM+ 复算整车时发现，车尾增加的阻力超过了车头减少的阻力。

[OpenAI 原文与仿真图](https://openai.com/index/mazda-openai-automotive-design-astra/) · [马自达怎样复核车头面板和吸能盒](mazda.md)
