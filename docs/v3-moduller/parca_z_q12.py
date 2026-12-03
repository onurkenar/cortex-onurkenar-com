"""llms.txt geliştirmesi (2026-12-03, kullanıcı isteği: "cortex te seo alanında llms.txt ile ilgili alanlar var mı" → eksikler
listelendi → "evet hepsini yap").

- field_set llms_txt: kimlik, tip, kural kalıbı, seçenek değerleri / etiketleri / açıklamaları aynı; seçeneklere ruleDetail
  (önceden prompta yalnız "llms.txt yaklaşımı: Kullan." gidiyordu), açıklamaya Google'ın tutumu, öneriler (GEO / AIO, proje
  türü, Yapay Zekâ kararları, girişli iç sistemler).
- Yeni karar llms_content "llms.txt İçeriği ve Bakımı" (yalnız llms.txt "Kullan" iken; GEO bölümünde llms.txt'den sonra).
- v26-p1.js: Yapay Zekâ › Teknik Uygulama "llms.txt (proje kararıyla)" × llms.txt "Kullanma" uyarısı;
  v26-todo.js: "Projeye göre değerlendir" 3 ayda bir yinelenir.

Doğrulanan (2026-12-03): llmstxt.org "The /llms.txt file, v2.1" — sıra: isteğe bağlı BOM, zorunlu tek kısım H1 (proje ya da site
adı), kısa özet alıntı bloğu, isteğe bağlı "Base URL:" satırı, H3 ve altı başlıklı / paragraf / liste blokları (H1 ve H2 ayrılmış),
H2 başlıklı bölümlerde "[başlık](adres): not" dosya listesi, "Optional" bölümü kısa bağlamda atlanabilir; sayfaların temiz Markdown
sürümü aynı adreste .md ile (adres dosya adı içermiyorsa index.md) ve rel="alternate" type="text/markdown" ile gösterilmesi önerilir.
Google "AI features and your website" (son güncelleme 2026-12-02): Google Arama (üretken yapay zekâ özellikleri dahil) llms.txt'yi
ve benzeri yapay zekâ metin dosyalarını, Markdown sürümlerini kullanmaz; görünmek için gerekmez.
"""
A_SEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru'
A_TSEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani'
A_DEV = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'

EXPL = ("AI sistemleri için önerilen metin tabanlı yönlendirme dosyası yaklaşımıdır (llmstxt.org belirtimi). Evrensel bir standart "
        "veya sıralama garantisi değildir: Google Arama, yapay zekâ özellikleri dahil, llms.txt'yi ve Markdown sürümlerini kullanmaz "
        "(Google, 2026-12-02); dosya daha çok yapay zekâ asistanlarının, kodlama araçlarının ve ajanların siteyi hızlı okuması içindir.")

OPTS = [
    {"value": "Use", "label": "Kullan", "rule": "Kullan kullanılacaktır.",
     "scenario": "Kapsamlı yardım dokümanları olan bir yazılım şirketi, ürün rehberlerinin yapay zekâ araçlarınca kolay bulunmasını istiyorsa.",
     "example": "Dosyada şirketin tek paragraflık tanımı, ardından kurulum rehberi, fiyatlar ve API belgeleri sayfalarının bağlantıları kısa açıklamalarıyla sıralanır.",
     "explanation": "Site kökünde yapay zekâ sistemlerine sitenin özetini ve önemli sayfalarını listeleyen sade bir metin dosyası yayınlanır. Hazırlaması kolay ve düşük maliyetlidir. Henüz evrensel bir standart değildir; yapay zekâ sistemlerinin dosyayı okuyacağı garanti edilmez.",
     "ruleDetail": "Site kökünde /llms.txt yayımlanacak; dosya llmstxt.org belirtimine (v2.1) uygun Markdown olacak: sitenin ya da markanın "
                   "adını taşıyan tek H1 (zorunlu), ardından sitenin ne olduğunu anlatan kısa özet (alıntı bloğu), sonra H2 başlıklı "
                   "bölümlerde “- [Sayfa başlığı](tam adres): kısa açıklama” biçiminde bağlantı listesi. İçerik ve bakım kuralları llms.txt "
                   "İçeriği ve Bakımı kararındadır. Dosya Google Arama'da görünürlüğü etkilemez (Google kullanmaz); bu yüzden SEO işlerinin "
                   "önüne alınmaz, sitede sunulan bilgilerle çelişen ya da yalnız dosyada bulunan bir bilgi yazılmaz."},
    {"value": "Evaluate", "label": "Projeye göre değerlendir", "rule": "Projeye göre değerlendir kullanılacaktır.",
     "scenario": "Yayına çıkmaya yakın ama önceliği temel SEO olan ve içerik yapısı henüz oturmamış bir restoran zinciri veya kurumsal site için.",
     "example": "Yayından sonraki ilk değerlendirme toplantısında yapay zekâ araçlarından gelen trafik incelenir ve dosyanın eklenip eklenmeyeceğine o zaman karar verilir.",
     "explanation": "llms.txt dosyasının hemen zorunlu tutulmadığı, sitenin içeriği ve yapay zekâ araçlarının o günkü desteği incelenerek sonradan karar verileceği anlamına gelir. Gereksiz işi önler; kararın unutulmaması için Yapılacaklar'da 3 ayda bir hatırlatılır.",
     "ruleDetail": "llms.txt şimdi yayımlanmayacak; site içeriği oturduktan sonra ve 3 ayda bir yeniden değerlendirilecek: yapay zekâ "
                   "asistanlarından gelen trafik (analitikte ayrı kanal), dosyayı okuyan araçların güncel desteği ve içerik yapısı "
                   "incelenip karar Kullan ya da Kullanma olarak güncellenecektir. Bu sırada kodda llms.txt için yer tutucu ya da boş "
                   "dosya yayımlanmayacaktır."},
    {"value": "No", "label": "Kullanma", "rule": "Kullanma kullanılacaktır.",
     "scenario": "Girişle çalışan bir çalışan portalında ya da içeriğini yapay zekâ araçlarında öne çıkarmak istemeyen bir kurumda tercih edilir.",
     "example": "ornek.com/llms.txt adresi bulunmaz; yapay zekâ tarayıcılarına erişim izni gerekiyorsa robots.txt (tarama izin dosyası) üzerinden ayrıca yönetilir.",
     "explanation": "Sitede llms.txt dosyası yayınlanmaz. Ek bakım yükü oluşmaz; yapay zekâ sistemleri siteyi normal sayfaları üzerinden okumaya devam edebilir. Dosyanın olmaması siteyi yapay zekâ aramalarından tek başına çıkarmaz.",
     "ruleDetail": "Sitede /llms.txt ve sayfaların .md sürümleri yayımlanmayacak; /llms.txt adresi 404 dönecek (başka sayfaya "
                   "yönlendirilmeyecek). Yapay zekâ tarayıcılarına erişim robots.txt ve 7. Yapay Zekâ menüsündeki kararlarla yönetilir; "
                   "dosyanın yokluğu tek başına siteyi yapay zekâ aramalarından çıkarmaz."},
]

RECOMMEND = [
    {'field': 'project_type', 'map': {'SaaS': ['Use'], 'Knowledge Base': ['Use'], 'Web App': ['Evaluate'], 'B2B Platform': ['Evaluate'],
                                      'LMS': ['Evaluate'], 'Corporate Website': ['Evaluate'], 'Blog': ['Evaluate'], 'News Media': ['Evaluate'],
                                      'Intranet': ['No']}},
    {'field': 'geo_aio', 'map': {'true': ['Use', 'Evaluate'], 'false': ['Evaluate', 'No']}},
    {'field': 'yz_bots_tech', 'map': {'llms': ['Use']}},
]

FIELD_SET = [{'field': 'llms_txt', 'set': {'explanation': EXPL, 'options': OPTS, 'recommend': RECOMMEND}}]


def o(v, l, ex, sc, eg, rd, **kw):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg, 'ruleDetail': rd}
    x.update(kw)
    return x


CONTENT_OPTS = [
    o('spec', 'Belirtime uygun yapı', "Dosya llmstxt.org belirtimindeki sırayla yazılır: tek H1 (site adı), kısa özet, ayrıntı blokları, "
      "H2 bölümlerinde açıklamalı bağlantı listesi. H1 ve H2 yalnız bu amaçla kullanılır.",
      "llms.txt yayımlayan her site için.",
      "# Örnek Firma ⏎ > İzmir'de diş implantı ve estetik diş hekimliği kliniği. ⏎ ## Hizmetler ⏎ - [İmplant](https://ornekfirma.com/implant/): fiyat ve süreç",
      "llms.txt şu sırayla yazılacak: tek H1 (site ya da marka adı); kısa özet alıntı bloğu (> …); gerekiyorsa H3 ve altı başlıklı "
      "kısa açıklama paragrafları; H2 başlıklı bölümlerde “- [başlık](adres): not” bağlantı listesi. H1 ve H2 başka amaçla "
      "kullanılmayacak; UTF-8, BOM'suz düz metin olacaktır."),
    o('common_info', "Özet Ortak Bilgiler'den", "Başlık ve özet marka adı, kısa tanıtım, hizmet coğrafyası ve iletişim bilgilerinden "
      "üretilir; sitede yazanla aynı bilgi verilir.",
      "Marka bilgisinin her kanalda aynı olması istenen her site için.",
      "Özet: “Örnek Firma — İzmir merkezli, 2015'ten beri diş implantı ve estetik diş hekimliği. Randevu: +90 232 …”",
      "Başlık ve özet Ortak Bilgiler'den alınacak: marka adı, kısa tanıtım (Kısa Tanıtım), hizmet coğrafyası, ana iletişim kanalı; "
      "sitede yazmayan iddia, fiyat ya da başarı metriği dosyaya eklenmeyecektir."),
    o('sections', 'Bölümler ve açıklamalı bağlantılar', "Önemli sayfalar konu başlıkları altında (Hizmetler, Ürünler, Kurumsal, Destek, "
      "Rehberler) her biri bir cümlelik açıklamayla listelenir; Ürün / Hizmet Listesi kalemleri kendiliğinden girer.",
      "Birden çok hizmeti, ürünü ya da rehber içeriği olan siteler için.",
      "## Hizmetler ⏎ - [Zirkonyum kaplama](https://ornekfirma.com/zirkonyum/): kimlere uygun, süre ve garanti",
      "Önemli sayfalar H2 bölümlerinde gruplanacak (ör. Hizmetler, Ürünler, Kurumsal, Destek, Rehberler); Ortak Bilgiler › Ürün / "
      "Hizmet Listesi'ndeki kalemler adresleriyle kendiliğinden eklenecek; her bağlantının yanında sayfanın neyi yanıtladığını "
      "söyleyen tek cümle olacak; tam (https) adresler kullanılacak ya da dosyanın başında tek bir “Base URL:” satırı yazılacaktır."),
    o('optional', '“Optional” bölümü', "İkincil sayfalar (eski blog yazıları, basın, yasal metinler) “## Optional” başlığı altında toplanır; "
      "kısa bağlam isteyen araçlar bu bölümü atlayabilir.",
      "Çok sayfalı, blog ya da arşivi geniş siteler için.",
      "## Optional ⏎ - [Basın odası](https://ornekfirma.com/basin/): duyurular ve basın kiti",
      "Yanıt için gerekli olmayan ikincil sayfalar (arşiv, basın, kariyer, yasal metinler) “## Optional” bölümüne konacak; ana "
      "bölümler sitenin en çok sorulan konularını kapsayacaktır."),
    o('md_versions', 'Sayfaların Markdown sürümleri', "Önemli sayfaların menü, reklam ve çerez bandı olmadan temiz Markdown sürümü aynı "
      "adreste .md ile sunulur ve sayfada rel=\"alternate\" type=\"text/markdown\" bağlantısıyla gösterilir.",
      "Dokümantasyon, rehber, API ya da bilgi bankası içeriği olan siteler için.",
      "https://ornekfirma.com/implant/ sayfasının Markdown sürümü https://ornekfirma.com/implant/index.md adresinde.",
      "llms.txt'de listelenen sayfaların temiz Markdown sürümü aynı adreste .md ile (adres dosya adı içermiyorsa index.md) sunulacak; "
      "sayfanın <head> bölümünde <link rel=\"alternate\" type=\"text/markdown\" href=\"…\"> bulunacak; .md sürümleri içerikle aynı "
      "kaynaktan üretilecek, X-Robots-Tag: noindex taşıyacak (aramada HTML sayfanın yerine geçmesin) ve site haritasına girmeyecektir."),
    o('indexable_only', 'Yalnız dizine açık, kanonik sayfalar', "Dosyaya yalnız herkese açık, dizine açık ve kanonik adresi kendisi olan "
      "sayfalar girer; panel, hesap, noindex'li ya da yönlendirilen sayfalar girmez.",
      "Her site için önerilir; özellikle paneli, üye alanı ya da test sayfaları olanlarda.",
      "/panel/ ve /hesabim/ dosyada yoktur; /hizmetler.html yerine kanonik /hizmetler/ adresi yazılır.",
      "llms.txt'ye ve .md sürümlerine yalnız 200 dönen, noindex olmayan, robots.txt ile engellenmemiş ve kanonik adresi kendisi olan "
      "herkese açık sayfalar girecek; giriş gerektiren, kişisel veri içeren ya da test ortamına ait adresler kesinlikle girmeyecektir."),
    o('languages', 'Dil sürümleri', "Çok dilli sitede ana dosya varsayılan dilde yazılır, diğer diller ayrı bölümde ya da dil klasöründe "
      "(ör. /en/llms.txt) listelenir.",
      "Birden çok dilde yayın yapan siteler için.",
      "## English ⏎ - [English version](https://ornekfirma.com/en/llms.txt): services and contact in English",
      "Çok dilli sitede /llms.txt varsayılan dilde yazılacak; diğer diller ya kendi klasöründe ayrı dosyayla (ör. /en/llms.txt) ya da "
      "ana dosyada dil başına bir bölümle listelenecek; yalnız yayımlanmış ve onaylı çeviriler girecektir.",
      showIfAny=[[{'field': 'locales', 'in': ['Multi Language', 'Locale Ready']}]]),
    o('auto', "CMS'ten otomatik üretim", "Dosya elle değil, yayınlanan içerikten otomatik üretilir; sayfa eklenince, adı değişince ya da "
      "silinince kendiliğinden güncellenir.",
      "İçeriği yönetim panelinden güncellenen her site için.",
      "Yeni hizmet sayfası yayımlanınca birkaç dakika içinde llms.txt'nin Hizmetler bölümüne eklenir.",
      "llms.txt (ve .md sürümleri) yayınlanan içerikten otomatik üretilecek; sayfa yayımlanınca, başlığı ya da adresi değişince, "
      "yayından kalkınca kendiliğinden güncellenecek; yönetim panelinde hangi sayfanın dosyaya gireceği ve bağlantı açıklaması "
      "düzenlenebilecek (SEO yetkili rol), son üretim tarihi kayda geçecektir."),
    o('check', 'Yayın öncesi denetim', "Her yayından önce dosyadaki bağlantıların açıldığı, kanonik olduğu, dizinden çıkarılmış sayfa "
      "içermediği ve Markdown yapısının geçerli olduğu otomatik kontrol edilir.",
      "Sık yayın yapan ya da dosyası otomatik üretilen siteler için.",
      "Yayın hattı llms.txt'de 404 dönen iki bağlantı bulunca uyarı verir ve bağlantıları rapora yazar.",
      "llms.txt her yayından önce otomatik denetlenecek: tek H1 ve özet var mı, bağlantıların hepsi 200 dönüyor ve kanonik mi, "
      "noindex'li ya da giriş gerektiren adres var mı, .md sürümleri açılıyor mu; hata varsa yayın uyarısı verilecek ve 3 ayda bir "
      "içerik (özet, bölümler) elle gözden geçirilecektir."),
    o('access', 'Erişim ve sunum', "/llms.txt her zaman 200 ile ve text/plain ya da text/markdown türünde döner; güvenlik duvarı, bot "
      "koruması ya da çerez bandı onu engellemez.",
      "Her site için; özellikle CDN, WAF ya da bot koruması kullananlarda.",
      "curl -I https://ornekfirma.com/llms.txt → 200, content-type: text/plain; charset=utf-8.",
      "/llms.txt site kökünde 200 ile, text/plain; charset=utf-8 (ya da text/markdown) türünde sunulacak; yönlendirilmeyecek, "
      "güvenlik duvarı, bot koruması, çerez bandı ya da giriş ekranı arkasına alınmayacak; robots.txt kararlarıyla tutarlı olacak "
      "(engellenen bölümler dosyada listelenmeyecek); CDN önbelleği yayında temizlenecektir."),
]

FIELDS_INTO = [
    {'id': 'llms_content', 'section': 'geo', 'after': 'llms_txt', 'type': 'multiselect',
     'label': 'llms.txt İçeriği ve Bakımı', 'en': 'llms.txt Content and Maintenance',
     'agents': [A_SEO, A_TSEO, A_DEV],
     'showIf': [{'field': 'llms_txt', 'in': ['Use']}],
     'explanation': "llms.txt dosyasında ne olacağı, nasıl üretileceği ve güncel tutulacağı. Bilgi Ortak Bilgiler'den ve sitedeki "
                    "sayfalardan alınır; dosya sitede yazmayan bir şey söylemez. Yalnız llms.txt “Kullan” iken görünür.",
     'scenario': "llms.txt yayımlamaya karar veren her proje.",
     'example': "Dosya CMS'ten otomatik üretilir: marka adı, kısa tanıtım, Hizmetler ve Destek bölümleri; her yayından önce bağlantılar denetlenir.",
     'rule': "llms.txt şu kurallarla hazırlanır ve güncel tutulur: {labels}. Dosyadaki bilgi sitedeki sayfalarla ve Ortak Bilgiler'le "
             "aynıdır; dosya Google Arama sıralamasını etkilemez, bu yüzden yalnız dosyada bulunan bilgi yazılmaz.",
     'recommend': [
         {'field': 'llms_txt', 'map': {'Use': ['spec', 'common_info', 'sections', 'indexable_only', 'access']}},
         {'field': 'project_type', 'map': {'SaaS': ['md_versions', 'optional'], 'Knowledge Base': ['md_versions', 'optional'],
                                           'LMS': ['md_versions'], 'Blog': ['optional'], 'News Media': ['optional']}},
         {'field': 'locales', 'map': {'Multi Language': ['languages'], 'Locale Ready': ['languages']}},
         {'field': 'cms_mode', 'map': {'Custom Admin': ['auto', 'check'], 'Headless CMS': ['auto', 'check'], 'WordPress': ['auto', 'check']}},
     ],
     'options': CONTENT_OPTS},
]

GUIDE_ADD = {'geo': [
    {'title': 'Google — AI özellikleri ve web siteniz', 'url': 'https://developers.google.com/search/docs/appearance/ai-features',
     'note': 'Google Arama, üretken yapay zekâ özellikleri dahil, llms.txt\'yi ve yapay zekâ metin / Markdown dosyalarını kullanmaz (2026-12-02).'},
]}

PART = {'field_set': FIELD_SET, 'fields_into': FIELDS_INTO, 'guide_add': GUIDE_ADD}
