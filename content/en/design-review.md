A design review records each change, its effect under matched conditions and the test or simulation results that support the decision.

<h2 id="separate-prediction-error-from-design-improvement">Design improvement and prediction error</h2>

The [Geely study](cases.md#geely) compared maximum dash panel intrusion at the brake pedal in a frontal crash. The vehicle simulations gave 35.3 mm for the original design and 33.4 mm for the revision. A surrogate predicted 31.8 mm for the revision.

| Comparison | Calculation (mm) | Result |
| --- | --- | --- |
| Original simulation − revised simulation | 35.3 − 33.4 | The revision reduced intrusion by 1.9 mm |
| Revised simulation − prediction for the same design | 33.4 − 31.8 | The surrogate underestimated intrusion by 1.6 mm |

In the same frontal simulations, peak acceleration at the base of the B-pillar rose from 32.7 g to 34.7 g. Check the revised design against the limits for acceleration, side impact response, stiffness and mass.

## Check inputs and outputs

1. Compare parts, materials and connections. Record each design change.
2. Match loads, supports and contacts for structural cases. For airflow, match speed, attitude, ground motion and reference area.
3. Record mesh sizes near the change. Refine the mesh to check sensitivity.
4. Review solver logs and output histories. State the sampling window and statistics for transient results.
5. Extract each metric again. Record the part, location, units, limit and margin.

<h2 id="keep-the-review-reproducible">Review records and supporting files</h2>

| Record | Contents |
| --- | --- |
| Case table and revision history | Original and proposed designs, fixed inputs and changes |
| Solver inputs and scripts | Software version, command, mesh and dependencies |
| Outputs and extraction scripts | Fields, histories, sampling times and calculations |
| Validation record | Measurement points, uncertainty, mesh comparisons and scope |

[Check the onset of buckling at COMAC](cases.md#comac) · [Check whole-car drag at Mazda](mazda.md)
