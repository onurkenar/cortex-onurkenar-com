#!/usr/bin/env python3
"""11. LinkedIn › LinkedIn Sayfası — veri katmanı (2026-12-15, kullanıcı isteği: "linkedin ile ilgili tüm maddeleri 11. Linkedin
menüsü altında topla" → "doğrudan linkedin'in altında olmasını düşündüğün maddeler" → "evet yapalım").

Yeni bölüm `ln_page` "LinkedIn Sayfası" (area:"marketing", sub:"linkedin", group "LinkedIn") 11. LinkedIn'in ilk bölümü olur
(DATA'da ln_account'tan hemen önce). Yalnız LinkedIn'e ait olup Pazarlama'da duran dört karar bu bölüme TAŞINIR (alanın
`section`'ı değişir; kimlik, seçenekler, kural, koşul, ajan aynı — kayıtlı seçimler korunur):
  mk_li_listing, mk_li_product_setup, mk_li_service_setup  (Pazarlama › Sosyal Medya)
  mk_employee_share                                        (Pazarlama › Yayım & Dağıtım)
Alanlar `fields` dizisinde ln_account'un ilk alanından önceye alınır. Bölüm kodları sıradan yeniden üretilir (%02d).
Rehber `sectionGuides.ln_page` (kaynaklar 2026-12-15'te başsız Chrome ile açılarak doğrulandı).
Kuralları Pazarlama'dan LinkedIn kural grubuna / prompttaki LINKEDIN bölümüne geçer (kod tarafı linkedin_sayfa_kod.py).

Geri alma kaydı DATA.linkedinPageKit ([alan, eski bölüm, önceki alan]); --undo DATA'yı birebir geri alır.
Zincirde en sondadır (seo_motor_ekle.py ve sonrasındaki veri betiklerinden sonra); öncekilerden biri yeniden çalışacaksa önce bunu --undo edin.
Kullanım: python3 -I docs/v26/linkedin_sayfa_ekle.py web-proje-gelistirme.html [--undo]
"""
import json, sys

SID = "ln_page"
BEFORE = "ln_account"
MOVE = ["mk_li_listing", "mk_li_product_setup", "mk_li_service_setup", "mk_employee_share"]
FROM = {"mk_li_listing": "mk_social", "mk_li_product_setup": "mk_social", "mk_li_service_setup": "mk_social", "mk_employee_share": "mk_dist"}
KIT = "linkedinPageKit"

SECTION = {
    "id": SID, "code": "", "name": "LinkedIn Sayfası",
    "desc": ("LinkedIn şirket sayfasında ürün ve hizmetlerin nasıl listeleneceğini, ürün ve hizmet sayfalarında hangi bölümlerin "
             "doldurulacağını ve çalışanların sayfa gönderilerini paylaşıp paylaşmayacağını belirler. Kararlar Pazarlama › Sosyal Medya › "
             "Mecralar'da LinkedIn seçilince açılır; reklam gerektirmez."),
    "en": "LinkedIn Page: Products, Services & Employee Sharing", "icon": "⌂", "group": "LinkedIn",
    "area": "marketing", "sub": "linkedin", "refs": ["mk_accounts", "oc_services"],
}
GUIDE = {
    "purpose": ("LinkedIn şirket sayfası, reklamların da adına yayınlandığı kurum kimliğidir. Bu bölüm sayfadaki ürün ve hizmet kayıtlarının "
                "sitedeki ürün / hizmet sayfalarıyla aynı tutulmasını, ürün ve hizmet sayfalarının LinkedIn incelemesinden geçecek kadar "
                "eksiksiz doldurulmasını ve çalışanların sayfa gönderilerini gönüllü ve ölçülü biçimde paylaşmasını sağlar."),
    "criteria": [
        "Ürünler mi, hizmetler mi listelenecek? Ürün sayfası (Product Page) yalnız LinkedIn'in belirlediği sektörlerdeki sayfalara açıktır (ör. B2B yazılım, bilgisayar donanımı, finansal hizmetler, eğitim, sağlık); hizmet sunan işletme Hizmet Sayfası (Service Page) kullanır.",
        "Ürün ile şirket aynı adı mı taşıyor? Aynı adlıysa amiral (flagship) ürün sayfası açılır ve yayından sonra adı ve logosu değiştirilemez; farklı adlı ürünler için en çok 35 ek ürün sayfası açılabilir, ziyaretçiye en son açılan 10'u gösterilir.",
        "Ürün sayfasında kategori seçildi mi? Kategori zorunludur; boş bırakılan sayfa incelemeden geçmez. Sayfa yayından önce LinkedIn ekibinin incelemesine gönderilir.",
        "Hizmet sayfası kimin profiliyle açılacak? Hizmet sayfası kişisel profilden yönetilir; şirket sayfasına “View services” düğmesiyle bağlamak için bağlayan kişinin, yöneticisi olduğu bütün LinkedIn sayfalarında tek yönetici olması gerekir.",
        "Çalışanlara sayfa gönderisi bildirilecek mi? Sayfa yöneticisi çalışanlara günde bir kez bildirim gönderebilir; çalışanlar bu bildirimleri kapatabilir.",
    ],
    "pitfalls": [
        "LinkedIn'deki ürün / hizmet adlarını, açıklamalarını ve bağlantılarını siteyle eşitlememek: sitede kaldırılan ya da adı değişen kalem LinkedIn'de eski haliyle kalır.",
        "Ürün sayfasını kategorisiz ya da yetersiz açıklamayla incelemeye göndermek: sayfa onaylanmaz, inceleme yeniden beklenir.",
        "Amiral ürün sayfasını aceleyle yayınlamak: ad ve logo yayından sonra değiştirilemez.",
        "Çalışanlar adına paylaşım yapmak ya da paylaşımı zorunlu tutmak; aynı metni herkese kopyalatmak.",
    ],
    "resources": [
        {"title": "LinkedIn — Create and publish a LinkedIn Product Page", "url": "https://www.linkedin.com/help/linkedin/answer/a548627",
         "note": "Ürün sayfası açma adımları, amiral ürün sayfası, zorunlu kategori, inceleme ve yayın; en çok 35 ek ürün sayfası, ziyaretçiye son 10'u gösterilir."},
        {"title": "LinkedIn — LinkedIn Product Pages", "url": "https://www.linkedin.com/help/linkedin/answer/a547610",
         "note": "Ürün sayfalarının hangi sektör gruplarındaki sayfalara açık olduğu."},
        {"title": "LinkedIn — Offer services on LinkedIn with your personal profile", "url": "https://www.linkedin.com/help/linkedin/answer/a569554",
         "note": "Kişisel profilden hizmet sayfası oluşturma; bazı özellikler Premium Business, Sales Navigator ya da Recruiter Lite ister."},
        {"title": "LinkedIn — Link your LinkedIn Service Page and Company Page", "url": "https://www.linkedin.com/help/linkedin/answer/a565686",
         "note": "Şirket sayfasına “View services” düğmesi; bağlayan kişi yöneticisi olduğu bütün sayfalarda tek yönetici olmalı."},
        {"title": "LinkedIn — Use Employee Notifications on LinkedIn Pages", "url": "https://www.linkedin.com/help/linkedin/answer/a549372",
         "note": "Sayfa gönderisini çalışanlara bildirme; yönetici günde bir kez bildirebilir, çalışanlar bildirimi kapatabilir."},
    ],
}


def renum(secs):
    for n, s in enumerate(secs):
        s["code"] = "%02d" % n


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    undo = "--undo" in sys.argv
    path = args[0] if args else "web-proje-gelistirme.html"
    html = open(path, encoding="utf-8").read()
    key = "const DATA="
    i = html.index(key) + len(key)
    data, end = json.JSONDecoder().raw_decode(html[i:])
    assert json.dumps(data, ensure_ascii=False) == html[i:i + end], "DATA serileştirmesi birebir değil"
    secs, fields = data["sections"], data["fields"]
    sids = [s["id"] for s in secs]
    assert all(s["code"] == "%02d" % n for n, s in enumerate(secs)), "bölüm kodları sıralı değil"
    FI = {f["id"]: f for f in fields}
    if undo:
        assert KIT in data and SID in sids, "katman uygulanmamış"
        kit = data.pop(KIT)
        assert [k[0] for k in kit] == MOVE
        moved = {fid: FI[fid] for fid in MOVE}
        rest = [f for f in fields if f["id"] not in moved]
        for fid, sec, prev in kit:
            f = moved[fid]
            f["section"] = sec
            ids = [x["id"] for x in rest]
            rest.insert(ids.index(prev) + 1, f)
        data["fields"] = rest
        assert not [f for f in rest if f["section"] == SID], "ln_page'de başka alan var"
        secs.pop(sids.index(SID))
        data["sectionGuides"].pop(SID, None)
        renum(secs)
        msg = "geri alındı"
    else:
        assert SID not in sids and KIT not in data, "katman zaten uygulanmış"
        assert BEFORE in sids
        for fid in MOVE:
            assert fid in FI, fid
            assert FI[fid]["section"] == FROM[fid], f"{fid} beklenen bölümde değil: {FI[fid]['section']}"
        for r in SECTION["refs"]:
            assert r in FI, r
        ids = [f["id"] for f in fields]
        kit = [[fid, FI[fid]["section"], ids[ids.index(fid) - 1]] for fid in MOVE]
        assert all(k[2] not in MOVE[MOVE.index(k[0]):] for k in kit)
        rest = [f for f in fields if f["id"] not in MOVE]
        at = next(n for n, f in enumerate(rest) if f["section"] == BEFORE)
        for f in (FI[x] for x in MOVE):
            f["section"] = SID
        data["fields"] = rest[:at] + [FI[x] for x in MOVE] + rest[at:]
        secs.insert(sids.index(BEFORE), dict(SECTION))
        renum(secs)
        assert SID not in data["sectionGuides"]
        data["sectionGuides"][SID] = GUIDE
        data[KIT] = kit
        msg = "uygulandı: ln_page + 4 alan"
    new = json.dumps(data, ensure_ascii=False)
    assert "</script" not in new.lower() and "<!--" not in new
    html = html[:i] + new + html[i + end:]
    open(path, "w", encoding="utf-8").write(html)
    print(msg)


if __name__ == "__main__":
    main()
