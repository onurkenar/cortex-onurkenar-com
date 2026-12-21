#!/usr/bin/env python3
"""Sunum bölümü (mk_deck) Rapor menüsünde (2026-12-21, kullanıcı onayı). Yalnız görünüm: alan kimlikleri, kayıtlar, DATA'daki
bölüm sırası / kodu / `group`, KIND ("marketing"), kural ve prompt sırası değişmez.

DATA: mk_deck → nav "report", navAfter "rp_identity", navGroup "Kapsam & Standartlar"; rp_docs.recommend (Sunum Türleri → belge
önerisi, yalnız "Öneriyi uygula" ile); kt_formats › Sunum seçeneğindeki yer adı.
Kod: v26-deck-related.js yeni blok (Satış Dokümanları'nda İlgili kararlar kartı; v26-area-dash'ten önce), v26-overlap.js
(İlgili karar: Üretilecek Belgeler ↔ Sunum Türleri), v26-report.js (belge seçili ama Sunum Standardı kapalı / boş uyarısı).

Kullanım:  python3 -I docs/v26/sunum_rapor_ekle.py <html> [--undo] [--no-src]
Zincirde urun_ana_liste_ekle.py'den SONRA; zincir geri alınırken İLK --undo edilir. Tekrar çalıştırılabilir.
Kayıt `DATA.deckNavKit` (özgün değerler); --undo DATA'yı, HTML bloklarını ve docs/v26 kaynaklarını birebir eski hâline döndürür.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT, NAME = "deckNavKit", "v26-deck-related"
SEC = {"nav": "report", "navAfter": "rp_identity", "navGroup": "Kapsam & Standartlar"}
REC = {"field": "mk_deck_types", "map": {
    "corporate": ["marka"], "service": ["urun"], "sales": ["satis"], "pitch": ["yatirimci"],
    "management": ["aylik"], "report": ["aylik", "urunperf"]}}
OPT = ("kt_formats", "presentation", "slayt akışı Pazarlama › Sunum'da.", "slayt akışı Rapor › Sunum'da.")
M0, M1 = "/*sunum-rapor+*/", "/*sunum-rapor-*/"
OV = "," + M0 + '["rp_docs","mk_deck_types","Düzenli üretilen sunum türleri ve slayt standardı"]' + M1

CODE = [
    ("v26-overlap.js", "/*kararlar-menu-*/];", "/*kararlar-menu-*/" + OV + "];"),
    ("v26-report.js",
     'm:"Aylık rapor seçildi ama rapor sorumlusu girilmedi."});\n',
     'm:"Aylık rapor seçildi ama rapor sorumlusu girilmedi."});\n'
     ' if(FI.mk_deck_on&&state.mk_deck_on!==true)W.push({id:"mk_deck_on",k:"Öneri",t,m:"Üretilecek belge seçildi ama Sunum Standardı "+(state.mk_deck_on===false?"“Hayır”":"henüz seçilmedi")+"; slayt oranı, çıktı ve konuşmacı notu belgelere yazılmaz."});\n'),
]


def die(m):
    sys.exit("HATA: " + m)


def load(t):
    a = t.index("<script>const DATA=") + len("<script>const DATA=")
    d, b = json.JSONDecoder().raw_decode(t, a)
    if json.dumps(d, ensure_ascii=False) != t[a:b]:
        die("DATA serileştirmesi birebir değil")
    return d, a, b


def find(L, k, v):
    r = [x for x in L if x.get(k) == v]
    if len(r) != 1:
        die("%s: %d kayıt" % (v, len(r)))
    return r[0]


def data_undo(d):
    if not d.pop(KIT, None):
        return
    s = find(d["sections"], "id", "mk_deck")
    for k in SEC:
        s.pop(k)
    find(d["fields"], "id", "rp_docs").pop("recommend")
    o = find(find(d["fields"], "id", OPT[0])["options"], "value", OPT[1])
    o["explanation"] = o["explanation"].replace(OPT[3], OPT[2])


def data_apply(d):
    s = find(d["sections"], "id", "mk_deck")
    if any(k in s for k in SEC):
        die("mk_deck zaten taşınmış")
    r = find(d["sections"], "id", SEC["navAfter"])
    if r.get("sub") != "report" or r.get("navGroup") != SEC["navGroup"]:
        die("Rapor grubu beklenen gibi değil")
    f = find(d["fields"], "id", "rp_docs")
    if "recommend" in f:
        die("rp_docs.recommend zaten var")
    vals = {o["value"] for o in f["options"]}
    src = {o["value"] for o in find(d["fields"], "id", REC["field"])["options"]}
    if set(REC["map"]) - src or {x for v in REC["map"].values() for x in v} - vals:
        die("öneri değerleri seçeneklerde yok")
    o = find(find(d["fields"], "id", OPT[0])["options"], "value", OPT[1])
    if o["explanation"].count(OPT[2]) != 1:
        die("kt_formats açıklaması değişmiş")
    s.update(SEC)
    f["recommend"] = REC
    o["explanation"] = o["explanation"].replace(OPT[2], OPT[3])
    d[KIT] = {"note": "docs/v26/sunum_rapor_ekle.py (--undo)"}


def code(t, undo, what, only=None):
    for src, old, new in CODE:
        if only is not None and src != only:
            continue
        n = t.count(new)
        if undo:
            if n == 0 and t.count(old) == 1:
                continue
            if n != 1:
                die("%s · %s: geri almada %d eşleşme" % (what, src, n))
            t = t.replace(new, old)
        elif n != 1:
            if n or t.count(old) != 1:
                die("%s · %s: %d eşleşme" % (what, src, t.count(old)))
            t = t.replace(old, new)
    return t


def block(t, body, undo):
    L = re.findall(r'<script id="%s">.*?</script>\n' % NAME, t, re.S)
    if len(L) > 1:
        die("birden çok blok")
    if L:
        t = t.replace(L[0], "")
    if undo:
        return t
    if "</script" in body or "<!--" in body:
        die("blokta kapanış etiketi")
    at = '<script id="v26-area-dash">'
    if t.count(at) != 1:
        die("bağlantı noktası: " + at)
    return t.replace(at, '<script id="%s">\n%s</script>\n' % (NAME, body) + at)


def main():
    if len(sys.argv) < 2:
        die("kullanım: sunum_rapor_ekle.py <html> [--undo] [--no-src]")
    path, undo, nosrc = sys.argv[1], "--undo" in sys.argv, "--no-src" in sys.argv
    t = open(path, encoding="utf-8").read()
    d, a, b = load(t)
    data_undo(d)
    if not undo:
        data_apply(d)
    js = json.dumps(d, ensure_ascii=False)
    if "</script" in js or "<!--" in js:
        die("DATA'da </script ya da <!-- var")
    tail = code(t[b:], undo, "HTML")
    tail = block(tail, "" if undo else open(os.path.join(HERE, NAME + ".js"), encoding="utf-8").read(), undo)
    src = {}
    for f in [] if nosrc else sorted({c[0] for c in CODE}):
        p = os.path.join(HERE, f)
        s0 = open(p, encoding="utf-8").read()
        s1 = code(s0, undo, "kaynak", only=f)
        if s1 != s0:
            src[p] = s1
    open(path, "w", encoding="utf-8").write(t[:a] + js + tail)
    for p, s in src.items():
        open(p, "w", encoding="utf-8").write(s)
    print("%s: %s · kaynak: %d" % (NAME, "geri alındı" if undo else "uygulandı", len(src)))


if __name__ == "__main__":
    main()
