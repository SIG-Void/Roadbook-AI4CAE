A linear model predicts peak crushing force from wall thickness and plate speed. Its errors relative to OpenRadioss simulations were larger at speeds above the training range. At 140 and 160 km/h with the four training thicknesses, mean absolute error reached **23.21 kN**. For 4.0 mm walls at 20 to 120 km/h, it was **3.17 kN**.

## Test two directions with one model

[Download the 48 simulations and code](../../assets/examples/tubes.zip). The data include 24 training cases and 24 test cases. Each reference peak comes from `PCF_raw_kN`, with the upper limit on plate travel given by `L_W0_mm`. The [training set](training.md) covers four thicknesses from 2.0 to 3.5 mm and six speeds from 20 to 120 km/h.

All three tests use the same fitted coefficients. Interpolation uses the four training thicknesses at 30 and 110 km/h. Speed extrapolation uses those thicknesses at 140 and 160 km/h. Thickness extrapolation uses 4.0 mm walls at the six training speeds and the two interpolation speeds.

![Prediction errors for three sets of cases](../../assets/figures/error-en.svg "Each set has eight cases. OpenRadioss simulations supply the reference values.")

**This model’s largest absolute error across the 24 test cases occurred at 3.5 mm and 160 km/h.** In `results.csv`, filter for `split = speed` and `model = wall+speed`. Find case `cb_t3p5_v160`. The model predicted 428.56 kN against 464.87 kN in simulation, an underestimate of 36.31 kN. The `signed_error_kN` column gives the prediction minus the simulation value.

An underestimate can admit a design that exceeds the force limit. Prioritize high-speed cases with predictions just below the limit for simulation. The design margin and consequences of misclassification determine how many cases warrant another check.

## Does a flagged run explain the error?

In `p366_48_all.csv`, the authors marked `cb_t2p0_v160` as `OK-FLAG`. The 5.90% in `xchk_reaction_pct` measures a discrepancy in the simulation’s reaction force check.

For this case, the model predicted 247.01 kN and the simulation gave 266.92 kN. The absolute error of 19.91 kN was below the mean of 23.21 kN for all eight high-speed cases. Excluding this case raised the mean absolute error to 23.68 kN for the remaining seven cases.

## Which cases would help next?

Add simulations between the highest training speed and the target speed. Reserve a separate set of high-speed cases for testing. Compare errors on those same cases before and after retraining. These simulations vary wall thickness and plate speed. A change in material or cross section requires a separate test set.
