"""Build the bilingual static site. All site links work under any Pages subpath."""
import hashlib
import json
import os
import posixpath
import runpy
import re
import shutil
import subprocess
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from itertools import groupby
from operator import attrgetter
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

import mistune
from bs4 import BeautifulSoup
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape

from harbor_example import load_example
from lessons import read_bar, read_screen
from runs import build_runs


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
LANGUAGES = ("zh", "en")
MARKDOWN = mistune.create_markdown(escape=False, plugins=["table"])
ENV = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape(["html"]),
                  undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)


@dataclass(frozen=True)
class Page:
    key: str
    route: str
    group: str
    zh: str
    en: str
    nav_zh: str = ""
    nav_en: str = ""
    subsection: tuple = ()

    def nav_title(self, lang):
        return (self.nav_zh if lang == "zh" else self.nav_en) or self.title(lang)

    def title(self, lang):
        return self.zh if lang == "zh" else self.en

    def folder(self, lang):
        return "/".join(part for part in ("zh" if lang == "zh" else "", self.route) if part)


DATASETS = ("数据集", "Datasets")
STUDIES = ("工程专题", "Engineering studies")
# Preserve the URLs and fragments of pages that now share a chapter.
MOVED = {
    "workflow": ("workflow", "guide", ""),
    "tools": ("design/tools", "guide", "tools"),
    "design-review": ("design/review", "guide", "review"),
    "race": ("blog/aero-balance", "guide", "race"),
    "limits": ("blog/extrapolation", "crush", "limits"),
    "rims": ("blog/rim-drag", "screen", "rims"),
}
# External links can still contain the original, automatically generated headings.
FORMER_HEADINGS = {
    "home": {
        "downloads": "ai-cae-评测精选 selected-ai-cae-benchmarks",
        "research": "ai-cae-论文精选 selected-ai-cae-papers",
        "quick-links": "on-this-page 从哪里开始 where-to-start 阅读路线 reading-paths 工程博客 engineering-blog "
                       "怎样验证一个结构预测 how-do-you-validate-a-structural-prediction 车身外形改在哪里 where-should-the-body-shape-change "
                       "汽车气动-风阻筛选 aerodynamics-drag-screening 汽车结构-吸能盒压溃 structures-crash-box "
                       "空气动力学-机翼与赛车 aerodynamics-aircraft-and-race-cars 结构力学-铝杆拉伸 structures-bar-in-tension",
    },
    "about": {"wechat-group": "联系方式 contact", "collaborate": "补充一份资料 suggest-a-resource"},
    "blog": {"structures": "汽车结构", "fluids": "汽车与飞机气动 vehicle-and-aircraft-aerodynamics"},
    "runs": {"questions": "run-task"},
    "models": {
        "wings": "二维翼型与三维机翼 airfoil-sections-and-3d-wings",
        "vehicle": "汽车外气动的预测模型 models-for-vehicle-aerodynamics",
        "impact": "碰撞预测的预训练权重 pretrained-weights-for-crash-simulation",
        "availability": "结构求解代码与模型预览 structural-analysis-code-and-model-previews",
        "openai-astra": "通用模型怎样使用仿真软件 how-do-general-purpose-models-use-simulation-software",
    },
}
PAGES = [
    Page("home", "", "Overview", "Roadbook AI4CAE", "Roadbook AI4CAE"),
    Page("guide", "guide", "Overview", "CAE 仿真流程与工程文件", "CAE workflows and simulation files", "仿真流程与文件", "Workflow and files"),
    Page("papers", "research/papers", "AI Model", "论文精选", "Selected papers"),
    Page("benchmarks", "research/benchmarks", "AI Model", "CAE 评测基准与代表题", "CAE benchmarks and sample tasks", "评测基准与代表题", "Benchmarks and tasks"),
    Page("runs", "research/benchmarks/runs", "AI Model", "CAE 评测成绩、操作轨迹和模型答卷", "CAE benchmark scores, traces and submissions", "评测轨迹与答卷下载", "Traces and submissions"),
    Page("data", "research/datasets", "AI Model", "仿真与试验数据集及获取条件", "Simulation and test datasets and how to access them", "仿真与试验数据集", "Simulation and test data", subsection=DATASETS),
    Page("data-procurement", "research/datasets/procurement", "AI Model", "筛选仿真样本，划分训练集和测试集", "Select simulation samples and split training and test data", "划分训练集和测试集", "Split training and test data", subsection=DATASETS),
    Page("models", "research/models", "AI Model", "仿真模型与权重下载", "Simulation models and weights", "模型权重下载", "Model weights"),
    Page("agents", "research/agents", "AI Model", "仿真智能体与插件", "Simulation agents and plugins"),
    Page("training", "research/training", "AI Model", "训练模型预测方管压溃时的峰值力", "Train a model to predict peak force during tube crushing", "训练模型预测方管压溃力", "Predict tube crush force"),
    Page("harbor", "research/harbor-examples", "AI Model", "用 Harbor 给方管压溃力计算题评分", "Score a tube crushing task with Harbor", "用 Harbor 给仿真题评分", "Score a task with Harbor"),
    Page("cases", "design/cases", "CAE", "中国汽车与航空航天工业案例", "Automotive and aerospace engineering in China", "中国工业案例", "Industry in China"),
    Page("blog", "blog", "Field Notes", "工程博客", "Engineering blog"),
    Page("crush", "blog/crash-box", "Field Notes", "吸能盒压溃力的计算与预测", "Calculating and predicting crush forces", "吸能盒压溃力分析", "Crash box forces", subsection=STUDIES),
    Page("wing", "blog/wing", "Field Notes", "从翼型气动到机翼结构", "From airfoil flow to wing structure", "机翼气动与结构", "Wing aerodynamics", subsection=STUDIES),
    Page("mazda", "blog/mazda-openai", "Field Notes", "马自达与 OpenAI 的碰撞和气动仿真", "Crash and aerodynamic simulations at Mazda with OpenAI", "马自达与 OpenAI", "Mazda and OpenAI", subsection=STUDIES),
    Page("screen", "blog/drag-screening", "Field Notes", "车身与轮辋的风阻预测和筛选", "Screening car bodies and wheel rims for drag", "车身与轮辋风阻筛选", "Body and rim drag", subsection=STUDIES),
    Page("about", "about", "Community", "加入 AI × CAE 微信群与贡献资料", "Join the AI × CAE WeChat group and contribute", "加入微信群与贡献资料", "WeChat and contributions"),
]
BY_KEY = {page.key: page for page in PAGES}
CATALOG = {"papers", "benchmarks", "data", "models", "agents"}
DESCRIPTIONS = {
    "home": ("面向中国汽车与航空航天工业的结构力学与流体力学仿真。查找 AI 论文、评测、数据和可复算的工程案例。", "AI for structural mechanics and fluid dynamics in automotive and aerospace engineering. Explore research, benchmarks, datasets and reproducible examples from China and abroad."),
    "about": ("在微信群里与工程师和研究人员交流仿真数据、模型和评测。", "Join the WeChat group to discuss simulation datasets, models and benchmarks with researchers and engineers."),
}


def relative(source, target):
    return posixpath.relpath(target or ".", source or ".")


def page_link(page, lang, source):
    path = relative(source, page.folder(lang))
    return "./" if path == "." else path + "/"


def slug(text):
    return re.sub(r"[^\w\-]+", "-", text.casefold()).strip("-") or "section"


def add_comparison(doc, lang):
    facts = json.loads((ROOT / "content/datasets.json").read_text())
    template = ENV.get_template("datasets.html")
    groups = []
    for heading in doc.select("h2:not(#compare)"):
        items = []
        for li in heading.find_next_sibling("ul").select("li"):
            record = {k: v[lang] if isinstance(v, dict) else v
                      for k, v in facts.pop(li.a["href"]).items()}
            record.setdefault("timing", "")
            record["code"] = hashlib.sha256(li.a["href"].encode()).hexdigest()[:10]
            items.append(record)
            card = template.render(zh=lang == "zh", record=record)
            li.append(BeautifulSoup(card, "html.parser"))
        groups.append((heading.get_text(strip=True), items))
    if facts:
        raise ValueError(f"Unmatched dataset records: {list(facts)}")
    controls = template.render(zh=lang == "zh", groups=groups)
    doc.find(id="compare").insert_after(BeautifulSoup(controls, "html.parser"))


def tube_predictions():
    # Use exactly the model and split shipped in the downloadable experiment.
    experiment = runpy.run_path(str(ROOT / "assets/examples/tubes/fit.py"))
    split = experiment["split"]
    rows = list(experiment["load"]())
    predict = experiment["fit"]([(t, v, y) for t, v, y, _ in rows if split(t, v) == "train"])["wall+speed"]
    return {key: sorted((t, int(v), predict(t, v), y) for t, v, y, _ in rows if split(t, v) == key)
            for key in ("speed", "thickness", "interpolation")}


def read_page(page, lang, figure_versions, runs):
    source = ROOT / "content" / lang / (page.key + ".md")
    doc = BeautifulSoup(MARKDOWN(source.read_text()), "html.parser")
    if doc.h1:
        doc.h1.decompose()
    for node in doc.select("a[href], img[src]"):
        attr = "href" if node.name == "a" else "src"
        link = urlsplit(node[attr])
        if not link.scheme and link.path.startswith(("../../assets/","../../downloads/")):
            node[attr] = relative(page.folder(lang), link.path[6:]) + ("#" + link.fragment if link.fragment else "")
    for a in doc.select("a[href]"):
        link = urlsplit(a["href"])
        if link.scheme or not link.path.endswith(".md"):
            continue
        target = BY_KEY[Path(link.path).stem]
        other = "zh" if link.path.startswith("../zh/") else lang
        a["href"] = urlunsplit(("", "", page_link(target, other, page.folder(lang)), link.query, link.fragment))

    for slot in doc.select("[data-figure]"):
        key = slot["data-figure"]
        def figure(name):
            return relative(page.folder(lang), "assets/figures/" + name) + "?v=" + figure_versions[name]
        if key == "predictions":
            html = ENV.get_template("predictions.html").render(zh=lang == "zh", results=tube_predictions())
        else:
            # max(x) - min(x) over the 9,314 deformed nodes, run 54, in mm.
            html = ENV.get_template("fields.html").render(key=key, zh=lang == "zh", figure=figure,
                        lengths=["1,439.7", "1,279.2", "1,082.2", "900.0", "681.5"])
        slot.replace_with(BeautifulSoup(html, "html.parser"))

    for image in doc.select("p > img:only-child"):
        caption = image.attrs.pop("title", "")
        figure = image.parent
        figure.name = "figure"
        figure["class"] = "article-figure"
        full = doc.new_tag("a", href=image["src"], target="_blank", rel="noopener")
        image.wrap(full)
        image["loading"] = "lazy"
        if caption:
            legend = doc.new_tag("figcaption")
            legend.string = caption
            editable = Path(image["src"]).name.replace("-" + lang + ".svg", ".drawio")
            if (ROOT / "assets/figures" / editable).is_file():
                editor_link = doc.new_tag("a", href=relative(page.folder(lang), "assets/figures/" + editable),
                                          download=editable)
                editor_link.string = "下载可编辑图" if lang == "zh" else "Download editable figure"
                legend.append(" · ")
                legend.append(editor_link)
            figure.append(legend)
        for node in figure.select("a[href], img[src]"):
            attr = "href" if node.name == "a" else "src"
            digest = figure_versions.get(Path(node[attr]).name)
            if digest:
                node[attr] += "?v=" + digest
        illustration = Path(urlsplit(image["src"]).path)
        if illustration.suffix == ".svg" and illustration.name in figure_versions:
            image.wrap(doc.new_tag("picture"))
            image.insert_before(doc.new_tag("source", media="(prefers-reduced-motion: reduce)",
                                            srcset=image["src"] + "#still"))
    for table in doc.select("table"):
        labels = [th.get_text(strip=True) for th in table.select("thead th")]
        for row in table.select("tbody tr"):
            for cell, label in zip(row.select("td"), labels):
                cell["data-label"] = label
    headings, entries, used = [], [], Counter()
    resource_sources = {}
    for node in doc.select("h2,h3,li"):
        title = node.get_text(" ", strip=True)
        heading = node.name.startswith("h")
        a = node.find("a")
        if not heading and not (page.key in CATALOG and a):
            continue
        name = title if heading else a.get_text(" ", strip=True)
        base = node.get("id") or slug(name)
        used[base] += 1
        anchor = base if used[base] == 1 else f"{base}-{used[base]}"
        node["id"] = anchor
        if heading:
            headings.append({"text": title, "id": anchor, "level": node.name})
        else:
            resource_sources[anchor] = a["href"]
            entry = {"label": name, "text": title, "anchor": anchor}
            if page.key == "papers":
                entry["paper_title"] = a.get("title", "")
                location = urlsplit(a["href"])
                if location.hostname == "arxiv.org" and location.path.startswith("/abs/"):
                    entry["identifier"] = "arXiv:" + location.path.removeprefix("/abs/")
            entries.append(entry)

    intro = DESCRIPTIONS.get(page.key)
    description = intro[LANGUAGES.index(lang)] if intro else ""
    intro_html = ""
    if not description and doc.find("p"):
        description = doc.p.get_text(" ", strip=True)
        if doc.find(["h2", "p"]) == doc.p:
            intro_html = doc.p.decode_contents()
            doc.p.decompose()
    search = list(entries)
    if page.key == "benchmarks":
        for row in doc.find(id="foambench").find_next("table").select("tbody tr"):
            task = row.td.a.get_text(strip=True)
            row["id"] = task.casefold().replace("_","-")
            search.append({"label": task, "text": row.get_text(" ", strip=True), "anchor": row["id"]})
    for detail in doc.select("details[id]"):
        search.append({"label": detail.summary.get_text(" ", strip=True),
                       "text": " ".join(p.get_text(" ", strip=True) for p in detail.select("p")),
                       "anchor": detail["id"]})
    for h in doc.select("h2,h3"):
        chunks = []
        for sibling in h.next_siblings:
            if sibling.name in ("h2", "h3"):
                break
            if sibling.name == "details" and sibling.has_attr("id"):
                continue
            if sibling.name and (page.key not in CATALOG or sibling.name != "ul"):
                chunks.append(sibling.get_text(" ", strip=True))
        entry = {"label": h.get_text(strip=True), "text": " ".join(chunks), "anchor": h["id"]}
        if page.key == "about" and h["id"] == "wechat-group":
            entry["identifier"] = "入群 微信群 进群" if lang == "zh" else "WeChat"
        if page.key == "benchmarks":
            entry["identifier"] = h["id"] if h.name == "h3" else entry["label"].split(" · ")[0]
        search.append(entry)
    search.append({"label": page.title(lang), "text": description, "anchor": ""})
    count = sum(h["level"] == "h2" for h in headings) if page.key == "benchmarks" else len(entries)
    if page.key == "data":
        add_comparison(doc, lang)
        for profile in doc.select(".dataset-profile"):
            profile["id"] = "sample-" + profile["data-code"]
            search.append({"label": profile["data-name"] + (" · 样本" if lang == "zh" else " · Sample"),
                           "text": profile.dl.get_text(" ", strip=True), "anchor": profile["id"]})
    # Expand the interactive examples after indexing so raw arrays stay out of search.
    for slot in doc.select("[data-lesson]"):
        key = slot["data-lesson"]
        sample = ROOT / "assets/examples"
        facts = read_bar(sample / "bar") if key == "bar" else read_screen(sample / "drag-screen")
        widget = ENV.get_template(key + ".html").render(zh=lang == "zh", part=slot.get("data-part", key), **facts)
        slot.replace_with(BeautifulSoup(widget, "html.parser"))
    if page.key in ('home', 'runs'):
        home = page.key == 'home'
        release = ENV.get_template('release.html').render(
            zh=lang == 'zh', home=home, base=relative(page.folder(lang), runs['path']),
            runs_url=page_link(BY_KEY['runs'], lang, page.folder(lang)) if home else '', **runs)
        doc.select_one('[data-release]').replace_with(BeautifulSoup(release, 'html.parser'))
        if home:
            title = doc.find(id="downloads").wrap(doc.new_tag("div", attrs={"class": "release-heading"}))
            title.append(doc.select_one('.release-links a[download]').extract())
    if page.key == 'runs':
        widget = ENV.get_template('runs.html').render(zh=lang == 'zh', lang=lang,
                     base=relative(page.folder(lang), runs['path']), **runs)
        doc.find(id="run-browser").replace_with(BeautifulSoup(widget, "html.parser"))
        for task, facts in runs['tasks'].items():
            search.append(dict(label=facts[lang], text=task+' '+facts['aim_'+lang], anchor=task, identifier=task))
    for anchor, names in FORMER_HEADINGS.get(page.key, {}).items():
        doc.find(id=anchor)["data-former-ids"] = names
    views = {v["id"] for v in doc.select("[id]")}
    return dict(body=str(doc), view_ids=views, headings=headings, count=count, description=description, intro_html=intro_html,
                search=search, resource_sources=resource_sources)


def site_update_date():
    inputs = ("downloads", "content", "templates", "assets", "scripts", "requirements.txt")
    try:
        stamp = subprocess.check_output(
            ["git", "log", "--first-parent", "-1", "--format=%ct", "HEAD", "--", *inputs],
            cwd=ROOT, text=True, stderr=subprocess.DEVNULL,
        ).strip()
    except (FileNotFoundError, subprocess.CalledProcessError):
        return None  # A source archive can be built without Git history.
    if stamp:
        return datetime.fromtimestamp(int(stamp), timezone(timedelta(hours=8))).date()
    return None


def build():
    def digest(path):
        return hashlib.sha256(path.read_bytes()).hexdigest()[:10]

    figure_versions = {path.name: digest(path) for path in (ROOT / "assets/figures").iterdir() if path.is_file()}
    harbor_example = load_example(ROOT)
    runs = build_runs(ROOT, OUT)
    content = {(l, p.key): read_page(p, l, figure_versions, runs) for l in LANGUAGES for p in PAGES}
    navigation = [
        (group, [(label, list(items)) for label, items in groupby(members, attrgetter("subsection"))])
        for group, members in groupby(PAGES, attrgetter("group"))
    ]
    updated = site_update_date() or datetime.fromtimestamp(max(p.stat().st_mtime for p in (ROOT / "content").glob("*/*.md")), timezone(timedelta(hours=8))).date()
    repo = os.getenv("GITHUB_REPOSITORY", "SIG-Void/Roadbook-AI4CAE")
    if repo and not re.fullmatch(r"[\w.-]+/[\w.-]+", repo):
        raise ValueError("Invalid GITHUB_REPOSITORY")
    repo_url = "https://github.com/" + repo if repo else ""
    public_url = os.getenv("SITE_URL", "").rstrip("/")
    analytics_token = ""
    if public_url and os.getenv("GITHUB_ACTIONS") == "true":
        analytics_token = os.getenv("CLOUDFLARE_WEB_ANALYTICS_TOKEN", "").strip()
        if analytics_token and not re.fullmatch(r"[a-fA-F0-9]{32}", analytics_token):
            raise ValueError("Expected a 32-character hexadecimal Cloudflare Web Analytics site token")
    OUT.mkdir(exist_ok=True)
    published = OUT / "assets"
    if published.is_dir():
        shutil.rmtree(published)
    shutil.copytree(ROOT / "assets", published, ignore=shutil.ignore_patterns(".DS_Store", "__pycache__", "*.pyc"))
    (OUT / ".nojekyll").touch()
    template = ENV.get_template("page.html")
    redirect_template = ENV.get_template("redirect.html")
    versions = {path.name: digest(path) for path in (ROOT / "assets").iterdir() if path.is_file()}
    for lang in LANGUAGES:
        index = []
        for page in PAGES:
            folder = page.folder(lang)
            for entry in content[lang, page.key]["search"]:
                index.append({**entry, "page": page.title(lang), "url": (folder + "/" if folder else "") +
                              ("#" + entry["anchor"] if entry["anchor"] else "")})
        # A script data block must never contain a literal HTML end tag.
        search_json = json.dumps(index, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
        (OUT / f"search-{lang}.json").write_text(search_json)
        for i, page in enumerate(PAGES):
            data = content[lang, page.key]
            folder = page.folder(lang)
            href = lambda key, language=lang: page_link(BY_KEY[key], language, folder)
            asset = lambda path: relative(folder, path)
            other = content["en" if lang == "zh" else "zh", page.key]
            other_ids = {entry["anchor"] for entry in other["search"] if entry["anchor"]}
            fragments = {entry["anchor"]: entry["anchor"] for entry in data["search"] if entry["anchor"] in other_ids}
            fragments.update({key: key for key in sorted(data["view_ids"] & other["view_ids"])})
            translated_sources = {source: anchor for anchor, source in other["resource_sources"].items()}
            for anchor, source in data["resource_sources"].items():
                if source in translated_sources:
                    fragments[anchor] = translated_sources[source]
            headings, translated = data["headings"], other["headings"]
            if [h["level"] for h in headings] == [h["level"] for h in translated]:
                fragments.update({a["id"]: b["id"] for a, b in zip(headings, translated)})
            html = template.render(harbor=harbor_example, versions=versions, brand=BY_KEY["home"].title(lang), fragments=fragments, search_json=search_json, page=page, lang=lang, zh=lang == "zh", navigation=navigation,
                                   previous=PAGES[i - 1] if i else None, upcoming=PAGES[i + 1] if i + 1 < len(PAGES) else None,
                                   href=href, asset=asset, repo=repo_url, public_url=public_url, folder=folder,
                                   root=relative(folder, ".") + "/", updated=updated, analytics_token=analytics_token,
                                   **data)
            target = OUT / folder / "index.html"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(html)

    def redirect(folder, page, lang, section=""):
        destination = page_link(page, lang, folder)
        canonical = public_url + "/" + (page.folder(lang) + "/" if page.folder(lang) else "") if public_url else destination
        output = OUT / folder / "index.html"
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(redirect_template.render(target=destination, section=section, canonical=canonical,
                                                    lang=lang, title=page.title(lang)))

    for page in PAGES:
        old_folder = posixpath.join("en", page.route).rstrip("/")
        redirect(old_folder, page, "en")
    for route, target, section in MOVED.values():
        for prefix, lang in (("zh","zh"), ("","en"), ("en","en")):
            redirect(posixpath.join(prefix, route), BY_KEY[target], lang, section)
    print(f"Built {len(PAGES) * len(LANGUAGES)} pages and {len(PAGES)+3*len(MOVED)} redirects in {OUT}")


if __name__ == "__main__":
    build()
