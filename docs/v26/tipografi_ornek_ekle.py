#!/usr/bin/env python3
"""Tasarım Tipografi Tablosu örneği (2026-12-23, kullanıcı onayı).

Kurumsal Kimlik › Tasarım Tipografi Tablosu'nun (brand_type_table) yer tutucu örneği yalnız pt kullanıyor, yüzey ve kanvas
belirtmiyordu. Kreatif sayılırsa değerleri (başlık 44, gövde 24, dipnot 18) Kreatif Tipografi Kuralları'ndaki telefon
sınırının (1080 px'te başlık en az 56, gövde 28, dipnot 24 px) altında kalıyordu. Bu katman yalnız örnek metinleri değiştirir:
- placeholder: sütun başlığı + "Sunum (16:9, pt)" ve "Kreatif (1080 px kanvas)" grupları, her satırda birim,
- explanation: yüzey grubu ve birim yazma notu, kreatifte telefon ölçülerinin en küçük sınır olduğu,
- example: iki grubun kullanımı.
Seçenek, kural, ruleDetail, alan tipi ve sade kutusu değişmez; kural / prompt / JSON çıktısı birebir aynı kalır.
Kaynak docs/v26/tipografi-ornek.json (her madde: p yol, old özgün metin, new yeni metin, r gerekçe). HTML bloğu yoktur.

Kullanım:  python3 -I docs/v26/tipografi_ornek_ekle.py <html> [--undo]
Zincirde slayt_sayisi_not_ekle.py'den SONRA, ust_tarih_ekle.py'den ÖNCE; geri almada ust_tarih'ten sonra, slayt_sayisi_not'tan önce.
Kayıt `DATA.typoExampleKit` (değiştirilen metinlerin özgün ve yeni hâli); --undo DATA'yı birebir eski hâline döndürür.
Metin beklenen özgün hâlinde değilse (başka katman değiştirmiş ya da zaten uygulanmış) betik hiçbir şey yazmadan durur.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT, SRC = "typoExampleKit", "tipografi-ornek.json"
KEYS = ("placeholder", "explanation", "example")


def die(m):
    sys.exit("HATA: " + m)


def load(t):
    a = t.index("<script>const DATA=") + len("<script>const DATA=")
    d, b = json.JSONDecoder().raw_decode(t, a)
    if json.dumps(d, ensure_ascii=False) != t[a:b]:
        die("DATA serileştirmesi birebir değil")
    return d, a, b


def node(d, p):
    """Yol: ["fields", alan id, anahtar] — yalnız placeholder / explanation / example."""
    if len(p) != 3 or p[0] != "fields" or p[2] not in KEYS:
        die("geçersiz yol: %s" % "/".join(p))
    r = [f for f in d["fields"] if f.get("id") == p[1]]
    if len(r) != 1:
        die("%s: %d alan" % (p[1], len(r)))
    return r[0], p[2]


def data_undo(d):
    kit = d.pop(KIT, None)
    if not kit:
        return
    for p, old, new in kit["texts"]:
        x, k = node(d, p)
        if x.get(k) != new:
            die("geri alma: %s değişmiş" % "/".join(p))
        x[k] = old


def data_apply(d, J):
    kit = {"note": "docs/v26/tipografi_ornek_ekle.py (--undo)", "texts": []}
    for e in J["set"]:
        x, k = node(d, e["p"])
        if x.get(k) != e["old"]:
            die("%s: metin beklenen özgün hâlinde değil" % "/".join(e["p"]))
        if e["new"] == e["old"] or not e["new"].strip():
            die("%s: yeni metin boş ya da aynı" % "/".join(e["p"]))
        kit["texts"].append([e["p"], e["old"], e["new"]])
        x[k] = e["new"]
    d[KIT] = kit


def main():
    if len(sys.argv) < 2:
        die("kullanım: tipografi_ornek_ekle.py <html> [--undo]")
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
    print("tipografi_ornek: %s" % ("geri alındı" if undo else "uygulandı"))


if __name__ == "__main__":
    main()
