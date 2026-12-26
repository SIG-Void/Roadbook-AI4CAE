How does a lighter body change intrusion and acceleration in a frontal crash? When does a new wing shape reduce drag? Roadbook AI4CAE draws on [automotive and aerospace engineering in China](cases.md) to explore **AI for structural mechanics and fluid dynamics** through papers, benchmarks, datasets and tools.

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
<p>Replay 32 wing proposals from <a href="benchmarks.md#wingbench">WingBench A065</a>. Use front shares from two Chinese teams to calculate equivalent CLA at each axle.</p>
<ul>
<li><a href="../../assets/examples/wingbench.zip" download>WingBench A065 proposals and scores ↓</a></li>
<li><a href="../../assets/examples/chn-t1.zip" download>CHN-T1 measurements and script ↓</a></li>
<li><a href="../../assets/examples/racing.zip" download>Race car data, code and results ↓</a></li>
</ul>
</section>
</div>

## Selected AI × CAE benchmarks

Calculate ground clearance in the [ATLAS wind tunnel](benchmarks.md#atlas-meche-wind-tunnel-cfd). Design a [CADAgentBench nose wheel fork](benchmarks.md#design-nose-wheel-fork) with opposing loads at its bores. Check a wake in [CFDLLMBench V2](benchmarks.md#foambench) or predict material behavior in [Terminal-Bench Science](benchmarks.md#inelastic-constitutive-discovery).

[Explore 13 engineering tasks and their scoring rules →](benchmarks.md)

## Selected AI × CAE papers

- [Vehicle body lightweighting](https://www.journalase.com/CN/10.3969/j.issn.1674-8484.2025.01.003) (2025). Geely used a neural network to select panel thicknesses. The body lost 7.5 kg. In simulation, frontal intrusion fell by 1.9 mm and acceleration rose by 2.0 g. [Prediction and verification](cases.md#geely)
- [CrashDefNet](https://arxiv.org/html/2612.18233v1#S5.T5) (December 2026 preprint) predicts 50 steps of a bumper beam impact. Across 14 tests, node position error reached 18.6 mm at step 50. [Check peak force against the replay](benchmarks.md#crashdefnet)
- [UniDrag](https://proceedings.mlr.press/v306/liu26cn.html) (ICML 2026) tracks drag along a vehicle. Engineers can locate steep increases, examine the local pressure and flow, and choose a surface to modify. [Compare 904 rims](rims.md)
- [WingBench](https://arxiv.org/abs/2611.28418) (2026) limits how many flow simulations an agent can request. Each wing needs a lift-to-drag ratio at three Mach numbers. [Scoring](benchmarks.md#wingbench)

[Browse all papers →](papers.md)

## Where to start

| Engineering question | Start here | Try it |
| --- | --- | --- |
| Who checks what after a rear wing change? | [CAE workflow](workflow.md) | [Compare the aerodynamic balance of two cars](race.md) |
| Does a completed run give a reliable answer? | [Three checks for OpenFOAM](benchmarks.md#extfoambench) | [Review solver settings and results](design-review.md) |
| Which data can train a surrogate? | [Datasets](data.md) and [weights](models.md) | [Train a tube model on a CPU](training.md) |
| Can an agent handle a structural problem? | [Finite element tasks](benchmarks.md#cadworld) | [Run the Harbor example](harbor.md) |
| How can AI fit into an existing workflow? | [Agents and plugins](agents.md) | [Match software to files](tools.md) |

## Reading paths

### Where should the body shape change?

[IM Motors and EIT](cases.md#im) used predicted flow fields to identify regions for further analysis. [Mazda and OpenAI](mazda.md) traced added rear drag to a change at the nose. Together, the cases illustrate when to check the entire vehicle.

### How do you validate a structural prediction?

In [COMAC’s test](cases.md#comac), the panel buckled at 1,264 kN and failed at 1,492 kN. Use 1,264 kN to check a buckling prediction. [Simulation data quality](data-procurement.md) shows how to trace outputs to inputs, operating conditions and measurements.

## Engineering blog

[Crash forces](crush.md) · [Wheel drag](rims.md) · [Aerodynamic balance](race.md) · [Wing tests](wing.md) · [Mazda and OpenAI](mazda.md) · [All engineering notes →](blog.md)

[Contribute and collaborate →](about.md)
