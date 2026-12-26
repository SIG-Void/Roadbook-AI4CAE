"""Read the same engineering data that ships in the two example archives."""
import csv
from xml.etree import ElementTree as ET


def read_screen(folder):
    with (folder / 'data/geo_parameters_all.csv').open() as file:
        reader = csv.reader(file, skipinitialspace=True)
        labels = next(reader)[1:]
        features = {int(row[0]): row[1:] for row in reader}
    with (folder / 'data/force_mom_constref_all.csv').open() as file:
        cd = {int(row['run']): float(row['cd']) for row in csv.DictReader(file)}
    with (folder / 'predictions.csv').open() as file:
        rows = []
        for row in csv.DictReader(file):
            run = int(row['run'])
            neighbors = [int(v) for v in row['neighbors'].split()]
            rows.append(dict(run=run, values=features[run], ref=cd[run],
                             knn=float(row['knn']), krr=float(row['krr']),
                             neighbors=[(i, cd[i]) for i in neighbors]))
    return dict(experiment={'runs': sorted(rows, key=lambda r: r['ref']), 'labels': labels})


def read_bar(folder):
    # The solver numbers nodes from 1. Each VTK file has its own local point order.
    def arrays(name):
        root = ET.parse(folder / name)
        result = {}
        for el in root.iter('DataArray'):
            vals = el.text.split()
            n = int(el.attrib.get('NumberOfComponents', '1'))
            result[el.attrib['Name']] = [vals[i:i+n] for i in range(0, len(vals), n)]
        return result

    volume = arrays('bar.vtu')
    face = arrays('end.vtp')
    sources = {path.suffix[1:]: path.read_text() for path in (folder/'bar.inp', folder/'bar.dat',
                                                            folder/'bar.vtu', folder/'end.vtp')}
    deck = sources['inp']
    nodes = deck.split('*NODE,NSET=ALL\n')[1].split('*ELEMENT')[0].strip().splitlines()
    displacement = sources['dat'].split('displacements', 1)[1].split('forces', 1)[0]
    result = [line.strip() for line in displacement.splitlines() if len(line.split()) == 4]
    points = []
    for i, row in enumerate(nodes):
        num, *coords = [int(n) for n in row.split(',')]
        u = volume['U'][i]
        assert [str(num)] == volume['NodeID'][i] and str(num) == result[i].split()[0]
        assert coords == [int(v) for v in volume['Points'][i]]
        assert list(map(float, result[i].split()[1:])) == list(map(float, u))
        local = None
        if [str(num)] in face['NodeID']:
            local = face['NodeID'].index([str(num)])
            assert face['U'][local] == u and face['Points'][local] == volume['Points'][i]
        x, y, z = coords
        points.append(dict(id=num, xyz=coords, u=u, deck=row.strip(), dat=result[i],
                           vtp=local, vtu=i, left=88+5*x+3.8*y, top=221-.6*x-2.9*y-5*z))
    return dict(nodes=points, sources=sources)
