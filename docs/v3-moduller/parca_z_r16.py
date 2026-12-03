"""ETBİS kaydı ve bildirimleri (2026-12-03, kullanıcı isteği: "etbis kaydı ile ilgili alanlar var mı?" → yalnız Pazar Yeri ›
Aracı Hizmet Sağlayıcı Yükümlülükleri'nde bir seçenek vardı → "evet üçünü de uygula").

- Yeni karar etbis_policy "ETBİS Kaydı ve Bildirimleri" (Proje'de lms_features'tan sonra eklenir; düzen katmanı
  docs/v26/duzen.json › fieldMove ile E-Ticaret, Rezervasyon ve Eğitim Modülleri (biz_core) bölümüne taşır).
  Görünür: Ek Modüller'de satış yapan bir modül seçiliyken (e-ticaret, pazar yeri, rezervasyon, eğitim, abonelik, danışmanlık).
- Ortak Bilgiler › Firma Bilgileri'ne iki satır (etbis_date, etbis_url): docs/pazarlama/kilavuz-alanlari.json › accountsAdd
  → hesap_satiri_ekle.py (v3 field_set accounts tipini desteklemiyor).
- Uyarılar docs/v26/v26-p1.js (E16_CORE).

Doğrulanan (2026-12-03, birincil kaynak): Elektronik Ticaret Bilgi Sistemi ve Bildirim Yükümlülükleri Hakkında Tebliğ
(RG 11/8/2017-30151, değişik RG 15/2/2019-30687; mevzuat.gov.tr MevzuatNo=23842) m. 2/2 (yalnız e-posta, telefon, kısa mesaj ve
benzeri bireysel iletişim araçlarıyla yapılan satışlar kapsam dışı), m. 5 (faaliyete başlamadan önce kayıt: kendi elektronik ticaret
ortamında satış yapan hizmet sağlayıcılar, aracı hizmet sağlayıcılar, yalnız yurt dışındaki bir aracı hizmet sağlayıcı üzerinden
satan yurt içi yerleşik hizmet sağlayıcılar; tacirde MERSİS + VKN, esnafta T.C. kimlik + VKN, alan adı ve mobil uygulama),
m. 6/1 (KEP, e-ticaret türü, e-ticaret dışındaki faaliyetler, mal / hizmet türü, ödeme yöntemleri, ikinci el, banka / ödeme ve
elektronik para kuruluşları, diğer ödeme kuruluşları, M türü yetki belgeli kargo, altyapı sağlayıcı, kişisel verilerin ve müşteri
bilgilerinin tutulduğu veri tabanlarının ülke ve adresi, sınır ötesi yıllık hacim), m. 6/2 (üretim yeri, depo, sınır ötesi
satış yapılan aracı hizmet sağlayıcıların alan adları), m. 6/3 (aracı hizmet sağlayıcılar vb. aylık anonim istatistik, takip
eden ayın son günü 24:00), m. 7 (kayıttan 30 gün, sınır ötesi hacim her yıl mart sonu, değişiklik 30 gün, faaliyetin sona ermesi
30 gün), m. 8 (e-Devlet üzerinden, gerçek kişi kendisi / yetkili temsilci, tüzel kişi yetkili temsilci), m. 9 (kayıtlılar Bakanlık
sitesinde ilan edilir). Ticaret Bakanlığı duyurusu (14/8/2017): MERSİS / ESBİS doğrulaması. Bakanlık e-ticaret SSS (2026-12-03):
yurt içindeki pazar yeri ve sosyal medya üzerinden satanların yükümlülüğü yok (11, 16), henüz satışa başlamamış site de kayıt
olur (19), bir işletmeye birden çok site (20), evrak ve ücret yok (24), hizmet sağlayıcının aylık bildirimi yok (26), KEP adresi
2022 Yönetmeliği m. 5 uyarınca sitede bulunur (13), ceza 6563 m. 12/1-d.
Doğrulanamayan (metne yazılmadı): sitede ETBİS doğrulama işareti / karekodu gösterme zorunluluğu ve kayıt numarası biçimi;
güncel ceza tutarı (SSS 79.230–396.150 TL yazıyor, başka kaynaklar 2026 için farklı tutar veriyor — yalnız "her yıl güncellenir").
"""
A_REG = 'poz:uyum-risk:06.01/mevzuat-izleme-ve-etki-analizi/kidemli-mevzuat-uyum-uzmani'
A_CON = 'poz:hukuk:05.02/sozlesme-standartlari-ekibi/kidemli-sozlesme-hukuku-musaviri'
A_TAX = 'poz:muhasebe:tax_compliance/vergi-muhasebesi-yoneticisi/vergi-muhasebesi-uzmani'

SELL = ['ecommerce', 'marketplace', 'booking', 'lms', 'subscription', 'consulting']


def o(v, l, ex, sc, eg, rd, **kw):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg, 'ruleDetail': rd}
    x.update(kw)
    return x


OPTS = [
    o('register', 'Canlıya çıkmadan önce ETBİS kaydı (önerilen)',
      "Site ya da mobil uygulama sipariş almaya başlamadan önce işletme Ticaret Bakanlığı'nın Elektronik Ticaret Bilgi Sistemi'ne "
      "(ETBİS) e-Devlet üzerinden kaydolur; kayıt ücretsizdir, evrak istenmez.",
      "Kendi sitesinden ya da uygulamasından sipariş alan ya da sözleşme kuran her işletme; satış henüz başlamamış olsa da canlıya çıkmadan önce.",
      "Yetkili temsilci e-Devlet ile eticaret.gov.tr'ye girer; MERSİS numarası, vergi kimlik numarası, ornekfirma.com alan adı ve mobil uygulama kaydedilir.",
      "Site (ve varsa mobil uygulama) sipariş almaya açılmadan önce işletmenin yetkili temsilcisi e-Devlet üzerinden ETBİS'e kayıt olur "
      "(ETBİS Tebliği m. 5, m. 8); tacirde MERSİS ve vergi kimlik numarası, esnaf ve sanatkârda T.C. kimlik ve vergi kimlik numarası ile "
      "satış yapılan bütün alan adları ve mobil uygulamalar girilir (Ortak Bilgiler › Canlı Site Adresi ve Ek Alan Adları). Yetkili "
      "temsilci MERSİS ya da ESBİS'te kayıtlı olmalıdır. Kayıt tarihi ve varsa Bakanlığın verdiği kayıt / doğrulama bağlantısı Ortak "
      "Bilgiler › Firma Bilgileri'ne yazılır; canlıya çıkış kontrol listesinde “ETBİS kaydı tamamlandı” maddesi bulunur."),
    o('notify_30d', 'Kayıttan sonra 30 gün içinde bildirimler',
      "Kayıttan sonraki 30 gün içinde KEP adresi, e-ticaret türü, satılan mal ve hizmetler, ödeme yöntemleri ve ödeme kuruluşları, "
      "kargo firmaları, altyapı sağlayıcısı ve müşteri verisinin tutulduğu veri tabanının ülkesi ve adresi bildirilir.",
      "ETBİS'e kaydolan her işletme.",
      "ETBİS'te: KEP ornekfirma@hs01.kep.tr; B2C; ödeme iyzico ve banka sanal POS; kargo Yurtiçi Kargo; veri tabanı Almanya, Frankfurt.",
      "ETBİS'e kayıttan sonra 30 gün içinde şu bildirimler yapılır (Tebliğ m. 6/1, 6/2, 7/1): tebligata elverişli KEP adresi (Ortak "
      "Bilgiler › Firma Bilgileri › KEP; KEP adresi kendi sitede de bulunur — Elektronik Ticaret Aracı Hizmet Sağlayıcı ve Elektronik "
      "Ticaret Hizmet Sağlayıcılar Hakkında Yönetmelik m. 5), elektronik ticaretin türü (işletmeden tüketiciye / işletmeden işletmeye), "
      "e-ticaret dışındaki ticari faaliyetler, sunulan mal ve hizmetlerin türü, ödeme yöntemleri, ikinci el mal satılıp satılmadığı, "
      "hizmet alınan banka, ödeme ve elektronik para kuruluşları, M türü yetki belgeli kargo ve lojistik firmaları, e-ticaret altyapı "
      "sağlayıcısı, kişisel verilerin ve müşteri bilgilerinin tutulduğu veri tabanlarının ülke ve adresi, üretim yeri ve depo adresleri "
      "(depo başkasınınsa “Dış Kaynak Hizmeti”). Bu bilgiler projedeki kararlardan alınır: ödeme sağlayıcısı, kargo, Üçüncü Taraf "
      "Hizmet ve Veri İşleyen Kaydı, Veritabanı Bölgesi ve Yedeklerin Tutulduğu Ülke; tutarsızlık varsa bildirimden önce düzeltilir."),
    o('changes_30d', 'Değişikliklerde 30 gün içinde güncelleme',
      "Kayıtlı ya da bildirilmiş bir bilgi değişince (yeni alan adı ya da uygulama, ödeme kuruluşu, kargo, altyapı sağlayıcısı, veri "
      "tabanının yeri, KEP) 30 gün içinde ETBİS'te güncellenir.",
      "Ödeme, kargo, barındırma ya da alan adı değişikliği olabilecek her proje.",
      "Ödeme sağlayıcısı değiştirildi → yayın notunda “ETBİS güncellemesi” maddesi; 30 gün içinde ETBİS'te yeni kuruluş girildi.",
      "Kayıt ve bildirim yükümlülüğü bulunan bilgilerde değişiklik olursa değişiklik tarihinden itibaren 30 gün içinde ETBİS'te "
      "güncellenir (Tebliğ m. 7/2). Yeni alan adı ya da mobil uygulama yayına alınırken, ödeme kuruluşu, kargo firması, altyapı "
      "sağlayıcısı, veri tabanının ya da yedeklerin bulunduğu ülke veya KEP adresi değişirken yayın / değişiklik kontrol listesinde "
      "“ETBİS güncellemesi gerekiyor mu?” sorusu yanıtlanır; ETBİS bilgileri üç ayda bir projedeki kararlarla karşılaştırılır."),
    o('foreign_marketplace', 'Yurt dışı pazar yerlerinin bildirimi',
      "Ürün ya da hizmet yurt dışında yerleşik bir pazar yerinde (Amazon, Etsy, eBay, TikTok Shop yurt dışı mağaza) satılıyorsa o pazar "
      "yerinin alan adı bildirilir; yalnız yurt dışı pazar yerinde satan yurt içi işletme de kayıt olur.",
      "Amazon (yurt dışı), Etsy, eBay ya da yurt dışı TikTok Shop'ta satış yapan işletmeler.",
      "ETBİS'e sınır ötesi satış yapılan aracı hizmet sağlayıcılar olarak amazon.de ve etsy.com eklendi.",
      "Yurt dışında yerleşik pazar yerlerinde (ör. Amazon yurt dışı mağazaları, Etsy, eBay) sınır ötesi satış yapılıyorsa bu pazar "
      "yerlerinin alan adları ETBİS'e bildirilir (Tebliğ m. 6/2); kendi sitesi olmayıp yalnız yurt dışındaki bir pazar yeri üzerinden "
      "sipariş alan yurt içi yerleşik işletme de faaliyete başlamadan önce ETBİS'e kayıt olur (m. 5/1-c). Yurt içindeki bir pazar "
      "yerinden yapılan satış için ayrıca kayıt gerekmez (Bakanlık SSS 11)."),
    o('crossborder_annual', 'Sınır ötesi satışta yıllık hacim bildirimi',
      "Yurt dışındaki alıcılara satış yapılıyorsa bu satışların yıllık hacmi ülke ve ödeme yöntemi bazında her yıl mart ayı sonuna "
      "kadar bildirilir.",
      "Yurt dışına satış yapan site, uygulama ya da yurt dışı pazar yerindeki mağaza.",
      "Mart 2027: 2026 yılı Almanya 1,2 milyon TL kartla, Hollanda 300 bin TL kartla satış bildirildi.",
      "Sınır ötesi elektronik ticaret yapılıyorsa bu ticaretin bir önceki yıla ait hacmi ülke ve ödeme yöntemi bazında her yıl mart "
      "ayı sonuna kadar ETBİS'e bildirilir (Tebliğ m. 6/1-i, m. 7/1). Sipariş ve ödeme kayıtları ülke ve ödeme yöntemine göre "
      "raporlanabilecek biçimde tutulur; rapor muhasebe ile birlikte hazırlanır."),
    o('monthly_stats', 'Aracı hizmet sağlayıcı olarak aylık istatistik bildirimi',
      "Pazar yeri işletmecisi (aracı hizmet sağlayıcı) platformda yapılan sözleşme ve siparişlere ilişkin, Bakanlığın ayrıntısını "
      "belirlediği anonim istatistikleri her ay bildirir.",
      "Başka satıcıların satış yaptığı pazar yeri ya da platform işleten işletmeler.",
      "Kasım ayı sipariş istatistikleri 31 Aralık 24:00'e kadar ETBİS'e iletildi.",
      "Platform aracı hizmet sağlayıcı olduğu için internet üzerinden yapılan sözleşme ve verilen siparişlere ilişkin, Bakanlıkça "
      "ayrıntıları belirlenen ve anonim hale getirilmiş istatistiki bilgiler aylık olarak ETBİS'e bildirilir; bir aya ait bilgiler "
      "takip eden ayın son günü saat 24:00'e kadar iletilir (Tebliğ m. 6/3). Rapor siparişlerden otomatik üretilir, kişisel veri "
      "içermez; gönderim tarihi takvimde tutulur.",
      showIf=[{'field': 'modules_extra', 'in': ['marketplace']}]),
    o('display', 'Sitede ETBİS kaydının gösterimi (Bakanlık veriyorsa)',
      "Bakanlık kayıt sonunda sitede gösterilecek bir doğrulama işareti ya da bağlantısı veriyorsa altbilgide yalnız Bakanlığın verdiği "
      "biçimde kullanılır; kendi tasarlanmış “ETBİS'e kayıtlıdır” rozeti kullanılmaz.",
      "Kayıt sonunda doğrulama işareti ya da bağlantısı verilen işletmeler.",
      "Altbilgide Bakanlığın verdiği ETBİS doğrulama bağlantısı; tıklayınca Bakanlık sayfasında kayıt bilgileri açılır.",
      "Kayıt sonunda Bakanlık sitede gösterilecek bir doğrulama işareti, karekod ya da bağlantı veriyorsa altbilgide yalnız Bakanlığın "
      "verdiği görsel ve adresle kullanılır, adres Ortak Bilgiler › Firma Bilgileri › ETBİS kayıt / doğrulama bağlantısı'ndan alınır; "
      "kendi tasarlanmış “ETBİS'e kayıtlıdır” rozeti ya da doğrulanamayan güven işareti kullanılmaz. Gösterimin zorunlu olup olmadığı "
      "kayıt sırasında ve hukuk birimiyle kontrol edilir."),
    o('closure', 'Faaliyet sona erince 30 gün içinde bildirim',
      "Site ya da platform üzerinden satış tamamen sona ererse bu durum 30 gün içinde ETBİS'e bildirilir.",
      "Her ETBİS kaydı olan işletme; site kapatma ya da alan adı devri planlanırken.",
      "Eski mağaza alan adı kapatıldı; 30 gün içinde ETBİS'te faaliyetin sona erdiği bildirildi.",
      "Elektronik ticaret ya da aracılık faaliyeti sona ererse bu durum faaliyetin sona erdiği tarihten itibaren 30 gün içinde ETBİS'e "
      "bildirilir (Tebliğ m. 7/3); yalnız bir alan adı kapanıyorsa değişiklik bildirimi yapılır."),
    o('none', 'ETBİS kaydı gerekmiyor',
      "Satış yalnız yurt içindeki bir pazar yeri ya da sosyal medya üzerinden ya da yalnız e-posta, telefon veya mesajla yapılıyor; site "
      "sipariş almıyor ve sözleşme kurmuyor.",
      "Katalog sitesi; satışı yalnız Trendyol, Hepsiburada gibi yurt içi pazar yerlerinde ya da telefonla yapan işletmeler.",
      "Site ürünleri gösteriyor, “Satın al” düğmesi Trendyol mağazasına gidiyor; sitede sepet ve ödeme yok.",
      "Bu projede ETBİS kaydı gerekmez: satış yalnız yurt içindeki bir pazar yeri ya da sosyal medya üzerinden ya da yalnız e-posta, "
      "telefon, kısa mesaj gibi bireysel iletişim araçlarıyla yapılır (ETBİS Tebliği m. 2/2; Bakanlık SSS 11, 14, 16) ve site ya da "
      "uygulama sipariş almaz, sözleşme kurmaz. Sitede ya da uygulamada sipariş, ödeme ya da sözleşme özelliği açılırsa bu karar "
      "yeniden verilir ve kayıt faaliyete başlamadan önce yapılır.",
      exclusive=True),
]

ALL_SELL = ['register', 'notify_30d', 'changes_30d', 'display', 'closure']

FIELDS_INTO = [
    {'id': 'etbis_policy', 'section': 'project', 'after': 'lms_features', 'type': 'multiselect',
     'label': 'ETBİS Kaydı ve Bildirimleri', 'en': 'ETBİS Registration and Notifications',
     'showIf': [{'field': 'modules_extra', 'in': SELL}],
     'agents': [A_REG, A_CON, A_TAX],
     'explanation': "Ticaret Bakanlığı'nın Elektronik Ticaret Bilgi Sistemi'ne (ETBİS) kayıt ve bildirim yükümlülüklerinin projede nasıl "
                    "karşılanacağı. İnternet üzerinden sipariş alan ya da sözleşme kuran işletmeler (kendi sitesi ya da uygulaması olan "
                    "satıcılar, pazar yeri işletmecileri, yalnız yurt dışı pazar yerinde satan yurt içi işletmeler) faaliyete başlamadan "
                    "önce kaydolur, bilgilerini 30 gün içinde bildirir ve değişiklikleri günceller (ETBİS Tebliği, 6563 sayılı Kanun m. 11). "
                    "Yükümlülüğe uymamanın idari para cezası 6563 m. 12/1-d'dedir; tutar her yıl yeniden değerleme ile güncellenir, güncel "
                    "tutar Bakanlık sayfasından kontrol edilir. Kapsam hukuk biriminin teyidiyle uygulanır.",
     'scenario': "Ek Modüller'de e-ticaret, pazar yeri, rezervasyon, eğitim, abonelik ya da danışmanlık satışı seçilen; sitede ya da "
                 "uygulamada sipariş veya ödeme alınan her proje.",
     'example': "Canlıya çıkıştan önce ETBİS kaydı yapıldı, 30 gün içinde ödeme ve kargo bilgileri bildirildi; ödeme sağlayıcısı "
                "değişince ETBİS güncellendi.",
     'rule': "ETBİS (Elektronik Ticaret Bilgi Sistemi) kayıt ve bildirimleri: {labels}. Kayıt ve bildirimleri işletmenin yetkili "
             "temsilcisi e-Devlet üzerinden yapar; yazılım ekibi gereken bilgileri (alan adları, ödeme ve kargo sağlayıcıları, veri "
             "tabanının yeri) projedeki kararlardan derleyip hazır tutar. Kapsam ve süreler canlıya çıkmadan önce ve yılda bir hukuk "
             "birimiyle teyit edilir.",
     'recommend': [
         {'field': 'modules_extra', 'map': {m: ALL_SELL for m in ['ecommerce', 'booking', 'lms', 'subscription', 'consulting']}
          | {'marketplace': ALL_SELL + ['monthly_stats']}},
         {'field': 'operating_region', 'map': {'national_intl': ['crossborder_annual'], 'international': ['crossborder_annual'],
                                               'online': ['crossborder_annual']}},
         {'field': 'mk_amz_sell', 'map': {'yes': ['foreign_marketplace', 'crossborder_annual']}},
         {'field': 'mk_etsy_sell', 'map': {'yes': ['foreign_marketplace', 'crossborder_annual']}},
     ],
     'options': OPTS},
]

PART = {'fields_into': FIELDS_INTO}
