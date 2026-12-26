Explore 13 tasks from four benchmarks in structures, aerodynamics and internal flow. Each task links to the source and evaluation criteria.

| Benchmark and date | Tasks | Published result or requirement |
| --- | --- | --- |
| [ATLAS Mechanical Engineering](#atlas) · Dec 21, 2026 | [Launch loads](#atlas-meche-launch-structural-response), [wind tunnel](#atlas-meche-wind-tunnel-cfd), [injectors](#atlas-meche-slot-burner) | Gemini 4 Neon averaged **77.5%** across three attempts at the wind tunnel task. |
| [CADAgentBench](#cadagentbench) · Dec 3, 2026 | [Axle carrier](#design-axle-carrier), [nose wheel fork](#design-nose-wheel-fork), [solar array hinge](#lightweight-solar-wing-hinge) | Across 100 design tasks, GPT-6.1 Sol achieved **98%** feasibility on visible loads and **70%** with held-out loads included. |
| [CFDLLMBench V2](#foambench) · Oct 2026 | [Square posts](#double-square-sa), [supersonic wedge](#wedge-sa), [offset cylinder](#cylinder-les) | Gemini 3.1 Pro with Foam-Agent 2.0 ran all 16 advanced cases. **15 passed**. |
| [Terminal-Bench Science](#constitutive) · Aug 2026 debut | [Materials](#inelastic-constitutive-discovery), [damage](#guided-wave-localization), [brackets](#machined-bracket-lightweighting), [bending](#steel-shell-bending) | Each of seven damage localization errors must be at most **20 mm**. |

[Score a structural task locally](harbor.md)

<h2 id="atlas">ATLAS Mechanical Engineering · Can a simulation report answer a design question?</h2>

**What total reaction do the four telescope supports carry during launch?** In one published attempt, Claude Fable 5.2 treated the 4 g launch acceleration as the entire load. It omitted gravity and reported 2,211 N. The rubric calls for a vertical reaction of 2,768.2 ± 10 N. [Official error analysis](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/)

The full benchmark contains 50 tasks. Handshake [released ten tasks](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/tree/v1.0.0/task-packs) on December 21, 2026. Each score below averages three runs by one model on one task. Select a model and workflow cell in [Figure 3](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/) to see individual task scores. Expert times are estimates.

| Task and official preview | Expert time | GPT-6.3 Astra | Gemini 4 Neon | Claude Sonnet 5.5 |
| --- | ---: | ---: | ---: | ---: |
| [03 Telescope launch loads](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#task-mechanical-engineering-tasks:task-03) | About 16 h | 77.3% | 81.0% | 84.5% |
| [05 Wind tunnel with suction](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#task-mechanical-engineering-tasks:task-05) | About 16 h | 64.6% | 77.5% | 76.1% |
| [06 Slot burner flow](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#task-mechanical-engineering-tasks:task-06) | About 12 h | 55.8% | 69.6% | 59.4% |

<h3 id="atlas-meche-launch-structural-response">03 · Telescope supports during launch</h3>

The [static analysis task ↓](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/resolve/v1.0.0/task-packs/atlas-meche-launch-structural-response.zip) includes `launch-structural-response_input.zip`. It contains a five-part STEP assembly and material data for aluminum and copper. Fix all four feet. Include the 1 kg secondary mirror and the 5 kg camera and sensor package.

Submit a PDF describing the constraints and mesh quality. Tabulate the stress and equivalent strain extrema, maximum displacement and their locations. The 31 criteria have a total weight of 163. The target for maximum resultant displacement is 0.000091 m with a tolerance of ±2%. Its magnitude and location earn separate credit.

<h3 id="atlas-meche-wind-tunnel-cfd">05 · Ground clearance in a wind tunnel</h3>

The [external flow task ↓](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/resolve/v1.0.0/task-packs/atlas-meche-wind-tunnel-cfd.zip) supplies `wind-tunnel-cfd_schematic.pdf`. Compare flow with and without suction. Omit heat transfer. Describe the numerical model and convergence in a PDF. Tabulate streamwise velocity at ten heights at the test section entrance.

The 55 criteria have a total weight of 299. The rubric sets minimum clearance equal to the boundary layer thickness at the entrance, with a target of 33.1 ± 5 mm. Subtract the momentum loss with suction from the loss without suction. The target difference is 0.0421 ± 0.001 N/m.

<h3 id="atlas-meche-slot-burner">06 · Injector placement in a slot burner</h3>

The [internal flow task ↓](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/resolve/v1.0.0/task-packs/atlas-meche-slot-burner.zip) supplies `slot-burner_schematic.pdf`. Use the flow field to select upper and lower injector positions. Describe the mesh and convergence in a PDF. Report streamwise velocity at eight probes and the added pressure drop.

The 44 criteria have a total weight of 272. They check where shear stress changes sign on both walls and how turbulent kinetic energy varies. The target drop in mass-averaged total pressure is 61.2 ± 1 Pa.

**How can you check the score?** Open `instruction.md` and `tests/rubric.json` in each archive. For these tasks, divide the weight of satisfied criteria by the total weight. Missing deliverables score zero.

The [official instructions](https://github.com/Handshake-AI-Research/ATLAS-Mechanical-Engineering) require Harbor 0.28 or later. Each agent works independently for up to 12 hours with four CPU cores, 16 GiB of memory and no web access. Grading has a separate two-hour limit and uses `gpt-5.6-sol` by default. See `verifier/info.json` for individual decisions.

<h2 id="cadagentbench">CADAgentBench · Can a lighter part carry new loads?</h2>

The authors submitted the [first CADAgentBench paper](https://arxiv.org/abs/2612.06015v1) on December 3, 2026. The design track has 57 new designs and 43 weight reduction tasks. Agents submit `/app/submission.py`. Its `build(PARAMS_DEFAULT)` function must return one watertight solid. The [scoring system](https://github.com/cadagentbench/cadagentbench/blob/main/cadagentbench/guardrail.py#L204-L227) checks geometry, interfaces, visible loads and held-out loads. Feasible designs earn a [mass efficiency score](https://github.com/cadagentbench/cadagentbench#evaluation--metrics) equal to the reference mass divided by the submitted mass. Weight reduction tasks use the original mass as the reference. Failed submissions score zero.

**Feasibility** measures the share of designs that pass all required checks. Agents can run the visible cases repeatedly. The verifier checks stress, deflection and other limits under additional loads. Feasible designs then receive a score based on mass. [Table 8](https://arxiv.org/html/2612.06015v1) compares the same submissions under both conditions. [Evaluation code](https://github.com/cadagentbench/cadagentbench)

| Agent | Visible loads only | With held-out loads |
| --- | ---: | ---: |
| GPT-6.1 Sol | 98% | 70% |
| Gemini 4 Argon | 84% | 61% |
| DeepSeek V4.1 Flash | 64% | 48% |

<h3 id="design-axle-carrier">Automotive · Rear axle carrier</h3>

[`design-axle-carrier`](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/instruction.md) calls for a carrier that supports the rear wheel from one side. Preserve the two bearing seats and four frame holes in `interfaces.csv`. Keep the brake disc path clear. The [cornering loads](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/environment/axle_carrier/loads.csv) across both seats total −260.9 N along Y, 652.4 N along Z and −132,430.1 N·mm about X. The [specification](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/environment/axle_carrier/limits.csv) limits seat displacement relative to the mount to 1.44 mm. With attached hardware, the first natural frequency must reach 120 Hz. The [reference part](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/tests/reference.json) weighs 519.0 g.

<h3 id="design-nose-wheel-fork">Aviation · Nose wheel fork</h3>

[`design-nose-wheel-fork`](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-nose-wheel-fork/instruction.md) calls for a light aircraft fork in 7075-T6 aluminum. Leave clearance for the tire in `tyre.step`. The [lateral load case LC3](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-nose-wheel-fork/environment/nose_wheel_fork/loads.csv) spans two rows of `loads.csv`. The left and right axle bores simultaneously carry +5,569.14 N and −714.84 N along Z, respectively. [Appendix F and Figure 11](https://arxiv.org/html/2612.06015v1#A6.F11) report that the twin-arch fork from Gemini 4 Argon passed four visible and six held-out cases. The 1,505.9 g reference and the 587.5 g submission give a mass efficiency score of **2.56**.

<h3 id="lightweight-solar-wing-hinge">Spaceflight · Solar array hinge</h3>

[`lightweight-solar-wing-hinge`](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/instruction.md) supplies the [original design script](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/submission.py) for a solar array hinge on a 3U spacecraft. [Change request ECR-0118](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/wing_hinge/ecr-0118.md) calls for at least 32% less mass than the 17.9 g revision A. Keep all four mounting holes and the pin bore. The [load table](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/wing_hinge/loads.csv) specifies separate 368 N loads along X, Y and Z. The [design limits](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/wing_hinge/limits.csv) set a maximum mass of 12.2 g. Under the Y load, pin bore displacement relative to the mount must stay within 0.30 mm. Revision A reached 0.1299 mm under that load.

<h2 id="foambench">CFDLLMBench V2 · Does the OpenFOAM wake match the reference?</h2>

**How does the wake of one square post affect the next post?** See the third row of the [velocity plots](https://nithinsomu.github.io/cfdllmbench_v2/#geometry). Compare the low-speed region between the posts and the wake downstream of the second post. Gemini 3.1 Pro with Foam-Agent 2.0 used 2,475 cells. The reference mesh had 4,200 cells. The case passed with a normalized mean squared error (NMSE) of **0.044**.

In the [October 2026 V2 evaluation](https://nithinsomu.github.io/cfdllmbench_v2/#results), this combination ran all 16 advanced FoamBench cases in OpenFOAM 10. **Fifteen passed.** FoamBench also has 110 basic cases. The table links to three advanced cases and their reference files. Each `usr_requirement` field contains the task description.

| Task | Conditions and limits | What to check |
| --- | --- | --- |
| [Double_Square_SA](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json#L2-L17) · Two square posts | Set the inlet speed to 1 m/s. Run `pimpleFoam` to 5 s with at most 5,000 cells. | Check both centers in `system/blockMeshDict`. Their x coordinates are 1.5 and 3.5. Both y coordinates are 1.25. |
| [wedge_SA](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json#L18-L33) · Supersonic wedge flow | Use normalized gas properties and the Spalart–Allmaras model. Run `rhoCentralFoam` to 0.2 s with at most 4,800 cells. | Check the `slip` condition on the wedge in `0/U`. Verify the 0.0001 s time step and 0.02 s output interval in `system/controlDict`. |
| [Cylinder_LES](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json#L34-L48) · Offset cylinder | Run a large eddy simulation to 2 s. Use a time step of 0.0025 s and at most 1,800 cells. | Check for `dynamicKEqn` in `constant/momentumTransport`. Verify that the inlet turbulent kinetic energy in `0/k` is 2 × 10⁻⁵ m²/s. |

The figure labels cases by geometry. The only case with two square posts matches the illustrated dimensions and reference cell count. The figure shows the cylinder but leaves its turbulence model unspecified. The wedge result is unavailable in this figure.

**What counts as a pass?** The agent writes the case files, generates the mesh and runs the solver. Keep the case directory, solver log and field files for review. The [execution check](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/execution_report.py#L69-L84) looks for `End` in the log. The [error calculation](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/nmse_report.py#L38-L85) uses the output closest to the final reference time. It averages the NMSE across available fields common to both runs, including velocity, pressure, density and temperature. A [pass](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/score_calculation.py#L12-L28) requires successful execution and a mean NMSE **below 0.1**.

<h2 id="constitutive">Terminal-Bench Science · Materials, damage and structural design</h2>

The [August 2026 release, v0.1.0](https://github.com/harbor-framework/terminal-bench-science/releases/tag/v0.1.0), contains the first two tasks. The last two come from a [later development revision](https://github.com/harbor-framework/terminal-bench-science/tree/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering).

<h3 id="inelastic-constitutive-discovery">How does stress change under a new loading history?</h3>

The [constitutive task](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/inelastic-constitutive-discovery/instruction.md) provides simulated uniaxial tests on 18 soft solids. Identify nonlinear viscoelasticity, the Mullins effect and the Payne effect. Predict nominal stress in MPa for new loading histories.

| File | Requirement |
| --- | --- |
| `mechanisms.json` | At least 49 correct decisions out of 54. |
| `predictions.csv` | At least 62 of 72 predicted curves meet their individual error limits. |

The [verifier](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/inelastic-constitutive-discovery/tests/test_outputs.py) divides each curve’s root mean square error by its maximum absolute reference stress. It checks the file formats, finite values, initial stress and net work. All four tests must pass for a score of **1**.

<h3 id="guided-wave-localization">Can a model locate damage on a different composite plate?</h3>

The [guided wave task](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/guided-wave-localization/instruction.md) supplies signals from one undamaged plate in `healthy_reference.npz`. The geometry file gives 12 sensor positions and 132 transmission paths. Plate dimensions and sensor positions may change. Submit `solution.py` to return the damage center coordinates in meters.

The [verifier](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/guided-wave-localization/tests/test_outputs.py) measures the distance between each prediction and the recorded position. Each of seven errors must be at most **20 mm**, approximately one sensor diameter. [Experimental setup](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/guided-wave-localization/README.md)

<h3 id="machined-bracket-lightweighting">Why did four strong brackets score zero?</h3>

For the [actuator clevis task](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/instruction.md), submit `design.py`. The program reads each `spec.json` and writes a single solid in STEP format. The evaluator checks interfaces, three-axis machining, stress, deflection and mass. It tests the full bolt pattern and each possible single bolt loss. [All four parts must pass](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/README.md).

In [one GPT-6 Astra trial](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/authoring/evidence/astra-2026-10-29/README.md), all parts passed geometry, machining and mechanical checks. BRK-7764 weighed 205.851 g against a limit of 159.3 g. BRK-7795 weighed 310.377 g against 267.2 g. The recovered evaluation awarded **0**.

<h3 id="steel-shell-bending">How much bending moment can a cylinder carry after unloading?</h3>

The [welded cylinder task](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/steel-shell-bending/instruction.md) provides measured imperfections, wall thicknesses and material data. Apply combined axial and bending loads from `model.md` and `load_case.json`. Carry residual stress, deformation and plastic state through unloading and bending about a new axis.

Submit `response.json`. The [verifier](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/steel-shell-bending/tests/test_response.py) checks cycle work, residual reactions, moment and force curves, and local dent growth. Report the first moment peak followed by the specified drop. Supply evidence of the drop. If the full interval contains no qualifying peak, set `first_peak.status` to `not_detected`. [Numerical validation](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/steel-shell-bending/README.md)

<h2 id="cadworld">CADWorld · Apply a 200 N load in FreeCAD</h2>

**The agent receives a part and a loading diagram.** In [freecad-fem-001](https://github.com/Zdong104/CADWORLD/blob/main/evaluation_examples/examples/fem/freecad-fem-001.json), the agent selects AlMg3F24 in FreeCAD. It fixes one end and applies 200 N along the Y axis at the other. Gmsh creates a 3D mesh with sizes from 0.5 to 2 mm. CalculiX solves the model.

**The [verifier](https://github.com/Zdong104/CADWORLD/blob/main/desktop_env/evaluators/metrics/freecad_fem.py) checks both files.** It inspects analysis objects, constraints, meshes and result files inside the `.FCStd` archive. It also checks the row count and selected displacement and stress statistics in `result.csv` with a 5% relative tolerance. The [paper](https://arxiv.org/html/2609.16251v1) reports **0%** success for each of seven agents on the three finite element tasks.

<h2 id="carcrashnet">CarCrashNet · How do parts deform in a crash?</h2>

**The model receives a vehicle mesh and impact conditions.** It predicts node positions over time. The authors vary speed and selected panel thicknesses, then compare predictions with finite element results. They split cases separately for each vehicle. The table shows [mean test errors for CrashSolver](https://arxiv.org/html/2605.07098v1).

| Vehicle | Test cases | Position RMSE | Relative L2 error in displacement |
| --- | ---: | ---: | ---: |
| Toyota Yaris | 50 | 21.769 mm | 0.09043 |
| Dodge Neon | 25 | 32.763 mm | 0.08837 |
| Chevrolet Silverado | 15 | 61.536 mm | 0.17069 |

**Compare models on the same vehicle and metric.** GeoTransolver achieves a position RMSE of 21.773 mm on the Yaris. The difference is just 0.004 mm. The authors consider the models effectively tied on this measure. The [repository](https://github.com/Mohamedelrefaie/CarCrashNet) lists scores and release plans.

<h3 id="crashdefnet">CrashDefNet · Can the model predict peak force when a bumper beam hits a pole?</h3>

Test trajectory 127 in the [replay](https://stofe94.github.io/crash-def-net/results/bumper-beam-doe/) corresponds to [`run4`](https://huggingface.co/datasets/stofe94/OpenRadioss-BumperBeam-DoE135/blob/main/RAW_DATA/TEST/run4.zip) in the dataset. The [nominal geometry](https://arxiv.org/html/2612.18233v1#S2) uses 70% of the original thickness for all four shell properties. The beam and a 500 kg rigid body move at 5 m/s toward a fixed pole. The center of the beam strikes the pole. Following [Figure 10](https://arxiv.org/html/2612.18233v1#S5.F10), multiply the rigid body mass by its longitudinal acceleration. Take the maximum of the 10 ms moving average. [Supplementary Table S2](https://arxiv.org/html/2612.18233v1#Sx1.T2) lists both peaks. OpenRadioss gives **21 kN**. The model predicts **29 kN**.

The authors split [135 simulations](https://huggingface.co/datasets/stofe94/OpenRadioss-BumperBeam-DoE135) into 108 training, 13 validation and 14 test cases. Each test combines values of geometry, speed, thickness and pole position that appeared separately in training. The model starts from the undeformed structure. Each prediction supplies the input for the next 2 ms step. [Table 5 of the preprint](https://arxiv.org/html/2612.18233v1#S5.T5) reports the root mean square of the 3D distance between predicted and simulated node positions. Across 14 tests, this error averages **11.5 mm** over 50 steps and reaches **18.6 mm** at step 50.

<h2 id="fem-bench-v2">FEM-Bench v2 · Can the model test the code it writes?</h2>

**Models write finite element functions and tests in separate tasks.** The 17 problems include plasticity, plate bending and structural dynamics. A successful test must accept the reference implementation and reject every designated faulty version.

[Equations 2 and 3](https://arxiv.org/html/2611.21176v1#S3.SS3) describe test scoring. Each function submission passes or fails. Each test submission scores the fraction of successful cases, with zero for an empty submission. Average five trials per task and then the 17 task scores. [Table 4](https://arxiv.org/html/2611.21176v1#A1.T4) allows one generation per trial without execution feedback. Claude Fable 5.1 achieved **87.1%** function correctness and **49.9%** test success. GPT-6 Astra achieved **82.4%** and **82.6%** respectively. The [repository](https://github.com/erfanhamdi/FEM-Bench-v2) contains the framework and 33 earlier tasks. Full reproduction also requires the authors’ private tasks and experimental results.

<h2 id="cadfem-bench">CADFEM-Bench · Did the solver return the first buckling mode?</h2>

**Submit one Python script for offline replay.** It reads or builds the geometry, meshes the part and solves the problem. It returns values, meshes, fields and convergence records. [Version 1.9](https://huggingface.co/datasets/Conditiondark/cadfem-bench) includes 82 tasks with first buckling factors below 1.

**Check the mode number first.** The authors document [43 buckling failures](https://huggingface.co/datasets/Conditiondark/astra-cadfem-failures). GPT-6 Astra reported a higher mode as the first in 30 cases. Its script stopped in the other 13. The study used one generation per task. Most tolerances remain provisional.

<h2 id="carbench">CarBench · Can a model predict pressure on another body style?</h2>

**The model receives car geometry and predicts pressure at surface points.** Eleven models share the same DrivAerNet++ test vehicles. Compare side views and wheel pressures on the [project page](https://web.mit.edu/decode/www/carbench/). Then inspect the cross-category tests.

[Table 1](https://arxiv.org/html/2512.07847v2#Sx2.T1) and [Table 11](https://arxiv.org/html/2512.07847v2#Ax1.T11) compare two sets of AB-UPT weights on 1,154 test shapes. The original authors’ weights give a relative L2 error of **0.1358**. The CarBench team’s retrained model gives **0.1539**. This metric measures pressure error across the field. Lower values indicate closer agreement. [Evaluation code and checkpoint notes](https://github.com/Mohamedelrefaie/CarBench)

**Train on two body styles and predict pressure on a third.** In the [first three rows of Table 2](https://arxiv.org/html/2512.07847v2#Sx2.T2), the authors use 80% of the shapes from two styles for training. They use 20% for validation. They reserve the entire third style for testing and apply both models directly, without fine-tuning. The last two columns give the relative L2 error in surface pressure.

| Training styles | Test style | Training shapes | Test shapes | Transolver | Transolver++ |
| --- | --- | ---: | ---: | ---: | ---: |
| Fastback and notchback | Estateback | 5,388 | 1,386 | 0.2391 | 0.2182 |
| Estateback and fastback | Notchback | 5,374 | 1,403 | 0.1725 | 0.1729 |
| Estateback and notchback | Fastback | 2,231 | 5,332 | 0.4894 | 0.4988 |

**Choose a baseline from the row for your target style.** For estatebacks, start with Transolver++ because it has the lower error. For notchbacks, the difference is only 0.0004. Compare inference times on your hardware. For fastbacks, both errors approach 0.5 and the training set is the smallest. To isolate the effect of body style, repeat the comparison with equal training set sizes.

<h2 id="aerozoo">AeroZoo · What changes when the boundary conditions change?</h2>

**Inputs include boundary meshes, prescribed values, and fluid properties.** A model predicts interior or boundary fields. [AeroZoo](https://huggingface.co/datasets/nvidia/AeroZoo) provides 22 fixed splits. Hold out a shape family, domain type, or Reynolds number range to test generalization.

[Version 3 of the paper](https://arxiv.org/abs/2611.17152v3), dated December 24, 2026, compares three predictions on the random split. The authors report **mean velocity error** as a percentage of inlet speed.

| Prediction | Mean velocity error |
| --- | ---: |
| GeoTransolver with boundary conditions omitted | 89.8% |
| Uniform flow throughout the domain | 44.0% |
| GeoTransolver with boundary conditions supplied | 15.2% |

<h2 id="ground-wing">Ground-Wing · How does drag error change with the wing profile?</h2>

**Models predict the pressure coefficient and wall shear stress on the wing.** The evaluator integrates these fields to recover lift and drag coefficients. Hold profile and angle of attack fixed when comparing ride heights.

In [Tables 5 and 7](https://arxiv.org/html/2611.04571v1#S5.T5), AB-UPT has a mean percentage error of **0.89%** for drag coefficient on the main test set. Error reaches **4.51%** on unseen interpolated profiles. Both tests use the same training and validation sets. [Data and split files](https://huggingface.co/datasets/andreacenzato/Ground-Wing)

<h2 id="wingbench">WingBench · Which wing deserves the next CFD run?</h2>

**The goal is to increase the lift-to-drag ratio at a specified lift coefficient.** Agents adjust 38 wing parameters. Each episode allows up to 4,096 surrogate evaluations and 32 online CFD queries. Failed mesh or solver attempts consume queries.

The evaluator tests each wing at Mach 0.7853, 0.8195, and 0.8530. All three results must pass. The score is the geometric mean of the three lift-to-drag ratios. Compare the fraction of valid recommendations and the mean score among valid designs. [Table 5](https://arxiv.org/html/2611.28418v2#S6.T5) compares the three methods after four queries. At a target lift coefficient of 0.66, open-ended research delivered all ten designs. [Scoring protocol](https://arxiv.org/html/2611.28418v2) · [Replay](https://davidxia3.github.io/wingbench/) · [Code and records](https://github.com/davidxia3/wingbench)

**Why did the third query in A065 have no score?** Mesh generation failed. After four queries, the recommended design scored **25.34** in A065. At the same lift coefficient, the average across the ten recommendations was **27.83**.

The authors chose A065 for its large gain. Queries 5 to 32 belong to the extended study. The agent obtained 26 valid results from 32 queries. The first design scored **23.97** and the last scored **31.70**.

<a href="../../assets/examples/wingbench.zip" download>Download A065 wing parameters, flight conditions and scoring script ↓</a>. Open the `wingbench` directory and run `python3 replay.py`. Each row shows the score, the best score so far and the solver status.

<h2 id="hiliftaeroml">HiLiftAeroML · How accurate are pressure predictions near stall?</h2>

**Models predict surface and volume fields from a high-lift configuration and angle of attack.** The [official splits](https://huggingface.co/datasets/nvidia/HiLiftAeroML/blob/main/splits/README.md) test new geometry (`geometry`), extrapolation to high angles (`aoa`), and transfer from pre-stall to post-stall flow (`stall`).

[Table 6](https://arxiv.org/html/2605.19565v2#A4.T6) also reports separate fixed-angle experiments with 36 test cases each. GeoTransolver’s mean relative L2 error for surface pressure was **3.00%** at 12° and **11.65%** at 22°. The authors evaluate each complete surface, then weight all cases equally.

<h2 id="extfoambench">ExtFoamBench · How many completed cases pass all checks?</h2>

**The 100 tasks test execution, numerical quality, and requested quantities.** After the solver finishes, checks cover stability and agreement with reference values for quantities such as flow rate or bubble geometry. Acceptance requires all three checks.

[Table 1 of the EasyFoam paper](https://arxiv.org/html/2611.14525v1#S4.T1) uses DeepSeek-V4-Flash and OpenFOAM Foundation v13. Each count covers all 100 tasks. The first three counts measure separate checks. EasyFoam uses its initial skill library.

| Agent | Completed | Numerically sound | Requested quantities passed | Passed all |
| --- | ---: | ---: | ---: | ---: |
| MetaOpenFOAM 2.0 | 8 | 6 | 0 | 0 |
| Foam-Agent | 27 | 21 | 0 | 0 |
| ChatCFD | 13 | 11 | 0 | 0 |
| EasyFoam | 72 | 62 | 7 | **6** |

<h2 id="cae-bench">CAE-Bench · Can the same solver handle new conditions?</h2>

**The RC7 fluid mechanics track includes 43 tasks, 43 public cases, and 297 held-out cases.** An agent submits one program per task. For steady two-dimensional incompressible flow, cases can change the domain, viscosity, and boundaries. A case can request point pressure or average velocity over a region.

The grader checks each group of values with a weighted normalized root mean square error. It averages case scores within each task, then weights all 43 tasks equally. [Table 4](https://arxiv.org/html/2611.21273v2#S4.T4) reports **40.75** for GPT-6.2 Astra (medium), **26.15** for DeepSeek V4.1 Flash (high), and **14.13** for Qwen3.8-Flash (medium). These scores cover fluid mechanics only, out of 100. [RC7 tasks and grader](https://github.com/AXeonV/CAE-Bench)
