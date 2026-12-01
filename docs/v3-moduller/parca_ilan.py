# -*- coding: utf-8 -*-
"""İlan Portalı ve EİDS Doğrulaması (2026-11-29, kullanıcı isteği: "geliştirilen proje bir emlak ilan portalı ise eğer
'EİDS (Elektronik İlan Doğrulama Sistemi)' ile ilgili kararların olduğu maddeler olmalı").
Bölüm biz_listings (İş Modülleri, Pazar Yeri'nden sonra), kapı Ek Modüller'deki var olan "listings" (İlan / Listeleme)
seçeneği, alan öneki il_.

Doğrulanan kaynaklar (2026-11-29):
- Taşınmaz Ticareti Hakkında Yönetmelik (RG 05.06.2018/30442; son değişiklik RG 01.10.2026/33387) m. 12/2: başkalarına ait
  taşınmazların satışına yönelik ilanlara elektronik ortam sağlayanlar — (b) işletme üyeliğinden önce Bakanlık sistemi
  üzerinden yetki belgesi kontrolü, (c) gerçek kişinin ad, soyad, TC / yabancı kimlik no ve telefonu, tüzel kişinin unvanı ve
  telefonu üyelikten ya da ilan yayımlanmadan önce doğrulanır, güncel tutulur ve saklanır, (ç) taşınmazın ilan verene ya da
  eşine / birinci ve ikinci derece kan hısımlarına ait olduğu ya da ilan verenin malikçe yetkilendirildiği ilan yayımlanmadan
  önce doğrulanır, (d) internet tabanlı en az bir kanal + telefonla şikâyet, (e) Bakanlık talebine bilgi iletimi,
  (f) yanıltıcı ilanları önleme; m. 12/3 haklı sebebe dayanmayan fiyat artışı yasağı; m. 14/2-h satış / kiralama /
  vazgeçme / sözleşme bitiminde ilan üç gün içinde kaldırılır, 14/2-i ilanda yetki belgesi no, işletme adı, il / ilçe /
  mahalle / ada / parsel (açık adres hariç), iletişim ve varsa enerji kimlik bilgisi.
- Motorlu Kara Taşıtlarının Ticareti Hakkında Yönetmelik (RG 27.08.2024/32645) m. 22/1: (a) işletme üyeliği ve yenilenmesinden
  önce yetki belgesi kontrolü, (b) kimlik doğrulama, her takvim yılında en az bir kez kontrol, beş yıl saklama, (c) ilan
  verenin tam ad soyadı ya da ad + soyadın baş harfleri, tüzel kişide unvan, (ç) Bakanlığın elektronik sistemleri üzerinden
  yetki doğrulaması, (d) şikâyet kanalı, (e) yanıltıcı ilan önleme; m. 21/1-c satılan taşıtın ilanı gecikmeksizin kaldırılır.
- Ticaret Bakanlığı duyuruları: EİDS kimlik doğrulaması 1 Kasım 2023'ten beri (emlak ve taşıt); emlakta yetki doğrulaması
  15 Eylül 2024'te başladı, 1 Ocak 2025'ten beri zorunlu (satılık ve kiralık); taşıtta 4 Şubat 2025'te başladı, 16 Haziran
  2025'ten beri bütün taşıt ilanlarında zorunlu. Bireysel ilanda ilan formuna taşınmaz numarası girilir, sistem malik / hısımlık
  kontrolünü yapar; işletme yetkisi malikçe e-Devlet "EİDS Taşınmaz İlanı Yetkilendirme İşlemleri" ekranından verilir (en az
  3 ay; iptal / süre uzatma aynı ekrandan; vekâletle yapılamaz; hisseli taşınmazda bir hissedar yeterli; tüzel kişi malikte
  yetkili temsilci). Yetki iptal edilince yayındaki ilan kalkmaz, yeni ilan ve süre bitimindeki yenileme engellenir; yayındaki
  ilanların yenilenmesinde EİDS sorgusu yapılır. "Tapum Yok" (kat irtifakı kurulmamış projeler, TOKİ / Emlak Konut projeleri,
  gecekondu) ve e-Devlet erişimi olmayan yabancı malik işaretli ilanlar doğrulamaya dahil değil, Bakanlıkça izlenir.
  Doğrulanmış ilanda EİDS logosu. EİDS fiyat tutmaz. Yetki ilan dışında tasarruf / tapu işlemi kapsamaz ve yetkilendirme
  sözleşmesinin yerine geçmez.
Doğrulanamayan: platform entegrasyonunun teknik ayrıntısı (kamuya açık teknik belge bulunamadı) — metinlerde "Bakanlıktan
alınır" yazar."""


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


GATE = [{'field': 'modules_extra', 'in': ['listings']}]
# B4 (2026-12-01, Cortex Geliştirme Talimatı): bölüm, Ek Modüller'de İlan / Listeleme YA DA Sektöre Özel Düzenlemeler'de Gayrimenkul
# seçiliyken açılır (showIfAny); diğer kararlar İlan Kategorileri'ne bağlı olduğu için zincirle izler.
ANY = [GATE, [{'field': 'sector_regulations', 'in': ['realestate']}]]
EIDS = [{'field': 'il_categories', 'in': ['realestate', 'vehicle']}]
LISTED = [{'field': 'il_categories', 'in': ['realestate', 'vehicle', 'secondhand', 'services', 'jobs']}]
S = 'biz_listings'
A_SWE = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'
A_INT = 'poz:bilgi-teknolojileri:15.05/entegrasyon-ve-api-yonetimi/kidemli-entegrasyon-muhendisi'
A_REG = 'poz:uyum-risk:06.01/mevzuat-izleme-ve-etki-analizi/kidemli-mevzuat-uyum-uzmani'
A_KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'
A_MOD = 'poz:pazarlama:social_media_marketing/topluluk-buyutme-yoneticisi/moderasyon-uzmani'
A_CX = 'poz:musteri-deneyimi:11.04/cok-kanalli-destek/kidemli-cok-kanalli-destek-uzmani'
A_FRAUD = 'poz:uyum-risk:06.04/suistimal-onleme/suistimal-onleme-uzmani'

GUIDE = {
    'purpose': "Bu bölüm sitenin başkalarının ilanlarına yer veren bir ilan portalı olarak nasıl işleyeceğini belirler: hangi ilan kategorilerinin yayımlanacağı, emlak ve taşıt ilanlarında Ticaret Bakanlığı'nın Elektronik İlan Doğrulama Sistemi (EİDS) ile kimlik ve yetki doğrulaması, doğrulama başarısız olunca ne olacağı, entegrasyon yöntemi, ilanda gösterilmesi zorunlu bilgiler, ilanın yayından kaldırılması ve şikâyet kanalı. Taşınmaz Ticareti Hakkında Yönetmelik m. 12 ve Motorlu Kara Taşıtlarının Ticareti Hakkında Yönetmelik m. 22, başkalarına ait taşınmaz ve taşıtların ilanlarına elektronik ortam sağlayan platformlara üye kimliğini ve ilan verenin yetkisini ilan yayımlanmadan önce doğrulama yükümlülüğü getirir; Bakanlık bu doğrulamaları EİDS ile yaptırır. Emlakta yetki doğrulaması 1 Ocak 2025'ten, taşıtta 16 Haziran 2025'ten beri zorunludur: doğrulanmayan ilan yayımlanamaz. Mevzuat ve Bakanlık uygulaması değişebilir; canlıya çıkmadan önce hukuk biriminin teyidi alınır.",
    'criteria': [
        "Portalda hangi kategorilerde ilan yayımlanacak? Emlak (satılık ve kiralık) ve motorlu taşıt ilanları EİDS doğrulamasına tabidir; ikinci el eşya, hizmet ve iş ilanları değildir.",
        "Üye kimliği (gerçek kişide ad, soyad, TC / yabancı kimlik numarası ve telefon; tüzel kişide unvan ve telefon) üyelikten ya da ilk ilandan önce EİDS üzerinden doğrulanıyor mu, her yıl en az bir kez yeniden kontrol ediliyor mu?",
        "Emlak ilanında ilan formu taşınmaz numarasını istiyor mu? Sistem malik, eş ve birinci / ikinci derece kan hısmı kontrolünü, işletme ilanında ise malikin e-Devlet'ten verdiği yetkiyi ilan yayımlanmadan önce sorgular.",
        "Emlak ofisi ve galeri gibi işletmeler kurumsal üye yapılmadan önce yetki belgesi Bakanlık sisteminden kontrol ediliyor mu; belge numarası ve işletme adı ilanlarda görünüyor mu?",
        "Doğrulama olumsuz ya da EİDS'e ulaşılamazsa ilan yayımlanmıyor, taslakta kalıp yeniden deneniyor mu? Yayın süresi biten ilan yenilenirken doğrulama yeniden yapılıyor mu?",
        "Satılan, kiralanan ya da yetkisi biten ilan zamanında kaldırılıyor mu (emlakta en geç üç gün, taşıtta gecikmeksizin) ve ilanlarla ilgili şikâyetler hem internet tabanlı bir kanaldan hem telefonla alınabiliyor mu?",
    ],
    'pitfalls': [
        "Doğrulamayı yalnız ilan girişinde yapıp ilan yenilemede atlamak: Bakanlık yayındaki ilanların yenilenmesinde EİDS sorgusu yapılmasını bekler; malik yetkiyi iptal ettiyse yenileme engellenmelidir.",
        "\"Tapum yok\" ya da \"e-Devlet erişimi olmayan yabancı malik\" işaretini doğrulamayı atlamanın kolay yolu olarak bırakmak: bu ilanlar Bakanlıkça izlenir, yanıltıcı beyan işletmenin yetki belgesinin iptaline kadar varan yaptırım doğurur; işaret ayrı denetim kuyruğuna düşmeli.",
        "EİDS yetkisini emlak ofisiyle yapılan yetkilendirme sözleşmesinin yerine geçen bir onay gibi sunmak: EİDS yetkisi yalnız ilan verme yetkisidir, tapu işlemi ya da başka tasarruf kapsamaz.",
        "Doğrulanmış kimlik bilgilerini (TC kimlik numarası, telefon) ilan sayfasında, yapısal veride ya da diğer üyelere göstermek: bu bilgiler yalnız doğrulama ve yasal saklama için tutulur (KVKK).",
        "Bireysel ilan verenin adını kural dışı göstermek: taşıt ilanlarında gerçek kişi tam ad soyadı ya da adı ve soyadının baş harfleriyle gösterilir; görünen adın biçimi üyeye seçtirilmeli ama boş bırakılmamalıdır.",
        "Entegrasyonu Bakanlıkla görüşmeden kurgulamak: EİDS'in teknik entegrasyon koşulları kamuya açık değildir; başvuru ve teknik belge Ticaret Bakanlığı'ndan alınmadan geliştirme planı kesinleştirilmemelidir.",
    ],
    'resources': [
        {'title': "Ticaret Bakanlığı — EİDS yetki doğrulama uygulaması hayata geçirildi", 'url': 'https://ticaret.gov.tr/kurumsal-haberler/elektronik-ilan-dogrulama-sistemi-eids-yetki-dogrulama-uygulamasi-hayata-gecirildi', 'note': "Emlak ilanlarında kimlik (1 Kasım 2023) ve yetki doğrulaması (zorunlu 1 Ocak 2025), bireysel ve kurumsal ilan akışı, e-Devlet yetkilendirmesi."},
        {'title': "Ticaret Bakanlığı (Afyonkarahisar İl Müdürlüğü) — EİDS nedir, nasıl kullanılır?", 'url': 'https://afyon.ticaret.gov.tr/haberler/elektronik-ilan-dogrulama-sistemi-eids-nedir-nasil-kullanilir', 'note': "Tapum Yok, yabancı malik, yetki iptali ve süre uzatma, hisseli ve tüzel kişi taşınmazları, ilan yenileme ve EİDS logosu soru-cevapları."},
        {'title': "Ticaret Bakanlığı — Tüm taşıt ilanlarında EİDS yetki doğrulaması (18 Haziran 2025)", 'url': 'https://ticaret.gov.tr/haberler/ticaret-bakanligindan-yeni-ve-zorunlu-uygulama-tum-tasit-ilanlarinda-eids-yetki-dogrulama-uygulamasi-basladi', 'note': "Taşıt ilanlarında yetki doğrulamasının 16 Haziran 2025'ten beri bütün ilanlarda zorunlu olması."},
        {'title': "Ticaret Bakanlığı — Yetkisiz işletme ihbar modülü ve EİDS yetki doğrulaması (4 Şubat 2025)", 'url': 'https://ticaret.gov.tr/haberler/yetkisiz-isletme-ihbar-modulu-ve-eids-yetki-dogrulamasina-iliskin-basin-aciklamasi', 'note': "Taşıt ilanlarında yetki doğrulamasının başlangıcı ve e-Devlet üzerinden galeri yetkilendirmesi."},
        {'title': "Taşınmaz Ticareti Hakkında Yönetmelik (mevzuat.gov.tr)", 'url': 'https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=24645&MevzuatTur=7&MevzuatTertip=5', 'note': "m. 12 ilan platformlarının yükümlülükleri, m. 14/2 ilanda zorunlu bilgiler ve ilanın üç gün içinde kaldırılması."},
        {'title': "Motorlu Kara Taşıtlarının Ticareti Hakkında Yönetmelik (mevzuat.gov.tr)", 'url': 'https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=40940&MevzuatTur=7&MevzuatTertip=5', 'note': "m. 21 işletmelerin ilan yükümlülükleri, m. 22 ilan platformlarının kimlik ve yetki doğrulama, ad gösterimi ve şikâyet yükümlülükleri."},
        {'title': "Ticaret Bakanlığı — Taşınmaz ticareti yetki belgesi sorgulama", 'url': 'https://ttbs.gtb.gov.tr/Home/BelgeSorgula', 'note': "Emlak işletmesinin yetki belgesi numarasının sorgulandığı Bakanlık ekranı."},
        {'title': "6698 sayılı Kişisel Verilerin Korunması Kanunu", 'url': 'https://www.mevzuat.gov.tr/mevzuatmetin/1.5.6698.pdf', 'note': "Doğrulama için işlenen kimlik ve telefon bilgisinin amaçla sınırlı tutulması, aydınlatma ve saklama."},
    ],
}

SECTIONS = [
    {'id': S, 'group': 'İş Modülleri', 'icon': '⌂', 'name': 'İlan Portalı ve EİDS Doğrulaması',
     'en': 'Listings Portal and EİDS Verification',
     'desc': "Başkalarının ilanlarına yer veren ilan portalı: ilan kategorileri, emlak ve taşıt ilanlarında Elektronik İlan Doğrulama Sistemi (EİDS) ile kimlik ve yetki doğrulaması, doğrulama başarısızlığı, entegrasyon, ilanda zorunlu bilgiler, yayından kaldırma ve şikâyet.",
     'guide': GUIDE},
]

FIELDS = [
    # 1 ------------------------------------------------------------------ kategoriler
    {'id': 'il_categories', 'section': S, 'type': 'multiselect', 'label': "İlan Kategorileri", 'en': 'Listing Categories',
     'showIfAny': ANY,
     'explanation': "Portalda hangi tür ilanların yayımlanacağı. Emlak ve motorlu taşıt ilanları Ticaret Bakanlığı'nın EİDS kimlik ve yetki doğrulamasına tabidir; diğer kategoriler değildir.",
     'scenario': "İlan portalının ilk kararı; EİDS, ilan formu ve zorunlu ilan bilgileri kararları buna göre açılır.",
     'example': "Emlak ve taşıt seçilirse ilan formunda emlak için taşınmaz numarası, taşıt için araç bilgileri alanı çıkar; ikinci el eşya ilanında bu adımlar olmaz.",
     'rule': "Portalda şu kategorilerde ilan yayımlanır: {labels}.",
     'agents': [A_SWE, A_REG],
     'recommend': [{'field': 'mk_listing_law', 'map': {'realestate': ['realestate'], 'vehicle': ['vehicle']}}],
     'options': [
         o('realestate', "Emlak (satılık ve kiralık taşınmaz)",
           "Konut, iş yeri, arsa ve diğer taşınmazların satılık ve kiralık ilanları. İlan veren kimliği ve ilan verme yetkisi EİDS ile doğrulanmadan ilan yayımlanamaz.",
           "Emlak ilan portalı ya da emlak kategorisi olan genel ilan sitesi.",
           "Kadıköy'de satılık daire ilanı; ilan formunda taşınmaz numarası istenir, yetki EİDS'ten sorgulanır.",
           "Emlak ilanları Taşınmaz Ticareti Hakkında Yönetmelik m. 12 ve 14'e göre yayımlanır; satılık ve kiralık ilanların ikisi de EİDS kimlik ve yetki doğrulamasına tabidir."),
         o('vehicle', "Motorlu taşıt",
           "Otomobil, motosiklet, ticari araç gibi motorlu kara taşıtlarının ilanları. Taşıt ilanlarında da EİDS kimlik ve yetki doğrulaması zorunludur.",
           "Taşıt ilan sitesi, galeri platformu ya da taşıt kategorisi olan genel ilan sitesi.",
           "2019 model bir otomobil ilanı; ilanı veren aracın sahibi değilse sahibinin e-Devlet'ten yetkilendirdiği yetki belgeli galeri olmalıdır.",
           "Taşıt ilanları Motorlu Kara Taşıtlarının Ticareti Hakkında Yönetmelik m. 21 ve 22'ye göre yayımlanır; EİDS kimlik ve yetki doğrulaması bütün taşıt ilanlarında uygulanır."),
         o('secondhand', "İkinci el eşya",
           "Telefon, mobilya, giyim gibi ikinci el eşya ilanları. EİDS kapsamında değildir; kimlik doğrulaması ve yasaklı ürün denetimi portalın kendi kurallarıyla yapılır.",
           "Genel ilan siteleri ve ikinci el platformları.",
           "İkinci el bisiklet ilanı fotoğraf, durum ve fiyatla yayımlanır; yasaklı ürün listesine göre denetlenir.",
           "İkinci el eşya ilanları portalın ilan kurallarına ve yasaklı ürün listesine göre denetlenir; ilan durum bilgisi (sıfır, az kullanılmış, kullanılmış) zorunludur."),
         o('services', "Hizmet",
           "Usta, nakliye, ders, temizlik gibi hizmet ilanları. EİDS kapsamında değildir.",
           "Hizmet verenlerin ilan açtığı platformlar.",
           "Nakliye firması bölge, araç tipi ve fiyat aralığıyla hizmet ilanı açar.",
           "Hizmet ilanlarında hizmet verenin hizmet bölgesi ve iletişim yöntemi zorunludur; mesleki belge gerektiren hizmetlerde belge kontrolü portal kuralıyla yapılır."),
         o('jobs', "İş ilanı",
           "İşverenlerin açık pozisyon ilanları. EİDS kapsamında değildir; ayrımcı ölçüt içeren ilan yayımlanmaz.",
           "İş ilanı kategorisi olan genel ilan siteleri.",
           "Bir kafe garson ilanı açar; ilan formunda yaş ya da cinsiyet koşulu alanı bulunmaz.",
           "İş ilanlarında işveren doğrulanır; ilan metni ayrımcı ölçüt (cinsiyet, yaş, medeni durum vb.) içeremez, ilan dolunca kaldırılır (hukuk biriminin teyidiyle)."),
     ]},
    # 2 ------------------------------------------------------------------ EİDS doğrulamaları
    {'id': 'il_eids', 'section': S, 'type': 'multiselect', 'label': "EİDS Kimlik ve Yetki Doğrulaması", 'en': 'EİDS Identity and Authority Verification',
     'showIf': EIDS,
     'explanation': "Ticaret Bakanlığı'nın Elektronik İlan Doğrulama Sistemi (EİDS) ile hangi doğrulamaların ne zaman yapılacağı. Emlak ve taşıt ilanlarında üye kimliği ve ilan verme yetkisi ilan yayımlanmadan önce doğrulanmak zorundadır; işletme üyeliğinde yetki belgesi kontrol edilir.",
     'scenario': "Emlak ya da taşıt ilanı yayımlayan her portal; bu doğrulamalar olmadan ilan yayımlanamaz.",
     'example': "Bireysel kullanıcı ilan formuna taşınmaz numarasını girer; EİDS malik olduğunu doğrular, ilan yayına geçer ve ilanda EİDS logosu görünür. Emlak ofisi aynı taşınmaz için ilan girmek isterse malikin e-Devlet'ten verdiği yetki sorgulanır.",
     'rule': "Emlak ve taşıt ilanlarında EİDS ile şu doğrulamalar yapılır: {labels}. Doğrulanmayan ilan yayımlanmaz.",
     'agents': [A_INT, A_SWE, A_REG],
     'recommend': [{'field': 'il_categories', 'map': {k: ['identity', 'authority', 'license', 'renewal', 'log'] for k in ['realestate', 'vehicle']}}],
     'options': [
         o('identity', "Üye kimlik doğrulaması (zorunlu)",
           "Gerçek kişide ad, soyad, TC ya da yabancı kimlik numarası ve telefon; tüzel kişide unvan ve telefon, üyelikten ya da ilk ilandan önce EİDS üzerinden doğrulanır.",
           "Emlak ya da taşıt ilanı veren bütün üyeler (zorunlu).",
           "Üye ilk ilanını vermeden önce kimlik bilgilerini girer; doğrulanana kadar \"İlan ver\" düğmesi kapalıdır.",
           "Üyenin kimlik ve telefon bilgisi üyelikten ya da ilan yayımlanmadan önce EİDS üzerinden doğrulanır; her takvim yılında en az bir kez yeniden kontrol edilir ve güncellenir, doğrulanmış bilgiler en az beş yıl saklanır (taşıtta yönetmelik süresi; emlakta saklama süresi hukuk birimiyle belirlenir)."),
         o('authority', "İlan verme yetkisi doğrulaması (zorunlu)",
           "İlan yayımlanmadan önce ilan verenin malik, malikin eşi ya da birinci / ikinci derece kan hısmı olduğu ya da malikin e-Devlet'ten yetkilendirdiği yetki belgeli işletme olduğu EİDS'ten sorgulanır.",
           "Emlak ve taşıt ilanlarının hepsi (emlakta 1 Ocak 2025'ten, taşıtta 16 Haziran 2025'ten beri zorunlu).",
           "Emlak ofisi ilan girişinde taşınmaz numarasını yazar; malik ofisi e-Devlet'ten yetkilendirmediyse ilan yayımlanamaz ve ofise malikten yetki istemesi söylenir.",
           "Emlak ilan formunda taşınmaz numarası, taşıt ilan formunda taşıtın kimlik bilgileri zorunludur; ilan yayımlanmadan önce EİDS'ten malik / hısımlık ya da işletme yetkisi sorgulanır, sonuç ve sorgu zamanı ilan kaydına yazılır."),
         o('license', "İşletme üyeliğinde yetki belgesi kontrolü (zorunlu)",
           "Emlak ofisi ya da galeri kurumsal üye yapılmadan (ve üyeliği yenilenmeden) önce yetki belgesi Bakanlık sisteminden kontrol edilir; belgesi olmayan işletme kurumsal üye yapılmaz.",
           "Kurumsal (işletme) üyeliği olan emlak ve taşıt portalları.",
           "Galeri kurumsal hesap açarken yetki belgesi numarasını girer; Bakanlık kaydı doğrulanınca mağaza açılır.",
           "Kurumsal üyelikten ve üyelik yenilemesinden önce yetki belgesi Bakanlık sisteminden kontrol edilir; belgesi olmayan ya da belgesi iptal edilen işletme kurumsal üye yapılmaz, ilan giremez; belge numarası ve işletme adı işletmenin ilanlarında gösterilir."),
         o('renewal', "İlan yenilemede yeniden doğrulama",
           "Yayın süresi biten ilan yenilenirken EİDS sorgusu yeniden yapılır; malik yetkiyi iptal ettiyse ya da yetki süresi bittiyse ilan yenilenemez (yayındaki ilan iptalle kendiliğinden kalkmaz).",
           "Yayın süresi olan ve yenilenebilen bütün emlak ve taşıt ilanları.",
           "30 günlük ilan süresi bitince \"Yenile\" düğmesine basılır; yetki iptal edilmişse \"Malik yetkiyi iptal etti\" mesajı çıkar.",
           "Yayın süresi biten ilan yenilenmeden önce EİDS yetki sorgusu yeniden yapılır; olumsuz sonuçta ilan yenilenmez ve ilan verene nedeni bildirilir."),
         o('exceptions', "\"Tapum yok\" ve yabancı malik işaretleri",
           "Tapusu olmayan taşınmazlar (kat irtifakı kurulmamış projeler, TOKİ ve Emlak Konut projeleri, gecekondu) ve e-Devlet erişimi olmayan yabancı malike ait taşınmazlar için Bakanlığın tanımladığı işaretlerle ilan verilir; bu ilanlar yetki doğrulamasına girmez ama Bakanlıkça izlenir.",
           "Proje satışı yapan ya da yabancı maliklerle çalışan emlak işletmeleri olan portallar.",
           "İlan formunda \"Tapum yok\" işaretlenince taşınmaz numarası alanı kapanır, beyan onay kutusu çıkar ve ilan denetim kuyruğuna düşer.",
           "\"Tapum yok\" ve \"e-Devlet erişimi olmayan yabancı malik\" işaretleri ilan formunda ayrı seçenek olarak sunulur; işaretlenen ilan için ilan veren beyanı ve gerekçesi kaydedilir, ilan moderasyon denetim kuyruğuna düşer, işaretin kötüye kullanımı izlenir."),
         o('badge', "EİDS doğrulandı logosu",
           "Yetki doğrulaması yapılmış ilanda Bakanlığın EİDS logosu gösterilir; kullanıcı ilanın doğrulandığını buradan anlar.",
           "Güvenilirliği öne çıkarmak isteyen bütün emlak ve taşıt portalları.",
           "İlan başlığının yanında EİDS logosu ve \"Bu ilan EİDS ile doğrulandı\" ipucu görünür.",
           "Yetki doğrulaması olumlu olan ilanda EİDS logosu Bakanlığın verdiği biçimde gösterilir; doğrulamaya girmeyen (tapum yok, yabancı malik) ilanlarda logo gösterilmez."),
         o('help', "Taşınmaz numarası ve e-Devlet yetkilendirme yardımı",
           "İlan formunda taşınmaz numarasının e-Devlet \"Tapu Bilgileri Sorgulama\" hizmetinden ya da yeni tip tapu senedinden nasıl bulunacağı; malikin emlak ofisini e-Devlet \"EİDS Taşınmaz İlanı Yetkilendirme İşlemleri\" ekranından nasıl yetkilendireceği anlatılır.",
           "Bireysel kullanıcı ve emlak ofisi ilanı olan bütün emlak portalları.",
           "Taşınmaz numarası alanının yanında \"Nereden bulurum?\" bağlantısı; emlak ofisinin panelinde malike gönderilecek yetkilendirme adımları metni.",
           "İlan formunda ve işletme panelinde taşınmaz numarası ve e-Devlet yetkilendirme adımları anlatılır: yetki en az üç ay verilir, e-Devlet'ten iptal edilir ya da uzatılır, vekâletle verilemez, hisseli taşınmazda bir hissedarın yetkisi yeterlidir, tüzel kişi malikte yetkili temsilci verir."),
         o('log', "Doğrulama kayıtları ve Bakanlığa bilgi",
           "Her EİDS sorgusunun zamanı, sonucu ve ilgili ilan / üye kaydı tutulur; Bakanlık talep ettiğinde ilan, şikâyet ve üyelik bilgileri iletilir.",
           "Bütün emlak ve taşıt portalları; denetimde doğrulamanın yapıldığını göstermek için.",
           "Yönetim panelinde ilan kaydında \"EİDS: olumlu · 12.03.2026 14:05\" satırı görünür.",
           "Her EİDS sorgusunun zamanı, sonucu ve ilan / üye kimliği değiştirilemez kayıt olarak tutulur; Bakanlığın talebine uygun biçimde ilan, şikâyet ve üyelik bilgileri iletilebilecek dışa aktarım hazırlanır; kayıtlarda yalnız doğrulama için gereken kişisel veri tutulur."),
     ]},
    # 3 ------------------------------------------------------------------ başarısızlık
    {'id': 'il_eids_fail', 'section': S, 'type': 'select', 'label': "EİDS Doğrulaması Olumsuz ya da Erişilemezse", 'en': 'When EİDS Verification Fails',
     'showIf': EIDS,
     'explanation': "Doğrulama olumsuz döndüğünde ya da EİDS'e geçici olarak ulaşılamadığında ilanın ne olacağı. Doğrulanmamış emlak ve taşıt ilanı hiçbir durumda yayımlanamaz.",
     'scenario': "Her EİDS entegrasyonunda; servis kesintisinde ilanların kaybolmaması ve kural dışı yayın olmaması için.",
     'example': "EİDS yanıt vermeyince ilan \"Doğrulama bekleniyor\" durumunda taslakta kalır, sistem birkaç dakikada bir yeniden dener, sonuç olumluysa ilan yayına geçer ve ilan verene bildirim gider.",
     'rule': "EİDS doğrulaması olumsuz ya da erişilemezse: {label}. Doğrulanmamış emlak ve taşıt ilanı hiçbir durumda yayımlanmaz.",
     'agents': [A_INT, A_SWE],
     'options': [
         o('draft_retry', "Taslakta beklet, yeniden dene (önerilen)",
           "Olumsuz sonuçta ilan taslakta kalır ve ilan verene nedeni ile yapılacak işlem söylenir; EİDS'e ulaşılamazsa ilan \"Doğrulama bekleniyor\" durumunda kuyruğa alınır ve otomatik yeniden denenir.",
           "Çoğu portal; kullanıcının girdiği ilan kaybolmaz, kural dışı yayın da olmaz.",
           "İlan veren \"Malikten yetki alınmadı\" mesajını görür; yetki gelince \"Tekrar doğrula\" ile ilanı yayına alır.",
           "Olumsuz sonuçta ilan taslakta kalır ve ilan verene nedeni ile çözüm adımı gösterilir; EİDS'e ulaşılamazsa ilan doğrulama kuyruğuna alınır, artan aralıklarla yeniden denenir, sonuç gelince ilan verene bildirim gider; bekleme süresi aşılırsa ilan verene ve operasyon ekibine uyarı düşer."),
         o('block', "Yalnız engelle",
           "Doğrulama olumsuz ya da erişilemezse ilan kaydedilmez; ilan veren daha sonra yeniden dener.",
           "Az sayıda ilan alan ve kuyruk altyapısı kurmak istemeyen küçük portallar.",
           "\"Doğrulama şu anda yapılamıyor, lütfen daha sonra tekrar deneyin\" mesajı çıkar, form verisi tarayıcıda saklanır.",
           "Doğrulama olumsuz ya da erişilemezse ilan kaydedilmez; ilan verene nedeni gösterilir, formdaki bilgiler kaybolmasın diye taslak tarayıcıda tutulur."),
         o('manual_queue', "Taslak + moderasyon kuyruğu",
           "Olumsuz sonuç ve istisna işaretli ilanlar moderasyon kuyruğuna düşer; moderatör ilan vereni yönlendirir. Moderatör doğrulamayı atlayıp ilanı yayımlayamaz.",
           "Çok sayıda kurumsal üyesi olan ve destek ekibiyle çalışan portallar.",
           "Moderatör kuyruğunda \"Yetki yok · 3. deneme\" satırı; moderatör emlak ofisine malikten yetki alma adımlarını gönderir.",
           "Olumsuz sonuçlu ve istisna işaretli ilanlar moderasyon kuyruğuna düşer; moderatör ilan vereni yönlendirir ve kayıt tutar, ancak doğrulanmamış emlak / taşıt ilanını yayımlama yetkisi yoktur; EİDS erişilemezse ilan kuyrukta otomatik yeniden denenir."),
     ]},
    # 4 ------------------------------------------------------------------ entegrasyon
    {'id': 'il_eids_method', 'section': S, 'type': 'select', 'label': "EİDS Entegrasyon Yöntemi", 'en': 'EİDS Integration Method',
     'showIf': EIDS,
     'explanation': "Portalın EİDS'e nasıl bağlanacağı. Bakanlık doğrulamaları ilan platformlarının EİDS'e entegrasyonu ile yaptırır; entegrasyonun teknik koşulları kamuya açık değildir, başvuru ve teknik belge Ticaret Bakanlığı'ndan alınır.",
     'scenario': "Geliştirme planı yapılmadan önce; entegrasyon başvurusu ve test süreci takvimi belirler.",
     'example': "Portal Bakanlığa başvurur, test ortamı erişimi ve teknik belge alır; doğrulama servisi portalın sunucusunda ayrı bir modül olarak yazılır ve canlıya çıkmadan önce test edilir.",
     'rule': "EİDS entegrasyon yöntemi: {label}.",
     'agents': [A_INT, A_REG],
     'options': [
         o('direct', "Portalın kendi entegrasyonu (önerilen)",
           "Portal Ticaret Bakanlığı'na başvurarak EİDS entegrasyonunu kendi sunucusunda kurar.",
           "Kendi yazılımıyla çalışan ilan portalları.",
           "Doğrulama servisi ilan servisinden ayrı bir modüldür; sorgular sunucu tarafında yapılır, tarayıcı EİDS'e doğrudan bağlanmaz.",
           "EİDS entegrasyon başvurusu ve teknik belgesi Ticaret Bakanlığı'ndan alınır; doğrulama sunucu tarafında ayrı bir servis olarak yazılır, erişim bilgileri gizli değer olarak saklanır, istekler zaman aşımı ve yeniden deneme ile yapılır, test ortamında doğrulanmadan canlıya çıkılmaz."),
         o('vendor', "Hazır ilan yazılımı ya da hizmet sağlayıcının entegrasyonu",
           "Portal, EİDS entegrasyonu olan hazır bir ilan yazılımı ya da hizmet sağlayıcı kullanır.",
           "Hazır ilan platformu yazılımıyla kurulan portallar.",
           "Hizmet sağlayıcının panelinde EİDS ayarları ve doğrulama raporu bulunur.",
           "Kullanılacak yazılımın EİDS entegrasyonunun güncel ve Bakanlıkça kabul edilmiş olduğu sözleşme öncesi yazılı olarak teyit edilir; doğrulama kayıtlarının portala aktarılması ve kişisel verinin işlenmesi veri işleyen sözleşmesiyle düzenlenir."),
         o('legal_check', "Önce hukuki değerlendirme (portalın kapsamı belirsiz)",
           "Portalın başkalarına ait taşınmaz / taşıt ilanlarına ortam sağlayıp sağlamadığı belirsizse (ör. yalnız kendi portföyünü yayımlayan emlak ofisi sitesi) yükümlülüğün kapsamı önce hukuk birimiyle netleştirilir.",
           "Tek bir emlak ofisinin ya da galerinin kendi ilanlarını yayımladığı siteler.",
           "Emlak ofisinin sitesinde yalnız ofisin yetkilendirildiği taşınmazlar listelenir; hukuk birimi EİDS gerekliliğini değerlendirir.",
           "Portalın Taşınmaz Ticareti Yönetmeliği m. 12/2 ve Motorlu Kara Taşıtlarının Ticareti Yönetmeliği m. 22 kapsamında \"ilan platformu\" sayılıp sayılmadığı hukuk birimiyle değerlendirilir; karar yazılı alınana kadar ilan yayımlama özelliği EİDS'e hazır tasarlanır."),
     ]},
    # 5 ------------------------------------------------------------------ ilan bilgileri ve yayın kuralları
    {'id': 'il_rules', 'section': S, 'type': 'multiselect', 'label': "Emlak ve Taşıt İlanında Zorunlu Bilgiler ve Yayın Kuralları", 'en': 'Mandatory Listing Information and Publishing Rules',
     'showIf': EIDS,
     'explanation': "İlanda gösterilmesi zorunlu bilgiler, ilan verenin adının nasıl gösterileceği, ilanın ne zaman kaldırılacağı, fiyat artışı kuralı ve şikâyet kanalı.",
     'scenario': "Emlak ve taşıt ilanı yayımlayan bütün portallar.",
     'example': "Emlak ofisinin ilanında yetki belgesi numarası, ofis adı, il / ilçe / mahalle, ada / parsel ve enerji sınıfı görünür; taşınmaz satılınca ofis ilanı \"Satıldı\" olarak işaretler ve ilan üç gün içinde kalkar.",
     'rule': "Emlak ve taşıt ilanlarında şu kurallar uygulanır: {labels}.",
     'agents': [A_SWE, A_REG, A_MOD],
     'recommend': [{'field': 'il_categories', 'map': {'realestate': ['business_info', 'location_info', 'removal', 'price_history', 'complaints', 'misleading'], 'vehicle': ['business_info', 'name_display', 'removal', 'complaints', 'misleading']}}],
     'options': [
         o('business_info', "İşletme ilanında yetki belgesi ve işletme bilgisi",
           "Emlak ofisi ve galeri ilanlarında yetki belgesi numarası, belgedeki işletme adı / unvanı ve iletişim bilgisi kolay okunur biçimde gösterilir.",
           "Kurumsal üyesi olan bütün emlak ve taşıt portalları.",
           "İlanın satıcı kutusunda \"Yetki belgesi no: 3400000 · Örnek Emlak\" yazar.",
           "İşletme ilanlarında yetki belgesi numarası, belgedeki işletme adı ya da unvanı ve iletişim bilgisi ilan formunda zorunlu alandır ve ilanda kolay okunur biçimde gösterilir."),
         o('location_info', "Emlakta konum ve taşınmaz bilgileri",
           "Emlak ilanında açık adres yerine il, ilçe, mahalle, ada ve parsel bilgisi ile varsa enerji kimlik bilgisi gösterilir.",
           "Emlak ilan portalları.",
           "İlan detayında \"İstanbul / Kadıköy / Moda Mah. · Ada 123 Parsel 45 · Enerji sınıfı C\" satırı görünür.",
           "Emlak ilan formunda il, ilçe, mahalle, ada ve parsel bilgisi ile varsa enerji kimlik bilgisi alanları bulunur; açık adres ilanda gösterilmez."),
         o('name_display', "İlan verenin adının gösterimi",
           "Gerçek kişi ilan veren tam ad soyadıyla ya da adı ve soyadının baş harfleriyle (ve varsa tescilli işletme adıyla), tüzel kişi tescilli unvanıyla gösterilir.",
           "Taşıt ilanlarında zorunlu; emlak ilanlarında da aynı biçim önerilir.",
           "Bireysel ilanda \"Ahmet Y.\", galeri ilanında \"Örnek Otomotiv Ltd. Şti.\" yazar.",
           "İlan veren gerçek kişi tam ad soyadı ya da tam adı ve soyadının baş harfleriyle (varsa tescilli işletme adıyla), tüzel kişi tescilli unvanı ve varsa işletme adıyla gösterilir; gösterim biçimini üye seçer, boş bırakılamaz."),
         o('removal', "Satış, kiralama ya da yetki bitiminde ilanı kaldırma",
           "Taşınmaz satılınca / kiralanınca, satıştan vazgeçilince ya da yetki bitince ilan emlakta en geç üç gün içinde, taşıtta gecikmeksizin yayından kalkar.",
           "Bütün emlak ve taşıt portalları.",
           "Galeri aracı \"Satıldı\" işaretler; ilan aynı gün yayından kalkar. Emlak ofisinin EİDS yetki süresi bitince ilan yenilenemez.",
           "İlan verene \"Satıldı / Kiralandı / Yayından kaldır\" işlemi sunulur; işletme ilanlarında yetkilendirme süresi izlenir ve süre bitince ilan yenilenmez; emlak ilanı en geç üç gün, taşıt ilanı gecikmeksizin yayından kalkar."),
         o('price_history', "Fiyat değişikliği kaydı ve haklı sebepsiz artış denetimi",
           "Emlak ilanlarında genel ekonomik verilerle uyumlu olmayan ve haklı sebebe dayanmayan fiyat artışı yapılamaz; portal fiyat değişikliklerini kaydeder ve olağan dışı artışları denetime düşürür.",
           "Emlak ilan portalları.",
           "Bir ilanın fiyatı bir hafta içinde %40 artırılınca ilan moderasyon kuyruğuna düşer, ilan verenden gerekçe istenir.",
           "Emlak ilanlarında fiyat değişiklikleri tarih ve tutarla kaydedilir; eşiği hukuk birimiyle belirlenen olağan dışı artışlar moderasyon kuyruğuna düşer ve gerekçe istenir (Taşınmaz Ticareti Yönetmeliği m. 12/3)."),
         o('complaints', "Şikâyet kanalı: internet + telefon",
           "İlanlarla ilgili talep ve şikâyetler en az bir internet tabanlı kanal ve telefonla alınır ve sonuçlandırılır.",
           "Bütün emlak ve taşıt portalları (zorunlu).",
           "Her ilanda \"İlanı şikâyet et\" düğmesi ve müşteri hizmetleri telefonu bulunur; şikâyet numarası verilir.",
           "Her ilanda şikâyet düğmesi ve müşteri hizmetleri telefonu bulunur; şikâyetler kayıt numarasıyla izlenir, sonuçlandırılır ve şikâyet edene bildirilir; yanıltıcı ilan tespitinde ilan kaldırılır."),
         o('misleading', "Yanıltıcı ve sahte ilan önleme",
           "Aynı taşınmaz / taşıt için mükerrer ilan, gerçeğe aykırı fotoğraf ya da fiyat ve yetkisiz ilan girişimleri tespit edilip engellenir.",
           "Bütün emlak ve taşıt portalları.",
           "Aynı taşınmaz numarasıyla ikinci bir ilan girilmeye çalışılınca uyarı çıkar; çok sayıda olumsuz doğrulama deneyen hesap incelemeye alınır.",
           "Aynı taşınmaz / taşıt için mükerrer ilan, çok sayıda olumsuz doğrulama denemesi ve şüpheli hesaplar otomatik olarak işaretlenip incelemeye alınır; yanıltıcı ilan kaldırılır ve kayıt tutulur."),
     ]},
    # 6 ------------------------------------------------------------------ kişisel veri
    {'id': 'il_privacy', 'section': S, 'type': 'multiselect', 'label': "Doğrulama Verisinin Korunması", 'en': 'Verification Data Protection',
     'showIf': EIDS,
     'explanation': "EİDS doğrulaması için işlenen TC kimlik numarası, telefon ve taşınmaz / taşıt bilgisinin nasıl korunacağı.",
     'scenario': "Kimlik doğrulaması yapan bütün portallar (KVKK).",
     'example': "TC kimlik numarası yalnız doğrulama servisinde şifreli tutulur; ilan sayfasında, yapısal veride ve diğer üyelerin gördüğü hiçbir yerde görünmez.",
     'rule': "EİDS doğrulama verisi şöyle korunur: {labels}.",
     'agents': [A_KVKK, A_SWE],
     'recommend': [{'field': 'il_categories', 'map': {k: ['minimize', 'encrypt', 'notice', 'retention'] for k in ['realestate', 'vehicle']}}],
     'options': [
         o('minimize', "Yalnız doğrulama ve yasal saklama için",
           "Kimlik ve telefon bilgisi yalnız doğrulama ve yasal saklama amacıyla işlenir; ilan sayfasında, yapısal veride ve diğer üyelere gösterilmez.",
           "Bütün portallar.",
           "İlanda yalnız \"Ahmet Y.\" görünür; TC kimlik numarası hiçbir ekranda gösterilmez.",
           "TC / yabancı kimlik numarası ve doğrulanmış telefon yalnız doğrulama ve yasal saklama için işlenir; ilan sayfasında, yapısal veride, arama sonuçlarında ve diğer üyelere gösterilmez, analitik ve pazarlama amacıyla kullanılmaz."),
         o('encrypt', "Kimlik numarası şifreli saklanır",
           "Kimlik numarası veritabanında uygulama düzeyinde şifrelenir; panelde maskeli görünür.",
           "Bütün portallar.",
           "Yönetim panelinde kimlik numarası \"123******01\" olarak görünür, açmak gerekçeli işlem ister.",
           "Kimlik numarası veritabanında uygulama düzeyinde şifrelenir (anahtar veriden ayrı ortamda); panelde maskeli gösterilir, açılması gerekçe ve kayıt ister."),
         o('notice', "Aydınlatma metni",
           "Üyelik ve ilan formunda kimlik doğrulamasının yasal dayanağı, Bakanlık sistemine aktarım ve saklama süresi anlatılır.",
           "Bütün portallar.",
           "Kimlik bilgisi alanının yanında \"Bu bilgi Ticaret Bakanlığı EİDS ile doğrulanır\" notu ve aydınlatma metni bağlantısı bulunur.",
           "Üyelik ve ilan formunda doğrulamanın yasal dayanağı (yönetmelik yükümlülüğü), Bakanlık sistemiyle paylaşım ve saklama süresi aydınlatma metninde anlatılır."),
         o('retention', "Saklama ve imha",
           "Doğrulanmış bilgiler yasal süre boyunca saklanır, süre dolunca imha edilir.",
           "Bütün portallar.",
           "Üyelik kapandıktan sonra doğrulama kaydı yasal süre boyunca erişimi kısıtlı arşivde durur, süre dolunca silinir.",
           "Doğrulanmış kimlik bilgileri ve doğrulama kayıtları yasal süre boyunca (taşıtta beş yıl; emlakta süre hukuk birimiyle belirlenir) erişimi kısıtlı tutulur, süre dolunca saklama-imha politikasına göre imha edilir."),
     ]},

    # ---- B13 (2026-12-01): EİDS kapsamı, istisna türleri ve ilan kaldırma politikası (tek kaynak) ----
    {'id': 'eids_scope', 'section': S, 'type': 'multiselect', 'label': "EİDS Doğrulamasının Kapsamı", 'en': 'EİDS Scope',
     'showIf': [{'field': 'il_categories', 'in': ['realestate']}],
     'explanation': "Hangi emlak ilanlarında EİDS yetki doğrulaması yapılacağını belirler.",
     'scenario': "Emlak ilanı verilen platformlar.", 'example': "Satılık ve kiralık ilanlarda doğrulama var; proje (konut projesi) birimleri ayrıca doğrulanıyor.",
     'rule': "EİDS yetki doğrulaması şu ilanlarda yapılır: {labels}.", 'agents': [A_INT, A_REG],
     'options': [
         o('sale', 'Satılık', "Satılık taşınmaz ilanları.", "Satılık ilan veriliyorsa.", "Satılık daire ilanı yayından önce doğrulanıyor.",
           "Satılık taşınmaz ilanları EİDS yetki doğrulamasından geçmeden yayımlanmaz."),
         o('rent', 'Kiralık', "Kiralık taşınmaz ilanları.", "Kiralık ilan veriliyorsa.", "Kiralık ofis ilanı doğrulanıyor.",
           "Kiralık taşınmaz ilanları EİDS yetki doğrulamasından geçmeden yayımlanmaz."),
         o('project_units', 'Proje birimleri', "Konut / ofis projesindeki bağımsız bölümler.", "Proje satışı yapan firmalar ilan veriyorsa.", "Projedeki 40 daire ayrı ayrı doğrulanıyor.",
           "Projedeki her bağımsız bölüm ayrı ilan olarak ve kendi taşınmaz numarasıyla doğrulanır."),
     ]},
    {'id': 'eids_exceptions', 'section': S, 'type': 'multiselect', 'label': "EİDS İstisna Türleri", 'en': 'EİDS Exception Types',
     'showIf': [{'field': 'il_eids', 'in': ['exceptions']}],
     'explanation': "Doğrulamanın yapılamadığı hangi durumların işaretlenip denetim kuyruğuna alınacağını belirler.",
     'scenario': "EİDS Kimlik ve Yetki Doğrulaması'nda istisna işaretleri seçiliyse.", 'example': "“Tapum yok” işaretli ilan yayına girmeden denetim kuyruğuna düşüyor.",
     'rule': "EİDS istisna türleri: {labels}; istisna işaretli ilan denetim kuyruğunda incelenmeden yayımlanmaz.", 'agents': [A_REG, A_MOD],
     'options': [
         o('title_deed_pending', '“Tapum yok” (tapu henüz çıkmadı)', "Taşınmaz numarası henüz olmayan ilanlar.", "Yeni projeler, kat irtifakı süreci.", "Yeni projedeki daire “tapum yok” olarak işaretlendi.",
           "“Tapum yok” işaretli ilanda tapu belgesi yerine istenen belge yüklenir ve ilan denetimden sonra yayımlanır."),
         o('foreign_owner', 'Yabancı malik (e-Devlet erişimi yok)', "e-Devlet'e erişimi olmayan yabancı malikin ilanı.", "Yabancı malik ilanları kabul ediliyorsa.", "Yabancı malik vekâletnameyle ilan veriyor.",
           "Yabancı malik ilanında yetki belgesi ve kimlik denetimden geçer; doğrulanmadan yayımlanmaz."),
     ]},
    {'id': 'listing_removal_policy', 'section': S, 'type': 'select', 'label': "Satılan / Kiralanan İlanın Yayından Kalkışı", 'en': 'Listing Removal Policy',
     'showIf': LISTED,
     'explanation': "Satılan, kiralanan ya da süresi dolan ilanın sitede ne olacağını tek yerde belirler. Site haritası, robots.txt, yapısal veri ve önbellek kuralları bundan türer; başka kararlarda farklı bir ifade varsa uyarı çıkar.",
     'scenario': "İlan yayımlanan bütün platformlar.", 'example': "Hemen kaldır: ilan satılınca sayfası yayından kalkar, site haritasından çıkar, önbellek temizlenir ve aşağıdaki yönlendirme uygulanır.",
     'rule': "Satılan, kiralanan ya da süresi dolan ilan: {label}.", 'agents': [A_SWE, A_REG],
     'options': [
         o('immediate_remove', 'Hemen kaldır', "İlan sayfası yayından kalkar, Yayından Kaldırılan İlanın Adresi kararındaki yanıtı verir.", "Emlak ve taşıt ilanında mevzuat kaldırmayı istiyorsa (emlakta üç gün, taşıtta gecikmeksizin).",
           "Satılan daire ilanı aynı gün yayından kalktı.",
           "İlan satıldığında / kiralandığında ya da süresi dolduğunda sayfa yayından kalkar; site haritasından çıkar, CDN önbelleği temizlenir, yapısal verisi kaldırılır ve adres Yayından Kaldırılan İlanın Adresi kararındaki yanıtı verir."),
         o('keep_with_label', 'Etiketle tut', "İlan “Satıldı” etiketiyle görünür kalır, iletişim kapatılır.", "Mevzuatın kaldırmayı istemediği ilan türleri (ör. ikinci el eşya).",
           "Satılan ürün “Satıldı” etiketiyle duruyor, mesaj düğmesi yok.",
           "İlan “Satıldı / Kiralandı” etiketiyle görünür kalır; iletişim ve teklif kapanır, yapısal verideki teklif kaldırılır."),
         o('noindex_keep', 'Dizin dışı tut', "Sayfa kalır ama arama motorlarına kapatılır.", "Kullanıcının eski ilanına erişmesi gerekiyorsa.", "Eski ilan noindex, yalnız ilan sahibinin panelinden erişiliyor.",
           "İlan sayfası kalır ama noindex olur ve site haritasından çıkar; herkese açık listelerde gösterilmez."),
     ]},
    {'id': 'removed_listing_redirect', 'section': S, 'type': 'select', 'label': "Yayından Kaldırılan İlanın Adresi", 'en': 'Removed Listing Redirect',
     'showIf': [{'field': 'listing_removal_policy', 'in': ['immediate_remove']}],
     'explanation': "Kaldırılan ilanın adresine gelen ziyaretçiye ne döneceğini belirler.", 'scenario': "İlanlar hemen kaldırılıyorsa.",
     'example': "Projeye ya da kategoriye 301: eski ilan adresi aynı projenin sayfasına, proje yoksa kategoriye yönleniyor.",
     'rule': "Yayından kaldırılan ilanın adresi: {label}.", 'agents': [A_SWE],
     'options': [
         o('301_project_else_category', 'Projeye, yoksa kategoriye kalıcı yönlendirme (301)', "İlan bir projeye bağlıysa projeye, değilse kategori / lokasyon sayfasına.", "Projeli emlak ilanları.", "Daire ilanı proje sayfasına yönleniyor.",
           "Kaldırılan ilanın adresi kalıcı olarak (301) bağlı olduğu projeye, proje yoksa kategori / lokasyon sayfasına yönlendirilir."),
         o('301_category', 'Kategoriye kalıcı yönlendirme (301)', "Kategori / lokasyon sayfasına yönlendirme.", "Projesiz ilanlar.", "Araba ilanı “İzmir Sedan” listesine yönleniyor.",
           "Kaldırılan ilanın adresi kalıcı olarak (301) kategori / lokasyon sayfasına yönlendirilir."),
         o('410', '410 Kalıcı olarak kaldırıldı', "Sayfanın kalıcı olarak kaldırıldığını bildirir.", "Benzer ilan sayfası yoksa.", "Adres 410 ve benzer ilanlar listesi gösteriyor.",
           "Kaldırılan ilanın adresi 410 (kalıcı olarak kaldırıldı) yanıtı verir ve benzer ilanları listeler."),
         o('404', '404 Bulunamadı', "Standart bulunamadı yanıtı.", "Basit çözüm.", "Adres 404 sayfası açıyor.", "Kaldırılan ilanın adresi 404 yanıtı verir ve benzer ilanları listeler."),
     ]},
]

PART = {
    'sections': SECTIONS,
    'fields': FIELDS,
    'fields_into': [],
    'option_add': [],
    'guide_add': {},
}
