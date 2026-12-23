#!/usr/bin/env python3
"""Add an Insights article (EN + ZH) to sme.inspirentech.co.

Replaces the lost build_site.py / build_zh.py flow. It uses the newest existing
article in each language as the page template, so the head, nav, footer,
verification token and styles stay identical to the live site.

Usage:
  python3 tools/publish_insight.py --spec path/to/spec.py [--dry-run]

The spec is a Python file defining:
  SLUG     url slug (same for both languages)
  DATE     ISO date, e.g. "2026-12-21"
  EN, ZH   dicts with: title, lede, meta, desc, card_summary, body (HTML), closing_q,
           and seo_title (the <title> tag: <= 60 characters, starts with the search phrase)
  KEYWORD  optional: the English search phrase the article targets; it must appear in
           EN seo_title and in the EN title or lede
Bodies may contain visuals already rendered with tools/visuals.py.

SEO handled here: seo_title, description length check, hreflang (en / zh-CN / x-default),
Open Graph tags and Article + BreadcrumbList structured data, rebuilt on every page.
"""
import argparse, html, importlib.util, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://sme.inspirentech.co"
TOKEN = "pqWuZ2zh_UABsdB2o5Z96PXREac3vcBxcYDbuLY6e_w"
E = lambda s: html.escape(s, quote=True)


def load_spec(path):
    spec = importlib.util.spec_from_file_location("spec", path)
    m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(os.path.abspath(path)))
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    spec.loader.exec_module(m)
    return m


def hub_path(lang):
    return os.path.join(ROOT, "insights/index.html" if lang == "en" else "zh/insights/index.html")


def prefix(lang):
    return "/insights/" if lang == "en" else "/zh/insights/"


def newest_slug(lang):
    t = open(hub_path(lang), encoding="utf-8").read()
    m = re.search(r'<a class="card article-card" href="' + re.escape(prefix(lang)) + r'([a-z0-9-]+)/">', t)
    return m.group(1)


def sub1(pattern, repl, text, label):
    new, n = re.subn(pattern, lambda _m: repl, text, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"template marker not found: {label}")
    return new


def seo_block(lang, slug, d, date):
    url = BASE + prefix(lang) + slug + "/"
    en_url, zh_url = BASE + "/insights/" + slug + "/", BASE + "/zh/insights/" + slug + "/"
    import json
    art = {"@context": "https://schema.org", "@type": "Article", "headline": d["title"], "description": d["desc"],
           "datePublished": date, "dateModified": date, "inLanguage": "en" if lang == "en" else "zh-CN",
           "mainEntityOfPage": url,
           "author": {"@type": "Organization", "name": "Inspiren AI for SMEs", "url": BASE + "/"},
           "publisher": {"@type": "Organization", "name": "Inspiren Technology Pte Ltd", "url": BASE + "/"}}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home" if lang == "en" else "首页", "item": BASE + ("/" if lang == "en" else "/zh/")},
        {"@type": "ListItem", "position": 2, "name": "Insights" if lang == "en" else "洞察", "item": BASE + prefix(lang)},
        {"@type": "ListItem", "position": 3, "name": d["title"], "item": url}]}
    return (f'<link rel="alternate" hreflang="en" href="{en_url}" data-insight>\n'
            f'<link rel="alternate" hreflang="zh-CN" href="{zh_url}" data-insight>\n'
            f'<link rel="alternate" hreflang="x-default" href="{en_url}" data-insight>\n'
            f'<meta property="og:type" content="article" data-insight>\n'
            f'<meta property="og:title" content="{E(d["seo_title"])}" data-insight>\n'
            f'<meta property="og:description" content="{E(d["desc"])}" data-insight>\n'
            f'<meta property="og:url" content="{url}" data-insight>\n'
            f'<script type="application/ld+json" data-insight>{json.dumps(art, ensure_ascii=False)}</script>\n'
            f'<script type="application/ld+json" data-insight>{json.dumps(crumbs, ensure_ascii=False)}</script>\n')


def check_seo(lang, d, keyword):
    probs = []
    if not d.get("seo_title"):
        probs.append("seo_title missing")
    elif len(d["seo_title"]) > 60:
        probs.append(f"seo_title is {len(d['seo_title'])} chars (max 60)")
    lo, hi = (120, 160) if lang == "en" else (40, 90)
    if not lo <= len(d["desc"]) <= hi:
        probs.append(f"desc is {len(d['desc'])} chars (want {lo}-{hi})")
    if lang == "en" and keyword:
        k = keyword.lower()
        if k not in d.get("seo_title", "").lower():
            probs.append(f"KEYWORD '{keyword}' not in seo_title")
        if k not in (d["title"] + " " + d["lede"]).lower():
            probs.append(f"KEYWORD '{keyword}' not in title or lede")
    if probs:
        raise SystemExit(f"[{lang}] SEO check failed: " + "; ".join(probs))


def build_page(lang, slug, d, date):
    tslug = newest_slug(lang)
    t = open(os.path.join(ROOT, prefix(lang).strip("/"), tslug, "index.html"), encoding="utf-8").read()
    other = "zh" if lang == "en" else "en"
    url = BASE + prefix(lang) + slug + "/"
    suffix = " — Inspiren AI for SMEs" if lang == "en" else " — Inspiren AI 中小企业版"
    t = sub1(r"<title>.*?</title>", f"<title>{E(d.get('seo_title') or d['title'] + suffix)}</title>", t, "title")
    t = re.sub(r'[^\n]*data-insight[^\n]*\n', '', t)
    t = sub1(r"</head>", seo_block(lang, slug, d, date) + "</head>", t, "head end")
    t = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{E(d["desc"])}">', t, "description")
    t = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', t, "canonical")
    t = sub1(r'<a class="lang" href="[^"]*"', f'<a class="lang" href="{prefix(other)}{slug}/"', t, "lang link")
    hero = (f'<section class="hero"><div class="wrap">\n  <div class="eyebrow">{"Insights" if lang == "en" else "洞察"}</div>\n'
            f'  <h1>{E(d["title"])}</h1>\n  <p class="lead">{E(d["lede"])}</p>\n  <p class="small">{E(d["meta"])}</p>\n</div></section>')
    t = sub1(r'<section class="hero">.*?</div></section>', hero, t, "hero")
    t = sub1(r'<section><div class="wrap article">.*?\n</div></section>', f'<section><div class="wrap article">\n{d["body"].strip()}\n\n</div></section>', t, "article body")
    t, n = re.subn(r'(<div class="closing">\s*<h2>).*?(</h2>)', lambda m: m.group(1) + E(d["closing_q"]) + m.group(2), t, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("template marker not found: closing")
    assert TOKEN in t and "ms0nR2e" not in t, "verification token check failed"
    return t


def card_html(lang, slug, d):
    go = "Read the article →" if lang == "en" else "阅读全文 →"
    return (f'<a class="card article-card" href="{prefix(lang)}{slug}/">\n  <span class="small">{E(d["meta"])}</span>\n'
            f'  <h3>{E(d["title"])}</h3>\n  <p>{E(d["card_summary"])}</p>\n  <span class="go">{go}</span></a>')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    s = load_spec(a.spec)
    writes = {}
    for lang, d in (("en", s.EN), ("zh", s.ZH)):
        out = os.path.join(ROOT, prefix(lang).strip("/"), s.SLUG, "index.html")
        if os.path.exists(out) and not a.dry_run and os.environ.get("OVERWRITE") != "1":
            raise SystemExit(f"{out} exists; set OVERWRITE=1 to rebuild it")
        check_seo(lang, d, getattr(s, "KEYWORD", ""))
        writes[out] = build_page(lang, s.SLUG, d, s.DATE)
        hub = open(hub_path(lang), encoding="utf-8").read()
        if f'href="{prefix(lang)}{s.SLUG}/"' not in hub:
            i = hub.index('<a class="card article-card"')
            hub = hub[:i] + card_html(lang, s.SLUG, d) + hub[i:]
        writes[hub_path(lang)] = hub
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    for lang in ("en", "zh"):
        loc = f"{BASE}{prefix(lang)}{s.SLUG}/"
        if loc not in sm:
            sm = sm.replace("</urlset>", f"  <url><loc>{loc}</loc><lastmod>{s.DATE}</lastmod></url>\n</urlset>")
    writes[sm_path] = sm
    for path, text in writes.items():
        print(("would write " if a.dry_run else "wrote ") + os.path.relpath(path, ROOT))
        if not a.dry_run:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    main()
