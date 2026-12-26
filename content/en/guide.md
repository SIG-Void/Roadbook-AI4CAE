An aluminum bar is 100 mm long with a 10 mm × 10 mm cross section. A tensile load of 7,000 N acts on the right end. The left end is fixed along the axis. The right end moves 0.10 mm along that axis, which gives the elongation of the bar.

<h2 id="node">One node in four files</h2>

`bar.inp` lists the initial node positions. CalculiX reads this file and writes the displacements to `bar.dat`. The script `solve.py` matches coordinates and displacements by node ID. It exports the volume mesh to `bar.vtu` and the right end face to `end.vtp`.

Select any node from 9 to 12 to compare its records in all four files. Nodes 1 to 8 appear in `bar.inp`, `bar.dat` and `bar.vtu` only. The diagram shows the original shape. Color indicates axial displacement Uₓ.

<div data-lesson="bar"></div>

<p id="bar-position">Node <span data-point="id">11</span> starts at <span data-point="xyz">(100, 10, 10)</span> mm. Its displacement is <span data-point="u">(0.10, −0.003, −0.003)</span> mm. Adding each displacement component to the corresponding coordinate gives the new position <span data-point="moved">(100.10, 9.997, 9.997)</span> mm.</p>

<p><a href="../../assets/examples/bar.zip" download>Download the bar model, solver results and verification script ↓</a></p>

<h2 id="mesh">Coordinates, mesh and physical fields</h2>

Coordinates locate each node. Connectivity lists the nodes that form each element. The first hexahedron uses nodes 1 through 8, the second nodes 5 through 12. They share the four nodes at midspan.

| File | Contents | Where to find node 11 |
| --- | --- | --- |
| `bar.inp` | Nodes, elements, material, constraints and loads | `11, 100, 10, 10` under `*NODE` |
| `bar.dat` | Displacements, reaction forces and stresses requested from the solver | The row with node ID 11 in `displacements` |
| `bar.vtu` | Two volume elements, 12 nodes and their results | `NodeID[10]` is 11 |
| `end.vtp` | One quadrilateral extracted from the right end and its results | `NodeID[2]` is 11 |

A **physical field** gives the value of a quantity at each location. Axial displacement is 0 mm at the left end, 0.05 mm at midspan and 0.10 mm at the right end. Together, the nodal displacement vectors describe the displacement field on the mesh. The total elongation is a single number, or scalar.

**Why does one node occupy two different positions in the files?** Node 11 is eleventh in the volume mesh. The end face contains only nodes 9 through 12, so node 11 is third. Array indices start at zero, giving `NodeID[10]` and `NodeID[2]`. Use the original ID stored in `NodeID` to match records across files.

In both [VTK XML files](https://docs.vtk.org/en/latest/vtk_file_formats/vtkxml_file_format.html), `Points` stores coordinates and `connectivity` lists the points in each cell. Open “View source file” to find `NodeID` and displacement `U` under `PointData`. Both arrays follow the order of `Points`.

The script averages axial stress `Sxx` over eight integration points per element and writes the mean to `CellData`. The end face inherits the mean from element 2. A `.vtp` file can store points, lines and polygons. A `.vtu` file stores an unstructured mesh that can include triangles, tetrahedra and hexahedra.

<h2 id="solver">Displacement and reaction when the load doubles</h2>

To double the load from 7,000 N to 14,000 N, change `1750.` to `3500.` under `*CLOAD`. The set `RIGHT` contains the four nodes at the right end. The number `1` selects the x direction. The load doubles at each node.

```text
*CLOAD
RIGHT,1,1750.
```

Engineers specify loads in the input file. The solver implements the algorithms for calculating element stiffness and solving the equations.

In a linear elastic static analysis, CalculiX assembles the stiffness matrix K from the elements and material properties. It applies the constraints and solves K u = F for displacement u. Both cases have the same stiffness matrix, so doubling the load vector F doubles the displacement u.

The bar has a Young’s modulus of 70,000 MPa and a Poisson’s ratio of 0.30. The face at x = 0 is fixed in x. The faces at y = 0 and z = 0 each have zero displacement normal to that face. The bar can contract laterally.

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

Suppose a model uses tensile simulations to predict how a bar deforms under different loads. With one sample per load case, the two simulations above give two samples, one at 7,000 N and one at 14,000 N.

For the 7,000 N case, the node coordinates in `bar.inp` give the length and cross-sectional area. The two values under `*ELASTIC` are Young’s modulus and Poisson’s ratio. The four nodes at the right end each carry 1,750 N, giving a total of 7,000 N.

| Prediction | Model inputs | Training target |
| --- | --- | --- |
| Total elongation | Length 100 mm, area 100 mm², Young’s modulus 70,000 MPa and load 7,000 N | Axial displacement at the right end, 0.10 mm |
| Nodal displacements | Coordinates, connectivity, Young’s modulus, Poisson’s ratio, loads and constraints | Three components per node along x, y and z, giving 12 × 3 = 36 values |

A model that predicts the displacement field can use the coordinates in `Points` as one input and the displacements in `U` as the target. Both arrays in `bar.vtu` have 12 rows and three columns. **All 12 rows belong to one sample. Each row describes one node.**

Row 11 describes node 11. Its original coordinates are `(100, 10, 10)` mm. The solver gives a displacement of `(0.10, −0.003, −0.003)` mm. At this node, the negative y and z components show the bar contracting laterally under tension. The contraction depends on Poisson’s ratio, which is 0.30 here.

The [tube crushing example](training.md) includes a training script. It uses 24 simulations to predict peak force from wall thickness and platen speed. A separate set of 24 cases measures prediction error.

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
