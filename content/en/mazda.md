Mazda and OpenAI reshaped the panel between the grille and hood. Local total pressure deficit fell by 12.8%, yet drag rose across the vehicle. Mazda’s engineers traced the effect to the wake.

## Why check the rear after changing the nose?

Flow separation at the nose costs energy. The team used local total pressure deficit to measure that loss. Mounting points stayed fixed and the panel had a limit on its extension. Astra evaluated dozens of shapes with OpenFOAM in about 24 hours. One shape reduced the local deficit by 12.8% against the production panel.

Mazda ran time-dependent simulations of the full vehicle in STAR-CCM+. The local improvement held. Higher-energy air traveled along the sides and curled around the rear, disturbing the wake. Added rear drag outweighed the gain at the front. [OpenAI and Mazda, December 9, 2026](https://openai.com/index/mazda-openai-automotive-design-astra/)

## Where did 9.3% and 8% come from?

[OpenAI’s report](https://openai.com/index/mazda-openai-automotive-design-astra/) gives separate results for a full vehicle simulation and a surrogate prediction.

| Study | Design changes | Evidence |
| --- | --- | --- |
| 2017 CX-5 | Four agent teams used an internal OpenAI model to explore changes to the nose, wheels, spoiler and rear corners. | A longer OpenFOAM run estimated **9.3%** lower total drag than the baseline. |
| Surrogate search | Astra explored over 1,200 design trials in four hours of active search. | The surrogate predicted **8%** lower total drag for a candidate. |

**How accurate were the drag predictions?** [OpenAI’s comparison](https://openai.com/index/mazda-openai-automotive-design-astra/) used simulations from [DrivAerML](https://huggingface.co/datasets/neashton/drivaerml) as the reference. Astra averaged 5.7% drag error when predicting from shape alone. A surrogate that Astra trained on 67 cars reduced the average error to 1.14%. With 400 cars, the average error fell to 0.95%.

![Mean drag error for direct prediction and two training sets](../../assets/figures/drag-en.svg "The first row shows direct predictions by Astra. The next two rows show predictions from surrogates trained on DrivAerML cases.")

<h2 id="crash">How do you balance crash box objectives?</h2>

A crash box behind the bumper folds on impact. Mazda wanted to absorb more energy while limiting peak force on the vehicle. Astra reshaped a rectangular blank in Siemens NX and created the mesh in HyperMesh. The simulated folds guided each revision.

OpenAI reported nearly twice the energy absorption in simulation at the same peak force and lower mass. [Practice with public tube data](crush.md) from an independent study.

[Rank 904 rims by local and total drag](rims.md) · [Design screening at IM Motors](cases.md#im) · [Vehicle drag research](papers.md#unidrag)
