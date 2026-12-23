#!/usr/bin/env python3
"""Diş kliniği örnekleri → genel, markadan bağımsız örnekler (2026-12-23, kullanıcı onayı). Yalnız metin: örnek, yer tutucu,
senaryo, açıklama ve rehber metinleri. Alan kimlikleri, seçenek değerleri, kurallar (rule / ruleDetail), kayıtlar ve sıra değişmez.

DATA: docs/v26/ornek-genel.json'daki maddeler ({"p": yol, "d": [[eski parça, yeni parça], …], "r": gerekçe}); "d"deki her
eski parça metinde tam 1 kez geçmelidir, geçmezse betik hata verir ve hiçbir şey yazmaz. Metinlerin kendi kaynakları zincirin
önceki betiklerinde eski örnekle durur; bu katman sonda çalıştığı için hepsi buradan düzelir. Kod içindeki örnekler (v26-svc.js,
v26-rivlist.js, v26-keywords.js, v26-cats.js) bu betikte değil, doğrudan kaynak js'lerde ve sayfadaki bloklarında düzeltildi;
Sade Dil kutularındaki iki örnek docs/sade-dil/sade-dil.json'da.

Kullanım:  python3 -I docs/v26/ornek_genel_ekle.py <html> [--undo]
Zincirde kreatif_menu_ekle.py'den SONRA, ust_tarih_ekle.py ve tik_sabit_ekle.py'den önce; zincir geri alınırken ust_tarih'ten
sonra, kreatif_menu'den ÖNCE --undo edilir. Tekrar çalıştırılabilir. Kayıt `DATA.exampleNeutralKit` ([yol, eski metin, yeni
metin]); --undo birebir geri alır.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = "exampleNeutralKit"


def die(m):
    sys.exit("HATA: " + m)


def step(o, k):
    if isinstance(o, dict):
        if k not in o:
            die("yol yok: %s" % k)
        return o[k]
    if isinstance(k, int):
        if not 0 <= k < len(o):
            die("dizin yok: %s" % k)
        return o[k]
    r = [x for x in o if isinstance(x, dict) and (x.get("id") or x.get("value")) == k]
    if len(r) != 1:
        die("%s: %d kayıt" % (k, len(r)))
    return r[0]


def slot(d, p):
    for k in p[:-1]:
        d = step(d, k)
    if isinstance(d, dict) and p[-1] not in d:
        die("yol yok: " + "/".join(map(str, p)))
    return d, p[-1]


def main():
    if len(sys.argv) < 2:
        die("kullanım: ornek_genel_ekle.py <html> [--undo]")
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
        kit, seen = [], set()
        for x in json.load(open(os.path.join(HERE, "ornek-genel.json"), encoding="utf-8"))["items"]:
            key = json.dumps(x["p"], ensure_ascii=False)
            if key in seen:
                die("aynı yol iki kez: " + key)
            seen.add(key)
            o, k = slot(d, x["p"])
            s = o[k]
            if not isinstance(s, str) or not x["d"]:
                die("metin değil ya da değişiklik yok: " + key)
            for old, new in x["d"]:
                if s.count(old) != 1:
                    die("%s: %d eşleşme: %s" % (key, s.count(old), old))
                s = s.replace(old, new)
            kit.append([x["p"], o[k], s])
            o[k] = s
            n += 1
        d[KIT] = kit
    js = json.dumps(d, ensure_ascii=False)
    if "</script" in js or "<!--" in js:
        die("DATA'da </script ya da <!-- var")
    open(path, "w", encoding="utf-8").write(t[:a] + js + t[b:])
    print("ornek-genel:", "geri alındı" if undo else "%d metin" % n)


main()
