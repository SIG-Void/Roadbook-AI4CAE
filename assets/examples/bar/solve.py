"""Check the two-element bar and export its volume mesh and loaded face."""
import argparse
import math
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(value, expected):
    if not math.isclose(value, expected, rel_tol=1e-6, abs_tol=1e-9):
        raise ValueError(f"Expected {expected:g}, got {value:g}")


def input_block(text, keyword):
    """Read a comma-separated block from this specific input deck."""
    body = text.split("*" + keyword + ",", 1)[1].split("\n", 1)[1].split("*", 1)[0]
    return [line.split(",") for line in body.strip().splitlines()]


def output_block(text, heading):
    lines = text.split(heading, 1)[1].split("\n", 1)[1].strip().split("\n\n", 1)[0]
    return [line.split() for line in lines.splitlines()]


def export(path, points, cells, displacement, stress, face=False):
    kind = "PolyData" if face else "UnstructuredGrid"
    ids = list(range(9, 13)) if face else list(points)
    elements = {2: ids} if face else cells
    vtk = ET.Element("VTKFile", type=kind, version="0.1", byte_order="LittleEndian")
    piece = ET.SubElement(ET.SubElement(vtk, kind), "Piece", NumberOfPoints=str(len(ids)))
    if face:
        piece.attrib.update(NumberOfPolys="1", NumberOfVerts="0", NumberOfLines="0",
                            NumberOfStrips="0")
    else:
        piece.set("NumberOfCells", str(len(cells)))

    def field(group, name, rows, dtype="Int32", components=1):
        node = ET.SubElement(group, "DataArray", type=dtype, Name=name,
                             NumberOfComponents=str(components), format="ascii")
        lines = [" ".join(f"{v:.10g}" for v in row) for row in rows]
        node.text = "\n" + "\n".join("          " + line for line in lines) + "\n        "

    pd = ET.SubElement(piece, "PointData", Vectors="U")
    field(pd, "NodeID", [[i] for i in ids])
    field(pd, "U", [displacement[i] for i in ids], "Float64", 3)
    cd = ET.SubElement(piece, "CellData", Scalars="Sxx")
    field(cd, "ElementID", [[i] for i in elements])
    field(cd, "Sxx", [[stress[i]] for i in elements], "Float64")
    field(ET.SubElement(piece, "Points"), "Points", [points[i] for i in ids], "Float64", 3)
    topology = ET.SubElement(piece, "Polys" if face else "Cells")
    field(topology, "connectivity", [[ids.index(i) for i in row] for row in elements.values()])
    field(topology, "offsets", [[4]] if face else [[8], [16]])
    if not face:
        field(topology, "types", [[12], [12]], "UInt8")  # VTK_HEXAHEDRON
    ET.indent(vtk)
    path.write_text(ET.tostring(vtk, encoding="unicode") + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ccx", metavar="EXE", help="Run CalculiX and regenerate bar.dat")
    args = parser.parse_args()
    inp = (ROOT / "bar.inp").read_text()
    points = {int(i): tuple(map(float, xyz)) for i, *xyz in input_block(inp, "NODE")}
    cells = {int(i): list(map(int, row)) for i, *row in input_block(inp, "ELEMENT")}
    load = 4 * float(inp.split("*CLOAD\n")[1].splitlines()[0].split(",")[2])
    sigma = load / (10 * 10)  # N/mm²
    strain = sigma / 70000

    if args.ccx:
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copyfile(ROOT / "bar.inp", Path(tmp) / "bar.inp")
            subprocess.run([args.ccx, "-i", "bar"], cwd=tmp, check=True)
            result = (Path(tmp) / "bar.dat").read_text()
    else:
        result = (ROOT / "bar.dat").read_text()

    u = {int(i): tuple(map(float, vec)) for i, *vec in output_block(result, "displacements (")}
    reaction = float(output_block(result, "total force (")[0][0])
    check(reaction, -load)
    for i, (x, y, z) in points.items():
        check(u[i][0], strain * x)
        check(u[i][1], -0.3 * strain * y)
        check(u[i][2], -0.3 * strain * z)
    stress = {}
    rows = output_block(result, "stresses (")
    for element in cells:
        values = [float(row[2]) for row in rows if int(row[0]) == element]
        if len(values) != 8:
            raise ValueError("Expected eight integration points per C3D8 element")
        for value in values:
            check(value, sigma)
        stress[element] = sum(values) / len(values)

    if args.ccx:
        (ROOT / "bar.dat").write_text(result.rstrip() + "\n")
    export(ROOT / "bar.vtu", points, cells, u, stress)
    export(ROOT / "end.vtp", points, cells, u, stress, face=True)
    print(f"Rx = {reaction:g} N, Sxx = {stress[2]:g} MPa, Ux(11) = {u[11][0]:g} mm")


if __name__ == "__main__":
    main()
