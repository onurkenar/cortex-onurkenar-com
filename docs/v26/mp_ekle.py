#!/usr/bin/env python3
"""10. Satış › Pazar Yerleri ve İlan ve Hizmet Portalları — veri katmanı (2026-12-15).

Kullanıcı kararları (2026-12-15, "Pazar yeri mağazaları kategorisi" oturumunun görevi + bu oturumdaki yanıtlar):
- Satış menüsünde Kitleye Özel Satış Kanalları'nın arkasına iki grup: "Pazar Yerleri" ve "İlan ve Hizmet Portalları".
- "Pazar Yeri Satıcı Kazanımı" (si_sellers, kendi pazar yerine satıcı toplamak) BAŞKASININ pazar yerinde satmaya dönüşür, adı
  "Pazaryeri Mağazalarım"; eski iki kararı (si_seller_sources, si_seller_funnel) kalkar (kayıtlı seçimleri state'te kalır, görünmez).
  Bölüm tek giriş kararını taşır: aktif / planlanan pazar yerleri, aktif / planlanan ilan ve hizmet portalları.
- Her pazar yerine ayrı bölüm (Trendyol, Hepsiburada, N11, Çiçeksepeti, Pazarama, PttAVM, İdefix, Dolap, eBay); Amazon ve Etsy
  bölümleri gruba girer; "Amazon'da / Etsy'de Satış" kararları giriş kararına katılır (kalkar; kayıtlar bir kez taşınır — v26-mp.js).
  İlan portalları bölümü (mk_sales_portals) bölünmez; letgo ayrı bölüm. Platform bölümleri platform aktif ya da planlanan
  seçiliyse görünür (hideEmpty: hiçbir kararı görünmeyen bölüm menüden düşer — v26-mp.js).
- Reklam kararları kendi bölümlerine taşınır (Trendyol, HepsiAd, N11, Çiçeksepeti, İlan Portalı Öne Çıkarma); "Pazarama, PttAVM ve
  İdefix Reklam Planı" üç ayrı karara bölünür (değer bir kez kopyalanır); Pazarlama › Reklam › Pazar Yeri ve İlan Portalı Reklamları
  (mk_mpads) kalkar, Pazarlama › Satış Kanalları kategorisi menüden kalkar (bölümler `nav:"sales"`).
- Platform bölümleri veride Pazarlama'da kalır (KIND marketing: kuralları promptta Pazarlama başlığında); giriş kararı si_sellers'ta
  (KIND sales: SATIŞ başlığında).
- Mağaza adresleri: oc_marketplaces / oc_classifieds kutuları yalnız AKTİF platformda görünür (`showWhen`, v26-mp.js); Dolap kutusu
  İlan Portalı Mağazaları'ndan Pazar Yeri Mağazaları'na geçer.
Geri alma kaydı DATA.mpKit; her çalıştırmada önce geri alır, --undo yalnız geri alır (birebir).
Zincirde sal_menu_ekle.py'den SONRA (en son). Kullanım: python3 -I docs/v26/mp_ekle.py web-proje-gelistirme.html [--undo]
"""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = "mpKit"
AG = ["poz:satis:08.04/kanal-satislari/kanal-satis-yoneticisi"]
AG_ADS = ["poz:pazarlama:digital_demand_generation/performans-pazarlama-muduru/arama-motoru-reklamlari-uzmani"] + AG
MP = [("trendyol", "Trendyol"), ("hepsiburada", "Hepsiburada"), ("n11", "N11"), ("ciceksepeti", "Çiçeksepeti"), ("pazarama", "Pazarama"),
      ("pttavm", "PttAVM"), ("idefix", "İdefix"), ("dolap", "Dolap"), ("amazon", "Amazon"), ("etsy", "Etsy"), ("ebay", "eBay")]
CLS = [("sahibinden", "sahibinden.com"), ("hepsiemlak", "Hepsiemlak"), ("emlakjet", "Emlakjet"), ("arabam", "arabam.com"),
       ("letgo", "letgo"), ("armut", "Armut")]


def O(v, label, expl, scen, ex, rd=None):
    o = {"value": v, "label": label, "explanation": expl, "scenario": scen, "example": ex}
    if rd:
        o["ruleDetail"] = rd
    return o


def ANY(val, mp=True):
    a, p = ("si_mp_active", "si_mp_planned") if mp else ("si_cls_active", "si_cls_planned")
    return [[{"field": a, "in": [val]}], [{"field": p, "in": [val]}]]


# ---------------------------------------------------------------- giriş kararı (si_sellers)
def entry_opts(L, kind):
    out = []
    for v, n in L:
        out.append(O(v, n, f"{n} {kind}.", f"{n}'da mağaza / hesap varsa ya da açılacaksa.",
                     f"{n} seçilince Satış menüsünde {n} bölümü açılır.", None))
    return out


def ENTRY():
    mpo = entry_opts(MP, "pazar yerinde satış")
    clo = entry_opts(CLS, "ilan / hizmet portalında hesap")
    rec_mp = [{"field": "modules_extra", "map": {"ecommerce": ["trendyol", "hepsiburada", "n11", "amazon"], "marketplace": ["trendyol", "hepsiburada"]}},
              {"field": "operating_region", "map": {"national_intl": ["amazon", "etsy", "ebay"], "international": ["amazon", "etsy", "ebay"]}}]
    rec_cls = [{"field": "sector_regulations", "map": {"realestate": ["sahibinden", "hepsiemlak", "emlakjet"]}},
               {"field": "mk_listing_law", "map": {"realestate": ["sahibinden", "hepsiemlak", "emlakjet"], "vehicle": ["sahibinden", "arabam"]}},
               {"field": "project_type", "map": {"Classifieds": ["sahibinden", "letgo"]}},
               {"field": "modules_extra", "map": {"consulting": ["armut"]}}]
    base = lambda fid, label, en, opts, rule, expl, scen, ex, rec=None: dict(
        {"id": fid, "section": "si_sellers", "label": label, "en": en, "type": "multiselect", "agents": AG, "explanation": expl,
         "rule": rule, "scenario": scen, "example": ex, "options": copy.deepcopy(opts)}, **({"recommend": rec} if rec else {}))
    return [
        base("si_mp_active", "Aktif Mağazası Olan Pazar Yerleri", "Active Marketplace Stores", mpo,
             "Aktif mağazası olan pazar yerleri: {labels}. Bu pazar yerlerinin bölümlerindeki kurallar uygulanır; mağaza adresleri Ortak Bilgiler › Dijital Hesaplar'dan alınır.",
             "Firmanın bugün satış yaptığı (mağazası açık) pazar yerleri. Seçilen her pazar yerinin bölümü Satış menüsünde açılır ve mağaza adresi kutusu Ortak Bilgiler'de görünür. Bir pazar yeri aynı anda hem aktif hem planlanan olamaz.",
             "Başka şirketlerin pazar yerlerinde (Trendyol, Amazon …) mağazanız varsa.", "Trendyol ve Amazon seçilir; Satış › Pazar Yerleri'nde iki bölüm açılır."),
        base("si_mp_planned", "Planlanan Pazar Yerleri", "Planned Marketplaces", mpo,
             "Mağaza açılması planlanan pazar yerleri: {labels}. Bu pazar yerleri için hazırlık kararları verilir; mağaza açılınca Aktif Mağazası Olan Pazar Yerleri'ne alınır.",
             "Henüz mağazası olmayan ama açılması düşünülen pazar yerleri. Bölümleri açılır (hazırlık kararları için) ama mağaza adresi kutusu görünmez.",
             "Yeni bir pazar yerine girmeyi planlıyorsanız.", "eBay planlanan seçilir; yurt dışı satış hazırlığı eBay bölümünde yapılır.", rec_mp),
        base("si_cls_active", "Aktif İlan ve Hizmet Portalları", "Active Classifieds & Service Portals", clo,
             "Aktif hesabı olan ilan ve hizmet portalları: {labels}. Portalların kurumsal kullanım kuralları uygulanır; hesap adresleri Ortak Bilgiler › Dijital Hesaplar'dan alınır.",
             "Firmanın bugün ilan verdiği ya da hizmet veren profili olan portallar (emlak, taşıt, ikinci el, hizmet). Seçilen portalların kararları ve adres kutuları açılır.",
             "sahibinden.com, Hepsiemlak, Armut gibi portallarda hesabınız varsa.", "Emlak ofisi sahibinden.com ve Hepsiemlak'ı seçer."),
        base("si_cls_planned", "Planlanan İlan ve Hizmet Portalları", "Planned Classifieds & Service Portals", clo,
             "Hesap açılması planlanan ilan ve hizmet portalları: {labels}.",
             "Henüz hesabı olmayan ama açılması düşünülen portallar. Kararları açılır, adres kutusu görünmez.",
             "Yeni bir portala girmeyi planlıyorsanız.", "Hizmet işletmesi Armut'u planlanan seçer.", rec_cls),
    ]


# ---------------------------------------------------------------- platform bölümleri
def setup_field(p, n, extra=None, drop=()):
    opts = [
        O("docs", "Başvuru belgeleri ve şirket bilgileri", f"{n} satıcı başvurusunda istenen vergi levhası, şirket türü ve imza yetkisi belgeleri; limited ve anonim şirkette MERSİS ve KEP bilgisi.",
          "Mağaza ilk kez açılıyorsa.", "Başvuru formundaki unvan ve vergi numarası Ortak Bilgiler › Firma Bilgileri'nden kopyalanır.",
          f"{n} başvurusundaki unvan, vergi dairesi, vergi numarası, MERSİS ve KEP bilgileri Ortak Bilgiler › Firma Bilgileri ile aynıdır; istenen belgeler güncel listesiyle {n} satıcı başvuru sayfasından alınır."),
        O("contract", "Sözleşme ve kategori komisyonu", "Komisyon kategoriye göre değişir; güncel oranlar satıcı panelindeki sözleşme / anlaşma ekranında yayımlanır.",
          "Fiyat hesabı yapılmadan önce.", "Her kategorinin komisyonu fiyat tablosuna ayrı sütun olarak girilir.",
          f"{n} komisyon oranı kategori bazında satıcı panelindeki güncel sözleşmeden alınır ve satış fiyatı hesabına (komisyon, kargo, hizmet bedeli, KDV) girer; sitede, teklifte ya da içerikte sabit komisyon oranı yazılmaz, oranlar dönemsel olarak yeniden kontrol edilir."),
        O("invoice", "Fatura ve e-Belge", "Her sipariş için alıcıya fatura satıcı tarafından düzenlenir; pazar yeri komisyon ve hizmet bedelleri için ayrı fatura keser.",
          "Her mağazada.", "Sipariş onaylanınca e-Arşiv fatura otomatik düzenlenir ve sipariş ekranına yüklenir.",
          f"{n} siparişlerinin faturası (e-Fatura / e-Arşiv) satıcı tarafından düzenlenir ve platformun istediği sürede siparişe eklenir; komisyon ve hizmet faturaları muhasebeye ayrı gider olarak işlenir."),
        O("profile", "Mağaza profili, iade adresi ve iletişim", "Mağaza adı, logo, iade adresi ve müşteri hizmetleri bilgileri.",
          "Mağaza açılırken.", "Mağaza adı marka adıyla aynı, iade adresi depo adresidir.",
          f"{n} mağaza adı, logo, iletişim ve iade adresi Ortak Bilgiler'deki marka ve iletişim bilgileriyle aynıdır; değişiklikler aynı gün hem sitede hem mağazada yapılır."),
        O("users", "Panel kullanıcıları ve yetkiler", "Satıcı paneline kişiye özel kullanıcılarla girilir; ortak şifre kullanılmaz.",
          "Panelde birden çok kişi çalışıyorsa.", "Muhasebe yalnız fatura ekranını, operasyon sipariş ekranını görür.",
          f"{n} satıcı paneline herkes kendi kullanıcısıyla girer, yetkiler işe göre sınırlandırılır, sunuluyorsa iki adımlı doğrulama açılır; ayrılan çalışanın erişimi aynı gün kapatılır."),
        O("integration", "Entegrasyon (API ya da entegratör)", "Ürün, stok, fiyat, sipariş ve kargo bilgisinin pazar yeri ile sitenin / ERP'nin arasında otomatik akması.",
          "Ürün sayısı ve sipariş hacmi elle yönetilemeyecek kadar fazlaysa.", "Entegratör yazılımı siparişleri ERP'ye, stoku pazar yerine aktarır.",
          f"{n} entegrasyonu satıcı panelinden alınan API bilgileriyle ya da bir entegratörle kurulur; API anahtarları gizli değer olarak saklanır (koda, depoya, loga yazılmaz), entegrasyon hataları günlük kontrol edilir."),
    ]
    opts = [o for o in opts if o["value"] not in drop] + (extra or [])
    return {"label": f"{n} Satıcı Hesabı ve Mağaza Hazırlığı", "en": f"{n} Seller Account & Store Setup", "type": "multiselect",
            "explanation": f"{n} mağazasının açılması ve işletilmesi için gereken hesap, belge, sözleşme, fatura ve entegrasyon hazırlığını belirler.",
            "rule": f"{n} satıcı hesabı ve mağaza hazırlığı: {{labels}}.", "scenario": f"{n} aktif ya da planlanan pazar yeri olarak seçildiyse.",
            "example": f"Başvuru belgeleri, komisyon tablosu ve entegrasyon {n} açılmadan hazırlanır.", "options": opts}


def listing_field(p, n, extra=None, drop=()):
    opts = [
        O("category", "Kategori ve özellik eşleştirme", "Ürünlerin pazar yerinin kategori ağacına ve zorunlu özelliklerine (renk, beden, malzeme …) doğru eşlenmesi.",
          "Her ürün yüklemesinde.", "Sitedeki 'Ayakkabı > Spor' kategorisi pazar yerindeki karşılığına eşlenir.",
          f"Ürünler {n} kategori ağacına ve zorunlu özelliklerine eksiksiz eşlenir; yanlış kategori ya da eksik özellik ürünün aramada görünmemesine yol açtığı için yükleme sonrası kontrol edilir."),
        O("barcode", "Barkod (GTIN) ve stok kodu", "Her ürün ve varyantın tekil barkodu ve stok kodu (SKU).",
          "Barkodlu ürün satılıyorsa.", "Aynı ürünün renk varyantları farklı barkod taşır.",
          f"{n}'a yüklenen her ürün ve varyant geçerli barkod (GTIN) ve tekil stok kodu (SKU) taşır; aynı stok kodu sitede, ERP'de ve pazar yerinde aynıdır."),
        O("images", "Görsel kuralları", "Ürün görsellerinin pazar yerinin ölçü, zemin ve içerik kurallarına uyması.",
          "Her ürün yüklemesinde.", "Ana görsel düz zeminli, logo ve fiyat yazısı içermeyen ürün fotoğrafıdır.",
          f"Ürün görselleri {n}'ın görsel kurallarına (ölçü, zemin, ilk görselde metin ve logo yasağı — güncel kurallar satıcı panelinden) uyar; görseller firmanın kendi çekimi ya da kullanım hakkı alınmış görsellerdir."),
        O("content", "Başlık ve açıklama tutarlılığı", "Ürün başlığı ve açıklamasının sitedeki ürün bilgisiyle aynı ve yanıltıcı olmayan biçimde yazılması.",
          "Her ürün yüklemesinde.", "Ürünün ölçüleri, garanti süresi ve içeriği sitedekiyle birebir aynıdır.",
          f"{n} ürün başlığı ve açıklaması sitedeki ürün bilgisiyle (ölçü, içerik, garanti, menşe) tutarlıdır; kanıtlanamayan üstünlük iddiası, yanıltıcı indirim ve başka markaya atıf yazılmaz."),
        O("variants", "Varyant yapısı", "Renk, beden gibi varyantların tek ürün altında toplanması.",
          "Varyantlı ürün satılıyorsa.", "Beş renk seçeneği beş ayrı ürün değil, tek ürünün varyantlarıdır.",
          f"{n}'da varyantlar tek ürün altında gruplanır; stok ve fiyat varyant düzeyinde güncellenir."),
        O("brand", "Marka yetkisi ve yasaklı ürünler", "Başka markanın ürünü satılıyorsa yetki belgesi; pazar yerinin yasaklı / izinli ürün listesi.",
          "Distribütör ya da bayi olarak satılıyorsa.", "Marka yetki belgesi satıcı paneline yüklenir.",
          f"Başka markaya ait ürün {n}'da yalnız marka yetki belgesiyle satılır; yasaklı ve izne bağlı ürün listesi satıcı panelinden kontrol edilir."),
    ]
    opts = [o for o in opts if o["value"] not in drop] + (extra or [])
    return {"label": f"{n} Ürün Listeleme ve İçerik Kuralları", "en": f"{n} Listing & Content Rules", "type": "multiselect",
            "explanation": f"{n}'a yüklenen ürünlerin kategori, barkod, görsel, başlık ve açıklama kurallarını belirler.",
            "rule": f"{n} ürün listeleme kuralları: {{labels}}.", "scenario": f"{n} aktif ya da planlanan pazar yeri olarak seçildiyse.",
            "example": "Ürün bilgisi sitede ve pazar yerinde aynı kaynaktan gelir.", "options": opts}


def sync_field(p, n):
    return {"label": f"{n} Fiyat ve Stok Eşitleme", "en": f"{n} Price & Stock Sync", "type": "select",
            "explanation": f"{n}'daki fiyat ve stok bilgisinin site, ERP ve diğer pazar yerleriyle nasıl eşitleneceğini belirler.",
            "rule": f"{n} fiyat ve stok eşitleme: {{label}}.", "scenario": f"{n} aktif ya da planlanan pazar yeri olarak seçildiyse.",
            "example": "Stok tek kaynaktan yönetilir; bir kanalda satılan ürün diğerlerinde de düşer.",
            "options": [
                O("auto", "Entegratör ya da API ile otomatik (önerilen)", "Stok ve fiyat tek kaynaktan (site ya da ERP) otomatik aktarılır.",
                  "Birden çok kanalda satış yapılıyorsa.", "Sitede satılan son ürün birkaç dakika içinde pazar yerinde de tükenir.",
                  f"{n} stok ve fiyatı tek kaynaktan (site ya da ERP) entegrasyonla otomatik güncellenir; aynı ürün birden çok kanalda satılıyorsa stok tamponu tutulur, aktarım hataları günlük kontrol edilir."),
                O("manual", "Tek listeden düzenli elle güncelleme", "Fiyat ve stok tek bir listeden belirli aralıklarla elle güncellenir.",
                  "Ürün sayısı az, sipariş hacmi düşükse.", "Her sabah stok listesi pazar yerine yüklenir.",
                  f"{n} fiyat ve stoku tek bir ana listeden en az günde bir kez elle güncellenir; stok azaldığında ürün önce pazar yerinde satışa kapatılır."),
                O("only", "Yalnız bu pazar yerine ayrılmış stok", "Bu pazar yerinde satılan ürünlere ayrı stok ayrılır, eşitleme gerekmez.",
                  "Pazar yerine özel ürün ya da paket satılıyorsa.", "Pazar yerine özel paketler yalnız orada satılır.",
                  f"{n}'a ayrılan stok ve ürünler başka kanalda satılmaz; ayrılan stok bitince ürün satışa kapatılır."),
            ]}


def ship_field(p, n, extra=None):
    opts = [
        O("platform_carrier", "Pazar yerinin anlaşmalı kargosu", "Pazar yerinin anlaştığı kargo firmaları ve fiyatlarıyla gönderim.",
          "Kendi kargo anlaşması yoksa ya da pazar yerinin fiyatı daha uygunsa.", "Kargo etiketi satıcı panelinden yazdırılır.",
          f"{n} siparişleri pazar yerinin anlaşmalı kargo firmalarıyla gönderilir; güncel kargo bedelleri ve desi kuralları satıcı panelinden alınır ve fiyat hesabına girer."),
        O("own_carrier", "Kendi kargo anlaşması", "Pazar yeri izin veriyorsa firmanın kendi kargo anlaşmasıyla gönderim.",
          "Firmanın daha uygun kargo anlaşması varsa ve pazar yeri izin veriyorsa.", "Büyük hacimli ürünler kendi anlaşmalı firmayla gönderilir.",
          f"{n}'da kendi kargo anlaşması yalnız pazar yerinin izin verdiği koşullarda kullanılır; takip numarası sipariş ekranına zamanında girilir."),
        O("dispatch", "Kargoya verme süresi", "Siparişin kargoya teslim süresi taahhüdü.",
          "Her mağazada.", "Saat 14.00'e kadar gelen siparişler aynı gün kargoya verilir.",
          f"{n}'da ürünlerin kargoya verilme süresi gerçek depo kapasitesine göre tanımlanır ve aşılmaz; gecikme riski olan ürünün süresi önceden uzatılır."),
        O("returns", "İade ve cayma süreci", "Cayma hakkı, iade adresi ve iade kargo süreci.",
          "Her mağazada.", "İade edilen ürün depoda kontrol edilir, uygun olanın bedeli platform üzerinden iade edilir.",
          f"{n} iadelerinde Mesafeli Sözleşmeler Yönetmeliği'ndeki 14 günlük cayma hakkı ve istisnaları ile pazar yerinin iade kuralları (güncel hâli satıcı panelinden) uygulanır; iade adresi ve iade inceleme süresi tanımlıdır."),
        O("service", "Müşteri soruları ve sorunlu siparişler", "Pazar yeri üzerinden gelen sorular, hasarlı / eksik ürün şikâyetleri.",
          "Her mağazada.", "Ürün sorularına aynı iş günü içinde yanıt verilir.",
          f"{n} üzerinden gelen müşteri sorularına pazar yerinin istediği süre içinde yanıt verilir; hasarlı ya da eksik ürün şikâyetleri kayda alınır ve çözüm süresi izlenir; müşteri pazar yeri dışına yönlendirilmez."),
    ] + (extra or [])
    return {"label": f"{n} Kargo, Teslim ve İade Modeli", "en": f"{n} Shipping & Returns", "type": "multiselect",
            "explanation": f"{n} siparişlerinin hangi kargo modeliyle gönderileceğini, teslim süresini, iade ve müşteri hizmetleri kurallarını belirler.",
            "rule": f"{n} kargo, teslim ve iade modeli: {{labels}}.", "scenario": f"{n} aktif ya da planlanan pazar yeri olarak seçildiyse.",
            "example": "Kargo bedeli ve iade süreci fiyat hesabında ve ürün sayfasında doğru yer alır.", "options": opts}


def ads_split(n, ch):
    return {"label": f"{n} Reklam Planı", "en": f"{n} Ad Plan", "type": "select", "agents": AG_ADS,
            "showIf": [{"field": "mk_ads_channels", "in": [ch]}],
            "explanation": f"Reklam Kanalları'nda seçilen {n} reklamlarının nasıl ele alınacağını belirler. {n}'ın resmî sayfalarında satıcı reklamı hakkında bilgi bulunamadı (2026-11-25); önce satıcı panelinde reklam seçeneği olup olmadığı ve koşulları incelenir.",
            "rule": f"{n} reklam planı: {{label}}.", "scenario": f"Reklam Kanalları'nda {n} seçildiyse.",
            "example": f"Pazarlama ekibi {n} satıcı panelinde reklam bölümü olup olmadığına bakar; varsa dört haftalık deneme açar.",
            "options": [
                O("review", "Önce satıcı panelinde incelenecek (önerilen)", f"{n} satıcı panelinde reklam seçeneği olup olmadığı, türleri, maliyet modeli, asgari bütçe ve raporlaması incelenir.",
                  "Bu pazar yerinde reklamı ilk kez değerlendiren satıcılar.", "Reklam seçenekleri bir notta toplanır.",
                  f"{n} satıcı panelinde reklam bölümü olup olmadığı incelenir; varsa reklam türleri, maliyet modeli, asgari bütçe ve rapor metrikleri kayda geçirilir ve bu karar güncellenir, yoksa {n} Reklam Kanalları'ndan çıkarılır. İnceleme bitmeden reklam bütçesi ayrılmaz."),
                O("pilot", "İncelemeden sonra küçük bütçeli deneme", "Reklam seçeneği varsa dört haftalık, sınırlı bütçeli deneme yapılır.",
                  "İnceleme tamamlanmış ve reklam seçeneği bulunmuşsa.", "En çok satan beş ürün için dört haftalık deneme açılır.",
                  f"{n}'da reklam seçeneği varsa en çok satan ürünlerle dört haftalık, sınırlı bütçeli deneme yapılır; reklam harcaması, satış ve reklam maliyetinin satışa oranı haftalık izlenir, sonuca göre bütçe artırılır ya da reklam durdurulur."),
            ]}


HB_LOG = O("fulfillment", "Hepsilojistik (depolama ve gönderim hizmeti)", "Hepsiburada'nın lojistik hizmeti: ürünler Hepsilojistik deposunda tutulur; paketleme, gönderim ve iade süreçleri hizmet kapsamında yürür.",
           "Depo ve paketleme kapasitesi sınırlıysa ya da hızlı teslim avantajı isteniyorsa.", "Çok satan ürünler Hepsilojistik deposuna gönderilir.",
           "Hepsilojistik kullanılacaksa hangi ürünlerin depoya gönderileceği, depolama ve hizmet bedelleri ile stok devir hızı satıcı panelindeki güncel koşullarla hesaplanır; depodaki stok da tek stok kaynağına bağlanır.")
PTT = O("ptt_cargo", "PTT Kargo ağı", "PttAVM satıcılarının PTT'nin yurt çapındaki kargo ağını kullanabilmesi.",
        "Türkiye genelinde, küçük yerleşimlere de gönderim yapılıyorsa.", "Siparişler PTT Kargo ile gönderilir.",
        "PttAVM siparişlerinde PTT Kargo kullanılacaksa gönderim ve ücret koşulları (ücretsiz kargo ya da alıcı ödemeli) satıcı panelindeki güncel koşullarla belirlenir.")

EBAY_SETUP = [
    O("payoneer", "Ödeme hesabı (Payoneer)", "eBay, Türkiye'deki satıcıların ödemelerini Payoneer hesabına gönderir (eBay ve Payoneer sayfaları, 2026-12-15); işletme hesabında Payoneer işletme hesabı gerekir.",
      "Türkiye'den eBay'de satış yapılacaksa.", "eBay işletme hesabı Payoneer işletme hesabına bağlanır.",
      "eBay ödemeleri için Payoneer hesabı (eBay hesabı işletme hesabıysa Payoneer işletme hesabı) açılır ve eBay satıcı hesabına bağlanır; bağlantı onaylanmadan ürün listelenmez; döviz dönüşüm ve uluslararası satış ücretleri fiyat hesabına girer."),
    O("sites", "Hedef ülke siteleri", "Ürünlerin hangi eBay sitelerinde (ebay.com, ebay.co.uk, ebay.de …) listeleneceği.",
      "Yurt dışı satış planlanıyorsa.", "Ürünler önce ebay.com'da, sonra Avrupa sitelerinde listelenir.",
      "eBay'de hedef ülkeler ve siteler pazar araştırmasıyla seçilir; her hedef ülkenin vergi, gümrük ve ürün kısıtları kontrol edilir."),
    O("policies", "Satış politikaları (kargo, iade, ödeme)", "eBay'deki kargo, iade ve ödeme politikası şablonları.",
      "eBay mağazası açılırken.", "Bütün ürünler aynı kargo ve iade politikasını kullanır.",
      "eBay'de kargo, iade ve ödeme politikaları şablon olarak tanımlanır ve bütün ürünlere uygulanır; politikalar hedef ülkenin tüketici kurallarıyla çelişmez."),
]
EBAY_LIST = [
    O("language", "Hedef dilde başlık ve açıklama", "Başlık ve açıklamanın hedef ülkenin dilinde yazılması.",
      "Yurt dışı satışta.", "Başlık İngilizce, ölçüler metrik ve inç olarak yazılır.",
      "eBay başlık ve açıklamaları hedef ülkenin dilinde, ölçü ve beden karşılıklarıyla yazılır; makine çevirisi insan kontrolünden geçer."),
    O("specifics", "Ürün özellikleri ve ürün durumu", "eBay'in ürün özellikleri (item specifics) ve ürün durumu (yeni, kullanılmış …) alanları.",
      "Her ürün yüklemesinde.", "Marka, MPN ve durum alanları eksiksiz doldurulur.",
      "eBay'de ürün özellikleri ve ürün durumu eksiksiz ve doğru doldurulur; kullanılmış ürünün kusurları açıkça yazılır."),
]
EBAY_SHIP = [
    O("intl", "Uluslararası gönderim ve takip", "Yurt dışı gönderimde kargo firması, takip numarası ve teslim süresi.",
      "Yurt dışı satışta.", "Gönderiler takip numaralı uluslararası kargoyla yapılır.",
      "eBay yurt dışı siparişleri takip numaralı gönderiyle yapılır; tahmini teslim süresi ilanda gerçekçi yazılır."),
    O("customs", "Gümrük beyanı ve ihracat", "Yurt dışı gönderimde gümrük beyanı ve ihracat belgeleri.",
      "Yurt dışı satışta.", "Gönderiler mikro ihracat kapsamında beyan edilir.",
      "eBay yurt dışı gönderilerinin gümrük beyanı ve ihracat (mikro ihracat / ETGB) koşulları gümrük müşaviriyle doğrulanır; alıcının ülkesindeki vergi ve gümrük bedelleri ilanda belirtilir."),
]


def platform_specs():
    """[(section id, ad, [alan tanımları], grup)] — alan tanımı (id, dict) ya da ('move', id)."""
    out = []
    for p, n, pre, extra_ship, ads in [
        ("trendyol", "Trendyol", "mk_ty", [], [("move", "mk_ty_ads"), ("move", "mk_ty_budget")]),
        ("hepsiburada", "Hepsiburada", "mk_hb", [HB_LOG], [("move", "mk_hb_ads")]),
        ("n11", "N11", "mk_n11", [], [("move", "mk_n11_ads")]),
        ("ciceksepeti", "Çiçeksepeti", "mk_cs", [], [("move", "mk_cs_ads")]),
        ("pazarama", "Pazarama", "mk_pzr", [], [("new", "mk_pzr_ads", ads_split("Pazarama", "pazarama"))]),
        ("pttavm", "PttAVM", "mk_ptt", [PTT], [("new", "mk_ptt_ads", ads_split("PttAVM", "pttavm"))]),
        ("idefix", "İdefix", "mk_idx", [], [("new", "mk_idx_ads", ads_split("İdefix", "idefix"))]),
    ]:
        fl = [("new", f"{pre}_setup", setup_field(p, n)), ("new", f"{pre}_listing", listing_field(p, n)),
              ("new", f"{pre}_sync", sync_field(p, n)), ("new", f"{pre}_ship", ship_field(p, n, extra_ship))] + ads
        out.append((f"mk_mp_{p}", n, p, fl))
    out.append(("mk_mp_dolap", "Dolap", "dolap", [
        ("new", "mk_dlp_setup", setup_field("dolap", "Dolap", drop=("integration",))),
        ("new", "mk_dlp_listing", listing_field("dolap", "Dolap", drop=("barcode", "variants"))),
        ("move", "mk_dolap")]))
    out.append(("mk_mp_ebay", "eBay", "ebay", [
        ("new", "mk_eb_setup", setup_field("ebay", "eBay", extra=EBAY_SETUP, drop=("invoice",))),
        ("new", "mk_eb_listing", listing_field("ebay", "eBay", extra=EBAY_LIST, drop=("content",))),
        ("new", "mk_eb_sync", sync_field("ebay", "eBay")),
        ("new", "mk_eb_ship", ship_field("ebay", "eBay", EBAY_SHIP)),
        ("new", "mk_eb_ads", {"label": "eBay Promoted Listings", "en": "eBay Promoted Listings", "type": "select", "agents": AG_ADS,
                              "explanation": "eBay'in reklam ürünü Promoted Listings'in kullanılıp kullanılmayacağını belirler. Reklam ücreti seçilen reklam oranına göre satış tutarı (vergi ve kargo dahil) üzerinden alınır (eBay, 2026-12-15).",
                              "rule": "eBay Promoted Listings: {label}.", "scenario": "eBay aktif ya da planlanan pazar yeri olarak seçildiyse.",
                              "example": "Yeni ürünler ilk ay düşük reklam oranıyla tanıtılır.",
                              "options": [
                                  O("none", "Kullanılmayacak", "eBay'de reklam verilmez.", "Organik satış yeterliyse ya da marj düşükse.", "Ürünler yalnız organik listelenir.",
                                    "eBay'de Promoted Listings kullanılmaz."),
                                  O("pilot", "Seçili ürünlerde deneme", "Seçili ürünlerde düşük reklam oranıyla deneme.", "Marjı reklam oranını kaldıran ürünler varsa.",
                                    "En çok satan beş ürün düşük reklam oranıyla tanıtılır.",
                                    "eBay Promoted Listings yalnız marjı reklam oranını karşılayan seçili ürünlerde, düşük reklam oranıyla dört hafta denenir; reklam ücreti satış tutarı üzerinden hesaplandığı için fiyat hesabına girer, sonuçlar haftalık izlenir."),
                              ]})]))
    out.append(("mk_mp_letgo", "letgo", "letgo", [
        ("new", "mk_lg_setup", {"label": "letgo Hesap ve Profil", "en": "letgo Account & Profile", "type": "multiselect",
                                "explanation": "letgo'da ilan veren hesabın ve profilin nasıl kurulacağını belirler. Kurumsal hesap / paket koşulları resmî kaynakta doğrulanamadı (2026-11-26); uygulamadan kontrol edilir.",
                                "rule": "letgo hesap ve profil: {labels}.", "scenario": "letgo aktif ya da planlanan portal olarak seçildiyse.",
                                "example": "Hesap firma telefonuyla doğrulanır, profil adı marka adıdır.",
                                "options": [
                                    O("profile", "Profil adı ve doğrulama", "Hesabın firma adına açılması ve telefon / e-posta doğrulaması.", "Her letgo hesabında.", "Profil adı marka adı, telefon firma hattıdır.",
                                      "letgo hesabı firma adına, firma telefonu ve e-postasıyla açılır ve doğrulanır; profil adı ve fotoğrafı Ortak Bilgiler'deki marka bilgileriyle aynıdır."),
                                    O("users", "Hesaba kimlerin erişeceği", "Hesabı kullanan çalışanlar ve şifre güvenliği.", "Hesabı birden çok kişi kullanıyorsa.", "Hesap yalnız satış sorumlusunun telefonunda açıktır.",
                                      "letgo hesabına yalnız yetkili çalışan erişir; ayrılan çalışanın erişimi aynı gün kapatılır, hesap şifresi paylaşılmaz."),
                                    O("business", "Kurumsal kullanım koşulları", "letgo'da işletme olarak ilan verme koşulları ve ücretli seçenekler.", "Düzenli ve çok sayıda ilan veriliyorsa.", "Kurumsal kullanım koşulları uygulamadan incelenir.",
                                      "letgo'da işletme olarak ilan verme koşulları ve ücretli seçenekler uygulamadan incelenir ve bu karar güncellenir; doğrulanamayan koşul varsayılmaz."),
                                ]}),
        ("new", "mk_lg_listing", {"label": "letgo İlan Kuralları", "en": "letgo Listing Rules", "type": "multiselect",
                                  "explanation": "letgo ilanlarının içerik, fiyat ve güncellik kurallarını belirler.",
                                  "rule": "letgo ilan kuralları: {labels}.", "scenario": "letgo aktif ya da planlanan portal olarak seçildiyse.",
                                  "example": "İlanlar gerçek fotoğrafla verilir, satılan ürünün ilanı aynı gün kaldırılır.",
                                  "options": [
                                      O("real", "Gerçek fotoğraf ve doğru bilgi", "İlanda ürünün kendi fotoğrafı, gerçek durumu ve fiyatı.", "Her ilanda.", "Kusurlu ürünün kusuru fotoğrafta da gösterilir.",
                                        "letgo ilanları ürünün kendi fotoğraflarıyla, gerçek durumu (kusurları dahil) ve gerçek fiyatıyla verilir; katalog görseli ve yanıltıcı fiyat kullanılmaz."),
                                      O("fresh", "Satılan ürünün ilanını kaldırma", "Satılan ya da elde olmayan ürünün ilanının kaldırılması.", "Her ilanda.", "Satış olunca ilan aynı gün kaldırılır.",
                                        "letgo'da satılan ya da elde kalmayan ürünün ilanı aynı gün kaldırılır; ilanlar haftada bir güncellik için kontrol edilir."),
                                      O("privacy", "Kişisel bilgi ve güvenli iletişim", "İlanda ve mesajlarda kişisel bilgi paylaşımı ve dolandırıcılığa karşı kurallar.", "Her ilanda.", "Adres ve kişisel telefon ilanda yazılmaz.",
                                        "letgo ilanında ev adresi ve kişisel bilgi yazılmaz; ön ödeme ya da bağlantı isteyen mesajlara yanıt verilmez, görüşmeler uygulama içinde yürütülür."),
                                      O("prohibited", "Yasaklı ürünler ve kategori", "Ürünün doğru kategoride ve yasaklı olmayan ürün olarak verilmesi.", "Her ilanda.", "Ürün doğru kategoride ilan edilir.",
                                        "letgo ilanları doğru kategoride verilir; yasaklı ve izne bağlı ürünler (güncel liste uygulamadan) ilan edilmez."),
                                      O("vitamin", "Vitamin (ilan öne çıkarma) yalnız seçilmiş ilanlarda", "letgo'da ilanın görünürlüğünü artırmak için uygulama içinden satın alınan ücretli Vitaminler; paket, süre ve fiyat uygulamada görülür.",
                                        "Hızlı satılması gereken ilanlar.", "Yeni ilan için bir kez Vitamin alınır, mesaj sayısı öncesiyle karşılaştırılır.",
                                        "letgo Vitaminleri yalnız seçilmiş ilanlarda kullanılır; paket, süre ve fiyat uygulamada satın almadan önce kontrol edilir, ilan kurum adına değil yetkili kişinin hesabından veriliyorsa hesap sahipliği ve ödeme kayıt altına alınır, Vitamin sonrası görüntülenme ve mesaj sayısı öncesiyle karşılaştırılır."),
                                  ]}),
        ("new", "mk_lg_delivery", {"label": "letgo Teslim ve Ödeme", "en": "letgo Delivery & Payment", "type": "multiselect",
                                   "explanation": "letgo'dan satılan ürünün nasıl teslim edileceğini ve ödemenin nasıl alınacağını belirler. Uygulamanın kargo ve ödeme seçenekleri değişebilir; güncel hâli uygulamadan kontrol edilir.",
                                   "rule": "letgo teslim ve ödeme: {labels}.", "scenario": "letgo aktif ya da planlanan portal olarak seçildiyse.",
                                   "example": "Elden teslim işyerinde ya da kamuya açık bir yerde yapılır.",
                                   "options": [
                                       O("hand", "Elden teslim güvenliği", "Elden teslimin işyerinde ya da kamuya açık bir yerde yapılması.", "Elden satış yapılıyorsa.", "Teslim mağazada yapılır.",
                                         "letgo'dan satılan ürünün elden teslimi işyerinde ya da kamuya açık bir yerde yapılır; ödeme teslimde alınır ve fatura / satış belgesi düzenlenir."),
                                       O("cargo", "Kargolu satış (uygulama sunuyorsa)", "Uygulamanın sunduğu kargolu satış ve ödeme seçeneği.", "Uzak alıcılara satış yapılıyorsa.", "Ürün uygulamanın kargo seçeneğiyle gönderilir.",
                                         "letgo'da kargolu satış yalnız uygulamanın kendi kargo ve ödeme seçeneğiyle yapılır; uygulama dışı ödeme ve kargo yöntemi kullanılmaz."),
                                       O("invoice", "Fatura ve kayıt", "İşletme satışlarında fatura ve satış kaydı.", "İşletme olarak satılıyorsa.", "Her satış için e-Arşiv fatura düzenlenir.",
                                         "letgo'dan yapılan işletme satışları faturalandırılır ve muhasebeye işlenir."),
                                   ]}),
    ]))
    return out


# ---------------------------------------------------------------- genel
ORDER_MP = ["mk_mp_trendyol", "mk_mp_hepsiburada", "mk_mp_n11", "mk_mp_ciceksepeti", "mk_mp_pazarama", "mk_mp_pttavm", "mk_mp_idefix", "mk_mp_dolap",
            "mk_amazon", "mk_etsy", "mk_mp_ebay"]
ORDER_CLS = ["mk_sales_portals", "mk_mp_letgo"]
SEC_META = {"mk_mp_trendyol": "Trendyol", "mk_mp_hepsiburada": "Hepsiburada", "mk_mp_n11": "N11", "mk_mp_ciceksepeti": "Çiçeksepeti",
            "mk_mp_pazarama": "Pazarama", "mk_mp_pttavm": "PttAVM", "mk_mp_idefix": "İdefix", "mk_mp_dolap": "Dolap", "mk_mp_ebay": "eBay", "mk_mp_letgo": "letgo"}
VAL = {"mk_mp_trendyol": "trendyol", "mk_mp_hepsiburada": "hepsiburada", "mk_mp_n11": "n11", "mk_mp_ciceksepeti": "ciceksepeti", "mk_mp_pazarama": "pazarama",
       "mk_mp_pttavm": "pttavm", "mk_mp_idefix": "idefix", "mk_mp_dolap": "dolap", "mk_mp_ebay": "ebay", "mk_amazon": "amazon", "mk_etsy": "etsy"}
RES = {
    "mk_mp_trendyol": [("Trendyol Satıcı Paneli", "https://partner.trendyol.com/", "Başvuru, sözleşme, komisyon, kargo ve entegrasyon bilgileri satıcı panelinde.")],
    "mk_mp_hepsiburada": [("Hepsiburada — Satıcı Ol", "https://www.hepsiburada.com/satici-ol", "Satıcı başvurusu; komisyon ve Hepsilojistik koşulları satıcı panelinde.")],
    "mk_mp_n11": [("n11 Mağaza Destek", "https://so.n11.com/", "n11 satıcı paneli, komisyon ve API bilgileri.")],
    "mk_mp_ciceksepeti": [("Çiçeksepeti Satıcı Akademisi", "https://akademi.ciceksepeti.com/", "Satıcı başvurusu, kurallar ve destek.")],
    "mk_mp_pazarama": [("Pazarama — Satıcı Ol", "https://www.pazarama.com/satici-ol", "Satıcı başvurusu ve koşullar.")],
    "mk_mp_pttavm": [("PttAVM — Satıcı Ol", "https://www.pttavm.com/satici-ol", "Mağaza açma başvurusu ve koşullar.")],
    "mk_mp_idefix": [("İdefix — Satıcımız Olun", "https://www.idefix.com/saticimiz-olun", "Satıcı başvurusu; kayıt ve listeleme ücretsiz.")],
    "mk_mp_dolap": [("Dolap Yardım Merkezi", "https://dolap-help.freshdesk.com/", "Satıcı kuralları, komisyon ve öne çıkarma.")],
    "mk_mp_ebay": [("eBay Export — Payoneer hesabı", "https://export.ebay.com/en/first-steps/how-use-ebay-seller-account/how-to-create-seller-account/payoneer-account", "Türkiye gibi ülkelerdeki satıcıların ödemeleri Payoneer üzerinden."),
                   ("Payoneer — eBay ödemeleri", "https://www.payoneer.com/get-paid-by-ebay/", "eBay ödemeleri Payoneer hesabına ABD doları olarak.")],
    "mk_mp_letgo": [("letgo — App Store", "https://apps.apple.com/tr/app/letgo-ikinci-el-al-sat/id986339882", "Uygulama açıklaması: ilan verme ve Vitaminler (ücretli görünürlük).")],
}


def guide(sid, n):
    if sid == "mk_mp_letgo":
        return {"purpose": f"{n} ikinci el ürünlerin ilanla satıldığı bir portal. Bu bölüm hesap, ilan ve teslim kurallarını belirler; ücretli öne çıkarma (Vitamin) letgo İlan Kuralları'nda, ortak bütçe ve seçim kuralı İlan Portalı Ücretli Görünürlük Politikası kararındadır.",
                "criteria": ["İlanlar ürünün kendi fotoğrafı ve gerçek durumuyla mı veriliyor?", "Satılan ürünün ilanı aynı gün kaldırılıyor mu?", "Teslim ve ödeme yalnız güvenli yollarla mı yapılıyor?"],
                "pitfalls": ["Ön ödeme ya da dış bağlantı isteyen mesajlara güvenmek.", "Satılmış ürünün ilanını yayında bırakmak."], "resources": [{"title": t, "url": u, "note": x} for t, u, x in RES[sid]]}
    return {"purpose": f"{n} başka bir şirketin pazar yeridir: mağaza açılıp ürünler orada satılır. Bu bölüm satıcı hesabı, listeleme, fiyat ve stok eşitleme, kargo ve iade ile reklam kararlarını bir arada tutar. Mağaza adresi Ortak Bilgiler › Dijital Hesaplar › Pazar Yeri Mağazaları'ndadır.",
            "criteria": [f"{n} komisyonu ve kargo bedeli fiyat hesabına giriyor mu?", "Ürün bilgisi, fiyat ve stok sitedeki / ERP'deki tek kaynakla tutarlı mı?", "İade, cayma ve müşteri soruları için sorumlu ve süre tanımlı mı?"],
            "pitfalls": ["Komisyon ve kargo bedelini fiyata katmadan satış yapmak.", "Stoku elle tutup başka kanalda satılmış ürünü pazar yerinde satmak.", "Komisyon, süre gibi değişken koşulları sabit bilgi gibi yazmak; güncel hâli satıcı panelindedir."],
            "resources": [{"title": t, "url": u, "note": x} for t, u, x in RES[sid]]}


TR = [  # (yol: ("sections"|"fields"|"guides", id, anahtar yolu), eski, yeni)
    (("sections", "mk_sales_portals", ["desc"]), "; portallardaki ücretli öne çıkarma Reklam › Pazar Yeri ve İlan Portalı Reklamları'ndadır", "; portallardaki ücretli öne çıkarma da bu bölümdedir"),
    (("fields", "vp_mp_plan", ["explanation"]), "Platforma özgü reklam türleri ve ayarlar 3. Pazarlama › Reklam › Pazar Yeri ve İlan Portalı Reklamları kararlarından gelir.",
     "Platforma özgü reklam türleri ve ayarlar Satış › Pazar Yerleri ve İlan ve Hizmet Portalları'ndaki platform bölümlerinden gelir."),
    (("guides", "mk_sales_portals", ["purpose"]), "Portallardaki ücretli öne çıkarma ve reklam kararları Reklam › Pazar Yeri ve İlan Portalı Reklamları bölümünde kalır.",
     "Portallardaki ücretli öne çıkarma ve reklam kararları da bu bölümdedir."),
    (("fields", "si_audiences", ["options", 4, "ruleDetail"]), "Pazar yeri satıcı kazanımı Pazar Yeri Satıcı Kazanımı bölümünde, alıcı tarafı tüketici ya da kurumsal kurallarla yürür.",
     "Satıcı adaylarına erişim Soğuk Erişim Dizileri kurallarıyla, alıcı tarafı tüketici ya da kurumsal kurallarla yürür."),
]
SI_SELLERS = {"name": "Pazaryeri Mağazalarım", "en": "My Marketplace Stores", "icon": "⊞",
              "desc": "Başka şirketlerin pazar yerlerinde (Trendyol, Hepsiburada, Amazon …) ve ilan / hizmet portallarında (sahibinden.com, Armut …) hangi platformlarda aktif mağazanız olduğunu ve hangilerinin planlandığını belirler; seçilen platformların bölümleri Satış menüsünde açılır"}
SI_SELLERS_GUIDE = {"purpose": "Bu bölüm başka şirketlerin pazar yerlerinde ve ilan / hizmet portallarında satış yapılıp yapılmadığını tek yerde toplar. Aktif seçilen platformun bölümü ve mağaza adresi kutusu açılır; planlanan platformun yalnız hazırlık bölümü açılır. Kendi pazar yerinizi kuruyorsanız satıcı kuralları Kararlar › İş Modülleri › Pazar Yeri Modülü'ndedir.",
                    "criteria": ["Bugün mağazası açık olan bütün pazar yerleri ve portallar aktif olarak seçildi mi?", "Planlanan platformlar için hazırlık kararları verildi mi?", "Aynı platform hem aktif hem planlanan olarak seçilmedi mi?"],
                    "pitfalls": ["Mağazası kapanan platformu aktif listesinde bırakmak.", "Mağaza adresini Ortak Bilgiler'e girmeyip yalnız burada seçmek."],
                    "resources": []}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    undo = "--undo" in sys.argv
    path = args[0] if args else "web-proje-gelistirme.html"
    html = open(path, encoding="utf-8").read()
    key = "const DATA="
    i = html.index(key) + len(key)
    D, end = json.JSONDecoder().raw_decode(html[i:])
    assert json.dumps(D, ensure_ascii=False) == html[i:i + end], "DATA serileştirmesi birebir değil"
    S, F, G = D["sections"], D["fields"], D["sectionGuides"]
    kit = D.pop(KIT, None)
    if kit:  # ---- geri al: değişen nesneleri ve özgün sırayı yerine koy
        cs, cf = {s["id"]: s for s in S}, {f["id"]: f for f in F}
        S[:] = [copy.deepcopy(kit["sec"][x]) if x in kit["sec"] else cs[x] for x in kit["sec_order"]]
        F[:] = [copy.deepcopy(kit["fld"][x]) if x in kit["fld"] else cf[x] for x in kit["fld_order"]]
        for s in S:
            s["code"] = kit["codes"][s["id"]]
        for gid, g in kit["guides"].items():
            if g is None:
                G.pop(gid, None)
            else:
                G[gid] = g
        old = dict(G)
        G.clear()
        G.update({k2: old[k2] for k2 in kit["gorder"]})
    if undo:
        out = json.dumps(D, ensure_ascii=False)
        open(path, "w", encoding="utf-8").write(html[:i] + out + html[i + end:])
        print("geri alındı")
        return
    origS, origF = copy.deepcopy(S), copy.deepcopy(F)
    kit = {"version": "2026-12-15", "guides": {}, "gorder": list(G.keys())}

    def gsave(gid):
        if gid not in kit["guides"]:
            kit["guides"][gid] = copy.deepcopy(G.get(gid))
    SI = {s["id"]: s for s in S}
    FI = {f["id"]: f for f in F}
    agents = {x for d in json.load(open(os.path.join(os.path.dirname(HERE), "ajan-kaydi", "AGENT_REGISTRY.json"), encoding="utf-8"))["definitions"] for x in d.get("implementations", [])}
    for need in ["si_sellers", "mk_amazon", "mk_etsy", "mk_sales_portals", "mk_mpads", "mk_pr"]:
        assert need in SI, need
    assert SI["si_sellers"].get("navGroup") == "Pazar Yerleri", "önce sal_menu_ekle.py (Pazar Yerleri grubu)"
    for x in ORDER_MP + ORDER_CLS:
        assert x not in SI or not SI[x].get("nav"), x
    # 1) si_sellers → Pazaryeri Mağazalarım (eski iki karar kalkar)
    SI["si_sellers"].update(SI_SELLERS)
    gsave("si_sellers")
    G["si_sellers"] = SI_SELLERS_GUIDE
    F[:] = [f for f in F if f["id"] not in ("si_seller_sources", "si_seller_funnel", "mk_amz_sell", "etsy_dummy")]
    ix = max(k for k, f in enumerate(F) if f["section"] == "si_channel")  # bölümün alanları si_channel'dan sonra
    ent = ENTRY()
    F[ix + 1:ix + 1] = ent
    # 2) yeni platform bölümleri
    specs = platform_specs()
    newsec = {}
    for sid, n, p, fl in specs:
        sec = {"id": sid, "code": "", "name": f"{n}: Satış ve Reklam" if sid not in ("mk_mp_dolap", "mk_mp_letgo") else (f"{n}: Satış ve Öne Çıkarma" if sid == "mk_mp_dolap" else f"{n}: İlan ve Satış"),
               "desc": (f"{n} mağazasının satıcı hesabı ve mağaza hazırlığını, ürün listeleme kurallarını, fiyat ve stok eşitlemeyi, kargo ve iade modelini ve reklam kararlarını belirler" if sid != "mk_mp_letgo"
                        else "letgo hesabını ve profilini, ilan kurallarını, teslim ve ödeme kurallarını belirler; ücretli öne çıkarma (Vitamin) letgo İlan Kuralları'nda, ortak bütçe ve seçim kuralı İlan Portalı Ücretli Görünürlük Politikası kararındadır"),
               "en": f"{n} Selling" + (" & Ads" if sid not in ("mk_mp_letgo",) else ""), "icon": "⊞", "group": "Satış Kanalları", "area": "marketing", "hideEmpty": True}
        newsec[sid] = (sec, n, p, fl)
        gsave(sid)
        G[sid] = guide(sid, n)
    # bölüm sırası (veri): mk_pr'den sonra trendyol … dolap, mk_amazon, mk_etsy, ebay, mk_sales_portals, letgo
    for sid in list(newsec):
        pass
    S[:] = [s for s in S if s["id"] not in ("mk_mpads",)]
    blk = [newsec[x][0] if x in newsec else SI[x] for x in ORDER_MP + ORDER_CLS]
    S[:] = [s for s in S if s["id"] not in {b["id"] for b in blk}]
    k = next(n for n, s in enumerate(S) if s["id"] == "mk_pr")
    S[k + 1:k + 1] = blk
    SI = {s["id"]: s for s in S}
    gsave("mk_mpads")
    G.pop("mk_mpads", None)
    # nav / grup / zincir
    chain = ["si_sellers"] + ORDER_MP + ORDER_CLS
    for a, b in zip(chain, chain[1:]):
        s = SI[b]
        s["nav"] = "sales"
        s["navGroup"] = "Pazar Yerleri" if b in ORDER_MP else "İlan ve Hizmet Portalları"
        s["navAfter"] = a
        s["hideEmpty"] = True
    # 3) alanlar: taşınan / yeni / koşul
    moved = {}
    newf = {}
    for sid, (sec, n, p, fl) in newsec.items():
        L = []
        for it in fl:
            if it[0] == "move":
                f = FI[it[1]]
                f["section"] = sid
                L.append(f)
            else:
                _, fid, d = it
                assert fid not in FI, fid
                f = dict({"id": fid, "section": sid, "agents": AG}, **copy.deepcopy(d))
                f.setdefault("agents", AG)
                if "showIf" not in f:
                    f["showIfAny"] = ANY(p, mp=(sid != "mk_mp_letgo"))
                L.append(f)
            newf[f["id"]] = f
        moved[sid] = L
    mpx = FI.pop("mk_mpx_ads")
    FI["mk_cls_ads"]["section"] = "mk_sales_portals"
    # 2026-12-15 (kullanıcı onayı): genel madde yalnız portaldan bağımsız politikayı taşır; portala özgü seçenekler
    # (kurumsal paket, öne çıkarma, portal reklamı, letgo Vitamin) portal maddelerinde. Eski seçimleri v26-mp.js taşır.
    cls = FI["mk_cls_ads"]
    rv = next(o for o in cls["options"] if o["value"] == "review")
    cls.update({
        "label": "İlan Portalı Ücretli Görünürlük Politikası", "en": "Classifieds Paid Visibility Policy",
        "explanation": "İlan portallarında (sahibinden.com, Hepsiemlak, Emlakjet, arabam.com …) ücretli görünürlük için portaldan bağımsız ortak kuralları belirler: aylık bütçe, hangi ilanların öne çıkarılacağı ve harcamadan önce panelde inceleme. Portala özgü ürünler (Doping, Turbo, Vitrin, kurumsal paketler, marka reklamları, letgo Vitamin) ilgili portalın kararında seçilir.",
        "rule": "İlan portalı ücretli görünürlük politikası: {labels}. Portala özgü ürünler (öne çıkarma, kurumsal paket, marka reklamı) yalnız o portalın kararında seçilir; ürün adları, fiyatlar, süreler ve iade koşulları portalın panelinden doğrulanmadan bütçe planlanmaz. Harcama, görüntülenme, mesaj ve arama (çağrı) sayıları portalın panelinden aylık kaydedilir ve sitenin reklam raporlarından ayrı raporlanır.",
        "example": "Aylık ilan portalı bütçesi belirlenir; yalnız yeni gelen ve 30 günü geçen ilanlar öne çıkarılır.",
        "options": [
            O("budget", "Aylık ücretli görünürlük bütçesi", "Bütün ilan portallarındaki ücretli görünürlük (öne çıkarma, vitrin, reklam) için aylık üst sınır ve portallar arası dağılım.",
              "Bir ya da daha çok portalda ücretli araç kullanılacaksa.", "Aylık portal bütçesi belirlenir; ay ortasında harcama kontrol edilir.",
              "İlan portallarındaki ücretli görünürlük harcaması için aylık üst sınır ve portal başına pay yazılı belirlenir; sınır aşılmadan önce onay alınır, harcama ay ortasında ve ay sonunda panelden kontrol edilir."),
            O("select", "Hangi ilanların öne çıkarılacağı", "Ücretli görünürlüğün hangi ilanlara uygulanacağını belirleyen ortak kural (yeni gelen, uzun süredir satılmayan, öncelikli ilanlar).",
              "Öne çıkarma ya da vitrin ürünleri kullanılacaksa.", "Yalnız yeni gelen ve 30 günü geçen ilanlar öne çıkarılır.",
              "Ücretli görünürlük yalnız yazılı kurala uyan ilanlara (ör. yeni gelen, belirli süredir satılmayan) ve belirli süreyle uygulanır; öne çıkarılan ilanın mesaj ve arama sayısı öncesiyle karşılaştırılır, sonuç vermeyen ilanda tekrarlanmaz."),
            rv,
        ]})
    # Amazon / Etsy alanları: satış kararına bağlı olanlar giriş kararına
    for fid, f in list(FI.items()):
        if f["section"] in ("mk_amazon", "mk_etsy") and f.get("showIf") and any(c["field"] in ("mk_amz_sell", "mk_etsy_sell") for c in f["showIf"]):
            v = "amazon" if f["section"] == "mk_amazon" else "etsy"
            f.pop("showIf")
            f["showIfAny"] = ANY(v)
    # İlan portalı kararları: eski reklam koşulu VEYA giriş kararı (aktif / planlanan)
    for fid, v in [("mk_sahibinden", "sahibinden"), ("mk_hepsiemlak", "hepsiemlak"), ("mk_arabam", "arabam"), ("mk_emlakjet", "emlakjet"), ("mk_armut", "armut"), ("mk_dolap", "dolap")]:
        f = FI[fid]
        old = f.pop("showIf")
        f["showIfAny"] = [old] + ANY(v, mp=(v == "dolap"))
    # alan listesi: kaldırılanlar dışarı, bölüm alanları bölüm sırasıyla blok olarak
    drop = {"mk_amz_sell", "mk_etsy_sell", "mk_mpx_ads", "si_seller_sources", "si_seller_funnel"}
    secfields = {sid: [f["id"] for f in moved[sid]] for sid in moved}
    for sid in ("mk_amazon", "mk_etsy", "mk_sales_portals"):
        secfields[sid] = [f["id"] for f in F if f["section"] == sid and f["id"] not in drop] + ([] if sid != "mk_sales_portals" else [])
    if "mk_cls_ads" not in secfields["mk_sales_portals"]:
        secfields["mk_sales_portals"].append("mk_cls_ads")
    allblk = [x for sid in ORDER_MP + ORDER_CLS for x in secfields[sid]]
    keep = [f for f in F if f["id"] not in drop and f["id"] not in set(allblk)]
    pos = max(k for k, f in enumerate(keep) if f["section"] == "mk_pr") + 1
    allF = {**{f["id"]: f for f in F}, **newf}
    keep[pos:pos] = [allF[x] for x in allblk]
    F[:] = keep
    FI = {f["id"]: f for f in F}
    for f in F:
        if f["section"] == "mk_mpads":
            raise SystemExit("mk_mpads'ta alan kaldı: " + f["id"])
    # 4) öneriler ve bağlantılar
    chmap = {"trendyol": ["trendyol"], "hepsiburada": ["hepsiburada"], "n11": ["n11"], "ciceksepeti": ["ciceksepeti"], "pazarama": ["pazarama"], "pttavm": ["pttavm"],
             "idefix": ["idefix"], "dolap": ["dolap"], "amazon": ["amazon"], "etsy": ["etsy"]}
    clmap = {"sahibinden": ["classifieds"], "hepsiemlak": ["classifieds"], "emlakjet": ["classifieds"], "arabam": ["classifieds"], "letgo": ["classifieds"], "armut": ["armut"]}
    ac = FI["mk_ads_channels"]
    rec = ac.get("recommend") or []
    rec = rec if isinstance(rec, list) else [rec]
    ac["recommend"] = rec + [{"field": "si_mp_active", "map": chmap}, {"field": "si_mp_planned", "map": chmap}, {"field": "si_cls_active", "map": clmap}]
    vp = FI["vp_mp_plan"]
    rec = vp.get("recommend") or []
    rec = rec if isinstance(rec, list) else [rec]
    vp["recommend"] = rec + [{"field": "si_mp_active", "map": {v: ["bestsellers", "stock", "fees", "organic"] for v, _ in MP}}]
    if "vp_channels" in FI:
        vc = FI["vp_channels"]
        rec = vc.get("recommend") or []
        rec = rec if isinstance(rec, list) else [rec]
        vc["recommend"] = rec + [{"field": "si_mp_active", "map": {v: ["marketplace_ads"] for v, _ in MP}}]
    et = FI["etbis_policy"]
    for rc in et.get("recommend") or []:
        if rc["field"] in ("mk_amz_sell", "mk_etsy_sell"):
            rc["field"] = "si_mp_active"
            rc["map"] = {("amazon" if k == "yes" else k): v for k, v in rc["map"].items()} if False else rc["map"]
    # etbis: eski kaynaklar → yeni anahtarlar
    newrec = []
    for rc in et.get("recommend") or []:
        if rc["field"] == "si_mp_active" and set(rc["map"]) <= {"yes", "later", "no"}:
            vals = rc["map"].get("yes", [])
            newrec.append({"field": "si_mp_active", "map": {"amazon": vals, "etsy": vals, "ebay": vals}})
        else:
            newrec.append(rc)
    seen = []
    for rc in newrec:
        if rc not in seen:
            seen.append(rc)
    et["recommend"] = seen
    ids = FI["mk_ids"]
    for a in ids["accounts"]:
        if a.get("when"):
            a["when"] = [({"field": "si_mp_active", "in": ["amazon"]} if c["field"] == "mk_amz_sell" else c) for c in a["when"]]
    # mağaza adresleri: Dolap kutusu Pazar Yeri Mağazaları'na; kutu görünürlüğü (showWhen) v26-mp.js'te yorumlanır
    om, oc = FI["oc_marketplaces"], FI["oc_classifieds"]
    dolap = next(a for a in oc["accounts"] if a["k"] == "dolap")
    oc["accounts"] = [a for a in oc["accounts"] if a["k"] != "dolap"]
    idx = next(n for n, a in enumerate(om["accounts"]) if a["k"] == "idefix")
    om["accounts"].insert(idx + 1, copy.deepcopy(dolap))
    box = {"amazon_tr": "amazon", "amazon_global": "amazon"}
    for a in om["accounts"]:
        a["showWhen"] = {"field": "si_mp_active", "value": box.get(a["k"], a["k"])}
    for a in oc["accounts"]:
        a["showWhen"] = {"field": "si_cls_active", "value": a["k"]}
    om["otherWhen"] = ["si_mp_active", "si_mp_planned"]
    oc["otherWhen"] = ["si_cls_active", "si_cls_planned"]
    om["jump"] = {"field": "si_mp_active", "text": "Pazaryeri Mağazalarım'da aktif pazar yerlerini seçin"}
    oc["jump"] = {"field": "si_cls_active", "text": "Pazaryeri Mağazalarım'da aktif ilan ve hizmet portallarını seçin"}
    # 5) metinler
    for (kind, oid, kp), a, b in TR:
        if kind == "guides":
            gsave(oid)
            o = G[oid]
        else:
            o = SI[oid] if kind == "sections" else FI[oid]
        t = o
        for x in kp[:-1]:
            t = t[x]
        assert t[kp[-1]].count(a) == 1, (oid, a[:40])
        t[kp[-1]] = t[kp[-1]].replace(a, b)
    # 6) kodlar ve denetim
    for n, s in enumerate(S):
        s["code"] = "%02d" % n
    SI = {s["id"]: s for s in S}
    FI = {f["id"]: f for f in F}
    om0 = {f["id"]: f for f in origF}
    for f in F:
        assert f["section"] in SI, f["id"]
        if f["id"] in om0 and om0[f["id"]] == f:
            continue  # yalnız bu betiğin eklediği / değiştirdiği alanlar denetlenir
        for a in f.get("agents", []):
            assert a in agents, (f["id"], a)
        if f["id"] in newf and f["id"] not in ("mk_ty_ads", "mk_ty_budget", "mk_hb_ads", "mk_n11_ads", "mk_cs_ads", "mk_dolap"):
            for k2 in ("label", "en", "type", "explanation", "scenario", "example", "rule"):
                assert f.get(k2), (f["id"], k2)
            for o in f.get("options", []):
                for k2 in ("value", "label", "explanation", "scenario", "example"):
                    assert o.get(k2), (f["id"], o.get("value"), k2)
        conds = list(f.get("showIf") or []) + [c for g in (f.get("showIfAny") or []) for c in g]
        for c in conds:
            assert c["field"] in FI, (f["id"], c["field"])
            if c.get("path"):
                continue
            g2 = FI[c["field"]]
            vals = [True, False] if g2["type"] == "boolean" else [o["value"] for o in g2.get("options") or []]
            assert all(v in vals for v in c["in"]), (f["id"], c)
        for rc in (f.get("recommend") or []) if isinstance(f.get("recommend"), list) else ([f["recommend"]] if f.get("recommend") else []):
            assert rc["field"] in FI, (f["id"], rc["field"])
            mine = [o["value"] for o in f.get("options") or []]
            for v in rc["map"].values():
                assert all(x in mine for x in v), (f["id"], rc)
    for s in S:
        if s.get("hideEmpty") or s["id"] == "si_sellers":
            assert any(f["section"] == s["id"] for f in F), "boş bölüm " + s["id"]
    seen, prev = set(), None
    for s in S:
        kk = (s.get("area"), s.get("group"))
        assert not (kk != prev and kk in seen), ("grup bölünmüş", kk, s["id"])
        seen.add(kk)
        prev = kk
    # geri alma kaydı: yalnız değişen / kaldırılan nesneler + özgün sıra ve kodlar
    nowS, nowF = {s["id"]: s for s in S}, {f["id"]: f for f in F}
    nc = lambda o: {k2: v2 for k2, v2 in o.items() if k2 != "code"}
    kit["sec_order"] = [s["id"] for s in origS]
    kit["fld_order"] = [f["id"] for f in origF]
    kit["codes"] = {s["id"]: s["code"] for s in origS}
    kit["sec"] = {s["id"]: s for s in origS if s["id"] not in nowS or nc(nowS[s["id"]]) != nc(s)}
    kit["fld"] = {f["id"]: f for f in origF if f["id"] not in nowF or nowF[f["id"]] != f}
    D[KIT] = kit
    out = json.dumps(D, ensure_ascii=False)
    assert "</script" not in out.lower() and "<!--" not in out
    open(path, "w", encoding="utf-8").write(html[:i] + out + html[i + end:])
    print(f"uygulandı: {len(newsec)} yeni bölüm, {len(newf)} yeni / taşınan alan, mk_mpads kaldırıldı, giriş kararı si_sellers'ta")


if __name__ == "__main__":
    main()
