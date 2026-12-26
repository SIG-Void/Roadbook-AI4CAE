When a Formula Student car gets a new rear wing, aerodynamicists check drag and downforce. Structural engineers check how far its supports bend. Both teams can work from the same geometry revision.

![Wing loads and deflection of the support at its mount](../../assets/figures/load-en.svg "The sketch shows the vertical load component. It transfers to O as force F and moment M. Dashes mark the original position. Displacement δ is exaggerated.")

## Define the load cases

Consider two mounting heights. Keep the profile and installation angle fixed. Record speed, yaw, ride height and wheel rotation. Give straight driving and cornering separate cases. Run both designs under each condition.

| Question | Inputs | Outputs to check |
| --- | --- | --- |
| How much downforce does the wing add? | Vehicle geometry, inflow, ground and wheel motion | Total drag, downforce and front share |
| Could the support touch a nearby part? | Geometry, material, attachments, forces and moments | Directional displacement and minimum clearance |
| Does a mounting hole need reinforcement? | Local mesh, fasteners, contacts and loads | Stress field, critical location and applicable limit |

## How do aerodynamicists calculate loads?

Computational fluid dynamics (CFD) divides the air around the vehicle into cells. Near the body, the mesh must represent the boundary layer. The region behind the wing needs room for the wake.

1. Check the axes, moment center and length units.
2. Set inlet velocity, outlet conditions, moving ground and wheel rotation. Separate the body and wings for force reporting.
3. Monitor residuals and force histories. Residuals describe the equation solution. Force histories reveal drift in the quantity of interest.
4. Integrate pressure and wall shear along matching axes. Record totals and components. [Check front axle shares for two Chinese teams](race.md).

## How do structural engineers calculate deflection?

Finite element analysis (FEA) divides the support into connected elements. The material model relates load to deformation. Joints and mounts determine how loads reach the chassis.

1. Transfer pressures or equivalent forces and moments. Check resultants about a common point after transforming coordinates.
2. Define materials and connections. Record the restrained directions. Explain how the two supports share the load.
3. Refine the mesh near holes and fillets. Check reactions, deflection direction and the location of maximum displacement.
4. Compare displacement and stress on two meshes. If peak stress keeps rising, inspect concentrated loads, sharp corners and restraint edges.

## Where can AI help?

[Simulation agents](agents.md) write configurations, run solvers and use logs to diagnose failures. [Surrogates](models.md) estimate new cases from past results and help shortlist designs. Engineers can rerun candidates in the original solver and review inputs and acceptance criteria.

[Screening at IM Motors](cases.md#im) · [Load cases at Changan](cases.md#changan) · [Review a design change](design-review.md)
