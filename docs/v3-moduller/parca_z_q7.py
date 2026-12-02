# -*- coding: utf-8 -*-
"""Kanonik Adres (Canonical) Kuralları (2026-12-02, kullanıcı isteği: "cortex ve seo alanında canonical ile ilgili alan var mı"
→ yoktu (kural Esas Adres Biçimi, Filtre Parametreleri, robots.txt, Site Haritası, CMS kararlarına ve SEO Denetimi kontrolüne
dağılmıştı) → "evet ekle"). Kararlar › SEO / Semantik'te Başlık Etiketi (H1–H6) Kuralları'ndan sonra tek multiselect karar.
Doğrulanan (2026-12-02, Google Search Central, sayfaların son güncelleme tarihleriyle):
- Consolidate duplicate URLs (2026-07-10): rel="canonical" mutlak adresle; HTML öğesi ya da HTTP başlığından biri seçilir (ikisi
  birden hataya açık); aynı sayfa için farklı yöntemlerle farklı canonical verilmez (ör. site haritasında bir, rel="canonical"da
  başka); robots.txt canonical için kullanılmaz; site içinde noindex canonical seçtirmek için önerilmez (sayfayı aramadan tamamen
  kaldırır); JavaScript canonical'ı değiştirmemeli, HTML kaynağında verilir; PDF gibi HTML olmayan dosyalarda Link HTTP başlığı;
  yönlendirme en güçlü sinyal, site haritası zayıf sinyal; HTTP sürümü site haritasına ve hreflang'e girmez.
- Canonicalization (2026-08-20): farklı dil sürümleri ancak ana içerik aynı dildeyse kopya sayılır; aynı dilde bölgesel
  sürümlerde canonical ile hreflang birlikte kullanılır.
- Canonicalization troubleshooting (2026-08-21): yeniden yayımlanan (syndication) içerikte canonical önerilmez, ortaklardan
  dizine eklemeyi engellemeleri istenir; saldırganlar alan adları arası canonical ekleyebilir.
- Pagination and incremental page loading (2025-12-10): dizinin ilk sayfası canonical yapılmaz, her sayfa kendi canonical'ını alır.
- RFC 6596 (The Canonical Link Relation)."""


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


A_SEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru'
A_TSEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani'
A_DEV = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'

ALL = ['self_absolute', 'one_signal', 'url_normalize', 'pagination', 'no_noindex_robots', 'languages', 'cms_field',
       'non_html', 'syndication', 'auto_check']
CORE = ['self_absolute', 'one_signal', 'url_normalize', 'pagination', 'no_noindex_robots', 'cms_field', 'auto_check']
BASIC = ['self_absolute', 'one_signal', 'url_normalize']

FIELDS_INTO = [
    {'id': 'canonical_rules', 'section': 'seo', 'after': 'heading_rules', 'type': 'multiselect',
     'label': 'Kanonik Adres (Canonical) Kuralları', 'en': 'Canonical URL Rules',
     'agents': [A_TSEO, A_SEO, A_DEV],
     'explanation': "Aynı ya da çok benzer içeriğe birden çok adresten ulaşılabildiğinde arama motoruna hangi adresin asıl (kanonik) "
                    "adres olduğunun nasıl bildirileceği. Kanonik adres arama sonucunda gösterilir, bağlantı değeri orada toplanır ve en "
                    "sık o taranır. rel=\"canonical\" bir öneridir; Google yönlendirme, site haritası ve iç bağlantılar gibi diğer sinyallerle "
                    "birlikte karar verir, bu yüzden bütün sinyaller aynı adresi göstermelidir.",
     'scenario': "Herkese açık sayfası olan her projede; özellikle filtre, sıralama, kampanya parametresi, sayfalama, çok dil ya da "
                 "birden çok alan adı olan sitelerde.",
     'example': "https://www.ornek.com/hizmetler/web-tasarim/?utm_source=x sayfasının <head>'inde "
                "<link rel=\"canonical\" href=\"https://www.ornek.com/hizmetler/web-tasarim/\">; site haritasında ve menüde de aynı adres.",
     'rule': "Kanonik adresler (rel=\"canonical\") şu kurallarla uygulanır: {labels}. Kanonik adres her zaman Esas Adres Biçimi "
             "kararındaki biçimle (https, www tercihi) yazılır; Filtre Parametreleri, robots.txt ve Site Haritası kararlarıyla aynı "
             "adresi gösterir — yönlendirme, canonical, site haritası, hreflang ve iç bağlantılar birbiriyle çelişmez.",
     'recommend': [
         {'field': 'seo_level', 'map': {'Advanced': ALL, 'Standard': CORE, 'Basic': BASIC}},
         {'field': 'locales', 'map': {'Multi Language': ['languages'], 'Locale Ready': ['languages']}},
     ],
     'options': [
         o('self_absolute', 'Her sayfada kendini gösteren mutlak canonical', "Dizine eklenebilir her sayfa kendi adresini, protokol ve "
           "alan adıyla birlikte tam adres olarak canonical'da gösterir.",
           "Bütün herkese açık sayfalar.", "Blog yazısında <link rel=\"canonical\" href=\"https://www.ornek.com/blog/seo-rehberi/\">; "
           "göreli “/blog/seo-rehberi/” değil.",
           "Dizine eklenebilir her sayfa şablonunun <head>'inde tek bir rel=\"canonical\" bulunur; değer göreli değil mutlak adrestir "
           "(https://…), sayfanın kendi temiz adresini (parametresiz, esas adres biçiminde) gösterir ve sunucu tarafında üretilir."),
         o('one_signal', 'Tek yöntem, tutarlı sinyaller', "Canonical yalnız bir yöntemle (HTML öğesi ya da HTTP başlığı) verilir; "
           "site haritası, iç bağlantılar ve hreflang da aynı adresi kullanır; JavaScript canonical'ı değiştirmez.",
           "Sunucu tarafı ve istemci tarafı işlemenin (SSR / CSR) birlikte kullanıldığı ya da hazır SEO eklentisi olan projeler.",
           "Sayfa HTML'inde canonical var, HTTP yanıtında ayrıca Link başlığı yok; menüdeki bağlantı da canonical'daki adres.",
           "Bir sayfada canonical yalnız HTML <link> öğesiyle ya da yalnız HTTP Link başlığıyla verilir, ikisi birden kullanılmaz; "
           "sayfada birden çok canonical öğesi olamaz. Site haritası, iç bağlantılar, hreflang ve Open Graph adresi (og:url) aynı "
           "kanonik adresi kullanır. Canonical ilk HTML yanıtında bulunur; istemci tarafı JavaScript onu değiştirmez ya da sonradan "
           "eklemez."),
         o('url_normalize', 'Adres biçimi tek: eğik çizgi, küçük harf, parametre', "Sondaki eğik çizgi, büyük / küçük harf ve izleme "
           "parametreleri için tek bir biçim seçilir; diğer biçimler bu biçime 301 ile yönlendirilir.",
           "Her proje; özellikle eski siteden taşınan ya da reklam / e-posta bağlantısı çok olan sitelerde.",
           "/Hizmetler ve /hizmetler 301 ile /hizmetler/ adresine gider; ?utm_… parametreli adresin canonical'ı parametresiz.",
           "Adreslerde tek biçim kullanılır: küçük harf, sondaki eğik çizgi için tek kural (ya hep var ya hep yok), çift eğik çizgi "
           "yok. Farklı biçimler kalıcı (301) sunucu yönlendirmesiyle esas biçime gönderilir — yönlendirme canonical'dan güçlü "
           "sinyaldir. İzleme parametreli adresler (utm_*, gclid, fbclid …) yönlendirilmez, parametresiz adresi canonical olarak gösterir."),
         o('pagination', 'Sayfalamada her sayfa kendi canonical\'ı', "Liste ve kategori sayfalarının 2., 3. … sayfaları ilk sayfayı "
           "değil kendi adresini canonical olarak gösterir.",
           "Blog listesi, kategori, ilan ve ürün listeleri olan siteler (Liste Sayfalama Biçimi kararı).",
           "/blog/?sayfa=2 sayfasında canonical /blog/?sayfa=2; /blog/ değil.",
           "Sayfalı listelerde her sayfa kendi adresini canonical olarak gösterir; ilk sayfa bütün dizinin canonical'ı yapılmaz "
           "(Google, Pagination and incremental page loading). 1. sayfa ?sayfa=1 ile de açılıyorsa parametresiz adrese yönlendirilir "
           "ya da onu canonical gösterir. Filtre ve sıralama parametreleri Filtre Parametreleri kararına göre ele alınır."),
         o('no_noindex_robots', 'Canonical yerine noindex / robots.txt kullanılmaz', "Kopya sayfayı ana sayfaya bağlamak için noindex ya "
           "da robots.txt engeli kullanılmaz; noindex'li sayfa başka sayfaya canonical vermez.",
           "Filtre, baskı sürümü, oturum parametresi gibi kopya adresleri olan siteler.",
           "Baskı sürümü /yazi/?print=1 noindex değil, canonical ile asıl yazıyı gösteriyor.",
           "Aynı site içindeki kopyalar canonical ya da 301 ile birleştirilir; noindex (sayfayı aramadan tamamen çıkarır) ve robots.txt "
           "engeli (Google sayfayı göremez, canonical'ı da okuyamaz) bu amaçla kullanılmaz. Bir sayfada noindex ile başka adrese "
           "işaret eden canonical birlikte bulunmaz; canonical hedefi 200 dönen, noindex olmayan, yönlendirilmeyen bir sayfadır."),
         o('languages', 'Dil sürümleri kendini gösterir, hreflang ile bağlanır', "Her dil sürümü kendi adresini canonical olarak gösterir; "
           "dil sürümleri birbirine canonical vermez, hreflang ile birbirine bağlanır.",
           "Çok dilli ya da dile hazır projeler; aynı dilde farklı ülke sürümleri olan siteler.",
           "/en/services/ sayfasının canonical'ı /en/services/, /hizmetler/ değil; iki sayfa hreflang ile birbirini gösteriyor.",
           "Her dil ve bölge sürümü kendi adresini canonical olarak gösterir; başka dildeki sayfaya canonical verilmez (Google, ana "
           "içeriği farklı dildeki sayfaları kopya saymaz). Sürümler karşılıklı hreflang ile bağlanır ve hreflang'deki adresler canonical "
           "adreslerdir. Aynı dilde bölgesel sürümlerde (ör. tr-TR / tr-CY) canonical ile hreflang birlikte kullanılır; yalnız menü ve "
           "alt bilgisi çevrilmiş sayfalar kopya sayılabileceği için ana içerik de çevrilir."),
         o('cms_field', "CMS'te canonical alanı: varsayılan otomatik, değişiklik yetkiyle", "İçerik panelinde canonical alanı vardır; boşsa "
           "sayfanın kendi adresi kullanılır, başka adres yazmak yalnız SEO yetkisi olan role açıktır.",
           "İçerik yönetim paneli (CMS) olan ve aynı içeriğin birden çok yerde yayımlanabildiği sitelerde.",
           "Kampanya sayfasında canonical alanına “/hizmetler/web-tasarim/” yazıldı; değişiklik kaydında kim ve ne zaman görünüyor.",
           "CMS'teki canonical alanı boş bırakılınca canonical sayfanın kendi temiz adresidir. Başka adres girme yalnız SEO yetkili rolde "
           "açıktır, girilen adres kaydedilirken doğrulanır (mutlak, 200 dönen, noindex olmayan, aynı alan adı ya da izinli alan adları "
           "listesinde) ve değişiklik kim / ne zaman bilgisiyle kayda geçer. Başka alan adına işaret eden canonical yalnız izinli liste "
           "üzerinden verilir (saldırganlar alan adları arası canonical ekleyerek sayfayı aramadan düşürebilir)."),
         o('non_html', 'PDF ve dosyalarda HTTP başlığıyla canonical', "PDF, Word gibi HTML olmayan dosyaların bir HTML sayfası varsa "
           "dosya yanıtına o sayfayı gösteren HTTP Link başlığı eklenir.",
           "Broşür, katalog, rapor gibi indirilebilir dosyaların ayrıca web sayfası olan siteler.",
           "katalog-2026.pdf yanıtında: Link: <https://www.ornek.com/katalog/>; rel=\"canonical\".",
           "İçeriği ayrıca HTML sayfası olan PDF ve ofis belgeleri sunucu yanıtında mutlak adresli Link: <…>; rel=\"canonical\" başlığı "
           "taşır; aynı içeriğin farklı dosya biçimlerinden yalnız biri kanonik seçilir."),
         o('syndication', 'Başka sitelerde yayımlanan içerikte noindex istenir', "İçerik iş ortağı, haber sitesi ya da platformda yeniden "
           "yayımlanıyorsa canonical'a güvenilmez; ortaktan o sayfayı dizine kapatması istenir.",
           "Basın bülteni, konuk yazı, haber ajansı ya da Medium / LinkedIn gibi platformlarda yeniden yayım yapan markalar.",
           "Basın bülteni haber sitelerinde yayımlanıyor; yayım sözleşmesinde noindex ve kaynağa bağlantı şartı var.",
           "İçerik başka sitelerde yeniden yayımlanacaksa (syndication) önce kendi sitemizde yayımlanır; ortaktan kopyayı noindex ile "
           "dizine kapatması ve asıl yazıya bağlantı vermesi istenir. Google bu durumda alan adları arası canonical'ı önermez "
           "(sayfalar çoğu zaman çok farklıdır); ortak canonical da verebilir ama tek önlem sayılmaz."),
         o('auto_check', 'Yayın öncesi otomatik canonical denetimi', "Testlerde ve yayından önce her şablonun canonical'ı otomatik "
           "denetlenir; Search Console'da Google'ın seçtiği canonical izlenir.",
           "CI / CD hattı, yayın öncesi kalite kapısı ya da Search Console erişimi olan projeler.",
           "Pull request testinde “canonical göreli adres” hatası çıktı; aylık kontrolde Google'ın başka canonical seçtiği 3 sayfa bulundu.",
           "Otomatik testlerde her sayfa şablonu için denetlenir: tek canonical var, mutlak ve https, esas adres biçiminde, hedef 200 "
           "dönüyor, noindex değil, yönlendirilmiyor ve site haritasındaki adresle aynı. Canonical eksikliği ve hedefi 4xx / 3xx olan "
           "canonical yayını engeller. Yayından sonra Search Console sayfa dizine ekleme raporunda Google'ın kullanıcının "
           "belirttiğinden farklı canonical seçtiği sayfalar (“Duplicate, Google chose different canonical than user”) ayda bir incelenir."),
         o('none', 'Ayrı canonical kuralı uygulanmayacak', "Canonical için bu bölümde ayrı kural konmaz; yalnız Esas Adres Biçimi ve "
           "Site Haritası kararlarındaki kurallar geçerlidir.",
           "Tek sayfalık geçici kampanya ya da aramada görünmeyecek, yalnız panelden oluşan projeler.", "Kampanya sayfasında canonical "
           "yalnız kendini gösteriyor, başka kural yok.",
           "Canonical için ek kural uygulanmaz; Esas Adres Biçimi ve Site Haritası kararlarındaki kurallar dışında canonical "
           "geliştiricinin takdirindedir.", exclusive=True),
     ]},
]

GUIDE_ADD = {'seo': [
    {'title': 'Google Search Central – How to specify a canonical URL', 'url': 'https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls',
     'note': 'Canonical yöntemleri ve güçleri (yönlendirme, rel="canonical", HTTP başlığı, site haritası), mutlak adres, noindex / robots.txt kullanmama.'},
    {'title': 'Google Search Central – What is canonicalization', 'url': 'https://developers.google.com/search/docs/crawling-indexing/canonicalization',
     'note': 'Google kanonik sayfayı nasıl seçer; dil ve bölge sürümlerinin ne zaman kopya sayıldığı.'},
    {'title': 'Google Search Central – Fix canonicalization issues', 'url': 'https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting',
     'note': 'Sık hatalar: dil sürümleri, CMS ayarları, sunucu hataları, saldırı sonucu eklenen canonical ve yeniden yayımlanan içerik.'},
    {'title': 'Google Search Central – Pagination and incremental page loading', 'url': 'https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading',
     'note': 'Sayfalı listelerde her sayfanın kendi canonical adresini alması.'},
    {'title': 'RFC 6596 – The Canonical Link Relation', 'url': 'https://www.rfc-editor.org/rfc/rfc6596',
     'note': 'rel="canonical" bağlantı ilişkisinin standart tanımı.'},
]}

PART = {'fields_into': FIELDS_INTO, 'guide_add': GUIDE_ADD}
