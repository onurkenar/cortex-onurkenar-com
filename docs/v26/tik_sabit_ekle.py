#!/usr/bin/env python3
"""Seçimde sayfa zıplaması düzeltmesi (2026-12-23). Yalnız görünüm (kaydırma konumu).

  <script id="v26-tik-sabit"> (v26-area-dash'ten hemen önce, kaynak v26-tik-sabit.js): karar kartına tıklayınca tıklanan öğe,
  bölüm yeniden çizilip geç gelen kutular eklenene kadar ekranda aynı yerde kalır. Ayrıntı kaynağın başında.
Sıra bağımlılığı yok: blok yalnız kendi metniyle eklenir / kaldırılır; başka betiğin aradığı metne dokunmaz.

Kullanım:  python3 -I tik_sabit_ekle.py [html] [--undo]
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
HTML = ARGS[0] if ARGS else os.path.join(HERE, "..", "..", "web-proje-gelistirme.html")
UNDO = "--undo" in sys.argv
JS = open(os.path.join(HERE, "v26-tik-sabit.js"), encoding="utf-8").read().strip()
assert "</script" not in JS and "<!--" not in JS
TAG, ANCHOR = '<script id="v26-tik-sabit">', '<script id="v26-area-dash">'
BLOCK = TAG + JS + "\n</script>\n"

s = open(HTML, encoding="utf-8", newline="").read()
applied = s.count(TAG) == 1
if applied != UNDO:
    print("v26-tik-sabit " + ("uygulanmamış" if UNDO else "zaten uygulanmış") + "; değişiklik yok."); sys.exit(0)
if UNDO:
    assert s.count(BLOCK) == 1, "betik bloğu kaynakla aynı değil"
    s = s.replace(BLOCK, "")
else:
    assert s.count(TAG) == 0 and s.count(ANCHOR) == 1, "v26-area-dash bulunamadı ya da birden çok"
    s = s.replace(ANCHOR, BLOCK + ANCHOR)
open(HTML, "w", encoding="utf-8", newline="").write(s)
print("v26-tik-sabit " + ("kaldırıldı" if UNDO else "eklendi") + ": " + HTML)
