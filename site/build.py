#!/usr/bin/env python3
"""Render the LibTV Cookbook static site from data/ into site/dist."""
import html
import json
import os
import pathlib
from urllib.parse import quote
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import libtv_import  # noqa: E402
DIST = ROOT / "site" / "dist"
ENTRIES = json.loads((ROOT / "data" / "entries.json").read_text(encoding="utf-8"))["entries"]
WORKFLOWS = json.loads((ROOT / "data" / "workflows.json").read_text(encoding="utf-8"))["workflows"]
TUTORIALS = json.loads((ROOT / "data" / "tutorials.json").read_text(encoding="utf-8"))["items"]
DEMOS = json.loads((ROOT / "data" / "demos.json").read_text(encoding="utf-8"))["items"]
ANALYTICS = os.environ.get("GOATCOUNTER_CODE", "").strip()

BASE = "https://dominic789654.github.io/libtv-cookbook"
REPO = "https://github.com/Dominic789654/libtv-cookbook"
CASES = [
    ("25-second wuxia short", "case-studies/01-25s-wuxia.md",
     "Reference still, two branches, a deliberate hard cut."),
    ("First 15-second film", "case-studies/02-15s-first-film.md",
     "Six node roles, template-first, one bounded target."),
    ("Grid storyboard + consistency", "case-studies/03-grid-consistency.md",
     "Explore in 9/25-grids, deliver regenerated singles."),
]
CATS = {
    "official": ("Official", "官方", "The platform itself.", "official"),
    "agents": ("Agents & skills", "Agent 与 Skill", "Skills, plugins and runtimes that automate LibTV.", "agents"),
    "alternatives": ("Open alternatives", "开源替代", "Self-hosted canvases and adjacent tools.", "alternatives"),
    "models": ("Models", "模型", "Model families you will meet in the selector.", "models"),
    "guides": ("Guides", "教程", "Public walkthroughs and feature references.", "guides"),
    "community": ("Community analysis", "社区分析", "Teardowns and ecosystem notes.", "community"),
}


def esc(s):
    return html.escape(str(s or ""), quote=True)


def page(title, body, desc, canonical, extra_head=""):
    return f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{canonical}">
<link rel="icon" href="{BASE}/assets/logo.svg">
<link rel="stylesheet" href="{BASE}/assets/style.css">
{extra_head}
</head><body>
<header class="top"><div class="wrap">
  <a class="brand" href="{BASE}/"><img src="{BASE}/assets/logo.svg" alt=""> LibTV Cookbook</a>
  <nav>
    <button class="btn ghost" data-search>Search <span style="color:#66707d">/</span></button>
    <a class="btn ghost" href="{BASE}/tutorials.html">Tutorials</a>
    <a class="btn ghost" href="{BASE}/demos.html">Demos</a>
    <a class="btn ghost" href="{BASE}/import.html">Import</a>
    <a class="btn" href="{REPO}" target="_blank" rel="noopener">GitHub</a>
    <a class="btn primary" href="{REPO}/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">Contribute</a>
  </nav>
</div></header>
{body}
<footer><div class="wrap">
  <span>MIT code · CC0 docs · unofficial community project</span>
  <a href="{REPO}" target="_blank" rel="noopener">Repository</a>
  <a href="{REPO}/blob/main/README.zh-CN.md" target="_blank" rel="noopener">简体中文</a>
  <a href="{REPO}/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener">Contribute</a>
</div></footer>
<div id="results"><div class="box"><div class="hd"><input id="q" placeholder="Search recipes and resources…" autocomplete="off"><button class="btn" onclick="document.getElementById('results').classList.remove('on')">Esc</button></div><div class="out" id="out"></div></div></div>
<script src="{BASE}/assets/app.js"></script>
{f'<script data-goatcounter="https://{ANALYTICS}.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>' if ANALYTICS else ''}
</body></html>"""


def workflow_card(w):
    return (f'<a class="card recipe" href="{REPO}/blob/main/{w["file"]}" target="_blank" rel="noopener">'
            f'<span class="num">RECIPE {w["n"]}</span><span class="n">{esc(w["title"])}</span>'
            f'<span class="meta">{esc(w["goal"])}</span>'
            f'<span class="status {esc(w["status"])}">{esc(w["status"])}</span></a>')


def tutorial_card(t):
    return (f'<a class="card" href="{BASE}/t/{esc(t["slug"])}.html">'
            f'<span class="n">{esc(t["title"])}</span>'
            f'<span class="meta">{esc(t["platform"])} · {esc(t["type"])} · {esc(t["level"])}</span>'
            f'<span class="zh">{esc(t.get("desc_zh", ""))}</span></a>')


def demo_card(d):
    return (f'<a class="card" href="{esc(d["url"])}" target="_blank" rel="noopener">'
            f'<span class="n">{esc(d["title"])}</span>'
            f'<span class="meta">{esc(d["source"])}</span>'
            f'<span class="zh">{esc(d["why"])}</span></a>')


def entry_html(e):
    host = e["url"].replace("https://", "").replace("http://", "").split("/")[0]
    stars = f'<span class="stars">★ {e["stars"]:,}</span>' if e.get("stars") else ""
    zh = f'<p class="zh">{esc(e["desc_zh"])}</p>' if e.get("desc_zh") else ""
    return (f'<div class="entry"><div class="row"><a class="name" href="{esc(e["url"])}" target="_blank" rel="noopener">'
            f'{esc(e["name"])}</a>{stars}<span class="host">{esc(host)}</span>'
            f'<span class="status {esc(e["status"])}">{esc(e["status"])}</span></div>'
            f'<p>{esc(e["desc"])}</p>{zh}</div>')


def build():
    DIST.mkdir(parents=True, exist_ok=True)
    for name in ("index.html", "sitemap.xml", "robots.txt"):
        p = DIST / name
        if p.exists():
            p.unlink()
    for name in ("c", "assets"):
        p = DIST / name
        if p.is_dir():
            shutil.rmtree(p)
    (DIST / "assets").mkdir(parents=True)
    (DIST / "c").mkdir()
    shutil.copy(ROOT / "site" / "assets" / "style.css", DIST / "assets" / "style.css")
    app = (ROOT / "site" / "assets" / "app.js").read_text(encoding="utf-8")
    app = app.replace("SEARCH_JSON", f"{BASE}/assets/search.json")
    (DIST / "assets" / "app.js").write_text(app, encoding="utf-8")
    shutil.copy(ROOT / "assets" / "logo.svg", DIST / "assets" / "logo.svg")

    search = []
    for e in ENTRIES:
        search.append([e["name"], e["url"], e["desc"][:160], CATS[e["category"]][1],
                       (e["name"] + " " + e["desc"] + " " + e.get("desc_zh", "")).lower()])
    for w in WORKFLOWS:
        search.append([f'Recipe {w["n"]}: {w["title"]}', f'{REPO}/blob/main/{w["file"]}',
                       w["goal"], "Recipe", (w["title"] + " " + w["goal"]).lower()])
    for t in TUTORIALS:
        search.append([t["title"], f'{BASE}/t/{t["slug"]}.html', t["desc"][:160], f'Tutorial · {t["platform"]}',
                       (t["title"] + " " + t["desc"] + " " + t.get("desc_zh", "") + " " + " ".join(t.get("topics", []))).lower()])
    for d in DEMOS:
        search.append([d["title"], d["url"], d["what"][:160], 'Demo · ' + d["source"],
                       (d["title"] + " " + d["what"] + " " + d["why"]).lower()])
    (DIST / "assets" / "search.json").write_text(json.dumps(search, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    cat_counts = {k: sum(1 for e in ENTRIES if e["category"] == k) for k in CATS}
    cat_cards = "".join(
        f'<a class="card" href="{BASE}/c/{CATS[k][3]}.html"><span class="n">{esc(CATS[k][0])}</span>'
        f'<span class="meta">{cat_counts[k]} resources</span><span class="zh">{esc(CATS[k][1])} · {esc(CATS[k][2])}</span></a>'
        for k in CATS if cat_counts[k])
    case_cards = "".join(
        f'<a href="{REPO}/blob/main/{f}" target="_blank" rel="noopener"><b>{esc(t)}</b><p>{esc(d)}</p>'
        f'<p style="color:#c9b8ff;margin-top:6px">source-based reconstruction →</p></a>' for t, f, d in CASES)

    start = [
        ("Getting started", "docs/getting-started.md", "Node types, first 15s, upstream/downstream."),
        ("Recipe 01", "workflows/01-first-15s.md", "The minimum complete chain."),
        ("Prompts", "prompts/README.md", "Storyboard, image, motion, negative, character sheet."),
        ("Troubleshooting", "troubleshooting/README.md", "Why the line will not attach."),
    ]
    start_cards = "".join(
        f'<a class="card" href="{REPO}/blob/main/{f}" target="_blank" rel="noopener"><span class="n">{esc(t)}</span>'
        f'<span class="meta">{esc(d)}</span></a>' for t, f, d in start)
    featured_tutorials = "".join(tutorial_card(t) for t in TUTORIALS[:6])

    body = f"""<main class="wrap">
<section class="hero">
  <div class="kicker">Unofficial · community-maintained</div>
  <h1>Recipes for <span class="grad">LibTV</span>,<br>not just prompts.</h1>
  <p class="lede">A reproducible cookbook for LibTV (liblib.tv): script → storyboard → image → video → audio → cut. Each recipe states its node graph, prompts, failure modes, and verification status. <b>No recipe is marked hands-on until someone actually runs it.</b></p>
  <div class="stats">
    <div class="stat"><b>{len(ENTRIES)}</b><span>checked resources</span></div>
    <div class="stat"><b>{len(WORKFLOWS)}</b><span>recipes</span></div>
    <div class="stat"><b>{len(CASES)}</b><span>case reconstructions</span></div>
    <div class="stat"><b>0</b><span>hands-on (yet)</span></div>
  </div>
  <div class="search"><input id="hero-q" placeholder="Search tutorials, demos, recipes, prompts…" autocomplete="off"><button class="btn primary" data-search>Search</button></div>
</section>

<section class="section">
  <h2>Tutorials & demos</h2>
  <p class="sub">Scattered across Bilibili, Zhihu, WeChat, blogs and CSDN. We collect the useful ones, label the level, and keep the link.</p>
  <div class="grid">{featured_tutorials}</div>
  <div style="margin-top:12px"><a class="btn" href="{BASE}/tutorials.html">All {len(TUTORIALS)} tutorials</a> <a class="btn ghost" href="{BASE}/demos.html">Good demos →</a></div>
</section>

<section class="section">
  <div class="note">
    <b>Import in 30 seconds.</b> A recipe is one JSON file. Generate a paste-ready prompt, hand it to LibTV Agent / OpenClaw + <code>libtv-skills</code>, and it builds the nodes — then stops before spending video credits.
    <div class="pre">python3 tools/libtv_import.py import/examples/15s-product.json --format prompt</div>
    <a class="btn" href="{BASE}/import.html">How import works</a>
  </div>
</section>

<section class="section"><h2>Start here</h2><p class="sub">The four pages that answer most first questions.</p>
<div class="grid">{start_cards}</div></section>

<section class="section"><h2>Recipes</h2><p class="sub">Node graphs, pass criteria, failure modes. All <span class="status source-checked">source-checked</span> until tested.</p>
<div class="grid">{"".join(workflow_card(w) for w in WORKFLOWS)}</div></section>

<section class="section"><h2>Resources</h2><p class="sub">{len(ENTRIES)} links, checked 2026-12-08. Official, agent skills, open alternatives, model families, guides.</p>
<div class="grid">{cat_cards}</div></section>

<section class="section"><h2>Case reconstructions</h2><p class="sub">Public walkthroughs rebuilt as node graphs. Source-linked, not independently tested.</p>
<div class="case">{case_cards}</div></section>

<section class="section"><div class="note">
  <b>Verification, not vibes.</b> <span class="status hands-on">hands-on</span> means a contributor ran it and recorded date, version, credits and failures. <span class="status source-checked">source-checked</span> means reconstructed from official docs or a public walkthrough. <span class="status community">community</span> means a third-party resource. LibTV and LiblibAI are trademarks of their owners; this site is independent.
</div></section>
</main>"""
    (DIST / "index.html").write_text(page(
        "LibTV Cookbook — reproducible recipes for LibTV",
        body,
        "Reproducible LibTV recipes: node graphs, prompts, model notes, failure modes. Unofficial community cookbook.",
        BASE + "/"), encoding="utf-8")

    # Tutorials page
    trows = "".join(
        f'<div class="entry trow" data-platform="{esc(t["platform"])}" data-level="{esc(t["level"])}" '
        f'data-text="{(t["title"] + " " + t["desc"] + " " + t.get("desc_zh", "") + " " + " ".join(t.get("topics", []))).lower()}">'
        f'<div class="row"><a class="name" href="{BASE}/t/{esc(t["slug"])}.html">{esc(t["title"])}</a>'
        f'<span class="status community">{esc(t["platform"])}</span>'
        f'<span class="host">{esc(t["type"])} · {esc(t["level"])}</span></div>'
        f'<p>{esc(t["desc"])}</p><p class="zh">{esc(t.get("desc_zh", ""))}</p></div>'
        for t in TUTORIALS)
    tbody = f"""<main class="wrap"><div class="cat-head">
  <div class="crumb"><a href="{BASE}/">Home</a> / Tutorials</div>
  <h1>Tutorials</h1><div class="meta">{len(TUTORIALS)} links from Bilibili, Zhihu, WeChat, blogs and CSDN · checked 2026-12-08</div>
  <div class="tools"><input class="filter" id="tfilter" placeholder="Filter by topic, platform, level…"><span class="host"><b id="tshown">{len(TUTORIALS)}</b> shown</span><a class="btn ghost" href="{REPO}/issues/new?template=recipe.yml&title=收录一条新教程">提交教程</a></div><p class="host">每条都有站内摘要页（讲什么 / 适合谁 / 坑在哪），原文链接仍在作者那边。</p>
</div><div class="list">{trows}</div></main>"""
    (DIST / "tutorials.html").write_text(page("LibTV tutorials — LibTV Cookbook", tbody,
        "Scattered LibTV tutorials collected in one place, with platform, level and topic labels.", BASE + "/tutorials.html"), encoding="utf-8")

    # Demos page
    dcards = "".join(demo_card(d) for d in DEMOS)
    dbody = f"""<main class="wrap"><div class="cat-head">
  <div class="crumb"><a href="{BASE}/">Home</a> / Demos</div>
  <h1>Good demos</h1><div class="meta">{len(DEMOS)} public works worth watching, with the reason they are useful · source-linked</div>
</div><div class="grid" style="margin:22px 0 44px">{dcards}</div></main>"""
    (DIST / "demos.html").write_text(page("LibTV demos — LibTV Cookbook", dbody,
        "Public LibTV demos and case write-ups, with notes on what to learn from each.", BASE + "/demos.html"), encoding="utf-8")

    # Import page
    example = json.loads((ROOT / "import" / "examples" / "15s-product.json").read_text(encoding="utf-8"))
    import_prompt = libtv_import.prompt(example)
    ibody = f"""<main class="wrap"><div class="cat-head">
  <div class="crumb"><a href="{BASE}/">Home</a> / Import</div>
  <h1>Import a recipe</h1><div class="meta">One JSON file → a paste-ready prompt → nodes built by LibTV Agent or OpenClaw + libtv-skills</div>
</div>
<div class="note" style="margin:18px 0">There is no documented public “import canvas” API. Import here means a portable recipe that an agent or a human rebuilds in one pass. It is not a credential, a private API, or a browser script.</div>
<h2>1. The recipe</h2>
<pre class="pre">{esc(json.dumps(example, ensure_ascii=False, indent=2))}</pre>
<h2>2. Generate the prompt</h2>
<pre class="pre">python3 tools/libtv_import.py import/examples/15s-product.json --format prompt</pre>
<h2>3. Paste into LibTV Agent</h2>
<button class="btn primary" data-copy="import-prompt">Copy prompt</button>
<pre class="pre" id="import-prompt">{esc(import_prompt)}</pre>
<p class="host">The prompt stops after keyframes. Video credits require a human approval step.</p>
</main>"""
    (DIST / "import.html").write_text(page("Import — LibTV Cookbook", ibody,
        "Turn a portable LibTV recipe into a paste-ready import prompt for LibTV Agent or OpenClaw.", BASE + "/import.html"), encoding="utf-8")

    # Tutorial detail pages: one landing page per tutorial, so the site keeps
    # the long-tail search intent instead of handing it to the source site.
    for t in TUTORIALS:
        topics = "".join(f'<span class="chip">{esc(x)}</span>' for x in t.get("topics", []))
        note = ""
        if t.get("link_status") not in (200, None):
            note = (f'<p class="host">原文站对脚本返回 {esc(t["link_status"])}，属反爬限制；'
                    '浏览器可以正常打开。</p>')
        related = "".join(
            f'<a class="card recipe" href="{REPO}/blob/main/{w["file"]}" target="_blank" rel="noopener">'
            f'<span class="num">RECIPE {w["n"]}</span><span class="n">{esc(w["title"])}</span>'
            f'<span class="meta">{esc(w["goal"])}</span></a>'
            for w in WORKFLOWS[:3])
        ld = json.dumps({
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": t["title"],
            "inLanguage": "zh-CN",
            "dateModified": "2026-12-08",
            "isPartOf": {"@type": "WebSite", "name": "LibTV Cookbook", "url": BASE + "/"},
            "about": ["LibTV", "AI video", "node workflow"],
            "citation": t["url"],
        }, ensure_ascii=False)
        tbody = f"""<main class="wrap"><div class="cat-head">
  <div class="crumb"><a href="{BASE}/">Home</a> / <a href="{BASE}/tutorials.html">Tutorials</a> / {esc(t["title"])}</div>
  <h1>{esc(t["title"])}</h1>
  <div class="meta">{esc(t["platform"])} · {esc(t["type"])} · {esc(t["level"])} · 收录于 2026-12-08</div>
</div>
<div class="review">
  <div><b>讲什么</b><p>{esc(t.get("review_covers", ""))}</p></div>
  <div><b>适合谁</b><p>{esc(t.get("review_for", ""))}</p></div>
  <div><b>坑在哪</b><p>{esc(t.get("review_caveat", ""))}</p></div>
</div>
<div class="topics">{topics}</div>
<p><a class="btn primary" href="{esc(t["url"])}" target="_blank" rel="noopener">看原文 →</a>
<a class="btn ghost" href="{REPO}/issues/new?template=recipe.yml&title={quote("教程补充与纠错：" + t["title"])}">补充 / 纠错</a></p>
{note}
<h2>配套的可导入配方</h2><div class="grid">{related}</div>
<p class="host">收录不等于实测。状态 source-checked：基于公开内容整理，未由本项目独立复现。</p>
</main>"""
        (DIST / "t").mkdir(exist_ok=True)
        (DIST / "t" / f'{t["slug"]}.html').write_text(page(
            f'{t["title"]} — LibTV Cookbook', tbody,
            (t.get("review_covers") or t.get("desc_zh") or t["desc"])[:150],
            f'{BASE}/t/{t["slug"]}.html',
            extra_head=f'<script type="application/ld+json">{ld}</script>'), encoding="utf-8")

    for key, (name, zh, blurb, slug) in CATS.items():
        items = [e for e in ENTRIES if e["category"] == key]
        if not items:
            continue
        items = sorted(items, key=lambda e: (-(e.get("stars") or 0), e["name"].lower()))
        body = f"""<main class="wrap"><div class="cat-head">
  <div class="crumb"><a href="{BASE}/">Home</a> / {esc(name)}</div>
  <h1>{esc(name)}</h1><div class="meta">{len(items)} resources · {esc(zh)} · {esc(blurb)}</div>
</div><div style="margin:22px 0 40px">{"".join(entry_html(e) for e in items)}</div></main>"""
        (DIST / "c" / f"{slug}.html").write_text(page(
            f"{name} — LibTV Cookbook", body, f"{len(items)} LibTV resources: {name}.", f"{BASE}/c/{slug}.html"), encoding="utf-8")

    urls = [BASE + "/", BASE + "/tutorials.html", BASE + "/demos.html", BASE + "/import.html"] + [f"{BASE}/t/{t['slug']}.html" for t in TUTORIALS] + [f"{BASE}/c/{CATS[k][3]}.html" for k in CATS if cat_counts[k]]
    (DIST / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>", encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    print(f"built {DIST}: {len(ENTRIES)} entries, {len(WORKFLOWS)} recipes, {len(CASES)} cases")


if __name__ == "__main__":
    build()
