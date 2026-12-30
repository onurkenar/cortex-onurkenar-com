# -*- coding: utf-8 -*-
"""Ürün / Hizmet Listesi'nde çapraz ürün ilişkisi (2026-12-30).
Kullanım: python3 -I docs/v26/urun_capraz_ekle.py <html> [--undo] [--no-src]   (--no-src: test kopyası, kaynaklara yazma)
- <style id="v26-urun-capraz"> ← docs/v26/v26-urun-capraz.css (v26-mobile stilinden önce),
  <script id="v26-urun-capraz"> ← docs/v26/v26-urun-capraz.js (v26-area-dash'ten önce; v26-urun-birlesik'ten sonra).
- v26-sku'ya iki yama (blok + docs/v26/v26-sku.js): kod değişince state.oc_cross taşınır, oradaki kod yeni kaleme verilmez.
- DATA'ya dokunmaz. Zincirde urun_birlesik_ekle.py'den SONRA uygulanır, geri almada ondan ÖNCE --undo. Tekrar çalıştırılabilir."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO = "--undo" in sys.argv
NOSRC = "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

# (eski, yeni)
PATCH = [
    ('pool().forEach(r=>{if(typeof r.prod==="string"&&M.has(r.prod)&&M.get(r.prod)!==r.prod){r.prod=M.get(r.prod);ch++}});\n return ch}',
     'pool().forEach(r=>{if(typeof r.prod==="string"&&M.has(r.prod)&&M.get(r.prod)!==r.prod){r.prod=M.get(r.prod);ch++}});\n'
     ' if(obj(state.oc_cross)){const to=c=>M.has(c)?M.get(c):c,N={};Object.keys(state.oc_cross).forEach(k=>{const n=to(k),v=(Array.isArray(state.oc_cross[k])?state.oc_cross[k]:[]).map(to);N[n]=[...new Set((N[n]||[]).concat(v))].filter(c=>c!==n)});\n'
     '  if(JSON.stringify(N)!==JSON.stringify(state.oc_cross)){state.oc_cross=N;ch++}}\n'
     ' return ch}'),
    ('kwRows().forEach(r=>see(r.s));pool().forEach(r=>see(r.prod));',
     'kwRows().forEach(r=>see(r.s));pool().forEach(r=>see(r.prod));Object.entries(obj(state.oc_cross)?state.oc_cross:{}).forEach(([k,v])=>[k].concat(v).forEach(see));'),
]


def die(m):
    sys.exit("HATA: " + m)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def patch(text, where):
    for old, new in PATCH:
        a, b = (new, old) if UNDO else (old, new)
        if text.count(b) == 1 and (UNDO is False or text.count(a) == 0):
            continue  # zaten istenen durumda
        if text.count(a) != 1:
            die("%s: %d eşleşme: %s" % (where, text.count(a), a[:80]))
        text = text.replace(a, b)
    return text


s = read(p)
m = re.search(r'<script id="v26-sku">\n.*?\n</script>\n', s, flags=re.S)
if not m:
    die("v26-sku bloğu yok (önce sku_esle_ekle.py)")
s = s[:m.start()] + patch(m.group(0), "v26-sku bloğu") + s[m.end():]

for tag, ext, anchor in (("style", "css", '<style id="v26-mobile">'), ("script", "js", '<script id="v26-area-dash">')):
    m = re.search(r'<%s id="v26-urun-capraz">\n.*?\n</%s>\n' % (tag, tag), s, flags=re.S)
    if UNDO:
        if m:
            s = s[:m.start()] + s[m.end():]
        continue
    src = read(ROOT + "/docs/v26/v26-urun-capraz." + ext).strip()
    if re.search(r"</script|</style|<!--", src, re.I):
        die("kaynakta </script, </style ya da <!-- var")
    new = '<%s id="v26-urun-capraz">\n%s\n</%s>\n' % (tag, src, tag)
    if m:
        s = s[:m.start()] + new + s[m.end():]
    else:
        if s.count(anchor) != 1:
            die("tek olmalı: " + anchor)
        s = s.replace(anchor, new + anchor)

if not UNDO and not 0 <= s.find('<script id="v26-urun-birlesik">') < s.find('<script id="v26-urun-capraz">'):
    die("v26-urun-capraz, v26-urun-birlesik'ten sonra olmalı (önce urun_birlesik_ekle.py)")

if not NOSRC:
    path = ROOT + "/docs/v26/v26-sku.js"
    old_src = read(path)
    new_src = patch(old_src, "v26-sku.js")
    if new_src != old_src:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new_src)
with open(p, "w", encoding="utf-8") as f:
    f.write(s)
print("tamam%s · md5 %s · boyut %d" % (" (geri alındı)" if UNDO else "", hashlib.md5(s.encode("utf-8")).hexdigest(), len(s.encode("utf-8"))))
