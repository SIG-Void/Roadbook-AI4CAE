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
from urllib.parse import urlsplit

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
PAGES = [
    Page("home", "", "Overview", "Roadbook AI4CAE", "Roadbook AI4CAE"),
    Page("guide", "guide", "Overview", "铝杆拉伸的输入与结果", "Simulation files for a bar in tension", "仿真文件入门", "Simulation files"),
    Page("papers", "research/papers", "AI Model", "论文精选", "Selected papers"),
    Page("benchmarks", "research/benchmarks", "AI Model", "评测基准", "Benchmarks"),
    Page("runs", "research/benchmarks/runs", "AI Model", "模型操作轨迹与答卷", "Model traces and submissions", "轨迹与答卷", "Traces and submissions"),
    Page("data", "research/datasets", "AI Model", "开源与公开数据集", "Open and public datasets", subsection=DATASETS),
    Page("data-procurement", "research/datasets/procurement", "AI Model", "怎样判断仿真数据的质量？", "How to check simulation data", "仿真数据质量", "Simulation data quality", subsection=DATASETS),
    Page("models", "research/models", "AI Model", "模型与权重", "Models and weights"),
    Page("agents", "research/agents", "AI Model", "仿真智能体与插件", "Simulation agents and plugins"),
    Page("training", "research/training", "AI Model", "训练与复现", "Training and reproduction"),
    Page("harbor", "research/harbor-examples", "AI Model", "Harbor 环境示例", "Harbor environment example"),
    Page("workflow", "workflow", "CAE", "CAE 仿真流程", "CAE workflow"),
    Page("tools", "design/tools", "CAE", "工具与环境", "Tools and environments"),
    Page("design-review", "design/review", "CAE", "怎样复核一次仿真改版？", "How to review a design change", "仿真审查与交付", "Review and handoff"),
    Page("cases", "design/cases", "CAE", "中国汽车与航空航天工业案例", "Automotive and aerospace engineering in China", "中国工业案例", "Industry in China"),
    Page("blog", "blog", "Field Notes", "工程博客", "Engineering blog"),
    Page("crush", "blog/crash-box", "Field Notes", "吸能盒加厚半毫米，压溃力会增加多少？", "What does half a millimeter add to the crush force?", "读吸能盒压溃曲线", "Read a crush curve"),
    Page("race", "blog/aero-balance", "Field Notes", "升阻比几乎一样，前轴分到多少下压力？", "Similar lift-to-drag ratios. What share of downforce reaches the front axle?", "计算赛车气动平衡", "Check aerodynamic balance"),
    Page("wing", "blog/wing", "Field Notes", "从二维翼型到三维机翼，还要算什么？", "What changes when an airfoil becomes a wing?", "从翼型到机翼", "From airfoil to wing"),
    Page("mazda", "blog/mazda-openai", "Field Notes", "车头气流改善了，整车阻力为什么反而增加？", "Why did better flow at the nose increase total drag?", "马自达与 OpenAI", "Mazda and OpenAI"),
    Page("screen", "blog/drag-screening", "Field Notes", "按预测风阻筛选车身方案", "Screening car designs by drag", "风阻预测与筛选", "Screen cars by drag"),
    Page("rims", "blog/rim-drag", "Field Notes", "车轮区域阻力最低的轮辋，整车阻力也最低吗？", "Does the rim with the lowest wheel drag also minimize vehicle drag?", "轮辋与整车风阻", "Rims and vehicle drag"),
    Page("limits", "blog/extrapolation", "Field Notes", "只用薄壁管训练，能预测更厚的管子吗？", "Can a model trained on thin tubes predict thicker ones?", "测试新工况", "Test new conditions"),
    Page("about", "about", "Community", "贡献与合作", "Contribute and collaborate"),
]
BY_KEY = {page.key: page for page in PAGES}
CATALOG = {"papers", "benchmarks", "data", "models", "agents", "tools"}
DESCRIPTIONS = {
    "home": ("面向中国汽车与航空航天工业的结构力学与流体力学仿真。查找 AI 论文、评测、数据和可复算的工程案例。", "AI for structural mechanics and fluid dynamics in automotive and aerospace engineering. Explore research, benchmarks, datasets and reproducible examples from China and abroad."),
    "about": ("与 SIGVoid 一起研究工程师怎样使用 AI 建模、求解和验证设计。", "Join SIGVoid in studying how engineers use AI to set up simulations and verify designs."),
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
        if not link.scheme and link.path.startswith("../../assets/"):
            node[attr] = relative(page.folder(lang), link.path[6:]) + ("#" + link.fragment if link.fragment else "")
    for a in doc.select("a[href]"):
        link = urlsplit(a["href"])
        if link.scheme or not link.path.endswith(".md"):
            continue
        target = BY_KEY[Path(link.path).stem]
        other = "zh" if link.path.startswith("../zh/") else lang
        a["href"] = page_link(target, other, page.folder(lang)) + ("#" + link.fragment if link.fragment else "")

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
    if page.key == 'runs':
        widget = ENV.get_template('runs.html').render(zh=lang == 'zh', lang=lang,
                     base=relative(page.folder(lang), runs['path']), **runs)
        doc.find(id="run-browser").replace_with(BeautifulSoup(widget, "html.parser"))
        for task, facts in runs['tasks'].items():
            search.append(dict(label=facts[lang], text=task, anchor=task, identifier=task))
    views = {v["id"] for v in doc.select(".field[id], .field input[id]")}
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
    print(f"Built {len(PAGES) * len(LANGUAGES)} pages and {len(PAGES)} redirects in {OUT}")


if __name__ == "__main__":
    build()
