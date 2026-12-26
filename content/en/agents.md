An agent can rerun a FreeCAD analysis to check loads and displacements. For an OpenFOAM case, it can check boundary conditions, rerun the solver and extract flow rates. Some tools use the Model Context Protocol (MCP) to connect an AI client to engineering software.

<h2 id="decisions">Choosing the next design change</h2>

On Mazda’s crash can project, the team encoded design and simulation guidance in Codex skills. Astra changed geometry in Siemens NX, meshed it in HyperMesh and used the simulated folds to guide its next revision. [Engineering record](https://openai.com/index/mazda-openai-automotive-design-astra/)

Rules specify which mounts to preserve and which loads to check. A knowledge base can retrieve comparable cases by material and operating condition. For a new car, a surrogate can estimate drag from existing data. A solver calculates it under a specified physical model. Engineers decide what to simulate and which results to accept. [Compare two selection methods](screen.md#budget) · [Check solver inputs](guide.md#solver)

To test case setup, give the agent the [bar input file](guide.md#node). Ask it to double the total tensile load and submit the revised file and results. Check that each right-end node carries 3,500 N. Recalculate the left reaction and the right-end displacement to locate errors in setup, solving or extraction.

## Apply loads to a part

- [FreeCAD MCP](https://github.com/neka-nat/freecad-mcp) — Save a copy of the project before you rerun the finite element analysis. The add-on clears previous results for the selected analysis. Start the add-on. Call `run_fem_analysis` to run CalculiX. Check the fixed faces, loaded faces, force magnitudes and directions in `applied_loads`. Then read the peak equivalent stress and displacement. In a native FreeCAD script, `ConstraintForce.Force = 1000` applies 1 N. Use `"1000 N"` for a 1,000 N load. The add-on requires units when creating or editing a force. Check existing projects separately. The cantilever example compares the response to a 100 N tip load with beam theory. [Tool reference](https://github.com/neka-nat/freecad-mcp/blob/main/docs/tools.md#fem-analysis) · [Cantilever example](https://github.com/neka-nat/freecad-mcp/blob/main/examples/cantilever_fem.py) · [FreeCAD load case in CADWorld](benchmarks.md#cadworld)

- [AgentFEM MCP](https://github.com/haoming-luo/agentfem-mcp) — Install the AgentFEM runtime locally. Use `create_project` to start from a structural template. Inspect `case.py`. Check the inputs with `validate_project`, then run `submit_run`. Read the results and check status with `get_result_summary`. [Linear elasticity example](https://haoming-luo.github.io/agentfem/examples/ai_assisted_fem/)

- [mcp-fea](https://github.com/benchwire/mcp-fea) — Use `inspect_geometry` to identify mounting faces on a STEP model. It lists face IDs, centers and normals. Supply the material and constraints for a static or modal study. Inspect deflection, stress or natural frequencies. The deployment guide uses Modal cloud computing. Check permission to upload the model first. [Validation and limits](https://github.com/benchwire/mcp-fea/blob/main/docs/validation.md)

## Set up and check OpenFOAM cases

- [EasyFoam](https://github.com/CAS-CLab/EasyFoam) — EasyFoam requires a coding agent with file and command access. Its main target is a single region in OpenFOAM Foundation v13. Check the boundary conditions in `case_spec.json`. After the run, inspect `evidence_summary.json` for mesh quality, residuals, conservation and the requested quantities. [Physical checks](https://github.com/CAS-CLab/EasyFoam/blob/main/skills/workflow/postprocess/physics-validation/SKILL.md) · [ExtFoamBench results](benchmarks.md#extfoambench)

- [Foam-Agent](https://github.com/csml-rpi/Foam-Agent) — Configure a language model before you revise an existing case. The default Docker image includes OpenFOAM Foundation v10. Set `--case_path` to a directory or ZIP file. Foam-Agent saves a copy in `original/` and works in `work/`. Review `OUTPUT/report/workflow_report.html` after the run. [Run an existing case](https://github.com/csml-rpi/Foam-Agent/blob/main/docs/usage.md#existing-cases) · [Tandem wing mesh and conditions](https://github.com/csml-rpi/Foam-Agent/tree/main/examples/tandem-wing)

## Calculate lift and drag on an airfoil

- [xfoil-mcp](https://github.com/Three-Little-Birds/xfoil-mcp) — Install XFOIL before the angle sweep. The NACA 2412 example specifies a Reynolds number of 1.2 million and Mach 0.08. The requested angles range from −2° to 12° in 0.5° steps. Check `polar.csv` for lift, drag and moment coefficients at each angle. [Airfoil coordinates](https://github.com/Three-Little-Birds/xfoil-mcp/blob/main/examples/naca2412.dat) · [Compare with NeuralFoil](models.md#neuralfoil)

## From a structural diagram to a simulation script

- [VFEAgent](https://arxiv.org/html/2605.28978v1) — In the paper, VFEAgent extracts nodes, connections, materials, supports and loads from a drawing and accompanying text. It then generates simulation code such as an Abaqus Python script. Trace a force arrow to its point of application and direction in the script. The [CADWorld load case](benchmarks.md#cadworld) uses similar modeling steps.
