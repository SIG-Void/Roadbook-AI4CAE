根据求解输入、运行脚本和结果文件的格式选择工具。复算前，核对原算例的软件版本、单位制和边界条件。[铝杆拉伸算例的 .inp、.dat、.vtu 和 .vtp 文件](guide.md#node)

## 几何与网格

- [FreeCAD](https://www.freecad.org/) 打开 `.FCStd`，在模型树里找到零件、材料、固定面和载荷。[CADWorld 的零件题](benchmarks.md#cadworld)要求在指定面施加 200 N 的力。
- [Gmsh](https://gmsh.info/doc/texinfo/gmsh.html) 用 `.geo` 保存建模和网格指令，`.msh` 保存网格。导出后核对物理分组，确保入口、壁面和受力面仍对应原来的区域。

## 结构力学

- [CalculiX](https://github.com/Dhondtguido/CalculiX) 读取 `.inp` 输入文件。核对节点集、单元集、材料、边界条件和分析步。用 `.frd` 查看场量，用 `.dat` 核对请求输出的节点或单元结果。
- [OpenRadioss](https://openradioss.atlassian.net/wiki/spaces/OPENRADIOSS/overview) 可用于显式碰撞仿真。[方管算例](https://data.mendeley.com/datasets/995pmsk2b2/3)提供模型、求解控制文件和界面时间历程。复核峰值力可直接读取[两段原始记录](crush.md)。

## 空气动力学与流体力学

- [OpenFOAM](https://openfoam.org/) 的 `0` 目录常用于初始场和边界条件，`constant` 保存网格及物性等信息，`system` 保存数值设置。复算前检查发行分支与版本。用[评测案例](benchmarks.md#extfoambench)对照运行状态和物理量检查。
- [SU2](https://su2code.github.io/tutorials/Inviscid_ONERAM6/) 的 ONERA M6 机翼教程给出马赫数、迎角和边界标记。打开 `.cfg` 核对自由来流和参考量，再比较不同展向站位的压力系数。

## 结果复核

- [ParaView](https://docs.paraview.org/en/latest/UsersGuide/filteringData.html) 可以读取 VTU、VTP 等结果。用 Slice 切开体网格，用 Plot Over Line 沿同一路径提取两个方案的结果。比较云图时固定色标范围、时间步和坐标系。[机翼样本](https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset/tree/main/dataset/0001)
