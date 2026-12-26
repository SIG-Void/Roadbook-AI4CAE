一根长 100 mm、截面为 10 mm × 10 mm 的铝杆，右端承受 7,000 N 拉力。工程师把几何、材料和载荷写进输入文件。CalculiX 算出右端向外移动 0.10 mm。这个数在文件里怎么找？

<h2 id="node">同一个节点，四份文件</h2>

点选杆上的节点，切换文件。图中保留原始形状，颜色表示沿杆长方向的位移 Uₓ。右端的四个节点各分担 1,750 N。

<div data-lesson="bar"></div>

节点 11 在右端角点，原始坐标是 (100, 10, 10) mm。它沿 x 方向移动 0.10 mm，沿 y 和 z 方向各收缩 0.003 mm。把三个方向的位移加到原始坐标上，得到变形后的位置 (100.10, 9.997, 9.997) mm。

<p><a href="../../assets/examples/bar.zip" download>下载铝杆输入文件、求解结果和复算脚本 ↓</a></p>

<h2 id="mesh">坐标、网格与物理场</h2>

把节点排成表格，每行可以放一个编号、三个坐标和三个位移分量。要画出一个实体，还得知道哪些点连成一个单元。铝杆有两个六面体，第二个用到节点 5 至 12。中间一圈的四个节点由两个单元共用。

| 文件 | 打开后能读到什么 | 节点 11 在哪里 |
| --- | --- | --- |
| `bar.inp` | 求解前的节点、单元、材料、约束和载荷 | `*NODE` 下的 `11, 100, 10, 10` |
| `bar.dat` | 求解器按要求输出的位移、反力与应力 | `displacements` 表中编号为 11 的行 |
| `bar.vtu` | 两个体单元、12 个节点及其结果 | `NodeID[10]` 为 11 |
| `end.vtp` | 从右端提取的一个四边形面及其结果 | `NodeID[2]` 为 11 |

**物理场**描述物理量在各处的取值。左端、中部、右端的轴向位移分别为 0、0.05、0.10 mm。所有节点的位移向量合起来，给出了网格上的位移场。只报右端伸长量，得到的是一个标量。

在 [VTK XML 文件](https://docs.vtk.org/en/latest/vtk_file_formats/vtkxml_file_format.html)中，`Points` 存坐标，`connectivity` 记录点如何连接。位移 `U` 按节点存入 `PointData`。轴向应力 `Sxx` 取每个单元八个积分点的平均值，存入 `CellData`。端面的应力取自第二个单元。

`.vtp` 可以存点、线和多边形等。`.vtu` 可以存非结构化网格，包括三角形面、四面体和六面体等。两者都能附带物理量。打开 `bar.vtu`，查找 `Name="NodeID"`。数组里第 11 个数是 11。这里用 `NodeID[10]` 表示这个数，下标从 0 开始。在 `end.vtp` 里，同一个节点排在第 3 位，写作 `NodeID[2]`。

<h2 id="solver">修改输入文件和编写求解器</h2>

要把拉力从 7,000 N 加到 14,000 N，工程师只需把 `*CLOAD` 下的 `1750.` 改成 `3500.`。`RIGHT` 是右端四个节点组成的集合，`1` 表示 x 方向。每个节点分担的力都加倍。

```text
*CLOAD
RIGHT,1,1750.
```

求解器读取这两行，把力加到对应的自由度上。在线弹性静力问题中，它根据材料和单元组装刚度矩阵 K，施加约束，求解 K u = F，得到位移 u。开发单元算法或方程求解程序属于求解器研发。

**如何核算结果。** 铝杆弹性模量为 70,000 MPa，泊松比为 0.30。x = 0 的端面约束 x 向位移，y = 0 和 z = 0 的两个面分别约束各自的法向位移，杆件可以横向收缩。

杆长 L = 100 mm，截面积 A = 100 mm²。把弹性模量 E 写成 70,000 N/mm²，代入拉力 F = 7,000 N，得到伸长量 7,000 × 100 ÷ (70,000 × 100) = 0.10 mm。

| 总拉力 | 轴向应力 F / A | 伸长量 FL / (EA) | 左端 x 向合反力 |
| --- | --- | --- | --- |
| 7,000 N | 70 MPa | 0.10 mm | −7,000 N |
| 14,000 N | 140 MPa | 0.20 mm | −14,000 N |

两组结果均用 CalculiX 2.23 计算，并用等截面杆公式复核。这里采用小变形线弹性模型。实际材料的屈服判断还需要相应牌号的材料数据。

使用 Python 3.9 或更高版本。解压后进入 `bar` 目录。`python3 solve.py` 读取随附的 `bar.dat`，检查反力、应力和位移，重新生成两个 VTK 文件。装有 [CalculiX](https://www.calculix.de/) 时，在副本中修改 `bar.inp`，运行 `python3 solve.py --ccx ccx` 重新求解。如果命令行找不到 `ccx`，把最后一个 `ccx` 换成可执行文件的绝对路径。

<h2 id="files">工程文件从哪里来</h2>

| 工程任务 | 文件和来源 | 复用前的检查 |
| --- | --- | --- |
| 反复改孔距或板厚 | 在 SOLIDWORKS 等 CAD 软件里保留原生零件，如 `.sldprt` | 打开特征树，检查草图、尺寸和约束能否驱动几何变化。导入的实体可能只有最终形状。 |
| 交给另一套软件划网格 | CAD 导出 [STEP](https://cad.onshape.com/help/Content/Document/working_with_imported_cad.htm) 几何，或以 [STL](https://vtk.org/doc/nightly/html/classvtkSTLWriter.html) 三角面片近似表面 | 核对单位、曲面精度、缝隙和零件位置。 |
| 准备结构计算 | Abaqus/CAE 的 [Job → Write Input](https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-anajobmanwritebtn.htm) 可写出 `.inp`。本例按 CalculiX 格式编写。 | 核对求解器支持的关键字、单元、材料、载荷和约束。继续编辑 Abaqus 工程还要保留 [`.cae` 数据库](https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-impinputfiles.htm)。 |
| 保存流体算例 | Fluent 的 [Case / Data](https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/flu_ug/flu_ug_CaseDataFiles.html) 写出 `.cas.h5` 和 `.dat.h5` | 前者含网格、边界和求解设置，后者含流场与收敛记录。两者采用 HDF5 二进制格式，按同一算例和时间步配对。 |
| 导出局部结果 | 支持 [VTK 导出](https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/flu_ug/flu_ug_sec_file_export_steps.html) 的 Fluent 版本可选择表面、单元区域和物理量 | 检查导出的区域、坐标系、字段和单位。重跑计算还要保留原始求解设置。 |

<h2 id="handoff">交给 AI 的是哪一份数据</h2>

要预测这类铝杆的伸长量，可以把长度、截面积、弹性模量和轴向力排成一行，训练目标是一个伸长量。要预测每个节点在 x、y、z 三个方向的位移，训练数据还可以包含节点坐标、单元连接关系、载荷和约束的位置与方向。横向收缩还取决于泊松比，本例固定为 0.30。

这根铝杆有 12 个节点。坐标和位移各占一个 12 行、3 列的数组。两组数据按相同的节点顺序排列，坐标第 11 行是 `100, 10, 10`，位移第 11 行是 `0.1, -0.003, -0.003`。

本例由 CalculiX 求解，`solve.py` 核对结果并导出 VTK 文件。训练代理模型时，数据读取程序把这些输入和目标整理成数值数组，交给模型。[SafeTensors](https://github.com/safetensors/safetensors#format) 等格式可以保存数组的名称、形状和数值类型。每一列对应哪个方向、用什么单位，要查数据集的字段说明。

[用 16 个车形参数预测风阻](screen.md#error) · [尾翼载荷怎样传给结构工程师](workflow.md#teams) · [评测如何检查载荷方向](benchmarks.md#score-fork)
