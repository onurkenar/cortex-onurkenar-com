#!/usr/bin/env python3
"""11. LinkedIn › İlgili kararlar kartı (2026-12-15). docs/v26/v26-linkedin-related.js → HTML.
<script id="v26-linkedin-related"> v26-area-dash betiğinden önce (görünüm sınıfları v26-seo-related.css'ten; ayrı stil yok).
Varsa yerinde değiştirir (tekrar çalıştırılabilir). Kullanım: python3 -I docs/v26/linkedin_ilgili_ekle.py web-proje-gelistirme.html"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1] if len(sys.argv) > 1 else "web-proje-gelistirme.html"
h = open(path, encoding="utf-8").read()
js = open(os.path.join(HERE, "v26-linkedin-related.js"), encoding="utf-8").read().strip()
assert "</script" not in js.lower() and "<!--" not in js
i = h.index("const DATA=")
j = h.index("\n", i)
head, data, tail = h[:i], h[i:j], h[j:]
J = f'<script id="v26-linkedin-related">\n{js}\n</script>\n'
pat = re.compile(r'<script id="v26-linkedin-related">.*?</script>\n', re.S)
if pat.search(tail):
    assert len(pat.findall(tail)) == 1
    tail = pat.sub(lambda m: J, tail)
else:
    anchor = '<script id="v26-area-dash">'
    assert tail.count(anchor) == 1, anchor
    tail = tail.replace(anchor, J + anchor)
open(path, "w", encoding="utf-8").write(head + data + tail)
print("v26-linkedin-related kuruldu")
