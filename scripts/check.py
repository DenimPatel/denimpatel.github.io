#!/usr/bin/env python3
"""Static checks for the site: HTML validity, anchors, ids, rel, external links."""
import base64
import hashlib
import re
import ssl
import sys
import pathlib
import urllib.request
import urllib.error

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html", "404.html"]
fails, warns = [], []


def fail(msg):
    fails.append(msg)
    print("FAIL", msg)


def warn(msg):
    warns.append(msg)
    print("WARN", msg)


try:
    import html5lib
except ImportError:
    html5lib = None
    print("html5lib not installed; skipping HTML validation")

for name in PAGES:
    text = (ROOT / name).read_text()
    if html5lib:
        parser = html5lib.HTMLParser(strict=False)
        parser.parse(text)
        for e in parser.errors:
            fail(f"{name}: HTML parse error {e}")
    ids = re.findall(r'\bid="([^"]+)"', text)
    for a in re.findall(r'href="#([^"]+)"', text):
        if a not in ids:
            fail(f"{name}: anchor #{a} has no target")
    for i in set(ids):
        if len(re.findall(rf'\bid="{re.escape(i)}"', text)) > 1:
            fail(f"{name}: duplicate id {i}")
    for tag in re.findall(r'<a [^>]*target="_blank"[^>]*>', text):
        if 'rel="noopener' not in tag:
            fail(f"{name}: target=_blank without rel=noopener: {tag[:80]}")
    for ref in re.findall(r'(?:href|src)="([^"]+)"', text):
        if ref.startswith(("#", "http://", "https://", "mailto:", "tel:", "data:", "//")):
            continue
        path = ref.split("#")[0].split("?")[0]
        if not path:
            continue
        if name == "404.html" and not ref.startswith("/"):
            fail(f"{name}: asset path not root-relative: {ref}")
        target = ROOT / "index.html" if path == "/" else ROOT / path.lstrip("/")
        if not target.exists():
            fail(f"{name}: local asset missing: {ref}")
    for block in re.findall(r"<noscript><style>(.*?)</style></noscript>", text, re.S):
        computed = base64.b64encode(hashlib.sha256(block.encode()).digest()).decode()
        if computed not in re.findall(r"'sha256-([^']+)'", text):
            fail(f"{name}: CSP sha256 mismatch for <noscript><style>: computed sha256-{computed}")
    for cid, pat in (("projectCount", r'class="(?:proj|app)-card'), ("awardCount", r'class="award-item')):
        m = re.search(rf'id="{cid}">(\d+)<', text)
        if m and int(m.group(1)) != len(re.findall(pat, text)):
            fail(f"{name}: #{cid} fallback {m.group(1)} != {len(re.findall(pat, text))} elements")

ctx = ssl.create_default_context()
urls = set()
for name in PAGES:
    urls |= set(re.findall(r'<a [^>]*href="(https?://[^"]+)"', (ROOT / name).read_text()))
for u in sorted(urls):
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (link-check)"})
        with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
            code = r.status
    except urllib.error.HTTPError as e:
        code = e.code
    except Exception as e:
        fail(f"link {u}: {type(e).__name__}: {e}")
        continue
    if code in (404, 410) or code >= 500:
        fail(f"link {u}: HTTP {code}")
    elif code != 200:
        warn(f"link {u}: HTTP {code} (not treated as broken)")

print(f"\n{len(fails)} failed, {len(warns)} warnings")
sys.exit(1 if fails else 0)
