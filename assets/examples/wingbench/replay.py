"""Check the three-condition score of each WingBench A065 online query."""
import csv
from collections import defaultdict
from math import isclose
from pathlib import Path
from statistics import geometric_mean
import sys


def read(name):
    with Path(__file__).with_name(name + '.csv').open(newline='') as f:
        return list(csv.DictReader(f))


def replay():
    wings = {r['wing']: r for r in read('wings')}
    conditions = defaultdict(list)
    for c in read('cfd_conditions'):
        conditions[c['evaluation']].append(c)
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow(('query', 'evaluation', 'sweep_deg', 'aspect_ratio', 'score', 'best_so_far', 'reason'))
    best = 0.0
    for row in sorted(read('evaluations'), key=lambda r: int(r['query'])):
        key = row['evaluation']
        wing = wings[row['wing']]
        valid = [c for c in conditions[key] if c['outcome'] == 'valid']
        score = ''
        if row['delivered'] == 'True':
            if sorted(float(c['mach']) for c in valid) != [0.7853, 0.8195, 0.853]:
                raise ValueError('Missing Mach condition for ' + key)
            value = geometric_mean(float(c['cl']) / float(c['cd']) for c in valid)
            if not isclose(value, float(row['ld']), rel_tol=1e-9):
                raise ValueError('Score mismatch for ' + key)
            best = max(best, value)
            score = f'{value:.4f}'
        writer.writerow((row['query'], key, f"{float(wing['x00']):.3f}", f"{float(wing['x03']):.3f}",
                         score, f'{best:.4f}', row['reasons']))


if __name__ == '__main__':
    replay()
