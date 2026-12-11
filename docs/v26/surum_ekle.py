# -*- coding: utf-8 -*-
"""Sürüm ve son güncelleme (2026-12-01): <meta name="cortex-build" content=""> (<head>'de, viewport'tan sonra; yayinla.sh
yayın kopyasında doldurur), docs/v26/v26-version.css → <style id="v26-version"> (v26-mobile'dan önce),
docs/v26/v26-version.js → <script id="v26-version"> (v26-area-dash'ten önce).
Kullanım: python3 -I docs/v26/surum_ekle.py web-proje-gelistirme.html — tekrar çalıştırılabilir (bloklar yerinde yenilenir)."""
import os, re, sys
H = sys.argv[1]
D = os.path.dirname(os.path.abspath(__file__))
s = open(H, encoding="utf-8").read()
css = open(os.path.join(D, "v26-version.css"), encoding="utf-8").read().strip()
js = open(os.path.join(D, "v26-version.js"), encoding="utf-8").read().strip()
assert "</style" not in css and "</script" not in js and "<!--" not in js
meta = '<meta name="cortex-build" content="">'
if meta not in s:
    v = '<meta name="viewport" content="width=device-width,initial-scale=1">'
    assert s.count(v) >= 1 and s.index(v) < s.index("<title>")
    s = s.replace(v, v + meta, 1)
assert s.count(meta) == 1
def put(tag, body, anchor):
    global s
    o = '<%s id="%s">' % (tag, body[0])
    new = o + body[1] + "</%s>" % tag
    # 2026-12-11: blok varsa yerinde yenilenir (önceden silinip anchor'ın önüne eklendiği için CSS / betik sırası değişiyordu).
    if s.count(o) == 1:
        s = re.sub(re.escape(o) + r".*?</%s>" % tag, lambda _: new, s, count=1, flags=re.S)
        return
    assert s.count(anchor) == 1, anchor + " bulunamadı"
    s = s.replace(anchor, new + anchor)
put("style", ("v26-version", css), '<style id="v26-mobile">')
put("script", ("v26-version", js), '<script id="v26-area-dash">')
open(H, "w", encoding="utf-8").write(s)
print("tamam", len(s.encode("utf-8")))
