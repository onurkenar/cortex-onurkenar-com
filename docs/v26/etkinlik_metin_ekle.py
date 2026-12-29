# -*- coding: utf-8 -*-
"""Etkinlik Kayıtları aktivite metinleri (2026-12-29): her aktivite satırında salt okunur, doldurulmuş "Metinler" bölümü.
Kullanım: python3 -I docs/v26/etkinlik_metin_ekle.py <html> [--undo] [--no-src]
- <style id="v26-events-metin"> / <script id="v26-events-metin"> ← docs/v26/v26-events-metin.{css,js} (betik v26-events-plus ile
  v26-events arasında).
- v26-events.js kaynağına ve HTML bloğuna küçük yamalar (exportList tek etkinlik için de çalışır, ipucu metni); her eski metin
  tam 1 kez. Plan aktarımı değişmez.
- Sıra: etkinlik_alan_ekle.py'DEN SONRA uygulanır; geri almada ondan ÖNCE.
- --no-src: kaynak dosyalara yazmaz (test kopyası). Tekrar çalıştırılabilir."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

EVENTS = [
    ("function exportList(B){", "function exportList(B,only){"),
    ("let L=sorted().filter(id=>{let r=S[id],ok=", "let L=sorted().filter(id=>{if(only)return id===only;let r=S[id],ok="),
    ("Metinler (e-posta, gönderi, reklam) plan dosyasında", "Metinler (e-posta, gönderi, reklam) her aktivitenin altındaki “Metinler” bölümünde ve plan dosyasında"),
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
path = ROOT + "/docs/v26/v26-events.js"
src = read(path)
new_src = swap(src, EVENTS, "v26-events.js")
m = list(re.finditer(r'<script id="v26-events">(.*?)</script>', s, flags=re.S))
if len(m) != 1:
    sys.exit("HATA: blok tek olmalı: v26-events")
s = s[:m[0].start(1)] + swap(m[0].group(1), EVENTS, "v26-events") + s[m[0].end(1):]

JS = read(ROOT + "/docs/v26/v26-events-metin.js").strip()
CSS = read(ROOT + "/docs/v26/v26-events-metin.css").strip()
for t in (JS, CSS):
    if "</script" in t.lower() or "</style" in t.lower() or "<!--" in t:
        sys.exit("HATA: kaynakta </script, </style ya da <!-- var")
for tag, body, anchor in (("style", CSS, '<style id="v26-mobile">'), ("script", JS, '<script id="v26-events">')):
    new = '<%s id="v26-events-metin">\n%s\n</%s>\n' % (tag, body, tag)
    m = re.search(r'<%s id="v26-events-metin">.*?</%s>\n?' % (tag, tag), s, flags=re.S)
    if m:
        s = s[:m.start()] + ("" if UNDO else new) + s[m.end():]
    elif not UNDO:
        if s.count(anchor) != 1:
            sys.exit("HATA: tek olmalı: " + anchor)
        s = s.replace(anchor, new + anchor)
if not UNDO:
    if not (s.index('<script id="v26-events-plus">') < s.index('<script id="v26-events-metin">') < s.index('<script id="v26-events">')):
        sys.exit("HATA: betik sırası v26-events-plus < v26-events-metin < v26-events olmalı")
    if s.index('<style id="v26-events-metin">') < s.index('<style id="v26-events-plus">'):
        sys.exit("HATA: v26-events-metin stili v26-events-plus'tan sonra olmalı")

with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC and new_src != src:
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_src)
print("tamam%s · md5 %s · boyut %d" % (" (geri alındı)" if UNDO else "", hashlib.md5(s.encode("utf-8")).hexdigest(), len(s.encode("utf-8"))))
