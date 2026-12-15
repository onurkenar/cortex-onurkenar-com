#!/usr/bin/env python3
"""4. SEO menüsü — veri katmanı (2026-12-15, kullanıcı isteği: "tüm SEO ile ilgili kararları 4. SEO Denetimi maddesi
altında topla, maddenin adını 4. SEO olarak revize et ve maddelemeyi Kurulum ve Denetim şeklinde sırala").

Yalnız GÖRÜNÜM: bölümlere iki özellik ekler, başka hiçbir şeye dokunmaz.
  nav       — bölümün göründüğü ana menü alanı (AREA()); "audit" = 4. SEO. Kural / prompt / JSON parçası anlamı
              (KIND()) değişmez: SEO / Semantik, Yapısal Veri, AI Arama, Yerel SEO proje kuralı; SEO Araçları pazarlama
              kararı olarak kalır.
  navGroup  — sol menüdeki grup başlığı (GRP()); veri `group`'u (talimat fazları, Proje Kuralları) değişmez.

4. SEO › Kurulum : seo, seo_content (varsa), schema, geo, local (Kararlar › SEO & Görünürlük'ten) + mk_st_* (Pazarlama › SEO Araçları'ndan)
4. SEO › Denetim : sub="audit" bölümleri (au_*)
Kararlar'da kalan Analitik bölümünün menü grubu "SEO & Görünürlük" yerine "Ölçüm & Analitik".

Zincirde en sondadır (vp_ekle.py'den sonra); bölümleri yeniden üreten bir veri betiği çalışırsa bunu yeniden çalıştırın.
Kullanım: python3 -I docs/v26/seo_menu_ekle.py web-proje-gelistirme.html [--undo]
"""
import json, sys

KURULUM = ["seo", "seo_content", "schema", "geo", "local"]  # seo_content: seo_bol_ekle.py (2026-12-15), yoksa atlanır
ANALYTICS = ("analytics", "Ölçüm & Analitik")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    undo = "--undo" in sys.argv
    path = args[0] if args else "web-proje-gelistirme.html"
    html = open(path, encoding="utf-8").read()
    key = "const DATA="
    i = html.index(key) + len(key)
    data, end = json.JSONDecoder().raw_decode(html[i:])
    old = html[i:i + end]
    assert json.dumps(data, ensure_ascii=False) == old, "DATA serileştirmesi birebir değil"
    secs = data["sections"]
    ids = {s["id"] for s in secs}
    missing = [x for x in KURULUM + [ANALYTICS[0]] if x not in ids and x != "seo_content"]
    assert not missing, f"bölüm yok: {missing}"
    n = 0
    for s in secs:
        for k in ("nav", "navGroup"):
            if k in s:
                del s[k]
                n += 1
    if not undo:
        n = 0
        for s in secs:
            if s["id"] in KURULUM or s["id"].startswith("mk_st_"):
                s["nav"] = "audit"
                s["navGroup"] = "Kurulum"
                n += 1
            elif s.get("sub") == "audit":
                s["navGroup"] = "Denetim"
                n += 1
            elif s["id"] == ANALYTICS[0]:
                s["navGroup"] = ANALYTICS[1]
                n += 1
        # Kurulum bölümleri sırada Denetim'den önce olmalı (menü ve önceki/sonraki sırası)
        order = [s["id"] for s in secs]
        kur = [order.index(s["id"]) for s in secs if s.get("navGroup") == "Kurulum"]
        den = [order.index(s["id"]) for s in secs if s.get("navGroup") == "Denetim"]
        assert kur and den and max(kur) < min(den), "Kurulum bölümleri Denetim'den önce değil"
    new = json.dumps(data, ensure_ascii=False)
    assert "</script" not in new.lower() and "<!--" not in new
    html = html[:i] + new + html[i + end:]
    open(path, "w", encoding="utf-8").write(html)
    print(("geri alındı" if undo else "uygulandı") + f": {n} bölüm")


if __name__ == "__main__":
    main()
