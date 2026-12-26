"""Fit peak crushing force with two linear models. Requires Python 3.9 or newer."""
import argparse
import csv
import io
import re
import statistics
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
TARGET = 'PCF_raw_kN'


def source_rows():
    with (ROOT / 'p366_48_all.csv').open(newline='', encoding='utf-8-sig') as stream:
        for r in csv.DictReader(stream):
            if not re.fullmatch(r'cb_t\dp\d_v\d{3}', r['case']):
                continue
            if r['status'] not in ('OK', 'OK-FLAG'):
                raise ValueError(r['case'])
            yield r


def load():
    for r in source_rows():
        yield float(r['t_mm']), float(r['v_kmph']), float(r[TARGET]), r['status']


def check_peaks(archive):
    """Compare the authors’ labels with two windows on the original impulse records."""
    with ZipFile(archive) as source:
        for row in source_rows():
            case = row['case']
            # A millisecond at 1 m/s covers 1 mm.
            speed = float(row['v_kmph']) / 3.6
            limit = float(row['L_W0_mm'])
            with source.open(f'fe_inputs/{case}/{case}T01.csv') as raw:
                records = csv.reader(io.TextIOWrapper(raw, encoding='latin-1'))
                header = next(records)
                if 'tube_to_impactor FNZ' not in ' '.join(header[64].split()):
                    raise ValueError(f'Unexpected interface column for {case}')
                points = [(float(r[0]), float(r[64])) for r in records]
            force = []
            for (t0, j0), (t1, j1) in zip(points, points[1:]):
                if t1 <= t0:
                    raise ValueError(f'Non-increasing time for {case}')
                force.append((t1 * 1000, -(j1 - j0) / (t1 - t0) / 1000))
            peak_w0 = max(f for ms, f in force if ms * speed <= limit)
            peak_6ms = max(f for ms, f in force if ms <= 6)
            yield case, row['L_W0_mm'], row[TARGET], f'{peak_w0:.7f}', f'{peak_6ms:.7f}'


def split(t, v):
    if t == 4:
        return 'thickness'
    if v > 120:
        return 'speed'
    if v in (30, 110):
        return 'interpolation'
    return 'train'


def fit(train):
    # The training grid is rectangular, so centered thickness and speed are orthogonal.
    mt, mv, my = map(statistics.mean, zip(*train))
    def slope(i, center):
        return (sum((row[i] - center) * (row[2] - my) for row in train)
                / sum((row[i] - center)**2 for row in train))
    a, b = slope(0, mt), slope(1, mv)
    return {'mean': lambda t, v: my, 'wall': lambda t, v: my + a*(t-mt),
            'wall+speed': lambda t, v: my + a*(t-mt) + b*(v-mv)}


def experiment():
    rows = list(load())
    assert len(rows) == len({(t,v) for t,v,_,_ in rows}) == 48
    train = [(t,v,y) for t,v,y,_ in rows if split(t,v) == 'train']
    assert len(train) == 24
    models = fit(train)
    for name in ['interpolation','speed','thickness','speed-unflagged']:
        test = [(t,v,y) for t,v,y,flag in rows if split(t,v) == name.split('-')[0]
                and ('unflagged' not in name or flag == 'OK')]
        for model, predict in models.items():
            residuals = [predict(t, v) - y for t, v, y in test]
            worst = max(range(len(test)), key=lambda i: abs(residuals[i]))
            t, v, reference = test[worst]
            case = f'cb_t{t:.1f}_v{int(v):03d}'.replace('.', 'p')
            error = residuals[worst]
            mae = statistics.mean(map(abs, residuals))
            yield (name, len(test), model, f'{mae:.4f}', f'{abs(error):.4f}', case,
                   f'{predict(t, v):.4f}', f'{reference:.4f}', f'{error:.4f}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-peaks', type=Path, metavar='fe_inputs.zip',
                        help='Compare peak force windows using the original archive from Bang and Shin.')
    args = parser.parse_args()
    if args.check_peaks:
        print('case,L_W0_mm,PCF_raw_kN,peak_W0_kN,peak_6ms_kN')
        output = check_peaks(args.check_peaks)
    else:
        print('split,n,model,mae_kN,max_error_kN,worst_case,predicted_kN,reference_kN,signed_error_kN')
        output = experiment()
    for record in output:
        print(*record, sep=',')
