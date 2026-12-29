"""Build public downloads and the step reader from the same release ZIPs."""
from collections import Counter
from pathlib import Path
from zipfile import ZipFile, ZipInfo
import hashlib
import json
import shutil


BATCH = Path('downloads/20261227')


def file_info(path):
    size = path.stat().st_size
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    display = f'{size / 1_000_000:.2f} MB' if size >= 1_000_000 else f'{size / 1000:.1f} kB'
    return dict(file=path.name, size=size, display=display, sha=digest)


def build_runs(root, out):
    tasks = json.loads((root/'content/run-tasks.json').read_text())
    directory = out/BATCH
    if directory.exists():
        shutil.rmtree(directory)
    shutil.copytree(root/BATCH, directory)
    names = {t: [] for t in tasks}
    batches = {'atlas': [], 'cadagentbench': []}
    for path in sorted(directory.glob('*.zip')):
        with ZipFile(path) as z:
            score = json.loads(z.read('score.json'))
            tr = json.loads(z.read('trajectory.json'))
            extras = any(n.startswith('supplement/') for n in z.namelist())
        task, model, attempt = score['task'], score['model'], score['round']
        assert all(score[k] == tr[k] for k in ('task', 'model', 'round', 'dataset_revision'))
        assert path.stem == f"{task}--{model.split('-')[-1]}--r{attempt}"
        atlas = task.startswith('atlas-meche-')
        source = 'atlas' if atlas else 'cadagentbench'
        batches[source].append(path)
        label = {'gpt-6.2-sol':'GPT-6.2 Sol', 'gpt-6.3-astra':'GPT-6.3 Astra'}[model]
        recalc = 'recomputed_score' in score
        value = score['reward'] if atlas else score['recomputed_score' if recalc else 'official_score']
        preview = path.with_suffix('.json')
        preview.write_text(json.dumps(dict(score=score, steps=tr['steps']), ensure_ascii=False, separators=(',',':'), allow_nan=False))
        names[task].append(dict(**file_info(path), preview=preview.name, model=label, attempt=attempt,
                                effort=score['reasoning_effort'], date=score['date_utc_plus_8'], retry=score['retry_index'],
                                count=len(tr['steps']), recalc=recalc, score=f'{value:.4f}', extras=extras,
                                passed=None if atlas else score['recomputed_feasible' if recalc else 'feasible'],
                                points=f"{score['raw_score']:g} / {score['maximum_score']:g}" if atlas else ''))
    for task, facts in tasks.items():
        runs = names[task]
        rounds = 3 if task.startswith('atlas-') else 1
        assert Counter(r['model'] for r in runs) == {'GPT-6.2 Sol':rounds, 'GPT-6.3 Astra':rounds}
        assert {r['attempt'] for r in runs} == set(range(1, rounds+1))
        facts['runs'] = sorted(runs, key=lambda r:(r['attempt'],r['model']))
    groups = []
    for group, paths in batches.items():
        target = directory/(group+'.zip')
        with ZipFile(target, 'w') as archive:
            for path in paths:
                # Each batch member is identical to the individual download.
                entry = ZipInfo(path.name, (2026, 12, 27, 0, 0, 0))
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, path.read_bytes())
        groups.append(dict(**file_info(target), name='ATLAS' if group == 'atlas' else 'CADAgentBench', count=len(paths)))
    checks = [f"{file_info(p)['sha']}  {p.name}\n" for p in sorted(directory.glob('*.zip'))]
    (directory/'SHA256SUMS.txt').write_text(''.join(checks))
    return dict(tasks=tasks, groups=groups, path=BATCH.as_posix())
