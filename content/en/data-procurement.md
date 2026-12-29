Select one metric in the results table. Use the case ID to locate the geometry, solver inputs and raw outputs. Recalculate the metric from the outputs and check its value and units. [Match one node across four files](guide.md#node)

<h2 id="what-can-the-available-files-support">Files and checks by application</h2>

| Goal | Evidence | Spot check |
| --- | --- | --- |
| Compare peak forces | Case table, force history, units and evaluation window | Find the peak within the specified time or travel range and compare it with the table. |
| Predict displacement fields | Geometry, mesh, displacements, boundary conditions and matching node IDs | Select a node. Check its part, original coordinates, displacement and units at the specified load step. |
| Rerun a solver | Material, contacts, constraints, initial conditions, files, versions and commands | Run in a clean folder. Read the log and extract the metric again. |
| Evaluate a change | Both designs, reason, fixed conditions, limits and validation | Compare inputs before comparing results at matching locations and times. |

<h2 id="how-many-independent-cases-are-there">How to identify duplicate cases and check dataset versions</h2>

The [tube table](../../assets/examples/tubes/p366_48_all.csv) contains 54 data rows. Of those, 48 represent distinct combinations of wall thickness and plate speed. For example, `cb_t2p0_v060` identifies a 2.0 mm wall and a speed of 60 km/h.

Four additional rows compare meshes at 2.0 mm and 120 km/h. Each of two mesh IDs appears twice. One row carries the status `REJECT`. Two more rows carry `ERROR` because their names omit the thickness and speed. The [selection script](../../assets/examples/tubes/fit.py) uses case IDs to select the 48 distinct combinations.

The [DeepJEB++ patch](https://huggingface.co/datasets/KAIST-SmartDesignLab/DeepJEB-PP/blob/main/PATCH_README.txt) changed the torque axis from Y to Z. Record the version. Match the load direction, mesh and results to one run before training.

<h2 id="which-files-belong-together">How to split data for new designs or operating conditions</h2>

For new designs, assign all loads and mesh refinements of one geometry to the same split. Keep every frame of each trajectory together. This keeps test geometries out of training. For new operating conditions, fix the geometry. Reserve high speeds, high angles of attack or selected load directions for testing.

[Ground-Wing](benchmarks.md#ground-wing) tests new profiles. The [tube example](crush.md#limits) reserves new speeds and wall thicknesses separately.

<h2 id="can-you-use-the-files-in-your-project">Licenses and permitted use</h2>

Review the terms for geometry, meshes, results, code and weights individually. Save the version, license page and citation. If access requires approval, describe the intended training, evaluation and publication. [Datasets and access conditions](data.md)
