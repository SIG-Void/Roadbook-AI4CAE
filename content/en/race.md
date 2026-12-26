The two Formula Student cars from Shenzhen and Hefei each had a downforce-to-drag ratio of about 3.23 in straight-line simulations. Their front axles carried 45.0% and 50.2% of total downforce, respectively, a difference of 5.2 percentage points.

## Read the whole-car column

[The third FSAERO survey](https://fsaero.org/?p=200) specifies coordinates, geometry groups, wheel rotation and postprocessing. Both teams entered the physical-car category. The table uses the whole-car column from each team’s simulation results. Both teams report downforce as positive.

| Car and source | Total CLA (m²) | Total CDA (m²) | CLA / CDA | Front share |
| --- | ---: | ---: | ---: | ---: |
| [Shenzhen Polytechnic University MY-25](https://fsaero.org/?p=1113) | 5.606 | 1.736 | 3.2293 | 45.0% |
| [Hefei University of Technology YY16-EVO](https://fsaero.org/?p=860) | 7.44 | 2.307 | 3.2250 | 50.2% |

CLA and CDA are the lift and drag coefficients multiplied by the reference area. That area cancels in the ratio, giving downforce per unit of drag. Multiply CLA in m² by the incoming dynamic pressure in Pa to obtain downforce in N.

![Front and rear load shares for two cars](../../assets/figures/balance-en.svg "Each bar represents total downforce for one car. The left segment shows the front share and the right segment shows the rear share.")

## What reaches the axle?

The MY-25 front wing alone accounts for 1.586 m² of CLA. Multiplying total CLA by the front share gives an equivalent front axle CLA of 5.606 m² × 0.450 = 2.5227 m². Forces and moments from the floor, body, rear wing and other components affect that share. The same calculation gives 7.44 m² × 0.502 ≈ 3.7349 m² for the YY16-EVO front axle.

## Checks after a rear wing change

The two cars differ in geometry and chassis design. To isolate the effect of the rear wing, change only that part on one car. Keep speed, attitude, wheel rotation and ride height fixed. Compare total drag, downforce and front axle share before and after the change.

[Download the readings, script and results](../../assets/examples/racing.zip). Extract the files. Open the `racing` directory and run `python3 balance.py`. The script reads the teams’ reported CLA, CDA and front share. It calculates the downforce-to-drag ratio, rear share and equivalent CLA at each axle.
