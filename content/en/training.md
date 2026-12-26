A linear model trained on 24 runs predicts peak crush force from wall thickness and platen speed. Mean absolute error reaches 3.17 kN for thicker walls and 23.21 kN at higher speeds. [Compare prediction errors and shortlists for 50 car shapes](screen.md)

## Run the experiment

Training and testing run on a CPU with Python 3.9 or later.

1. Download [the data, script and expected output](../../assets/examples/tubes.zip). Extract the archive and enter `tubes`.
2. Run `python3 fit.py`.
3. Open `results.csv`. Match rows by `split` and `model`. Check the mean and maximum absolute errors and the case with the largest error (`worst_case`).

[Bang and Shin](https://data.mendeley.com/datasets/995pmsk2b2/3) simulated axial crushing of aluminum tubes. The script reads the peak force in kN directly from their `PCF_raw_kN` column. [Recover two peaks from impulse records](crush.md)

## Which runs enter training?

The training set covers four wall thicknesses (2.0, 2.5, 3.0 and 3.5 mm). Each thickness has six plate speeds (20, 40, 60, 80, 100 and 120 km/h). Each test set has eight cases.

| Test | Thickness | Speed | Question |
| --- | --- | --- | --- |
| Interpolation | Four training values | 30 and 110 km/h | Can the model fill a gap? |
| Speed extrapolation | Four training values | 140 and 160 km/h | What happens at higher speeds? |
| Thickness extrapolation | 4.0 mm | Six training speeds plus 30 and 110 km/h | What happens with thicker walls? |

`fit.py` selects 48 named conditions and leaves the mesh study in the source table. The higher-speed split includes one flagged case, `cb_t2p0_v160`. The two-input model has a mean absolute error of 23.21 kN across eight cases and 23.68 kN across the seven unflagged cases.

**How can you verify all 48 peaks?** Download `data/fe_inputs.zip` from the authors’ dataset. Place the archive in `tubes`. Run `python3 fit.py --check-peaks fe_inputs.zip`. The script recovers force from the axial contact impulse in each T01 record. It calculates plate travel from speed and the time at the end of each interval.

With travel limited to each case’s `L_W0_mm`, all 48 peaks match the table within 0.00001 kN. Using the first 6 ms gives 47 matches. For `cb_t4p0_v110`, the peak within 133.07 mm of travel is 483.69 kN. The plate reaches 178.14 mm within those 6 ms, when the force reaches 505.29 kN.

## Compare three predictions

Take the absolute difference between prediction and simulation for each case. Average the differences within each test set. Adding platen speed reduces error at higher speeds from 32.28 to 23.21 kN. All values are in kN.

| Test | Training mean | Wall only | Wall and speed |
| --- | ---: | ---: | ---: |
| Interpolation | 58.56 | 3.01 | **2.73** |
| Higher speed | 66.10 | 32.28 | **23.21** |
| Thicker wall | 153.56 | 6.01 | **3.17** |

The last model fits `peak = intercept + a × thickness + b × speed`. The grid includes every combination of training speeds and wall thicknesses. This lets the script estimate slopes separately after centering both inputs. Recheck this condition when changing the split.

<h2 id="comparison">Compare predictions with simulations</h2>

At 3.5 mm and 160 km/h, the model predicts 428.56 kN. The simulation gives 464.87 kN, a difference of 36.31 kN. Signed error equals prediction minus simulation. Both bar scales run from 0 to 500 kN.

<div data-figure="predictions"></div>

[Inspect the largest errors](limits.md) · [Check the input records](data-procurement.md)
