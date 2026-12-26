Identify the software from the solver inputs, run scripts and results. Before rerunning a case, match the original software version, units and boundary conditions. [Read .inp, .dat, .vtu and .vtp files for the same bar](guide.md#node)

## Geometry and meshing

- [FreeCAD](https://www.freecad.org/) opens `.FCStd` projects. Locate the part, materials, fixed faces and loads in the model tree. [CADWorld](benchmarks.md#cadworld) requires a 200 N force on a specified face in one task.
- [Gmsh](https://gmsh.info/doc/texinfo/gmsh.html) uses `.geo` for geometry and meshing commands. The `.msh` file holds the mesh. Verify physical groups for inlets, walls and loaded faces after export.

## Structural mechanics

- [CalculiX](https://github.com/Dhondtguido/CalculiX) reads `.inp` files. Check node sets, element sets, materials, restraints and steps. Inspect fields in `.frd` and requested nodal or element results in `.dat`.
- [OpenRadioss](https://openradioss.atlassian.net/wiki/spaces/OPENRADIOSS/overview) supports explicit impact analysis. The [tube study](https://data.mendeley.com/datasets/995pmsk2b2/3) provides model files, solver controls and interface histories. For peak force, start with [two time records](crush.md).

## Aerodynamics and fluid mechanics

- [OpenFOAM](https://openfoam.org/) cases often store initial fields and boundary conditions in `0`. Check `constant` for mesh and properties, and `system` for numerical settings. Match the distribution and version. [Check run status and physical outputs](benchmarks.md#extfoambench).
- [SU2](https://su2code.github.io/tutorials/Inviscid_ONERAM6/) includes an ONERA M6 wing tutorial. Check free-stream conditions, reference values and boundary markers in `.cfg`. Compare pressure coefficients at matching span stations.

## Reviewing results

- [ParaView](https://docs.paraview.org/en/latest/UsersGuide/filteringData.html) reads VTU and VTP files. Use Slice for sections and Plot Over Line for matched profiles. Keep color limits, time steps and coordinates consistent. [Sample wing files](https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset/tree/main/dataset/0001)
