# -*- coding: utf-8 -*-
"""Üst şerit iki sıra (2026-12-01): docs/v26/v26-header.css → <style id="v26-header"> (v26-mobile'dan önce).
Kullanım: python3 -I docs/v26/ust_serit_ekle.py web-proje-gelistirme.html — tekrar çalıştırılabilir (blok yerinde yenilenir)."""
import os, re, sys
H = sys.argv[1]
D = os.path.dirname(os.path.abspath(__file__))
s = open(H, encoding="utf-8").read()
css = open(os.path.join(D, "v26-header.css"), encoding="utf-8").read().strip()
assert "</style" not in css
o = '<style id="v26-header">'
s = re.sub(re.escape(o) + r".*?</style>", "", s, flags=re.S)
a = '<style id="v26-mobile">'
assert s.count(a) == 1, "v26-mobile bloğu bulunamadı"
s = s.replace(a, o + css + "</style>" + a)
open(H, "w", encoding="utf-8").write(s)
print("tamam", len(s.encode("utf-8")))
