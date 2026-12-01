# -*- coding: utf-8 -*-
"""Yapısal Veri (Schema) bölümü geliştirmesi (2026-11-29, kullanıcı isteği: "Schema türleri ilan platformuna uymuyor,
Schema türleri için gerekli geliştirmeleri detaylı şekilde yap, verilen kararlara göre türler seçilebilmeli").

Kullanım: python3 -I docs/schema/kaynak.py  →  docs/schema/schema.json
Sonra:    python3 -I docs/schema/schema_ekle.py web-proje-gelistirme.html docs/schema/schema.json

Doğrulanan kaynaklar (2026-11-29):
- Google yapısal veri galerisi (son güncelleme 2026-10-16): Article, Breadcrumb, Carousel (yalnız Recipe, Course list,
  Restaurant, Movie ile), Course list, Dataset, Discussion forum, Education Q&A, Employer aggregate rating, Event,
  Image metadata, Job posting, Local business, Math solver, Movie, Organization, Product, Profile page, Q&A, Recipe,
  Review snippet, Software app, Speakable, Subscription and paywalled content, Vacation rental, Video.
- Google blog 2025-06-12 "Simplifying the search results page": Book Actions, Course Info, Claim Review, Estimated Salary,
  Learning Video, Special Announcement, Vehicle Listing Google Arama'dan kaldırıldı.
- Google değişiklik günlüğü: site içi arama kutusu (sitelinks search box) 2024-11-29'da kaldırıldı; SSS (FAQ) zengin sonucu
  2026-05-07'den beri gösterilmiyor; satıcı düzeyindeki iade politikası Organization altında tanımlanır (2025-07-11).
- Google iş ilanı (Job posting) bölge listesinde ve etkinlik (Event) bölge / dil listesinde Türkiye yok.
- Google Course list: yalnız İngilizce. Vacation rental: yalnız Hotel Center erişimi olan, Erken Erişim Programı'na kabul
  edilmiş siteler. Product: satın alınamayan sayfada ürün snippet'i, satın alınabilen sayfada satıcı listesi
  (merchant listing); itemCondition UsedCondition örneği. Review snippet: Organization / LocalBusiness yalnız başka kurumlar
  hakkında değerlendirme toplayan sitelerde (self-serving). Profile page geçerli / geçersiz kullanımlar. QAPage yalnız
  kullanıcıların yanıt yazabildiği sayfalarda. Yapısal veri politikaları: görünmeyen içerik işaretlenmez, süresi geçmiş
  içerik için zengin sonuç gösterilmez.
- schema.org (V30.1, 2026-09-16): RealEstateListing (datePosted, leaseLength), Accommodation (floorSize, numberOfRooms,
  numberOfBedrooms, numberOfBathroomsTotal, amenityFeature, yearBuilt), Car / Vehicle (vehicleModelDate, productionDate,
  mileageFromOdometer, fuelType, vehicleTransmission, bodyType, color, brand, model, vehicleIdentificationNumber),
  Offer (businessFunction, availability, itemCondition, validThrough), OfferItemCondition (New / Used / Refurbished /
  Damaged), JobPosting (datePosted, validThrough, hiringOrganization, jobLocationType, applicantLocationRequirements,
  employmentType, baseSalary).
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru'
TSEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani'
DEV = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'
KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'


def o(v, l, ex, sc, eg, rd=None):
    x = {'value': v, 'label': l, 'rule': l + ' kullanılacaktır.', 'scenario': sc, 'example': eg, 'explanation': ex}
    if rd:
        x['ruleDetail'] = rd
    return x


# ---------------------------------------------------------------- Schema Türleri (schema_types)
# Var olan seçeneklerde yalnız verilen anahtarlar değişir (değer ve etiket aynı kalır, kayıtlı seçimler korunur).
# Sıra: var olan 13 seçeneğin kendi aralarındaki sırası korunur (kural metnindeki tür sırası değişmesin diye).
TYPES = [
    {'value': 'Organization', 'ruleDetail': 'Organization site genelinde tek bir @id ile (ör. https://alanadi/#organization) ana sayfada ya da Hakkımızda sayfasında bir kez tanımlanır: name, legalName, url, logo, contactPoint, address, sameAs (sosyal hesaplar); diğer türlerdeki publisher, seller, provider ve hiringOrganization bu @id\'ye bağlanır. Mağazanın iade politikası varsa MerchantReturnPolicy Organization altında tanımlanır.'},
    {'value': 'WebSite', 'ruleDetail': 'WebSite ana sayfada name, alternateName ve url ile tanımlanır (Google site adını buradan okur). Site içi arama kutusu için SearchAction eklenmez; Google bu görünümü Kasım 2024\'te kaldırdı.'},
    {'value': 'WebPage', 'ruleDetail': 'WebPage ve alt türleri (AboutPage, ContactPage, CollectionPage, SearchResultsPage) sayfanın türünü, inLanguage, datePublished / dateModified ve breadcrumb bağlantısını verir; Google\'da ayrı bir zengin sonucu yoktur.'},
    {'value': 'BreadcrumbList', 'ruleDetail': 'BreadcrumbList ana sayfa dışındaki her sayfada, sayfada görünen sayfa yoluyla aynı sırada üretilir (ListItem: position, name, item); ürün ve ilan sayfalarında kategori yolu yazılır (ör. Emlak › Satılık › Daire › Kadıköy).'},
    o('ImageObject', 'ImageObject',
      'Sitenin hak sahibi olduğu görsellerin yaratıcısını, telif ve lisans bilgisini tanımlar. Google Görseller bu bilgiyi görselin yanında gösterebilir (Image metadata).',
      'Fotoğrafçı, ajans, illüstratör ya da özgün ürün / ilan fotoğrafları üreten siteler; görsellerin izinsiz kullanımını azaltmak isteyenler.',
      'Bir fotoğrafçının portfolyosundaki her görselde fotoğrafçının adı, "© 2026 Ad Soyad" telif notu ve lisans sayfasının bağlantısı yapısal veride yer alır.',
      'ImageObject yalnız sitenin hak sahibi olduğu görsellerde creator, creditText, copyrightNotice, license ve acquireLicensePage ile kullanılır; başkasına ait görsel için lisans bilgisi yazılmaz.'),
    {'value': 'Article', 'ruleDetail': 'Article / BlogPosting / NewsArticle: headline, image (farklı en-boy oranlarında en az bir görsel), datePublished, dateModified, author (Person ya da Organization, url\'si ile) ve publisher (Organization @id) yazılır; metin sayfada görünür.'},
    {'value': 'NewsArticle', 'ruleDetail': 'NewsArticle yalnız haber ve basın bülteni sayfalarında kullanılır; yayın tarihi ve yer bilgisi sayfada görünür, Article kuralları geçerlidir.'},
    {'value': 'BlogPosting', 'ruleDetail': 'BlogPosting blog yazılarında kullanılır; Article kuralları geçerlidir, yazar Person @id\'si yazar profil sayfasına (ProfilePage) bağlanır.'},
    {'value': 'Person', 'ruleDetail': 'Person yazar, uzman ya da ekip üyesini name, jobTitle, image, url ve sameAs ile tanımlar; yalnız kişinin sitede görünmesine izin verdiği bilgiler yazılır (KVKK).'},
    o('ProfilePage', 'ProfilePage',
      'Tek bir kişi ya da kurumun (yazar, üye, satıcı, ilan veren, emlak ofisi) profil sayfasını tanımlar; kişi ya da kurum sayfanın ana varlığıdır. Google geçerli kullanım olarak forum / sosyal sitedeki kullanıcı profilini, yazar sayfasını ve çalışan sayfasını sayar.',
      'Blogda yazar sayfaları, forum ve toplulukta üye profilleri, ilan ve pazar yeri platformunda satıcı / ilan veren profilleri varsa.',
      'Bir ilan platformunda galerinin profil sayfası ProfilePage olarak işaretlenir; ana varlık galeri (Organization), sayfada yayındaki ilanları ve üyelik tarihi görünür.',
      'ProfilePage profil sayfasında mainEntity olarak Person ya da Organization ile kullanılır; mağazanın ana sayfasında ya da başka kurumlar hakkındaki değerlendirme sayfalarında kullanılmaz. Bireysel üye ve ilan verenin profilinde yalnız sitede görünen ad / takma ad ve üyelik bilgisi yazılır; telefon ve e-posta yapısal veriye girmez.'),
    {'value': 'LocalBusiness', 'ruleDetail': 'LocalBusiness uygun alt türüyle (Restaurant, Dentist, RealEstateAgent, AutoDealer …) her şube için ayrı sayfada kullanılır: name, address (PostalAddress), telephone, openingHoursSpecification, geo, url, image; bilgiler Google İşletme Profili\'ndeki ve sitede yazanla aynıdır. İşletmenin kendisi hakkındaki değerlendirmeler AggregateRating olarak işaretlenmez; Google kendi hakkındaki (self-serving) değerlendirmeleri yıldız olarak göstermez.'},
    {'value': 'Service', 'ruleDetail': 'Service hizmet sayfalarında name, description, provider (Organization @id), areaServed, serviceType ve varsa Offer (fiyat ya da fiyat aralığı) ile kullanılır; Google\'da ayrı zengin sonucu yoktur. Hizmet ilanı platformunda ilan sayfasının ana varlığıdır.'},
    {'value': 'Product', 'ruleDetail': 'Product iki biçimde kullanılır: satın alınabilen sayfada satıcı listesi (merchant listing) — Offer ile price, priceCurrency (TRY), availability, itemCondition, shippingDetails, hasMerchantReturnPolicy; satın alınamayan sayfada (inceleme, katalog, ilan) ürün snippet\'i — name, image, description, review / aggregateRating. İkinci el ilanlarda itemCondition UsedCondition, RefurbishedCondition ya da DamagedCondition yazılır.'},
    o('ItemList', 'ItemList',
      'Kategori, arama sonucu ve vitrin sayfalarında listelenen öğeleri (ilan, ürün, kurs, mekân) sırasıyla tanımlar. Google\'ın liste carousel\'i yalnız tarif, kurs listesi, restoran ve film için çalışır; ilan ve ürün listelerinde zengin sonuç vermez ama listenin makinelerce anlaşılmasını sağlar.',
      'İlan platformu, e-ticaret, rehber (directory) ve kurs kataloğu gibi kategori ve liste sayfası olan siteler.',
      '"Kadıköy satılık daire" kategori sayfasında görünen 20 ilan ItemList içinde sırasıyla ve her biri kendi ilan sayfasının adresiyle yer alır.',
      'ItemList kategori ve arama sonucu sayfalarında yalnız o sayfada görünen öğelerle üretilir (ListItem: position ve öğenin kendi sayfa adresi); sayfalamada her sayfa kendi öğelerini listeler. İlan ve ürün listeleri için zengin sonuç beklenmez.'),
    o('AggregateRating', 'AggregateRating',
      'Sayfadaki ürün, hizmet, satıcı ya da mekân için toplanan değerlendirmelerin ortalamasını ve sayısını tanımlar (Review ile birlikte). Google yıldızı ürün, yerel işletme, etkinlik, yazılım, tarif, kitap ve film gibi türlerde gösterir.',
      'Sitede gerçek kullanıcı değerlendirmeleri toplanıyorsa: ürün yorumları, pazar yerinde satıcı puanı, rehberde mekân puanı.',
      'Bir pazar yerinde satıcı profilinde "4,7 / 5 · 312 değerlendirme" görünür ve yapısal veride aynı değerlerle yer alır.',
      'AggregateRating yalnız sitede toplanan ve sayfada görünen gerçek değerlendirmelerle kullanılır: ratingValue, ratingCount ya da reviewCount, bestRating. İşletmenin ya da platformun kendisi hakkındaki değerlendirmeler işaretlenmez (self-serving); başka satıcılar ya da işletmeler hakkında toplanan puanlar (pazar yeri, ilan platformu, rehber) onların sayfasında kullanılabilir.'),
    o('MerchantReturnPolicy', 'MerchantReturnPolicy',
      'Mağazanın iade koşullarını (iade süresi, yöntemi, ücreti, geçerli ülke) tanımlar. Google satıcı düzeyindeki iade politikasının Organization altında tanımlanmasını ister; teklif düzeyindeki politika bunun yalnız bir alt kümesini destekler.',
      'Sitede doğrudan satış yapılıyorsa (e-ticaret, pazar yeri).',
      'Organization verisinde "Türkiye, 14 gün, kargo ile iade, iade ücretsiz" bilgisi hasMerchantReturnPolicy olarak yer alır; ürün sayfalarındaki teklifler buna bağlanır.',
      'MerchantReturnPolicy Organization altında hasMerchantReturnPolicy olarak tanımlanır: applicableCountry TR, returnPolicyCategory, merchantReturnDays, returnMethod, returnFees; değerler mesafeli satış sözleşmesi ve iade sayfasıyla aynıdır.'),
    {'value': 'VideoObject', 'ruleDetail': 'VideoObject videonun bulunduğu sayfada name, description, thumbnailUrl, uploadDate, duration ve contentUrl ya da embedUrl ile kullanılır; video sayfanın ana içeriğidir.'},
    {'value': 'FAQPage',
     'explanation': 'Sayfadaki sık sorulan soruları ve yanıtlarını soru-cevap çiftleri olarak tanımlar. Google SSS (FAQ) zengin sonucunu 7 Mayıs 2026\'dan beri göstermiyor; işaretleme yine de soru ve yanıtların makinelerce net okunmasına yardım eder.',
     'ruleDetail': 'FAQPage yalnız sayfada görünen soru ve yanıtlar için kullanılır; Google SSS zengin sonucunu 7 Mayıs 2026\'dan beri göstermediği için zengin sonuç beklentisiyle eklenmez. Kullanıcıların yanıt yazabildiği sayfalarda QAPage kullanılır.'},
    o('QAPage', 'QAPage',
      'Tek bir soruyu ve kullanıcıların yazdığı yanıtları tanımlar. Google yalnız kullanıcıların yanıt ekleyebildiği sayfalarda kabul eder; sitenin kendi yazdığı SSS sayfaları için değildir.',
      'Destek topluluğu, forum ya da kullanıcıların soru sorup yanıtladığı bilgi platformu varsa.',
      'Bir yazılım firmasının destek topluluğunda "Faturayı nasıl indiririm?" sorusunun sayfasında soru, kabul edilen yanıt ve diğer yanıtlar işaretlenir.',
      'QAPage yalnız kullanıcıların yanıt yazabildiği soru sayfalarında kullanılır: mainEntity Question, acceptedAnswer ve suggestedAnswer, answerCount, author, dateCreated; sitenin kendi yazdığı tek yanıtlı SSS sayfasında kullanılmaz.'),
    o('DiscussionForumPosting', 'DiscussionForumPosting',
      'Forum ve topluluk konularını (bir gönderi ve altındaki yorumlar) tanımlar. Google bu içeriği Forumlar görünümünde ve tartışma sonuçlarında kullanır.',
      'Sitede forum, topluluk ya da üyelerin içerik paylaştığı alan varsa.',
      'Bir hobi forumundaki konu sayfasında ilk gönderi, yazarın profil sayfası bağlantısı, tarih ve yanıtlar comment olarak işaretlenir.',
      'DiscussionForumPosting konu sayfası başına bir ana gönderiyle kullanılır: headline ya da text, author (yazarın ProfilePage\'ine bağlı), datePublished, yanıtlar comment olarak.'),
    o('Dataset', 'Dataset',
      'Açık veri ya da indirilebilir veri setlerini tanımlar; Google Dataset Search\'te görünmelerini sağlar.',
      'Kamu kurumu, araştırma kuruluşu, üniversite ya da istatistik yayımlayan siteler.',
      'Bir belediyenin "2026 hava kalitesi ölçümleri" sayfasında veri setinin açıklaması, lisansı ve CSV indirme bağlantısı işaretlenir.',
      'Dataset veri setinin sayfasında name, description, license, creator ve distribution (DataDownload: contentUrl, encodingFormat) ile kullanılır.'),
    o('SoftwareApplication', 'SoftwareApplication',
      'Yazılım, web uygulaması ya da mobil uygulamayı fiyatı, kategorisi, çalıştığı ortam ve puanıyla tanımlar (Google Software app).',
      'SaaS ürünleri, web uygulamaları ve mobil uygulama tanıtım sayfaları.',
      'Bir muhasebe yazılımının ürün sayfasında "Web, iOS, Android · aylık 499 TL · 4,6 / 5" bilgisi yapısal veride yer alır.',
      'SoftwareApplication (WebApplication, MobileApplication) uygulama sayfasında name, operatingSystem, applicationCategory, offers (price; ücretsizse 0) ve aggregateRating ya da review ile kullanılır.'),
    o('RealEstateListing', 'RealEstateListing',
      'Emlak ilanı sayfasının kendisini tanımlar (yayın tarihi, kiralık ilanda kira süresi); ilanın konusu olan taşınmaz Accommodation, fiyat Offer ile verilir. Google\'da emlak ilanı için ayrı zengin sonuç yoktur; işaretleme ilanın makinelerce doğru anlaşılması içindir.',
      'Emlak ilan sitesi, emlak ofisi sitesi ya da satılık / kiralık taşınmaz ilanı yayınlayan ilan platformu.',
      '"Kadıköy\'de 3+1 satılık daire" ilan sayfasında yayın tarihi, 120 m² ve 3 oda bilgisi (Accommodation) ve 8.500.000 TL satış fiyatı (Offer) yapısal veride yer alır.',
      'RealEstateListing emlak ilanı sayfasında datePosted, kiralıkta leaseLength, name ve url ile kullanılır; taşınmaz about / mainEntity olarak Accommodation alt türüyle, fiyat Offer ile (businessFunction satış ya da kiralama, price, priceCurrency TRY) verilir. Taşınmaz Ticareti Hakkında Yönetmelik\'in ilanda istediği bilgiler sayfada görünür; yapısal veriye yalnız görünen bilgiler girer.'),
    o('Accommodation', 'Accommodation',
      'Taşınmazın kendisini (daire, ev, oda, villa) metrekare, oda ve banyo sayısı, yapım yılı ve özellikleriyle tanımlar. Emlak ve günlük kiralık ilanlarında ilanın konusudur.',
      'Emlak ve konaklama ilanları; satılık / kiralık daire, ev, villa ya da günlük kiralık ev sayfaları.',
      'Bir daire ilanında Apartment türüyle 120 m², 3 yatak odası, 2 banyo, 2015 yapım ve "otopark, asansör" özellikleri işaretlenir.',
      'Accommodation uygun alt türüyle (Apartment, House, SingleFamilyResidence, Room …) floorSize (MTK — metrekare), numberOfRooms, numberOfBedrooms, numberOfBathroomsTotal, yearBuilt, amenityFeature ve address ile kullanılır; bireysel ilanlarda adres il, ilçe ve mahalle düzeyinde kalır.'),
    o('Car', 'Car',
      'Taşıt ilanındaki aracı marka, model, model yılı, kilometre, yakıt, vites ve durumuyla tanımlar. Google taşıt ilanı (vehicle listing) zengin sonucunu 2025\'te kaldırdı; işaretleme makinelerin ilanı doğru anlaması içindir.',
      'Galeri, bayi, ikinci el taşıt ilan sitesi ya da taşıt kategorisi olan ilan platformu.',
      '"2019 model, 85.000 km, dizel, otomatik" bir araç ilanında bu bilgiler ve 1.250.000 TL fiyat (Offer, UsedCondition) yapısal veride yer alır.',
      'Car (Vehicle) taşıt ilanında name, brand, model, vehicleModelDate ya da productionDate, mileageFromOdometer (KMT), fuelType, vehicleTransmission, bodyType, color, itemCondition ve Offer (price, priceCurrency TRY) ile kullanılır; şasi numarası (vehicleIdentificationNumber) yalnız ilanda görünüyorsa yazılır. Motorlu Kara Taşıtlarının Ticareti Hakkında Yönetmelik\'in ilanda istediği bilgiler sayfada görünür.'),
    o('JobPosting', 'JobPosting',
      'İş ilanını pozisyon, işveren, konum, çalışma biçimi, ücret ve son başvuru tarihiyle tanımlar. Google\'ın iş arama deneyimi Kasım 2026 itibarıyla Türkiye\'de açık değil; işaretleme yine de ilanın makinelerce doğru anlaşılmasını sağlar.',
      'Kariyer sayfası olan şirketler, iş ilanı portalları ya da iş kategorisi olan ilan platformları.',
      '"Kıdemli Muhasebe Uzmanı — İstanbul, tam zamanlı" ilanında işveren, yayın tarihi, son başvuru tarihi ve hibrit çalışma bilgisi yapısal veride yer alır.',
      'JobPosting iş ilanı sayfasında title, description, datePosted, validThrough, hiringOrganization (Organization), jobLocation (Place + PostalAddress) ya da uzaktan işte jobLocationType TELECOMMUTE ve applicantLocationRequirements, employmentType ve varsa baseSalary ile kullanılır; ilan kapanınca işaretleme ya da sayfa kaldırılır. Google iş arama deneyimi Türkiye\'de açık olmadığı için zengin sonuç sözü verilmez.'),
    o('VacationRental', 'VacationRental',
      'Günlük / tatil kiralık konutu tanımlar. Google bu görünümü yalnız Hotel Center erişimi olan ve Erken Erişim Programı\'na kabul edilmiş sitelere açar; kabul yoksa günlük kiralık ilanlar Accommodation ve Offer ile işaretlenir.',
      'Google ile çalışan büyük tatil kiralama platformları.',
      'Programa kabul edilmiş bir platformda villa sayfası kapasite, yatak odası sayısı, konum ve puanla işaretlenir.',
      'VacationRental yalnız Google Hotel Center erişimi ve Erken Erişim Programı kabulü varsa kullanılır: containsPlace Accommodation (occupancy, numberOfBedrooms …), address, geo, image, aggregateRating; kabul yoksa Accommodation ve Offer kullanılır.'),
    o('Event', 'Event',
      'Etkinliği tarih, saat, yer ya da çevrim içi bağlantı, durum, bilet ve düzenleyiciyle tanımlar. Google\'ın etkinlik arama deneyimi Türkiye\'de açık değil; işaretleme etkinliğin makinelerce doğru anlaşılmasını sağlar.',
      'Konferans, webinar, konser, eğitim ya da fuar duyurusu yapan siteler.',
      '"Dijital Pazarlama Zirvesi, 12 Mart 2027 10:00, İstanbul" sayfasında tarih, yer, bilet fiyatı ve düzenleyici işaretlenir; erteleme olursa durum güncellenir.',
      'Event etkinlik sayfasında name, startDate (saat dilimiyle), endDate, location (Place + PostalAddress ya da VirtualLocation), eventAttendanceMode, eventStatus (iptal / erteleme), offers, organizer ve image ile kullanılır; geçmiş etkinliklerin işaretlemesi güncel tutulur.'),
    o('Course', 'Course',
      'Eğitim ve kursları adı, açıklaması ve veren kurumla tanımlar. Google\'ın kurs listesi carousel\'i yalnız İngilizce sonuçlarda çalışır; kurs bilgisi (Course info) zengin sonucu 2025\'te kaldırıldı.',
      'Online eğitim, akademi ya da kurs kataloğu olan siteler.',
      'Bir akademinin kurs kataloğu sayfasında ItemList içinde her kurs adı, kısa açıklaması ve sağlayıcı kurumla işaretlenir.',
      'Course kurs sayfasında name, description ve provider (Organization) ile, kurs listesi sayfasında ItemList ile kullanılır; Google kurs listesi görünümü yalnız İngilizce sonuçlarda olduğu için Türkçe sayfalarda zengin sonuç beklenmez.'),
    # ---- 2026-12-01 (Cortex Geliştirme Talimatı B22): schema.org'da var olduğu doğrulanan türler. OfficeBuilding schema.org'da yok,
    # ProfessionalService kullanımdan kalktı (schema.org: "deprecated due to confusion with Service"), SearchAction Google'da kaldırıldı
    # (WebSite kuralı), Offer / GeoCoordinates / PostalAddress alt nesnedir (ilgili türlerin kurallarında) — bunlar eklenmedi.
    o('CollectionPage', 'CollectionPage',
      'Birden çok içeriği listeleyen sayfanın (kategori, lokasyon, etiket sayfası) türünü belirtir; Google\'da ayrı zengin sonucu yoktur.',
      'Kategori ve lokasyon sayfaları olan ilan, blog ve katalog siteleri.',
      '"İzmir Kiralık Ofisler" sayfası CollectionPage; içindeki ilanlar ItemList ile listelenir.',
      'CollectionPage kategori / lokasyon / etiket sayfalarında WebPage yerine kullanılır; listelenen kayıtlar mainEntity olarak ItemList ile verilir.'),
    o('Place', 'Place',
      'Fiziksel bir yeri (bina, iş merkezi, semt) adresi ve koordinatıyla tanımlar; ilan ve etkinliklerde konum olarak bağlanır.',
      'İlanların bir binaya / iş merkezine bağlandığı ya da yer sayfaları olan siteler.',
      'Bir iş merkezi sayfası Place olarak adres (PostalAddress) ve koordinatla (GeoCoordinates) işaretlenir; o binadaki ilanlar containedInPlace ile buna bağlanır.',
      'Place yer sayfasında name, address (PostalAddress), geo (GeoCoordinates) ile kullanılır; kişisel adres yazılmaz, ilanlar containedInPlace ile bağlanır.'),
    o('ShoppingCenter', 'ShoppingCenter',
      'Alışveriş merkezini (AVM) yerel işletme alt türü olarak tanımlar.',
      'AVM sayfaları ya da AVM içindeki mağaza / ofis ilanları olan siteler.',
      'Bir AVM sayfası ShoppingCenter olarak adres, çalışma saatleri ve iletişimle işaretlenir.',
      'ShoppingCenter AVM sayfasında name, address, geo, openingHoursSpecification ile kullanılır; içindeki birimler containedInPlace ile bağlanır.'),
    o('RealEstateAgent', 'RealEstateAgent',
      'Emlak ofisini / danışmanını yerel işletme alt türü olarak tanımlar.',
      'Emlak ofislerinin profil sayfaları olan ilan platformları ve emlak ofisi siteleri.',
      'Emlak ofisinin profil sayfası RealEstateAgent olarak adres, telefon ve yetki belgesi numarasıyla işaretlenir; ofisin ilanları offeredBy ile bağlanır.',
      'RealEstateAgent emlak ofisi profilinde name, address, telephone, url ile kullanılır; yetki belgesi numarası sayfada görünür ve identifier olarak yazılır, bireysel danışmanın kişisel verisi izinsiz yazılmaz.'),
    o('CourseInstance', 'CourseInstance',
      'Bir kursun belirli bir dönemini / oturumunu (tarih, biçim, eğitmen) tanımlar; Course içinde hasCourseInstance olarak verilir.',
      'Kursları belirli tarihlerde açılan eğitim siteleri.',
      '"Excel İleri Düzey — 3 Mart 2027, online" oturumu CourseInstance olarak courseMode ve courseSchedule ile işaretlenir.',
      'CourseInstance Course içinde hasCourseInstance olarak courseMode (online / yüz yüze), courseSchedule ya da startDate / endDate ve instructor ile kullanılır.'),
    o('Review', 'Review',
      'Tek bir değerlendirmeyi (yazar, puan, metin) tanımlar. Google, işletmenin kendi sitesinde kendisi hakkında topladığı değerlendirmeleri (self-serving) yıldızlı sonuç olarak göstermez.',
      'Ürün, kurs ya da ilan sayfalarında kullanıcı yorumları olan siteler.',
      'Bir kurs sayfasındaki öğrenci yorumu Review olarak author, reviewRating ve reviewBody ile işaretlenir.',
      'Review yalnız sayfada görünen gerçek değerlendirmelerde author, reviewRating, reviewBody ve datePublished ile kullanılır; işletmenin kendisi hakkındaki değerlendirmeler zengin sonuç için işaretlenmez, sahte ya da teşvikli yorum yazılmaz.'),

]

TYPES_FIELD = {
    'explanation': 'Sayfalardaki bilgilerin (kurum, sayfa yolu, makale, ürün, hizmet, ilan, iş ilanı, etkinlik, video …) arama motorlarına ve yapay zekâ sistemlerine hangi schema.org türleriyle tanıtılacağını belirler. Öneriler Proje Türü, Ek Modüller, yerel SEO, blog, video ve ilan mevzuatı kararlarından gelir; liste gruplara ayrılmıştır ve "Kararlarınıza uygun" süzgeci yalnız önerilen türleri gösterir.',
    'scenario': 'Sitede ürün, blog, şube ya da ilan sayfası gibi farklı sayfa şablonları varsa; her şablonun makinelere doğru türle tanıtılması gerektiğinde. İlan platformunda ilan sayfası, kategori sayfası ve satıcı profili ayrı türler ister.',
    'example': 'Bir emlak ilan sitesinde RealEstateListing ve Accommodation ilan sayfasında metrekareyi, oda sayısını ve fiyatı; ItemList kategori sayfasındaki ilanları; ProfilePage emlak ofisinin profilini; BreadcrumbList "Emlak › Satılık › Daire › Kadıköy" yolunu işaretler.',
    'rule': 'Yapısal veride şu schema.org türleri kullanılacaktır: {labels}. Her tür yalnız ilgili sayfa şablonunda, sayfada görünen bilgiyle birebir aynı içerikle üretilir; Google\'ın zengin sonuç göstermediği ya da Türkiye\'de sunmadığı türler makinelerin içeriği doğru anlaması için kullanılır, zengin sonuç sözü verilmez.',
    'recommend': [
        {'field': 'project_type', 'map': {
            'Corporate Website': ['Organization', 'WebSite', 'WebPage', 'BreadcrumbList', 'Service'],
            'Personal Website': ['Person', 'ProfilePage', 'WebSite'],
            'Portfolio': ['Person', 'WebSite', 'ImageObject', 'BreadcrumbList'],
            'Blog': ['Organization', 'WebSite', 'BlogPosting', 'Person', 'BreadcrumbList'],
            'News Media': ['Organization', 'WebSite', 'NewsArticle', 'Person', 'BreadcrumbList', 'VideoObject'],
            'Landing Page': ['Organization', 'WebPage'],
            'SaaS': ['Organization', 'WebSite', 'SoftwareApplication', 'BreadcrumbList'],
            'Web App': ['Organization', 'WebSite', 'SoftwareApplication'],
            'Portal': ['Organization', 'WebSite', 'BreadcrumbList', 'ProfilePage'],
            'Community': ['WebSite', 'DiscussionForumPosting', 'QAPage', 'ProfilePage'],
            'Marketplace': ['Organization', 'WebSite', 'BreadcrumbList', 'Product', 'ItemList', 'ProfilePage', 'AggregateRating'],
            'E-commerce': ['Organization', 'WebSite', 'BreadcrumbList', 'Product', 'ItemList', 'MerchantReturnPolicy'],
            'B2B Platform': ['Organization', 'WebSite', 'BreadcrumbList', 'Product', 'Service'],
            'Booking': ['Organization', 'WebSite', 'LocalBusiness', 'Service'],
            'Classifieds': ['Organization', 'WebSite', 'BreadcrumbList', 'ItemList', 'Product', 'ProfilePage'],
            'LMS': ['Organization', 'WebSite', 'Course', 'VideoObject', 'BreadcrumbList'],
            'Knowledge Base': ['WebSite', 'Article', 'BreadcrumbList'],
            'Directory': ['WebSite', 'BreadcrumbList', 'ItemList', 'LocalBusiness', 'AggregateRating'],
            'Event': ['Organization', 'WebSite', 'Event'],
            'Nonprofit': ['Organization', 'WebSite', 'Article', 'Event'],
            'Government': ['Organization', 'WebSite', 'BreadcrumbList', 'Article', 'Dataset'],
            'Other': ['Organization', 'WebSite', 'BreadcrumbList'],
        }},
        {'field': 'modules_extra', 'map': {
            'ecommerce': ['Product', 'ItemList', 'MerchantReturnPolicy', 'AggregateRating'],
            'marketplace': ['Product', 'ItemList', 'ProfilePage', 'AggregateRating'],
            'booking': ['LocalBusiness', 'Service'],
            'lms': ['Course', 'VideoObject'],
            'community': ['DiscussionForumPosting', 'ProfilePage'],
            'forum': ['DiscussionForumPosting', 'QAPage', 'ProfilePage'],
            'events': ['Event'],
            'listings': ['ItemList', 'Product', 'ProfilePage'],
            'career': ['JobPosting'],
            'consulting': ['Service', 'Person'],
            'subscription': ['Service'],
        }},
        {'field': 'mk_listing_law', 'map': {'realestate': ['RealEstateListing', 'Accommodation'], 'vehicle': ['Car']}},
        {'field': 'local_seo', 'map': {'true': ['LocalBusiness']}},
        {'field': 'location_pages', 'map': {'true': ['LocalBusiness']}},
        {'field': 'gbp', 'map': {'true': ['LocalBusiness']}},
        {'field': 'mk_blog_cadence', 'map': {k: ['BlogPosting', 'Person'] for k in ['w2_3', 'w1', 'm2', 'm1']}},
        {'field': 'mk_video_on', 'map': {'true': ['VideoObject']}},
    ],
}

# Seçenek listesinde grup süzgeçleri (arayüz: DATA.optGroups; "Kararlarınıza uygun" süzgecini arayüz kendisi ekler).
GROUPS = {
    'temel': ['Site geneli', ['Organization', 'WebSite', 'WebPage', 'CollectionPage', 'BreadcrumbList', 'ImageObject']],
    'icerik': ['İçerik ve topluluk', ['Article', 'NewsArticle', 'BlogPosting', 'Person', 'ProfilePage', 'VideoObject', 'FAQPage', 'QAPage', 'DiscussionForumPosting', 'Dataset', 'Review']],
    'ticaret': ['Ürün, hizmet ve mağaza', ['Product', 'Service', 'ItemList', 'AggregateRating', 'MerchantReturnPolicy', 'SoftwareApplication']],
    'ilan': ['İlan platformu', ['ItemList', 'Product', 'Service', 'RealEstateListing', 'Accommodation', 'Car', 'JobPosting', 'ProfilePage', 'AggregateRating', 'RealEstateAgent', 'Place', 'CollectionPage']],
    'yerel': ['Yerel işletme ve konaklama', ['LocalBusiness', 'RealEstateAgent', 'ShoppingCenter', 'Place', 'Accommodation', 'VacationRental']],
    'egitim': ['Eğitim ve etkinlik', ['Course', 'CourseInstance', 'Event', 'VideoObject']],
}

LISTING_ON = ['ItemList', 'RealEstateListing', 'Accommodation', 'Car', 'JobPosting', 'VacationRental']

FIELDS = [
    {'id': 'schema_listing', 'section': 'schema', 'after': 'schema_types', 'type': 'multiselect',
     'label': 'İlan ve Liste Sayfalarında Yapısal Veri', 'en': 'Listing & List Page Structured Data',
     'agents': [TSEO, DEV, KVKK], 'showIf': [{'field': 'schema_types', 'in': LISTING_ON}],
     'explanation': 'İlan, kategori ve satıcı profili sayfalarında yapısal verinin nasıl üretileceğini belirler: ilan başına ana varlık, fiyat ve teklif alanları, bireysel satıcının kişisel verisinin korunması, konumun hangi düzeyde verileceği, satılan ya da süresi dolan ilanın nasıl işleneceği, liste sayfaları ve satıcı puanı.',
     'scenario': 'İlan platformu, emlak / taşıt / iş ilanı sitesi, pazar yeri ya da rehber (directory) gibi çok sayıda kayıt ve kategori sayfası olan projelerde.',
     'example': 'Bireysel bir satıcının ikinci el bisiklet ilanında yapısal veride fiyat, "Kullanılmış" durumu ve ilçe yer alır; satıcının telefonu ve açık adı yer almaz. İlan satılınca aynı gün stok durumu "Satıldı" yapılır.',
     'rule': 'İlan ve liste sayfalarında yapısal veri şu kurallarla üretilir: {labels}.',
     'recommend': [
         {'field': 'project_type', 'map': {
             'Classifieds': ['main_entity', 'offer', 'seller_privacy', 'location_privacy', 'expiry', 'list_pages', 'autogen'],
             'Marketplace': ['main_entity', 'offer', 'expiry', 'list_pages', 'seller_rating', 'autogen'],
             'Directory': ['main_entity', 'list_pages', 'autogen'],
             'E-commerce': ['list_pages', 'autogen']}},
         {'field': 'mk_listing_law', 'map': {'realestate': ['legal_visible'], 'vehicle': ['legal_visible']}},
         {'field': 'modules_extra', 'map': {'listings': ['main_entity', 'offer', 'seller_privacy', 'location_privacy', 'expiry', 'list_pages'], 'career': ['expiry']}},
     ],
     'options': [
         o('main_entity', 'İlan başına tek ana varlık',
           'Her ilan sayfasında yalnız ilanın konusu (ürün, hizmet, taşınmaz, taşıt ya da iş) ana varlık olarak işaretlenir; benzer ilan önerileri ana varlık sayılmaz.',
           'Bütün ilan platformları; özellikle ilan sayfasında "benzer ilanlar" bölümü olanlar.',
           'Daire ilanında ana varlık RealEstateListing + Accommodation; sayfanın altındaki 6 benzer ilan yalnız bağlantı olarak durur, işaretlenmez.',
           'Her ilan sayfasında tek ana varlık işaretlenir (Product, Service, RealEstateListing + Accommodation, Car ya da JobPosting); ilan numarası identifier ya da sku, yayın tarihi datePosted, başlık, açıklama ve en az bir görsel sayfada görünenle aynıdır.'),
         o('offer', 'Fiyat ve teklif alanları',
           'Fiyatlı ilanlarda fiyat, para birimi, durum (yeni / kullanılmış), stok ve ilanın geçerlilik tarihi teklif (Offer) olarak verilir.',
           'Fiyatı yazılan ilanlar; ikinci el ürün, taşıt, emlak ve hizmet ilanları.',
           'İkinci el bir telefon ilanında price 18500, priceCurrency TRY, itemCondition UsedCondition, availability InStock ve validThrough ilan bitiş tarihi yazılır.',
           'Fiyatlı ilanda Offer: price (ondalık ayırıcı nokta, binlik ayırıcı yok), priceCurrency TRY, availability (InStock, SoldOut …), itemCondition (NewCondition, UsedCondition, RefurbishedCondition, DamagedCondition), businessFunction (satış ya da kiralama) ve validThrough (ilan bitiş tarihi); "fiyat sorunuz" ilanlarında price yazılmaz.'),
         o('seller_privacy', 'Bireysel satıcının kişisel verisi yazılmaz',
           'Kurumsal satıcı (mağaza, emlak ofisi, galeri) kurum olarak işaretlenir; bireysel ilan verenin açık adı, telefonu ve e-postası yapısal veriye yazılmaz.',
           'Bireysel kullanıcıların ilan verebildiği platformlar (KVKK: veri, işlendiği amaçla sınırlı ve ölçülü tutulur).',
           'Galerinin ilanında satıcı "Örnek Otomotiv" (Organization, profil sayfası bağlantısıyla); bireysel ilanda yalnız sitede görünen "Ahmet Y." takma adı.',
           'Offer.seller kurumsal satıcıda Organization (mağaza / ofis / galeri adı ve ProfilePage @id); bireysel ilan verende yalnız sitede görünen ad ya da takma ad yazılır; telefon, e-posta, açık ad ve kimlik bilgisi yapısal veriye girmez.'),
         o('location_privacy', 'Konum il / ilçe / mahalle düzeyinde',
           'Bireysel ilanlarda adres yalnız il, ilçe ve mahalle düzeyinde verilir; açık adres ve koordinat, ilan sahibi sitede açıkça gösterdiyse (ofis, galeri) yazılır.',
           'Ev, araç ve eşya ilanları gibi bireyin yaşadığı yeri açığa çıkarabilecek ilanlar.',
           'Bireysel daire ilanında address yalnız "Kadıköy, İstanbul, Moda Mahallesi"; emlak ofisinin kendi adresi ise açık adres ve haritayla.',
           'Bireysel ilanlarda address yalnız addressRegion (il), addressLocality (ilçe) ve mahalle düzeyinde verilir; açık adres ve geo koordinat yalnız ilan sahibi sitede açıkça gösterdiyse yazılır.'),
         o('expiry', 'Satılan ve süresi dolan ilan',
           'İlan satılınca ya da süresi dolunca yapısal veri aynı gün güncellenir ya da kaldırılır; Google süresi geçmiş içerik için zengin sonuç göstermez ve yanlış fiyat / stok bilgisi güven kaybettirir.',
           'Bütün ilan ve iş ilanı siteleri.',
           'Araç satılınca ilan sayfasında "Bu ilan yayında değil" yazar, availability SoldOut olur; ilan kalıcı silinince sayfa 410 döner ve site haritasından çıkar.',
           'İlan satılınca ya da süresi dolunca aynı gün availability SoldOut yapılır ya da ilan yayından kalkınca yapısal veri de kaldırılır; kalıcı kaldırılan ilanın sayfası 404 ya da 410 döner veya "ilan yayında değil" bilgisiyle kalır ve site haritasından çıkarılır; iş ilanında validThrough geçince JobPosting kaldırılır.'),
         o('list_pages', 'Kategori ve arama sonuç sayfaları',
           'Kategori ve arama sonuç sayfalarında yalnız o sayfada görünen ilanlar ItemList ile işaretlenir; filtre ve sıralama kombinasyonlarının sınırsız sayfa üretmesi engellenir.',
           'Çok sayıda kategori, filtre ve sayfalanmış liste sayfası olan siteler.',
           '"İstanbul satılık daire" sayfasının 2. sayfasında yalnız o sayfadaki 20 ilan listelenir; "fiyata göre sırala" sayfası kanonik sayfayı gösterir.',
           'Kategori ve arama sonuç sayfalarında ItemList yalnız o sayfada görünen ilanlarla üretilir (ListItem position ve ilan adresi); filtre ve sıralama kombinasyonları kanonik adres ya da noindex ile sınırlanır, sonucu boş sayfalar dizinlenmez.'),
         o('seller_rating', 'Satıcı / ilan veren puanı',
           'Platformda alışveriş ya da görüşme sonrası toplanan değerlendirmeler satıcının profil sayfasında puan olarak işaretlenir; platformun kendisi için puan işaretlenmez.',
           'Satıcı değerlendirmesi olan pazar yeri ve ilan platformları.',
           'Satıcı profilinde "4,8 / 5 · 126 değerlendirme" görünür ve yapısal veride aynı değerlerle yer alır.',
           'Satıcı puanı yalnız platformda toplanan ve profilde görünen değerlendirmelerden AggregateRating olarak satıcının ProfilePage\'inde (Organization ya da Person) verilir; puanı satıcının kendisi giremez, platformun kendisi için puan eklenmez (self-serving).'),
         o('legal_visible', 'Mevzuatın istediği bilgiler sayfada görünür',
           'Emlak ve taşıt ilanlarında yönetmeliklerin ilanda istediği bilgiler (yetki belgesi numarası, işletme adı, ilan doğrulaması) sayfada görünür; yapısal veriye yalnız görünen ve doğrulanmış bilgiler girer.',
           'Emlak ya da taşıt ilanı yayınlanan projeler (Pazarlama › Emlak ve Taşıt İlanı Mevzuatı kararı).',
           'Emlak ofisinin ilanında yetki belgesi numarası sayfada yazar; yapısal veride ofis Organization olarak, ilan RealEstateListing olarak yer alır.',
           'Emlak ve taşıt ilanlarında Taşınmaz Ticareti Hakkında Yönetmelik ve Motorlu Kara Taşıtlarının Ticareti Hakkında Yönetmelik\'in ilanda istediği bilgiler sayfada görünür; yapısal veriye yalnız sayfada görünen ve doğrulanmış bilgiler girer (hukuk biriminin teyidiyle).'),
         o('autogen', 'İlan alanlarından otomatik üretim ve test',
           'Yapısal veri elle yazılmaz, ilan formundaki alanlardan üretilir ve ilan değişince aynı anda güncellenir; her ilan türünün şablonu yayından önce test edilir.',
           'Binlerce ilanı olan ve ilanları kullanıcıların kendisinin girdiği platformlar.',
           'İlan sahibi fiyatı düşürünce sayfadaki fiyat ve yapısal verideki price aynı anda değişir; yeni "taşıt" şablonu yayından önce Zengin Sonuç Testi\'nden geçer.',
           'Yapısal veri ilan formundaki alanlardan sunucu tarafında üretilir ve ilan güncellenince aynı anda güncellenir; her ilan türünün şablonu yayından önce Zengin Sonuç Testi ve Schema Markup Validator ile, yayından sonra Search Console raporlarıyla denetlenir.'),
     ]},

    {'id': 'schema_ops', 'section': 'schema', 'after': 'schema_listing', 'type': 'multiselect',
     'label': 'Yapısal Verinin Üretimi ve Denetimi', 'en': 'Structured Data Generation & Validation',
     'agents': [TSEO, SEO], 'showIf': [{'field': 'schema_format', 'in': ['JSON-LD', 'Microdata', 'RDFa']}],
     'explanation': 'Yapısal verinin nasıl üretileceğini, birbirine nasıl bağlanacağını ve nasıl denetleneceğini belirler: tek bir veri grafiği ve @id bağlantıları, sayfa başına ana tür, CMS\'ten otomatik üretim, yalnız görünen içeriğin işaretlenmesi, yayından önce test, Search Console izleme ve Google\'ın kaldırdığı görünümlere zengin sonuç sözü verilmemesi.',
     'scenario': 'Yapısal veri birden çok sayfa şablonunda kullanılacaksa ve zamanla bozulmadan güncel kalması gerekiyorsa.',
     'example': 'Ana sayfadaki Organization @id\'si blog yazılarında publisher, ürün sayfalarında seller olarak kullanılır; yeni şablon yayına çıkmadan otomatik testten geçer, Search Console\'daki hatalar her ay kontrol edilir.',
     'rule': 'Yapısal verinin üretimi ve denetimi: {labels}.',
     'recommend': [
         {'field': 'seo_level', 'map': {'Advanced': ['graph_ids', 'one_main', 'cms_auto', 'visible_only', 'test_ci', 'gsc_monitor', 'deprecated'], 'Standard': ['cms_auto', 'visible_only', 'test_ci', 'gsc_monitor']}},
         {'field': 'locales', 'map': {'Multi Language': ['multilingual'], 'Locale Ready': ['multilingual']}},
     ],
     'options': [
         o('graph_ids', 'Tek veri grafiği ve @id bağlantıları',
           'JSON-LD verisi tek bir @graph içinde üretilir; kurum, site, sayfa ve sayfanın ana varlığı @id ile birbirine bağlanır.',
           'Birden çok türün aynı sayfada kullanıldığı her site.',
           'Ürün sayfasında Product.offers.seller, ana sayfadaki "https://alanadi/#organization" @id\'sini gösterir; kurum bilgisi her sayfada yeniden yazılmaz.',
           'JSON-LD @graph içinde Organization, WebSite, WebPage ve sayfanın ana varlığı @id ile bağlanır (publisher, seller, provider, author …); aynı varlık farklı sayfalarda farklı bilgiyle tanımlanmaz.'),
         o('one_main', 'Sayfa başına tek ana tür',
           'Her sayfa şablonunun tek bir ana türü (mainEntity) belirlenir; site geneli türler dışında ilgisiz tür eklenmez.',
           'Çok sayıda sayfa şablonu olan siteler.',
           'Blog yazısı şablonunun ana türü BlogPosting; sayfaya ayrıca Product ya da Event eklenmez.',
           'Her sayfa şablonunun tek ana türü (mainEntity) belirlenir ve şablon listesi teknik dokümanda tutulur; site geneli türler (Organization, WebSite, BreadcrumbList) dışında sayfanın konusu olmayan tür eklenmez.'),
         o('cms_auto', 'CMS alanlarından otomatik üretim',
           'Yapısal veri elle yazılmaz; fiyat, saat, yazar, stok gibi bilgiler CMS alanlarından okunur ve değişince kendiliğinden güncellenir.',
           'İçeriği editörlerin ya da kullanıcıların güncellediği her site.',
           'Şube çalışma saati panelde değişince LocalBusiness verisindeki openingHoursSpecification aynı anda değişir.',
           'Yapısal veri sunucu tarafında CMS ve veritabanı alanlarından üretilir; elle yazılmış sabit JSON-LD bloğu kullanılmaz; kaynak alan değişince yapısal veri aynı anda güncellenir.'),
         o('visible_only', 'Yalnız sayfada görünen içerik',
           'Sayfada ziyaretçiye görünmeyen bilgi, sahte ya da ilgisiz değerlendirme işaretlenmez; Google bunu kural ihlali sayar ve manuel işlem uygulayabilir.',
           'Her site.',
           'Yorum bölümü olmayan sayfaya yıldız puanı eklenmez; gizli sekmedeki fiyat değil, görünen fiyat işaretlenir.',
           'Yalnız sayfada ziyaretçiye görünen bilgi işaretlenir; görünmeyen, yanıltıcı ya da sayfanın konusu olmayan içerik ve sahte değerlendirme yapısal veriye girmez (Google yapısal veri politikaları).'),
         o('test_ci', 'Yayından önce otomatik test',
           'Her sayfa şablonunun örnek sayfası yayından önce Google Zengin Sonuç Testi ve Schema Markup Validator ile denetlenir; geliştirme hattında JSON-LD sözdizimi ve zorunlu alanlar otomatik kontrol edilir.',
           'Şablonları sık değişen ya da birden çok geliştiricinin çalıştığı projeler.',
           'Ürün şablonunda price alanı boş kalırsa yayın hattındaki test başarısız olur ve şablon yayına çıkmaz.',
           'Her sayfa şablonu için örnek sayfa yayından önce Zengin Sonuç Testi ve Schema Markup Validator ile denetlenir; CI\'da JSON-LD sözdizimi ve şablonun zorunlu alanları otomatik test edilir, hata varsa yayın durur.'),
         o('gsc_monitor', 'Search Console ile aylık izleme',
           'Search Console\'daki yapısal veri ve geliştirme raporları her ay kontrol edilir; yeni hata yayından sonra hızla düzeltilir.',
           'Yayında olan bütün siteler.',
           'Aylık kontrolde "Ürün snippet\'leri: 34 sayfada eksik alan" uyarısı görülür ve şablon düzeltilir.',
           'Search Console\'daki yapısal veri ve geliştirme raporları en az ayda bir kontrol edilir; yeni yayından sonra çıkan hata bir hafta içinde düzeltilir ve doğrulama başlatılır.'),
         o('deprecated', 'Kaldırılan Google görünümleri için zengin sonuç sözü verilmez',
           'Google\'ın kaldırdığı görünümler (SSS, site içi arama kutusu, HowTo, taşıt ilanı, kurs bilgisi, tahmini maaş, öğrenme videosu, Book Actions, ClaimReview, özel duyuru) için zengin sonuç beklentisi oluşturulmaz.',
           'Eski bir SEO planında bu görünümler hedeflenmişse ya da müşteriye zengin sonuç sözü verilmek isteniyorsa.',
           'SSS işaretlemesi sayfada kalır ama raporda "Google SSS zengin sonucunu 7 Mayıs 2026\'dan beri göstermiyor" notu yer alır; bu iş için yeni bütçe ayrılmaz.',
           'Google\'ın kaldırdığı görünümler (SSS — 7 Mayıs 2026; site içi arama kutusu — Kasım 2024; HowTo — 2023; taşıt ilanı, kurs bilgisi, tahmini maaş, öğrenme videosu, Book Actions, ClaimReview, özel duyuru — 2025) için zengin sonuç sözü verilmez; var olan işaretleme doğruysa kalabilir, yeni iş planlanmaz. Google\'ın Türkiye\'de sunmadığı görünümler (iş ilanı ve etkinlik arama deneyimi) de aynı şekilde raporlanır.'),
         o('multilingual', 'Çok dilli sayfalarda dil bilgisi',
           'Her dil sürümünün yapısal verisi o dildeki metni ve dil kodunu taşır; hreflang ile tutarlıdır.',
           'Birden çok dilde yayın yapan siteler.',
           'Ürünün İngilizce sayfasında name ve description İngilizce, inLanguage "en"; Türkçe sayfada Türkçe ve "tr".',
           'Her dil sürümünde yapısal veri o dilin metniyle ve inLanguage değeriyle üretilir; url o dil sürümünün adresidir ve hreflang ile tutarlıdır.'),
     ]},
]

GUIDE = {
    'criteriaAdd': [
        'İlan, emlak, taşıt ya da iş ilanı sitesi misiniz? İlan sayfasının ana varlığını (Product, Service, RealEstateListing + Accommodation, Car, JobPosting), kategori sayfalarındaki ItemList\'i ve satıcı profilleri için ProfilePage\'i birlikte seçin; "İlan ve Liste Sayfalarında Yapısal Veri" kararında fiyat, kişisel veri ve süresi dolan ilan kurallarını belirleyin.',
        'Hangi türler Türkiye\'de görünüm kazandırır? Google\'ın iş ilanı ve etkinlik arama deneyimleri Türkiye\'de açık değil; taşıt ilanı ve kurs bilgisi görünümleri 2025\'te, SSS 2026\'da kaldırıldı. Bu türler makinelerin içeriği anlaması için yine işe yarar ama zengin sonuç sözü vermeyin.',
        'Türleri seçerken "Kararlarınıza uygun" süzgecini kullanın: öneriler Proje Türü, Ek Modüller, yerel SEO, blog, video ve ilan mevzuatı kararlarından gelir; "Öneriyi uygula" yalnız eksik türleri ekler.',
    ],
    'pitfallsAdd': [
        'Satılmış ya da süresi dolmuş ilanın yapısal verisini güncel bırakmak; Google süresi geçmiş içerik için zengin sonuç göstermez ve yanlış fiyat / stok bilgisi güven kaybettirir.',
        'Bireysel ilan verenin açık adını, telefonunu ya da açık adresini yapısal veriye yazmak; bu bilgi makinelerce toplanıp başka yerlerde kullanılabilir (KVKK: veri, amacıyla sınırlı ve ölçülü tutulur).',
        'Platformun ya da kendi işletmenizin kendisi için yorum puanı işaretlemek; Google kendi hakkındaki (self-serving) değerlendirmeleri yıldız olarak göstermez.',
    ],
    'resourcesAdd': [
        {'title': 'Google: Ürün yapısal verisi (ürün snippet\'i ve satıcı listesi)', 'url': 'https://developers.google.com/search/docs/appearance/structured-data/product?hl=tr', 'note': 'Satın alınamayan sayfalar için ürün snippet\'i, satın alınabilen sayfalar için satıcı listesi; ilan ve ikinci el ürünlerde itemCondition.'},
        {'title': 'Google: Yapısal veri genel kuralları', 'url': 'https://developers.google.com/search/docs/appearance/structured-data/sd-policies?hl=tr', 'note': 'Görünmeyen içerik işaretlenmez, süresi geçmiş içerik için zengin sonuç gösterilmez, yanıltıcı işaretleme manuel işleme yol açar.'},
        {'title': 'Google: Arama sonuç sayfasının sadeleştirilmesi (12 Haziran 2025)', 'url': 'https://developers.google.com/search/blog/2025/06/simplifying-search-results?hl=tr', 'note': 'Taşıt ilanı, kurs bilgisi, tahmini maaş, öğrenme videosu, Book Actions, ClaimReview ve özel duyuru görünümlerinin kaldırılması.'},
        {'title': 'Google: Profil sayfası (ProfilePage)', 'url': 'https://developers.google.com/search/docs/appearance/structured-data/profile-page?hl=tr', 'note': 'Üye, yazar ve satıcı profilleri için geçerli ve geçersiz kullanım örnekleri.'},
        {'title': 'Google: Değerlendirme snippet\'i', 'url': 'https://developers.google.com/search/docs/appearance/structured-data/review-snippet?hl=tr', 'note': 'Yıldızın gösterildiği türler ve kendi hakkındaki (self-serving) değerlendirmeler kuralı.'},
        {'title': 'Google: İş ilanı (JobPosting)', 'url': 'https://developers.google.com/search/docs/appearance/structured-data/job-posting?hl=tr', 'note': 'Zorunlu alanlar ve iş arama deneyiminin açık olduğu bölgeler (Türkiye listede yok — Kasım 2026).'},
        {'title': 'Google: Etkinlik (Event)', 'url': 'https://developers.google.com/search/docs/appearance/structured-data/event?hl=tr', 'note': 'Etkinlik işaretlemesi ve etkinlik arama deneyiminin açık olduğu bölge ve diller (Türkiye listede yok — Kasım 2026).'},
        {'title': 'schema.org: RealEstateListing', 'url': 'https://schema.org/RealEstateListing', 'note': 'Emlak ilanı sayfası türü: datePosted, leaseLength; taşınmaz Accommodation, fiyat Offer ile verilir.'},
        {'title': 'schema.org: Accommodation', 'url': 'https://schema.org/Accommodation', 'note': 'Taşınmazın özellikleri: floorSize, numberOfRooms, numberOfBedrooms, numberOfBathroomsTotal, yearBuilt, amenityFeature.'},
        {'title': 'schema.org: Car', 'url': 'https://schema.org/Car', 'note': 'Taşıt ilanı özellikleri: vehicleModelDate, mileageFromOdometer, fuelType, vehicleTransmission, bodyType, vehicleIdentificationNumber.'},
        {'title': 'schema.org: OfferItemCondition', 'url': 'https://schema.org/OfferItemCondition', 'note': 'Ürün durumu değerleri: NewCondition, UsedCondition, RefurbishedCondition, DamagedCondition.'},
    ],
}

RECURRING = {'schema_ops|gsc_monitor': '1m'}

OUT = {'version': '2026-11-29', 'types': TYPES, 'typesField': TYPES_FIELD, 'groups': {'schema_types': GROUPS},
       'fields': FIELDS, 'guide': GUIDE}

if __name__ == '__main__':
    p = os.path.join(HERE, 'schema.json')
    with open(p, 'w', encoding='utf-8') as fh:
        json.dump(OUT, fh, ensure_ascii=False, indent=1)
        fh.write('\n')
    print('tamam:', len(TYPES), 'tür,', len(FIELDS), 'yeni alan →', p)
