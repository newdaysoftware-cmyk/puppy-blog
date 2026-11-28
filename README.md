# Puppy Playbook

Automated puppy-training blog. Posts are Markdown files in `content/posts/`, built into a static site by `build.py` and deployed to GitHub Pages by `.github/workflows/deploy.yml` on every push to `main`.

- `AGENT.md`: instructions for the daily automated writing run
- `STRATEGY.md`: growth strategy and weekly review notes
- `data/backlog.yaml`: prioritized keyword/topic backlog
- `data/log.md`: run log
- `site.yaml`: domain, AdSense ID, Search Console verification

Local build: `pip install -r requirements.txt && python build.py`, then open `_site/`.
