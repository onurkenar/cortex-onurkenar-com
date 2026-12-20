#!/usr/bin/env python3
"""Performans — kart önizlemelerini gerektikçe çizme (2026-12-19).

<script id="v26-perf-onizleme"> bloğunu v26-perf-ds'in önüne ekler. Başka bloğa kanca koymaz; kaynak dosya değiştirmez.
Geri alma sırası: perf_onizleme ve perf_menu (aralarında sıra yok) → perf_tasarim → sade_dil.

Kullanım:  python3 -I perf_onizleme_ekle.py [html] [--no-src] [--undo]
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
PATH = args[0] if args else os.path.join(ROOT, "web-proje-gelistirme.html")
JS = open(os.path.join(HERE, "v26-perf-onizleme.js"), encoding="utf-8").read().strip()
assert "</script" not in JS and "<!--" not in JS
TAG = '<script id="v26-perf-onizleme">'
BLOCK = TAG + "\n" + JS + "\n</script>"
HOOKS = []

def rep(s, old, new):
    n = s.count(old)
    assert n == 1, f"{n} kez geçiyor: {old[:90]!r}"
    return s.replace(old, new)

s = open(PATH, encoding="utf-8").read()
applied = s.count(TAG) == 1
if UNDO != applied:
    print("v26-perf-onizleme " + ("uygulanmamış" if UNDO else "zaten uygulanmış") + "; değişiklik yok."); sys.exit(0)
if UNDO:
    s = rep(s, BLOCK, "")
else:
    assert s.count('<script id="v26-perf-ds">') == 1, "önce perf_tasarim_ekle.py"
    A = '<script id="v26-perf-ds">'
    s = rep(s, A, BLOCK + A)
out = []
src = []
for fp in src:
    x = open(fp, encoding="utf-8").read()
    for old, new in HOOKS:
        x = rep(x, new, old) if UNDO else rep(x, old, new)
    out.append((fp, x))
for old, new in HOOKS:
    s = rep(s, new, old) if UNDO else rep(s, old, new)
open(PATH, "w", encoding="utf-8").write(s)
for fp, x in out:
    open(fp, "w", encoding="utf-8").write(x)
print(("geri alındı: " if UNDO else "uygulandı: ") + ", ".join([PATH] + [os.path.basename(fp) for fp, _ in out]))
