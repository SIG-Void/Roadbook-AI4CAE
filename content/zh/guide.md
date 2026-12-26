一根长 100 mm、截面为 10 mm × 10 mm 的铝杆，右端受到 7,000 N 的拉力。左端沿杆长方向固定，右端沿这个方向移动了 0.10 mm。这段位移就是铝杆的伸长量。

<h2 id="node">同一个节点在四份文件中的记录</h2>

`bar.inp` 记录铝杆受力前各节点的位置。CalculiX 读入这个文件，把计算出的位移写入 `bar.dat`。脚本 `solve.py` 将坐标和位移按节点编号配对，分别导出整根杆的体网格 `bar.vtu` 和右端面 `end.vtp`。

选中右端的任一节点（9 至 12），可以在四份文件中对照同一个点的记录。节点 1 至 8 只出现在 `bar.inp`、`bar.dat` 和 `bar.vtu` 中。图中保留铝杆的原始形状，颜色表示沿杆长方向的位移 Uₓ。

<div data-lesson="bar"></div>

<p id="bar-position">节点 <span data-point="id">11</span> 的原始坐标是 <span data-point="xyz">(100, 10, 10)</span> mm，位移是 <span data-point="u">(0.10, −0.003, −0.003)</span> mm。将 x、y、z 三个方向的坐标和位移分别相加，得到变形后的坐标 <span data-point="moved">(100.10, 9.997, 9.997)</span> mm。</p>

<p><a href="../../assets/examples/bar.zip" download>下载铝杆输入文件、求解结果和复算脚本 ↓</a></p>

<h2 id="mesh">坐标、网格与物理场</h2>

铝杆沿长度方向分成两个六面体单元。第一个单元由节点 1 至 8 组成，第二个由节点 5 至 12 组成。两个单元共用中间截面上的节点 5 至 8。节点坐标和单元连接关系共同描述了这套网格。

在 7,000 N 拉力下，左端、中间截面和右端的轴向位移分别为 0、0.05 和 0.10 mm。像这样随空间位置给出一个物理量的取值，就得到了**物理场**。整根杆的伸长量是一个数，位移场则给出各节点沿三个方向的位移。

| 文件 | 主要内容 | 右端节点 11 对应的记录 |
| --- | --- | --- |
| `bar.inp` | 节点、单元、材料、约束和载荷 | `*NODE` 下的 `11, 100, 10, 10` |
| `bar.dat` | 位移、反力与应力 | `displacements` 表中编号为 11 的行 |
| `bar.vtu` | 整根杆的两个单元和 12 个节点 | `NodeID[10]` 为 11 |
| `end.vtp` | 右端的四边形面和 4 个节点 | `NodeID[2]` 为 11 |

**同一个节点为什么排在不同位置？** 体网格有 12 个节点，节点 11 排在第 11 位。右端面只保留了节点 9 至 12，节点 11 就排在第 3 位。方括号内的下标从 0 开始，所以两处分别写作 `NodeID[10]` 和 `NodeID[2]`。跨文件查找同一个点时，用 `NodeID` 保存的原始编号匹配。

在这两个 [VTK XML 文件](https://docs.vtk.org/en/latest/vtk_file_formats/vtkxml_file_format.html)中，`Points` 保存坐标，`connectivity` 记录单元连接关系。展开“查看原始文件”，可在 `PointData` 下找到 `NodeID` 和位移数组 `U`。它们与 `Points` 的排列顺序相同。

`CellData` 下的轴向应力 `Sxx` 按单元存储。脚本对每个单元的 8 个积分点求平均，右端面沿用第二个单元的平均应力。`.vtp` 格式可以保存点、线和多边形，`.vtu` 可以保存由三角形、四面体或六面体等单元组成的非结构化网格。

<h2 id="solver">拉力加倍后的位移与反力</h2>

`bar.inp` 中的 `RIGHT` 包含右端四个节点。下列载荷记录中，`1` 表示 x 方向，`1750.` 是每个节点承受的力，单位为 N。将 `1750.` 改为 `3500.`，总拉力就从 7,000 N 增至 14,000 N。

```text
*CLOAD
RIGHT,1,1750.
```

输入文件指定力的大小、方向和作用位置。CalculiX 根据材料和单元组装刚度矩阵 K，施加约束后求解 K u = F，得到位移 u。改变拉力只需修改输入文件中的载荷，计算单元刚度、求解方程的算法由求解器提供。

这次计算假设铝杆只发生小变形，材料处于线弹性范围。弹性模量 E 为 70,000 MPa，泊松比为 0.30。x = 0 的左端面约束 x 向位移，y = 0 和 z = 0 的两个面分别约束各自的法向位移。铝杆受拉后仍可横向收缩。

两次计算的刚度矩阵相同，所以拉力加倍，位移也加倍。用等截面杆公式复核时，杆长 L 取 100 mm，截面积 A 取 100 mm²，弹性模量 E 取 70,000 N/mm²。代入拉力 F = 7,000 N，伸长量为 7,000 × 100 ÷ (70,000 × 100) = 0.10 mm。

| 总拉力 | 轴向应力 F / A | 伸长量 FL / (EA) | 左端 x 向合反力 |
| --- | --- | --- | --- |
| 7,000 N | 70 MPa | 0.10 mm | −7,000 N |
| 14,000 N | 140 MPa | 0.20 mm | −14,000 N |

两组结果均由 CalculiX 2.23 算出。左端反力为负，表示方向与施加的拉力相反。判断材料在这两种载荷下是否屈服，还需要具体铝合金牌号的屈服强度。

下载包附带 7,000 N 工况的结果。解压后进入 `bar` 目录，使用 Python 3.9 或更高版本。

- **核对已有结果**　运行 `python3 solve.py`。脚本读取 `bar.dat`，按公式检查反力、应力和位移，再生成两个 VTK 文件。
- **计算 14,000 N 工况**　安装 [CalculiX](https://www.calculix.de/)，复制整个 `bar` 目录。在副本中修改 `bar.inp` 的载荷，运行 `python3 solve.py --ccx ccx`。如果命令行找不到 `ccx`，把最后一个 `ccx` 换成可执行文件的绝对路径。

<h2 id="handoff">如何把仿真结果整理成训练样本？</h2>

用一批拉伸仿真训练模型时，可以把每个工况的已知条件和求解结果配成一个样本。这样，7,000 N 和 14,000 N 两次计算就提供了两个样本。

以 7,000 N 工况为例。根据 `bar.inp` 中的节点坐标，可以算出杆长和截面积。`*ELASTIC` 下的两个数分别是弹性模量和泊松比。右端四个节点各受 1,750 N 拉力，合计 7,000 N。

| 预测对象 | 模型输入 | 训练目标 |
| --- | --- | --- |
| 整根杆的伸长量 | 杆长 100 mm、截面积 100 mm²、弹性模量 70,000 MPa、拉力 7,000 N | 右端的轴向位移，0.10 mm |
| 各节点的位移 | 节点坐标、单元连接关系、弹性模量、泊松比、载荷和约束 | 每个节点沿 x、y、z 方向的位移，共 12 × 3 = 36 个数 |

预测位移场时，`bar.vtu` 中的坐标数组 `Points` 是模型输入的一部分，位移数组 `U` 是训练目标。两个数组各有 12 行、3 列。**这 12 行属于同一个样本，每行对应一个节点。**

第 11 行对应节点 11。这个点的原始坐标是 `(100, 10, 10)` mm，求解器算出的位移是 `(0.10, −0.003, −0.003)` mm。后两个分量为负，表示铝杆受拉时横向收缩。收缩量与材料的泊松比有关，本例取 0.30。

[方管压溃算例](training.md)提供了完整的训练脚本。它用 24 组仿真工况学习壁厚、压板速度与峰值力之间的关系，再用另外 24 组工况检验预测误差。

<h2 id="files">其他工程文件的来源与用途</h2>

铝杆算例的 `bar.dat` 是 CalculiX 输出的文本表格，可以直接查找节点编号。Fluent 的 `.dat.h5` 是二进制文件，需要配合相应的 `.cas.h5` 读取。

| 工程任务 | 文件和来源 | 复用前的检查 |
| --- | --- | --- |
| 反复改孔距或板厚 | 在 SOLIDWORKS 等 CAD 软件里保留原生零件，如 `.sldprt` | 打开特征树，检查草图、尺寸和约束能否驱动几何变化。导入的实体可能只有最终形状。 |
| 交给另一套软件划网格 | CAD 导出 [STEP](https://cad.onshape.com/help/Content/Document/working_with_imported_cad.htm) 几何，或以 [STL](https://vtk.org/doc/nightly/html/classvtkSTLWriter.html) 三角面片近似表面 | 核对单位、曲面精度、缝隙和零件位置。 |
| 准备结构计算 | Abaqus/CAE 的 [Job → Write Input](https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-anajobmanwritebtn.htm) 可写出 `.inp`。本例按 CalculiX 格式编写。 | 核对求解器支持的关键字、单元、材料、载荷和约束。继续编辑 Abaqus 工程还要保留 [`.cae` 数据库](https://docs.software.vt.edu/abaqusv2026/English/SIMACAECAERefMap/simacae-c-impinputfiles.htm)。 |
| 保存流体算例 | Fluent 的 [Case / Data](https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/flu_ug/flu_ug_CaseDataFiles.html) 写出 `.cas.h5` 和 `.dat.h5` | 前者含网格、边界和求解设置，后者含流场与收敛记录。两者采用 HDF5 二进制格式，按同一算例和时间步配对。 |
| 导出局部结果 | 支持 [VTK 导出](https://ansyshelp.ansys.com/public/Views/Secured/corp/v271/en/flu_ug/flu_ug_sec_file_export_steps.html) 的 Fluent 版本可选择表面、单元区域和物理量 | 检查导出的区域、坐标系、字段和单位。重跑计算还要保留原始求解设置。 |
| 保存用于训练的数组 | 数据处理程序可将坐标、位移等数组写入 [Safetensors](https://github.com/safetensors/safetensors#format) 文件，保留名称、形状和数值类型 | 按数据集的字段说明核对节点顺序、分量方向和单位。 |
