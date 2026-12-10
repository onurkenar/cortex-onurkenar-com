# -*- coding: utf-8 -*-
"""11. Satış İstihbaratı menüsü — veri kaynağı (2026-12-10, kullanıcı isteği: "sol menüde yeni bir bölüm numarası ile Satış
İstihbaratı bölümü aç ve bunu birlikte geliştirelim"; kararlar: 11. menü Rakipler'den sonra; B2B Aday Bulma (Pazarlama › Kanallar),
Şirket Veri Tabanı ve B2B Dizin Profilleri (Ortak Bilgiler › Dijital Hesaplar), Potansiyel Müşteri Adayları (Rakipler › 10.5) taşınır;
ilk yeni alt bölümler İdeal Müşteri Profili ve Hedef Hesaplar, Satın Alma Sinyalleri, Veri Zenginleştirme ve Doğrulama, Soğuk Erişim
Dizileri ve Ölçüm). Çalıştırma: python3 -I docs/satis-istihbarati/kaynak.py → satis.json → satis_ekle.py. Elle JSON yazılmaz.
Kaynak adresleri 2026-12-10'da açılarak doğrulandı."""
import json, os

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kaynak_ortak import *  # noqa: F401,F403
import kaynak_kitle as K

SECTIONS_NEW = [
 {'id': 'si_icp', 'name': 'İdeal Müşteri Profili ve Hedef Hesaplar', 'en': 'Ideal Customer Profile & Target Accounts', 'icon': '◎',
  'desc': 'Satış ekibinin hangi firmalara ulaşacağını belirler: uygun müşteri ölçütleri (ICP), hedef dışı firmalar, satın alma komitesindeki roller, hedef hesap katmanları ve hedef hesap listesi',
  'guide': {'purpose': 'Bu bölüm dışa dönük (outbound) satışın temelini kurar: hangi firmanın ideal müşteri olduğunu, hangilerine hiç ulaşılmayacağını ve öncelikli hesapların nasıl katmanlara ayrılacağını belirler. Sektör, firma büyüklüğü, karar verici departmanları ve satın alma süreci Pazarlama › Hedef Kitle kararlarından gelir; burada bunlara satışa özgü ölçütler (teknoloji, büyüme, sorun işareti), dışlama kuralları ve hedef hesap listesi eklenir.',
            'criteria': ['İdeal müşteri tanımı geçmişte kazanılan ve en iyi sonuç veren müşterilere mi dayanıyor, yoksa varsayıma mı? Mevcut müşteri verisi varsa ölçütler ondan çıkarılmalıdır.',
                         'Hedef dışı firmalar (mevcut müşteriler, rakipler, iş ortakları, daha önce ret verenler) aday listesinden otomatik çıkarılıyor mu?',
                         'Her hedef hesabın bir sahibi (satış temsilcisi) ve katmanı var mı; katmana göre ne kadar kişisel çaba harcanacağı belli mi?'],
            'pitfalls': ['ICP\'yi çok geniş tutmak ("her KOBİ"): kişiselleştirme ve yanıt oranı düşer.',
                         'Satın alma komitesinde yalnız tek kişiye ulaşmak: B2B kararları çoğunlukla birden çok kişiyle verilir.',
                         'Hedef hesap listesini bir kez çıkarıp güncellememek: firmalar büyür, küçülür, el değiştirir.'],
            'resources': [KVKK_DUYURU]}},
 {'id': 'si_signals', 'name': 'Satın Alma Sinyalleri ve Tetikleyiciler', 'en': 'Buying Signals & Triggers', 'icon': '◉',
  'desc': 'Hedef firmaya "şimdi" ulaşmak için hangi satın alma sinyallerinin (yatırım, işe alım, yönetici değişikliği, ihale, site ziyareti …) hangi kaynaklardan izleneceğini ve sinyalden temasa kadar geçecek süreyi belirler',
  'guide': {'purpose': 'Aynı firmaya doğru zamanda ulaşmak yanıt olasılığını artırır. Bu bölüm izlenecek olayları (yatırım turu, ilgili pozisyonda iş ilanı, yeni yönetici, yeni şube, kamu ihalesi, sitemizi ziyaret eden firma …), bu olayların hangi kaynaktan izleneceğini ve sinyal görüldükten sonra ne kadar sürede temas kurulacağını belirler.',
            'criteria': ['Hangi sinyal gerçekten satın alma ihtiyacına işaret ediyor? Geçmiş kazanılan müşterilerde satıştan önce hangi olayların görüldüğü incelenmelidir.',
                         'Sinyal kaynakları Türkiye pazarını kapsıyor mu? Kamu ihaleleri EKAP\'tan, yeni kuruluş ve sermaye değişiklikleri Ticaret Sicili Gazetesi\'nden izlenebilir.',
                         'Site ziyaretçisi firma tanıma aracı kullanılacaksa çerez onayı ve aydınlatma metni buna göre güncellendi mi?'],
            'pitfalls': ['Mesajda sinyali kişiyi izliyormuş gibi kullanmak ("sitemizdeki fiyat sayfasına 3 kez baktınız"): güveni zedeler.',
                         'Sinyal geldiğinde temas süresini belirlememek: sinyalin değeri günler içinde düşer.',
                         'Üçüncü taraf niyet verisini kesin bilgi sanmak: niyet verisi tahmindir.'],
            'resources': [R('EKAP — Elektronik Kamu Alımları Platformu', 'https://ekap.kik.gov.tr/', 'Kamu ihale ilanları.'),
                          R('Türkiye Ticaret Sicili Gazetesi', 'https://www.ticaretsicil.gov.tr/', 'Yeni kuruluş, sermaye artırımı, yönetici değişikliği ilanları.'),
                          R('Dealfront (eski Leadfeeder) — Web Visitors tracker ve onay', 'https://help.dealfront.com/en/articles/5882613-using-leadfeeder-tracker-with-consent-to-comply-with-gdpr', 'Site ziyaretçisi firmanın IP adresinden tanınması; çerezler onaydan sonra.'),
                          R('KAP — Kamuyu Aydınlatma Platformu', 'https://www.kap.org.tr/', 'Halka açık şirketlerin özel durum açıklamaları.'),
                          R('G2 — Buyer Intent', 'https://sell.g2.com/g2-buyer-intent-data', 'G2, Capterra, Software Advice ve GetApp\'te kategoriyi araştıran firmalar (firma düzeyinde).'),
                          R('BuiltWith', 'https://builtwith.com/', 'Sitelerin kullandığı teknolojiler.'),
                          R('TÜRKPATENT', 'https://www.turkpatent.gov.tr/', 'Resmi Marka Bülteni ve marka başvuruları.'),
                          KVKK_DUYURU]}},
 {'id': 'si_enrich', 'name': 'Veri Zenginleştirme ve Doğrulama', 'en': 'Data Enrichment & Verification', 'icon': '◈',
  'desc': 'Aday ve hesap kayıtlarındaki eksik bilgilerin hangi sırayla ve hangi araçlarla tamamlanacağını, e-posta / telefon doğrulamasını, mükerrer temizliğini ve verinin ne sıklıkla yenileneceğini belirler',
  'guide': {'purpose': 'Aday verisi hızla eskir: kişiler iş değiştirir, adresler kapanır. Bu bölüm eksik bilginin hangi araç sırasıyla tamamlanacağını (zenginleştirme), gönderimden önce nelerin doğrulanacağını ve verinin ne sıklıkla yenileneceğini belirler. Doğru veri hem yanıt oranını hem e-posta teslim edilebilirliğini korur.',
            'criteria': ['Her alanın hangi kaynaktan geldiği ve ne zaman alındığı kayıtta tutuluyor mu?',
                         'E-posta adresleri gönderimden önce doğrulanıyor mu; "catch-all" (her adresi kabul eden) alan adları ayrıca işaretleniyor mu?',
                         'Mükerrer kayıtlar alan adı ve e-posta ile birleştiriliyor mu?'],
            'pitfalls': ['Doğrulanmamış adrese toplu gönderim: geri dönme oranı yükselir, gönderim alan adının itibarı düşer.',
                         'Birden çok araçtan gelen çelişen değerleri kuralsız birleştirmek.',
                         'Zenginleştirme sırasında gereğinden fazla kişisel veri toplamak (veri en aza indirme ilkesi).'],
            'resources': [R('Gmail — E-posta gönderici kuralları', 'https://support.google.com/a/answer/81126', 'Kimlik doğrulama, spam oranı ve abonelikten çıkma şartları.'), KVKK_DUYURU]}},
 {'id': 'si_outreach', 'name': 'Soğuk Erişim Dizileri ve Ölçüm', 'en': 'Outbound Sequences & Measurement', 'icon': '➜',
  'desc': 'Hedef hesaplara hangi kanallarla, kaç adımlık hangi dizilerle ve hangi kişiselleştirme düzeyiyle ulaşılacağını ve sonuçların hangi göstergelerle ölçüleceğini belirler',
  'guide': {'purpose': 'Bu bölüm ilk temasın biçimini belirler: kanal sırası (e-posta, LinkedIn, telefon), dizideki adım sayısı ve aralıklar, kişiselleştirme düzeyi ve başarının nasıl ölçüleceği. Kişisel veri ve ticari ileti kuralları B2B Aday Bulma bölümündeki Aday Verisi ve Soğuk Erişim Kuralları kararındadır; bu bölüm o kurallara uyar.',
            'criteria': ['Dizi her adımda yeni bir değer (örnek, vaka, içgörü) sunuyor mu, yoksa aynı mesajı mı tekrarlıyor?',
                         'Başarı açılma oranıyla değil yanıt, olumlu yanıt ve toplantı oranıyla mı ölçülüyor? Apple Mail gizlilik koruması uzak içeriği arka planda yüklediği için açılma oranı güvenilir değildir.',
                         'Spam şikâyet oranı izleniyor mu? Gmail gönderici kuralları spam oranının %0,1\'in altında tutulmasını, hiçbir zaman %0,3\'e ulaşmamasını ister.'],
            'pitfalls': ['Bütün adayları aynı diziye koymak: katmana ve sinyale göre ayrı diziler gerekir.',
                         'Ret ya da "şu an değil" yanıtından sonra diziyi sürdürmek.',
                         'Yapay zekâyla yazılan mesajları kontrol etmeden göndermek.'],
            'resources': [R('Gmail — E-posta gönderici kuralları SSS', 'https://support.google.com/mail/answer/14229414', 'Spam oranı hedefi %0,1, üst sınır %0,3; tek tıkla abonelikten çıkma (RFC 8058) pazarlama iletilerinde.'),
                          R('Apple — Mail Privacy Protection', 'https://www.apple.com/legal/privacy/data/en/mail-privacy-protection/', 'Uzak içerik arka planda yüklenir; açılma izleme pikselleri güvenilir değildir.'),
                          R('Yahoo — Sender best practices', 'https://senders.yahooinc.com/best-practices/', 'Toplu gönderici şartları.'), KVKK_DUYURU]}},
 {'id': 'si_leads', 'name': 'Potansiyel Müşteri Adayları', 'en': 'Prospect Records', 'icon': '☰',
  'desc': 'Aday firmaların ve kişilerin kayıt listesi: elle ya da CSV / JSON ile girilir, öncelik ve durumla izlenir, içerik planı dosyasında Potansiyel Müşteri Adayları sekmesine aktarılır',
  'guide': {'purpose': 'Bu bölüm aday kayıtlarını tutar: firma adı, kişi türü, kategori, konum, iletişim bilgisi, kaynak, öncelik (A / B / C) ve durum (Yeni → Arandı → Görüşüldü → Teklif → Kazanıldı / Kaybedildi / İlgilenmiyor). Kayıtlar rakip rehberlerinden, aday bulma araçlarından ya da etkinliklerden gelebilir; kişisel veri kuralları B2B Aday Bulma bölümündeki kurallara göre uygulanır.',
            'criteria': ['Her adayın kaynağı ve alınma tarihi kayıtlı mı?', 'Öncelik kuralı (A / B / C) hedef hesap katmanlarıyla tutarlı mı?'],
            'pitfalls': ['Gerçek kişi adaylarının iletişim bilgisini aydınlatmasız kullanmak.', 'Yanıt vermeyen adayları süresiz saklamak.'],
            'resources': [KVKK_DUYURU]}},
 {'id': 'si_profiles', 'name': 'Şirket ve Dizin Profilleri', 'en': 'Company & Directory Profiles', 'icon': '▣',
  'desc': 'Firmanın alıcıların ve yatırımcıların araştırdığı şirket veri tabanlarındaki (Crunchbase, PitchBook, Dealroom …) ve B2B değerlendirme dizinlerindeki (GoodFirms, Clutch, G2, Capterra …) profilleri',
  'guide': {'purpose': 'Alıcılar bir firmaya yanıt vermeden önce onu Crunchbase, Clutch, G2 gibi platformlarda araştırır; aday bulma araçları ve yapay zekâ asistanları da şirket bilgisini bu kaynaklardan okur. Bu bölüm firmanın bu platformlardaki profillerini tek listede tutar ve doğru, güncel ve tutarlı kalmalarını sağlar.',
            'criteria': ['Profiller sahiplenildi mi ve bilgiler Ortak Bilgiler ile tutarlı mı?', 'Değerlendirme platformlarında müşterilerden yalnız platform kurallarına uygun biçimde değerlendirme isteniyor mu?'],
            'pitfalls': ['Sahiplenilmemiş, yanlış bilgili profilleri sitede ya da yapısal veride (sameAs) göstermek.', 'Sponsorlu (ücretli) sıralamayı bağımsız ödül gibi sunmak.'],
            'resources': [R('Crunchbase — Founder Visibility Checklist', 'https://support.crunchbase.com/hc/en-us/articles/54324314844563-Founder-Visibility-Checklist', 'Şirket profilini oluşturma ya da sahiplenme.'),
                          R('Dealroom — FAQ', 'https://dealroom.co/faq/', 'Profili sahiplenme ve düzeltme gönderme.')]}},
]

SECTION_SET = {
 'mk_prospect': {'name': 'Aday Bulma Araçları ve Soğuk Erişim Kuralları', 'en': 'Prospecting Tools & Outreach Rules', 'group': 'Satış İstihbaratı',
                 'desc': 'Satış ekibinin karar vericileri hangi veri araçlarıyla bulacağını (Apollo.io, ZoomInfo, Lusha, Cognism, Kaspr, Seamless.AI, Hunter.io, LinkedIn Sales Navigator, Crunchbase) ve bu araçlardan gelen kişi verisiyle soğuk e-posta, arama ve mesajın hangi KVKK ve ticari ileti kurallarıyla yapılacağını belirler'},
 'ip_rivals': {'name': 'Rakip Aksiyonları', 'en': 'Competitor Actions',
               'desc': 'Rakiplerin hamlelerine karşı alınacak aksiyonların listesi (hamle, karşı strateji, sorumlu, termin, durum); potansiyel müşteri adayları Satış İstihbaratı › Potansiyel Müşteri Adayları\'ndadır'},
}

ORDER = ['si_icp', 'si_signals', 'mk_prospect', 'si_enrich', 'si_outreach', 'si_leads', 'si_profiles']

ICP_FIT = [
 O('techno', 'Kullandığı teknoloji', 'Firmanın kullandığı yazılım, altyapı ya da araçlar (ör. belirli bir e-ticaret altyapısı, ERP, CRM) ürünle uyumu gösterir.', 'Ürün belirli teknolojilerle entegre çalışıyorsa ya da bir aracın yerine geçiyorsa.', 'Shopify kullanan e-ticaret firmaları önceliklidir.', 'Teknoloji uyumu hedef hesap seçiminde ölçüt olarak kullanılır; teknoloji bilgisinin kaynağı (aday aracı, sitenin kaynak kodu, iş ilanı) ve tarihi kayda yazılır.'),
 O('growth', 'Büyüme işareti', 'Yatırım alması, çalışan sayısının artması, yeni şube ya da pazar açması gibi büyüme işaretleri.', 'Ürün büyüyen ekiplerin sorununu çözüyorsa.', 'Son 6 ayda çalışan sayısı %20 artan firmalar.', 'Büyüme işareti olan firmalar Satın Alma Sinyalleri kararındaki sinyallerle izlenir ve öncelik puanına eklenir.'),
 O('revenue', 'Ciro / bütçe aralığı', 'Firmanın ürünün fiyatını karşılayabilecek ciro ya da bütçe aralığında olması.', 'Ürün belirli bir bütçenin üstünde anlamlıysa.', 'Yıllık cirosu 50 milyon TL üstündeki firmalar.', 'Ciro aralığı tahminse kaynağıyla birlikte "tahmin" olarak kaydedilir; kesin bilgi gibi kullanılmaz.'),
 O('digital', 'Dijital olgunluk', 'Firmanın dijital kanalları ve süreçleri ne kadar kullandığı (sitesi, e-ticareti, otomasyonu).', 'Ürün belirli bir dijital olgunluk gerektiriyorsa.', 'Sitesinde çevrim içi randevu sistemi olmayan klinikler.', 'Dijital olgunluk gözlemle (site, sosyal hesaplar) değerlendirilir; değerlendirme ölçütleri yazılıdır.'),
 O('pain', 'Sorun işareti', 'Ürünün çözdüğü sorunu yaşadığını gösteren gözlenebilir işaretler (ör. kötü müşteri yorumları, yavaş site, eski altyapı).', 'Ürün belirli, gözlenebilir bir sorunu çözüyorsa.', 'Google yorumlarında "telefona çıkmıyorlar" şikâyeti olan firmalar.', 'Sorun işareti ilk mesajda suçlayıcı değil yardımcı bir dille ve kaynağı belirtilerek kullanılır.'),
 O('regulated', 'Düzenlemeye tabi sektör', 'Firmanın uyması gereken bir düzenleme (ör. KVKK, sektörel lisans, e-fatura zorunluluğu) ürüne ihtiyaç doğuruyor.', 'Ürün bir uyum gereğini karşılıyorsa.', 'E-fatura geçişi zorunlu hâle gelen firmalar.', 'Düzenleme bilgisi resmî kaynaktan doğrulanır; mesajda hukuki tavsiye verilmez.'),
 O('competitor_user', 'Rakip ürün kullanıcısı', 'Firmanın bir rakibin ürününü kullanıyor olması.', 'Rakipten müşteri kazanmak hedefse.', 'Rakip X\'in sözleşmesi yenilenmek üzere olan firmalar.', 'Rakip kullanıcısına yapılan mesajda rakip kötülenmez; karşılaştırma yalnız doğrulanabilir bilgilerle yapılır (Rakipler › Rakip Analizi).'),
]
ICP_EXCL = [
 O('customers', 'Mevcut müşteriler', 'Zaten müşteri olan firmalar soğuk erişim listesine girmez; onlara müşteri yönetimi üzerinden ulaşılır.', 'Her zaman önerilir.', 'CRM\'de "Müşteri" olan firma aday listesinden düşer.', 'Mevcut müşteriler aday listelerinden ve soğuk dizilerden otomatik çıkarılır.'),
 O('competitors', 'Rakipler', 'Rakip firmalar ve çalışanları hedef listesine girmez.', 'Her zaman önerilir.', 'Rakip Listesi\'ndeki alan adları dışlama listesindedir.', 'Rakipler › Rakip Listesi\'ndeki firmalar ve alan adları aday listelerinden çıkarılır.'),
 O('partners', 'İş ortakları ve bayiler', 'İş ortağı, bayi ve tedarikçiler satış dizisine değil iş ortaklığı ilişkisine dahildir.', 'Kanal satışı varsa.', 'Bayi listesi dışlama listesine eklenir.', 'İş ortakları ve bayiler soğuk dizilere alınmaz; ilişkileri ilgili sorumlu yürütür.'),
 O('opted_out', 'Daha önce ret verenler', 'Daha önce iletişim istemediğini bildiren kişiler ve firmalar.', 'Her zaman zorunludur.', 'Ret veren kişi bütün araçlarda bastırma listesindedir.', 'Ret veren kişi ve gerekiyorsa firma ortak bastırma listesine alınır ve hiçbir kaynaktan yeniden eklenmez.'),
 O('too_small', 'ICP altındaki firmalar', 'Ürün için çok küçük ya da bütçesi yetmeyen firmalar.', 'Ürünün asgari bir ölçeği varsa.', '10 çalışandan küçük firmalar hedef dışı.', 'ICP alt sınırının altındaki firmalar hedef listesine alınmaz; gelen taleplerde ayrı değerlendirilir.'),
 O('individuals', 'Gerçek kişiler (tacir olmayan)', 'B2B soğuk erişim yalnız firmalara ve firmalardaki görevlilere yapılır; tüketicilere yapılmaz.', 'B2B satışta her zaman.', 'Kişisel Gmail adresiyle kayıtlı bireysel kişiler listeye alınmaz.', 'Tacir ya da esnaf olmayan gerçek kişilere önceden onay olmadan ticari ileti gönderilmez; bu kişiler soğuk aday listesine alınmaz.'),
 O('sanctioned', 'Yaptırım ve uyum listelerindekiler', 'Yaptırım listelerinde olan ya da şirket politikasıyla çalışılmayan firmalar.', 'Uluslararası satış yapılıyorsa.', 'Yaptırım listesindeki firmalar otomatik elenir.', 'Uluslararası hedef hesaplar yaptırım listelerine karşı kontrol edilir; eşleşen hesap listeden çıkarılır (hukuk biriminin teyidiyle).'),
]
COMMITTEE = [
 O('economic', 'Ekonomik karar verici', 'Bütçeyi onaylayan kişi (genel müdür, CFO, departman başkanı).', 'Satın alma bütçe onayı gerektiriyorsa.', 'Genel müdüre kısa ve iş sonucuna odaklı bir mesaj.', 'Ekonomik karar vericiye iş sonucu ve maliyet odaklı, kısa mesaj gönderilir.'),
 O('champion', 'İçeriden destekçi', 'Ürünü kurum içinde savunacak, sorunu en çok yaşayan kişi.', 'Her B2B satışta önerilir.', 'Operasyon müdürü ilk temas noktasıdır.', 'İlk temas çoğunlukla sorunu en çok yaşayan destekçiyle kurulur; destekçiye iç sunumda kullanabileceği materyal verilir.'),
 O('technical', 'Teknik değerlendirici', 'Ürünün teknik uyumunu inceleyen kişi (BT, güvenlik, mühendislik).', 'Ürün entegrasyon ya da güvenlik incelemesi gerektiriyorsa.', 'BT müdürüne entegrasyon ve güvenlik belgeleri gönderilir.', 'Teknik değerlendiriciye entegrasyon, güvenlik ve veri koruma belgeleri hazır tutulur.'),
 O('user', 'Son kullanıcı', 'Ürünü günlük kullanacak çalışanlar.', 'Kullanıcı deneyimi satın almayı etkiliyorsa.', 'Ekip liderine deneme hesabı önerilir.', 'Son kullanıcılara deneme ya da demo önerilir; geri bildirimleri CRM\'e yazılır.'),
 O('procurement', 'Satın alma / hukuk', 'Sözleşme, tedarikçi kaydı ve şartları yöneten birimler.', 'Kurumsal satışta.', 'Tedarikçi kayıt formu ve sözleşme taslağı hazırdır.', 'Satın alma ve hukuk birimi için tedarikçi bilgileri, sözleşme taslağı ve KVKK veri işleme sözleşmesi hazır tutulur.'),
]
TIERS = [
 O('tiered', 'Üç katman: 1:1, 1:az, 1:çok (önerilen)', 'Tier 1 hesaplara tamamen kişisel (bire bir) çalışma, Tier 2\'ye segment bazlı kişiselleştirme, Tier 3\'e ölçekli dizi.', 'Hedef listede farklı değerde hesaplar varsa.', '20 Tier 1, 100 Tier 2, 1.000 Tier 3 hesap.', 'Hedef hesaplar üç katmana ayrılır: Tier 1 bire bir (kişisel araştırma ve mesaj), Tier 2 segment bazlı, Tier 3 ölçekli dizi; katman ölçütü yazılıdır ve her çeyrek gözden geçirilir.'),
 O('abm', 'Yalnız bire bir ABM', 'Az sayıda yüksek değerli hesaba tamamen kişisel çalışma.', 'Satış döngüsü uzun, sözleşme değeri yüksekse.', '30 kurumsal hesap için ayrı hesap planları.', 'Her hedef hesap için hesap planı (karar vericiler, sinyaller, mesaj, sorumlu) hazırlanır.'),
 O('volume', 'Tek katman — hacim', 'Bütün adaylara aynı segment dizisi.', 'Düşük fiyatlı, kısa satış döngülü ürünlerde.', 'Bütün KOBİ adaylarına aynı 4 adımlı dizi.', 'Bütün adaylar aynı segment dizisine girer; kişiselleştirme sinyal ve sektör düzeyinde yapılır.'),
]
SIGNALS = [
 O('funding', 'Yatırım turu', 'Firmanın yatırım alması (yeni bütçe, büyüme planı).', 'Girişimlere ya da büyüyen firmalara satış yapılıyorsa.', 'A serisi yatırım alan fintech girişimi.', 'Yatırım turu sinyali Crunchbase / Dealroom / startups.watch ya da basın haberinden izlenir; mesajda yatırım tebrik edilir, büyümenin getirdiği sorun anlatılır.'),
 O('hiring', 'İlgili pozisyonda iş ilanı', 'Ürünün çözdüğü işe yönelik eleman araması (ör. "veri analisti", "e-ticaret uzmanı").', 'Ürün bir ekibin işini kolaylaştırıyor ya da yerine geçiyorsa.', '"Dijital pazarlama uzmanı" ilanı veren firma.', 'İş ilanı sinyali iş ilanı portalları ve LinkedIn\'den izlenir; ilan metninden yalnız firma düzeyinde bilgi kullanılır.'),
 O('exec_change', 'Yeni yönetici', 'Karar verici pozisyona yeni birinin gelmesi; yeni yöneticiler ilk aylarda yeni çözümlere açıktır.', 'Ürün belirli bir yöneticinin alanındaysa.', 'Yeni atanan pazarlama direktörü.', 'Yeni yönetici sinyali LinkedIn Sales Navigator uyarıları ve Ticaret Sicili Gazetesi\'nden izlenir; ilk mesaj göreve başlamadan sonraki ilk 90 gün içinde gönderilir.'),
 O('expansion', 'Yeni şube / pazar / ürün', 'Firmanın yeni şube, ülke ya da ürün açması.', 'Büyüme ürünün ihtiyacını artırıyorsa.', 'İzmir\'de yeni şube açan zincir.', 'Genişleme sinyali basın haberleri, firmanın sitesi ve sosyal hesaplarından izlenir.'),
 O('tech_change', 'Teknoloji değişikliği', 'Firmanın bir aracı bırakması ya da yeni bir altyapıya geçmesi.', 'Ürün bir teknolojiyle entegre ya da onun yerine geçiyorsa.', 'Sitesini yeni altyapıya taşıyan firma.', 'Teknoloji değişikliği aday araçlarının teknoloji verisi ya da sitenin kaynak kodu gözlemiyle izlenir; veri tarihiyle kaydedilir.'),
 O('tender', 'Kamu ihalesi', 'Kamu kurumlarının ürün ya da hizmet ihalesi.', 'Kamuya satış yapılıyorsa.', 'EKAP\'ta yazılım bakım ihalesi.', 'Kamu ihaleleri EKAP\'tan izlenir; ihale süreleri ve şartları ihale dokümanından okunur, satış ekibi ihale takvimine göre hazırlanır.'),
 O('web_visit', 'Sitemizi ziyaret eden firma', 'Sitedeki ziyaretlerin IP adresinden firma düzeyinde tanınması (ör. Dealfront Web Visitors).', 'Site trafiği yüksek ve B2B ise.', 'Fiyat sayfasını ziyaret eden firma listesi satışa düşer.', 'Site ziyaretçisi firma tanıma yalnız firma düzeyinde kullanılır; aracın çerezleri çerez onayından sonra çalışır, aydınlatma metninde ve çerez politikasında belirtilir; mesajda ziyaret ayrıntısı ("şu sayfaya baktınız") kullanılmaz.'),
 O('engagement', 'İçerik etkileşimi', 'Webinar kaydı, rehber indirme, etkinlik katılımı gibi kişinin kendi verdiği bilgilerle gelen etkileşim.', 'İçerik pazarlaması yapılıyorsa.', 'Rehberi indiren kişi satışa aktarılır.', 'İçerik etkileşimi gelen talep (inbound) olarak işlenir; kişinin verdiği izinlere göre iletişim kurulur.'),
 O('intent', 'Üçüncü taraf niyet verisi', 'Firmaların bir konuyu araştırdığını gösteren tahmini veri (ör. ZoomInfo, Apollo niyet sinyalleri).', 'Kurumsal hedef hesaplar varsa.', '"Veri ambarı" konusunu araştıran firmalar.', 'Niyet verisi tahmindir; yalnız önceliklendirmede kullanılır, mesajda kişiye "araştırdığınızı gördük" denmez.'),
 O('news', 'Basın haberi, ödül, yeni düzenleme', 'Firma hakkında haber, ödül, sektörü etkileyen yeni düzenleme.', 'Her sektörde.', 'Sektörde e-fatura zorunluluğu genişledi.', 'Haber ve düzenleme sinyalleri kaynağı belirtilerek kullanılır; düzenleme bilgisi resmî kaynaktan doğrulanır.'),
]
SOURCES = [
 O('crunchbase', 'Crunchbase / Dealroom / startups.watch', 'Yatırım turu, kuruluş, satın alma ve büyüme haberleri.', 'Girişimlere satış yapılıyorsa.', 'Haftalık "yeni yatırım alanlar" listesi.', 'Yatırım ve büyüme sinyalleri şirket veri tabanlarından haftalık kontrol edilir.'),
 O('sales_nav', 'LinkedIn Sales Navigator uyarıları', 'Kayıtlı hesap ve kişilerde iş değişikliği, paylaşım ve büyüme uyarıları.', 'Karar vericiler LinkedIn\'de aktifse.', 'Hedef hesapta yeni pazarlama direktörü uyarısı.', 'Sales Navigator uyarıları elle izlenir; uyarılar otomasyon ya da kazıma aracıyla toplanmaz.'),
 O('jobs', 'İş ilanı portalları', 'Kariyer.net, LinkedIn İş İlanları, Indeed gibi portallardaki ilanlar.', 'İşe alım sinyali izlenecekse.', 'Hedef hesaplarda "e-ticaret" ilanı araması.', 'İş ilanları portalların kendi arama ve uyarı özellikleriyle izlenir; portal kurallarına aykırı otomatik toplama yapılmaz.'),
 O('gazette', 'Türkiye Ticaret Sicili Gazetesi', 'Yeni kuruluş, sermaye artırımı, unvan ve yönetici değişikliği ilanları.', 'Türkiye\'deki firmalar hedefse.', 'Sektörde yeni kurulan şirketler.', 'Ticaret Sicili Gazetesi ilanları firma düzeyinde sinyal olarak kullanılır.'),
 O('ekap', 'EKAP (kamu ihaleleri)', 'Kamu ihale ilanları.', 'Kamuya satış yapılıyorsa.', 'Haftalık ihale araması.', 'EKAP ihale ilanları haftalık aranır; ilgili ihaleler CRM\'e fırsat olarak açılır.'),
 O('alerts', 'Haber uyarıları', 'Firma ve sektör adı için haber uyarıları (ör. Google Alerts).', 'Hedef hesap sayısı az ve önemliyse.', 'Tier 1 hesapların adları için haber uyarısı.', 'Tier 1 hesaplar için haber uyarıları kurulur; uyarılar hesap sahibine gider.'),
 O('tools', 'Aday aracının niyet ve teknoloji verisi', 'Apollo.io, ZoomInfo gibi araçların niyet, teknoloji ve büyüme sinyalleri.', 'Bu araçlardan biri kullanılıyorsa.', 'ZoomInfo niyet sinyaliyle haftalık öncelik listesi.', 'Araç sinyalleri öncelik puanına eklenir; tahmini veri olduğu kayıtta belirtilir.'),
 O('visitor_id', 'Site ziyaretçisi firma tanıma aracı', 'Dealfront (eski Leadfeeder) gibi araçlarla sitemizi ziyaret eden firmalar.', 'B2B site trafiği yeterliyse.', 'Fiyat sayfası ziyaretleri satış kanalına düşer.', 'Firma tanıma aracı Hizmet Kaydı\'na eklenir, çerez onayından sonra çerez kullanır, aydınlatma metninde belirtilir.'),
 O('kap', 'KAP özel durum açıklamaları', 'Kamuyu Aydınlatma Platformu: halka açık şirketlerin yatırım, birleşme, yeni iş ilişkisi ve yönetim değişikliği açıklamaları.', 'Hedef hesaplar arasında halka açık şirketler varsa.', 'Yeni fabrika yatırımı açıklayan şirket.', 'Halka açık hedef hesapların KAP açıklamaları haftalık izlenir; açıklama yalnız firma düzeyinde sinyal olarak kullanılır.'),
 O('resmi_gazete', 'Resmî Gazete ve mevzuat değişiklikleri', 'Sektörü etkileyen yeni yönetmelik, tebliğ ve zorunluluklar.', 'Ürün bir uyum ya da düzenleme ihtiyacını karşılıyorsa.', 'E-belge zorunluluğunu genişleten tebliğ.', 'Mevzuat değişiklikleri Resmî Gazete\'den izlenir; mesajda düzenleme kaynağıyla anılır, hukuki tavsiye verilmez.'),
 O('news', 'Ekonomi ve sektör haber siteleri', 'Atama, yatırım, yeni ürün ve büyüme haberleri; sektör bültenleri.', 'Her sektörde.', 'Sektör bülteninde yeni atama haberi.', 'Haber sinyalleri kaynak bağlantısı ve tarihiyle hesap kaydına yazılır.'),
 O('company_pages', 'Firmanın kendi sitesi, basın odası ve LinkedIn sayfası', 'Hedef firmanın duyuruları, kariyer sayfası, blog ve şirket sayfası paylaşımları.', 'Tier 1 ve Tier 2 hesaplarda.', 'Firmanın kariyer sayfasında yeni ekip ilanları.', 'Hedef firmanın kendi yayınları elle izlenir; otomatik kazıma yapılmaz.'),
 O('techdetect', 'Teknoloji tespit araçları (BuiltWith, Wappalyzer)', 'Hedef firmanın sitesinde kullandığı teknolojiler ve değişiklikleri.', 'Ürün bir teknolojiyle entegre ya da onun yerine geçiyorsa.', 'Sitesinde belirli bir e-ticaret altyapısı kullanan firmalar.', 'Teknoloji tespiti yalnız firmanın sitesinden ve firma düzeyinde yapılır; sonuç tahmindir ve tarihiyle kaydedilir.'),
 O('review_intent', 'B2B değerlendirme platformlarının alıcı niyeti verisi (G2 Buyer Intent)', 'G2, Capterra, Software Advice ve GetApp\'te kategorimizi, profilimizi ya da rakip karşılaştırmalarını inceleyen firmalar (firma düzeyinde).', 'Yazılım ürünü satılıyor ve G2 profili varsa.', 'Son 30 günde rakip karşılaştırma sayfasını inceleyen firmalar.', 'Değerlendirme platformu niyet verisi firma düzeyindedir; mesajda kişiye "bizi araştırdığınızı gördük" denmez.'),
 O('traffic', 'Site trafiği tahminleri (Similarweb)', 'Hedef firmanın site trafiğindeki büyüme ya da düşüş tahmini.', 'Dijital büyüme ürünleri satılıyorsa.', 'Trafiği hızla büyüyen e-ticaret siteleri.', 'Trafik verisi tahmindir; kaynağı ve tarihiyle kaydedilir, kesin bilgi gibi kullanılmaz.'),
 O('complaints', 'Şikâyet ve yorum platformları (Şikayetvar, Google yorumları)', 'Rakip ürünlerden ya da sektördeki ortak sorunlardan doğan şikâyetler.', 'Pazar ve mesaj içgörüsü için.', 'Rakip yazılımın destek sorunlarına ilişkin şikâyetler.', 'Şikâyet ve yorumlar pazar ve mesaj içgörüsü için toplu olarak okunur; şikâyet sahibi kişilerle bu şikâyet üzerinden temas kurulmaz.'),
 O('trademark', 'TÜRKPATENT Resmi Marka Bülteni', 'Yeni marka başvuruları: yeni ürün, yeni iş kolu ya da genişleme işareti.', 'Ürün lansmanı ya da marka işiyle ilgili hizmet satılıyorsa.', 'Hedef hesabın yeni ürün markası başvurusu.', 'Marka başvuruları yalnız başvuru sahibi firmayla ilgili büyüme sinyali olarak kullanılır.'),
 O('fairs', 'Fuar ve etkinlik katılımcı listeleri', 'Fuarlarda stand açan firmaların herkese açık listeleri.', 'Fuarların önemli olduğu sektörlerde.', 'Sektör fuarındaki sergileyiciler.', 'Fuar sergileyici listeleri firma düzeyinde kullanılır; kişi bilgileri yalnız stand görüşmesinde onayla alınır.'),
 O('first_party', 'Kendi CRM, ürün kullanımı ve e-posta etkileşimi', 'Birinci taraf veri: deneme kullanıcıları, ürün kullanım artışı, içerik indirme, webinar katılımı.', 'Mevcut müşteri ve deneme kullanıcısı varsa.', 'Deneme hesabında ekip üyesi sayısı artan firma.', 'Birinci taraf sinyaller aydınlatma metninde belirtilen amaçlarla ve kişinin izinlerine göre kullanılır.'),
 O('social_listening', 'Sosyal dinleme', 'Marka, rakip ve sorun anahtar kelimelerinin sosyal medyada izlenmesi.', 'Hedef kitle sosyal medyada aktifse.', 'Rakip ürünün kesintisi hakkında paylaşımlar.', 'Sosyal dinleme toplu içgörü için kullanılır; paylaşım sahibine yalnız herkese açık kanaldan ve kişisel veri toplanmadan yanıt verilir.'),
]
ENRICH = [
 O('waterfall', 'Sıralı zenginleştirme (önerilen)', 'Eksik bilgi önce birinci araçtan aranır, bulunamazsa sıradaki araca geçilir.', 'Birden çok veri aracı kullanılıyorsa.', 'E-posta önce Apollo.io\'dan, bulunamazsa Hunter.io\'dan.', 'Eksik bilgiler belirlenen araç sırasıyla tamamlanır; her değerin hangi araçtan geldiği kayda yazılır; ilk geçerli değer bulununca sonraki araca gidilmez (kredi harcanmaz).'),
 O('single', 'Tek araç', 'Bütün zenginleştirme tek araçla yapılır.', 'Tek veri aracı kullanılıyorsa.', 'Yalnız Apollo.io.', 'Zenginleştirme tek araçla yapılır; aracın bulamadığı bilgi elle araştırılır ya da boş bırakılır.'),
 O('manual', 'Elle araştırma', 'Bilgiler firmanın sitesi, LinkedIn ve resmî kaynaklardan elle tamamlanır.', 'Az sayıda Tier 1 hesap varsa ya da araç kullanılmıyorsa.', '30 kurumsal hesap elle araştırılır.', 'Elle tamamlanan bilgilere kaynak adresi ve tarih yazılır.'),
]
VERIFY = [
 O('email_verify', 'E-posta doğrulama', 'Gönderimden önce adresin geçerli olup olmadığı doğrulanır.', 'E-posta gönderilecekse her zaman.', 'Geçersiz adresler gönderim listesinden çıkar.', 'Her e-posta adresi gönderimden önce doğrulanır; geçersiz adres gönderime alınmaz, doğrulama sonucu ve tarihi kayda yazılır.'),
 O('catch_all', '"Catch-all" alan adlarını işaretleme', 'Her adresi kabul eden alan adlarında doğrulama kesin sonuç vermez.', 'E-posta doğrulaması yapılıyorsa.', 'Catch-all adreslere günde sınırlı gönderim.', 'Catch-all alan adlarındaki adresler "riskli" işaretlenir ve sınırlı hızla, önce küçük denemeyle gönderilir.'),
 O('phone_verify', 'Telefon biçimi ve geçerliliği', 'Telefon numaraları E.164 biçimine çevrilir, geçersizler ayıklanır.', 'Telefonla arama yapılacaksa.', '+90 212 … biçimi.', 'Telefon numaraları E.164 biçiminde saklanır; iş numarası olduğu açık olmayan cep numaraları aranmadan önce kaynağı kontrol edilir.'),
 O('dedupe', 'Mükerrer temizliği', 'Aynı firma ya da kişinin birden çok kaydı birleştirilir.', 'Birden çok kaynak kullanılıyorsa.', 'Alan adı + e-posta ile eşleştirme.', 'Firmalar alan adına, kişiler e-posta adresine göre eşleştirilir; mükerrer kayıtlar birleştirilir, en güncel ve kaynağı belli değer korunur.'),
 O('normalize', 'Alan standartları', 'Unvan, ülke, il, sektör ve firma adı tek biçimde yazılır.', 'Raporlama ve segmentasyon yapılacaksa.', '"Genel Müdür", "GM", "CEO" tek unvan grubunda.', 'Unvanlar unvan gruplarına, sektörler sektör listesine, iller resmî adlarına eşlenir.'),
 O('source_tag', 'Alan düzeyinde kaynak ve tarih', 'Her bilginin hangi kaynaktan, ne zaman geldiği tutulur.', 'Her zaman önerilir.', '"E-posta: Hunter.io, 2026-12-10".', 'Zenginleştirilen her alanın kaynağı ve alınma tarihi kayıtta tutulur; ilgili kişi başvurusunda kaynak bildirilebilir.'),
 O('conflict', 'Çelişen değer kuralı', 'İki kaynak farklı değer verdiğinde hangisinin geçerli olacağı.', 'Birden çok kaynak varsa.', 'Elle doğrulanan değer araç değerinin önüne geçer.', 'Çelişen değerlerde öncelik: elle doğrulanan → en yeni tarihli → güvenilirlik sırası; eski değer silinmeden geçmişe alınır.'),
 O('bounce_feedback', 'Geri dönen adresleri işaretleme', 'Geri dönen (bounce) adresler kayıtta işaretlenir ve yeniden kullanılmaz.', 'E-posta gönderiliyorsa.', 'Kalıcı geri dönen adres "geçersiz" olur.', 'Kalıcı geri dönen adresler geçersiz işaretlenir, bütün dizilerden çıkarılır; geri dönme oranı %2\'yi aşan liste durdurulur.'),
 O('minimize', 'Gereğinden fazla veri toplamama', 'Zenginleştirmede yalnız satış için gerekli iş bilgileri alınır.', 'Her zaman önerilir.', 'Kişisel sosyal hesaplar ve ev adresi alınmaz.', 'Zenginleştirme yalnız ad, unvan, firma, iş e-postası, iş telefonu ve firma bilgileriyle sınırlıdır; kişisel ve özel nitelikli veri alınmaz.'),
]
REFRESH = [
 O('90d', '90 günde bir (önerilen)', 'Aktif dizideki ve hedef listedeki kayıtlar üç ayda bir yenilenir.', 'Aktif satış listeleri için.', 'Her çeyrek başında hedef listesi yenilenir.', 'Aktif hedef ve aday kayıtları 90 günde bir yeniden doğrulanır; değişen unvan ve firma bilgisi güncellenir.'),
 O('180d', '180 günde bir', 'Kayıtlar altı ayda bir yenilenir.', 'Satış döngüsü uzunsa.', 'Yılda iki kez yenileme.', 'Aday kayıtları 180 günde bir yeniden doğrulanır.'),
 O('on_contact', 'Her temastan önce', 'Kayıt yalnız temas kurulmadan hemen önce doğrulanır.', 'Az sayıda yüksek değerli hesap varsa.', 'Tier 1 hesaplara her mesajdan önce kontrol.', 'Her ilk temastan önce kişinin unvanı, firması ve adresi yeniden doğrulanır.'),
]
CHANNELS = [
 O('email', 'E-posta', 'Kişiye özel soğuk e-posta.', 'Çoğu B2B satışta ana kanal.', 'İlk adım kişisel e-posta.', 'Soğuk e-posta Aday Verisi ve Soğuk Erişim Kuralları\'na göre (aydınlatma, İYS, ret yolu, ayrı gönderim alan adı) gönderilir.'),
 O('linkedin', 'LinkedIn', 'Bağlantı isteği ve mesaj (InMail).', 'Karar vericiler LinkedIn\'de aktifse.', 'İkinci adım kişisel notlu bağlantı isteği.', 'LinkedIn adımları elle ve kişisel notla yapılır; otomasyon aracı kullanılmaz.'),
 O('phone', 'Telefon', 'Soğuk arama ya da e-postadan sonra takip araması.', 'Karar vericiye telefonla ulaşılabiliyorsa.', 'Üçüncü adım takip araması.', 'Aramanın başında arayan, firma ve verinin kaynağı söylenir; arama istemeyen kişi bastırma listesine alınır; ticari aramalarda İYS ve ret kuralları uygulanır.'),
 O('video', 'Kişisel video', 'Kişiye özel kısa ekran ya da yüz videosu.', 'Tier 1 hesaplarda.', 'Hesabın sitesi üzerinde 60 saniyelik öneri videosu.', 'Kişisel videolar yalnız Tier 1 hesaplarda kullanılır; videoda kişinin kişisel verisi gösterilmez.'),
 O('event', 'Etkinlik ve webinar daveti', 'Kişiyi etkinliğe ya da webinara davet etme.', 'Etkinlik yapılıyorsa.', 'Sektör buluşmasına davet.', 'Etkinlik davetleri dizinin bir adımı olarak gönderilir; katılım kaydı gelen talep olarak işlenir.'),
]
CADENCE = [
 O('short', 'Kısa: 3 adım / yaklaşık 10 gün', 'Az adımlı, kısa dizi.', 'Düşük fiyatlı ürünlerde ya da sinyale hızlı yanıt dizisinde.', 'E-posta → LinkedIn → e-posta.', 'Dizi en çok 3 adım ve yaklaşık 10 gün sürer; yanıt gelince ya da ret alınca hemen durur.'),
 O('standard', 'Standart: 5–6 adım / yaklaşık 3 hafta (önerilen)', 'Kanalların karıştığı orta uzunlukta dizi.', 'Çoğu B2B satışta.', 'E-posta → LinkedIn → e-posta → arama → e-posta → kapanış e-postası.', 'Dizi 5–6 adım ve yaklaşık 3 hafta sürer; her adım yeni bir değer (vaka, içgörü, örnek) sunar; yanıt, ret ya da geri dönme olunca kişi diziden çıkar.'),
 O('long', 'Uzun: 8+ adım / 5 hafta ve üstü', 'Uzun, çok kanallı dizi.', 'Tier 1 hesaplarda ve uzun satış döngülerinde.', 'Hesap bazlı, 6 haftalık çok kanallı plan.', 'Uzun diziler yalnız Tier 1 hesaplarda kullanılır; adımlar arası en az 3 iş günü bırakılır; aynı kişiye haftada en çok 2 temas yapılır.'),
]
PERSONAL = [
 O('signal', 'Sinyale dayalı (önerilen)', 'İlk cümle hesabın sinyaline (yatırım, iş ilanı, yeni yönetici) dayanır, gövde segment şablonudur.', 'Sinyal izleniyorsa.', '"Yeni şubeniz için tebrikler; çok şubeli firmalar genelde … sorununu yaşıyor."', 'İlk cümle hesaba özgü bir sinyale dayanır; sinyal kişiyi izliyormuş izlenimi vermeyecek biçimde ve doğrulanmış kaynaktan kullanılır.'),
 O('segment', 'Segment şablonu', 'Sektör ve unvana göre hazırlanmış şablonlar.', 'Hacimli Tier 3 dizilerinde.', 'Lojistik operasyon müdürleri için tek şablon.', 'Her segment için ayrı şablon yazılır; şablonda yer tutucular (ad, firma) dışında kişisel veri kullanılmaz.'),
 O('one_to_one', 'Tamamen kişisel', 'Her mesaj hesaba özel araştırmayla yazılır.', 'Tier 1 hesaplarda.', 'Hesabın son yıllık raporuna atıfla yazılmış mesaj.', 'Tier 1 mesajları hesaba özel araştırmayla tek tek yazılır.'),
 O('ai_assisted', 'Yapay zekâ destekli taslak + insan onayı', 'Taslakları yapay zekâ yazar, gönderimden önce temsilci kontrol eder.', 'Hacim yüksek ama kişiselleştirme isteniyorsa.', 'Yapay zekâ ilk cümleyi önerir, temsilci düzeltir.', 'Yapay zekâ taslakları gönderimden önce temsilci tarafından okunur ve düzeltilir; doğrulanmamış bilgi (rakam, iddia) mesaja girmez; yapay zekâ aracına yalnız gerekli iş bilgisi verilir.'),
]
METRICS = [
 O('delivery', 'Teslim ve geri dönme oranı', 'Gönderilen e-postaların teslim edilme ve geri dönme oranı.', 'E-posta gönderiliyorsa.', 'Geri dönme %2 üstünde liste durur.', 'Teslim ve geri dönme oranı dizi başına günlük izlenir; geri dönme %2\'yi aşarsa gönderim durdurulur.'),
 O('spam', 'Spam şikâyet oranı', 'Alıcıların iletiyi spam olarak işaretleme oranı (Gmail Postmaster Tools).', 'E-posta gönderiliyorsa her zaman.', 'Postmaster Tools\'ta günlük spam oranı.', 'Spam şikâyet oranı %0,1\'in altında tutulur; %0,3\'e yaklaşırsa gönderim durdurulur ve liste ile mesaj gözden geçirilir (Gmail gönderici kuralları).'),
 O('reply', 'Yanıt oranı', 'Yanıt veren kişilerin oranı.', 'Her dizide.', 'Dizi başına yanıt oranı.', 'Yanıt oranı dizi, segment ve katman başına raporlanır.'),
 O('positive', 'Olumlu yanıt oranı', 'İlgi gösteren yanıtların oranı (ret ve otomatik yanıtlar hariç).', 'Her dizide önerilir.', 'Olumlu yanıt / gönderilen kişi.', 'Yanıtlar olumlu, olumsuz, "şu an değil" ve otomatik olarak sınıflanır; başarı olumlu yanıt oranıyla ölçülür.'),
 O('meetings', 'Toplantı oranı', 'Toplantıya dönen adayların oranı.', 'Her dizide önerilir.', 'Aylık toplantı sayısı ve oranı.', 'Toplantıya dönüşen adaylar CRM\'de kaynak dizisiyle kaydedilir; toplantı oranı ana başarı göstergesidir.'),
 O('pipeline', 'Fırsat ve gelir katkısı', 'Dizilerden çıkan satış fırsatları ve kazanılan gelir.', 'CRM kullanılıyorsa.', 'Çeyrek başına dizi kaynaklı fırsat değeri.', 'Dizi kaynaklı fırsatlar ve kazanılan gelir çeyrek başına raporlanır.'),
 O('optout', 'Ret ve abonelikten çıkma oranı', 'Ret veren ve iletişim istemeyen kişilerin oranı.', 'Her dizide.', 'Ret oranı yüksek segment gözden geçirilir.', 'Ret oranı segment başına izlenir; yüksek ret oranı ICP ve mesajın gözden geçirilmesini tetikler.'),
]

FIELDS = {
 'si_icp': [
  {'id': 'si_icp_fit', 'label': 'Uygun Müşteri Ölçütleri (ICP)', 'en': 'ICP Fit Criteria', 'type': 'multiselect', 'agents': [SEG, SDR1],
   'explanation': 'Sektör, firma büyüklüğü, karar verici departmanları ve satın alma süreci Pazarlama › Hedef Kitle kararlarından gelir; burada ideal müşteriyi satış için ayırt eden ek ölçütler seçilir (teknoloji, büyüme, bütçe, sorun işareti …). Ölçütler hedef hesap seçiminde ve öncelik puanında kullanılır.',
   'rule': 'İdeal müşteri profili: Pazarlama › Hedef Kitle\'deki sektör, firma büyüklüğü, karar verici departmanları ve satın alma süreci kararlarına ek olarak şu ölçütler kullanılır: {labels}. Ölçütler geçmişte kazanılan müşterilerle karşılaştırılarak her çeyrek gözden geçirilir.',
   'scenario': 'B2B satış yapılıyor ve satış ekibi hedef firmalara kendisi ulaşacaksa.', 'example': 'Bir SaaS firması ICP\'yi "Shopify kullanan, son 6 ayda büyüyen, 20–200 çalışanlı e-ticaret firmaları" olarak tanımlar.', 'options': ICP_FIT},
  {'id': 'si_icp_exclude', 'label': 'Hedef Dışı Firmalar (Negatif ICP)', 'en': 'Exclusion Rules', 'type': 'multiselect', 'agents': [REVOPS, KVKK],
   'explanation': 'Aday listelerinden otomatik çıkarılacak firma ve kişileri belirler. Daha önce ret verenler ve tacir olmayan gerçek kişiler hukuken önemlidir.',
   'rule': 'Aday ve hedef listelerinden çıkarılanlar: {labels}. Dışlama listesi bütün araçlarda ve dizilerde ortaktır.',
   'scenario': 'Aday listesi oluşturulacaksa her zaman.', 'example': 'Mevcut müşteriler, rakipler ve ret verenler her yeni listeden otomatik çıkarılır.',
   'options': ICP_EXCL, 'recommend': [{'field': 'mk_prospect_tools', 'map': {v: ['customers', 'competitors', 'opted_out', 'individuals'] for v in ['apollo', 'zoominfo', 'lusha', 'cognism', 'kaspr', 'seamless', 'hunter', 'sales_navigator', 'crunchbase']}}]},
  {'id': 'si_committee', 'label': 'Satın Alma Komitesindeki Roller', 'en': 'Buying Committee Roles', 'type': 'multiselect', 'agents': [SDR1, SEG],
   'explanation': 'B2B kararları çoğunlukla birden çok kişiyle verilir. Bu karar hedef hesapta hangi rollere ulaşılacağını ve her role ne anlatılacağını belirler (departmanlar Pazarlama › Hedef Kitle › Karar Verici Rolleri\'ndedir).',
   'rule': 'Hedef hesaplarda ulaşılacak satın alma komitesi rolleri: {labels}. Her hesapta en az iki role ulaşılır; hangi rolün hangi mesajı alacağı dizilerde ayrı tutulur.',
   'scenario': 'Satış birden çok karar vericiyi içeriyorsa.', 'example': 'Operasyon müdürü (destekçi) ilk temas, genel müdür (ekonomik karar verici) toplantı aşamasında.', 'options': COMMITTEE},
  {'id': 'si_tiers', 'label': 'Hedef Hesap Katmanları', 'en': 'Account Tiers', 'type': 'select', 'agents': [REVOPS, SDR1],
   'explanation': 'Hedef hesapların değerine göre kaç katmana ayrılacağını ve her katmanda ne kadar kişisel çaba harcanacağını belirler (hesap bazlı pazarlama — ABM).',
   'rule': 'Hedef hesap katmanları: {label}.', 'scenario': 'Hedef hesap listesi oluşturulacaksa.', 'example': 'Tier 1: 20 hesap, bire bir; Tier 2: 100 hesap, segment; Tier 3: geri kalanı, ölçekli dizi.', 'options': TIERS},
  {'id': 'si_accounts', 'label': 'Hedef Hesap Listesi', 'en': 'Target Account List', 'type': 'records', 'agents': [REVOPS, SDR1],
   'explanation': 'Öncelikli hedef firmaların listesi: firma, alan adı, sektör, çalışan aralığı, katman, hesap sahibi ve durum. Kişi bilgileri burada değil Potansiyel Müşteri Adayları\'nda ya da CRM\'de tutulur.',
   'rule': 'Hedef hesap listesi: {rows}.', 'scenario': 'Tier 1 ve Tier 2 hesaplar belirlendiyse.', 'example': 'Örnek Lojistik A.Ş. | ornek.com.tr | Lojistik | 51–200 | Tier 1 | Ayşe | Temas.',
   'columns': [{'id': 'firma', 'label': 'Firma', 'type': 'text', 'placeholder': 'Firma adı'},
               {'id': 'alan', 'label': 'Alan adı', 'type': 'text', 'placeholder': 'ornek.com.tr'},
               {'id': 'sektor', 'label': 'Sektör', 'type': 'text'},
               {'id': 'calisan', 'label': 'Çalışan', 'type': 'select', 'options': [{'value': '1-10', 'label': '1–10'}, {'value': '11-50', 'label': '11–50'}, {'value': '51-200', 'label': '51–200'}, {'value': '201-1000', 'label': '201–1.000'}, {'value': '1000+', 'label': '1.000+'}]},
               {'id': 'tier', 'label': 'Katman', 'type': 'select', 'options': [{'value': 'T1', 'label': 'Tier 1'}, {'value': 'T2', 'label': 'Tier 2'}, {'value': 'T3', 'label': 'Tier 3'}]},
               {'id': 'sahip', 'label': 'Hesap sahibi', 'type': 'text'},
               {'id': 'durum', 'label': 'Durum', 'type': 'select', 'options': [{'value': 'research', 'label': 'Araştırılıyor'}, {'value': 'contact', 'label': 'Temas'}, {'value': 'meeting', 'label': 'Toplantı'}, {'value': 'opportunity', 'label': 'Fırsat'}, {'value': 'customer', 'label': 'Müşteri'}, {'value': 'disq', 'label': 'Elendi'}]},
               {'id': 'not', 'label': 'Not / sinyal', 'type': 'text'}],
   'addLabel': 'Hedef hesap ekle', 'layout': 'cards', 'summaryCols': ['tier', 'durum', 'sahip']}],
 'si_signals': [
  {'id': 'si_signals', 'label': 'İzlenecek Satın Alma Sinyalleri', 'en': 'Buying Signals', 'type': 'multiselect', 'agents': [SDR1, ROUTE],
   'explanation': 'Hedef firmanın şu anda satın almaya daha yakın olduğunu gösteren olaylar. Sinyal görülen hesaplar önceliklendirilir ve ilk mesaj sinyale dayanır.',
   'rule': 'İzlenecek satın alma sinyalleri: {labels}. Sinyaller hesap düzeyinde kaydedilir (sinyal, kaynak, tarih); mesajda kişiyi izliyormuş izlenimi veren ayrıntı kullanılmaz.',
   'scenario': 'Dışa dönük satış yapılıyorsa.', 'example': 'Yatırım alan ve "satış operasyonu" ilanı veren firmalar haftalık listeye girer.', 'options': SIGNALS},
  {'id': 'si_signal_sources', 'label': 'Sinyal Kaynakları', 'en': 'Signal Sources', 'type': 'multiselect', 'agents': [SDR1, ROUTE], 'showIf': [{'field': 'si_signals', 'in': [o['value'] for o in SIGNALS]}],
   'explanation': 'Seçilen sinyallerin hangi kaynaklardan izleneceğini belirler. Türkiye için Ticaret Sicili Gazetesi ve EKAP önemli resmî kaynaklardır.',
   'rule': 'Sinyal kaynakları: {labels}.', 'scenario': 'Sinyal seçildiyse.', 'example': 'Crunchbase ve Sales Navigator uyarıları haftalık, EKAP günlük kontrol edilir.', 'options': SOURCES,
   'recommend': [{'field': 'si_signals', 'map': {'funding': ['crunchbase', 'kap', 'news'], 'hiring': ['jobs', 'company_pages'], 'exec_change': ['sales_nav', 'gazette', 'kap', 'news'], 'expansion': ['alerts', 'kap', 'news', 'trademark', 'company_pages', 'fairs'], 'tender': ['ekap'], 'web_visit': ['visitor_id'], 'engagement': ['first_party'], 'intent': ['tools', 'review_intent'], 'tech_change': ['tools', 'techdetect'], 'news': ['alerts', 'news', 'resmi_gazete', 'social_listening']}}]},
  {'id': 'si_signal_sla', 'label': 'Sinyalden Temasa Süre', 'en': 'Signal Response Time', 'type': 'select', 'agents': [ROUTE], 'showIf': [{'field': 'si_signals', 'in': [o['value'] for o in SIGNALS]}],
   'explanation': 'Sinyal görüldükten sonra hesap sahibinin ne kadar sürede ilk teması kuracağını belirler. Sinyalin değeri günler içinde düşer.',
   'rule': 'Sinyalden temasa süre: {label}. Süre içinde ulaşılamayan sinyaller haftalık raporda gösterilir.',
   'scenario': 'Sinyal izleniyorsa.', 'example': 'Yatırım haberi görülen hesaba 48 saat içinde ulaşılır.',
   'options': [O('24h', '24 saat', 'Sinyal aynı gün ya da ertesi gün değerlendirilir.', 'Site ziyareti ve içerik etkileşimi gibi sıcak sinyallerde.', 'Fiyat sayfası ziyareti → ertesi gün e-posta.', 'Sinyal görüldükten sonra en geç 24 saat içinde ilk temas kurulur.'),
               O('72h', '72 saat (önerilen)', 'Sinyal üç gün içinde değerlendirilir.', 'Çoğu sinyal için.', 'Yeni yönetici → 3 gün içinde kişisel mesaj.', 'Sinyal görüldükten sonra en geç 72 saat içinde ilk temas kurulur.'),
               O('1w', '1 hafta', 'Sinyaller haftalık toplu değerlendirilir.', 'Hacimli Tier 3 hesaplarda.', 'Haftalık sinyal listesi pazartesi dağıtılır.', 'Sinyaller haftalık toplanır ve hafta içinde temas kurulur.')]}],
 'si_enrich': [
  {'id': 'si_enrich_mode', 'label': 'Zenginleştirme Yöntemi', 'en': 'Enrichment Method', 'type': 'select', 'agents': [DQ, REVOPS],
   'explanation': 'Aday ve hesap kayıtlarındaki eksik bilgilerin (iş e-postası, telefon, unvan, firma büyüklüğü) nasıl tamamlanacağını belirler.',
   'rule': 'Veri zenginleştirme yöntemi: {label}.', 'scenario': 'Aday kayıtları eksik bilgiyle geliyorsa.', 'example': 'E-posta önce Apollo.io\'dan, bulunamazsa Hunter.io\'dan aranır.', 'options': ENRICH},
  {'id': 'si_verify', 'label': 'Doğrulama ve Veri Kalitesi Kuralları', 'en': 'Verification & Data Quality Rules', 'type': 'multiselect', 'agents': [DQ, KVKK],
   'explanation': 'Gönderimden önce yapılacak doğrulamaları, mükerrer temizliğini, alan standartlarını ve çelişen değer kurallarını belirler.',
   'rule': 'Doğrulama ve veri kalitesi kuralları: {labels}.', 'scenario': 'Aday listesiyle e-posta ya da arama yapılacaksa.', 'example': 'Her liste gönderimden önce doğrulanır, mükerrerler alan adıyla birleştirilir, geri dönen adresler işaretlenir.',
   'options': VERIFY, 'recommend': [{'field': 'mk_prospect_tools', 'map': {v: ['email_verify', 'dedupe', 'source_tag', 'bounce_feedback', 'minimize'] for v in ['apollo', 'zoominfo', 'lusha', 'cognism', 'kaspr', 'seamless', 'hunter']}}]},
  {'id': 'si_refresh', 'label': 'Veri Tazeliği', 'en': 'Data Freshness', 'type': 'select', 'agents': [DQ],
   'explanation': 'Aday ve hesap kayıtlarının ne sıklıkla yeniden doğrulanacağını belirler; kişiler iş değiştirdikçe veri eskir.',
   'rule': 'Veri tazeliği: {label}.', 'scenario': 'Aday listesi uzun süre kullanılacaksa.', 'example': 'Aktif listeler her çeyrek başında yenilenir.', 'options': REFRESH}],
 'si_outreach': [
  {'id': 'si_channels', 'label': 'Erişim Kanalları', 'en': 'Outreach Channels', 'type': 'multiselect', 'agents': [SDR1, SDR2],
   'explanation': 'Soğuk erişim dizilerinde kullanılacak kanalları belirler. Kanalların kuralları B2B Aday Bulma bölümündeki Aday Verisi ve Soğuk Erişim Kuralları kararındadır.',
   'rule': 'Soğuk erişim kanalları: {labels}.', 'scenario': 'Dışa dönük satış yapılıyorsa.', 'example': 'E-posta + LinkedIn + telefon karışık dizi.', 'options': CHANNELS},
  {'id': 'si_cadence', 'label': 'Dizi Yapısı', 'en': 'Sequence Cadence', 'type': 'select', 'agents': [SDR1, MAIL],
   'explanation': 'Bir diziye giren adaya kaç adımda ve ne kadar sürede ulaşılacağını belirler.',
   'rule': 'Soğuk erişim dizisi: {label}.', 'scenario': 'Erişim kanalları seçildiyse.', 'example': '5 adım, 3 hafta: e-posta → LinkedIn → e-posta → arama → kapanış e-postası.', 'options': CADENCE,
   'recommend': [{'field': 'si_tiers', 'map': {'tiered': ['standard'], 'abm': ['long'], 'volume': ['short']}}]},
  {'id': 'si_personalization', 'label': 'Kişiselleştirme Düzeyi', 'en': 'Personalization Level', 'type': 'select', 'agents': [SDR1, MAIL],
   'explanation': 'Mesajların ne kadar kişiye özel yazılacağını belirler. Katman ve sinyal kararlarıyla birlikte değerlendirilir.',
   'rule': 'Kişiselleştirme düzeyi: {label}.', 'scenario': 'Soğuk erişim yapılacaksa.', 'example': 'Tier 1 tamamen kişisel, diğerleri sinyale dayalı ilk cümle + segment şablonu.', 'options': PERSONAL,
   'recommend': [{'field': 'si_tiers', 'map': {'abm': ['one_to_one'], 'tiered': ['signal'], 'volume': ['segment']}}]},
  {'id': 'si_metrics', 'label': 'Ölçülecek Göstergeler', 'en': 'Outreach Metrics', 'type': 'multiselect', 'agents': [PROC, MAIL],
   'explanation': 'Soğuk erişim başarısının hangi göstergelerle ölçüleceğini belirler. Açılma oranı seçenek olarak yoktur: Apple Mail gizlilik koruması uzak içeriği arka planda yüklediği için güvenilir değildir.',
   'rule': 'Soğuk erişim göstergeleri: {labels}. Açılma oranı başarı göstergesi olarak kullanılmaz.', 'scenario': 'Soğuk erişim yapılacaksa.', 'example': 'Haftalık raporda dizi başına yanıt, olumlu yanıt ve toplantı oranı, spam şikâyet oranı.',
   'options': METRICS, 'recommend': [{'field': 'si_channels', 'map': {'email': ['delivery', 'spam', 'reply', 'positive', 'meetings', 'optout'], 'linkedin': ['reply', 'positive', 'meetings'], 'phone': ['meetings']}}]},
  {'id': 'si_target_meetings', 'label': 'Aylık Toplantı Hedefi', 'en': 'Monthly Meeting Target', 'type': 'number', 'unit': 'adet', 'min': 0, 'max': 10000, 'agents': [PROC],
   'explanation': 'Soğuk erişimden çıkması beklenen aylık toplantı sayısı. Hedef, geçmiş sonuçlarla ve ekip kapasitesiyle belirlenir.',
   'rule': 'Soğuk erişimden aylık toplantı hedefi: {value}; hedef ekip kapasitesine ve geçmiş dönüşüm oranlarına göre her çeyrek güncellenir.',
   'scenario': 'Satış hedefleri belirlenmişse.', 'example': '2 temsilci için ayda 20 toplantı.'}],
}

MOVES = {'si_leads': ['ip_leads'], 'si_profiles': ['oc_companydbs', 'oc_b2bdirs']}
FIELD_DROP = {'ip_leads': ['showIf']}
TEXT_REPLACE = [
 ['Pazarlama › Kanallar › B2B Aday Bulma ve Satış İstihbaratı', 'Satış İstihbaratı › Aday Bulma Araçları ve Soğuk Erişim Kuralları'],
 ['Ortak Bilgiler › Dijital Hesaplar › Şirket Veri Tabanı Profilleri', 'Satış İstihbaratı › Şirket ve Dizin Profilleri'],
 ['B2B Aday Bulma bölümündeki', 'Aday Bulma Araçları ve Soğuk Erişim Kuralları bölümündeki'],
 ['Rakip rehber / pazaryeri sitelerinde listelenen işletmeler satış adayı olarak tutulur:', 'Rakip rehber / pazaryeri sitelerinden, aday bulma araçlarından ve etkinliklerden gelen firma ve kişiler satış adayı olarak tutulur:'],
 ['Rakip rehber ve pazaryerlerinde görünen işletmelere satış teması planlanacaksa', 'Rakip rehberlerinde, aday bulma araçlarında ya da etkinliklerde bulunan firmalara satış teması planlanacaksa'],
]

# ---------- ikinci tur (kaynak_kitle.py) ----------
def _put(L, f):
    f = dict(f); a = f.pop('after', None)
    if a:
        k = next(n for n, x in enumerate(L) if x['id'] == a); L.insert(k + 1, f)
    else:
        L.append(f)
for f in FIELDS['si_icp']:
    if f['id'] in K.B2BG_FIELDS: f['showIf'] = K.SI(['b2b', 'b2g'])
    if f['id'] in K.ORG_FIELDS: f['showIf'] = K.SI(K.ORG)
    if f['id'] == 'si_accounts':
        k = next(n for n, c in enumerate(f['columns']) if c['id'] == 'not'); f['columns'][k:k] = K.ACC_EXTRA_COLS
        f['summaryCols'] = ['tier', 'uyum', 'durum', 'sahip']
for f in FIELDS['si_signals']:
    f['showIf'] = K.SI(['b2b']) + [c for c in f.get('showIf', []) if c['field'] != 'si_audiences']
for f in FIELDS['si_enrich']:
    f['showIf'] = K.SI(['b2b', 'b2g', 'channel'])
for f in FIELDS['si_outreach']:
    f['showIf'] = K.SI(K.OUT)
for f in K.F_ICP_EXTRA: _put(FIELDS['si_icp'], f)
for f in K.F_OUT_EXTRA: _put(FIELDS['si_outreach'], f)
FIELDS.update({'si_scope': K.F_SCOPE, 'si_b2c': K.F_B2C, 'si_b2g': K.F_B2G, 'si_channel': K.F_CH, 'si_sellers': K.F_MP, 'si_donors': K.F_NP, 'si_playbook': K.F_PB})
SECTIONS_NEW = [K.SEC_SCOPE] + SECTIONS_NEW + [K.SEC_B2C, K.SEC_B2G, K.SEC_CH, K.SEC_MP, K.SEC_NP, K.SEC_PB]
ORDER = ['si_scope', 'si_icp', 'si_signals', 'mk_prospect', 'si_enrich', 'si_b2c', 'si_b2g', 'si_channel', 'si_sellers', 'si_donors',
         'si_outreach', 'si_playbook', 'si_leads', 'si_profiles']
SHOWIF_ADD = {'mk_prospect_tools': K.SI(['b2b']), 'mk_prospect_rules': K.SI(['b2b'])}

src = {'version': '2026-12-10', 'area': 'marketing', 'sub': 'sales', 'group': 'Satış İstihbaratı', 'afterSub': 'rivals',
       'order': ORDER, 'sectionAdd': SECTIONS_NEW, 'sectionSet': SECTION_SET, 'fields': FIELDS, 'moves': MOVES,
       'fieldDrop': FIELD_DROP, 'showIfAdd': SHOWIF_ADD, 'textReplace': TEXT_REPLACE}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'satis.json')
open(out, 'w', encoding='utf-8').write(json.dumps(src, ensure_ascii=False, indent=1) + '\n')
print('yazıldı', out, sum(len(v) for v in FIELDS.values()), 'yeni alan')
