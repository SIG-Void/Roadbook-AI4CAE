General-purpose models can use engineering software to edit shapes, generate meshes and run solvers. Surrogate models use past simulations to predict stress, displacement or pressure under new conditions. To train a surrogate locally, try [predicting crush force](training.md).

## How do general-purpose models use simulation software?

- [OpenAI Astra](https://openai.com/index/mazda-openai-automotive-design-astra/) — **Redesign a crash box and a front panel.** In the Mazda crash study, Astra edited the box in Siemens NX and generated a mesh in HyperMesh. The simulated folds guided the next design. In the aerodynamic study, Astra tested front panels in OpenFOAM. Mazda ran the full car in STAR-CCM+ and found that added rear drag outweighed the gain at the nose. [How Mazda checked both designs](mazda.md)

- [DeepSeek-V4-Flash](https://arxiv.org/html/2611.14525v1) — **Prepare and check OpenFOAM cases.** The EasyFoam team tested four agents with the same language model and OpenFOAM Foundation v13. For a flow rate task, the agent runs the solver and extracts the requested value. The evaluator compares the result with a reference value. [EasyFoam checks](agents.md#easyfoam) · [ExtFoamBench results by criterion](benchmarks.md#extfoambench)

## Pretrained weights for crash simulation

- [GeoPT](https://huggingface.co/GeoPT/GeoPT_Pretrained_Models) — **Fine-tune for peak crash stress.** Download `GeoPT_8layers.pt`. The example varies the impact angle for one vehicle geometry and predicts peak equivalent stress for each element. The script requests 100 training cases and 30 test cases. Check the split against the [available files](data.md#geopt-car-crash). [Weights](https://huggingface.co/GeoPT/GeoPT_Pretrained_Models/tree/main) · [Crash fine-tuning script](https://github.com/Physics-Scaling/GeoPT/blob/main/scripts/finetune/GeoPT_crash.sh)

- [GMP-Net](https://huggingface.co/thuerey-group/GMP) — **Compare final deformation with a full sequence.** The authors provide pretrained weights and two fine-tuning options. One predicts final displacement and stress from initial geometry and impact conditions. The other predicts 12 successive steps. Access to the 100 SHIFT-Crash samples requires accepting the terms. The samples use CC BY-NC 4.0. [Model and configurations](https://github.com/tum-pbs/GMP) · [100 sample cases](https://huggingface.co/datasets/luminary-shift/SHIFT-Crash-sample)

## Models for vehicle aerodynamics

- [DoMINO DrivAerML](https://huggingface.co/nvidia/domino_drivaerml) — **Choose weights by location.** Use `domino_drivaerml_surface_checkpoint` for pressure and wall shear stress on the body. Use `domino_drivaerml_volume_checkpoint` for velocity, pressure and turbulent viscosity in the wake. Load `config.yaml` and `global_stats.json` from the matching directory for model settings and normalization. [Both checkpoints](https://huggingface.co/nvidia/domino_drivaerml/tree/main) · [PhysicsNeMo example](https://github.com/NVIDIA/physicsnemo/tree/main/examples/cfd/external_aerodynamics/domino)

- [CarBench](https://github.com/Mohamedelrefaie/CarBench) — **Compare surface pressure on the same vehicles.** The `checkpoints/` folder includes weights for ten models. Match each file to its published result using `MANIFEST.json`. The `abupt` checkpoint corresponds to supplementary table 6. Table 1 uses a separate `AB-UPT*` checkpoint from the original authors. [Checkpoints and results](https://github.com/Mohamedelrefaie/CarBench/tree/main/checkpoints) · [Prediction errors for both checkpoints](benchmarks.md#carbench)

## Airfoil sections and 3D wings

- [NeuralFoil](https://github.com/peterdsharpe/NeuralFoil) — **Compare 2D airfoils in Python.** Pass the coordinate file, angle of attack and Reynolds number to `get_aero_from_dat_file`. Outputs include lift (`CL`), drag (`CD`) and moment (`CM`) coefficients. Use `analysis_confidence` to flag cases for review. Measure errors against reference results at the same conditions. [Bundled weights](https://github.com/peterdsharpe/NeuralFoil/tree/main/neuralfoil/models) · [From airfoil to wing](wing.md)

- [AeroTransformer](https://huggingface.co/thuerey-group/AeroTransformer) — **Predict flow on transonic wings.** Each of `ATsurf_S`, `ATsurf_M` and `ATsurf_L` includes weights and a model configuration. The authors pretrained on SuperWing and fine-tuned on variations of the NASA Common Research Model wing. Compare surface pressure with integrated lift and drag coefficients. [Weight files](https://huggingface.co/thuerey-group/AeroTransformer/tree/main) · [Training and postprocessing](https://github.com/tum-pbs/AeroTransformer)

## Structural analysis code and model previews

- [PFEM](https://github.com/yizheng-wang/PFEM) — **Data generation and training code.** The plate example varies holes, material properties and boundary loads. Initialize the finite element solver with predicted displacements. Repeat from zero displacement. Compare iteration counts and final displacements. [Plate data generator](https://github.com/yizheng-wang/PFEM/blob/main/data/elasticity/data_generate_E_nu_boundary.py)

- [Crashtral](https://mistral.ai/news/mistral-crash-dynamics/) — **Preview for frontal vehicle impacts.** The model takes a finite element mesh and predicts nodal displacement, equivalent stress and plastic strain. Mistral’s December 2026 release notes schedule public weights for January 2027. The paper examines errors on new vehicles and finer meshes. [Release notes](https://docs.mistral.ai/resources/release-notes/2026-12-03-mistral-crash-dynamics-crashtral-early-preview) · [Paper](https://arxiv.org/abs/2612.04257)
