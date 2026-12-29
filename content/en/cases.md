These 13 projects show how Chinese automotive and aerospace teams select designs and check simulations against tests. Choose a discipline and an industry to find the test conditions and results.

| Discipline | Automotive | Aerospace |
| --- | --- | --- |
| [Structural mechanics](#structures) | [Geely body](#geely) · [Battery impact](#battery) · [Changan shock tower](#changan) | [COMAC panel](#comac) · [AG600 landing gear](#ag600) · [Solar array](#solar) · [APSTAR-6E](#apstar) |
| [Fluid mechanics](#fluids) | [IM Motors](#im) · [Underbody flow](#underbody) · [Tunnel measurement error](#belt) | [CHN-T1 tunnel tests](#chn-t1) · [Ducted fan](#fan) · [Rotor near the ground](#rotor) |

<h2 id="structures">Structural mechanics</h2>

<h3 id="geely">Crash performance after Geely reduced body mass by 7.5 kg</h3>

Zhejiang University and Geely defined 82 thickness variables for an electric sedan. Nine described the rocker panel section. Each remaining thickness could change by up to 0.5 mm in either direction. The design reduced the thickness of the dash crossmember and increased that of the front shock tower upper panel. Both changes exceeded 0.2 mm. [Journal of Automotive Safety and Energy, Figures 8, 14 and 15 and Tables 1–4](https://www.journalase.com/CN/10.3969/j.issn.1674-8484.2025.01.003) · [Paper DOI](https://doi.org/10.3969/j.issn.1674-8484.2025.01.003)

The team sampled 580 designs for frontal impact, 640 for side impact and 820 for vibration modes and stiffness. Engineers used simulation results to train six fully connected neural networks. The optimizer used these surrogate models to predict 11 performance measures as it searched for a lighter design. Engineers then ran crash simulations in LS-DYNA for the selected design.

In the frontal simulation, the car struck a rigid barrier at 50 km/h with full overlap. In the side simulation, it struck a rigid pole 254 mm in diameter at 32 km/h. Both simulations covered the first 100 ms after impact. The revised design column lists the design mass and three crash responses predicted by the surrogate models. The final column gives the full vehicle simulation results for that same design.

| Quantity | Original design | Revised design | Vehicle simulation of the revision |
| --- | ---: | ---: | ---: |
| Body mass | 233.7 kg | 226.2 kg | 226.2 kg |
| Frontal impact, maximum dash panel intrusion at the brake pedal | 35.3 mm | 31.8 mm | 33.4 mm |
| Frontal impact, peak acceleration at the base of the B-pillar | 32.7 g | 32.9 g | 34.7 g |
| Side pole impact, maximum rocker panel intrusion | 103.9 mm | 102.9 mm | 105.7 mm |

In the frontal simulation, the revised dash panel intrusion was 1.9 mm below the original and 1.6 mm above the surrogate prediction. In a side pole impact, rocker panel intrusion helps engineers assess clearance around the battery modules. The original design gave 103.9 mm. Relative to this value, the surrogate predicted a 1.0 mm decrease, while the simulation showed a 1.8 mm increase.

Peak acceleration at the B-pillar exceeded the optimization limit by 2.0 g. Rocker panel intrusion exceeded its limit by 1.8 mm. [Equations 9 and 15](https://doi.org/10.3969/j.issn.1674-8484.2025.01.003) give the limits. In Section 4.2, the authors report that both results still met the safety requirements for this vehicle.

<h3 id="battery">Which impact angle causes the most battery intrusion?</h3>

Tsinghua University, the China Automotive Engineering Research Institute and their partners studied how far a pole pushes into the side of a battery pack. They first simulated a vehicle impact. They then simulated the pack alone, adjusting speed and adding mass to reproduce the impact transmitted through the body.

The team used an energy model to predict maximum intrusion. Across 81 simulated conditions, the mean error against finite element results was **3.22%**. The largest error was **8.59%**. Errors were greatest in the 27 km/h group. The authors attributed this to the higher fraction of kinetic energy that remained after impact at low speeds.

At position I, a 90° impact caused the most intrusion. Farther forward, at position II, the worst angle was 75°. One test for a model is whether it identifies the worst angle at each location. [Automotive Engineering, 2025, Figures 12–14 and Table 1](https://castjournals.cast.org.cn/joweb/qcygc/CN/1153790706347921453)

<h3 id="changan">Five load cases for the Changan cast aluminum shock tower</h3>

The shock tower connects the shock absorber to the vehicle body. Changan Automobile, the University of Science and Technology Beijing and their partners replaced five steel parts with one aluminum casting. The steel assembly weighed 2.852 kg. The first aluminum prototype weighed 2.448 kg, saving **404 g**. [Automotive Engineering, 2025, Tables 3, 7 and 8](https://castjournals.cast.org.cn/joweb/qcygc/CN/1153790577184330318)

Engineers simulated braking, bending, left and right turns, and torsion. The left turn produced the highest stress, 89.3 MPa. Its safety factor of 1.8 exceeded the target of 1.5 by 0.3. Bending produced a peak stress of 77.15 MPa and a safety factor of 2.1. The higher target of 2.0 left a margin of 0.1, the smallest of the five cases.

The safety factors in Table 3 use a yield strength of 164 MPa. Table 8 reports an average of 133.4 MPa for specimens from the first casting trial. To review the safety factors, check how the team selected the model input, where they took specimens and how they tested them.

<h3 id="comac">Buckling onset in a COMAC fuselage panel</h3>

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

A model for buckling detection could predict which gauge shows the first change in slope and the load at that point. For this panel, the corresponding references are B-8 and 1,264 kN. Testing performance on other panels requires raw strain histories from several specimens, with separate specimens for training and testing.

<h3 id="ag600">Static load tests on the AG600 main landing gear</h3>

The tall struts on the AG600 amphibious aircraft deform substantially under load. Engineers had to apply vertical loads in a confined space and measure movement at points hidden behind other parts.

The Aircraft Strength Research Institute of China, AVIC General Huanan Aircraft Industry and their partners explain how they controlled shock absorber compression. They also describe how they maintained accurate loading as the gear deformed. To compare this type of test with a simulation, match the compression, load application points and displacement sensors to the model. [AG600 structural tests, Acta Aeronautica et Astronautica Sinica, 2026](https://hkxb.buaa.edu.cn/CN/10.7527/S1000-6893.2026.33526)

<h3 id="solar">Vibration tests after an 11% reduction in solar array mass</h3>

A deployed solar array can flex like a long plate. Engineers wanted a lighter array that still met its first bending frequency requirement. A team including the Shanghai Institute of Aerospace System Engineering ran finite element simulations. They varied the stiffness of the root and panel hinges and the thickness of the connecting frame and base panels.

The team trained a Kriging surrogate to predict the first bending frequency. Root hinge stiffness and panel thickness had the greatest influence on that frequency for this design. The selected array weighed **11% less**. The authors report a frequency error within 5% between finite element calculations and ground vibration tests. [Solar array design and tests, Acta Aeronautica et Astronautica Sinica, 2026](https://hkxb.buaa.edu.cn/CN/10.7527/S1000-6893.2026.33988)

<h3 id="apstar">Launch load paths on APSTAR-6E</h3>

At launch, the main satellite had a mass of 2,090 kg. The separate propulsion module added 2,210 kg. The two flew as a 4,300 kg assembly before separating in orbit. Modeling vibration during launch requires the mass of the propulsion module and the connection between the two structures. [Launch report in Beijing Daily](https://xinwen.bjd.com.cn/content/s63c08a87e4b075b42c425b06.html)

The Beijing Institute of Spacecraft System Engineering combined panels and struts. The struts carried most of the load on the main satellite. One internal oxidizer tank and two external fuel tanks carried loads in parallel in the propulsion module. A clamp band joined the satellite ring to the propulsion module frame at a 1194A interface during launch. Engineers performed static and modal analyses. They checked the design with static load and vibration tests on the ground. [Spacecraft Engineering, 2025, pp. 112–117](https://htfhyyg.spacejournal.cn/cn/article/id/59bc50b2-6748-43a8-bbcf-db08c955602b)

The natural frequencies of the full assembly depend on the launch mass and the connections between modules. To study the main satellite after separation, update the model to match that configuration.

<h2 id="fluids">Fluid mechanics</h2>

<h3 id="im">Aerodynamic screening and verification at IM Motors</h3>

IM Motors, Shenzhen TenFong Technology and Eastern Institute of Technology, Ningbo developed an agent for aerodynamic design. The system builds a 3D shape from text, reference images or three orthographic views. Engineers can modify local surfaces and use predicted surface pressure, velocity fields and wall shear stress to locate sources of drag. They shortlist designs by vehicle drag coefficient and check the finalists with high-fidelity computational fluid dynamics (CFD). [Industry case study](https://www.tenfong.cn/shichanghuodong/194) · [University report](https://www.eitech.edu.cn/2026/0416/c126a5648/page.htm)

The AeroAgent paper illustrates the screening process with an SUV. The team trained surrogate models on about 50,000 simulations. After each edit, the agent checked size limits, a drag target and styling requirements. By default, only the top candidate for each vehicle received a final high-fidelity CFD check.

Figure 4 reports 814 seconds for five design iterations. Image processing and 3D modeling took 629 seconds, surrogate inference took 5 seconds and planning took 180 seconds. High-fidelity CFD gave a drag coefficient of 0.401 for the initial SUV and 0.351 for the selected design. Estimating the reduction for an IM Motors production car would require data for that car before and after the change. [CVPR 2026 paper, Equation 10 and Figure 4](https://openaccess.thecvf.com/content/CVPR2026/papers/Liu_AeroAgent_A_Vision-Physics-Decision_Framework_for_Aerodynamic_Vehicle_Design_CVPR_2026_paper.pdf#page=6) · [How Mazda and OpenAI checked total drag](mazda.md)

<h3 id="underbody">What caused a 12 Hz drag fluctuation on an electric car?</h3>

Tsinghua University and the China Automotive Engineering Research Institute used vehicle scans to model the body, underbody panels and wheels. Air approached from directly ahead at 120 km/h. The wind tunnel gave a mean drag coefficient of 0.240. The simulation gave 0.2445, a relative error of **1.88%**.

The team also examined how drag varied with time. Both simulated vehicle drag and pressure near the rear underbody panel had a peak at 12 Hz. The pressure signals at the roof and sides lacked this peak. The team traced the fluctuation to flow separation at the rear of the underbody.

Figure 5 compares measured and simulated mean pressure. Figures 6 and 7 show drag over time and its frequency spectrum. A model that predicts fluctuations needs the drag history and sampling interval. [Automotive Engineering, 2025, Figures 5–7 and 10–11](https://castjournals.cast.org.cn/joweb/qcygc/CN/1149418805203472520)

<h3 id="belt">Reducing measurement error from wheel belts in a wind tunnel</h3>

Moving belts spin the wheels in an automotive wind tunnel. The pressure difference between the ends of a belt adds drag to the measurement. A team including Tongji University tested the wheel units in an empty tunnel in Shanghai. They examined the pressure changes caused by floor openings and belt motion.

A flow control device reduced the error from the equipment by about **30%** in the test. The simulation predicted a **30.9%** reduction in the same error. When combining drag data from several tunnels, keep the equipment settings and corrections for each facility. [Empty tunnel tests, Acta Aerodynamica Sinica, 2026](https://pubs.cstam.org.cn/article/doi/10.7638/kqdlxxb-2025.0123)

<h3 id="chn-t1">Repeatability of CHN-T1 drag measurements</h3>

The [National Numerical Wind Tunnel database](https://www.nssdc.ac.cn/nssdc_zh/html/task/cfd.html) lists two cases for the CHN-T1 transport aircraft model. Case 3 covers low speeds. Case 72 covers subsonic and transonic flow. Match the speed range, tail configuration, model attitude and incoming flow conditions to the simulation.

The China Aerodynamics Research and Development Center tested a complete aircraft model with horizontal and vertical tails in the European Transonic Windtunnel. Tests covered Mach 0.20 to 0.90 with natural or artificially fixed transition. The team reported 33 valid aerodynamic polars. Each records the aerodynamic forces during a continuous sweep of the angle of attack. [Test conditions, Table 2 and Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC13893747/) · [Data and column definitions](https://doi.org/10.5281/zenodo.21422698)

Select the runs at a total temperature of 300 K, zero sideslip and 180° roll. The `Re` column gives the unit Reynolds number. If the simulation uses chord length, convert both Reynolds numbers to the same reference length. Check the column names. `CL` denotes the lift coefficient and `Cl` denotes the rolling moment coefficient.

Use the [three original CSV files and interpolation script](wing.md#fixed-cl) to compare drag at `CL = 0.50`. At Mach 0.78, `Re65e5_Ma078.csv` and the repeat run `Re65e5_Ma078R.csv` give drag coefficients of about 0.03072 and 0.03063. The difference is about 0.00009.

The third sweep, `Re65e5_Ma085.csv`, changed the flow conditions to Mach 0.85. At the same lift coefficient, drag coefficient reached 0.05990, about 0.02918 above the first run at Mach 0.78.

The note to Table 5 identifies `Re35e5_Phi180` and `Re35e5_Ma078` as identical. Splitting by filename could put the same measurements in both training and test sets. To test drag predictions at a new Mach number, group files by original run. Reserve all Mach 0.78 sweeps for testing. Train on the other Mach numbers.

<h3 id="fan">How much extra lift does a fan above the wing produce per kilowatt?</h3>

Northwestern Polytechnical University and the Chengdu Aircraft Design and Research Institute tested a wing, a ducted fan and the combined assembly. The duct is the housing around the fan. The fan changes the flow over the wing, affecting lift and thrust.

The team compared the assembly with the sum of the separate tests. At a throttle setting of 0.5, they increased airspeed from 6.6 to 15.0 m/s. Extra lift fell from 13.16 to 8.47 N per kilowatt. Extra thrust rose from 0.94 to 5.43 N per kilowatt. Table 2 also gives fan speeds for checking predictions at each condition. [Acta Aeronautica et Astronautica Sinica, 2026, Figures 15–16 and Table 2](https://hkxb.buaa.edu.cn/CN/10.7527/S1000-6893.2025.33029)

<h3 id="rotor">Rotor thrust near walls in a simulation and a wind tunnel</h3>

Nanjing University of Aeronautics and Astronautics tested a rotor in three wind conditions. The team placed a plate upstream, surrounded the rotor with obstacles or introduced random turbulence. They measured forces and moments and simulated how air circulated back toward the rotor.

These two runs place the rotor at the center of the enclosure. The researchers divided the thrust coefficient by its reference value outside ground effect.

| Rotor height | Simulated ratio | Measured ratio | Reported relative error |
| --- | ---: | ---: | ---: |
| 0.4 m | 0.737 | 0.783 | 5.875% |
| 0.6 m | 0.779 | 0.780 | 0.128% |

As height increased from 0.4 to 0.6 m, the measured ratio fell by 0.003. The simulated ratio rose by 0.042. The two values nearly match at 0.6 m, yet the trends point in opposite directions. [Acta Aeronautica et Astronautica Sinica, 2026, Tables 2–3 and Figures 8–9](https://hkxb.buaa.edu.cn/CN/Y2026/V47/I1/632054)
