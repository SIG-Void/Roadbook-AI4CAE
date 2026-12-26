"""Compare straight-line aerodynamic balance using published whole-car results."""
import csv
from pathlib import Path

with Path(__file__).with_name('cars.csv').open(newline='') as f:
    rows = list(csv.DictReader(f))

print('car,CLA_over_CDA,front_pct,rear_pct,front_CLA,rear_CLA')
for row in rows:
    lift, drag, front = [float(row[k]) for k in ('CLA', 'CDA', 'front_fraction')]
    assert 0 <= front <= 1 and drag > 0
    print(f"{row['car']},{lift/drag:.4f},{front*100:.1f},{(1-front)*100:.1f},"
          f"{lift*front:.4f},{lift*(1-front):.4f}")
