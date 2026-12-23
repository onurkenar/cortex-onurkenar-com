#!/usr/bin/env python3
"""Sunum Slayt Oranı kuralında 16 pt tabanı (2026-12-23, kullanıcı kararı).

mk_deck_ratio kuralı "dipnot ve kaynak 9–11 pt" ile "hiçbir sunum metni 16 pt'nin altına inmez" diyerek kendi içinde
çelişiyordu. Kullanıcı kararı: dipnot ve kaynak 9–11 pt kalır; 16 pt tabanı başlık, alt başlık ve gövde içindir. Bu katman
kural cümlesindeki tek ifadeyi değiştirir ("hiçbir sunum metni" → "dipnot ve kaynak dışındaki hiçbir sunum metni").
BİLİNÇLİ ÇIKTI DEĞİŞİKLİĞİ: Slayt Oranı seçiliyken kural / prompt metninde yalnız bu ifade değişir; seçili değilken çıktı aynı.
Kaynak docs/v26/slayt-oran-kural.json (her madde: p yol, old değişecek parça — metinde tam 1 kez, new yeni parça, r gerekçe).
HTML bloğu yoktur (Sunum kartındaki aynı cümle v26-deck-creative.js kaynağında düzeltildi).

Kullanım:  python3 -I docs/v26/slayt_oran_kural_ekle.py <html> [--undo]
Zincirde tipografi_ornek_ekle.py'den SONRA, ust_tarih_ekle.py'den ÖNCE; geri almada ust_tarih'ten sonra, tipografi_ornek'ten önce.
Kayıt `DATA.slideRatioRuleKit` (değiştirilen metinlerin özgün ve yeni hâli); --undo DATA'yı birebir eski hâline döndürür.
Parça metinde tam 1 kez geçmiyorsa (başka katman değiştirmiş ya da zaten uygulanmış) betik hiçbir şey yazmadan durur.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT, SRC = "slideRatioRuleKit", "slayt-oran-kural.json"
KEYS = ("rule",)


def die(m):
    sys.exit("HATA: " + m)


def load(t):
    a = t.index("<script>const DATA=") + len("<script>const DATA=")
    d, b = json.JSONDecoder().raw_decode(t, a)
    if json.dumps(d, ensure_ascii=False) != t[a:b]:
        die("DATA serileştirmesi birebir değil")
    return d, a, b


def node(d, p):
    """Yol: ["fields", alan id, "rule"]."""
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
    kit = {"note": "docs/v26/slayt_oran_kural_ekle.py (--undo)", "texts": []}
    for e in J["set"]:
        x, k = node(d, e["p"])
        s = x.get(k)
        if not isinstance(s, str) or s.count(e["old"]) != 1 or e["new"] == e["old"] or s.count(e["new"]):
            die("%s: parça metinde tam 1 kez yok ya da zaten uygulanmış" % "/".join(e["p"]))
        kit["texts"].append([e["p"], s, s.replace(e["old"], e["new"])])
        x[k] = s.replace(e["old"], e["new"])
    d[KIT] = kit


def main():
    if len(sys.argv) < 2:
        die("kullanım: slayt_oran_kural_ekle.py <html> [--undo]")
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
    print("slayt_oran_kural: %s" % ("geri alındı" if undo else "uygulandı"))


if __name__ == "__main__":
    main()
