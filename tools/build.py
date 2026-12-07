#!/usr/bin/env python3
"""Build index.html from tools/index.src.html.

Run from the branch root:  python3 tools/build.py
{{DEMO0..2}} become the Scale2x demo, {{K:n}} a 3x3 kernel glyph with cell n lit.
"""
import subprocess
import re, sys
src, out = "tools/index.src.html", "index.html"
html = open(src).read()
d = subprocess.run(["python3", "tools/scale2x-demo.py"], capture_output=True, text=True, check=True).stdout.strip().split("\n")
for i in range(3): html = html.replace("{{DEMO%d}}" % i, d[i])
def k3(m):
    n = int(m.group(1))
    cells = "".join('<b class="on"></b>' if i == n else ('<b class="e"></b>' if i == 4 else "<b></b>") for i in range(9))
    return '<span class="k3" aria-hidden="true">%s</span>' % cells
html = re.sub(r"\{\{K:(\d)\}\}", k3, html)
assert "{{" not in html
open(out, "w").write(html)
