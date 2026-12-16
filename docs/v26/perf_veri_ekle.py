#!/usr/bin/env python3
"""Performans Faz 2 — tembel veri altyapısı (2026-12-16, kullanıcı kararı A / A1).

Kaynak dosyaya ekler (yerel dosyada etkisiz; yalnız yayın kopyası window.WPC_LAZY tanımlarsa çalışır):
  1. <style id="v26-lazy-css"> (v26-mobile stilinden önce) — ortak "Yükleniyor…" göstergesi, sayfa kutusu, durum şeridi.
  2. v17-dark-mode'a koyu tema hata rengi (--wpcErr).
  3. skMig: veri gelmeden (WPC_PEND) state.skdir → state.skills göçü yapılmaz (skill dizini henüz yok; göç veri gelince
     bir kez çalışır). Yerelde WPC_PEND hep false: davranış aynı.
  4. Dışa Aktar bloğunda DLX.redraw(): sayfa daha önce çizildiyse yeniden çizer (veri gelince eksik sayaçlar kalmasın).
  5. <script id="v26-lazy-data"> (v26-area-dash'ten önce). Ayrıntı: v26-lazy-data.js başındaki not.
Yayın tarafı: yayin/veri_bol.py.

Kullanım:  python3 -I perf_veri_ekle.py [html]          uygula
           python3 -I perf_veri_ekle.py [html] --undo   geri al
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
PATH = args[0] if args else os.path.join(ROOT, "web-proje-gelistirme.html")

def rd(n):
    t = open(os.path.join(HERE, n), encoding="utf-8").read().strip()
    assert "</script" not in t and "</style" not in t and "<!--" not in t, n
    return t

JS, CSS = rd("v26-lazy-data.js"), rd("v26-lazy-data.css")
EDITS = [
    ('<style id="v26-mobile">',
     '<style id="v26-lazy-css">\n' + CSS + '\n</style>\n<style id="v26-mobile">'),
    ('<style id="v17-dark-mode">\n:root{color-scheme:light}\n',
     '<style id="v17-dark-mode">\n:root{color-scheme:light}\n:root[data-theme="dark"]{--wpcErr:#f97066}\n'),
    ('R=state.registry,D=state.skdir,L=DATA.skillLegacy||{}',
     'R=state.registry,D=window.WPC_PEND?null:state.skdir,L=DATA.skillLegacy||{}'),
    ('sel(k){if(pk(k)){SEL=k;if(isOn())redrawCard()}},stat,modData,modImport};',
     'sel(k){if(pk(k)){SEL=k;if(isOn())redrawCard()}},stat,modData,modImport,redraw(){if(PG.querySelector(".dlxHead"))render()}};'),
    ('</script>\n<script id="v26-area-dash">',
     '</script>\n<script id="v26-lazy-data">\n' + JS + '\n</script><script id="v26-area-dash">'),
]

s = open(PATH, encoding="utf-8").read()
applied = s.count('<script id="v26-lazy-data">') == 1

def rep(s, old, new):
    n = s.count(old)
    assert n == 1, f"{n} kez geçiyor: {old[:90]!r}"
    return s.replace(old, new)

if UNDO:
    if not applied:
        print("v26-lazy-data uygulanmamış; değişiklik yok."); sys.exit(0)
    for old, new in reversed(EDITS):
        s = rep(s, new, old)
else:
    if applied:
        print("v26-lazy-data zaten uygulanmış; değişiklik yok."); sys.exit(0)
    for old, new in EDITS:
        s = rep(s, old, new)
open(PATH, "w", encoding="utf-8").write(s)
print(("geri alındı: " if UNDO else "uygulandı: ") + PATH)
