After a rear wing change, aerodynamicists calculate drag and downforce on the car. Structural engineers use the loads from that geometry revision to check clearance as the supports bend.

![Wing loads and deflection of the support at its mount](../../assets/figures/load-en.svg "The sketch shows the vertical load component. It transfers to O as force F and moment M. Dashes mark the original position. Displacement δ is exaggerated.")

<h2 id="teams">Rear wing loads in support and handling analyses</h2>

Aerodynamics is a branch of fluid mechanics. A support analysis needs the location and direction of each load. A handling analysis also needs the downforce split between the axles.

| Discipline | Calculation | Use of results |
| --- | --- | --- |
| Aerodynamics | Compute the flow around the car with software such as OpenFOAM. | Surface pressures or mounting loads feed the support analysis. Axle forces at different speeds and body attitudes feed the handling analysis. |
| Structural mechanics | Analyze supports, bolts and mounts with a finite element solver such as CalculiX. | Stresses near mounting holes inform strength checks. Support deflection determines remaining clearance. |
| Vehicle dynamics | Apply axle forces to a vehicle model that includes tires and suspension. | Steering response and tire loads identify body attitudes that need further aerodynamic analysis. |

In [straight-line simulations by two Chinese teams](race.md), both cars had a downforce-to-drag ratio of about 3.23. Their front axles carried 45.0% and 50.2% of total downforce, respectively.

## Define the load cases

Compare two rear wing mounting heights with the same airfoil and installation angle. Simulate straight driving and cornering at both mounting heights. Within each driving condition, keep speed, yaw, ride height and wheel rotation the same for both designs.

| Question | Inputs | Outputs to check |
| --- | --- | --- |
| How does mounting height affect total downforce? | Vehicle geometry, inflow, ground and wheel motion | Total drag, downforce and front share at both heights |
| Could the support touch a nearby part? | Geometry, material, attachments, forces and moments | Directional displacement and minimum clearance |
| Does a mounting hole need reinforcement? | Local mesh, fasteners, contacts and loads | Stress field, critical location and applicable limit |

## How do aerodynamicists calculate loads?

Computational fluid dynamics (CFD) divides the air around the vehicle into cells. Near the body, the mesh must represent the boundary layer. The region behind the wing needs room for the wake.

1. Check the axes, moment center and length units.
2. Set inlet velocity, outlet conditions, moving ground and wheel rotation. Separate the body and wings for force reporting.
3. Monitor residuals and force histories. Residuals describe the equation solution. Force histories reveal drift in the quantity of interest.
4. Integrate pressure and wall shear over each surface. Resolve forces along common axes. Record drag and downforce for the entire car, body and each wing.

## How do structural engineers calculate deflection?

Finite element analysis (FEA) divides the support into connected elements. The material model relates load to deformation. Joints and mounts determine how loads reach the chassis.

1. Transfer pressures or equivalent forces and moments. Check resultants about a common point after transforming coordinates.
2. Define materials and connections. Record the restrained directions. Explain how the two supports share the load. The [tensile bar example](guide.md#solver) shows how to specify loaded nodes, direction and force magnitude in a solver input file.
3. Refine the mesh near holes and fillets. Check reactions, deflection direction and the location of maximum displacement.
4. Compare displacement and stress on two meshes. If peak stress keeps rising, inspect concentrated loads, sharp corners and restraint edges.

## Which part of the frame deforms first?

A static analysis gives support deflection under a specified load. An impact analysis tracks deformation over time. In the kart simulation below, the frame hits a rigid wall at 29.53 m/s. The front tube shown in copper folds inward. By 30 ms the rear has lifted. The frame’s projected length along its original axis falls from 1,439.7 to 681.5 mm. Both crushing and rotation contribute.

<div data-figure="impact"></div>

<div class="field-note">Kneifl and Fehr, <a href="https://doi.org/10.18419/DARUS-3789">LS-DYNA kart crash</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Zero-based run 54. Five samples from the time array show the 9,314 displaced nodes at the same scale. Copper tracks the same front section.</div>

## Where can AI help?

In the rear wing comparison, [surrogates](models.md) predict drag and downforce from earlier simulations. For shortlisted designs, [simulation agents](agents.md) prepare solver inputs, run the solver and diagnose errors from logs. Engineers verify the geometry revision, support loads and clearance after deflection.

[Screening at IM Motors](cases.md#im) · [Load cases at Changan](cases.md#changan) · [Review a design change](design-review.md)
