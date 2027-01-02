# -*- coding: utf-8 -*-
"""Etkinlik aktivite CSV'sine anahtar kelime sütunu (2026-12-31, kullanıcı isteği: "Etkinlik CSV'sine de anahtar kelimeleri ekle").
CSV aktivite başına satırdır; anahtar kelimeler etkinliğe aittir (state.ip_events[id].kw, etkinlik_kelime_ekle.py). Son sütun
"Etkinlik anahtar kelimeleri" her aktivite satırında aynı değeri taşır (filtrelenebilsin diye). Hücre biçimi Kayıt dışa aktarımıyla
aynı (kayit_dis_kelime_ekle.py): her kelime ayrı satırda "kelime — Tür · Niyet · Öncelik · Durum · Hacim N · KD N · TBM N · Güven: X";
kelimesi boş satır yazılmaz, kelime yoksa hücre boş. Sütun her zaman vardır (başlık sabit kalsın).
Kullanım: python3 -I docs/v26/etkinlik_csv_kelime_ekle.py <html> [--undo] [--no-src]
- docs/v26/v26-events-arac.js kaynağına ve <script id="v26-events-arac"> bloğuna aynı yamalar, ayrı ayrı; her eski metin tam 1 kez.
  etkinlik_arac_ekle.py blok yerine kaynağı yazdığı için yeniden çalıştırılırsa da yama korunur (kaynak yamalı). Sıra bağımsız.
- --no-src: kaynak dosyaya yazmaz (test kopyası). Tekrar çalıştırılabilir."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

KWTEXT = ('\n/* anahtar kelimeler (etkinlik_csv_kelime_ekle.py) */\n'
          'const kwText=L=>(Array.isArray(L)?L:[]).filter(x=>x&&String(x.k||"").trim()).map(x=>{let s=f=>String(x[f]==null?"":x[f]).trim(),'
          'a=[x.tur,x.niyet,x.oncelik,x.durum].filter(Boolean).concat([["hacim","Hacim"],["zorluk","KD"],["cpc","TBM"]].filter(([f])=>s(f)).map(([f,l])=>l+" "+s(f)));'
          'if(x.guven)a.push("Güven: "+x.guven);return s("k")+(a.length?" — "+a.join(" · "):"")}).join("\\n");')

PAIRS = [
    ('"Karakter sınırı aşıldı mı"];',
     '"Karakter sınırı aşıldı mı","Etkinlik anahtar kelimeleri"];' + KWTEXT),
    ('function csv(id){let r=ET.store()[id];if(!r||why(id,r))return null;\n let rows=',
     'function csv(id){let r=ET.store()[id];if(!r||why(id,r))return null;\n let K=kwText(r.kw),rows='),
    ('over.length?"Evet: "+over.map(([x,n])=>`${x[0]} ${n}/${x[2]}`).join(", "):L.length?"Hayır":""]});',
     'over.length?"Evet: "+over.map(([x,n])=>`${x[0]} ${n}/${x[2]}`).join(", "):L.length?"Hayır":"",K]});'),
]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def swap(t, name):
    for a, b in PAIRS:
        if UNDO:
            a, b = b, a
        if t.count(b) == 1 and t.count(a) == (1 if a in b else 0):
            continue
        if t.count(a) != 1:
            sys.exit("HATA (%s): tam 1 kez olmalı (%d): %s" % (name, t.count(a), a[:90]))
        t = t.replace(a, b)
    return t


s = read(p)
spath = ROOT + "/docs/v26/v26-events-arac.js"
src = read(spath)
new_src = swap(src, "v26-events-arac.js")
m = list(re.finditer(r'<script id="v26-events-arac">(.*?)</script>', s, flags=re.S))
if len(m) != 1:
    sys.exit("HATA: v26-events-arac bloğu tek olmalı")
blk = swap(m[0].group(1), "v26-events-arac")
if "</script" in blk.lower() or "<!--" in blk:
    sys.exit("HATA: blokta </script ya da <!-- var")
s = s[:m[0].start(1)] + blk + s[m[0].end(1):]
with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC and new_src != src:
    with open(spath, "w", encoding="utf-8") as f:
        f.write(new_src)
print(("geri alındı" if UNDO else "uygulandı") + " · md5 " + hashlib.md5(s.encode("utf-8")).hexdigest())
