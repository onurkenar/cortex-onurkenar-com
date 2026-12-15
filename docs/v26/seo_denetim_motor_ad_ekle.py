#!/usr/bin/env python3
"""SEO Denetimi › Denetim Kapsamı'ndaki motor kararının adı (2026-12-15, proje geneli çakışma taraması, Tablo 1 › 3; görev
"Pazar yeri mağazaları kategorisi" oturumundan): iki karar aynı menüde aynı adı taşıyordu —
  seo_engines  "Hedef Arama Motorları"  (SEO › Arama Motorları › Hedef Arama Motorları) sitenin görünmek istediği motorlar
  au_engines   "Hedef Arama Motorları"  (SEO › Denetim › Denetim Kapsamı)               denetlenecek motorlar
au_engines → "Denetlenecek Arama Motorları" (en "Search Engines to Audit"); açıklamaya ayrım cümlesi; bu kararı adıyla anan metin
(AI Arama Görünürlüğü Kontrolleri senaryosu) güncellenir. Karar kimliği, seçenekleri, öneri bağlantısı ve kayıtlı seçimler değişmez.
Kartlar (İlgili kararlar, Yapılacaklar, dashboard, kılavuz) alan adını veriden okur; kodda "Hedef Arama Motorları" geçen yerler
seo_engines'i anlatır, değişmez. au_engines'in kural metni adı içermez.

au_* alanlarını docs/seo-denetimi/seo_denetimi_ekle.py, seçeneklerini seo_motor_ekle.py yazar; bu katman onlardan SONRA,
zincirin sonunda çalışır. Geri alma DATA.auEngineNameKit'te; tekrar çalıştırılırsa önce geri alır.
Kullanım: python3 -I docs/v26/seo_denetim_motor_ad_ekle.py web-proje-gelistirme.html [--undo]
"""
import json, sys

KIT = "auEngineNameKit"
OLD = "Hedef Arama Motorları"
NEW = "Denetlenecek Arama Motorları"
NOTE = (" Sitenin hedeflediği motorlar SEO › Hedef Arama Motorları'ndadır; buradaki seçim yalnız denetimin kapsamını "
        "belirler.")
# (alan, anahtar, eski, yeni) — eski metin alanda tam 1 kez geçmeli
EDITS = [
    ("au_engines", "label", OLD, NEW),
    ("au_engines", "en", "Target Search Engines", "Search Engines to Audit"),
    ("au_geo_checks", "scenario", OLD + "'nda yapay zekâ aramaları", NEW + "'nda yapay zekâ aramaları"),
]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    path = args[0] if args else "web-proje-gelistirme.html"
    html = open(path, encoding="utf-8").read()
    key = "const DATA="
    i = html.index(key) + len(key)
    D, end = json.JSONDecoder().raw_decode(html[i:])
    assert json.dumps(D, ensure_ascii=False) == html[i:i + end], "DATA serileştirmesi birebir değil"
    FI = {f["id"]: f for f in D["fields"]}
    kit = D.pop(KIT, None)
    if kit:  # geri al
        for fid, k, v in kit:
            FI[fid][k] = v
    if "--undo" not in sys.argv:
        saved = []
        for fid, k, old, new in EDITS:
            assert FI[fid][k].count(old) == 1, f"{fid}.{k}: '{old}' tam 1 kez geçmiyor"
            saved.append([fid, k, FI[fid][k]])
            FI[fid][k] = FI[fid][k].replace(old, new)
        e = FI["au_engines"]["explanation"]
        assert NOTE.strip() not in e
        saved.append(["au_engines", "explanation", e])
        FI["au_engines"]["explanation"] = e + NOTE
        D[KIT] = saved
    out = json.dumps(D, ensure_ascii=False)
    assert "</script" not in out.lower() and "<!--" not in out
    open(path, "w", encoding="utf-8").write(html[:i] + out + html[i + end:])
    print("geri alındı" if "--undo" in sys.argv else ("yeniden uygulandı" if kit else "uygulandı"))


if __name__ == "__main__":
    main()
