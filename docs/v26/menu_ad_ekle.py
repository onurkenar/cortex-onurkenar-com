#!/usr/bin/env python3
"""Elle yazılmış menü numaraları → menü adı (2026-12-21, kullanıcı onayı). Yalnız metin: alan kimlikleri, seçenek değerleri,
kayıtlar, sıra ve MT_NUM'dan üretilen numaralar değişmez.

DATA: docs/v26/menu-ad.json'daki açıklama / senaryo / örnek / kural / rehber metinleri. Metinlerin kendi kaynakları zincirin
önceki betiklerinde eski numarayla durur; bu katman sonda çalıştığı için hepsi buradan düzelir. Kod içindeki yazılar bu betikte
değil, doğrudan docs/v26/v26-*.js kaynaklarında düzeltildi.

Kullanım:  python3 -I docs/v26/menu_ad_ekle.py <html> [--undo]
Zincirde sunum_rapor_ekle.py'den SONRA, ust_tarih_ekle.py'den önce; zincir geri alınırken ust_tarih'ten sonra, sunum_rapor'dan
ÖNCE --undo edilir. Tekrar çalıştırılabilir. Kayıt `DATA.menuNameKit` ([yol, eski metin, yeni metin]); --undo birebir geri alır.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = "menuNameKit"


def die(m):
    sys.exit("HATA: " + m)


def step(o, k):
    if isinstance(o, dict):
        if k not in o:
            die("yol yok: %s" % k)
        return o[k]
    if isinstance(k, int):
        return o[k]
    r = [x for x in o if isinstance(x, dict) and (x.get("id") or x.get("value")) == k]
    if len(r) != 1:
        die("%s: %d kayıt" % (k, len(r)))
    return r[0]


def slot(d, p):
    for k in p[:-1]:
        d = step(d, k)
    return d, p[-1]


def main():
    if len(sys.argv) < 2:
        die("kullanım: menu_ad_ekle.py <html> [--undo]")
    path, undo = sys.argv[1], "--undo" in sys.argv
    t = open(path, encoding="utf-8").read()
    a = t.index("<script>const DATA=") + len("<script>const DATA=")
    d, b = json.JSONDecoder().raw_decode(t, a)
    if json.dumps(d, ensure_ascii=False) != t[a:b]:
        die("DATA serileştirmesi birebir değil")
    for p, old, new in d.pop(KIT, None) or []:
        o, k = slot(d, p)
        if o[k] != new:
            die("metin sonradan değişmiş, geri alınamadı: " + "/".join(map(str, p)))
        o[k] = old
    n = 0
    if not undo:
        kit = []
        for x in json.load(open(os.path.join(HERE, "menu-ad.json"), encoding="utf-8"))["items"]:
            o, k = slot(d, x["p"])
            s = o[k]
            for old, new in x["d"]:
                if s.count(old) != 1:
                    die("%s: %d eşleşme: %s" % ("/".join(map(str, x["p"])), s.count(old), old))
                s = s.replace(old, new)
            kit.append([x["p"], o[k], s])
            o[k] = s
            n += 1
        d[KIT] = kit
    js = json.dumps(d, ensure_ascii=False)
    if "</script" in js or "<!--" in js:
        die("DATA'da </script ya da <!-- var")
    open(path, "w", encoding="utf-8").write(t[:a] + js + t[b:])
    print("menu-ad:", "geri alındı" if undo else "%d metin" % n)


main()
