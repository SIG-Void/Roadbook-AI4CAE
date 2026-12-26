An aluminum bar is 100 mm long with a 10 mm × 10 mm cross section. Under 7,000 N of axial tension, CalculiX gives an elongation of 0.10 mm. In `bar.dat`, this is the displacement along x at node 11 on the right end.

<h2 id="node">One node in four files</h2>

Select a node and switch files to compare its coordinates and displacement. Open “View source file” to locate the corresponding lines. The diagram shows the original shape. Color indicates axial displacement Uₓ.

<div data-lesson="bar"></div>

Each of the four nodes at the right end carries 1,750 N. Node 11 starts at (100, 10, 10) mm, a corner of the right end. It moves 0.10 mm along x and −0.003 mm along both y and z. Adding these displacements to the original coordinates gives its new position, (100.10, 9.997, 9.997) mm.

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

In [VTK XML files](https://docs.vtk.org/en/latest/vtk_file_formats/vtkxml_file_format.html), `Points` stores coordinates and `connectivity` lists the points in each cell. Here, `PointData` stores the displacement vector `U` at each node. The script averages axial stress `Sxx` over eight integration points per element and writes the mean to `CellData`. The end face inherits the mean from element 2.

A `.vtp` file can store points, lines and polygons. A `.vtu` file stores an unstructured mesh that can include triangles, tetrahedra and hexahedra. Both formats can carry field data.

The `NodeID` array preserves the original node numbers. Indices in brackets start at zero. In `bar.vtu`, node 11 is the eleventh entry in the array labeled `Name="NodeID"`, at `NodeID[10]`. The end face contains only nodes 9 through 12. Node 11 is third in `end.vtp`, at `NodeID[2]`.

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

Both CalculiX 2.23 solutions agree with the formulas for a bar of uniform cross section. The model assumes small deformations and linear elasticity. A yield check also requires material data for the specific aluminum alloy.

Use Python 3.9 or later. Extract the archive and open the `bar` directory. Run `python3 solve.py` to read the supplied `bar.dat`, check reactions, stresses and displacements, and regenerate both VTK files. To solve a new load case with [CalculiX](https://www.calculix.de/), copy the directory and edit `bar.inp` in the copy. Run `python3 solve.py --ccx ccx` there. If the shell cannot find `ccx`, replace the final `ccx` with its absolute path.

<h2 id="files">Engineering files and their uses</h2>

| Task | File and source | What to check before reuse |
| --- | --- | --- |
| Vary hole spacing or plate thickness | Keep the native CAD part, such as a SOLIDWORKS `.sldprt` file. | Check whether sketches, dimensions and constraints in the feature tree still drive the geometry. An imported solid may contain only the final shape. |
| Mesh a part in another program | Export [STEP geometry](https://cad.onshape.com/help/Content/Document/working_with_imported_cad.htm) from CAD or approximate the surface with [STL](https://vtk.org/doc/nightly/html/classvtkSTLWriter.html) triangles. | Check units, surface accuracy, gaps and part positions. |
| Prepare a structural analysis | In Abaqus/CAE, [Job → Write Input](https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-anajobmanwritebtn.htm) writes an `.inp` file. The bar example uses CalculiX syntax. | Check keyword and element support, materials, loads and constraints. Keep the [`.cae` database](https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-impinputfiles.htm) for further editing in Abaqus/CAE. |
| Save a flow simulation | Fluent writes `.cas.h5` and `.dat.h5` through [Case / Data](https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/flu_ug/flu_ug_CaseDataFiles.html). | The case file holds the mesh, boundary conditions and solver settings. The data file holds flow fields and convergence history. Match both binary HDF5 files by case and time step. |
| Export selected results | Fluent versions with [VTK export](https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/flu_ug/flu_ug_sec_file_export_steps.html) let you select surfaces, cell zones and quantities. | Check the exported regions, coordinate system, fields and units. Retain the original solver settings for reruns. |

<h2 id="handoff">Training data for elongation and displacement fields</h2>

**Total elongation** requires one target value per case. The inputs can occupy one row with length, cross-sectional area, Young’s modulus and axial load.

**A displacement field** has three components per node, along x, y and z. Inputs can include coordinates, connectivity, material properties and the positions and directions of loads and constraints. Lateral contraction also depends on Poisson’s ratio, fixed at 0.30 here.

The bar has 12 nodes. Coordinates and displacements each form a 12 × 3 array in the same node order. Row 11 holds `100, 10, 10` in the coordinate array and `0.1, -0.003, -0.003` in the displacement array.

CalculiX solves this example. The script `solve.py` checks the results and exports the VTK files. For surrogate training, a data loader assembles inputs and targets into numerical arrays for the model. Formats such as [SafeTensors](https://github.com/safetensors/safetensors#format) store array names, shapes and data types. Check the dataset documentation for the direction and units of each column.

[Predict drag from 16 shape parameters](screen.md#error) · [Transfer wing loads to a structural model](workflow.md#teams) · [Check load directions in a benchmark](benchmarks.md#score-fork)
