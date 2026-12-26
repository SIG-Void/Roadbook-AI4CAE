The linear model made larger errors at speeds above its training range. At 140 and 160 km/h, mean absolute error reached **23.21 kN** across the four training thicknesses from 2.0 to 3.5 mm. For 4.0 mm walls at 20 to 120 km/h, it was **3.17 kN**.

## Test two directions with one model

[Download 48 cases and code](../../assets/examples/tubes.zip). The model predicts peak force from wall thickness and crush speed. The maximum speed in the [training set](training.md) was 120 km/h. Interpolation and both extrapolation tests use the same fitted coefficients.

![Prediction errors for three sets of cases](../../assets/figures/error-en.svg "Each set has eight cases. OpenRadioss simulations supply the reference values.")

**The largest error occurred at 3.5 mm and 160 km/h.** In `results.csv`, filter for `split = speed` and `model = wall+speed`. Find case `cb_t3p5_v160`. The model predicted 428.56 kN against 464.87 kN in simulation, an underestimate of 36.31 kN. The `signed_error_kN` column gives the prediction minus the simulation value.

An underestimate can admit a design that exceeds the force limit. Prioritize high-speed cases with predictions just below the limit for simulation. The design margin and consequences of misclassification determine how many cases warrant another check.

## Does a flagged run explain the error?

The authors flagged `cb_t2p0_v160` as `OK-FLAG` after a 5.90% discrepancy in the reaction force check. Excluding that case raised the mean absolute error from 23.21 kN to 23.68 kN across the remaining seven cases.

## Which cases would help next?

Add simulations between the highest training speed and the target speed. Reserve a separate set of high-speed cases for testing. Compare errors on those same cases before and after retraining. This experiment varies wall thickness and speed. A change in material or cross section requires a separate test set.
