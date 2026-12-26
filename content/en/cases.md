Geely checked AI predictions of intrusion against a vehicle crash simulation. COMAC checked a finite element prediction of buckling load against a compression test. Geely measured how closely AI matched the simulation. COMAC measured how closely the simulation matched the test.

| Project | Design question | Evidence |
| --- | --- | --- |
| [Geely body](#geely) | Which panels can be thinner? | Neural network predictions and vehicle simulations |
| [Changan shock tower](#changan) | Can one aluminum casting replace five steel parts? | Stress in five load cases and prototype measurements |
| [IM Motors](#im) | Which shape merits another simulation? | Local flow predictions and total drag |
| [COMAC fuselage panel](#comac) | At what load does buckling start? | Finite element analysis and a compression test |
| [CHN-T1 aircraft model](#chn-t1) | Which wind tunnel run matches the simulation? | Configuration, flow conditions and transition |
| [APSTAR-6E satellite](#apstar) | How do two modules carry launch loads? | Static and modal analyses, plus ground tests |

<h2 id="geely">What changed when Geely cut 7.5 kg from a vehicle body?</h2>

Engineers at Ningbo Geely Automotive Research and Development varied the thickness of body components. Fully connected neural networks predicted frontal and side impact performance, vibration modes and stiffness. These networks served as **surrogate models**. They estimated the performance of new designs from previous simulations. The team then simulated the selected design. [Journal of Automotive Safety and Energy, 2025, Table 4](https://www.journalase.com/CN/10.3969/j.issn.1674-8484.2025.01.003) · [Paper DOI](https://doi.org/10.3969/j.issn.1674-8484.2025.01.003)

| Quantity | Original design | Optimization result | Verification simulation |
| --- | ---: | ---: | ---: |
| Body mass | 233.7 kg | 226.2 kg | 226.2 kg |
| Frontal impact intrusion | 35.3 mm | 31.8 mm | 33.4 mm |
| Frontal impact acceleration | 32.7 g | 32.9 g | 34.7 g |

**One row gives two comparisons.** Intrusion fell by 1.9 mm from the original design. It also exceeded the optimization estimate by 1.6 mm. The first difference measures the design change. The second measures the prediction error. Frontal impact acceleration rose by 2.0 g, a tradeoff to consider alongside the mass reduction.

<h2 id="changan">Can one aluminum shock tower replace five steel parts?</h2>

The shock tower connects the shock absorber to the vehicle body. Changan Automobile, the University of Science and Technology Beijing and their partners replaced five steel parts with one aluminum casting. The steel assembly weighed 2.852 kg. The first aluminum prototype weighed 2.448 kg, saving **404 g**. [Automotive Engineering, 2025, Tables 3, 7 and 8](https://castjournals.cast.org.cn/joweb/qcygc/CN/1153790577184330318)

**Stress peaked in a left turn. The safety factor came closest to its target in bending.** Engineers analyzed braking, bending, left and right turns, and torsion. A left turn produced 89.3 MPa. The safety factor of 1.8 exceeded the target of 1.5 by 0.3. Bending produced 77.15 MPa. The safety factor of 2.1 exceeded the target of 2.0 by 0.1.

The analysis in Table 3 used a yield strength of 164 MPa. Table 8 reports an average of 133.4 MPa for specimens from the first casting trial. To review the safety factors, check how the team selected the model input, where they took specimens and how they tested them.

<h2 id="im">How does IM Motors select shapes for another simulation?</h2>

IM Motors, Shenzhen TenFong Technology and Eastern Institute of Technology, Ningbo developed an agent for aerodynamic design. Designers can provide text, reference images or three orthographic views. The system builds a 3D shape and predicts drag coefficient, surface pressure and the velocity field. Engineers use local flow features to identify areas to reshape. High-fidelity computational fluid dynamics (CFD) calculations then check the candidate designs. [Industry case study](https://www.tenfong.cn/shichanghuodong/194) · [University report](https://www.eitech.edu.cn/2026/0416/c126a5648/page.htm)

**The research team published a separate SUV example in its AeroAgent paper.** After five design iterations, the drag coefficient from CFD fell from 0.401 to 0.351. Figure 4 shows the SUV used in that study. Assessing a particular production car requires measurements or simulations for that model under matched conditions. [CVPR 2026 paper, Figure 4](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_AeroAgent_A_Vision-Physics-Decision_Framework_for_Aerodynamic_Vehicle_Design_CVPR_2026_paper.pdf#page=6) · [How Mazda and OpenAI checked total drag](mazda.md)

<h2 id="comac">When did the COMAC fuselage panel start to buckle?</h2>

Engineers from COMAC Shanghai Aircraft Manufacturing, Southern University of Science and Technology, and Beihang University tested a thick composite fuselage panel in compression. A stringer stiffens the panel along the fuselage. As the load increased, the skin beneath the stringer lost stability and bent locally. This was the onset of buckling.

**Which curve first showed buckling?** [Figure 6 and Table 3](https://bhxb.buaa.edu.cn/bhzk/cn/article/doi/10.13700/j.bh.1001-5965.2022.0991) show the first change in slope on the load–strain curve for gauge B-8 at 1,264 kN. The curves for B-5 and B-10 changed slope at 1,324 kN and 1,331 kN, respectively. The team used the earliest change to identify the buckling load. The panel continued to carry load until it failed at 1,492 kN.

Use 1,264 kN as the reference to recalculate the relative errors in Table 4. A positive error indicates an overestimate. A negative error indicates an underestimate.

| Method | Predicted buckling load | Relative error |
| --- | ---: | ---: |
| Linear finite element analysis | 1,370 kN | +8.4% |
| Nonlinear finite element analysis | 1,319 kN | +4.4% |
| Engineering calculation before correction | 1,624 kN | +28.5% |
| Engineering calculation after correction | 1,255 kN | −0.7% |

The team used this test and its analysis to correct the engineering method. The corrected result was 9 kN below the measured load for this panel. Assessing accuracy on other panels requires independent tests.

<h2 id="chn-t1">Which CHN-T1 wind tunnel data can validate drag?</h2>

The [National Numerical Wind Tunnel database](https://www.nssdc.ac.cn/nssdc_zh/html/task/cfd.html) lists two cases for the CHN-T1 transport aircraft model. Case 3 covers low speeds. Case 72 covers subsonic and transonic flow. Match the speed range, tail configuration, model attitude and incoming flow conditions to the simulation.

A team at the China Aerodynamics Research and Development Center reported 33 valid polars from separate tests in the European Transonic Windtunnel. The model had both horizontal and vertical tails. Tests covered Mach 0.20 to 0.90. Some runs allowed natural transition from laminar to turbulent flow. Others fixed the transition location artificially. [2026 wind tunnel study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13893747/) · [Data and column definitions](https://doi.org/10.5281/zenodo.21422698)

The public archive lists 35 CSV files. Match transition conditions, Mach number, angle of attack and sideslip before selecting a curve. The `Re` column gives the unit Reynolds number. If the simulation uses chord length, convert both Reynolds numbers to the same reference length before comparing `CD`. Column names are case-sensitive. `CL` denotes the lift coefficient. `Cl` denotes the rolling moment coefficient. [From a 2D airfoil to a 3D wing](wing.md)

<h2 id="apstar">What carried the launch loads on APSTAR-6E?</h2>

At launch, the main satellite had a mass of 2,090 kg. The separate propulsion module added 2,210 kg. The two flew as a 4,300 kg assembly before separating in orbit. Modeling vibration during launch requires the mass of the propulsion module and the connection between the two structures. [Launch record from China Great Wall Industry Corporation](https://cn.cgwic.com/News/2023/20230113.html)

The Beijing Institute of Spacecraft System Engineering combined panels and struts. The struts carried most of the load on the main satellite. A clamp band joined its docking ring to the propulsion module frame. Engineers performed static and modal analyses. They checked the design with static load and vibration tests on the ground. [Spacecraft Engineering, 2025, pp. 112–117](https://doi.org/10.3969/j.issn.1673-8748.2025.01.019)

**Check the test configuration first.** The natural frequencies of the full assembly depend on the launch mass and the connections between modules. To study the main satellite after separation, update the model to match that configuration.
