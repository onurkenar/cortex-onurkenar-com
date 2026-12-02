# -*- coding: utf-8 -*-
"""hreflang Yöntemi ve Kuralları (2026-12-02, kullanıcı isteği: "cortex te SEO alanında hreflang ile ilgili alan var mı" → ayrıntılı
kural yalnız SEO Denetimi kontrolündeydi; Yerelleştirme Kuralları'ndaki "hreflang" seçeneğinin ruleDetail'i boş → "evet ekle").
Kararlar › Çok Dillilik'te Yerelleştirme Kuralları'ndan sonra iki karar, yalnız Dil Yapısı "Çok dilli" ya da "Dile hazır" iken.
Doğrulanan (2026-12-02, Google Search Central):
- Tell Google about localized versions of your page (son güncelleme 2026-09-21): üç yöntem (HTML <link>, HTTP başlığı, site haritası)
  Google için eşdeğer; üçünü birden kullanmanın faydası yok, birini seçmek önerilir. Her dil sürümü kendini ve bütün diğer sürümleri
  listeler; iki sayfa birbirini göstermezse etiketler yok sayılır. Adresler tam adres (fully-qualified). x-default eşleşmeyen diller
  için, en iyi dil seçici sayfalarında çalışır. Dil kodu ISO 639-1, isteğe bağlı bölge ISO 3166-1 Alpha 2; yalnız bölge kodu geçersiz;
  es-419 gibi kodlar desteklenmez; UK / EU / UN gibi ayrılmış kodlar etkisiz (Birleşik Krallık GB); yazı sistemi ISO 15924 (zh-Hant).
  Site haritasında her <url> kendisi dahil bütün sürümleri xhtml:link ile listeler.
- Managing multi-regional and multilingual sites (2025-12-10): bir dil sürümünden diğerine otomatik yönlendirme yapılmaz, kullanıcının
  dilini tahmin ederek yönlendirilmez; dil değiştirme bağlantısı verilir; içerik IP analiziyle uyarlanmaz; Googlebot Accept-Language
  göndermez.
- Locale-adaptive pages (2025-12-10): ayrı adresler + hreflang önerilir."""


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


A_TSEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani'
A_DEV = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/uygulama-gelistirme-uzmani'
A_SEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru'

MULTI = [{'field': 'locales', 'in': ['Multi Language', 'Locale Ready']}]
ALL = ['self_bidirectional', 'canonical_urls', 'x_default', 'iso_codes', 'only_existing', 'no_auto_redirect', 'content_lang',
       'from_cms', 'auto_check']
READY = ['iso_codes', 'only_existing', 'no_auto_redirect', 'from_cms']

FIELDS_INTO = [
    {'id': 'hreflang_method', 'section': 'i18n', 'after': 'locale_rules', 'type': 'select',
     'label': 'hreflang Yöntemi', 'en': 'hreflang Method', 'showIf': MULTI,
     'agents': [A_TSEO, A_DEV],
     'explanation': "Dil ve bölge sürümlerinin arama motorlarına hangi yolla bildirileceği. Google için üç yöntem eşdeğerdir; üçünü "
                    "birden kullanmanın faydası yoktur, tek yöntem seçmek bakımı kolaylaştırır ve çelişkiyi önler.",
     'scenario': "Birden çok dilde ya da aynı dilde birden çok ülke için sayfası olan her proje.",
     'example': "Türkçe /hizmetler/ ve İngilizce /en/services/ sayfalarının <head>'inde ikisini de listeleyen <link rel=\"alternate\" "
                "hreflang=\"…\"> satırları.",
     'rule': "hreflang yöntemi: {label}. Diğer iki yöntem kullanılmaz; seçilen yöntemle bütün dil sürümleri eksiksiz bildirilir.",
     'options': [
         o('html', "HTML <link> etiketleri (önerilen)", "Her sayfanın <head>'ine bütün dil sürümlerini listeleyen <link rel=\"alternate\" "
           "hreflang> satırları eklenir.",
           "Dil sürümü sayısı az ya da orta (yaklaşık 10'a kadar), sayfalar sunucu tarafında üretilen siteler.",
           "<link rel=\"alternate\" hreflang=\"tr\" href=\"https://www.ornek.com/hizmetler/\"> ve en karşılığı.",
           "hreflang her sayfanın ilk HTML yanıtındaki <head>'de, sunucu tarafında üretilir; istemci tarafı JavaScript eklemez ya da "
           "değiştirmez. Site haritasına ve HTTP başlığına ayrıca hreflang yazılmaz."),
         o('sitemap', 'XML site haritası', "Dil sürümleri site haritasında her adresin altında xhtml:link satırlarıyla listelenir; sayfa "
           "HTML'i değişmez.",
           "Çok sayıda dil / ülke sürümü olan ya da sayfa şablonuna dokunmanın zor olduğu büyük siteler.",
           "Site haritasında /hizmetler/ adresinin altında kendisi dahil üç xhtml:link satırı.",
           "Site haritası xmlns:xhtml ad alanını tanımlar; her <url> öğesi kendisi dahil bütün dil sürümlerini xhtml:link "
           "rel=\"alternate\" hreflang ile listeler, sürüm sayısı kadar tekrar eden satırlar her sürümün kaydında aynıdır. Site "
           "haritası güncellemesi yeni dil sayfası yayımlandığında otomatik yapılır; sayfaların HTML'ine hreflang yazılmaz."),
         o('http_header', 'HTTP Link başlığı', "hreflang sunucu yanıtındaki Link başlığıyla verilir; HTML olmayan dosyalar (PDF) için tek yoldur.",
           "Dil sürümleri ağırlıklı olarak PDF ya da başka dosya biçimleri olan siteler.",
           "katalog-tr.pdf yanıtında: Link: <https://www.ornek.com/katalog-en.pdf>; rel=\"alternate\"; hreflang=\"en\", …",
           "Sunucu yanıtına kendisi dahil bütün dil sürümlerini listeleyen Link: <…>; rel=\"alternate\"; hreflang=\"…\" başlığı eklenir; "
           "HTML'e ve site haritasına ayrıca hreflang yazılmaz."),
     ]},
    {'id': 'hreflang_rules', 'section': 'i18n', 'after': 'hreflang_method', 'type': 'multiselect',
     'label': 'hreflang Kuralları', 'en': 'hreflang Rules', 'showIf': MULTI,
     'agents': [A_TSEO, A_DEV, A_SEO],
     'explanation': "Dil ve bölge sürümlerinin birbirine nasıl bağlanacağı. Doğru kurulan hreflang, aramada ziyaretçiye kendi dilindeki "
                    "sayfanın gösterilmesine yardım eder; karşılıksız ya da hatalı etiketler Google tarafından yok sayılır.",
     'scenario': "Dil Yapısı \"Çok dilli\" ya da \"Dile hazır\" olan projeler; aynı dilde farklı ülkelere (tr-TR / tr-CY, de-DE / de-AT) "
                 "sayfa yayımlayan siteler.",
     'example': "Almanca arama yapan kullanıcı aramada /de/leistungen/ sayfasını görür; dil seçici sayfası x-default, Türkiye'den gelen "
                "ziyaretçi zorla Türkçeye yönlendirilmez.",
     'rule': "hreflang şu kurallarla uygulanır: {labels}. hreflang'de kullanılan adresler Kanonik Adres (Canonical) Kuralları'ndaki "
             "kanonik adreslerdir; Site Haritası Standardı, Varsayılan Dilin Adresi ve Çeviri Yayın Politikası kararlarıyla tutarlıdır.",
     'recommend': {'field': 'locales', 'map': {'Multi Language': ALL, 'Locale Ready': READY}},
     'options': [
         o('self_bidirectional', 'Kendine referans ve karşılıklı bağlantı', "Her dil sürümü hem kendini hem bütün diğer sürümleri listeler; "
           "A sayfası B'yi gösteriyorsa B de A'yı gösterir.",
           "Bütün çok dilli siteler.", "/hizmetler/ ve /en/services/ sayfalarının ikisinde de aynı iki satır var.",
           "Her dil sürümü kendisi dahil bütün sürümleri listeler ve bağlantılar karşılıklıdır; karşılığı olmayan (tek yönlü) etiket "
           "Google tarafından yok sayılır. Bütün sürümler aynı listeyi üretir; liste tek bir kaynaktan (çeviri grubu) hesaplanır."),
         o('canonical_urls', 'Tam ve kanonik adresler', "hreflang'deki her adres https ile başlayan tam adrestir ve o dil sürümünün kanonik, "
           "200 dönen, dizine eklenebilir adresidir.",
           "Bütün çok dilli siteler; özellikle parametreli ya da yönlendirilen adresleri olan sitelerde.",
           "hreflang=\"en\" → https://www.ornek.com/en/services/ (göreli “/en/services/” ya da ?lang=en değil).",
           "hreflang adresleri mutlak (https://…), esas adres biçiminde, kanonik, 200 dönen ve noindex olmayan adreslerdir; yönlendirilen, "
           "parametreli ya da başka sayfaya canonical veren adres hreflang'e yazılmaz. Her sürümün canonical'ı kendini gösterir."),
         o('x_default', 'x-default tanımlı', "Ziyaretçinin dili sitedeki hiçbir sürümle eşleşmezse gösterilecek sayfa x-default ile belirtilir.",
           "Dil seçici sayfası olan ya da dışarıdan gelen ziyaretçi için varsayılan bir dil sürümü seçilen siteler.",
           "hreflang=\"x-default\" → https://www.ornek.com/ (dil seçici ana sayfa).",
           "Her sayfa grubunda bir x-default bulunur: dil seçici sayfası varsa o, yoksa Varsayılan Dilin Adresi kararındaki varsayılan dil "
           "sürümü. x-default'a dil kodu yazılmaz; aynı grupta tek x-default vardır."),
         o('iso_codes', 'Geçerli dil ve bölge kodları', "Dil kodu ISO 639-1 (tr, en, de), bölge eklenecekse ISO 3166-1 Alpha 2 (tr-TR, en-GB); "
           "bölge kodu tek başına kullanılmaz.",
           "Bütün çok dilli siteler; özellikle aynı dilde farklı ülke sürümleri olanlar.",
           "en-GB (en-UK değil), de-AT, zh-Hant; yalnız “TR” değil “tr” ya da “tr-TR”.",
           "hreflang değerleri ISO 639-1 dil kodu ve isteğe bağlı ISO 3166-1 Alpha 2 bölge kodudur (tr, tr-TR, en-GB); yalnız bölge kodu, "
           "es-419 gibi desteklenmeyen kodlar ve UK / EU / UN gibi ayrılmış kodlar kullanılmaz (Birleşik Krallık GB). Yazı sistemi "
           "gerekiyorsa ISO 15924 eklenir (zh-Hant). Aynı kod <html lang> özniteliğinde de kullanılır."),
         o('only_existing', 'Yalnız var olan ve yayımlanmış sürümler', "Bir sayfanın karşılığı olmayan dil hreflang'e yazılmaz; ana sayfaya "
           "ya da başka sayfaya bağlanmaz.",
           "Her içeriğin her dilde olmadığı siteler (ör. blog yalnız Türkçe).",
           "Türkçe blog yazısının İngilizcesi yoksa sayfada yalnız tr ve x-default satırı var; /en/ ana sayfasına bağlanmamış.",
           "Yalnız gerçekten var olan ve yayımlanmış çeviriler listelenir; karşılığı olmayan dil başka bir sayfaya (ör. o dilin ana "
           "sayfasına) bağlanmaz. Çeviri Yayın Politikası'na göre yayımlanmayan ya da onay bekleyen çeviri hreflang'e girmez; sürüm "
           "yayından kalkınca bütün sürümlerin listesinden de çıkar."),
         o('no_auto_redirect', 'Dile göre otomatik yönlendirme yok', "Ziyaretçi tarayıcı diline ya da IP konumuna göre başka dil sürümüne "
           "zorla gönderilmez; dil seçici ve kapatılabilir öneri şeridi kullanılır.",
           "Yurt dışından ziyaretçi alan ya da birden çok ülkeye hizmet veren siteler.",
           "Almanya'dan /hizmetler/ adresine gelen ziyaretçi Türkçe sayfayı görür; üstte “Diese Seite auf Deutsch ansehen” şeridi var.",
           "Dil sürümleri arasında tarayıcı dili (Accept-Language) ya da IP konumuna göre otomatik yönlendirme yapılmaz; içerik IP'ye göre "
           "değiştirilmez (Googlebot Accept-Language göndermez, çoğunlukla ABD IP'lerinden tarar). Ziyaretçiye her sayfada dil seçici ve "
           "isteğe bağlı, kapatılabilir bir dil önerisi şeridi gösterilir; seçimi çerezle hatırlamak yalnız kullanıcı seçtikten sonradır."),
         o('content_lang', 'İçerik gerçekten çevrilir', "Dil sürümünde yalnız menü ve alt bilgi değil ana içerik de o dildedir; html lang "
           "özniteliği içeriğin diliyle aynıdır.",
           "Makine çevirisi ya da kısmi çeviri kullanılan siteler.",
           "/en/ sayfasında gövde metni de İngilizce; <html lang=\"en\">.",
           "Her dil sürümünün ana içeriği o dildedir; yalnız menü ve alt bilgisi çevrilmiş sayfa ayrı sürüm sayılmaz ve hreflang'e "
           "yazılmaz (Google böyle sayfaları kopya sayabilir). <html lang> ve hreflang kodu aynıdır."),
         o('from_cms', "CMS'te çeviri grubundan otomatik üretim", "hreflang satırları elle yazılmaz; içerik yönetim panelindeki çeviri grubundan "
           "otomatik üretilir.",
           "İçerik yönetim paneli (CMS) olan ve editörlerin sayfa yayımladığı siteler.",
           "Editör İngilizce sürümü yayımlayınca Türkçe sayfanın hreflang listesi de kendiliğinden güncellenir.",
           "hreflang listesi CMS'teki çeviri grubundan (İçerik Modeli ve URL Kuralları › Dil sürümlerinin birbirine bağlanması) sunucu "
           "tarafında üretilir; editör elle hreflang yazamaz. Bir sürümün adresi değişince ya da sürüm silinince grubun bütün "
           "sayfalarındaki liste aynı anda güncellenir."),
         o('auto_check', 'Yayın öncesi otomatik hreflang denetimi', "Testlerde ve yayından önce hreflang listeleri otomatik denetlenir.",
           "CI / CD hattı ya da yayın öncesi kalite kapısı olan projeler.", "Pull request testinde “en sürümü tr'yi göstermiyor” hatası çıktı.",
           "Otomatik testlerde her dil grubu için denetlenir: kendine referans, karşılıklılık, geçerli ISO kodu, tek x-default, adreslerin "
           "200 dönmesi, kanonik ve dizine eklenebilir olması, html lang ile kodun aynı olması. Karşılıksız bağlantı ve 4xx / 3xx dönen "
           "adres yayını engeller."),
         o('none', 'Ayrı hreflang kuralı uygulanmayacak', "hreflang için bu bölümde ayrı kural konmaz; yalnız Yerelleştirme Kuralları ve Site "
           "Haritası kararlarındaki kurallar geçerlidir.",
           "Dile hazır ama henüz tek dilde yayımlanan projeler.", "Site yalnız Türkçe yayında; hreflang henüz yok.",
           "hreflang için ek kural uygulanmaz; ikinci dil yayımlanınca bu karar yeniden verilir.", exclusive=True),
     ]},
]

PART = {'fields_into': FIELDS_INTO}
