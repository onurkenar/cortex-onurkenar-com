# -*- coding: utf-8 -*-
"""11. Satış İstihbaratı — kitleye göre yapı ve ikinci tur (2026-12-10, kullanıcı kararları: kitle yapısı uygun; Satış Hedef Kitleleri
ayrı çoklu seçim, İş Modeli'nden öneri alır; 16 geliştirme fikrinin hepsi; B2C'de telefonla satış ekibi olacak). kaynak.py bu dosyayı
içe aktarır (python3 -I docs/satis-istihbarati/kaynak.py). Hukuki metinler "hukuk biriminin teyidiyle" yazılır; tutar ve süre yazılmaz."""
from kaynak_ortak import O, R, KVKK_DUYURU, SDR1, SDR2, SEG, REVOPS, ROUTE, DQ, KVKK, MAIL, PROC

TELE = 'poz:satis:08.03/ic-satis/ic-satis-temsilcisi'
PARTNER = 'poz:satis:08.04/kanal-satislari/kanal-satis-yoneticisi'

AUD = [
 O('b2b', 'Kurumsal müşteriler (B2B)', 'Firmalara satış: hedef firmalar, karar vericiler, sinyaller, aday bulma araçları ve soğuk erişim.', 'Firmalara ürün ya da hizmet satılıyorsa.', 'Yazılım firması 50–500 çalışanlı firmalara satış yapar.', 'Kurumsal satışta hedef firmalar ve karar vericiler İdeal Müşteri Profili, sinyaller ve aday bulma kurallarıyla belirlenir; tacir ve esnafa ticari ileti için önceden onay aranmaz ama İYS kaydı ve ret hakkına uyulur.'),
 O('b2c', 'Tüketiciler (B2C)', 'Bireylere satış: yalnız izinli (onaylı) veriyle çalışılır, soğuk liste kullanılmaz.', 'Tüketicilere satış yapılıyorsa.', 'Online eğitim firması bireysel öğrencilere satış yapar.', 'Tüketici satışında yalnız ilgili kişinin kendisinin verdiği ve ticari ileti onayı alınmış veriler kullanılır; satın alınmış ya da üçüncü taraftan alınmış liste kullanılmaz (6563 sayılı Kanun: tacir ve esnaf olmayan alıcıya ticari ileti için önceden onay şarttır).'),
 O('b2g', 'Kamu kurumları (B2G)', 'Kamuya satış: ihale ve doğrudan temin takibi, yeterlik belgeleri, teklif hazırlığı.', 'Kamu kurumlarına satış yapılıyorsa.', 'Yazılım firması belediyelerin ihalelerine katılır.', 'Kamu satışında alımlar 4734 sayılı Kamu İhale Kanunu ve ilgili tebliğlere göre izlenir; kamu görevlileriyle temas yalnız resmî kanallardan ve etik kurallarına uygun yapılır (hukuk biriminin teyidiyle).'),
 O('channel', 'Bayi ve iş ortağı kanalı', 'Ürünü bayiler, distribütörler, entegratörler ya da referans ortakları aracılığıyla satma.', 'Satışın bir kısmı iş ortakları üzerinden yapılıyorsa (B2B2C).', 'Donanım firması il bayileriyle satış yapar.', 'Kanal satışında iş ortağı kazanımı, aday paylaşımı ve kanal çatışması kuralları Bayi ve İş Ortağı Kanalı bölümünde belirlenir.'),
 O('marketplace', 'Pazar yeri satıcıları', 'Çok satıcılı platformlarda satıcı (arz) tarafının kazanımı.', 'Proje bir pazar yeri ise.', 'Pazar yeri yeni kategoriler için satıcı arar.', 'Pazar yeri satıcı kazanımı Pazar Yeri Satıcı Kazanımı bölümünde, alıcı tarafı tüketici ya da kurumsal kurallarla yürür.'),
 O('nonprofit', 'Bağışçılar ve üyeler (STK)', 'Bağışçı ve üye geliştirme: bireysel bağışçılar, büyük bağışçılar, kurum bağışçıları.', 'Proje bir dernek, vakıf ya da STK ise.', 'Vakıf kurumsal bağışçı ve bireysel düzenli bağışçı arar.', 'Bağışçı geliştirmede yardım toplama izinleri ve bağışçı verisinin gizliliği Bağışçı Geliştirme bölümüne göre uygulanır.'),
]
AUD_V = [o['value'] for o in AUD]
ORG = ['b2b', 'b2g', 'channel', 'nonprofit']          # hesap (kurum) bazlı çalışan kitleler
OUT = ['b2b', 'b2c', 'channel', 'marketplace', 'nonprofit']  # diziyle temas kurulan kitleler
SI = lambda vals: [{'field': 'si_audiences', 'in': vals}]

SEC_SCOPE = {'id': 'si_scope', 'name': 'Satış Hedef Kitleleri', 'en': 'Sales Audiences', 'icon': '◇',
 'desc': 'Satışın hangi kitlelere yapıldığını belirler (kurumsal, tüketici, kamu, bayi kanalı, pazar yeri satıcıları, bağışçılar); menünün diğer bölümleri bu seçime göre açılır',
 'guide': {'purpose': 'Satış istihbaratı kitleye göre çok farklıdır: kurumsal satışta hedef firmalar ve karar vericiler araştırılır, tüketici satışında yalnız izinli veriyle çalışılır, kamu satışında ihaleler izlenir, kanal satışında iş ortakları kazanılır. Bu bölümde seçilen kitleler menünün geri kalanını açar ya da kapatır; seçilmeyen kitlenin bölümleri gizlenir, seçimler silinmez.',
           'criteria': ['İş Modeli (Ortak Bilgiler) yalnız ana modeli söyler; birden çok kitleye satış yapılıyorsa hepsi burada seçilir.', 'Tüketici satışında soğuk liste kullanılamayacağı ekiple konuşuldu mu?'],
           'pitfalls': ['Tüketici satışını kurumsal satış gibi kurgulamak: tacir ya da esnaf olmayan kişiye önceden onaysız ticari ileti (e-posta, SMS, arama) gönderilemez.', 'Kamu satışını yalnız ihaleye indirgemek: doğrudan temin alımları da EKAP üzerinden kaydedilir ve izlenebilir.'],
           'resources': [R('Ticaret Bakanlığı — Ticari Elektronik İletiler', 'https://ticaret.gov.tr/ic-ticaret/ticari-elektronik-iletiler/genel-bilgiler', 'Önceden onay, tacir ve esnaf istisnası, İYS.'), KVKK_DUYURU]}}

F_SCOPE = [{'id': 'si_audiences', 'label': 'Satış Hedef Kitleleri', 'en': 'Sales Audiences', 'type': 'multiselect', 'agents': [REVOPS, SEG],
 'explanation': 'Satışın yapıldığı kitleleri seçin; menünün diğer bölümleri bu seçime göre açılır. Ortak Bilgiler › İş Modeli\'nden öneri gelir ama birden çok kitle seçilebilir.',
 'rule': 'Satış hedef kitleleri: {labels}. Satış istihbaratı, aday verisi ve temas kuralları her kitle için ayrı uygulanır.',
 'scenario': 'Satış İstihbaratı menüsünü kullanmaya başlarken ilk karar.', 'example': 'Bir yazılım firması kurumsal müşterileri ve kamu kurumlarını seçer; tüketici bölümleri gizli kalır.', 'options': AUD,
 'recommend': [{'field': 'business_model', 'map': {'b2b': ['b2b'], 'b2c': ['b2c'], 'b2b2c': ['b2b', 'channel', 'b2c'], 'b2g': ['b2g'], 'nonprofit': ['nonprofit']}},
               {'field': 'modules_extra', 'map': {'marketplace': ['marketplace']}}]}]

# ---------- hedef hesap tablosuna öncelik sütunları + kişiler + öncelik kuralı ----------
ACC_EXTRA_COLS = [
 {'id': 'uyum', 'label': 'ICP uyumu', 'type': 'select', 'options': [{'value': 'high', 'label': 'Yüksek'}, {'value': 'mid', 'label': 'Orta'}, {'value': 'low', 'label': 'Düşük'}]},
 {'id': 'sinyal', 'label': 'Sinyal', 'type': 'select', 'options': [{'value': 'yes', 'label': 'Var'}, {'value': 'no', 'label': 'Yok'}]},
 {'id': 'kaynak', 'label': 'Kaynak', 'type': 'text', 'placeholder': 'Crunchbase, Apollo.io, EKAP …'}]
PRIORITY = [
 O('fit_signal', 'Uyum + sinyal (önerilen)', 'A: yüksek uyum ve sinyal var; B: yüksek uyum ya da orta uyum + sinyal; C: diğerleri.', 'Sinyal izleniyorsa.', 'Yatırım alan ve ICP\'ye tam uyan firma A olur.', 'Hedef hesap önceliği uyum ve sinyalden hesaplanır: A = yüksek uyum + sinyal; B = yüksek uyum ya da orta uyum + sinyal; C = diğerleri. A hesaplara Sinyalden Temasa Süre içinde, B hesaplara haftalık, C hesaplara ölçekli diziyle ulaşılır.'),
 O('fit_only', 'Yalnız uyum', 'A: yüksek, B: orta, C: düşük uyum.', 'Sinyal izlenmiyorsa.', 'ICP\'ye tam uyan firmalar A.', 'Hedef hesap önceliği ICP uyumundan hesaplanır: yüksek = A, orta = B, düşük = C.'),
 O('tier', 'Katmana göre', 'Tier 1 = A, Tier 2 = B, Tier 3 = C.', 'Katmanlar elle belirleniyorsa.', 'Tier 1 hesaplar A önceliğindedir.', 'Hedef hesap önceliği katmana eşittir: Tier 1 = A, Tier 2 = B, Tier 3 = C.'),
]
F_ICP_EXTRA = [
 {'id': 'si_priority', 'label': 'Öncelik Puanı Kuralı', 'en': 'Account Priority Rule', 'type': 'select', 'agents': [REVOPS], 'showIf': SI(ORG), 'after': 'si_tiers',
  'explanation': 'Hedef hesap listesindeki her firmanın A / B / C önceliğinin nasıl hesaplanacağını belirler. Öncelik Hedef Hesap Listesi\'nin altında kendiliğinden gösterilir; kural şeffaftır ve uyum / sinyal sütunları değiştirilerek düzeltilir.',
  'rule': 'Öncelik puanı kuralı: {label}.', 'scenario': 'Hedef hesap listesi tutuluyorsa.', 'example': '40 hesabın 8\'i A, 15\'i B, 17\'si C çıkar.', 'options': PRIORITY,
  'recommend': [{'field': 'si_signals', 'map': {v: ['fit_signal'] for v in ['funding', 'hiring', 'exec_change', 'expansion', 'tech_change', 'tender', 'web_visit', 'engagement', 'intent', 'news']}}]},
 {'id': 'si_contacts', 'label': 'Hedef Hesaplardaki Karar Vericiler', 'en': 'Account Contacts', 'type': 'records', 'agents': [SDR1, KVKK], 'showIf': SI(ORG), 'after': 'si_accounts',
  'explanation': 'Hedef hesaplardaki karar vericilerin listesi: hangi hesapta, unvanı, satın alma komitesindeki rolü, bilginin kaynağı ve son temas. Kişi verisidir: yalnız iş bilgisi yazılır, kaynak ve tarih tutulur, ilk temasta aydınlatma yapılır.',
  'rule': 'Hedef hesaplardaki karar vericiler: {rows}. Bu kişilerin verisi kişisel veridir; yalnız iş bilgileri tutulur, kaynağı ve alınma tarihi yazılır, ilk temasta aydınlatma yapılır.',
  'scenario': 'Tier 1 ve Tier 2 hesaplarda birden çok kişiye ulaşılacaksa.', 'example': 'Örnek Lojistik A.Ş. | Ayşe Yılmaz | Operasyon Müdürü | İçeriden destekçi | Apollo.io.',
  'columns': [{'id': 'hesap', 'label': 'Hesap (firma)', 'type': 'text', 'placeholder': 'Hedef Hesap Listesi\'ndeki firma adı'},
              {'id': 'ad', 'label': 'Ad soyad', 'type': 'text'}, {'id': 'unvan', 'label': 'Unvan', 'type': 'text'},
              {'id': 'rol', 'label': 'Satın alma rolü', 'type': 'select', 'options': [{'value': 'economic', 'label': 'Ekonomik karar verici'}, {'value': 'champion', 'label': 'İçeriden destekçi'}, {'value': 'technical', 'label': 'Teknik değerlendirici'}, {'value': 'user', 'label': 'Son kullanıcı'}, {'value': 'procurement', 'label': 'Satın alma / hukuk'}]},
              {'id': 'kaynak', 'label': 'Kaynak', 'type': 'text', 'placeholder': 'Firma sitesi, Apollo.io …'},
              {'id': 'aydinlatma', 'label': 'Aydınlatma yapıldı', 'type': 'boolean'},
              {'id': 'temas', 'label': 'Son temas', 'type': 'date'}, {'id': 'not', 'label': 'Not', 'type': 'text'}],
  'addLabel': 'Kişi ekle', 'layout': 'cards', 'summaryCols': ['hesap', 'unvan', 'rol']}]

# ---------- B2C ----------
SEC_B2C = {'id': 'si_b2c', 'name': 'Tüketici Satışı ve İzinli Veri', 'en': 'Consumer Sales & Consented Data', 'icon': '♡',
 'desc': 'Tüketici satışında izin (onay) toplama noktalarını, davranış sinyallerini, ilgi puanını, geri kazanım ve tavsiye programını ve telefonla satış ekibinin kurallarını belirler',
 'guide': {'purpose': 'Tüketici satışında satış istihbaratı kişinin kendi verdiği izinli veriye dayanır: kişi bir formda, ödeme adımında ya da kampanyada iletişim izni verir; sepeti terk etme, fiyat alarmı gibi davranışlar satış ekibine sinyal olur. Satın alınmış ya da üçüncü taraftan alınmış liste kullanılamaz: 6563 sayılı Kanun\'a göre tacir ya da esnaf olmayan alıcıya e-posta, SMS ve telefonla ticari ileti için önceden onay gerekir ve onay İYS\'de bulunmalıdır.',
           'criteria': ['Her izin toplama noktasında onay metni ayrı, önceden işaretlenmemiş ve ürün alımına şart koşulmamış mı?', 'Davranış sinyalleri çerez onayı verilmiş ziyaretçilerden mi toplanıyor?', 'Telefonla satış ekibi aramadan önce İYS\'den onayı kontrol ediyor mu?'],
           'pitfalls': ['Ticari ileti onayını üyelik ya da alışverişin şartı yapmak (yasak).', 'Telefonda kim olduğunu ve aramanın ticari amacını söylememek.', 'Görüşmeyi sonlandırmamayı ya da ret cevabı vermemeyi onay saymak (KVKK duyurusu, 21.07.2026).'],
           'resources': [R('Ticaret Bakanlığı — Ticari Elektronik İletiler', 'https://ticaret.gov.tr/ic-ticaret/ticari-elektronik-iletiler/genel-bilgiler', 'Telefon, çağrı merkezi, otomatik arama, e-posta ve SMS ticari elektronik ileti kapsamındadır.'), KVKK_DUYURU]}}
CAPTURE = [
 O('site_form', 'Site formları', 'İletişim, teklif ve kampanya formlarında ayrı izin kutusu.', 'Sitede form varsa.', 'Teklif formunun altında "kampanyalardan haberdar olmak istiyorum" kutusu (işaretsiz).', 'Formlarda ticari ileti izni ayrı, önceden işaretlenmemiş kutuyla alınır; kutu işaretlenmeden form gönderilebilir.'),
 O('checkout', 'Ödeme / üyelik adımı', 'Satın alma ya da üyelik sırasında isteğe bağlı izin.', 'E-ticaret ya da üyelik varsa.', 'Ödeme sayfasında isteğe bağlı izin kutusu.', 'Ödeme ve üyelik adımında izin isteğe bağlıdır; ürün ya da hizmet alımı izne bağlanmaz.'),
 O('lead_magnet', 'İçerik karşılığı (rehber, indirim kodu)', 'Rehber indirme, indirim kodu, çekiliş katılımı.', 'İçerik pazarlaması yapılıyorsa.', 'E-rehberi indirenler e-posta listesine katılmayı ayrıca seçer.', 'İçerik karşılığı toplanan iletişim bilgisi yalnız içeriği teslim etmek için kullanılır; ticari ileti için ayrıca onay alınır.'),
 O('ad_forms', 'Reklam formları (Meta / LinkedIn / Google)', 'Platform içi form reklamlarıyla gelen talepler.', 'Form reklamları kullanılıyorsa.', 'Meta anlık formunda izin sorusu.', 'Reklam formlarında aydınlatma bağlantısı ve ayrı izin sorusu bulunur; izin vermeyen kişiye yalnız talebiyle ilgili dönüş yapılır.'),
 O('store', 'Mağaza / etkinlik / fuar', 'Fiziksel noktada alınan yazılı ya da tablet üzerinden izin.', 'Mağaza ya da etkinlik varsa.', 'Fuar standında tablet formu.', 'Fiziksel noktada alınan izinler İYS\'ye en geç üç iş günü içinde kaydedilir (İYS kuralı, hukuk biriminin teyidiyle).'),
 O('loyalty', 'Sadakat programı', 'Üyelik kartı, puan programı.', 'Sadakat programı varsa.', 'Puan programına katılırken izin seçimi.', 'Sadakat programında izin seçimi katılımdan ayrıdır; izin geri alındığında program üyeliği sürer.'),
]
B2C_SIG = [
 O('cart', 'Sepeti terk etme', 'Sepete ürün ekleyip almadan çıkma.', 'E-ticaret varsa.', 'Sepette ürün bırakan üyeye 24 saat sonra hatırlatma.', 'Sepet terk sinyali yalnız ticari ileti onayı ve çerez onayı olan üyelerde kullanılır.'),
 O('revisit', 'Ürün / fiyat sayfasına tekrar gelme', 'Aynı ürün ya da fiyat sayfasını birden çok kez ziyaret.', 'Satın alma kararı uzun ürünlerde.', 'Fiyat sayfasını 3 kez açan üye satış ekibine düşer.', 'Tekrar ziyaret sinyali çerez onayı verilmiş ve oturum açmış kullanıcılarda kullanılır; mesajda ziyaret ayrıntısı yazılmaz.'),
 O('price_alert', 'Fiyat / stok alarmı', 'Kullanıcının kendisinin kurduğu fiyat düşüşü ya da stok bildirimi.', 'E-ticarette.', 'Stok gelince bildirim.', 'Fiyat ve stok alarmı kullanıcının kendi talebidir; yalnız istenen bildirim gönderilir.'),
 O('trial_end', 'Deneme / abonelik bitişi', 'Deneme süresi ya da aboneliğin bitmesine az kalması.', 'Abonelik modelinde.', 'Deneme bitişinden 3 gün önce arama.', 'Deneme ve abonelik bitiş sinyali sözleşme ilişkisi içinde bilgilendirme olarak kullanılır; yenileme teklifi için ticari ileti onayı aranır.'),
 O('inactive', 'Uzun süredir alışveriş yapmama', 'Belirli bir süredir işlem yapmayan müşteri.', 'Tekrar satın almanın önemli olduğu işlerde.', '6 aydır sipariş vermeyen müşteri geri kazanım dizisine girer.', 'Uzun süre işlem yapmayan müşteriler geri kazanım dizisine yalnız onaylarıyla alınır.'),
 O('high_intent_form', 'Teklif / demo / geri arama talebi', 'Kişinin kendisinin geri arama ya da teklif istemesi.', 'Her zaman önerilir.', '"Beni arayın" formu.', 'Geri arama ve teklif talepleri en yüksek önceliktir; talep kişinin kendisinden geldiği için talep konusunda iletişim kurulur.'),
]
SCORE = [
 O('rule', 'Kural tabanlı puan (önerilen)', 'Davranışlara sabit puanlar (form +30, fiyat sayfası +10 …) ve eşik.', 'Az veriyle başlayan işlerde.', '50 puanı geçen üye satış ekibine düşer.', 'İlgi puanı kural tabanlıdır; puanlar ve eşik yazılıdır, her çeyrek dönüşüm verisine göre düzeltilir.'),
 O('model', 'Model tabanlı puan', 'Geçmiş satış verisinden öğrenen tahmin modeli.', 'Yeterli geçmiş satış verisi varsa.', 'CRM\'in tahmini puan özelliği.', 'Model tabanlı puanda kullanılan veriler ve otomatik karar etkisi aydınlatma metninde belirtilir; puan tek başına olumsuz karar için kullanılmaz.'),
 O('none', 'Puan yok', 'Bütün talepler aynı öncelikte.', 'Talep sayısı azsa.', 'Her talep sırayla aranır.', 'İlgi puanı kullanılmaz; talepler geliş sırasıyla işlenir.'),
]
RETAIN = [
 O('winback', 'Geri kazanım dizisi', 'Bir süredir alışveriş yapmayan müşterilere teklif dizisi.', 'Tekrar satın almanın önemli olduğu işlerde.', '3 adımlı "sizi özledik" dizisi.', 'Geri kazanım dizisi yalnız ticari ileti onayı olan müşterilere gönderilir; her iletide ret yolu bulunur.'),
 O('referral', 'Tavsiye programı', 'Müşterinin arkadaşını davet etmesi ve ödül.', 'Ağızdan ağıza yayılan ürünlerde.', 'Davet eden ve edilen kişiye indirim.', 'Tavsiye programında davet edilen kişiye platform yalnız davet eden kişinin isteğiyle ve tek seferlik ileti gönderir; davet edilenin verisi davet dışında kullanılmaz.'),
 O('upsell', 'Ek satış / yükseltme', 'Mevcut müşteriye üst paket ya da tamamlayıcı ürün.', 'Birden çok ürün ya da paket varsa.', 'Temel paket müşterisine profesyonel paket önerisi.', 'Ek satış iletileri mevcut müşteri ilişkisi içinde ve ticari ileti onayına göre gönderilir.'),
 O('review_ask', 'Değerlendirme isteme', 'Satın alma sonrası yorum isteme.', 'Yorumların satışa etkisi büyükse.', 'Teslimattan 7 gün sonra yorum daveti.', 'Değerlendirme davetleri bütün müşterilere eşit gönderilir; yalnız memnun müşteriler seçilmez, yorum karşılığında yanıltıcı teşvik verilmez.'),
]
TELESALES = [
 O('consent_check', 'Aramadan önce İYS ve onay kontrolü', 'Her aramadan önce kişinin telefonla ticari ileti onayı İYS\'den kontrol edilir.', 'Tüketiciye telefonla satışta zorunlu.', 'Arama listesi her sabah İYS ile eşitlenir.', 'Tüketiciye ticari amaçlı arama yalnız İYS\'de telefon onayı bulunan numaralara yapılır; liste her arama gününden önce İYS ile eşitlenir.'),
 O('identity', 'Görüşmenin başında kimlik ve ticari amaç', 'Arayan firma unvanını, adını ve aramanın ticari amacını görüşmenin başında söyler.', 'Her aramada zorunlu.', '"Ben X A.Ş.\'den Ayşe, size yeni paketimizi anlatmak için arıyorum."', 'Her görüşmenin başında firmanın ticaret unvanı, arayanın adı ve aramanın ticari amacı açıkça söylenir (Mesafeli Sözleşmeler Yönetmeliği ve Ticari İletişim Yönetmeliği; madde hukuk biriminin teyidiyle).'),
 O('source', 'Verinin kaynağını söyleme', 'Kişi sorarsa numarasının nereden alındığı söylenir.', 'Her zaman.', '"Numaranızı geçen ay sitemizdeki formdan bıraktınız."', 'İlgili kişi sorduğunda numaranın hangi kanaldan ve hangi onayla alındığı söylenir; aydınlatma metninin adresi verilir.'),
 O('reject_now', 'Ret anında işlenir', '"Bir daha aramayın" diyen kişi görüşme sırasında bastırma listesine alınır.', 'Her zaman.', 'Görüşme sonu kodu "Ret".', 'Arama istemeyen kişi görüşme sırasında ret olarak kaydedilir, ret en geç üç iş günü içinde İYS\'ye bildirilir ve kişi bir daha aranmaz.'),
 O('recording', 'Görüşme kaydı aydınlatması', 'Görüşme kaydediliyorsa başta söylenir.', 'Çağrı kaydı yapılıyorsa.', '"Hizmet kalitesi için görüşmemiz kaydedilmektedir."', 'Görüşme kaydediliyorsa görüşmenin başında bildirilir; kayıtlar saklama süresi sonunda silinir.'),
 O('script_review', 'Görüşme metni hukuk onaylı', 'Satış konuşma metni ve teklif bilgileri hukuk biriminden geçer.', 'Telefonla sözleşme kuruluyorsa.', 'Metinde ön bilgilendirme maddeleri.', 'Telefonla satış konuşma metni ve mesafeli satış ön bilgilendirmesi hukuk birimince onaylanır; telefonla kurulan sözleşmede ön bilgilendirme ve sözleşme metni tüketiciye kalıcı veri saklayıcısıyla gönderilir.'),
 O('no_robocall', 'Otomatik arama yok', 'Otomatik arama makinesi ve kayıtlı ses kullanılmaz.', 'Her zaman önerilir.', 'Bütün aramalar temsilci tarafından yapılır.', 'Tüketici satışında otomatik arama makinesi ve önceden kaydedilmiş sesli ileti kullanılmaz.'),
 O('hours', 'Arama saati politikası', 'Aramaların yapılacağı saatleri şirket politikası belirler.', 'Telefonla satış ekibi varsa.', 'Hafta içi 09.00–20.00.', 'Tüketici aramaları şirketin yazılı arama saati politikasına göre yapılır (ör. hafta içi 09.00–20.00); politika hukuk birimince gözden geçirilir.'),
]
F_B2C = [
 {'id': 'si_b2c_capture', 'label': 'İzin Toplama Noktaları', 'en': 'Consent Capture Points', 'type': 'multiselect', 'agents': [KVKK, MAIL], 'showIf': SI(['b2c']),
  'explanation': 'Tüketicilerin iletişim izni (ticari ileti onayı) verdiği yerleri belirler. Her noktada onay ayrı, önceden işaretlenmemiş ve satın almaya şart koşulmamış olmalıdır.',
  'rule': 'Tüketici iletişim izni şu noktalarda toplanır: {labels}. Onaylar İYS\'ye kaydedilir; onay metni, tarihi ve kanalı saklanır.', 'scenario': 'Tüketici satışı yapılıyorsa.', 'example': 'Site formu, ödeme adımı ve fuar tableti.', 'options': CAPTURE},
 {'id': 'si_b2c_signals', 'label': 'Tüketici Davranış Sinyalleri', 'en': 'Consumer Behaviour Signals', 'type': 'multiselect', 'agents': [MAIL, ROUTE], 'showIf': SI(['b2c']),
  'explanation': 'Tüketicinin satın almaya yaklaştığını gösteren ve satış ekibine ya da otomasyona düşen davranışlar. Yalnız çerez onayı ve ticari ileti onayı olan kişilerde kullanılır.',
  'rule': 'Tüketici davranış sinyalleri: {labels}.', 'scenario': 'Tüketici satışı yapılıyorsa.', 'example': 'Sepeti terk eden ve geri arama isteyen üyeler satış ekibine düşer.', 'options': B2C_SIG},
 {'id': 'si_b2c_scoring', 'label': 'İlgi Puanı', 'en': 'Lead Scoring (Consumer)', 'type': 'select', 'agents': [PROC], 'showIf': SI(['b2c']),
  'explanation': 'Tüketici taleplerinin hangi sırayla ele alınacağını belirleyen puanlama.', 'rule': 'Tüketici ilgi puanı: {label}.', 'scenario': 'Talep sayısı satış ekibinin kapasitesini aşıyorsa.', 'example': 'Form +30, fiyat sayfası +10, 50 puan eşiği.', 'options': SCORE},
 {'id': 'si_b2c_retention', 'label': 'Geri Kazanım, Tavsiye ve Ek Satış', 'en': 'Win-back, Referral & Upsell', 'type': 'multiselect', 'agents': [MAIL], 'showIf': SI(['b2c']),
  'explanation': 'Mevcut ve eski müşterilerden yeniden satış ve tavsiye almak için kullanılacak programlar.', 'rule': 'Tüketici geri kazanım ve tavsiye programları: {labels}.', 'scenario': 'Tekrar satın alma ya da tavsiye önemliyse.', 'example': 'Geri kazanım dizisi ve arkadaşını davet et programı.', 'options': RETAIN},
 {'id': 'si_b2c_phone', 'label': 'Tüketicilere Telefonla Satış Ekibi', 'en': 'Consumer Telesales Team', 'type': 'boolean', 'agents': [TELE], 'showIf': SI(['b2c']),
  'explanation': 'Tüketicilere telefonla satış ya da geri arama yapan bir ekip olup olmadığını belirler; "Evet" ise telefonla satış kuralları açılır.',
  'rule': 'Tüketicilere telefonla satış ekibi: {booltext}.', 'scenario': 'Satış ekibi tüketicileri arıyorsa.', 'example': 'Çağrı merkezi geri arama taleplerini ve izinli listeyi arar.',
  'yes': {'scenario': 'Satış ekibi tüketicileri telefonla arıyorsa.', 'example': 'İç satış ekibi geri arama ve deneme bitişi aramalarını yapar.'},
  'no': {'scenario': 'Tüketicilere telefonla satış yapılmıyorsa.', 'example': 'Tüketici satışı yalnız site ve e-postayla.'}},
 {'id': 'si_telesales', 'label': 'Telefonla Satış Kuralları', 'en': 'Telesales Rules', 'type': 'multiselect', 'agents': [TELE, KVKK], 'showIf': SI(['b2c']) + [{'field': 'si_b2c_phone', 'in': [True]}],
  'explanation': 'Tüketicilere telefonla satışta uygulanacak kurallar. Telefon, çağrı merkezi ve otomatik arama da ticari elektronik ileti kapsamındadır: tacir ya da esnaf olmayan kişiye önceden onay ve İYS kaydı olmadan arama yapılmaz.',
  'rule': 'Telefonla satış kuralları: {labels}.', 'scenario': 'Tüketicilere telefonla satış ekibi varsa.', 'example': 'Arama listesi İYS ile eşitlenir, görüşme başında kimlik ve amaç söylenir, ret anında işlenir.',
  'options': TELESALES, 'recommend': [{'field': 'si_b2c_phone', 'map': {'true': ['consent_check', 'identity', 'source', 'reject_now', 'script_review', 'no_robocall', 'hours']}}]},
]

# ---------- B2G ----------
SEC_B2G = {'id': 'si_b2g', 'name': 'Kamu Satışı ve İhale Takibi', 'en': 'Public Sector Sales & Tenders', 'icon': '⌂',
 'desc': 'Kamu kurumlarına satışta hedeflenen alım usullerini, ihale ve doğrudan temin takip kaynaklarını, yeterlik belgelerini ve kamu görevlileriyle temas kurallarını belirler',
 'guide': {'purpose': 'Kamuya satış ihale ve doğrudan temin süreçleriyle yürür. Bu bölüm hangi alım usullerinin hedefleneceğini, ilanların nereden izleneceğini, yeterlik ve teklif belgelerinin nasıl hazır tutulacağını ve kamu görevlileriyle temasın kurallarını belirler. Eşik tutarları ve süreler her yıl değişebildiği için metne yazılmaz; Kamu İhale Kurumu\'nun güncel tebliğlerinden kontrol edilir.',
           'criteria': ['EKAP\'a firma kaydı ve e-imza hazır mı?', 'Yeterlik belgeleri (iş deneyimi, vergi ve SGK borcu yoktur yazıları, ticaret sicil kaydı, kalite belgeleri) güncel ve tek klasörde mi?', 'Doğrudan temin alımları da izleniyor mu?'],
           'pitfalls': ['İhale süreci devam ederken idare görevlileriyle resmî kanal dışında temas kurmak.', 'Belgelerin süresinin dolduğunu teklif günü fark etmek.'],
           'resources': [R('EKAP — Elektronik Kamu Alımları Platformu', 'https://ekap.kik.gov.tr/', 'İhale ve doğrudan temin ilanları, e-teklif.'),
                         R('Doğrudan Temin Yöntemiyle Yapılacak Alımlara İlişkin Tebliğ (RG 11.07.2023)', 'https://resmigazete.gov.tr/eskiler/2023/07/20230711-10.htm', 'Doğrudan temin alımlarının EKAP\'a kaydı ve e-fiyat teklifi.')]}}
B2G_METHODS = [
 O('open', 'Açık ihale', 'Bütün isteklilerin teklif verebildiği ihale.', 'Kamu satışında temel usul.', 'Belediyenin yazılım bakım ihalesi.', 'Açık ihaleler EKAP\'tan izlenir; ihale dokümanı ve teklif takvimi CRM\'de fırsat olarak açılır.'),
 O('restricted', 'Belli istekliler arasında ihale', 'Ön yeterlikten geçen isteklilerin teklif verdiği ihale.', 'Uzmanlık gerektiren işlerde.', 'Ön yeterlik başvurusu.', 'Belli istekliler arasında ihalede ön yeterlik belgeleri önceden hazır tutulur.'),
 O('negotiated', 'Pazarlık usulü', 'İdarenin isteklilerle görüşerek yaptığı ihale.', 'Kanunda sayılan hâllerde.', 'Acil ihtiyaç ihalesi.', 'Pazarlık usulü ihalelerde görüşmeler yalnız idarenin belirlediği resmî kanaldan yapılır.'),
 O('direct', 'Doğrudan temin', 'İhale yapılmadan, idarenin davet ettiği isteklilerle fiyat görüşülerek yapılan alım (4734 m. 22); EKAP\'a kaydedilir, e-fiyat teklifi EKAP üzerinden verilebilir.', 'Küçük tutarlı ya da tek kaynaklı alımlarda.', 'Okul için eğitim yazılımı alımı.', 'Doğrudan temin alımları EKAP\'tan izlenir; e-fiyat teklifi EKAP üzerinden hazırlanır; güncel tutar sınırları Kamu İhale Kurumu\'ndan kontrol edilir.'),
 O('framework', 'Çerçeve anlaşma', 'Belirli süre için birden çok alımın tek anlaşmayla yapılması.', 'Sürekli alımlarda.', 'Yıllık sarf malzemesi çerçeve anlaşması.', 'Çerçeve anlaşmalar dönemi ve yenileme tarihleriyle takvime yazılır.'),
]
B2G_SOURCES = [
 O('ekap', 'EKAP ihale ve doğrudan temin ilanları', 'Kamu İhale Kurumu\'nun elektronik platformu.', 'Her zaman.', 'Günlük EKAP araması.', 'EKAP ilanları kayıtlı aramalarla günlük kontrol edilir.'),
 O('institutions', 'Hedef kurumların duyuruları', 'Kurumların kendi sitelerindeki satın alma duyuruları.', 'Belirli kurumlar hedefse.', 'Hedef belediyelerin duyuru sayfaları.', 'Hedef kurumların duyuru sayfaları haftalık kontrol edilir.'),
 O('budget', 'Kurum yatırım ve bütçe planları', 'Kurumların yıllık yatırım programı ve stratejik planları.', 'Uzun satış döngüsünde.', 'Stratejik planda dijital dönüşüm hedefi.', 'Kurum stratejik planları ve yatırım programları yılda bir incelenir; ihtiyaç tahmini fırsat listesine yazılır.'),
]
B2G_DOCS = [
 O('ekap_reg', 'EKAP kaydı ve e-imza', 'Firmanın EKAP kaydı ve e-teklif için e-imza.', 'Her zaman.', 'Yetkili kişilerin e-imzası.', 'EKAP firma kaydı ve yetkililerin e-imzaları güncel tutulur.'),
 O('experience', 'İş deneyim belgeleri', 'Benzer işlerin iş deneyim belgeleri.', 'Yeterlik istenen ihalelerde.', 'Belgeler tarih sırasıyla klasörde.', 'İş deneyim belgeleri ve sözleşmeleri tek klasörde ve EKAP\'ta güncel tutulur.'),
 O('tax_sgk', 'Vergi ve SGK borcu yoktur yazıları', 'Teklif ve sözleşme aşamasında istenen yazılar.', 'Her zaman.', 'Aylık güncelleme.', 'Vergi ve SGK borcu yoktur yazıları her ay güncellenir.'),
 O('registry', 'Ticaret sicil ve imza sirküleri', 'Ticaret sicil kaydı, faaliyet belgesi, imza sirküleri.', 'Her zaman.', 'Güncel imza sirküleri.', 'Ticaret sicil, faaliyet belgesi ve imza sirküleri geçerlilik tarihleriyle izlenir.'),
 O('quality', 'Kalite ve yerli malı belgeleri', 'ISO belgeleri, yerli malı belgesi gibi ihalede avantaj ya da şart olan belgeler.', 'İhale şartnamesinde isteniyorsa.', 'ISO 27001 belgesi.', 'Kalite ve yerli malı belgeleri bitiş tarihleriyle Ortak Bilgiler › Sertifikalar ve Belgeler\'de tutulur.'),
]
B2G_ETHICS = [
 O('official_only', 'İhale sürecinde yalnız resmî kanal', 'İhale ilanından sonuçlanmaya kadar idareyle yalnız ihale dokümanındaki resmî kanaldan iletişim.', 'Her zaman.', 'Sorular EKAP üzerinden.', 'İhale süreci boyunca idare görevlileriyle yalnız ihale dokümanındaki resmî kanaldan iletişim kurulur.'),
 O('no_gifts', 'Hediye ve ağırlama yok', 'Kamu görevlilerine hediye, ağırlama ve menfaat sağlanmaz.', 'Her zaman.', 'Fuarda yalnız tanıtım materyali.', 'Kamu görevlilerine hediye, ağırlama ve menfaat sağlanmaz; kamu görevlileri etik kurallarına uyulur (hukuk biriminin teyidiyle).'),
 O('conflict', 'Çıkar çatışması kontrolü', 'Kurumda yakını çalışan personel ve eski kamu görevlisi çalışanlar için kontrol.', 'Kamuya düzenli satış yapılıyorsa.', 'Satış ekibi çıkar çatışması beyanı verir.', 'Kamu satışında çıkar çatışması beyanı alınır; eski kamu görevlilerinin çalışma kısıtlamaları hukuk birimince kontrol edilir.'),
 O('pre_tender', 'İhale öncesi bilgilendirme sınırları', 'İhale öncesi tanıtım genel bilgi düzeyinde kalır; şartname yazımına yönlendirme yapılmaz.', 'Kurumlara tanıtım yapılıyorsa.', 'Genel ürün sunumu.', 'İhale öncesi tanıtımlar genel bilgi düzeyindedir; teknik şartnamenin belirli bir ürüne yönlendirilmesi istenmez.'),
]
F_B2G = [
 {'id': 'si_b2g_methods', 'label': 'Hedeflenen Alım Usulleri', 'en': 'Procurement Methods', 'type': 'multiselect', 'agents': [SDR1, REVOPS], 'showIf': SI(['b2g']),
  'explanation': 'Kamuya satışta hangi alım usullerinin izleneceğini belirler (4734 sayılı Kamu İhale Kanunu).', 'rule': 'Hedeflenen kamu alım usulleri: {labels}.', 'scenario': 'Kamuya satış yapılıyorsa.', 'example': 'Açık ihale ve doğrudan temin.', 'options': B2G_METHODS},
 {'id': 'si_b2g_sources', 'label': 'Kamu Fırsatı Kaynakları', 'en': 'Public Opportunity Sources', 'type': 'multiselect', 'agents': [ROUTE], 'showIf': SI(['b2g']),
  'explanation': 'İhale ve alım fırsatlarının izleneceği kaynaklar.', 'rule': 'Kamu fırsatı kaynakları: {labels}.', 'scenario': 'Kamuya satış yapılıyorsa.', 'example': 'EKAP günlük, hedef kurum duyuruları haftalık.', 'options': B2G_SOURCES},
 {'id': 'si_b2g_docs', 'label': 'Hazır Tutulacak Belgeler', 'en': 'Qualification Documents', 'type': 'multiselect', 'agents': [REVOPS], 'showIf': SI(['b2g']),
  'explanation': 'Teklif ve yeterlik için hazır ve güncel tutulacak belgeler.', 'rule': 'Kamu teklifleri için hazır tutulan belgeler: {labels}.', 'scenario': 'İhalelere katılınacaksa.', 'example': 'EKAP kaydı, iş deneyim belgeleri, vergi ve SGK yazıları.', 'options': B2G_DOCS},
 {'id': 'si_b2g_ethics', 'label': 'Kamu Görevlileriyle Temas Kuralları', 'en': 'Public Official Contact Rules', 'type': 'multiselect', 'agents': [KVKK, REVOPS], 'showIf': SI(['b2g']),
  'explanation': 'Kamu kurumları ve görevlileriyle satış temasında uyulacak kurallar.', 'rule': 'Kamu görevlileriyle temas kuralları: {labels}.', 'scenario': 'Kamuya satış yapılıyorsa.', 'example': 'İhale sürecinde yalnız resmî kanal, hediye yok.', 'options': B2G_ETHICS,
  'recommend': [{'field': 'si_audiences', 'map': {'b2g': ['official_only', 'no_gifts', 'conflict', 'pre_tender']}}]},
]

# ---------- Kanal ----------
SEC_CH = {'id': 'si_channel', 'name': 'Bayi ve İş Ortağı Kanalı', 'en': 'Channel & Partner Sales', 'icon': '⇆',
 'desc': 'Kanal satışında iş ortağı türlerini, iyi bir iş ortağının ölçütlerini ve aday kaydı, kanal çatışması ve fiyat kurallarını belirler',
 'guide': {'purpose': 'Kanal satışında satış istihbaratı iki yönlüdür: doğru iş ortaklarını bulmak ve iş ortaklarıyla doğrudan satış ekibinin aynı müşteriye gitmesini (kanal çatışması) önlemek. Bu bölüm iş ortağı türlerini, seçim ölçütlerini ve aday kaydı, fiyat ve paylaşım kurallarını belirler.',
           'criteria': ['İş ortağının getirdiği adayı kaydettirebileceği (deal registration) ve bu kaydın ne kadar süre korunacağı belli mi?', 'Bayilerin satış fiyatını belirleme serbestisi korunuyor mu?'],
           'pitfalls': ['Bayilere sabit ya da asgari satış fiyatı dayatmak: rekabet hukukunda grup muafiyeti dışında kalır (Dikey Anlaşmalara İlişkin Grup Muafiyeti Tebliği 2002/2; tavsiye ve azami fiyat belirli koşullarla mümkündür).', 'İş ortağının getirdiği müşteriye doğrudan satış ekibiyle ayrıca gitmek.'],
           'resources': [R('Rekabet Kurumu — Dikey Anlaşmalara İlişkin Kılavuz', 'https://www.rekabet.gov.tr/Dosya/dikey-anlasmalara-iliskin-kilavuz-20220623145035448.pdf', 'Yeniden satış fiyatının belirlenmesi, bölge ve müşteri kısıtlamaları.')]}}
PT = [
 O('reseller', 'Bayi', 'Ürünü kendi adına alıp satan firma.', 'Bölgesel satışta.', 'İl bayileri.', 'Bayilerin satış fiyatını belirleme serbestisi korunur; yalnız tavsiye ya da azami fiyat bildirilir.'),
 O('distributor', 'Distribütör', 'Bayilere dağıtım yapan toptan firma.', 'Çok katmanlı dağıtımda.', 'Bölge distribütörü.', 'Distribütör ve bayi rolleri sözleşmede ayrılır; bölge ve müşteri kısıtlamaları hukuk birimince değerlendirilir.'),
 O('integrator', 'Entegratör / çözüm ortağı', 'Ürünü kendi hizmetiyle birlikte kuran ve uyarlayan firma.', 'Kurulum gerektiren ürünlerde.', 'Yazılım kurulum ortağı.', 'Çözüm ortakları sertifika ve eğitim düzeyine göre sınıflandırılır.'),
 O('referral', 'Referans / tavsiye ortağı', 'Müşteri yönlendirip komisyon alan ortak.', 'Danışman ve ajans ağlarında.', 'Ajansın müşterisini yönlendirmesi.', 'Referans ortaklarına komisyon yalnız kayıtlı ve kazanılmış satışlar için ödenir.'),
 O('white_label', 'Beyaz etiket ortağı', 'Ürünü kendi markasıyla satan ortak.', 'Platform ürünlerinde.', 'Ajansın kendi markasıyla sattığı yazılım.', 'Beyaz etiket ortaklarının marka ve veri sorumluluğu sözleşmede belirlenir.'),
]
PFIT = [
 O('customers', 'Hedef müşterilere erişimi', 'Ortağın bizim ICP\'mize uyan müşterileri olması.', 'Her zaman.', 'Ortağın 200 KOBİ müşterisi.', 'İş ortağı adaylarının müşteri tabanı ICP ile karşılaştırılır.'),
 O('capability', 'Teknik / satış yeterliği', 'Ürünü satabilecek ve destekleyebilecek ekip.', 'Kurulum gerektiren ürünlerde.', 'Sertifikalı teknik personel.', 'İş ortaklarının teknik ve satış yeterliği eğitim ve sertifikayla doğrulanır.'),
 O('region', 'Bölge kapsamı', 'Doğrudan satışın ulaşamadığı bölgeler.', 'Bölgesel genişlemede.', 'Doğu Anadolu bayisi.', 'Bölge seçimi doğrudan satış kapsamıyla çakışmayacak biçimde yapılır.'),
 O('no_conflict', 'Rakip ürün satmaması', 'Ortağın doğrudan rakip ürün satmaması ya da bunun yönetilmesi.', 'Rekabetçi pazarlarda.', 'Rakip ürün portföyü kontrolü.', 'Rakip ürün satan ortaklarla münhasırlık beklentisi rekabet hukuku açısından hukuk birimince değerlendirilir.'),
]
PRULES = [
 O('deal_reg', 'Aday kaydı (deal registration)', 'İş ortağı getirdiği müşteriyi kaydettirir, belirli süre korunur.', 'Her kanal programında önerilir.', '90 gün koruma.', 'İş ortakları getirdikleri adayları kayıt ettirir; kayıt belirli süre korunur ve bu sürede doğrudan satış ekibi o müşteriye ayrıca gitmez.'),
 O('rules_of_engagement', 'Doğrudan satışla çakışma kuralları', 'Hangi müşterilerin doğrudan, hangilerinin kanal ile satılacağı.', 'Doğrudan satış ekibi de varsa.', '500+ çalışanlı firmalar doğrudan.', 'Doğrudan ve kanal satışının müşteri ayrımı yazılıdır; çakışmada aday kaydı önceliklidir.'),
 O('no_rpm', 'Satış fiyatı dayatılmaz', 'Bayilerin satış fiyatını belirleme serbestisi.', 'Bayi kanalı varsa zorunlu.', 'Tavsiye fiyat listesi.', 'Bayilere sabit ya da asgari satış fiyatı dayatılmaz; tavsiye ya da azami fiyat baskı ve teşvikle sabit fiyata dönüştürülmez (2002/2 sayılı Tebliğ, hukuk biriminin teyidiyle).'),
 O('lead_sharing', 'Aday paylaşımı', 'Pazarlamanın topladığı adayların ortaklara dağıtımı.', 'Pazarlama aday üretiyorsa.', 'Bölgeye göre otomatik dağıtım.', 'Ortaklarla paylaşılan aday verisi veri işleme sözleşmesine ve kişinin onayına dayanır; ortak veriyi yalnız o satış için kullanır.'),
 O('mdf', 'Ortak pazarlama bütçesi (MDF)', 'Ortakların pazarlama faaliyetlerine destek.', 'Kanal büyütülüyorsa.', 'Çeyrek başına etkinlik desteği.', 'Ortak pazarlama bütçesi başvuru, onay ve harcama belgesiyle yönetilir.'),
 O('portal', 'İş ortağı portalı', 'Ortakların aday kaydı, fiyat listesi ve materyallere eriştiği panel.', 'Çok sayıda ortak varsa.', 'Bayi portalı.', 'İş ortağı portalında her ortak yalnız kendi kayıtlarını görür (Panel & Portal Mimarisi).'),
 O('targets', 'Ortak hedefleri ve performans', 'Ortak başına satış hedefi ve değerlendirme.', 'Her kanal programında.', 'Çeyreklik iş gözden geçirme.', 'İş ortaklarının hedefleri ve performansı çeyrek başına gözden geçirilir.'),
]
F_CH = [
 {'id': 'si_partner_types', 'label': 'İş Ortağı Türleri', 'en': 'Partner Types', 'type': 'multiselect', 'agents': [PARTNER], 'showIf': SI(['channel']),
  'explanation': 'Kanalda yer alacak iş ortağı türleri.', 'rule': 'Kanal iş ortağı türleri: {labels}.', 'scenario': 'Kanal satışı yapılıyorsa.', 'example': 'Bayi ve çözüm ortağı.', 'options': PT},
 {'id': 'si_partner_fit', 'label': 'İş Ortağı Seçim Ölçütleri', 'en': 'Partner Fit Criteria', 'type': 'multiselect', 'agents': [PARTNER, SEG], 'showIf': SI(['channel']),
  'explanation': 'Yeni iş ortağı adaylarının hangi ölçütlerle seçileceği (iş ortağı ICP\'si).', 'rule': 'İş ortağı seçim ölçütleri: {labels}.', 'scenario': 'Yeni iş ortağı aranıyorsa.', 'example': 'Hedef müşterilere erişim ve teknik yeterlik.', 'options': PFIT},
 {'id': 'si_partner_rules', 'label': 'Kanal Kuralları', 'en': 'Channel Rules', 'type': 'multiselect', 'agents': [PARTNER, KVKK], 'showIf': SI(['channel']),
  'explanation': 'Aday kaydı, kanal çatışması, fiyat ve aday paylaşımı kuralları.', 'rule': 'Kanal kuralları: {labels}.', 'scenario': 'Kanal satışı yapılıyorsa.', 'example': 'Aday kaydı 90 gün korunur, fiyat dayatılmaz.', 'options': PRULES,
  'recommend': [{'field': 'si_partner_types', 'map': {'reseller': ['deal_reg', 'rules_of_engagement', 'no_rpm'], 'distributor': ['no_rpm'], 'referral': ['deal_reg']}}]},
]

# ---------- Pazar yeri satıcıları ----------
SEC_MP = {'id': 'si_sellers', 'name': 'Pazar Yeri Satıcı Kazanımı', 'en': 'Marketplace Seller Acquisition', 'icon': '⊞',
 'desc': 'Pazar yerinin satıcı (arz) tarafında aday satıcıların nereden bulunacağını ve kayıttan ilk satışa kadarki adımları belirler',
 'guide': {'purpose': 'Pazar yeri iki taraflıdır: alıcı gelmeden satıcı, satıcı gelmeden alıcı kalmaz. Bu bölüm satıcı adaylarının kaynaklarını ve kayıttan ilk satışa kadar destek adımlarını belirler; satıcı doğrulama ve sözleşme kuralları İş Modülleri › Pazar Yeri Modülü\'ndedir.',
           'criteria': ['Hangi kategorilerde satıcı eksik?', 'Kayıt olan satıcıların ne kadarı ilk ürününü yükleyip ilk satışını yapıyor?'],
           'pitfalls': ['Başka pazar yerlerindeki satıcıların iletişim bilgilerini otomatik toplamak (platform kuralları ve KVKK).', 'Satıcı sayısını artırıp ilk satış desteğini ihmal etmek.'],
           'resources': [KVKK_DUYURU]}}
SSRC = [
 O('other_marketplaces', 'Diğer pazar yerlerindeki mağazalar', 'Başka platformlarda satış yapan firmalar.', 'Kategori boşluklarında.', 'Trendyol\'da güçlü kategori mağazaları.', 'Diğer pazar yerlerindeki mağazalara yalnız mağazanın herkese açık kurumsal iletişim kanalından ulaşılır; otomatik veri toplama yapılmaz.'),
 O('associations', 'Sektör dernekleri ve odalar', 'Üretici ve esnaf dernekleri, ticaret odaları.', 'Yerel üreticiler hedefse.', 'El sanatları derneği ile ortak tanıtım.', 'Dernek ve odalarla iş birliği resmî yazışmayla yapılır.'),
 O('fairs', 'Fuar ve etkinlikler', 'Sektör fuarlarında satıcı adayları.', 'Fuarların önemli olduğu sektörlerde.', 'Fuar standında satıcı kaydı.', 'Fuarda toplanan satıcı adaylarından izin ve aydınlatmayla iletişim bilgisi alınır.'),
 O('inbound', 'Satıcı ol sayfası ve reklam', 'Satıcıların kendilerinin başvurduğu sayfa ve reklamlar.', 'Her zaman önerilir.', '"Satıcımız olun" kampanyası.', 'Satıcı başvuru sayfası aydınlatma metni ve başvuru şartlarını gösterir.'),
 O('referral', 'Satıcıdan satıcıya tavsiye', 'Mevcut satıcıların yeni satıcı getirmesi.', 'Topluluk güçlüyse.', 'Tavsiye eden satıcıya komisyon indirimi.', 'Satıcı tavsiye programında tavsiye edilen satıcıyla ilk temas tavsiye eden aracılığıyla kurulur.'),
]
SFUN = [
 O('signup', 'Kayıt', 'Satıcı başvurusu ve hesap açılışı.', 'Her zaman.', 'Başvuru formu.', 'Satıcı başvurusu Pazar Yeri Modülü\'ndeki doğrulama adımlarıyla yürür.'),
 O('verify', 'Doğrulama', 'Kimlik, vergi ve ödeme hesabı doğrulaması.', 'Her zaman.', 'Belgelerin kontrolü.', 'Doğrulama süresi ölçülür; bekleyen başvurular haftalık takip edilir.'),
 O('first_listing', 'İlk ürün', 'İlk ürünün yüklenmesi; şablon ve destek.', 'Her zaman.', 'İlk ürün yükleme rehberi.', 'Doğrulanan satıcıya ilk ürün yükleme desteği verilir; 7 gün içinde ürün yüklemeyen satıcı aranır.'),
 O('first_sale', 'İlk satış', 'İlk satışa kadar görünürlük desteği.', 'Yeni satıcılarda.', 'Yeni satıcılara vitrin desteği.', 'Yeni satıcılara ilk satışa kadar görünürlük desteği verilir ve ilk satış oranı izlenir.'),
 O('activation_kpi', 'Aktivasyon göstergeleri', 'Kayıt → doğrulama → ilk ürün → ilk satış dönüşüm oranları.', 'Her zaman önerilir.', 'Aylık satıcı hunisi raporu.', 'Satıcı hunisi aylık raporlanır: kayıt, doğrulama, ilk ürün, ilk satış ve ilk 90 günde aktif kalma.'),
]
F_MP = [
 {'id': 'si_seller_sources', 'label': 'Satıcı Adayı Kaynakları', 'en': 'Seller Sources', 'type': 'multiselect', 'agents': [PARTNER], 'showIf': SI(['marketplace']),
  'explanation': 'Pazar yerine yeni satıcı bulunacak kaynaklar.', 'rule': 'Satıcı adayı kaynakları: {labels}.', 'scenario': 'Proje bir pazar yeri ise.', 'example': 'Fuarlar, sektör dernekleri ve satıcı ol sayfası.', 'options': SSRC},
 {'id': 'si_seller_funnel', 'label': 'Satıcı Başlangıç Adımları', 'en': 'Seller Onboarding Funnel', 'type': 'multiselect', 'agents': [PARTNER, PROC], 'showIf': SI(['marketplace']),
  'explanation': 'Yeni satıcının kayıttan ilk satışa kadar geçeceği ve destekleneceği adımlar.', 'rule': 'Satıcı başlangıç adımları: {labels}.', 'scenario': 'Proje bir pazar yeri ise.', 'example': 'Kayıt, doğrulama, ilk ürün, ilk satış ve aylık huni raporu.', 'options': SFUN},
]

# ---------- STK ----------
SEC_NP = {'id': 'si_donors', 'name': 'Bağışçı Geliştirme', 'en': 'Donor Development', 'icon': '✦',
 'desc': 'STK\'larda bağışçı segmentlerini ve bağış toplama ile bağışçı verisine ilişkin kuralları belirler',
 'guide': {'purpose': 'Bir STK için satış istihbaratı bağışçı geliştirmedir: bireysel bağışçılar, düzenli bağışçılar, büyük bağışçılar ve kurum bağışçıları. Yardım toplama faaliyetleri 2860 sayılı Yardım Toplama Kanunu\'na göre izne tabidir; dernek ve vakıf üyeliği KVKK\'da özel nitelikli kişisel veridir (m. 6).',
           'criteria': ['Bağış toplama faaliyeti için gerekli izinler alındı mı (hukuk biriminin teyidiyle)?', 'Bağışçı verisi yalnız bağış ilişkisi için mi kullanılıyor?'],
           'pitfalls': ['Üye listesini başka amaçla pazarlamada kullanmak (özel nitelikli veri).', 'Bağışçılara onaysız ticari ileti göndermek.'],
           'resources': [R('KVKK — Özel nitelikli kişisel verilerin işlenme şartları', 'https://www.kvkk.gov.tr/Icerik/8364/Ozel-Nitelikli-Kisisel-Verilerin-Islenme-Sartlari', 'Dernek, vakıf ve sendika üyeliği özel nitelikli veridir.'),
                         R('Sivil Toplum ile İlişkiler — Bağışçı Rehberi', 'https://siviltoplum.gov.tr/kurumlar/siviltoplum.gov.tr/Mevzuat/Rehberler/Bagisci_Rehber_2021-Son.pdf', 'Bağış ve yardım toplama hakkında rehber.')]}}
DSEG = [
 O('individual', 'Bireysel bağışçılar', 'Tek seferlik bağış yapan kişiler.', 'Her STK\'da.', 'Kampanya bağışçıları.', 'Bireysel bağışçılara teşekkür ve bilgilendirme bağış ilişkisi içinde; kampanya iletileri onaylarına göre gönderilir.'),
 O('recurring', 'Düzenli bağışçılar', 'Aylık düzenli bağış yapanlar.', 'Düzenli bağış programı varsa.', 'Aylık destekçi programı.', 'Düzenli bağışçılara yılda en az bir kez bağışlarının nereye harcandığı raporlanır.'),
 O('major', 'Büyük bağışçılar', 'Yüksek tutarlı bağış yapan kişiler.', 'Büyük bağış hedefi varsa.', 'Kişisel görüşmeyle bağış.', 'Büyük bağışçılarla ilişki bir sorumlu tarafından yürütülür; bağışçının gizlilik tercihi kayda yazılır.'),
 O('corporate', 'Kurum bağışçıları ve sponsorlar', 'Firmalar, kurumsal sosyal sorumluluk bütçeleri.', 'Kurumsal destek hedefleniyorsa.', 'Sponsorluk paketi.', 'Kurum bağışçılarına ulaşırken kurumsal satış kuralları (hedef hesap, karar verici, ilk temasta aydınlatma) uygulanır.'),
 O('foundations', 'Hibe veren kuruluşlar', 'Vakıflar, uluslararası fonlar, kamu hibeleri.', 'Proje tabanlı çalışılıyorsa.', 'AB hibe çağrısı.', 'Hibe çağrıları takvimde izlenir; başvuru şartları kaynağından kontrol edilir.'),
]
DRULES = [
 O('permit', 'Yardım toplama izni', 'Bağış toplama faaliyetleri için gereken izinler.', 'Bağış kampanyası yapılıyorsa.', 'Kampanya öncesi izin kontrolü.', 'Yardım toplama faaliyetleri 2860 sayılı Kanun ve yönetmeliğine göre gerekli izinlerle yürütülür (hukuk biriminin teyidiyle).'),
 O('membership_data', 'Üye verisi özel nitelikli', 'Dernek ve vakıf üyeliği özel nitelikli kişisel veridir.', 'Üyesi olan STK\'larda.', 'Üye listesi pazarlamada kullanılmaz.', 'Üyelik bilgisi özel nitelikli kişisel veridir (KVKK m. 6); yalnız kuruluşun faaliyet alanıyla sınırlı ve üçüncü kişilere açıklanmadan işlenir.'),
 O('consent', 'Bağışçı iletişimi onaylı', 'Bağış dışı iletiler için onay.', 'Her zaman.', 'Bülten için ayrı onay.', 'Bağışçılara bağış bilgilendirmesi dışındaki iletiler (kampanya, bülten) ticari ileti onayına göre gönderilir.'),
 O('transparency', 'Bağış kullanım şeffaflığı', 'Bağışların nereye harcandığının raporlanması.', 'Her zaman önerilir.', 'Yıllık faaliyet raporu.', 'Bağışların kullanımı yılda en az bir kez raporlanır.'),
 O('anonymity', 'Gizlilik tercihi', 'Bağışçının adının açıklanıp açıklanmayacağı.', 'Bağışçılar duyuruluyorsa.', 'İsmi gizli bağışçı.', 'Bağışçının adı yalnız yazılı izniyle açıklanır.'),
]
F_NP = [
 {'id': 'si_donor_segments', 'label': 'Bağışçı Segmentleri', 'en': 'Donor Segments', 'type': 'multiselect', 'agents': [SEG], 'showIf': SI(['nonprofit']),
  'explanation': 'Geliştirilecek bağışçı grupları.', 'rule': 'Bağışçı segmentleri: {labels}.', 'scenario': 'Proje bir STK ise.', 'example': 'Düzenli bağışçılar ve kurum bağışçıları.', 'options': DSEG},
 {'id': 'si_donor_rules', 'label': 'Bağış ve Bağışçı Verisi Kuralları', 'en': 'Donation & Donor Data Rules', 'type': 'multiselect', 'agents': [KVKK], 'showIf': SI(['nonprofit']),
  'explanation': 'Bağış toplama izni, üye verisinin gizliliği ve bağışçı iletişimi kuralları.', 'rule': 'Bağış ve bağışçı verisi kuralları: {labels}.', 'scenario': 'Proje bir STK ise.', 'example': 'İzin, onaylı iletişim ve yıllık şeffaflık raporu.', 'options': DRULES,
  'recommend': [{'field': 'si_audiences', 'map': {'nonprofit': ['permit', 'membership_data', 'consent', 'transparency', 'anonymity']}}]},
]

# ---------- Diziler: adımlar + şablonlar ----------
F_OUT_EXTRA = [
 {'id': 'si_steps', 'label': 'Dizi Adımları', 'en': 'Sequence Steps', 'type': 'records', 'agents': [SDR1, MAIL], 'showIf': SI(OUT), 'after': 'si_personalization',
  'explanation': 'Standart dizinin adımları: kaçıncı gün, hangi kanal, adımın amacı ve kullanılacak şablon. Dizi yapısı kararındaki adım sayısıyla tutarlı tutun.',
  'rule': 'Dizi adımları: {rows}.', 'scenario': 'Soğuk ya da izinli erişim dizisi kurulacaksa.', 'example': '1. gün e-posta — sinyale dayalı tanışma; 3. gün LinkedIn — kişisel notlu bağlantı; 7. gün e-posta — vaka çalışması.',
  'columns': [{'id': 'gun', 'label': 'Gün', 'type': 'number', 'unit': 'gün', 'min': 0, 'max': 120},
              {'id': 'kanal', 'label': 'Kanal', 'type': 'select', 'options': [{'value': 'email', 'label': 'E-posta'}, {'value': 'linkedin', 'label': 'LinkedIn'}, {'value': 'phone', 'label': 'Telefon'}, {'value': 'video', 'label': 'Kişisel video'}, {'value': 'event', 'label': 'Etkinlik daveti'}]},
              {'id': 'amac', 'label': 'Amaç', 'type': 'text', 'placeholder': 'Tanışma, vaka, itiraz, kapanış …'},
              {'id': 'sablon', 'label': 'Şablon', 'type': 'text', 'placeholder': 'Mesaj Şablonları\'ndaki başlık'}],
  'addLabel': 'Adım ekle'},
 {'id': 'si_templates', 'label': 'Mesaj ve İtiraz Şablonları', 'en': 'Message & Objection Templates', 'type': 'records', 'agents': [SDR1, MAIL], 'showIf': SI(OUT), 'after': 'si_steps',
  'explanation': 'Dizilerde ve görüşmelerde kullanılacak ilk mesaj, takip, kapanış şablonları ve sık itirazlara yanıtlar; segment ve role göre.',
  'rule': 'Mesaj ve itiraz şablonları: {rows}. Şablonlarda doğrulanmamış iddia, rakibi kötüleyen ifade ve kişisel veri bulunmaz; yer tutucular dışında kişiye özel bilgi yalnız doğrulanmış sinyalden gelir.',
  'scenario': 'Satış ekibi ortak mesaj kütüphanesi kullanacaksa.', 'example': 'İtiraz | Fiyat yüksek | Tüm roller | "Toplam maliyeti üç kalemde karşılaştıralım …"',
  'columns': [{'id': 'tur', 'label': 'Tür', 'type': 'select', 'options': [{'value': 'first', 'label': 'İlk mesaj'}, {'value': 'follow', 'label': 'Takip'}, {'value': 'breakup', 'label': 'Kapanış'}, {'value': 'objection', 'label': 'İtiraz yanıtı'}, {'value': 'call', 'label': 'Telefon konuşma metni'}]},
              {'id': 'baslik', 'label': 'Başlık / itiraz', 'type': 'text'},
              {'id': 'segment', 'label': 'Segment / rol', 'type': 'text'},
              {'id': 'metin', 'label': 'Metin', 'type': 'text'}],
  'addLabel': 'Şablon ekle', 'layout': 'cards', 'summaryCols': ['tur', 'segment']},
]

# ---------- Oyun kitabı ----------
SEC_PB = {'id': 'si_playbook', 'name': 'Satış Oyun Kitabı ve Claude Talimatları', 'en': 'Sales Playbook & Claude Prompts', 'icon': '▤',
 'desc': 'Satış İstihbaratı kararlarından satış ekibi ve Claude için indirilebilir satış oyun kitabı (Markdown), rakip karşılaştırma kartları, hesap araştırma ve kişiselleştirme talimatları üretir',
 'guide': {'purpose': 'Bu bölüm menüdeki kararları tek bir satış oyun kitabında toplar: kime satılacağı, hangi sinyallerin izleneceği, hangi araç ve kurallarla, hangi dizi ve şablonlarla ulaşılacağı, rakip karşılaştırma kartları ve hedef hesaplar. Ayrıca Claude\'a hedef firmaları araştırtmak ve ilk cümle taslakları ürettirmek için hazır talimatlar verir; Claude\'un araştırma sonucu JSON olarak hedef hesap listesine geri alınabilir.',
           'criteria': ['Oyun kitabı satış ekibinin her yeni üyesine verilecek kadar güncel mi?', 'Claude\'un ürettiği taslaklar gönderilmeden önce bir kişi tarafından okunuyor mu?'],
           'pitfalls': ['Claude\'un araştırma sonuçlarını doğrulamadan kullanmak: kaynak bağlantısı olmayan bilgi kayda alınmaz.', 'Claude\'dan kişilerin kişisel iletişim bilgisini bulmasını istemek.'],
           'resources': [KVKK_DUYURU]}}
PB_PARTS = [
 O('audiences', 'Hedef kitleler ve ICP', 'Kitleler, uygun müşteri ölçütleri, hedef dışı firmalar, satın alma komitesi.', 'Her oyun kitabında.', '"Kime satıyoruz" bölümü.', 'Oyun kitabı hedef kitleleri, ICP ölçütlerini, hedef dışı firmaları ve satın alma komitesini içerir.'),
 O('signals', 'Sinyaller ve öncelik', 'İzlenen sinyaller, kaynaklar, temas süresi, öncelik kuralı.', 'Sinyal izleniyorsa.', '"Ne zaman ulaşıyoruz" bölümü.', 'Oyun kitabı sinyalleri, kaynaklarını, temas süresini ve öncelik kuralını içerir.'),
 O('tools_rules', 'Araçlar ve kişisel veri kuralları', 'Aday bulma araçları, soğuk erişim ve KVKK / ticari ileti kuralları.', 'Her oyun kitabında önerilir.', '"Hangi kurallarla" bölümü.', 'Oyun kitabı aday bulma araçlarını ve kişisel veri / ticari ileti kurallarını içerir.'),
 O('segments', 'Kitleye özel bölümler', 'Tüketici, kamu, kanal, pazar yeri ve bağışçı kuralları.', 'Birden çok kitle varsa.', 'Kamu ihale bölümü.', 'Oyun kitabı seçilen kitlelerin özel bölümlerini içerir.'),
 O('sequences', 'Diziler ve şablonlar', 'Kanallar, dizi yapısı, adımlar, mesaj ve itiraz şablonları.', 'Dizi kullanılıyorsa.', '"Nasıl ulaşıyoruz" bölümü.', 'Oyun kitabı dizi yapısını, adımlarını, mesaj ve itiraz şablonlarını içerir.'),
 O('battlecards', 'Rakip karşılaştırma kartları', 'Rakipler › Rakip Listesi ve Rakip Aksiyonları\'ndan rakip başına kart.', 'Rakip listesi varsa.', 'Rakip başına "farkımız" kartı.', 'Oyun kitabı rakip karşılaştırma kartlarını içerir; kartlarda yalnız doğrulanabilir bilgi bulunur, rakip kötülenmez.'),
 O('accounts', 'Hedef hesaplar', 'Tier 1 ve Tier 2 hesaplar, öncelik ve sahipleri.', 'Hedef hesap listesi varsa.', 'Hesap tablosu.', 'Oyun kitabı hedef hesapları öncelik ve sahipleriyle içerir; kişi bilgileri oyun kitabına yazılmaz.'),
 O('metrics', 'Ölçüm ve hedefler', 'Göstergeler ve aylık toplantı hedefi.', 'Her oyun kitabında önerilir.', '"Nasıl ölçüyoruz" bölümü.', 'Oyun kitabı göstergeleri ve hedefleri içerir.'),
]
F_PB = [{'id': 'si_playbook_parts', 'label': 'Oyun Kitabının Bölümleri', 'en': 'Playbook Sections', 'type': 'multiselect', 'agents': [REVOPS, SDR1],
 'explanation': 'İndirilecek satış oyun kitabına (satis-oyun-kitabi-<marka>.md) hangi bölümlerin gireceğini seçin. Oyun kitabı bu bölümün rehber sayfasından indirilir; Claude için hesap araştırma ve kişiselleştirme talimatları da oradadır.',
 'rule': 'Satış oyun kitabının bölümleri: {labels}. Oyun kitabı satış ekibine ve satışa destek veren Claude oturumuna verilir; kararlar değiştikçe yeniden indirilir.',
 'scenario': 'Satış ekibi ya da Claude için ortak kılavuz isteniyorsa.', 'example': 'Bütün bölümler; yeni satış temsilcisinin ilk gün okuduğu belge.', 'options': PB_PARTS,
 'recommend': [{'field': 'si_audiences', 'map': {v: ['audiences', 'signals', 'tools_rules', 'segments', 'sequences', 'battlecards', 'accounts', 'metrics'] for v in AUD_V}}]}]

ORG_FIELDS = ['si_icp_exclude', 'si_tiers', 'si_accounts']
B2BG_FIELDS = ['si_icp_fit', 'si_committee']
B2B_FIELDS = ['si_signals', 'si_signal_sources', 'si_signal_sla']
ENR_FIELDS = ['si_enrich_mode', 'si_verify', 'si_refresh']
OUT_FIELDS = ['si_channels', 'si_cadence', 'si_personalization', 'si_metrics', 'si_target_meetings']
