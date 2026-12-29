"""Build public downloads and the step reader from the same release ZIPs."""
from collections import Counter
from pathlib import Path
from zipfile import ZipFile, ZipInfo
import csv
import hashlib
from statistics import mean
import json
import re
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
    rows = []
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
        rows.append(dict(benchmark=score['benchmark'], task=task, task_type=tasks[task]['group'],
                         model=model, round=attempt, date_utc_plus_8=score['date_utc_plus_8'],
                         reasoning_effort=score['reasoning_effort'], retry_index=score['retry_index'],
                         dataset_revision=score['dataset_revision'], harbor_version=score['harbor_version'],
                         codex_version=score['codex_version'], judge=score.get('judge', ''),
                         score=value, score_source='rubric' if atlas else ('recomputed' if recalc else 'official'),
                         passed='' if atlas else score['recomputed_feasible' if recalc else 'feasible'],
                         mass_g=score.get('mass_g', ''), diagnostic_score=score.get('diagnostic_score', ''),
                         instruction=f'{task}/instruction.md', submission=f'{task}/{path.name}',
                         source=tasks[task]['source']))
        preview = path.with_suffix('.json')
        preview.write_text(json.dumps(dict(score=score, steps=tr['steps']), ensure_ascii=False, separators=(',',':'), allow_nan=False))
        names[task].append(dict(**file_info(path), preview=preview.name, model=label, attempt=attempt,
                                effort=score['reasoning_effort'], date=score['date_utc_plus_8'], retry=score['retry_index'],
                                count=len(tr['steps']), recalc=recalc, score=value, extras=extras,
                                passed=None if atlas else score['recomputed_feasible' if recalc else 'feasible'],
                                points=f"{score['raw_score']:g} / {score['maximum_score']:g}" if atlas else ''))
    for task, facts in tasks.items():
        runs = names[task]
        rounds = 3 if task.startswith('atlas-') else 1
        assert Counter(r['model'] for r in runs) == {'GPT-6.2 Sol':rounds, 'GPT-6.3 Astra':rounds}
        assert {r['attempt'] for r in runs} == set(range(1, rounds+1))
        prompt = directory/task/'instruction.md'
        prompt.parent.mkdir(exist_ok=True)
        shutil.copyfile(root/'content/instructions'/f'{task}.md', prompt)
        # Keep the full original file in both downloads. The comment is not task prose.
        facts['instruction'] = re.sub(r'^<!-- harbor-canary GUID [0-9a-f-]+ -->\s*', '', prompt.read_text())
        facts['runs'] = sorted(runs, key=lambda r:(r['attempt'],r['model']))
        facts['results'] = []
        for model in ('GPT-6.2 Sol', 'GPT-6.3 Astra'):
            trials = [r for r in runs if r['model']==model]
            facts['results'].append(dict(score=mean(r['score'] for r in trials),
                                           passed=trials[0]['passed'], recalc=trials[0]['recalc']))
    groups = []
    for group, paths in batches.items():
        target = directory/(group+'.zip')
        with ZipFile(target, 'w') as archive:
            for path in paths:
                # Each batch member is identical to the individual download.
                entry = ZipInfo(path.name, (2026, 12, 27, 0, 0, 0))
                entry.external_attr = 0o100644 << 16
                archive.writestr(entry, path.read_bytes())
        subset = [v for k,v in tasks.items() if k.startswith('atlas-') == (group == 'atlas')]
        scores = []
        for i in range(2):
            if group == 'atlas':
                scores.append(f"{mean(t['results'][i]['score'] for t in subset):.1%}")
            else:
                scores.append(f"{sum(t['results'][i]['passed'] for t in subset)} / {len(subset)}")
        groups.append(dict(**file_info(target), name='ATLAS Mechanical Engineering' if group == 'atlas' else 'CADAgentBench',
                           count=len(paths), scores=scores, tasks=len(subset), key=group))
    # Keep the two existing benchmark URLs and checksums stable. The combined
    # archive pairs the original prompt with each set of public submissions.
    table = directory/'scores.csv'
    with table.open('w', encoding='utf-8-sig', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    combined = directory/'cae-20261227.zip'
    with ZipFile(combined, 'w') as archive:
        def add(name, data):
            entry = ZipInfo(name, (2026, 12, 27, 0, 0, 0))
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data)
        add('README.txt', (root/'content/release.txt').read_bytes())
        add('scores.csv', table.read_bytes())
        for task, t in tasks.items():
            add(f'{task}/instruction.md', (directory/task/'instruction.md').read_bytes())
            for r in t['runs']:
                add(task+'/'+r['file'], (directory/r['file']).read_bytes())
    checks = [f"{file_info(p)['sha']}  {p.name}\n" for p in sorted(directory.glob('*.zip'))]
    (directory/'SHA256SUMS.txt').write_text(''.join(checks))
    return dict(tasks=tasks, groups=groups, combined=file_info(combined), path=BATCH.as_posix())
