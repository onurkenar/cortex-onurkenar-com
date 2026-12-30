#!/usr/bin/env python3
"""Ürün ve Hizmet Kayıtları'nda "Hedef kitle" alanını Hedef Kitle persona kartlarıyla eşleştirme (2026-12-30, kullanıcı isteği).

- <style id="v26-prod-kitle"> ← docs/v26/v26-prod-kitle.css (v26-mobile stilinden önce),
  <script id="v26-prod-kitle"> ← docs/v26/v26-prod-kitle.js (v26-mobile betiğinden önce; v26-initfix ilk çizimi yeniler).
- v26-products.js'e (hem HTML bloğu hem kaynak) dört kanca + window.prFill: seçici, doluluk yüzdesi, plan dosyasındaki
  hedefKitle, kayıt kuralının sonuna kitle cümlesi. Seçimi olmayan kayıtta çıktı öncekiyle aynıdır. DATA değişmez.

Kullanım:  python3 -I docs/v26/urun_kitle_ekle.py <html> [--undo] [--no-src]
sku_ekle.py'den sonra uygulanır (kancalar onun değiştirdiği satırlara dokunmaz). Tekrar çalıştırılabilir.
--no-src: yalnız HTML (test kopyası); docs/v26 kaynaklarına yazmaz.
"""
import hashlib, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))

# v26-products.js: (eski, yeni) — her biri tam 1 kez bulunmalı
CODE = [
    ('return inp(k,p,l,kind,g(p),o)}).join("")',
     'return inp(k,p,l,kind,g(p),o)+(p==="hedefKitle"&&window.PKT?window.PKT.html(k,r):"")}).join("")'),
    ('P.forEach(p=>{c++;if(String(r[p]||"").trim())n++});',
     'P.forEach(p=>{c++;if(String(r[p]||"").trim()||(p==="hedefKitle"&&window.PKT&&window.PKT.live(r).length))n++});'),
    ('if(g("hedefKitle"))o.hedefKitle=lines(r.hedefKitle);',
     '{let hk=window.PKT?window.PKT.merge(r):lines(r.hedefKitle);if(hk.length)o.hedefKitle=hk}'),
    ('kayıtta olmayan rakam, fiyat ya da müşteri adı eklenmez.`}',
     'kayıtta olmayan rakam, fiyat ya da müşteri adı eklenmez.${window.PKT?window.PKT.sentence():""}`}'),
    ('window.prItems=items;window.prExport=exportList;window.prKwMig=kwMig;',
     'window.prItems=items;window.prExport=exportList;window.prKwMig=kwMig;window.prFill=fillPct;'),
]


def die(m):
    sys.exit("HATA: " + m)


def swap(t, undo, what):
    for old, new in CODE:
        a, b = (new, old) if undo else (old, new)
        if t.count(b) == 1 and (a in b or a not in t):  # zaten istenen durumda
            continue
        if t.count(a) != 1:
            die("%s: %d eşleşme: %s" % (what, t.count(a), a[:70]))
        t = t.replace(a, b)
    return t


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        die("kullanım: urun_kitle_ekle.py <html> [--undo] [--no-src]")
    path, undo, nosrc = args[0], "--undo" in sys.argv, "--no-src" in sys.argv
    t = open(path, encoding="utf-8").read()
    m = list(re.finditer(r'<script id="v26-products">\n.*?</script>\n', t, re.S))
    if len(m) != 1:
        die('blok bir kez bulunmalı: <script id="v26-products">')
    a, b = m[0].span()
    t = t[:a] + swap(t[a:b], undo, "HTML v26-products") + t[b:]
    for tag, ext, anchor in (("style", "css", '<style id="v26-mobile">'), ("script", "js", '<script id="v26-mobile">')):
        x = re.search(r'<%s id="v26-prod-kitle">.*?</%s>\n' % (tag, tag), t, re.S)
        if undo:
            if x:
                t = t[:x.start()] + t[x.end():]
            continue
        src = open(os.path.join(HERE, "v26-prod-kitle." + ext), encoding="utf-8").read().strip()
        if "</script" in src.lower() or "<!--" in src or "</style" in src.lower():
            die("kaynakta </script, </style ya da <!-- var")
        new = '<%s id="v26-prod-kitle">\n%s\n</%s>\n' % (tag, src, tag)
        if x:
            t = t[:x.start()] + new + t[x.end():]
        else:
            if t.count(anchor) != 1:
                die("tek olmalı: " + anchor)
            t = t.replace(anchor, new + anchor)
    srcp = os.path.join(HERE, "v26-products.js")
    s = None if nosrc else swap(open(srcp, encoding="utf-8").read(), undo, "kaynak v26-products.js")
    with open(path, "w", encoding="utf-8") as f:
        f.write(t)
    if s is not None:
        with open(srcp, "w", encoding="utf-8") as f:
            f.write(s)
    print("urun-kitle: %s · md5 %s · boyut %d" % ("geri alındı" if undo else "uygulandı", hashlib.md5(t.encode("utf-8")).hexdigest(), len(t.encode("utf-8"))))


if __name__ == "__main__":
    main()
