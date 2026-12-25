#!/usr/bin/env python3
"""Sunum › Türe Göre Fark (2026-12-25, kullanıcı kararı seçenek C — bilinçli kural / prompt eklemesi).

DATA: Sunum bölümüne (mk_deck) tek yeni karar — Türe Göre Fark (mk_deck_by_type, genel matrix tipi). Satırlar Sunum Türleri'nde
seçilenler (rowsFrom: mk_deck_types), sütunlar Slayt düzenleri (mk_deck_layout seçenekleri, çoklu seçim) ve Marka kullanımı
(mk_deck_brand seçenekleri, seçim; boş = "Ortak ayarı kullan"). mk_deck_brand'den sonra, mk_deck_outputs'tan önce; showIf
mk_deck_on = true ve mk_deck_types dolu (gizlenince değer silinmez). Kural cümlesi: ortak ayardan farklı seçilen türde o türün
ayarı geçerlidir, seçilmeyen tür ortak ayarı kullanır. Karar boşken bütün mevcut kural / prompt / JSON çıktıları birebir aynıdır.
Kaynak docs/v26/sunum-tur-fark.json (alan sade kutusuyla; `typeRec` öneri haritası).
Kod: v26-deck-type.js yeni blok (v26-area-dash'ten önce; boş seçenek adı ve "Öneriyi uygula"), v26-overlap.js'te işaretli OV_REL
parçası (Türe Göre Fark ↔ Sunum Şablonu Düzeni / Sunumda Marka Kullanımı) ve v26-deck-creative.js'te işaretli parça (Kreatif
Tasarım'daki "İlgili kararlar" kartında Sunum kararlarının yanına Türe Göre Fark; yalnız görünüm).

Kullanım:  python3 -I docs/v26/sunum_tur_fark_ekle.py <html> [--undo] [--no-src]
Zincirde freshsignal_ekle.py'den SONRA, ust_tarih_ekle.py'den ÖNCE; geri almada ust_tarih'ten sonra, freshsignal'dan önce
(sunum_kreatif'in bloklarına ek yaptığı için sunum_kreatif --undo'dan önce mutlaka geri alınır).
Kayıt `DATA.deckTypeKit`; --undo DATA'yı, HTML bloklarını ve docs/v26 kaynaklarını birebir eski hâline döndürür. Her eski metin tam
1 kez geçmelidir; eşleşmeyen girdide betik hiçbir şey yazmadan durur.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT, NAME, SRC = "deckTypeKit", "v26-deck-type", "sunum-tur-fark.json"
M0, M1 = "/*sunum-tur-fark+*/", "/*sunum-tur-fark-*/"
J = json.load(open(os.path.join(HERE, SRC), encoding="utf-8"))
FID = J["field"]["id"]
OV = "," + M0 + ",".join(json.dumps(p, ensure_ascii=False) for p in J["pairs"]) + M1
KT = (M0 + 'Object.values(KT).forEach(k=>{if(k[1].some(id=>id==="mk_deck_layout"||id==="mk_deck_brand")){k[1].push("' + FID +
      '");k[0]+=" Belirli sunum türlerinde farklı slayt düzeni ya da marka kullanımı Türe Göre Fark\'ta seçilir; seçilmeyen tür ortak ayarı kullanır."}});' + M1)
CODE = [("v26-overlap.js", "/*sunum-kreatif-*/];", "/*sunum-kreatif-*/" + OV + "];"),
        ("v26-deck-creative.js", '"mk_deck_brand"]]};\nconst card=', '"mk_deck_brand"]]};\n' + KT + "\nconst card=")]


def die(m):
    sys.exit("HATA: " + m)


def load(t):
    a = t.index("<script>const DATA=") + len("<script>const DATA=")
    d, b = json.JSONDecoder().raw_decode(t, a)
    if json.dumps(d, ensure_ascii=False) != t[a:b]:
        die("DATA serileştirmesi birebir değil")
    return d, a, b


def find(L, v):
    r = [i for i, x in enumerate(L) if x.get("id") == v]
    if len(r) != 1:
        die("%s: %d kayıt" % (v, len(r)))
    return r[0]


def data_undo(d):
    kit = d.pop(KIT, None)
    if not kit:
        return
    for fid in kit["fields"]:
        d["fields"].pop(find(d["fields"], fid))


def data_apply(d):
    F, f = d["fields"], J["field"]
    if any(x.get("id") == FID for x in F):
        die(FID + " zaten var")
    a, b = find(F, J["after"]), find(F, J["before"])
    if b != a + 1 or F[a]["section"] != "mk_deck" or f["section"] != "mk_deck":
        die("ekleme noktası beklenen gibi değil")
    for k in ("label", "explanation", "rule", "scenario", "example", "sd", "showIf", "agents", "rows", "cols", "rowsFrom", "typeRec"):
        if not f.get(k):
            die("%s boş" % k)
    if f["type"] != "matrix" or "{rows}" not in f["rule"]:
        die("tip / kural kalıbı beklenen gibi değil")
    ids = {x["id"] for x in F}
    for c in f["showIf"]:
        if c["field"] not in ids:
            die("showIf alanı yok: " + c["field"])
    opt = lambda i: [o["value"] for o in F[find(F, i)]["options"]]
    if [r["id"] for r in f["rows"]] != opt(f["rowsFrom"]):
        die("satırlar Sunum Türleri seçenekleriyle aynı değil")
    src = {"layout": "mk_deck_layout", "brand": "mk_deck_brand"}
    for c in f["cols"]:
        if [o["value"] for o in c["options"]] != opt(src[c["id"]]):
            die(c["id"] + ": seçenekler kaynak kararla aynı değil")
        for o in c["options"]:
            for k in ("value", "label", "explanation", "scenario", "example"):
                if not o.get(k):
                    die("%s/%s: %s boş" % (c["id"], o.get("value"), k))
    cv = {c["id"]: {o["value"] for o in c["options"]} for c in f["cols"]}
    for t, m in f["typeRec"]["map"].items():
        if t not in opt(f["rowsFrom"]) or set(m["layout"]) - cv["layout"] or m["brand"] not in cv["brand"]:
            die("öneri değeri seçeneklerde yok: " + t)
    for p in J["pairs"]:
        if p[0] not in ids | {FID} or p[1] not in ids:
            die("OV_REL alanı yok: %s / %s" % (p[0], p[1]))
    F[b:b] = [f]
    d[KIT] = {"note": "docs/v26/sunum_tur_fark_ekle.py (--undo)", "fields": [FID]}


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
        die("kullanım: sunum_tur_fark_ekle.py <html> [--undo] [--no-src]")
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
