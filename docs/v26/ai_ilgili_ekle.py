#!/usr/bin/env python3
"""7. Yapay Zekâ › İlgili kararlar kartı (2026-12-15). docs/v26/v26-ai-related.js → HTML.
<script id="v26-ai-related"> v26-area-dash betiğinden önce (görünüm sınıfları v26-seo-related.css'ten; ayrı stil bloğu yok).
Varsa yerinde değiştirir (tekrar çalıştırılabilir). --undo bloğu kaldırır.
Kullanım: python3 -I docs/v26/ai_ilgili_ekle.py web-proje-gelistirme.html [--undo]"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if a != "--undo"]
undo = "--undo" in sys.argv
path = args[0] if args else "web-proje-gelistirme.html"
h = open(path, encoding="utf-8").read()
js = open(os.path.join(HERE, "v26-ai-related.js"), encoding="utf-8").read().strip()
assert "</script" not in js.lower() and "<!--" not in js
i = h.index("const DATA=")
j = h.index("\n", i)
head, data, tail = h[:i], h[i:j], h[j:]
J = f'<script id="v26-ai-related">\n{js}\n</script>\n'
pat = re.compile(r'<script id="v26-ai-related">.*?</script>\n', re.S)
anchor = '<script id="v26-area-dash">'
found = pat.findall(tail)
assert len(found) <= 1
if undo:
    tail = pat.sub("", tail)
    msg = "v26-ai-related kaldırıldı"
elif found:
    tail = pat.sub(lambda m: J, tail)
    msg = "v26-ai-related yenilendi"
else:
    assert tail.count(anchor) == 1, anchor
    tail = tail.replace(anchor, J + anchor)
    msg = "v26-ai-related kuruldu"
open(path, "w", encoding="utf-8").write(head + data + tail)
print(msg)
