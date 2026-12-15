#!/usr/bin/env python3
"""6. Meta menüsü — veri katmanı (2026-12-15, kullanıcı isteği: "meta ile ilgili maddeleri 6. Meta başlığı altında topla,
SEO başlığında yaptığımız gibi kategorize etmeye çalışalım").

Yalnız GÖRÜNÜM (seo_menu_ekle.py'nin eşi): bölümlere üç özellik ekler, başka hiçbir şeye dokunmaz.
  nav       — bölümün göründüğü ana menü alanı (AREA()); "meta" = 6. Meta. Kural / prompt / JSON parçası anlamı (KIND())
              değişmez: Pazarlama › Meta Ads pazarlama kararı olarak kalır (PAZARLAMA VE İÇERİK KURALLARI, Pazarlama JSON'u).
  navGroup  — sol menüdeki grup başlığı (GRP()); veri `group`'u değişmez.
  navAfter  — menüde ve önceki / sonraki sırasında bu bölümün hemen arkasında gösterilir (NAVS(), meta_menu_kod.py);
              DATA'daki bölüm sırası ve kodları değişmez.

6. Meta › Hesap, Rıza & Ölçüm            : mt_scope, mt_consent, mt_pixel
6. Meta › Facebook, Instagram & WhatsApp : mt_page, mt_ig, mt_wa
6. Meta › Reklam & Katalog              : mt_ads, mk_meta (Pazarlama › Reklam'dan, mt_ads'in arkasında), mt_catalog
6. Meta › Kurulum Talimatı               : mt_report
Diğer menülerde kalan Meta kararları (Sosyal Medya'daki Instagram / Facebook / Threads kararları, WhatsApp, kimlikler,
rakip takibi, plan kayıtları) taşınmaz; v26-meta-related.js "İlgili kararlar" kartıyla gösterir.

Zincirde en sondadır (seo_menu_ekle.py'den sonra); bölümleri yeniden üreten bir veri betiği çalışırsa bunu yeniden çalıştırın.
Kullanım: python3 -I docs/v26/meta_menu_ekle.py web-proje-gelistirme.html [--undo]
"""
import json, sys

GROUPS = [
    ("Hesap, Rıza & Ölçüm", ["mt_scope", "mt_consent", "mt_pixel"]),
    ("Facebook, Instagram & WhatsApp", ["mt_page", "mt_ig", "mt_wa"]),
    ("Reklam & Katalog", ["mt_ads", "mk_meta", "mt_catalog"]),
    ("Kurulum Talimatı", ["mt_report"]),
]
MOVE = {"mk_meta": "mt_ads"}  # bölüm → arkasında gösterileceği bölüm
KEYS = ("nav", "navGroup", "navAfter")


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
    SI = {s["id"]: s for s in secs}
    want = [x for _, L in GROUPS for x in L]
    missing = [x for x in want if x not in SI]
    assert not missing, f"bölüm yok: {missing}"
    n = 0
    for x in want:
        s = SI[x]
        for k in KEYS:
            if k in s:
                del s[k]
                n += 1
    if not undo:
        n = 0
        for g, L in GROUPS:
            for x in L:
                s = SI[x]
                if s.get("sub") != "meta":
                    assert x in MOVE, f"{x} Meta Servisleri bölümü değil ve taşıma tanımı yok"
                    assert not s.get("nav"), f"{x} başka bir menüye taşınmış"
                    s["nav"] = "meta"
                    s["navAfter"] = MOVE[x]
                s["navGroup"] = g
                n += 1
        # navAfter hedefi Meta menüsünde olmalı; Meta Servisleri bölümleri DATA'da istenen sırada olmalı
        order = [s["id"] for s in secs]
        mt = [x for x in want if x not in MOVE]
        assert [order.index(x) for x in mt] == sorted(order.index(x) for x in mt), "Meta bölümlerinin sırası değişmiş"
        for x, t in MOVE.items():
            assert SI[t].get("sub") == "meta", t
    new = json.dumps(data, ensure_ascii=False)
    assert "</script" not in new.lower() and "<!--" not in new
    html = html[:i] + new + html[i + end:]
    open(path, "w", encoding="utf-8").write(html)
    print(("geri alındı" if undo else "uygulandı") + f": {n} bölüm")


if __name__ == "__main__":
    main()
