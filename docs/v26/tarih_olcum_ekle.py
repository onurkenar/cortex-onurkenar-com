# -*- coding: utf-8 -*-
"""İçerik Planlama › Ölçüm'de tarih gösterimi GG.AA.YYYY (2026-12-30): rapor günleri listesi, takipçi ölçüm tarihi ve
"Ek raporlar" kutusu. Yalnız görünüm; state / JSON / plan dosyası / kural metni ISO kalır.
Kullanım: python3 -I docs/v26/tarih_olcum_ekle.py <html> [--undo] [--no-src]
- docs/v26/v26-measure.js ve <script id="v26-measure"> bloğuna küçük yamalar; her eski metin tam 1 kez.
- Sıra: tarih_ekle.py'den sonra (window.TRD gerekir); geri almada tarih_ekle.py --undo'sundan ÖNCE.
  olcum_ekle.py yamalı kaynaktan bloğu yenilediği için onunla sıra bağımlılığı yok.
- --no-src: kaynak dosyaya yazmaz (test kopyası). Tekrar çalıştırılabilir."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

PATCHES = [
    # yardımcılar
    ('URE=/^https?:\\/\\//i;\n',
     'URE=/^https?:\\/\\//i;\n'
     '/* Ek raporlar kutusu: satır başındaki tarih GG.AA.YYYY görünür, state\'e ISO yazılır (geçersiz tarih olduğu gibi kalır). */\n'
     'const dLines=(v,f)=>String(v||"").replace(/^([ \\t]*)([0-9][0-9.\\-]*)(?=[ \\t]*(?:\\||\\r?$))/gm,(m,a,d)=>a+f(d));\n'
     'const trLines=v=>dLines(v,d=>{let s=TRD.fmt(d);return s!==d&&TRD.iso(s)===d?s:d}),isoLines=v=>dLines(v,d=>TRD.iso(d));\n'),
    # takipçi ölçüm tarihi
    ('value="${E(T.tarih||(pr?pr[0]:""))}" placeholder="YYYY-AA-GG"',
     'value="${E(TRD.fmt(T.tarih||(pr?pr[0]:"")))}" placeholder="GG.AA.YYYY"'),
    # ek raporlar kutusu
    ('"Ek raporlar (her satıra: YYYY-AA-GG | rapor adı; kampanya sonu raporları dahil)","area",R.ekstra)',
     '"Ek raporlar (her satıra: GG.AA.YYYY | rapor adı; kampanya sonu raporları dahil)","area",trLines(R.ekstra))'),
    # rapor günleri listesi
    ('<li><code>${E(x.d)}</code> ${E(x.ad)}</li>', '<li><code>${E(TRD.fmt(x.d))}</code> ${E(x.ad)}</li>'),
    # yazarken ISO'ya çevir
    ('put(t.dataset.f,JSON.parse(t.dataset.r),t.dataset.m,t.value)},true);',
     'put(t.dataset.f,JSON.parse(t.dataset.r),t.dataset.m,t.dataset.m==="ekstra"?isoLines(t.value):t.value)},true);'),
    # kutudan çıkınca biçimi düzelt
    ('t.matches("select[data-f]"))t.dispatchEvent(new Event("input",{bubbles:true}))},true);',
     't.matches("select[data-f]"))t.dispatchEvent(new Event("input",{bubbles:true}));'
     'else if(t.closest&&t.closest(".msBox")&&t.matches(\'textarea[data-m="ekstra"]\'))t.value=trLines(isoLines(t.value))},true);'),
    # uyarı metni
    ("Takipçi ölçüm tarihi YYYY-AA-GG biçiminde değil", "Takipçi ölçüm tarihi GG.AA.YYYY biçiminde değil"),
]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def swap(t, name):
    for a, b in PATCHES:
        if UNDO:
            a, b = b, a
        if t.count(b) == 1 and (t.count(a) == 0 or (a in b and t.count(a) == 1)):
            continue
        if t.count(a) != 1 or (t.count(b) != 0 and b not in a):
            sys.exit("HATA (%s): eski metin tam 1, yeni metin 0 kez olmalı (%d/%d): %s" % (name, t.count(a), t.count(b), a[:90]))
        t = t.replace(a, b)
    if "</script" in t.lower() or "<!--" in t:
        sys.exit("HATA (%s): </script ya da <!-- var" % name)
    return t


s = read(p)
if not UNDO and s.count('<script id="v26-tarih">') != 1:
    sys.exit("HATA: önce tarih_ekle.py uygulanmalı (v26-tarih bloğu yok)")
path = ROOT + "/docs/v26/v26-measure.js"
src = read(path)
new_src = swap(src, "v26-measure.js")
m = list(re.finditer(r'<script id="v26-measure">(.*?)</script>', s, flags=re.S))
if len(m) != 1:
    sys.exit("HATA: blok tek olmalı: v26-measure")
s = s[:m[0].start(1)] + swap(m[0].group(1), "v26-measure") + s[m[0].end(1):]

with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC and new_src != src:
    with open(path, "w", encoding="utf-8") as f:
        f.write(new_src)
print("tamam%s · md5 %s · boyut %d" % (" (geri alındı)" if UNDO else "", hashlib.md5(s.encode("utf-8")).hexdigest(), len(s.encode("utf-8"))))
