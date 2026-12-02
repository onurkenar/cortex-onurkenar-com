"""Site Haritası (sitemap.xml) Standardı geliştirmesi (2026-12-02, kullanıcı isteği: "cortex te SEO alanında site
haritası ile ilgili alanlar var mı" → çelişki, öneri ve eksik seçenekler listelendi → "evet hepsini yap").

field_set ile var olan sitemap_policy alanı değişir (kimlik, tip, kural kalıbı ve var olan dokuz seçeneğin değeri /
etiketi / ruleDetail'i aynı — kayıtlı seçimler ve kural metni korunur):
- Hreflang seçeneği yalnız Çok Dillilik › hreflang Yöntemi "XML site haritası" iken görünür (seçenek düzeyinde showIf).
  HTML <link> ya da HTTP başlığı seçildiğinde o kuralın "diğer iki yöntem kullanılmaz" cümlesiyle çelişiyordu; önceden
  seçilmişse silinmez ama kurala girmez.
- Dört yeni seçenek: kurum alt alan adı site haritaları (kurum alt alan adları dizine açıkken), HTML site haritası
  sayfası, yayın öncesi otomatik denetim, IndexNow ile anlık bildirim.
- Öneriler: SEO Standardı, hreflang Yöntemi, Proje Türü, Ek Modüller, video SEO / video pazarlaması, kurum alt alan
  adı SEO kararı, Yapay Zekâ › Microsoft (IndexNow).

Doğrulanan (2026-12-02): Google "Build and submit a sitemap" (son güncelleme 2026-11-27: 50.000 URL / sıkıştırılmamış
50 MB, gzip isteğe bağlı, priority ve changefreq yok sayılır, lastmod tutarlı ve doğrulanabilir doğruysa kullanılır,
robots.txt'deki Sitemap satırı, doğrulanmış siteler için çapraz gönderim), large-sitemaps, sitemaps overview;
indexnow.org/documentation; W3C WCAG 2.2 Technique G63 (site haritası) ve Understanding 2.4.5 Multiple Ways.
"""
OLD = {'Auto': {'value': 'Auto',
          'label': 'Otomatik üretim',
          'explanation': 'Site haritası elle hazırlanmaz, yayınlanan içeriklerden otomatik üretilir; sayfa eklendiğinde, güncellendiğinde veya '
                         'silindiğinde kendiliğinden değişir.',
          'scenario': 'İçeriği yönetim panelinden düzenli güncellenen her site için önerilen yöntemdir.',
          'example': 'Editör yeni blog yazısını yayınlar; birkaç dakika içinde yazının adresi site haritasında görünür.',
          'ruleDetail': 'sitemap.xml elle değil yayınlanan içeriklerden otomatik üretilecek; içerik yayınlanınca, güncellenince veya silinince '
                        'kendiliğinden güncellenecektir.'},
 'IndexableOnly': {'value': 'IndexableOnly',
                   'label': 'Yalnız dizine eklenecek kanonik sayfalar',
                   'explanation': 'Site haritasına yalnız arama sonuçlarında görünmesi istenen, düzgün açılan ve kanonik adresler girer. '
                                  "Yönlendirilen, silinmiş, noindex'li veya parametreli adresler girmez.",
                   'scenario': 'Her site için önerilir; özellikle filtreli listeler, eski adresler veya test sayfaları olan projelerde.',
                   'example': 'Eski /hizmetler.html adresi yeni sayfaya yönlendirildiği için listede yer almaz; yalnız '
                              'https://www.ornekfirma.com/hizmetler/ girer.',
                   'ruleDetail': 'Site haritasına yalnız 200 yanıt veren, noindex olmayan, kanonik adresler (https ve esas adres biçimiyle) girecek; '
                                 'yönlendirilen, 404 veren ve parametreli adresler girmeyecektir.'},
 'Lastmod': {'value': 'Lastmod',
             'label': 'Doğru son güncelleme tarihi (lastmod)',
             'explanation': 'Her adresin yanına içeriğin gerçekten değiştiği tarih yazılır. Arama motorları değişen sayfaları önceliklendirir; her '
                            'gün değişen sahte tarih ise güveni azaltır.',
             'scenario': 'İçerikleri zaman zaman güncellenen blog, ürün ve hizmet sayfaları olan siteler için.',
             'example': 'Bir hizmet sayfasının fiyat tablosu güncellenince yalnız o sayfanın tarihi değişir; diğer sayfalarınki aynı kalır.',
             'ruleDetail': "lastmod yalnız içerik gerçekten değiştiğinde güncellenecek; Google'ın dikkate almadığı priority ve changefreq alanları "
                           'kullanılmayacaktır.'},
 'Index': {'value': 'Index',
           'label': 'Bölümlere ayrılmış site haritası',
           'explanation': 'Sayfalar, blog yazıları, ürünler gibi içerik türleri ayrı site haritası dosyalarına bölünür ve bir dizin dosyasında '
                          'toplanır; büyük sitelerde sorunun hangi bölümde olduğunu görmeyi kolaylaştırır.',
           'scenario': 'Yüzlerce veya binlerce sayfası olan, farklı içerik türleri barındıran siteler için.',
           'example': 'sitemap.xml yalnız sitemap-sayfalar.xml, sitemap-blog.xml ve sitemap-urunler.xml dosyalarını listeler; arama konsolunda her '
                      'birinin durumu ayrı izlenir.',
           'ruleDetail': 'Site haritası içerik türlerine göre bölünüp bir sitemap index dosyasında toplanacak; her dosya en fazla 50.000 adres ve '
                         'sıkıştırılmamış 50 MB sınırına uyacaktır.'},
 'Images': {'value': 'Images',
            'label': 'Görsel bilgisi',
            'explanation': 'Önemli görseller ait oldukları sayfanın kaydına eklenir; görsel aramalarda bulunmayı destekler.',
            'scenario': 'Ürün fotoğrafları, portföy veya galeri gibi görsellerin trafik getirdiği siteler için.',
            'example': 'Bir mobilya ürün sayfasının kaydında ürünün üç fotoğrafının adresi de yer alır.',
            'ruleDetail': 'Önemli görseller site haritasında ait oldukları sayfanın kaydına görsel uzantısıyla (image:image) eklenecektir.'},
 'Videos': {'value': 'Videos',
            'label': 'Video bilgisi',
            'explanation': 'Video içeren sayfaların kaydına videonun başlığı, açıklaması, küçük resmi ve süresi eklenir; videoların arama '
                           'sonuçlarında görünmesini destekler.',
            'scenario': 'Eğitim videoları, ürün tanıtımları veya webinar kayıtları yayınlayan siteler için.',
            'example': 'Kurulum rehberi sayfasının kaydında videonun başlığı, süresi ve küçük resim adresi bulunur.',
            'ruleDetail': 'Video içeren sayfalar video site haritası bilgileriyle (başlık, açıklama, küçük resim, süre) eklenecektir.'},
 'Hreflang': {'value': 'Hreflang',
              'label': 'Çok dilli sayfalar için dil karşılıkları',
              'explanation': 'Çok dilli sitelerde her sayfanın diğer dillerdeki karşılıkları site haritasında belirtilir; arama motoru ziyaretçiye '
                             'doğru dildeki sayfayı gösterir.',
              'scenario': 'Türkçe ve İngilizce gibi birden fazla dilde yayın yapan siteler için.',
              'example': '/tr/hizmetler kaydında İngilizce karşılığı /en/services olarak belirtilir; İngilizce arama yapan kişiye İngilizce sayfa '
                         'çıkar.',
              'ruleDetail': 'Çok dilli sitede her sayfanın dil karşılıkları site haritasında xhtml:link hreflang ile, karşılıklı ve eksiksiz '
                            'belirtilecektir.'},
 'News': {'value': 'News',
          'label': 'Haber site haritası',
          'explanation': 'Haber yayıncıları için son iki gün içinde yayımlanan haberler ayrı bir haber site haritasında listelenir; Google '
                         "Haberler'de hızlı bulunmayı destekler.",
          'scenario': 'Düzenli haber yayımlayan medya kuruluşları ve haber portalları için.',
          'example': 'Sabah yayımlanan haber dakikalar içinde haber site haritasına eklenir; iki gün sonra bu listeden çıkar, normal site '
                     'haritasında kalır.',
          'ruleDetail': 'Son iki gün içinde yayımlanan haberler Google Haber site haritası biçiminde ayrı bir dosyada listelenecektir.'},
 'Submit': {'value': 'Submit',
            'label': 'Arama motorlarına bildir ve izle',
            'explanation': "Site haritası Google Search Console ve Bing Webmaster Tools'a gönderilir, robots.txt'de belirtilir ve hata raporları "
                           'düzenli izlenir.',
            'scenario': 'Yayına çıkan her site için; özellikle yeni açılan veya taşınan sitelerde.',
            'example': "Canlıya çıkış günü site haritası Search Console'a gönderilir; bir hafta sonra gönderilen ama dizine eklenmeyen sayfalar "
                       'incelenir.',
            'ruleDetail': "Site haritası Google Search Console ve Bing Webmaster Tools'a gönderilecek, robots.txt'de belirtilecek ve hata raporları "
                          'düzenli izlenecektir.'}}

A_SEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru'


def o(v, l, ex, sc, eg, rd=None, **kw):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    x.update(kw)
    return x


HREF = dict(OLD['Hreflang'])
HREF['explanation'] = OLD['Hreflang']['explanation'] + (
    " Yalnız Çok Dillilik › hreflang Yöntemi “XML site haritası” seçildiğinde görünür; HTML <link> ya da HTTP "
    "başlığı seçildiyse dil karşılıkları orada verilir, site haritasına ayrıca yazılmaz.")
HREF['showIf'] = [{'field': 'hreflang_method', 'in': ['sitemap']}]

TENANT = o('TenantSitemaps', 'Kurum alt alan adları için ayrı site haritası',
    "Dizine açık her kurum alt alan adı kendi site haritasını kendi adresinde yayımlar ve kendi robots.txt dosyasında "
    "belirtir; ana sitenin site haritasına alt alan adı adresleri karıştırılmaz. Yalnız kurum alt alan adları dizine açıksa görünür.",
    "Kurumlara alt alan adı verilen ve bu alt alan adlarının (en az profil sayfasının) arama sonuçlarında çıkması istenen çok kurumlu platformlar için.",
    "acme.ornekportal.com/sitemap.xml yalnız Acme'nin profil ve dizine açık sayfalarını listeler; ornekportal.com/sitemap.xml'de bu adresler yer almaz.",
    "Dizine açık her kurum alt alan adı kendi sitemap.xml dosyasını kendi alt alan adında yayımlayacak ve kendi robots.txt dosyasındaki "
    "Sitemap satırıyla belirtecek; dosyada yalnız o kurumun dizine eklenecek ve kanonik adresi kendisi olan sayfaları yer alacak (ana siteye "
    "canonical veren sayfalar girmeyecek); ana alan adının site haritasına alt alan adı adresleri karıştırılmayacak; kurum kapanınca ya da "
    "alt alan adı değişince site haritası ve robots.txt satırı aynı gün güncellenecektir.",
    showIf=[{'field': 'tenant_subdomain_seo', 'in': ['profile_indexable_content_canonical_main', 'full_copy']}])

HTML_PAGE = o('HtmlPage', 'Ziyaretçiler için HTML site haritası sayfası',
    "XML site haritası arama motorları içindir; ayrıca ziyaretçilerin sitenin bölümlerini tek sayfada görebileceği bir "
    "HTML site haritası sayfası (ör. /site-haritasi/) hazırlanır. Sayfayı bulmanın birden çok yolunu sunduğu için erişilebilirliği de "
    "destekler (WCAG 2.4.5 Birden Çok Yol, teknik G63). XML site haritasının yerine geçmez.",
    "Çok sayıda bölüm, hizmet ya da kategori barındıran kurumsal siteler, kamu siteleri ve menüsü derin olan portallar için.",
    "Alt bilgideki “Site haritası” bağlantısı /site-haritasi/ sayfasını açar; hizmetler, kurumsal sayfalar ve blog kategorileri başlıklar altında listelenir.",
    "Ziyaretçiler için HTML site haritası sayfası (/site-haritasi/) hazırlanacak ve alt bilgiden bağlantı verilecek; sayfa XML site haritasıyla "
    "aynı kaynaktan otomatik üretilecek, ana bölümleri ve önemli sayfaları başlık hiyerarşisiyle listeleyecek (çok büyük sitelerde kategori "
    "düzeyine kadar), yalnız dizine açık sayfaları gösterecek; XML site haritasının yerine kullanılmayacaktır.")

AUTOCHECK = o('AutoCheck', 'Yayın öncesi otomatik site haritası denetimi',
    "Site haritası her yayından önce ve düzenli aralıklarla otomatik denetlenir: listedeki her adresin düzgün açıldığı, kanonik adresi "
    "kendisi olduğu, noindex ya da robots.txt engeli taşımadığı, XML'in geçerli ve boyut sınırları içinde olduğu kontrol edilir.",
    "Sayfa sayısı düzenli artan, içeriği birden çok kişinin yayımladığı ya da sık sürüm çıkan siteler için.",
    "Yayın hattı, site haritasında 301 dönen 12 adres bulunca yayını durdurur ve adres listesini rapora yazar.",
    "Site haritası her yayından önce ve her gün otomatik denetlenecek: XML geçerliliği, dosya başına 50.000 adres ve sıkıştırılmamış 50 MB "
    "sınırı, her adresin 200 dönmesi, kanonik adresinin kendisi olması, noindex ve robots.txt engeli taşımaması, esas adres biçimi (https, "
    "alan adı, sondaki eğik çizgi), lastmod tarihinin geleceği göstermemesi; site haritasında olup sitede bağlantı almayan ve dizine açık "
    "olup site haritasında bulunmayan sayfalar raporlanacak; hata varsa yayın durdurulacaktır.")

INDEXNOW = o('IndexNow', 'IndexNow ile anlık bildirim',
    "Sayfa yayınlanınca, güncellenince ya da silinince adresi IndexNow ile anında bildirilir. Tek bildirim IndexNow'a katılan bütün arama "
    "motorlarıyla (Bing, Yandex, Naver, Seznam, Yep, Amazon) paylaşılır; Google katılımcı listesinde yok, Google için site haritası ve Search Console kullanılır.",
    "İçeriği sık değişen, Bing ve Yandex'ten ya da Bing'in beslediği yapay zekâ aramalarından trafik bekleyen siteler için.",
    "Yeni ürün sayfası yayınlanınca adresi birkaç saniye içinde IndexNow'a bildirilir; Bing Webmaster Tools'ta bildirim görünür.",
    "İçerik yayınlanınca, güncellenince ya da silinince değişen adresler IndexNow API'sine bildirilecek (yalnız değişen adresler; aynı adres "
    "değişmeden tekrar gönderilmeyecek; toplu değişiklikte tek istekte en çok 10.000 adres); anahtar dosyası sitenin kökünde yalnız anahtarı "
    "içerecek; yanıt kodları kaydedilecek, 200 ve 202 dışındaki yanıtlar raporlanacak. Google IndexNow'a katılmadığı için site haritası "
    "güncellemesi ve Search Console bildirimi ayrıca sürdürülecektir.")

ORDER_V = ['Auto', 'IndexableOnly', 'Lastmod', 'Index', 'Images', 'Videos', 'Hreflang', 'News']
OPTIONS = [HREF if v == 'Hreflang' else OLD[v] for v in ORDER_V] + [TENANT, HTML_PAGE, AUTOCHECK, INDEXNOW, OLD['Submit']]

CORE = ['Auto', 'IndexableOnly', 'Submit']
STD = CORE + ['Lastmod', 'AutoCheck']
ADV = STD + ['Index', 'Images', 'HtmlPage']
BIG = ['Index', 'Images', 'AutoCheck']

RECOMMEND = [
    {'field': 'seo_level', 'map': {'Advanced': ADV, 'Standard': STD, 'Basic': CORE}},
    {'field': 'hreflang_method', 'map': {'sitemap': ['Hreflang']}},
    {'field': 'project_type', 'map': {
        'News Media': ['News', 'Index', 'Lastmod', 'IndexNow'], 'Blog': ['Lastmod', 'Images'],
        'E-commerce': BIG, 'Marketplace': BIG, 'Classifieds': BIG + ['IndexNow'], 'Directory': BIG,
        'Government': ['HtmlPage'], 'Corporate Website': ['HtmlPage'], 'Knowledge Base': ['Index', 'HtmlPage']}},
    {'field': 'modules_extra', 'map': {'ecommerce': BIG, 'marketplace': BIG, 'listings': BIG + ['IndexNow'], 'lms': ['Index', 'Videos']}},
    {'field': 'video_seo', 'map': {'true': ['Videos']}},
    {'field': 'mk_video_on', 'map': {'true': ['Videos']}},
    {'field': 'tenant_subdomain_seo', 'map': {'profile_indexable_content_canonical_main': ['TenantSitemaps'], 'full_copy': ['TenantSitemaps']}},
    {'field': 'yz_microsoft', 'map': {'indexnow': ['IndexNow'], 'indexnow_key': ['IndexNow']}},
]

FIELD_SET = [{'field': 'sitemap_policy', 'set': {
    'explanation': "Site haritası, arama motorlarına dizine eklenmesini istediğiniz sayfaların listesini veren XML dosyasıdır. Yeni, büyük "
                   "veya iç bağlantısı zayıf sitelerde sayfaların daha hızlı ve eksiksiz bulunmasına yardım eder. Dil karşılıkları seçeneği "
                   "yalnız hreflang yöntemi “XML site haritası” iken, kurum alt alan adı site haritaları yalnız kurum alt alan adları dizine "
                   "açıkken görünür.",
    'options': OPTIONS,
    'recommend': RECOMMEND,
}}]

GUIDE_ADD = {'seo': [
    {'title': 'Google — Site haritası oluşturma ve gönderme', 'url': 'https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap',
     'note': '50.000 adres / sıkıştırılmamış 50 MB sınırı, gzip, priority ve changefreq yok sayılır, lastmod tutarlıysa kullanılır, robots.txt Sitemap satırı (2026-11-27).'},
    {'title': 'Google — Büyük site haritalarını bölme (sitemap index)', 'url': 'https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps',
     'note': 'Site haritası dizin dosyası ve bölünmüş site haritaları.'},
    {'title': 'IndexNow — Dokümantasyon', 'url': 'https://www.indexnow.org/documentation',
     'note': 'Anahtar dosyası, istek biçimi, yanıt kodları; tek bildirim katılımcı arama motorlarıyla paylaşılır.'},
    {'title': 'W3C — G63: Site haritası sağlamak', 'url': 'https://www.w3.org/WAI/WCAG22/Techniques/general/G63',
     'note': 'HTML site haritası sayfası WCAG 2.4.5 Birden Çok Yol ölçütünü karşılama yollarından biridir.'},
]}

PART = {'guide_add': GUIDE_ADD, 'field_set': FIELD_SET}
