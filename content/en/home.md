<h2 id="downloads">Download CAE benchmark traces and submissions</h2>

<div data-release></div>

<h2 id="research">Selected AI × CAE papers</h2>

**Structural mechanics**

- [Geely body optimization](papers.md#pick-geely)　The lighter body saved 7.5 kg. At two side-impact locations, simulated intrusion changed in the opposite direction from the prediction. Compare the baseline, prediction and verification values.
- [CrashDefNet](papers.md#pick-crashdefnet)　Training on consecutive frames smoothed the predicted force curve. Frame-by-frame geometry revealed more penetration into the rigid pole.
- [PFEM](papers.md#pick-pfem)　A neural network supplied the initial displacement for a finite element solver. Across 150 hyperelastic cases, the mean iteration count fell from 8.38 to 1.55 at the specified accuracy.

**Fluid mechanics and aerodynamics**

- [UniDrag](https://proceedings.mlr.press/v306/liu26cn.html)　The model predicts cumulative drag along the vehicle, surface pressure and the surrounding flow. These fields help locate the source of excess drag.
- [CarBench](papers.md#pick-carbench)　The authors compared two models on the same 1,154 car shapes. AB-UPT had lower relative surface pressure error on 88.6% of them.
- [NASA CRM](papers.md#pick-crm)　Researchers aligned wind tunnel measurements with a wing mesh before correcting surface pressure predictions. They measured the accuracy gain from each step.
- [WingBench](papers.md#pick-wingbench)　The agent has a limited budget for wing simulations. Updating candidates with simulation feedback increased successful searches from four to ten in ten trials.

[Ten papers with experimental results](papers.md#reading) · [All papers](papers.md)

<h2 id="quick-links">Site directory</h2>

| Topic | Quick links |
| --- | --- |
| Simulation | [Simulation workflow](guide.md) · [Input and output files](guide.md#node) · [Training samples](guide.md#handoff) |
| Research | [Papers](papers.md) · [Benchmarks and sample tasks](benchmarks.md) · [Tasks and scores](runs.md#questions) · [Why models lost points](runs.md#analysis) |
| Data and models | [Compare datasets](data.md#compare) · [Split training and test data](data-procurement.md) · [Model weights](models.md) · [Agents and plugins](agents.md) |
| Experiments | [Train a model to predict crush force](training.md) · [Screen car bodies for drag](screen.md) · [Score a task with Harbor](harbor.md) |
| Applications | [Industry in China](cases.md) · [Engineering blog](blog.md) · [Mazda and OpenAI](mazda.md) |
| Community | [Join on WeChat](about.md#wechat-group) · [Contribute](about.md#collaborate) |
