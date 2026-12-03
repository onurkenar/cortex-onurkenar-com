"""robots.txt Standardı geliştirmesi (2026-12-02, kullanıcı isteği: "cortex te seo alanında robot.txt ile ilgili alanlar var mı"
→ çelişkiler, tekrar, öneri eksikliği ve eksik maddeler listelendi → "evet hepsini yap").

field_set ile var olan robots_policy alanı değişir (kimlik, tip, kural kalıbı ve var olan sekiz seçeneğin değeri / etiketi aynı —
kayıtlı seçimler korunur):
- Çelişki düzeltmeleri (ruleDetail): BlockPrivate artık noindex ile dizin dışı tutulan sayfa türlerini Disallow listesine almaz
  (hangilerinin dışarıda kaldığını v26-p1.js kurala yazar); BlockParams engellenen adreste canonical / noindex okunamayacağını
  söyler, iç bağlantıları asıl sayfaya verir (Filtre Parametreleri "noindex, follow" ya da "yalnız canonical" iken v26-p1.js çelişki
  uyarısı verir); StagingBlock test ortamını asıl olarak parola / IP kısıtı ve X-Robots-Tag ile kapatır, Disallow: / ek önlemdir.
- Yapay zekâ seçenekleri 7. Yapay Zekâ › Yapay Zekâ Tarayıcıları kararlarıyla aynı olmalı (öneri + v26-p1.js uyarıları).
- Yedi yeni seçenek: bot grupları, CDN'in eklediği satırlar (yalnız Cloudflare kullanılıyorsa), her alan adında ayrı dosya,
  teknik biçim ve yanıt kodları, crawl-delay, ortama göre koddan üretim, değişiklik izleme.
- Öneriler: SEO Standardı, Ortam, Site Haritası, Filtre Parametreleri, Yapay Zekâ bot kararları, CDN / yayın / DNS sağlayıcısı
  Cloudflare, panel adres yaklaşımı, kurum alt alan adları.

Doğrulanan (2026-12-02): Google "How Google interprets the robots.txt specification" (son güncelleme 2026-12-02): kurallar yalnız
aynı host, protokol ve port için geçerli, alt alan adının robots.txt'si yalnız o alt alan adı için; 4xx (429 hariç) = tarama kısıtı
yok; 5xx ve 429'da ilk 12 saat tarama durur, 30 güne kadar son iyi sürüm kullanılır; önbellek genelde 24 saat; UTF-8 düz metin,
500 KiB sınırı, crawl-delay desteklenmez; bir bot için yalnız en belirli eşleşen grup geçerlidir, özel gruplar ile * birleştirilmez.
RFC 9309 (ayrıştırma sınırı en az 500 KiB). Cloudflare "robots.txt setting" (son güncelleme 2026-11-02): Bot Preference Sync açık ve
bir politika engelliyken yönetilen satırlar ve Content Signals Policy var olan robots.txt'nin başına eklenir.
"""
OLD = {'BlockPrivate': {'value': 'BlockPrivate',
                  'label': 'Yönetim paneli ve özel alanları kapat',
                  'explanation': 'Yönetim paneli, üye hesabı, sepet ve site içi arama sonuçları gibi arama sonuçlarında görünmesi anlamsız yollar '
                                 'taramaya kapatılır; tarama emeği önemli sayfalara kalır.',
                  'scenario': 'Yönetim paneli, üye alanı veya site içi araması olan hemen her site için.',
                  'example': '/panel/, /hesabim/ ve /arama ile başlayan adresler kapatılır; bu sayfalar yine de giriş ve yetkiyle korunur.',
                  'ruleDetail': '/admin, /panel, /hesap, sepet ve site içi arama sonuçları gibi tarama değeri olmayan yollar Disallow ile '
                                'kapatılacak; bu yollar ayrıca kimlik doğrulama ve yetkilendirmeyle korunacaktır (robots.txt bir kilit değildir).'},
 'BlockParams': {'value': 'BlockParams',
                 'label': 'Filtre ve sıralama parametreli adresleri kapat',
                 'explanation': 'Renk, beden, fiyat, sıralama gibi filtrelerin ürettiği çok sayıda adres varyasyonu taramaya kapatılır. Arama '
                                'motorunun aynı içeriğin kopyalarında vakit kaybetmesini önler.',
                 'scenario': 'Filtreli ürün veya ilan listeleri olan e-ticaret, emlak ve ilan siteleri için.',
                 'example': '/urunler?renk=mavi&siralama=fiyat gibi adresler kapatılır; asıl kategori sayfası /urunler/koltuk taramaya açık kalır.',
                 'ruleDetail': 'Filtre, sıralama ve oturum parametreli adres varyasyonları gerektiğinde Disallow ile kapatılacak; asıl sayfalar '
                               'canonical etiketiyle belirtilecektir.'},
 'AllowAssets': {'value': 'AllowAssets',
                 'label': 'CSS, JavaScript ve görselleri engelleme',
                 'explanation': 'Arama motorlarının sayfayı bir ziyaretçi gibi görebilmesi için tasarım dosyaları ve görseller taramaya açık '
                                'bırakılır. Bu dosyaları kapatmak sayfanın yanlış değerlendirilmesine yol açabilir.',
                 'scenario': 'Her proje için önerilir; özellikle eski bir siteden kalma robots.txt kuralları devralınıyorsa kontrol edilmelidir.',
                 'example': "Eski robots.txt'deki “Disallow: /assets/” satırı kaldırılır; arama motoru sayfayı tasarımıyla birlikte görür.",
                 'ruleDetail': 'Sayfanın doğru görüntülenmesi için gereken CSS, JavaScript ve görsel dosyaları engellenmeyecektir.'},
 'SitemapLine': {'value': 'SitemapLine',
                 'label': 'Site haritası adresini belirt',
                 'explanation': "robots.txt'nin sonuna site haritasının tam adresi yazılır; arama motorları site haritasını bu satırdan da bulur.",
                 'scenario': 'Site haritası olan her site için; özellikle arama konsolu hesapları henüz kurulmamışsa.',
                 'example': 'Dosyanın son satırı: “Sitemap: https://www.ornekfirma.com/sitemap.xml”.',
                 'ruleDetail': 'robots.txt içinde Sitemap: satırıyla site haritasının tam https adresi belirtilecektir.'},
 'AiSearchAllow': {'value': 'AiSearchAllow',
                   'label': 'Yapay zekâ arama tarayıcılarına izin ver',
                   'explanation': 'Yapay zekâ destekli arama ve yanıt araçlarının tarayıcılarının (ör. OAI-SearchBot, Claude-SearchBot, '
                                  'PerplexityBot) sayfaları okumasına izin verilir; sitenin yapay zekâ yanıtlarında kaynak gösterilme şansını '
                                  'destekler.',
                   'scenario': 'Yapay zekâ aramalarında görünmek ve kaynak olarak alıntılanmak isteyen siteler için.',
                   'example': "robots.txt'de arama amaçlı yapay zekâ tarayıcıları için açık izin kuralı bulunur; panel ve özel alanlar onlar için de "
                              'kapalı kalır.',
                   'ruleDetail': 'Yapay zekâ arama/alıntı tarayıcılarına (ör. OAI-SearchBot, Claude-SearchBot, PerplexityBot) izin verilecek; karar '
                                 'AI Arama (GEO / AIO) bölümündeki tercihlerle tutarlı olacaktır.'},
 'AiTrainBlock': {'value': 'AiTrainBlock',
                  'label': 'Yapay zekâ eğitim tarayıcılarını engelle',
                  'explanation': 'İçeriğin yapay zekâ modellerinin eğitiminde kullanılmasını istemeyen siteler için eğitim amaçlı tarayıcılar (ör. '
                                 'GPTBot, ClaudeBot, CCBot, Google-Extended) engellenir. Kurala uymayan tarayıcılara karşı teknik bir engel değil, '
                                 'bir beyandır.',
                  'scenario': 'Özgün içeriği ticari değer taşıyan yayıncılar, eğitim kurumları veya telif hassasiyeti olan markalar için.',
                  'example': 'Bir haber sitesi eğitim tarayıcılarını kapatır ama arama tarayıcılarına izin verir; haberleri yapay zekâ yanıtlarında '
                             'kaynak olarak görünmeye devam eder.',
                  'ruleDetail': 'Model eğitimi amaçlı tarayıcılar (ör. GPTBot, ClaudeBot, CCBot, Google-Extended) Disallow ile engellenecek; arama '
                                'amaçlı yapay zekâ tarayıcıları için ayrı kural yazılacaktır.'},
 'StagingBlock': {'value': 'StagingBlock',
                  'label': 'Test ortamında tüm siteyi kapat',
                  'explanation': 'Test (staging) sitesinin robots.txt dosyası tüm siteyi taramaya kapatır. Canlıya geçişte bu dosya canlı siteye '
                                 'taşınmamalıdır; taşınırsa site arama sonuçlarından kaybolabilir.',
                  'scenario': 'Test ortamı herkese açık bir adreste duran her proje için.',
                  'example': "test.ornekfirma.com/robots.txt “Disallow: /” içerir; canlıya çıkış kontrolünde canlı robots.txt'de bu satırın olmadığı "
                             'ayrıca denetlenir.',
                  'ruleDetail': 'Test ortamında robots.txt tüm siteyi kapatacak (Disallow: /) ve test ortamı ayrıca noindex ve parola koruması '
                                'kullanacak; canlıya çıkışta bu ayarın canlı siteye taşınmadığı kontrol edilecektir.'},
 'Validate': {'value': 'Validate',
              'label': 'Yayından önce doğrula',
              'explanation': "robots.txt her değişiklikten sonra Google Search Console'daki robots.txt raporuyla kontrol edilir; önemli sayfaların "
                             'yanlışlıkla engellenmediği doğrulanır.',
              'scenario': 'robots.txt dosyasını birden fazla kişinin değiştirebildiği veya sık güncellendiği projelerde.',
              'example': 'Yeni kural eklenince ana sayfa, hizmet sayfaları ve blog adresleri denenir; hepsinin taramaya açık olduğu görülür.',
              'ruleDetail': 'robots.txt yayından önce ve her değişiklikte Google Search Console robots.txt raporuyla kontrol edilecek; kritik '
                            'sayfaların engellenmediği doğrulanacaktır.'}}


def o(v, l, ex, sc, eg, rd=None, **kw):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    x.update(kw)
    return x


def mod(v, **kw):
    x = dict(OLD[v])
    x.update(kw)
    return x


PRIV = mod('BlockPrivate', ruleDetail=(
    "/admin, /panel, /hesap gibi kimlik doğrulama gerektiren ve tarama değeri olmayan yollar Disallow ile kapatılacak; bu yollar ayrıca "
    "kimlik doğrulama ve yetkilendirmeyle korunacaktır (robots.txt bir kilit değildir). Sepet, site içi arama sonuçları gibi sayfa "
    "türleri Dizine Kapatılacak Sayfa Türleri kararında noindex ile dizin dışı tutuluyorsa Disallow listesine yazılmayacak (engellenen "
    "sayfadaki noindex okunamaz); noindex seçilmeyenler Disallow ile kapatılabilir."),
    explanation=OLD['BlockPrivate']['explanation'] + (
        " Dizine Kapatılacak Sayfa Türleri'nde noindex seçilen sayfa türleri bu listeye alınmaz; ikisi aynı adreste birlikte kullanılmaz."))

PARAMS = mod('BlockParams', ruleDetail=(
    "Filtre, sıralama ve oturum parametreli adres varyasyonları Disallow ile kapatılacak (Filtre Parametreleri kararıyla aynı yöntem); "
    "engellenen adreslerde canonical ve noindex okunamayacağı için bu adreslerin dizinden çıkarılması canonical'a bırakılmayacak, iç "
    "bağlantılar parametresiz asıl sayfaya verilecek; dizine açık tutulacak parametreler (ör. sayfalama) engellenmeyecektir."),
    explanation=OLD['BlockParams']['explanation'] + (
        " Engellenen adreste canonical ve noindex okunamaz: Filtre Parametreleri “noindex, follow” ya da “yalnız canonical” ise bu seçenek "
        "çelişir, uyarı verilir."))

AIS = mod('AiSearchAllow', explanation=OLD['AiSearchAllow']['explanation'] + (
    " 7. Yapay Zekâ › Yapay Zekâ Tarayıcıları › Arama / Yanıt Botlarına İzin kararıyla aynı olmalıdır; farklıysa uyarı verilir."))
AIT = mod('AiTrainBlock', explanation=OLD['AiTrainBlock']['explanation'] + (
    " 7. Yapay Zekâ › Model Eğitimi Botları “İzin ver” ise bu seçenek çelişir, uyarı verilir."))

STAGE = mod('StagingBlock', ruleDetail=(
    "Test ortamı asıl olarak parola ya da IP kısıtıyla ve her yanıtta X-Robots-Tag: noindex başlığıyla kapatılacak; robots.txt'de "
    "Disallow: / ek önlem olarak kullanılacak (Disallow edilen sayfadaki noindex okunamadığı için daha önce dizine girmiş test "
    "adresleri önce noindex ile çıkarılacak); robots.txt ortama göre üretileceği için test ortamının Disallow: / satırı canlıya "
    "taşınmayacak ve canlıya çıkışta canlı dosya ayrıca kontrol edilecektir."))

GROUPS = o('GroupRules', 'Bot gruplarını eksiksiz yaz',
    "robots.txt'de belirli bir bota (ör. GPTBot, Googlebot-Image) ayrı grup yazılınca o bot yalnız kendi grubunu uygular; “User-agent: *” "
    "grubundaki kuralları artık okumaz. Bu yüzden ortak Disallow satırları her özel grupta tekrarlanır.",
    "Yapay zekâ botları ya da belirli arama motoru botları için ayrı kural yazılan her site için.",
    "GPTBot için “Disallow: /” grubu yazılırken * grubundaki /panel/ engeli GPTBot'a uygulanmaz sanılmaz; arama botu OAI-SearchBot'un "
    "grubuna /panel/ ve /arama satırları ayrıca eklenir.",
    "Belirli bir bot için yazılan her grup (User-agent: …) eksiksiz yazılacak: o bot yalnız en belirli eşleşen grubu uygular, “User-agent: *” "
    "grubundaki kuralları birleştirmez; bu yüzden ortak Disallow ve Allow satırları her özel grupta tekrarlanacak, aynı bot için tek grup "
    "tutulacak, gruplar yorum satırlarıyla açıklanacaktır.")

CDN = o('CdnManaged', "CDN'in eklediği satırları kontrol et",
    "Cloudflare'in yapay zekâ tarayıcı ayarları (Bot Preference Sync) açıkken Cloudflare sitedeki robots.txt'nin başına kendi Disallow "
    "satırlarını ve içerik sinyali (Content-Signal) metnini ekleyebilir. Geçerli olan dosya ziyaretçiye sunulan son hâldir; uygulama "
    "kodundaki dosya değil. Yalnız CDN, yayın platformu ya da DNS sağlayıcısı Cloudflare iken görünür.",
    "Cloudflare üzerinden yayın yapan ve yapay zekâ tarayıcılarına izin ya da engel kararı veren siteler için.",
    "Uygulamadaki robots.txt GPTBot'a izin verirken canlı adreste Cloudflare'in eklediği “User-agent: GPTBot / Disallow: /” satırı görünür; "
    "iki ayar aynı karara getirilir.",
    "Canlı adresteki /robots.txt sunulan son hâliyle kontrol edilecek: Cloudflare'in yapay zekâ tarayıcı politikaları (Bot Preference Sync) "
    "açıkken başa eklenen Disallow satırları ve Content-Signal metni, uygulamadaki robots.txt ve 7. Yapay Zekâ › Yapay Zekâ Tarayıcıları "
    "kararlarıyla aynı yönde olacak; Cloudflare ayarı değiştirildiğinde robots.txt yeniden kontrol edilecek, ayarın kimde olduğu ve "
    "değiştirilme tarihi kayda geçirilecektir.",
    showIfAny=[[{'field': 'cdn_provider', 'in': ['Cloudflare']}], [{'field': 'deploy_platform', 'in': ['Cloudflare']}],
               [{'field': 'dns_provider', 'in': ['Cloudflare']}]])

HOST = o('PerHost', 'Her alan adı ve alt alan adında ayrı robots.txt',
    "robots.txt yalnız bulunduğu alan adı, protokol ve port için geçerlidir: panel., blog. gibi alt alan adları, kurum alt alan adları ve "
    "ek alan adları ana sitenin dosyasını kullanmaz; her birinde kendi robots.txt'si gerekir.",
    "Panelleri, kurumları ya da dilleri alt alan adında yayınlayan veya birden çok alan adı kullanan siteler için.",
    "panel.ornekfirma.com/robots.txt tüm siteyi kapatır; acme.ornekportal.com/robots.txt yalnız Acme'nin dizine açık sayfalarına izin verir "
    "ve kendi site haritasını belirtir.",
    "Her alan adı ve alt alan adı (panel, kurum, dil, ek alan adları) kendi kökünde kendi robots.txt dosyasını sunacak; dosya yalnız o "
    "alan adı, protokol ve port için geçerli sayılacak; dizine kapalı alt alan adları (panel, test, API) kendi dosyasında kapatılacak ve "
    "ayrıca kimlik doğrulama ile korunacak; dizine açık alt alan adları kendi Sitemap satırını yazacak; yalnız yönlendirme yapan alan "
    "adlarında robots.txt de hedefe yönlendirilecektir.")

TECH = o('TechLimits', 'Teknik biçim ve yanıt kodları',
    "robots.txt UTF-8 düz metin olmalı, 500 KiB'ı geçmemeli ve her zaman 200 ile dönmelidir. 404 dönerse Google “tarama kısıtı yok” "
    "sayar; 5xx ya da 429 dönerse siteyi 12 saat taramaz, sorun sürerse 30 güne kadar son çalışan sürümü kullanır. Google dosyayı "
    "genelde 24 saat önbellekte tutar.",
    "Her site için; özellikle sunucu hatası, bakım sayfası ya da güvenlik duvarı yüzünden robots.txt'nin hata verebileceği yapılarda.",
    "Bakım modunda bütün site 503 döner ama /robots.txt 200 döndürmeye devam eder; dosya 3 KB, UTF-8, BOM'suz düz metindir.",
    "robots.txt UTF-8 (BOM'suz) düz metin, text/plain ve en fazla 500 KiB olacak (Google bu sınırdan sonrasını okumaz); her zaman 200 "
    "dönecek — 404'te Google tarama kısıtı olmadığını varsayar, 5xx ve 429'da 12 saat taramayı durdurur — bakım modu, güvenlik duvarı ve "
    "bot korumaları /robots.txt adresini engellemeyecek ve sorgu sınama sayfasına yönlendirmeyecek; dosya yönlendirilmeyecek (gerekirse "
    "en çok tek adım); yollar büyük / küçük harfe duyarlı yazılacak; değişikliklerin Google'a yansımasının genelde 24 saate kadar "
    "sürebileceği hesaba katılacaktır.")

DELAY = o('CrawlDelay', 'Crawl-delay kullanma',
    "Google crawl-delay satırını desteklemez; tarama yükü robots.txt ile ayarlanamaz. Sunucu yükü sorunu varsa geçici olarak 503 / 429 "
    "yanıtı ya da ilgili arama motorunun kendi aracı kullanılır.",
    "Tarama yükü yüzünden robots.txt'ye crawl-delay eklenmesi düşünülen siteler için; varsayılan olarak hiçbir sitede gerekmez.",
    "robots.txt'de “Crawl-delay: 10” satırı yoktur; büyük bir içerik taşımasında sunucu zorlanınca yalnız yoğun saatlerde 503 döner.",
    "robots.txt'de “User-agent: *” grubunda crawl-delay kullanılmayacak (Google desteklemez); tarama yükü sorunu varsa geçici olarak 503 "
    "ya da 429 yanıtı (Google'ın önerdiği gibi yalnız kısa süre — birkaç saat ya da 1–2 gün; uzun süre dönerse sayfalar dizinden düşebilir) ya da ilgili arama motorunun kendi aracı "
    "kullanılacak; başka bir arama motoru için gerekirse yalnız o motorun grubunda, o motorun belgesine göre yazılacaktır.")

ENV = o('EnvGenerated', 'Ortama göre koddan üret',
    "robots.txt elle sunucuya yüklenmez; canlı ve test ortamı için ayrı içerikle koddan üretilir ve sürüm kontrolünde tutulur. Test "
    "ortamının “Disallow: /” satırının canlıya taşınması — sitenin aramadan düşmesine yol açan sık hata — böylece engellenir.",
    "Test ortamı olan ya da sürekli yayın (CI/CD) kullanan her site için.",
    "Yayın hattı canlı ortamda “Disallow: /” satırı görürse yayını durdurur; test ortamı aynı kodla kapalı dosya üretir.",
    "robots.txt ortama göre koddan üretilecek (canlı ve test içerikleri ayrı, sürüm kontrolünde, değişiklik incelemeden geçer); yayın hattı "
    "canlı ortamda “Disallow: /” ya da test alan adı içeren satır bulursa yayını durduracak; Sitemap satırı ortamın kendi alan adını "
    "kullanacaktır.")

MON = o('Monitor', 'Değişiklik izleme',
    "Canlı robots.txt düzenli kontrol edilir; içerik değişir ya da adres hata dönerse ekibe uyarı gider. Search Console robots.txt raporu "
    "ayda bir incelenir.",
    "Arama trafiği önemli olan, birden çok kişinin ya da CDN ayarlarının robots.txt'yi etkileyebildiği siteler için.",
    "Gece yapılan bir yayında robots.txt'ye yanlışlıkla “Disallow: /” girer; 10 dakika içinde SEO sorumlusuna uyarı gider ve dosya geri alınır.",
    "Canlı /robots.txt en az günde bir kez kontrol edilecek: içerik değişirse (beklenen sürümle karşılaştırılarak), 200 dışında yanıt "
    "dönerse ya da “Disallow: /” görülürse SEO sorumlusuna uyarı gidecek; Search Console › Ayarlar › robots.txt raporu ayda bir "
    "incelenecek, alınamayan ya da hatalı sürümler kayda geçirilecektir.")

OPTIONS = [PRIV, PARAMS, OLD['AllowAssets'], OLD['SitemapLine'], GROUPS, AIS, AIT, CDN, HOST, TECH, DELAY, STAGE, ENV,
           OLD['Validate'], MON]

CORE = ['BlockPrivate', 'AllowAssets', 'SitemapLine', 'TechLimits']
STD = CORE + ['Validate', 'GroupRules', 'EnvGenerated']
ADV = STD + ['Monitor']
SRCH = ['AiSearchAllow', 'GroupRules']

RECOMMEND = [
    {'field': 'seo_level', 'map': {'Advanced': ADV, 'Standard': STD, 'Basic': CORE}},
    {'field': 'environment', 'map': {'Staging': ['StagingBlock', 'EnvGenerated']}},
    {'field': 'sitemap_policy', 'map': {'Submit': ['SitemapLine'], 'TenantSitemaps': ['PerHost']}},
    {'field': 'facet_param_policy', 'map': {'robots_block': ['BlockParams']}},
    {'field': 'yz_bots_search', 'map': {v: SRCH for v in ['oai_search', 'claude_search', 'perplexity', 'applebot', 'meta_index', 'bing']}},
    {'field': 'yz_bots_train', 'map': {'block': ['AiTrainBlock', 'GroupRules'], 'partial': ['GroupRules']}},
    {'field': 'yz_bots_tech', 'map': {'subdomains': ['PerHost'], 'cdn': ['CdnManaged']}},
    {'field': 'cdn_provider', 'map': {'Cloudflare': ['CdnManaged']}},
    {'field': 'deploy_platform', 'map': {'Cloudflare': ['CdnManaged']}},
    {'field': 'dns_provider', 'map': {'Cloudflare': ['CdnManaged']}},
    {'field': 'panel_url_strategy', 'map': {'subdomain': ['PerHost'], 'hybrid': ['PerHost']}},
    {'field': 'tenant_subdomain_types', 'map': {'company_store': ['PerHost'], 'consultant_page': ['PerHost']}},
]

FIELD_SET = [{'field': 'robots_policy', 'set': {
    'explanation': "robots.txt, site kökünde duran ve arama motoru ile yapay zekâ tarayıcılarına sitenin hangi bölümlerini tarayabileceklerini "
                   "söyleyen metin dosyasıdır. Taramayı yönetir; bir sayfayı dizinden çıkarmaz ve gizli bilgiyi korumaz. noindex ile dizin "
                   "dışı tutulan sayfalar Disallow'a yazılmaz (engellenen sayfadaki noindex okunamaz); yapay zekâ botu tercihleri 7. Yapay "
                   "Zekâ menüsündeki kararlarla aynı tutulur.",
    'options': OPTIONS,
    'recommend': RECOMMEND,
}}]

GUIDE_ADD = {'seo': [
    {'title': 'Google — robots.txt belirtiminin yorumlanması', 'url': 'https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt',
     'note': 'Host / protokol / port kapsamı, 4xx · 5xx · 429 davranışı (12 saat, 30 gün), 24 saat önbellek, UTF-8 ve 500 KiB, crawl-delay desteklenmez, en belirli grup kuralı (2026-12-02).'},
    {'title': 'Google — robots.txt oluşturma ve gönderme', 'url': 'https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt',
     'note': 'Dosyanın yeri, biçimi, kurallar ve test.'},
    {'title': 'Google — Googlebot tarama hızını azaltma', 'url': 'https://developers.google.com/search/docs/crawling-indexing/reduce-crawl-rate',
     'note': 'Acil durumda kısa süre (birkaç saat ya da 1–2 gün) 500, 503 ya da 429; uzun süre dönerse sayfalar dizinden düşebilir (2026-10-06).'},
    {'title': 'RFC 9309 — Robots Exclusion Protocol', 'url': 'https://www.rfc-editor.org/rfc/rfc9309',
     'note': 'Standart; ayrıştırma sınırı en az 500 KiB, erişilemeyen dosyada davranış.'},
    {'title': 'Cloudflare — robots.txt ayarı (Bot Preference Sync)', 'url': 'https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/',
     'note': 'Yönetilen satırlar ve Content Signals Policy var olan robots.txt’nin başına eklenir (2026-11-02).'},
]}

PART = {'guide_add': GUIDE_ADD, 'field_set': FIELD_SET}
