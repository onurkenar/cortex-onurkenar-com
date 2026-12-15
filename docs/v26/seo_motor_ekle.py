#!/usr/bin/env python3
"""Hedef arama motorları — Bing, Yandex, Naver, Baidu, Seznam (2026-12-15, kullanıcı isteği: "bing, yandex ve bunun gibi arama
motorları ile ilgili eksikler var mı?" → eksik listesi → "hepsini uygula").

Yeni kararlar (4. SEO › Kurulum › Teknik SEO'nun başında, SEO Standardı'ndan önce):
  seo_engines  Hedef Arama Motorları (Google, Bing, Yandex, Naver, Baidu, Seznam; öneri Diller'den)
  seo_yandex   Yandex Webmaster Kurulumu   (yalnız Yandex seçiliyken)
  seo_naver    Naver Kurulumu              (yalnız Naver seçiliyken)
  seo_baidu    Baidu Kurulumu              (yalnız Baidu seçiliyken)
  seo_seznam   Seznam Kurulumu             (yalnız Seznam seçiliyken)
Mevcut kararlara ekler: Site Haritası "Arama motorlarına bildir" metni + öneri, robots.txt "Hedef motorların tarayıcıları"
seçeneği + öneri, Analitik Aracı "Yandex Metrica", Hesap ve Etiket Kimlikleri (Seznam doğrulama satırı, Yandex / Bing / IndexNow
satırlarının görünme koşulları), SEO Denetimi (Hedef Arama Motorları'na Naver / Baidu / Seznam + öneri, erişimde ve veri
kontrollerinde Yandex Webmaster), Yapay Zekâ (Microsoft Copilot ve Bing önerisi), Teknik SEO rehberi (ölçüt, tuzak, kaynaklar).

Metinlerdeki teknik ayrıntılar 2026-12-15'te resmî belgelerden doğrulandı (kaynaklar rehberde). Naver'ın kendi sitesi açılamadığı
için Naver kararında doğrulama yöntemi / tarayıcı adı yazılmaz; Baidu meta etiketinin adı doğrulanamadığı için kimlik satırı yok.
Bing content-language önerisi yalnız 2011 tarihli kaynakta olduğundan eklenmedi (Bing 2025'te hreflang öneriyor).

Geri alma bilgisi DATA.seoEngineKit'te (değişen alanların özgün kopyası, eklenen alanlar, rehber, erişim anahtarı). Tekrar
çalıştırılırsa önce geri alır, sonra yeniden uygular. Zincirin sonunda çalışır (meta_menu_ekle.py'den sonra); au_* alanlarına
dokunduğu için denetim_guncelle.py ya da başka bir katman yeniden çalıştırılacaksa önce bu betik --undo.
Kullanım: python3 -I docs/v26/seo_motor_ekle.py web-proje-gelistirme.html [--undo]
"""
import copy, json, sys

KIT = "seoEngineKit"
ENG = ["google", "bing", "yandex", "naver", "baidu", "seznam"]
MOD = ["sitemap_policy", "robots_policy", "analytics_tool", "mk_ids", "au_engines", "au_access", "au_data_checks",
       "yz_services", "yz_microsoft"]


def o(value, label, explanation, scenario, example, ruleDetail, **kw):
    d = {"value": value, "label": label, "explanation": explanation, "scenario": scenario, "example": example,
         "ruleDetail": ruleDetail}
    d.update(kw)
    return d


def new_fields(agents):
    A = lambda: list(agents)
    F = []
    F.append({
        "id": "seo_engines", "section": "seo", "label": "Hedef Arama Motorları", "en": "Target Search Engines",
        "type": "multiselect",
        "explanation": ("Sitenin hangi arama motorlarında görünür olması hedeflendiğini belirler. Seçilen her motor için site "
                        "sahipliği doğrulanır, site haritası gönderilir ve tarayıcısının erişimi açık tutulur. Bing'i hedeflemek, "
                        "algoritmik sonuçlarını Bing'den alan Yahoo'yu ve klasik sonuçlarını büyük ölçüde Bing'den alan "
                        "DuckDuckGo'yu da kapsar. Brave Search'ün kendi dizini vardır ama site sahipleri için ayrı bir aracı "
                        "yoktur; Googlebot'un tarayamadığı sayfayı o da taramaz."),
        "scenario": ("Türkiye'ye hitap eden sitelerin çoğunda Google ve Bing yeterlidir. Rusça konuşan kitle için Yandex, Güney "
                     "Kore için Naver, Çin anakarası için Baidu, Çekya için Seznam eklenir."),
        "example": ("Türkçe ve Rusça yayın yapan bir otel sitesinde Google, Bing ve Yandex seçilir; site üç motorun aracında "
                    "doğrulanır, site haritası üçüne de gönderilir ve değişen sayfalar IndexNow ile Bing ve Yandex'e bildirilir."),
        "rule": "Sitenin görünür olması hedeflenen arama motorları: {labels}.",
        "options": [
            o("google", "Google", "Google Arama; Search Console ile yönetilir. Hemen her site için temel hedeftir.",
              "Her site için; Google'ı hedeflemeyen site çok istisnaidir.",
              "Site Search Console'da doğrulanır, site haritası gönderilir ve dizine ekleme raporları izlenir.",
              "Google için site Search Console'da doğrulanacak, site haritası gönderilecek ve dizine ekleme raporları "
              "izlenecektir (kurulum: Google › Search Console)."),
            o("bing", "Bing",
              "Microsoft'un arama motoru; Bing Webmaster Tools ile yönetilir. Microsoft Copilot yanıtları Bing dizinine dayanır; "
              "Yahoo'nun algoritmik sonuçları Bing'den gelir, DuckDuckGo da klasik sonuçlarını büyük ölçüde Bing'den alır.",
              "Google'dan sonra en çok önerilen ikinci hedef; masaüstü ve kurumsal kullanıcısı çok olan, B2B ya da Copilot "
              "görünürlüğü önemli sitelerde özellikle.",
              "Site Search Console'dan içe aktarılarak Bing Webmaster Tools'ta doğrulanır; yeni ilanlar IndexNow ile Bing'e "
              "hemen bildirilir.",
              "Bing için site Bing Webmaster Tools'ta doğrulanacak (Search Console'dan içe aktarma, BingSiteAuth.xml dosyası, "
              "msvalidate.01 meta etiketi ya da DNS CNAME kaydı), site haritası gönderilecek ve değişen adresler IndexNow ile "
              "bildirilecektir; tarama hızı gerekirse Bing Webmaster Tools › Crawl Control'den ayarlanacak (robots.txt'de Bingbot "
              "için Crawl-delay varsa o ayarın önüne geçtiği unutulmayacaktır). Ayrıntı: Yapay Zekâ › Microsoft Copilot ve Bing."),
            o("yandex", "Yandex",
              "Rusya ve Rusça konuşulan ülkelerde güçlü olan arama motoru; Türkiye'de de belirli kitlelerce kullanılır. Yandex "
              "Webmaster ile yönetilir; ayrıntılar Yandex Webmaster Kurulumu kararındadır.",
              "Rusça konuşan kitleye hitap eden (turizm, gayrimenkul, sağlık turizmi, ihracat) ya da Yandex'ten anlamlı trafik "
              "alan siteler.",
              "Antalya'daki bir otel Rusça sürümünü Yandex Webmaster'da doğrular, site bölgesini belirler ve site haritasını gönderir.",
              "Yandex için site Yandex Webmaster'da doğrulanacak ve Yandex Webmaster Kurulumu kararına göre yapılandırılacaktır."),
            o("naver", "Naver",
              "Güney Kore'nin yerli arama motoru; site sahipleri için Naver Search Advisor aracı vardır ve IndexNow'a katılır.",
              "Güney Kore pazarına Korece içerikle hitap eden siteler.",
              "Korece sürümü olan bir e-ticaret sitesi Naver Search Advisor'a eklenir; yeni ürün sayfaları IndexNow ile bildirilir.",
              "Naver için site Naver Search Advisor'a eklenecek ve Naver Kurulumu kararına göre yapılandırılacaktır."),
            o("baidu", "Baidu",
              "Çin anakarasının en büyük arama motoru; Baidu Search Resource Platform (ziyuan.baidu.com) ile yönetilir. Çin "
              "anakarasında barındırma ICP kaydı (备案) gerektirir.",
              "Çin anakarasındaki kullanıcılara Çince içerikle hitap eden ve oradaki yasal koşulları karşılayabilecek siteler.",
              "Çin'e ihracat yapan bir üretici Çince sitesini ICP kaydıyla Çin anakarasında barındırır ve Baidu'da doğrular.",
              "Baidu için site Baidu Search Resource Platform'da doğrulanacak ve Baidu Kurulumu kararına göre yapılandırılacaktır."),
            o("seznam", "Seznam",
              "Çekya'nın yerli arama motoru; Seznam Webmaster (reporter.seznam.cz/wm) ile yönetilir ve IndexNow'a katılır.",
              "Çekya pazarına Çekçe içerikle hitap eden siteler.",
              "Çekçe sürümü olan bir turizm sitesi Seznam Webmaster'da doğrulanır; SeznamBot'un erişimi kontrol edilir.",
              "Seznam için site Seznam Webmaster'da doğrulanacak ve Seznam Kurulumu kararına göre yapılandırılacaktır."),
        ],
        "agents": A(),
        "recommend": [{"field": "mk_languages", "map": {"tr": ["google", "bing"], "en": ["google", "bing"],
                                                       "ar": ["google", "bing"], "de": ["google", "bing"],
                                                       "ru": ["google", "bing", "yandex"], "other": ["google", "bing"]}}],
    })
    F.append({
        "id": "seo_yandex", "section": "seo", "label": "Yandex Webmaster Kurulumu", "en": "Yandex Webmaster Setup",
        "type": "multiselect", "showIf": [{"field": "seo_engines", "in": ["yandex"]}],
        "explanation": ("Yandex'in siteyi nasıl tarayıp göstereceğini Yandex Webmaster ve robots.txt üzerinden yapılandırır. "
                        "Yalnız Hedef Arama Motorları'nda Yandex seçiliyken görünür. Yandex, Google'dan farklı olarak "
                        "Clean-param yönergesini destekler; Crawl-delay ve Host yönergelerini ise artık dikkate almaz."),
        "scenario": ("Yandex'ten trafik beklenen her sitede doğrulama, site haritası, ana adres yönlendirmesi ve izleme yeterli "
                     "başlangıçtır; parametreli adresi çok olan sitelerde Clean-param, belirli bir bölgede hizmet veren "
                     "sitelerde bölge ayarı eklenir."),
        "example": ("Bir emlak sitesi Yandex Webmaster'da doğrulanır, site haritasını gönderir ve ilan listelerindeki utm ve "
                    "oturum parametrelerini Clean-param ile Yandex'e bildirir."),
        "rule": "Yandex için şu kurulum yapılacaktır: {labels}.",
        "options": [
            o("verify", "Site sahipliğini doğrula",
              "Site Yandex Webmaster'da HTML dosyası (Yandex'in önerdiği yöntem), yandex-verification meta etiketi ya da DNS TXT "
              "kaydıyla doğrulanır. www'li ve www'siz adres ayrı site sayılır.",
              "Yandex hedefleniyorsa her zaman.",
              "Doğrulama dosyası sitenin köküne konur ve yalnız Yandex'in verdiği kodu içerir.",
              "Site Yandex Webmaster'da HTML dosyası (önerilen), ana sayfadaki yandex-verification meta etiketi ya da DNS TXT "
              "kaydıyla doğrulanacak; doğrulama değeri Ortak Bilgiler › Hesap ve Etiket Kimlikleri'ne yazılacak; www'li ve "
              "www'siz adres ayrı site sayıldığı için sitenin ana adresi doğrulanacaktır."),
            o("sitemap", "Site haritasını gönder",
              "Site haritası Yandex Webmaster › Indexing › Sitemap files sayfasından eklenir; robots.txt'deki Sitemap satırı da "
              "okunur. Yandex dosyayı iki hafta içinde indirir.",
              "Her Yandex kurulumunda.",
              "https://ornek.com/sitemap.xml eklenir; birkaç gün sonra işlenen adres sayısı kontrol edilir.",
              "Site haritası Yandex Webmaster'da (Indexing › Sitemap files) eklenecek ve robots.txt'de belirtilecek; site "
              "haritasındaki adreslerin alan adı ve protokolü siteyle aynı olacaktır."),
            o("host", "Ana adres için 301 yönlendirme (Host yönergesi yok)",
              "Yandex Mart 2018'de robots.txt'deki Host yönergesini bıraktı; ana adres (https, www'li ya da www'siz) diğer "
              "sürümlerden sayfa sayfa 301 yönlendirmeyle belirtilir.",
              "Birden çok alan adı ya da www'li / www'siz sürümü olan siteler.",
              "http://www.ornek.com/hakkimizda adresi tek adımda https://ornek.com/hakkimizda adresine 301 ile yönlenir.",
              "robots.txt'e Host satırı yazılmayacak (Yandex 2018'den beri yok sayıyor); ana olmayan her adres sürümü (http, "
              "www'li / www'siz, eski alan adları) ana adrese sayfa sayfa 301 ile yönlendirilecektir."),
            o("clean_param", "Parametreli adresler için Clean-param",
              "Yandex'e özel robots.txt yönergesi: sayfa içeriğini değiştirmeyen parametreler (utm, oturum kimliği, yönlendiren) "
              "Clean-param ile bildirilir, Yandex bu adresleri parametresiz adres sayar. Google bu satırı dikkate almaz.",
              "Kampanya parametresi, oturum kimliği ya da yönlendiren parametresi taşıyan adresi çok olan siteler.",
              "User-agent: Yandex grubunda Clean-param: utm_source&utm_medium&utm_campaign satırı; Yandex /urun?utm_source=x "
              "adresini /urun sayar.",
              "İçeriği değiştirmeyen parametreler (utm_*, oturum kimliği, yönlendiren gibi) robots.txt'de Yandex'e ait "
              "User-agent grubunda Clean-param ile bildirilecek (sözdizimi: Clean-param: p0[&p1&…] [yol]; yol yazılmazsa bütün "
              "sitede geçerli); kanonik adres kuralları ayrıca uygulanacaktır."),
            o("crawl", "Tarama hızı Yandex Webmaster'dan",
              "Yandex 22 Şubat 2018'den beri robots.txt'deki Crawl-delay satırını dikkate almaz; tarama hızı gerekirse Yandex "
              "Webmaster › Indexing › Crawl rate'ten ana alan adı ve her alt alan adı için ayrı ayarlanır.",
              "Sunucusu sınırlı olan ya da Yandex taramasının yük oluşturduğu siteler.",
              "Kampanya döneminde sunucu zorlanınca tarama hızı geçici olarak düşürülür, sonra otomatiğe alınır.",
              "Yandex için robots.txt'e Crawl-delay yazılmayacak (22.02.2018'den beri dikkate alınmıyor); tarama yükü sorunu "
              "olursa hız Yandex Webmaster'dan (Indexing › Crawl rate) ana alan adı ve her alt alan adı için ayrı ayarlanacaktır."),
            o("region", "Site bölgesini belirle",
              "Yandex Webmaster › Display in the search › Site region'dan sitenin bölgesi seçilir; bir moderatör inceler (birkaç "
              "gün – birkaç hafta), onaylanan değişiklik iki hafta içinde geçerli olur. Kural olarak tek bölge seçilir; bölge "
              "ofislerinin adresi ve telefonu sitede yazılıysa birden çok bölge olabilir.",
              "Belirli bir şehir ya da bölgede hizmet veren siteler; bölgeye bağlı olmayan çevrimiçi hizmetlerde 'bölge yok' seçilir.",
              "Antalya'da hizmet veren bir klinik bölge olarak Antalya'yı seçer; moderatör onayından sonra ayar iki hafta içinde "
              "geçerli olur.",
              "Sitenin bölgesi Yandex Webmaster'da (Display in the search › Site region) hizmet coğrafyasına göre belirlenecek; "
              "birden çok bölge seçilecekse her bölge ofisinin adresi ve telefonu sitede yazılı olacak; bölgeye bağlı olmayan "
              "hizmetlerde 'bölge yok' seçilecektir."),
            o("reindex", "Önemli sayfalar için yeniden tarama isteği",
              "Yandex Webmaster › Indexing › Reindex pages'ten değişen önemli sayfaların yeniden taranması istenir; günlük sınır "
              "ana alan adı ve bütün alt alan adları için ortaktır ve her gün sıfırlanır.",
              "Fiyat, yasal metin ya da kampanya gibi hızlı yansıması gereken değişiklikler.",
              "Fiyatı değişen 20 ürün sayfası aynı gün yeniden taramaya gönderilir.",
              "Kritik içerik değişikliklerinde sayfalar Yandex Webmaster'dan (Indexing › Reindex pages) yeniden taramaya "
              "gönderilecek; günlük sınır ana alan adı ve alt alan adları için ortak olduğundan istekler önceliklendirilecektir."),
            o("indexnow", "IndexNow bildirimi",
              "Yandex IndexNow'u destekler; tek bildirim IndexNow'a katılan bütün motorlarla paylaşılır. Kurulum Site Haritası "
              "Standardı'ndaki IndexNow kuralına göre yapılır.",
              "İçeriği sık değişen siteler (ilan, haber, e-ticaret).",
              "Yeni bir ilan yayınlanınca adresi IndexNow'a gönderilir; Yandex ve Bing aynı bildirimi alır.",
              "Değişen adresler IndexNow ile bildirilecek (Yandex uç noktası https://yandex.com/indexnow; bir istekte en çok "
              "10.000 adres; tek bildirim katılan bütün motorlarla paylaşılır); kurulum Site Haritası Standardı'ndaki IndexNow "
              "kuralına göre yapılacaktır."),
            o("monitor", "Dizine ekleme ve uyarıları izle",
              "Yandex Webmaster'daki dizine ekleme durumu, aramadan çıkarılan sayfalar ve uyarılar düzenli incelenir.",
              "Yandex hedefleniyorsa her zaman.",
              "Aylık kontrolde aramadan çıkarılan 300 sayfanın yinelenen içerik olduğu bulunur ve kanonik kurallar düzeltilir.",
              "Yandex Webmaster'daki dizine ekleme durumu, aramadan çıkarılan sayfalar ve uyarılar ayda en az bir kez "
              "incelenecek; bulunan sorunlar SEO kalite kapısına eklenecektir."),
        ],
        "agents": A(),
        "recommend": [{"field": "seo_engines", "map": {"yandex": ["verify", "sitemap", "host", "indexnow", "monitor"]}},
                      {"field": "seo_level", "map": {"Advanced": ["clean_param", "region"]}}],
    })
    F.append({
        "id": "seo_naver", "section": "seo", "label": "Naver Kurulumu", "en": "Naver Setup",
        "type": "multiselect", "showIf": [{"field": "seo_engines", "in": ["naver"]}],
        "explanation": ("Naver için yapılacak kurulumu belirler. Yalnız Hedef Arama Motorları'nda Naver seçiliyken görünür. "
                        "Doğrulama yöntemi, gönderim biçimleri ve tarayıcı bilgisi Naver Search Advisor'daki güncel rehberden "
                        "alınır."),
        "scenario": "Güney Kore pazarına Korece içerikle hitap eden siteler.",
        "example": ("Korece sürümü olan bir kozmetik markası sitesini Naver Search Advisor'a ekler, site haritasını bildirir ve "
                    "yeni ürünleri IndexNow ile gönderir."),
        "rule": "Naver için şu kurulum yapılacaktır: {labels}.",
        "options": [
            o("register", "Naver Search Advisor'a ekle ve doğrula",
              "Site Naver Search Advisor'a (searchadvisor.naver.com) eklenir ve aracın sunduğu yöntemlerden biriyle doğrulanır.",
              "Naver hedefleniyorsa her zaman.",
              "Search Advisor'ın verdiği doğrulama değeri siteye eklenir ve Ortak Bilgiler'deki kimlikler listesine not edilir.",
              "Site Naver Search Advisor'a (searchadvisor.naver.com) eklenecek ve aracın sunduğu yöntemlerden biriyle "
              "doğrulanacak; yöntem ve doğrulama değeri uygulama sırasında Search Advisor'daki güncel rehberden alınacaktır."),
            o("sitemap", "Site haritasını bildir",
              "Site haritası robots.txt'de belirtilir ve Naver Search Advisor'ın desteklediği gönderim yollarıyla bildirilir.",
              "Her Naver kurulumunda.",
              "Korece sayfaların site haritası Search Advisor'a bildirilir.",
              "Site haritası robots.txt'de belirtilecek ve Naver Search Advisor'ın desteklediği gönderim yollarıyla "
              "bildirilecektir."),
            o("indexnow", "IndexNow bildirimi",
              "Naver IndexNow'a katılır; tek bildirim katılan bütün motorlarla paylaşılır.",
              "İçeriği sık değişen siteler.",
              "Yeni ürün sayfası yayınlanınca adresi IndexNow'a gönderilir; Naver, Bing ve Yandex aynı bildirimi alır.",
              "Değişen adresler IndexNow ile bildirilecek (Naver IndexNow'a katılır; tek bildirim katılan bütün motorlarla "
              "paylaşılır); kurulum Site Haritası Standardı'ndaki IndexNow kuralına göre yapılacaktır."),
            o("crawler", "Naver tarayıcısının erişimini kontrol et",
              "Naver'ın tarayıcısı robots.txt, güvenlik duvarı ve bot koruması tarafından engellenmemelidir; tarayıcının adı "
              "Search Advisor'daki tarayıcı bilgisinden alınır.",
              "Bot koruması ya da ülke engellemesi kullanan siteler.",
              "CDN'deki ülke engellemesinin Naver'ın tarayıcısını kestiği fark edilir ve istisna tanımlanır.",
              "Naver'ın tarayıcısı robots.txt, güvenlik duvarı, CDN bot koruması ve ülke engellemesinde engellenmeyecek; "
              "tarayıcının adı Search Advisor'daki güncel bilgiden alınacaktır."),
            o("monitor", "Search Advisor raporlarını izle",
              "Naver Search Advisor'daki dizine ekleme ve hata raporları düzenli incelenir.",
              "Naver hedefleniyorsa her zaman.",
              "Aylık kontrolde Korece blog yazılarının taranmadığı görülür ve nedeni araştırılır.",
              "Naver Search Advisor'daki raporlar ayda en az bir kez incelenecek; bulunan sorunlar SEO kalite kapısına "
              "eklenecektir."),
        ],
        "agents": A(),
        "recommend": [{"field": "seo_engines", "map": {"naver": ["register", "sitemap", "indexnow", "crawler", "monitor"]}}],
    })
    F.append({
        "id": "seo_baidu", "section": "seo", "label": "Baidu Kurulumu", "en": "Baidu Setup",
        "type": "multiselect", "showIf": [{"field": "seo_engines", "in": ["baidu"]}],
        "explanation": ("Baidu için yasal ve teknik kurulumu belirler. Yalnız Hedef Arama Motorları'nda Baidu seçiliyken görünür. "
                        "Çin anakarasında internet bilgi hizmeti vermek ICP kaydına bağlıdır; bu, teknik kararlardan önce "
                        "hukuk ve barındırma tarafında netleşmelidir."),
        "scenario": "Çin anakarasındaki kullanıcılara Çince içerikle hitap eden siteler.",
        "example": ("Çin'e ihracat yapan bir üretici önce ICP kaydını tamamlar, Çince siteyi Çin anakarasında barındırır, Baidu "
                    "Search Resource Platform'da doğrular ve site haritasını gönderir."),
        "rule": "Baidu için şu kurulum yapılacaktır: {labels}.",
        "options": [
            o("icp", "ICP kaydı (备案) ve Çin anakarasında barındırma",
              "Çin anakarasında internet bilgi hizmeti vermek için MIIT'e ICP kaydı gerekir; kayıt numarası ana sayfanın altında "
              "ortada gösterilir. Kayıt yalnız Çin anakarasındaki sunucular için geçerlidir; kayıtsız alan adı oradaki sunucuya "
              "yönlenirse erişim engellenir, kayıtsız hizmete para cezası ve kapatma uygulanır.",
              "Site Çin anakarasında barındırılacaksa her zaman.",
              "Kayıt tamamlanınca 京ICP备… numarası alt bilginin ortasına eklenir.",
              "Site Çin anakarasında barındırılacaksa önce ICP kaydı (备案) yapılacak; kayıt numarası ana sayfanın alt "
              "bilgisinde ortada gösterilecek; kayıt tamamlanmadan alan adı Çin anakarasındaki sunucuya yönlendirilmeyecek; "
              "kayıt koşulları hukuk ve barındırma sağlayıcısıyla birlikte doğrulanacaktır."),
            o("verify", "Baidu Search Resource Platform'da doğrula",
              "Site ziyuan.baidu.com'da dosya (kök dizine) ya da HTML etiketiyle (head içine) doğrulanır; CNAME doğrulaması "
              "13 Ocak 2023'ten beri yeni siteler için kullanılmıyor.",
              "Baidu hedefleniyorsa her zaman.",
              "Platformun verdiği doğrulama dosyası sitenin köküne konur.",
              "Site Baidu Search Resource Platform'da (ziyuan.baidu.com) dosya ya da HTML etiketi yöntemiyle doğrulanacak; "
              "doğrulama dosyası / etiketi kaldırılmayacaktır."),
            o("submit", "Bağlantı ve site haritası gönderimi",
              "Yeni ve güncellenen adresler Baidu'ya API ile (istek başına en çok 2.000 adres, günlük kota) ya da site haritasıyla "
              "(dosya başına en çok 50.000 adres ve 10 MB, UTF-8) gönderilir. Baidu dizin türü (index) site haritasını desteklemez.",
              "Her Baidu kurulumunda; içeriği sık değişen sitelerde API gönderimi.",
              "Yeni ürünler yayınlanınca adresleri API ile gönderilir; site haritaları platforma tek tek eklenir.",
              "Yeni ve güncellenen adresler Baidu'ya API ile (istek başına en çok 2.000 adres, günlük kota) ya da site "
              "haritasıyla (dosya başına en çok 50.000 adres ve 10 MB, UTF-8) gönderilecek; Baidu dizin türü site haritasını "
              "desteklemediği için site haritaları platforma tek tek eklenecek; sınırlar platformdaki güncel değerlerle kontrol "
              "edilecektir."),
            o("spider", "Baiduspider erişimi",
              "Baiduspider ve sayfaları işleyen Baiduspider-render robots.txt, güvenlik duvarı ve bot korumasında engellenmez; "
              "kendini Baiduspider diye tanıtan istekler ters DNS ile (*.baidu.com ya da *.baidu.jp) doğrulanır.",
              "Bot koruması ya da ülke engellemesi kullanan siteler.",
              "Güvenlik duvarında Baiduspider için ters DNS doğrulamalı istisna tanımlanır.",
              "Baiduspider ve Baiduspider-render robots.txt, güvenlik duvarı, CDN bot koruması ve ülke engellemesinde "
              "engellenmeyecek; kendini Baiduspider diye tanıtan istekler ters DNS ile (*.baidu.com ya da *.baidu.jp) "
              "doğrulanacaktır."),
            o("monitor", "Platform raporlarını izle",
              "Baidu Search Resource Platform'daki dizine ekleme ve tarama raporları düzenli incelenir.",
              "Baidu hedefleniyorsa her zaman.",
              "Aylık kontrolde gönderilen adreslerin ne kadarının dizine eklendiği izlenir.",
              "Baidu Search Resource Platform'daki raporlar ayda en az bir kez incelenecek; bulunan sorunlar SEO kalite "
              "kapısına eklenecektir."),
        ],
        "agents": A(),
        "recommend": [{"field": "seo_engines", "map": {"baidu": ["icp", "verify", "submit", "spider", "monitor"]}}],
    })
    F.append({
        "id": "seo_seznam", "section": "seo", "label": "Seznam Kurulumu", "en": "Seznam Setup",
        "type": "multiselect", "showIf": [{"field": "seo_engines", "in": ["seznam"]}],
        "explanation": ("Seznam için yapılacak kurulumu belirler. Yalnız Hedef Arama Motorları'nda Seznam seçiliyken görünür."),
        "scenario": "Çekya pazarına Çekçe içerikle hitap eden siteler.",
        "example": ("Çekçe sürümü olan bir turizm sitesi Seznam Webmaster'da meta etiketle doğrulanır, değişen sayfaları "
                    "IndexNow ile bildirir."),
        "rule": "Seznam için şu kurulum yapılacaktır: {labels}.",
        "options": [
            o("verify", "Seznam Webmaster'da doğrula",
              "Site Seznam Webmaster'da (reporter.seznam.cz/wm) ana sayfanın head bölümündeki seznam-wmt meta etiketiyle ya da "
              "kök dizindeki seznam-wmt-<kod>.txt dosyasıyla doğrulanır. Betikle eklenen etiket kabul edilmez; site ara ara "
              "yeniden doğrulandığı için etiket ya da dosya kaldırılmaz.",
              "Seznam hedefleniyorsa her zaman.",
              "seznam-wmt meta etiketi şablonun head bölümüne doğrudan yazılır (Tag Manager ile değil).",
              "Site Seznam Webmaster'da (reporter.seznam.cz/wm) ana sayfanın head bölümüne sunucuda yazılan seznam-wmt meta "
              "etiketiyle ya da kök dizindeki seznam-wmt-<kod>.txt dosyasıyla doğrulanacak; doğrulama değeri Ortak Bilgiler › "
              "Hesap ve Etiket Kimlikleri'ne yazılacak; etiket / dosya kaldırılmayacaktır."),
            o("sitemap", "Site haritasını robots.txt'de belirt",
              "SeznamBot robots.txt'deki Sitemap satırını okur.",
              "Her Seznam kurulumunda.",
              "robots.txt'in sonunda Sitemap: https://ornek.cz/sitemap.xml satırı bulunur.",
              "Site haritası robots.txt'deki Sitemap satırıyla bildirilecektir."),
            o("indexnow", "IndexNow bildirimi",
              "Seznam IndexNow'u destekler (uç nokta search.seznam.cz/indexnow) ve bildirimi diğer katılımcılara iletir; ani "
              "yoğunlukta 429 yanıtı döner.",
              "İçeriği sık değişen siteler.",
              "Toplu fiyat güncellemesinde adresler tek istekte gönderilir; 429 gelirse istek bekletilip yeniden denenir.",
              "Değişen adresler IndexNow ile bildirilecek (Seznam uç noktası https://search.seznam.cz/indexnow; 429 yanıtında "
              "istek bekletilip yeniden denenecek); kurulum Site Haritası Standardı'ndaki IndexNow kuralına göre yapılacaktır."),
            o("bot", "SeznamBot erişimi ve tarama hızı",
              "SeznamBot robots.txt, güvenlik duvarı ve bot korumasında engellenmez; gerçek istekler ters DNS'te "
              "fulltextrobot-….seznam.cz adını taşır. Tarama yükü için Seznam robots.txt'de Request-rate yönergesini destekler.",
              "Bot koruması kullanan ya da sunucusu sınırlı siteler.",
              "SeznamBot grubunda Request-rate: 1/5s satırıyla tarama yükü sınırlanır.",
              "SeznamBot robots.txt, güvenlik duvarı, CDN bot koruması ve ülke engellemesinde engellenmeyecek (gerçek istekler "
              "ters DNS'te fulltextrobot-….seznam.cz); tarama yükü sorunu olursa SeznamBot grubunda Request-rate "
              "kullanılacaktır."),
        ],
        "agents": A(),
        "recommend": [{"field": "seo_engines", "map": {"seznam": ["verify", "sitemap", "indexnow", "bot"]}}],
    })
    return F


DESC_OLD = "belirler: SEO seviyesi"
DESC_NEW = "belirler: hedef arama motorları (Google, Bing, Yandex, Naver, Baidu, Seznam) ve kurulumları, SEO seviyesi"
SUBMIT_OLD = "Google Search Console ve Bing Webmaster Tools'a"
SUBMIT_NEW = ("Google Search Console ve Bing Webmaster Tools'a (Hedef Arama Motorları'nda seçildiyse Yandex Webmaster, Naver Search "
              "Advisor ve Baidu Search Resource Platform'a da; Seznam robots.txt'deki satırı okur)")

ENGINE_BOTS = o(
    "EngineBots", "Hedef arama motorlarının tarayıcılarını açık tut",
    "Hedef Arama Motorları'nda seçilen motorların tarayıcıları (Googlebot, Bingbot; seçildiyse Yandex'in tarayıcıları, Baiduspider, "
    "SeznamBot ve Naver'ın tarayıcısı) robots.txt'de, güvenlik duvarında ve bot korumasında yanlışlıkla engellenmez.",
    "Bot koruması, ülke engellemesi ya da hız sınırı kullanan siteler; Google dışında motor hedefleniyorsa her zaman.",
    "CDN'deki bot korumasının Bingbot'u ve SeznamBot'u engellediği fark edilir; ters DNS doğrulamalı istisna tanımlanır.",
    "Hedef Arama Motorları'nda seçilen motorların tarayıcıları (Googlebot, Bingbot; seçildiyse Yandex'in tarayıcıları, "
    "Baiduspider, SeznamBot ve Naver'ın tarayıcısı) robots.txt'de, güvenlik duvarında, CDN bot korumasında, ülke engellemesinde "
    "ve hız sınırlarında engellenmeyecek; bir motora özel User-agent grubu yazılırsa ortak kurallar o grupta da tekrarlanacak; "
    "kendini arama motoru tarayıcısı diye tanıtan istekler motorun belgelediği ters DNS yöntemiyle doğrulanacaktır.")

METRICA = {
    "value": "Yandex Metrica", "label": "Yandex Metrica", "rule": "Yandex Metrica kullanılacaktır.",
    "scenario": "Yandex'ten trafik alan ya da Rusça konuşan kitleye hitap eden sitelerde, Yandex aramalarıyla gelen ziyaretçileri ayrıntılı izlemek için.",
    "example": "Rusça sürüm için Yandex Metrica sayacı kurulur; Webvisor oturum kayıtlarında form alanları gizlenmiş görünür.",
    "explanation": ("Yandex'in ücretsiz web analitik aracıdır; trafik raporlarının yanında Webvisor adlı oturum kaydı sunar. Yalnız "
                    "analitik izni verilince yüklenmeli, Webvisor'da kişisel veri içeren alanlar gizlenmelidir. Yandex'in "
                    "Metrica koşullarında Türkiye (KVKK) hükmü yoktur; yurt dışı aktarım ayrıca değerlendirilir."),
    "ruleDetail": ("Yandex Metrica yalnız analitik izni verilince yüklenecek; Webvisor (oturum kaydı) açıksa parola ve ödeme "
                   "alanları kaydedilmeyecek, kişisel veri girilen alanlara ym-disable-keys, kişisel veri gösteren öğelere "
                   "ym-hide-content sınıfı verilecek; Metrica koşullarında Türkiye (KVKK) hükmü bulunmadığından yurt dışı aktarım "
                   "için KVKK standart sözleşmesi ve bildirimi ayrıca değerlendirilecektir."),
}

SEZNAM_ID = {"k": "seznam_verify", "label": "Seznam Webmaster — doğrulama değeri (seznam-wmt)", "ph": "AbCdEf1234567890",
             "re": "^[A-Za-z0-9_-]{4,128}$", "opt": True, "when": [{"field": "seo_engines", "in": ["seznam"]}]}
ID_WHEN = {"yandex_verify": [{"field": "seo_engines", "in": ["yandex"]}, {"field": "seo_yandex", "in": ["verify"]}],
           "yandex_metrica": [{"field": "analytics_tool", "in": ["Yandex Metrica"]}],
           "bing_verify": [{"field": "seo_engines", "in": ["bing"]}],
           "indexnow_key": [{"field": "sitemap_policy", "in": ["IndexNow"]}]}

AU_ENG = [
    o("naver", "Naver", "Naver Arama (Güney Kore).", "Güney Kore pazarına hitap eden siteler.",
      "Korece marka sorgularında sitenin görünümü örneklenir.",
      "Naver için marka ve öncelikli sorgularda sitenin görünümünü örnekle; Naver'ın tarayıcısının engellenmediğini ve IndexNow "
      "bildirimlerinin çalıştığını kontrol et."),
    o("baidu", "Baidu", "Baidu Arama (Çin anakarası).", "Çin anakarasına hitap eden siteler.",
      "ICP numarasının alt bilgide göründüğü ve Baiduspider'ın engellenmediği kontrol edilir.",
      "Baidu için ICP kayıt numarasının ana sayfanın alt bilgisinde göründüğünü, Baiduspider'ın engellenmediğini ve marka "
      "sorgularında sitenin görünümünü kontrol et; Çin anakarası dışından yapılan aramaların sonuçları tam yansıtmayabileceğini "
      "raporda belirt."),
    o("seznam", "Seznam", "Seznam Arama (Çekya).", "Çekya pazarına hitap eden siteler.",
      "Çekçe marka sorgularında sitenin görünümü örneklenir.",
      "Seznam için marka ve öncelikli sorgularda sitenin görünümünü örnekle; SeznamBot erişimini, seznam-wmt doğrulamasını ve "
      "IndexNow bildirimlerini kontrol et."),
]
AU_ACCESS = {"value": "ywm", "label": "Yandex Webmaster",
             "explanation": "Yandex'teki dizine ekleme, aramadan çıkarılan sayfalar ve uyarılar.",
             "scenario": "Yandex görünürlüğü hedefleniyorsa.",
             "example": "Aramadan çıkarılan sayfalar listesi dışa aktarılır.",
             "ruleDetail": "Yandex Webmaster verisi (ya da dışa aktarımı): dizine ekleme durumu, aramadan çıkarılan sayfalar, site haritaları ve uyarılar."}
AU_DATA = {"value": "ywm", "label": "Yandex Webmaster", "needs": ["ywm"],
           "explanation": "Yandex'teki dizine ekleme ve tarama verisi.",
           "scenario": "Yandex görünürlüğü hedefleniyorsa.",
           "example": "Yandex'in 80 sayfayı yinelenen içerik diye aramadan çıkardığı bulunur.",
           "ruleDetail": "Yandex'te dizine ekleme durumu, aramadan çıkarılan sayfalar ve nedenleri, site haritası durumu, site bölgesi ve Yandex Webmaster uyarıları."}

GUIDE_CRIT = ("Hedef arama motorları pazara göre baştan seçilir (Rusça kitle için Yandex, Güney Kore için Naver, Çin anakarası için "
              "Baidu, Çekya için Seznam); her biri için doğrulama, site haritası ve tarayıcı erişimi kurulur.")
GUIDE_PIT = ("Siteyi yalnız Google'a göre kurmak: Yandex'in Clean-param ve Crawl-delay farkı, Seznam'ın betikle eklenen doğrulama "
             "etiketini kabul etmemesi ya da Baidu'nun ICP koşulu sonradan büyük düzeltme gerektirir.")
GUIDE_RES = [
    {"title": "Bing Webmaster Tools — siteyi ekleme ve doğrulama", "url": "https://www.bing.com/webmasters/help/add-and-verify-site-12184f8b",
     "note": "Search Console'dan içe aktarma, BingSiteAuth.xml, msvalidate.01 meta etiketi ve CNAME yöntemleri."},
    {"title": "Bing Webmaster Tools — Crawl Control", "url": "https://www.bing.com/webmasters/help/crawl-control-55a30303",
     "note": "Saat bazında tarama hızı; robots.txt'deki Crawl-delay bu ayarın önüne geçer."},
    {"title": "Yandex Webmaster — site sahipliğini doğrulama", "url": "https://yandex.com/support/webmaster/en/service/rights",
     "note": "HTML dosyası, yandex-verification meta etiketi ve DNS TXT; www'li ve www'siz adres ayrı site."},
    {"title": "Yandex — Clean-param yönergesi", "url": "https://yandex.com/support/webmaster/robot-workings/clean-param.html",
     "note": "İçeriği değiştirmeyen parametreleri Yandex'e bildirme; sözdizimi ve örnek."},
    {"title": "Yandex — Crawl-delay ve tarama hızı", "url": "https://yandex.com/support/webmaster/robot-workings/crawl-delay.html",
     "note": "Yandex 22.02.2018'den beri Crawl-delay'i dikkate almıyor; hız Yandex Webmaster'dan ayarlanır."},
    {"title": "Yandex — Host yerine 301 yönlendirme", "url": "https://webmaster.yandex.ru/blog/301-y-redirekt-polnostyu-zamenil-direktivu-host",
     "note": "Mart 2018 duyurusu (Rusça): ana adres sayfa sayfa 301 ile belirtilir."},
    {"title": "Yandex Webmaster — site bölgesi", "url": "https://www.yandex.com/support/webmaster/en/site-geography/site-region",
     "note": "Bölge seçimi, moderatör incelemesi ve birden çok bölge koşulu."},
    {"title": "IndexNow — katılan arama motorları", "url": "https://www.indexnow.org/searchengines.json",
     "note": "Bing, Yandex, Seznam, Naver, Yep, Internet Archive ve Amazon; Google listede yok."},
    {"title": "Baidu Search Resource Platform — site doğrulama", "url": "https://ziyuan.baidu.com/college/articleinfo?id=1003",
     "note": "Dosya ve HTML etiketi yöntemleri (Çince)."},
    {"title": "Baidu — bağlantı ve site haritası gönderimi", "url": "https://ziyuan.baidu.com/college/courseinfo?id=267&page=2",
     "note": "API, site haritası ve elle gönderim; sınırlar (Çince, 2020)."},
    {"title": "Alibaba Cloud — ICP kaydı nedir", "url": "https://www.alibabacloud.com/help/en/icp-filing/basic-icp-service/product-overview/what-is-an-icp-filing",
     "note": "ICP kaydı yalnız Çin anakarasındaki sunucular için; kayıtsız alan adına erişim engellenir."},
    {"title": "Seznam Webmaster", "url": "https://o-seznam.cz/napoveda/vyhledavani/seznam-webmaster/",
     "note": "seznam-wmt meta etiketi ve dosya doğrulaması (Çekçe)."},
    {"title": "SeznamBot", "url": "https://o-seznam.cz/napoveda/vyhledavani/en/seznambot-crawler/",
     "note": "SeznamBot'un kimliği ve ters DNS doğrulaması."},
    {"title": "DuckDuckGo — sonuçlar nereden gelir", "url": "https://duckduckgo.com/duckduckgo-help-pages/results/sources",
     "note": "Klasik bağlantı sonuçları büyük ölçüde Bing'den."},
]


def fidx(D):
    return {f["id"]: n for n, f in enumerate(D["fields"])}


def undo(D):
    kit = D.pop(KIT, None)
    if not kit:
        return False
    D["fields"] = [f for f in D["fields"] if f["id"] not in kit["added"]]
    ix = fidx(D)
    for fid, orig in kit["orig"].items():
        D["fields"][ix[fid]] = orig
    D["seoAudit"]["access"].pop("ywm", None)
    D["sectionGuides"]["seo"] = kit["guide"]
    next(s for s in D["sections"] if s["id"] == "seo")["desc"] = kit["desc"]
    return True


def add_opt(f, opt, after=None):
    vals = [x["value"] for x in f["options"]]
    assert opt["value"] not in vals, (f["id"], opt["value"])
    k = vals.index(after) + 1 if after else len(vals)
    f["options"].insert(k, opt)


def add_rec(f, rec):
    r = f.get("recommend")
    if r is None:
        f["recommend"] = [rec]
    elif isinstance(r, dict):
        f["recommend"] = [r, rec]
    else:
        r.append(rec)


def apply(D):
    ix = fidx(D)
    for fid in MOD:
        assert fid in ix, f"alan yok: {fid}"
    added = [f["id"] for f in new_fields([])]
    for fid in added:
        assert fid not in ix, f"alan zaten var: {fid}"
    assert ix["seo_level"] is not None and D["fields"][ix["seo_level"]]["section"] == "seo"
    assert "ywm" not in D["seoAudit"]["access"]
    D[KIT] = {"added": added, "orig": {fid: copy.deepcopy(D["fields"][ix[fid]]) for fid in MOD},
              "guide": copy.deepcopy(D["sectionGuides"]["seo"])}
    sec = next(s for s in D["sections"] if s["id"] == "seo")
    D[KIT]["desc"] = sec["desc"]
    assert sec["desc"].count(DESC_OLD) == 1, "Teknik SEO açıklaması beklenen biçimde değil"
    sec["desc"] = sec["desc"].replace(DESC_OLD, DESC_NEW)
    FI = {f["id"]: f for f in D["fields"]}
    agents = FI["sitemap_policy"].get("agents", [])
    k = ix["seo_level"]
    D["fields"][k:k] = new_fields(agents)
    FI = {f["id"]: f for f in D["fields"]}
    # site haritası: bildirim metni + öneri
    sm = FI["sitemap_policy"]
    sub = next(x for x in sm["options"] if x["value"] == "Submit")
    for key in ("explanation", "ruleDetail"):
        assert sub[key].count(SUBMIT_OLD) == 1, key
        sub[key] = sub[key].replace(SUBMIT_OLD, SUBMIT_NEW)
    add_rec(sm, {"field": "seo_engines", "map": {"google": ["Submit"], "bing": ["Submit", "IndexNow"], "yandex": ["Submit", "IndexNow"],
                                                 "naver": ["Submit", "IndexNow"], "seznam": ["Submit", "IndexNow"], "baidu": ["Submit"]}})
    # robots.txt
    rb = FI["robots_policy"]
    add_opt(rb, ENGINE_BOTS, after="GroupRules")
    add_rec(rb, {"field": "seo_engines", "map": {e: ["EngineBots", "GroupRules"] for e in ENG if e != "google"}})
    # analitik
    add_opt(FI["analytics_tool"], copy.deepcopy(METRICA), after="Plausible")
    # kimlikler
    ids = FI["mk_ids"]["accounts"]
    keys = [a["k"] for a in ids]
    for k2, w in ID_WHEN.items():
        a = ids[keys.index(k2)]
        a["when"] = list(a.get("when", [])) + [x for x in w if x not in a.get("when", [])]
    assert "seznam_verify" not in keys
    ids.insert(keys.index("yandex_verify") + 1, dict(SEZNAM_ID))
    # SEO Denetimi
    ae = FI["au_engines"]
    for x in AU_ENG:
        add_opt(ae, x, after=[v["value"] for v in ae["options"]][[v["value"] for v in ae["options"]].index("ai") - 1])
    add_rec(ae, {"field": "seo_engines", "map": {e: [e] for e in ENG}})
    add_opt(FI["au_access"], dict(AU_ACCESS), after="bwt")
    add_opt(FI["au_data_checks"], dict(AU_DATA), after="bwt")
    add_rec(FI["au_data_checks"], {"field": "au_engines", "map": {"bing": ["bwt"], "yandex": ["ywm"]}})
    D["seoAudit"]["access"]["ywm"] = "Yandex Webmaster"
    # Yapay Zekâ › Microsoft Copilot ve Bing
    add_rec(FI["yz_services"], {"field": "seo_engines", "map": {"bing": ["microsoft"]}})
    add_rec(FI["yz_microsoft"], {"field": "seo_engines", "map": {"bing": ["bwt", "indexnow", "indexnow_key"]}})
    # rehber
    g = D["sectionGuides"]["seo"]
    g["criteria"].append(GUIDE_CRIT)
    g["pitfalls"].append(GUIDE_PIT)
    have = {r["url"] for r in g["resources"]}
    g["resources"].extend(copy.deepcopy(r) for r in GUIDE_RES if r["url"] not in have)
    # denetim: showIf / recommend başvuruları gerçekten var mı
    allids = {f["id"] for f in D["fields"]}
    for f in D["fields"]:
        for c in f.get("showIf", []) or []:
            assert c["field"] in allids, (f["id"], c)
        r = f.get("recommend") or []
        for c in ([r] if isinstance(r, dict) else r):
            assert c["field"] in allids, (f["id"], c)
            vals = {x["value"] for x in f.get("options", [])}
            if f["id"] in added + MOD:
                for v in sum(c["map"].values(), []):
                    assert v in vals, (f["id"], v)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    path = args[0] if args else "web-proje-gelistirme.html"
    html = open(path, encoding="utf-8").read()
    key = "const DATA="
    i = html.index(key) + len(key)
    D, end = json.JSONDecoder().raw_decode(html[i:])
    assert json.dumps(D, ensure_ascii=False) == html[i:i + end], "DATA serileştirmesi birebir değil"
    assert "seoEngineNavKit" not in D, "önce seo_motor_menu_ekle.py --undo (motor bölümleri)"
    was = undo(D)
    if "--undo" not in sys.argv:
        apply(D)
    out = json.dumps(D, ensure_ascii=False)
    assert "</script" not in out.lower() and "<!--" not in out
    open(path, "w", encoding="utf-8").write(html[:i] + out + html[i + end:])
    print(("geri alındı" if "--undo" in sys.argv else ("yeniden uygulandı" if was else "uygulandı"))
          + f": {len(D['fields'])} alan")


if __name__ == "__main__":
    main()
