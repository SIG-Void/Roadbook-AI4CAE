# Peak crushing force

Run these commands from this directory with Python 3. No external libraries are necessary.

```sh
python3 solution/peak.py > peaks.json
python3 tests/verify.py peaks.json
```

For separate containers, install Harbor 0.25.0 and start Docker. Run these commands from the parent directory.

```sh
harbor run -p ./crash-peak -a oracle
harbor run -p ./crash-peak -a nop
```

The reference submission scores 1. An empty submission scores 0. Each trial records checks.json and reward.txt under verifier/.

## Data

Min-Seok Bang and Bo-Sung Shin, [AA6061-T6 square tubes, version 3](https://doi.org/10.17632/995pmsk2b2.3), 2026. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

SIGVoid extracted time and cumulative axial impulse from the two OpenRadioss T01 tables. The tables cover the first 6 ms. Column names include units. The peak references agree with PCF_raw_kN in p366_48_all.csv. Time references use the right endpoint. This exercise measures postprocessing of simulation output.
