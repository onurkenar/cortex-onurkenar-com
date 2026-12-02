# -*- coding: utf-8 -*-
"""Robots meta etiketi (2026-12-02, kullanıcı isteği: "cortex te SEO alanında robotsmeta etiketi ile ilgili alan var mı" → noindex
yalnız tek tek kararlarda geçiyordu, varsayılan etiket / yöntem / sayfa türleri hiçbir kararda yoktu → "evet ekle").
Kararlar › SEO / Semantik'te Kanonik Adres (Canonical) Kuralları'ndan sonra iki karar: robots_meta_rules ve noindex_page_types.
Doğrulanan (2026-12-02, Google Search Central):
- Robots meta tag, data-nosnippet, and X-Robots-Tag specifications (son güncelleme 2026-03-24): index / follow varsayılandır, açıkça
  yazılmasının etkisi yoktur; none = noindex, nofollow; çelişen kurallarda daha kısıtlayıcı olan uygulanır; HTML olmayan dosyalarda
  X-Robots-Tag; robots.txt ile engellenen sayfadaki kurallar okunmaz; max-snippet:-1 (uzunluğu Google seçer), max-image-preview
  none / standard / large (large: görüntü alanı genişliğinde önizleme), max-video-preview:-1; unavailable_after: [tarih];
  data-nosnippet yalnız span / div / section'da, JavaScript ile sonradan eklenmez / kaldırılmaz; max-snippet yapısal veriyle verilen
  zengin sonuç bilgisine uygulanmaz.
- Block Search indexing with noindex (2025-12-10): noindex meta etiketi ya da X-Robots-Tag; robots.txt'de noindex desteklenmez; sayfa
  robots.txt ile engelliyse noindex görülmez; URL Denetimi aracı ve Sayfa Dizine Ekleme raporu.
- JavaScript SEO basics (2026-03-04): Google noindex'i görünce oluşturmayı (rendering) atlayabilir; JavaScript ile noindex'i kaldırmak
  beklendiği gibi çalışmayabilir — dizine eklenmesi istenen sayfanın ilk HTML'inde noindex olmaz.
- Google Discover (2026-12-01): büyük görsel önizlemesi max-image-preview:large ayarıyla (ya da AMP) etkinleşir."""


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


A_TSEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani'
A_SEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru'
A_DEV = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'

ALL = ['default_preview', 'meta_vs_header', 'first_html', 'not_with_robots_txt', 'cms_field', 'expiring', 'nosnippet_parts',
       'staging_live', 'auto_check']
CORE = ['default_preview', 'meta_vs_header', 'first_html', 'not_with_robots_txt', 'cms_field', 'staging_live', 'auto_check']
BASIC = ['default_preview', 'not_with_robots_txt', 'staging_live']

FIELDS_INTO = [
    {'id': 'robots_meta_rules', 'section': 'seo', 'after': 'canonical_rules', 'type': 'multiselect',
     'label': 'Robots Meta Etiketi Kuralları', 'en': 'Robots Meta Tag Rules',
     'agents': [A_TSEO, A_DEV, A_SEO],
     'explanation': "Sayfaların arama motorlarına dizine eklenme ve önizleme talimatının (<meta name=\"robots\"> etiketi ya da X-Robots-Tag "
                    "başlığı) nasıl verileceği. Yanlış bırakılan tek bir noindex bütün siteyi aramadan düşürebilir; önizleme ayarları "
                    "ise arama sonucunda ve Discover'da görselin ve metnin ne kadar gösterileceğini belirler.",
     'scenario': "Herkese açık sayfası olan her projede; özellikle CMS'li, test ortamı olan ya da süreli içerik (etkinlik, ilan, "
                 "kampanya) yayımlayan sitelerde.",
     'example': "Blog yazısında <meta name=\"robots\" content=\"max-image-preview:large, max-snippet:-1\">; sepet sayfasında "
                "<meta name=\"robots\" content=\"noindex\">; katalog.pdf yanıtında X-Robots-Tag: noindex.",
     'rule': "Robots meta etiketi ve X-Robots-Tag şu kurallarla kullanılır: {labels}. index ve follow varsayılandır, ayrıca yazılmaz; "
             "dizine kapatılacak sayfalar Dizine Kapatılacak Sayfa Türleri kararındadır; noindex'li sayfa site haritasına, canonical "
             "hedefine ve hreflang'e girmez (Site Haritası, Canonical ve hreflang kararları).",
     'recommend': {'field': 'seo_level', 'map': {'Advanced': ALL, 'Standard': CORE, 'Basic': BASIC}},
     'options': [
         o('default_preview', 'Varsayılan önizleme: büyük görsel, sınırsız snippet', "Dizine açık sayfalarda yalnız önizleme ayarları "
           "yazılır: max-image-preview:large, max-snippet:-1, max-video-preview:-1.",
           "Görselli içerik, blog, haber ve ürün sayfaları; Google Discover'da görünmek isteyen siteler.",
           "<meta name=\"robots\" content=\"max-image-preview:large, max-snippet:-1, max-video-preview:-1\">",
           "Dizine açık herkese açık sayfalarda robots meta etiketi yalnız önizleme ayarlarını taşır: max-image-preview:large "
           "(Discover'da büyük görsel önizlemesi bu ayarla etkinleşir), max-snippet:-1 ve max-video-preview:-1; \"index, follow\" "
           "yazılmaz (varsayılandır, etkisi yoktur). Sayfada noindex, nosnippet ya da max-snippet sınırı yalnız bilinçli bir kararla "
           "konur (yapay zekâ özelliklerindeki gösterimi de kısıtlar)."),
         o('meta_vs_header', "HTML'de meta etiket, dosyalarda X-Robots-Tag", "HTML sayfalarda <meta name=\"robots\">, PDF, görsel ve video "
           "gibi dosyalarda sunucunun X-Robots-Tag başlığı kullanılır; aynı adreste ikisi çelişmez.",
           "İndirilebilir dosya (PDF, katalog, fiyat listesi) ya da panel / API yanıtı olan siteler.",
           "fiyat-listesi.pdf yanıtında X-Robots-Tag: noindex; HTML sayfada aynı kural meta etiketle.",
           "HTML sayfalarda kurallar <meta name=\"robots\"> ile, HTML olmayan dosyalarda (PDF, görsel, video) ve panel / API yanıtlarında "
           "X-Robots-Tag başlığıyla verilir. Bir adreste ikisi birlikte varsa aynı kuralı taşır; çelişirse daha kısıtlayıcı olan "
           "uygulanacağı için çelişki hata sayılır. Yalnız belirli bir arama motoruna kural gerekiyorsa name=\"googlebot\" gibi ayrı etiket kullanılır."),
         o('first_html', "noindex ilk HTML'de, JavaScript değiştirmez", "Robots kuralları sunucunun ilk HTML yanıtında bulunur; istemci tarafı "
           "JavaScript noindex eklemez ya da kaldırmaz.",
           "Tek sayfa uygulaması (SPA), React / Vue ya da istemci tarafında oluşturulan sayfaları olan siteler.",
           "Ürün API'den bulunamayınca sunucu 404 döner; sayfa “önce noindex, yüklenince index” biçiminde kurulmaz.",
           "Robots meta etiketi sunucu tarafında, ilk HTML yanıtında üretilir. Dizine eklenmesi istenen sayfanın ilk HTML'inde noindex "
           "bulunmaz — Google noindex'i görünce oluşturmayı atlayabilir, JavaScript ile sonradan kaldırmak çalışmayabilir. Bulunamayan "
           "içerik için 404 / 410 durum kodu döner."),
         o('not_with_robots_txt', 'noindex sayfası robots.txt ile engellenmez', "Dizinden çıkarılacak sayfa robots.txt ile taramaya kapatılmaz; "
           "kapatılırsa Google noindex'i göremez ve sayfa başka sitelerden gelen bağlantılarla aramada kalabilir.",
           "Arama sonuçlarından kaldırılması gereken sayfaları olan her site.",
           "/sepet/ sayfası noindex; robots.txt'de Disallow: /sepet/ satırı yok.",
           "noindex verilen adresler robots.txt ile engellenmez ve tarayıcıya açık kalır; robots.txt'de noindex yazılmaz (desteklenmez). "
           "Gizli kalması gereken içerik noindex'e değil kimlik doğrulamaya dayanır (robots.txt Standardı kararıyla uyumlu)."),
         o('cms_field', "CMS'te sayfa bazında noindex: yetkiyle ve kayıtlı", "İçerik panelinde sayfa bazında “Arama motorlarından gizle” seçeneği "
           "vardır; yalnız SEO yetkili rol değiştirebilir, değişiklik kayda geçer ve yayında uyarı verir.",
           "İçerik yönetim paneli (CMS) olan ve birden çok editörün çalıştığı siteler.",
           "Editör noindex kutusunu işaretleyince yayın ekranında “Bu sayfa aramada görünmeyecek” uyarısı çıkıyor.",
           "CMS'te sayfa bazında noindex (ve isteğe bağlı nofollow) alanı bulunur; varsayılanı kapalıdır, yalnız SEO yetkili rol "
           "değiştirebilir, değişiklik kim / ne zaman bilgisiyle kayda geçer ve yayın ekranında açık uyarı gösterilir. Ana sayfada, "
           "hizmet ve ürün sayfalarında noindex açılırsa yayın ikinci onay ister."),
         o('expiring', 'Süreli sayfalarda unavailable_after ya da noindex', "Bitiş tarihi belli olan etkinlik, ilan ve kampanya sayfaları "
           "tarih geçince aramadan kalkacak biçimde işaretlenir.",
           "Etkinlik, kampanya, ilan ya da başvuru dönemi olan siteler.",
           "Etkinlik sayfasında <meta name=\"robots\" content=\"unavailable_after: 2026-12-20\">.",
           "Bitiş tarihi olan sayfalarda robots meta etiketine unavailable_after: [ISO 8601 tarih] yazılır ya da süre dolunca sayfa noindex "
           "yapılır, kalıcı olarak kaldırılıyorsa 410 / ilgili sayfaya 301 verilir; bitiş tarihi sayfanın kaydındaki tarihten otomatik "
           "üretilir. İlan ve sertifika sayfalarında ilgili karardaki yayından kalkış kuralı esastır."),
         o('nosnippet_parts', 'Sayfa bölümlerinde data-nosnippet', "Arama sonucu önizlemesinde görünmemesi gereken bölümler (çerez metni, "
           "yasal uyarı, fiyat notu) data-nosnippet ile işaretlenir; sayfanın tamamı kısıtlanmaz.",
           "Önizlemede yanlış ya da eskiyebilecek metin çıkan sayfalar (fiyat, stok, kampanya süresi).",
           "<div data-nosnippet>Kampanya 31 Aralık'a kadar geçerlidir.</div>",
           "Önizlemeye girmemesi gereken metin bölümleri yalnız span, div ya da section öğesinde data-nosnippet ile işaretlenir; öznitelik "
           "öğe sayfaya ilk eklenirken yazılır, JavaScript ile sonradan eklenip kaldırılmaz. Sayfanın tamamına nosnippet verilmez "
           "(arama ve yapay zekâ özelliklerindeki görünümü kaldırır)."),
         o('staging_live', 'Test ortamında noindex, canlıda kontrol', "Test / hazırlık ortamı X-Robots-Tag: noindex ve parola ile kapalıdır; "
           "canlıya çıkışta bu ayarın canlı siteye taşınmadığı kontrol edilir.",
           "Test (staging) ortamı olan her proje.",
           "test.ornek.com bütün yanıtlarda X-Robots-Tag: noindex taşıyor; canlıya çıkış listesinde “canlıda noindex yok” maddesi var.",
           "Test ve hazırlık ortamları ortam değişkenine bağlı olarak bütün yanıtlarda X-Robots-Tag: noindex taşır ve parola / IP "
           "kısıtıyla korunur; canlı ortamda bu başlık yoktur. Canlıya çıkış kontrol listesinde ana sayfa ve örnek sayfa türlerinde "
           "noindex olmadığı doğrulanır (Ortak Bilgiler › Test Adresi kuralıyla birlikte)."),
         o('auto_check', 'Yayın öncesi otomatik robots denetimi', "Testlerde ve yayından önce sayfa türlerinin robots kuralları otomatik "
           "denetlenir; Search Console'da noindex'li sayfalar izlenir.",
           "CI / CD hattı, yayın öncesi kalite kapısı ya da Search Console erişimi olan projeler.",
           "Pull request testinde “hizmet sayfasında noindex” hatası çıktı ve yayın durdu.",
           "Otomatik testlerde her sayfa türü için beklenen robots kuralı denetlenir: dizine açık şablonlarda noindex / nosnippet yok, "
           "Dizine Kapatılacak Sayfa Türleri'ndekilerde noindex var, meta etiket ile X-Robots-Tag çelişmiyor. Dizine açık sayfada noindex "
           "yayını engeller. Yayından sonra Search Console Sayfa Dizine Ekleme raporundaki “noindex etiketiyle hariç tutuldu” listesi ayda "
           "bir incelenir."),
         o('none', 'Ayrı robots meta kuralı uygulanmayacak', "Robots meta etiketi için ayrı kural konmaz; yalnız diğer kararlarda geçen "
           "noindex kuralları geçerlidir.",
           "Tek sayfalık geçici kampanya ya da aramada görünmeyecek, yalnız panelden oluşan projeler.", "Sayfalarda robots meta etiketi yok.",
           "Robots meta etiketi için ek kural uygulanmaz; diğer kararlardaki noindex kuralları dışında etiket kullanılmaz.", exclusive=True),
     ]},
    {'id': 'noindex_page_types', 'section': 'seo', 'after': 'robots_meta_rules', 'type': 'multiselect',
     'label': 'Dizine Kapatılacak Sayfa Türleri', 'en': 'Page Types Kept Out of the Index (noindex)',
     'agents': [A_TSEO, A_DEV],
     'explanation': "Arama sonuçlarında görünmesi ziyaretçiye yarar sağlamayan ya da kişisel bilgi barındıran sayfa türlerinin listesi. "
                    "Bu sayfalar noindex alır, site haritasına girmez; yine de taranabilir kalır ki noindex okunabilsin.",
     'scenario': "Sepet, hesap, site içi arama, teşekkür sayfası gibi işlem sayfaları olan her site.",
     'example': "/arama/?q=… , /sepet/, /hesabim/ ve /tesekkurler/ sayfalarında <meta name=\"robots\" content=\"noindex\">.",
     'rule': "Şu sayfa türleri dizine kapatılır (noindex, site haritası dışında, robots.txt ile engellenmeden): {labels}.",
     'recommend': [
         {'field': 'modules_extra', 'map': {'ecommerce': ['cart_checkout', 'account', 'internal_search', 'thank_you'],
                                            'marketplace': ['cart_checkout', 'account', 'internal_search', 'thank_you'],
                                            'booking': ['account', 'thank_you'], 'lms': ['account'], 'community': ['account', 'user_thin'],
                                            'forum': ['user_thin', 'internal_search'], 'listings': ['internal_search', 'account'],
                                            'portal': ['account'], 'subscription': ['account', 'cart_checkout']}},
         {'field': 'member_mode', 'map': {'Open': ['account', 'auth'], 'Approval': ['account', 'auth'], 'Invite': ['account', 'auth']}},
     ],
     'options': [
         o('internal_search', 'Site içi arama sonuçları', "Ziyaretçinin site içinde yaptığı aramanın sonuç sayfaları (/arama/?q=…).",
           "Site içi arama kutusu olan bütün siteler.", "/arama/?q=web+tasarim sayfası noindex.",
           "Site içi arama sonuç sayfaları noindex, follow olur; sabit, içerikli kategori ya da tanıtım sayfası olarak tasarlanmış "
           "sayfalar arama sonucu sayılmaz (Tanıtım Sayfaları kararı)."),
         o('cart_checkout', 'Sepet ve ödeme adımları', "Sepet, ödeme, sipariş özeti ve ödeme sonucu sayfaları.",
           "E-ticaret, pazar yeri ve abonelik satışı olan siteler.", "/sepet/ ve /odeme/ noindex.",
           "Sepet, ödeme adımları, sipariş özeti ve ödeme sonucu sayfaları noindex alır ve önbelleğe alınmaz."),
         o('account', 'Hesap ve panel sayfaları', "Giriş yapmış kullanıcının hesabı, siparişleri, ayarları ve paneller.",
           "Üyelik ya da paneli olan siteler.", "/hesabim/siparisler/ noindex; panel yanıtlarında X-Robots-Tag: noindex.",
           "Hesap, sipariş geçmişi, ayarlar ve panel sayfaları noindex (panellerde X-Robots-Tag) alır; erişim kimlik doğrulamayla "
           "korunur, noindex güvenlik önlemi sayılmaz."),
         o('auth', 'Giriş, kayıt ve parola sıfırlama', "Giriş, kayıt, parola sıfırlama, e-posta doğrulama ve davet kabul sayfaları.",
           "Üyelik olan siteler.", "/giris/ ve /parola-sifirla/ noindex.",
           "Giriş, kayıt, parola sıfırlama, doğrulama ve davet sayfaları noindex alır; belirteç (token) içeren adresler ayrıca "
           "Referrer-Policy ile korunur ve site haritasına girmez."),
         o('thank_you', 'Teşekkür ve onay sayfaları', "Form, sipariş, randevu ve bülten kaydından sonra açılan teşekkür sayfaları.",
           "Formu, randevusu ya da bülten kaydı olan siteler.", "/tesekkurler/ noindex; dönüşüm ölçümü etkilenmiyor.",
           "Form, sipariş, randevu ve abonelik sonrası teşekkür / onay sayfaları noindex alır (aramadan doğrudan girilen teşekkür "
           "sayfası dönüşüm ölçümünü de bozar)."),
         o('filters', 'Filtre ve sıralama sonuçları', "Filtre ve sıralama parametreli liste adresleri.",
           "Ürün, ilan ya da içerik listesinde filtre olan siteler.", "/urunler/?renk=mavi&sirala=fiyat noindex, follow.",
           "Filtre ve sıralama parametreli adreslerin hangilerinin dizine kapalı olacağı Filtre Parametreleri ve İndekse Açık Filtre "
           "Yolları kararlarına göre uygulanır; dizine açık filtre yolları dışındakiler noindex, follow alır."),
         o('thin_taxonomy', 'Az içerikli etiket ve arşiv sayfaları', "Tek içerikli etiket, yazar, tarih arşivi ve boş kategori sayfaları.",
           "Blog, haber ya da çok etiketli içerik siteleri.", "Tek yazısı olan /etiket/kampanya/ sayfası noindex.",
           "İçerik sayısı belirlenen eşiğin altındaki (ör. 3) etiket, yazar ve tarih arşivi sayfaları ve boş kategoriler noindex alır; "
           "eşik aşılınca otomatik olarak dizine açılır (İçerik Modeli ve URL Kuralları ile uyumlu)."),
         o('user_thin', 'İçeriksiz kullanıcı profilleri', "İçerik üretmemiş üye profili ve boş topluluk sayfaları.",
           "Topluluk, forum ya da herkese açık profili olan siteler.", "Hiç gönderisi olmayan üyenin profili noindex.",
           "İçeriği olmayan ya da yalnız ad / avatar gösteren kullanıcı profilleri noindex alır; kullanıcı profilini gizlemeyi seçtiyse "
           "profil herkese kapalıdır."),
         o('print_preview', 'Yazdırma, önizleme ve teknik sürümler', "Yazdırma sürümü, CMS önizlemesi, gömme (embed) ve teknik test sayfaları.",
           "CMS'li ya da gömme sayfası sunan siteler.", "?print=1 sürümü canonical ile asıl sayfayı gösteriyor; önizleme noindex.",
           "CMS önizlemeleri, gömme ve teknik test sayfaları noindex alır; yazdırma sürümü gibi asıl sayfanın kopyası olan adresler "
           "noindex yerine canonical ile asıl sayfaya bağlanır (Canonical Kuralları)."),
         o('campaign', 'Reklam açılış ve geçici kampanya sayfaları', "Yalnız reklam trafiği için hazırlanmış açılış ve kısa süreli kampanya sayfaları.",
           "Reklam için ayrı açılış sayfası kullanan siteler.", "/lp/kis-kampanyasi/ noindex; kampanya bitince 301.",
           "Yalnız reklam trafiğine yönelik açılış sayfaları ve geçici kampanya sayfaları noindex alır (Reklam Ortak Kuralları › "
           "Açılış Sayfası ile uyumlu); kampanya bitince ilgili kalıcı sayfaya 301 verilir."),
         o('legal_low', 'Düşük değerli yasal ve teknik sayfalar', "Çerez tercih merkezi, sürüm arşivi gibi aramadan girilmesi beklenmeyen sayfalar.",
           "Yasal metinlerin eski sürümlerini arşivleyen siteler.", "/yasal/kvkk/surum-3/ noindex; güncel KVKK metni dizine açık.",
           "Yasal metinlerin eski sürümleri, çerez tercih merkezi ve benzeri teknik sayfalar noindex alır; güncel aydınlatma metni, "
           "gizlilik politikası ve iletişim sayfası dizine açık kalır."),
         o('none', 'Dizine kapatılacak ayrı sayfa türü yok', "Bu listede sayfa türü seçilmez; yalnız diğer kararlarda geçen noindex kuralları uygulanır.",
           "Sepet, hesap, arama ya da form sayfası olmayan tanıtım siteleri.", "Beş sayfalık tanıtım sitesinin bütün sayfaları dizine açık.",
           "Ayrıca dizine kapatılacak sayfa türü yoktur; diğer kararlardaki noindex kuralları geçerlidir.", exclusive=True),
     ]},
]

GUIDE_ADD = {'seo': [
    {'title': 'Google Search Central – Robots meta tag, data-nosnippet, and X-Robots-Tag specifications',
     'url': 'https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag',
     'note': 'Geçerli robots kuralları (noindex, nosnippet, max-snippet, max-image-preview, unavailable_after), X-Robots-Tag ve data-nosnippet.'},
    {'title': 'Google Search Central – Block Search indexing with noindex', 'url': 'https://developers.google.com/search/docs/crawling-indexing/block-indexing',
     'note': 'noindex nasıl uygulanır; robots.txt ile engellenen sayfada noindex\'in görülmemesi, URL Denetimi ile doğrulama.'},
]}

PART = {'fields_into': FIELDS_INTO, 'guide_add': GUIDE_ADD}
