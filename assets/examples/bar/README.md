# Axial tension in a square bar

The 100 mm aluminium bar has a 10 mm × 10 mm cross section. Two C3D8 elements connect 12 nodes. The units are mm, N and MPa. The elastic modulus is 70,000 MPa and Poisson’s ratio is 0.30.

The x = 0 face restrains x displacement. The y = 0 and z = 0 planes restrain their respective normal displacements. The remaining faces can move as the bar contracts laterally. Each node on the right face receives 1,750 N in the positive x direction.

## Trace node 11

| File | What to inspect |
| --- | --- |
| `bar.inp` | The `*NODE` block places node 11 at (100, 10, 10) mm. The `RIGHT` set contains nodes 9 through 12. |
| `bar.dat` | CalculiX 2.23 reports the displacement of node 11 as (0.100, −0.003, −0.003) mm. The left face carries an x reaction of −7,000 N. |
| `bar.vtu` | The volume mesh contains two hexahedra. The zero-based point index of node 11 is 10. |
| `end.vtp` | The loaded face contains one quadrilateral. The local point index of node 11 is 2. |

Both VTK files store the original coordinates. Match `NodeID` to the corresponding row in the three-component displacement array `U`. Each cell stores the source `ElementID` and its mean axial stress `Sxx` over eight integration points. The loaded face inherits that mean from element 2.

## Reproduce the result

Run the commands in this folder with Python 3.9 or later. The script uses the standard library.

- `python3 solve.py` checks the supplied CalculiX output against the analytical solution and regenerates both VTK files.
- `python3 solve.py --ccx ccx` runs CalculiX first and replaces `bar.dat` after checking the solution. Supply the absolute executable path if needed.

The total tensile force is 4 × 1,750 = 7,000 N. Dividing by 100 mm² gives 70 MPa. The axial strain is 70 / 70,000 = 0.001. Multiplying by 100 mm gives the 0.100 mm elongation.

To test a second load, copy this folder and change `RIGHT,1,1750.` to `RIGHT,1,3500.` in `bar.inp`. Rerun the second command. The linear elastic model gives 140 MPa and 0.200 mm. The script assumes this mesh, material and load pattern.

[CalculiX](https://www.calculix.de/) · [VTK XML format](https://docs.vtk.org/en/latest/vtk_file_formats/vtkxml_file_format.html)
