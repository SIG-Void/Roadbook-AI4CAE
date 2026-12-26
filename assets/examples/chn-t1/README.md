# CHN-T1 wind tunnel measurements

Jia Meng (2026). [Aerodynamic Data for Validation: The CHN-T1 Large Aircraft Standard Model Dataset](https://doi.org/10.5281/zenodo.21422698). Zenodo. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The three source CSV files are unchanged. The following calculations use Python 3 and its standard library. Run the commands in this directory. Each file contains samples from one sweep.

## Fixed angle range

Run `python3 polar.py` and compare the output with `results.csv`. The script averages samples between 1.9° and 2.1° inclusive in each file. It divides mean CL by mean CD.

## Fixed lift coefficient

Run `python3 polar.py --cl 0.50`. [Section 3.2.1 of the CHN-T1 study](https://www.mdpi.com/2226-4310/13/9/797) uses this reference CL and linear interpolation. These results use the total drag coefficient CD in the original files. CL is the lift coefficient. The header counts as row 1.

| File | Rows | Angle of attack (°) | CD | CL/CD |
| --- | ---: | ---: | ---: | ---: |
| `Re65e5_Ma078.csv` | 257–258 | 2.64532 | 0.03071776 | 16.2772 |
| `Re65e5_Ma078R.csv` | 256–257 | 2.64232 | 0.03062968 | 16.3240 |
| `Re65e5_Ma085.csv` | 267–268 | 3.82842 | 0.05990135 | 8.3471 |

The script checks adjacent samples in file order. For CL values that bracket the target, it calculates `w = (target - CL₁) / (CL₂ - CL₁)`. For each of Alpha and CD, it calculates `x = x₁ + w × (x₂ - x₁)`. The ratio uses the unrounded CD.

An exact match uses the measured values and repeats the row number. The script requires at least two samples per sweep. It stops if a sweep has multiple matches or the target falls outside its measured range. Check the reported rows before selecting a single branch of the curve.
