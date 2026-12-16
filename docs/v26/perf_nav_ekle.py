#!/usr/bin/env python3
"""Performans Faz 1 — menü çizimi (2026-12-16).

Sol menü çiziminde shown() çağrılarını O(n²)'den doğrusala indirir:
  1. renderSideNav: karar düğmesinin data-search metnindeki gizli alt-karar etiketleri çizim başına bir kez,
     tek geçişte hazırlanır (eskiden her düğme için bütün alanlar taranıyordu): her gizli alan için showIf + showIfAny
     zincirindeki bütün alanlar aday, gerçek under(x, aday) ile süzülür — under()'ı genişleten bloklar (v26-mp) aynen geçerli.
  2. v26-ux-refresh grup sayaçları: bölüm başına görünür alan listesi bir kez çıkarılır.
  3. v26-perf bloğu: tek bir eşzamanlı çizim çağrısı (renderSideNav / renderFields / renderProgress / renderConfig)
     boyunca shown() önbelleği (en dış shown sarmalayıcısı).
  4. ocSwap (v26-field-types) state'i geçici değiştirirken önbelleği kapatır.

Kullanım:  python3 -I perf_nav_ekle.py [html]          uygula
           python3 -I perf_nav_ekle.py [html] --undo   geri al
Her eski metin dosyada tam 1 kez geçmelidir; tekrar çalıştırılırsa (zaten uygulanmışsa) dokunmadan çıkar.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
PATH = args[0] if args else os.path.join(ROOT, "web-proje-gelistirme.html")

JS = open(os.path.join(HERE, "v26-perf.js"), encoding="utf-8").read().strip()
BLOCK = '<script id="v26-perf">\n' + JS + '\n</script>\n'
ANCHOR = '<script id="v26-area-dash">'

EDITS = [
    # 1a. renderSideNav: gizli alt-kararlar haritası (çizim başına, tembel)
    ('let ca=curArea(),groups=[];sideNav.classList.remove("searching");',
     'let ca=curArea(),groups=[],HK=null,hk=id=>{if(!HK){HK={};let anc=x=>{let s=new Set(),seen=new Set(),walk=y=>{if(!y||seen.has(y.id))return;seen.add(y.id);[...(y.showIf||[]),...(y.showIfAny||[]).flat()].forEach(c=>{if(c&&c.field){s.add(c.field);walk(FI[c.field])}})};walk(x);return [...s]};F.forEach(x=>{if(!x.showIf&&!x.showIfAny)return;let a=anc(x);if(a.length&&!shown(x))a.forEach(k=>{if(under(x,k))(HK[k]=HK[k]||[]).push(x)})})}return HK[id]||[]};sideNav.classList.remove("searching");'),
    # 1b. data-search: her düğmede bütün alanları taramak yerine haritadan
    ('...F.filter(x=>!shown(x)&&under(x,f.id)).flatMap(x=>[x.label,x.en])',
     '...hk(f.id).flatMap(x=>[x.label,x.en])'),
    # 2. grup sayaçları: bölüm başına görünür alanlar bir kez
    ('renderSideNav=function(){_renderSideNav();\n sideNav.querySelectorAll(".navGroup").forEach(g=>{',
     'renderSideNav=function(){_renderSideNav();let GV=null,gv=s=>{if(!GV){GV={};F.forEach(f=>{if(shown(f)&&navF(f))(GV[f.section]=GV[f.section]||[]).push(f)})}return GV[s]||[]};\n sideNav.querySelectorAll(".navGroup").forEach(g=>{'),
    ('fs=F.filter(f=>shown(f)&&navF(f)&&secs.includes(f.section))',
     'fs=secs.flatMap(gv)'),
    # 4. ocSwap: geçici state değişikliğinde shown önbelleği kapalı
    ('state[f.id]=k;try{return fn.apply(self,args)}finally{state[f.id]=v}}',
     'let C=window.SH_C;window.SH_C=null;state[f.id]=k;try{return fn.apply(self,args)}finally{state[f.id]=v;window.SH_C=C}}'),
]

s = open(PATH, encoding="utf-8").read()
applied = s.count('<script id="v26-perf">') == 1

def rep(s, old, new):
    n = s.count(old)
    assert n == 1, f"{n} kez geçiyor: {old[:90]!r}"
    return s.replace(old, new)

if UNDO:
    if not applied:
        print("v26-perf uygulanmamış; değişiklik yok."); sys.exit(0)
    s = rep(s, BLOCK, "")
    for old, new in reversed(EDITS):
        s = rep(s, new, old)
else:
    if applied:
        print("v26-perf zaten uygulanmış; değişiklik yok."); sys.exit(0)
    for old, new in EDITS:
        s = rep(s, old, new)
    s = rep(s, ANCHOR, BLOCK + ANCHOR)

for bad in ("<!--",):
    assert JS.count(bad) == 0
open(PATH, "w", encoding="utf-8").write(s)
print(("geri alındı: " if UNDO else "uygulandı: ") + PATH)
