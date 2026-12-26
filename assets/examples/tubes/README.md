# Predict peak crushing force

Run `python3 fit.py` here. Compare the output with results.csv. Python 3.9 or later is sufficient.

Min-Seok Bang and Bo-Sung Shin, [Finite element dataset of axially crushed AA6061-T6 square tubes with physics-informed neural surrogate training code](https://data.mendeley.com/datasets/995pmsk2b2/3), version 3, December 2026. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The source CSV is unchanged. SHA-256 for p366_48_all.csv is 79ef175f6a62b248a13760a2043d4db10f3d33c519d604014984cf2b068a75b7.

SIGVoid fitted simple linear regressions to PCF_raw_kN. These results describe the supplied finite element cases. The sensitivity check excludes the flagged 2 mm case at 160 km/h.

For an independent check of the source labels, download `data/fe_inputs.zip` from the version 3 source.
Run `python3 fit.py --check-peaks fe_inputs.zip`. Keep the archive compressed.
The check uses the recorded time and impulse. It retains intervals whose end travel is at most `L_W0_mm`.
The separate 6 ms exercise uses a fixed time limit for two 60 km/h cases.
