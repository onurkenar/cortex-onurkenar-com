"""Paylaşım önizlemesi — Open Graph ve X kartları (2026-12-03, kullanıcı isteği: "cortex te seo alanında open graph ile ilgili
alanlar var mı" → ayrı karar yok, yalnız dağınık söz ediliyor → "evet hepsini yap").

- Yeni karar og_rules "Paylaşım Önizlemesi (Open Graph ve X Kartları)" (SEO / Semantik, Dizine Kapatılacak Sayfa Türleri'nden sonra).
- Yeni Ortak Bilgiler alanı oc_share_image "Varsayılan Paylaşım Görseli" (Kimlik & Kurum bölümünün sonunda — var olan 1.1 numaraları kaymasın diye; tip url).
- v26-p1.js (O15_CORE): varsayılan görsel seçili ama adres boş, Kimlik Teslim Dosyaları / Kreatif Tasarım'da paylaşım görseli
  üretiliyor ama paylaşım kuralı yok, Cloudflare bot koruması seçili ama önizleme botlarına erişim seçeneği yok.

Doğrulanan (2026-12-03): ogp.me — dört zorunlu özellik og:title, og:type, og:image, og:url; og:locale language_TERRITORY biçiminde
(varsayılan en_US), og:locale:alternate; og:image:alt (og:image varsa yazılmalı), og:image:width / height; og:type değerleri
article (article:published_time, modified_time, author), profile, website …; Facebook "Images in Link Shares" — en az 200×200,
en çok 8 MB, yüksek çözünürlük için en az 1200×630, geniş önizleme için en az 600×315, 1,91:1'e yakın oran; Facebook "A Guide to
Sharing for Webmasters" — og:image:type yalnız image/jpeg, image/gif, image/png; og:image:width / height ilk paylaşımda görselin
hemen yüklenmesini sağlar; Sharing Debugger sayfayı yeniden tarar; Facebook web tarayıcıları — facebookexternalhit paylaşım
önizlemesi için sayfayı çeker; LinkedIn "Make your website shareable on LinkedIn" (a521928) — og:title, og:image, og:description,
og:url; görsel en çok 5 MB, en az 1200×627, önerilen oran 1,91:1; LinkedIn Post Inspector (linkedin.com/post-inspector).
X'in kart belgeleri 2026-12-03'te X'in geliştirici sitesinde yok (docs.x.com site haritasında kart sayfası yok; developer.x.com /
developer.twitter.com kart adresleri ana sayfaya yönleniyor). Kullanıcı kararıyla ("kaynak notuyla ekle") görsel sınırları kaldırılan
"Summary Card with Large Image" sayfasının arama motorunda saklı metninden, kaynağı belirtilerek yazıldı: 2:1, en az 300×157, en çok
4096×4096, 5 MB, JPG / PNG / WEBP / GIF, SVG yok, hareketli GIF'te ilk kare; yayından önce gerçek paylaşımla denetim.
"""
A = ['poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani',
     'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi',
     'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru']
A_LOGO = ['poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/uygulama-gelistirme-uzmani']


def o(v, l, ex, sc, eg, rd, **kw):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg, 'ruleDetail': rd}
    x.update(kw)
    return x


OPTS = [
    o('tags', 'Temel etiket seti', "Her herkese açık sayfada Open Graph'ın dört zorunlu etiketi (og:title, og:type, og:image, og:url) ve "
      "og:description, og:site_name, og:locale, og:image:alt, görsel ölçüleri bulunur.",
      "Herkese açık sayfası olan her site.",
      "<meta property=\"og:title\" content=\"İmplant Tedavisi\"> · og:url = kanonik adres · og:locale = tr_TR",
      "Herkese açık her sayfa <head> bölümünde og:title, og:type, og:image ve og:url (Open Graph'ın dört zorunlu özelliği) ile "
      "og:description, og:site_name (marka adı), og:locale (ör. tr_TR), og:image:alt (görselin ne gösterdiği), og:image:width ve "
      "og:image:height taşır; og:url kanonik adresle aynıdır (Kanonik Adres Kuralları); başlık ve açıklama sayfanın konusunu anlatır, "
      "her sayfada aynı metin kullanılmaz."),
    o('types', "Sayfa türüne göre og:type", "Ana sayfa ve liste sayfaları “website”, blog / haber yazıları “article” (yayın ve güncelleme "
      "tarihi, yazar), kişi ve satıcı profilleri “profile” olarak işaretlenir.",
      "Blogu, haberi ya da profil sayfaları olan siteler.",
      "Blog yazısında og:type article, article:published_time 2026-12-03T09:00:00+03:00, article:author yazar sayfası.",
      "og:type sayfa türüne göre verilir: ana sayfa, kategori, ürün, hizmet ve ilan sayfalarında website; blog ve haber yazılarında "
      "article ile article:published_time, article:modified_time (ISO 8601, saat dilimiyle) ve article:author; kişi ve satıcı profillerinde "
      "profile. Ürün fiyatı ve stok gibi ticari bilgiler Open Graph'a değil yapısal veriye (Product) yazılır."),
    o('image', 'Paylaşım görseli kuralları', "Görsel 1200×630 piksel (1,91:1), JPG ya da PNG, 5 MB'tan küçük, mutlak https adresli olur; "
      "önemli öğeler ortada kalır, metin az tutulur.",
      "Sosyal medya ve mesajlaşma uygulamalarında paylaşılan her site.",
      "https://ornekfirma.com/og/implant.jpg — 1200×630, 180 KB; logo ve başlık ortada, kenarlarda kırpılabilecek boşluk.",
      "og:image 1200×630 piksel (1,91:1 oran; en az 600×315), JPG ya da PNG (Facebook og:image:type olarak yalnız image/jpeg, image/png, "
      "image/gif kabul eder), 5 MB'tan küçük (LinkedIn sınırı; Facebook 8 MB) olur; adres mutlak ve https'tir, giriş ya da çerez "
      "gerektirmez; önemli öğeler platformların farklı kırpmalarına karşı ortada tutulur, görselde az metin bulunur; görselin ne gösterdiği "
      "og:image:alt ile yazılır."),
    o('default_image', 'Varsayılan paylaşım görseli', "Sayfaya özel görsel yoksa Ortak Bilgiler › Varsayılan Paylaşım Görseli kullanılır; "
      "logo tek başına paylaşım görseli olarak kullanılmaz.",
      "Her site; özellikle görseli olmayan yasal metin, iletişim ve liste sayfaları için.",
      "İletişim sayfası paylaşılınca marka renkli 1200×630 varsayılan görsel çıkar, kare logo kırpılmış hâlde görünmez.",
      "Sayfaya özel paylaşım görseli olmayan bütün sayfalarda og:image ve twitter:image Ortak Bilgiler › Varsayılan Paylaşım Görseli "
      "adresindeki 1200×630 görseldir; kare logo tek başına paylaşım görseli olarak kullanılmaz (platformlar kırpar)."),
    o('cms_fields', 'Panel alanları ve geri düşme', "Yönetim panelinde paylaşım başlığı, açıklaması ve görseli için ayrı alanlar olur; "
      "boşsa SEO başlığı, meta açıklama ve kapak görseli kullanılır.",
      "İçeriği yönetim panelinden girilen her site.",
      "Editör paylaşım başlığını boş bırakır; og:title olarak SEO başlığı yazılır, görsel olarak yazının kapak görseli kullanılır.",
      "Yönetim panelinde her içerik için paylaşım başlığı, paylaşım açıklaması ve paylaşım görseli alanları olur (SEO yetkili rol "
      "düzenler); boş alan sırayla geri düşer: başlık → SEO başlığı → H1; açıklama → meta açıklama → özet; görsel → kapak / ürün / ilan "
      "görseli → varsayılan paylaşım görseli. Panelde paylaşım önizlemesi (Facebook / LinkedIn / X görünümü) gösterilir."),
    o('auto_image', 'Şablondan otomatik görsel', "Sayfa başlığı ve marka öğeleriyle paylaşım görseli şablondan otomatik üretilir; her "
      "içerik için elle tasarım gerekmez.",
      "Çok sayıda blog, ürün, ilan ya da etkinlik sayfası olan siteler.",
      "Yeni blog yazısı yayımlanınca başlığı ve marka rengini taşıyan 1200×630 görsel kendiliğinden üretilir.",
      "Sayfaya özel görsel yüklenmemiş blog, ilan, etkinlik ve ürün sayfaları için paylaşım görseli şablondan (Kreatif Tasarım › Web ve "
      "Paylaşım Görselleri kuralları; marka renkleri ve yazı tipleri) sunucuda otomatik üretilir ve önbelleğe alınır; başlık değişince "
      "görsel yeni adresle yeniden üretilir; görselde kişisel veri (ilan verenin adı, telefonu) yer almaz."),
    o('twitter', 'X (Twitter) kartı', "X için twitter:card etiketi büyük görselli kart olarak yazılır; X hesabı varsa twitter:site eklenir.",
      "X'te paylaşılan ya da X hesabı olan markalar.",
      "<meta name=\"twitter:card\" content=\"summary_large_image\"> · twitter:site = @ornekfirma",
      "Her herkese açık sayfada twitter:card = summary_large_image yazılır; Ortak Bilgiler › Sosyal Hesap Adresleri'nde X hesabı varsa "
      "twitter:site olarak eklenir; başlık, açıklama ve görsel Open Graph etiketlerindekiyle aynıdır (ayrı twitter:title / description "
      "yalnız farklı metin gerekiyorsa). Görsel sınırları (X'in Aralık 2026'da geliştirici sitesinden kaldırdığı kart belgesinde yazan): 2:1 oran, en az 300×157, en çok 4096×4096 piksel, 5 MB'tan küçük, JPG / PNG / WEBP / GIF (SVG desteklenmez, hareketli GIF'in yalnız ilk karesi kullanılır); 1200×630 JPG ya da PNG paylaşım görseli bu sınırlara uyar (X 2:1'e kırpabilir, önemli öğeler ortada). Belge artık yayımlanmadığı için yayından önce gerçek bir X paylaşımıyla önizleme denetlenir."),
    o('i18n', 'Dil sürümleri', "Her dil sürümü kendi dilindeki başlık, açıklama ve og:locale değeriyle paylaşılır; diğer diller "
      "og:locale:alternate ile belirtilir.",
      "Birden çok dilde yayın yapan siteler.",
      "İngilizce sayfada og:locale en_GB, og:locale:alternate tr_TR; başlık ve görsel İngilizce.",
      "Her dil sürümünde og:title, og:description ve görseldeki metin o dildedir; og:locale dil sürümünün kodudur (hreflang Kodları "
      "tablosundaki kod alt çizgiyle: en-GB → en_GB; yalnız dil kodu varsa yaygın bölgeyle, ör. tr → tr_TR) ve diğer diller "
      "og:locale:alternate ile listelenir; og:url o dil sürümünün kanonik adresidir.",
      showIfAny=[[{'field': 'locales', 'in': ['Multi Language', 'Locale Ready']}]]),
    o('bots', 'Önizleme botlarına erişim', "Facebook, LinkedIn, X ve WhatsApp gibi uygulamaların önizleme botları sayfaya ve görsele "
      "ulaşabilir; etiketler ilk HTML'de bulunur, güvenlik duvarı ya da çerez bandı onları engellemez.",
      "Her site; özellikle CDN, WAF, bot koruması ya da JavaScript ile çizilen sayfaları olanlar.",
      "Bot koruması paylaşım botlarını sorgu sınaması sayfasına yönlendirdiği için önizleme boş çıkıyordu; botlara izin verilince düzeldi.",
      "Open Graph ve X etiketleri sunucunun ilk HTML yanıtında bulunur (istemci tarafı JavaScript ile eklenmez); paylaşım önizlemesi "
      "botları (ör. Facebook'un facebookexternalhit'i, LinkedIn, X, WhatsApp) güvenlik duvarı, bot koruması, sorgu sınaması, çerez bandı "
      "ya da giriş ekranı nedeniyle engellenmez; og:image adresi bu botlara 200 ile döner. Bot korumasında bu botlar doğrulanmış bot "
      "olarak izinli tutulur."),
    o('refresh', 'Önbellek yenileme ve test', "Yayından önce önizleme Facebook Sharing Debugger ve LinkedIn Post Inspector ile denetlenir; "
      "görsel değişince yeni dosya adı kullanılır, platform önbelleği yenilenir.",
      "Yeni yayına çıkan ya da paylaşım görselini sık değiştiren siteler.",
      "Kampanya görseli değişince dosya adı kampanya-v2.jpg yapılır ve Sharing Debugger'da “yeniden tara” ile önizleme güncellenir.",
      "Her sayfa şablonunun örnek sayfası yayından önce Facebook Sharing Debugger ve LinkedIn Post Inspector ile denetlenir (eksik etiket, "
      "görsel ölçüsü, yönlendirme); otomatik testte her şablonda dört zorunlu Open Graph etiketi ve twitter:card aranır; görsel değişince "
      "yeni dosya adı (ya da sürüm parametresi) kullanılır ve önemli sayfalar bu araçlarla yeniden taranır."),
    o('none', 'Ayrı paylaşım önizlemesi kuralı uygulanmayacak', "Open Graph ve X etiketleri için ayrı kural yazılmaz; platformlar sayfa "
      "başlığı ve rastgele bir görselle önizleme oluşturur.",
      "Paylaşılması beklenmeyen, girişle çalışan iç sistemler.",
      "İç sistem bağlantısı paylaşılınca yalnız sayfa başlığı görünür.",
      "Paylaşım önizlemesi için ayrı kural uygulanmaz; yalnız giriş gerektiren iç sistem sayfalarında kabul edilir.", exclusive=True),
]

ALL = ['tags', 'types', 'image', 'default_image', 'cms_fields', 'auto_image', 'twitter', 'bots', 'refresh']
STD = ['tags', 'types', 'image', 'default_image', 'cms_fields', 'twitter', 'bots']
BASIC = ['tags', 'image', 'default_image']

FIELDS_INTO = [
    {'id': 'og_rules', 'section': 'seo', 'after': 'noindex_page_types', 'type': 'multiselect',
     'label': 'Paylaşım Önizlemesi (Open Graph ve X Kartları)', 'en': 'Social Share Preview (Open Graph & X Cards)',
     'agents': A,
     'explanation': "Bir sayfa sosyal medyada ya da mesajlaşma uygulamasında paylaşıldığında görünen başlık, açıklama ve görselin "
                    "(Open Graph ve X kartı etiketleri) nasıl üretileceği. Arama sıralamasını doğrudan etkilemez ama tıklanmayı ve marka "
                    "görünümünü belirler; yanlış ya da boş önizleme paylaşılan bağlantının değerini düşürür.",
     'scenario': "Sosyal medyada, WhatsApp'ta ya da e-postada bağlantısı paylaşılan her site.",
     'example': "Blog yazısı LinkedIn'de paylaşılınca yazının başlığı, özeti ve 1200×630 kapak görseli çıkar; görseli olmayan iletişim "
                "sayfasında marka renkli varsayılan görsel kullanılır.",
     'rule': "Paylaşım önizlemesi (Open Graph ve X kartları) şu kurallarla üretilir: {labels}. Etiketler yalnız herkese açık sayfalarda "
             "bulunur; giriş gerektiren panel ve hesap sayfalarına eklenmez.",
     'recommend': [
         {'field': 'seo_level', 'map': {'Advanced': ALL, 'Standard': STD, 'Basic': BASIC}},
         {'field': 'locales', 'map': {'Multi Language': ['i18n'], 'Locale Ready': ['i18n']}},
         {'field': 'brand_deliverables', 'map': {'Social': ['image', 'default_image']}},
         {'field': 'project_type', 'map': {'Blog': ['types', 'auto_image'], 'News Media': ['types', 'auto_image'], 'Classifieds': ['auto_image'],
                                           'E-commerce': ['auto_image'], 'Marketplace': ['auto_image'], 'Intranet': ['none']}},
     ],
     'options': OPTS},
    {'id': 'oc_share_image', 'section': 'oc_identity', 'after': 'oc_tax_ids', 'type': 'url',
     'label': 'Varsayılan Paylaşım Görseli', 'en': 'Default Share Image',
     'agents': A_LOGO + ['poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani'],
     'placeholder': 'Örn. https://www.ornekfirma.com/og/varsayilan.jpg',
     'explanation': "Sayfaya özel paylaşım görseli olmayan sayfalarda sosyal medya ve mesajlaşma önizlemesinde görünen görselin herkese "
                    "açık, kalıcı adresi: 1200×630 piksel (1,91:1), JPG ya da PNG, 5 MB'tan küçük; marka renkleri ve logo içerir, kare logo "
                    "tek başına kullanılmaz.",
     'scenario': "Herkese açık sayfası olan her site; paylaşım önizlemesi kuralında varsayılan görsel seçildiyse zorunlu.",
     'example': "https://www.ornekfirma.com/og/varsayilan.jpg — lacivert zemin, ortada logo ve slogan, 1200×630.",
     'rule': "Varsayılan paylaşım görseli: {value}. Sayfaya özel paylaşım görseli olmayan bütün herkese açık sayfalarda og:image ve "
             "twitter:image bu dosyadır (1200×630, JPG ya da PNG, 5 MB'tan küçük, mutlak https adres)."},
]

GUIDE_ADD = {'seo': [
    {'title': 'The Open Graph protocol', 'url': 'https://ogp.me/',
     'note': 'Dört zorunlu özellik (og:title, og:type, og:image, og:url), og:locale (language_TERRITORY), og:image:alt, og:type değerleri.'},
    {'title': 'Facebook — Paylaşım görselleri', 'url': 'https://developers.facebook.com/docs/sharing/webmasters/images/',
     'note': 'En az 1200×630 önerilir, en az 600×315, en çok 8 MB, 1,91:1 oran.'},
    {'title': 'Facebook — Web yöneticileri için paylaşım rehberi', 'url': 'https://developers.facebook.com/docs/sharing/webmasters/',
     'note': 'Etiketler, og:image:type (jpeg / png / gif), og:image:width / height, Sharing Debugger ile yeniden tarama.'},
    {'title': 'LinkedIn — Sitenizi LinkedIn\'de paylaşılabilir yapın', 'url': 'https://www.linkedin.com/help/linkedin/answer/a521928',
     'note': 'og:title, og:image, og:description, og:url; görsel en çok 5 MB, en az 1200×627, 1,91:1.'},
    {'title': 'LinkedIn Post Inspector', 'url': 'https://www.linkedin.com/post-inspector/',
     'note': 'Paylaşım önizlemesini denetler ve LinkedIn önbelleğini yeniler.'},
]}

PART = {'fields_into': FIELDS_INTO, 'guide_add': GUIDE_ADD}
