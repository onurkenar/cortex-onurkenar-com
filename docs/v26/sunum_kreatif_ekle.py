#!/usr/bin/env python3
"""Sunum ↔ Kreatif Tasarım bağlantısı (2026-12-23, kullanıcı onayı).

DATA: Sunum bölümüne (mk_deck) iki yeni karar — Sunum Şablonu Düzeni (mk_deck_layout, multiselect, Sunum Türleri'nden öneri) ve
Sunumda Marka Kullanımı (mk_deck_brand, select); ikisi de mk_deck_on kapısıyla, mk_deck_short_flow'dan sonra, mk_deck_outputs'tan önce.
Bölüm açıklaması, Sunum Standardı açıklaması ve sectionGuides.mk_deck (criteria / pitfalls) yalnız metin olarak genişler.
Kaynak docs/v26/sunum-kreatif.json (alanlar sade kutusuyla birlikte; sade_dil zincirde önce çalıştığı için sade-dil.json'da değil).
Kod: v26-deck-creative.js yeni blok (İlgili kararlar kartı: Sunum rehberinde Kreatif / Rapor kararları, Kreatif Tasarım'ın altı
bölümünde Sunum kararları; v26-area-dash'ten önce) ve v26-overlap.js'te işaretli OV_REL parçası (çakışan beş karar çifti).
Mevcut kararların kural / prompt / JSON çıktısı, yeni alanlar boşken birebir aynıdır.

Kullanım:  python3 -I docs/v26/sunum_kreatif_ekle.py <html> [--undo] [--no-src]
Zincirde ornek_genel_ekle.py'den SONRA, ust_tarih_ekle.py'den ÖNCE; geri almada ust_tarih'ten sonra, ornek_genel'den önce.
Kayıt `DATA.deckCreativeKit` (değiştirilen metinlerin özgün hâli); --undo DATA'yı, HTML bloklarını ve docs/v26 kaynaklarını
birebir eski hâline döndürür. Her eski metin tam 1 kez geçmelidir; eşleşmeyen girdide betik hiçbir şey yazmadan durur.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT, NAME, SRC = "deckCreativeKit", "v26-deck-creative", "sunum-kreatif.json"
M0, M1 = "/*sunum-kreatif+*/", "/*sunum-kreatif-*/"
PAIRS = [
    ["mk_deck_outputs", "mk_export_formats", "Sunum dosyalarının teslimi (sunumda Sunum Teslim Çıktıları geçerlidir)"],
    ["mk_deck_outputs", "mk_source_file", "Sunumun düzenlenebilir kaynak dosyası (sunumda Sunum Teslim Çıktıları geçerlidir)"],
    ["mk_deck_ratio", "mk_sizes", "Slayt ölçüsü (sosyal medya ve reklam görsellerinin ölçüleri Platform Ölçü Tablosu'nda)"],
    ["mk_deck_layout", "brand_deliverables", "Sunum ana şablonu (PPTX master) ve içindeki slayt düzenleri"],
    ["mk_deck_brand", "mk_logo_use", "Logonun yeri (sunumda Sunumda Marka Kullanımı geçerlidir)"],
]
OV = "," + M0 + ",".join(json.dumps(p, ensure_ascii=False) for p in PAIRS) + M1
CODE = [("v26-overlap.js", "/*sunum-rapor-*/];", "/*sunum-rapor-*/" + OV + "];")]


def die(m):
    sys.exit("HATA: " + m)


def load(t):
    a = t.index("<script>const DATA=") + len("<script>const DATA=")
    d, b = json.JSONDecoder().raw_decode(t, a)
    if json.dumps(d, ensure_ascii=False) != t[a:b]:
        die("DATA serileştirmesi birebir değil")
    return d, a, b


def find(L, k, v):
    r = [i for i, x in enumerate(L) if x.get(k) == v]
    if len(r) != 1:
        die("%s: %d kayıt" % (v, len(r)))
    return r[0]


def node(d, p):
    """Yol: ["sections"|"fields", id, anahtar…] ya da ["sectionGuides", bölüm, anahtar]."""
    if p[0] in ("sections", "fields"):
        x = d[p[0]][find(d[p[0]], "id", p[1])]
        rest = p[2:]
    else:
        x = d[p[0]]
        rest = p[1:]
    for k in rest[:-1]:
        x = x[k]
    return x, rest[-1]


def data_undo(d):
    kit = d.pop(KIT, None)
    if not kit:
        return
    for fid in kit["fields"]:
        d["fields"].pop(find(d["fields"], "id", fid))
    for p, old, new in kit["texts"]:
        x, k = node(d, p)
        if x[k] != new:
            die("geri alma: %s değişmiş" % "/".join(p))
        x[k] = old
    for p, item in kit["add"]:
        x, k = node(d, p)
        if not x[k] or x[k][-1] != item:
            die("geri alma: %s son maddesi değişmiş" % "/".join(p))
        x[k].pop()


def data_apply(d, J):
    F = d["fields"]
    ids = {f["id"] for f in F}
    for f in J["fields"]:
        if f["id"] in ids:
            die(f["id"] + " zaten var")
    for i in J["ids"]:
        if i not in ids:
            die("veride yok: " + i)
    secs = {s["id"] for s in d["sections"]}
    for s in J["sections"]:
        if s not in secs:
            die("bölüm yok: " + s)
    a, b = find(F, "id", J["after"]), find(F, "id", J["before"])
    if b != a + 1 or F[a]["section"] != "mk_deck":
        die("ekleme noktası beklenen gibi değil")
    for f in J["fields"]:
        for k in ("explanation", "rule", "scenario", "example", "sd", "options", "showIf", "agents"):
            if not f.get(k):
                die("%s: %s boş" % (f["id"], k))
        for o in f["options"]:
            for k in ("value", "label", "explanation", "scenario", "example", "ruleDetail"):
                if not o.get(k):
                    die("%s/%s: %s boş" % (f["id"], o.get("value"), k))
        for c in f["showIf"]:
            if c["field"] not in ids:
                die("showIf alanı yok: " + c["field"])
        r = f.get("recommend")
        if r:
            src = {o["value"] for o in F[find(F, "id", r["field"])]["options"]}
            mine = {o["value"] for o in f["options"]}
            if set(r["map"]) - src or {v for L in r["map"].values() for v in L} - mine:
                die(f["id"] + ": öneri değerleri seçeneklerde yok")
    kit = {"note": "docs/v26/sunum_kreatif_ekle.py (--undo)", "fields": [f["id"] for f in J["fields"]], "texts": [], "add": []}
    for e in J["texts"]:
        x, k = node(d, e["p"])
        s = x[k]
        if not isinstance(s, str) or s.count(e["old"]) != 1:
            die("%s: eski metin %d kez" % ("/".join(e["p"]), s.count(e["old"]) if isinstance(s, str) else -1))
        kit["texts"].append([e["p"], s, s.replace(e["old"], e["new"])])
        x[k] = kit["texts"][-1][2]
    for e in J["add"]:
        x, k = node(d, e["p"])
        if not isinstance(x[k], list) or e["item"] in x[k]:
            die("%s: liste değil ya da madde zaten var" % "/".join(e["p"]))
        x[k].append(e["item"])
        kit["add"].append([e["p"], e["item"]])
    F[b:b] = J["fields"]
    d[KIT] = kit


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
        die("kullanım: sunum_kreatif_ekle.py <html> [--undo] [--no-src]")
    path, undo, nosrc = sys.argv[1], "--undo" in sys.argv, "--no-src" in sys.argv
    t = open(path, encoding="utf-8").read()
    d, a, b = load(t)
    data_undo(d)
    if not undo:
        data_apply(d, json.load(open(os.path.join(HERE, SRC), encoding="utf-8")))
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
