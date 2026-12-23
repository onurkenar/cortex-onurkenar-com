#!/usr/bin/env python3
"""Kurumsal Kimlik ↔ Kreatif Tipografi bağlantısı (2026-12-23, kullanıcı onayı). Yalnız görünüm.

Kod: v26-type-related.js yeni blok (v26-area-dash'ten önce, v26-deck-creative'den sonra). Kurumsal Kimlik ve Kreatif Tipografi &
Renk Kullanımı rehberindeki "İlgili kararlar" kartına (v26-deck-creative.js) tipografi grubu ekler; öncelik notu grubun nedenindedir.
DATA, v26-overlap.js (kt_type_rules ↔ brand_type_rules çifti zaten var), kural, prompt ve JSON değişmez.

Kullanım:  python3 -I docs/v26/tipografi_baglanti_ekle.py <html> [--undo]
Zincirde sunum_kreatif_ekle.py'den SONRA (onun kartını sarmalar), ust_tarih_ekle.py'den ÖNCE; geri almada ust_tarih'ten sonra,
sunum_kreatif'ten önce. Tekrar çalıştırılabilir.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAME, AFTER = "v26-type-related", '<script id="v26-deck-creative">'


def die(m):
    sys.exit("HATA: " + m)


def main():
    if len(sys.argv) < 2:
        die("kullanım: tipografi_baglanti_ekle.py <html> [--undo]")
    path, undo = sys.argv[1], "--undo" in sys.argv
    t = open(path, encoding="utf-8").read()
    a = t.index("<script>const DATA=") + len("<script>const DATA=")
    d, b = json.JSONDecoder().raw_decode(t, a)
    if json.dumps(d, ensure_ascii=False) != t[a:b]:
        die("DATA serileştirmesi birebir değil")
    for k in ("kt_type_rules", "kt_color_ratio", "brand_type_rules", "brand_body_text", "brand_type_scale", "brand_type_table"):
        if sum(f["id"] == k for f in d["fields"]) != 1:
            die("veride yok: " + k)
    head, tail = t[:b], t[b:]
    L = re.findall(r'<script id="%s">.*?</script>\n' % NAME, tail, re.S)
    if len(L) > 1:
        die("birden çok blok")
    if L:
        tail = tail.replace(L[0], "")
    if not undo:
        body = open(os.path.join(HERE, NAME + ".js"), encoding="utf-8").read()
        if "</script" in body or "<!--" in body:
            die("blokta kapanış etiketi")
        at = '<script id="v26-area-dash">'
        if tail.count(at) != 1 or tail.count(AFTER) != 1 or tail.index(AFTER) > tail.index(at):
            die("bağlantı noktası: v26-deck-creative bloğu v26-area-dash'ten önce tek olmalı")
        tail = tail.replace(at, '<script id="%s">\n%s</script>\n' % (NAME, body) + at)
    open(path, "w", encoding="utf-8").write(head + tail)
    print("%s: %s" % (NAME, "geri alındı" if undo else "uygulandı"))


if __name__ == "__main__":
    main()
