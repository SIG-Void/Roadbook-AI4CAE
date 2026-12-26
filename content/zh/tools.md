以[铝杆拉伸算例](guide.md#node)为例，重算位移时用 CalculiX 读取 `.inp` 文件，核对节点位移时查看 `.dat` 文件。要看位移在杆内和端面上的分布，可用 ParaView 分别打开 `.vtu` 和 `.vtp`。复算前还需核对原算例的软件版本、单位制和边界条件。

## 几何与网格

- 用 [FreeCAD](https://www.freecad.org/) 打开 `.FCStd` 工程。对于已配置有限元分析的工程，可在模型树里核对零件、材料、固定面和载荷。[CADWorld 的零件题](benchmarks.md#cadworld)要求在指定面施加 200 N 的力。
- [Gmsh](https://gmsh.info/doc/texinfo/gmsh.html) 用 `.geo` 保存建模和网格指令，`.msh` 保存网格。导出后核对物理分组，确保入口、壁面和受力面仍对应原来的区域。

## 结构力学

- [CalculiX](https://github.com/Dhondtguido/CalculiX) 读取 `.inp` 输入文件。核对节点集、单元集、材料、边界条件和分析步。用 `.frd` 查看场量，用 `.dat` 核对请求输出的节点或单元结果。
- [OpenRadioss](https://openradioss.atlassian.net/wiki/spaces/OPENRADIOSS/overview) 可用于显式碰撞仿真。[方管算例](https://data.mendeley.com/datasets/995pmsk2b2/3)提供模型、求解控制文件和压板与方管之间的接触冲量记录。[两次压溃仿真](crush.md)展示了如何根据相邻采样点的冲量差和时间差计算压溃力，再找出峰值。

## 空气动力学与流体力学

- [OpenFOAM](https://openfoam.org/) 的 `0` 目录常用于初始场和边界条件，`constant` 保存网格及物性等信息，`system` 保存数值设置。复算前检查发行分支与版本。[ExtFoamBench 的评分示例](benchmarks.md#extfoambench)检查求解是否完成、数值是否稳定，以及指定的物理量与参考值相差多少。
- [SU2](https://su2code.github.io/tutorials/Inviscid_ONERAM6/) 的 ONERA M6 机翼教程给出马赫数、迎角和边界标记。打开 `.cfg` 核对来流条件和参考量，再沿翼展选取几个截面，比较各截面从前缘到后缘的压力系数分布。

## 结果复核

- [ParaView](https://docs.paraview.org/en/latest/UsersGuide/filteringData.html) 可以读取 VTU、VTP 等结果。用 Slice 查看体网格的截面。用 Plot Over Line 比较两个方案时，在两个模型中指定相同的起点和终点，沿线提取同一物理量。比较云图时固定色标范围、时间步和坐标系。[机翼样本 0001](https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset/tree/main/dataset/0001) 中的 `surface_solution.vtu` 可用于查看翼面压力。
