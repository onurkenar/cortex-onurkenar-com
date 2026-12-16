#!/usr/bin/env python3
"""Performans Faz 2 — kural ve prompt üretimini erteleme (2026-12-16).

<script id="v26-rules-lazy"> bloğunu ana betikten hemen sonra (v26-ux-refresh-js'ten önce) ekler: temel renderRules'un
metin üretimi (Claude promptu + Proje Kuralları HTML'i) Kurallar sayfası açılana ya da master.value okunana kadar ertelenir;
ocSync ve bütün renderRules kancaları her çağrıda eskisi gibi çalışır. Ayrıntı: v26-rules-lazy.js başındaki not.

Kullanım:  python3 -I perf_kural_ekle.py [html]          uygula
           python3 -I perf_kural_ekle.py [html] --undo   geri al
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
PATH = args[0] if args else os.path.join(ROOT, "web-proje-gelistirme.html")

JS = open(os.path.join(HERE, "v26-rules-lazy.js"), encoding="utf-8").read().strip()
assert "</script" not in JS and "<!--" not in JS
BLOCK = '<script id="v26-rules-lazy">\n' + JS + '\n</script>'
OLD = 'pfRestore();</script><script id="v26-ux-refresh-js">'
NEW = 'pfRestore();</script>' + BLOCK + '<script id="v26-ux-refresh-js">'

s = open(PATH, encoding="utf-8").read()
applied = s.count('<script id="v26-rules-lazy">') == 1

def rep(s, old, new):
    n = s.count(old)
    assert n == 1, f"{n} kez geçiyor: {old[:90]!r}"
    return s.replace(old, new)

if UNDO:
    if not applied:
        print("v26-rules-lazy uygulanmamış; değişiklik yok."); sys.exit(0)
    s = rep(s, NEW, OLD)
else:
    if applied:
        print("v26-rules-lazy zaten uygulanmış; değişiklik yok."); sys.exit(0)
    s = rep(s, OLD, NEW)
open(PATH, "w", encoding="utf-8").write(s)
print(("geri alındı: " if UNDO else "uygulandı: ") + PATH)
