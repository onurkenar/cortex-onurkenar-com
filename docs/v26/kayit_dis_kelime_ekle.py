# -*- coding: utf-8 -*-
"""Kayıt dışa aktarımına anahtar kelime sütunu (2026-12-31, kullanıcı isteği: "Kayıt dışa aktarımına anahtar kelime sütununu da ekle").
Blog ve Sosyal Paylaşım kayıtlarının kelime tablosu (r.kw; blog_kelime_ekle.py, sosyal_kelime_ekle.py) Excel / CSV / HTML / Markdown /
panoya kopyalamada "Anahtar kelimeler" sütunu olur (her kelime ayrı satırda: kelime — Tür · Niyet · Öncelik · Durum · Hacim · KD · TBM ·
Güven); önceden "Diğer: kw" sütununda ham JSON olarak çıkıyordu. Tam JSON dışa aktarımının geri yüklenmesi (restore) yalnız metin
değerleri alıyordu: kw dizisi artık temizlenerek geri yüklenir.
Kullanım: python3 -I docs/v26/kayit_dis_kelime_ekle.py <html> [--undo] [--no-src]
- v26-kayit-dis.js kaynağına ve HTML bloğuna tam-eşleşme yamaları (her eski metin tam 1 kez). kayit_dis_ekle.py'den SONRA uygulanır,
  geri almada ondan ÖNCE; kayit_dis_ekle.py yeniden çalıştırılırsa bu betik yeniden uygulanmalı. Tekrar çalıştırılabilir."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

KWTEXT = ('const KWF=["k","tur","niyet","oncelik","durum","hacim","zorluk","cpc","guven"];\n'
          '/* anahtar kelime tablosu (r.kw) → okunur metin; her kelime ayrı satır (kayit_dis_kelime_ekle.py) */\n'
          'function kwText(L){return (Array.isArray(L)?L:[]).filter(x=>x&&str(x.k).trim()).map(x=>{let a=[x.tur,x.niyet,x.oncelik,x.durum].filter(Boolean),'
          'b=[["hacim","Hacim"],["zorluk","KD"],["cpc","TBM"]].filter(([f])=>str(x[f]).trim()).map(([f,l])=>l+" "+str(x[f]).trim());'
          'if(x.guven)b.push("Güven: "+x.guven);a=a.concat(b);return str(x.k).trim()+(a.length?" — "+a.join(" · "):"")}).join("\\n")}\n')

PAIRS = [
    ('const pairs=L=>Object.fromEntries(L||[]);\n', 'const pairs=L=>Object.fromEntries(L||[]);\n' + KWTEXT),
    ('["anahtar","Odak anahtar kelime"],', '["anahtar","Odak anahtar kelime"],["kw","Anahtar kelimeler","long"],'),
    ('["dosyalar","Dosyalar","long"],["onay"', '["dosyalar","Dosyalar","long"],["kw","Anahtar kelimeler","long"],["onay"'),
    ('cols.forEach(([k,,t])=>{let v=r[k];', 'cols.forEach(([k,,t])=>{if(k==="kw"){vals[k]=kwText(r.kw);return}let v=r[k];'),
    ('let v=x[k];if(typeof v==="number"||v===true)v=v===true?"1":String(v);if(typeof v==="string"&&v!=="")r[k]=v});',
     'let v=x[k];if(k==="kw"){let L=(Array.isArray(v)?v:[]).filter(o=>o&&typeof o==="object"&&!Array.isArray(o)).map(o=>{let y={};KWF.forEach(f=>{let z=o[f];if(typeof z==="number")z=String(z);if(typeof z==="string"&&z.trim())y[f]=z});return y}).filter(y=>y.k);if(L.length)r.kw=L;return}'
     'if(typeof v==="number"||v===true)v=v===true?"1":String(v);if(typeof v==="string"&&v!=="")r[k]=v});'),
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
spath = ROOT + "/docs/v26/v26-kayit-dis.js"
src = read(spath)
new_src = swap(src, "v26-kayit-dis.js")
m = list(re.finditer(r'<script id="v26-kayit-dis">(.*?)</script>', s, flags=re.S))
if len(m) != 1:
    sys.exit("HATA: v26-kayit-dis bloğu tek olmalı")
body = swap(m[0].group(1), "v26-kayit-dis")
if "</script" in body.lower() or "<!--" in body:
    sys.exit("HATA: blokta </script ya da <!-- var")
s = s[:m[0].start(1)] + body + s[m[0].end(1):]
with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC and new_src != src:
    with open(spath, "w", encoding="utf-8") as f:
        f.write(new_src)
print(("geri alındı" if UNDO else "uygulandı") + " · md5 " + hashlib.md5(s.encode("utf-8")).hexdigest())
