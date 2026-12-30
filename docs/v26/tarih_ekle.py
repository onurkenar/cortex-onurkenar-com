# -*- coding: utf-8 -*-
"""Kayıt listelerinde tarih gösterimi GG.AA.YYYY SS:DD (2026-12-30). Yalnız görünüm; state / JSON / plan dosyası / CSV ISO kalır.
Kullanım: python3 -I docs/v26/tarih_ekle.py <html> [--undo] [--no-src]
- <script id="v26-tarih"> ← docs/v26/v26-tarih.js (v26-kayit-brief'ten önce).
- Blog, Sosyal Paylaşım, Mail, Etkinlik, Brief, Meta rakip reklamı, Hukuk genel değerlendirme ve Rakip kayıtlarının kaynaklarına ve
  HTML bloklarına küçük yamalar (satır başlığı, tarih kutusu, yer tutucu, uyarı metni); her eski metin tam 1 kez.
- Sıra: zincirin EN SONUNDA uygulanır; bu blokları yamalayan / yenileyen öteki betiklerin --undo'sundan ÖNCE geri alınır.
- --no-src: kaynak dosyalara yazmaz (test kopyası). Tekrar çalıştırılabilir."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

WARN = ('"Tarih YYYY-AA-GG biçiminde olmalı."', '"Tarih GG.AA.YYYY biçiminde olmalı."')
RANGE = ("(${P[0]} – ${P[1]}) dışında", "(${TRD.fmt(P[0])} – ${TRD.fmt(P[1])}) dışında")
OPT = ('${S[id].tarih||"tarih yok"}', '${TRD.fmt(S[id].tarih)||"tarih yok"}')
HEAD = ('${E(r.tarih||"tarih yok")}${r.saat?', '${E(TRD.fmt(r.tarih)||"tarih yok")}${r.saat?')
ISS = ("tarihi yok ya da YYYY-AA-GG biçiminde değil", "tarihi yok ya da GG.AA.YYYY biçiminde değil")


def box(prefix):
    return (prefix + ',"text",g("tarih"),null,"YYYY-AA-GG")', prefix + ',"text",TRD.fmt(g("tarih")),null,"GG.AA.YYYY")')


PATCHES = [
    ("v26-kayit-brief", [
        ('due(r)||"YYYY-AA-GG",teslimOf(r))', 'TRD.fmt(due(r))||"GG.AA.YYYY",TRD.fmt(teslimOf(r)))'),
        ('el.value=due(r);el.placeholder=due(r)||"YYYY-AA-GG"', 'el.value=TRD.fmt(due(r));el.placeholder=TRD.fmt(due(r))||"GG.AA.YYYY"'),
        WARN,
    ]),
    ("v26-blog", [box('inp(id,"tarih","Yayın tarihi"'), WARN, RANGE, HEAD, ISS]),
    ("v26-social", [box('inp(id,"tarih","Yayın tarihi"'), WARN, RANGE, HEAD, OPT, ISS]),
    ("v26-mailing", [box('inp(id,"tarih","Gönderim tarihi"'), WARN, RANGE, HEAD, OPT, ISS]),
    ("v26-events", [
        ('${E(r.d||"tarih yok")}${r.bas?', '${E(TRD.fmt(r.d)||"tarih yok")}${r.bas?'),
        ('g("d"),null,"YYYY-AA-GG")', 'TRD.fmt(g("d")),null,"GG.AA.YYYY")'),
        ('g("kayitSon"),null,"YYYY-AA-GG")', 'TRD.fmt(g("kayitSon")),null,"GG.AA.YYYY")'),
        ('value="${E(a.d)}" aria-label="${E(a.baslik+" — tarih")}" placeholder="YYYY-AA-GG"',
         'value="${E(TRD.fmt(a.d))}" aria-label="${E(a.baslik+" — tarih")}" placeholder="GG.AA.YYYY"'),
        ('" YYYY-AA-GG biçiminde olmalı."', '" GG.AA.YYYY biçiminde olmalı."'),
        RANGE, OPT,
    ]),
    ("v26-meta-ads", [
        ('r.ilk,"","YYYY-AA-GG")', 'TRD.fmt(r.ilk),"","GG.AA.YYYY")'),
        ('r.son,"","YYYY-AA-GG")', 'TRD.fmt(r.son),"","GG.AA.YYYY")'),
        ('${E(r.ilk||"")}${r.son?" – "+E(r.son):', '${E(TRD.fmt(r.ilk))}${r.son?" – "+E(TRD.fmt(r.son)):'),
    ]),
    ("v26-legal", [
        ('r.d,null,"YYYY-AA-GG")', 'TRD.fmt(r.d),null,"GG.AA.YYYY")'),
        ('<span class="prPath">${E(r.d)}</span>', '<span class="prPath">${E(TRD.fmt(r.d))}</span>'),
    ]),
    ("v26-rivals", [
        ('value="${E(val||"")}" placeholder="${E(ph', 'value="${E(ph==="GG.AA.YYYY"?TRD.fmt(val):val||"")}" placeholder="${E(ph'),
        ('"P","YYYY-AA-GG"]', '"P","GG.AA.YYYY"]'),
        ('["oTarih","Ölçek tarihi","text","seo","YYYY-AA-GG"]', '["oTarih","Ölçek tarihi","text","seo","GG.AA.YYYY"]'),
        ('["gIlk","Google: ilk görülme","text","ads","YYYY-AA-GG"]', '["gIlk","Google: ilk görülme","text","ads","GG.AA.YYYY"]'),
        ('["gSon","Google: son görülme","text","ads","YYYY-AA-GG"]', '["gSon","Google: son görülme","text","ads","GG.AA.YYYY"]'),
        ('["gTarih","Google: kontrol tarihi","text","ads","YYYY-AA-GG"]', '["gTarih","Google: kontrol tarihi","text","ads","GG.AA.YYYY"]'),
        ('r.termin,null,"YYYY-AA-GG")', 'r.termin,null,"GG.AA.YYYY")'),
    ]),
]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def swap(t, pairs, name):
    for a, b in pairs:
        if UNDO:
            a, b = b, a
        if t.count(b) == 1 and t.count(a) == 0:
            continue
        if t.count(a) != 1 or t.count(b) != 0:
            sys.exit("HATA (%s): eski metin tam 1, yeni metin 0 kez olmalı (%d/%d): %s" % (name, t.count(a), t.count(b), a[:90]))
        t = t.replace(a, b)
    return t


s = read(p)
srcs = {}
for bid, pairs in PATCHES:
    path = ROOT + "/docs/v26/" + bid + ".js"
    src = read(path)
    new_src = swap(src, pairs, bid + ".js")
    m = list(re.finditer(r'<script id="%s">(.*?)</script>' % bid, s, flags=re.S))
    if len(m) != 1:
        sys.exit("HATA: blok tek olmalı: " + bid)
    s = s[:m[0].start(1)] + swap(m[0].group(1), pairs, bid) + s[m[0].end(1):]
    srcs[path] = (src, new_src)

JS = read(ROOT + "/docs/v26/v26-tarih.js").strip()
if "</script" in JS.lower() or "<!--" in JS:
    sys.exit("HATA: kaynakta </script ya da <!-- var")
new = '<script id="v26-tarih">\n%s\n</script>\n' % JS
m = re.search(r'<script id="v26-tarih">.*?</script>\n?', s, flags=re.S)
anchor = '<script id="v26-kayit-brief">'
if m:
    s = s[:m.start()] + ("" if UNDO else new) + s[m.end():]
elif not UNDO:
    if s.count(anchor) != 1:
        sys.exit("HATA: tek olmalı: " + anchor)
    s = s.replace(anchor, new + anchor)
if not UNDO:
    at = s.index('<script id="v26-tarih">')
    late = [bid for bid, _ in PATCHES if s.index('<script id="%s">' % bid) < at]
    if late:
        sys.exit("HATA: v26-tarih şu bloklardan önce olmalı: " + ", ".join(late))

with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC:
    for path, (old, nw) in srcs.items():
        if nw != old:
            with open(path, "w", encoding="utf-8") as f:
                f.write(nw)
print("tamam%s · md5 %s · boyut %d" % (" (geri alındı)" if UNDO else "", hashlib.md5(s.encode("utf-8")).hexdigest(), len(s.encode("utf-8"))))
