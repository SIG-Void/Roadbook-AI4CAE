Geely used neural networks to select panel thicknesses. IM Motors used an aerodynamic design agent to select body shapes. Both teams checked their choices with simulations. COMAC panel tests and CHN-T1 wind tunnel measurements provide physical references for simulations and model predictions.

| Project | Design question | Evidence |
| --- | --- | --- |
| [Geely body](#geely) | Which panels can be thinner? | Neural network predictions and vehicle simulations |
| [Changan shock tower](#changan) | Can one aluminum casting replace five steel parts? | Stress in five load cases and prototype measurements |
| [IM Motors](#im) | Which shape merits another simulation? | Local flow predictions and total drag |
| [COMAC fuselage panel](#comac) | At what load does buckling start? | Finite element analysis and a compression test |
| [CHN-T1 aircraft model](#chn-t1) | Which wind tunnel run matches the simulation? | Configuration, flow conditions and transition |
| [APSTAR-6E satellite](#apstar) | How do two modules carry launch loads? | Static and modal analyses, plus ground tests |

<h2 id="geely">Crash performance after Geely reduced body mass by 7.5 kg</h2>

Zhejiang University and Geely defined 82 thickness variables for an electric sedan. Nine described the rocker panel section. Each remaining thickness could change by up to 0.5 mm in either direction. The design reduced the thickness of the dash crossmember and increased that of the front shock tower upper panel. Both changes exceeded 0.2 mm. [Journal of Automotive Safety and Energy, Figures 8, 14 and 15 and Tables 1–4](https://www.journalase.com/CN/10.3969/j.issn.1674-8484.2025.01.003) · [Paper DOI](https://doi.org/10.3969/j.issn.1674-8484.2025.01.003)

The team sampled 580 designs for frontal impact, 640 for side impact and 820 for vibration modes and stiffness. Engineers used simulation results to train six fully connected neural networks. The optimizer used these surrogate models to predict 11 performance measures as it searched for a lighter design. Engineers then ran crash simulations in LS-DYNA for the selected design.

In the frontal simulation, the car struck a rigid barrier at 50 km/h with full overlap. In the side simulation, it struck a rigid pole 254 mm in diameter at 32 km/h. Both simulations covered the first 100 ms after impact.

| Quantity | Original design | Optimization result | Verification simulation |
| --- | ---: | ---: | ---: |
| Body mass | 233.7 kg | 226.2 kg | 226.2 kg |
| Frontal impact, maximum dash panel intrusion at the brake pedal | 35.3 mm | 31.8 mm | 33.4 mm |
| Frontal impact, peak acceleration at the base of the B-pillar | 32.7 g | 32.9 g | 34.7 g |
| Side pole impact, maximum rocker panel intrusion | 103.9 mm | 102.9 mm | 105.7 mm |

Dash panel intrusion fell by 1.9 mm from the original design and exceeded the prediction by 1.6 mm. For the side pole impact, the surrogate predicted 1.0 mm less intrusion at the rocker panel. The simulation showed 1.8 mm more. This point helps engineers assess clearance around the battery modules.

Peak acceleration at the B-pillar exceeded the optimization limit by 2.0 g. Rocker panel intrusion exceeded its limit by 1.8 mm. [Equations 9 and 15](https://doi.org/10.3969/j.issn.1674-8484.2025.01.003) give the limits. In Section 4.2, the authors report that both results still met the safety requirements for this vehicle.

<h2 id="changan">Five load cases for the Changan cast aluminum shock tower</h2>

The shock tower connects the shock absorber to the vehicle body. Changan Automobile, the University of Science and Technology Beijing and their partners replaced five steel parts with one aluminum casting. The steel assembly weighed 2.852 kg. The first aluminum prototype weighed 2.448 kg, saving **404 g**. [Automotive Engineering, 2025, Tables 3, 7 and 8](https://castjournals.cast.org.cn/joweb/qcygc/CN/1153790577184330318)

Stress peaked in a left turn. The safety factor came closest to its target in bending. Engineers analyzed braking, bending, left and right turns, and torsion. A left turn produced 89.3 MPa. The safety factor of 1.8 exceeded the target of 1.5 by 0.3. Bending produced 77.15 MPa. The safety factor of 2.1 exceeded the target of 2.0 by 0.1.

The analysis in Table 3 used a yield strength of 164 MPa. Table 8 reports an average of 133.4 MPa for specimens from the first casting trial. To review the safety factors, check how the team selected the model input, where they took specimens and how they tested them.

<h2 id="im">Aerodynamic screening and verification at IM Motors</h2>

IM Motors, Shenzhen TenFong Technology and Eastern Institute of Technology, Ningbo developed an agent for aerodynamic design. The system builds a 3D shape from text, reference images or three orthographic views. Engineers can modify local surfaces and use predicted surface pressure, velocity fields and wall shear stress to locate sources of drag. They shortlist designs by vehicle drag coefficient and check the finalists with high-fidelity computational fluid dynamics (CFD). [Industry case study](https://www.tenfong.cn/shichanghuodong/194) · [University report](https://www.eitech.edu.cn/2026/0416/c126a5648/page.htm)

The AeroAgent team trained surrogate models on about 50,000 simulations. The paper illustrates the selection process with an SUV. After each edit, the agent checked size limits, a drag target and styling requirements. By default, only the top candidate for each vehicle received a final high-fidelity CFD check.

After five iterations in the study, the SUV drag coefficient from CFD fell from 0.401 to 0.351. Figure 4 reports 814 seconds for those iterations. Image processing and 3D modeling took 629 seconds, surrogate inference took 5 seconds and planning took 180 seconds. Assessing a production car from IM Motors requires comparable data for that model. [CVPR 2026 paper, Equation 10 and Figure 4](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_AeroAgent_A_Vision-Physics-Decision_Framework_for_Aerodynamic_Vehicle_Design_CVPR_2026_paper.pdf#page=6) · [How Mazda and OpenAI checked total drag](mazda.md)

<h2 id="comac">Buckling onset in a COMAC fuselage panel</h2>

COMAC Shanghai Aircraft Manufacturing, Southern University of Science and Technology, and Beihang University tested a composite fuselage panel in axial compression. The panel measured 795 mm × 666 mm. Its central skin was 7.48 mm thick. Stringers stiffened the skin along the fuselage at intervals of 212 mm.

In [Figure 6 and Table 3](https://bhxb.buaa.edu.cn/bhzk/cn/article/doi/10.13700/j.bh.1001-5965.2022.0991), the load–strain curve for gauge B-8 changed slope first, at 1,264 kN. The skin beneath the stringer lost stability and began to bend locally. As buckling spread to both sides, the curves for B-5 and B-10 changed slope at 1,324 kN and 1,331 kN, respectively. The panel failed at 1,492 kN.

In Abaqus, the team modeled the skin and stringers with S4R shell elements and the actual ply sequence. They fixed one end and applied axial compression at the other. The first buckling mode in Figure 9 shows the wave crossing a stringer. For the nonlinear analysis, the team plotted load against out-of-plane displacement at the buckling site. They identified the change in slope in Figure 12.

The reference load for the table below is 1,264 kN. A positive error indicates an overestimate. A negative error indicates an underestimate.

| Method | Predicted buckling load | Relative error |
| --- | ---: | ---: |
| Linear finite element analysis | 1,370 kN | +8.4% |
| Nonlinear finite element analysis | 1,319 kN | +4.4% |
| Engineering calculation before correction | 1,624 kN | +28.5% |
| Engineering calculation after correction | 1,255 kN | −0.7% |

The original calculation treated the skin between two stringers as a plate with simple supports on all four edges. The observed wave crossed a stringer, so the team included stringer bending stiffness in the effective skin stiffness. The corrected result was 9 kN below the measured load for this panel.

Training a model to detect buckling onset would require raw strain histories from several panels. Split the training and test data by specimen. Ask the model to identify the first gauge to show a slope change and the corresponding load. For this panel, check each prediction against B-8 and 1,264 kN, respectively.

<h2 id="chn-t1">Repeatability of CHN-T1 drag measurements</h2>

The [National Numerical Wind Tunnel database](https://www.nssdc.ac.cn/nssdc_zh/html/task/cfd.html) lists two cases for the CHN-T1 transport aircraft model. Case 3 covers low speeds. Case 72 covers subsonic and transonic flow. Match the speed range, tail configuration, model attitude and incoming flow conditions to the simulation.

The China Aerodynamics Research and Development Center tested a complete aircraft model with horizontal and vertical tails in the European Transonic Windtunnel. Tests covered Mach 0.20 to 0.90 with natural or artificially fixed transition. The team reported 33 valid aerodynamic polars. Each records the aerodynamic forces during a continuous sweep of the angle of attack. [Test conditions, Table 2 and Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC13893747/) · [Data and column definitions](https://doi.org/10.5281/zenodo.21422698)

Select the runs at a total temperature of 300 K, zero sideslip and 180° roll. The `Re` column gives the unit Reynolds number. If the simulation uses chord length, convert both Reynolds numbers to the same reference length. Check the column names. `CL` denotes the lift coefficient and `Cl` denotes the rolling moment coefficient.

Use the [three original CSV files and interpolation script](wing.md#fixed-cl) to compare drag at `CL = 0.50`. At Mach 0.78, `Re65e5_Ma078.csv` and the repeat run `Re65e5_Ma078R.csv` give drag coefficients of about 0.03072 and 0.03063. The difference is about 0.00009. At Mach 0.85, `Re65e5_Ma085.csv` gives 0.05990, about 0.02918 above the first run.

The note to Table 5 identifies `Re35e5_Phi180` and `Re35e5_Ma078` as identical. Splitting by filename could put the same measurements in both training and test sets. To test drag predictions at a new Mach number, group files by original run. Reserve all Mach 0.78 sweeps for testing. Train on the other Mach numbers.

<h2 id="apstar">Launch load paths on APSTAR-6E</h2>

At launch, the main satellite had a mass of 2,090 kg. The separate propulsion module added 2,210 kg. The two flew as a 4,300 kg assembly before separating in orbit. Modeling vibration during launch requires the mass of the propulsion module and the connection between the two structures. [Launch record from China Great Wall Industry Corporation](https://cn.cgwic.com/News/2023/20230113.html)

The Beijing Institute of Spacecraft System Engineering combined panels and struts. The struts carried most of the load on the main satellite. One internal oxidizer tank and two external fuel tanks carried loads in parallel in the propulsion module. A clamp band joined the satellite ring to the propulsion module frame at a 1194A interface during launch. Engineers performed static and modal analyses. They checked the design with static load and vibration tests on the ground. [Spacecraft Engineering, 2025, pp. 112–117](https://doi.org/10.3969/j.issn.1673-8748.2025.01.019)

The natural frequencies of the full assembly depend on the launch mass and the connections between modules. To study the main satellite after separation, update the model to match that configuration.
