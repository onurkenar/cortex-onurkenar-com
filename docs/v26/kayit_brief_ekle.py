# -*- coding: utf-8 -*-
"""Blog ve Sosyal Paylaşım Kayıtları kısa ve ayrıntılı brief bölümü (2026-12-29): br.* alanları, tamamlık göstergesi, plan dosyasına
şablonun tanıdığı brief / briefOzet / brf / kitle / onay alanları.
Kullanım: python3 -I docs/v26/kayit_brief_ekle.py <html> [--undo] [--no-src]
- <style id="v26-kayit-brief"> / <script id="v26-kayit-brief"> ← docs/v26/v26-kayit-brief.{css,js} (v26-brief adı Proje Özü modülünündür) (betik v26-blog'dan önce).
- v26-blog.js, v26-social.js, v26-social-plat.js ve v26-legal.js kaynaklarına ve HTML bloklarına küçük yamalar; her eski metin
  tam 1 kez.
- Sıra: sosyal_gorsel_ekle.py'DEN SONRA uygulanır; geri almada ondan ÖNCE. "Ayrıntılı brief" karar seçeneği ayrı betikte
  (brief_karar_ekle.py, DATA); aralarında sıra yok.
- --no-src: kaynak dosyalara yazmaz (test kopyası). Tekrar çalıştırılabilir."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

PATCHES = [
    ("v26-blog", "v26-blog.js", [
        ('secs.push(["Bağlantılar ve etiketler",ex]);', 'if(window.BR)secs.push(...BR.section("blog",id,r));secs.push(["Bağlantılar ve etiketler",ex]);'),
        ("w.textContent=warn(w.dataset.w,k));", 'w.textContent=warn(w.dataset.w,k));if(window.BR)BR.onPut("blog",id,p,d,k);'),
        ('if(x.dl===true||x.dl==="1")r.dl="1";', 'if(x.dl===true||x.dl==="1")r.dl="1";if(window.BR)BR.imp("blog",x,r);'),
        ("\n- yayinAdres ve gorselUrl", '${window.BR?BR.promptLines("blog"):""}\n- yayinAdres ve gorselUrl'),
        ("+recExtra(S,ids)}", '+recExtra(S,ids)+(window.BR?BR.rule("blog",S,ids):"")}'),
        ("o.ozelGun=r.ozelGun;return o});", "o.ozelGun=r.ozelGun;if(window.BR)BR.mark(o,id);return o});"),
        ("if(L.length)B.bloglar=L}", 'if(L.length)B.bloglar=window.BR?BR.finish("blog",L,B):L}'),
    ]),
    ("v26-social", "v26-social.js", [
        ("...(window.SPX?SPX.sections(id,r):[]),", '...(window.SPX?SPX.sections(id,r):[]),...(window.BR?BR.section("social",id,r):[]),'),
        ("if(window.SPG)SPG.onPut(id,p,d,k)}", 'if(window.SPG)SPG.onPut(id,p,d,k);if(window.BR)BR.onPut("social",id,p,d,k)}'),
        ("if(window.SPG)SPG.imp(x,r);", 'if(window.SPG)SPG.imp(x,r);if(window.BR)BR.imp("social",x,r);'),
        ('${window.SPG?SPG.promptLines():""}', '${window.SPG?SPG.promptLines():""}${window.BR?BR.promptLines("social"):""}'),
        ('${window.SPG?SPG.rule(S):""}', '${window.SPG?SPG.rule(S):""}${window.BR?BR.rule("social",S,ids):""}'),
        ("if(window.SPG)SPG.put(o,r,B);", "if(window.SPG)SPG.put(o,r,B);if(window.BR)BR.mark(o,id);"),
        ("if(window.SPX)L=SPX.exp(L,B);", 'if(window.SPX)L=SPX.exp(L,B);if(window.BR)BR.finish("social",L,B);'),
    ]),
    ("v26-social-plat", "v26-social-plat.js", [
        ("||/^gorsel(Alt|Baslik|Altyazi|Aciklama)$/.test(p)){", "||/^gorsel(Alt|Baslik|Altyazi|Aciklama)$/.test(p)||/^br\\.(fikir|mesaj|slogan|gbaslik|kanit|altacik|altbaslik|ana|destek|fayda|vurgu|dipnot|slayt|sahne)$/.test(p)){"),
    ]),
    ("v26-legal", "v26-legal.js", [
        ("r.gorselAciklama),hx:", "r.gorselAciklama,...(window.BR?BR.texts(r):[])),hx:"),
        ("...(window.SPG?SPG.texts(r):[])),ref2:r.ref", "...(window.SPG?SPG.texts(r):[]),...(window.BR?BR.texts(r):[])),ref2:r.ref"),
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

JS = read(ROOT + "/docs/v26/v26-kayit-brief.js").strip()
CSS = read(ROOT + "/docs/v26/v26-kayit-brief.css").strip()
for t in (JS, CSS):
    if "</script" in t.lower() or "</style" in t.lower() or "<!--" in t:
        sys.exit("HATA: kaynakta </script, </style ya da <!-- var")
for tag, body, anchor in (("style", CSS, '<style id="v26-mobile">'), ("script", JS, '<script id="v26-blog">')):
    new = '<%s id="v26-kayit-brief">\n%s\n</%s>\n' % (tag, body, tag)
    m = re.search(r'<%s id="v26-kayit-brief">.*?</%s>\n?' % (tag, tag), s, flags=re.S)
    if m:
        s = s[:m.start()] + ("" if UNDO else new) + s[m.end():]
    elif not UNDO:
        if s.count(anchor) != 1:
            sys.exit("HATA: tek olmalı: " + anchor)
        s = s.replace(anchor, new + anchor)
if not UNDO and not (s.index('<script id="v26-kayit-brief">') < s.index('<script id="v26-blog">') < s.index('<script id="v26-social">')):
    sys.exit("HATA: betik sırası v26-kayit-brief < v26-blog < v26-social olmalı")

with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC:
    for path, (old, new) in srcs.items():
        if new != old:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
print("tamam%s · md5 %s · boyut %d" % (" (geri alındı)" if UNDO else "", hashlib.md5(s.encode("utf-8")).hexdigest(), len(s.encode("utf-8"))))
