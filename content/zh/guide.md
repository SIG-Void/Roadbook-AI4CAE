一根长 100 mm、截面为 10 mm × 10 mm 的铝杆，右端承受 7,000 N 的轴向拉力。CalculiX 算出的伸长量为 0.10 mm。这个数值记录在 `bar.dat` 的位移表中，对应右端节点 11 的 x 向位移。

<h2 id="node">同一个节点在四份文件中的记录</h2>

选择图中的节点，切换文件即可对照原始坐标和位移。展开“查看原始文件”可定位到对应行。图中显示铝杆的原始形状，颜色表示轴向位移 Uₓ。

<div data-lesson="bar"></div>

右端四个节点各承受 1,750 N 的拉力。节点 11 的原始坐标为 (100, 10, 10) mm，位移为 (0.10, −0.003, −0.003) mm。对应分量相加，得到变形后的坐标 (100.10, 9.997, 9.997) mm。

<p><a href="../../assets/examples/bar.zip" download>下载铝杆输入文件、求解结果和复算脚本 ↓</a></p>

<h2 id="mesh">坐标、网格与物理场</h2>

节点坐标确定每个点的位置。单元的连接表记录哪些节点构成一个单元。铝杆的两个六面体单元分别由节点 1 至 8 和节点 5 至 12 构成，中间截面上的四个节点由两个单元共用。

| 文件 | 主要内容 | 节点 11 对应的记录 |
| --- | --- | --- |
| `bar.inp` | 求解前的节点、单元、材料、约束和载荷 | `*NODE` 下的 `11, 100, 10, 10` |
| `bar.dat` | 求解器按要求输出的位移、反力与应力 | `displacements` 表中编号为 11 的行 |
| `bar.vtu` | 两个体单元、12 个节点及其结果 | `NodeID[10]` 为 11 |
| `end.vtp` | 从右端提取的一个四边形面及其结果 | `NodeID[2]` 为 11 |

铝杆的总伸长量是一个标量，数值为 0.10 mm。位移随位置变化，左端、中部和右端的轴向位移分别为 0、0.05 和 0.10 mm。**物理场**描述物理量在空间中的分布。本例的位移场记录了每个节点在三个方向的位移。

在 [VTK XML 文件](https://docs.vtk.org/en/latest/vtk_file_formats/vtkxml_file_format.html)中，`Points` 存坐标，`connectivity` 记录点如何连接。位移 `U` 按节点存入 `PointData`。轴向应力 `Sxx` 取每个单元八个积分点的平均值，存入 `CellData`。端面的应力取自第二个单元。

`.vtp` 可以存点、线和多边形等。`.vtu` 可以存非结构化网格，包括三角形面、四面体和六面体等。两者都能附带物理量。

`NodeID` 保存原始节点编号，方括号内的下标从 0 开始。节点 11 在 `bar.vtu` 的 `Name="NodeID"` 数组中排第 11 位，写作 `NodeID[10]`。导出右端面后，文件只保留节点 9 至 12，节点 11 在 `end.vtp` 中排第 3 位，写作 `NodeID[2]`。

<h2 id="solver">拉力加倍后的位移与反力</h2>

`bar.inp` 中的 `RIGHT` 包含右端四个节点。下列载荷记录中，`1` 表示 x 方向，`1750.` 是每个节点承受的力，单位为 N。将 `1750.` 改为 `3500.`，总拉力就从 7,000 N 增至 14,000 N。

```text
*CLOAD
RIGHT,1,1750.
```

工程师在输入文件里指定载荷。单元刚度的计算方法和方程组的求解算法由求解器实现。

在线弹性静力分析中，CalculiX 根据材料和单元组装刚度矩阵 K，施加约束后求解 K u = F，得到位移 u。两组工况的刚度矩阵相同。载荷向量 F 加倍，位移 u 也加倍。

铝杆的弹性模量为 70,000 MPa，泊松比为 0.30。x = 0 的端面约束 x 向位移，y = 0 和 z = 0 的两个面分别约束各自的法向位移，杆件可以横向收缩。

杆长 L = 100 mm，截面积 A = 100 mm²。把弹性模量 E 写成 70,000 N/mm²，代入拉力 F = 7,000 N，得到伸长量 7,000 × 100 ÷ (70,000 × 100) = 0.10 mm。

| 总拉力 | 轴向应力 F / A | 伸长量 FL / (EA) | 左端 x 向合反力 |
| --- | --- | --- | --- |
| 7,000 N | 70 MPa | 0.10 mm | −7,000 N |
| 14,000 N | 140 MPa | 0.20 mm | −14,000 N |

两组结果均用 CalculiX 2.23 计算，并用等截面杆公式复核。这里采用小变形线弹性模型。实际材料的屈服判断还需要相应牌号的材料数据。

使用 Python 3.9 或更高版本。解压后进入 `bar` 目录。`python3 solve.py` 读取随附的 `bar.dat`，检查反力、应力和位移，重新生成两个 VTK 文件。装有 [CalculiX](https://www.calculix.de/) 时，在副本中修改 `bar.inp`，运行 `python3 solve.py --ccx ccx` 重新求解。如果命令行找不到 `ccx`，把最后一个 `ccx` 换成可执行文件的绝对路径。

<h2 id="files">工程文件的来源与用途</h2>

| 工程任务 | 文件和来源 | 复用前的检查 |
| --- | --- | --- |
| 反复改孔距或板厚 | 在 SOLIDWORKS 等 CAD 软件里保留原生零件，如 `.sldprt` | 打开特征树，检查草图、尺寸和约束能否驱动几何变化。导入的实体可能只有最终形状。 |
| 交给另一套软件划网格 | CAD 导出 [STEP](https://cad.onshape.com/help/Content/Document/working_with_imported_cad.htm) 几何，或以 [STL](https://vtk.org/doc/nightly/html/classvtkSTLWriter.html) 三角面片近似表面 | 核对单位、曲面精度、缝隙和零件位置。 |
| 准备结构计算 | Abaqus/CAE 的 [Job → Write Input](https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-anajobmanwritebtn.htm) 可写出 `.inp`。本例按 CalculiX 格式编写。 | 核对求解器支持的关键字、单元、材料、载荷和约束。继续编辑 Abaqus 工程还要保留 [`.cae` 数据库](https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-impinputfiles.htm)。 |
| 保存流体算例 | Fluent 的 [Case / Data](https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/flu_ug/flu_ug_CaseDataFiles.html) 写出 `.cas.h5` 和 `.dat.h5` | 前者含网格、边界和求解设置，后者含流场与收敛记录。两者采用 HDF5 二进制格式，按同一算例和时间步配对。 |
| 导出局部结果 | 支持 [VTK 导出](https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/flu_ug/flu_ug_sec_file_export_steps.html) 的 Fluent 版本可选择表面、单元区域和物理量 | 检查导出的区域、坐标系、字段和单位。重跑计算还要保留原始求解设置。 |

<h2 id="handoff">预测伸长量和位移场需要哪些数据？</h2>

**预测总伸长量**时，每个工况可以用一行数据表示。输入为杆长、截面积、弹性模量和轴向力，目标值为伸长量。

**预测位移场**时，每个节点都有 x、y、z 三个位移分量。输入可包括节点坐标、单元连接关系、材料参数以及载荷和约束的位置与方向。横向收缩还取决于泊松比，本例取 0.30。

这根铝杆有 12 个节点。坐标和位移各占一个 12 行、3 列的数组。两组数据按相同的节点顺序排列，坐标第 11 行是 `100, 10, 10`，位移第 11 行是 `0.1, -0.003, -0.003`。

本例由 CalculiX 求解，`solve.py` 核对结果并导出 VTK 文件。训练代理模型时，数据读取程序把这些输入和目标整理成数值数组，交给模型。[SafeTensors](https://github.com/safetensors/safetensors#format) 等格式可以保存数组的名称、形状和数值类型。每一列对应哪个方向、用什么单位，要查数据集的字段说明。

[用 16 个车形参数预测风阻](screen.md#error) · [尾翼载荷与支架校核](workflow.md#teams) · [评测如何检查载荷方向](benchmarks.md#score-fork)
