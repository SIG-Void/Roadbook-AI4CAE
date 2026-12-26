Design 472 has the lowest simulated drag coefficient among 50 DrivAerML test designs. Kernel ridge regression ranks it second and five-nearest-neighbor regression ranks it fifth.

<h2 id="budget">How shortlist size affects selection</h2>

Each bar represents one design. The slider sets how many designs each model selects, starting with the lowest predicted drag coefficient (Cd). The comparison uses existing computational fluid dynamics (CFD) results for the selected designs.

<div data-lesson="screen"></div>

<h2 id="error">How close are the predictions to CFD?</h2>

Both models predict Cd from 16 shape parameters. Select a design to compare both predictions with CFD. All three use a reference area of 2.17 m². Rank 1 indicates the lowest Cd for that method.

<div data-lesson="screen" data-part="prediction"></div>

<p id="error-example">For design <span data-calc="run">472</span>, kernel ridge predicts <span data-calc="predicted">0.2367780</span> and CFD gives <span data-calc="ref">0.2336048</span>. The absolute difference is about <span data-calc="delta">0.0031732</span>. Dividing by the CFD value gives an absolute percentage error of <strong data-calc="percent">1.358%</strong>.</p>

The calculation uses unrounded values. Averaging these percentages across all 50 designs gives the mean absolute percentage error (MAPE). The five-neighbor model has a MAPE of **5.646%** and kernel ridge **0.953%**. A comparison with real vehicles requires wind tunnel or road measurements under matching conditions.

[OpenAI and Mazda](mazda.md) reported a mean prediction error of 0.95% in a separate study. The published account omits the full formula.

<h2 id="area">Why does one car have two Cd values?</h2>

The [files for design 472](https://huggingface.co/datasets/neashton/drivaerml/tree/5d448b209bf654503c64ce7261c34fa125f46392/run_472) report two drag coefficients for one simulation. One uses the vehicle’s frontal area and the other a fixed area.

The [drag equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-equation/) gives drag as dynamic pressure times Cd times the reference area A. Both records use the same drag force and the same dynamic pressure. Changing the reference area changes Cd while Cd × A stays constant.

| File for design 472 | Reference area A | Cd | Cd × A |
| --- | ---: | ---: | ---: |
| `force_mom_472.csv` | Vehicle frontal area, 1.936 m² | 0.2618401 | 0.5069224 m² |
| `force_mom_constref_472.csv` | Fixed area, 2.17 m² | 0.2336048 | 0.5069224 m² |

The file `geo_ref_472.csv` lists both areas. The experiment uses 2.17 m² for every design. At a common dynamic pressure, ranking by Cd then gives the same order as ranking by drag. Mixing reference areas would count a change in the coefficient definition as a prediction error.

<h2 id="surrogate">How the two surrogate models predict drag</h2>

A **surrogate model** uses previous simulations to estimate performance for new designs. Both models use the same 400 training samples, each with 16 shape parameters and one simulated Cd.

- **Five-nearest-neighbor regression (KNN)** finds the five closest training designs by Euclidean distance across 16 standardized parameters. The prediction is their mean Cd.
- **Kernel ridge regression** measures similarity to all 400 training designs using a Gaussian kernel. Training fits weights to the known Cd values. The prediction is the weighted sum of similarities plus the mean Cd of the training set.

Both models predict one Cd for the whole car. To locate a drag increase, compare surface pressure and wall shear stress for two designs under the same conditions. The [surface file](https://huggingface.co/datasets/neashton/drivaerml) `boundary_472.vtp` contains values on the car body. The volume mesh and flow field around the car are in `volume_472.vtu`. To reconstruct the file, concatenate `.00.part` and `.01.part` in that order, about 45.3 GB in total.

The tables and split definitions in the download are sufficient to reproduce the drag predictions. Training a model to predict surface pressure also requires local reference values. The [bar example](guide.md#handoff) compares training targets for a single value and a full field.

<h2 id="test">Reproduce the screening experiment</h2>

<p><a href="../../assets/examples/drag-screen.zip" download>Download the public data, training code and predictions for all 50 designs ↓</a></p>

Extract the archive and open the `drag-screen` directory. Use Python 3.9 or later. Install NumPy and run `python3 train.py`. The script regenerates `predictions.csv` in that directory. The script uses the [DrivAerML full split](https://huggingface.co/datasets/neashton/drivaerml/tree/5d448b209bf654503c64ce7261c34fa125f46392) with 400 training, 34 validation and 50 test cases. The input columns describe [changes to the baseline shape](https://arxiv.org/html/2408.11969v1#Sx3.F2). Run IDs only link records across files.

The script matches shape parameters from `geo_parameters_all.csv` with CFD values from `force_mom_constref_all.csv` by design ID. For design 472, all 16 values match the individual file `geo_parameters_472.csv`.

After excluding the ID, the training inputs form a 400 × 16 table. The first feature, `Vehicle_Length`, measures a change from the baseline length. Across the 400 training designs, its mean is about 51.534 and its standard deviation is about 116.233.

Design 472 belongs to the test set. Its raw value for `Vehicle_Length` is 154.044. Standardizing with the training statistics gives **(154.044 − 51.534) / 116.233 ≈ 0.882**. Each of the other 15 columns uses its own training mean and standard deviation.

The script compares 42 kernel ridge configurations on the validation set. A kernel width of 16 and a regularization coefficient of 0.0001 give the lowest mean absolute error. The test set measures prediction error and shortlist quality.

Find `run` 472 in `predictions.csv`. The `neighbors` field lists training designs 168, 111, 344, 101 and 232. Match these IDs to `run` in `data/force_mom_constref_all.csv`. Their mean `cd` is 0.25961674, the five-neighbor prediction for design 472.

In `predictions.csv`, `reference` is the CFD value. Sort by `knn` for the five-neighbor shortlist or `krr` for kernel ridge, starting with the lowest value.

| Shortlist size | Five nearest neighbors | Kernel ridge |
| --- | --- | --- |
| 2 | Designs 188 and 207. Lowest CFD Cd of 0.2356931. | Designs 207 and 472. Lowest CFD Cd of 0.2336048. |
| 5 | Includes four of the five lowest-drag designs. Omits 284. | Includes four of the five lowest-drag designs. Omits 222. |

These results apply to the DrivAerML baseline geometry and simulation conditions. [WingBench](benchmarks.md#wingbench) also limits the number of simulations for wing design.

Neil Ashton and colleagues published DrivAerML. The source data and derived results tables are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
