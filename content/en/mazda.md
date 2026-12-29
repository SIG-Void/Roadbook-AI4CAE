Mazda and OpenAI used AI to reshape the panel between the grille and hood. In simulation, the local total pressure deficit fell by 12.8% relative to the production panel. Total vehicle drag increased.

## Why check the rear after changing the nose?

Flow separation at the nose dissipates energy. The team quantified this loss using the local total pressure deficit. The design constraints fixed the mounting points and limited how far the panel could extend. Astra revised and evaluated dozens of shapes with OpenFOAM in about 24 hours.

Mazda simulated the unsteady flow around the entire vehicle in STAR-CCM+. The pressure deficit at the nose remained lower. Higher-energy air flowed along the sides and disturbed the wake as it rounded the rear corners. The extra drag at the rear outweighed the reduction at the front. [OpenAI and Mazda, December 9, 2026](https://openai.com/index/mazda-openai-automotive-design-astra/)

<h2 id="where-did-9-3-and-8-come-from">How did the two studies estimate total drag reduction?</h2>

[OpenAI’s report](https://openai.com/index/mazda-openai-automotive-design-astra/) also describes two whole-vehicle studies. Each study compared a candidate against its own baseline. One used a longer flow simulation to estimate drag reduction. The other used a surrogate model.

| Study | Design method | Estimated drag reduction from baseline |
| --- | --- | --- |
| 2017 CX-5 | Four agent teams used an internal OpenAI model to explore changes to the nose, wheels, spoiler and rear corners. | A longer OpenFOAM run estimated **9.3%** lower total drag than the baseline. |
| Surrogate search | Astra ran over 1,200 design trials in four hours of active search. | The surrogate predicted an **8%** reduction for one candidate. |

Prediction accuracy compares estimated drag with simulated drag for the same design. [OpenAI’s comparison](https://openai.com/index/mazda-openai-automotive-design-astra/) used [DrivAerML](https://huggingface.co/datasets/neashton/drivaerml) simulations as the reference. Astra averaged 5.7% drag error when predicting from shape alone. A surrogate that Astra trained on 67 cars reduced the average error to 1.14%. With 400 cars, the average error fell to 0.95%.

![Mean drag error for direct prediction and two training sets](../../assets/figures/drag-en.svg "Mean drag prediction error relative to DrivAerML simulations.")

**The 0.95% figure measures prediction error. The 8% figure estimates drag reduction against a baseline.** OpenAI did not specify the full averaging formula. A [DrivAerML drag prediction experiment with 50 cars](screen.md#error) provides each design’s inputs, predictions and simulation values for calculating mean absolute percentage error.

<h2 id="crash">Energy absorption and peak force in a crash box</h2>

A crash box behind the bumper folds on impact. Mazda wanted to absorb more energy while limiting peak force on the vehicle. Astra reshaped a rectangular blank in Siemens NX and created the mesh in HyperMesh. The simulated folds guided each revision.

OpenAI reported that the revised design weighed less and absorbed nearly twice as much energy in simulation at the same peak force. An independent study provides [aluminum tube data](crush.md) for calculating peak force from contact impulse.

[Rank 904 rims by local and total drag](screen.md#rims) · [Design screening at IM Motors](cases.md#im) · [Vehicle drag research](papers.md#unidrag)
