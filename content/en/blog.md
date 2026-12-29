[Structural mechanics](#structures) covers crashes, durability and vibration. [Fluid mechanics](#fluids) covers vehicle drag, race car downforce and aircraft lift.

<h2 id="structures">Structural mechanics</h2>

<h3 id="vehicle-structures">Vehicle crashes and durability</h3>

- [How much does half a millimeter add to crush force?](crush.md) Use two impulse records to calculate peak force and its timing in the first 6 ms of impact.
- [Can a model trained on thin tubes predict thicker ones?](crush.md#limits) Keep the model fixed. Compare the prediction errors when speed increases and when wall thickness increases.

**From engineering teams**

- [How Mazda used a model to redesign a crash can](https://openai.com/index/mazda-openai-automotive-design-astra/) · OpenAI, 2026. Watch Astra change the shape, generate a mesh, simulate impact and use the folding pattern to revise the part.
- [Where should strain gauges go on a battery pack?](https://blogs.sw.siemens.com/simcenter/virtual-sensing-battery-durability/) · Siemens, 2026. See how 12 strain gauges and four triaxial accelerometers helped engineers reconstruct road loads.
- [How do contact force inputs affect gear root stress?](https://blogs.sw.siemens.com/simcenter/ai-accelerated-gear-stress-analysis/) · Siemens, 2025. The team generated 81 gear designs. Figures 2 and 3 compare stress fields and stress histories at one point on a tooth root.
- [Which load cycles can a road test omit?](https://blogs.sw.siemens.com/zh-CN/simcenter/simrod-experience-from-belgian-blocks-to-vehicle-durability-testing-part-4/) · Siemens, 2024. In one SimRod record, cycles below 4,000 N contributed less than 0.5% of cumulative damage. Compare cycle counts before and after filtering.
- [Where should engineers read stress near a notch?](https://cn.comsol.com/blogs?p=361211) · COMSOL, 2024. Follow the stress profile ahead of a crack and examine how the notch radius affects local peaks.

<h3 id="aircraft-structures">Wings and spacecraft structures</h3>

- [From wing pressure to wing box stress](wing.md#wingbox) Peak stress occurs near the wing root. Maximum displacement occurs near the tip. Compare both fields on the same wing.

**From engineering teams**

- [How do rib count and skin thickness affect wing deflection?](https://blogs.sw.siemens.com/simcenter/how-ai-is-transforming-aircraft-wing-structural-design-from-doe-to-real-time-simulation/) · Siemens, 2026. Engineers compared maximum displacement and checked peak stress. The article shows how they used the finite element results to train a surrogate.
- [Sensor and shaker placement in ground vibration tests](https://blogs.sw.siemens.com/simcenter/simcenter-ground-vibration-testing-masterclass-2026/) · Siemens, 2026. See a test on an aircraft with a 9 m wingspan and learn how engineers compare measured and simulated mode shapes.
- [How did NASA test its rotorcraft for Titan?](https://science.nasa.gov/blogs/dragonfly/2026/07/09/nasas-dragonfly-clears-key-tests-as-titan-rotorcraft-takes-shape/) · NASA, 2026. Mass simulators replaced instruments still under development. The team tested Dragonfly on suspension cords and on a vibration table.

<h2 id="fluids">Fluid mechanics</h2>

<h3 id="vehicle-aero">Car and racing aerodynamics</h3>

- [Screening car designs with 16 shape parameters](screen.md) Among 50 test cars, the design with the lowest simulated drag ranked second and fifth under two prediction methods.
- [Does minimum wheel drag give minimum vehicle drag?](screen.md#rims) Rank 904 rims by local and total drag. See which designs the first selection would miss.
- [Mazda and OpenAI check the whole car](mazda.md) A change improved flow at the front. Added drag at the rear outweighed the gain. Compare the local calculation with the full vehicle simulation.
- [How much downforce reaches the front axle?](guide.md#race) Two race cars had lift-to-drag ratios near 3.23. Their front axles carried 45.0% and 50.2% of total downforce.

**From engineering teams**

- [How SAIC generated car shapes and flow data](https://www.tenfong.cn/shichanghuodong/191) · TenFong, 2026. The team varied body surfaces to generate over 400 shapes, then computed pressure, velocity and drag in batches.
- [From simulation files to an automotive aerodynamics model](https://developer.nvidia.com/blog/how-to-run-ai-powered-cae-simulations/) · NVIDIA, 2025. Convert STL, VTU and VTP files to Zarr or NumPy data. Follow model training and inspect the predicted flow.
- [Using 60 front wings to train and test a pressure model](https://blogs.sw.siemens.com/art-of-the-possible/ml-for-industrial-cae-just-scale-it/) · Siemens, 2026. The team used 45 designs for training, five for validation and ten for testing. Figure 2 compares predicted and simulated pressure on a test design.
- [Wind tunnel and simulation results for four DrivAer bodies](https://www.simscale.com/docs/validation-cases/validation-case-drivaer-model/) · SimScale, updated 2026. Compare rear shapes and underbodies in Figure 1. Check drag coefficients for each body in Table 5.
- [Where does parallel meshing save time?](https://blogs.sw.siemens.com/simcenter/surface-mesh-in-simcenter-star-ccm/) · Siemens, 2026. Generating the Corvette surface mesh took 24.5 minutes in serial and 15 minutes on 16 CPU cores. The authors also compared face counts and mesh quality distributions.

<h3 id="aircraft-aero">Aircraft aerodynamics</h3>

- [From a two-dimensional airfoil to a three-dimensional wing](wing.md) Use three CHN-T1 tunnel runs to compare aircraft drag at the same lift coefficient.

**From engineering teams**

- [Pressure and friction on a high-lift airfoil](https://www.flexcompute.com/flow360/validation/2d-crm-high-lift/) · Flexcompute, 2026. Compare the slat, main element and flap with NASA FUN3D results at Mach 0.2 and 16° angle of attack.
- [Comparing transonic drag at fixed lift](https://docs.flexcompute.com/projects/flexcompute-flow/en/25.7/validationStudies/DPW4/DPW4.html) · Flow360, version 25.7. Use Python to configure the NASA Common Research Model. At Mach 0.85, adjust the angle of attack to obtain a lift coefficient of 0.5.
- [Testing the same X-59 model in different tunnels](https://www.nasa.gov/image-article/x-59-model-tested-in-wind-tunnel-in-japan/) · NASA, 2025. NASA and the Japan Aerospace Exploration Agency tested a 1.62% scale model to compare pressure waves between facilities.
