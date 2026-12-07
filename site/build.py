#!/usr/bin/env python3
"""Render the LibTV Cookbook static site from data/ into site/dist."""
import html
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "site" / "dist"
ENTRIES = json.loads((ROOT / "data" / "entries.json").read_text(encoding="utf-8"))["entries"]
WORKFLOWS = json.loads((ROOT / "data" / "workflows.json").read_text(encoding="utf-8"))["workflows"]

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


def page(title, body, desc, canonical):
    return f"""<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website"><meta property="og:url" content="{canonical}">
<link rel="icon" href="{BASE}/assets/logo.svg">
<link rel="stylesheet" href="{BASE}/assets/style.css">
</head><body>
<header class="top"><div class="wrap">
  <a class="brand" href="{BASE}/"><img src="{BASE}/assets/logo.svg" alt=""> LibTV Cookbook</a>
  <nav>
    <button class="btn ghost" data-search>Search <span style="color:#66707d">/</span></button>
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
</body></html>"""


def workflow_card(w):
    return (f'<a class="card recipe" href="{REPO}/blob/main/{w["file"]}" target="_blank" rel="noopener">'
            f'<span class="num">RECIPE {w["n"]}</span><span class="n">{esc(w["title"])}</span>'
            f'<span class="meta">{esc(w["goal"])}</span>'
            f'<span class="status {esc(w["status"])}">{esc(w["status"])}</span></a>')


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
  <div class="search"><input id="hero-q" placeholder="Search recipes, prompts, alternatives…" autocomplete="off"><button class="btn primary" data-search>Search</button></div>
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

    urls = [BASE + "/"] + [f"{BASE}/c/{CATS[k][3]}.html" for k in CATS if cat_counts[k]]
    (DIST / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>", encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n", encoding="utf-8")
    print(f"built {DIST}: {len(ENTRIES)} entries, {len(WORKFLOWS)} recipes, {len(CASES)} cases")


if __name__ == "__main__":
    build()
