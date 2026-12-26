After a rear wing change, aerodynamicists calculate drag and downforce on the car. Structural engineers use the loads from that geometry revision to check clearance as the supports bend.

![Wing loads and deflection of the support at its mount](../../assets/figures/load-en.svg "The sketch shows the vertical load component. It transfers to O as force F and moment M. Dashes mark the original position. Displacement δ is exaggerated.")

<h2 id="teams">Three engineering roles for one rear wing</h2>

Aerodynamics is a branch of fluid mechanics. Aerodynamicists calculate forces from the air. Structural engineers check deformation under those forces. Vehicle dynamics engineers assess how changes in axle loads affect handling.

| Role | Calculation | Handoff |
| --- | --- | --- |
| Aerodynamics | Solve the flow around the vehicle with tools such as OpenFOAM | Supply pressures or mounting loads to structures. Send axle forces across speeds and attitudes to vehicle dynamics. |
| Structures | Model the supports, bolts and mounts in a finite element solver such as CalculiX | Report hole stresses, deflection and clearance to the designer. |
| Vehicle dynamics | Apply axle forces to a vehicle model with tires and suspension | Compare steering response and tire loads. Identify body attitudes for aerodynamic checks. |

Two wings can produce equal downforce with different front axle shares. [Calculate the split from two Chinese teams’ data](race.md). The support analysis also needs the location and direction of each load. [Trace a load into a solver input file](guide.md#solver)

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

## Which part of the frame deforms first?

A static analysis gives deflection under a specified load. Impact analysis tracks deformation over time. Here, a kart hits a rigid wall at 29.53 m/s. The copper front tube folds inward. By 30 ms the rear lifts, and projected length falls from 1,439.7 to 681.5 mm. Both crushing and rotation contribute.

<div data-figure="impact"></div>

<div class="field-note">Kneifl and Fehr, <a href="https://doi.org/10.18419/DARUS-3789">LS-DYNA kart crash</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Zero-based run 54. Five samples from the time array show the 9,314 displaced nodes at the same scale. Copper tracks the same front section.</div>

## Where can AI help?

For several mounting heights, [surrogates](models.md) predict drag and downforce from earlier simulations. For shortlisted designs, [simulation agents](agents.md) prepare solver inputs, run the solver and diagnose errors from logs. Engineers verify the geometry revision, support loads and clearance after deflection.

[Screening at IM Motors](cases.md#im) · [Load cases at Changan](cases.md#changan) · [Review a design change](design-review.md)
