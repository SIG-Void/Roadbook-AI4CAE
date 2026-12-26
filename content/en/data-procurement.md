A useful simulation record connects one configuration to a specific number in a result table. Trace a single case through its inputs and outputs before downloading a large collection.

## What can the available files support?

| Goal | Evidence | Spot check |
| --- | --- | --- |
| Compare metrics | Cases, definitions, units and evaluation windows | Recover a peak from a trace and match it to the table. |
| Predict fields | Geometry, mesh, fields, boundary conditions and identifiers | Pick a node. Check its coordinates, units, load step and part. |
| Rerun a solver | Material, contacts, constraints, initial conditions, files, versions and commands | Run in a clean folder. Read the log and extract the metric again. |
| Evaluate a change | Both designs, reason, fixed conditions, limits and validation | Compare inputs before comparing results at matching locations and times. |

## How many independent cases are there?

The [tube table](../../assets/examples/tubes/p366_48_all.csv) contains 54 data rows. Of those, 48 represent distinct combinations of thickness and speed. The other six include mesh studies, duplicate names, parsing errors and a rejected row. [Selection code](../../assets/examples/tubes/fit.py)

The [DeepJEB++ patch](https://huggingface.co/datasets/KAIST-SmartDesignLab/DeepJEB-PP/blob/main/PATCH_README.txt) changed the torque axis from Y to Z. Record the version. Match the load direction, mesh and results to one run before training.

## Which files belong together?

To test new designs, group all load cases and mesh refinements of the same geometry together. Keep all frames from a trajectory together. To test new conditions, hold geometry fixed and reserve high speeds, high angles or different loading directions.

[Ground-Wing](benchmarks.md#ground-wing) tests new profiles. The [tube example](limits.md) reserves new speeds and wall thicknesses separately.

## Can you use the files in your project?

Review the terms for geometry, meshes, results, code and weights individually. Save the version, license page and citation. If access requires approval, describe the intended training, evaluation and publication. [Datasets and access conditions](data.md)
