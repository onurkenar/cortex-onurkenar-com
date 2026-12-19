#!/usr/bin/env python3
"""Performans — bölüm çizimi (2026-12-18, Tasarım Stili görevi).

<script id="v26-perf-ds"> bloğunu v26-area-dash'ten önce ekler ve üç yere kanca koyar (her biri tam eşleşme, tek kez):
  1. v26-fieldtools: toplu prompt boyut önbelleğinin sürümü (STV) yalnız state değişince artar (window.ftStateSig).
  2. v26-fieldtools: secFields(bölüm) sonucu bölüm başına bir kez hesaplanır (F ve navF çalışırken değişmez).
  3. v26-sade-dil: terim işaretleme bütçesi art arda gelen taramalarda paylaşılır, kuyruk tekrarsız (window.sdBudget …).
Kancalar kaynak dosyalara da yazılır (v26-fieldtools.js: 1–2, v26-sade-dil.js: 3): karar_araclari_ekle.py / sade_dil_ekle.py
bloklarını bu dosyalardan yeniden eklediğinde kanca kaybolmasın. --no-src yalnız HTML'e uygular. Ayrıntı: v26-perf-ds.js başındaki not.
Zincir: sade_dil_ekle.py ya da karar_araclari_ekle.py --undo edilecekse önce bu betik --undo edilir.

Kullanım:  python3 -I perf_tasarim_ekle.py [html] [--no-src]          uygula
           python3 -I perf_tasarim_ekle.py [html] [--no-src] --undo   geri al
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
PATH = args[0] if args else os.path.join(ROOT, "web-proje-gelistirme.html")

JS = open(os.path.join(HERE, "v26-perf-ds.js"), encoding="utf-8").read().strip()
assert "</script" not in JS and "<!--" not in JS
BLOCK = '<script id="v26-perf-ds">\n' + JS + '\n</script>'
A = '<script id="v26-area-dash">'
EDITS = [
    ('if(n==="renderProgress")STV++;',
     'if(n==="renderProgress"&&(typeof window.ftStateSig!=="function"||window.ftStateSig()))STV++;'),
    ('const secFields=s=>F.filter(f=>f.section===s.id&&nav(f));',
     'const SFC=new Map();const secFields=s=>{let r=SFC.get(s.id);if(!r){r=F.filter(f=>f.section===s.id&&nav(f));SFC.set(s.id,r)}return r};'),
    ('let t0=NOW(),late=false;root.querySelectorAll(FB_SEL).forEach(el=>{if(el.dataset.sd)return;if(!late&&NOW()-t0<8)deco(el);else{late=true;DQ.push(el)}});',
     'let t0=NOW(),late=false,BG=typeof window.sdBudget==="function"?window.sdBudget():8;root.querySelectorAll(FB_SEL).forEach(el=>{if(el.dataset.sd)return;if(!late&&NOW()-t0<BG)deco(el);else{late=true;if(!(typeof window.sdQd==="function"&&window.sdQd(el)))DQ.push(el)}});if(typeof window.sdBudgetUse==="function")window.sdBudgetUse(NOW()-t0);'),
    (A, BLOCK + A),
]

SRC = [] if "--no-src" in sys.argv else [(os.path.join(HERE, "v26-fieldtools.js"), [0, 1]), (os.path.join(HERE, "v26-sade-dil.js"), [2])]

s = open(PATH, encoding="utf-8").read()
applied = s.count('<script id="v26-perf-ds">') == 1

def rep(s, old, new):
    n = s.count(old)
    assert n == 1, f"{n} kez geçiyor: {old[:90]!r}"
    return s.replace(old, new)

if UNDO:
    if not applied:
        print("v26-perf-ds uygulanmamış; değişiklik yok."); sys.exit(0)
    for old, new in reversed(EDITS):
        s = rep(s, new, old)
else:
    if applied:
        print("v26-perf-ds zaten uygulanmış; değişiklik yok."); sys.exit(0)
    for old, new in EDITS:
        s = rep(s, old, new)
# Kaynak dosyalar: önce hepsini denetle, sonra yaz (yarım uygulama olmasın)
out = []
for fp, idx in SRC:
    x = open(fp, encoding="utf-8").read()
    for i in idx:
        old, new = EDITS[i]
        x = rep(x, new, old) if UNDO else rep(x, old, new)
    out.append((fp, x))
open(PATH, "w", encoding="utf-8").write(s)
for fp, x in out:
    open(fp, "w", encoding="utf-8").write(x)
print(("geri alındı: " if UNDO else "uygulandı: ") + ", ".join([PATH] + [os.path.basename(fp) for fp, _ in out]))
