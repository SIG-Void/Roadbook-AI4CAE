[Geely](cases.md#geely) used neural networks to select panel thicknesses. [COMAC](cases.md#comac) tested a fuselage panel in compression.<br><span class="quick-examples">[Simulation files](guide.md) · [Drag screening](screen.md) · [Frame impact](workflow.md#impact) · [Airfoil flow](wing.md#airfoil) · [Wing box stress](wing.md#wingbox) · [Prediction errors](training.md#comparison)</span>

<h2 id="downloads">Agent records and engineering examples</h2>

<div class="trace-downloads">
<section>
<h3><a href="crush.md">Structures · Crash box</a></h3>
<p>Recover the peak force in the first 6 ms of two impulse records. Train on 24 cases and test thicker walls and higher plate speeds.</p>
<ul>
<li><a href="../../assets/harbor/crash-peak.zip" download>Time histories, code and Harbor verifier ↓</a></li>
<li><a href="../../assets/examples/tubes.zip" download>48 cases, training script and results ↓</a></li>
</ul>
</section>
<section>
<h3><a href="wing.md">Aerodynamics · Aircraft and race cars</a></h3>
<p>Replay 32 wing proposals from <a href="benchmarks.md#wingbench">WingBench A065</a>. Use each race car’s total CLA and front downforce share to calculate equivalent CLA at each axle.</p>
<ul>
<li><a href="../../assets/examples/wingbench.zip" download>WingBench A065 proposals and scores ↓</a></li>
<li><a href="../../assets/examples/chn-t1.zip" download>CHN-T1 measurements and script ↓</a></li>
<li><a href="../../assets/examples/racing.zip" download>Race car data, code and results ↓</a></li>
</ul>
</section>
<section>
<h3><a href="guide.md#node">Structures · Bar in tension</a></h3>
<p>The bar extends 0.10 mm under 7,000 N. Node IDs link the input file to the results.</p>
<ul><li><a href="../../assets/examples/bar.zip" download>Model, results and mesh export script ↓</a></li></ul>
</section>
<section>
<h3><a href="screen.md#budget">Aerodynamics · Drag screening</a></h3>
<p>Among 50 designs, the one with the lowest simulated drag ranks second with kernel ridge and fifth with five neighbors.</p>
<ul><li><a href="../../assets/examples/drag-screen.zip" download>DrivAerML tables, training code and predictions ↓</a></li></ul>
</section>
</div>

## Selected AI × CAE benchmarks

An [ATLAS Mechanical Engineering](benchmarks.md#score-launch) submission omitted gravity and missed the reaction target by 557.2 N. [CADAgentBench](benchmarks.md#score-fork) checks the same nose fork with the landing load reversed.

A [CFDLLMBench V2](benchmarks.md#score-wake) solution met the cell budget but omitted both square cylinders. In [Terminal-Bench Science](benchmarks.md#score-bracket), four brackets passed the strength checks and still scored zero overall.

[Explore 13 engineering tasks and their scoring rules →](benchmarks.md)

## Selected AI × CAE papers

- [Vehicle body lightweighting](https://doi.org/10.3969/j.issn.1674-8484.2025.01.003) (2025). Geely used a neural network to select panel thicknesses. The body lost 7.5 kg. In simulation, frontal intrusion fell by 1.9 mm and acceleration rose by 2.0 g. [Prediction and verification](cases.md#geely)
- [CrashDefNet](https://arxiv.org/html/2612.18233v1#S5.T5) (December 2026 preprint) predicts 50 steps of a bumper beam impact. Across 14 tests, node position error reached 18.6 mm at step 50. [Check peak force against the replay](benchmarks.md#crashdefnet)
- [UniDrag](https://proceedings.mlr.press/v306/liu26cn.html) (ICML 2026) tracks drag along a vehicle. Engineers can locate steep increases, examine the local pressure and flow, and choose a surface to modify. [Compare 904 rims](rims.md)
- [WingBench](https://arxiv.org/abs/2611.28418) (2026) limits how many flow simulations an agent can request. Each wing needs a lift-to-drag ratio at three Mach numbers. [Scoring](benchmarks.md#wingbench)

[Browse all papers →](papers.md)

## Where to start

| Engineering task | Method | Example or tool |
| --- | --- | --- |
| Check nodal displacement | [Inputs, meshes and fields](guide.md#mesh) | [One node in four files](guide.md#node) |
| Screen car shapes | [Drag prediction errors](screen.md#error) | [Compare two shortlists](screen.md#budget) |
| Calculate wing loads and support deflection | [CAE workflow](workflow.md) | [Compare the aerodynamic balance of two cars](race.md) |
| Review an agent’s simulation | [Three checks for OpenFOAM](benchmarks.md#extfoambench) | [Review solver settings and results](design-review.md) |
| Select training data for a surrogate | [Datasets](data.md) and [weights](models.md) | [Train a tube model on a CPU](training.md) |
| Test structural modeling skills | [Finite element tasks](benchmarks.md#cadworld) | [Run the Harbor example](harbor.md) |
| Connect AI to simulation software | [Agents and plugins](agents.md) | [Match software to files](tools.md) |

## Reading paths

<h3 id="where-should-the-body-shape-change">Front panel changes and vehicle drag</h3>

[IM Motors and its partners](cases.md#im) use predicted flow fields to locate drag sources before running full vehicle simulations. [Mazda and OpenAI](mazda.md) reduced local total pressure loss at the nose by 12.8%. Added rear drag exceeded the saving at the front.

<h3 id="how-do-you-validate-a-structural-prediction">Panel buckling and failure</h3>

[COMAC’s panel](cases.md#comac) buckled at 1,264 kN and failed at 1,492 kN. The first slope change at gauge B-8 gives the reference buckling load of 1,264 kN. [Check the test conditions and measurements](data-procurement.md)

## Engineering blog

[Crash forces](crush.md) · [Wheel drag](rims.md) · [Aerodynamic balance](race.md) · [Wing tests](wing.md) · [Mazda and OpenAI](mazda.md) · [All engineering notes →](blog.md)

[Contribute and collaborate →](about.md)
