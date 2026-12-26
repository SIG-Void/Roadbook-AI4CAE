# WingBench · Flight condition CL = 0.66 · A065

Run `python3 replay.py` in this directory. Compare the output with `results.csv`.
The program reads the recorded lift and drag coefficients at three Mach numbers.
It calculates the geometric mean of their ratios for each accepted design.
It checks each score against the published value. A blank score preserves a failed or inconclusive query.

The [WingBench authors](https://davidxia3.github.io/wingbench/) chose this example for its large improvement.
Their comparison of three agents uses the first four queries per episode.
Queries 5 to 32 belong to the extension for the open-ended agent.
These files cover online proposals and outcomes. Private recommendation grades and internal agent sessions are outside this extract.

## Source records

[WingBench data and definitions](https://github.com/davidxia3/wingbench/tree/72622be29c81206adfea5daf7419849309c40879/data) · [Publication](https://arxiv.org/abs/2611.28418v2).
The source tables retain their original columns. Each table contains rows for this example only.

- `evaluations.csv` contains the 32 online requests for A065 and their reason codes.
- `wings.csv` contains the 38 design parameters for each of the 31 distinct geometries. Join on `wing`.
- `cfd_conditions.csv` contains 93 condition records. Join on `evaluation`. The mesh failed for E0499 before flow calculations started.
- `replay.py` and `results.csv` reproduce the scores from recorded outputs with the Python standard library.

Copyright © 2026 the WingBench authors. See [LICENSE](LICENSE) for the source license.
