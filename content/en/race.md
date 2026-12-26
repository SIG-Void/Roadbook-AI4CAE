Two Formula Student teams in China report nearly identical downforce-to-drag ratios of about 3.23. Their reported front axle shares are 45.0% and 50.2%, a difference of 5.2 percentage points.

## Read the whole-car column

[The third FSAERO survey](https://fsaero.org/?p=200) specifies coordinates, geometry groups, wheel rotation and postprocessing. Both teams entered the physical-car category. The published values use positive downforce.

| Car and source | Total CLA (m²) | Total CDA (m²) | CLA / CDA | Front share |
| --- | ---: | ---: | ---: | ---: |
| [Shenzhen Polytechnic University MY-25](https://fsaero.org/?p=1113) | 5.606 | 1.736 | 3.2293 | 45.0% |
| [Hefei University of Technology YY16-EVO](https://fsaero.org/?p=860) | 7.44 | 2.307 | 3.2250 | 50.2% |

CLA and CDA are the lift and drag coefficients multiplied by the reference area. That area cancels in the ratio, giving downforce per unit of drag. Multiply CLA in m² by the incoming dynamic pressure in Pa to obtain downforce in N.

![Front and rear load shares for two cars](../../assets/figures/balance-en.svg "Each bar represents total downforce for one car. The left segment shows the front share and the right segment shows the rear share.")

## What reaches the axle?

The MY-25 front wing contributes 1.586 m² to CLA. The equivalent CLA at the front axle is 5.606 m² × 0.450 = 2.5227 m². The wing figure measures one component. The axle value includes forces and moments from the floor, body, rear wing and other components.

## Checks after a rear wing change

Keep speed, attitude, wheel rotation and ride height fixed. Compare drag, downforce and front share before and after the change. The two published cars have different geometries and chassis. To isolate a rear wing, change only that part on one car and repeat the calculation.

[Download the readings, script and results](../../assets/examples/racing.zip). Extract the files. Open the `racing` directory and run `python3 balance.py`. The script reads the teams’ reported CLA, CDA and front share. It calculates the downforce-to-drag ratio, rear share and equivalent CLA at each axle.
