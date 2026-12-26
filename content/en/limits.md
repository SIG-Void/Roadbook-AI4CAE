The same linear model gave a mean absolute error of **3.17 kN** for 4.0 mm walls at 20 to 120 km/h. At 140 and 160 km/h, the error averaged **23.21 kN** for the four training thicknesses from 2.0 to 3.5 mm.

## Test two directions with one model

[Download 48 cases and code](../../assets/examples/tubes.zip). The model uses thickness and speed to predict peak force. Training speeds reach 120 km/h. All three tests use the same coefficients. [Training split](training.md)

![Prediction errors for three sets of cases](../../assets/figures/error-en.svg "Each set has eight cases. OpenRadioss simulations supply the reference values.")

**The model underestimated peak force by 36.31 kN at 3.5 mm and 160 km/h.** Find the `wall+speed` row for `speed` in `results.csv`. The largest error occurred in `cb_t3p5_v160`. The model predicted 428.56 kN. The simulation gave 464.87 kN. The `signed_error_kN` column gives the prediction minus the simulation value.

Repeat the simulation for high-speed designs with predictions just below the force limit. Consider the design margin and the cost of a wrong decision when choosing how many designs to check.

## Does a flagged run explain the error?

For `cb_t2p0_v160`, the authors recorded a 5.90% reaction discrepancy and marked it `OK-FLAG`. Removing it gives a mean absolute error of 23.68 kN over seven cases. High speeds remain the difficult region.

## Which cases would help next?

Add training simulations between the previous speed limit and the target. Reserve a separate set of high speeds for testing. Compare errors on the same cases before and after adding data. The present study varies wall thickness and speed. A new material or section needs its own test.
