#!/usr/bin/env python3
"""Slayt sayısı açıklama notu (2026-12-23, kullanıcı onayı).

Sunum standardında kısa sürüm 5–10, uzun sürüm 15–35 slayttır; Rapor menüsündeki 14 belgenin Ayrıntı Düzeyi kararındaki
"Özet (≈ 10–15 slayt)" seçeneği bu iki sürümün arasında kalır. Bu katman yalnız açıklama / rehber metni ekler:
- 14 rp_*_depth alanında "summary" seçeneğinin explanation'ının sonuna kısa bir not (Yatırımcı Sunumu'nda ek cümle,
  slayt sayısı yazmayan Kurulum Raporu'nda önce sayı cümlesi),
- sectionGuides.mk_deck.pitfalls'a tek madde (Rapor'daki özet ↔ Sunum standardı ↔ Pazarlama'daki 5–8 slaytlık yönetici özeti).
Seçenek etiketi, değeri, kural, ruleDetail ve sade kutusu değişmez; kural / prompt / JSON çıktısı birebir aynı kalır.
Kaynak docs/v26/slayt-sayisi-not.json. HTML bloğu yoktur.

Kullanım:  python3 -I docs/v26/slayt_sayisi_not_ekle.py <html> [--undo]
Zincirde tipografi_baglanti_ekle.py'den SONRA, ust_tarih_ekle.py'den ÖNCE; geri almada ust_tarih'ten sonra, tipografi_baglanti'dan önce.
Kayıt `DATA.slideCountKit` (değiştirilen metinlerin özgün ve yeni hâli); --undo DATA'yı birebir eski hâline döndürür.
Eşleşmeyen girdide (alan / seçenek yok, metin zaten eklenmiş, madde zaten var) betik hiçbir şey yazmadan durur.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT, SRC = "slideCountKit", "slayt-sayisi-not.json"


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
    """Yol: ["fields"|"sections", id, anahtar…] ya da ["sectionGuides", bölüm, anahtar]; listede {"value": …} öğeyi seçer."""
    if p[0] in ("sections", "fields"):
        x, rest = d[p[0]][find(d[p[0]], "id", p[1])], p[2:]
    else:
        x, rest = d[p[0]], p[1:]
    for k in rest[:-1]:
        if isinstance(k, dict):
            (kk, vv), = k.items()
            x = x[find(x, kk, vv)]
        else:
            x = x[k]
    return x, rest[-1]


def show(p):
    return "/".join(str(list(k.values())[0]) if isinstance(k, dict) else k for k in p)


def data_undo(d):
    kit = d.pop(KIT, None)
    if not kit:
        return
    for p, old, new in kit["texts"]:
        x, k = node(d, p)
        if x[k] != new:
            die("geri alma: %s değişmiş" % show(p))
        x[k] = old
    for p, item in kit["add"]:
        x, k = node(d, p)
        if not x[k] or x[k][-1] != item:
            die("geri alma: %s son maddesi değişmiş" % show(p))
        x[k].pop()


def data_apply(d, J):
    kit = {"note": "docs/v26/slayt_sayisi_not_ekle.py (--undo)", "texts": [], "add": []}
    for e in J["append"]:
        if e["p"][-1] != "explanation":
            die("yalnız explanation'a eklenir: " + show(e["p"]))
        x, k = node(d, e["p"])
        s, a = x.get(k), e["append"]
        if not isinstance(s, str) or not s.endswith(".") or s.count(a.strip()) or s.count("Sunum standardındaki"):
            die("%s: metin beklenen gibi değil ya da not zaten var" % show(e["p"]))
        kit["texts"].append([e["p"], s, s + a])
        x[k] = s + a
    for e in J["add"]:
        x, k = node(d, e["p"])
        if not isinstance(x[k], list) or e["item"] in x[k]:
            die("%s: liste değil ya da madde zaten var" % show(e["p"]))
        x[k].append(e["item"])
        kit["add"].append([e["p"], e["item"]])
    d[KIT] = kit


def main():
    if len(sys.argv) < 2:
        die("kullanım: slayt_sayisi_not_ekle.py <html> [--undo]")
    path, undo = sys.argv[1], "--undo" in sys.argv
    t = open(path, encoding="utf-8").read()
    d, a, b = load(t)
    data_undo(d)
    if not undo:
        data_apply(d, json.load(open(os.path.join(HERE, SRC), encoding="utf-8")))
    js = json.dumps(d, ensure_ascii=False)
    if "</script" in js or "<!--" in js:
        die("DATA'da </script ya da <!-- var")
    open(path, "w", encoding="utf-8").write(t[:a] + js + t[b:])
    print("slayt_sayisi_not: %s" % ("geri alındı" if undo else "uygulandı"))


if __name__ == "__main__":
    main()
