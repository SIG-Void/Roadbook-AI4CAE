"""Check the generated site, bilingual navigation and reproducible downloads."""
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree
from zipfile import ZipFile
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
        archives = {Path(a["href"]).name for a in home.select('.trace-downloads a[download]')}
        assert archives == {p.name for p in (OUT/'assets').rglob("*.zip")}
        directory = OUT/('zh' if lang=='zh' else '')/'research/benchmarks/index.html'
        order = [node['id'] for node in main[directory].select('article h2')[:4]]
        assert order == ['atlas','cadagentbench','foambench','constitutive']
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


if __name__ == '__main__':
    check()
    downloads()
