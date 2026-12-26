"""Compare wheel-region and vehicle drag in DrivAerRim using Python 3.

Xia et al., 2026. Source table (CC BY-NC 4.0):
https://huggingface.co/datasets/BeyondXia1212/DrivAerRim/resolve/5785345d66b63409df6057cf94635a2a5f129b2a/NumData/Force_Coefficients_Combined.csv
WheelTotal definition:
https://github.com/Beyond0619/DrivAerRim/blob/2fa74d5246bfdc3bd141e729dff23d9b07150b97/Codes/plot_rim_aero_analysis.py#L308-L318

The ranking experiment and choice of cutoffs are Roadbook calculations.
"""
import argparse
import csv
from decimal import Decimal
from itertools import groupby
import json
from pathlib import Path

COMPONENTS = 'Cd_FL Cd_RL Cd_wh_FL Cd_wh_RL Cd_ws_FL Cd_ws_RL'.split()


def load(path):
    wheels, vehicle = {}, {}
    with path.open(encoding='utf-8-sig', newline='') as stream:
        for row in csv.DictReader(stream):
            rim = int(row['Rim'])
            if rim in wheels:
                raise ValueError(f'Duplicate rim {rim}')
            wheels[rim] = 2 * sum(Decimal(row[key]) for key in COMPONENTS)
            vehicle[rim] = Decimal(row['Cd'])
    if set(vehicle) != set(range(1, 905)):
        raise ValueError('Expected rim identifiers 1 to 904.')
    return wheels, vehicle


def shortlist(values, rank):
    cutoff = sorted(values.values())[rank - 1]
    return cutoff, {k for k, v in values.items() if v <= cutoff}


def curve(wheels, target):
    """Cumulative selections and hits after including each tied group."""
    selected = set()
    for _, group in groupby(sorted(wheels, key=wheels.get), key=wheels.get):
        selected.update(group)
        yield len(selected), len(selected & target)


def main():
    parser = argparse.ArgumentParser(description='Rank DrivAerRim designs by drag.')
    parser.add_argument('file', type=Path, nargs='?', default=Path('Force_Coefficients_Combined.csv'))
    parser.add_argument('--rank', type=int, default=90, help='Wheel-region rank, including ties')
    parser.add_argument('--target', type=int, default=90, help='Vehicle rank, including ties')
    parser.add_argument('--curve', action='store_true', help='Output the full selection curve as JSON')
    args = parser.parse_args()
    if not (1 <= args.rank <= 904 and 1 <= args.target <= 904):
        parser.error('Use ranks between 1 and 904.')
    wheels, vehicle = load(args.file)
    local_cut, selected = shortlist(wheels, args.rank)
    full_cut, target = shortlist(vehicle, args.target)
    if args.curve:
        print(json.dumps(list(curve(wheels, target)), separators=(',', ':')))
        return
    print(f'Wheel region <= {local_cut:.4f}: {len(selected)}')
    print(f'Vehicle <= {full_cut:.4f}: {len(target)}')
    print(f'Retained: {len(selected & target)}   Missed: {len(target - selected)}')
    for i in sorted({min(wheels, key=wheels.get), min(vehicle, key=vehicle.get)}):
        local_rank = 1 + sum(v < wheels[i] for v in wheels.values())
        full_rank = 1 + sum(v < vehicle[i] for v in vehicle.values())
        print(f'Rim{i:04}: wheel region {wheels[i]:.4f} (#{local_rank}), vehicle {vehicle[i]:.4f} (#{full_rank})')


if __name__ == '__main__':
    main()
