# -*- coding: utf-8 -*-
"""Sosyal Paylaşım Kayıtları görsel / medya alanları (2026-12-29): öne çıkan görsel (blogdaki alanlar) ve "Dosyalar" listesi.
Kullanım: python3 -I docs/v26/sosyal_gorsel_ekle.py <html> [--undo] [--no-src]
- <style id="v26-social-gorsel"> / <script id="v26-social-gorsel"> ← docs/v26/v26-social-gorsel.{css,js} (betik v26-social'dan önce).
- v26-blog.js (ortak görsel yardımcıları window.BL.img olarak açılır; blog davranışı değişmez), v26-social.js, v26-social-plat.js ve
  v26-legal.js kaynaklarına ve HTML bloklarına küçük yamalar; her eski metin tam 1 kez.
- Sıra: sosyal_alan_ekle.py'DEN SONRA uygulanır; geri almada ondan ÖNCE (aynı satırların üstüne kurulur).
- --no-src: kaynak dosyalara yazmaz (test kopyası). Tekrar çalıştırılabilir."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

PATCHES = [
    ("v26-blog", "v26-blog.js", [
        ("function warn(p,r){", "function warn(p,r,noCover){"),
        ('return String(sv("mk_blog_cover")?', 'return !noCover&&String(sv("mk_blog_cover")?'),
        ("types,open:id=>OPEN.add(id)};", "types,open:id=>OPEN.add(id),img:{URL_IMG,fileFrom,preview,warn,meter:fm}};"),
    ]),
    ("v26-social", "v26-social.js", [
        ('["İçerik planı",ip],', '["İçerik planı",ip],...(window.SPG?[["Görsel / medya",SPG.section(id,r)]]:[]),'),
        ("if(window.SPX)SPX.onPut(id,p,d,k)}", "if(window.SPX)SPX.onPut(id,p,d,k);if(window.SPG)SPG.onPut(id,p,d,k)}"),
        ("if(window.SPX)SPX.imp(x,r);", "if(window.SPX)SPX.imp(x,r);if(window.SPG)SPG.imp(x,r);"),
        ('${window.SPX?SPX.promptLines():""}', '${window.SPX?SPX.promptLines():""}${window.SPG?SPG.promptLines():""}'),
        ('${window.SPX?SPX.rule(S):""}', '${window.SPX?SPX.rule(S):""}${window.SPG?SPG.rule(S):""}'),
        ("if(window.SPX)SPX.mark(o,id);return o})}", "if(window.SPG)SPG.put(o,r,B);if(window.SPX)SPX.mark(o,id);return o})}"),
    ]),
    ("v26-social-plat", "v26-social-plat.js", [
        ('if(p==="hukuk"||p==="cap"||p==="title"||p==="hook"||p==="cta"){', 'if(p==="hukuk"||p==="cap"||p==="title"||p==="hook"||p==="cta"||/^gorsel(Alt|Baslik|Altyazi|Aciklama)$/.test(p)){'),
    ]),
    ("v26-legal", "v26-legal.js", [
        ("...(window.SPX?SPX.texts(r):[])),ref2:r.ref", "...(window.SPX?SPX.texts(r):[]),...(window.SPG?SPG.texts(r):[])),ref2:r.ref"),
    ]),
]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def swap(t, pairs, name):
    for a, b in pairs:
        if UNDO:
            a, b = b, a
        done = t.count(b) == 1 and (a in b or a not in t)
        if done:
            continue
        if t.count(a) != 1:
            sys.exit("HATA (%s): tam 1 kez olmalı (%d): %s" % (name, t.count(a), a[:90]))
        t = t.replace(a, b)
    return t


s = read(p)
srcs = {}
for bid, fname, pairs in PATCHES:
    path = ROOT + "/docs/v26/" + fname
    src = read(path)
    new_src = swap(src, pairs, fname)
    m = list(re.finditer(r'<script id="%s">(.*?)</script>' % bid, s, flags=re.S))
    if len(m) != 1:
        sys.exit("HATA: blok tek olmalı: " + bid)
    body = swap(m[0].group(1), pairs, bid)
    s = s[:m[0].start(1)] + body + s[m[0].end(1):]
    srcs[path] = (src, new_src)

JS = read(ROOT + "/docs/v26/v26-social-gorsel.js").strip()
CSS = read(ROOT + "/docs/v26/v26-social-gorsel.css").strip()
for t in (JS, CSS):
    if "</script" in t.lower() or "</style" in t.lower() or "<!--" in t:
        sys.exit("HATA: kaynakta </script, </style ya da <!-- var")
for tag, body, anchor in (("style", CSS, '<style id="v26-mobile">'), ("script", JS, '<script id="v26-social">')):
    new = '<%s id="v26-social-gorsel">\n%s\n</%s>\n' % (tag, body, tag)
    m = re.search(r'<%s id="v26-social-gorsel">.*?</%s>\n?' % (tag, tag), s, flags=re.S)
    if m:
        s = s[:m.start()] + ("" if UNDO else new) + s[m.end():]
    elif not UNDO:
        if s.count(anchor) != 1:
            sys.exit("HATA: tek olmalı: " + anchor)
        s = s.replace(anchor, new + anchor)
if not UNDO and not (s.index('<script id="v26-blog">') < s.index('<script id="v26-social-gorsel">') < s.index('<script id="v26-social">')):
    sys.exit("HATA: betik sırası v26-blog < v26-social-gorsel < v26-social olmalı")

with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC:
    for path, (old, new) in srcs.items():
        if new != old:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
print("tamam%s · md5 %s · boyut %d" % (" (geri alındı)" if UNDO else "", hashlib.md5(s.encode("utf-8")).hexdigest(), len(s.encode("utf-8"))))
