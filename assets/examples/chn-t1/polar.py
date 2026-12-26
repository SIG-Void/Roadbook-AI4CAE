"""Compare CHN-T1 wind tunnel sweeps at a common angle range or lift coefficient."""
import argparse
import csv
from math import isfinite
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent
FIELDS = ('Ma', 'Re', 'Alpha', 'CL', 'CD')


def sweep(path):
    rows = []
    with path.open(encoding='utf-8-sig', newline='') as stream:
        for i, record in enumerate(csv.DictReader(stream), start=2):
            try:
                row = {k: float(record[k]) for k in FIELDS}
            except (KeyError, TypeError, ValueError) as exc:
                raise ValueError(f'Invalid or missing measurement at row {i}') from exc
            if not all(isfinite(x) for x in row.values()) or row['CD'] <= 0:
                raise ValueError(f'Nonfinite measurement or nonpositive CD at row {i}')
            rows.append(row)
    return rows


def window(rows, angle=2.0, half_width=0.1):
    selected = [r for r in rows if angle-half_width <= r['Alpha'] <= angle+half_width]
    if not selected:
        raise ValueError('Empty angle window')
    return len(selected), {k: mean(r[k] for r in selected) for k in selected[0]}


def at_cl(rows, target):
    """Find a unique crossing in sweep order. Count the CSV header as row 1."""
    if len(rows) < 2:
        raise ValueError('At least two samples are required')
    hits = [(i, i, r['Alpha'], r['CD']) for i, r in enumerate(rows, start=2)
            if r['CL'] == target]
    for i, (a, b) in enumerate(zip(rows, rows[1:]), start=2):
        if a['CL'] < target < b['CL'] or a['CL'] > target > b['CL']:
            weight = (target - a['CL']) / (b['CL'] - a['CL'])
            alpha = a['Alpha'] + weight * (b['Alpha'] - a['Alpha'])
            cd = a['CD'] + weight * (b['CD'] - a['CD'])
            hits.append((i, i + 1, alpha, cd))
    if not hits:
        raise ValueError(f'CL={target:g} is outside the measured range')
    if len(hits) > 1:
        pairs = ', '.join(f'{a}-{b}' for a, b, _, _ in hits)
        raise ValueError(f'Multiple matches for CL={target:g} at rows {pairs}')
    return hits[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cl', type=float, help='Interpolate at this lift coefficient')
    target = parser.parse_args().cl
    if target is not None and not isfinite(target):
        parser.error('CL must be finite')
    files = sorted(ROOT.glob('Re*.csv'))
    if not files:
        parser.error('No Re*.csv files found beside polar.py')
    output = []
    for path in files:
        try:
            rows = sweep(path)
            if target is None:
                n, avg = window(rows)
                output.append(f"{path.name},{n},{avg['Ma']:.5f},{avg['Alpha']:.5f},{avg['Re']:.0f},"
                              f"{avg['CL']:.5f},{avg['CD']:.5f},{avg['CL']/avg['CD']:.4f}")
            else:
                first, last, alpha, cd = at_cl(rows, target)
                output.append(f'{path.name},{first},{last},{target},{alpha:.5f},{cd:.8f},{target/cd:.4f}')
        except (OSError, ValueError, csv.Error) as exc:
            parser.error(f'{path.name}: {exc}')
    if target is None:
        print('file,n,Ma,Alpha_deg,Re,CL,CD,mean_CL_over_mean_CD')
    else:
        print('file,row_1,row_2,CL,Alpha_deg,CD,CL_over_CD')
    print(*output, sep='\n')


if __name__ == '__main__':
    main()
