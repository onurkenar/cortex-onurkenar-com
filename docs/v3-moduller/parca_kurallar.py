# -*- coding: utf-8 -*-
"""Proje Geneli Kurallar — G2 (2026-12-01, kullanıcının "Cortex Geliştirme Talimatı" dokümanı, örnek bir proje
şartnamesinin analizinden; doküman fazlar hâlinde uygulanıyor, sıra dokümanın 6. bölümü: G11 → G1 → G2 + G2a → …).
Bölüm global_rules (Başlangıç grubu, Proje bölümünden sonra), alan öneki gr_. Bayraklar başka kararlarda seçenek gizler,
kilitler, kurala cümle ekler ya da çelişki uyarısı üretir — bu davranış veri değil, arayüz bloğudur:
docs/v26/v26-global-rules.{js,css} → docs/v26/proje_kurallari_ekle.py.

Dokümandan farklar (genel araç olduğu için):
- gr_export_exceptions içindeki 'self_dsr' adı dokümanda iki biçimde geçiyor; tek değer self_dsr_2fa kullanıldı.
- kms_provider (B12) henüz yok; ulusal kimlik "şifreli alan" iken var olan Şifreleme Anahtarı Yönetimi (db_key_mgmt) istenir.
- cdn_scope.downloads gizlenmez, çelişki uyarısı verir (büyük indirme dosyası her zaman kişisel veri dışa aktarımı değildir).
- gr_team_phase company_size'dan türetilir (derive); iki kişi kuralları G7'de.

Doğrulanan kaynaklar (2026-12-01): NIST SP 800-63B-4 — telefon şebekesi (PSTN: SMS / sesli arama) üzerinden kod
gönderimi yayım tarihindeki tek "kısıtlı doğrulayıcı" (Sec. 3.2.9); kullanılırsa SIM değişikliği / numara taşıma gibi
risk göstergeleri kontrol edilir. Diğer adresler var olan rehberlerde daha önce doğrulandı (OWASP Authorization,
OWASP API1:2023 BOLA, OWASP Cryptographic Storage, KVKK Kurul kararı 2018/10, İYS, Ticari İletişim Yönetmeliği,
Microsoft çok kiracılı kiracı modelleri)."""


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


S = 'global_rules'
A_SWE = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'
A_AUTH = 'poz:siber-guvenlik:16.05/kimlik-dogrulama-ve-musteri-kimligi-guvenligi/kidemli-kimlik-dogrulama-uzmani'
A_APPSEC = 'poz:siber-guvenlik:16.06/guvenli-yazilim-gelistirme-yasam-dongusu/kidemli-uygulama-guvenligi-uzmani'
A_DSEC = 'poz:siber-guvenlik:16.07/veri-guvenligi-ve-kayip-onleme/kidemli-veri-guvenligi-uzmani'
A_CRYPTO = 'poz:siber-guvenlik:16.07/kriptografi-ve-anahtar-yonetimi/kidemli-kriptografi-uzmani'
A_KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'
A_REG = 'poz:uyum-risk:06.01/mevzuat-izleme-ve-etki-analizi/kidemli-mevzuat-uyum-uzmani'
A_CRM = 'poz:pazarlama:marketing_operations_crm_martech/crm-ve-lead-yonetimi-muduru/crm-uzmani'
A_SOD = 'poz:uyum-risk:06.03/gorevler-ayriligi-ve-yetki-kontrolleri/gorevler-ayriligi-uzmani'
A_ICK = 'poz:uyum-risk:06.03/kontrol-tasarimi-ve-test/kidemli-ic-kontrol-uzmani'

GUIDE = {
    'purpose': "Bu bölüm projenin bütününde geçerli olan kesin kuralları tek yerde toplar: SMS kullanılıp kullanılmayacağı, tek kullanımlık kodların hangi kanaldan gideceği, veri dışa aktarma yasağı ve istisnaları, kiracılar (şirketler) arası veri yalıtımı, T.C. kimlik numarasının nasıl saklanacağı, ticari ileti izinleri ve ekibin tek kişi mi olduğu. Bu kararlar verilince diğer bölümlerde kurala aykırı seçenekler gizlenir ya da kilitlenir, gerekli cümleler ilgili kurallara kendiliğinden eklenir; aykırı bir seçim önceden yapılmışsa kararın üstünde “Proje kuralıyla çelişiyor” uyarısı çıkar ve üst şeritte çelişki sayacı görünür. Böylece aynı kural 15–30 farklı notta elle tekrar yazılmaz ve birbirini tutmayan kararlar oluşmaz.",
    'criteria': [
        "Projede SMS hiç kullanılmayacak mı? Kullanılmayacaksa bildirim, anket, fatura, onay, ikinci adım doğrulama ve pazarlama akışlarındaki SMS seçenekleri bu karardan sonra seçilemez.",
        "Telefonla giriş ya da kodlu doğrulama varsa kod hangi kanaldan gidecek (WhatsApp, SMS, e-posta, sesli arama)?",
        "Kullanıcılar verilerini toplu olarak dışa aktarabilecek mi? Yasaksa hangi istisnalar (kendi faturası, kendi sertifikası, KVKK başvurusu, resmî talep, altyapı yedeği) tanınacak?",
        "Birden çok şirket (kiracı) aynı sistemi kullanıyorsa bir şirketin verisi diğerine hangi katmanlarda kapatılacak ve bu nasıl test edilecek?",
        "T.C. kimlik numarası toplanacak mı? Toplanacaksa şifreli alanda mı saklanacak?",
        "Ticari ileti izinleri İYS'ye kaydedilecek mi, esnaf / tacir istisnası kullanılacak mı, pazarlama listesinde çift onay olacak mı?",
    ],
    'pitfalls': [
        "Bir kuralı yalnız bir kararın notuna yazmak: diğer kararlar bilmez, prompt çelişkili kurallar taşır. Kural burada verilince ilgili kararlara kendiliğinden yansır.",
        "SMS'i yasaklayıp telefonla girişi açık bırakmak: Tek Kullanımlık Kod Kanalı seçilmezse kodun nasıl gideceği belirsiz kalır.",
        "“Dışa aktarma yasak” deyip kullanıcının KVKK kapsamındaki kendi verisine erişim hakkını unutmak: ilgili kişi başvurusu bir istisna olarak tanımlanmalıdır.",
        "Kiracı yalıtımını yalnız uygulama kodundaki filtreye bırakmak: tek bir eksik filtre bütün şirketlerin verisini açar. Veritabanı düzeyinde ikinci bir katman ve otomatik testler gerekir.",
        "T.C. kimlik numarasını düz metin saklamak ve aramak için şifreyi kaldırmak: aranabilir şifreli alan için karma indeksi (blind index) kullanılır.",
        "Tek kişilik ekipte “iki kişi onayı” kuralı koymak: uygulanamayan kural ya atlanır ya da işi durdurur.",
    ],
    'resources': [
        {'title': 'NIST SP 800-63B-4 — Kimlik Doğrulama ve Doğrulayıcı Yönetimi', 'url': 'https://pages.nist.gov/800-63-4/sp800-63b.html',
         'note': "Telefon şebekesi (SMS / sesli arama) üzerinden kod gönderimini yayım tarihindeki tek “kısıtlı doğrulayıcı” sayar; kullanılırsa SIM değişikliği ve numara taşıma gibi risk göstergeleri kontrol edilir (Sec. 3.2.9)."},
        {'title': 'OWASP API Security — API1:2023 Broken Object Level Authorization', 'url': 'https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/',
         'note': "İstemciden gelen her kimlikte kaydın o kullanıcıya ya da kiracıya ait olduğunun sunucuda denetlenmesi."},
        {'title': 'Microsoft — Çok kiracılı çözümlerde kiracı modelleri', 'url': 'https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/considerations/tenancy-models',
         'note': "Ortak şema, kiracı başına şema ve kiracı başına veritabanı modellerinin yalıtım ve maliyet farkları."},
        {'title': 'OWASP — Cryptographic Storage Cheat Sheet', 'url': 'https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html',
         'note': "Hassas alanların uygulama düzeyinde şifrelenmesi, anahtar ayrımı (DEK / KEK)."},
        {'title': 'İYS: İleti Yönetim Sistemi', 'url': 'https://iys.org.tr/',
         'note': "Ticari elektronik ileti izinlerinin kaydı ve ret hakkı."},
        {'title': 'Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelik', 'url': 'https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=20914&MevzuatTur=7&MevzuatTertip=5',
         'note': "Önceden onay, ret hakkı ve esnaf / tacirlere gönderilen iletilere ilişkin kurallar (site otomatik okuyuculara kapalı olabilir; tarayıcıda açılır)."},
    ],
}

SECTIONS = [
    {'id': S, 'group': 'Başlangıç', 'icon': '§', 'name': 'Proje Geneli Kurallar', 'en': 'Project-Wide Rules',
     'desc': "Projenin bütününde geçerli kesin kurallar: SMS, tek kullanımlık kod kanalı, veri dışa aktarma, kiracı yalıtımı, T.C. kimlik numarası, ticari ileti izinleri ve ekip aşaması. Bu kararlar diğer bölümlerde aykırı seçenekleri gizler, ilgili kurallara cümle ekler ve çelişkileri gösterir.",
     'guide': GUIDE},
]

MEMBER = [{'field': 'member_mode', 'in': ['Open', 'Approval', 'Invite']}]

FIELDS = [
    {'id': 'gr_sms_policy', 'section': S, 'type': 'select', 'label': 'SMS Kullanımı', 'en': 'SMS Policy',
     'explanation': "Projede kısa mesajın (SMS) kullanılıp kullanılmayacağını bütün kararlar için bir kez belirler. “Kullanılmaz” seçilince bildirim, anket, e-fatura iletimi, onay bildirimi, ikinci adım doğrulama, etkinlik duyurusu ve SMS pazarlaması kararlarındaki SMS seçenekleri seçilemez; daha önce seçilmişse kurallardan çıkarılır ve kararın üstünde çelişki uyarısı görünür.",
     'scenario': "Maliyet, SIM değiştirme dolandırıcılığı riski ya da İYS yükü nedeniyle SMS'ten tamamen kaçınmak isteyen projeler “Kullanılmaz” seçer; SMS'i en az bir akışta kullanacak projeler “Kullanılabilir” seçer.",
     'example': "“Kullanılmaz” seçildi: Bildirim Kanalları kararında SMS kartı görünmez, giriş kodu WhatsApp ve e-postadan gider, promptta SMS gönderen bir kural yer almaz.",
     'rule': "Kısa mesaj (SMS) kullanımı: {label}.",
     'agents': [A_AUTH, A_SWE],
     'options': [
         o('allowed', 'Kullanılabilir', "SMS, ilgili kararlarda seçildiği akışlarda kullanılabilir.",
           "SMS'in zorunlu ya da en yaygın kanal olduğu projeler (ör. kargo durumu, randevu hatırlatması).",
           "Randevu hatırlatması SMS ile gider; ikinci adım doğrulamada SMS seçeneği açıktır.",
           "SMS yalnız ilgili kararlarda seçildiği akışlarda kullanılır; ticari SMS için önceden onay ve İYS kaydı aranır, doğrulama kodlarında SIM değişikliği ve numara taşıma gibi risk göstergeleri kontrol edilir."),
         o('banned', 'Kullanılmaz (hiçbir akışta)', "Hiçbir akışta SMS gönderilmez; SMS seçenekleri diğer kararlarda seçilemez.",
           "SMS maliyetinden, SIM değiştirme saldırılarından ya da ticari ileti yükünden kaçınmak isteyen projeler.",
           "Parola sıfırlama kodu e-postayla, giriş kodu WhatsApp ile gider; bildirim merkezinde SMS kanalı yoktur.",
           "Bildirim, anket, fatura iletimi, onay bildirimi, ikinci adım doğrulama, etkinlik duyurusu ve pazarlama dahil hiçbir akışta kısa mesaj gönderilmez; kodlar Tek Kullanımlık Kod Kanalı kararındaki kanallardan gider. Bu kurala aykırı kod, sağlayıcı entegrasyonu ya da metin eklenmez."),
     ]},
    {'id': 'gr_otp_channel', 'section': S, 'type': 'multiselect', 'label': 'Tek Kullanımlık Kod Kanalı', 'en': 'One-Time Code Channel',
     'explanation': "Telefonla giriş, kodla parola sıfırlama ve ikinci adım doğrulamada tek kullanımlık kodun hangi kanallardan gönderileceğini belirler. Giriş Yöntemleri'nde “Telefon + kod” seçiliyse bu karar zorunludur. SMS Kullanımı “Kullanılmaz” iken SMS seçilemez.",
     'scenario': "Üyelik ya da panel girişi olan bütün projeler; özellikle telefonla giriş kullananlar.",
     'example': "WhatsApp ve e-posta seçildi: kod önce WhatsApp'tan gider, WhatsApp'a ulaşılamazsa kullanıcı “e-postayla gönder” seçeneğini görür.",
     'rule': "Tek kullanımlık doğrulama kodları (telefonla giriş, kodla parola sıfırlama, ikinci adım) şu kanallardan gönderilir: {labels}. Kodlar kısa ömürlü ve tek kullanımlıktır, deneme sayısı sınırlıdır, kanal sırası kullanıcıya açıkça gösterilir.",
     'agents': [A_AUTH, A_SWE],
     'showIf': MEMBER,
     'options': [
         o('whatsapp', 'WhatsApp (kimlik doğrulama şablonu)', "Kod WhatsApp Business Platform üzerinden, Meta'nın kimlik doğrulama kategorisindeki onaylı şablonla gönderilir.",
           "Kullanıcıların büyük çoğunluğunun WhatsApp kullandığı Türkiye pazarı.",
           "“Giriş kodunuz: 482913. Kimseyle paylaşmayın.” mesajı WhatsApp'tan gelir.",
           "WhatsApp kodu Meta'nın kimlik doğrulama şablonuyla gönderilir; şablon dışı serbest metin kullanılmaz, gönderim başarısız olursa kullanıcıya başka kanal önerilir."),
         o('sms', 'SMS', "Kod kısa mesajla gönderilir. SMS Kullanımı “Kullanılmaz” iken seçilemez.",
           "WhatsApp kullanmayan ya da internete erişimi zayıf kullanıcı kitlesi.",
           "Kod operatör üzerinden SMS olarak gelir.",
           "SMS kodu gönderilmeden önce SIM değişikliği ve numara taşıma gibi risk göstergeleri kontrol edilir; NIST SP 800-63B telefon şebekesi üzerinden kodu kısıtlı doğrulayıcı sayar."),
         o('email', 'E-posta', "Kod ya da süreli bağlantı kayıtlı e-posta adresine gönderilir.",
           "E-posta ile kayıt olunan ve telefonun zorunlu olmadığı projeler.",
           "Parola sıfırlama kodu e-postaya gelir.",
           "E-posta kodu kayıtlı ve doğrulanmış adrese gönderilir; mesajda bağlantının ve kodun süresi yazılır."),
         o('voice', 'Sesli arama', "Kod otomatik sesli aramayla okunur.",
           "Görme engelli kullanıcılar ya da mesaj alamayan sabit hatlar için yedek kanal.",
           "Kullanıcı “beni arayın” seçer, kod sesle okunur.",
           "Sesli arama yalnız yedek kanaldır; arama da telefon şebekesi üzerinden gittiği için SMS ile aynı risk kontrolleri uygulanır."),
     ]},
    {'id': 'gr_data_export', 'section': S, 'type': 'select', 'label': 'Veri Dışa Aktarma', 'en': 'Data Export Policy',
     'explanation': "Kullanıcıların, panel yöneticilerinin ve otomasyonların sistemdeki verileri toplu olarak dışarı çıkarıp çıkaramayacağını belirler. Yasak seçilince denetçi dışa aktarması ve “verilerimi indir” gibi seçenekler gizlenir; harici sisteme veri gönderen seçenekler çelişki olarak işaretlenir.",
     'scenario': "Veri sızıntısı riskinin yüksek olduğu, birden çok şirketin verisini barındıran ya da müşteri listesinin ticari sır olduğu projeler yasak ya da istisnalı yasak seçer.",
     'example': "“Yasak, istisnalar tanımlı” seçildi; kullanıcı yalnız kendi faturasını PDF olarak indirebilir, müşteri listesini CSV olarak dışa aktaran düğme yoktur.",
     'rule': "Veri dışa aktarma: {label}.",
     'agents': [A_DSEC, A_KVKK],
     'options': [
         o('allowed', 'Serbest (yetkiye göre)', "Yetkili roller tanımlı verileri dışa aktarabilir.",
           "Raporlama ve muhasebe aktarımının sık yapıldığı tek kurumlu projeler.",
           "Yönetici sipariş listesini CSV olarak indirir.",
           "Dışa aktarma yalnız yetkili rollerle yapılır, her dışa aktarma denetim kaydına yazılır ve kişisel veri içeren dosyalar süreli bağlantıyla verilir."),
         o('banned_with_exceptions', 'Yasak, istisnalar tanımlı', "Toplu dışa aktarma yasaktır; yalnız aşağıdaki kararda seçilen istisnalar yapılabilir.",
           "Kullanıcının kendi belgesini indirmesi gereken ama toplu veri çıkışının kapalı olması istenen projeler.",
           "Kullanıcı kendi sertifikasını indirir; yönetici bile müşteri listesini toplu indiremez.",
           "Sistemden toplu veri dışa aktarılmaz; yalnız Dışa Aktarma İstisnaları kararında sayılan durumlarda ve o kararın kurallarıyla veri dışarı verilir."),
         o('banned', 'Tamamen yasak', "Hiçbir rol veri dışa aktaramaz; veri yalnız ekranda görüntülenir.",
           "Verinin sistemden hiç çıkmaması gereken, sözleşmeyle kısıtlanmış projeler.",
           "Panelde dışa aktarma, indirme ya da harici sisteme gönderim düğmesi yoktur.",
           "Hiçbir rol, otomasyon ya da entegrasyon sistemdeki veriyi toplu olarak dışa aktaramaz; KVKK kapsamındaki ilgili kişi başvuruları resmî başvuru süreciyle karşılanır."),
     ]},
    {'id': 'gr_export_exceptions', 'section': S, 'type': 'multiselect', 'label': 'Dışa Aktarma İstisnaları', 'en': 'Data Export Exceptions',
     'explanation': "Veri dışa aktarma yasakken hangi durumlarda verinin dışarı verilebileceğini sayar. Seçilenler tek bir “veri dışa aktarma yasağı ve istisnaları” kuralı olarak yazılır; bu kural başka kararların notlarında tekrar yazılmaz, notta [[gr_export_exceptions]] ile anılır.",
     'scenario': "Veri Dışa Aktarma “Yasak, istisnalar tanımlı” seçildiğinde.",
     'example': "Kendi faturası, kendi sertifikası ve iki adımlı doğrulamalı KVKK başvurusu seçildi.",
     'rule': "Veri dışa aktarma yasağının istisnaları: {labels}. Bunların dışında hiçbir veri dışarı verilmez.",
     'agents': [A_DSEC, A_KVKK],
     'showIf': [{'field': 'gr_data_export', 'in': ['banned_with_exceptions']}],
     'options': [
         o('own_invoice', 'Kullanıcının kendi faturası', "Kullanıcı yalnız kendi adına düzenlenmiş faturayı indirebilir.",
           "E-fatura / e-arşiv kesen projeler.", "Müşteri panelinde “Faturalarım” sayfasından PDF indirilir.",
           "Kullanıcı yalnız kendi faturasını tek tek indirebilir; toplu ya da başka kullanıcıya ait fatura indirme yoktur."),
         o('own_certificate', 'Kurumun kendi sertifikası / belgesi', "Kurum kullanıcısı kendi kurumuna verilmiş belgeyi indirebilir.",
           "Kurumlara belge veren projeler.", "Kurum yöneticisi kendi belgesini PDF olarak indirir.",
           "Kurum yalnız kendine verilmiş belgeyi indirebilir; belge doğrulama bağlantısı belgenin üzerinde yer alır."),
         o('own_course_certificate', 'Kullanıcının kendi eğitim sertifikası', "Eğitimi tamamlayan kişi kendi sertifikasını indirebilir.",
           "Online eğitim satan projeler.", "Kursu bitiren kullanıcı sertifikasını indirir.",
           "Kullanıcı yalnız kendi eğitim sertifikasını indirebilir."),
         o('self_dsr_2fa', 'KVKK başvurusu ile kendi verisi (iki adımlı doğrulamayla)', "Kullanıcı kendi kişisel verilerinin kopyasını, kimliği iki adımla doğrulandıktan sonra alabilir.",
           "Üye hesabı olan bütün projeler — KVKK'daki bilgi talep etme hakkını karşılar.", "Hesabım › Verilerimi indir; kod girildikten sonra süreli bağlantı gelir.",
           "Kullanıcı kendi kişisel verilerinin kopyasını yalnız iki adımlı doğrulamadan sonra, süreli ve tek kullanımlık bağlantıyla alır; talep denetim kaydına yazılır. Üye Hesap Paneli'ndeki “Verilerimi indir” seçeneği yalnız bu istisna seçiliyken kullanılabilir."),
         o('legal_request', 'Resmî makam talebi', "Mahkeme, savcılık ya da düzenleyici kurum talebinde veri, hukuk biriminin onayıyla verilir.",
           "Bütün projeler.", "Resmî yazıya karşılık hukuk birimi onayıyla tek seferlik dışa aktarma yapılır.",
           "Resmî makam talebi hukuk biriminin yazılı onayıyla, talep edilen kapsamla sınırlı olarak ve kayıt altında karşılanır."),
         o('infra_backup', 'Altyapı yedeği', "Yedekler dışa aktarma sayılmaz; şifreli ve erişimi kısıtlı olarak tutulur.",
           "Bütün projeler.", "Günlük şifreli veritabanı yedeği ayrı depolamaya alınır.",
           "Altyapı yedekleri yalnız felaket kurtarma için, şifreli ve erişimi kısıtlı olarak tutulur; yedekten veri dışa aktarma amacıyla kullanılmaz."),
     ]},
    {'id': 'gr_tenant_isolation', 'section': S, 'type': 'select', 'label': 'Kiracılar (Şirketler) Arası Yalıtım', 'en': 'Tenant Isolation',
     'explanation': "Birden çok şirketin (kiracının) aynı sistemi kullandığı projelerde bir şirketin verisinin diğerine ne kadar sıkı kapatılacağını belirler. “Sıkı” seçilince Tamamlanma Kontrolleri'ne şirketler arası erişim testi, CRM mükerrer kontrolüne “yalnız şirket içi” kuralı eklenir.",
     'scenario': "Organizasyon ve Kiracı Modeli çok organizasyonlu ya da çok kiracılı olan projeler.",
     'example': "“Sıkı” seçildi: her sorgu kiracı kimliğiyle sınırlanır, veritabanında satır düzeyi güvenlik zorunludur ve her sürümde kiracılar arası erişim testleri çalışır.",
     'rule': "Kiracılar arası yalıtım: {label}.",
     'agents': [A_APPSEC, A_SWE],
     'recommend': {'field': 'panel_tenancy', 'map': {'single_org': ['none'], 'multi_org': ['strict', 'standard'], 'multi_tenant': ['strict']}},
     'options': [
         o('none', 'Yok (tek kurum)', "Sistemi tek bir kurum kullanır; kiracı ayrımı yoktur.",
           "Tek şirketin kendi sitesi ve paneli.", "Bütün kayıtlar aynı kuruma aittir.",
           "Sistem tek kurumludur; kiracı ayrımı yapılmaz, yetkilendirme rollere göre yapılır."),
         o('standard', 'Standart', "Her kayıt kiracı kimliği taşır, uygulama her sorguda kiracıyı denetler.",
           "Az sayıda ve birbirini tanıyan kurumların kullandığı paneller.", "Bayi paneli: her bayi yalnız kendi siparişlerini görür.",
           "Her kayıt kiracı kimliği taşır ve istemciden gelen her kimlikte kaydın oturumdaki kiracıya ait olduğu sunucuda denetlenir."),
         o('strict', 'Sıkı', "Uygulama denetimine ek olarak veritabanı düzeyinde ikinci bir yalıtım katmanı ve otomatik testler zorunludur.",
           "Rakip şirketlerin aynı platformu kullandığı ya da ticari sır barındıran projeler.", "İlan / pazar yeri platformu: satıcılar birbirinin müşteri listesine hiçbir yoldan erişemez.",
           "Kiracı yalıtımı uygulama ve veritabanı düzeyinde iki katmanla sağlanır; bir kiracının kullanıcısı başka kiracının kaydına kimlik değiştirerek erişemez ve bu her sürümde otomatik testle doğrulanır."),
     ]},
    {'id': 'gr_isolation_layers', 'section': S, 'type': 'multiselect', 'label': 'Yalıtım Katmanları', 'en': 'Isolation Layers',
     'explanation': "Kiracı yalıtımının hangi katmanlarda uygulanacağını belirler. Seçilenler Veri İzolasyon Yöntemi kuralına da eklenir.",
     'scenario': "Kiracılar Arası Yalıtım “Standart” ya da “Sıkı” iken.",
     'example': "Satır düzeyi güvenliği zorla, uygulamada BOLA denetimi ve CI'da yalıtım testleri seçildi.",
     'rule': "Kiracı yalıtımı şu katmanlarda uygulanır: {labels}.",
     'agents': [A_APPSEC, A_SWE],
     'showIf': [{'field': 'gr_tenant_isolation', 'in': ['standard', 'strict']}],
     'options': [
         o('rls_force', 'Veritabanında zorlanan satır düzeyi güvenlik', "Veritabanı, kiracı kimliği eşleşmeyen satırları sorgu ne olursa olsun döndürmez.",
           "Ortak şemalı çok kiracılı sistemler.", "PostgreSQL'de tablo sahibine de uygulanan RLS politikası.",
           "Kiracı tablolarında satır düzeyi güvenlik açıktır ve tablo sahibine de uygulanır; uygulama bağlantısı bu politikayı atlayan yetkiye sahip değildir."),
         o('app_check_bola', 'Uygulamada nesne düzeyinde yetki denetimi (BOLA)', "İstemciden gelen her kimlikte kaydın kiracıya ait olduğu sunucuda denetlenir.",
           "Bütün çok kiracılı sistemler.", "Fatura kimliği URL'de değiştirilse bile başka kiracının faturası açılmaz.",
           "İstemciden gelen her kayıt kimliğinde sahiplik sunucuda denetlenir (OWASP API1:2023); kimlik tahmin edilebilir olsa bile erişim reddedilir."),
         o('derived_data', 'Türetilmiş veride yalıtım', "Arama dizini, önbellek, rapor ve dışa aktarma dosyaları da kiracıya göre ayrılır.",
           "Arama, önbellek ya da raporlama kullanan sistemler.", "Önbellek anahtarı kiracı kimliğiyle başlar; arama dizini kiracı filtresiyle sorgulanır.",
           "Önbellek anahtarları, arama dizinleri, rapor tabloları ve geçici dosyalar kiracı kimliği taşır; bir kiracının türetilmiş verisi başkasına gösterilmez."),
         o('staff_access_audited', 'Destek personelinin erişimi kayıtlı', "Platform personeli bir kiracının verisine yalnız gerekçeli, süreli ve kayıtlı erişimle girer.",
           "Destek ekibinin müşteri hesabına girmesi gereken sistemler.", "Destek uzmanı gerekçe yazıp 30 dakikalık erişim alır; kiracı yöneticisi bunu kayıtta görür.",
           "Platform personelinin kiracı verisine erişimi gerekçeli, süreli ve denetim kaydına yazılı olur; kalıcı genel erişim verilmez."),
         o('ci_isolation_tests', 'CI\'da otomatik yalıtım testleri', "Her sürümde iki kiracıyla erişim testleri çalışır.",
           "Sıkı yalıtım isteyen bütün projeler.", "Test, kiracı A'nın oturumuyla kiracı B'nin kayıtlarını ister ve 403 / 404 bekler.",
           "Her sürümde en az iki test kiracısıyla, bütün API uçlarında kiracılar arası erişim testleri çalışır; biri başarısızsa yayın durur."),
         o('pentest_cross_tenant', 'Sızma testinde kiracılar arası senaryo', "Sızma testi kapsamına kiracılar arası erişim denemeleri eklenir.",
           "Canlıya çıkmadan önce sızma testi yapılan projeler.", "Test uzmanı iki ayrı kiracı hesabıyla yetki atlatmayı dener.",
           "Sızma testi kapsamında kiracılar arası erişim senaryoları ayrıca denenir ve raporda ayrı başlıkta yer alır."),
     ]},
    {'id': 'gr_national_id', 'section': S, 'type': 'select', 'label': 'T.C. Kimlik Numarası', 'en': 'National ID Handling',
     'explanation': "T.C. kimlik numarasının (ve yabancı kimlik numarasının) toplanıp toplanmayacağını ve nasıl saklanacağını bütün kararlar için belirler. “Toplanmaz” seçilince kayıt formundaki kimlik numarası seçeneği gizlenir; “Şifreli alanda” seçilince veritabanında alan düzeyinde şifreleme ve aranabilir karma indeksi kendiliğinden seçilir ve şifreleme anahtarı yönetimi kararı istenir.",
     'scenario': "E-arşiv faturası, EİDS doğrulaması, sertifika ya da resmî bildirim için kimlik numarası gereken projeler “Şifreli alanda” seçer; gerekmeyen projeler “Toplanmaz” seçer.",
     'example': "“Şifreli alanda” seçildi: kimlik numarası veritabanında şifreli, aramalar karma indeksiyle yapılır, panelde yalnız son 4 hanesi görünür.",
     'rule': "T.C. kimlik numarası: {label}.",
     'agents': [A_CRYPTO, A_KVKK],
     'options': [
         o('not_collected', 'Toplanmaz', "Hiçbir formda ve entegrasyonda kimlik numarası istenmez ve saklanmaz.",
           "Kimlik numarasına yasal ihtiyacı olmayan projeler.", "Kayıt formunda kimlik numarası alanı yoktur.",
           "T.C. ve yabancı kimlik numarası hiçbir formda istenmez, hiçbir tabloda ve logda tutulmaz; yasal zorunluluk doğarsa bu karar önce değiştirilir."),
         o('encrypted_field', 'Toplanır, şifreli alanda saklanır', "Kimlik numarası uygulama düzeyinde şifrelenir; arama için karma indeksi kullanılır; ekranda maskelenir.",
           "E-arşiv, EİDS, sertifika gibi yasal ihtiyacı olan projeler.", "Panelde “*******1234” görünür; tam numarayı yalnız yetkili rol gerekçe yazarak açar.",
           "Kimlik numarası yalnız yasal ihtiyaç olan akışlarda istenir; veritabanında uygulama düzeyinde şifreli alanda, aranabilmesi için ayrı anahtarlı karma indeksiyle tutulur; ekranda ve loglarda maskelenir, tam değeri yalnız yetkili rol gerekçeli ve kayıtlı olarak görür. Şifreleme anahtarı Şifreleme Anahtarı Yönetimi kararındaki yöntemle saklanır."),
         o('plain', 'Toplanır, şifresiz saklanır (önerilmez)', "Kimlik numarası düz metin olarak saklanır; yalnız veritabanının disk şifrelemesine güvenilir.",
           "Önerilmez; yalnız eski bir sistemden geçiş döneminde ve geçici olarak.",
           "Kimlik numarası veritabanında düz metin durur.",
           "Kimlik numarası şifresiz saklanacağı için erişim yalnız yetkili rollerle sınırlanır, loglara yazılmaz ve geçiş tamamlanınca şifreli alana taşınır; bu durum risk kaydına alınır."),
     ]},
    {'id': 'gr_consent_marketing', 'section': S, 'type': 'multiselect', 'label': 'Ticari İleti ve Pazarlama İzinleri', 'en': 'Marketing Consent Rules',
     'explanation': "Ticari elektronik ileti (e-posta, SMS, arama, WhatsApp) ve pazarlama amaçlı veri işleme izinlerine dair proje geneli kuralları belirler. Seçilenler Lead Kaynakları, Abonelik / Onay / İYS ve Kayıtta Onay Metinleri kararlarının kurallarına kendiliğinden eklenir; “pazarlama listesinde çift onay” seçilince e-posta aboneliğindeki çift onay seçeneği kilitlenir.",
     'scenario': "Pazarlama iletisi gönderen ya da pazarlama amacıyla müşteri verisi işleyen bütün projeler.",
     'example': "İYS kaydı zorunlu, esnaf / tacir istisnası kullanılmaz ve çift onay seçildi: kurumsal müşterilere de önceden onay alınmadan kampanya e-postası gitmez.",
     'rule': "Ticari ileti ve pazarlama izinlerinde proje geneli kurallar: {labels}.",
     'agents': [A_KVKK, A_REG, A_CRM],
     'options': [
         o('iys_required', 'İzinler İYS\'ye kaydedilir', "Ticari ileti izinleri İleti Yönetim Sistemi'ne (İYS) kaydedilir, gönderimden önce İYS'den kontrol edilir.",
           "Ticari elektronik ileti gönderen bütün projeler.", "Bülten izni verildiğinde İYS'ye kayıt gider; ret İYS'den gelince listeden çıkar.",
           "Ticari elektronik ileti izinleri İYS'ye kaydedilir ve her gönderimden önce İYS'deki güncel durum kontrol edilir; ret bildirimleri en geç mevzuattaki süre içinde işlenir."),
         o('no_merchant_exception', 'Esnaf / tacir istisnası kullanılmaz', "Kurumsal alıcılara da önceden onay alınmadan ticari ileti gönderilmez.",
           "Kurumsal müşterilere de bireysel müşteri kadar özenli davranmak isteyen projeler.", "Bayi adaylarına kampanya e-postası ancak onay verildikten sonra gider.",
           "Esnaf ve tacirlere gönderilen iletiler için mevzuatın tanıdığı önceden onay istisnası kullanılmaz; kurumsal alıcılardan da önceden onay alınır (kapsam hukuk biriminin teyidiyle)."),
         o('double_optin_marketing', 'Pazarlama listesinde çift onay', "Abonelik, kullanıcı e-postadaki bağlantıyı onaylayınca başlar.",
           "E-posta bülteni ya da pazarlama listesi olan projeler.", "Bülten formundan sonra “aboneliğinizi onaylayın” e-postası gider.",
           "Pazarlama listesine ekleme çift onayla yapılır; onay bağlantısı tıklanmadan ileti gönderilmez, onay zamanı ve kaynağı kaydedilir."),
         o('explicit_consent_profiling', 'Profilleme için açık rıza', "Kişiye özel teklif ve davranışa dayalı segmentleme için ayrı açık rıza alınır.",
           "Kişiselleştirilmiş pazarlama ya da puanlama yapan projeler.", "Kayıt formunda “Bana özel teklifler için verilerimin analiz edilmesine izin veriyorum” ayrı kutusu.",
           "Davranışa dayalı profilleme ve kişiye özel pazarlama yalnız ayrı alınmış açık rızayla yapılır; rıza aydınlatma metninden ayrı sunulur ve geri alınınca profil verisi pazarlamada kullanılmaz."),
     ]},
    {'id': 'gr_team_phase', 'section': S, 'type': 'select', 'label': 'Ekip Aşaması', 'en': 'Team Phase',
     'explanation': "Projeyi yürüten ekibin tek kişi mi yoksa birden çok kişi mi olduğunu belirler; Firma Büyüklüğü kararından türetilir. “Tek kişi” seçilince iki kişi gerektiren kurallar (ikinci onay, iki yetkili erişimi, kod incelemesi) promptta “ekibe geçince açılacak kural” olarak yazılır; bu dönemde yerlerine geçecek kontroller bir sonraki kararda seçilir.",
     'scenario': "Bütün projeler; özellikle onay akışı, yedek erişimi ya da kod incelemesi kuralı koyanlar.",
     'example': "Firma Büyüklüğü “Tek kişi” seçildi; Ekip Aşaması “Tek kişi” olarak türetildi.",
     'rule': "Ekip aşaması: {label}.",
     'agents': [A_SOD, A_ICK],
     'derive': {'from': 'company_size', 'map': {'solo': 'solo', 'micro': 'team', 'small': 'team', 'medium': 'team', 'large': 'team', 'group': 'team'}},
     'options': [
         o('solo', 'Tek kişi', "Projeyi tek kişi yürütür; iki kişi onayı gerektiren kurallar bu dönemde uygulanamaz.",
           "Serbest çalışanlar ve tek kurucuyla başlayan girişimler.", "Kod incelemesini ve yayın onayını aynı kişi yapar.",
           "Proje tek kişiyle yürütülür; iki kişi gerektiren kurallar ekip oluşana kadar tek kişilik döneme uygun karşılıklarıyla uygulanır ve ekibe geçişte asıl hâline döner."),
         o('team', 'Ekip', "Projeyi en az iki kişi yürütür; iki kişi onayı kuralları uygulanabilir.",
           "Çalışanı olan işletmeler.", "Kod incelemesini yazan dışında bir kişi onaylar.",
           "Proje en az iki kişiyle yürütülür; iki kişi onayı gerektiren kurallar olduğu gibi uygulanır."),
     ]},
    {'id': 'gr_solo_fallback', 'section': S, 'type': 'multiselect', 'label': 'Tek Kişilik Dönemde Yerine Geçen Kontroller', 'en': 'Solo-Phase Fallback Controls',
     'explanation': "Ekip tek kişiyken iki kişi gerektiren kuralların (dört göz onay akışı, yedekten geri yüklemede iki kişi onayı, zorunlu kod incelemesi ve notlardaki ikinci onay / iki yetkili kuralları) yerine hangi kontrollerin uygulanacağını belirler. Seçilenler o kararların kuralında “tek kişilik dönemde” olarak yazılır; asıl kural “ekibe geçince açılacak kural” olarak korunur. Bu kararların seçenek kartlarında da “Tek kişilik dönemde: …” etiketi görünür.",
     'scenario': "Tek kurucuyla başlayan ya da tek geliştiricinin yürüttüğü, ama onay akışı, yedek erişimi veya kod incelemesi kuralı koymak isteyen projeler.",
     'example': "“İşlem 24 saat bekletilir” ve “Kontrol listesi zorunlu” seçildi: yedekten geri yükleme talebi 24 saat bekletilip e-postayla bildiriliyor, işlemden önce kontrol listesi dolduruluyor; ekibe geçince iki kişi onayı açılıyor.",
     'rule': "Tek kişilik dönemde iki kişi gerektiren kuralların yerine geçen kontroller: {labels}.",
     'agents': [A_SOD, A_ICK],
     'showIf': [{'field': 'gr_team_phase', 'in': ['solo']}],
     'options': [
         o('delay_24h_notify', 'İşlem 24 saat bekletilir ve bildirim gider',
           "İkinci kişinin onayı yerine zaman ve görünürlük: işlem hemen yapılmaz, beklerken iptal edilebilir.",
           "Geri alınması zor işlemler (yedekten geri yükleme, toplu silme, yetki değişikliği) için.",
           "Yedekten geri yükleme talebi oluşturuldu; 24 saat sonra çalışacak, talep kayıtlı adrese e-postayla bildirildi.",
           "İki kişi onayı gerektiren işlem talep edildikten sonra 24 saat bekletilir; bekleme süresince iptal edilebilir, talep kayıtlı bir e-posta adresine ve denetim kaydına bildirilir."),
         o('external_approver', 'Tanımlı dış onaylayıcı',
           "İkinci onayı ekip dışından, önceden belirlenmiş bir kişi (mali müşavir, danışman, ortak) verir.",
           "Ödeme, iade ve fiyat gibi mali işlemlerde bağımsız bir göz gerektiğinde.",
           "İade talebi oluşturuldu; onay bağlantısı tanımlı dış onaylayıcıya gitti, onaylayınca işlem tamamlandı.",
           "İkinci onay, adı ve iletişim bilgisi önceden kayda geçirilmiş bir dış kişiden alınır; dış onaylayıcının yalnız onay yetkisi olur, işlemi kendisi başlatamaz ve kendi işlemini onaylayamaz."),
         o('post_review', 'Sonradan gözden geçirme',
           "İşlem tek kişiyle yapılır, sonra kayıt üzerinden gözden geçirilir.",
           "Hızın önemli olduğu, geri alınabilir işlemler (içerik yayını, ayar değişikliği) için.",
           "Hafta sonunda yapılan yayınların listesi denetim kaydından çıkarılıp gözden geçirildi, sonuç kayda yazıldı.",
           "Tek kişiyle yapılan her işlem denetim kaydına yazılır ve belirlenen dönemde (ör. haftalık) bir dış kişi ya da sonradan katılan ekip üyesi tarafından gözden geçirilip sonucu kayda alınır."),
         o('self_checklist', 'Kontrol listesi zorunlu',
           "İşlemden önce yazılı kontrol listesi doldurulmadan işlem başlamaz.",
           "Üretim ortamına yayın, veritabanı değişikliği ve yedek işlemleri için.",
           "Yayından önce “testler geçti, yedek alındı, geri alma yolu hazır” maddeleri işaretlendi ve kayda eklendi.",
           "İşlemden önce yazılı kontrol listesi doldurulur (ne yapılıyor, neden, yedek alındı mı, geri alma yolu); liste işlemle birlikte kaydedilir, tamamlanmadan işlem başlamaz."),
         o('disable_until_team', 'Ekip olana kadar özellik kapalı',
           "İki kişi gerektiren özellik (ör. onay akışı modülü) tek kişilik dönemde açılmaz.",
           "Özelliğin tek kişiyle anlamı yoksa ve beklemek mümkünse.",
           "Onay akışı modülü kurulu ama kapalı; ikinci yönetici eklenince açılacak.",
           "İki kişi gerektiren özellik ekip oluşana kadar kapalı tutulur; açıldığında çalışacak şekilde kurulur ama devre dışıdır, ekibe geçişte asıl kuralıyla açılır."),
     ]},
]

PART = {
    'sections': SECTIONS,
    'fields': FIELDS,
}
