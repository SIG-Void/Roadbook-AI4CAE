An airfoil describes a two-dimensional section. On a wing, the spanwise loads, tip flow and structural deflection also affect the design. Lift-to-drag ratio depends on flight conditions.

## From a section to a wing

[AFBench](https://hitcslj.github.io/afbench/) includes 200,000 airfoils. Contributors include Harbin Institute of Technology, Shanghai AI Laboratory and Shanghai Aircraft Design and Research Institute. Models generate sections from geometric and aerodynamic requirements or edit a profile at selected points. A three-dimensional wing also needs chord, twist and sweep along the span.

Mesh resolution affects the predicted lift even for a single section. In OpenFOAM case 00001, Setinek and colleagues held the airfoil and inflow fixed. Refining the mesh from 7,442 to 179,668 nodes changes the lift coefficient from −0.00503 to +0.00274. Both values are close to zero, with opposite signs.

<div data-figure="airfoil"></div>

<div class="field-note">Free stream 63.087 m/s at −3.437° incidence. Colors and contours show speed on a common scale. Plotted from <a href="https://huggingface.co/datasets/psetinek/multi-fidelity-airfoil/tree/main/00001">OpenFOAM case 00001</a> by Setinek et al. Data licensed under <a href="https://opendatacommons.org/licenses/odbl/1-0/">ODbL</a>.</div>

For a complete wing, the choice of flight conditions also affects the comparison. [WingBench](benchmarks.md#wingbench) describes a wing with 38 parameters. Each candidate needs valid results at three Mach numbers under specified lift conditions. The score uses the geometric mean of three lift-to-drag ratios.

## Check wind tunnel conditions with CHN-T1

[CHN-T1](https://doi.org/10.5281/zenodo.21422698) is a Chinese large aircraft reference model. WingBench evaluates isolated wings. The CHN-T1 wind tunnel tests measure lift and drag on the complete aircraft model. Each sweep varies the angle of attack at a fixed nominal Mach number. The same measurements allow two comparisons, first at similar angles of attack and then at a fixed lift coefficient.

![CHN-T1 lift curves at two Mach numbers](../../assets/figures/lift-en.svg "The curves show the first Mach 0.78 sweep and the Mach 0.85 sweep from −4° to 6°. Circles mark the mean readings between 1.9° and 2.1°. The table also includes the repeat sweep at Mach 0.78.")

[Download the CHN-T1 tunnel data and lift-to-drag calculation script](../../assets/examples/chn-t1.zip). Extract the files. Open the `chn-t1` directory and run `python3 polar.py`. The files contain a sweep at Mach 0.78, its repeat (suffix `R`) and a sweep at Mach 0.85. The script selects angles from 1.9° through 2.1° in each file. It divides the mean lift coefficient CL by the mean drag coefficient CD. Each row counts samples within a single sweep.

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

At Mach 0.85, the model needed about 1.18° more angle of attack than in the first Mach 0.78 sweep to reach CL = 0.50. The drag coefficient increased by about 0.02918.

## How do loads reach a structural model?

The wind tunnel tables give lift and drag for the entire model. Wing box stress also depends on the load distribution over the wing. [Transonic wing simulation 0001](https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset/tree/main/dataset/0001) by Koratikere and colleagues pairs surface pressures with wing box strains at the same flight condition.

Aerodynamicists map surface pressures to the structural mesh. They check the resultant force and moment about the root before and after mapping. Structural engineers use material properties, skin thickness and joint conditions to calculate tip deflection and wing box stress.

In case 0001 at Mach 0.854 and 2.716° incidence, mid-surface equivalent stress peaks near the root. Vertical displacement reaches its maximum of 437.7 mm near the tip.

<div data-figure="wingbox"></div>

<div class="field-note">Koratikere et al., <a href="https://arxiv.org/html/2610.36442v1">transonic wing study, Table 4</a>. Rendered from TACS nodal results under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Each element shows the mean of four nodal values on the original geometry.</div>

<details class="run-trace">
<summary>Reproducing the stress field</summary>
<p>Read the membrane strains <code>ex0</code>, <code>ey0</code> and engineering shear strain <code>exy0</code> from <code>structural_solution.vtk</code>. Use isotropic plane stress with Young’s modulus 70 GPa and Poisson’s ratio 0.3.</p>
<p>Compute √(σₓ² − σₓσᵧ + σᵧ² + 3τₓᵧ²) at each node. The nodal maximum is about 99.2 MPa. Include bending to evaluate stresses on either skin surface.</p>
</details>

[COMAC panel buckling test and simulations](cases.md#comac) · [CHN-T1 wind tunnel measurements](https://pmc.ncbi.nlm.nih.gov/articles/PMC13893747/)
