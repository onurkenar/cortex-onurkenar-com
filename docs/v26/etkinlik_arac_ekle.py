# -*- coding: utf-8 -*-
"""Etkinlik Kayıtları araçları (2026-12-29): "Etkinliği kopyala" ve "Aktiviteleri CSV indir".
Kullanım: python3 -I docs/v26/etkinlik_arac_ekle.py <html> [--undo] [--no-src]
- <style id="v26-events-arac"> / <script id="v26-events-arac"> ← docs/v26/v26-events-arac.{css,js} (betik v26-events-metin ile
  v26-events arasında).
- v26-events.js ve v26-events-metin.js kaynaklarına ve HTML bloklarına küçük yamalar (kayıt üstü düğme kancası; nextId / commit /
  FAZ / KAN ve ETM dışa açılır); her eski metin tam 1 kez. Plan aktarımı değişmez.
- Sıra: etkinlik_metin_ekle.py'DEN SONRA uygulanır; geri almada ondan ÖNCE.
- --no-src: kaynak dosyalara yazmaz (test kopyası). Tekrar çalıştırılabilir."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

PATCHES = [
    ("v26-events", "v26-events.js", [
        ('return [["Bilgi",bil],', 'return (window.ETA?ETA.bar(id,r):"")+[["Bilgi",bil],'),
        ("window.ET={store,sorted,acts,cal,open:id=>OPEN.add(id)};", "window.ET={store,sorted,acts,cal,open:id=>OPEN.add(id),nextId,commit,FAZ,KAN};"),
    ]),
    ("v26-events-metin", "v26-events-metin.js", [
        ("const _prog=ETX.prog;", "window.ETM={data,clen};\nconst _prog=ETX.prog;"),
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
    s = s[:m[0].start(1)] + swap(m[0].group(1), pairs, bid) + s[m[0].end(1):]
    srcs[path] = (src, new_src)

JS = read(ROOT + "/docs/v26/v26-events-arac.js").strip()
CSS = read(ROOT + "/docs/v26/v26-events-arac.css").strip()
for t in (JS, CSS):
    if "</script" in t.lower() or "</style" in t.lower() or "<!--" in t:
        sys.exit("HATA: kaynakta </script, </style ya da <!-- var")
for tag, body, anchor in (("style", CSS, '<style id="v26-mobile">'), ("script", JS, '<script id="v26-events">')):
    new = '<%s id="v26-events-arac">\n%s\n</%s>\n' % (tag, body, tag)
    m = re.search(r'<%s id="v26-events-arac">.*?</%s>\n?' % (tag, tag), s, flags=re.S)
    if m:
        s = s[:m.start()] + ("" if UNDO else new) + s[m.end():]
    elif not UNDO:
        if s.count(anchor) != 1:
            sys.exit("HATA: tek olmalı: " + anchor)
        s = s.replace(anchor, new + anchor)
if not UNDO and not (s.index('<script id="v26-events-metin">') < s.index('<script id="v26-events-arac">') < s.index('<script id="v26-events">')):
    sys.exit("HATA: betik sırası v26-events-metin < v26-events-arac < v26-events olmalı")

with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC:
    for path, (old, new) in srcs.items():
        if new != old:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
print("tamam%s · md5 %s · boyut %d" % (" (geri alındı)" if UNDO else "", hashlib.md5(s.encode("utf-8")).hexdigest(), len(s.encode("utf-8"))))
