Design 472 has the lowest simulated drag coefficient among 50 DrivAerML test cars. Five-nearest-neighbor regression ranks it fifth. Kernel ridge regression ranks it second. With only two simulations to spare, those three places decide whether design 472 makes the shortlist.

<h2 id="budget">Raise the simulation budget from two to five</h2>

Each model ranks the designs by predicted drag coefficient, lowest first. Each vertical bar represents one car. Reveal the existing simulation results for the shortlisted cars to find the one with the least drag.

<div data-lesson="screen"></div>

With five slots, each method picks four of the five best designs. Across all 50 cars, the mean absolute percentage error (MAPE) is **5.646%** for five-nearest-neighbor regression and **0.953%** for kernel ridge regression. Average error measures prediction accuracy. The shortlist shows which designs an engineer can find within a given simulation budget.

[OpenAI and Mazda](mazda.md) reported a mean prediction error of 0.95% in a separate study. The published account omits the full formula. The 0.953% here comes from the kernel ridge experiment below.

<h2 id="error">Calculate the error for one car</h2>

The [files for design 472](https://huggingface.co/datasets/neashton/drivaerml/tree/5d448b209bf654503c64ce7261c34fa125f46392/run_472) include 3D geometry, meshes and flow fields. The training script reads 16 shape parameters per design from `geo_parameters_all.csv`. The record for design 472 matches the individual file `geo_parameters_472.csv`. The models use these values to predict drag coefficient Cd at a fixed reference area. The CFD values come from `force_mom_constref_all.csv`.

<div data-lesson="screen" data-part="prediction"></div>

The table uses unrounded predictions to calculate errors.

For design 472, kernel ridge regression predicts 0.2367780. The simulation gives 0.2336048. Divide the absolute difference of about 0.0031732 by the simulated value to get **1.358%**. The arithmetic mean of these percentages across all 50 cars is the mean absolute percentage error (MAPE).

The reference values come from computational fluid dynamics (CFD) simulations. Comparing simulations with real vehicles requires wind tunnel or road measurements under matching conditions.

<h2 id="area">Why does one car have two Cd values?</h2>

The [drag equation](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-equation/) gives drag as dynamic pressure times Cd times the reference area A. Both rows below come from the same simulation. Drag and dynamic pressure are identical.

| File for design 472 | Reference area A | Cd | Cd × A |
| --- | ---: | ---: | ---: |
| `force_mom_472.csv` | Vehicle frontal area, 1.936 m² | 0.2618401 | 0.5069224 m² |
| `force_mom_constref_472.csv` | Fixed area, 2.17 m² | 0.2336048 | 0.5069224 m² |

The file `geo_ref_472.csv` lists both areas. The experiment uses 2.17 m² for every design. At a common dynamic pressure, ranking by Cd then gives the same order as ranking by drag. Mixing reference areas would count a change in the coefficient definition as a prediction error.

<h2 id="surrogate">From similar shapes to a surrogate model</h2>

Engineers often use past designs to estimate drag on a new car. A **surrogate model** uses pairs of simulation inputs and results to estimate performance for new designs. Both methods here serve that purpose.

- **Five-nearest-neighbor regression (KNN)** finds the five closest training designs by Euclidean distance across 16 standardized parameters. The prediction is their mean Cd.
- **Kernel ridge regression** measures similarity to all 400 training designs using a Gaussian kernel. Training fits weights to the known Cd values. The prediction is the weighted sum of similarities plus the mean Cd of the training set.

To locate a drag increase on the nose, examine the local pressure and wall shear stress. The [surface file](https://huggingface.co/datasets/neashton/drivaerml) `boundary_472.vtp` contains values on the car body. The volume mesh and flow field around the car are in `volume_472.vtu`. To reconstruct the file, concatenate `.00.part` and `.01.part` in that order, about 45.3 GB in total.

Predicting values at these locations requires different training targets and metrics from predicting a single Cd. [Follow one node from coordinates to results](guide.md#node)

<h2 id="test">Reproduce the screening experiment</h2>

<p><a href="../../assets/examples/drag-screen.zip" download>Download the public data, training code and predictions for all 50 designs ↓</a></p>

Extract the archive and open the `drag-screen` directory. Install NumPy and run `python3 train.py`. The script uses the [DrivAerML full split](https://huggingface.co/datasets/neashton/drivaerml/tree/5d448b209bf654503c64ce7261c34fa125f46392) with 400 training, 34 validation and 50 test cases. The input columns describe [changes to the baseline shape](https://arxiv.org/html/2408.11969v1#Sx3.F2). Run IDs only link records across files.

The training inputs form a 400 × 16 table, one row per design. In the first column, `Vehicle_Length`, the value 154.044 for design 472 describes a change from the baseline length. The training mean is about 51.534 and the standard deviation is about 116.233. The first model input is **(154.044 − 51.534) / 116.233 ≈ 0.882**. Each of the other 15 columns uses its own training mean and standard deviation.

The script compares 42 kernel ridge configurations on the validation set. A kernel width of 16 and a regularization coefficient of 0.0001 give the lowest mean absolute error. The test set measures prediction error and shortlist quality. The budget control replays the selection using existing simulation results.

These findings apply to the DrivAerML baseline geometry and simulation conditions. To compare selection strategies, fix the budget and measure the gap between the lowest shortlisted drag and the best simulated result. [WingBench limits on solver calls](benchmarks.md#wingbench)

Neil Ashton and colleagues published DrivAerML. The source data and derived results tables are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
