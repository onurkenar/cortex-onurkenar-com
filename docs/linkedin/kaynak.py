# -*- coding: utf-8 -*-
"""12. LinkedIn menüsü — veri kaynağı (2026-12-10, kullanıcı isteği: "linkedin reklam türleri ve reklam oluşturma ile ilgili
talimatların olduğu bir bölüm oluşturmak istiyorum, reklam yayınlama / uygulama için seçimlere göre otomatik bir prompt da oluşmalı";
kararlar: ayrı ana menü "LinkedIn", prompt hem Campaign Manager kurulumu + reklam metinleri hem site kodu, kapsam: hedef / yapı /
teklif, hedefleme, reklam türleri ve ölçüler, kreatif / test / ölçüm; kampanya kayıt ekranı sonraya).
Pazarlama › Reklam › LinkedIn Ads (mk_li) bu menüye taşınır; alan kimlikleri aynı (kayıtlı seçimler korunur).
Çalıştırma: python3 -I docs/linkedin/kaynak.py → linkedin.json → linkedin_ekle.py. Elle JSON yazılmaz.
Bilgiler 2026-12-10'da LinkedIn yardım merkezinden (linkedin.com/help/lms), business.linkedin.com'dan, LinkedIn reklam politikasından
ve learn.microsoft.com/linkedin'den başsız Chrome ile okunarak doğrulandı. LinkedIn hiyerarşiyi yeniden adlandırdı: Ad account →
Campaign (eski campaign group) → Ad set (eski campaign) → Ad; metinler yeni adlarla yazıldı."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kaynak_ortak import *  # noqa: F401,F403

H = 'https://www.linkedin.com/help/lms/answer/'
SRC_OBJ = R('LinkedIn — Kampanya hedefleri', H + 'a424570', 'Sekiz hedef, huni katmanı ve önerilen optimizasyon hedefi.')
SRC_OBJFMT = R('LinkedIn — Hedefe göre reklam türleri', H + 'a422880', 'Hangi hedefte hangi reklam türünün kullanılabileceği.')
SRC_STRUCT = R('LinkedIn — Hesap yapısı (reklam hesabı, kampanya, reklam seti, reklam)', H + 'a420420', 'Dört seviyeli hiyerarşi; eski adlar campaign group ve campaign.')
SRC_CAMP = R('LinkedIn — Kampanyalar (eski kampanya grupları) ve Dynamic Group Budget', H + 'a424035', 'Reklam seti başka kampanyaya taşınamaz; DGB açıkken en çok 50 reklam seti.')
SRC_ACC = R('LinkedIn — Reklam hesabı açma', H + 'a426102', 'Para birimi ve LinkedIn sayfası hesap açıldıktan sonra değiştirilemez.')
SRC_BM = R('LinkedIn — Business Manager', H + 'a723823', 'Hesap ve sayfanın tek sahibi, iş ortaklığı, toplu ödeme, paylaşılan kitleler.')
SRC_CUR = R('LinkedIn — Desteklenen para birimleri', H + 'a417960', 'Türk lirası (TRY) listede; para birimi sonradan değişmez.')
SRC_TAX = R('LinkedIn — Vergi numarası ekleme', H + 'a417903', 'Billing › How you\'ll pay › Manage › Add Tax ID; hesap başına tek vergi numarası.')
SRC_BID = R('LinkedIn — Teklif stratejileri', H + 'a421112', 'Maximum delivery, cost cap (web sitesi dönüşümlerinde yok), manuel teklif.')
SRC_BUD = R('LinkedIn — Bütçe türleri ve harcama temposu', H + 'a422101', 'Günlük bütçe bir günde %100 fazlasına kadar harcanabilir; haftalık toplam 7 katını geçmez.')
SRC_MINB = R('LinkedIn — Bütçeyi en iyi kullanma (en düşük bütçeler)', 'https://business.linkedin.com/advertise/ads/best-practices/maximize-your-budget', 'En düşük günlük bütçe 10 USD; Dynamic Group Budget\'ta kampanya günlük bütçesi en az 30 USD.')
SRC_SCHED = R('LinkedIn — Takvim ve optimizasyon ayarları', H + 'a427572', 'Reklam seti 00:00 UTC\'de başlar, 23:59 UTC\'de biter.')
SRC_TGT = R('LinkedIn — Hedefleme seçenekleri', H + 'a424655', 'Konum ve profil dili zorunlu; şirket, iş deneyimi, eğitim, ilgi alanı hedeflemesi; hassas hedefleme yasak.')
SRC_SIZE = R('LinkedIn — Kitle büyüklüğü', H + 'a423690', 'En küçük kitle 300 üye; genel öneri en az 50.000.')
SRC_EXP = R('LinkedIn — Kitle genişletme (Audience Expansion)', H + 'a418929', 'Uygun reklam setlerinde varsayılan olarak açık gelir.')
SRC_LAL = R('LinkedIn — Lookalike kitlelerin kaldırılması', H + 'a423698', '29 Şubat 2024\'te kaldırıldı; yerine Predictive audiences.')
SRC_PRED = R('LinkedIn — Predictive audiences', H + 'a1631056', 'Lead Gen Form, liste, dönüşüm ya da yeniden hedefleme kaynağından; en az 300 üye.')
SRC_MATCH = R('LinkedIn — Eşleşen kitleler (Matched Audiences)', H + 'a1489764', 'Kişi / şirket listesi, site yeniden hedefleme, etkileşim kitleleri.')
SRC_LIST = R('LinkedIn — Liste yükleme kuralları', H + 'a423102', 'En az 300 satır; en çok 300.000 kayıt; şirket listesi 90 gün kullanılmazsa süresi dolar.')
SRC_LAN = R('LinkedIn — LinkedIn Audience Network', H + 'a423409', 'Yalnız tek görsel, carousel, doküman ve videoda; izin / engel listeleri.')
SRC_IMG = R('LinkedIn — Tek görselli reklam ölçüleri', H + 'a426534', 'Oranlar, dosya ve metin sınırları.')
SRC_VID = R('LinkedIn — Video reklam ölçüleri', H + 'a424737', 'MP4, 75 KB–500 MB, 3 sn–30 dk, oranlar, altyazı.')
SRC_CAR = R('LinkedIn — Carousel reklam ölçüleri', H + 'a427022', '2–10 kart, giriş metni en çok 255 karakter.')
SRC_DOC = R('LinkedIn — Doküman reklamları', H + 'a493903', 'PDF / PPT / DOC; lead üretiminde yalnız PDF.')
SRC_EVT = R('LinkedIn — Etkinlik reklamları', H + 'a462024', 'Giriş metni en çok 600 karakter; dört hedefte kullanılır.')
SRC_MSG = R('LinkedIn — Mesaj reklamları', H + 'a425533', 'Konu 60, mesaj 1.500 karakter; AEA ve İsviçre\'de onay veren üyelere.')
SRC_CONV = R('LinkedIn — Sohbet (conversation) reklamları', H + 'a426057', 'Mesaj başına en çok 5, konuşma başına en çok 50 CTA.')
SRC_TXT = R('LinkedIn — Metin reklamları', H + 'a423705', 'Başlık 25, açıklama 75 karakter; yalnız masaüstü.')
SRC_SPOT = R('LinkedIn — Spotlight reklamları', H + 'a425222', 'Dinamik, kişiselleştirilmiş masaüstü reklamı.')
SRC_FOL = R('LinkedIn — Takipçi (follower) reklamları', H + 'a420350', 'Sayfa takipçisi kazandıran dinamik reklam.')
SRC_TLA = R('LinkedIn — Thought Leader reklamları', H + 'a1399568', 'Çalışanın ya da kişinin gönderisini izniyle tanıtma.')
SRC_CTV = R('LinkedIn — Connected TV reklamları', H + 'a5966603', 'Yalnız ABD, Kanada ve Birleşik Krallık hedeflenebilir.')
SRC_LGF = R('LinkedIn — Lead Gen Form oluşturma', H + 'a423364', 'En çok 12 alan, 3 özel soru, 5 onay kutusu; gizlilik politikası zorunlu.')
SRC_LGD = R('LinkedIn — Lead indirme ve saklama', H + 'a425750', 'Üye profil verisi 1 yıl saklanır; CSV indirme ve CRM eşitleme.')
SRC_TAG = R('LinkedIn — Insight Tag kurulumu', H + 'a418880', 'Signals manager; hassas veri toplanan sayfalara kurulmaz.')
SRC_CAPI = R('LinkedIn — Conversions API', H + 'a1655394', 'İş ortağı ya da doğrudan entegrasyon; e-posta SHA-256; veri 180 günde silinir.')
SRC_DEDUP = R('LinkedIn — Insight Tag ve Conversions API tekilleştirme', H + 'a5967630', 'Aynı eventId iki kaynaktan gelirse Insight Tag olayı sayılır.')
SRC_EVTS = R('LinkedIn — Dönüşüm olay türleri', H + 'a528686', 'lead, contact, book_appointment, register_event, qualified_lead …')
SRC_POL = R('LinkedIn — Reklam politikaları', 'https://www.linkedin.com/legal/ads-policy', 'Yasaklı ve kısıtlı içerik, hassas hedefleme yasağı, bağlantı ve metin kuralları; inceleme genelde 24 saat.')
SRC_REJ = R('LinkedIn — Reklam reddi ve itiraz', H + 'a416939', 'Reddedilen reklam düzenlenince yeniden incelenir.')
SRC_API = R('LinkedIn Marketing API — erişim katmanları', 'https://learn.microsoft.com/en-us/linkedin/marketing/integrations/marketing-tiers', 'Development katmanında en çok 5 reklam hesabında düzenleme; OAuth ile üye onayı.')
SRC_RAR = R('LinkedIn — Revenue Attribution Report', 'https://business.linkedin.com/marketing-solutions/revenue-attribution-report', 'CRM bağlanarak gelir, ROAS ve pipeline raporu (HubSpot, Dynamics 365, Salesforce).')

# Hedef → kullanılabilen reklam türleri (a422880; Thought Leader video Video views'ta da — a1399568; Lead Gen Form lead üretiminde)
OBJ_FMT = {
 'brand_awareness': ['single_image', 'carousel', 'video', 'event', 'text_dynamic', 'spotlight', 'follower', 'document', 'article', 'thought_leader', 'conversation', 'ctv'],
 'website_visits': ['single_image', 'carousel', 'video', 'event', 'text_dynamic', 'spotlight', 'message', 'conversation', 'document'],
 'engagement': ['single_image', 'carousel', 'video', 'event', 'follower', 'document', 'article', 'thought_leader', 'conversation'],
 'video_views': ['video', 'thought_leader'],
 'lead_generation': ['single_image', 'carousel', 'video', 'event', 'message', 'conversation', 'document', 'article', 'lead_form'],
 'website_conversions': ['single_image', 'carousel', 'video', 'event', 'text_dynamic', 'message', 'spotlight', 'document', 'conversation'],
 'job_applicants': ['single_image', 'spotlight'],
 'talent_leads': [],
}

SECTIONS_NEW = [
 {'id': 'ln_account', 'name': 'Hesap, Sayfa ve Erişim', 'en': 'LinkedIn Ad Account, Page & Access', 'icon': '▣',
  'desc': 'LinkedIn reklam hesabının kimin adına ve hangi para birimiyle açılacağını, şirket sayfası bağlantısını, Business Manager\'ı, kullanıcı rollerini, faturalandırmayı ve vergi numarasını belirler',
  'guide': {'purpose': 'LinkedIn reklamları bir reklam hesabından, bir LinkedIn şirket sayfası adına yayınlanır. Bu bölüm hesabın kurumun varlığı olarak açılmasını, sonradan değiştirilemeyen ayarların (para birimi, şirket sayfası) baştan doğru seçilmesini ve erişimin en düşük yetkiyle verilmesini sağlar.',
            'criteria': ['Reklam hesabı kurumun Business Manager\'ında mı? Bir reklam hesabının ve bir sayfanın sahibi yalnız bir Business Manager olabilir; ajans iş ortaklığıyla erişir.',
                         'Para birimi doğru mu? Para birimi ve şirket sayfası hesap açıldıktan sonra değiştirilemez; farklı para birimi için yeni hesap açılır. Türk lirası (TRY) desteklenir.',
                         'Türk vergi numarası faturalandırmaya girildi mi? Girilmezse LinkedIn faturaya %20 KDV ekler.',
                         'Her kullanıcının rolü işine uygun mu? Reklam yazan kişi creative manager, rapor okuyan viewer yeterlidir.'],
            'pitfalls': ['Hesabı bir çalışanın ya da ajansın kişisel profiliyle açıp sahipliği orada bırakmak.',
                         'Para birimini yanlış seçmek: düzeltmek için yeni hesap açmak ve bütün kitleleri yeniden kurmak gerekir.',
                         'Ayrılan çalışanların erişimini kaldırmamak.'],
            'resources': [SRC_STRUCT, SRC_ACC, SRC_BM, SRC_CUR, SRC_TAX]}},
 {'id': 'ln_campaign', 'name': 'Kampanya Hedefleri, Yapısı ve Bütçe', 'en': 'LinkedIn Objectives, Structure & Budget', 'icon': '◎',
  'desc': 'LinkedIn kampanya hedeflerini, kampanya ve reklam seti yapısını, adlandırmayı, teklif stratejisini, bütçe türünü ve takvimi belirler',
  'guide': {'purpose': 'LinkedIn\'de her reklam setinin tek bir hedefi vardır ve hedef, reklam seti yayına girdikten sonra değiştirilemez. Bu bölüm hangi hedeflerle çalışılacağını, kampanyaların (eski adıyla kampanya grupları) nasıl düzenleneceğini, teklif stratejisini ve bütçenin nasıl kurulacağını belirler. Uygulama Promptu bu kararlardan hedef başına bir kampanya planı çıkarır.',
            'criteria': ['Hedef iş sonucuna uyuyor mu? Talep toplanacaksa Lead generation ya da Website conversions, tanınırlık için Brand awareness, içerik etkileşimi için Engagement.',
                         'Bütçe seçilen hedef sayısını taşıyor mu? Küçük bütçeyi çok hedefe bölmek hiçbirinde öğrenme verisi bırakmaz.',
                         'Teklif stratejisi hedefle uyumlu mu? Cost cap Website conversions hedefinde yoktur; Qualified leads ve Reach optimizasyonunda yalnız Maximum delivery kullanılır.'],
            'pitfalls': ['Yayındaki reklam setinin hedefini ya da reklam türünü değiştirmeye çalışmak: değiştirilemez, yeni reklam seti açılır.',
                         'Reklam setini yanlış kampanyaya koymak: başka kampanyaya taşınamaz, yalnız çoğaltılabilir.',
                         'Günlük bütçenin bir günde iki katına kadar harcanabileceğini hesaba katmamak.'],
            'resources': [SRC_OBJ, SRC_OBJFMT, SRC_CAMP, SRC_BID, SRC_BUD, SRC_MINB, SRC_SCHED]}},
 {'id': 'ln_targeting', 'name': 'Hedefleme ve Kitleler', 'en': 'LinkedIn Targeting & Audiences', 'icon': '◉',
  'desc': 'Konum ve dil, şirket ve iş deneyimi hedeflemesi, eşleşen kitleler (site yeniden hedefleme, firma ve kişi listeleri), tahmine dayalı kitleler, kitle genişletme, Audience Network ve hariç tutulacak kitleleri belirler',
  'guide': {'purpose': 'LinkedIn\'in gücü iş bilgisine göre hedeflemedir: şirket, sektör, firma büyüklüğü, unvan, fonksiyon, kıdem ve beceriler. Bu bölüm hangi boyutlarla hedefleneceğini, hangi eşleşen kitlelerin kurulacağını ve kimlerin dışarıda bırakılacağını belirler. Satış İstihbaratı menüsündeki ideal müşteri profili ve hedef hesap listesi varsa hedefleme onunla uyumlu kurulur.',
            'criteria': ['Konum ve profil dili seçildi mi? İkisi de zorunludur; dil reklam eklendikten sonra değiştirilemez.',
                         'Kitle yeterince büyük mü? En küçük kitle 300 üyedir; LinkedIn genel olarak en az 50.000, Sponsored Content ve mesaj reklamları için en az 300.000 önerir.',
                         'Hedef hesap listesi (ABM) firma listesi olarak yüklenebilir mi? Liste en az 300 satır olmalıdır.',
                         'Mevcut müşteriler, çalışanlar ve dönüşüm yapmış kişiler hariç tutuluyor mu?'],
            'pitfalls': ['Unvan, sektör ve beceri hedeflemesini üst üste daraltıp kitleyi öğrenemeyecek kadar küçültmek.',
                         'Kitle genişletmenin varsayılan olarak açık geldiğini fark etmemek.',
                         'Hassas kategorilere (sağlık, din, siyasi görüş, gelir …) göre hedefleme denemek: LinkedIn politikası yasaklar.',
                         'Lookalike kitle aramak: 29 Şubat 2024\'te kaldırıldı; yerine tahmine dayalı kitleler (Predictive audiences) var.'],
            'resources': [SRC_TGT, SRC_SIZE, SRC_MATCH, SRC_LIST, SRC_PRED, SRC_EXP, SRC_LAL, SRC_LAN]}},
 {'id': 'ln_leadgen', 'name': 'Lead Gen Form ve CRM', 'en': 'LinkedIn Lead Gen Forms & CRM', 'icon': '▤',
  'desc': 'LinkedIn içinde açılan talep formunun alanlarını, onay kutularını, gizli alanlarını, teşekkür ekranını ve taleplerin CRM\'e nasıl ve ne hızla aktarılacağını belirler',
  'guide': {'purpose': 'Lead Gen Form, LinkedIn profil bilgisiyle önceden dolan ve siteye gitmeden doldurulan talep formudur. Bu bölüm formun hangi alanları soracağını, açık izin ve aydınlatmanın nasıl yapılacağını ve taleplerin satış ekibine nasıl ulaşacağını belirler. Reklam türlerinde Lead Gen Form seçilince açılır.',
            'criteria': ['Form yalnız talebi işlemek için gereken alanları mı soruyor? En çok 12 alan; ad, soyad ve e-posta varsayılan olarak bunlara dahil.',
                         'Gizlilik politikası adresi yalnız gizlilik politikasına ayrılmış bir sayfa mı? LinkedIn bunu zorunlu tutar.',
                         'Talepler CRM\'e otomatik mi akıyor, yoksa elle mi indiriliyor? Elle indiriliyorsa kim, ne sıklıkla?'],
            'pitfalls': ['Pazarlama izni kutusunu zorunlu yapmak ya da önceden işaretlemek.',
                         'Formun dilini reklam setinin dilinden farklı seçmek: form dili kaydedildikten sonra değişmez.',
                         'LinkedIn\'de profil verisinin yalnız 1 yıl saklandığını unutup talepleri zamanında aktarmamak.'],
            'resources': [SRC_LGF, SRC_LGD, R('KVKK — Aydınlatma Yükümlülüğü', 'https://www.kvkk.gov.tr/Icerik/2033/Aydinlatma-Yukumlulugu-', 'Form verisini toplarken aydınlatma.')]}},
 {'id': 'ln_measure', 'name': 'Ölçüm: Insight Tag ve Conversions API', 'en': 'LinkedIn Insight Tag & Conversions API', 'icon': '◇',
  'desc': 'Sitedeki LinkedIn Insight Tag\'ini, takip edilecek dönüşümleri, sunucu taraflı Conversions API\'yi ve raporlamayı belirler',
  'guide': {'purpose': 'LinkedIn\'in dönüşüm hedefli kampanyaları ve site yeniden hedefleme kitleleri sitedeki ölçüme dayanır. Bu bölüm Insight Tag\'in onaya bağlı kurulmasını, hangi işlemlerin dönüşüm sayılacağını, sunucu taraflı Conversions API\'nin kurulup kurulmayacağını ve sonuçların nasıl raporlanacağını belirler. Kodla yapılan işleri Uygulama Promptu Claude Code\'a verir.',
            'criteria': ['Etiket yalnız pazarlama çerezlerine onay verilince mi yükleniyor?',
                         'Dönüşümler işlem gerçekten tamamlanınca mı tetikleniyor (form sunucuda kaydedildi, ödeme onaylandı)?',
                         'Conversions API kullanılacaksa tarayıcı ve sunucu olaylarında aynı olay kimliği (eventId) gönderiliyor mu?'],
            'pitfalls': ['Etiketi sağlık, finans gibi hassas bilgi toplanan sayfalara kurmak: LinkedIn bunu istemez.',
                         'Teşekkür sayfasının adresini dönüşüm saymak: sayfa yenilenince ya da doğrudan açılınca sahte dönüşüm oluşur.',
                         'Conversions API jetonunu tarayıcı koduna koymak.'],
            'resources': [SRC_TAG, SRC_CAPI, SRC_DEDUP, SRC_EVTS, SRC_RAR]}},
 {'id': 'ln_optimize', 'name': 'Test ve Optimizasyon', 'en': 'LinkedIn Testing & Optimization', 'icon': '↻',
  'desc': 'Reklamların hangi sıklıkla gözden geçirileceğini, neyin nasıl test edileceğini, kreatif yenileme ve bütçe kaydırma kurallarını belirler',
  'guide': {'purpose': 'LinkedIn\'de tıklama ve gösterim maliyeti yüksektir; bütçe performansı düşük reklamda kalmamalıdır. Bu bölüm düzenli gözden geçirmeyi, test kurallarını ve kreatif yenilemeyi belirler.',
            'criteria': ['Her testte tek değişken mi değişiyor (metin, görsel, kitle ya da teklif)?',
                         'Karar için yeterli veri bekleniyor mu? Öğrenme dönemindeki reklam setinde sık değişiklik sonucu bozar.',
                         'Lead kalitesi CRM\'den geri okunuyor mu? Yalnız form sayısına göre optimizasyon düşük kaliteli talebe kayabilir.'],
            'pitfalls': ['Aynı anda hem kitleyi hem kreatifi değiştirip neyin işe yaradığını bilememek.',
                         'Uzun süre aynı kreatifi göstermek: aynı kitle aynı reklamı gördükçe ilgi düşer.',
                         'Yalnız tıklama oranına bakıp maliyet / nitelikli talep oranını izlememek.'],
            'resources': [SRC_BID, SRC_REJ]}},
 {'id': 'ln_report', 'name': 'Uygulama Promptu', 'en': 'LinkedIn Ads Implementation Prompt', 'icon': '✎',
  'desc': 'Seçimlerden üretilecek LinkedIn reklam promptunun hangi işleri yaptıracağını (Campaign Manager kurulumu, reklam metinleri, site kodu, CRM, raporlama) ve kurulumun nasıl yapılacağını belirler; prompt bu bölümün başından kopyalanır ya da indirilir',
  'guide': {'purpose': 'Bu bölüm LinkedIn menüsündeki bütün kararları tek bir uygulama talimatına çevirir: kampanya planı (hedef başına kampanya, hedefe uygun reklam türleri), Campaign Manager kurulum sırası, seçilen reklam türlerinin ölçü ve karakter kurallarıyla reklam metni üretim görevi ve sitede yapılacak Insight Tag / Conversions API işleri. Prompt Claude Code\'a (site kodu ve kurulum) ya da claude.ai\'a (reklam metinleri) verilir.',
            'criteria': ['Promptu kim kullanacak? Site kodu Claude Code ister; reklam metinleri claude.ai\'da da yazılabilir.',
                         'Campaign Manager\'a nasıl erişilecek? Claude reklam hesabına doğrudan bağlanamaz; Marketing API erişimi onaylı bir uygulama ve üye onayı ister.',
                         'Kampanyalar yayına kim alacak? Prompt kampanyaları taslak olarak kurdurur; yayına alma kullanıcı onayıyla olur.'],
            'pitfalls': ['Promptu kararlar tamamlanmadan almak: eksik kararlar promptta boş kalır, kartın eksik listesine bakın.',
                         'Claude\'a şifre ya da erişim jetonu vermek.',
                         'Reklamları inceleme süresi düşünülmeden başlangıç gününe bırakmak: LinkedIn incelemesi genelde 24 saat sürer; reklam setini en az 48 saat önce kurmak önerilir.'],
            'resources': [SRC_API, SRC_POL, SRC_REJ]}},
]

SECTION_SET = {'mk_li': {'name': 'Reklam Türleri ve Kreatif', 'en': 'LinkedIn Ad Formats & Creative',
                         'desc': 'Kullanılacak LinkedIn reklam türlerini (ölçü ve karakter sınırlarıyla), B2B mesaj eksenini, reklam metni kurallarını ve varyasyon sayısını belirler'}}
GUIDE_SET = {'mk_li': {'purpose': 'Bu bölüm LinkedIn\'de hangi reklam türlerinin kullanılacağını ve reklam metninin nasıl yazılacağını belirler. Her reklam türünün ölçü, dosya ve karakter sınırları seçeneğin kuralında yazılıdır; Uygulama Promptu reklam metni üretim görevini bu sınırlarla verir. Reklam türü reklam seti yayına girdikten sonra değiştirilemez ve her tür her hedefte kullanılamaz (Kampanya Hedefleri kararı).',
                       'criteria': ['Seçilen reklam türleri seçilen hedeflerde kullanılabiliyor mu? Ör. Video views hedefi yalnız videoyla, Job applicants iş ilanı reklamlarıyla çalışır.',
                                    'Kreatif üretimi seçilen türlere yetiyor mu? Video ve carousel ayrı tasarım işi ister.',
                                    'Reklam metni ilk 150 karakterde değer önerisini veriyor mu? Daha uzun giriş metni akışta kırpılır.'],
                       'pitfalls': ['Reklam metninde "LinkedIn" adını kullanmak ya da aşırı emoji / büyük harf: politika gereği reddedilebilir.',
                                    'Açılış sayfasının dilini ve fiyatını reklamla tutarsız bırakmak.',
                                    'Mesaj reklamlarının AEA ve İsviçre\'de yalnız onay veren üyelere gittiğini unutmak.'],
                       'resources': [SRC_OBJFMT, SRC_IMG, SRC_VID, SRC_CAR, SRC_DOC, SRC_EVT, SRC_MSG, SRC_CONV, SRC_TXT, SRC_SPOT, SRC_FOL, SRC_TLA, SRC_CTV, SRC_POL]}}

# ---------- 12.x Hesap, Sayfa ve Erişim ----------
F_ACC = [
 M('ln_account_owner', 'Reklam Hesabının Sahibi', 'Ad Account Ownership', 'select',
   'LinkedIn reklam hesabının ve şirket sayfasının hangi Business Manager\'a ait olacağını belirler. Bir reklam hesabının ve bir sayfanın sahibi yalnız bir Business Manager olabilir.',
   'Kurum reklamları kendisi ya da bir ajansla yürütecekse.', 'Hesap kurumun Business Manager\'ında; ajans iş ortaklığıyla erişiyor.',
   'LinkedIn reklam hesabının sahibi: {label}.', [LI, PAID],
   [O('company', 'Kurumun Business Manager\'ı (önerilen)', 'Hesap ve sayfa kurumun Business Manager\'ında açılır; ajans ya da danışman Business Manager iş ortaklığıyla erişir.', 'Hemen her durumda.', 'Ajans değişince hesap, kitleler ve geçmiş veriler kurumda kalır.',
      'Reklam hesabı ve şirket sayfası kurumun Business Manager\'ında açılır; ajans iş ortaklığı (karşı tarafın Business Manager kimliğiyle) ya da kullanıcı rolüyle erişir, sahipliği devralmaz.'),
    O('agency', 'Ajansın hesabı (önerilmez)', 'Reklamlar ajansın Business Manager\'ındaki bir hesapta yürür.', 'Kısa süreli tek kampanyalar.', 'Ajans değişince kitleler ve geçmiş ölçüm verisi kurumla birlikte gitmez.',
      'Reklamlar ajansın hesabında yürütülür; sözleşmede kampanya verisinin, kitlelerin ve raporların kuruma devri ve ayrılıkta hesabın aktarımı yazılır.')]),
 M('ln_account_setup', 'Hesap Kurulumu ve Erişim', 'Account Setup & Access', 'multiselect',
   'Reklam hesabı açılırken ve yönetilirken uygulanacak ayarları belirler. Para birimi ve şirket sayfası hesap açıldıktan sonra değiştirilemez.',
   'Yeni reklam hesabı açılırken ya da var olan hesap gözden geçirilirken.', 'Hesap TRY ile açıldı, vergi numarası girildi, roller en düşük yetkiyle verildi.',
   'LinkedIn reklam hesabında uygulanacak kurulum ve erişim kuralları: {labels}.', [LI, PAID],
   [O('page_currency', 'Para birimi ve şirket sayfası baştan doğru seçilir (önerilen)', 'Para birimi ve bağlı LinkedIn sayfası hesap açıldıktan sonra değiştirilemez; farklı para birimi için yeni hesap açılır.', 'Her yeni hesapta.', 'Hesap Türk lirasıyla (TRY) açıldı, şirketin kendi sayfasına bağlandı.',
      'Hesap açılmadan önce para birimi (Türkiye\'deki faturalandırma için TRY) ve bağlanacak şirket sayfası kullanıcıyla teyit edilir; bu iki ayar sonradan değiştirilemez.'),
    O('tax_id', 'Türk vergi numarası faturalandırmaya girilir (önerilen)', 'Geçerli Türk vergi numarası girilmezse LinkedIn faturaya %20 KDV ekler.', 'Türkiye\'de faturalandırılan hesaplarda.', 'Billing › How you\'ll pay › Manage › Add Tax ID.',
      'Türk vergi numarası faturalandırmada Billing › How you\'ll pay › Manage › Add Tax ID yoluyla girilir (hesap başına tek numara; geçmiş faturalara uygulanmaz).'),
    O('roles', 'Roller en düşük yetkiyle verilir (önerilen)', 'Account manager, campaign manager, creative manager, viewer ve billing admin rollerinden işe yeten en düşüğü verilir.', 'Birden çok kişi ya da ajans çalışıyorsa.', 'Metin yazarı creative manager, yönetici viewer.',
      'Kullanıcılara işine yeten en düşük rol verilir: rapor okuyan viewer, reklam hazırlayan creative manager, kampanya kuran campaign manager; account manager ve billing admin kurum çalışanlarında kalır.'),
    O('page_roles', 'Şirket sayfasında reklam yetkisi', 'Tek görselli reklam ve doküman reklamı için şirket sayfasında super admin, content admin ya da Sponsored Content poster yetkisi gerekir.', 'Reklamları ajans ya da ayrı bir ekip hazırlıyorsa.', 'Ajansa sayfada Sponsored Content poster yetkisi verildi.',
      'Reklam hazırlayacak kişilere şirket sayfasında yalnız Sponsored Content poster (ve Lead Gen Form kullanılacaksa Lead Gen Forms manager) yetkisi verilir; sayfa yöneticiliği kurumda kalır.'),
    O('billing', 'Faturalandırma ve ödeme eşiği', 'Kredi kartında ödeme eşiği başlangıçta 100 USD\'dir; aylık faturalı ödeme Business Manager\'da belirli harcama koşuluyla açılır.', 'Bütçe büyükse ya da muhasebe fatura istiyorsa.', 'Kredi kartı kurum kartı; faturalar muhasebeye iletiliyor.',
      'Ödeme yöntemi kurumun kartı ya da faturalı ödemedir; kişisel kart kullanılmaz. Faturalar her ay muhasebeye iletilir.'),
    O('agreements', 'Reklam sözleşmesi ve politikalar onaylanır', 'Hesap açarken LinkedIn Ads Agreement ve Advertising Guidelines onaylanır.', 'Yeni hesapta.', 'Onayı kurum yetkilisi verdi.',
      'LinkedIn reklam sözleşmesi ve reklam politikaları hesap açılırken kurum yetkilisi tarafından okunup onaylanır; ajans kurum adına onay vermez.'),
    O('access_review', 'Erişim 3 ayda bir gözden geçirilir', 'Reklam hesabı, şirket sayfası ve Business Manager kullanıcıları düzenli olarak gözden geçirilir.', 'Çalışan ya da ajans değişimi olan kurumlar.', 'Ayrılan çalışanın erişimi aynı gün kaldırıldı.',
      'Reklam hesabı, şirket sayfası ve Business Manager kullanıcıları 3 ayda bir gözden geçirilir; ayrılan çalışanın ve sözleşmesi biten ajansın erişimi aynı gün kaldırılır.')]),
]

# ---------- Kampanya Hedefleri, Yapısı ve Bütçe ----------
F_CAMP = [
 M('ln_objectives', 'Kampanya Hedefleri', 'Campaign Objectives', 'multiselect',
   'LinkedIn\'de kullanılacak kampanya hedeflerini belirler. Her reklam setinin tek hedefi vardır; hedef yayından sonra değiştirilemez. Uygulama Promptu hedef başına bir kampanya planlar.',
   'Reklamla ulaşılmak istenen iş sonucunu seçerken.', 'Lead generation (nitelikli talep) + Brand awareness (hedef hesaplarda tanınırlık).',
   'LinkedIn kampanya hedefleri: {labels}. Her hedef için ayrı kampanya açılır; hedef ve reklam türü reklam seti yayına girdikten sonra değiştirilemez.', [PAID, PERF],
   [O('brand_awareness', 'Marka bilinirliği (Brand awareness)', 'Hedef kitlede gösterim ve erişim; optimizasyon erişim (reach).', 'Yeni pazara ya da hedef hesaplara tanıtım.', 'Hedef hesap listesine düzenli gösterim.',
      'Brand awareness reklam setleri erişim (reach) için optimize edilir; bu optimizasyonda yalnız Maximum delivery teklifi kullanılır ve reklamlar eşit döndürülür.'),
    O('website_visits', 'Web sitesi ziyareti (Website visits)', 'Açılış sayfasına tıklama; optimizasyon açılış sayfası tıklaması.', 'İçerik ya da hizmet sayfasına trafik.', 'Rehber yazısına trafik.',
      'Website visits reklam setlerinde açılış sayfası UTM\'li adresle verilir; başarı tıklama değil sayfadaki etkileşim ve sonraki dönüşümle ölçülür.'),
    O('engagement', 'Etkileşim (Engagement)', 'Gönderi etkileşimi, takipçi; optimizasyon etkileşim tıklaması.', 'Düşünce liderliği ve sayfa takipçisi.', 'Thought Leader gönderisinin tanıtımı.', ''),
    O('video_views', 'Video izlenme (Video views)', 'Yalnız video ile çalışır.', 'Ürün anlatım videosu, webinar kaydı.', '30 saniyelik tanıtım videosu.', ''),
    O('lead_generation', 'Lead üretimi (Lead generation)', 'LinkedIn içinde açılan Lead Gen Form ile talep toplama; nitelikli lead optimizasyonu için Conversions API önerilir.', 'B2B talep toplama, demo ve teklif isteği.', 'Doküman reklamı + Lead Gen Form ile rapor indirme.',
      'Lead generation reklam setleri Lead Gen Form kullanır; nitelikli lead (Qualified leads) optimizasyonunda yalnız Maximum delivery teklifi kullanılır ve CRM\'deki nitelik bilgisi Conversions API ile LinkedIn\'e geri gönderilir.'),
    O('website_conversions', 'Web sitesi dönüşümleri (Website conversions)', 'Sitedeki dönüşüm için optimizasyon; Insight Tag ya da Conversions API gerekir. Cost cap teklifi bu hedefte yoktur.', 'Sitedeki form, randevu ya da satın alma.', 'Sitede demo formu doldurma.',
      'Website conversions reklam setleri ancak Insight Tag ya da Conversions API ile en az bir dönüşüm doğrulandıktan sonra açılır; bu hedefte cost cap teklifi kullanılamaz.'),
    O('job_applicants', 'İş başvurusu (Job applicants)', 'İş ilanlarına başvuru; işveren reklamları.', 'İşe alım kampanyaları.', 'Açık pozisyon tanıtımı.', ''),
    O('talent_leads', 'Aday adayı (Talent leads)', 'Yalnız etkin LinkedIn Recruiter sözleşmesi olan şirketlere açık.', 'Recruiter kullanan işe alım ekipleri.', 'Kariyer sayfası için aday toplama.',
      'Talent leads hedefi yalnız etkin LinkedIn Recruiter sözleşmesiyle kullanılır.')],
   recommend=[{'field': 'mk_li_formats', 'map': {'lead_form': ['lead_generation'], 'video': ['video_views']}},
              {'field': 'mk_conversions', 'map': {'form': ['website_conversions'], 'purchase': ['website_conversions']}}]),
 M('ln_structure', 'Kampanya Yapısı', 'Campaign Structure', 'select',
   'Kampanyaların (eski adıyla kampanya grupları) ve reklam setlerinin nasıl düzenleneceğini belirler. Reklam seti bir kampanyaya eklendikten sonra başka kampanyaya taşınamaz.',
   'İlk kurulumda.', 'Her hedef bir kampanya; her kitle bir reklam seti.',
   'LinkedIn kampanya yapısı: {label}.', [PAID, PLAN],
   [O('objective_audience', 'Hedef başına kampanya, kitle başına reklam seti (önerilen)', 'Her hedef için bir kampanya; her ana kitle (ör. hedef hesaplar, sektör, yeniden hedefleme) için bir reklam seti.', 'Çoğu B2B hesap.', 'Lead generation › Hedef hesaplar / Yeniden hedefleme.',
      'Her hedef için ayrı kampanya, her ana kitle için o kampanyada ayrı reklam seti açılır; aynı kitle iki reklam setinde aynı anda hedeflenmez.'),
    O('product', 'Ürün / hizmet başına kampanya', 'Her ürün ya da hizmet bir kampanya; içinde hedef ve kitleye göre reklam setleri.', 'Ayrı bütçesi olan birden çok ürün.', 'Hizmet A ve Hizmet B ayrı kampanyalar.',
      'Her ürün / hizmet için ayrı kampanya açılır; içindeki reklam setleri hedef ve kitleye göre ayrılır ve bütçe ürün başına izlenir.'),
    O('funnel', 'Huni katmanı başına kampanya', 'Farkındalık, değerlendirme ve dönüşüm ayrı kampanyalarda; alt katman üst katmanın etkileşim kitlesini hedefler.', 'Uzun satış döngüsü.', 'Video izleyenlere lead formu.',
      'Kampanyalar huni katmanına göre ayrılır; dönüşüm kampanyası üst katmandaki video izleyen, Lead Gen Form açan ve site ziyaretçisi kitlelerini hedefler.')]),
 M('ln_naming', 'Adlandırma Kuralı', 'Naming Convention', 'select',
   'Kampanya, reklam seti ve reklam adlarının biçimini belirler; raporların ve CRM eşleşmesinin okunabilir olmasını sağlar.',
   'Birden çok kampanya ya da kişi çalışıyorsa.', 'LI_LeadGen_HedefHesaplar_2026-12.',
   'LinkedIn adlandırma kuralı: {label}.', [PAID],
   [O('std', 'Kanal_Hedef_Kitle_YYYY-AA (önerilen)', 'Ör. LI_LeadGen_HedefHesaplar_2026-12; reklam adına reklam türü ve varyasyon eklenir (…_Dok_v1).', 'Çoğu hesap.', 'LI_Awareness_IT-Yoneticileri_2026-12.',
      'Kampanya adları Kanal_Hedef_Kitle_YYYY-AA, reklam adları Kampanya_ReklamTürü_vN biçimindedir (Türkçe karakter ve boşluk kullanılmaz); UTM kampanya değeri kampanya adıyla aynıdır.'),
    O('product', 'Kanal_Ürün_Hedef_YYYY-AA', 'Ürün başına yapıda ürün adı başta.', 'Ürün başına kampanya yapısı.', 'LI_HizmetA_LeadGen_2026-12.',
      'Kampanya adları Kanal_Ürün_Hedef_YYYY-AA, reklam adları Kampanya_ReklamTürü_vN biçimindedir; UTM kampanya değeri kampanya adıyla aynıdır.')]),
 M('ln_bidding', 'Teklif Stratejisi', 'Bidding Strategy', 'select',
   'Reklam setlerinde kullanılacak teklif stratejisini belirler. Maximum delivery bütün hedeflerde vardır; cost cap Website conversions hedefinde yoktur.',
   'İlk kurulumda ve maliyetler değerlendirilirken.', 'Başlangıçta Maximum delivery; maliyet oturunca cost cap.',
   'LinkedIn teklif stratejisi: {label}.', [PAID, PERF],
   [O('max_delivery', 'En yüksek teslim (Maximum delivery) (önerilen)', 'LinkedIn bütçeyi en çok sonuca harcar; teklif girilmez, öğrenme dönemi vardır.', 'Yeni kampanyalar, nitelikli lead ve erişim optimizasyonu.', 'İlk iki haftada maliyet verisi toplama.',
      'Reklam setleri Maximum delivery ile başlar; öğrenme döneminde teklif, kitle ve kreatif sık değiştirilmez.'),
    O('cost_cap', 'Maliyet sınırı (Cost cap)', 'Sonuç başına ortalama maliyet için üst sınır; Website conversions hedefinde kullanılamaz.', 'Maliyet hedefi belli ve yeterli veri olan hesaplar.', 'Lead başına maliyet sınırı.',
      'Cost cap yalnız yeterli maliyet verisi oluştuktan sonra, gerçekleşen ortalama maliyete yakın bir sınırla kullanılır; Website conversions reklam setlerinde Maximum delivery ya da manuel teklif kullanılır.'),
    O('manual', 'Manuel teklif', 'Tıklama, gösterim, video izlenme ya da gönderim başına teklif elle girilir (CPC / CPM / CPV / CPS).', 'Deneyimli yönetim ve sıkı maliyet kontrolü.', 'Mesaj reklamında gönderim başına teklif.',
      'Manuel teklifte teklif tutarı LinkedIn\'in önerdiği aralığa göre girilir ve haftalık gözden geçirmede güncellenir.')],
   recommend={'field': 'ln_objectives', 'map': {'website_conversions': ['max_delivery'], 'lead_generation': ['max_delivery'], 'brand_awareness': ['max_delivery']}}),
 M('ln_budget_type', 'Bütçe Türü ve Takvim', 'Budget Type & Schedule', 'select',
   'Reklam setlerinde günlük ya da toplam (lifetime) bütçe kullanılacağını ve takvimi belirler. Günlük bütçe bir günde %100 fazlasına kadar harcanabilir, haftalık toplam günlük bütçenin 7 katını geçmez.',
   'Bütçe planlanırken.', 'Sürekli kampanya, günlük bütçe.',
   'LinkedIn bütçe türü: {label}. Reklam seti başlangıç gününde 00:00 UTC\'de başlar ve bitiş gününde 23:59 UTC\'de biter; en düşük günlük bütçe 10 USD karşılığıdır.', [PAID, PLAN],
   [O('daily', 'Günlük bütçe, sürekli takvim (önerilen)', 'Her gün için bütçe; sürekli yayın.', 'Sürekli çalışan kampanyalar.', 'Aylık bütçe ÷ 30,4 günlük bütçe.',
      'Günlük bütçe aylık bütçenin reklam setleri arasındaki payının 30,4\'e bölünmesiyle bulunur; bir günde iki katına kadar harcama olabileceği için aylık toplam izlenir.'),
    O('lifetime', 'Toplam (lifetime) bütçe, tarihli takvim', 'Belirli tarihler arası toplam bütçe; özel saat takvimi için gerekir.', 'Etkinlik, lansman gibi tarihli kampanyalar.', 'Webinar öncesi 3 haftalık kampanya.',
      'Tarihli kampanyalarda toplam bütçe kullanılır; başlangıç tarihi en az 48 saat sonrasına konur (reklam incelemesi için).'),
    O('both', 'Günlük + toplam bütçe', 'İkisi birlikte; yalnız sürekli takvimle.', 'Hem günlük tempo hem toplam tavan istenirse.', 'Günlük 500 TL, toplam 15.000 TL.',
      'Günlük ve toplam bütçe birlikte kullanılır; bu durumda yalnız sürekli takvim seçilebilir.')]),
]

# ---------- Hedefleme ve Kitleler ----------
F_TGT = [
 M('ln_location', 'Konum Hedefleme Türü', 'Location Targeting Type', 'select',
   'Konum hedeflemesinin kalıcı konuma (profildeki), son konuma (IP tabanlı) ya da ikisine göre yapılacağını belirler. Konum ve profil dili her reklam setinde zorunludur.',
   'Her reklam setinde.', 'Türkiye, kalıcı ya da son konum.',
   'LinkedIn konum hedeflemesi: {label}. Hedef konumlar Ortak Bilgiler › Hizmet Coğrafyası ve Hizmet Bölgesi Ayrıntısı\'ndan alınır; profil dili reklam dili ile aynı seçilir ve reklam eklendikten sonra değiştirilmez.', [PAID],
   [O('recent_or_permanent', 'Son ya da kalıcı konum (önerilen)', 'Profil konumu ya da son bulunduğu yer hedef bölgede olanlar.', 'Çoğu hesap.', 'İstanbul\'da çalışan ya da İstanbul\'u ziyaret eden yöneticiler.', ''),
    O('permanent', 'Yalnız kalıcı konum', 'Profilinde hedef bölgeyi yazanlar.', 'Yerel hizmet, bölgeye bağlı teklif.', 'Yalnız Ankara\'da yaşayanlar.', ''),
    O('recent', 'Yalnız son konum', 'IP tabanlı son konum.', 'Fuar, etkinlik dönemi.', 'Fuar haftasında fuar şehrindekiler.', '')]),
 M('ln_target_dims', 'Hedefleme Boyutları', 'Targeting Dimensions', 'multiselect',
   'Kitlenin hangi iş bilgileriyle tanımlanacağını belirler. Satış İstihbaratı › İdeal Müşteri Profili ve Pazarlama › Hedef Kitle kararlarıyla uyumlu seçilir.',
   'Kitle tanımlanırken.', 'Sektör + firma büyüklüğü + iş fonksiyonu + kıdem.',
   'LinkedIn hedefleme boyutları: {labels}. Boyutlar üst üste daraltılırken kitle en az 50.000 üyenin altına düşürülmez (en küçük kitle 300 üye); hassas kategorilere (sağlık, din, siyasi görüş, ırk, cinsel yönelim, sendika, gelir) göre hedefleme yapılmaz.', [PAID, ABM],
   [O('company', 'Şirket adı', 'Belirli şirketlerdeki üyeler; hedef hesap listesi (ABM) için.', 'Hedef hesap pazarlaması.', 'Hedef hesap listesindeki 200 firma.', ''),
    O('industry', 'Sektör', 'Şirketin sektörü.', 'Sektöre özel teklif.', 'Lojistik ve perakende.', ''),
    O('company_size', 'Şirket büyüklüğü', 'Çalışan sayısı aralığı.', 'KOBİ ya da kurumsal odak.', '51–500 çalışan.', ''),
    O('function', 'İş fonksiyonu', 'Finans, insan kaynakları, bilgi teknolojileri, operasyon …', 'Karar verici departman belliyse.', 'Bilgi teknolojileri ve operasyon.', ''),
    O('seniority', 'Kıdem', 'Müdür, direktör, üst yönetici …', 'Karar yetkisi kıdeme bağlıysa.', 'Müdür ve üstü.', ''),
    O('job_title', 'Unvan', 'Belirli unvanlar; çok dar kitle oluşturabilir.', 'Unvan belirgin ve standartsa.', 'Satın Alma Müdürü.', 'Unvan hedeflemesi fonksiyon + kıdem yerine yalnız unvan standart ve belirginse kullanılır.'),
    O('skills', 'Beceriler', 'Profildeki beceriler.', 'Teknik ürünler.', 'Bulut mimarisi.', ''),
    O('years', 'Deneyim yılı', 'Toplam iş deneyimi.', 'Kıdem tanımı yetmediğinde.', '10+ yıl.', ''),
    O('growth', 'Şirket büyüme oranı / finansman aşaması', 'Büyüyen ya da yatırım almış şirketler.', 'Büyüme dönemindeki şirketlere teklif.', 'Son turda yatırım alan girişimler.', ''),
    O('interests', 'İlgi alanları ve gruplar', 'Üye grupları ve ilgi alanları; gruplar dışlama için kullanılamaz.', 'Mesleki topluluklara ulaşmak.', 'Proje yönetimi grupları.', ''),
    O('auto', 'Otomatik hedefleme (Auto-Targeting)', 'LinkedIn kitleyi reklam ve sayfa bilgisinden kendisi oluşturur.', 'Kitle bilgisi zayıf yeni hesaplar.', 'İlk test kampanyası.', 'Otomatik hedefleme açıkken kitle genişletme kullanılamaz; sonuçlar elle tanımlı kitleyle karşılaştırılır.')],
   recommend=[{'field': 'si_tiers', 'map': {'abm': ['company'], 'tiered': ['company']}}]),
 M('ln_matched', 'Eşleşen ve Tahmine Dayalı Kitleler', 'Matched & Predictive Audiences', 'multiselect',
   'Kurulacak eşleşen kitleleri (Matched Audiences) ve tahmine dayalı kitleleri belirler. Lookalike kitle 29 Şubat 2024\'te kaldırıldı.',
   'Yeniden hedefleme ya da hedef hesap listesi kullanılacaksa.', 'Site ziyaretçileri + hedef firma listesi + video izleyenler.',
   'LinkedIn\'de kurulacak kitleler: {labels}.', [PAID, ABM, KVKK],
   [O('website', 'Site ziyaretçileri (yeniden hedefleme)', 'Insight Tag ile site ziyaretçileri; sayfa ya da URL kuralıyla.', 'Sitesi trafik alan hesaplar.', 'Fiyat sayfasını ziyaret edenler.',
      'Site yeniden hedefleme kitlesi Insight Tag ile ve yalnız onay veren ziyaretçilerden oluşur; kitle kuralları sayfa gruplarıyla (ör. hizmet sayfaları, fiyat sayfası) tanımlanır.'),
    O('company_list', 'Firma listesi (hedef hesaplar)', 'Hedef hesap listesi CSV ile yüklenir; en az 300 satır, en çok 300.000; 90 gün kullanılmazsa süresi dolar.', 'Hedef hesap pazarlaması.', 'Satış İstihbaratı › Hedef Hesap Listesi.',
      'Hedef firma listesi Satış İstihbaratı › Hedef Hesap Listesi\'nden (yoksa CRM\'den) hazırlanır; liste en az 300 satırdır, eşleşme oranı not edilir ve liste 90 günden önce yenilenir.'),
    O('contact_list', 'Kişi listesi (müşteri / aday e-postaları)', 'E-posta listesi düz ya da SHA-256 karma yüklenir; kişisel veridir.', 'Mevcut müşterileri hariç tutmak ya da adaylara ulaşmak.', 'Mevcut müşteri listesi (hariç tutma).',
      'Kişi listesi yalnız hukuki dayanağı ve aydınlatması olan kayıtlardan, SHA-256 karma ile yüklenir; yurt dışı aktarım (KVKK m. 9) değerlendirmesi yapılmadan kişi verisi yüklenmez; listeler ilgi alanı hedeflemesiyle birlikte kullanılmaz.'),
    O('engagement', 'Etkileşim kitleleri', 'Video izleyenler, Lead Gen Form açanlar, sayfa ziyaretçileri, etkinlik katılımcıları.', 'Huni katmanlı yapı.', '%50 video izleyenlere lead formu.', ''),
    O('predictive', 'Tahmine dayalı kitleler (Predictive audiences)', 'Lead, liste, dönüşüm ya da yeniden hedefleme kaynağından benzer üyeler; kaynakta en az 300 üye.', 'Lookalike yerine.', 'Lead Gen Form dolduranlardan tahmine dayalı kitle.',
      'Tahmine dayalı kitle tek kaynak türünden (Lead Gen Form, liste, dönüşüm ya da yeniden hedefleme) ve en az 300 üyeyle kurulur; tam büyüklüğe ulaşması 5 güne kadar sürebilir.')]),
 M('ln_reach', 'Kitle Genişletme ve Audience Network', 'Audience Expansion & Audience Network', 'multiselect',
   'LinkedIn\'in kitleyi benzer üyelere genişletmesini ve reklamların LinkedIn dışındaki yayıncı sitelerde (Audience Network) gösterilmesini belirler. Kitle genişletme uygun reklam setlerinde varsayılan olarak açık gelir.',
   'Her reklam setinde bilinçli seçim için.', 'Genişletme kapalı (hedef hesaplar), Audience Network kapalı.',
   'LinkedIn erişim ayarları: {labels}.', [PAID],
   [O('expansion_off', 'Kitle genişletme kapalı (önerilen — dar B2B kitlelerde)', 'Varsayılan açık gelen genişletme kapatılır.', 'Hedef hesap, unvan ya da sektör kitlesinin dışına çıkılmak istenmiyorsa.', 'ABM kampanyasında kapalı.',
      'Kitle genişletme her reklam setinde bilinçli olarak kapatılır (varsayılan açıktır); açılacaksa yalnız farkındalık reklam setlerinde ve ayrı raporlanır.', exclusive=False),
    O('expansion_on', 'Kitle genişletme açık', 'LinkedIn benzer üyeleri ekler; hariç tutulanlar eklenmez.', 'Kitle küçük ve hacim gerekiyorsa.', 'Küçük sektörde farkındalık.', ''),
    O('lan_off', 'Audience Network kapalı (önerilen)', 'Reklamlar yalnız LinkedIn\'de gösterilir.', 'Marka güvenliği ve nitelikli trafik önemliyse.', 'Yalnız LinkedIn akışı.',
      'LinkedIn Audience Network kapalı tutulur; reklamlar yalnız LinkedIn\'de gösterilir.'),
    O('lan_on', 'Audience Network açık (izin / engel listesiyle)', 'Tek görsel, carousel, doküman ve videoda dış yayıncı sitelerde gösterim; izin / engel listeleri kullanılabilir.', 'Erişimi büyütmek isteyen farkındalık kampanyaları.', 'Engel listesiyle LAN.',
      'Audience Network yalnız engel listesi (ve gerekiyorsa izin listesi) tanımlanarak açılır; LAN gösterim ve tıklamaları ayrı raporlanır (MRC akreditasyonu yoktur).')]),
 M('ln_exclusions', 'Hariç Tutulacak Kitleler', 'Excluded Audiences', 'multiselect',
   'Reklamların gösterilmeyeceği kitleleri belirler; bütçenin yeni müşteri adaylarına harcanmasını sağlar.',
   'Her reklam setinde.', 'Mevcut müşteriler, çalışanlar ve son 90 günde form dolduranlar hariç.',
   'LinkedIn\'de hariç tutulacak kitleler: {labels}.', [PAID, ABM],
   [O('customers', 'Mevcut müşteriler', 'Müşteri firma ya da kişi listesi.', 'Yeni müşteri kazanımı kampanyaları.', 'Müşteri firma listesi hariç.', ''),
    O('employees', 'Kendi çalışanlarımız', 'Şirket adı hedeflemesiyle kendi şirketimiz.', 'Her zaman.', 'Kendi şirket sayfamızın çalışanları hariç.', ''),
    O('competitors', 'Rakip şirket çalışanları', 'Rakipler › Rakip Listesi\'ndeki şirketler.', 'Rakibin ekibine harcama yapmamak.', 'Rakip firmalar hariç.', ''),
    O('converted', 'Dönüşüm yapmış / form doldurmuş kişiler', 'Son dönemde form dolduran ya da dönüşüm yapanlar.', 'Lead generation ve dönüşüm kampanyaları.', 'Son 90 günde Lead Gen Form gönderenler hariç.', ''),
    O('students', 'Öğrenciler ve stajyerler', 'Kıdem hedeflemesinde giriş seviyesi / stajyer dışlanır.', 'Karar verici odaklı B2B.', 'Stajyer kıdemi hariç.', '')]),
]

# ---------- Reklam Türleri ve Kreatif (mk_li) ----------
FMT = [
 O('single_image', 'Tek görsel (önerilen)', 'Tek görsel ve giriş metninden oluşan temel LinkedIn reklamı (Sponsored Content). Bütün hedeflerin çoğunda kullanılır.', 'Hizmet tanıtımı, talep toplama, ilk test.', 'Sorun + çözüm giriş metni ve tek görsel.',
   'Tek görsel: JPG, PNG ya da GIF, en çok 5 MB; dikey 4:5 (720×900, önerilen — yalnız mobilde), yatay 1,91:1 (1200×628) ya da kare 1:1 (1200×1200). Giriş metni ilk 150 karakterde kırpılmaz (en çok 3.000, en çok 10 emoji), başlık önerilen 70 karakter (en çok 200), açıklama önerilen 100 karakter (en çok 300); CTA hazır listeden seçilir, görsele alternatif metin yazılır.'),
 O('video', 'Video', 'LinkedIn akışında oynayan video reklam.', 'Uzmanlık gösterme, ürün anlatımı, webinar duyurusu.', '30 saniyelik müşteri hikâyesi.',
   'Video: MP4, H.264 ya da VP8, 30 FPS altı, 75 KB–500 MB, 3 sn–30 dk (önerilen 15–30 sn); 4:5 (720×900, önerilen), 16:9 (1920×1080), 1:1 ya da 9:16 (720×1280); SRT altyazı eklenir, küçük resim JPG / PNG en çok 2 MB. İlk 5 saniyede değer önerisi verilir; giriş metni ilk 150 karakter (en çok 3.000), başlık 70 (en çok 200); 4\'ten fazla emoji ya da sembol reddedilme sebebi olabilir.'),
 O('carousel', 'Carousel', 'Kaydırılabilir 2–10 karttan oluşan reklam.', 'Süreç, rehber, birden çok fayda.', '5 kartta 5 adımlı süreç.',
   'Carousel: 2–10 kart, kart başına JPG / PNG ya da animasyonsuz GIF, en çok 10 MB, önerilen 1080×1080 (1:1); kart başlığı en çok 45 karakter, giriş metni önerilen 150, en çok 255 karakter; video desteklenmez, kartlar kaydedildikten sonra düzenlenemez; her kart tek mesaj taşır, son kart CTA\'dır.'),
 O('document', 'Doküman reklamı', 'Akışta PDF, sunum ya da doküman önizlemesi.', 'Rehber, rapor, föy gibi indirilebilir değer.', 'Sektör raporunun ilk 5 sayfası, gerisi formla.',
   'Doküman: PDF, PPT(X) ya da DOC(X), en çok 100 MB ve 300 sayfa; lead üretimi hedefinde yalnız PDF. Belgedeki video ve animasyon durağan görünür; giriş metni ilk 150 karakter (en çok 3.000), başlık 70 (en çok 200, varsayılan dosya adıdır — değiştirilir).'),
 O('lead_form', 'Lead Gen Form (önerilen)', 'LinkedIn profil bilgisiyle önceden dolan, LinkedIn içinde açılan talep formu. Tek görsel, carousel, video, etkinlik, mesaj, doküman ve sohbet reklamlarına bağlanır.', 'Siteye gitmeden nitelikli talep toplama.', 'Doküman reklamı + rapor indirme formu.',
   'Lead Gen Form lead generation hedefinde tek görsel, carousel, video, etkinlik, mesaj, doküman ya da sohbet reklamına bağlanır; form kuralları Lead Gen Form ve CRM bölümündedir.'),
 O('event', 'Etkinlik reklamı', 'LinkedIn etkinliği ya da platform dışı etkinliğe kayıt ve trafik.', 'Webinar, canlı yayın, eğitim duyurusu.', 'Webinar kaydı.',
   'Etkinlik: giriş metni en çok 600 karakter; yalnız Brand awareness, Engagement, Website visits ve Lead generation hedeflerinde. Etkinlik adresi kaydedildikten sonra değişmez; etkinlik bilgisi değişince reklam yeniden incelenir. Tarih, saat, konuşmacı ve kayıt CTA\'sı açıkça yazılır.'),
 O('message', 'Mesaj reklamı (Sponsored Messaging)', 'LinkedIn mesaj kutusuna giden kişisel mesaj; tek CTA.', 'Davet, demo, segmente özel teklif.', 'Kıdemli yöneticilere etkinlik daveti.',
   'Mesaj reklamı: konu en çok 60, mesaj en çok 1.500 karakter (en çok 10 emoji), en çok 3 bağlantı, CTA 20 karakter; masaüstü banner 300×250 (en çok 2 MB). Gönderen kişinin onayı alınır; AEA ve İsviçre\'de yalnız bu reklamlara onay veren üyelere gider. Mesaj kişiye hitapla başlar, tek net aksiyonla biter.'),
 O('conversation', 'Sohbet reklamı (Conversation ad)', 'Mesaj kutusunda seçenekli, dallanan sohbet.', 'Farklı ihtiyaçlara göre yönlendirme.', '"Demo / Rapor / Fiyat" seçenekli sohbet.',
   'Sohbet reklamı: konu en çok 60 karakter (isteğe bağlı), giriş ve yanıt mesajları en çok 8.000 karakter, CTA 25 karakter; mesaj başına en çok 5, konuşma başına en çok 50 CTA; görsel 250×250, masaüstü banner 300×250. Her dal tek ihtiyaca yanıt verir ve bir aksiyonla biter.'),
 O('text_dynamic', 'Metin reklamı (Text ad)', 'Masaüstünde sağ sütunda kısa metin ve küçük görsel.', 'Düşük maliyetli farkındalık ve yeniden hedefleme.', 'Marka adı + kısa teklif.',
   'Metin reklamı: görsel 100×100 (JPG / PNG, en çok 2 MB), başlık en çok 25, açıklama en çok 75 karakter, adres en çok 500 karakter; yalnız masaüstünde gösterilir.'),
 O('spotlight', 'Spotlight reklamı (dinamik)', 'Üyenin profil fotoğrafı ve adıyla kişiselleştirilen masaüstü reklamı.', 'Etkinlik ya da teklif için dikkat çekme.', 'Kişiselleştirilmiş webinar davetiyesi.',
   'Spotlight: açıklama en çok 70, başlık 50, şirket adı 25, CTA 18 karakter; logo en az 100×100, arka plan tam 300×250 (en çok 2 MB); yalnız masaüstü.'),
 O('follower', 'Takipçi reklamı (dinamik)', 'Şirket sayfasına takipçi kazandıran masaüstü reklamı.', 'Sayfa takipçisi büyütme.', '"Sayfamızı takip edin" reklamı.',
   'Takipçi reklamı: açıklama en çok 70, başlık 50, şirket adı 25 karakter; logo en az 100×100; CTA Şirketi ziyaret et / İlanları gör / Şirket yaşamı; üçüncü taraf takibi yoktur.'),
 O('thought_leader', 'Thought Leader reklamı', 'Bir çalışanın ya da kişinin herkese açık gönderisini izniyle tanıtma.', 'Yöneticilerin ve uzmanların görüş gönderileri.', 'Genel müdürün sektör yorumu.',
   'Thought Leader reklamında gönderi sahibinin izni alınır, profilde tam ad görünür ve gönderi herkese açıktır; tek görsel, video ve dokümanda CTA düğmesi yoktur (adres metne yazılır); kutlama, anket, çoklu görsel ve yeniden paylaşılan gönderi tanıtılamaz; Brand awareness, Engagement (video için ayrıca Video views) hedeflerinde kullanılır.'),
 O('article', 'Makale ve bülten reklamı', 'Şirket sayfasındaki makale ya da bülten tanıtımı.', 'Uzun içerikle düşünce liderliği.', 'Aylık sektör bülteni.',
   'Makale / bülten reklamı Brand awareness, Engagement ve Lead generation hedeflerinde kullanılır; bülten makaleleri şu an lead generation reklam setlerinde kullanılamaz.'),
 O('ctv', 'Connected TV (yalnız ABD, Kanada, Birleşik Krallık)', 'Akıllı TV\'de video reklam; Türkiye hedeflenemez.', 'Yalnız bu üç ülkeyi hedefleyen markalar.', 'ABD pazarına marka filmi.',
   'Connected TV yalnız ABD, Kanada ve Birleşik Krallık\'ı hedefler, yalnız İngilizce, Brand awareness hedefi ve Maximum delivery teklifiyle; video 16:9 (1920×1080 ya da 1280×720), MP4 H.264, 6–90 sn, en çok 500 MB, ses -23 LUFS.'),
]
F_LI_NEW = [
 M('ln_copy_rules', 'Reklam Metni Kuralları', 'Ad Copy Rules', 'multiselect',
   'Bütün LinkedIn reklam metinlerinde uygulanacak yazım kurallarını belirler; Uygulama Promptu reklam metinlerini bu kurallarla yazdırır.',
   'Reklam metni yazılmadan önce.', 'İlk 150 karakterde değer önerisi, tek CTA, kaynaklı rakam.',
   'LinkedIn reklam metni kuralları: {labels}.', [COPY, LI],
   [O('first150', 'Değer önerisi ilk 150 karakterde (önerilen)', 'Giriş metni akışta ilk 150 karakterden sonra kırpılır.', 'Bütün reklamlar.', '"Kapanış raporunu 3 günden 1 güne indirin." ile başlayan metin.',
      'Giriş metninin ilk 150 karakteri kitlenin iş sorununu ve değer önerisini verir; ayrıntı devamında yazılır.'),
    O('one_cta', 'Tek net CTA', 'Her reklamda tek eylem çağrısı.', 'Bütün reklamlar.', '"Raporu indirin".', 'Her reklam tek eylem çağrısıyla biter; CTA düğmesiyle metindeki çağrı aynı eylemi söyler.'),
    O('proof', 'Rakam ve iddia kaynağıyla', 'Rakamın kaynağı açılış sayfasında yer alır; doğrulanamayan üstünlük iddiası yazılmaz.', 'Vaka, rakam, sertifika kullanan reklamlar.', '"120 firma" ifadesi Referanslar\'daki listeye dayanıyor.',
      'Reklamdaki rakam, vaka ve sertifika yalnız Ortak Bilgiler › Referanslar, Başarı Metrikleri ve Sertifikalar\'daki kayıtlara dayanır; kaynak açılış sayfasında yer alır.'),
    O('policy', 'LinkedIn metin politikasına uygun', '"LinkedIn" adı ("LinkedIn\'de bizi bulun" dışında), aşırı emoji ve büyük harf kullanılmaz.', 'Bütün reklamlar.', 'Emoji en çok 2–3, büyük harfle bağırma yok.',
      'Reklam metninde "LinkedIn" adı ("LinkedIn\'de bizi bulun" dışında) geçmez, aşırı emoji ve tümü büyük harf yazım kullanılmaz; kişinin kişisel özelliklerine hitap eden ifade ("Diyabet hastası mısınız?") yazılmaz.'),
    O('landing', 'Açılış sayfası reklamla tutarlı', 'Dil, fiyat ve teklif açılış sayfasıyla aynı; alan adı görünen adresle aynı, açılır pencere yok.', 'Siteye trafik gönderen reklamlar.', 'Reklamdaki fiyat sayfadakiyle aynı.',
      'Açılış sayfası reklamla aynı dilde, aynı fiyat ve teklifle açılır; görünen ve hedef adresin alan adı aynıdır, açılır pencere yoktur, geri düğmesi çalışır, kişisel veri toplanıyorsa HTTPS\'tir.'),
    O('utm', 'UTM\'li adres', 'Her reklamın adresi UTM parametreleriyle verilir.', 'Analitik kullanan siteler.', 'utm_source=linkedin&utm_medium=paid_social&utm_campaign=<kampanya adı>.',
      'Her reklam adresi utm_source=linkedin, utm_medium=paid_social, utm_campaign=<kampanya adı>, utm_content=<reklam adı> ile verilir (Pazarlama › UTM kuralı varsa o kullanılır).'),
    O('alt', 'Görsellere alternatif metin', 'Erişilebilirlik için görsellere açıklama.', 'Görselli reklamlar.', '"Rapor kapağı: 2026 lojistik görünümü".', 'Görselli reklamlarda alternatif metin yazılır.')]),
 M('ln_variants', 'Varyasyon Sayısı', 'Ad Variations per Ad Set', 'select',
   'Her reklam setinde aynı anda yayında olacak reklam sayısını belirler; Uygulama Promptu bu kadar metin varyasyonu yazdırır.',
   'Reklam üretimi planlanırken.', 'Reklam seti başına 3 reklam.',
   'Her reklam setinde aynı anda {label} reklam yayında tutulur; varyasyonlar tek değişkende (başlık, görsel ya da açı) ayrışır.', [PAID, COPY],
   [O('2', '2', 'Küçük bütçe; iki varyasyonla test.', 'Düşük bütçe.', 'İki başlık.', ''),
    O('3', '3 (önerilen)', 'Öğrenme ve test için dengeli.', 'Çoğu hesap.', 'Üç farklı açı: sorun, kanıt, teklif.', ''),
    O('4', '4–5', 'Yüksek bütçe ve çok kreatif.', 'Büyük bütçeli kampanyalar.', 'Beş varyasyon.', '')]),
]

# ---------- Lead Gen Form ve CRM ----------
LGF_GATE = GATE + [{'field': 'mk_li_formats', 'in': ['lead_form']}]
F_LGF = [
 M('ln_form_fields', 'Form Alanları', 'Lead Gen Form Fields', 'multiselect',
   'Lead Gen Form\'da sorulacak alanları belirler. En çok 12 alan; ad, soyad ve e-posta varsayılan olarak seçilidir ve bu sayıya dahildir; en çok 3 özel soru (her biri en çok 100 karakter, yanıt zorunlu).',
   'Form kurulurken.', 'Ad, soyad, iş e-postası, şirket, unvan + 1 özel soru.',
   'LinkedIn Lead Gen Form alanları: {labels}. Form en çok 12 alandır ve yalnız talebi işlemek için gereken bilgiyi sorar; form dili reklam setinin dilidir ve kaydedildikten sonra değişmez.', [LEAD, KVKK],
   [O('basic', 'Ad, soyad, e-posta (önerilen)', 'Varsayılan alanlar.', 'Her form.', '—', ''),
    O('work_email', 'İş e-postası doğrulaması', 'Yaygın ücretsiz e-posta alan adlarını engeller.', 'B2B formlar.', 'gmail.com ile gönderim engellenir.', 'Formda iş e-postası doğrulaması (Validate work email) açılır.'),
    O('company_title', 'Şirket ve unvan', 'Profil bilgisinden dolan şirket ve unvan.', 'Nitelik belirlemek için.', '—', ''),
    O('phone', 'Telefon', 'Telefonla dönüş yapılacaksa.', 'Satış ekibi arayacaksa.', '—', 'Telefon alanı yalnız satış ekibi arayacaksa eklenir; arama yapılacağı aydınlatmada yazılır.'),
    O('custom', 'Özel soru (en çok 3)', 'Çoktan seçmeli ya da tek satır metin; yanıtı zorunlu.', 'Nitelik sorusu (bütçe, zaman, ihtiyaç).', '"Ne zaman başlamayı planlıyorsunuz?"', 'Özel sorular en çok 3 tanedir, en çok 100 karakterdir ve çoktan seçmeli tercih edilir.'),
    O('consent', 'Pazarlama izni onay kutusu (isteğe bağlı)', 'En çok 5 onay kutusu (her biri en çok 500 karakter); pazarlama izni zorunlu yapılmaz.', 'Bülten ya da ticari ileti gönderilecekse.', '"Kampanya e-postaları almak istiyorum" kutusu boş başlar.',
      'Ticari ileti izni ayrı ve isteğe bağlı onay kutusuyla alınır; kutu önceden işaretli değildir ve form gönderimi için zorunlu tutulmaz.'),
    O('hidden', 'Gizli alanlar (kampanya / reklam kimliği)', 'En çok 20 gizli alan; kampanya, reklam seti ve reklam kimliği ya da adı.', 'CRM\'de kaynağı izlemek için.', 'AD_SET_NAME gizli alanı.',
      'Formda kampanya, reklam seti ve reklam adı gizli alan olarak eklenir; CRM\'de kaynak bilgisi bu alanlardan yazılır (aktif reklam setine bağlı forma gizli alan eklenemez — form yayından önce tamamlanır).'),
    O('thanks', 'Teşekkür ekranında bir sonraki adım', 'Teşekkür mesajı (300 karakter), CTA ve adres; içerik bağlantısı burada verilir.', 'İçerik indirme ve randevu formları.', 'Rapor bağlantısı ve randevu düğmesi.',
      'Teşekkür ekranında bir sonraki adım (içerik bağlantısı ya da randevu) verilir; LinkedIn dosya göndermez, içerik bağlantısı teşekkür ekranındadır.')],
   showIf=LGF_GATE),
 M('ln_crm', 'Taleplerin CRM\'e Aktarımı', 'Lead Sync to CRM', 'select',
   'Lead Gen Form taleplerinin satış ekibine nasıl ulaşacağını belirler. LinkedIn\'de üye profil verisi yalnız 1 yıl saklanır.',
   'Form yayına girmeden önce.', 'HubSpot ile doğrudan eşitleme; test lead gönderildi.',
   'LinkedIn Lead Gen Form talepleri: {label}. Yayından önce test lead gönderilir ve CRM\'de kaynak, kampanya ve onay bilgisiyle göründüğü doğrulanır; talepler aydınlatmada yazılan amaç dışında kullanılmaz.', [CRM, API, KVKK],
   [O('native', 'CRM / pazarlama otomasyonu ile doğrudan eşitleme (önerilen)', 'LinkedIn\'in desteklediği CRM ya da otomasyon entegrasyonu.', 'Desteklenen bir CRM kullanılıyorsa.', 'HubSpot, Salesforce, Dynamics 365.',
      'Talepler LinkedIn\'in CRM / pazarlama otomasyonu entegrasyonuyla otomatik eşitlenir.'),
    O('connector', 'Bağlayıcı servis (Zapier, Make …)', 'Ara servisle CRM\'e aktarım.', 'Doğrudan entegrasyonu olmayan CRM.', 'Zapier ile özel CRM\'e.',
      'Talepler bağlayıcı servisle aktarılır; servis Hizmet Kaydı\'na eklenir ve yurt dışı aktarım değerlendirmesi yapılır.'),
    O('csv', 'Elle CSV indirme (her iş günü)', 'Campaign Manager\'dan CSV indirilip CRM\'e yüklenir.', 'Düşük hacim.', 'Her sabah indirme.',
      'Talepler her iş günü Campaign Manager\'dan CSV olarak indirilip CRM\'e yüklenir; indirilen dosya işlendikten sonra silinir.')],
   showIf=LGF_GATE),
]

# ---------- Ölçüm ----------
F_MEAS = [
 M('ln_capi', 'Conversions API', 'LinkedIn Conversions API', 'select',
   'Dönüşümlerin sunucudan da LinkedIn\'e gönderilip gönderilmeyeceğini belirler. Nitelikli lead (Qualified leads) optimizasyonu için önerilir; e-postalar SHA-256 ile karmalanır, LinkedIn veriyi 180 günde siler.',
   'Dönüşüm ya da lead kalitesi optimizasyonu yapılacaksa.', 'HubSpot iş ortağı entegrasyonuyla CRM\'deki nitelikli lead\'ler gönderiliyor.',
   'LinkedIn Conversions API: {label}.', [MEAS, API, KVKK],
   [O('none', 'Kullanılmayacak', 'Yalnız Insight Tag.', 'Basit kurulum, düşük hacim.', '—', ''),
    O('partner', 'İş ortağı entegrasyonu (önerilen)', 'Google Tag Manager, HubSpot, Salesforce, Segment, Zapier gibi iş ortakları.', 'Desteklenen bir araç kullanılıyorsa.', 'HubSpot ile qualified_lead gönderimi.',
      'Conversions API iş ortağı entegrasyonuyla kurulur; tarayıcı ve sunucu olaylarında aynı eventId kullanılır ve her kaynak için ayrı dönüşüm kuralı açılır.'),
    O('direct', 'Doğrudan entegrasyon (sunucu kodu)', 'Sitenin sunucusundan API ile; ortalama 2–4 hafta sürer.', 'Kendi geliştirme ekibi olan siteler.', 'Form kaydedilince sunucudan olay.',
      'Conversions API sitenin sunucusundan kurulur; erişim jetonu yalnız sunucuda gizli değer olarak tutulur, e-posta SHA-256 ile karmalanır, olay yalnız pazarlama onayı varken gönderilir ve tarayıcı olayıyla aynı eventId taşır.')]),
 M('ln_reporting', 'Raporlama', 'LinkedIn Reporting', 'multiselect',
   'LinkedIn reklam sonuçlarının hangi göstergelerle ve ne sıklıkla raporlanacağını belirler.',
   'Kampanyalar başlamadan önce.', 'Haftalık: harcama, CTR, lead başına maliyet, nitelikli lead oranı.',
   'LinkedIn raporlaması: {labels}.', [MEAS, PAID],
   [O('weekly', 'Haftalık performans raporu (önerilen)', 'Harcama, gösterim, CTR, sonuç başına maliyet, dönüşüm.', 'Her hesap.', 'Pazartesi raporu.', ''),
    O('lead_quality', 'Lead kalitesi (CRM\'den)', 'Nitelikli lead ve fırsata dönüşme oranı.', 'Lead generation kampanyaları.', 'Lead → fırsat oranı.', 'Lead kalitesi CRM\'den okunur; maliyet nitelikli lead başına da hesaplanır.'),
    O('lead_sync_check', 'Aylık lead eşitleme kontrolü', 'LinkedIn\'deki lead sayısı ile CRM\'deki sayı karşılaştırılır.', 'Lead Gen Form kullanılıyorsa.', 'Ay sonu karşılaştırma.', 'Her ay LinkedIn\'deki lead sayısı CRM\'deki kayıtlarla karşılaştırılır; fark araştırılır.'),
    O('rar', 'Gelir ilişkilendirme raporu (Revenue Attribution Report)', 'Business Manager\'da CRM bağlanarak gelir, ROAS ve pipeline (HubSpot, Dynamics 365, Salesforce).', 'Desteklenen CRM ve Business Manager varsa.', 'Çeyreklik gelir raporu.', ''),
    O('company_demo', 'Şirket ve demografi raporu', 'Reklamı gören / tıklayan şirketler, unvanlar, sektörler.', 'Hedef hesap pazarlaması.', 'Hedef hesaplardan hangileri etkileşti.', '')]),
]

# ---------- Test ve Optimizasyon ----------
F_OPT = [
 M('ln_optimize', 'Optimizasyon Kuralları', 'Optimization Rules', 'multiselect',
   'Kampanyaların ne sıklıkla gözden geçirileceğini ve hangi kurallarla değiştirileceğini belirler.',
   'Kampanyalar yayına girdikten sonra.', 'Haftalık gözden geçirme, aylık kreatif yenileme, öğrenme döneminde değişiklik yok.',
   'LinkedIn optimizasyon kuralları: {labels}.', [PAID, CRO],
   [O('weekly', 'Haftalık gözden geçirme (önerilen)', 'Her hafta harcama, maliyet ve sonuçlar gözden geçirilir.', 'Her hesap.', 'Pazartesi gözden geçirme.', 'Her hafta reklam setleri gözden geçirilir; kararlar ve gerekçeleri kayda geçirilir.'),
    O('learning', 'Öğrenme döneminde değişiklik yok (önerilen)', 'Maximum delivery\'nin öğrenme döneminde kitle, teklif ve kreatif sık değiştirilmez.', 'Yeni reklam setleri.', 'İlk 2 hafta yalnız gözlem.', 'Yeni reklam setinde ilk iki hafta (ya da öğrenme bitene kadar) kitle, teklif ve kreatif değiştirilmez.'),
    O('pause_low', 'Düşük performanslı reklamı durdurma', 'Aynı reklam setinde maliyeti belirgin yüksek reklam durdurulur.', 'Varyasyon testi yapan hesaplar.', 'Lead başına maliyeti iki katı olan reklam durduruldu.', 'Aynı reklam setinde yeterli veriden sonra sonuç başına maliyeti diğerlerinin belirgin üstünde kalan reklam durdurulur ve yerine yeni varyasyon eklenir.'),
    O('creative_refresh', 'Aylık kreatif yenileme', 'Aynı kitle aynı reklamı gördükçe ilgi düşer; kreatif düzenli yenilenir.', 'Küçük, sabit kitleler (ABM).', 'Her ay yeni görsel ve başlık.', 'Kreatifler her ay gözden geçirilir; tıklama oranı düşen reklam yeni görsel ya da açıyla yenilenir.'),
    O('budget_shift', 'Bütçeyi sonuca göre kaydırma', 'Bütçe iyi sonuç veren kampanyaya kaydırılır.', 'Birden çok kampanya varsa.', 'Lead maliyeti düşük kampanyaya %20 ek bütçe.', 'Bütçe iki haftalık veriden sonra nitelikli sonuç başına maliyeti düşük kampanyaya kaydırılır; değişiklik bir seferde %20\'yi geçmez.'),
    O('one_variable', 'Testte tek değişken', 'Her testte yalnız bir değişken (metin, görsel, kitle ya da teklif).', 'Test yapan her hesap.', 'Yalnız başlık testi.', 'Her testte yalnız bir değişken değişir; sonuç yeterli veriyle değerlendirilir.')]),
]

# ---------- Uygulama Promptu ----------
F_REP = [
 M('ln_prompt_parts', 'Prompt Neleri Yaptırsın', 'Prompt Parts', 'multiselect',
   'Uygulama Promptu\'nun hangi işleri içereceğini belirler. Seçilmezse hepsi yazılır.',
   'Promptu almadan önce.', 'Campaign Manager kurulumu + reklam metinleri + site kodu.',
   'LinkedIn uygulama promptu şu işleri yaptırır: {labels}.', [PAID, LI],
   [O('campaign_setup', 'Campaign Manager kurulum adımları', 'Hesap, kitle, kampanya, reklam seti ve reklamların kurulum sırası.', 'Kampanyaları kuracak kişiye.', '—', ''),
    O('ad_copy', 'Reklam metinleri ve kreatif brief\'i', 'Seçilen türlerin sınırlarıyla metin ve görsel brief\'i.', 'Metin yazarına ya da claude.ai\'a.', '—', ''),
    O('site_code', 'Sitede Insight Tag ve Conversions API', 'Claude Code ile kod işleri.', 'Siteyi geliştiren ekibe.', '—', ''),
    O('crm', 'Lead Gen Form → CRM aktarımı', 'Entegrasyon ya da indirme düzeni.', 'Lead Gen Form kullanılıyorsa.', '—', ''),
    O('reporting', 'Raporlama ve optimizasyon düzeni', 'Rapor şablonu ve gözden geçirme ritmi.', 'Kampanyayı yürütecek kişiye.', '—', '')]),
 M('ln_exec_mode', 'Campaign Manager\'a Erişim Yolu', 'Campaign Manager Access Mode', 'select',
   'Claude\'un Campaign Manager işlerini nasıl yapacağını belirler. Claude reklam hesabına kendiliğinden bağlanamaz: LinkedIn Marketing API onaylı bir uygulama, Advertising API erişimi ve hesapta yetkili bir üyenin OAuth onayını ister.',
   'Promptu almadan önce.', 'Claude adım adım kontrol listesi verir, kullanıcı panelde uygular.',
   'Campaign Manager işleri: {label}.', [PAID],
   [O('checklist', 'Kullanıcı uygular, Claude kontrol listesi verir (önerilen)', 'Claude kurulumu menü yoluyla adım adım yazar; kullanıcı Campaign Manager\'da uygular ve ekran görüntüsüyle doğrular.', 'Çoğu proje.', 'Her adımın sonunda ekran görüntüsü.',
      'Claude Campaign Manager kurulumunu menü yoluyla adım adım kontrol listesi olarak verir; kullanıcı uygular, her adımı ekran görüntüsü ya da değerle doğrular.'),
    O('browser', 'Claude tarayıcıda kullanıcının oturumunda yardım eder', 'Claude in Chrome gibi bir araçla, kullanıcının açık oturumunda; şifre ve doğrulama kodunu kullanıcı girer.', 'Kullanıcı yanında ve tarayıcı aracı kurulu.', 'Claude formu doldurur, kullanıcı kaydeder.',
      'Claude yalnız kullanıcının açık Campaign Manager oturumunda çalışır; şifre, doğrulama kodu ve ödeme bilgisini kullanıcı girer; kampanyalar taslak kaydedilir, yayına alma ve bütçe onayı kullanıcıdadır.'),
    O('api', 'Marketing API (onaylı uygulama)', 'LinkedIn Developer Portal\'da Advertising API erişimi onaylı uygulama; development katmanında en çok 5 reklam hesabında düzenleme.', 'Ajans ya da çok hesaplı yapı.', 'Onaylı uygulamayla taslak kampanya oluşturma.',
      'Campaign Manager işleri yalnız LinkedIn\'in onayladığı Advertising API uygulamasıyla ve hesapta yetkili üyenin OAuth onayıyla yapılır; erişim jetonu gizli değer olarak tutulur, kampanyalar taslak oluşturulur, yayına alma kullanıcı onayıyla olur.')]),
]

# mk_li alanlarının güncel kuralları (resmî kaynakla tutarlı)
FIELD_SET = {
 'mk_li_formats': {'options': FMT, 'explanation': 'LinkedIn\'de kullanılacak reklam türlerini belirler. Her türün ölçü, dosya ve karakter sınırları seçeneğin kuralında yazılıdır. Reklam türü reklam seti yayına girdikten sonra değiştirilemez ve her tür her hedefte kullanılamaz.',
                   'rule': 'LinkedIn reklam türleri: {labels}. Her tür, kullanılabildiği kampanya hedefinde ve aşağıdaki ölçü ve karakter sınırlarıyla hazırlanır; giriş metninin ilk cümlesi hedef kitlenin karar alanına dokunur.'},
 'mk_li_events': {'rule': 'LinkedIn\'de tanımlanacak dönüşümler: {labels}. Her dönüşüm Campaign Manager › Signals manager\'da ayrı dönüşüm kuralı olarak açılır; olaya özel dönüşümler sitede yalnız işlem tamamlanınca ve çerez onayı verildiyse conversion_id ile gönderilir, kimlikler Hesap ve Etiket Kimlikleri\'ndeki LinkedIn dönüşüm kimlikleri satırından alınır. Aynı olay hem Insight Tag hem Conversions API ile gönderiliyorsa her kaynak için ayrı dönüşüm kuralı açılır ve ikisinde aynı eventId kullanılır; LinkedIn aynı eventId\'li olaylardan Insight Tag olayını sayar.'},
 'mk_li_budget': {'rule': 'LinkedIn Ads aylık bütçesi {value} TL\'dir. Tutar kampanya ve reklam setlerine günlük ya da toplam bütçe olarak dağıtılır (en düşük günlük bütçe 10 USD karşılığıdır; günlük bütçe bir günde iki katına kadar harcanabilir, aylık toplam izlenir); dağılım Bütçe Dağılımı kararıyla uyumlu tutulur ve harcama Tempo Kontrolü sıklığında izlenir.'},
}

FIELDS = {'ln_account': F_ACC, 'ln_campaign': F_CAMP, 'ln_targeting': F_TGT, 'mk_li': F_LI_NEW, 'ln_leadgen': F_LGF,
          'ln_measure': F_MEAS, 'ln_optimize': F_OPT, 'ln_report': F_REP}
MOVES = {'ln_campaign': ['mk_li_budget'], 'ln_leadgen': ['mk_li_form'], 'ln_measure': ['mk_li_insight', 'mk_li_events']}
SECTION_FIELD_ORDER = {
 'ln_campaign': ['ln_objectives', 'ln_structure', 'ln_naming', 'ln_bidding', 'ln_budget_type', 'mk_li_budget'],
 'mk_li': ['mk_li_formats', 'mk_li_message', 'ln_copy_rules', 'ln_variants'],
 'ln_leadgen': ['mk_li_form', 'ln_form_fields', 'ln_crm'],
 'ln_measure': ['mk_li_insight', 'mk_li_events', 'ln_capi', 'ln_reporting'],
}
ORDER = ['ln_account', 'ln_campaign', 'ln_targeting', 'mk_li', 'ln_leadgen', 'ln_measure', 'ln_optimize', 'ln_report']

for L in FIELDS.values():
    for f in L:
        for o in f.get('options') or []:
            o.pop('exclusive', None) if o.get('exclusive') is False else None

src = {'version': '2026-12-10', 'area': 'marketing', 'sub': 'linkedin', 'group': 'LinkedIn', 'afterSub': 'sales',
       'order': ORDER, 'sectionAdd': SECTIONS_NEW, 'sectionSet': SECTION_SET, 'guideSet': GUIDE_SET, 'fields': FIELDS, 'moves': MOVES,
       'sectionFieldOrder': SECTION_FIELD_ORDER, 'fieldSet': FIELD_SET, 'objFmt': OBJ_FMT, 'textReplace': []}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'linkedin.json')
open(out, 'w', encoding='utf-8').write(json.dumps(src, ensure_ascii=False, indent=1) + '\n')
print('yazıldı', out, sum(len(v) for v in FIELDS.values()), 'yeni alan')
