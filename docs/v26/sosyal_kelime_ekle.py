# -*- coding: utf-8 -*-
"""Sosyal Paylaşım Kayıtları'na anahtar kelime tablosu (2026-12-31, kullanıcı isteği: "Sosyal paylaşım kayıtlarına da anahtar kelime
tablosu ekle"). Blog kayıtlarındaki tabloyla (blog_kelime_ekle.py) aynı hücreler; değer state.ip_posts[id].kw.
Kullanım: python3 -I docs/v26/sosyal_kelime_ekle.py <html> [--undo] [--no-src]
- <script id="v26-social-kw"> ← docs/v26/v26-social-kw.js (v26-social'dan SONRA; window.SP'yi kullanır). CSS gerekmez (pr* sınıfları
  v26-products.css'te).
- v26-social.js kaynağına ve HTML bloğuna küçük kanca yamaları (form bölümü, filled, içe aktarma, prompt, kural, plan aktarımı); her eski
  metin tam 1 kez. sosyal_gorsel_ekle.py'nin SPG satırlarının üstüne kurulur: ondan SONRA uygulanır, geri almada ondan ÖNCE.
- --no-src: kaynak dosyaya yazmaz (test kopyası). Tekrar çalıştırılabilir."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

PAIRS = [
    ('function filled(r){return !!r&&Object.values(r).some(v=>String(v||"").trim()!=="")}',
     'function filled(r){return !!r&&Object.entries(r).some(([k,v])=>k==="kw"?!!(window.SKW&&SKW.filled(r)):String(v||"").trim()!=="")}'),
    ('...(window.SPG?[["Görsel / medya",SPG.section(id,r)]]:[]),',
     '...(window.SPG?[["Görsel / medya",SPG.section(id,r)]]:[]),...(window.SKW?[["Anahtar kelimeler",SKW.section(id,r)]]:[]),'),
    ("if(window.SPG)SPG.imp(x,r);", "if(window.SPG)SPG.imp(x,r);if(window.SKW)SKW.imp(x,r);"),
    ('${window.SPG?SPG.promptLines():""}', '${window.SPG?SPG.promptLines():""}${window.SKW?SKW.promptLines():""}'),
    ('${window.SPG?SPG.rule(S):""}', '${window.SPG?SPG.rule(S):""}${window.SKW?SKW.rule(S):""}'),
    ("if(window.SPG)SPG.put(o,r,B);", "if(window.SPG)SPG.put(o,r,B);if(window.SKW)SKW.put(o,r);"),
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
spath = ROOT + "/docs/v26/v26-social.js"
src = read(spath)
new_src = swap(src, "v26-social.js")
m = list(re.finditer(r'<script id="v26-social">(.*?)</script>', s, flags=re.S))
if len(m) != 1:
    sys.exit("HATA: v26-social bloğu tek olmalı")
s = s[:m[0].start(1)] + swap(m[0].group(1), "v26-social") + s[m[0].end(1):]

JS = read(ROOT + "/docs/v26/v26-social-kw.js").strip()
if "</script" in JS.lower() or "<!--" in JS:
    sys.exit("HATA: kaynakta </script ya da <!-- var")
new = '<script id="v26-social-kw">\n%s\n</script>\n' % JS
old = re.search(r'<script id="v26-social-kw">.*?</script>\n?', s, flags=re.S)
if old:
    s = s[:old.start()] + ("" if UNDO else new) + s[old.end():]
elif not UNDO:
    m = re.search(r'<script id="v26-social">.*?</script>\n?', s, flags=re.S)
    s = s[:m.end()] + ("" if s[m.end() - 1] == "\n" else "\n") + new + s[m.end():]
for t in (s,):
    pass
with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC and new_src != src:
    with open(spath, "w", encoding="utf-8") as f:
        f.write(new_src)
print(("geri alındı" if UNDO else "uygulandı") + " · md5 " + hashlib.md5(s.encode("utf-8")).hexdigest())
