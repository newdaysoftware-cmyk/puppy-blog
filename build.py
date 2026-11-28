#!/usr/bin/env python3
"""Static site generator for Puppy Playbook.

Usage: python build.py [--out _site]
Fails (exit 1) on broken internal links, missing front matter or duplicate slugs,
so a bad post can never be deployed.
"""
import argparse
import datetime as dt
import html
import json
import math
import re
import shutil
import sys
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).parent
REQUIRED = ["title", "slug", "description", "category", "date", "keyword", "quick_answer"]


def load_front_matter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        raise SystemExit(f"{path}: missing front matter")
    try:
        meta = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as e:
        raise SystemExit(f"{path}: invalid front matter (quote values containing ': ')\n{e}")
    return meta, m.group(2)


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def render_md(body):
    md = markdown.Markdown(extensions=["tables", "attr_list", "fenced_code", "sane_lists", "toc"],
                           extension_configs={"toc": {"slugify": lambda v, s: slugify(v)}})
    out = md.convert(body)
    toc = [(t["id"], t["name"]) for t in md.toc_tokens]  # top-level (h2) entries
    # wrap tables for horizontal scroll on mobile
    out = out.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    return out, toc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="_site")
    args = ap.parse_args()
    out = ROOT / args.out

    site = yaml.safe_load((ROOT / "site.yaml").read_text())
    base_path = (site.get("base_path") or "").rstrip("/")
    base_url = site["base_url"].rstrip("/")
    site_root = base_url + base_path
    categories = yaml.safe_load((ROOT / "data/categories.yaml").read_text())
    cat_by_slug = {c["slug"]: c for c in categories}
    today = dt.date.today()

    def url(p):
        return base_path + p

    def abs_url(p):
        return site_root + p

    # ---------- load posts ----------
    posts, errors, seen = [], [], set()
    for f in sorted((ROOT / "content/posts").glob("*.md")):
        meta, body = load_front_matter(f)
        missing = [k for k in REQUIRED if not meta.get(k)]
        if missing:
            errors.append(f"{f.name}: missing {missing}")
            continue
        if meta["category"] not in cat_by_slug:
            errors.append(f"{f.name}: unknown category {meta['category']}")
            continue
        if meta["slug"] in seen:
            errors.append(f"{f.name}: duplicate slug {meta['slug']}")
        seen.add(meta["slug"])
        date = meta["date"] if isinstance(meta["date"], dt.date) else dt.date.fromisoformat(str(meta["date"]))
        if date > today and not meta.get("draft"):
            continue  # scheduled for the future
        if meta.get("draft"):
            continue
        updated = meta.get("updated") or date
        if not isinstance(updated, dt.date):
            updated = dt.date.fromisoformat(str(updated))
        content_html, toc = render_md(body)
        words = len(re.findall(r"\w+", re.sub("<[^>]+>", " ", content_html)))
        p = dict(meta)
        p.update(date=date, updated=updated, html=content_html, toc=toc, words=words,
                 minutes=max(1, math.ceil(words / 230)),
                 path=f"/{meta['category']}/{meta['slug']}/",
                 cat=cat_by_slug[meta["category"]], faq=meta.get("faq") or [],
                 sources=meta.get("sources") or [])
        if p.get("image") and not (ROOT / p["image"].lstrip("/")).exists():  # post images
            errors.append(f"{f.name}: image not found {p['image']}")
        p["faq_schema"] = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": i["q"], "acceptedAnswer": {"@type": "Answer", "text": i["a"]}}
            for i in p["faq"]]}
        posts.append(p)
    posts.sort(key=lambda p: (p["date"], p["title"]), reverse=True)
    import quality  # pre-publish quality gate (see quality.py)
    q_errors, q_warnings = quality.check(posts)
    errors += q_errors
    for w in q_warnings:
        print("warning:", w)

    active_cats = []
    for c in categories:
        c = dict(c)
        c["posts"] = [p for p in posts if p["category"] == c["slug"]]
        c["path"] = f"/{c['slug']}/"
        if c["posts"]:
            active_cats.append(c)

    pages = []
    for f in sorted((ROOT / "content/pages").glob("*.md")):
        meta, body = load_front_matter(f)
        content_html, _ = render_md(body)
        pages.append(dict(meta, html=content_html, path=f"/{meta['slug']}/"))

    # related posts: same category first, then most recent elsewhere
    for p in posts:
        same = [q for q in posts if q is not p and q["category"] == p["category"]]
        other = [q for q in posts if q is not p and q["category"] != p["category"]]
        p["related"] = (same + other)[:3]

    # ---------- render ----------
    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape(["html"]))
    env.globals.update(site=site, url=url, abs_url=abs_url, nav=active_cats, year=today.year)
    env.filters["nice_date"] = lambda d: d.strftime("%B %-d, %Y")
    env.filters["tojson_safe"] = lambda o: json.dumps(o, ensure_ascii=False).replace("</", "<\\/")

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    shutil.copytree(ROOT / "static", out / "static")
    written = {}

    def write(path, template, **ctx):
        html_out = env.get_template(template).render(page_path=path, **ctx)
        # prefix root-relative links inside markdown bodies with base_path
        if base_path:
            html_out = re.sub(r'href="/(?!/)', f'href="{base_path}/', html_out)
            html_out = html_out.replace(f'href="{base_path}{base_path}/', f'href="{base_path}/')
        target = out / path.strip("/") / "index.html" if path.endswith("/") else out / path.lstrip("/")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html_out, encoding="utf-8")
        written[path] = html_out

    write("/", "home.html", posts=posts, cats=active_cats)
    write("/guides/", "all.html", posts=posts, cats=active_cats)
    for c in active_cats:
        write(c["path"], "category.html", cat=c)
    for p in posts:
        write(p["path"], "post.html", post=p, og_image=p.get("image"))
    for pg in pages:
        write(pg["path"], "page.html", page=pg)
    write("/404.html", "404.html", posts=posts[:4])

    # ---------- sitemap, robots, feed ----------
    urls = [("/", posts[0]["updated"] if posts else today), ("/guides/", today)]
    urls += [(c["path"], max(p["updated"] for p in c["posts"])) for c in active_cats]
    urls += [(p["path"], p["updated"]) for p in posts]
    urls += [(pg["path"], None) for pg in pages]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, lastmod in urls:
        sm.append(f"  <url><loc>{xml_escape(abs_url(path))}</loc>" +
                  (f"<lastmod>{lastmod.isoformat()}</lastmod>" if lastmod else "") + "</url>")
    sm.append("</urlset>")
    (out / "sitemap.xml").write_text("\n".join(sm) + "\n")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {abs_url('/sitemap.xml')}\n")

    items = []
    for p in posts[:20]:
        pub = dt.datetime.combine(p["date"], dt.time(7, 0)).strftime("%a, %d %b %Y %H:%M:%S +0000")
        items.append(f"<item><title>{xml_escape(p['title'])}</title><link>{abs_url(p['path'])}</link>"
                     f"<guid>{abs_url(p['path'])}</guid><pubDate>{pub}</pubDate>"
                     f"<description>{xml_escape(p['description'])}</description></item>")
    feed = (f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{xml_escape(site["name"])}</title>'
            f"<link>{abs_url('/')}</link><description>{xml_escape(site['description'])}</description>"
            f"<language>en</language>{''.join(items)}</channel></rss>\n")
    (out / "feed.xml").write_text(feed)
    if site.get("custom_domain"):
        (out / "CNAME").write_text(site["custom_domain"].strip() + "\n")
    (out / ".nojekyll").write_text("")

    # ---------- internal link check ----------
    valid = set(written) | {"/sitemap.xml", "/feed.xml", "/robots.txt"}
    for path, doc in written.items():
        for href in re.findall(r'(?:href|src)="([^"#?]+)', doc):
            if href.startswith(("http", "mailto:", "//")):
                continue
            h = href[len(base_path):] if base_path and href.startswith(base_path) else href
            if h.startswith("/static/"):
                if not (out / h.lstrip("/")).exists():
                    errors.append(f"{path}: missing asset {href}")
                continue
            if h not in valid:
                errors.append(f"{path}: broken internal link {href}")

    if not (out / "static/img/og-default.png").exists():
        errors.append("missing static/img/og-default.png (social share image)")
    if errors:
        print("BUILD FAILED:\n  " + "\n  ".join(sorted(set(errors))), file=sys.stderr)
        sys.exit(1)
    print(f"Built {len(posts)} posts, {len(active_cats)} hubs, {len(pages)} pages -> {out}")


if __name__ == "__main__":
    main()
