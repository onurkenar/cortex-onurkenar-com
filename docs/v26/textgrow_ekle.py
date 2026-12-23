#!/usr/bin/env python3
"""Tek satırlık metin / adres kararlarında büyüyen kutu (2026-12-23). Yalnız görünüm.

  <style id="v26-textgrow"> (v26-mobile stilinden önce, kaynak v26-textgrow.css) ve
  <script id="v26-textgrow"> (v26-area-dash'ten hemen önce, kaynak v26-textgrow.js): metin ve adres kararlarının tek satırlık
  kutusu, tek satır başlayıp içerik uzadıkça satır kaydırarak büyüyen kutuyla çizilir. Ayrıntı kaynağın başında.
Sıra bağımlılığı yok: bloklar yalnız kendi metinleriyle eklenir / kaldırılır; başka betiğin aradığı metne dokunmaz.
DATA'ya dokunmaz. Pratikte uygulamada en sonda, geri almada en önce (v26-tik-sabit ile aralarında sıra yok).

Kullanım:  python3 -I textgrow_ekle.py [html] [--undo]
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
HTML = ARGS[0] if ARGS else os.path.join(HERE, "..", "..", "web-proje-gelistirme.html")
UNDO = "--undo" in sys.argv
JS = open(os.path.join(HERE, "v26-textgrow.js"), encoding="utf-8").read().strip()
CSS = open(os.path.join(HERE, "v26-textgrow.css"), encoding="utf-8").read().strip()
for x in (JS, CSS):
    assert "</script" not in x and "</style" not in x and "<!--" not in x
PARTS = [('<style id="v26-textgrow">', '<style id="v26-mobile">', CSS, "</style>"),
         ('<script id="v26-textgrow">', '<script id="v26-area-dash">', JS, "</script>")]

s = open(HTML, encoding="utf-8", newline="").read()
st = [s.count(p[0]) for p in PARTS]
assert st in ([0, 0], [1, 1]), "v26-textgrow blokları yarım: %r" % st
applied = st == [1, 1]
if applied != UNDO:
    print("v26-textgrow " + ("uygulanmamış" if UNDO else "zaten uygulanmış") + "; değişiklik yok."); sys.exit(0)
for tag, anchor, body, close in PARTS:
    block = tag + "\n" + body + "\n" + close + "\n"
    if UNDO:
        assert s.count(block) == 1, tag + " bloğu kaynakla aynı değil"
        s = s.replace(block, "")
    else:
        assert s.count(anchor) == 1, anchor + " bulunamadı ya da birden çok"
        s = s.replace(anchor, block + anchor)
open(HTML, "w", encoding="utf-8", newline="").write(s)
print("v26-textgrow " + ("kaldırıldı" if UNDO else "eklendi") + ": " + HTML)
