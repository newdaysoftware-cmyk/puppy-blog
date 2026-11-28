#!/usr/bin/env python3
"""Image helper for the blog.

  python tools/make_images.py cover <slug>            # 1200x675 PNG cover from the post title
  python tools/make_images.py png <file.svg> [width]  # render an SVG diagram to PNG (default 1200px wide)
  python tools/make_images.py covers                  # create missing covers for every post

Covers are written to static/img/posts/<slug>-cover.png and used as the post's
social image and structured-data image (front matter `image:`).
Requires: pip install cairosvg pyyaml
"""
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

import yaml

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "static/img/posts"


def brand():
    site = yaml.safe_load((ROOT / "site.yaml").read_text())
    b = site.get("brand") or {}
    return site["name"], {**{"bg": "#EEF2F5", "primary": "#2F5D7C", "accent": "#F2A33A", "ink": "#1D2530"}, **b}


def wrap(text, width=24, max_lines=4):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(".,:;") + "…"
    return lines


def post_meta(slug):
    for f in (ROOT / "content/posts").glob("*.md"):
        m = re.match(r"^---\n(.*?)\n---\n", f.read_text(encoding="utf-8"), re.S)
        meta = yaml.safe_load(m.group(1))
        if meta.get("slug") == slug:
            return f, meta
    raise SystemExit(f"no post with slug {slug}")


def render(svg, target, width=None):
    import cairosvg
    target.parent.mkdir(parents=True, exist_ok=True)
    cairosvg.svg2png(bytestring=svg.encode("utf-8"), write_to=str(target), output_width=width)


def cover(slug):
    name, b = brand()
    f, meta = post_meta(slug)
    title = re.split(r"[:(]", meta["title"])[0].strip()
    lines = wrap(title, 22 if len(title) > 40 else 20)
    size = 76 if len(lines) <= 2 else 64
    y0 = 300 - (len(lines) - 1) * size * 0.55
    text = "".join(f'<text x="80" y="{y0 + i * size * 1.15:.0f}" font-family="DejaVu Sans" font-weight="bold" font-size="{size}" fill="{b["ink"]}">{escape(l)}</text>' for i, l in enumerate(lines))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675">
<rect width="1200" height="675" fill="{b["bg"]}"/>
<rect x="0" y="0" width="24" height="675" fill="{b["primary"]}"/>
<circle cx="1080" cy="560" r="190" fill="{b["accent"]}" opacity=".55"/>
<text x="80" y="110" font-family="DejaVu Sans" font-weight="bold" font-size="30" fill="{b["primary"]}">{escape(name)}</text>
{text}
</svg>'''
    target = OUT / f"{slug}-cover.png"
    render(svg, target, 1200)
    print(target.relative_to(ROOT))
    return f"/static/img/posts/{slug}-cover.png"


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "cover":
        cover(sys.argv[2])
    elif cmd == "png":
        src = Path(sys.argv[2])
        width = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
        render(src.read_text(encoding="utf-8"), src.with_suffix(".png"), width)
        print(src.with_suffix(".png"))
    elif cmd == "covers":
        for f in sorted((ROOT / "content/posts").glob("*.md")):
            meta = yaml.safe_load(re.match(r"^---\n(.*?)\n---\n", f.read_text(encoding="utf-8"), re.S).group(1))
            if not (OUT / f"{meta['slug']}-cover.png").exists():
                cover(meta["slug"])
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
