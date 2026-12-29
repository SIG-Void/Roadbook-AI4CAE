A platen travels at 160 km/h as it crushes an aluminum tube with 3.5 mm walls. A linear model predicts a peak force of 428.56 kN. The simulation gives 464.87 kN. The training data include this wall thickness and cover speeds up to 120 km/h.

<h2 id="run-the-experiment">Download the data and run the peak force model</h2>

[Bang and Shin’s table](https://data.mendeley.com/datasets/995pmsk2b2/3) contains inputs and results for tube crushing simulations. The model predicts peak force `PCF_raw_kN` in kN from wall thickness `t_mm` and platen speed `v_kmph`. The script fits the model on 24 cases and tests it on another 24.

Training and testing run on a CPU with Python 3.9 or later.

1. Download [the data, script and reference results](../../assets/examples/tubes.zip). Extract the archive and enter `tubes`.
2. Run `python3 fit.py`. The script prints the results in the terminal. The archive includes `results.csv` for comparison.
3. Match the `speed` split and the `wall+speed` model in both outputs. The `mae_kN` value of 23.2092 is the mean absolute error for eight high-speed cases. The opening example, `cb_t3p5_v160`, appears under `worst_case`. Its absolute error, `max_error_kN`, is 36.3143.

Each row in `results.csv` summarizes one method on one test group. The last three columns describe the case with the largest absolute error. They give the prediction, the simulation value and the prediction minus the simulation value.

<h2 id="which-runs-enter-training">Which of the 48 cases train the model and which test it?</h2>

The training set covers four wall thicknesses (2.0, 2.5, 3.0 and 3.5 mm). Each thickness has six plate speeds (20, 40, 60, 80, 100 and 120 km/h). Each test set has eight cases.

| Test | Thickness | Speed | Question |
| --- | --- | --- | --- |
| Interpolation | Four training values | 30 and 110 km/h | Can the model fill a gap? |
| Speed extrapolation | Four training values | 140 and 160 km/h | What happens at higher speeds? |
| Thickness extrapolation | 4.0 mm | Six training speeds plus 30 and 110 km/h | What happens with thicker walls? |

The source table has 54 records. The script selects 48 combinations of wall thickness and speed by case ID. Four other rows compare meshes, and two have unparseable IDs.

In the `speed` group, case `cb_t2p0_v160` carries the `OK-FLAG` marker. The `speed-unflagged` rows report the results for the other seven cases. For the model using both wall thickness and speed, this changes the mean absolute error from 23.21 kN to 23.68 kN.

**Checking peak force against impulse records.** Training uses the peaks in the results table. To verify them, download `data/fe_inputs.zip` from the authors’ dataset. Place the archive in `tubes`. Run `python3 fit.py --check-peaks fe_inputs.zip`. The script recovers force from the axial contact impulse in each T01 record. It calculates plate travel from speed and the time at the end of each interval.

With travel limited to each case’s `L_W0_mm`, all 48 peaks match the table within 0.00001 kN. Using the first 6 ms gives 47 matches. For `cb_t4p0_v110`, the peak within 133.07 mm of travel is 483.69 kN. The plate reaches 178.14 mm within those 6 ms, when the force reaches 505.29 kN.

## Compare three predictions

Each cell gives the mean absolute error in kN. The first method always predicts the training mean of 327.58 kN. The second fits a linear model to wall thickness. The third also uses platen speed. All three methods use the same eight test cases in each row.

| Test | Mean predictor | Wall only | Wall and speed |
| --- | ---: | ---: | ---: |
| Interpolation | 58.56 | 3.01 | **2.73** |
| Higher speed | 66.10 | 32.28 | **23.21** |
| Thicker wall | 153.56 | 6.01 | **3.17** |

Fitting `wall+speed` to the 24 training cases gives the following equation. Use millimeters for thickness and km/h for platen speed. The predicted peak force is in kN.

**Peak force ≈ −13.19687 + 121.03255 × thickness + 0.11336822 × platen speed**

Substituting 3.5 mm and 160 km/h gives 428.56 kN, which is 36.31 kN below the simulation result.

Every training thickness has the same six speeds. This lets `fit.py` estimate the two slopes separately after centering the inputs. When changing the training split, check that every thickness still has the same set of speeds.

<h2 id="comparison">Compare predicted and simulated peak forces for 24 test cases</h2>

The chart shows the model with both inputs. The first column lists wall thickness and platen speed. Signed error equals prediction minus simulation. At 3.5 mm and 160 km/h, the error of −36.31 kN indicates an underestimate. Both bar scales run from 0 to 500 kN.

<div data-figure="predictions"></div>

[Compare errors outside the training range](crush.md#limits) · [Recover two peaks from impulse records](crush.md) · [Count cases in the 54 records](data-procurement.md#how-many-independent-cases-are-there)
