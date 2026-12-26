At 60 km/h, increasing the wall thickness from 2.0 to 2.5 mm raised the simulated **peak force in the first 6 ms** by 62.25 kN. This increase was about 26.4%. Both tubes had the same external dimensions.

## Force at the moving plate

[Bang and Shin](https://data.mendeley.com/datasets/995pmsk2b2/3) simulated axial crushing in OpenRadioss. A rigid plate compresses each AA6061-T6 aluminum tube at constant speed. Each tube measures 85 × 85 × 220 mm. The plot covers the first 6 ms, when the plate travels 100 mm.

![Crushing force over time for two tube walls](../../assets/figures/force-en.svg "Interface force during the first 6 ms. The dots mark the peaks.")

The horizontal axis above shows time. The area under each curve gives the contact impulse. To calculate work, use displacement on the horizontal axis. At constant plate speed, displacement equals speed times elapsed time. The area under the force–displacement curve gives the work done by the plate over that stroke.

A crash box absorbs energy as it deforms. Designers can compare energy absorption at a common limit on peak force transmitted to the body. [Mazda’s crash box](mazda.md#crash) illustrates this comparison.

## Recover force from impulse

[Download the data and code](../../assets/harbor/crash-peak.zip). Extract the archive. Run `python3 solution/peak.py` in `crash-peak`. Each input file contains 600 rows. The columns `time_s` and `impulse_z_Ns` record sample time and cumulative contact impulse along the Z axis.

Divide each change in impulse by the elapsed time to obtain the average force for that interval. Compression has a negative sign in these records. Reverse the sign and divide by 1,000 to convert N to kN. The script reports the largest interval average and the time when that interval ended.

| Wall | Peak in the first 6 ms | Interval end |
| --- | ---: | ---: |
| 2.0 mm | 236.0701 kN | 0.2000281 ms |
| 2.5 mm | 298.3160 kN | 0.1000205 ms |

## Why keep the original time column?

The first intervals last 10.0683 μs and 10.0808 μs respectively. Assuming a fixed 10 μs step changes the forces. Both peaks in the first 6 ms match `PCF_raw_kN` for `cb_t2p0_v060` and `cb_t2p5_v060` in [the case table](../../assets/examples/tubes/p366_48_all.csv).

Both peaks occur in the first 100 mm of travel. The authors’ peak windows extend to about 105.62 and 113.77 mm respectively, as recorded in `L_W0_mm`.

For the [4.0 mm tube at 110 km/h](training.md), the table gives a peak of 483.69 kN within the first 133.07 mm. The peak in the first 6 ms was 505.29 kN at 178.14 mm of travel.

**The ranking reverses over the full simulation records.** The 2.0 mm tube reached 878.12 kN after 199.83 mm of travel. The 2.5 mm tube reached 529.23 kN after 187.83 mm. The simulations ended at different strokes. The 26.4% increase applies to the first 100 mm of travel for both tubes.

[Check four values in Harbor](harbor.md) · [Train a model to predict the peak](training.md)
