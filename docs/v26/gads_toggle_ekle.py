# -*- coding: utf-8 -*-
"""Google Ads açma / kapama dinleyicisi yalnız Ads kutusundaki grupları işler (2026-12-30): "data-gid" Hukuk genel değerlendirme
kayıtlarında da var; kayıt açılınca konsolda TypeError çıkıyordu.
Kullanım: python3 -I docs/v26/gads_toggle_ekle.py <html> [--undo] [--no-src]
- v26-gads.js kaynağına ve HTML bloğuna tek yama; eski metin tam 1 kez. Sıra bağımlılığı yok, tekrar çalıştırılabilir.
- --no-src: kaynak dosyaya yazmaz (test kopyası)."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]
OLD = "else if(d.dataset.gid){let gid=d.dataset.gid,"
NEW = 'else if(d.dataset.gid&&d.closest(".gaBox")){let gid=d.dataset.gid,'


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def swap(t, name):
    a, b = (NEW, OLD) if UNDO else (OLD, NEW)
    if t.count(b) == 1 and t.count(a) == 0:
        return t
    if t.count(a) != 1 or t.count(b) != 0:
        sys.exit("HATA (%s): eski metin tam 1, yeni metin 0 kez olmalı (%d/%d)" % (name, t.count(a), t.count(b)))
    return t.replace(a, b)


s = read(p)
path = ROOT + "/docs/v26/v26-gads.js"
src = read(path)
new_src = swap(src, "v26-gads.js")
m = list(re.finditer(r'<script id="v26-gads">(.*?)</script>', s, flags=re.S))
if len(m) != 1:
    sys.exit("HATA: blok tek olmalı: v26-gads")
s = s[:m[0].start(1)] + swap(m[0].group(1), "v26-gads") + s[m[0].end(1):]
with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC and new_src != src:
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_src)
print("tamam%s · md5 %s · boyut %d" % (" (geri alındı)" if UNDO else "", hashlib.md5(s.encode("utf-8")).hexdigest(), len(s.encode("utf-8"))))
