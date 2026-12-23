# denimpatel.github.io

Source for my personal portfolio site, served via GitHub Pages:

**https://denimpatel.github.io**

## Structure

```
.
├── .editorconfig         # LF, 2-space indent, final newline
├── .gitignore
├── .nojekyll             # Disables Jekyll on GitHub Pages (README.md stays unpublished)
├── 404.html              # Branded not-found page
├── index.html            # Page markup and content
├── robots.txt
├── sitemap.xml
├── assets/
│   ├── css/
│   │   └── style.css     # All site styling
│   ├── js/
│   │   ├── js-class.js   # Adds the .js class before first paint (CSP-safe)
│   │   └── script.js     # Mobile nav, footer year, project count, scroll-reveal
│   └── favicon.svg
└── README.md
```

Content lives in `index.html` as a set of `<section>` blocks (About, Experience,
Education, Skills, Projects, Live Demos, Awards, Contact). Adding a new project, role, or
award means editing the markup in the matching section. There is no build
step, and the hero's project count updates itself from the cards.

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

The site is published automatically by GitHub Pages from this repository's
default branch, so pushing to it deploys the change. The empty `.nojekyll`
file disables Jekyll, so `README.md` is not published as a page.

## Verification

There is no CI and no automated test suite in this repo. To check a change
locally: run the preview server above, load the changed page(s) (including
`/404.html` for a mistyped URL), confirm they render with no console errors
and no horizontal overflow at a narrow (mobile) width, and check that links
and assets resolve. Re-check `git ls-files` against the structure tree above
when adding or renaming files.
