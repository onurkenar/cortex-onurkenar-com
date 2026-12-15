#!/usr/bin/env python3
"""5. Google › İlgili kararlar kartı ve menü grup başlıkları (2026-12-15). docs/v26/v26-google-related.{css,js} → HTML.
<style id="v26-google-related"> v26-mobile stilinden önce, <script id="v26-google-related"> v26-area-dash betiğinden önce.
Varsa yerinde değiştirir (tekrar çalıştırılabilir). Kullanım: python3 -I docs/v26/google_ilgili_ekle.py web-proje-gelistirme.html"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1] if len(sys.argv) > 1 else "web-proje-gelistirme.html"
h = open(path, encoding="utf-8").read()
css = open(os.path.join(HERE, "v26-google-related.css"), encoding="utf-8").read().strip()
js = open(os.path.join(HERE, "v26-google-related.js"), encoding="utf-8").read().strip()
for t in (css, js):
    assert "</script" not in t.lower() and "</style" not in t.lower()
i = h.index("const DATA=")
j = h.index("\n", i)
head, data, tail = h[:i], h[i:j], h[j:]
S = f'<style id="v26-google-related">\n{css}\n</style>\n'
J = f'<script id="v26-google-related">\n{js}\n</script>\n'
def put(part, blk, tag, anchor):
    pat = re.compile(r'<' + tag + r' id="v26-google-related">.*?</' + tag + r'>\n', re.S)
    if pat.search(part):
        assert len(pat.findall(part)) == 1
        return pat.sub(lambda m: blk, part)
    assert part.count(anchor) == 1, anchor
    return part.replace(anchor, blk + anchor)
head = put(head, S, "style", '<style id="v26-mobile">')
tail = put(tail, J, "script", '<script id="v26-area-dash">')
open(path, "w", encoding="utf-8").write(head + data + tail)
print("v26-google-related kuruldu")
