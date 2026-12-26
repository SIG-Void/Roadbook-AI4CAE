Select one metric in the results table. Use the case ID to locate the geometry, solver inputs and raw outputs. Recalculate the metric from the outputs and check its value and units. [Match one node across four files](guide.md#node)

<h2 id="what-can-the-available-files-support">Files and checks by application</h2>

| Goal | Evidence | Spot check |
| --- | --- | --- |
| Compare metrics | Cases, definitions, units and evaluation windows | Recover a peak from a trace and match it to the table. |
| Predict fields | Geometry, mesh, fields, boundary conditions and identifiers | Pick a node. Check its coordinates, units, load step and part. |
| Rerun a solver | Material, contacts, constraints, initial conditions, files, versions and commands | Run in a clean folder. Read the log and extract the metric again. |
| Evaluate a change | Both designs, reason, fixed conditions, limits and validation | Compare inputs before comparing results at matching locations and times. |

<h2 id="how-many-independent-cases-are-there">Independent cases and dataset versions</h2>

The [tube table](../../assets/examples/tubes/p366_48_all.csv) contains 54 data rows. Of those, 48 represent distinct combinations of thickness and speed. The other six include mesh studies, duplicate names, parsing errors and a rejected row. [Selection code](../../assets/examples/tubes/fit.py)

The [DeepJEB++ patch](https://huggingface.co/datasets/KAIST-SmartDesignLab/DeepJEB-PP/blob/main/PATCH_README.txt) changed the torque axis from Y to Z. Record the version. Match the load direction, mesh and results to one run before training.

<h2 id="which-files-belong-together">Splits by design or operating condition</h2>

For new designs, assign all loads and mesh refinements of one geometry to the same split. Keep every frame of each trajectory together. For new operating conditions, fix the geometry. Reserve high speeds, high angles of attack or selected load directions for testing.

[Ground-Wing](benchmarks.md#ground-wing) tests new profiles. The [tube example](limits.md) reserves new speeds and wall thicknesses separately.

<h2 id="can-you-use-the-files-in-your-project">Licenses and permitted use</h2>

Review the terms for geometry, meshes, results, code and weights individually. Save the version, license page and citation. If access requires approval, describe the intended training, evaluation and publication. [Datasets and access conditions](data.md)
