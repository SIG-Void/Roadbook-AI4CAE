An airfoil describes a two-dimensional section. On a wing, the spanwise loads, tip flow and structural deflection also affect the design. Lift-to-drag ratio depends on flight conditions.

## From a section to a wing

[AFBench](https://hitcslj.github.io/afbench/) includes 200,000 airfoils. Contributors include Harbin Institute of Technology, Shanghai AI Laboratory and Shanghai Aircraft Design and Research Institute. Models generate sections from geometric and aerodynamic requirements or edit a profile at selected points. A three-dimensional wing also needs chord, twist and sweep along the span.

[WingBench](benchmarks.md#wingbench) describes a wing with 38 parameters. Each candidate needs valid results at three Mach numbers under specified lift conditions. The score uses the geometric mean of three lift-to-drag ratios.

## Check wind tunnel conditions with CHN-T1

[CHN-T1](https://doi.org/10.5281/zenodo.21422698) is a Chinese large aircraft reference model. These measurements cover the aircraft model in the tunnel. WingBench uses separate wing geometries and simulations.

![CHN-T1 lift curves at two Mach numbers](../../assets/figures/lift-en.svg "Samples from −4° to 6°. Each circle shows the mean within 1.9° to 2.1°.")

[Download three original CSV files and the script](../../assets/examples/chn-t1.zip). Extract the files. Open the `chn-t1` directory and run `python3 polar.py`. The script selects angles from 1.9° through 2.1° in each file. It divides the mean lift coefficient CL by the mean drag coefficient CD. Each row counts samples within a single sweep.

| File | Samples | Mean angle | Mean CL | Mean CD | Ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| `Re65e5_Ma078.csv` | 6 | 1.991° | 0.40122 | 0.02652 | 15.13 |
| `Re65e5_Ma078R.csv` | 6 | 2.003° | 0.40253 | 0.02660 | 15.13 |
| `Re65e5_Ma085.csv` | 5 | 2.006° | 0.32899 | 0.03832 | 8.59 |

The mean unit Reynolds number was 6.48 × 10⁶ m⁻¹ in each window. Both sweeps near Mach 0.78 gave a lift-to-drag ratio of 15.13 to two decimal places. Near Mach 0.85, CL fell and CD rose, giving a ratio of 8.59.

<h2 id="fixed-cl">How much does the drag coefficient change at a fixed lift coefficient?</h2>

Near 2°, mean CL ranged from 0.32899 to 0.40253 across the three sweeps. Run `python3 polar.py --cl 0.50` to compare drag at the same CL. [Section 3.2.1 of the CHN-T1 study](https://www.mdpi.com/2226-4310/13/9/797) uses CL = 0.50 as a cruise reference. The table gives results calculated from the three CSV files. The header counts as row 1.

| File | Source rows | Angle of attack | CD | CL/CD |
| --- | ---: | ---: | ---: | ---: |
| `Re65e5_Ma078.csv` | 257–258 | 2.645° | 0.03072 | 16.28 |
| `Re65e5_Ma078R.csv` | 256–257 | 2.642° | 0.03063 | 16.32 |
| `Re65e5_Ma085.csv` | 267–268 | 3.828° | 0.05990 | 8.35 |

In the first file, rows 257 and 258 give CL values of 0.499655 and 0.505483. The script uses linear interpolation between these rows to find the angle and CD at CL = 0.50. It divides CL by the unrounded CD.

Near Mach 0.85, the model needed about 1.18° more angle of attack than in the first sweep to reach the same CL. The drag coefficient increased by about 0.02918.

## How do loads reach a structural model?

Map surface pressures to the structural mesh. Compare the net force and moment about the root before and after mapping. Structural engineers use material properties, skin thickness and joint conditions to calculate tip deflection and wing box stress. [Wing case 0001](https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset/tree/main/dataset/0001) pairs surface data with structural results.

[Structural tests in China](cases.md#comac) · [Wind tunnel measurements](https://pmc.ncbi.nlm.nih.gov/articles/PMC13893747/)
