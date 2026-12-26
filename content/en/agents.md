A simulation agent can use engineering software to change a case and read the results. In FreeCAD, it can change the loaded face and recalculate displacement. In OpenFOAM, it can adjust inlet conditions and calculate outlet flow. Some plugins make these operations available to AI clients through the Model Context Protocol (MCP).

<h2 id="decisions">How agents use design rules</h2>

In [Mazda and OpenAI’s crash can project](https://openai.com/index/mazda-openai-automotive-design-astra/), the team wrote a Codex skill, a reusable set of design and simulation instructions for the agent. Astra changed the shape in Siemens NX and meshed it in HyperMesh. The simulated folding pattern informed the next revision.

| Engineering question | Tools and evidence |
| --- | --- |
| Which mounts must stay in place? Which loads need verification? | A skill records design constraints and analysis steps. |
| Which previous designs are relevant? | A knowledge base can retrieve designs and simulation results by material and load case. |
| Which designs merit another simulation? | A surrogate estimates performance from previous simulations. For example, [two drag models](screen.md#budget) rank car designs by predicted drag coefficient. |
| Does the design meet its requirements? | A solver calculates the response for specified material properties, loads and boundary conditions. Engineers compare the results with design limits. |

<details class="run-trace" id="load-check">
<summary>Checking a load change · Doubling the tensile load on a bar</summary>
<p>To test load editing, ask the agent to increase the <a href="guide.md#node">bar’s tensile load</a> from 7,000 N to 14,000 N. Request the revised input file and solver output.</p>
<p>In <code>bar.inp</code>, the set <code>RIGHT</code> contains four nodes. The <code>*CLOAD</code> entry should apply 3,500 N to each node along x.</p>
<p>In <code>bar.dat</code>, the left reaction along x should total −14,000 N. The right end should move 0.20 mm along x. <a href="guide.md#solver">Load definition and calculation</a></p>
</details>

## Apply loads to a part

- [FreeCAD MCP](https://github.com/neka-nat/freecad-mcp) — Save a copy of the project before you rerun the finite element analysis. The add-on clears previous results for the selected analysis. Start the add-on. Call `run_fem_analysis` to run CalculiX. Check the fixed faces, loaded faces, force magnitudes and directions in `applied_loads`. Then read the peak equivalent stress and displacement. The add-on requires units when creating or editing a force. Check the force values in existing projects carefully. In a native FreeCAD script, `ConstraintForce.Force = 1000` applies 1 N. Use `ConstraintForce.Force = "1000 N"` to apply 1,000 N. The cantilever example compares the response to a 100 N tip load with beam theory. [Tool reference](https://github.com/neka-nat/freecad-mcp/blob/main/docs/tools.md#fem-analysis) · [Cantilever example](https://github.com/neka-nat/freecad-mcp/blob/main/examples/cantilever_fem.py) · [FreeCAD load case in CADWorld](benchmarks.md#cadworld)

- [AgentFEM MCP](https://github.com/haoming-luo/agentfem-mcp) — Install the AgentFEM runtime locally. Use `create_project` to start from a structural template. Inspect `case.py`. Check the inputs with `validate_project`, then run `submit_run`. Read the results and check status with `get_result_summary`. [Linear elasticity example](https://haoming-luo.github.io/agentfem/examples/ai_assisted_fem/)

- [mcp-fea](https://github.com/benchwire/mcp-fea) — Use `inspect_geometry` to identify mounting faces on a STEP model. It lists face IDs, centers and normals. Specify the material and constraints for a modal analysis to calculate natural frequencies. For deflection and stress under a static load, specify the load and run a linear static analysis. The deployment guide uses Modal cloud computing. Check permission to upload the model first. [Validation and limits](https://github.com/benchwire/mcp-fea/blob/main/docs/validation.md)

## Set up and check OpenFOAM cases

- [EasyFoam](https://github.com/CAS-CLab/EasyFoam) — EasyFoam requires a coding agent with file and command access. Its main target is a single region in OpenFOAM Foundation v13. Check the boundary conditions in `case_spec.json`. After the run, inspect `evidence_summary.json` for mesh quality, residuals, conservation and the requested quantities. [Physical checks](https://github.com/CAS-CLab/EasyFoam/blob/main/skills/workflow/postprocess/physics-validation/SKILL.md) · [ExtFoamBench results](benchmarks.md#extfoambench)

- [Foam-Agent](https://github.com/csml-rpi/Foam-Agent) — Configure a language model before you revise an existing case. The default Docker image includes OpenFOAM Foundation v10. Set `--case_path` to a directory or ZIP file. Foam-Agent saves a copy in `original/` and works in `work/`. Review `OUTPUT/report/workflow_report.html` after the run. [Run an existing case](https://github.com/csml-rpi/Foam-Agent/blob/main/docs/usage.md#existing-cases) · [Tandem wing mesh and conditions](https://github.com/csml-rpi/Foam-Agent/tree/main/examples/tandem-wing)

## Calculate lift and drag on an airfoil

- [xfoil-mcp](https://github.com/Three-Little-Birds/xfoil-mcp) — Install XFOIL before the angle sweep. The NACA 2412 example specifies a Reynolds number of 1.2 million and Mach 0.08. The requested angles range from −2° to 12° in 0.5° steps. Check `polar.csv` for lift, drag and moment coefficients at each angle. [Airfoil coordinates](https://github.com/Three-Little-Birds/xfoil-mcp/blob/main/examples/naca2412.dat) · [Compare with NeuralFoil](models.md#neuralfoil)

## From a structural diagram to a simulation script

- [VFEAgent](https://arxiv.org/html/2605.28978v1) — In the paper, VFEAgent extracts nodes, connections, materials, supports and loads from a drawing and accompanying text. It then generates simulation code such as an Abaqus Python script. Trace a force arrow to its point of application and direction in the script. The [CADWorld load case](benchmarks.md#cadworld) uses similar modeling steps.
