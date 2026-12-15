#!/usr/bin/env python3
"""5. Google menüsü — veri katmanı (2026-12-15, kullanıcı isteği: "google ile ilgili tüm maddeleri "5. Google" başlığı altında
topla, ADS, Analytic, Tag Manager vb. başlıklar şeklinde kategorize et"). meta_menu_ekle.py'nin eşi.

Yalnız GÖRÜNÜM: bölümlere üç özellik ekler, başka hiçbir şeye dokunmaz.
  nav       — bölümün göründüğü ana menü alanı (AREA()); "google" = 5. Google. Kural / prompt / JSON parçası anlamı (KIND())
              değişmez: Pazarlama › Google Ads pazarlama kararı olarak kalır (PAZARLAMA VE İÇERİK KURALLARI, Pazarlama JSON'u).
  navGroup  — sol menüdeki grup başlığı (GRP()); veri `group`'u değişmez.
  navAfter  — menüde ve önceki / sonraki sırasında bu bölümün hemen arkasında gösterilir (NAVS(), meta_menu_kod.py);
              DATA'daki bölüm sırası ve kodları değişmez. Google bölümlerinin kendi içindeki sıra da bununla gruplara uyar
              (Data Studio Analytics'in, İşletme Profili Search Console'un arkasında).

5. Google › Hesap, Erişim & Google Cloud       : gg_scope, gg_cloud
5. Google › Tag Manager & Onay Modu            : gg_consent, gg_gtm
5. Google › Analytics & Raporlama              : gg_ga4, gg_looker
5. Google › Search Console & İşletme Profili   : gg_gsc, gg_gbp
5. Google › Ads & Merchant Center              : gg_ads, mk_gads (Pazarlama › Reklam'dan), gg_mc
5. Google › Kurulum Talimatı                   : gg_report
Diğer menülerde kalan Google kararları (Analitik, Onay Modu, Google ile giriş / reCAPTCHA / Google Cloud seçimleri, Yerel SEO,
SEO Araçları, YouTube, Gemini, kimlikler, rakip takibi, plan kayıtları) taşınmaz; v26-google-related.js "İlgili kararlar"
kartıyla gösterir.

Zincirde en sondadır (meta_menu_ekle.py'den sonra); bölümleri yeniden üreten bir veri betiği çalışırsa bunu yeniden çalıştırın.
Kullanım: python3 -I docs/v26/google_menu_ekle.py web-proje-gelistirme.html [--undo]
"""
import json, sys

GROUPS = [
    ("Hesap, Erişim & Google Cloud", ["gg_scope", "gg_cloud"]),
    ("Tag Manager & Onay Modu", ["gg_consent", "gg_gtm"]),
    ("Analytics & Raporlama", ["gg_ga4", "gg_looker"]),
    ("Search Console & İşletme Profili", ["gg_gsc", "gg_gbp"]),
    ("Ads & Merchant Center", ["gg_ads", "mk_gads", "gg_mc"]),
    ("Kurulum Talimatı", ["gg_report"]),
]
MOVE = {"mk_gads": "gg_ads"}  # başka menüden taşınan bölüm → arkasında gösterileceği bölüm
REORDER = {"gg_looker": "gg_ga4", "gg_gbp": "gg_gsc"}  # Google bölümü, menüde arkasına alınacağı bölüm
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
    gg = [s["id"] for s in secs if s.get("sub") == "google"]
    assert sorted(gg) == sorted(x for x in want if x not in MOVE), f"Google bölümleri değişmiş: {gg}"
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
                if x in MOVE:
                    assert s.get("sub") != "google"
                    s["nav"] = "google"
                    s["navAfter"] = MOVE[x]
                elif x in REORDER:
                    s["navAfter"] = REORDER[x]
                s["navGroup"] = g
                n += 1
        order = [s["id"] for s in secs]
        for x, t in list(MOVE.items()) + list(REORDER.items()):
            assert SI[t].get("sub") == "google", t
            assert t not in MOVE and t not in REORDER, f"zincirli navAfter: {x} → {t}"
        # NAVS() ile aynı kural: navAfter'sız bölümler DATA sırasında, navAfter'lı bölüm hedefinin arkasında
        nav = []
        for x in order:
            if x in want and x not in MOVE and x not in REORDER:
                nav.append(x)
                nav += [y for y, t in list(MOVE.items()) + list(REORDER.items()) if t == x]
        assert nav == want, f"menü sırası gruplarla tutmuyor: {nav}"
    new = json.dumps(data, ensure_ascii=False)
    assert "</script" not in new.lower() and "<!--" not in new
    html = html[:i] + new + html[i + end:]
    open(path, "w", encoding="utf-8").write(html)
    print(("geri alındı" if undo else "uygulandı") + f": {n} bölüm")


if __name__ == "__main__":
    main()
