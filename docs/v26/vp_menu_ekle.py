#!/usr/bin/env python3
"""Yıllık İçerik & Reklam Planı menüsü — gruplar, veri katmanı (2026-12-15, kullanıcı isteği: "12. Yıllık İçerik & Reklam Planı
bölümünü kendi içerisinde uygun şekilde kategorize et"). google_menu_ekle.py / meta_menu_ekle.py'nin eşi.

Yalnız GÖRÜNÜM: bölümlere iki özellik ekler, başka hiçbir şeye dokunmaz.
  navGroup  — sol menüdeki grup başlığı (GRP()); veri `group`'u ("Yıllık İçerik & Reklam Planı") değişmez.
  navAfter  — menüde ve önceki / sonraki sırasında bu bölümün hemen arkasında gösterilir (NAVS()); DATA'daki bölüm sırası,
              kodları ve kural / prompt sırası (vpRuleGroups, vp_menu_kod.py) değişmez.
Başka menüden bölüm taşınmaz (nav yok).

Kapsam, Hedefler & Takvim     : vp_scope, vp_products, vp_promos
Veri & Kelime Fırsatları      : vp_data, vp_intent, vp_kw, vp_gap
İçerik & Bağlantı Planı       : vp_links, vp_content, vp_prune
Reklam Kanalları & Kreatif    : vp_meta, vp_google, vp_social_ads, vp_other_ch, vp_retarget, vp_creative
Müşteri, Sadakat & Tavsiye    : vp_customers, vp_partners (menüde Mevcut Müşteri ve Sadakat Planı'nın arkasında)
Bütçe, Bölge & Dil            : vp_geo_budget, vp_i18n, vp_realloc
Test & Açılış Sayfaları       : vp_lift, vp_lp
Marka Bilinirliği             : vp_aw_scope, vp_aw_periods, vp_aw_ads, vp_aw_content, vp_aw_measure
Takip, Yönetim & Uygulama     : vp_results, vp_governance, vp_risk, vp_owners, vp_pool, vp_report

Zincirde google_menu_ekle.py'den sonra, seo_motor_ekle.py'den önce; vp_ekle.py yeniden çalışırsa bunu yeniden çalıştırın.
Yeni bir vp_ bölümü eklenirse GROUPS'a yazılmadan betik durur (bilerek: her bölümün grubu seçilmeli).
Kullanım: python3 -I docs/v26/vp_menu_ekle.py web-proje-gelistirme.html [--undo]
"""
import json, sys

GROUPS = [
    ("Kapsam, Hedefler & Takvim", ["vp_scope", "vp_products", "vp_promos"]),
    ("Veri & Kelime Fırsatları", ["vp_data", "vp_intent", "vp_kw", "vp_gap"]),
    ("İçerik & Bağlantı Planı", ["vp_links", "vp_content", "vp_prune"]),
    ("Reklam Kanalları & Kreatif", ["vp_meta", "vp_google", "vp_social_ads", "vp_other_ch", "vp_retarget", "vp_creative"]),
    ("Müşteri, Sadakat & Tavsiye", ["vp_customers", "vp_partners"]),
    ("Bütçe, Bölge & Dil", ["vp_geo_budget", "vp_i18n", "vp_realloc"]),
    ("Test & Açılış Sayfaları", ["vp_lift", "vp_lp"]),
    ("Marka Bilinirliği", ["vp_aw_scope", "vp_aw_periods", "vp_aw_ads", "vp_aw_content", "vp_aw_measure"]),
    ("Takip, Yönetim & Uygulama", ["vp_results", "vp_governance", "vp_risk", "vp_owners", "vp_pool", "vp_report"]),
]
REORDER = {"vp_partners": "vp_customers"}  # bölüm → menüde arkasına alınacağı bölüm
KEYS = ("navGroup", "navAfter")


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
    assert len(set(want)) == len(want), "aynı bölüm iki grupta"
    vp = [s["id"] for s in secs if s.get("sub") == "dataplan"]
    assert sorted(vp) == sorted(want), f"Yıllık plan bölümleri değişmiş: eksik {sorted(set(vp) - set(want))}, fazla {sorted(set(want) - set(vp))}"
    assert not any(SI[x].get("nav") for x in want), "nav taşıyan yıllık plan bölümü var"
    for x in want:
        for k in KEYS:
            SI[x].pop(k, None)
    n = 0
    if not undo:
        for g, L in GROUPS:
            for x in L:
                SI[x]["navGroup"] = g
                if x in REORDER:
                    SI[x]["navAfter"] = REORDER[x]
                n += 1
        for x, t in REORDER.items():
            assert SI[t].get("sub") == "dataplan" and t not in REORDER, t
        # NAVS() ile aynı kural: navAfter'sız bölümler DATA sırasında, navAfter'lı bölüm hedefinin arkasında
        nav = []
        for s in secs:
            x = s["id"]
            if x in want and x not in REORDER:
                nav.append(x)
                nav += [y for y, t in REORDER.items() if t == x]
        assert nav == want, f"menü sırası gruplarla tutmuyor: {nav}"
    new = json.dumps(data, ensure_ascii=False)
    assert "</script" not in new.lower() and "<!--" not in new
    open(path, "w", encoding="utf-8").write(html[:i] + new + html[i + end:])
    print(("geri alındı" if undo else "uygulandı") + f": {n or len(want)} bölüm")


if __name__ == "__main__":
    main()
