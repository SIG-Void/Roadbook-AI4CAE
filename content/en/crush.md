At 60 km/h, increasing the wall thickness from 2.0 to 2.5 mm raised the simulated **peak force in the first 6 ms** by 62.25 kN. This increase was about 26.4%. Both tubes had the same external dimensions.

<h2 id="force-at-the-moving-plate">How wall thickness affects crush force</h2>

[Bang and Shin](https://data.mendeley.com/datasets/995pmsk2b2/3) simulated axial crushing in OpenRadioss. A rigid plate compresses each AA6061-T6 aluminum tube at constant speed. Each tube measures 85 × 85 × 220 mm. The plot covers the first 6 ms, when the plate travels 100 mm.

![Crushing force over time for two tube walls](../../assets/figures/force-en.svg "Interface force during the first 6 ms. The dots mark the peaks.")

The horizontal axis above shows time. The area under each curve gives the contact impulse. To calculate work, use displacement on the horizontal axis. At constant plate speed, displacement equals speed times elapsed time. The area under the force–displacement curve gives the work done by the plate over that stroke.

A crash box absorbs energy as it deforms. Designers can compare energy absorption at a common limit on peak force transmitted to the body. [Mazda’s crash box](mazda.md#crash) illustrates this comparison.

## Recover force from impulse

[Download both impulse records and the peak force script](../../assets/harbor/crash-peak.zip). Extract the archive. Run `python3 solution/peak.py` in `crash-peak`. Each input file contains 600 rows. The columns `time_s` and `impulse_z_Ns` record sample time and cumulative contact impulse along the Z axis.

Divide each change in impulse by the elapsed time to obtain the average force for that interval. Compression has a negative sign in these records. Reverse the sign and divide by 1,000 to convert N to kN. The script reports the largest interval average and the time when that interval ended.

| Wall | Peak in the first 6 ms | Interval end |
| --- | ---: | ---: |
| 2.0 mm | 236.0701 kN | 0.2000281 ms |
| 2.5 mm | 298.3160 kN | 0.1000205 ms |

## Why keep the original time column?

The first intervals last 10.0683 μs and 10.0808 μs respectively. Assuming a fixed 10 μs step changes the forces. Both peaks in the first 6 ms match `PCF_raw_kN` for `cb_t2p0_v060` and `cb_t2p5_v060` in [the case table](../../assets/examples/tubes/p366_48_all.csv).

Both peaks occur in the first 100 mm of travel. The authors’ peak windows extend to about 105.62 and 113.77 mm respectively, as recorded in `L_W0_mm`.

For the [4.0 mm tube at 110 km/h](training.md), the table gives a peak of 483.69 kN within the first 133.07 mm. The peak in the first 6 ms was 505.29 kN at 178.14 mm of travel.

**The ranking reverses over the full simulation records.** The 2.0 mm tube reached 878.12 kN after 199.83 mm of travel. The 2.5 mm tube reached 529.23 kN after 187.83 mm. The simulations ended at different strokes. The 26.4% increase applies to the first 100 mm of travel for both tubes.

[Check peak forces and their timing in Harbor](harbor.md) · [Train a model to predict the peak](training.md)

<h2 id="limits">Testing new conditions with 48 tube simulations</h2>

The two curves showed how to read a peak. Keep the extraction rule consistent and train a model on several thicknesses and speeds. Test the two variables separately.

A linear model predicts peak crushing force from wall thickness and plate speed. Its errors relative to OpenRadioss simulations were larger at speeds above the training range. At 140 and 160 km/h with the four training thicknesses, mean absolute error reached **23.21 kN**. For 4.0 mm walls at 20 to 120 km/h, it was **3.17 kN**.

<h3 id="test-two-directions-with-one-model">Which increases prediction error more, higher speed or thicker walls?</h3>

[Download the 48 simulations and code](../../assets/examples/tubes.zip). The data include 24 training cases and 24 test cases. Each reference peak comes from `PCF_raw_kN`, with the upper limit on plate travel given by `L_W0_mm`. The [training set](training.md) covers four thicknesses from 2.0 to 3.5 mm and six speeds from 20 to 120 km/h.

All three tests use the same fitted coefficients. Interpolation uses the four training thicknesses at 30 and 110 km/h. Speed extrapolation uses those thicknesses at 140 and 160 km/h. Thickness extrapolation uses 4.0 mm walls at the six training speeds and the two interpolation speeds.

![Prediction errors for three sets of cases](../../assets/figures/error-en.svg "Each set has eight cases. OpenRadioss simulations supply the reference values.")

**This model’s largest absolute error across the 24 test cases occurred at 3.5 mm and 160 km/h.** In `results.csv`, filter for `split = speed` and `model = wall+speed`. Find case `cb_t3p5_v160`. The model predicted 428.56 kN against 464.87 kN in simulation, an underestimate of 36.31 kN. The `signed_error_kN` column gives the prediction minus the simulation value.

An underestimate can admit a design that exceeds the force limit. Prioritize high-speed cases with predictions just below the limit for simulation. The design margin and consequences of misclassification determine how many cases warrant another check.

<h3 id="does-a-flagged-run-explain-the-error">Does excluding the flagged case reduce prediction error?</h3>

In `p366_48_all.csv`, the authors marked `cb_t2p0_v160` as `OK-FLAG`. The 5.90% in `xchk_reaction_pct` measures a discrepancy in the simulation’s reaction force check.

For this case, the model predicted 247.01 kN and the simulation gave 266.92 kN. The absolute error of 19.91 kN was below the mean of 23.21 kN for all eight high-speed cases. Excluding this case raised the mean absolute error to 23.68 kN for the remaining seven cases.

<h3 id="which-cases-would-help-next">Which high-speed cases could improve the training set?</h3>

Add simulations between the highest training speed and the target speed. Reserve a separate set of high-speed cases for testing. Compare errors on those same cases before and after retraining. These simulations vary wall thickness and plate speed. A change in material or cross section requires a separate test set.
