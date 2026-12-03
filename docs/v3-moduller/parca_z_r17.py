"""Semantik SEO, Yerel SEO ve Erişilebilirlik (WCAG) genişletmesi (2026-12-03, kullanıcı isteği: "SEO, Semantik SEO, Local SEO, GEO,
AIO, w3.org, Lighthouse, WCAG ile ilgili alanlar var mı" → üç alan zayıf bulundu (Semantik SEO tek Evet / Hayır, Yerel SEO 5 karar,
Erişilebilirlik 2 karar) → "evet hepsini yap").

- SEO / Semantik: semantic_rules "Semantik SEO Uygulamaları" (Semantik SEO "Evet" iken), entity_profiles "Varlık Kimliği Bağlantıları
  (sameAs)" (Semantik SEO ya da GEO / AIO "Evet" iken).
- Yerel SEO: local_nap "Ad, Adres ve Telefon (NAP) Tutarlılığı", local_listings "Harita ve Yerel Dizin Kayıtları" (Yerel SEO "Evet"
  iken), local_reviews "Müşteri Yorumları Yönetimi" (Yerel SEO ya da Google Business Profile "Evet" iken).
- Erişilebilirlik: field_set wcag (seçeneklere ruleDetail — önceden boştu; kimlik, tip, kural kalıbı, seçenek değer / etiket / metinleri
  aynı); a11y_content, a11y_interaction, a11y_testing (WCAG seviyesi belirlenmişken), a11y_statement "Erişilebilirlik Beyanı ve
  Geri Bildirim". WCAG 2.2'ye özgü seçenekler seçenek düzeyinde showIf ile yalnız 2.2 AA / AAA iken görünür.
- v26-p1.js (Y17_CORE): NAP tek kaynak seçili ama Ortak Bilgiler'de adres / telefon boş; sameAs resmî sosyal hesap seçili ama Sosyal
  Hesap Adresleri boş; sitede kendi yorumları gösteriliyor + LocalBusiness / Organization ile AggregateRating / Review (Google
  self-serving yorum kuralı); erişilebilirlik beyanı yayımlanıyor ama test yöntemi seçilmemiş. v26-todo.js: yinelenen görevler.

Doğrulanan (2026-12-03): W3C "What's New in WCAG 2.2" — 2.4.11 Focus Not Obscured (Minimum) AA, 2.5.7 Dragging Movements AA,
2.5.8 Target Size (Minimum) AA (en az 24×24 CSS pikseli), 3.2.6 Consistent Help A, 3.3.7 Redundant Entry A, 3.3.8 Accessible
Authentication (Minimum) AA; 4.1.1 Parsing kaldırıldı. W3C Understanding sayfaları (non-text content, reflow 320 CSS px, status
messages, pause-stop-hide, redundant entry); W3C erişilebilirlik beyanı rehberi ve üreteci; W3C değerlendirme araçları (otomatik
araçlar her şeyi denetleyemez). Avrupa Komisyonu — Avrupa Erişilebilirlik Yasası e-ticareti kapsar (uygulama tarihi resmî metinden
doğrulanamadı, metne yazılmadı; kapsam hukuk teyidiyle). Google Maps kullanıcı katkısı politikası (7400114): teşvikli yorum,
olumsuz yorumu engelleme, yalnız olumlu yorum toplama, çıkar çatışması yasak. Google Review snippet: LocalBusiness / Organization için
yalnız başka işletmeler hakkında yorum toplayan siteler (kendi hakkındaki — self-serving — yorumlar zengin sonuç almaz). Google
"publication dates" (datePublished / dateModified), "using generative AI content" (ölçekli içerik kötüye kullanımı spam), Wikidata
Notability ("serious and publicly available references"), Wikipedia Conflict of interest (doğrudan düzenleme kesinlikle önerilmez),
Yandex İşletme (yandex.com.tr/sprav, Türkiye), Apple Business (business.apple.com), Bing Places.
"""
A_SEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru'
A_TSEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani'
A_CSEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/icerik-seo-uzmani'
A_AI = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/ai-arama-gorunurlugu-uzmani'
A_ED = 'poz:pazarlama:content_marketing/editoryal-yonetim-muduru/icerik-kalite-ve-dogrulama-uzmani'
A_REP = 'poz:kurumsal-iletisim:10.08/kurumsal-dijital-ve-sosyal-medya/dijital-itibar-izleme-uzmani'
A_CMP = 'poz:musteri-deneyimi:11.06/sikayet-ve-talep-yonetimi/sikayet-yonetimi-uzmani'
A_DEV = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/uygulama-gelistirme-uzmani'
A_UI = 'poz:tasarim:19.04/web-ve-arayuz-gorsel-tasarimi/kidemli-ui-tasarimcisi'
A_TEST = 'poz:bilgi-teknolojileri:15.05/yazilim-kalitesi-test-ve-dokumantasyon/test-otomasyon-muhendisi'
A_LAW = 'poz:hukuk:05.06/veri-koruma-danismanligi-ekibi/kvkk-ve-gdpr-hukuk-uzmani'

W22 = [{'field': 'wcag', 'in': ['2.2 AA', '2.2 AAA']}]
WSET = [{'field': 'wcag', 'in': ['2.2 AA', '2.2 AAA', '2.1 AA']}]


def o(v, l, ex, sc, eg, rd, **kw):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg, 'ruleDetail': rd}
    x.update(kw)
    return x


# ---------------------------------------------------------------- Semantik SEO
SEM = [
    o('intent', 'Sayfa başına tek ana arama niyeti', "Dizine açık her sayfanın tek bir ana sorusu ya da arama niyeti (bilgi, karşılaştırma, "
      "satın alma, yerel) olur ve panelde yazılır.",
      "Çok sayıda hizmet, ürün ya da blog sayfası olan her site.",
      "“İmplant fiyatları” sayfası fiyat ve ödeme sorusunu yanıtlar; “implant nedir” ayrı bilgi yazısıdır.",
      "Dizine açık her sayfanın yönetim panelinde “Ana konu / sorgu” ve “Arama niyeti” (bilgi, karşılaştırma, işlem, yerel) alanı olur; "
      "değer Ortak Bilgiler › Hedef Sorgular'daki hedef sayfa eşlemesiyle tutarlıdır; başlık, H1 ve ilk paragraf bu niyete göre yazılır."),
    o('cannibal', 'Konu çakışmasını önleme', "Aynı soruya yanıt veren iki sayfa açılmaz; çakışanlar birleştirilir ve eskisi yenisine "
      "yönlendirilir.",
      "Uzun süredir blog yazan ya da birden çok editörü olan siteler.",
      "“Diş beyazlatma fiyatı” ve “beyazlatma ücretleri” yazıları tek sayfada birleşir, eski adres 301 ile yeniye gider.",
      "Panelde aynı ana sorgu ikinci bir sayfaya yazılınca uyarı çıkar; aynı niyete yanıt veren sayfalar birleştirilir, eski adres kalıcı "
      "(301) yönlendirmeyle yeniye bağlanır ve iç bağlantılar güncellenir; birleştirilemiyorsa Kanonik Adres Kuralları'na göre canonical "
      "verilir."),
    o('clusters', 'Konu kümeleri (ana sayfa + destek içerikleri)', "Her ana konu için kapsamlı bir ana sayfa, alt sorular için destek "
      "yazıları kurulur ve birbirine bağlanır.",
      "Bir konuda uzmanlık göstermek isteyen klinik, hukuk bürosu, yazılım ya da eğitim siteleri.",
      "“Diyabet” ana sayfası belirtiler, beslenme ve ilaç rehberlerine; her rehber ana sayfaya bağlanır.",
      "İçerik planı konu kümelerine göre kurulur: her kümede bir ana sayfa (konuyu bütünüyle anlatır) ve alt sorulara yanıt veren destek "
      "sayfaları bulunur; destek sayfaları ana sayfaya ve birbirine açıklayıcı bağlantı metinleriyle bağlanır (İç Linkleme kararı); "
      "kümede eksik kalan alt sorular içerik takvimine yazılır."),
    o('entity', 'Varlıkların tutarlı adlandırılması', "Marka, ürün / hizmet, kişi ve yer adları her sayfada aynı yazılır; terimler ilk "
      "geçtikleri yerde tanımlanır, panelde terim sözlüğü tutulur.",
      "Teknik ya da sektörel terim kullanan, birden çok kişinin içerik yazdığı siteler.",
      "“Kanal tedavisi” her yerde aynı adla geçer; ilk geçişte “kök kanal tedavisi (endodonti)” diye açıklanır.",
      "Marka adı, ürün / hizmet adları (Ortak Bilgiler › Ürün / Hizmet Listesi), kişi ve yer adları bütün sayfalarda aynı yazılır; "
      "panelde terim sözlüğü (terim, tercih edilen yazım, kısa tanım, eş anlamlılar) tutulur ve editörde sözlük dışı yazım uyarılır; "
      "teknik terim ilk geçtiği yerde parantez içinde açıklanır."),
    o('answer_first', 'Soruya ilk paragrafta yanıt', "Soru biçimindeki başlıkların hemen altında soru bir-iki cümleyle doğrudan "
      "yanıtlanır, ayrıntı sonra gelir.",
      "Bilgi içeriği, SSS ve rehber yazıları olan siteler; yapay zekâ aramalarında alıntılanmak isteyenler.",
      "“İmplant kaç günde yapılır?” başlığının altında ilk cümle: “Tek implant genellikle bir seansta yerleştirilir; iyileşme 2–4 ay sürer.”",
      "Soru biçimli H2 / H3 başlıkların altındaki ilk paragraf soruyu bir-iki cümlede doğrudan yanıtlar (tanım, sayı, adım); açıklama, "
      "istisnalar ve kaynaklar sonra gelir; yanıt sayfada görünür metindir (yalnız yapısal veride bulunmaz)."),
    o('authorship', 'Yazar ve uzman bilgisi', "İçeriği kimin yazdığı ve hangi uzmanlıkla yazdığı görünür; yazarların ayrı sayfası olur, "
      "sağlık / hukuk / finans içeriğini uzman gözden geçirir.",
      "Blog, rehber ya da sağlık, hukuk, finans gibi okurun kararını etkileyen içerik yayımlayan siteler.",
      "Yazının altında “Yazan: Dt. Ayşe Yılmaz — Periodontoloji uzmanı · Gözden geçiren: Prof. Dr. …” ve yazar sayfası bağlantısı.",
      "Blog ve rehber içeriklerinde yazar adı, uzmanlığı ve yazar sayfası bağlantısı görünür; sağlık, hukuk ve finans içeriklerinde "
      "“Gözden geçiren” uzman ve tarihi yazılır; yazar sayfası Person yapısal verisi taşır (Schema Türleri'nde Person seçiliyse); kişi "
      "bilgileri yalnız kişinin onayıyla yayımlanır; içeriğin nasıl ve neden hazırlandığı (ör. yapay zekâ desteği) gerekiyorsa belirtilir."),
    o('dates', 'Yayın ve güncelleme tarihi', "Yazılarda yayın ve son güncelleme tarihi görünür ve yapısal veride datePublished / "
      "dateModified olarak bulunur.",
      "Blog, haber, rehber ve fiyat gibi zamanla değişen bilgi yayımlayan siteler.",
      "“Yayın: 3 Aralık 2026 · Güncelleme: 15 Ocak 2027” — yapısal veride aynı tarihler.",
      "Makale türü sayfalarda yayın ve son güncelleme tarihi görünür metin olarak yazılır ve Article / BlogPosting yapısal verisinde "
      "datePublished / dateModified (saat dilimiyle ISO 8601) olarak verilir; dateModified yalnız içerikte anlamlı değişiklik olunca "
      "güncellenir (yazım düzeltmesi ya da yeniden kaydetme tarihi değiştirmez)."),
    o('review_cycle', 'İçerik güncelliği gözden geçirmesi', "Yayımlanmış içerik 6 ayda bir gözden geçirilir; eskiyen bilgi güncellenir, "
      "değer taşımayan sayfa birleştirilir ya da kaldırılır.",
      "İçeriği yüzlerce sayfaya ulaşmış ya da fiyat, mevzuat gibi değişen bilgiler içeren siteler.",
      "Panelde “Son gözden geçirme” sütunu; 6 ayı geçen yazılar listelenir, mevzuatı değişen yazı güncellenir.",
      "Her içerikte “Son gözden geçirme tarihi” ve sorumlusu tutulur; 6 ayı geçenler panelde listelenir; eskiyen bilgi güncellenir, "
      "trafik ve değer taşımayan sayfalar ilgili sayfayla birleştirilip 301 ile yönlendirilir ya da kaldırılır (karşılığı yoksa 410); "
      "kaldırılan sayfa site haritasından ve iç bağlantılardan çıkarılır."),
    o('ai_content', 'Yapay zekâ ile üretilen içerik', "Yapay zekâyla hazırlanan metin editör tarafından doğrulanır ve özgün değer "
      "katılmadan yayımlanmaz; toplu, düşük değerli sayfa üretilmez.",
      "İçerik üretiminde yapay zekâ araçları kullanan her site.",
      "Taslak yapay zekâyla yazılır; editör rakamları kaynağından doğrular, uzman görüşü ekler, yayın onayı verir.",
      "Yapay zekâyla hazırlanan içerik yayından önce editör tarafından doğrulanır (sayılar, adlar, mevzuat, kaynaklar), uzman bilgisi ve "
      "özgün örneklerle zenginleştirilir; değer katmadan çok sayıda sayfa üretmek Google'ın ölçekli içerik kötüye kullanımı (scaled "
      "content abuse) spam politikasına aykırıdır, yapılmaz; görsellerde ve yapısal veride yanıltıcı bilgi kullanılmaz."),
    o('none', 'Ayrı semantik SEO kuralı uygulanmayacak', "Semantik SEO için ayrıntılı uygulama kuralı yazılmaz.",
      "Az sayfalı, bilgi içeriği olmayan tanıtım siteleri.",
      "Beş sayfalık kurumsal sitede yalnız temel SEO uygulanır.",
      "Semantik SEO için ayrıntılı uygulama kuralı uygulanmaz.", exclusive=True),
]
SEM_ALL = [x['value'] for x in SEM if x['value'] != 'none']

ENT = [
    o('org_id', 'Tek kuruluş kimliği', "Site genelinde tek bir Organization yapısal verisi ve sabit bir kimlik (@id) kullanılır; diğer "
      "sayfalar bu kimliğe başvurur.",
      "Her site; özellikle birden çok markası ya da şubesi olan kuruluşlar.",
      "Ana sayfada {\"@type\":\"Organization\",\"@id\":\"https://ornekfirma.com/#organization\", …}; blog yazısında publisher bu @id.",
      "Organization yapısal verisi site genelinde tek ve sabit bir @id ile (ör. https://alanadi/#organization) verilir; ad, ticari unvan, "
      "logo, adres ve iletişim bilgileri Ortak Bilgiler'den gelir; makalelerin publisher'ı, ürünlerin brand / seller'ı ve şubelerin "
      "parentOrganization'ı bu @id'ye başvurur (Schema Türleri'nde Organization seçili olmalı)."),
    o('social', 'Resmî sosyal hesaplar', "Ortak Bilgiler › Sosyal Hesap Adresleri'ndeki resmî hesaplar Organization'ın sameAs listesine "
      "yazılır.",
      "Sosyal medya hesabı olan her marka.",
      "sameAs: [\"https://www.linkedin.com/company/ornekfirma\", \"https://www.instagram.com/ornekfirma\"]",
      "Organization sameAs listesine yalnız Ortak Bilgiler › Sosyal Hesap Adresleri'ndeki resmî hesaplar yazılır; hayran sayfası, eski / "
      "kapatılmış hesap ve kişisel hesap eklenmez; hesap kapatılınca listeden çıkarılır."),
    o('places', 'Harita ve işletme profilleri', "Google İşletme Profili, Apple Business, Bing Places ve Yandex İşletme profillerinin "
      "herkese açık adresleri sameAs'e eklenir.",
      "Fiziksel adresi ya da hizmet bölgesi olan işletmeler.",
      "sameAs içinde Google Haritalar işletme bağlantısı ve Yandex Haritalar kurum sayfası.",
      "Harita ve Yerel Dizin Kayıtları kararındaki doğrulanmış profillerin herkese açık adresleri Organization (çok şubede ilgili "
      "LocalBusiness) sameAs listesine eklenir; yönetim paneli adresleri eklenmez."),
    o('stores', 'Pazar yeri ve portal mağazaları', "Ortak Bilgiler'deki pazar yeri, ilan portalı ve platform mağaza adresleri sameAs'e "
      "eklenir.",
      "Trendyol, Hepsiburada, Amazon ya da ilan portallarında resmî mağazası olan markalar.",
      "sameAs içinde https://www.trendyol.com/magaza/ornekfirma-m-123456",
      "Ortak Bilgiler › Pazar Yeri Mağazaları ve İlan Portalı Mağazaları'ndaki resmî mağaza adresleri sameAs'e eklenir; ürün sayfası "
      "adresleri eklenmez."),
    o('wikidata', 'Wikidata kaydı', "Kuruluşun Wikidata kaydı varsa sameAs'e eklenir; kayıt yalnız Wikidata'nın kayda değerlik ölçütünü "
      "karşılıyorsa (ciddi ve herkese açık kaynaklar) açılır.",
      "Hakkında haber, akademik yayın ya da resmî kayıt gibi bağımsız kaynaklar bulunan kuruluşlar.",
      "sameAs içinde https://www.wikidata.org/wiki/Q… — kayıtta kuruluş tarihi ve resmî site kaynaklı.",
      "Kuruluşun Wikidata kaydı varsa adresi sameAs'e eklenir; kayıt yoksa yalnız Wikidata kayda değerlik ölçütünü (ciddi ve herkese açık "
      "kaynaklarla tanımlanabilir olma) karşılıyorsa, kaynaklı bilgilerle ve tanıtım dili kullanılmadan açılır."),
    o('wikipedia', 'Wikipedia maddesi (varsa)', "Hakkında bağımsız olarak yazılmış bir Wikipedia maddesi varsa sameAs'e eklenir; şirket "
      "kendi maddesini yazmaz ya da doğrudan düzenlemez.",
      "Hakkında Wikipedia maddesi bulunan kuruluşlar.",
      "sameAs içinde https://tr.wikipedia.org/wiki/Örnek_Firma; düzeltme isteği maddenin tartışma sayfasına yazılır.",
      "Var olan Wikipedia maddesinin adresi sameAs'e eklenir; şirket çalışanları ve ajansları kendi maddelerini yazmaz, doğrudan "
      "düzenlemez (Wikipedia çıkar çatışması yönergesi); düzeltme istekleri çıkar ilişkisi açıklanarak tartışma sayfasına yazılır."),
    o('registries', 'Meslek kuruluşu ve resmî kayıt sayfaları', "Oda, meslek birliği ya da resmî kurumların herkese açık üye / kayıt "
      "sayfaları sameAs'e eklenebilir.",
      "Baro, tabip odası, mimarlar odası gibi meslek kuruluşlarına kayıtlı işletmeler.",
      "sameAs içinde meslek odasının herkese açık üye sayfası.",
      "Kuruluşun meslek odası, birlik ya da resmî kurumdaki herkese açık kayıt sayfası sameAs'e eklenir; kişisel veri içeren ya da giriş "
      "gerektiren kayıt sayfaları eklenmez."),
    o('people', 'Kişi profilleri', "Kurucu, yazar ve uzmanların Person yapısal verisinde kendi resmî profilleri (LinkedIn, ORCID, meslek "
      "odası kaydı) sameAs olarak verilir.",
      "Yazar ya da uzman sayfaları olan siteler.",
      "Yazar sayfasında Person › sameAs: LinkedIn ve ORCID profili.",
      "Yazar, kurucu ve uzmanların Person yapısal verisinde sameAs olarak yalnız kişinin onay verdiği resmî profiller (LinkedIn, ORCID, "
      "meslek odası kaydı) yazılır; kişi ayrılınca bağlantılar kaldırılır."),
]
ENT_ALL = [x['value'] for x in ENT]

# ---------------------------------------------------------------- Yerel SEO
NAP = [
    o('single_source', 'Tek kaynak: Ortak Bilgiler', "İşletme adı, adres, telefon ve çalışma saatleri yalnız Ortak Bilgiler'den okunur; "
      "sayfalara elle yazılmaz.",
      "Her yerel işletme.",
      "Telefon değişince Ortak Bilgiler güncellenir; alt bilgi, iletişim sayfası ve yapısal veri birlikte değişir.",
      "İşletme adı, adres, telefon, WhatsApp, e-posta ve çalışma saatleri sitede yalnız Ortak Bilgiler'deki değerlerden (İletişim & Adres, "
      "Çalışma Saatleri) üretilir; şablona ya da içerik metnine elle yazılmaz."),
    o('same_format', 'Her yerde aynı yazım', "Ad, adres ve telefon site, harita profilleri, sosyal hesaplar ve dizinlerde birebir aynı "
      "biçimde yazılır.",
      "Birden çok platformda kaydı olan işletmeler.",
      "“Örnek Diş Kliniği · Cumhuriyet Mah. Atatürk Cad. No: 12, Bornova / İzmir · 0232 123 45 67” her yerde aynı.",
      "Ad (ticari unvanla karıştırılmadan, tabelada kullanılan ad), adres (mahalle, cadde, numara, ilçe / il) ve telefon (+90 ile ya da "
      "0 ile — tek biçim) site, Google / Apple / Bing / Yandex profilleri, sosyal hesaplar ve dizinlerde birebir aynı yazılır; kısaltma "
      "(“Cad.” / “Caddesi”) tek biçimde kullanılır."),
    o('every_page', 'Alt bilgi ve iletişim sayfası', "Adres ve telefon her sayfanın alt bilgisinde ve iletişim sayfasında metin olarak "
      "bulunur.",
      "Her yerel işletme.",
      "Alt bilgide adres ve tıklanabilir telefon; iletişim sayfasında adres, harita, yol tarifi ve çalışma saatleri.",
      "Adres ve telefon her sayfanın alt bilgisinde ve iletişim sayfasında görsel değil metin olarak bulunur; çok şubede alt bilgide merkez, "
      "her şube sayfasında o şubenin bilgileri yazılır."),
    o('click', 'Tıklanabilir iletişim', "Telefon tel:, WhatsApp wa.me, e-posta mailto: bağlantısıyla verilir; tıklamalar ölçülür.",
      "Mobil ziyaretçisi çok olan işletmeler.",
      "Mobilde “Ara” düğmesi tel:+902321234567 bağlantısını açar; tıklama Analitik'te phone_click olayı olarak sayılır.",
      "Telefon tel: (uluslararası biçimde, +90…), WhatsApp https://wa.me/… ve e-posta mailto: bağlantısıyla verilir; tıklamalar onaylı "
      "ölçümde dönüşüm olayı olarak sayılır; bağlantı metni “Ara: 0232 123 45 67” gibi amacı söyler."),
    o('map', 'Harita ve yol tarifi', "İletişim sayfasında harita ve yol tarifi bağlantısı bulunur; harita gömmesi çerez onayına göre "
      "yüklenir.",
      "Ziyaretçinin fiziksel olarak geldiği işletmeler.",
      "Onay verilmeden önce haritanın statik görseli ve “Yol tarifi al” bağlantısı; onaydan sonra etkileşimli harita.",
      "İletişim ve şube sayfalarında yol tarifi bağlantısı (Google / Apple / Yandex Haritalar) bulunur; üçüncü taraf harita gömmesi çerez "
      "onay politikasına göre yalnız ilgili onaydan sonra yüklenir, öncesinde statik görsel ve bağlantı gösterilir; otopark ve toplu taşıma "
      "bilgisi metin olarak yazılır."),
    o('schema', 'LocalBusiness yapısal verisi', "Her işletme / şube için uygun LocalBusiness alt türüyle ad, adres, telefon, çalışma "
      "saatleri ve koordinat yapısal veride verilir.",
      "Fiziksel adresi ya da hizmet bölgesi olan işletmeler.",
      "Bornova şubesi sayfasında Dentist türünde, kendi @id'si, adresi, saatleri ve geo koordinatıyla yapısal veri.",
      "Her işletme / şube sayfasında en uygun LocalBusiness alt türüyle (ör. Dentist, Restaurant) ad, adres, telefon, openingHours, geo "
      "(Ortak Bilgiler › Konum Koordinatı) ve parentOrganization (kuruluş @id) verilir; değerler sayfada görünenle aynıdır (Schema Türleri'nde "
      "LocalBusiness seçili olmalı)."),
    o('special_hours', 'Özel gün çalışma saatleri', "Bayram ve tatillerdeki değişik saatler site ve bütün harita profillerinde önceden "
      "güncellenir.",
      "Bayram ve resmî tatillerde saatleri değişen işletmeler.",
      "Ramazan Bayramı'nda “1. gün kapalı, 2–3. gün 10:00–16:00” site ve Google / Apple / Yandex profillerinde aynı.",
      "Resmî tatil ve bayramlardaki değişik çalışma saatleri en az bir hafta önce sitede ve harita profillerinin özel saat alanlarında "
      "güncellenir; yapısal veride specialOpeningHoursSpecification ile verilir."),
    o('change_list', 'Bilgi değişikliği kontrol listesi', "Adres, telefon ya da ad değişince güncellenecek bütün yerlerin listesi tutulur "
      "ve hepsi aynı gün güncellenir.",
      "Taşınan, numarası değişen ya da yeniden markalaşan işletmeler.",
      "Taşınmada: site, Google, Apple, Bing, Yandex, sosyal hesaplar, pazar yeri mağazaları, e-posta imzaları, faturalar tek listede.",
      "Ad, adres, telefon değişikliğinde güncellenecek yerlerin listesi (site, harita profilleri, sosyal hesaplar, pazar yeri / ilan "
      "portalı mağazaları, dizinler, e-posta imzaları, fatura ve belgeler) tutulur; hepsi aynı gün güncellenir ve kontrol tarihi kaydedilir."),
]
NAP_ALL = [x['value'] for x in NAP]

LST = [
    o('google', 'Google İşletme Profili', "İşletme Google Haritalar ve Arama'da doğrulanmış profille yer alır (Google Business Profile ve "
      "5. Google › İşletme Profili kararları).",
      "Haritadan bulunan her işletme.",
      "Google Haritalar'da doğrulanmış profil, kategori, saatler, fotoğraflar.",
      "Google İşletme Profili Google Business Profile ve 5. Google › İşletme Profili kararlarına göre açılır, doğrulanır ve bu kayıt "
      "listesinde izlenir."),
    o('apple', 'Apple Business (Apple Haritalar)', "İşletme Apple Haritalar'da Apple Business ile sahiplenilir; iPhone kullanıcıları "
      "aramada ve Siri'de doğru bilgiyi görür.",
      "iPhone kullanıcısı müşterisi çok olan işletmeler.",
      "Apple Haritalar'da işletme kartında doğru saatler, telefon ve web sitesi.",
      "İşletme Apple Business (business.apple.com) ile Apple Haritalar'da sahiplenilir ve doğrulanır; bilgiler Ortak Bilgiler'le aynıdır "
      "(7. Yapay Zekâ › Apple Business kararıyla aynı hesap kullanılır)."),
    o('bing', 'Bing Places', "İşletme Bing Places ile Bing Haritalar ve Microsoft ürünlerinde yer alır; Google profilinden içe aktarılabilir.",
      "Bing ve Microsoft Copilot'ta görünmek isteyen işletmeler.",
      "Bing Haritalar'da işletme kaydı, Google profilinden aktarılmış bilgilerle.",
      "İşletme Bing Places'te sahiplenilir (uygunsa Google İşletme Profili'nden içe aktarılır) ve doğrulanır; kayıt açılırken ülke "
      "uygunluğu kontrol edilir (7. Yapay Zekâ › Microsoft Copilot ve Bing kararıyla aynı hesap)."),
    o('yandex', 'Yandex İşletme (Yandex Haritalar)', "İşletme Yandex İşletme ile Yandex Haritalar ve Yandex Arama'da yer alır; Türkiye'de "
      "ücretsiz profil açılabilir.",
      "Türkiye'de Yandex kullanıcılarına ve Rusça konuşan ziyaretçilere hizmet veren işletmeler.",
      "Yandex Haritalar'da kurum kartı: adres, saatler, fotoğraflar, yorumlar.",
      "İşletme Yandex İşletme (yandex.com.tr/sprav) ile Yandex Haritalar'da sahiplenilir ve doğrulanır; bilgiler Ortak Bilgiler'le aynıdır."),
    o('sector', 'Sektör ve meslek rehberleri', "Sektöre özgü güvenilir rehber ve platformlarda (sağlık, turizm, hukuk, emlak) kayıt "
      "açılır ve güncel tutulur.",
      "Müşterilerin sektör rehberlerinden de arama yaptığı işletmeler.",
      "Klinik, sağlık rehberinde; otel, turizm platformlarında aynı bilgilerle yer alır.",
      "Sektöre özgü, güvenilir rehber ve platformlarda kayıt açılır (yalnız gerçek ziyaretçi getiren, spam olmayan rehberler); bilgiler "
      "Ortak Bilgiler'le aynıdır; ücretli bağlantı satan dizinlere kayıt yapılmaz."),
    o('inventory', 'Kayıt envanteri', "Bütün harita ve dizin kayıtları tek tabloda tutulur: platform, adres, hesap sahibi, yöneticiler, "
      "son kontrol tarihi.",
      "Birden çok platformda kaydı olan her işletme.",
      "Tablo: “Google — yönetici: pazarlama@… ve kurucu — son kontrol 01.12.2026”.",
      "Harita ve dizin kayıtları tek envanterde tutulur (platform, herkese açık adres, hesabı açan kurumsal e-posta, en az iki yönetici, "
      "son kontrol tarihi); kayıtlar kişisel hesaplara değil şirket hesaplarına bağlıdır; envanter 3 ayda bir kontrol edilir."),
    o('duplicates', 'Kopya ve hatalı kayıtların temizlenmesi', "Aynı işletmenin kopya kayıtları, eski adresli ya da kapanmış şube "
      "kayıtları platformun yoluyla birleştirilir ya da kapatılır.",
      "Taşınmış, şube kapatmış ya da geçmişte başkası tarafından kayıt açılmış işletmeler.",
      "Eski adresteki ikinci Google kaydı “taşındı” olarak işaretlenir, yorumlar yeni kayda birleştirilir.",
      "Kopya, eski adresli ve kapanmış şube kayıtları her platformun kendi yoluyla (birleştirme, “taşındı”, “kalıcı olarak kapandı”) "
      "düzeltilir; başkasının açtığı kayıt sahiplik talebiyle devralınır."),
]
LST_ALL = [x['value'] for x in LST]

REV = [
    o('ask_all', 'Yorumu herkesten iste', "Hizmetten sonra bütün müşterilerden yorum istenir; yalnız memnun müşterileri seçip yorum "
      "istemek ya da olumsuz yorumu caydırmak yapılmaz.",
      "Yorumları satışını etkileyen her yerel işletme.",
      "Randevudan sonra her müşteriye aynı SMS / e-posta: “Deneyiminizi değerlendirir misiniz?” ve profil bağlantısı.",
      "Yorum isteği hizmetten sonra bütün müşterilere aynı metinle gönderilir; önce memnuniyet sorup yalnız memnun olanları yoruma "
      "yönlendirmek, olumsuz yorumu caydırmak ya da müşteriye baskı yapmak yasaktır (Google Haritalar katkı politikası); ileti izinleri "
      "İYS ve 6563 sayılı Kanun kurallarına uyar."),
    o('no_incentive', 'Karşılığında ödül yok', "Yorum karşılığında indirim, hediye, ödeme ya da çekiliş hakkı verilmez; olumsuz yorumun "
      "kaldırılması için karşılık önerilmez.",
      "Kampanya ya da sadakat programı olan işletmeler.",
      "“Yorum yapana %10 indirim” kampanyası yapılmaz.",
      "Yorum yazılması, değiştirilmesi ya da kaldırılması karşılığında indirim, hediye, ödeme veya çekiliş hakkı verilmez (Google, teşvikli "
      "yorumları kaldırır)."),
    o('no_conflict', 'Çıkar çatışması olan yorum yok', "İşletme sahibi, çalışanları, yakınları ya da ajansı kendi işletmesine; kimse "
      "rakibe yorum yazmaz.",
      "Her işletme; özellikle çalışanları müşteri olarak da hizmet alabilenler.",
      "Çalışanlar kendi kliniklerine yorum yazmaz; rakip hakkında olumsuz yorum yazılmaz.",
      "İşletme sahibi, çalışanlar, yakınları ve çalışılan ajanslar işletmeye yorum yazmaz; rakip işletmelere yorum yazılmaz (çıkar "
      "çatışması, Google katkı politikası)."),
    o('respond', 'Yorumlara yanıt', "Bütün yorumlara, olumsuz olanlara en geç 2 iş günü içinde, kişisel veri yazmadan ve kibar bir dille "
      "yanıt verilir.",
      "Yorumları düzenli gelen işletmeler.",
      "“Yaşadığınız gecikme için özür dileriz; konuyu görüşmek için destek@… adresine yazabilirsiniz.” — tedavi ayrıntısı yazılmaz.",
      "Yorumlara işletme hesabından yanıt verilir; olumsuz yorumlara en geç 2 iş günü içinde; yanıtta müşterinin kişisel verisi, sağlık "
      "bilgisi, sipariş / randevu ayrıntısı yazılmaz ve kişinin müşteri olduğu doğrulanmaz (KVKK); çözüm için iletişim kanalı verilir; "
      "yanıt şablonları ve onay yetkisi tanımlıdır."),
    o('report', 'Sahte ve politikaya aykırı yorumları bildirme', "Sahte, hakaret içeren ya da politikaya aykırı yorumlar platformun "
      "bildirim yoluyla bildirilir; kaldırtmak için başka yol kullanılmaz.",
      "Rakip saldırısı ya da sahte yorum alan işletmeler.",
      "Hiç gelmemiş birinin hakaret içeren yorumu Google'a “politikaya aykırı” diye bildirilir, sonuç kaydedilir.",
      "Sahte, hakaret ya da kişisel veri içeren yorumlar yalnız platformun bildirim yoluyla bildirilir, bildirim ve sonuç kaydedilir; "
      "yorum sahibine baskı yapılmaz; hukuki adım gerekiyorsa hukuk birimine iletilir."),
    o('site_display', 'Sitede yorum gösterimi', "Sitede gösterilen yorumlar kaynağı ve tarihiyle, seçilmeden ya da seçim ölçütü açıkça "
      "yazılarak gösterilir.",
      "Sitesinde müşteri yorumlarına yer veren işletmeler.",
      "“Google'daki son 10 yorum (puan sırası değil, tarih sırası)” — her yorumda tarih ve kaynak.",
      "Sitede gösterilen yorumlar kaynağı (ör. Google) ve tarihiyle, değiştirilmeden gösterilir; seçilerek gösteriliyorsa seçim ölçütü "
      "yazılır, yalnız olumlu yorumları seçip genel memnuniyet gibi sunmak yapılmaz (yanıltıcı uygulama — hukuk biriminin teyidiyle); "
      "işletmenin kendi hakkındaki yorumlar için LocalBusiness / Organization üzerinde AggregateRating / Review yıldız işaretlemesi "
      "yapılmaz (Google bu “self-serving” yorumlara zengin sonuç göstermez)."),
    o('monitor', 'Düzenli izleme ve şikâyete aktarma', "Yorumlar haftada bir izlenir; tekrar eden şikâyetler müşteri hizmetleri ve ilgili "
      "birime iletilir.",
      "Birden çok platformda yorum alan işletmeler.",
      "Haftalık rapor: yeni yorum sayısı, ortalama puan, yanıtsız yorum, tekrar eden şikâyet konuları.",
      "Bütün platformlardaki yorumlar haftada bir izlenir (yeni yorum, ortalama puan, yanıtsız yorum); tekrar eden şikâyet konuları "
      "şikâyet yönetimine ve ilgili birime iletilir, alınan aksiyon kaydedilir."),
    o('none', 'Yorum yönetimi yapılmayacak', "Yorumlar için ayrı süreç kurulmaz.",
      "Yorum alınmayan ya da harita profili olmayan işletmeler.",
      "Profil açılmadığı için yorum takibi yapılmaz.",
      "Yorum yönetimi süreci kurulmaz.", exclusive=True),
]
REV_ALL = [x['value'] for x in REV if x['value'] != 'none']

# ---------------------------------------------------------------- Erişilebilirlik
WCAG_SET = {
    '2.2 AA': ("WCAG 2.2'nin bütün A ve AA başarı ölçütleri karşılanır; 2.2 ile gelenler dahil: 2.4.11 Odak Gizlenmez (Asgari), 2.5.7 "
               "Sürükleme Hareketleri, 2.5.8 Hedef Boyutu (Asgari — en az 24×24 CSS pikseli), 3.2.6 Tutarlı Yardım, 3.3.7 Tekrarlı Giriş, "
               "3.3.8 Erişilebilir Kimlik Doğrulama (Asgari). Uygulama ayrıntıları Erişilebilirlik bölümündeki içerik, etkileşim, test ve "
               "beyan kararlarındadır."),
    '2.2 AAA': ("WCAG 2.2 AA'nın bütün ölçütlerine ek olarak AAA ölçütleri hedeflenir (ör. 1.4.6 metin kontrastı 7:1, 2.4.13 Odak "
                "Görünümü, 2.5.5 Hedef Boyutu 44×44 CSS pikseli); W3C AAA'yı bütün site için genel politika olarak önermediğinden "
                "karşılanamayan ölçütler ve nedenleri erişilebilirlik beyanında yazılır."),
    '2.1 AA': ("WCAG 2.1'in bütün A ve AA başarı ölçütleri karşılanır; ileride 2.2'ye geçiş kolay olsun diye dokunma hedefleri en az "
               "24×24 CSS pikseli tutulur ve klavye odağı sabit başlık / şeritlerin altında kalmaz."),
    'None': ("Resmî WCAG uyumu doğrulanmaz; yine de görsellerde alternatif metin, okunaklı kontrast, klavyeyle kullanım ve form "
             "etiketleri korunur."),
}

CNT = [
    o('alt', 'Görsellerde alternatif metin', "Anlam taşıyan her görselin kısa alternatif metni olur; süs görselleri boş alt (alt=\"\") "
      "ile ekran okuyucudan gizlenir (1.1.1).",
      "Görsel kullanan her site.",
      "Ürün fotoğrafı: alt=\"Beyaz seramik kahve fincanı, 250 ml\"; arka plan deseni: alt=\"\".",
      "Anlam taşıyan her görselin işlevini ya da içeriğini anlatan kısa alternatif metni olur (1.1.1); süs görselleri alt=\"\" ile verilir; "
      "metin içeren görselde metnin kendisi yazılır; bağlantı ya da düğme olan görselde hedefi yazılır; yönetim panelinde görsel "
      "yüklerken alternatif metin alanı zorunludur (“süs görseli” işaretiyle boş bırakılabilir)."),
    o('media', 'Altyazı, metin dökümü ve sesli betimleme', "Videoda altyazı, yalnız sesli içerikte metin dökümü, görsel bilgisi önemli "
      "videoda sesli betimleme ya da konuşmada anlatım olur (1.2.1, 1.2.2, 1.2.5).",
      "Video ya da podcast yayımlayan siteler.",
      "Tanıtım videosunda kapatılabilir Türkçe altyazı; podcast sayfasında tam metin dökümü.",
      "Önceden kaydedilmiş videolarda eşzamanlı altyazı (1.2.2), yalnız sesli içerikte metin dökümü (1.2.1), yalnız görüntüde verilen "
      "önemli bilgi için sesli betimleme ya da bilginin konuşmada anlatılması (1.2.5) sağlanır; altyazı biçimi Video Üretimi › Altyazı ve "
      "Metin Dökümü kararına uyar; otomatik oynatılan sesli medya yoktur."),
    o('lang', 'Sayfa ve bölüm dili', "Sayfanın dili html lang ile, farklı dildeki bölümlerin dili kendi lang özniteliğiyle belirtilir "
      "(3.1.1, 3.1.2).",
      "Her site; çok dilli ya da yabancı terim içeren siteler özellikle.",
      "<html lang=\"tr\">; İngilizce alıntı <span lang=\"en\">…</span>.",
      "Her sayfada <html lang> sayfanın diliyle (ör. tr) verilir (3.1.1); farklı dildeki paragraf, alıntı ve dil seçici bağlantıları kendi "
      "lang özniteliğini taşır (3.1.2)."),
    o('links', 'Anlamlı bağlantı metinleri', "Bağlantı metni gideceği yeri anlatır; “tıklayın”, “devamı” gibi tek başına anlamsız "
      "metinler kullanılmaz (2.4.4).",
      "Her site.",
      "“Devamını oku” yerine “İmplant tedavisi rehberini okuyun”; PDF bağlantısında “Fiyat listesi (PDF, 240 KB)”.",
      "Bağlantı metni hedefini bağlamıyla birlikte anlatır (2.4.4); aynı metinli bağlantılar aynı yere gider; dosya bağlantılarında dosya "
      "türü ve boyutu, yeni sekmede açılanlarda bu bilgi metinde ya da erişilebilir adda belirtilir."),
    o('contrast', 'Renk kontrastı ve renge bağımlı olmama', "Metin en az 4,5:1 (büyük metin 3:1), arayüz bileşenleri ve grafikler 3:1 "
      "kontrast taşır; bilgi yalnız renkle verilmez (1.4.1, 1.4.3, 1.4.11).",
      "Her site.",
      "Hatalı alan kırmızı çerçeveyle birlikte “Bu alan zorunludur” metni ve simgeyle gösterilir.",
      "Metin ile zemin arasında en az 4,5:1 (büyük metinde 3:1) kontrast (1.4.3), form kenarlıkları, simgeler ve grafik öğelerinde en az "
      "3:1 (1.4.11) sağlanır; renk değerleri Ortak Bilgiler › Renk Paleti kontrast denetiminden geçer; bilgi yalnız renkle verilmez, "
      "metin ya da simgeyle de verilir (1.4.1)."),
    o('reflow', 'Yakınlaştırma ve yeniden akış', "Metin %200 büyütülünce kayıp olmaz; 320 CSS pikseli genişlikte yatay kaydırma gerekmez; "
      "satır ve harf aralığı artırılınca içerik bozulmaz (1.4.4, 1.4.10, 1.4.12).",
      "Her site; özellikle tablo ve geniş bileşen kullananlar.",
      "Tarayıcı %400 yakınlaştırılınca menü mobil görünüme geçer, metin tek sütunda okunur.",
      "Metin %200 büyütülünce içerik ya da işlev kaybolmaz (1.4.4); 320 CSS pikseli genişlikte (masaüstünde %400 yakınlaştırma) yatay "
      "kaydırma gerekmez, yalnız veri tabloları, haritalar gibi iki boyutlu içerik istisnadır (1.4.10); satır aralığı 1,5, paragraf "
      "aralığı 2, harf aralığı 0,12 ve sözcük aralığı 0,16 em'e çıkarılınca metin kesilmez (1.4.12); yükseklikler sabit piksel değil."),
    o('target', 'Dokunma hedefi boyutu', "Tıklanan / dokunulan her hedef en az 24×24 CSS pikseli olur ya da etrafında yeterli boşluk "
      "bulunur (2.5.8).",
      "Mobil kullanımı yüksek her site.",
      "Sayfalama numaraları ve ikon düğmeleri 24×24 pikselden küçük değil; satır içi metin bağlantıları istisna.",
      "Düğme, ikon, sayfalama ve form kontrolü gibi hedefler en az 24×24 CSS pikselidir ya da 24 piksellik daire başka hedefle kesişmeyecek "
      "boşluk bırakılır (2.5.8); cümle içindeki bağlantılar ve tarayıcının kendi kontrolleri istisnadır; ana eylem düğmeleri 44×44 piksel "
      "tutulur.", showIf=W22),
    o('documents', 'Erişilebilir belgeler', "Sitede yayımlanan PDF ve ofis belgeleri etiketli (başlık, okuma sırası, alternatif metin) "
      "hazırlanır ya da HTML sürümü verilir.",
      "Broşür, fiyat listesi, form ya da rapor PDF'i yayımlayan siteler.",
      "Fiyat listesi hem HTML sayfa hem etiketli PDF olarak sunulur.",
      "Sitede yayımlanan PDF ve ofis belgeleri etiketli (başlıklar, okuma sırası, tablo başlıkları, alternatif metin, belge dili) "
      "hazırlanır; taranmış görüntü PDF yayımlanmaz; önemli bilgi (fiyat, form, sözleşme) ayrıca HTML olarak verilir."),
]
CNT_21 = [x['value'] for x in CNT if x['value'] != 'target']
CNT_ALL = [x['value'] for x in CNT]

INT = [
    o('forms', 'Erişilebilir formlar', "Her alanın görünür etiketi olur, otomatik doldurma desteklenir, hatalar metinle anlatılır ve "
      "düzeltme önerisi verilir (1.3.5, 3.3.1–3.3.3).",
      "Form içeren her site.",
      "Hatalı gönderimde formun başında hata özeti; her hata alanına bağlantı; “E-posta adresi @ içermeli” metni.",
      "Her form alanının görünür ve programatik olarak bağlı etiketi olur (3.3.2); kişisel bilgi alanları autocomplete değerini taşır "
      "(1.3.5); hatalar alanın yanında metinle anlatılır ve düzeltme önerisi verilir (3.3.1, 3.3.3); gönderimde hata varsa formun başında "
      "bağlantılı hata özeti çıkar ve odak oraya taşınır; zorunlu alanlar metinle belirtilir (Klavye & Odak Yönetimi kararıyla birlikte)."),
    o('auth', 'Erişilebilir giriş', "Girişte bilişsel test (hatırlama, bulmaca, yazıyı çözme) tek yol değildir; parola yapıştırılabilir, "
      "parola yöneticisi çalışır (3.3.8).",
      "Üyelik ya da yönetim paneli girişi olan siteler.",
      "Parola alanına yapıştırma engellenmez; doğrulama kodu e-postadan kopyalanıp yapıştırılabilir; görsel bulmaca yerine görünmez bot "
      "koruması.",
      "Giriş, kayıt ve doğrulama adımlarında bilişsel işlev testi tek yol değildir (3.3.8): parola ve kod alanlarına yapıştırma ve parola "
      "yöneticileri engellenmez, autocomplete (username, current-password, one-time-code) verilir; bot koruması görsel bulmaca yerine "
      "görünmez doğrulama ya da alternatif yöntem sunar.", showIf=W22),
    o('redundant', 'Tekrar giriş istememe', "Aynı süreçte daha önce girilen bilgi yeniden istenmez; ya kendiliğinden doldurulur ya da "
      "seçilebilir (3.3.7).",
      "Çok adımlı form, sepet ya da başvuru süreçleri olan siteler.",
      "Ödeme adımında “Fatura adresi teslimat adresiyle aynı” kutusu.",
      "Çok adımlı süreçlerde (başvuru, ödeme, kayıt) aynı oturumda girilmiş bilgi tekrar yazdırılmaz; kendiliğinden doldurulur ya da "
      "seçilebilir (3.3.7); güvenlik gereği (parola onayı) istisnadır.", showIf=W22),
    o('focus_obscured', 'Odak gizlenmez', "Klavyeyle odaklanan öğe sabit başlık, çerez bandı ya da sohbet balonunun altında kalmaz "
      "(2.4.11).",
      "Sabit başlık, alt şerit, çerez bandı ya da sohbet balonu olan siteler.",
      "Sekme tuşuyla inen odak, yapışkan başlığın altına girmez; sayfa kaydırma payı (scroll-padding) başlık yüksekliği kadar.",
      "Klavye odağı alan öğe sabit başlık, alt şerit, çerez bandı, sohbet balonu gibi yazar içeriği tarafından tamamen gizlenmez (2.4.11); "
      "scroll-padding / scroll-margin sabit öğelerin yüksekliğine göre ayarlanır.", showIf=W22),
    o('dragging', 'Sürüklemeye alternatif', "Sürükleyerek yapılan her işlem (sıralama, kaydırıcı, harita) tek tıklamayla da yapılabilir "
      "(2.5.7).",
      "Sürükle-bırak sıralama, kaydırıcı ya da harita kullanan siteler ve paneller.",
      "Fiyat aralığı kaydırıcısının yanında sayı kutuları; sıralamada yukarı / aşağı düğmeleri.",
      "Sürükleme gerektiren her işlem (sıralama, kaydırıcı, harita, dosya bırakma) tek noktaya tıklamayla da yapılabilir (2.5.7): sayı "
      "kutusu, yukarı / aşağı düğmeleri, dosya seç düğmesi.", showIf=W22),
    o('motion', 'Hareket, kayan içerik ve yanıp sönme', "5 saniyeden uzun otomatik kayan / hareket eden içerik durdurulabilir; "
      "hareketi azaltma tercihine uyulur; saniyede 3'ten fazla yanıp sönme yoktur (2.2.2, 2.3.1).",
      "Slayt gösterisi, otomatik oynayan video ya da animasyon kullanan siteler.",
      "Ana sayfa slaytında “Durdur” düğmesi; işletim sisteminde hareket azaltılmışsa geçişler kapanır.",
      "Otomatik başlayan ve 5 saniyeden uzun süren kayan, hareketli ya da güncellenen içerik durdurulabilir / gizlenebilir (2.2.2); "
      "prefers-reduced-motion tercihi varsa dekoratif animasyon ve paralaks kapanır; saniyede üç kereden fazla yanıp sönen içerik yoktur "
      "(2.3.1) (Hareket & Etkileşim Teknikleri kararıyla birlikte)."),
    o('timeouts', 'Süre sınırları', "Süreli işlemlerde (oturum, ödeme, rezervasyon) süre dolmadan uyarılır ve süre uzatılabilir (2.2.1).",
      "Oturum zaman aşımı, sepet ya da rezervasyon süresi olan siteler.",
      "Oturum bitmeden 2 dakika önce “Oturumunuz bitmek üzere — Süreyi uzat” iletişim kutusu.",
      "Süre sınırı olan işlemlerde süre dolmadan en az 20 saniye önce uyarı verilir ve tek işlemle süre uzatılabilir (2.2.1); güvenlik "
      "gereği uzatılamayan sürelerde girilen veri kaybolmaz."),
    o('status', 'Durum iletileri', "Sepete ekleme, arama sonuç sayısı, form kaydı gibi değişiklikler odağı taşımadan ekran okuyucuya "
      "bildirilir (4.1.3).",
      "Dinamik arayüzü olan her site.",
      "“Ürün sepete eklendi” iletisi aria-live bölgesiyle okunur.",
      "Odağı taşımayan durum iletileri (sepete eklendi, N sonuç bulundu, kaydedildi, hata) role=\"status\" / aria-live ile ekran "
      "okuyuculara bildirilir (4.1.3)."),
    o('aria', 'Önce yerel HTML, sonra ARIA kalıpları', "Düğme, bağlantı, liste, tablo için yerel HTML öğeleri kullanılır; özel bileşenler "
      "(modal, sekme, açılır menü) W3C ARIA Yazım Pratikleri kalıplarına göre yapılır.",
      "Özel arayüz bileşeni kullanan her site ve panel.",
      "Modal açılınca odak içine taşınır, Escape kapatır, odak açan düğmeye döner.",
      "Etkileşimli öğeler için yerel HTML (button, a, input, select, details, dialog) kullanılır, div / span'e tıklama işlevi verilmez; "
      "özel bileşenler (modal, sekmeler, açılır menü, akordeon, otomatik tamamlama) W3C ARIA Yazım Pratikleri (APG) kalıplarındaki rol, "
      "durum ve klavye davranışıyla yapılır; ARIA yanlış kullanılacaksa hiç kullanılmaz."),
    o('help', 'Tutarlı yardım', "Yardım yolları (iletişim, SSS, sohbet) her sayfada aynı yerde ve aynı sırada bulunur (3.2.6).",
      "Birden çok sayfada iletişim ya da destek bağlantısı veren siteler.",
      "Her sayfanın alt bilgisinde aynı sırada “SSS · İletişim · Canlı destek”.",
      "Yardım mekanizmaları (iletişim bilgisi, iletişim formu, SSS, canlı destek) bulundukları sayfalarda aynı göreli sırada ve yerde "
      "yer alır (3.2.6).", showIf=W22),
]
INT_21 = [x['value'] for x in INT if 'showIf' not in x]
INT_ALL = [x['value'] for x in INT]

TST = [
    o('axe_ci', 'Otomatik tarama (axe-core) CI\'da', "Her sürümde sayfa şablonları axe-core ile otomatik taranır; kritik ve ciddi bulgu "
      "varken yayın yapılmaz.",
      "Kod deposu ve CI hattı olan her proje.",
      "Pull request'te 12 şablon sayfası taranır; “button-name” hatası birleştirmeyi durdurur.",
      "Her sürümde (CI) her sayfa şablonunun örnek sayfası axe-core ile taranır; kritik ve ciddi bulgular yayını durdurur; otomatik "
      "taramanın bütün ölçütleri denetleyemediği bilinir, elle testlerin yerine geçmez."),
    o('lighthouse', 'Lighthouse erişilebilirlik puanı', "Lighthouse erişilebilirlik puanı kalite kapısında izlenir; puan tek başına uyum "
      "kanıtı sayılmaz.",
      "Lighthouse kalite kapısı kullanan projeler.",
      "Erişilebilirlik puanı 100'ün altına düşen sayfa raporlanır.",
      "Lighthouse erişilebilirlik puanı Lighthouse Eşikleri'ne göre izlenir; 100 puan WCAG uyumu anlamına gelmez, uyum elle testlerle "
      "doğrulanır."),
    o('keyboard', 'Elle klavye testi', "Her şablon yalnız klavyeyle (Tab, Shift+Tab, Enter, Space, Escape, ok tuşları) baştan sona "
      "kullanılarak denetlenir.",
      "Her site.",
      "Menü, modal, form ve ödeme akışı fare olmadan tamamlanır; odak her zaman görünür.",
      "Her sayfa şablonu ve ana akış (menü, arama, form, sepet / ödeme, giriş) yalnız klavyeyle tamamlanır; odak sırası mantıklı, odak her "
      "zaman görünür, klavye tuzağı yok; sonuçlar sürüm notuna yazılır."),
    o('screen_reader', 'Ekran okuyucu testi', "Ana akışlar en az iki ekran okuyucu ve tarayıcı eşlemesiyle denetlenir: NVDA (Windows), "
      "VoiceOver (macOS / iOS), TalkBack (Android).",
      "Herkese açık hizmet sunan, formu ya da ödeme akışı olan siteler.",
      "Randevu formu NVDA + Firefox ve VoiceOver + iOS Safari ile baştan sona doldurulur.",
      "Ana akışlar en az iki eşlemeyle (ör. NVDA + Chrome / Firefox, VoiceOver + iOS Safari; mobil uygulama varsa TalkBack + Android "
      "Chrome) denetlenir: başlık düzeni, alan etiketleri, hata iletileri, durum iletileri, modal ve menü davranışı."),
    o('zoom', 'Yakınlaştırma ve mobil test', "Sayfalar %200 metin büyütmede ve 320 CSS pikseli genişlikte denetlenir.",
      "Her site.",
      "Tarayıcı %400 yakınlaştırmada tablo dışında yatay kaydırma çıkmaz.",
      "Her şablon %200 metin büyütmede, %400 tarayıcı yakınlaştırmasında (320 CSS pikseli) ve metin aralığı artırılmış hâlde denetlenir."),
    o('cms_check', 'Editör yayın öncesi kontrolü', "Yönetim paneli içerik yayımlanmadan önce alternatif metin, başlık sırası, bağlantı "
      "metni ve tablo başlıklarını denetler.",
      "İçeriği yönetim panelinden girilen siteler.",
      "Yayınla'ya basınca “2 görselde alternatif metin yok, H2'den H4'e atlanmış” uyarısı.",
      "Yönetim paneli içerik yayımlanmadan önce eksik alternatif metin, atlanan başlık seviyesi, anlamsız bağlantı metni, başlıksız tablo "
      "ve boş bağlantıyı uyarır; editörlere kısa erişilebilirlik rehberi verilir (Başlık Etiketi Kuralları'ndaki otomatik denetimle birlikte)."),
    o('user_test', 'Engelli kullanıcılarla test', "Büyük sürümlerden önce farklı engel gruplarından kullanıcılarla ana akışlar test edilir.",
      "Kamu hizmeti, sağlık, eğitim, bankacılık gibi geniş kitleye hizmet veren projeler.",
      "Görme ve motor engelli üç kullanıcıyla randevu akışı test edilir, bulgular sürüm planına girer.",
      "Büyük sürümlerden önce farklı engel gruplarından kullanıcılarla ana akışlar test edilir; katılımcılardan açık onay alınır, "
      "kayıtlar ve sağlık bilgisi KVKK'ya uygun saklanır; bulgular önceliklendirilerek giderilir."),
    o('audit', 'Yıllık bağımsız denetim', "Yılda bir, W3C WCAG-EM yöntemine göre bağımsız erişilebilirlik denetimi yapılır.",
      "Kamu kurumu, büyük kurumsal site ya da ihale / sözleşme gereği uyum kanıtı gereken projeler.",
      "Denetim raporu: örnek sayfalar, ölçüt bazında sonuç, bulgular ve düzeltme takvimi.",
      "Yılda bir (ve büyük yeniden tasarımdan sonra) W3C WCAG-EM yöntemine göre bağımsız erişilebilirlik denetimi yapılır; rapor "
      "erişilebilirlik beyanının güncellenmesinde kullanılır."),
]
TST_ALL = [x['value'] for x in TST]

STMT = [
    o('publish', 'Erişilebilirlik beyanı yayımlanır (önerilen)', "Sitede herkese açık bir erişilebilirlik beyanı sayfası bulunur: hedef "
      "seviye, uyum durumu, bilinen eksikler, test yöntemi ve geri bildirim kanalı.",
      "Kamu kurumu, büyük kurumsal site, e-ticaret ve geniş kitleye hizmet veren her site.",
      "Alt bilgide “Erişilebilirlik” bağlantısı; sayfada “WCAG 2.2 AA — kısmen uyumlu; bilinen eksik: eski PDF raporlar; bize ulaşın”.",
      "Alt bilgiden ulaşılan /erisilebilirlik sayfasında beyan yayımlanır: hedef standart ve seviye, uyum durumu (tam / kısmen / uyumsuz), "
      "bilinen eksikler ve alternatif erişim yolları, son değerlendirme tarihi ve yöntemi, geri bildirim kanalı (e-posta ve form) ve en geç "
      "5 iş günü içinde yanıt taahhüdü; beyan W3C beyan rehberine göre hazırlanır ve yılda bir ya da büyük sürümden sonra güncellenir. AB'deki "
      "tüketicilere e-ticaret hizmeti sunuluyorsa Avrupa Erişilebilirlik Yasası (Direktif (AB) 2019/882) kapsamı ve istenen bilgiler hukuk "
      "biriminin teyidiyle belirlenir."),
    o('internal', 'Yalnız iç uyum raporu', "Beyan yayımlanmaz; uyum durumu ve bilinen eksikler iç raporda tutulur, erişim sorunu bildirme "
      "kanalı yine bulunur.",
      "İç sistemler ya da yayımlanmış beyan gerektirmeyen küçük siteler.",
      "Proje dokümanında uyum tablosu; iletişim sayfasında “erişim sorunu bildir” bağlantısı.",
      "Erişilebilirlik uyum durumu ve bilinen eksikler iç raporda tutulur; ziyaretçilerin erişim sorunu bildirebileceği bir kanal "
      "(iletişim formunda konu seçeneği) yine bulunur."),
    o('none', 'Beyan ve geri bildirim kanalı yok', "Erişilebilirlik beyanı ve ayrı geri bildirim kanalı oluşturulmaz.",
      "Kısa ömürlü kampanya sayfaları ve prototipler.",
      "İki haftalık kampanya sayfasında beyan yok.",
      "Erişilebilirlik beyanı ve ayrı geri bildirim kanalı oluşturulmaz; kamu ve büyük kurumsal projelerde önerilmez."),
]

FIELD_SET = [{'field': 'wcag', 'set': {'options': [dict(op, ruleDetail=WCAG_SET[op['value']]) for op in [
    {"value": "2.2 AA", "label": "WCAG 2.2 AA", "rule": "WCAG 2.2 AA kullanılacaktır.",
     "scenario": "Yeni kurulan bir belediye portalı, özel hastane veya e-ticaret sitesi gibi geniş kitleye hizmet eden çoğu proje için güncel ve dengeli bir hedeftir.",
     "example": "Bir e-ticaret sitesinde butonların tıklama alanı en az 24×24 pikseldir, klavye odağı sabit üst menünün altında kaybolmaz ve girişte şifreyi yapıştırmak engellenmez.",
     "explanation": "WCAG 2.2'nin AA seviyesidir; 2.1'e odak görünürlüğü, dokunma hedefi boyutu ve kolay giriş gibi yeni ölçütler ekler. Artısı: güncel ve yaygın kabul gören dengeli bir hedeftir. Eksisi: tasarım ve test sürecinde ek kontrol ve emek gerektirir."},
    {"value": "2.2 AAA", "label": "WCAG 2.2 AAA", "rule": "WCAG 2.2 AAA kullanılacaktır.",
     "scenario": "Engelli bireylere doğrudan hizmet veren bir dernek, görme veya işitme engelliler için bir eğitim platformu ya da kamu yararına özel bir bilgi sitesi için.",
     "example": "Bir görme engelliler derneğinin sitesinde metin kontrastı en az 7:1'dir, videoların işaret dili çevirisi vardır ve metinler sade bir okuma düzeyinde yazılır.",
     "explanation": "WCAG 2.2'nin en yüksek seviyesidir; daha yüksek kontrast, işaret dili ve sade okuma düzeyi gibi ölçütler içerir. Artısı: en geniş erişimi sağlar. Eksisi: bazı içerikler bu ölçütleri karşılayamadığı için W3C de tüm site için genel hedef olarak önermez; tasarımı belirgin biçimde kısıtlar."},
    {"value": "2.1 AA", "label": "WCAG 2.1 AA", "rule": "WCAG 2.1 AA kullanılacaktır.",
     "scenario": "Sözleşme, ihale şartnamesi veya kurum politikası açıkça WCAG 2.1 AA istiyorsa ya da mevcut bir site bu seviyeye göre denetleniyorsa.",
     "example": "Bir bankanın mevcut sitesi WCAG 2.1 AA ölçüt listesiyle denetlenir; yeni eklenen sayfalarda ileride 2.2'ye geçiş kolay olsun diye dokunma alanları baştan büyük tutulur.",
     "explanation": "WCAG 2.1'in AA seviyesidir; bazı mevzuat ve standartlar hâlâ bu sürüme atıf yapar. Artısı: yaygın ve iyi bilinen bir ölçüt setidir. Eksisi: 2.2'deki yeni ölçütleri kapsamaz; yeni projelerde mümkünse 2.2 AA tercih edilmelidir."},
    {"value": "None", "label": "Belirlenmedi", "rule": "Belirlenmedi kullanılacaktır.",
     "explanation": "Resmî bir erişilebilirlik seviyesi hedeflenmez. Temel erişilebilirlik yine gözetilir ancak WCAG uyumu doğrulanmaz; kamu ve büyük kurumsal projelerde önerilmez.",
     "scenario": "Kısa ömürlü bir kampanya sayfası veya iç kullanım prototipi gibi resmî uyum hedefi gerekmeyen durumlarda; kamu ve büyük kurumlar için uygun değildir.",
     "example": "Bir kafenin iki haftalık açılış kampanyası sayfasında resmî denetim yapılmaz; yine de görsellerde alternatif metin ve okunaklı kontrast korunur."},
]]}}]

FIELDS_INTO = [
    # ---- SEO / Semantik
    {'id': 'semantic_rules', 'section': 'seo', 'after': 'semantic_seo', 'type': 'multiselect',
     'label': 'Semantik SEO Uygulamaları', 'en': 'Semantic SEO Practices', 'agents': [A_SEO, A_CSEO, A_ED],
     'showIf': [{'field': 'semantic_seo', 'in': [True]}],
     'explanation': "Semantik SEO'nun içerik ve panelde nasıl uygulanacağı: sayfa başına arama niyeti, konu kümeleri, tutarlı adlandırma, "
                    "yazar bilgisi, tarihler ve güncellik. Anahtar kelime tekrarı yerine konunun bütünüyle ve doğru anlatılmasını hedefler.",
     'scenario': "Blog, rehber, hizmet ya da ürün sayfası çok olan ve bir konuda uzmanlık göstermek isteyen siteler.",
     'example': "Her yazının panelde ana sorgusu ve niyeti yazılı; aynı sorgu ikinci yazıya verilince uyarı çıkar; yazının altında yazar ve "
                "son güncelleme tarihi görünür.",
     'rule': "Semantik SEO şu kurallarla uygulanır: {labels}.",
     'recommend': [
         {'field': 'seo_level', 'map': {'Advanced': SEM_ALL, 'Standard': ['intent', 'cannibal', 'clusters', 'entity', 'answer_first', 'dates'],
                                        'Basic': ['intent', 'cannibal', 'dates']}},
         {'field': 'project_type', 'map': {'Blog': ['clusters', 'authorship', 'dates', 'review_cycle'],
                                           'News Media': ['authorship', 'dates', 'ai_content'],
                                           'Knowledge Base': ['clusters', 'answer_first', 'dates', 'review_cycle']}},
         {'field': 'geo_aio', 'map': {'true': ['entity', 'answer_first', 'authorship']}},
     ],
     'options': SEM},
    {'id': 'entity_profiles', 'section': 'seo', 'after': 'semantic_rules', 'type': 'multiselect',
     'label': 'Varlık Kimliği Bağlantıları (sameAs)', 'en': 'Entity Identity Links (sameAs)', 'agents': [A_TSEO, A_AI, A_SEO],
     'showIfAny': [[{'field': 'semantic_seo', 'in': [True]}], [{'field': 'geo_aio', 'in': [True]}]],
     'explanation': "Arama motorlarının ve yapay zekâ sistemlerinin markayı tek bir varlık olarak tanıması için yapısal verideki kuruluş "
                    "kimliği (@id) ve markanın başka yerlerdeki resmî kayıtlarına verilen sameAs bağlantıları.",
     'scenario': "Markasının doğru tanınmasını, adının başka işletmelerle karışmamasını isteyen her site; özellikle yapay zekâ "
                 "aramalarında görünmek isteyenler.",
     'example': "Organization yapısal verisinde tek @id ve sameAs: LinkedIn, Instagram, Google Haritalar profili, Wikidata kaydı.",
     'rule': "Kuruluş ve kişi kimlikleri yapısal veride şu kurallarla bağlanır: {labels}. sameAs'e yalnız markanın kontrol ettiği ya da "
             "onu doğrudan anlatan resmî, herkese açık adresler yazılır; liste Ortak Bilgiler değişince güncellenir.",
     'recommend': [
         {'field': 'seo_level', 'map': {'Advanced': ENT_ALL, 'Standard': ['org_id', 'social', 'places', 'stores'], 'Basic': ['org_id', 'social']}},
         {'field': 'local_seo', 'map': {'true': ['places']}},
     ],
     'options': ENT},
    # ---- Yerel SEO
    {'id': 'local_nap', 'section': 'local', 'after': 'location_pages_type', 'type': 'multiselect',
     'label': 'Ad, Adres ve Telefon (NAP) Tutarlılığı', 'en': 'Name, Address & Phone (NAP) Consistency', 'agents': [A_SEO, A_TSEO, A_DEV],
     'showIf': [{'field': 'local_seo', 'in': [True]}],
     'explanation': "İşletme adı, adresi ve telefonunun (NAP) site, harita profilleri ve dizinlerde aynı ve güncel olması için uygulanacak "
                    "kurallar. Tutarsız bilgi hem müşteriyi yanlış yere götürür hem harita sonuçlarında güveni düşürür.",
     'scenario': "Fiziksel adresi ya da hizmet bölgesi olan, haritadan bulunan her işletme.",
     'example': "Adres Ortak Bilgiler'de bir kez yazılır; alt bilgi, iletişim sayfası, şube sayfası ve yapısal veri aynı değeri gösterir.",
     'rule': "Ad, adres ve telefon (NAP) şu kurallarla yönetilir: {labels}.",
     'recommend': [
         {'field': 'local_seo', 'map': {'true': ['single_source', 'same_format', 'every_page', 'click', 'map', 'schema']}},
         {'field': 'location_pages', 'map': {'true': ['schema', 'change_list']}},
         {'field': 'gbp', 'map': {'true': ['special_hours']}},
     ],
     'options': NAP},
    {'id': 'local_listings', 'section': 'local', 'after': 'local_nap', 'type': 'multiselect',
     'label': 'Harita ve Yerel Dizin Kayıtları', 'en': 'Map & Local Directory Listings', 'agents': [A_SEO, A_TSEO],
     'showIf': [{'field': 'local_seo', 'in': [True]}],
     'explanation': "İşletmenin hangi harita ve yerel dizin platformlarında sahiplenilmiş, doğrulanmış profille yer alacağı ve bu kayıtların "
                    "nasıl izleneceği.",
     'scenario': "Müşterisi haritadan, sesli asistandan ya da sektör rehberinden gelen işletmeler.",
     'example': "Google, Apple, Bing ve Yandex'te doğrulanmış profil; kayıt envanterinde her platformun yöneticileri ve son kontrol tarihi.",
     'rule': "İşletme şu harita ve dizin platformlarında sahiplenilmiş ve doğrulanmış kayıtla yer alır: {labels}. Bütün kayıtlarda bilgiler "
             "Ortak Bilgiler'le aynıdır ve kayıtlar şirket hesaplarına bağlıdır.",
     'recommend': [
         {'field': 'operating_region', 'map': {'local': ['google', 'apple', 'bing', 'yandex', 'inventory'],
                                               'city': ['google', 'apple', 'bing', 'yandex', 'inventory'],
                                               'region': ['google', 'apple', 'bing', 'inventory']}},
         {'field': 'gbp', 'map': {'true': ['google']}},
         {'field': 'location_pages', 'map': {'true': ['inventory', 'duplicates']}},
     ],
     'options': LST},
    {'id': 'local_reviews', 'section': 'local', 'after': 'local_listings', 'type': 'multiselect',
     'label': 'Müşteri Yorumları Yönetimi', 'en': 'Customer Review Management', 'agents': [A_REP, A_CMP, A_SEO],
     'showIfAny': [[{'field': 'local_seo', 'in': [True]}], [{'field': 'gbp', 'in': [True]}]],
     'explanation': "Harita profillerindeki ve sitedeki müşteri yorumlarının nasıl isteneceği, yanıtlanacağı, izleneceği ve sitede nasıl "
                    "gösterileceği. Platform kurallarına aykırı yorum toplama profilin askıya alınmasına ve yorumların silinmesine yol açar.",
     'scenario': "Yorumları satışını doğrudan etkileyen restoran, klinik, otel, hizmet işletmesi gibi yerel işletmeler.",
     'example': "Her randevudan sonra aynı yorum isteği gönderilir; olumsuz yoruma 2 iş günü içinde kişisel veri yazılmadan yanıt verilir; "
                "haftalık raporda yanıtsız yorumlar listelenir.",
     'rule': "Müşteri yorumları şu kurallarla yönetilir: {labels}.",
     'recommend': [
         {'field': 'local_seo', 'map': {'true': ['ask_all', 'no_incentive', 'no_conflict', 'respond', 'report', 'monitor']}},
         {'field': 'gbp', 'map': {'true': ['ask_all', 'no_incentive', 'no_conflict', 'respond', 'report']}},
     ],
     'options': REV},
    # ---- Erişilebilirlik
    {'id': 'a11y_content', 'section': 'accessibility', 'after': 'keyboard', 'type': 'multiselect',
     'label': 'İçerik ve Medya Erişilebilirliği', 'en': 'Content & Media Accessibility', 'agents': [A_DEV, A_UI, A_ED],
     'showIf': WSET,
     'explanation': "Görsel, video, dil, bağlantı, renk, yakınlaştırma ve belgelerde WCAG başarı ölçütlerinin nasıl uygulanacağı. Seçilen "
                    "WCAG seviyesinin içerikteki karşılığıdır; editörlerin ve tasarımcıların uyacağı kurallardır.",
     'scenario': "WCAG seviyesi belirlenmiş her proje.",
     'example': "Panelde görsel yüklerken alternatif metin zorunlu; videoda altyazı; fiyat listesi PDF'i HTML olarak da var.",
     'rule': "İçerik ve medya erişilebilirliği şu kurallarla sağlanır: {labels}.",
     'recommend': [{'field': 'wcag', 'map': {'2.2 AA': CNT_ALL, '2.2 AAA': CNT_ALL, '2.1 AA': CNT_21}}],
     'options': CNT},
    {'id': 'a11y_interaction', 'section': 'accessibility', 'after': 'a11y_content', 'type': 'multiselect',
     'label': 'Etkileşim, Form ve Hareket Erişilebilirliği', 'en': 'Interaction, Form & Motion Accessibility', 'agents': [A_DEV, A_UI],
     'showIf': WSET,
     'explanation': "Formlar, giriş, odak, sürükleme, hareket, süre sınırları, durum iletileri ve özel bileşenlerde WCAG başarı ölçütlerinin "
                    "uygulanması. Klavye & Odak Yönetimi kararını tamamlar.",
     'scenario': "Form, üyelik, sepet, slayt ya da özel arayüz bileşeni olan her proje.",
     'example': "Hatalı form gönderiminde başta bağlantılı hata özeti; parola alanına yapıştırma serbest; slaytta Durdur düğmesi.",
     'rule': "Etkileşim, form ve hareket erişilebilirliği şu kurallarla sağlanır: {labels}.",
     'recommend': [{'field': 'wcag', 'map': {'2.2 AA': INT_ALL, '2.2 AAA': INT_ALL, '2.1 AA': INT_21}}],
     'options': INT},
    {'id': 'a11y_testing', 'section': 'accessibility', 'after': 'a11y_interaction', 'type': 'multiselect',
     'label': 'Erişilebilirlik Testi', 'en': 'Accessibility Testing', 'agents': [A_TEST, A_DEV],
     'showIf': WSET,
     'explanation': "Erişilebilirliğin nasıl doğrulanacağı: otomatik tarama, Lighthouse, elle klavye ve ekran okuyucu testi, editör kontrolü, "
                    "kullanıcı testi ve bağımsız denetim. Otomatik araçlar ölçütlerin yalnız bir kısmını denetleyebilir; elle test gerekir.",
     'scenario': "WCAG seviyesi belirlenmiş her proje; ihale ya da sözleşmede uyum kanıtı isteniyorsa özellikle.",
     'example': "CI'da axe-core taraması, her sürümde klavye ve NVDA testi, yılda bir bağımsız denetim raporu.",
     'rule': "Erişilebilirlik şu yöntemlerle test edilir: {labels}. Sonuçlar sürüm notuna ve erişilebilirlik beyanına yansıtılır.",
     'recommend': [{'field': 'wcag', 'map': {'2.2 AA': ['axe_ci', 'lighthouse', 'keyboard', 'screen_reader', 'zoom', 'cms_check'],
                                             '2.2 AAA': TST_ALL,
                                             '2.1 AA': ['axe_ci', 'lighthouse', 'keyboard', 'screen_reader', 'zoom', 'cms_check']}},
                   {'field': 'project_type', 'map': {'Government': ['user_test', 'audit']}}],
     'options': TST},
    {'id': 'a11y_statement', 'section': 'accessibility', 'after': 'a11y_testing', 'type': 'select',
     'label': 'Erişilebilirlik Beyanı ve Geri Bildirim', 'en': 'Accessibility Statement & Feedback', 'agents': [A_DEV, A_LAW],
     'showIf': WSET,
     'explanation': "Sitenin erişilebilirlik hedefini, uyum durumunu ve bilinen eksiklerini açıklayan beyan sayfasının yayımlanıp "
                    "yayımlanmayacağı ve ziyaretçilerin erişim sorunlarını nasıl bildireceği.",
     'scenario': "Kamu kurumu, büyük kurumsal site, e-ticaret ve AB'deki tüketicilere hizmet veren siteler.",
     'example': "Alt bilgide “Erişilebilirlik” bağlantısı; beyan sayfasında hedef seviye, bilinen eksikler ve geri bildirim formu.",
     'rule': "Erişilebilirlik beyanı: {label}.",
     'recommend': [{'field': 'wcag', 'map': {'2.2 AA': ['publish'], '2.2 AAA': ['publish'], '2.1 AA': ['publish']}},
                   {'field': 'project_type', 'map': {'Intranet': ['internal'], 'Landing Page': ['internal']}}],
     'options': STMT},
]

GUIDE_ADD = {
    'seo': [
        {'title': 'Google — Yayın tarihleri', 'url': 'https://developers.google.com/search/docs/appearance/publication-dates',
         'note': 'Görünür tarih ve datePublished / dateModified kullanımı.'},
        {'title': 'Google — Üretken yapay zekâ içeriği', 'url': 'https://developers.google.com/search/docs/fundamentals/using-gen-ai-content',
         'note': 'Değer katmadan çok sayıda sayfa üretmek ölçekli içerik kötüye kullanımı spam politikasına aykırıdır.'},
        {'title': 'Google — Kuruluş (Organization) yapısal verisi', 'url': 'https://developers.google.com/search/docs/appearance/structured-data/organization',
         'note': 'Kuruluş bilgileri, logo ve sameAs ile resmî profiller.'},
        {'title': 'schema.org — sameAs', 'url': 'https://schema.org/sameAs',
         'note': 'Varlığın kimliğini açıkça gösteren başvuru sayfalarının adresi.'},
        {'title': 'Wikidata — Kayda değerlik', 'url': 'https://www.wikidata.org/wiki/Wikidata:Notability',
         'note': 'Kayıt açmak için ciddi ve herkese açık kaynaklarla tanımlanabilirlik şartı.'},
        {'title': 'Wikipedia — Çıkar çatışması', 'url': 'https://en.wikipedia.org/wiki/Wikipedia:Conflict_of_interest',
         'note': 'Kuruluşların kendi maddelerini doğrudan düzenlemesi kesinlikle önerilmez; öneri tartışma sayfasına yazılır.'},
    ],
    'local': [
        {'title': 'Google Haritalar — Yasaklanan ve kısıtlanan içerik', 'url': 'https://support.google.com/contributionpolicy/answer/7400114',
         'note': 'Teşvikli yorum, yalnız olumlu yorum toplama, olumsuz yorumu engelleme ve çıkar çatışması yasaktır.'},
        {'title': 'Google — Yorum snippet yapısal verisi', 'url': 'https://developers.google.com/search/docs/appearance/structured-data/review-snippet',
         'note': 'LocalBusiness / Organization için kendi hakkındaki (self-serving) yorumlar zengin sonuç almaz.'},
        {'title': 'Apple Business', 'url': 'https://business.apple.com/',
         'note': 'İşletmenin Apple Haritalar, Siri ve Apple uygulamalarındaki bilgilerini yönetme.'},
        {'title': 'Bing Places for Business', 'url': 'https://www.bingplaces.com/',
         'note': 'Bing Haritalar ve Microsoft ürünlerinde işletme kaydı; Google profilinden içe aktarma.'},
        {'title': 'Yandex İşletme', 'url': 'https://yandex.com.tr/sprav/',
         'note': 'Yandex Haritalar ve Yandex Arama’da ücretsiz işletme profili (Türkiye).'},
    ],
    'accessibility': [
        {'title': 'W3C — WCAG 2.2’deki yenilikler', 'url': 'https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/',
         'note': '2.4.11, 2.5.7, 2.5.8, 3.2.6, 3.3.7, 3.3.8 ve kaldırılan 4.1.1.'},
        {'title': 'W3C — Hedef Boyutu (Asgari) 2.5.8', 'url': 'https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html',
         'note': 'Hedefler en az 24×24 CSS pikseli ya da yeterli boşluk.'},
        {'title': 'W3C — Erişilebilir Kimlik Doğrulama 3.3.8', 'url': 'https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html',
         'note': 'Girişte bilişsel test tek yol olamaz; yapıştırma ve parola yöneticisi.'},
        {'title': 'W3C — Yeniden Akış 1.4.10', 'url': 'https://www.w3.org/WAI/WCAG22/Understanding/reflow.html',
         'note': '320 CSS pikseli genişlikte yatay kaydırmasız içerik.'},
        {'title': 'W3C — Görsel olmayan içerik 1.1.1', 'url': 'https://www.w3.org/WAI/WCAG22/Understanding/non-text-content.html',
         'note': 'Alternatif metin ve süs görselleri.'},
        {'title': 'W3C — ARIA Yazım Pratikleri (APG)', 'url': 'https://www.w3.org/WAI/ARIA/apg/',
         'note': 'Modal, sekme, menü gibi bileşenlerin rol, durum ve klavye kalıpları.'},
        {'title': 'W3C — Erişilebilirlik beyanı hazırlama', 'url': 'https://www.w3.org/WAI/planning/statements/',
         'note': 'Beyanın içeriği ve beyan üreteci.'},
        {'title': 'W3C — Erişilebilirliği değerlendirme', 'url': 'https://www.w3.org/WAI/test-evaluate/',
         'note': 'Kolay kontroller, araç seçimi, WCAG-EM ve kullanıcı katılımı.'},
        {'title': 'axe-core', 'url': 'https://github.com/dequelabs/axe-core',
         'note': 'CI’da otomatik erişilebilirlik taraması için açık kaynak motor.'},
        {'title': 'Avrupa Komisyonu — Avrupa Erişilebilirlik Yasası', 'url': 'https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/union-equality-strategy-rights-persons-disabilities-2021-2030/european-accessibility-act_en',
         'note': 'Kapsamdaki ürün ve hizmetler (e-ticaret dahil).'},
    ],
}

PART = {'field_set': FIELD_SET, 'fields_into': FIELDS_INTO, 'guide_add': GUIDE_ADD}
