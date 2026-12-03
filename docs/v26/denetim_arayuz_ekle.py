#!/usr/bin/env python3
"""SEO Denetimi arayüz geliştirmesini kurar (2026-12-03).

Kullanım: python3 -I docs/v26/denetim_arayuz_ekle.py web-proje-gelistirme.html

- docs/v26/v26-audit.css → <style id="v26-audit"> (<style id="v26-mobile">'dan önce)
- docs/v26/v26-audit.js  → <script id="v26-audit"> (<script id="v26-mobile">'dan önce; ana betikten sonra)
- Ana betikte auPrompt'un rapor bölümü (rp) au_report'a bağlanır (son au_* bölümü artık au_findings).
- Denetim bulguları ayrı bölümdedir (SEO Denetimi › Denetim Bulguları, au_findings — veri denetim_guncelle.py'de).
- Adım Adım Kılavuz'daki düzeltme promptu bulgu varsa window.auFixPrompt'tan gelir
  (docs/v26/v26-guide.js ve HTML'deki v26-guide bloğu aynı tam eşleşmeyle güncellenir).
Bloklar varsa yerinde yenilenir; tekrar çalıştırılabilir.
"""
import hashlib, os, re, sys

if len(sys.argv) != 2:
    sys.exit("kullanım: denetim_arayuz_ekle.py <html>")
H = sys.argv[1]
D = os.path.dirname(os.path.abspath(__file__))
css = open(os.path.join(D, "v26-audit.css"), encoding="utf-8").read().strip()
js = open(os.path.join(D, "v26-audit.js"), encoding="utf-8").read().strip()
for t in (css, js):
    if "</script" in t.lower() or "</style" in t.lower():
        sys.exit("HATA: kaynakta kapanış etiketi var")
s = open(H, encoding="utf-8").read()


def put(s, tag, bid, body, before):
    blk = f'<{tag} id="{bid}">{body}</{tag}>'
    m = re.search(rf'<{tag} id="{bid}">.*?</{tag}>', s, re.S)
    if m:
        return s[:m.start()] + blk + s[m.end():]
    anchor = f'<{tag} id="{before}">'
    if s.count(anchor) != 1:
        sys.exit("HATA: bağlantı noktası yok: " + anchor)
    k = s.index(anchor)
    return s[:k] + blk + "\n" + s[k:]


s = put(s, "style", "v26-audit", "\n" + css + "\n", "v26-mobile")
s = put(s, "script", "v26-audit", "\n" + js + "\n", "v26-mobile")

GUIDE = [
    ('fix:{t:"Düzeltme promptu",f:()=>FIX},',
     'fix:{t:"Düzeltme promptu",f:()=>(typeof window.auFixPrompt==="function"&&window.auFixPrompt(true))||FIX},'),
    ('<p>Raporu okuyun; ardından düzeltme promptunu aynı sohbete yapıştırın. Claude önce en kritik (P0, P1) bulguları düzeltir. Bulgu dosyasını SEO Denetimi › Denetim Raporu & Prompt › Denetim bulguları kutusuna aktardıysanız prompt açık bulguları kimlikleriyle listeler.</p>',
     '<p>Raporu okuyun; ardından düzeltme promptunu aynı sohbete yapıştırın. Claude önce en kritik (P0, P1) bulguları düzeltir. Bulgu dosyasını SEO Denetimi › Denetim Bulguları bölümüne aktardıysanız prompt açık bulguları kimlikleriyle listeler.</p>'),
]
# eski kurulum metni (2026-12-03 ilk sürüm) önce ara metne, sonra yukarıdaki satırla son metne çevrilir
GUIDE0 = [('<p>Raporu okuyun; ardından düzeltme promptunu aynı sohbete yapıştırın. Claude önce en kritik (P0, P1) bulguları düzeltir.</p>',
           '<p>Raporu okuyun; ardından düzeltme promptunu aynı sohbete yapıştırın. Claude önce en kritik (P0, P1) bulguları düzeltir. Bulgu dosyasını SEO Denetimi › Denetim Raporu & Prompt › Denetim bulguları kutusuna aktardıysanız prompt açık bulguları kimlikleriyle listeler.</p>')]


def guide(txt, name):
    for old, new in GUIDE0:
        if txt.count(old) == 1:
            txt = txt.replace(old, new)
    for old, new in GUIDE:
        if txt.count(new) == 1:
            continue
        if txt.count(old) != 1:
            sys.exit(f"HATA: {name}: kılavuz metni bulunamadı: {old[:50]}")
        txt = txt.replace(old, new)
    return txt


# ana betik: denetim promptunun rapor bölümü son au_* bölümü değil au_report'tur (son bölüm 2026-12-03'ten beri
# kararsız au_findings Denetim Bulguları)
RP_OLD = 'rp=secs[secs.length-1],L=[]'
RP_NEW = 'rp=SI.au_report||secs[secs.length-1],L=[]'
if s.count(RP_NEW) != 1:
    if s.count(RP_OLD) != 1:
        sys.exit("HATA: auPrompt rapor bölümü kancası bulunamadı")
    s = s.replace(RP_OLD, RP_NEW)

gp = os.path.join(D, "v26-guide.js")
g = open(gp, encoding="utf-8").read()
g2 = guide(g, "v26-guide.js")
if g2 != g:
    open(gp, "w", encoding="utf-8").write(g2)
s = guide(s, "html")

open(H, "w", encoding="utf-8").write(s)
print("md5", hashlib.md5(s.encode("utf-8")).hexdigest())
