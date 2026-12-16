# -*- coding: utf-8 -*-
"""Satış › Pazar Yerleri ikinci tur (2026-12-16, kullanıcı kararları; YOL-HARITASI'ndaki iki açık madde).

1) Kendi pazar yerine satıcı kazanımı ayrı bölüm olmadan Satış İstihbaratı akışına yerleşir: yeni alanlar
   si_seller_fit, si_seller_exclude (İdeal Müşteri Profili), si_seller_signals (Satın Alma Sinyalleri),
   si_seller_rules (Aday Bulma Araçları), si_seller_verify (Veri Zenginleştirme), si_seller_offer (Soğuk Erişim);
   mp_ekle.py'nin sildiği si_seller_sources ve si_seller_funnel AYNI KİMLİKLE geri gelir (kayıtlı seçimler kendiliğinden
   döner). Hepsinin koşulu: si_audiences ∋ marketplace VE (modules_extra ∋ marketplace VEYA project_type = Marketplace).
   si_audiences "marketplace" seçeneğinin adı ve Pazaryeri Mağazalarım açıklaması iki anlamı ayırır.
2) İlan ve Hizmet Portalları yalnız giriş kararına bağlanır: portal kararlarındaki Reklam Kanalları koşulu kalkar,
   Emlak ve Taşıt İlanı Mevzuatı dört emlak / taşıt portalından biri seçilince, Ücretli Görünürlük Politikası ayrıca
   bir ilan portalı seçilince açılır. Kayıtlı seçimi olan portalın giriş kararına eklenmesi v26-mp.js'te (state.mpClsSel).

Hukuki kurallar resmî metinden doğrulandı (2026-12-16): 6563 sayılı Kanun md. 6/2; Ticari İletişim ve Ticari Elektronik
İletiler Hakkında Yönetmelik md. 6/3, 6/6, 9/4, 10/1.

Kullanım: python3 -I docs/v26/mp2_ekle.py <html> [--undo]. Geri alma kaydı DATA.mp2Kit (özgün alan / bölüm / rehber
nesneleri, alan sırası); --undo DATA'yı birebir geri alır; tekrar çalıştırınca önce geri alır.
SIRA: veri zincirinin sonunda (mp_ekle.py ve ondan sonraki katmanlardan sonra)."""
import copy, json, sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
PATH = args[0] if args else "web-proje-gelistirme.html"
KIT = "mp2Kit"
MARK = "const DATA="

SELLER_IF = [{"field": "si_audiences", "in": ["marketplace"]}]
SELLER_ANY = [[{"field": "modules_extra", "in": ["marketplace"]}], [{"field": "project_type", "in": ["Marketplace"]}]]
ESTATE = ["sahibinden", "hepsiemlak", "emlakjet", "arabam"]
PAID = ESTATE + ["letgo"]
PORTAL_F = {"mk_sahibinden": "sahibinden", "mk_hepsiemlak": "hepsiemlak", "mk_emlakjet": "emlakjet", "mk_arabam": "arabam", "mk_armut": "armut"}
AG_CH = "poz:satis:08.04/kanal-satislari/kanal-satis-yoneticisi"
AG_KVKK = "poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani"
AG_OPS = "poz:satis:08.01/gelir-operasyonlari/kidemli-gelir-operasyonlari-uzmani"
LAW = [
    {"title": "6563 sayılı Elektronik Ticaretin Düzenlenmesi Hakkında Kanun", "url": "https://www.mevzuat.gov.tr/MevzuatMetin/1.5.6563.pdf",
     "note": "Md. 6/2: esnaf ve tacirlere önceden onay alınmaksızın ticari elektronik ileti gönderilebilir."},
    {"title": "Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelik", "url": "https://www.mevzuat.gov.tr/File/GeneratePdf?mevzuatNo=20914&mevzuatTur=KurumVeKurulusYonetmeligi&mevzuatTertip=5",
     "note": "Md. 6/3 ve 6/6: tacir / esnafa onaysız ileti ret hakkı kullanılana kadar; göndermeden önce İYS'ye kayıt ve ret kontrolü. Md. 9/4: her iletide ret imkânı. Md. 10/1: ret sonrası üç iş günü içinde durdurma."},
]


def O(v, label, expl, scen, ex, rd):
    return {"value": v, "label": label, "explanation": expl, "scenario": scen, "example": ex, "ruleDetail": rd}


def F(fid, sid, label, en, expl, rule, scen, ex, opts, agents):
    return {"id": fid, "label": label, "en": en, "type": "multiselect", "agents": agents, "showIf": copy.deepcopy(SELLER_IF),
            "showIfAny": copy.deepcopy(SELLER_ANY), "explanation": expl, "rule": rule, "scenario": scen, "example": ex,
            "options": opts, "section": sid}


SCEN = "Proje bir pazar yeriyse ve Satış Hedef Kitleleri'nde kendi pazar yerine satıcı kazanımı seçildiyse."

NEW = [
    F("si_seller_fit", "si_icp", "Hedef Satıcı Ölçütleri (Satıcı ICP)", "Seller ICP",
      "Kendi pazar yerinize çekmek istediğiniz satıcıların ölçütlerini belirler; aday listesi ve öncelik bu ölçütlerle kurulur.",
      "Hedef satıcı ölçütleri: {labels}. Ölçütler aday listesinde ayrı sütunlarda tutulur ve her ölçütün kaynağı ile tarihi kaydedilir.",
      SCEN, "Belirli kategoride, yeterli ürün çeşidi ve iyi mağaza puanı olan, birden çok pazar yerinde satan markalar hedeflenir.",
      [O("category", "Kategori uyumu", "Satıcının ürünlerinin pazar yerinizin eksik ya da öncelikli kategorilerine uyması.", "Kategori boşluğu varsa.", "Pazar yerinde zayıf kalan bir kategorinin satıcıları önceliklidir.",
         "Hedef satıcı, pazar yerinin öncelikli ya da eksik kategorilerinde ürün satar; kategori listesi her çeyrek güncellenir."),
       O("assortment", "Ürün sayısı ve çeşidi", "Satıcının satışta tuttuğu ürün sayısı ve çeşit genişliği.", "Katalog derinliği önemliyse.", "En az belirli sayıda aktif ürünü olan satıcılar listeye alınır.",
         "Hedef satıcının satıştaki ürün sayısı belirlenen alt sınırın üstündedir; sayı herkese açık mağaza sayfasından ve tarihiyle kaydedilir."),
       O("rating", "Mağaza puanı ve müşteri yorumları", "Satıcının diğer platformlardaki herkese açık mağaza puanı ve yorum düzeyi.", "Müşteri deneyimi riski istenmiyorsa.", "Belirli puanın altındaki mağazalar listeye alınmaz.",
         "Hedef satıcının herkese açık mağaza puanı ve yorumları belirlenen eşiğin üstündedir; puan yalnız ölçüm tarihiyle birlikte kullanılır."),
       O("multi_channel", "Kaç pazar yerinde satış yaptığı", "Satıcının birden çok pazar yerinde ya da kendi sitesinde satış yapıyor olması.", "Çok kanallı satıcılar hedefleniyorsa.", "İki ya da daha çok pazar yerinde mağazası olan satıcılar önceliklidir.",
         "Satıcının satış yaptığı pazar yerleri ve kendi e-ticaret sitesi kaydedilir; çok kanallı satıcılar entegrasyon desteği teklifine yönlendirilir."),
       O("brand_owner", "Marka sahibi ya da yetkili satıcı", "Satıcının kendi markasını mı sattığı, yoksa yetkili bayi / distribütör mü olduğu.", "Orijinallik ve marka güveni önemliyse.", "Marka sahipleri ve belgeli yetkili satıcılar önceliklidir.",
         "Satıcının marka sahibi ya da belgeli yetkili satıcı olup olmadığı kaydedilir; yetki belgesi satıcı doğrulamasında istenir."),
       ], [AG_CH, AG_OPS]),
    F("si_seller_exclude", "si_icp", "Hedef Dışı Satıcılar (Negatif Satıcı ICP)", "Seller Exclusion Rules",
      "Satıcı adayı listesinden çıkarılacak satıcıları belirler; pazar yerinin güvenini ve uyumunu korur.",
      "Satıcı adayı listesinden çıkarılanlar: {labels}. Dışlama listesi bütün araçlarda ve dizilerde ortaktır.",
      SCEN, "Yasaklı kategoride satanlar ve daha önce ret bildirenler listeye alınmaz.",
      [O("ip_risk", "Taklit ya da izinsiz marka riski", "Başkasının markasını yetkisiz sattığına dair işaret bulunan satıcılar.", "Her zaman önerilir.", "Marka şikâyeti görülen mağaza listeden çıkarılır.",
         "Taklit ya da izinsiz marka satışı riski taşıyan satıcılar aday listesine alınmaz."),
       O("low_rating", "Düşük puan ve yoğun şikâyet", "Herkese açık puanı ya da şikâyet düzeyi belirlenen eşiğin altında kalan satıcılar.", "Müşteri deneyimi korunacaksa.", "Puanı eşiğin altında kalan mağaza listeye alınmaz.",
         "Herkese açık puanı ya da şikâyet düzeyi belirlenen eşiğin altında kalan satıcılar aday listesine alınmaz."),
       O("restricted", "Yasaklı ya da izne bağlı kategoriler", "Pazar yerinizde satılamayan ya da izin / belge gerektiren ürün satanlar.", "Kategori kuralları varsa.", "İzin belgesi olmayan satıcıya izne bağlı kategoride teklif yapılmaz.",
         "Pazar yerinde yasaklı ürün satan satıcılar listeye alınmaz; izne bağlı kategoride belgesi olmayan satıcıya teklif yapılmaz."),
       O("no_business", "Ticari kaydı doğrulanamayanlar", "Vergi kaydı ya da ticari unvanı doğrulanamayan satıcılar.", "Her zaman önerilir.", "Vergi numarası doğrulanamayan aday listede bekletilir.",
         "Ticari kaydı (unvan, vergi numarası) doğrulanamayan satıcıya teklif yapılmaz; tacir ya da esnaf olmayan gerçek kişiler soğuk erişim listesine alınmaz."),
       O("opted_out", "Ret bildirenler", "Daha önce iletişim istemediğini bildiren satıcılar.", "Her zaman önerilir.", "Ret bildiren satıcı bütün listelerden düşer.",
         "Ret bildiren satıcılar bütün aday listelerinden ve dizilerden kalıcı olarak çıkarılır."),
       ], [AG_CH, AG_KVKK]),
    F("si_seller_signals", "si_signals", "Satıcı Geçiş Sinyalleri", "Seller Switching Signals",
      "Başka pazar yerlerinde satan bir satıcının yeni bir pazar yerine açık olabileceğini gösteren herkese açık işaretleri belirler.",
      "İzlenecek satıcı geçiş sinyalleri: {labels}. Sinyaller yalnız herkese açık ve resmî kaynaklardan izlenir; her sinyal kaynağı ve tarihiyle aday kaydına yazılır.",
      SCEN, "Bir pazar yerinin komisyon artışını duyurması, o kategorideki satıcılar için temas sinyalidir.",
      [O("fee_change", "Rakip pazar yerinde komisyon ya da ücret artışı", "Başka bir pazar yerinin komisyon, hizmet bedeli ya da ücret değişikliğini duyurması.", "Fiyat duyarlı kategorilerde.", "Duyurudan sonra o kategorideki satıcılara maliyet karşılaştırması sunulur.",
         "Başka pazar yerlerinin komisyon ve ücret değişiklikleri yalnız platformun resmî duyurusundan izlenir; tekliflerde rakip platform hakkında doğrulanmamış iddia kullanılmaz."),
       O("shipping_rule", "Kargo kuralı değişikliği", "Başka bir pazar yerinin kargo, teslim süresi ya da lojistik koşullarını değiştirmesi.", "Lojistik avantajı varsa.", "Yeni teslim süresi kuralından etkilenen satıcılara lojistik desteği anlatılır.",
         "Kargo ve teslim kuralı değişiklikleri platformun resmî duyurusundan izlenir; teklif yalnız pazar yerinizin gerçekten sunduğu lojistik koşullarını anlatır."),
       O("penalty_closure", "Ceza ya da mağaza kapanması", "Satıcının başka bir platformda kısıtlama, ceza ya da kapanma yaşadığına dair herkese açık işaret.", "Dikkatle; önce nedeni anlaşılmalı.", "Kapanma nedeni kural ihlali olan satıcıya teklif yapılmaz.",
         "Başka platformda kapanan ya da cezalı satıcıya teklif yapılmadan önce nedeni değerlendirilir; kural ihlali nedeniyle kapanan satıcı aday listesine alınmaz."),
       O("new_category", "Yeni kategori açılışı", "Pazar yerinizin yeni bir kategori açması ya da satıcının yeni bir kategoriye girmesi.", "Kategori genişlemesinde.", "Yeni açılan kategori için o kategoride satan mağazalar listelenir.",
         "Pazar yerinde yeni kategori açıldığında o kategoride satış yapan satıcılar öncelikli aday listesine alınır."),
       O("expansion", "Kendi sitesine ya da başka pazar yerine açılma", "Satıcının kendi e-ticaret sitesini açması ya da yeni bir pazar yerinde mağaza açması.", "Çok kanallı satıcı aranıyorsa.", "Yeni bir pazar yerinde mağaza açan satıcıya entegrasyon desteği anlatılır.",
         "Satıcının yeni kanala açıldığı herkese açık mağaza ya da site bilgisinden izlenir; temas tarihi ve kaynağı aday kaydına yazılır."),
       ], [AG_CH, AG_OPS]),
    F("si_seller_rules", "mk_prospect", "Satıcı Adaylarına Erişim Kuralları", "Seller Outreach Rules",
      "Rakip pazar yerlerindeki satıcılara hangi kaynaklardan ve hangi kanallarla ulaşılacağının hukuki ve platform kurallarını belirler. Ticari ileti kuralları 6563 sayılı Kanun ve Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelik'ten doğrulandı (2026-12-16).",
      "Satıcı adaylarına erişim kuralları: {labels}.",
      SCEN, "Rakip pazar yerindeki mağazanın sayfasından yalnız herkese açık kurumsal iletişim kanalı alınır, satıcıya o kanaldan ulaşılır.",
      [O("tos_robots", "Kullanım koşulları ve robots kurallarına uyma", "Rakip pazar yerlerinin kullanım koşulları ve robots.txt kuralları.", "Her zaman.", "Mağaza sayfaları elle incelenir, otomatik toplama yapılmaz.",
         "Rakip pazar yerlerindeki herkese açık mağaza sayfaları yalnız o sitenin kullanım koşulları ve robots.txt kurallarının izin verdiği ölçüde incelenir; izin verilmeyen otomatik veri toplama yapılmaz."),
       O("no_inplatform", "Pazar yeri içi mesajlaşmayla satıcı çekilmez", "Rakip pazar yerinin alıcı–satıcı mesajlaşmasını satıcı kazanımı için kullanmamak.", "Her zaman.", "Ürün sorusu kanalından satıcıya teklif yazılmaz.",
         "Rakip pazar yerinin mesajlaşma, soru-cevap ya da yorum alanları satıcı kazanımı için kullanılmaz."),
       O("public_corporate", "Yalnız herkese açık kurumsal iletişim kanalları", "Satıcının kendi yayımladığı kurumsal e-posta, telefon ya da iletişim formu.", "Her zaman.", "Mağazanın sitesindeki kurumsal iletişim formu kullanılır.",
         "Satıcıya yalnız kendi yayımladığı kurumsal iletişim kanallarından ulaşılır; kişisel hesaplar ve kişisel telefonlar kullanılmaz."),
       O("commercial_msg", "Ticari ileti kuralları (6563 / İYS)", "Tacir ve esnafa onaysız ticari elektronik ileti, İYS kaydı ve ret hakkı kuralları.", "E-posta, SMS ya da arama ile erişimde.", "İlk e-postada ret bağlantısı bulunur; ret gelen satıcıya bir daha yazılmaz.",
         "Tacir ve esnafa önceden onay alınmadan ticari elektronik ileti gönderilebilir (6563 sayılı Kanun md. 6/2); göndermeden önce alıcının elektronik iletişim adresi İYS'ye kaydedilir ve ret hakkını kullanıp kullanmadığı İYS üzerinden kontrol edilir (Yönetmelik md. 6/3, 6/6). Her iletide ret imkânı bulunur (md. 9/4); ret bildirimi alınınca gönderim üç iş günü içinde durdurulur (md. 10/1). Tacir ya da esnaf olmayan gerçek kişilere onaysız ileti gönderilmez."),
       O("kvkk", "KVKK aydınlatma ve itiraz", "Satıcı adayının kişisel verisi (yetkili kişi adı, iletişim bilgisi) işlenirken aydınlatma ve itiraz hakkı.", "Kişi verisi tutuluyorsa.", "İlk iletide aydınlatma metnine bağlantı verilir.",
         "Satıcı adayı firmadaki yetkili kişinin verisi yalnız iş iletişimi amacıyla tutulur; ilk temasta aydınlatma metnine bağlantı verilir ve itiraz eden kişinin verisi silinir."),
       ], [AG_CH, AG_KVKK]),
    F("si_seller_verify", "si_enrich", "Satıcı Adayı Doğrulama", "Seller Verification",
      "Satıcı adayının ticari kaydının, marka yetkisinin ve listede tutulan mağaza verilerinin nasıl doğrulanacağını belirler.",
      "Satıcı adayı doğrulama kuralları: {labels}.",
      SCEN, "Teklif öncesinde satıcının ticari unvanı ve marka yetkisi kontrol edilir.",
      [O("trade_record", "Ticari unvan ve vergi kaydı", "Satıcının ticari unvanının ve vergi kaydının doğrulanması.", "Her zaman önerilir.", "Unvan ticaret sicilinden kontrol edilir.",
         "Satıcı adayının ticari unvanı ve vergi kaydı teklif öncesinde resmî kaynaktan doğrulanır; doğrulanamayan aday bekletilir."),
       O("brand_auth", "Marka yetki belgesi", "Marka sahibi olmayan satıcıdan yetkili satıcı belgesi istenmesi.", "Markalı ürün satılıyorsa.", "Yetkili satıcı belgesi başvuruda istenir.",
         "Marka sahibi olmayan satıcıdan markanın yetkili satıcı belgesi istenir; belge sunulmadan o markanın ürünleri yayına alınmaz."),
       O("data_date", "Mağaza verisinin kaynağı ve tarihi", "Aday kaydındaki ürün sayısı, puan gibi verilerin kaynağı ve ölçüm tarihi.", "Her zaman önerilir.", "Puan verisinin yanında ölçüm tarihi tutulur.",
         "Aday kaydındaki mağaza verileri (ürün sayısı, puan, pazar yerleri) kaynak adresi ve ölçüm tarihiyle tutulur; 90 günden eski veri teklif öncesinde yenilenir."),
       ], [AG_OPS, AG_KVKK]),
    F("si_seller_offer", "si_outreach", "Satıcıya Teklif", "Seller Offer",
      "Kendi pazar yerinize çekilen satıcıya sunulacak başlangıç teklifini belirler.",
      "Satıcıya sunulan başlangıç teklifi: {labels}. Teklifin koşulları ve süresi yazılı sözleşmede yer alır.",
      SCEN, "Yeni satıcıya ilk üç ay indirimli komisyon ve ürün yükleme desteği sunulur.",
      [O("commission", "Başlangıç komisyon avantajı", "Yeni satıcıya belirli bir süre için indirimli komisyon ya da ücret.", "Fiyat duyarlı kategorilerde.", "İlk üç ay indirimli komisyon uygulanır.",
         "Başlangıç komisyon avantajının oranı, süresi ve bitiş tarihi yazılı olarak bildirilir; süre bitince standart komisyona geçiş önceden hatırlatılır."),
       O("onboarding", "Ürün yükleme ve entegrasyon desteği", "Katalog aktarımı, entegrasyon ya da ürün yükleme konusunda destek.", "Çok kanallı ve büyük kataloglu satıcılarda.", "Satıcının ürünleri toplu aktarım dosyasıyla yüklenir.",
         "Yeni satıcıya katalog aktarımı ve entegrasyon desteği verilir; destek süresi ve kapsamı yazılı belirlenir."),
       O("first_month", "İlk ay görünürlük avantajı", "Yeni satıcının ürünlerine ilk dönemde ek görünürlük.", "Yeni satıcının ilk satışı geciktiğinde.", "İlk ay yeni satıcı ürünleri vitrinde yer alır.",
         "Yeni satıcıya verilen görünürlük avantajının kapsamı ve süresi yazılıdır; avantaj bütün yeni satıcılara aynı kurallarla uygulanır."),
       ], [AG_CH, AG_OPS]),
]


def main():
    html = open(PATH, encoding="utf-8").read()
    i = html.index(MARK) + len(MARK)
    D, end = json.JSONDecoder().raw_decode(html[i:])
    end += i
    S, Fl, G = D["sections"], D["fields"], D["sectionGuides"]
    kit = D.pop(KIT, None)
    if kit:  # önce geri al
        FI = {f["id"]: f for f in Fl}
        for fid, o in kit["fld"].items():
            if o is None:
                FI.pop(fid, None)
            else:
                FI[fid] = o
        Fl[:] = [FI[x] for x in kit["fld_order"]]
        SI = {s["id"]: s for s in S}
        for sid, o in kit["sec"].items():
            SI[sid].clear(); SI[sid].update(o)
        for gid, o in kit["guides"].items():
            G[gid] = o
    if UNDO:
        out = html[:i] + json.dumps(D, ensure_ascii=False) + html[end:]
        open(PATH, "w", encoding="utf-8").write(out)
        print("geri alındı" if kit else "zaten uygulanmamış")
        return
    kit = {"fld": {}, "sec": {}, "guides": {}, "fld_order": [f["id"] for f in Fl]}
    FI = {f["id"]: f for f in Fl}
    SI = {s["id"]: s for s in S}

    def keep(fid):
        if fid not in kit["fld"]:
            kit["fld"][fid] = copy.deepcopy(FI[fid])
        return FI[fid]

    def gkeep(gid):
        if gid not in kit["guides"]:
            kit["guides"][gid] = copy.deepcopy(G[gid])
        return G[gid]

    def skeep(sid):
        if sid not in kit["sec"]:
            kit["sec"][sid] = copy.deepcopy(SI[sid])
        return SI[sid]

    # --- 2) İlan ve Hizmet Portalları: yalnız giriş kararı
    for fid, v in PORTAL_F.items():
        f = keep(fid)
        a = f["showIfAny"]
        assert a[0][0]["field"] == "mk_ads_channels" and len(a) == 3, fid
        f["showIfAny"] = a[1:]
    f = keep("mk_listing_law")
    assert not f.get("showIf") and not f.get("showIfAny")
    f["showIfAny"] = [[{"field": "si_cls_active", "in": ESTATE}], [{"field": "si_cls_planned", "in": ESTATE}]]
    f = keep("mk_cls_ads")
    assert f.get("showIf") == [{"field": "mk_ads_channels", "in": ["classifieds"]}] and not f.get("showIfAny")
    f["showIfAny"] = [[{"field": "si_cls_active", "in": PAID}], [{"field": "si_cls_planned", "in": PAID}]]
    s = skeep("mk_sales_portals")
    s["desc"] = ("Emlak ve taşıt ilanı mevzuatını, sahibinden.com, Hepsiemlak, Emlakjet ve arabam.com kurumsal hesaplarının kullanımını, "
                 "Armut'taki hizmet veren profilini ve ilan portallarındaki ücretli görünürlük politikasını belirler; bölüm, Pazaryeri "
                 "Mağazalarım'da en az bir ilan ya da hizmet portalı aktif ya da planlanan seçilince açılır, her portalın kararı yalnız o portal seçiliyse görünür")

    # --- 1) Satıcı kazanımı: Satış İstihbaratı akışı
    old = D["mpKit"]["fld"]
    src = copy.deepcopy(old["si_seller_sources"])
    fun = copy.deepcopy(old["si_seller_funnel"])
    assert "si_seller_sources" not in FI and "si_seller_funnel" not in FI
    src.update({"section": "mk_prospect", "showIf": copy.deepcopy(SELLER_IF), "showIfAny": copy.deepcopy(SELLER_ANY),
                "explanation": "Kendi pazar yerinize yeni satıcı bulunacak kaynakları belirler. Rakip pazar yerlerindeki mağazalar yalnız herkese açık sayfalarından incelenir; erişim kuralları Satıcı Adaylarına Erişim Kuralları kararındadır.",
                "scenario": SCEN, "example": "Fuarlar, sektör dernekleri, satıcı ol sayfası ve başka pazar yerlerindeki herkese açık mağaza sayfaları."})
    for o in src["options"]:
        if o["value"] == "other_marketplaces":
            o.update({"label": "Rakip pazar yerlerindeki herkese açık mağaza sayfaları", "example": "Başka bir pazar yerinde güçlü bir kategori mağazası.",
                      "ruleDetail": "Rakip pazar yerlerindeki mağazalar yalnız herkese açık mağaza sayfalarından, sitenin kullanım koşulları ve robots.txt kurallarına uyularak incelenir; satıcıya yalnız kendi yayımladığı kurumsal iletişim kanalından ulaşılır."})
    fun.update({"section": "si_outreach", "showIf": copy.deepcopy(SELLER_IF), "showIfAny": copy.deepcopy(SELLER_ANY),
                "label": "Satıcı Başlangıç Adımları ve Ölçüm", "scenario": SCEN})
    fun.pop("en", None); fun["en"] = "Seller Onboarding Funnel"
    newf = {f["id"]: f for f in NEW}
    newf["si_seller_sources"] = src
    newf["si_seller_funnel"] = fun
    place = {"si_icp": ["si_seller_fit", "si_seller_exclude"], "si_signals": ["si_seller_signals"],
             "mk_prospect": ["si_seller_sources", "si_seller_rules"], "si_enrich": ["si_seller_verify"],
             "si_outreach": ["si_seller_offer", "si_seller_funnel"]}
    for fid in newf:
        assert fid not in FI, fid
        kit["fld"][fid] = None
    for sid, ids in place.items():
        last = max(k for k, f in enumerate(Fl) if f["section"] == sid)
        Fl[last + 1:last + 1] = [newf[x] for x in ids]
    # kitle seçeneği ve Pazaryeri Mağazalarım: iki anlam ayrışır
    f = keep("si_audiences")
    o = next(o for o in f["options"] if o["value"] == "marketplace")
    o.update({"label": "Kendi pazar yerime satıcılar (satıcı kazanımı)",
              "explanation": "Kendi çok satıcılı pazar yerinize satıcı (arz) çekmek. Başka pazar yerlerinde kendi mağazanızla satış yapmak bu seçenek değildir; o, Pazaryeri Mağazalarım bölümündedir.",
              "ruleDetail": "Satıcı kazanımı Satış İstihbaratı akışıyla yürür: hedef satıcı ölçütleri, satıcı geçiş sinyalleri, satıcı adayı kaynakları ve erişim kuralları, satıcıya teklif ve başlangıç ölçümü.",
              "example": "Pazar yeri yeni kategoriler için başka pazar yerlerinde satan markaları satıcı olarak kazanmaya çalışır."})
    s = skeep("si_sellers")
    s["desc"] = s["desc"].rstrip(".") + ". Kendi pazar yerinize satıcı çekmek (satıcı kazanımı) bu bölümde değil, Satış İstihbaratı akışındadır"
    g = gkeep("si_sellers")
    if g.get("purpose") and "satıcı kazanımı" not in g["purpose"]:
        g["purpose"] = g["purpose"].rstrip() + " Kendi pazar yerinize satıcı çekmek (satıcı kazanımı) bu bölümün konusu değildir; Satış Hedef Kitleleri'nde seçilir ve Satış İstihbaratı bölümlerinde yürür."
    g = gkeep("mk_prospect")
    have = {r["url"] for r in g.get("resources", [])}
    g.setdefault("resources", []).extend(copy.deepcopy(r) for r in LAW if r["url"] not in have)
    # denetim
    for f in newf.values():
        for k in ("label", "explanation", "rule", "scenario", "example"):
            assert f.get(k), (f["id"], k)
        for o in f["options"]:
            for k in ("label", "explanation", "scenario", "example", "ruleDetail"):
                assert o.get(k), (f["id"], o["value"], k)
    for c in ("modules_extra", "project_type", "si_audiences", "si_cls_active", "si_cls_planned"):
        assert c in FI, c
    assert "marketplace" in [o["value"] for o in FI["modules_extra"]["options"]]
    assert "Marketplace" in [o["value"] for o in FI["project_type"]["options"]]
    D[KIT] = kit
    txt = json.dumps(D, ensure_ascii=False)
    assert "</script" not in txt.lower() and "<!--" not in txt
    open(PATH, "w", encoding="utf-8").write(html[:i] + txt + html[end:])
    print(f"uygulandı: {len(newf)} satıcı kazanımı alanı, {len(PORTAL_F) + 2} portal kararının koşulu")


if __name__ == "__main__":
    main()
