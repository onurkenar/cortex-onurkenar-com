#!/usr/bin/env python3
"""00. Proje › Proje Özü — veri katmanı (2026-12-15, kullanıcı isteği: "00. Proje isminde bir ana kategori oluşturalım,
1. Ortak Bilgiler menüsünün üstünde olmalı, bu menüde en fazla 10 madde olmalı, kullanıcı ilk olarak burada ne yapmak istediğini
detaylı şekilde anlatacak … diğer maddelerin kararları çoğu zaman bu 10 maddeye bakılarak verilecek"; kullanıcı kararları:
önerilen 10 madde, İş Modeli ve Hizmet Coğrafyası Ortak Bilgiler'den taşınır, numaralar 00.1 … 00.10).

Yeni bölüm `project_brief` "Proje Özü" (alan yok → KIND "project": kuralları Proje Kuralları'nda ve Claude promptunda en başta;
`nav:"brief"` → menü alanı "brief" = 00. Proje). Veride ilk bölümdür; bölüm kodları sıradan yeniden üretilir (%02d).
On karar bu bölüme TAŞINIR (alanın `section`'ı değişir; kimlik, seçenekler, kural, koşul, öneri, ajan aynı — kayıtlı seçimler,
showIf / recommend bağları ve JSON içe aktarma korunur). Alanlar `fields` dizisinin başına bu sırayla alınır:
  project_summary, project_purpose, project_problems, project_goals, project_success,
  project_type, modules_extra, sector                      (Kararlar › Proje)
  business_model, operating_region                         (Ortak Bilgiler › İşletme & Pazar)
Rehber `sectionGuides.project_brief`; Proje ve İşletme & Pazar bölümlerinin açıklaması ve rehberi taşınan maddeler çıkarılarak
güncellenir (özgün metinler kit'te). Kaynaklar Proje ve İşletme & Pazar rehberlerinde daha önce doğrulanmış adreslerdir.

Geri alma kaydı DATA.projectBriefKit; --undo DATA'yı birebir geri alır.
Zincirde en sondadır (seo_motor_menu_ekle.py'den sonra); öncekilerden biri yeniden çalışacaksa önce bunu --undo edin.
Kod tarafı: docs/proje-ozu/ozu_kod.py (menü alanı, numaralar, açılış, mikrofon).
Kullanım: python3 -I docs/proje-ozu/ozu_ekle.py web-proje-gelistirme.html [--undo]
"""
import copy, json, sys

SID = "project_brief"
KIT = "projectBriefKit"
MOVE = ["project_summary", "project_purpose", "project_problems", "project_goals", "project_success",
        "project_type", "modules_extra", "sector", "business_model", "operating_region"]
FROM = {**{k: "project" for k in MOVE[:8]}, "business_model": "oc_market", "operating_region": "oc_market"}

SECTION = {
    "id": SID, "code": "", "name": "Proje Özü",
    "desc": ("Projenin ne olduğunu, neden yapıldığını, hangi problemleri çözeceğini, hedeflerini ve başarı ölçütlerini kendi "
             "cümlelerinizle anlattığınız; proje türünü, ek modülleri, sektörü, iş modelini ve hizmet coğrafyasını seçtiğiniz başlangıç "
             "bölümü. Diğer menülerdeki kararların çoğu bu on maddeye bakılarak verilir. Metin kutularını mikrofon düğmesiyle konuşarak "
             "da doldurabilirsiniz."),
    "en": "Project Brief", "icon": "◉", "group": "Başlangıç", "nav": "brief",
}
GUIDE = {
    "purpose": ("Bu bölüm projenin özüdür: ne yapmak istediğinizi kendi cümlelerinizle anlatırsınız (tanım, neden, problemler, hedefler, "
                "başarı ölçütleri) ve sonraki bütün kararların bağlı olduğu beş temel seçimi yaparsınız (proje türü, ek modüller, sektör, "
                "iş modeli, hizmet coğrafyası). Proje türü ve ek modüller hangi kararların sorulacağını belirler (üyelik, ödeme, içerik "
                "yönetimi, iş modülleri); iş modeli ve hizmet coğrafyası hedef kitleyi, dili, yerel SEO'yu, reklam hedeflemesini ve "
                "gizlilik rejimini (KVKK / GDPR) etkiler. Claude ve ekip her kararı bu on maddenin ışığında yorumlar; bu yüzden ilk "
                "doldurulan menüdür."),
    "criteria": [
        "Tanım, neden, problemler, hedefler ve başarı ölçütlerini her biri ortalama 60 kelimelik kısa paragraflarla yazın; somut olun (\"daha çok müşteri\" yerine \"altı ayda aylık 150 çevrim içi randevu\"). Üst sınır yoktur, ama her kutuya yalnız kendi konusunu yazın. Yazmak yerine mikrofon düğmesiyle konuşabilirsiniz; metni sonra düzeltin.",
        "Sitenin ana amacı ne: tanıtım mı, satış mı, üyelik mi, içerik yayını mı? Proje türünü bu ana amaca göre seçin; yan işlevler sonradan eklenebilir.",
        "Ziyaretçiler giriş yapıp kişisel bilgi girecek veya ödeme yapacak mı? Yapacaksa SaaS, portal veya e-ticaret gibi uygulama türleri; yapmayacaksa kurumsal site veya blog türleri daha uygundur.",
        "Modülleri proje türünden ayrı düşünün: bir kurumsal site de küçük bir mağaza, randevu takvimi ya da eğitim bölümü içerebilir. Proje türü E-Ticaret, Rezervasyon veya LMS ise ilgili modül için öneri çıkar; modüllerin ayrıntıları Kararlar › İş Modülleri'ndedir.",
        "Sektörü işletmenin ana gelir kaynağına göre seçin; birden çok işi varsa ana işi seçip diğerlerini Kararlar › Proje'deki Faaliyet Alanı'na ve notlara yazın.",
        "İş modelini ana gelirin geldiği müşteriye göre seçin; iki kitleye ayrı satış yapılıyorsa “Hem kurumlara hem bireylere” seçin.",
        "Hizmet coğrafyasını bugünkü gerçek duruma göre seçin; planlanan genişlemeyi Ortak Bilgiler › İşletme & Pazar'daki Hizmet Bölgesi Ayrıntısı'na not olarak yazabilirsiniz. Türkiye dışına hizmet veriliyorsa GDPR önerisi çıkar.",
    ],
    "pitfalls": [
        "Hedefleri ve başarı ölçütlerini boş bırakmak ya da \"modern ve hızlı bir site\" gibi ölçülemeyen ifadelerle geçmek: hangi özelliğin önce yapılacağı ve yayından sonra neyin izleneceği belirsiz kalır.",
        "Birden fazla türü aynı anda hedeflemek (ör. hem blog hem pazar yeri hem eğitim platformu) kapsamı ve maliyeti hızla büyütür; önce ana türü seçip diğerlerini sonraki aşamaya bırakın.",
        "Sitede ödeme alacak bir modülü (mağaza, kaporalı rezervasyon, kurs satışı) sonradan eklemek: ödeme altyapısı, yasal metinler ve sipariş paneli baştan planlanmazsa site büyük ölçüde yeniden yapılır.",
        "Bu maddeleri sonradan değiştirip bağlı kararları gözden geçirmemek: tür, modül, iş modeli ya da coğrafya değişince açılan / kapanan kararlar ve öneriler de değişir; gizlenen eski seçimler silinmez ama kurallara girmez.",
        "Mikrofonla yazdırılan metni okumadan bırakmak: konuşma tanıma özel adları, marka adlarını ve sayıları yanlış yazabilir.",
    ],
    "resources": [
        {"title": "GOV.UK Service Manual — Agile delivery", "url": "https://www.gov.uk/service-manual/agile-delivery",
         "note": "Bir dijital hizmetin keşif, deneme ve canlıya çıkış aşamalarının nasıl planlanacağını sade dille anlatan kamu rehberi."},
        {"title": "Google'daki yerel sıralamanızı yükseltme", "url": "https://support.google.com/business/answer/7091?hl=tr",
         "note": "Yerel aramada alaka, uzaklık ve bilinirlik etkenleri; hizmet bölgesinin doğru tanımlanması."},
        {"title": "Sayfalarınızın yerelleştirilmiş sürümleri", "url": "https://developers.google.com/search/docs/specialty/international/localized-versions?hl=tr",
         "note": "Birden çok dil ya da ülke için sayfa sürümlerinin arama motorlarına tanıtılması."},
    ],
}
PROJECT_DESC = ("Projenin adını, geliştirme, test ve canlı ortamlarını, sektör ayrıntılarını (faaliyet alanı, sektöre özel düzenlemeler, "
                "firma büyüklüğü, sektöre özgü notlar), modül profilini ve sayfa türlerini tanımlar. Projenin tanımı, nedeni, problemleri, "
                "hedefleri, başarı ölçütleri, türü, ek modülleri, sektörü, iş modeli ve hizmet coğrafyası Proje menüsündeki Proje Özü "
                "bölümündedir; bu bölümdeki kararlar onlara göre verilir")
PROJECT_PURPOSE = ("Bu bölüm projenin adını, hangi ortamlarda (geliştirme, test, canlı) çalışacağını ve işletmenin sektör ayrıntılarını "
                   "tanımlar. Projenin tanımı, türü, ek modülleri, sektörü, iş modeli ve hizmet coğrafyası Proje › Proje Özü'nde verilir; "
                   "buradaki ayrıntılar (faaliyet alanı, sektöre özel düzenlemeler, firma büyüklüğü, modül profili, sayfa türleri) o "
                   "seçimlere göre doldurulur. Sektör ayrıntıları site içeriğinin, güven unsurlarının ve yasal yükümlülüklerin hangi "
                   "kurallara göre hazırlanacağını belirler.")
PROJECT_CRIT_MOVED = [0, 1, 2, 4, 7, 10]   # Proje Özü rehberine taşınan ölçütler (özgün sıra)
PROJECT_PIT_MOVED = [0, 5, 6]
MARKET_DESC = ("İşletmenin hangi dillerde hizmet verdiğini, hizmet bölgesinin ayrıntısını, kitlenin cihaz kullanımını ve ürün / hizmet "
               "listesini tek yerde tutar; proje, pazarlama ve SEO denetimi kararları bu bilgilere göre verilir. İş modeli ve hizmet "
               "coğrafyası Proje › Proje Özü'ndedir")
MARKET_PURPOSE = ("Bu bölüm işletmenin temel pazar bilgilerini tutar: hangi dillerde hizmet veriyor, hizmet bölgesinin ayrıntısı ne, "
                  "kitlesi siteye hangi cihazdan geliyor, ne satıyor. Önceden bu bilgiler proje, hedef kitle ve SEO denetimi "
                  "bölümlerinde farklı seçeneklerle ayrı ayrı soruluyordu; şimdi bir kez burada verilir ve bütün bölümler aynı cevabı "
                  "kullanır. Kime satıldığı (iş modeli) ve hizmet coğrafyası Proje › Proje Özü'nde seçilir.")
MARKET_CRIT_MOVED = [0, 1]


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
    secs, fields, guides = data["sections"], data["fields"], data["sectionGuides"]
    sids = [s["id"] for s in secs]
    assert all(s["code"] == "%02d" % n for n, s in enumerate(secs)), "bölüm kodları sıralı değil"
    FI = {f["id"]: f for f in fields}
    SI = {s["id"]: s for s in secs}
    if undo:
        assert KIT in data and SID in sids, "katman uygulanmamış"
        kit = data.pop(KIT)
        assert [k[0] for k in kit["move"]] == MOVE
        moved = {fid: FI[fid] for fid in MOVE}
        rest = [f for f in fields if f["id"] not in moved]
        for fid, sec, prev, _ in sorted(kit["move"], key=lambda k: k[3]):  # özgün sırayla: önceki komşu hep yerindedir
            f = moved[fid]
            f["section"] = sec
            ids = [x["id"] for x in rest]
            rest.insert(ids.index(prev) + 1 if prev else 0, f)
        data["fields"] = rest
        assert not [f for f in rest if f["section"] == SID], "project_brief'te başka alan var"
        secs.pop(sids.index(SID))
        guides.pop(SID, None)
        for sid, k in (("project", "desc"), ("oc_market", "desc")):
            SI[sid][k] = kit["orig"][sid + "." + k]
        guides["project"] = kit["orig"]["guide.project"]
        guides["oc_market"] = kit["orig"]["guide.oc_market"]
        renum(secs)
        msg = "geri alındı"
    else:
        assert SID not in sids and KIT not in data, "katman zaten uygulanmış"
        assert not any(s.get("nav") == "brief" for s in secs)
        for fid in MOVE:
            assert fid in FI, fid
            assert FI[fid]["section"] == FROM[fid], f"{fid} beklenen bölümde değil: {FI[fid]['section']}"
        gp, gm = guides["project"], guides["oc_market"]
        assert len(gp["criteria"]) == 11 and len(gp["pitfalls"]) == 7 and len(gm["criteria"]) == 5, "rehber yapısı değişmiş"
        assert gp["criteria"][10].startswith("Modülleri proje türünden ayrı düşünün")
        assert gp["criteria"][7].startswith("Sektörü işletmenin ana gelir kaynağına göre")
        assert gm["criteria"][0].startswith("İş modelini") and gm["criteria"][1].startswith("Hizmet coğrafyasını")
        ids = [f["id"] for f in fields]
        kit = {"move": [[fid, FI[fid]["section"], ids[ids.index(fid) - 1] if ids.index(fid) else "", ids.index(fid)] for fid in MOVE]}
        kit["orig"] = {"project.desc": SI["project"]["desc"], "oc_market.desc": SI["oc_market"]["desc"],
                       "guide.project": copy.deepcopy(gp), "guide.oc_market": copy.deepcopy(gm)}
        rest = [f for f in fields if f["id"] not in MOVE]
        for fid in MOVE:
            FI[fid]["section"] = SID
        data["fields"] = [FI[x] for x in MOVE] + rest
        secs.insert(0, dict(SECTION))
        renum(secs)
        assert SID not in guides
        guides[SID] = GUIDE
        SI["project"]["desc"] = PROJECT_DESC
        SI["oc_market"]["desc"] = MARKET_DESC
        gp["purpose"] = PROJECT_PURPOSE
        gp["criteria"] = [c for n, c in enumerate(gp["criteria"]) if n not in PROJECT_CRIT_MOVED]
        gp["pitfalls"] = [c for n, c in enumerate(gp["pitfalls"]) if n not in PROJECT_PIT_MOVED]
        gm["purpose"] = MARKET_PURPOSE
        gm["criteria"] = [c for n, c in enumerate(gm["criteria"]) if n not in MARKET_CRIT_MOVED]
        data[KIT] = kit
        msg = "uygulandı: project_brief + 10 alan"
    new = json.dumps(data, ensure_ascii=False)
    assert "</script" not in new.lower() and "<!--" not in new
    html = html[:i] + new + html[i + end:]
    open(path, "w", encoding="utf-8").write(html)
    print(msg)


if __name__ == "__main__":
    main()
