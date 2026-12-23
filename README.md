# denimpatel.github.io

Source for my personal portfolio site, served via GitHub Pages:

**https://denimpatel.github.io**

## Structure

```
.
├── .editorconfig         # LF, 2-space indent, final newline
├── .github/
│   └── workflows/
│       ├── ci.yml        # CI: runs scripts/check.py on push/PR
│       └── pages.yml     # Deploys the site to GitHub Pages
├── .gitignore
├── .nojekyll             # Empty marker; not staged by pages.yml (see Deployment)
├── 404.html              # Branded not-found page
├── index.html            # Page markup and content
├── robots.txt
├── scripts/
│   └── check.py          # Static checks run by CI (see Verification)
├── sitemap.xml
├── assets/
│   ├── apple-touch-icon.png
│   ├── css/
│   │   └── style.css     # All site styling
│   ├── js/
│   │   ├── js-class.js   # Adds the .js class before first paint (CSP-safe)
│   │   └── script.js     # Mobile nav, footer year, project/awards counts, scroll-reveal
│   └── favicon.svg
└── README.md
```

Content lives in `index.html` as a set of `<section>` blocks (About, Experience,
Education, Skills, Projects, Live Demos, Awards, Contact). Adding a new project, role, or
award means editing the markup in the matching section. There is no build
step. The hero's project and awards counts update themselves from the cards/award
items via `script.js`, but their no-JS fallbacks — the `#projectCount` and
`#awardCount` numbers in `index.html` — must be edited by hand whenever cards or
awards change, or they will show stale numbers before/without JS.

## Local development

This is a static site with no dependencies or build step. You need Python 3.
From the repo root (this directory), run:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Then open http://127.0.0.1:8000 in a browser. Stop the server with Ctrl-C.
If port 8000 is busy, pick another port, e.g. `python3 -m http.server 8001 --bind 127.0.0.1`,
and open that port instead. Opening `index.html` directly in a browser also works.
Offline previews still work, using fallback fonts instead of Google Fonts.
After editing CSS/JS, hard-refresh (e.g. Ctrl-Shift-R) so the browser does not
serve a cached copy.

## Deployment

GitHub Pages deploys via `.github/workflows/pages.yml` on pushes to `master`
(and manual `workflow_dispatch` runs), not directly from the default branch.
That workflow stages only `index.html`, `404.html`, `robots.txt`, `sitemap.xml`,
and `assets/` into `_site/` and publishes that directory. Everything else —
including `README.md`, `scripts/`, `.github/`, and `.nojekyll` (which is not
even copied) — stays unpublished simply because it is not staged.

## Verification

CI (`.github/workflows/ci.yml`) runs on pushes to `master` and on pull
requests: it installs `html5lib` and runs `scripts/check.py`, which validates
the HTML and checks anchors, ids, `rel="noopener"` on `target="_blank"` links,
and external links. Run `python3 scripts/check.py` locally to reproduce it
(link checks need network access). Also check a change manually: run the
preview server above, load the changed page(s) (including `/404.html` for a
mistyped URL), confirm they render with no console errors and no horizontal
overflow at a narrow (mobile) width, and check that links and assets resolve.
Re-check `git ls-files` against the structure tree above when adding or
renaming files.
