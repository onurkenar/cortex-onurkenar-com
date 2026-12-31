# -*- coding: utf-8 -*-
"""Etkinlik Kayıtları'na anahtar kelime tablosu (2026-12-31, kullanıcı isteği: "Etkinlik kayıtlarına da anahtar kelime tablosu ekle").
Blog ve sosyal paylaşım kayıtlarındaki tabloyla (blog_kelime_ekle.py, sosyal_kelime_ekle.py) aynı hücreler; değer state.ip_events[id].kw.
Kullanım: python3 -I docs/v26/etkinlik_kelime_ekle.py <html> [--undo] [--no-src]
- <script id="v26-events-kw"> ← docs/v26/v26-events-kw.js (v26-events'ten SONRA; window.ET'yi kullanır). CSS gerekmez (pr* sınıfları
  v26-products.css'te).
- v26-events.js kaynağına ve HTML bloğuna küçük kanca yamaları (filled, form bölümü, kural, plan aktarımı); blok kaynaktan farklıdır
  (gömülü plan verisi, sonraki katmanların ekleri), yamalar ikisine ayrı ayrı uygulanır; her eski metin tam 1 kez. etkinlik_ekle.py
  yeniden çalıştırılırsa bu betik yeniden uygulanmalı. Sıra bağımsız (diğer etkinlik katmanlarının satırlarına dokunmaz).
- --no-src: kaynak dosyaya yazmaz (test kopyası). Tekrar çalıştırılabilir."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

PAIRS = [
    ('function filled(r){return !!r&&Object.keys(r).some(k=>k!=="akt"&&String(r[k]||"").trim()!=="")}',
     'function filled(r){return !!r&&Object.keys(r).some(k=>k==="kw"?!!(window.EKW&&EKW.filled(r)):k!=="akt"&&String(r[k]||"").trim()!=="")}'),
    ('["Program ve içerik",prg],', '["Program ve içerik",prg],...(window.EKW?[["Anahtar kelimeler",EKW.section(id,r)]]:[]),'),
    ('${window.ETX?ETX.rule(S,ids):""}', '${window.ETX?ETX.rule(S,ids):""}${window.EKW?EKW.rule(S):""}'),
    (',ek)});return o});', ',ek)});if(window.EKW)EKW.put(o,r);return o});'),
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
spath = ROOT + "/docs/v26/v26-events.js"
src = read(spath)
new_src = swap(src, "v26-events.js")
m = list(re.finditer(r'<script id="v26-events">(.*?)</script>', s, flags=re.S))
if len(m) != 1:
    sys.exit("HATA: v26-events bloğu tek olmalı")
s = s[:m[0].start(1)] + swap(m[0].group(1), "v26-events") + s[m[0].end(1):]

JS = read(ROOT + "/docs/v26/v26-events-kw.js").strip()
if "</script" in JS.lower() or "<!--" in JS:
    sys.exit("HATA: kaynakta </script ya da <!-- var")
new = '<script id="v26-events-kw">\n%s\n</script>\n' % JS
old = re.search(r'<script id="v26-events-kw">.*?</script>\n?', s, flags=re.S)
if old:
    s = s[:old.start()] + ("" if UNDO else new) + s[old.end():]
elif not UNDO:
    m = re.search(r'<script id="v26-events">.*?</script>\n?', s, flags=re.S)
    s = s[:m.end()] + ("" if s[m.end() - 1] == "\n" else "\n") + new + s[m.end():]
with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC and new_src != src:
    with open(spath, "w", encoding="utf-8") as f:
        f.write(new_src)
print(("geri alındı" if UNDO else "uygulandı") + " · md5 " + hashlib.md5(s.encode("utf-8")).hexdigest())
