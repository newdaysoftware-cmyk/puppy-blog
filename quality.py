"""Pre-publish quality gate. Imported by build.py; any error blocks the build (and so the deploy).

Guards against the patterns Google's spam and helpful-content systems target:
near-duplicate pages, thin or truncated posts, keyword stuffing, missing sourcing,
and malformed snippets. Thresholds are deliberately loose: they catch broken or
low-effort output, not normal stylistic variation.
"""
import datetime as dt
import re

IMAGE_RULE_FROM = dt.date(2026, 11, 29)  # posts from this date on need an in-article image


def _words(text):
    return re.findall(r"[a-z0-9']+", re.sub("<[^>]+>", " ", text).lower())


def _shingles(words, n=6):
    return {" ".join(words[i:i + n]) for i in range(max(0, len(words) - n + 1))}


def check(posts):
    errors, warnings = [], []
    shingles = {}
    for p in posts:
        name = p["slug"]
        words = _words(p["html"])
        shingles[name] = _shingles(words)
        qa = len(_words(p["quick_answer"]))
        desc = len(p["description"])

        if len(words) < 450:
            errors.append(f"{name}: only {len(words)} words of body text; looks thin or truncated")
        if not 20 <= qa <= 75:
            errors.append(f"{name}: quick_answer is {qa} words (aim for 40-50)")
        if not 70 <= desc <= 170:
            errors.append(f"{name}: description is {desc} characters (aim for 140-158)")
        if len(p["title"]) > 75:
            errors.append(f"{name}: title is {len(p['title'])} characters (keep it under ~65)")
        if len(p["toc"]) < 3:
            errors.append(f"{name}: only {len(p['toc'])} H2 sections")
        if len(p["sources"]) < 3:
            errors.append(f"{name}: only {len(p['sources'])} sources listed (minimum 3)")
        if any(not str(s.get("url", "")).startswith("https://") for s in p["sources"]):
            errors.append(f"{name}: every source needs an https URL")
        if not 3 <= len(p["faq"]) <= 6:
            errors.append(f"{name}: {len(p['faq'])} FAQ items (use 3-5)")
        if not p.get("image"):
            errors.append(f"{name}: no cover image (run tools/make_images.py cover {name})")
        if p["date"] >= IMAGE_RULE_FROM and "<img" not in p["html"]:
            errors.append(f"{name}: no diagram or chart in the article")

        # keyword stuffing: exact target phrase repeated far beyond natural use
        kw = " ".join(_words(p["keyword"]))
        if kw:
            hits = len(re.findall(r"\b" + re.escape(kw) + r"\b", " ".join(words)))
            if hits > max(8, len(words) // 150):
                errors.append(f"{name}: target keyword appears {hits} times; reads as stuffing")

        # boilerplate phrases typical of low-effort machine text
        lowered = " ".join(words)
        for phrase in ["in today's fast-paced world", "in conclusion", "it is important to note that",
                       "unlock the secrets", "dive into", "delve into", "game-changer", "ultimate guide"]:
            if phrase in lowered:
                warnings.append(f"{name}: contains filler phrase '{phrase}'")

    # near-duplicate / cannibalization check across all posts
    names = list(shingles)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            sa, sb = shingles[a], shingles[b]
            if sa and sb:
                overlap = len(sa & sb) / min(len(sa), len(sb))
                if overlap > 0.12:
                    errors.append(f"{a} and {b} share {overlap:.0%} of their 6-word phrases; too similar")
    keywords = {}
    for p in posts:
        k = " ".join(_words(p["keyword"]))
        if k in keywords:
            errors.append(f"{p['slug']} and {keywords[k]} target the same keyword '{k}'")
        keywords[k] = p["slug"]
    return errors, warnings
