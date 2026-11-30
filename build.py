"""Inline the site CSS into index.html (Lighthouse: no render-blocking stylesheet).

Edit style.css (and assets/fonts/fonts.css) as usual, then run:  python3 build.py
It replaces everything between <style id="inline-css"> and its </style> in index.html.
"""
import os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
css = open(os.path.join(ROOT, "assets/fonts/fonts.css")).read() + "\n" + open(os.path.join(ROOT, "style.css")).read()
css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)                      # drop comments
css = re.sub(r"\s*\n\s*", "\n", css).strip()                          # tidy whitespace, keep rules readable
html = open(os.path.join(ROOT, "index.html")).read()
new, n = re.subn(r'(<style id="inline-css">)(.*?)(</style>)', lambda m: m.group(1) + "\n" + css + "\n" + m.group(3), html, flags=re.S)
assert n == 1, "index.html needs exactly one <style id=\"inline-css\"></style> block"
open(os.path.join(ROOT, "index.html"), "w").write(new)
print(f"inlined {len(css) // 1024} KB of CSS into index.html")
