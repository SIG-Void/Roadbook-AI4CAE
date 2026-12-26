In the [tensile bar example](guide.md#node), CalculiX reads the `.inp` file and writes nodal displacements to `.dat`. Open `.vtu` in ParaView to see the displacement field inside the bar or `.vtp` to inspect the end face. Before rerunning a case, match the original software version, units and boundary conditions.

## Geometry and meshing

- [FreeCAD](https://www.freecad.org/) opens `.FCStd` projects. If the project includes a finite element analysis, check the part, materials, fixed faces and loads in the model tree. [CADWorld](benchmarks.md#cadworld) requires a 200 N force on a specified face in one task.
- [Gmsh](https://gmsh.info/doc/texinfo/gmsh.html) uses `.geo` for geometry and meshing commands. The `.msh` file holds the mesh. Verify physical groups for inlets, walls and loaded faces after export.

## Structural mechanics

- [CalculiX](https://github.com/Dhondtguido/CalculiX) reads `.inp` files. Check node sets, element sets, materials, restraints and steps. Inspect fields in `.frd` and requested nodal or element results in `.dat`.
- [OpenRadioss](https://openradioss.atlassian.net/wiki/spaces/OPENRADIOSS/overview) supports explicit impact analysis. The [tube study](https://data.mendeley.com/datasets/995pmsk2b2/3) provides model files, solver controls and impulse records for contact between the plate and tube. The [two tube simulations](crush.md) show how to calculate force from changes in impulse over successive time intervals and find the peak.

## Aerodynamics and fluid mechanics

- [OpenFOAM](https://openfoam.org/) cases often store initial fields and boundary conditions in `0`. Check `constant` for mesh and properties, and `system` for numerical settings. Match the distribution and version. [ExtFoamBench](benchmarks.md#extfoambench) checks solver completion, numerical stability and agreement with reference values for the requested quantities.
- [SU2](https://su2code.github.io/tutorials/Inviscid_ONERAM6/) includes an ONERA M6 wing tutorial. Check free-stream conditions, reference values and boundary markers in `.cfg`. At several sections along the span, compare pressure coefficients from the leading edge to the trailing edge.

## Reviewing results

- [ParaView](https://docs.paraview.org/en/latest/UsersGuide/filteringData.html) reads VTU and VTP files. Use Slice to inspect a section of a volume mesh. To compare two designs, use Plot Over Line with the same endpoints and field in both models. Keep color limits, time steps and coordinate systems consistent. For wing surface pressure, open `surface_solution.vtu` in [wing sample 0001](https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset/tree/main/dataset/0001).
