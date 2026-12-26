A design review answers three questions. What changed? How much did each metric change under matched conditions? Which tests or simulations support the decision?

## Separate prediction error from design improvement

In the [Geely study](cases.md#geely), frontal intrusion was 35.3 mm for the original design. A surrogate predicted 31.8 mm for the candidate. Simulation gave 33.4 mm.

| Question | Calculation | Result |
| --- | --- | --- |
| How much did intrusion decrease? | 35.3 − 33.4 | 1.9 mm improvement |
| How far below simulation was the prediction? | 33.4 − 31.8 | 1.6 mm underestimate |

Check acceleration, side impact, stiffness and mass alongside intrusion. Review every constraint for the revised design.

## Check inputs and outputs

1. Compare parts, materials and connections. Record each design change.
2. Match loads, supports and contacts for structural cases. For airflow, match speed, attitude, ground motion and reference area.
3. Record mesh sizes near the change. Refine the mesh to check sensitivity.
4. Review solver logs and output histories. State the sampling window and statistics for unsteady flow.
5. Extract each metric again. Record the part, location, units, limit and margin.

## Keep the review reproducible

| Record | Contents |
| --- | --- |
| Case table and revision history | Original and proposed designs, fixed inputs and changes |
| Solver inputs and scripts | Software version, command, mesh and dependencies |
| Outputs and extraction scripts | Fields, histories, sampling times and calculations |
| Validation record | Measurement points, uncertainty, mesh comparisons and scope |

[Check the onset of buckling at COMAC](cases.md#comac) · [Check whole-car drag at Mazda](mazda.md)
