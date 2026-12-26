"""Check a JSON submission against independent reference values."""
import json
import math
import sys
from pathlib import Path

TARGETS = {'cb_t2p0_v060': (236.0701014, 0.2000281), 'cb_t2p5_v060': (298.3159729, 0.1000205)}


def evaluate(file):
    try:
        if file.is_symlink() or not file.is_file() or file.stat().st_size > 16384:
            return {'score': 0, 'reason': 'missing or invalid output'}
        data = json.loads(file.read_text(encoding='utf-8'))
        checks = {}
        for case, (peak, time) in TARGETS.items():
            for field, target, tolerance in [('peak_kN', peak, 0.01), ('end_ms', time, 0.0001)]:
                value = data[case][field]
                checks[case + '.' + field] = (type(value) in (float, int) and math.isfinite(value)
                                             and abs(value - target) <= tolerance)
        return {'score': int(all(checks.values())), 'checks': checks}
    except (OSError, ValueError, OverflowError, KeyError, TypeError, RecursionError):
        return {'score': 0, 'reason': 'malformed submission'}


if __name__ == '__main__':
    if len(sys.argv) > 1:
        print(json.dumps(evaluate(Path(sys.argv[1])), indent=2))
    else:
        logs = Path('/logs/verifier')
        logs.mkdir(parents=True, exist_ok=True)
        result = evaluate(Path('/app/output/peaks.json'))
        (logs / 'checks.json').write_text(json.dumps(result, indent=2) + '\n')
        (logs / 'reward.txt').write_text(str(result['score']) + '\n')
