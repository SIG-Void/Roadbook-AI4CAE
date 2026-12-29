[结构力学](#structures)收录碰撞、耐久性和振动试验。[流体力学](#fluids)收录汽车风阻、赛车下压力和飞机升力。

<h2 id="structures">结构力学</h2>

<h3 id="vehicle-structures">汽车碰撞与耐久性</h3>

- [吸能盒加厚半毫米，压溃力增加多少？](crush.md) 用两份冲量记录复算撞击后前 6 ms 的峰值力和出现时刻。
- [只用薄壁管训练，能预测更厚的管子吗？](crush.md#limits) 固定模型参数，分别提高碰撞速度、增加管壁厚度，比较两组预测误差。

**工程团队的文章**

- [马自达与 OpenAI 的吸能盒设计实验](https://openai.com/index/mazda-openai-automotive-design-astra/) · OpenAI，2026。看 Astra 改外形、划网格、模拟碰撞，再根据折叠形状修改设计的过程。
- [电池包哪些位置需要贴应变片？](https://blogs.sw.siemens.com/simcenter/virtual-sensing-battery-durability/) · Siemens，2026。对照 12 个应变测点和 4 个三轴加速度计的布置，查看团队怎样从道路试验还原载荷。
- [齿轮接触力的来源会怎样影响齿根应力？](https://blogs.sw.siemens.com/simcenter/ai-accelerated-gear-stress-analysis/) · Siemens，2025。团队生成 81 种齿轮设计。图 2 和图 3 分别比较应力分布和齿根同一点的应力历程。
- [路试记录里哪些载荷循环可以删去？](https://blogs.sw.siemens.com/zh-CN/simcenter/simrod-experience-from-belgian-blocks-to-vehicle-durability-testing-part-4/) · Siemens，2024。SimRod 的一段记录中，低于 4,000 N 的循环贡献了不到 0.5% 的累积损伤。文中给出了筛选前后的循环计数。
- [缺口附近的应力读哪个值？](https://cn.comsol.com/blogs?p=361211) · COMSOL，2024。沿裂纹前方画出应力随距离变化的曲线，观察缺口半径如何影响局部峰值。

<h3 id="aircraft-structures">机翼与航天器结构</h3>

- [从机翼表面压力到翼盒应力](wing.md#wingbox) 在同一片机翼上查看应力和位移。应力峰值靠近翼根，最大位移靠近翼尖。

**工程团队的文章**

- [调整翼肋数量和蒙皮厚度，机翼会弯多少？](https://blogs.sw.siemens.com/simcenter/how-ai-is-transforming-aircraft-wing-structural-design-from-doe-to-real-time-simulation/) · Siemens，2026。按最大位移筛选方案，同时检查峰值应力。文中展示了怎样用这些有限元结果训练代理模型。
- [飞机地面振动试验的测点和激振器布置](https://blogs.sw.siemens.com/simcenter/simcenter-ground-vibration-testing-masterclass-2026/) · Siemens，2026。看一架翼展 9 m 的飞机怎样接受振动测试，以及工程师如何对照实测与仿真的振动形态。
- [NASA 怎样测试飞往土卫六的旋翼探测器？](https://science.nasa.gov/blogs/dragonfly/2026/07/09/nasas-dragonfly-clears-key-tests-as-titan-rotorcraft-takes-shape/) · NASA，2026。Dragonfly 的部分仪器仍在研制。团队用配重代替它们，分别进行悬吊试验和振动台试验。

<h2 id="fluids">流体力学</h2>

<h3 id="vehicle-aero">汽车与赛车空气动力学</h3>

- [用 16 个车形参数筛选低风阻方案](screen.md) 在 50 个测试车形中，仿真风阻最低的方案在两种预测方法中分别排第 2 和第 5。
- [车轮附近的阻力最低，整车阻力也最低吗？](screen.md#rims) 对 904 款轮辋分别按局部阻力和整车阻力排序，查看第一轮筛选会遗漏哪些方案。
- [马自达与 OpenAI 的整车复核](mazda.md) 改形后车头气流改善，车尾新增的阻力超过了车头节省的阻力。对照局部计算与整车仿真的差别。
- [升阻比相近，前轴分到的下压力也一样吗？](guide.md#race) 深圳、合肥两支车队的赛车升阻比都约为 3.23，前轴承担的下压力分别占 45.0% 和 50.2%。

**工程团队的文章**

- [上汽怎样批量生成车身和流场样本？](https://www.tenfong.cn/shichanghuodong/191) · 十沣科技，2026。项目组用局部变形生成 400 多个车身样本，批量计算表面压力、流速和整车风阻。
- [从仿真文件到汽车气动预测模型](https://developer.nvidia.com/blog/how-to-run-ai-powered-cae-simulations/) · NVIDIA，2025。示例展示如何把 STL、VTU 和 VTP 文件转成 Zarr 或 NumPy 数据，训练模型并查看预测流场。
- [用 60 个赛车前翼设计训练和测试压力场模型](https://blogs.sw.siemens.com/art-of-the-possible/ml-for-industrial-cae-just-scale-it/) · Siemens，2026。训练集有 45 个设计，验证集有 5 个，测试集有 10 个。图 2 将测试样本的预测压力与流体仿真并排展示。
- [四种 DrivAer 车身的风洞与仿真对照](https://www.simscale.com/docs/validation-cases/validation-case-drivaer-model/) · SimScale，2026 年更新。先看图 1 的车尾和底盘差别，再看表 5 中每种车身的风阻系数。
- [车身表面网格的并行划分](https://blogs.sw.siemens.com/simcenter/surface-mesh-in-simcenter-star-ccm/) · Siemens，2026。Corvette 算例从串行计算改用 16 个 CPU 核心，表面网格生成用时从 24.5 分钟降至 15 分钟。文中同时比较网格面数和质量分布。

<h3 id="aircraft-aero">飞机空气动力学</h3>

- [从二维翼型到三维机翼](wing.md) 用 CHN-T1 的三份风洞记录，在相同升力系数下比较整机风阻。

**工程团队的文章**

- [客机增升装置上的压力和摩擦力](https://www.flexcompute.com/flow360/validation/2d-crm-high-lift/) · Flexcompute，2026。对照马赫数 0.2、迎角 16° 时前缘缝翼、主翼和襟翼上的计算结果与 NASA FUN3D 参考解。
- [怎样在固定升力下比较跨声速阻力？](https://docs.flexcompute.com/projects/flexcompute-flow/en/25.7/validationStudies/DPW4/DPW4.html) · Flow360，25.7 版教程。用 Python 设置 NASA 客机标模，在马赫数 0.85 下调节迎角，使升力系数达到 0.5。
- [同一架 X-59 缩比模型，换一座风洞再测一次](https://www.nasa.gov/image-article/x-59-model-tested-in-wind-tunnel-in-japan/) · NASA，2025。NASA 和日本宇宙航空研究开发机构分别测试了实机尺寸 1.62% 的模型，核对两座风洞测得的压力波。
