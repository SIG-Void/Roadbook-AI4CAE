"""Read three CHN-T1 wind tunnel sweeps. Each row is a sample in one run."""
import csv
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent


def sweep(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return [{k: float(r[k]) for k in ('Ma','Re','Alpha','CL','CD')} for r in csv.DictReader(stream)]


def window(rows, angle=2.0, half_width=0.1):
    selected = [r for r in rows if angle-half_width <= r['Alpha'] <= angle+half_width]
    if not selected:
        raise ValueError('Empty angle window')
    return len(selected), {k: mean(r[k] for r in selected) for k in selected[0]}


if __name__ == '__main__':
    print('file,n,Ma,Alpha_deg,Re,CL,CD,mean_CL_over_mean_CD')
    for f in sorted(ROOT.glob('Re*.csv')):
        n, avg = window(sweep(f))
        print(f"{f.name},{n},{avg['Ma']:.5f},{avg['Alpha']:.5f},{avg['Re']:.0f},"
              f"{avg['CL']:.5f},{avg['CD']:.5f},{avg['CL']/avg['CD']:.4f}")
