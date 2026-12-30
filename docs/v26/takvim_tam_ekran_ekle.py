# -*- coding: utf-8 -*-
"""Takvim tam ekran düğmesi (2026-12-30).
Kullanım: python3 -I docs/v26/takvim_tam_ekran_ekle.py <html> [--undo]
- <style id="v26-cal-fs"> ← docs/v26/v26-cal-fs.css (v26-mobile stilinden önce),
  <script id="v26-cal-fs"> ← docs/v26/v26-cal-fs.js (v26-area-dash'ten önce; v26-calendar'dan sonra gelmeli).
- Yalnız kendi iki bloğunu ekler / yeniler / kaldırır; DATA'ya, takvim bloğuna ve öteki bloklara dokunmaz. Tekrar çalıştırılabilir."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO = "--undo" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


s = read(p)
for tag, ext, anchor in (("style", "css", '<style id="v26-mobile">'), ("script", "js", '<script id="v26-area-dash">')):
    m = re.search(r'<%s id="v26-cal-fs">.*?</%s>\n' % (tag, tag), s, flags=re.S)
    if UNDO:
        if m:
            s = s[:m.start()] + s[m.end():]
        continue
    src = read(ROOT + "/docs/v26/v26-cal-fs." + ext).strip()
    if "</script" in src.lower() or "<!--" in src or "</style" in src.lower() and tag == "style":
        sys.exit("HATA: kaynakta </script, </style ya da <!-- var")
    new = '<%s id="v26-cal-fs">\n%s\n</%s>\n' % (tag, src, tag)
    if m:
        s = s[:m.start()] + new + s[m.end():]
    else:
        if s.count(anchor) != 1:
            sys.exit("HATA: tek olmalı: " + anchor)
        s = s.replace(anchor, new + anchor)

if not UNDO and not 0 <= s.find('<script id="v26-calendar">') < s.find('<script id="v26-cal-fs">'):
    sys.exit("HATA: v26-cal-fs, v26-calendar'dan sonra olmalı (önce takvim_ekle.py)")
with open(p, "w", encoding="utf-8") as f:
    f.write(s)
print("tamam%s · md5 %s · boyut %d" % (" (geri alındı)" if UNDO else "", hashlib.md5(s.encode("utf-8")).hexdigest(), len(s.encode("utf-8"))))
