"""Recover compression force from successive impulse readings."""
from pathlib import Path
import csv
import json
import sys


def curve(path):
    with path.open() as stream:
        pairs = [(float(r['time_s']), float(r['impulse_z_Ns'])) for r in csv.DictReader(stream)]
    for (t0, j0), (t1, j1) in zip(pairs, pairs[1:]):
        if t1 <= t0:
            raise ValueError('Expected increasing sample times')
        yield t1 * 1000, -(j1 - j0) / (t1 - t0) / 1000


def solve(folder):
    result = {}
    for path in sorted(folder.glob('cb_*.csv')):
        time, peak = max(curve(path), key=lambda pair: pair[1])
        result[path.stem] = {'peak_kN': peak, 'end_ms': time}
    return result


if __name__ == '__main__':
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / 'environment/input'
    print(json.dumps(solve(folder), indent=2))
