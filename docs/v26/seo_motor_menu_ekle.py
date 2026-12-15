#!/usr/bin/env python3
"""4. SEO › Arama Motorları grubu (2026-12-15, kullanıcı isteği: "bing ve yandex'i en azından alt kategori olarak gruplayalım,
olabildiğince karışıklığın önüne geçecek bir yapı ile geliştir, yapı ileride büyürse ayrıştırmak kolay olmalı").

Hedef arama motoru kararları Teknik SEO'dan çıkıp kendi bölümlerine taşınır; 4. SEO menüsünde Kurulum ile Denetim arasında
"Arama Motorları" grubu olarak görünür (4.1 Kurulum, 4.2 Arama Motorları, 4.3 Denetim):

  se_scope   Hedef Arama Motorları   seo_engines (kapı kararı; Diller ve Hizmet Coğrafyası Ortak Bilgiler kartında)
  se_bing    Bing (Microsoft)        seo_bing (YENİ: Bing Webmaster Kurulumu)
  se_yandex  Yandex                  seo_yandex
  se_other   Diğer Arama Motorları   seo_naver, seo_baidu, seo_seznam

Ayrıştırma kolaylığı: bölüm kimlikleri `se_` önekli, motor başına bir bölüm; menü yeri yalnız NAV / NAV_GROUP sabitlerinde.
İleride ayrı ana menü istenirse NAV değiştirilir (ve menü alanı tanımlanır); veri, alan kimlikleri ve kayıtlı seçimler aynı kalır.
Yeni motor = SECS'e bölüm + MOVE / yeni alan.

Alan kimlikleri değişmez (kayıtlı seçimler korunur). Bölümler veride Yerel SEO'nun arkasına girer (Proje Kuralları ve Claude
promptunda motor kuralları Teknik SEO yerine bu bölüm başlıklarının altında, Yerel SEO'dan sonra); bölüm kodları sıradan yeniden
üretilir. Teknik SEO rehberindeki motor maddeleri (ölçüt, tuzak, kaynaklar) yeni bölümlerin rehberlerine taşınır.
Ek olarak: Bing Webmaster Kurulumu önerisi (seo_engines → bing), Harita ve Yerel Dizin Kayıtları'na Bing Places / Yandex İşletme
önerisi, IndexNow anahtarı satırı motor kararlarındaki IndexNow seçimiyle de görünür, Yapay Zekâ › Microsoft Copilot ve Bing
önerisi yalnız Bing Webmaster Tools + AI Performance (doğrulama, site haritası ve IndexNow artık Bing bölümünde).

Bing bilgileri 2026-12-15'te resmî kaynaklardan: Bing Webmaster blogu (site haritası 2025-07, data-nosnippet 2025-10,
AI Performance 2026-02) ve aynı gün doğrulanmış yardım sayfaları (siteyi ekleme ve doğrulama, Crawl Control). Doğrulanamayanlar
yazılmadı: adres gönderme kotası, Block URLs süresi, rapor saklama süresi, noarchive / nocache.

Zincir: linkedin_sayfa_ekle.py'den SONRA (zincirin sonu; seo_motor_ekle.py ondan önce). Geri alma DATA.seoEngineNavKit'te; tekrar çalıştırılırsa önce geri alır.
Kullanım: python3 -I docs/v26/seo_motor_menu_ekle.py web-proje-gelistirme.html [--undo]
"""
import copy, json, sys

NAV, NAV_GROUP, AFTER = "audit", "Arama Motorları", "local"
GROUP = "SEO & Görünürlük"
KIT = "seoEngineNavKit"
SECS = [
    {"id": "se_scope", "name": "Hedef Arama Motorları", "en": "Target Search Engines", "icon": "⌕",
     "desc": "Sitenin hangi arama motorlarında görünür olacağını belirler; seçilen motorlara göre kurulum kararları, robots.txt, site haritası ve yerel kayıt önerileri açılır",
     "refs": ["mk_languages", "operating_region"]},
    {"id": "se_bing", "name": "Bing (Microsoft)", "en": "Bing (Microsoft)", "icon": "⊞",
     "desc": "Bing Webmaster Tools kurulumu: site doğrulama, site haritası, IndexNow, tarama hızı, snippet kuralları ve izleme. Bing'deki görünürlük Yahoo ve DuckDuckGo sonuçlarını da etkiler"},
    {"id": "se_yandex", "name": "Yandex", "en": "Yandex", "icon": "◇",
     "desc": "Yandex Webmaster kurulumu: site doğrulama, site haritası, ana adres yönlendirmesi, Clean-param, tarama hızı, site bölgesi, IndexNow ve izleme"},
    {"id": "se_other", "name": "Diğer Arama Motorları", "en": "Other Search Engines", "icon": "⋯",
     "desc": "Naver (Güney Kore), Baidu (Çin anakarası) ve Seznam (Çekya) için kurulum kararları"},
]
MOVE = {"seo_engines": "se_scope", "seo_yandex": "se_yandex", "seo_naver": "se_other", "seo_baidu": "se_other",
        "seo_seznam": "se_other"}
AGENT = ["poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru"]


def opt(value, label, explanation, scenario, example, rule):
    return {"value": value, "label": label, "explanation": explanation, "scenario": scenario, "example": example,
            "ruleDetail": rule}


BING = {
    "id": "seo_bing", "section": "se_bing", "label": "Bing Webmaster Kurulumu", "en": "Bing Webmaster Setup",
    "type": "multiselect", "showIf": [{"field": "seo_engines", "in": ["bing"]}],
    "explanation": "Bing'in siteyi nasıl tarayıp göstereceğini Bing Webmaster Tools, site haritası ve IndexNow üzerinden yapılandırır. Yalnız Hedef Arama Motorları'nda Bing seçiliyken görünür. Bing'deki görünürlük, algoritmik sonuçlarını Bing'den alan Yahoo'yu ve klasik sonuçlarını büyük ölçüde Bing'den alan DuckDuckGo'yu da etkiler. Copilot alıntılarını gösteren AI Performance raporu ve Bing Places, Yapay Zekâ › Microsoft Copilot ve Bing kararındadır.",
    "scenario": "Bing hedefleniyorsa doğrulama, site haritası, IndexNow ve izleme yeterli başlangıçtır; sunucusu yoğun saatlerde zorlanan sitelerde tarama hızı, bazı metinlerin arama snippet'inde ya da yapay zekâ özetinde görünmemesi gereken sitelerde snippet kuralları eklenir.",
    "example": "Bir e-ticaret sitesi Google Search Console'daki doğrulamasını Bing Webmaster Tools'a içe aktarır, site haritasını gönderir ve ürün eklendikçe IndexNow bildirimi yapar.",
    "rule": "Bing için şu kurulum yapılacaktır: {labels}.",
    "agents": AGENT,
    "recommend": [{"field": "seo_engines", "map": {"bing": ["verify", "sitemap", "indexnow", "monitor"]}}],
    "options": [
        opt("verify", "Site sahipliğini doğrula",
            "Site Bing Webmaster Tools'a eklenir ve doğrulanır: Google Search Console'dan içe aktarma, sitenin köküne konan BingSiteAuth.xml dosyası, ana sayfadaki msvalidate.01 meta etiketi ya da DNS'te CNAME kaydı.",
            "Bing hedefleniyorsa her zaman. Site zaten Search Console'da doğrulanmışsa içe aktarma en kısa yoldur.",
            "Search Console hesabıyla oturum açılır, site ve site haritaları Bing Webmaster Tools'a içe aktarılır.",
            "Site Bing Webmaster Tools'a eklenip Search Console'dan içe aktarma, kökteki BingSiteAuth.xml dosyası, ana sayfadaki msvalidate.01 meta etiketi ya da DNS CNAME kaydından biriyle doğrulanacak; meta etiketi kullanılırsa değer Ortak Bilgiler › Hesap ve Etiket Kimlikleri'ne (Bing Webmaster Tools — doğrulama değeri) yazılacaktır."),
        opt("sitemap", "Site haritasını gönder",
            "Bing site haritasını robots.txt'teki Sitemap satırından ya da Bing Webmaster Tools'tan alır; yeni gönderilen haritayı hemen, sonra en az günde bir okur. lastmod sayfa içeriğinin gerçek son değişiklik zamanı olmalı ve saatli ISO 8601 biçiminde yazılmalıdır; changefreq ve priority dikkate alınmaz. Haritanın içeriği Teknik SEO › Site Haritası Standardı'ndadır.",
            "Bing hedefleniyorsa her zaman.",
            "robots.txt'te Sitemap: https://ornek.com/sitemap.xml satırı bulunur ve aynı harita Bing Webmaster Tools'a da gönderilir.",
            "Site haritası robots.txt'teki Sitemap satırıyla bildirilecek ve Bing Webmaster Tools'a gönderilecek; lastmod yalnız içerik gerçekten değiştiğinde güncellenecek ve saatli ISO 8601 biçiminde yazılacak (changefreq ve priority Bing'de dikkate alınmaz)."),
        opt("indexnow", "IndexNow bildirimi",
            "Yeni, değişen ve silinen sayfalar IndexNow ile anında bildirilir; tek bildirim IndexNow'a katılan bütün arama motorlarıyla (Bing, Yandex, Naver, Seznam, Yep) paylaşılır. Anahtar dosyası ve gönderim biçimi Teknik SEO › Site Haritası Standardı ve Yapay Zekâ › Microsoft Copilot ve Bing'deki IndexNow kurallarıyla aynıdır.",
            "İçeriği sık değişen siteler (ürün, ilan, haber, blog); Bing yeni ve değişen adresler için IndexNow'u öneriyor.",
            "Yeni ürün yayımlandığında site ürün adresini IndexNow'a gönderir; Bing ve diğer katılımcı motorlar adresten aynı anda haberdar olur.",
            "Yeni, değişen ve silinen sayfalar yayın anında IndexNow ile bildirilecek; anahtar Ortak Bilgiler › Hesap ve Etiket Kimlikleri'ndeki IndexNow anahtarıdır ve sitenin kökünde <anahtar>.txt olarak yayımlanacak; bildirim IndexNow'a katılan diğer motorlarla paylaşıldığı için her motora ayrıca gönderilmeyecektir."),
        opt("crawl", "Tarama hızı Crawl Control'den",
            "Bingbot'un saat bazında ne kadar tarayacağı Bing Webmaster Tools › Crawl Control'den ayarlanır. robots.txt'e yazılan Crawl-delay bu ayarın önüne geçer; bu yüzden hız Crawl Control'den yönetilir.",
            "Sunucusu belirli saatlerde zorlanan siteler; çoğu sitede varsayılan tarama hızı yeterlidir.",
            "Kampanya saatlerinde yoğunlaşan bir site, Bingbot'un taramasını gece saatlerine kaydırır.",
            "Bingbot'un tarama hızı gerekirse Bing Webmaster Tools › Crawl Control'den saat dilimine göre ayarlanacak; robots.txt'te Bing için Crawl-delay yazılmayacaktır (yazılırsa Crawl Control ayarının önüne geçer)."),
        opt("snippet", "Snippet ve yapay zekâ özeti kuralları",
            "Bing nosnippet, max-snippet, max-image-preview ve max-video-preview yönergelerini ve data-nosnippet özniteliğini destekler. data-nosnippet ile işaretlenen metin dizine eklenir ve sıralanır ama arama snippet'lerinde ve yapay zekâ özetlerinde gösterilmez.",
            "Bağlamından koparılınca yanıltıcı olabilecek metinler (fiyat, kampanya koşulu, yasal uyarı) ya da özetlerde görünmesi istenmeyen bölümler.",
            "Kampanya koşullarını anlatan kutu data-nosnippet ile işaretlenir; sayfa aramada çıkar ama koşul metni özetlerde alıntılanmaz.",
            "Arama snippet'inde ya da yapay zekâ özetinde görünmemesi gereken bölümler data-nosnippet ile işaretlenecek; sayfa geneli kısıtlar (nosnippet, max-snippet, max-image-preview, max-video-preview) Teknik SEO › Robots Meta Etiketi kurallarıyla birlikte ve yalnız gerektiğinde kullanılacaktır."),
        opt("monitor", "Dizine ekleme ve uyarıları izle",
            "Bing Webmaster Tools'ta arama performansı, tarama ve dizine ekleme durumu ve uyarılar düzenli izlenir; tek bir adresin son tarama durumu URL denetimiyle görülür. Copilot alıntıları için AI Performance raporu Yapay Zekâ menüsündedir.",
            "Bing hedefleniyorsa her zaman; yayın sonrası ilk aylarda daha sık.",
            "Aylık kontrolde Bing'in taramadığı yeni kategori sayfaları fark edilir ve URL denetimiyle nedeni bulunur.",
            "Bing Webmaster Tools'taki arama performansı, tarama ve dizine ekleme uyarıları ayda en az bir kez gözden geçirilecek; sorunlu adresler URL denetimiyle kontrol edilecektir."),
    ],
}

BLOG = "https://blogs.bing.com/webmaster/"
GUIDES = {
    "se_scope": {
        "purpose": "Bu bölüm, sitenin hangi arama motorlarında görünür olacağını belirler. Seçim; motorlara özel kurulum kararlarını açar, robots.txt, site haritası ve yerel kayıt kararlarına öneri verir. Pazarın dili ve ülkesi seçimi belirler: Türkiye'de Google ve Bing çoğu zaman yeterlidir.",
        "criteria": ["Sitenin dilleri ve hizmet coğrafyası (Ortak Bilgiler) seçimin dayanağıdır; Diller'de Rusça varsa Yandex önerilir.",
                     "Bing'i hedeflemek Yahoo ve DuckDuckGo'yu da kapsar; ayrı kurulum gerekmez."],
        "pitfalls": [],
        "resources": [],
        "take": {"criteria": "pazara göre baştan seçilir", "pitfalls": "Siteyi yalnız Google'a göre kurmak",
                 "resources": ["searchengines.json", "duckduckgo.com"]},
    },
    "se_bing": {
        "purpose": "Bu bölüm, sitenin Bing Webmaster Tools'ta nasıl kurulacağını ve izleneceğini belirler. Bing'in dizini Yahoo ve DuckDuckGo sonuçlarını da besler; Copilot görünürlüğü Yapay Zekâ menüsünde ayrıca ele alınır.",
        "criteria": ["Site Search Console'da doğrulandıysa Bing'e içe aktarmak en kısa yoldur; doğrulama yöntemi ekibin erişimine göre seçilir.",
                     "İçerik sık değişiyorsa IndexNow ilk günden kurulmalı; tek bildirim Yandex, Naver ve Seznam'a da gider."],
        "pitfalls": ["robots.txt'e Bing için Crawl-delay yazmak: Crawl Control'deki saatlik ayarın önüne geçer.",
                     "lastmod'u her yayında otomatik güncellemek: Bing gerçek içerik değişikliği bekler, güvenilmeyen lastmod sinyali zayıflar."],
        "resources": [
            {"title": "Bing Webmaster — Site haritaları ve yapay zekâ destekli arama (Temmuz 2025)",
             "url": BLOG + "2025/7/Keeping-Content-Discoverable-with-Sitemaps-in-AI-Powered-Search/",
             "note": "Sitemap satırı ve Webmaster Tools'tan gönderim, sınırlar, saatli lastmod; changefreq ve priority yok sayılır; anlık bildirim için IndexNow."},
            {"title": "Bing Webmaster — data-nosnippet desteği (Ekim 2025)",
             "url": BLOG + "2025/10/Bing-Introduces-Support-for-the-data-nosnippet-HTML-Attribute/",
             "note": "İşaretli metin dizine eklenir, snippet ve yapay zekâ özetlerinde gösterilmez; desteklenen yönergeler."},
            {"title": "Bing Webmaster — AI Performance raporu (Şubat 2026, önizleme)",
             "url": BLOG + "2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/",
             "note": "Copilot ve Bing yapay zekâ özetlerindeki alıntılar; kurulumu Yapay Zekâ › Microsoft Copilot ve Bing'de."}],
        "take": {"resources": ["bing.com/webmasters"]},
    },
    "se_yandex": {
        "purpose": "Bu bölüm, sitenin Yandex Webmaster'da nasıl kurulacağını belirler. Yandex robots.txt'te Google'dan farklı davranır (Clean-param desteklenir, Host ve Crawl-delay artık dikkate alınmaz); bu farklar baştan kurulmazsa sonradan düzeltmek gerekir.",
        "criteria": ["Rusça konuşan kitle hedefleniyor mu? Hedeflenmiyorsa bu bölüm boş kalabilir.",
                     "Belirli bir bölgede hizmet veriliyorsa site bölgesi Yandex Webmaster'da belirtilir."],
        "pitfalls": ["Ana adresi robots.txt'teki Host yönergesiyle belirtmeye çalışmak: Yandex 2018'den beri yalnız 301 yönlendirmeye bakar.",
                     "www'li ve www'siz adresi tek site sanmak: Yandex ikisini ayrı site sayar, ana adres doğrulanmalıdır."],
        "resources": [],
        "take": {"resources": ["yandex"]},
    },
    "se_other": {
        "purpose": "Bu bölüm, Naver (Güney Kore), Baidu (Çin anakarası) ve Seznam (Çekya) için kurulum kararlarını toplar. Bu motorlar yalnız ilgili pazar hedefleniyorsa gerekir; Baidu'da yasal koşul (ICP kaydı) teknik kurulumdan önce gelir.",
        "criteria": ["Pazar hedefi gerçekten var mı? Yoksa bu bölüm boş kalır.",
                     "Çin anakarası hedefleniyorsa barındırma ve ICP kaydı kararı teknik SEO'dan önce verilir."],
        "pitfalls": ["Seznam doğrulama etiketini betikle (JavaScript) eklemek: Seznam yalnız sayfanın HTML'indeki etiketi kabul eder."],
        "resources": [],
        "take": {"resources": ["baidu.com", "alibabacloud.com", "seznam"]},
    },
}


def load(path):
    html = open(path, encoding="utf-8").read()
    key = "const DATA="
    i = html.index(key) + len(key)
    D, end = json.JSONDecoder().raw_decode(html[i:])
    assert json.dumps(D, ensure_ascii=False) == html[i:i + end], "DATA serileştirmesi birebir değil"
    return html, i, end, D


def fidx(D, fid):
    return next(n for n, f in enumerate(D["fields"]) if f["id"] == fid)


def undo(D):
    kit = D.pop(KIT, None)
    if not kit:
        return False
    D["fields"] = [f for f in D["fields"] if f["id"] not in kit["addedFields"]]
    for f in D["fields"]:
        if f["id"] in kit["fieldSection"]:
            f["section"] = kit["fieldSection"][f["id"]]
    for fid, orig in kit["origFields"].items():
        D["fields"][fidx(D, fid)] = orig
    D["sections"] = [s for s in D["sections"] if s["id"] not in kit["addedSections"]]
    seo = next(s for s in D["sections"] if s["id"] == "seo")
    seo["desc"] = kit["seoDesc"]
    D["sectionGuides"]["seo"] = kit["seoGuide"]
    for sid in kit["addedSections"]:
        D["sectionGuides"].pop(sid, None)
    return True


def apply(D):
    secs = D["sections"]
    ids = [s["id"] for s in secs]
    assert "seoEngineKit" in D, "önce seo_motor_ekle.py"
    assert not any(s["id"] in ids for s in SECS) and AFTER in ids
    FI = {f["id"]: f for f in D["fields"]}
    for fid in MOVE:
        assert FI[fid]["section"] == "seo", f"alan Teknik SEO'da değil: {fid}"
    assert BING["id"] not in FI
    orig_ids = ["local_listings", "mk_ids", "yz_microsoft"]
    seo = secs[ids.index("seo")]
    g = D["sectionGuides"]["seo"]
    D[KIT] = {"addedSections": [s["id"] for s in SECS], "addedFields": [BING["id"]],
              "fieldSection": {fid: "seo" for fid in MOVE},
              "origFields": {fid: copy.deepcopy(FI[fid]) for fid in orig_ids},
              "seoDesc": seo["desc"], "seoGuide": copy.deepcopy(g)}
    # bölümler: veride Yerel SEO'nun arkası; menüde Kurulum'un son bölümünün arkası (navAfter zinciri)
    kur = [s for s in secs if s.get("navGroup") == "Kurulum" and not s.get("navAfter")]
    assert kur, "seo_menu_ekle.py uygulanmamış"
    prev = kur[-1]["id"]
    pos = ids.index(AFTER) + 1
    for n, spec in enumerate(SECS):
        s = {"id": spec["id"], "code": "", "name": spec["name"], "en": spec["en"], "desc": spec["desc"], "group": GROUP,
             "icon": spec["icon"]}
        if spec.get("refs"):
            s["refs"] = spec["refs"]
        s.update({"nav": NAV, "navGroup": NAV_GROUP, "navAfter": prev})
        secs.insert(pos + n, s)
        prev = s["id"]
    for fid, sid in MOVE.items():
        FI[fid]["section"] = sid
    D["fields"].insert(fidx(D, "seo_engines") + 1, copy.deepcopy(BING))
    # Teknik SEO açıklaması motorları artık anmaz (seo_motor_ekle.py öncesi metin)
    seo["desc"] = D["seoEngineKit"]["desc"]
    # rehberler: Teknik SEO'daki motor maddeleri yeni bölümlere
    for sid, spec in GUIDES.items():
        take = spec.get("take", {})
        ng = {"purpose": spec["purpose"], "criteria": list(spec["criteria"]), "pitfalls": list(spec["pitfalls"]),
              "resources": []}
        for k in ("criteria", "pitfalls"):
            if k in take:
                hit = [c for c in g[k] if take[k] in c]
                assert len(hit) == 1, f"{sid} {k}: {take[k]}"
                g[k].remove(hit[0])
                ng[k].insert(0, hit[0])
        for key in take.get("resources", []):
            hit = [r for r in g["resources"] if key in r["url"]]
            assert hit, f"{sid} kaynak yok: {key}"
            for r in hit:
                g["resources"].remove(r)
            ng["resources"] += hit
        ng["resources"] += spec["resources"]
        D["sectionGuides"][sid] = ng
    # öneriler ve görünme koşulları
    ll = FI["local_listings"]
    ll["recommend"] = (ll["recommend"] if isinstance(ll.get("recommend"), list) else [ll["recommend"]]) + [
        {"field": "seo_engines", "map": {"bing": ["bing"], "yandex": ["yandex"]}}]
    row = next(a for a in FI["mk_ids"]["accounts"] if a["k"] == "indexnow_key")
    row["when"] += [{"field": "seo_bing", "in": ["indexnow"]}, {"field": "seo_yandex", "in": ["indexnow"]},
                    {"field": "seo_naver", "in": ["indexnow"]}, {"field": "seo_seznam", "in": ["indexnow"]}]
    ym = FI["yz_microsoft"]["recommend"]
    hit = [r for r in ym if r["field"] == "seo_engines"]
    assert len(hit) == 1 and hit[0]["map"] == {"bing": ["bwt", "indexnow", "indexnow_key"]}
    hit[0]["map"] = {"bing": ["bwt"]}
    # denetim: değerler var mı
    vals = {f["id"]: {o["value"] for o in f.get("options") or [] if isinstance(o, dict)} for f in D["fields"]}
    for c in row["when"]:
        assert set(c["in"]) <= vals[c["field"]], c
    assert {"bing", "yandex"} <= vals["local_listings"]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    path = args[0] if args else "web-proje-gelistirme.html"
    html, i, end, D = load(path)
    was = undo(D)
    if "--undo" not in sys.argv:
        apply(D)
    for n, s in enumerate(D["sections"]):
        s["code"] = "%02d" % n
    out = json.dumps(D, ensure_ascii=False)
    assert "</script" not in out.lower() and "<!--" not in out
    open(path, "w", encoding="utf-8").write(html[:i] + out + html[i + end:])
    print(("geri alındı" if "--undo" in sys.argv else ("yeniden uygulandı" if was else "uygulandı"))
          + f": {len(D['sections'])} bölüm")


if __name__ == "__main__":
    main()
