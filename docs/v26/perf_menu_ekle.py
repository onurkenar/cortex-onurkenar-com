#!/usr/bin/env python3
"""Performans — sol menüyü gereksiz çizmeme ve toplu prompt kartının boyutu (2026-12-19).

<script id="v26-perf-menu"> bloğunu v26-perf-ds'in önüne ekler ve v26-fieldtools'a iki kanca koyar:
  1. bulkCard(): kart çizilmeden önce state imzası denetlenir (stvSync) — boyut bir çizim geriden gelmez.
  2. areaDeco(): dashboard kutusu 20 değişiklikte bir değil, state değişince yenilenir.
Kancalar docs/v26/v26-fieldtools.js'e de yazılır; --no-src yalnız HTML'e uygular. window.ftStateSig gerekir (perf_tasarim_ekle.py).
Geri alma sırası: perf_onizleme ve perf_menu (aralarında sıra yok) → perf_tasarim → sade_dil.

Kullanım:  python3 -I perf_menu_ekle.py [html] [--no-src] [--undo]
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
PATH = args[0] if args else os.path.join(ROOT, "web-proje-gelistirme.html")
JS = open(os.path.join(HERE, "v26-perf-menu.js"), encoding="utf-8").read().strip()
assert "</script" not in JS and "<!--" not in JS
TAG = '<script id="v26-perf-menu">'
BLOCK = TAG + "\n" + JS + "\n</script>"
HOOKS = [
    ('function bulkCard(sid){let I=info(sid);',
     'function stvSync(){if(typeof window.ftStateSig==="function"&&window.ftStateSig())STV++}\nfunction bulkCard(sid){stvSync();let I=info(sid);'),
    ('let side=ad.querySelector(".ovSide");if(!side)return;let a=st.area,old=side.querySelector(".ftAreaBox"),A=areaInfo(a),sig=a+"|"+A.n+"|"+A.open+"|"+BULK_OPEN+"|"+Math.floor(STV/20);',
     'let side=ad.querySelector(".ovSide");if(!side)return;stvSync();let a=st.area,old=side.querySelector(".ftAreaBox"),A=areaInfo(a),sig=a+"|"+A.n+"|"+A.open+"|"+BULK_OPEN+"|"+(typeof window.ftStateSig==="function"?STV:Math.floor(STV/20));'),
]

def rep(s, old, new):
    n = s.count(old)
    assert n == 1, f"{n} kez geçiyor: {old[:90]!r}"
    return s.replace(old, new)

s = open(PATH, encoding="utf-8").read()
applied = s.count(TAG) == 1
if UNDO != applied:
    print("v26-perf-menu " + ("uygulanmamış" if UNDO else "zaten uygulanmış") + "; değişiklik yok."); sys.exit(0)
if UNDO:
    s = rep(s, BLOCK, "")
else:
    assert s.count('<script id="v26-perf-ds">') == 1, "önce perf_tasarim_ekle.py"
    A = '<script id="v26-perf-ds">'
    s = rep(s, A, BLOCK + A)
out = []
src = [] if "--no-src" in sys.argv else [os.path.join(HERE, "v26-fieldtools.js")]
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
