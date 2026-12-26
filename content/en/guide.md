An aluminum bar is 100 mm long with a 10 mm × 10 mm cross section. The left end is fixed along the axis. A 7,000 N axial load at the right end stretches the bar by **0.10 mm**. The axial displacement of any node on the right face gives this value.

<h2 id="node">One node in four files</h2>

The input file `bar.inp` places node 11 on the right face. CalculiX writes its displacement to `bar.dat`. The script `solve.py` matches coordinates to displacements by node ID. It exports the full mesh to `bar.vtu` and the right face to `end.vtp`.

Select node 11 and switch files to compare its original position with its displacement. The diagram shows the original shape. Color indicates axial displacement Uₓ.

<div data-lesson="bar"></div>

<p id="bar-position">Node <span data-point="id">11</span> starts at <span data-point="xyz">(100, 10, 10)</span> mm. Its displacement is <span data-point="u">(0.10, −0.003, −0.003)</span> mm. Adding each displacement component to the corresponding coordinate gives the new position <span data-point="moved">(100.10, 9.997, 9.997)</span> mm.</p>

<p><a href="../../assets/examples/bar.zip" download>Download the bar model, solver results and verification script ↓</a></p>

| File | Contents | Where to find node 11 |
| --- | --- | --- |
| `bar.inp` | Nodes, elements, material, constraints and loads | `11, 100, 10, 10` under `*NODE` |
| `bar.dat` | Displacements, reaction forces and stresses requested from the solver | The row with node ID 11 in `displacements` |
| `bar.vtu` | Two volume elements, 12 nodes and their results | `NodeID[10]` is 11 |
| `end.vtp` | One quadrilateral extracted from the right end and its results | `NodeID[2]` is 11 |

Node 11 is eleventh in the full mesh. The file `end.vtp` contains only nodes 9 through 12, so node 11 comes third. The table uses zero-based indices, 10 and 2. Match records across files by the original number 11 in `NodeID`.

<h2 id="mesh">Coordinates, mesh and physical fields</h2>

Coordinates locate each node. Connectivity lists the nodes that form each element. The first hexahedron uses nodes 1 through 8, the second nodes 5 through 12. They share the four nodes at midspan.

A **physical field** gives the value of a quantity at each location. Axial displacement is 0 mm at the left end, 0.05 mm at midspan and 0.10 mm at the right end. Together, the nodal displacement vectors describe the displacement field on the mesh. The total elongation is a single number, or scalar.

In `bar.vtu` and `end.vtp`, both [VTK XML files](https://docs.vtk.org/en/latest/vtk_file_formats/vtkxml_file_format.html), `Points` stores coordinates and `connectivity` lists the points in each cell. Open “View source file” to find `NodeID` and displacement `U` under `PointData`. Both arrays follow the order of `Points`.

The script averages axial stress `Sxx` over eight integration points per element and writes the mean to `CellData`. The end face inherits the mean from element 2. A `.vtp` file can store points, lines and polygons. A `.vtu` file stores an unstructured mesh that can include triangles, tetrahedra and hexahedra.

<h2 id="solver">Displacement and reaction when the load doubles</h2>

To double the load from 7,000 N to 14,000 N, change `1750.` to `3500.` under `*CLOAD`. The set `RIGHT` contains the four nodes at the right end. The number `1` selects the x direction. The load doubles at each node.

```text
*CLOAD
RIGHT,1,1750.
```

In `bar.inp`, `*CLOAD` specifies the nodal load. The values `70000., 0.30` under `*ELASTIC` give Young’s modulus in MPa and Poisson’s ratio, respectively.

In a linear elastic static analysis, CalculiX assembles the stiffness matrix K from the elements and material properties. It applies the constraints and solves K u = f for displacement u. Both cases have the same stiffness matrix, so doubling the load vector f doubles the displacement u.

The face at x = 0 is fixed in x. The faces at y = 0 and z = 0 each have zero displacement normal to that face. The bar can contract laterally.

Use length L = 100 mm, area A = 100 mm² and modulus E = 70,000 N/mm². For a load F of 7,000 N, elongation is 7,000 × 100 ÷ (70,000 × 100) = 0.10 mm.

| Total load | Axial stress F / A | Elongation FL / (EA) | Total reaction in x at the left end |
| --- | --- | --- | --- |
| 7,000 N | 70 MPa | 0.10 mm | −7,000 N |
| 14,000 N | 140 MPa | 0.20 mm | −14,000 N |

Both CalculiX 2.23 solutions agree with the formulas for a bar of uniform cross section. The negative reaction acts opposite to the applied load. The model assumes small deformations and linear elasticity. A yield check requires the yield strength of the specific alloy.

The archive includes results for 7,000 N. Extract it and open the `bar` directory. Use Python 3.9 or later.

- **Check the supplied results.** Run `python3 solve.py`. The script checks reactions, stresses and displacements in `bar.dat` against the formulas. It then regenerates both VTK files.
- **Solve the 14,000 N case.** Install [CalculiX](https://www.calculix.de/) and copy the `bar` directory. Edit the load in the copy of `bar.inp`. Run `python3 solve.py --ccx ccx` there. If the shell cannot find `ccx`, replace the final `ccx` with its absolute path.

<h2 id="handoff">How does a simulation become a training sample?</h2>

**To predict elongation**, use one sample per load case. The dimensions, material and constraints stay fixed. Total load is the input and elongation is the target. The last column shows the displacement used to check the elongation.

| Load | Elongation | Displacement at node 11 (mm) |
| --- | --- | --- |
| 7,000 N | 0.10 mm | `0.1 -0.003 -0.003` |
| 14,000 N | 0.20 mm | `0.2 -0.006 -0.006` |

The supplied `bar.vtu` contains results for the first row. The second row comes from [rerunning the solver with twice the load](#solver).

Displacement components follow the order x, y, z. The left end is fixed along x, so the x displacement at the right end gives the total elongation. The other two components show lateral contraction.

**The full displacement field** includes three displacement components at each node. In `bar.vtu`, both the initial coordinates `Points` and the displacements `U` have 12 rows and three columns. Each row describes one node. All 36 components across the 12 nodes form the target for one load case. The last column in the table reproduces row 11 of `U` from each load case.

Node 11 starts at `(100, 10, 10)` mm in both cases. Its displacement changes with the applied force. The model needs the load to distinguish these cases.

When length, cross-sectional area or Young’s modulus varies between bars, include those values as inputs for elongation prediction. Field prediction can also use node coordinates, connectivity, Poisson’s ratio and the locations and directions of loads and constraints.

The [tube crushing example](training.md) includes a training script. Each sample gives wall thickness, platen speed and simulated peak force. The script predicts peak force from the first two values. It uses 24 samples for training and another 24 for testing.

<h2 id="files">Other engineering files and their uses</h2>

The CalculiX output `bar.dat` is a text table searchable by node ID. Fluent reads its binary `.dat.h5` file together with the corresponding `.cas.h5` file.

| Task | File and source | What to check before reuse |
| --- | --- | --- |
| Vary hole spacing or plate thickness | Keep the native CAD part, such as a SOLIDWORKS `.sldprt` file. | Check whether sketches, dimensions and constraints in the feature tree still drive the geometry. An imported solid may contain only the final shape. |
| Mesh a part in another program | Export [STEP geometry](https://cad.onshape.com/help/Content/Document/working_with_imported_cad.htm) from CAD or approximate the surface with [STL](https://vtk.org/doc/nightly/html/classvtkSTLWriter.html) triangles. | Check units, surface accuracy, gaps and part positions. |
| Prepare a structural analysis | In Abaqus/CAE, [Job → Write Input](https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-anajobmanwritebtn.htm) writes an `.inp` file. The bar example uses CalculiX syntax. | Check keyword and element support, materials, loads and constraints. Keep the [`.cae` database](https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-impinputfiles.htm) for further editing in Abaqus/CAE. |
| Save a flow simulation | Fluent writes `.cas.h5` and `.dat.h5` through [Case / Data](https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/flu_ug/flu_ug_CaseDataFiles.html). | The case file holds the mesh, boundary conditions and solver settings. The data file holds flow fields and convergence history. Match both binary HDF5 files by case and time step. |
| Export selected results | Fluent versions with [VTK export](https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/flu_ug/flu_ug_sec_file_export_steps.html) let you select surfaces, cell zones and quantities. | Check the exported regions, coordinate system, fields and units. Retain the original solver settings for reruns. |
| Store training arrays | [Safetensors](https://github.com/safetensors/safetensors#format) can store arrays such as coordinates and displacements with their names, shapes and data types. | Check the dataset documentation for node order, component directions and units. |
