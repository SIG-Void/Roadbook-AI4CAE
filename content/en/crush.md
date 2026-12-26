At 60 km/h, the simulated **peak force in the first 6 ms** rose by 62.25 kN, about 26.4%. Wall thickness increased from 2.0 to 2.5 mm. The external dimensions stayed the same.

## Force at the moving plate

[Bang and Shin](https://data.mendeley.com/datasets/995pmsk2b2/3) simulated axial crushing in OpenRadioss. A rigid plate compresses each AA6061-T6 aluminum tube at constant speed. Each tube measures 85 × 85 × 220 mm. The plot covers the first 6 ms, when the plate travels 100 mm.

![Crushing force over time for two tube walls](../../assets/figures/force-en.svg "Interface force during the first 6 ms. The dots mark the peaks.")

A crash box absorbs energy as it deforms. The area under a force–displacement curve measures work over that stroke. Peak force tells you the highest load during the interval. A design team can limit this peak while comparing energy absorption. [Mazda’s crash box](mazda.md#crash)

## Recover force from impulse

[Download the data and code](../../assets/harbor/crash-peak.zip). Extract the archive. Run `python3 solution/peak.py` in `crash-peak`. Each input file has 600 samples of time and cumulative axial impulse.

Divide each impulse change by the actual time interval to obtain an average force. Compression has a negative sign in these records. Reverse the sign and divide by 1,000 to convert N to kN. Use the end of the interval as its timestamp.

| Wall | Peak in the first 6 ms | Interval end |
| --- | ---: | ---: |
| 2.0 mm | 236.0701 kN | 0.2000281 ms |
| 2.5 mm | 298.3160 kN | 0.1000205 ms |

## Why keep the original time column?

The first intervals last 10.0683 μs and 10.0808 μs respectively. Assuming a fixed 10 μs step changes the forces. Both peaks match `PCF_raw_kN` for `cb_t2p0_v060` and `cb_t2p5_v060` in [the case table](../../assets/examples/tubes/p366_48_all.csv).

**The stroke range also matters.** Over the full records, the 2.0 mm tube reaches 878.12 kN after 199.83 mm of travel. The 2.5 mm tube reaches 529.23 kN after 187.83 mm. Use the same stroke range to compare the two walls.

[Check four values in Harbor](harbor.md) · [Train a model to predict the peak](training.md)
