"""Check the generated site, bilingual navigation and reproducible downloads."""
from collections import Counter
from statistics import mean
from io import BytesIO
from runs import BATCH
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree
from zipfile import ZipFile
import io
import csv
import hashlib
import json
import subprocess
import sys
import tempfile

from bs4 import BeautifulSoup
from build import OUT, PAGES, LANGUAGES


def check():
    docs = {file: BeautifulSoup(file.read_text(), 'html.parser') for file in OUT.rglob('*.html')}
    main = {path: d for path, d in docs.items() if d.select_one('main#main')}
    assert len(main) == 2 * len(PAGES)
    ids = {}
    for path, doc in main.items():
        labels = [tag['id'] for tag in doc.select('[id]')]
        ids[path] = set(labels)
        assert len(labels) == len(ids[path]), (path, [v for v,n in Counter(labels).items() if n>1])
    external = set()
    missing = []
    for path, doc in docs.items():
        def target(url):
            address = urlsplit(url)
            if address.scheme or address.netloc:
                assert address.scheme in ('https', 'http', 'mailto'), (path, url)
                external.add(url)
                return
            assert not address.path.startswith('/'), (path, url)
            file = (path.parent/unquote(address.path)).resolve() if address.path else path
            if file.is_dir():
                file /= 'index.html'
            anchor = unquote(address.fragment)
            if (not file.is_relative_to(OUT) or not file.is_file() or
                (file in main and anchor and anchor not in ids[file])):
                missing.append((str(path.relative_to(OUT)), url))
            return file
        for node in doc.select('a[href],link[href],img[src],script[src],source[srcset]'):
            target(node.get('href') or node.get('src') or node['srcset'])
        if path not in main:
            continue
        assert len(doc.select('h1')) == 1
        assert len(doc.select('.rail a[aria-current=page]')) == 1
        assert doc.select_one('.locales a[aria-current=true]')['lang'] == doc.html['lang']
        other = target(doc.select_one('.locales a:not([aria-current])')['href'])
        for a,b in json.loads(doc.select_one('#site-language')['data-fragments']).items():
            assert a in ids[path] and b in ids[other], (path,a,b)
        lang = doc.body['data-locale']
        assert json.loads(doc.select_one('#search-index').string) == json.loads((OUT/f'search-{lang}.json').read_text())
        for table in doc.select('table'):
            n=len(table.select('thead th'))
            assert n and all(len(row.select('td'))==n for row in table.select('tbody tr')), path
        assert not doc.select('main a[href*=".md"]:not([href^="http"]):not(.hb-leaf a):not([download]):not([data-shortcut])'), path
        assert 'Roadbook AI4PCB' not in doc.get_text() and '/Users/' not in str(doc)
    for lang in LANGUAGES:
        home = main[OUT/('zh' if lang=='zh' else '')/'index.html']
        assert len(home.select('article h2')) == 3
        assert not home.select('.trace-downloads, .run-trace')
        assert len(home.select('.release table tbody tr')) == 2
        for report in [home, main[OUT/('zh' if lang=='zh' else '')/'research/benchmarks/runs/index.html']]:
            atlas, cad = report.select('.release tbody tr')
            assert [x.text for x in atlas.select('strong')] == ['42.0%', '40.4%']
            assert [x.text for x in cad.select('strong')] == ['73 / 100', '67 / 100']
            assert [x.text for x in atlas.select('td[data-label] small')] == ['均分' if lang=='zh' else 'Mean score']*2
            assert len(report.select('a[download][href$="cae-20261227.zip"]')) == 1
            for row, group in [(atlas,'atlas'),(cad,'cad')]:
                assert row.a['href'].endswith(f'?benchmark={group}#questions')
        archives = {Path(a["href"]).name for page in PAGES
                    for a in main[OUT/page.folder(lang)/'index.html'].select('article a[href$=".zip"]')}
        assert {p.name for p in (OUT/'assets').rglob("*.zip")} <= archives
        directory = OUT/('zh' if lang=='zh' else '')/'research/benchmarks/index.html'
        order = [node['id'] for node in main[directory].select('article h2')[:4]]
        assert order == ['atlas','cadagentbench','foambench','constitutive']
        for group in ('atlas', 'cad'):
            assert main[directory].select_one(f'article a[href$="runs/?benchmark={group}#questions"]'), group
        first_table = main[directory].select_one('article table')
        tasks = {a['href'][1:] for a in first_table.select('a[href^="#"]')} - set(order)
        assert len(tasks) == 13 and tasks <= ids[directory]
        search = json.loads((OUT/f'search-{lang}.json').read_text())
        for row in search:
            link = urlsplit(row['url'])
            assert not link.fragment or unquote(link.fragment) in ids[OUT/link.path/'index.html'], row
        links = {unquote(row['url']) for row in search}
        for page in PAGES:
            page_path = OUT/page.folder(lang)/'index.html'
            doc = main[page_path]
            for detail in doc.select("article details[id]:not(.inline-toc)"):
                assert page.folder(lang) + "/#" + detail["id"] in links, detail["id"]
            for group in doc.select('.field'):
                controls = group.select("input")
                assert len(controls) == len(group.select(".field-panel"))
                assert len(group.select("input[checked]")) == 1
                assert [el["id"] for el in controls] == [el["for"] for el in group.select("label")]
            if page.key == "data":
                profiles = doc.select('.dataset-profile')
                names = {el["data-name"] for el in profiles}
                assert len(names) == len(profiles)
                for select in doc.select(".pair-choice select"):
                    assert names == {opt["value"] for opt in select.select("option")}
                for pair in doc.select(".pairs button"):
                    assert {pair["data-left"], pair["data-right"]} <= names
                assert all(len(el.select("dd")) == 7 and el.select_one("dd:last-child a") for el in profiles)
            elif page.key == "guide":
                assert len(doc.select('#bar-view .sample-point')) == 12
                assert len(doc.select('#bar-view [data-file]')) == 4
                for source in doc.select('#bar-view details code'):
                    assert source.text == (OUT/'assets/examples/bar'/source['data-name']).read_text()
                assert len(doc.select('#bar-view details code')) == 4
            elif page.key == "screen":
                data = json.loads(doc.select_one('#shortlist script').string)
                assert len(data["labels"]) == 16
                assert len(doc.select('#prediction option')) == len(data["runs"]) == 50
                assert all(len(r["values"]) == 16 and len(r["neighbors"]) == 5 for r in data["runs"])
                assert data["runs"][0]["run"] == 472
                for method, rank in [('knn', 5), ('krr', 2)]:
                    assert sorted(data["runs"], key=lambda r: r[method])[rank-1]["run"] == 472
            elif page.key == "training":
                assert len(doc.select(".force-row:not(.force-head)")) == 24
            elif page.key == "papers":
                assert 8 <= len(doc.select(".paper-pick")) <= 10
            elif page.key == "runs":
                assert len(doc.select('.run-task')) == 105
                for task in doc.select('.run-task'):
                    original = (OUT/BATCH/task['id']/'instruction.md').read_text().strip()
                    body = task.select_one('.prompt pre').get_text().strip()
                    assert body and original.endswith(body) and not body.startswith('<!-- harbor-canary')
                rows = doc.select('.run-entry')
                assert len(rows) == 230
                for row in rows:
                    archive = (page_path.parent/row.select_one('a[download]')['href']).resolve()
                    preview = (page_path.parent/row.select_one('[data-preview]')['data-preview']).resolve()
                    assert preview.is_file() and preview.parent == OUT/BATCH
                    assert archive.with_suffix('.json') == preview
                    assert archive.stem.startswith(row.find_parent('details')['id']+'--')
            elif page.key == "benchmarks":
                assert len(doc.select(".run-trace[id]")) >= 4
    assert not missing, missing
    for page in PAGES:
        pair = [main[OUT/page.folder(lang)/'index.html'] for lang in LANGUAGES]
        assert len(set(tuple(h.name for h in doc.select('article h2,article h3')) for doc in pair)) == 1, page
        assert len(set(tuple(a['href'] for a in doc.select('article a[href^="http"]')) for doc in pair)) == 1, page
    for svg in (OUT/'assets').rglob('*.svg'):
        ElementTree.parse(svg)
    print(f'{len(main)} content pages, {len(docs)-len(main)} redirects and {len(external)} distinct external URLs. Internal links, sections and language pairs passed.')


def downloads():
    assets = OUT/'assets'
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        for package in assets.rglob('*.zip'):
            with ZipFile(package) as z:
                assert not z.testzip()
                for info in z.infolist():
                    assert (package.parent/info.filename).read_bytes() == z.read(info)
                z.extractall(folder)
        def run(*args):
            return subprocess.check_output([sys.executable, *args], cwd=folder, text=True)
        for name,script in [('tubes','fit'),('racing','balance'),('chn-t1','polar'),('wingbench','replay')]:
            assert run(f'{name}/{script}.py') == (folder/name/'results.csv').read_text()
        run('bar/solve.py')
        for name in ['bar.vtu', 'end.vtp']:
            assert (folder/'bar'/name).read_bytes() == (assets/'examples/bar'/name).read_bytes()
        fixed_cl = csv.DictReader(run('chn-t1/polar.py', '--cl', '0.50').splitlines())
        assert [(row['file'], row['row_1'], row['row_2'], row['CD']) for row in fixed_cl] == [
            ('Re65e5_Ma078.csv', '257', '258', '0.03071776'),
            ('Re65e5_Ma078R.csv', '256', '257', '0.03062968'),
            ('Re65e5_Ma085.csv', '267', '268', '0.05990135'),
        ]
        table = folder/'tubes/p366_48_all.csv'
        assert hashlib.sha256(table.read_bytes()).hexdigest()=='79ef175f6a62b248a13760a2043d4db10f3d33c519d604014984cf2b068a75b7'
        data=json.loads(run('crash-peak/solution/peak.py'))
        with table.open(newline='') as stream:
            for r in csv.DictReader(stream):
                if r['case'] in data:
                    assert abs(data[r['case']]['peak_kN']-float(r['PCF_raw_kN']))<1e-6
        original=json.dumps(data)
        data['cb_t2p0_v060']['peak_kN'] *= -1
        for body,expected in [(original,1), (json.dumps(data),0),('{}',0),('bad',0)]:
            (folder/'result.json').write_text(body)
            assert json.loads(run('crash-peak/tests/verify.py','result.json'))['score']==expected
    print('All example archives match their source. Reproduction and verifier tests passed.')


def check_wind_tunnel():
    """Compare the two fine mesh inputs and reproduce all ten rows in the guide example."""
    with ZipFile(OUT/BATCH/'atlas-meche-wind-tunnel-cfd--astra--r3.zip') as archive:
        def read(name):
            return archive.read('supplement/' + name).decode()
        for case, velocity in [('fine0', '(0 0 0)'), ('fine1', '(0 -0.1 0)')]:
            assert 'strip {type fixedValue; value uniform ' + velocity in read(case+'/0/U')
        profile = list(csv.DictReader(io.StringIO(read('Fine-profile.csv'))))
        reported = list(csv.DictReader(io.StringIO(read('Entrance-U.csv'))))
        assert len(profile) == 146 and len(reported) == 10
        for row in reported:
            y = float(row['y_mm'])
            lo, hi = next((a, b) for a, b in zip(profile, profile[1:]) if float(a['y_mm']) <= y <= float(b['y_mm']))
            fraction = (y-float(lo['y_mm'])) / (float(hi['y_mm'])-float(lo['y_mm']))
            for field, column in [('U_off_m_s','U_without_suction_m_s'), ('U_on_m_s','U_with_suction_m_s')]:
                value = float(lo[field]) + fraction*(float(hi[field])-float(lo[field]))
                assert abs(value-float(row[column])) < 5.01e-6, (row, column, value)


def release_checks():
    check_wind_tunnel()
    directory = OUT / BATCH
    def manifest(text):
        return {name: digest for digest, name in (line.split('  ', 1) for line in text.splitlines())}
    def sha(data):
        return hashlib.sha256(data).hexdigest()
    sums = manifest((directory/'SHA256SUMS.txt').read_text())
    assert len(sums) == 233 and set(sums) == {p.name for p in directory.glob('*.zip')}
    steps = criteria = reviews = 0
    pairs = {}
    members = set()
    for name, count in [('atlas.zip', 30), ('cadagentbench.zip', 200)]:
        assert sha((directory/name).read_bytes()) == sums[name]
        with ZipFile(directory/name) as batch:
            assert len(batch.infolist()) == count
            for member in batch.namelist():
                assert member not in members and Path(member).name == member
                members.add(member)
                data = batch.read(member)
                assert sha(data) == sums[member] and data == (directory/member).read_bytes()
                with ZipFile(BytesIO(data)) as z:
                    expected = manifest(z.read('SHA256SUMS').decode())
                    assert len(z.infolist()) == len(expected) + 1
                    for path, digest in expected.items():
                        assert not Path(path).is_absolute() and '..' not in Path(path).parts
                        assert sha(z.read(path)) == digest, (member, path)
                    score = json.loads(z.read('score.json'))
                    trace = json.loads(z.read('trajectory.json'))
                    for field in ('task', 'model', 'round', 'dataset_revision', 'date_utc_plus_8',
                                  'reasoning_effort', 'retry_index', 'harbor_version', 'codex_version'):
                        assert trace[field] == score[field], (member, field)
                    preview = json.loads((directory/member).with_suffix('.json').read_text())
                    assert preview == dict(score=score, steps=trace['steps'])
                    numbers = [s['step_id'] for s in trace['steps']]
                    assert numbers == sorted(set(numbers))
                    assert all(set(s) <= {'step_id', 'tool_calls', 'observation', 'evidence'} for s in trace['steps'])
                    steps += len(numbers)
                    if name == 'atlas.zip':
                        assert 'report.pdf' in expected and score['dataset_revision'] == 'v1.0.0'
                        criteria += len(score['criteria'])
                        total = sum(c['points'] for c in score['criteria'])
                        assert total == score['raw_score'] and round(total / score['maximum_score'], 4) == score['reward']
                    else:
                        assert {'verify.py','submission.py','checks.json'} <= set(expected)
                        reviews += int(score['official_score'] is None)
                        pairs.setdefault(score['task'], {})[score['model']] = score
    bundle = directory/'cae-20261227.zip'
    assert sha(bundle.read_bytes()) == sums[bundle.name]
    with ZipFile(bundle) as z:
        assert z.read('scores.csv') == (directory/'scores.csv').read_bytes()
        rows = list(csv.DictReader(io.StringIO(z.read('scores.csv').decode('utf-8-sig'))))
        assert len(rows) == 230 and len({r['task'] for r in rows}) == 105
        for model, expected in [('gpt-6.2-sol','42.0%'), ('gpt-6.3-astra','40.4%')]:
            trials = [float(r['score']) for r in rows if r['task'].startswith('atlas-') and r['model']==model]
            assert len(trials)==15 and f'{mean(trials):.1%}' == expected
        assert len(z.namelist()) == 337
        for r in rows:
            assert z.read(r['instruction']) == (directory/r['task']/'instruction.md').read_bytes()
            assert sha(z.read(r['submission'])) == sums[Path(r['submission']).name]
    assert (len(members), steps, criteria, reviews) == (230, 41540, 1044, 77)
    def passed(s):
        return s.get('recomputed_feasible', s['feasible'])
    def stats(rows):
        joint = [(s, a) for s, a in rows if passed(s) and passed(a)]
        return (len(rows), sum(passed(s) for s,a in rows), sum(passed(a) for s,a in rows),
                len(joint), sum(a['mass_g'] < s['mass_g'] for s,a in joint))
    rows = [(v['gpt-6.2-sol'], v['gpt-6.3-astra']) for v in pairs.values()]
    assert stats(rows) == (100, 73, 67, 57, 56)
    assert stats([(s,a) for s,a in rows if s['reasoning_effort'] == a['reasoning_effort']]) == (97, 73, 66, 57, 56)
    print('230 individual ZIPs, two batches, previews, rubric sums and paired design results passed.')


if __name__ == '__main__':
    check()
    downloads()
    release_checks()
