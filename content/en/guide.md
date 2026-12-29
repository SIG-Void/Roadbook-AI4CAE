A racing team wants to raise its rear wing. At the same speed, will the air push the car down harder? Engineers call this downward force **downforce**. How much clearance will remain between the wing and the body when the supports bend? The team can simulate both positions before machining new supports.

<h2 id="discipline">What engineers learn from simulation</h2>

Engineers describe the product geometry, materials and operating conditions in a computer model. They use physical equations to calculate how the product behaves. This work is part of computer-aided engineering (CAE). The racing team can use the results to choose a prototype and place sensors on the car.

The **industry** determines the product. The **discipline** identifies the physical problem. For an aircraft, a fluid mechanics engineer calculates how air flows over the wing. A structural engineer calculates how far the wing bends under load. Car manufacturers also use both disciplines.

| Discipline | Automotive | Aerospace |
| --- | --- | --- |
| Structural mechanics | How far does a support bend? Which part of a car body deforms first in a crash? | How far does a wingtip rise under load? When does a fuselage panel buckle under compression? |
| Fluid mechanics | How much drag does the body produce? How much downforce does the rear wing generate? | What angle of attack maintains lift at cruise? Where does the flow separate from the wing? |

Aerodynamics is the branch of fluid mechanics that studies airflow and its effect on objects. The component of aerodynamic force that opposes the forward motion of the car is **drag**.

One part can require several kinds of structural analysis. A static analysis gives the deflection under a steady load. Vibration analysis identifies natural frequencies. Crash analysis tracks deformation over milliseconds.

<h2 id="teams">How aerodynamicists and structural engineers design a rear wing</h2>

A three-dimensional drawing shows the initial gap between the wing and the body. The gap at speed depends on aerodynamic forces and the resulting motion of the support.

Hold one end of a ruler and push down on the other. Apply the same force closer to the fixed end. The ruler bends less. The **moment** of a force measures its tendency to rotate an object about a point. Engineers calculate both the force at the mount and its moment about point O.

![Wing pressure, equivalent force and moment, and support deflection](../../assets/figures/load-en.svg "The arrows on the left represent forces along the wing. The right side shows their equivalent force F and moment M at O. Dashes show the original support. The drawing exaggerates displacement δ.")

**The aerodynamicist calculates airflow around the car.** Speed, body attitude, road motion and wheel rotation define an operating condition. At each condition, the engineer calculates surface pressure, vehicle downforce and drag for both mounting heights.

**The structural engineer calculates support deflection.** The aerodynamic force on the wing is one of the **loads** on the supports. The aerodynamicist can supply surface pressures or equivalent forces and moments at each mount. The structural engineer applies these loads to the model and calculates how far each point moves. This change in position is **displacement**.

To study cornering, a vehicle dynamics engineer combines the axle load distribution with tire and suspension models. [Two Chinese racing teams](#race) illustrate how the front and rear shares can differ.

<h2 id="process">Files in a simulation workflow</h2>

A **solver** is a program that solves the physical equations. During preprocessing, engineers convert the design and operating conditions into solver inputs. During postprocessing, they extract values, visualize fields and compare designs.

| Stage | Engineering work | Typical files and folders |
| --- | --- | --- |
| 1　Define cases | Identify both designs, speeds, mounting heights and acceptance criteria. | Case table `.csv`, requirements `.pdf` |
| 2　Prepare geometry | Check units, mounting holes and part positions. | Native CAD project, exchanged geometry `.step` |
| 3　Mesh and configure | Divide the solid or air into small cells. Assign materials, supports or inlet velocity. | Mesh `.msh`, structural input `.inp`, OpenFOAM case folder |
| 4　Solve | Calculate displacement, pressure or velocity at many locations. Check stability. | Logs, CalculiX `.dat`, OpenFOAM time folders |
| 5　Review and deliver | Compare support deflection and surface pressure. Save the files for a rerun. | Visualization `.vtu` and `.vtp`, metrics `.csv`, report `.pdf` |

In the [bar example](#node), switch between input and output files to see how far a point moves. In the [wind tunnel example](#flow-files), compare two settings and check the air speed near the floor.

<h2 id="node">Read the elongation of an aluminum bar from simulation files</h2>

An aluminum bar is 100 mm long with a 10 mm × 10 mm cross section. Restrain the left end along the bar. Pull the right end with 7,000 N. How much does the bar stretch?

The engineer divides the bar into two blocks called **elements**. Their corners are **nodes**. The blocks share four nodes in the middle, giving 12 nodes in total. The positions and connections of these nodes form the **mesh**.

The solver CalculiX reads the mesh, material, constraints and load from `bar.inp`. It writes displacements to `bar.dat`. Select **node 11** at the right end. Switch from “Input” to “Solver output.” Select **node 7** in the middle and compare how far each point moved along the bar.

<div data-lesson="bar"></div>

<p id="bar-position">Node <span data-point="id">11</span> starts at <span data-point="xyz">(100, 10, 10)</span> mm. Its displacement is <span data-point="u">(0.10, −0.003, −0.003)</span> mm. Adding each displacement component to the corresponding coordinate gives the new position <span data-point="moved">(100.10, 9.997, 9.997)</span> mm.</p>

**Read the input.** The line `11, 100, 10, 10` in `bar.inp` starts with the node ID. The next three numbers give its original x, y and z coordinates in mm. The positive x axis points to the right along the bar.

**Read the output.** In `bar.dat`, the first value after 11 is `1.000000E-01`. The node moved **0.10 mm** to the right. The left end is fixed along x, so the bar stretched by **0.10 mm**. Node 7 at the midpoint moved 0.05 mm to the right.

**View the distribution.** The script `solve.py` matches coordinates to displacements by node ID and exports two files. Select “Whole bar” to inspect `bar.vtu`. Color shows displacement along the bar. Select “End face” to inspect `end.vtp`. This file contains only the four nodes at the loaded end and the face they form.

<p><a href="../../assets/examples/bar.zip" download>Download the bar model, solver results and verification script ↓</a>　<a href="#handoff">Turn this simulation into a training sample</a></p>

<h3 id="mesh">Match each value to a point on the part</h3>

Select points at the left end, middle and right end. Their axial displacements are 0, 0.05 and 0.10 mm. The displacements at all locations form a **displacement field**. Surface temperature and air velocity are other examples of physical fields.

<details class="run-trace">
<summary>Match coordinates and displacements by node ID across four files</summary>

| File | Contents | Where to find node 11 |
| --- | --- | --- |
| `bar.inp` | Nodes, elements, material, constraints and loads | `11, 100, 10, 10` under `*NODE` |
| `bar.dat` | Displacements, reaction forces and stresses requested from the solver | The row with node ID 11 in `displacements` |
| `bar.vtu` | Two volume elements, 12 nodes and their results | `NodeID[10]` is 11 |
| `end.vtp` | One quadrilateral extracted from the right end and its results | `NodeID[2]` is 11 |

Node 11 is eleventh in the full mesh. The file `end.vtp` contains only nodes 9 through 12, so node 11 comes third. The table uses zero-based indices, 10 and 2. Match records across files by the original number 11 in `NodeID`.

In `bar.vtu` and `end.vtp`, both [VTK XML files](https://docs.vtk.org/en/latest/vtk_file_formats/vtkxml_file_format.html), `Points` stores coordinates and `connectivity` lists the points in each cell. Open “View source file” to find `NodeID` and displacement `U` under `PointData`. Both arrays follow the order of `Points`.

The script averages axial stress `Sxx` over eight integration points per element and writes the mean to `CellData`. The end face inherits the mean from element 2. A `.vtp` file can store points, lines and polygons. A `.vtu` file stores an unstructured mesh that can include triangles, tetrahedra and hexahedra.

</details>

<h3 id="solver">Displacement and reaction when the load doubles</h3>

To double the load from 7,000 N to 14,000 N, change `1750.` to `3500.` under `*CLOAD`. The set `RIGHT` contains the four nodes at the right end. The number `1` selects the x direction. The load doubles at each node.

```text
*CLOAD
RIGHT,1,1750.
```

The model assumes small deformations and linear elasticity. Under these conditions, doubling the force doubles the displacement. The support at the left end exerts a force in the opposite direction. This force is the **reaction**.

<details class="run-trace">
<summary>Check the 0.10 mm elongation with a formula</summary>

The formula for axial elongation of a uniform bar is FL / (EA). The length L is 100 mm and the area A is 10 × 10 = 100 mm². In `bar.inp`, the values `70000., 0.30` under `*ELASTIC` specify Young’s modulus E in MPa and Poisson’s ratio. The modulus is 70,000 N/mm². For a load F of 7,000 N, elongation is 7,000 × 100 ÷ (70,000 × 100) = 0.10 mm.

The solver also calculates the displacement of each node. The face at x = 0 is fixed in x. The faces at y = 0 and z = 0 each have zero displacement normal to that face. The bar can contract laterally.

CalculiX assembles the stiffness matrix K from the elements and material properties. It applies the constraints and solves K u = f for displacement u. Both cases have the same stiffness matrix, so doubling the load vector f doubles the displacement u.

</details>

| Total load | Axial stress F / A | Elongation FL / (EA) | Total reaction in x at the left end |
| --- | --- | --- | --- |
| 7,000 N | 70 MPa | 0.10 mm | −7,000 N |
| 14,000 N | 140 MPa | 0.20 mm | −14,000 N |

Both CalculiX 2.23 solutions agree with the formulas for a bar of uniform cross section. The negative reaction acts opposite to the applied load. A yield check requires the yield strength of the specific alloy.

The [bar example ZIP](../../assets/examples/bar.zip) includes results for 7,000 N. Extract it and open the `bar` directory. Use Python 3.9 or later.

- **Check the supplied results.** Run `python3 solve.py`. The script checks reactions, stresses and displacements in `bar.dat` against the formulas. It then regenerates both VTK files.
- **Solve the 14,000 N case.** Install [CalculiX](https://www.calculix.de/) and copy the `bar` directory. Edit the load in the copy of `bar.inp`. Run `python3 solve.py --ccx ccx` there. If the shell cannot find `ccx`, replace the final `ccx` with its absolute path.

<h2 id="flow-files">Read airspeed at different heights in a wind tunnel simulation</h2>

A wind tunnel produces the airflow that a moving car encounters. Friction slows the air near the stationary floor. How does the velocity profile at the test section change when a suction strip removes some slow air?

[Download the wind tunnel settings and velocity table ↓](../../downloads/20261227/atlas-meche-wind-tunnel-cfd--astra--r3.zip)　The files come from GPT-6.3 Astra, round 3 of the [ATLAS wind tunnel task](runs.md#atlas-meche-wind-tunnel-cfd). The following excerpts show the settings and predictions in that submission.

**Inputs.** Open `supplement/fine0`. [OpenFOAM](https://doc.cfd.direct/openfoam/user-guide-v13/case-file-structure) organizes case inputs in folders. These are selected files for one mesh with suction off.

```text
fine0/
  0/U
  0/p
  constant/transportProperties
  system/blockMeshDict
  system/controlDict
```

`system/blockMeshDict` describes the mesh. `constant/transportProperties` supplies fluid properties. Files `0/U` and `0/p` specify initial and boundary values for velocity and pressure. Boundary conditions describe the flow at the inlet, outlet and floor.

The three components in the `inlet` entry of `0/U` give the velocity in m/s. Air enters at 10 m/s along x. Its velocity at the stationary `floor` is zero.

```text
inlet {type fixedValue; value uniform (10 0 0);}
floor {type fixedValue; value uniform (0 0 0);}
```

**Compare the suction settings.** Both `fine0` and `fine1` use the same fine mesh. Find `strip` in each `0/U` file. The velocity changes from `(0 0 0)` to `(0 -0.1 0)`. The negative second component indicates air leaving through the floor at 0.1 m/s.

**Outputs.** The simulation models an empty tunnel before a vehicle enters. The solver calculates velocity throughout the air volume. This distribution is a velocity field. The test section starts 2 m downstream of the computational inlet. Here `supplement/Fine-profile.csv` gives speeds at 146 heights along a vertical line. Linear interpolation at ten specified heights reproduces `supplement/Entrance-U.csv`. The first three rows show both settings.

```csv
y_mm,U_without_suction_m_s,U_with_suction_m_s
0,0.00000,0.00000
1,5.13200,5.21225
5,7.20697,7.33209
```

At 1 mm above the floor, suction increased velocity by 0.08025 m/s. The computational `inlet` is upstream of the test section entrance. Air has already traveled along the floor when it reaches the sampling line.

The table can help estimate speed near the underside of a car. Computing wing loads also requires pressure and shear on the surface, with face areas, positions and orientations. Ten velocities on one line supply only a profile.

<h2 id="wing-loads">How to transfer aerodynamic loads to the support model</h2>

Each rear wing design needs aerodynamic inputs, structural inputs and a record of the transferred loads. Suppose the structural team applies pressures from the earlier wing to the new support. The solver can still finish successfully. Its result describes the new support under the old loads.

<p id="define-the-load-cases"><strong>Define the load cases</strong></p>

Compare two rear wing mounting heights with the same airfoil and installation angle. Simulate straight driving and cornering at both mounting heights. Within each driving condition, keep speed, yaw, ride height and wheel rotation the same for both designs.

| Question | Inputs | Outputs to check |
| --- | --- | --- |
| How does mounting height affect total downforce? | Vehicle geometry, inflow, ground and wheel motion | Total drag, downforce and front share at both heights |
| Could the support touch a nearby part? | Geometry, material, attachments, forces and moments | Directional displacement and minimum clearance |
| Does a mounting hole need reinforcement? | Local mesh, fasteners, contacts and loads | Stress field, critical location and applicable limit |

<p id="how-do-aerodynamicists-calculate-loads"><strong>How do aerodynamicists calculate loads?</strong></p>

Computational fluid dynamics (CFD) divides the air around the vehicle into cells. Near the body, the mesh must represent the boundary layer. The region behind the wing needs room for the wake.

1. Check the axes, moment center and length units.
2. Set inlet velocity, outlet conditions, moving ground and wheel rotation. Separate the body and wings for force reporting.
3. Monitor residuals and force histories. Residuals describe the equation solution. Force histories reveal drift in the quantity of interest.
4. Integrate pressure and wall shear over each surface. Resolve forces along common axes. Record drag and downforce for the entire car, body and each wing.

<p id="how-do-structural-engineers-calculate-deflection"><strong>How do structural engineers calculate deflection?</strong></p>

Finite element analysis (FEA) divides the support into connected elements. The material model relates load to deformation. Joints and mounts determine how loads reach the chassis.

1. Transfer pressures or equivalent forces and moments. Check resultants about a common point after transforming coordinates.
2. Define materials and connections. Record the restrained directions. Explain how the two supports share the load. The [tensile bar example](#solver) shows how to specify loaded nodes, direction and force magnitude in a solver input file.
3. Refine the mesh near holes and fillets. Check reactions, deflection direction and the location of maximum displacement.
4. Compare displacement and stress on two meshes. If peak stress keeps rising, inspect concentrated loads, sharp corners and restraint edges.

<h2 id="race">Downforce distribution between axles on two race cars</h2>

The two Formula Student cars from Shenzhen and Hefei each had a downforce-to-drag ratio of about 3.23 in straight-line simulations. Their front axles carried 45.0% and 50.2% of total downforce, respectively, a difference of 5.2 percentage points.

<p id="read-the-whole-car-column"><strong>Aerodynamic data from both teams</strong></p>

[The third FSAERO survey](https://fsaero.org/?p=200) specifies coordinates, geometry groups, wheel rotation and postprocessing. Both teams entered the physical-car category. The table uses the whole-car column from each team’s simulation results. Both teams report downforce as positive.

| Car and source | Total CLA (m²) | Total CDA (m²) | CLA / CDA | Front share |
| --- | ---: | ---: | ---: | ---: |
| [Shenzhen Polytechnic University MY-25](https://fsaero.org/?p=1113) | 5.606 | 1.736 | 3.2293 | 45.0% |
| [Hefei University of Technology YY16-EVO](https://fsaero.org/?p=860) | 7.44 | 2.307 | 3.2250 | 50.2% |

CLA and CDA are the lift and drag coefficients multiplied by the reference area. That area cancels in the ratio, giving downforce per unit of drag. Multiply CLA in m² by the incoming dynamic pressure in Pa to obtain downforce in N.

![Front and rear load shares for two cars](../../assets/figures/balance-en.svg "Each bar represents total downforce for one car. The left segment shows the front share and the right segment shows the rear share.")

<p id="what-reaches-the-axle"><strong>How does front wing downforce differ from front axle downforce?</strong></p>

The MY-25 front wing alone accounts for 1.586 m² of CLA. Multiplying total CLA by the front share gives an equivalent front axle CLA of 5.606 m² × 0.450 = 2.5227 m². Forces and moments from the floor, body, rear wing and other components affect that share. The same calculation gives 7.44 m² × 0.502 ≈ 3.7349 m² for the YY16-EVO front axle.

<p id="checks-after-a-rear-wing-change"><strong>Checks after a rear wing change</strong></p>

The two cars differ in geometry and chassis design. To isolate the effect of the rear wing, change only that part on one car. Keep speed, attitude, wheel rotation and ride height fixed. Compare total drag, downforce and front axle share before and after the change.

[Download the aerodynamic data and axle load calculation script](../../assets/examples/racing.zip). Extract the files. Open the `racing` directory and run `python3 balance.py`. The script reads the teams’ reported CLA, CDA and front share. It calculates the downforce-to-drag ratio, rear share and equivalent CLA at each axle.

## Which part of the frame deforms first?

A static analysis gives support deflection under a specified load. An impact analysis tracks deformation over time. In the kart simulation below, the frame hits a rigid wall at 29.53 m/s. The front tube shown in copper folds inward. By 30 ms the rear has lifted. The frame’s projected length along its original axis falls from 1,439.7 to 681.5 mm. Both crushing and rotation contribute.

<div data-figure="impact"></div>

<div class="field-note">Kneifl and Fehr, <a href="https://doi.org/10.18419/DARUS-3789">LS-DYNA kart crash</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Zero-based run 54. Five samples from the time array show the 9,314 displaced nodes at the same scale. Copper tracks the same front section.</div>

<h2 id="review">Using results in a design review</h2>

Compare drag, downforce and remaining clearance for both wings under matching conditions. With only a few millimeters of clearance, the direction of support motion matters. Field plots locate changes. Reviewers also need values at specified points, limits and revision IDs.

<p id="separate-prediction-error-from-design-improvement"><strong>Crash deformation and prediction error after Geely reduced body mass</strong></p>

The [Geely study](cases.md#geely) compared maximum dash panel intrusion at the brake pedal in a frontal crash. The vehicle simulations gave 35.3 mm for the original design and 33.4 mm for the revision. The researchers used earlier simulations to train six neural networks as **surrogate models**. One predicted 31.8 mm of intrusion for the revision.

| Comparison | Calculation (mm) | Result |
| --- | --- | --- |
| Original simulation − revised simulation | 35.3 − 33.4 | The revision reduced intrusion by 1.9 mm |
| Revised simulation − prediction for the same design | 33.4 − 31.8 | The surrogate underestimated intrusion by 1.6 mm |

In the same frontal simulations, peak acceleration at the base of the B-pillar rose from 32.7 g to 34.7 g. Check the revised design against the limits for acceleration, side impact response, stiffness and mass.

<p id="check-inputs-and-outputs"><strong>Check inputs and outputs</strong></p>

1. Compare parts, materials and connections. Record each design change.
2. Match loads, supports and contacts for structural cases. For airflow, match speed, attitude, ground motion and reference area.
3. Record mesh sizes near the change. Refine the mesh to check sensitivity.
4. Review solver logs and output histories. State the sampling window and statistics for transient results.
5. Extract each metric again. Record the part, location, units, limit and margin.

<p id="keep-the-review-reproducible"><strong>Review records and supporting files</strong></p>

| Record | Contents |
| --- | --- |
| Case table and revision history | Original and proposed designs, fixed inputs and changes |
| Solver inputs and scripts | Software version, command, mesh and dependencies |
| Outputs and extraction scripts | Fields, histories, sampling times and calculations |
| Validation record | Measurement points, uncertainty, mesh comparisons and scope |

Suppose the higher wing gives more downforce. The team also checks total drag and minimum clearance after the supports bend. A design that meets all three targets is a candidate for prototyping. The team can then compare measured and predicted support motion at the same speed.

[Check the onset of buckling at COMAC](cases.md#comac) · [Check whole-car drag at Mazda](mazda.md)

<h2 id="handoff">How does a simulation become a training sample?</h2>

In the [bar example](#node), each training sample pairs the simulation conditions with a prediction target. The same simulation can supply a single value or a displacement at every node.

**To predict elongation**, use one sample per load case. The dimensions, material and constraints stay fixed. Total load is the input and elongation is the target. The last column shows the displacement used to check the elongation.

| Load | Elongation | Displacement at node 11 (mm) |
| --- | --- | --- |
| 7,000 N | 0.10 mm | `0.1 -0.003 -0.003` |
| 14,000 N | 0.20 mm | `0.2 -0.006 -0.006` |

The `bar.vtu` file in the [bar example ZIP](../../assets/examples/bar.zip) contains results for the first row. The second row comes from [rerunning the solver with twice the load](#solver).

Displacement components follow the order x, y, z. The left end is fixed along x, so the x displacement at the right end gives the total elongation. The other two components show lateral contraction.

**The full displacement field** includes three displacement components at each node. In `bar.vtu`, both the initial coordinates `Points` and the displacements `U` have 12 rows and three columns. Each row describes one node. All 36 components across the 12 nodes form the target for one load case. The last column in the table reproduces row 11 of `U` from each load case.

Node 11 starts at `(100, 10, 10)` mm in both cases. Its displacement changes with the applied force. The model needs the load to distinguish these cases.

When length, cross-sectional area or Young’s modulus varies between bars, include those values as inputs for elongation prediction. Field prediction can also use node coordinates, connectivity, Poisson’s ratio and the locations and directions of loads and constraints.

The [tube crushing example](training.md) includes a training script. Each sample gives wall thickness, platen speed and simulated peak force. The script predicts peak force from the first two values. It uses 24 samples for training and another 24 for testing.

<p id="where-can-ai-help"><strong>What can surrogate models and simulation agents do?</strong></p>

In the rear wing comparison, [surrogates](models.md) predict drag and downforce from earlier simulations. For shortlisted designs, [simulation agents](agents.md) prepare solver inputs, run the solver and diagnose errors from logs. Engineers verify the geometry revision, support loads and clearance after deflection.

To evaluate an agent, follow the [wind tunnel traces](runs.md#atlas-meche-wind-tunnel-cfd). Compare the requirements, inputs, tool responses and final report. Check how the agent set boundary conditions and verified the results. The [ATLAS authors](https://huggingface.co/datasets/handshake-ai-research/ATLAS-Mechanical-Engineering#license) ask researchers to exclude evaluation data from training corpora.

[Screening at IM Motors](cases.md#im) · [Load cases at Changan](cases.md#changan) · [Review a design change](#review)

<h2 id="tools">Software and file formats</h2>

<details class="run-trace">
<summary>Geometry, meshing, solvers and visualization</summary>

<p id="geometry-and-meshing"><strong>Geometry and meshing</strong></p>

- <span id="freecad"></span>[FreeCAD](https://www.freecad.org/) opens `.FCStd` projects. If the project includes a finite element analysis, check the part, materials, fixed faces and loads in the model tree. [CADWorld](benchmarks.md#cadworld) requires a 200 N force on a specified face in one task.
- <span id="gmsh"></span>[Gmsh](https://gmsh.info/doc/texinfo/gmsh.html) uses `.geo` for geometry and meshing commands. The `.msh` file holds the mesh. Verify physical groups for inlets, walls and loaded faces after export.

<p id="structural-mechanics"><strong>Structural mechanics</strong></p>

- <span id="calculix"></span>[CalculiX](https://github.com/Dhondtguido/CalculiX) reads `.inp` files. Check node sets, element sets, materials, restraints and steps. Inspect fields in `.frd` and requested nodal or element results in `.dat`.
- <span id="openradioss"></span>[OpenRadioss](https://openradioss.atlassian.net/wiki/spaces/OPENRADIOSS/overview) supports explicit impact analysis. The [tube study](https://data.mendeley.com/datasets/995pmsk2b2/3) provides model files, solver controls and impulse records for contact between the plate and tube. The [two tube simulations](crush.md) show how to calculate force from changes in impulse over successive time intervals and find the peak.

<p id="aerodynamics-and-fluid-mechanics"><strong>Aerodynamics and fluid mechanics</strong></p>

- <span id="openfoam"></span>[OpenFOAM](https://openfoam.org/) cases often store initial fields and boundary conditions in `0`. Check `constant` for mesh and properties, and `system` for numerical settings. Match the distribution and version. [ExtFoamBench](benchmarks.md#extfoambench) checks solver completion, numerical stability and agreement with reference values for the requested quantities.
- <span id="su2"></span>[SU2](https://su2code.github.io/tutorials/Inviscid_ONERAM6/) includes an ONERA M6 wing tutorial. Check free-stream conditions, reference values and boundary markers in `.cfg`. At several sections along the span, compare pressure coefficients from the leading edge to the trailing edge.

<p id="reviewing-results"><strong>Reviewing results</strong></p>

- <span id="paraview"></span>[ParaView](https://docs.paraview.org/en/latest/UsersGuide/filteringData.html) reads VTU and VTP files. Use Slice to inspect a section of a volume mesh. To compare two designs, use Plot Over Line with the same endpoints and field in both models. Keep color limits, time steps and coordinate systems consistent. For wing surface pressure, open `surface_solution.vtu` in [wing sample 0001](https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset/tree/main/dataset/0001).

</details>

<details class="run-trace" id="files">
<summary>STEP, STL, INP, HDF5 and training arrays</summary>

The CalculiX output `bar.dat` is a text table searchable by node ID. Fluent reads its binary `.dat.h5` file together with the corresponding `.cas.h5` file.

| Task | File and source | What to check before reuse |
| --- | --- | --- |
| Vary hole spacing or plate thickness | Keep the native CAD part, such as a SOLIDWORKS `.sldprt` file. | Check whether sketches, dimensions and constraints in the feature tree still drive the geometry. An imported solid may contain only the final shape. |
| Mesh a part in another program | Export [STEP geometry](https://cad.onshape.com/help/Content/Document/working_with_imported_cad.htm) from CAD or approximate the surface with [STL](https://vtk.org/doc/nightly/html/classvtkSTLWriter.html) triangles. | Check units, surface accuracy, gaps and part positions. |
| Prepare a structural analysis | In Abaqus/CAE, [Job → Write Input](https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-anajobmanwritebtn.htm) writes an `.inp` file. The bar example uses CalculiX syntax. | Check keyword and element support, materials, loads and constraints. Keep the [`.cae` database](https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-impinputfiles.htm) for further editing in Abaqus/CAE. |
| Save a flow simulation | Fluent writes `.cas.h5` and `.dat.h5` through [Case / Data](https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/flu_ug/flu_ug_CaseDataFiles.html). | The case file holds the mesh, boundary conditions and solver settings. The data file holds flow fields and convergence history. Match both binary HDF5 files by case and time step. |
| Export selected results | Fluent versions with [VTK export](https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/flu_ug/flu_ug_sec_file_export_steps.html) let you select surfaces, cell zones and quantities. | Check the exported regions, coordinate system, fields and units. Retain the original solver settings for reruns. |
| Store training arrays | [Safetensors](https://github.com/safetensors/safetensors#format) can store arrays such as coordinates and displacements with their names, shapes and data types. | Check the dataset documentation for node order, component directions and units. |

</details>
