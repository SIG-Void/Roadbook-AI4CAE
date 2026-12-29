Links marked ↓ download weights or a package without signing in. The [NeuralFoil example](#airfoil-example) runs on a CPU. The [vehicle crash models](#impact) require fine-tuning on crash data.

<h2 id="wings">Airfoil sections and 3D wings</h2>

- [NeuralFoil](https://github.com/peterdsharpe/NeuralFoil) · MIT<br>Supply an airfoil name or its coordinates, angle of attack, Reynolds number and Mach number. The model returns section lift, drag and moment coefficients. The Python package includes five sets of weights.<br>[Download 0.4.9 package · 6.8 MB ↓](https://files.pythonhosted.org/packages/88/a1/2f5666bbfb9e3f4d057ee8db793d1ce413b4bc0619b2065c6ccbdb9fc66f/neuralfoil-0.4.9-py3-none-any.whl) · [Large weights only · 1.3 MB ↓](https://raw.githubusercontent.com/peterdsharpe/NeuralFoil/main/neuralfoil/models/nn-large.npz)

<details class="run-trace" id="airfoil-example">
<summary>Calculate lift and drag for a NACA 2412 airfoil on a CPU</summary>
<p>Run <code>python -m pip install neuralfoil==0.4.9</code> in a Python 3.13 environment. This example uses a 4° angle of attack, a Reynolds number of one million and Mach 0.1.</p>
<pre><code>import neuralfoil as nf
aero = nf.get_aero_from_airfoil(
    "naca2412", alpha=4,
    Re=1_000_000, mach=0.1,
    model_size="large"
)
for key in ("CL", "CD", "CM"):
    print(key, aero[key])</code></pre>
<p>The predicted coefficients are 0.71765 for lift, 0.00704 for drag and −0.05659 for moment. All three apply to the 2D section. <a href="wing.md">From airfoil to wing</a> explains how span and tip flow affect drag on the full wing.</p>
</details>

- [AeroTransformer](https://huggingface.co/thuerey-group/AeroTransformer) · MIT<br>Use the wing surface mesh, Mach number and angle of attack to predict pressure and skin friction coefficients across a transonic wing. All three sizes use the filename `best_model_weights`. Save the matching `model_config` from the same folder.<br>[S · 4.3 MB ↓](https://huggingface.co/thuerey-group/AeroTransformer/resolve/698d70095a00d6f4a25f870e8de0772fc12b68f7/ATsurf_S/best_model_weights?download=true) · [M · 15.2 MB ↓](https://huggingface.co/thuerey-group/AeroTransformer/resolve/698d70095a00d6f4a25f870e8de0772fc12b68f7/ATsurf_M/best_model_weights?download=true) · [L · 58.2 MB ↓](https://huggingface.co/thuerey-group/AeroTransformer/resolve/698d70095a00d6f4a25f870e8de0772fc12b68f7/ATsurf_L/best_model_weights?download=true) · [Configurations](https://huggingface.co/thuerey-group/AeroTransformer/tree/698d70095a00d6f4a25f870e8de0772fc12b68f7) · [Code](https://github.com/tum-pbs/AeroTransformer) · [Paper](https://arxiv.org/html/2604.18062v1)

<h2 id="impact">Structural stress and vehicle crashes</h2>

- [LinearNO · Perforated material](https://huggingface.co/Efradeca/transolver-linearno-elasticity) · MIT<br>The bottom edge stays fixed as the top edge carries tension. The hole changes shape between samples. The model takes 972 pairs of coordinates and returns a dimensionless von Mises stress at each point. Keep `model.py` and the `stress_operator/` folder to run the inference example. Save `model.safetensors` in the same directory as `config.json`.<br>[Download weights · 2.3 MB ↓](https://huggingface.co/Efradeca/transolver-linearno-elasticity/resolve/6c9249b6df49641ceb3641b90c4c3595f05deafb/model.safetensors?download=true) · [Configuration and inference code](https://huggingface.co/Efradeca/transolver-linearno-elasticity/tree/6c9249b6df49641ceb3641b90c4c3595f05deafb)

- [GeoPT](https://huggingface.co/GeoPT/GeoPT_Pretrained_Models) · MIT · Fine-tuning required<br>The [crash study](https://arxiv.org/html/2602.20399v1) varies the impact angle for one vehicle geometry. The [preprocessing script](https://github.com/Physics-Scaling/GeoPT/blob/3e61acfea9dffb18439ce46e1c4dcc66da5a1c2d/data_preprocess/CarCrash_process.py#L172-L194) converts peak von Mises stresses from elements to surface points. The model learns to predict these values. Save the weights as `./checkpoints/GeoPT_8layers.pt`.<br>[Download weights · 15.6 MB ↓](https://huggingface.co/GeoPT/GeoPT_Pretrained_Models/resolve/45df8bd3d02f9ab36a25d86d0a048e9d72572fd3/GeoPT_8layers.pt?download=true) · [Training script](https://github.com/Physics-Scaling/GeoPT/blob/main/scripts/finetune/GeoPT_crash.sh) · [Crash data](data.md#geopt-car-crash)

<details class="run-trace" id="crash-split">
<summary>How to keep the public GeoPT training and test sets separate</summary>
<p>The <a href="https://huggingface.co/datasets/GeoPT/Downstream_Physics_Simulation/tree/01d8d735affe62ee111f449bab98a8bace5d0703/Car_Crash">public dataset</a> contains 97 training and 34 test samples. Follow the <a href="https://github.com/Physics-Scaling/GeoPT/blob/3e61acfea9dffb18439ce46e1c4dcc66da5a1c2d/data_preprocess/README.md#car-crash">preprocessing example</a> to convert VTK files to NPY. The training indices are 0–96. The test indices are 97–130.</p>
<p>The <a href="https://github.com/Physics-Scaling/GeoPT/blob/3e61acfea9dffb18439ce46e1c4dcc66da5a1c2d/data_provider/data_loader.py#L307-L333">loader</a> reads only the first 130 samples. The <a href="https://github.com/Physics-Scaling/GeoPT/blob/3e61acfea9dffb18439ce46e1c4dcc66da5a1c2d/scripts/finetune/GeoPT_crash.sh#L18-L19">fine-tuning script</a> uses the first 100 for training and the last 30 for testing. With these defaults, training includes samples 97–99. The loader skips sample 130.</p>
<p>To preserve the public split, check for 131 sets of <code>x</code>, <code>y</code> and <code>cond</code> files. In <code>Car_Crash.get_loader</code>, change <code>range(130)</code> to <code>range(131)</code>. Then set <code>--ntrain 97 --ntest 34</code> in the fine-tuning script. Changing only these flags puts sample 96 in both sets.</p>
</details>

- [GMP-Net](https://huggingface.co/thuerey-group/GMP) · Apache 2.0 · Fine-tuning required<br>Inputs include the initial vehicle shape and impact conditions. Choose geometry pretraining for final displacement and stress, or transient pretraining for predictions over 12 time steps. The [100 SHIFT-Crash samples](https://huggingface.co/datasets/luminary-shift/SHIFT-Crash-sample) require signing in and accepting the data terms.<br>[Geometry · 362.5 MB ↓](https://huggingface.co/thuerey-group/GMP/resolve/8ed8ff8735609002f8346eee0157fc425312e13d/gmpnet/epoch-200.pth?download=true) · [Transient · 181.6 MB ↓](https://huggingface.co/thuerey-group/GMP/resolve/8ed8ff8735609002f8346eee0157fc425312e13d/gmpnet_physics/epoch-199-EMA.ckpt?download=true) · [Training code](https://github.com/tum-pbs/GMP)

<h2 id="vehicle">Vehicle shape and drag</h2>

- [CarBench](https://huggingface.co/DeCoDELab/CarBench) · MIT<br>Compare surface pressure predictions from different models using the same vehicle point cloud. On 1,154 DrivAerNet++ test shapes, the authors report relative L2 errors of 0.1457 for Transolver-Large and 0.1503 for Transolver. Pressure here means pressure divided by density, in m²/s².<br>[Transolver-Large · 30.4 MB ↓](https://huggingface.co/DeCoDELab/CarBench/resolve/8a09bc9d9c6ad8dcafb7868b856df38e1e7e5a9c/checkpoints/transolver_large.pth?download=true) · [Transolver · 9.9 MB ↓](https://huggingface.co/DeCoDELab/CarBench/resolve/8a09bc9d9c6ad8dcafb7868b856df38e1e7e5a9c/checkpoints/transolver.pth?download=true) · [More weights](https://huggingface.co/DeCoDELab/CarBench/tree/8a09bc9d9c6ad8dcafb7868b856df38e1e7e5a9c/checkpoints) · [Code](https://github.com/Mohamedelrefaie/CarBench)

The next five models use DrivAerML training data. The [NVIDIA Open Model Agreement](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/) covers their weights. Choose **surface** weights for pressure and wall shear stress on the body. Choose **volume** weights for velocity and pressure in the wake.

DoMINO, Transolver and GeoTransolver each use the same filename for their surface and volume weights. Save each set in a separate folder. Include the matching normalization file, `global_stats.json`, from the original folder.

- [DoMINO DrivAerML](https://huggingface.co/nvidia/domino_drivaerml) · The model uses vehicle geometry and sample coordinates to predict surface and volume fields. The volume model also predicts turbulent viscosity.<br>[Surface · 40.4 MB ↓](https://huggingface.co/nvidia/domino_drivaerml/resolve/35b1bf1edafdaa2600d16182825890cd51c07427/domino_drivaerml_surface_checkpoint/DoMINO.0.501.mdlus?download=true) · [Volume · 48.2 MB ↓](https://huggingface.co/nvidia/domino_drivaerml/resolve/35b1bf1edafdaa2600d16182825890cd51c07427/domino_drivaerml_volume_checkpoint/DoMINO.0.501.mdlus?download=true) · [Settings](https://huggingface.co/nvidia/domino_drivaerml/tree/35b1bf1edafdaa2600d16182825890cd51c07427) · [Code](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/domino)

- [Transolver](https://huggingface.co/nvidia/transolver_drivaerml) · Two sets of weights use mesh coordinates and geometric features to predict fields on the body or in the surrounding air.<br>[Surface · 39.2 MB ↓](https://huggingface.co/nvidia/transolver_drivaerml/resolve/96477aeb86d24c26ccf0797bca1b3851268017d0/transolver_drivaerml_surface_checkpoint/Transolver.0.501.mdlus?download=true) · [Volume · 39.2 MB ↓](https://huggingface.co/nvidia/transolver_drivaerml/resolve/96477aeb86d24c26ccf0797bca1b3851268017d0/transolver_drivaerml_volume_checkpoint/Transolver.0.501.mdlus?download=true) · [Settings](https://huggingface.co/nvidia/transolver_drivaerml/tree/96477aeb86d24c26ccf0797bca1b3851268017d0) · [Code](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/transformer_models)

- [GeoTransolver](https://huggingface.co/nvidia/geotransolver_drivaerml) · Inputs include query point locations and geometric features such as surface normals and curvature.<br>[Surface · 118.2 MB ↓](https://huggingface.co/nvidia/geotransolver_drivaerml/resolve/626c1158e14f6994382924055aa871f863ff8a8c/geotransolver_drivaerml_surface_checkpoint/GeoTransolver.0.501.mdlus?download=true) · [Volume · 118.2 MB ↓](https://huggingface.co/nvidia/geotransolver_drivaerml/resolve/626c1158e14f6994382924055aa871f863ff8a8c/geotransolver_drivaerml_volume_checkpoint/GeoTransolver.0.501.mdlus?download=true) · [Settings](https://huggingface.co/nvidia/geotransolver_drivaerml/tree/626c1158e14f6994382924055aa871f863ff8a8c) · [Code](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/transformer_models)

- [FIGConvNet](https://huggingface.co/nvidia/figconvnet_drivaerml_surface) · The model predicts pressure and three shear stress components at each point in a vehicle surface point cloud.<br>[Surface · 26.4 MB ↓](https://huggingface.co/nvidia/figconvnet_drivaerml_surface/resolve/49afb15f873c31134896f2e81fa8a3bff9c54790/model_00999.pth?download=true) · [Settings](https://huggingface.co/nvidia/figconvnet_drivaerml_surface/tree/49afb15f873c31134896f2e81fa8a3bff9c54790) · [Code](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/figconvnet)

- [XMeshGraphNet](https://huggingface.co/nvidia/xmgn_drivaerml_surface) · The model uses coordinates, normals and connectivity from an STL mesh to predict surface pressure and wall shear stress.<br>[Surface · 39.2 MB ↓](https://huggingface.co/nvidia/xmgn_drivaerml_surface/resolve/33909568711c0f60bd5fa6f8809e6d51c117f821/final_model_checkpoint.pth?download=true) · [Settings](https://huggingface.co/nvidia/xmgn_drivaerml_surface/tree/33909568711c0f60bd5fa6f8809e6d51c117f821) · [Code](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/xaeronet/surface)

<h2 id="availability">PFEM training code and plans for Crashtral weights</h2>

<p id="pfem"><a href="https://github.com/yizheng-wang/PFEM">PFEM</a> provides training code. The <a href="https://github.com/yizheng-wang/PFEM/blob/main/data/elasticity/data_generate_E_nu_boundary.py">plate example</a> generates training data for a displacement model. Its predictions initialize the finite element solver.</p>

<p id="crashtral">The <a href="https://docs.mistral.ai/resources/release-notes/2026-12-03-mistral-crash-dynamics-crashtral-early-preview">Crashtral release notes</a> describe predictions of nodal displacement, von Mises stress and plastic strain in frontal vehicle impacts. Mistral plans to publish the weights in January 2027.</p>

<h2 id="openai-astra">How Mazda checked a front panel design from OpenAI Astra</h2>

Mazda used Astra to reshape the panel between the grille and hood and simulate airflow with OpenFOAM. The new panel reduced the local total pressure deficit by 12.8%. Mazda ran a full vehicle simulation in STAR-CCM+. The added drag at the rear outweighed the reduction at the nose.

[OpenAI study and simulation images](https://openai.com/index/mazda-openai-automotive-design-astra/) · [How Mazda checked the panel and crash box](mazda.md)
