<h1 align="center"><img src="assets/cae-mark.svg" width="38" height="38" alt=""> Roadbook AI4CAE</h1>

How does a lighter car body change intrusion and acceleration in a frontal impact? When does a new wing reduce drag? SIGVoid explores AI for structural mechanics and fluid dynamics through automotive and aerospace projects in China.

<p align="center"><strong>English</strong> · <a href="README.zh-CN.md">中文</a> &nbsp; | &nbsp; <a href="https://sig-void.github.io/Roadbook-AI4CAE/">Visit the website ↗</a></p>

[Benchmarks](https://sig-void.github.io/Roadbook-AI4CAE/research/benchmarks/) · [Traces and submissions](https://sig-void.github.io/Roadbook-AI4CAE/research/benchmarks/runs/) · [Selected papers](https://sig-void.github.io/Roadbook-AI4CAE/research/papers/) · [Datasets](https://sig-void.github.io/Roadbook-AI4CAE/research/datasets/) · [Model weights](https://sig-void.github.io/Roadbook-AI4CAE/research/models/) · [Agents and plugins](https://sig-void.github.io/Roadbook-AI4CAE/research/agents/) · [Industry in China](https://sig-void.github.io/Roadbook-AI4CAE/design/cases/)

<p align="center"><a href="https://sig-void.github.io/Roadbook-AI4CAE/guide/#teams"><img src="assets/cae-workflow-en.svg" width="690" alt="Wing structure, surface mesh and illustrative flow paths"></a></p>

## Which engineering tasks can AI handle?

| Question | Benchmark | Evidence to inspect |
| --- | --- | --- |
| How does a telescope respond to launch loads? | [ATLAS Mechanical Engineering](https://sig-void.github.io/Roadbook-AI4CAE/research/benchmarks/#atlas) | Check the constraints, loads and analysis against the supplied files and rubric. |
| How light can a nose wheel fork be? | [CADAgentBench](https://sig-void.github.io/Roadbook-AI4CAE/research/benchmarks/#cadagentbench) | Compare mass, stress and displacement with the load and limit tables. |
| Can an agent reproduce a wake in OpenFOAM? | [CFDLLMBench V2](https://sig-void.github.io/Roadbook-AI4CAE/research/benchmarks/#foambench) | Inspect the obstacle, boundary conditions and error in the final flow field. |
| Can a model predict stress under new loads? | [Terminal-Bench Science](https://sig-void.github.io/Roadbook-AI4CAE/research/benchmarks/#constitutive) | Check the material mechanisms and predicted curves. |

## Reproduce an engineering result

Run these commands from the repository root. The bar and drag examples use Python 3.9 or later. The drag script also needs NumPy and regenerates `predictions.csv`.

| Example | Command | Check |
| --- | --- | --- |
| [Bar in tension](https://sig-void.github.io/Roadbook-AI4CAE/assets/examples/bar.zip) | `python3 assets/examples/bar/solve.py` | [Trace node 11](https://sig-void.github.io/Roadbook-AI4CAE/guide/#node) and check 0.10 mm elongation and 70 MPa stress. |
| [Drag screening](https://sig-void.github.io/Roadbook-AI4CAE/assets/examples/drag-screen.zip) | `python3 assets/examples/drag-screen/train.py` | Train on 400 designs. [Compare prediction errors and rankings for 50 test cars](https://sig-void.github.io/Roadbook-AI4CAE/blog/drag-screening/). |
| [WingBench A065](https://sig-void.github.io/Roadbook-AI4CAE/assets/examples/wingbench.zip) | `python3 assets/examples/wingbench/replay.py` | Inspect 32 online evaluations and the six missing scores. |
| [CHN-T1 wind tunnel](https://sig-void.github.io/Roadbook-AI4CAE/assets/examples/chn-t1.zip) | `python3 assets/examples/chn-t1/polar.py` | Compare three sweeps at similar angles of attack. |
| [Race cars](https://sig-void.github.io/Roadbook-AI4CAE/assets/examples/racing.zip) | `python3 assets/examples/racing/balance.py` | Use the total CLA and the published front share to calculate equivalent CLA at each axle. |
| [Crash box](https://sig-void.github.io/Roadbook-AI4CAE/assets/harbor/crash-peak.zip) | `python3 assets/harbor/crash-peak/solution/peak.py` | Recover peak loads and their times within the first 6 ms. |
| [Tube model](https://sig-void.github.io/Roadbook-AI4CAE/assets/examples/tubes.zip) | `python3 assets/examples/tubes/fit.py` | Train on 24 cases and compare errors inside and outside the training range. |

[Harbor task](assets/harbor/crash-peak/instruction.md) · [Container checks](https://sig-void.github.io/Roadbook-AI4CAE/research/harbor-examples/) · [Train and test splits](https://sig-void.github.io/Roadbook-AI4CAE/research/training/) · [Data quality](https://sig-void.github.io/Roadbook-AI4CAE/research/datasets/procurement/)

## From design changes to verification

- [Geely and COMAC](https://sig-void.github.io/Roadbook-AI4CAE/design/cases/) show how simulations check predictions and physical tests check simulations.
- [Mazda and OpenAI](https://sig-void.github.io/Roadbook-AI4CAE/blog/mazda-openai/) trace a change in total drag back to a panel at the nose.
- [A rear wing](https://sig-void.github.io/Roadbook-AI4CAE/guide/#teams) shows how the teams transfer loads and check support deflection.

## Contribute

Include the source, file and load case that readers can use to verify your result. [Contributions and research](https://sig-void.github.io/Roadbook-AI4CAE/about/)

The repository includes [font licenses](assets/fonts/). Each example links to its data sources. Check the original terms before reusing those materials.
