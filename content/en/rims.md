In simulations of 904 rims on the same car, Rim0589 had the lowest wheel-region drag. It tied for 314th on vehicle drag. Rim0265 had the lowest vehicle drag and ranked fourth in the wheel region.

## Which designs make both shortlists?

The [DrivAerRim](https://arxiv.org/abs/2611.08842) team at Tongji and Chalmers changed only the rims on one estate car. The body, tires and flow conditions stayed fixed. The wheel region includes the wheel assemblies, wheelhouses and suspension. The two rankings use the drag coefficient (CD) for this region and for the entire vehicle. Each ranking uses the 90th lowest drag coefficient in the [published simulations](https://huggingface.co/datasets/BeyondXia1212/DrivAerRim/tree/5785345d66b63409df6057cf94635a2a5f129b2a/NumData) as its cutoff.

| Ranking | Drag coefficient at rank 90 | Designs including ties |
| --- | ---: | ---: |
| Wheel region | 0.0662 | 97 |
| Complete vehicle | 0.2385 | 92 |

**The two lists share 39 designs.** Checking only the 97 designs selected by wheel-region CD would miss 53 of the 92 designs meeting the vehicle drag target. The slider changes the wheel-region cutoff while keeping the vehicle target at CD ≤ 0.2385.

<div id="rim-selection" hidden>
<label for="region-rank">Wheel-region rank cutoff</label>
<output for="region-rank"></output>
<input id="region-rank" type="range" min="1" max="904" value="90">
<div class="rim-bar" aria-hidden="true"></div>
<div class="rim-counts" aria-live="polite"></div>
</div>

A wheel-region cutoff at rank 511 retains all 92 targets. Including ties brings the total to **527 designs**. This screening uses simulated wheel-region CD. To compare surrogate predictions instead, count missed designs at the same vehicle drag target and simulation budget.

## Compare two rims

| Rim | Wheel-region CD | Vehicle CD |
| --- | ---: | ---: |
| Rim0589 | 0.0578 | 0.2409 |
| Rim0265 | 0.0616 | 0.2334 |

Switching from Rim0589 to Rim0265 increases wheel-region CD by 0.0038 and reduces vehicle CD by 0.0075. Plot the two columns in `Cd_Accumulated_Combined.csv` against distance along the body. Check surface pressure where the cumulative drag curves diverge.

[Figure 1 and Table 3](https://arxiv.org/html/2611.08842v1#Sx3.T3) define the components. The [authors’ script](https://github.com/Beyond0619/DrivAerRim/blob/2fa74d5246bfdc3bd141e729dff23d9b07150b97/Codes/plot_rim_aero_analysis.py#L308-L318) sums signed contributions from the wheel assembly, wheelhouse and suspension at both left wheels. Double the sum to include the right side. Ventilation drag from torque has separate columns. Read vehicle drag from `Cd`.

## Reproduce the rankings

Save the [original coefficient table ↓](https://huggingface.co/datasets/BeyondXia1212/DrivAerRim/resolve/5785345d66b63409df6057cf94635a2a5f129b2a/NumData/Force_Coefficients_Combined.csv) and the <a href="../../assets/examples/rims.py" download>Python script ↓</a> in one directory. The original table uses [CC BY-NC 4.0](https://huggingface.co/datasets/BeyondXia1212/DrivAerRim#license-and-provenance). Both rankings include all ties at the published precision.

```bash
python3 rims.py
python3 rims.py --rank 180 --target 90
```

The second command sets the wheel-region cutoff to rank 180 and keeps the vehicle cutoff at rank 90. Including ties, 196 designs qualify and 59 of them meet the vehicle drag target.

## Check the result against a wind tunnel

All 904 simulations used a smooth underbody in open-road conditions at 140 km/h and zero yaw. The researchers averaged the last 500 iterations of each steady simulation.

A separate wind tunnel test compared vehicle drag with and without front wheel deflectors. It used a [detailed underbody, restraint posts and a five-belt ground system](https://arxiv.org/html/2611.08842v1#Sx2.F1). In the [wind tunnel comparison in Figure 11](https://arxiv.org/html/2611.08842v1#Sx5.F11), front wheel deflectors reduced measured vehicle CD by about 0.007. Four turbulence models predicted reductions of about 0.010 to 0.014.

Another wind tunnel study tested rim changes. [Figure 33 of BYD Toyota’s bZ3 study](https://castjournals.cast.org.cn/joweb/qcgcxb/CN/1154016882916057679) compares design changes on a clay model. Some underbody changes produced opposite drag trends in simulation and testing. For rim changes, transient simulations with a sliding mesh agreed more closely with measurements. Both the solver method and wheel rotation treatment changed between the two setups.

[How Mazda and OpenAI checked vehicle drag](mazda.md) · [Pressure prediction across body styles](benchmarks.md#carbench)
