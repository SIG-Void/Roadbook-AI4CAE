# DrivAerML · Screening 50 car shapes

Run `python3 train.py` with Python 3.9 or later and NumPy. The script trains both regressors and rewrites `predictions.csv` offline.
Each row covers one test design. `reference` is the simulated drag coefficient at a fixed reference area. Lower values rank first.
`knn` and `krr` are predictions. `neighbors` lists the five closest training IDs in order of distance.

Sort by either prediction and keep the first two rows. Kernel ridge includes the lowest-drag design, run 472.
Five-neighbor regression first includes run 472 at rank 5. Each method finds four of the five lowest-drag designs in its top five.

## Reproduce the comparison

- Join `geo_parameters_all.csv` with `force_mom_constref_all.csv` by run ID. Only the 16 shape parameters enter the models.
- Use `full` from `splits/manifest.json`. Standardize each feature using the 400 training designs. Set aside 34 validation and 50 test designs.
- Average the reference values of the five nearest training designs using Euclidean distance in standardized coordinates.
- For kernel ridge, center the training targets and select the Gaussian width and penalty by validation mean absolute error.
  The selected width is 16 and the penalty is 0.0001.
- For each test case, divide the absolute prediction error by its reference value. Average these ratios and multiply by 100.
  The mean absolute percentage errors are 5.646% for five neighbors and 0.953% for kernel ridge.

The comparison uses archived CFD results for variations of the same base car under the dataset’s flow conditions.
It evaluates one drag coefficient per design. Flow fields, other car families and solver runtime require separate tests.

## Sources and license

Neil Ashton et al. (2024), [DrivAerML: High-Fidelity Computational Fluid Dynamics Dataset for Road-Car External Aerodynamics](https://arxiv.org/abs/2408.11969).
The three files under `data/` match the [published dataset and split manifest](https://huggingface.co/datasets/neashton/drivaerml/tree/5d448b209bf654503c64ce7261c34fa125f46392).
SIGVoid derived the test table by joining the source records, fitting both models and sorting by reference drag.
The original data and derived table use [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
