This page covers 15 benchmarks. The table highlights 13 tasks from four benchmarks and shows the results or criteria their authors published. SIGVoid independently tested two models on [105 tasks](runs.md#questions), including five ATLAS tasks and 100 CADAgentBench tasks.

| Benchmark and date | Selected tasks | Authors’ results or criteria |
| --- | --- | --- |
| [ATLAS Mechanical Engineering](#atlas) · Dec 21, 2026 | [Launch loads](#atlas-meche-launch-structural-response), [wind tunnel](#atlas-meche-wind-tunnel-cfd), [injectors](#atlas-meche-slot-burner) | Gemini 4 Neon averaged **77.5%** across three attempts at the wind tunnel task. |
| [CADAgentBench](#cadagentbench) · Dec 3, 2026 | [Axle carrier](#design-axle-carrier), [nose wheel fork](#design-nose-wheel-fork), [solar array hinge](#lightweight-solar-wing-hinge) | Across 100 design tasks, GPT-6.1 Sol achieved **98%** feasibility on visible loads and **70%** with held-out loads included. |
| [CFDLLMBench V2](#foambench) · Oct 2026 | [Square posts](#double-square-sa), [supersonic wedge](#wedge-sa), [offset cylinder](#cylinder-les) | Gemini 3.1 Pro with Foam-Agent 2.0 ran all 16 advanced cases. **15 passed**. |
| [Terminal-Bench Science](#constitutive) · Aug 2026 debut | [Materials](#inelastic-constitutive-discovery), [damage](#guided-wave-localization), [brackets](#machined-bracket-lightweighting), [bending](#steel-shell-bending) | Each of seven damage localization errors must be at most **20 mm**. |

[Compare GPT-6.2 Sol and GPT-6.3 Astra by round](runs.md#questions) · [Download traces and submissions](runs.md#downloads)

<details class="run-trace" id="coverage">
<summary>Which engineering tasks do these 13 examples cover?</summary>

| Task and examples | What the grader checks | Further checks for a real design |
| --- | --- | --- |
| Specify loads and report results · [Telescope launch](#atlas-meche-launch-structural-response) | Gravity, support reactions and mesh quality statistics in the report. | Recalculate the statistics from the mesh. Check whether the [mesh failed or the report omitted evidence](runs.md#launch). |
| Compare flow conditions · [Wind tunnel](#atlas-meche-wind-tunnel-cfd), [injectors](#atlas-meche-slot-burner) | Momentum loss with and without suction and [the difference](runs.md#wind). The injector task checks velocity at selected points and pressure loss. | Measure the improvement and compare it with measurement uncertainty. |
| Design load-bearing parts · [Axle carrier](#design-axle-carrier), [nose wheel fork](#score-fork) | Performance under visible and held-out loads. The fork tests include a reversed side load. | Estimate fatigue life under repeated loading from measured load histories. |
| Reduce mass · [Solar array hinge](#lightweight-solar-wing-hinge), [actuator brackets](#score-bracket) | Pin hole displacement after reducing hinge mass. The brackets must also withstand the loss of any one mounting bolt. | Measure prototype mass, hole position errors and deflection under load. |
| Set up flow simulations · [Square cylinders](#score-wake), [wedge](#wedge-sa), [offset cylinder](#cylinder-les) | Solver completion and field error near the reference end time. | To assess vibration of the square cylinders, compare forces over time. |
| Predict material and structural response · [Material models](#inelastic-constitutive-discovery), [shell bending](#steel-shell-bending) | Stress curves for new loading histories. Shell capacity after unloading and bending about a different axis. | Test new specimens after a change in material batch or shell manufacturing process. |
| Locate damage · [Composite plate](#guided-wave-localization) | An error of at most 20 mm in each of seven tests. | Assess damage extent and remaining strength before deciding on repairs. |

Each task tests part of an engineering workflow. For a [race car wing](guide.md#wing-loads), engineers transfer aerodynamic loads to the support model and check clearance after the support deflects. None of these 13 tasks tests both steps together.
</details>

<details class="run-trace" id="compare-models">
<summary>Scores for three models published by the ATLAS authors</summary>

On the [wind tunnel task](#atlas-meche-wind-tunnel-cfd), GPT-6.3 Astra averaged 64.6% across three runs. Claude Sonnet 5.5 averaged 76.1% and Gemini 4 Neon averaged 77.5%. The [three-task comparison](#atlas) uses the same rubric across models for each task. The [launch load error analysis](#score-launch) examines a separate attempt by Claude Fable 5.2.

SIGVoid independently tested GPT-6.3 Astra on the wind tunnel task from ATLAS v1.0.0. At `medium` reasoning effort, the model scored 32.8%, 42.1% and 57.2%, for a mean of **44.0%**. [View the three submissions and grading details](runs.md#atlas-meche-wind-tunnel-cfd)
</details>

Inspect the scores　[Launch loads](#score-launch) · [Nose fork](#score-fork) · [Square cylinders](#score-wake) · [Bracket](#score-bracket) · [Score a structural task locally](harbor.md)

<h2 id="atlas">ATLAS Mechanical Engineering · Scoring engineering reports</h2>

SIGVoid also tested [thermal stress in a nozzle](runs.md#atlas-meche-heated-nozzle-thermal-stress) and [a motor mount redesign](runs.md#atlas-meche-motor-mount-redesign). [Compare three rounds on five ATLAS tasks](runs.md?benchmark=atlas#questions) and inspect the rubric for each answer.

In one published response to the telescope launch task, Claude Fable 5.2 treated the 4 g launch acceleration as the entire load. It omitted gravity and reported 2,211 N. The rubric specifies a total vertical reaction at the four supports of 2,768.2 ± 10 N. [Official error analysis](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#h_gd-21)

The full benchmark contains 50 tasks. Handshake [released ten tasks](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/tree/v1.0.0/task-packs) on December 21, 2026. Handshake published the scores below. Each score averages three runs by one model on one task. Select a model and workflow cell in [Figure 3](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/) to see individual task scores. Expert times are estimates.

| Task and official preview | Expert time | GPT-6.3 Astra | Gemini 4 Neon | Claude Sonnet 5.5 |
| --- | ---: | ---: | ---: | ---: |
| [03 Telescope launch loads](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#task-mechanical-engineering-tasks:task-03) | About 16 h | 77.3% | 81.0% | 84.5% |
| [05 Wind tunnel with suction](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#task-mechanical-engineering-tasks:task-05) | About 16 h | 64.6% | 77.5% | 76.1% |
| [06 Slot burner flow](https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#task-mechanical-engineering-tasks:task-06) | About 12 h | 55.8% | 69.6% | 59.4% |

<h3 id="atlas-meche-launch-structural-response">03 · Telescope support reactions during launch</h3>

The [static analysis task ↓](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/resolve/v1.0.0/task-packs/atlas-meche-launch-structural-response.zip) includes `launch-structural-response_input.zip`. It contains a five-part STEP assembly and material data for aluminum and copper. Fix all four feet. Add a 1 kg secondary mirror and a 5 kg camera and sensor assembly to the structural mass. [Six reports and traces](runs.md#atlas-meche-launch-structural-response)

Submit a PDF describing the constraints and mesh quality. Tabulate the stress and equivalent strain extrema, maximum displacement and their locations. The 31 criteria have a total weight of 163. The target for maximum resultant displacement is 0.000091 m with a tolerance of ±2%. Its magnitude and location earn separate credit.

<details class="run-trace" id="score-launch">
<summary>Effect of gravity on criteria 9 and 27</summary>
<p>Number the criteria in <code>tests/rubric.json</code> from 1. Criterion 5 gives a nominal mass of 50.44 kg for the five structural parts. Criteria 9 and 10 specify gravity and upward launch acceleration. Include both attachments in the vertical force balance to calculate the total reaction at the four feet.</p>
<p><strong>(50.44 + 1 + 5) kg × (9.81 + 39.24) m/s² ≈ 2,768.4 N</strong>. Criterion 27 accepts 2,758.2 to 2,778.2 N.</p>
<p>The <a href="https://joinhandshake.com/research/ai/atlas-mechanical-engineering/#h_gd-21">authors’ account</a> gives 2,211 N, which falls 557.2 N below the target. Under the <a href="https://github.com/Handshake-AI-Research/gandalf-the-grader/blob/v1.0.2/src/gandalf/orchestrator.py#L633-L662">scoring code</a>, missing gravity costs 5 points on criterion 9. A reaction outside tolerance costs 9 points on criterion 27. If both fail, they cost <strong>14/163 ≈ 8.59%</strong> of the available score.</p>
<p>The archive in <code>solution/reference/</code> contains the expert’s PDF. The total score depends on the individual verdicts in <code>verifier/info.json</code>. The authors did not publish this file for the attempt.</p>
</details>

<h3 id="atlas-meche-wind-tunnel-cfd">05 · Minimum ground clearance in a wind tunnel</h3>

The [external flow task ↓](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/resolve/v1.0.0/task-packs/atlas-meche-wind-tunnel-cfd.zip) supplies `wind-tunnel-cfd_schematic.pdf`. Compare flow with and without suction. Omit heat transfer. Describe the numerical model and convergence in a PDF. Tabulate streamwise velocity at ten heights at the test section entrance. [Six reports and traces](runs.md#atlas-meche-wind-tunnel-cfd)

The 55 criteria have a total weight of 299. The rubric sets minimum clearance equal to the boundary layer thickness at the entrance, with a target of 33.1 ± 5 mm. Subtract the momentum loss with suction from the loss without suction. The target difference is 0.0421 ± 0.001 N/m.

<h3 id="atlas-meche-slot-burner">06 · Injector positions in a slot burner</h3>

The [internal flow task ↓](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering/resolve/v1.0.0/task-packs/atlas-meche-slot-burner.zip) supplies `slot-burner_schematic.pdf`. Use the flow field to select upper and lower injector positions. Describe the mesh and convergence in a PDF. Report streamwise velocity at eight probes and the added pressure drop. [Six reports and traces](runs.md#atlas-meche-slot-burner)

The 44 criteria have a total weight of 272. They check where shear stress changes sign on both walls and how turbulent kinetic energy varies. The target drop in mass-averaged total pressure is 61.2 ± 1 Pa.

**Scoring.** Each archive provides the task in `instruction.md` and the criteria in `tests/rubric.json`. For these tasks, divide the weight of satisfied criteria by the total weight. Missing deliverables score zero.

The [official instructions](https://github.com/Handshake-AI-Research/ATLAS-Mechanical-Engineering) require Harbor 0.28 or later. Each agent works independently for up to 12 hours with four CPU cores, 16 GiB of memory and no web access. Grading has a separate two-hour limit and uses `gpt-5.6-sol` by default. See `verifier/info.json` for individual decisions.

<h2 id="cadagentbench">CADAgentBench · Part design and lightweighting</h2>

[View 200 submissions for 100 design tasks](runs.md?benchmark=cad#questions) · [A ranking reversal](runs.md#hinge) · [77 reviewed runs](runs.md#cad-review)

The authors submitted the [first CADAgentBench paper](https://arxiv.org/abs/2612.06015v1) on December 3, 2026. The design track has 57 new designs and 43 weight reduction tasks. Agents submit `/app/submission.py`. Its `build(PARAMS_DEFAULT)` function must return one watertight solid. The [scoring system](https://github.com/cadagentbench/cadagentbench/blob/main/cadagentbench/guardrail.py#L204-L227) checks geometry, interfaces, visible loads and held-out loads. Feasible designs earn a [mass efficiency score](https://github.com/cadagentbench/cadagentbench#evaluation--metrics) equal to the reference mass divided by the submitted mass. Weight reduction tasks use the original mass as the reference. Failed submissions score zero.

**Feasibility** measures the share of designs that pass all required checks. Agents can run the visible cases repeatedly. The verifier checks stress, deflection and other limits under additional loads. [Table 8](https://arxiv.org/html/2612.06015v1) compares the same submissions under both conditions. [Evaluation code](https://github.com/cadagentbench/cadagentbench)

| Agent | Pass rate on visible loads | Pass rate including held-out loads |
| --- | ---: | ---: |
| GPT-6.1 Sol | 98% | 70% |
| Gemini 4 Argon | 84% | 61% |
| DeepSeek V4.1 Flash | 64% | 48% |

<h3 id="design-axle-carrier">Automotive · Cornering loads and displacement limits for the axle carrier</h3>

[`design-axle-carrier`](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/instruction.md) calls for a carrier that supports the rear wheel from one side. Preserve the two bearing seats and four frame holes in `interfaces.csv`. Keep the brake disc path clear. The [cornering loads](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/environment/axle_carrier/loads.csv) across both seats total −260.9 N along Y, 652.4 N along Z and −132,430.1 N·mm about X. The [specification](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/environment/axle_carrier/limits.csv) limits seat displacement relative to the mount to 1.44 mm. With attached hardware, the first natural frequency must reach 120 Hz. The [reference part](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-axle-carrier/tests/reference.json) weighs 519.0 g. [Both submissions and checks](runs.md#design-axle-carrier)

<h3 id="design-nose-wheel-fork">Aviation · Loads on the nose wheel fork at each axle bore</h3>

[`design-nose-wheel-fork`](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-nose-wheel-fork/instruction.md) calls for a light aircraft fork in 7075-T6 aluminum. Leave clearance for the tire in `tyre.step`. The [lateral load case LC3](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/design-nose-wheel-fork/environment/nose_wheel_fork/loads.csv) spans two rows of `loads.csv`. The left and right axle bores simultaneously carry +5,569.14 N and −714.84 N along Z, respectively. [Appendix F and Figure 11](https://arxiv.org/html/2612.06015v1#A6.F11) report that the twin-arch fork from Gemini 4 Argon passed four visible and six held-out cases. The 1,505.9 g reference and the 587.5 g submission give a mass efficiency score of **2.56**. [Both submissions and checks](runs.md#design-nose-wheel-fork)

<details class="run-trace" id="score-fork">
<summary>Reversed side loads and the mass efficiency score</summary>
<p>Open the <a href="https://huggingface.co/datasets/Leoxx/CADAgentBench/tree/7e0cc7fd7e81eb6e3a3ec5711c47fb14e9863a58/tasks/design-nose-wheel-fork/environment/nose_wheel_fork">STEP files and load table</a>. Compare both LC3 rows in <code>loads.csv</code> with <code>hv_side_right</code> in the <a href="https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/7e0cc7fd7e81eb6e3a3ec5711c47fb14e9863a58/tasks/design-nose-wheel-fork/tests/requirements.json#L463-L519">held-out cases</a>. The two bores exchange Z loads, keeping their sum at 4,854.30 N. Both Y loads reverse, changing their sum from −3,398 N to +3,398 N.</p>
<p>The verifier repeats each visible case with a 10% load increase. Reversing the side and steering loads adds two more cases. That gives four visible and six held-out cases. <a href="https://arxiv.org/html/2612.06015v1/fig_workspace.png">Figure 11(g–h)</a> shows the Gemini design and verdict. The <a href="https://github.com/cadagentbench/cadagentbench/blob/8a327bfb4a78d666751ab00a1a80aa91d150df62/cadagentbench/guardrail.py#L204-L227">scoring code</a> awards zero if any required check fails. The design passed, so the <a href="https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/7e0cc7fd7e81eb6e3a3ec5711c47fb14e9863a58/tasks/design-nose-wheel-fork/tests/reference.json">reference mass</a> gives <strong>1,505.863 ÷ 587.5 ≈ 2.56</strong>.</p>
<p>The public task supplies the inputs and verifier. Recomputing stresses requires the <code>submission.py</code> file from the Gemini run. The public archive omits that submission.</p>
</details>

<h3 id="lightweight-solar-wing-hinge">Spaceflight · Mass and pin bore displacement limits for the solar array hinge</h3>

[`lightweight-solar-wing-hinge`](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/instruction.md) supplies the [original design script](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/submission.py) for a solar array hinge on a 3U spacecraft. [Change request ECR-0118](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/wing_hinge/ecr-0118.md) calls for at least 32% less mass than the 17.9 g revision A. Keep all four mounting holes and the pin bore. The [load table](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/wing_hinge/loads.csv) specifies separate 368 N loads along X, Y and Z. The [design limits](https://huggingface.co/datasets/Leoxx/CADAgentBench/blob/main/tasks/lightweight-solar-wing-hinge/environment/wing_hinge/limits.csv) set a maximum mass of 12.2 g. Under the Y load, pin bore displacement relative to the mount must stay within 0.30 mm. Revision A reached 0.1299 mm under that load. [Both submissions and checks](runs.md#lightweight-solar-wing-hinge)

<h2 id="foambench">CFDLLMBench V2 · Errors in OpenFOAM flow fields</h2>

The third row of the [velocity plots](https://nithinsomu.github.io/cfdllmbench_v2/#geometry) shows the low-speed region between the posts and the wake behind the second post. Gemini 3.1 Pro with Foam-Agent 2.0 used 2,475 cells. The reference mesh had 4,200 cells. The case passed with a normalized mean squared error (NMSE) of **0.044**.

In the [October 2026 V2 evaluation](https://nithinsomu.github.io/cfdllmbench_v2/#results), this combination ran all 16 advanced FoamBench cases in OpenFOAM 10. **Fifteen passed.** FoamBench also has 110 basic cases. The table links to three advanced cases and their reference files. Each `usr_requirement` field contains the task description.

| Task | Conditions and limits | Reference files and checks |
| --- | --- | --- |
| [Double_Square_SA](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json#L2-L17) · Two square posts | Set the inlet speed to 1 m/s. Run `pimpleFoam` to 5 s with at most 5,000 cells. | Check both centers in `system/blockMeshDict`. Their x coordinates are 1.5 and 3.5. Both y coordinates are 1.25. |
| [wedge_SA](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json#L18-L33) · Supersonic wedge flow | Use normalized gas properties and the Spalart–Allmaras model. Run `rhoCentralFoam` to 0.2 s with at most 4,800 cells. | Check the `slip` condition on the wedge in `0/U`. Verify the 0.0001 s time step and 0.02 s output interval in `system/controlDict`. |
| [Cylinder_LES](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json#L34-L48) · Offset cylinder | Run a large eddy simulation to 2 s. Use a time step of 0.0025 s and at most 1,800 cells. | Check for `dynamicKEqn` in `constant/momentumTransport`. Verify that the inlet turbulent kinetic energy in `0/k` is 2 × 10⁻⁵ m²/s². |

The figure labels cases by geometry. The only case with two square posts matches the illustrated dimensions and reference cell count. The figure shows the cylinder but leaves its turbulence model unspecified. The wedge result is unavailable in this figure.

**Pass criteria.** The agent writes the case files, generates the mesh and runs the solver. Keep the case directory, solver log and field files for review. The [execution check](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/execution_report.py#L69-L84) looks for `End` in the log. The [error calculation](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/nmse_report.py#L38-L85) uses the output closest to the final reference time. It averages the NMSE across available fields common to both runs, including velocity, pressure, density and temperature. A [pass](https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/score_calculation.py#L12-L28) requires successful execution and a mean NMSE **below 0.1**.

<details class="run-trace" id="score-wake">
<summary>Square post geometry and wake errors</summary>
<p>Compare the third row of the <a href="https://nithinsomu.github.io/cfdllmbench_v2/img/advanced_geometry.webp">authors’ figure</a>. The middle panel shows Sonnet 3.5 with Foam-Agent 1.0 in 2025. It used 5,000 cells but omitted both posts, giving an NMSE of 0.76. On the right, Gemini 3.1 Pro with Foam-Agent 2.0 captured both posts and their wakes, with an NMSE of 0.044. The prompts and agent versions also changed between evaluations.</p>
<p>Download the <a href="https://raw.githubusercontent.com/NLR-Theseus/cfdllmbench/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/Dataset/FoamBench_advanced.json">advanced cases</a>. Run this example in the same directory with Python 3.8 or later to count the reference cells.</p>
<pre><code>import json, math, re
with open("FoamBench_advanced.json", encoding="utf-8") as f:
    mesh = json.load(f)["Double_Square_SA"]["system/blockMeshDict"]
blocks = re.findall(r"hex\s*\([^)]+\)\s*\(([\d\s]+)\)", mesh)
print(sum(math.prod(map(int, b.split())) for b in blocks))  # 4200</code></pre>
<p>The <a href="https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/nmse_report.py#L57-L85">error calculation</a> uses interpolation when cell counts differ. The <a href="https://github.com/NLR-Theseus/cfdllmbench/blob/40807ed0c3539561f4f06e513329998b85b5bade/FoamBench/score_calculation.py#L12-L28">scoring code</a> maps 0.76 to 0 points and 0.044 to 1 point. An NMSE from 0.1 up to but excluding 0.3 earns 0.5 points and fails. The published errors suffice to check both scores. Recomputing the errors requires each agent’s original flow fields. The figure provides images and error values.</p>
</details>

<h2 id="constitutive">Terminal-Bench Science · Materials, damage and structural design</h2>

The [August 2026 release, v0.1.0](https://github.com/harbor-framework/terminal-bench-science/releases/tag/v0.1.0), includes the material and damage localization tasks. The bracket and welded cylinder tasks come from a [later development revision](https://github.com/harbor-framework/terminal-bench-science/tree/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering).

<h3 id="inelastic-constitutive-discovery">Stress prediction under new loading histories</h3>

The [constitutive task](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/inelastic-constitutive-discovery/instruction.md) provides simulated uniaxial tests on 18 soft solids. Identify nonlinear viscoelasticity, the Mullins effect and the Payne effect. Predict nominal stress in MPa for new loading histories.

| File | Requirement |
| --- | --- |
| `mechanisms.json` | Check all three mechanisms for each of 18 materials. At least 49 of the 54 decisions must be correct. |
| `predictions.csv` | At least 62 of 72 predicted curves meet their individual error limits. |

The [verifier](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/inelastic-constitutive-discovery/tests/test_outputs.py) divides each curve’s root mean square error by its maximum absolute reference stress. It checks the file formats, finite values, initial stress and net work. All four tests must pass for a score of **1**.

<h3 id="guided-wave-localization">Damage localization in composite plates with guided waves</h3>

The [guided wave task](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/guided-wave-localization/instruction.md) supplies signals from one undamaged plate in `healthy_reference.npz`. The geometry file gives 12 sensor positions and 132 transmission paths. Plate dimensions and sensor positions may change. Submit `solution.py` to return the damage center coordinates in meters.

The [verifier](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/guided-wave-localization/tests/test_outputs.py) measures the distance between each prediction and the recorded position. Each of seven errors must be at most **20 mm**, approximately one sensor diameter. [Experimental setup](https://github.com/harbor-framework/terminal-bench-science/blob/f81afac4f11048e77a15dfc8fb1dbfb897fea0ce/tasks/engineering-sciences/mechanical-engineering/guided-wave-localization/README.md)

<h3 id="machined-bracket-lightweighting">Strength and mass limits for four actuator brackets</h3>

For the [actuator clevis task](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/instruction.md), submit `design.py`. The program reads each `spec.json` and writes a single solid in STEP format. The evaluator checks interfaces, three-axis machining, stress, deflection and mass. It tests the full bolt pattern and each possible single bolt loss. [All four parts must pass](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/README.md).

In [one GPT-6 Astra trial](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/authoring/evidence/astra-2026-10-29/README.md), all parts passed geometry, machining and mechanical checks. BRK-7764 weighed 205.851 g against a limit of 159.3 g. BRK-7795 weighed 310.377 g against 267.2 g. The recovered evaluation awarded **0**.

<details class="run-trace" id="score-bracket">
<summary>Excess mass of BRK-7764 from the STEP volume</summary>
<p>Read the density in the <a href="https://github.com/harbor-framework/terminal-bench-science/blob/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/tests/hidden/BRK-7764.json">part specification</a>. Find <code>volume_mm3</code> in the <a href="https://github.com/harbor-framework/terminal-bench-science/blob/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/authoring/evidence/astra-2026-10-29/verifier/evaluation-BRK-7764.json">evaluation record</a>. Multiplying 73,256.57 mm³ by 0.00281 g/mm³ gives about 205.851 g. This exceeds the limit by 46.551 g, or <strong>29.2%</strong>. With one bolt missing, the largest pin deflection was about 0.274 mm against a 0.300 mm limit. Only mass appears in <code>failures</code>.</p>
<p>The <a href="https://github.com/harbor-framework/terminal-bench-science/blob/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/authoring/evidence/astra-2026-10-29/results.csv">four-part summary</a> shows that BRK-7753 and BRK-7709 passed. BRK-7795 exceeded its limit by 16.2%. The <a href="https://github.com/harbor-framework/terminal-bench-science/blob/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/authoring/evidence/astra-2026-10-29/verifier/test-stdout.txt">test log</a> records seven passes and two failures. The <a href="https://github.com/harbor-framework/terminal-bench-science/blob/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/tests/test.sh#L39-L48">grading script</a> awards 1 point only if every test passes.</p>
<p>The authors recovered the interrupted evaluation using the original submission. They published the records and retained the model’s program and STEP files locally. Download the <a href="https://github.com/harbor-framework/terminal-bench-science/tree/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting">matching task revision</a>. Run the <a href="https://github.com/harbor-framework/terminal-bench-science/blob/bd23388f60df198357b8400fae83c7b66821a252/tasks/engineering-sciences/mechanical-engineering/machined-bracket-lightweighting/authoring/evidence/astra-2026-10-29/check_evidence.py">authors’ verification script</a> in the task directory to check the records.</p>
<pre><code>python3 authoring/evidence/astra-2026-10-29/check_evidence.py</code></pre>
</details>

<h3 id="steel-shell-bending">Bending capacity of a welded cylinder after unloading</h3>

The [welded cylinder task](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/steel-shell-bending/instruction.md) provides measured imperfections, wall thicknesses and material data. Apply combined axial and bending loads from `model.md` and `load_case.json`. Carry residual stress, deformation and plastic state through unloading and bending about a new axis.

Submit `response.json`. The [verifier](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/steel-shell-bending/tests/test_response.py) checks cycle work, residual reactions, moment and force curves, and local dent growth. Report the first moment peak followed by the specified drop. Supply evidence of the drop. If the full interval contains no qualifying peak, set `first_peak.status` to `not_detected`. [Numerical validation](https://github.com/harbor-framework/terminal-bench-science/blob/fc419feb6495613b40b4b8c7049ab93ca58087e0/tasks/engineering-sciences/mechanical-engineering/steel-shell-bending/README.md)

<h2 id="cadworld">CADWorld · Static analysis of a 200 N load in FreeCAD</h2>

**The agent receives a part and a loading diagram.** In [freecad-fem-001](https://github.com/Zdong104/CADWORLD/blob/main/evaluation_examples/examples/fem/freecad-fem-001.json), the agent selects AlMg3F24 in FreeCAD. It fixes one end and applies 200 N along the Y axis at the other. Gmsh creates a 3D mesh with sizes from 0.5 to 2 mm. CalculiX solves the model.

**The [verifier](https://github.com/Zdong104/CADWORLD/blob/main/desktop_env/evaluators/metrics/freecad_fem.py) checks both files.** It inspects analysis objects, constraints, meshes and result files inside the `.FCStd` archive. It also checks the row count and selected displacement and stress statistics in `result.csv` with a 5% relative tolerance. The [paper](https://arxiv.org/html/2609.16251v1) reports **0%** success for each of seven agents on the three finite element tasks.

<h2 id="carcrashnet">CarCrashNet · Node positions during a vehicle crash</h2>

**The model receives a vehicle mesh and impact conditions.** It predicts node positions over time. The authors vary speed and selected panel thicknesses, then compare predictions with finite element results. They split cases separately for each vehicle. The table shows [mean test errors for CrashSolver](https://arxiv.org/html/2605.07098v1).

| Vehicle | Test cases | Position RMSE | Relative L2 error in displacement |
| --- | ---: | ---: | ---: |
| Toyota Yaris | 50 | 21.769 mm | 0.09043 |
| Dodge Neon | 25 | 32.763 mm | 0.08837 |
| Chevrolet Silverado | 15 | 61.536 mm | 0.17069 |

GeoTransolver achieves a position RMSE of 21.773 mm on the Yaris. The difference from CrashSolver is 0.004 mm. The authors consider the models effectively tied on this measure. The [repository](https://github.com/Mohamedelrefaie/CarCrashNet) lists scores and release plans.

<h3 id="crashdefnet">CrashDefNet · Peak force during a bumper beam impact</h3>

Test trajectory 127 in the [replay](https://stofe94.github.io/crash-def-net/results/bumper-beam-doe/) corresponds to [`run4`](https://huggingface.co/datasets/stofe94/OpenRadioss-BumperBeam-DoE135/blob/main/RAW_DATA/TEST/run4.zip) in the dataset. The [nominal geometry](https://arxiv.org/html/2612.18233v1#S2) uses 70% of the original thickness for all four shell properties. The beam and a 500 kg rigid body move at 5 m/s toward a fixed pole. The center of the beam strikes the pole. Following [Figure 10](https://arxiv.org/html/2612.18233v1#S5.F10), multiply the rigid body mass by its longitudinal acceleration. Take the maximum of the 10 ms moving average. [Supplementary Table S2](https://arxiv.org/html/2612.18233v1#Sx1.T2) lists both peaks. OpenRadioss gives **21 kN**. The model predicts **29 kN**.

The authors split [135 simulations](https://huggingface.co/datasets/stofe94/OpenRadioss-BumperBeam-DoE135) into 108 training, 13 validation and 14 test cases. Each test combines values of geometry, speed, thickness and pole position that appeared separately in training. The model starts from the undeformed structure. Each prediction supplies the input for the next 2 ms step. [Table 5 of the preprint](https://arxiv.org/html/2612.18233v1#S5.T5) reports the root mean square of the 3D distance between predicted and simulated node positions. Across 14 tests, this error averages **11.5 mm** over 50 steps and reaches **18.6 mm** at step 50.

<h2 id="fem-bench-v2">FEM-Bench v2 · Accuracy of finite element functions and tests</h2>

**Models write finite element functions and tests in separate tasks.** The 17 problems include plasticity, plate bending and structural dynamics. A successful test must accept the reference implementation and reject every designated faulty version.

[Equations 2 and 3](https://arxiv.org/html/2611.21176v1#S3.SS3) describe test scoring. Each function submission passes or fails. Each test submission scores the fraction of successful cases, with zero for an empty submission. Average five trials per task and then the 17 task scores. [Table 4](https://arxiv.org/html/2611.21176v1#A1.T4) allows one generation per trial without execution feedback. Claude Fable 5.1 achieved **87.1%** function correctness and **49.9%** test success. GPT-6 Astra achieved **82.4%** and **82.6%** respectively. The [repository](https://github.com/erfanhamdi/FEM-Bench-v2) contains the framework and 33 earlier tasks. Full reproduction also requires the authors’ private tasks and experimental results.

<h2 id="cadfem-bench">CADFEM-Bench · Identification of the first buckling mode</h2>

**Submit one Python script for offline replay.** It reads or builds the geometry, meshes the part and solves the problem. It returns values, meshes, fields and convergence records. [Version 1.9](https://huggingface.co/datasets/Conditiondark/cadfem-bench) includes 82 tasks with first buckling factors below 1.

The authors document [43 buckling failures](https://huggingface.co/datasets/Conditiondark/astra-cadfem-failures). GPT-6 Astra reported a higher mode as the first in 30 cases. Its script stopped in the other 13. The study used one generation per task. Most tolerances remain provisional.

<h2 id="carbench">CarBench · Surface pressure prediction across body styles</h2>

**The model receives car geometry and predicts pressure at surface points.** Eleven models share the same DrivAerNet++ test vehicles. The [project page](https://web.mit.edu/decode/www/carbench/) shows pressure distributions along the body sides and near the wheels. The transfer tests group vehicles by body style.

[Table 1](https://arxiv.org/html/2512.07847v2#Sx2.T1) and [Table 11](https://arxiv.org/html/2512.07847v2#Ax1.T11) compare two sets of AB-UPT weights on 1,154 test shapes. The original authors’ weights give a relative L2 error of **0.1358**. The CarBench team’s retrained model gives **0.1539**. This metric measures pressure error across the field. Lower values indicate closer agreement. [Evaluation code and checkpoint notes](https://github.com/Mohamedelrefaie/CarBench)

**The models train on two body styles and predict pressure on a third.** In the [first three rows of Table 2](https://arxiv.org/html/2512.07847v2#Sx2.T2), the authors use 80% of the shapes from two styles for training. They use 20% for validation. They reserve the entire third style for testing and apply both models directly, without fine-tuning. The last two columns give the relative L2 error in surface pressure.

| Training styles | Test style | Training shapes | Test shapes | Transolver | Transolver++ |
| --- | --- | ---: | ---: | ---: | ---: |
| Fastback and notchback | Estateback | 5,388 | 1,386 | 0.2391 | 0.2182 |
| Estateback and fastback | Notchback | 5,374 | 1,403 | 0.1725 | 0.1729 |
| Estateback and notchback | Fastback | 2,231 | 5,332 | 0.4894 | 0.4988 |

On estatebacks, Transolver++ has 0.0209 less error than Transolver. On notchbacks, Transolver has 0.0004 less error. If speed also matters, compare inference times on the same hardware.

Both errors approach 0.5 on fastbacks. That test used 2,231 training shapes, compared with over 5,000 in each of the other two tests. Isolating the effect of body style requires equal training set sizes.

<h2 id="aerozoo">AeroZoo · Effect of boundary conditions on velocity error</h2>

**Inputs include boundary meshes, prescribed values, and fluid properties.** A model predicts interior or boundary fields. [AeroZoo](https://huggingface.co/datasets/nvidia/AeroZoo) provides 22 fixed splits. Hold out a shape family, domain type, or Reynolds number range to test generalization.

[Version 3 of the paper](https://arxiv.org/abs/2611.17152v3), dated December 24, 2026, compares three predictions on the random split. The authors report **mean velocity error** as a percentage of inlet speed.

| Prediction | Mean velocity error |
| --- | ---: |
| GeoTransolver with boundary conditions omitted | 89.8% |
| Uniform flow throughout the domain | 44.0% |
| GeoTransolver with boundary conditions supplied | 15.2% |

<h2 id="ground-wing">Ground-Wing · Drag coefficient errors for new wing profiles</h2>

**Models predict the pressure coefficient and wall shear stress on the wing.** The evaluator integrates these fields to recover lift and drag coefficients. Hold profile and angle of attack fixed when comparing ride heights.

In [Tables 5 and 7](https://arxiv.org/html/2611.04571v1#S5.T5), AB-UPT has a mean percentage error of **0.89%** for drag coefficient on the main test set. Error reaches **4.51%** on unseen interpolated profiles. Both tests use the same training and validation sets. [Data and split files](https://huggingface.co/datasets/andreacenzato/Ground-Wing)

<h2 id="wingbench">WingBench · Wing optimization with a fixed CFD budget</h2>

**The goal is to increase the lift-to-drag ratio at a specified lift coefficient.** Agents adjust 38 wing parameters. Each run allows up to 4,096 surrogate evaluations and 32 online computational fluid dynamics (CFD) queries. A mesh or solver failure still consumes a query.

Each query submits one wing. The evaluator checks results at Mach 0.7853, 0.8195 and 0.8530. If all three pass, the wing scores the geometric mean of its three lift-to-drag ratios.

[Table 5](https://arxiv.org/html/2611.28418v2#S6.T5) compares three methods after four queries. It reports the fraction of valid recommendations and the mean score of those recommendations. At a target lift coefficient of 0.66, open-ended research returned valid designs in all ten runs. Their mean score was **27.83**. [Scoring protocol](https://arxiv.org/html/2611.28418v2) · [Replay](https://davidxia3.github.io/wingbench/) · [Code and records](https://github.com/davidxia3/wingbench)

**A065 was one of those ten runs.** The first query scored **23.97**. Mesh generation failed on query 3. After query 4, the recommended design scored **25.34**.

The authors chose A065 to illustrate a large gain in the extended study. The extension covered queries 5 through 32. Query 32 scored **31.70**. The 32 queries covered 31 distinct geometries and yielded 26 scores. The six remaining queries had one mesh failure, three timeouts and two inconclusive results due to infrastructure issues.

<a href="../../assets/examples/wingbench.zip" download>Download A065 wing parameters, flight conditions and scoring script ↓</a>. Open the `wingbench` directory and run `python3 replay.py`. The script recomputes scores from the recorded lift and drag coefficients. In `results.csv`, `score` gives the query score or remains blank for an unscored query. The `best_so_far` column tracks the highest score to date. The `reason` column records solver status.

<h2 id="hiliftaeroml">HiLiftAeroML · Surface pressure prediction near stall</h2>

**Models predict surface and volume fields from a high-lift configuration and angle of attack.** The [official splits](https://huggingface.co/datasets/nvidia/HiLiftAeroML/blob/main/splits/README.md) test new geometry (`geometry`), extrapolation to high angles (`aoa`), and transfer from pre-stall to post-stall flow (`stall`).

[Table 6](https://arxiv.org/html/2605.19565v2#A4.T6) also reports separate fixed-angle experiments with 36 test cases each. GeoTransolver’s mean relative L2 error for surface pressure was **3.00%** at 12° and **11.65%** at 22°. The authors evaluate each complete surface, then weight all cases equally.

<h2 id="extfoambench">ExtFoamBench · Solver completion, numerical quality and physical results</h2>

**The 100 tasks test execution, numerical quality, and requested quantities.** After the solver finishes, checks cover stability and agreement with reference values for quantities such as flow rate or bubble geometry. Acceptance requires all three checks.

[Table 1 of the EasyFoam paper](https://arxiv.org/html/2611.14525v1#S4.T1) uses DeepSeek-V4-Flash and OpenFOAM Foundation v13. Each column counts tasks out of 100. With its initial skill library, EasyFoam met the physical targets on seven tasks. Six of those also passed execution and numerical checks.

| Agent | Completed | Numerically sound | Requested quantities passed | Passed all |
| --- | ---: | ---: | ---: | ---: |
| MetaOpenFOAM 2.0 | 8 | 6 | 0 | 0 |
| Foam-Agent | 27 | 21 | 0 | 0 |
| ChatCFD | 13 | 11 | 0 | 0 |
| EasyFoam | 72 | 62 | 7 | **6** |

<h2 id="cae-bench">CAE-Bench · Solver scores on held-out flow cases</h2>

**The RC7 fluid mechanics track includes 43 tasks, 43 public cases, and 297 held-out cases.** An agent submits one program per task. For steady two-dimensional incompressible flow, cases can change the domain, viscosity, and boundaries. A case can request point pressure or average velocity over a region.

The grader checks each group of values with a weighted normalized root mean square error. It averages case scores within each task, then weights all 43 tasks equally. [Table 4](https://arxiv.org/html/2611.21273v2#S4.T4) reports **40.75** for GPT-6.2 Astra (medium), **26.15** for DeepSeek V4.1 Flash (high), and **14.13** for Qwen3.8-Flash (medium). These scores cover fluid mechanics only, out of 100. [RC7 tasks and grader](https://github.com/AXeonV/CAE-Bench)
