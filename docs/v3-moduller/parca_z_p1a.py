# -*- coding: utf-8 -*-
"""P1 maddeleri — 1. parti (2026-12-01, Cortex Geliştirme Talimatı §3: B12, B29, B38, B45, B41).
Var olan bölümlere alan (fields_into), seçenek (option_add) ve Oturum Süresi'nin matrise çevrilmesi (field_set). Koşullu uyarılar ve
cümle eklemeleri arayüz bloğundadır: docs/v26/v26-p1.js → docs/v26/p1_ekle.py.

Doğrulanan bilgiler (2026-12-01, resmî sayfalar):
- Lucia: "Lucia was deprecated in March 2025" (lucia-auth.com).
- Better Auth eklentileri: organization, 2fa, passkey, phone-number, admin, multi-session sayfaları var; OIDC sağlayıcısı artık
  "OAuth Provider" eklentisi (OAuth 2.1 + OpenID Connect) — değer dokümandaki oidc_provider olarak kaldı.
- GitHub: kural setleri ve korumalı dallar Free'de yalnız herkese açık depoda, özel depoda Pro / Team / Enterprise; ortamda
  required reviewers ve wait timer Free / Pro / Team'de yalnız herkese açık depoda; özel kurum depolarında secret scanning (push
  protection dahil) GitHub Team ya da Enterprise Cloud'da GitHub Secret Protection ile.
Dokümandan farklar: social_providers eklenmedi — aynı karar var (Sosyal Hesap Sağlayıcıları, member_social); kms_provider'ın koşulu Anahtar Yönetimi ile aynı (db_encryption: field_level / db_native / blind_index /
secrets) — gr_national_id=encrypted_field zaten field_level'i zorunlu kıldığı için ayrıca bağlanmadı; ai_provider Teknoloji Yığını'nda;
Oturum Süresi'nin satırları genel adlarla (Üye hesabı / Paneller / Yönetim paneli) ve kararın koşulu kaldırıldı (panel satırları
üyelik olmayan projede de gerekir); eski Kısa / Standart / Uzun seçimi üye hesabı satırına sayı olarak taşınır."""


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


A_CRYPTO = 'poz:siber-guvenlik:16.07/kriptografi-ve-anahtar-yonetimi/kidemli-kriptografi-uzmani'
A_KEYM = 'poz:siber-guvenlik:16.07/kriptografi-ve-anahtar-yonetimi/anahtar-yonetimi-uzmani'
A_CLOUD = 'poz:bilgi-teknolojileri:15.02/bulut-platformlari-ve-finops/kidemli-bulut-muhendisi'
A_SWE = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'
A_AUTH = 'poz:siber-guvenlik:16.05/kimlik-dogrulama-ve-musteri-kimligi-guvenligi/kidemli-kimlik-dogrulama-uzmani'
A_APPSEC = 'poz:siber-guvenlik:16.06/guvenli-yazilim-gelistirme-yasam-dongusu/kidemli-uygulama-guvenligi-uzmani'
A_KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'
A_DEVOPS = 'poz:bilgi-teknolojileri:15.05/devops-sre-ve-yayin-yonetimi/kidemli-devops-muhendisi'
A_DSEC = 'poz:siber-guvenlik:16.07/veri-guvenligi-ve-kayip-onleme/kidemli-veri-guvenligi-uzmani'

KEYCOND = [{'field': 'db_encryption', 'in': ['field_level', 'db_native', 'blind_index', 'secrets']}]
MEMBER = [{'field': 'member_mode', 'in': ['Open', 'Approval', 'Invite']}]

FIELDS_INTO = [
    # ---------------- B12 — KMS ----------------
    {'id': 'kms_provider', 'section': 'db_engineering', 'after': 'db_key_practices', 'type': 'select',
     'label': 'Anahtar Yönetim Hizmeti (KMS)', 'en': 'Key Management Service Provider',
     'explanation': "Şifreleme anahtarlarının hangi hizmette tutulacağını belirler. Şifreleme Anahtarı Yönetimi kararı yöntemi (KMS, gizli değer yöneticisi, HSM) seçer; bu karar sağlayıcıyı seçer. Seçilen hizmet Hizmet Kaydı'na da girilmelidir.",
     'scenario': "Hassas kolonlar uygulama düzeyinde şifreleniyorsa ya da belirteç / entegrasyon sırları şifreli saklanıyorsa.",
     'example': "AWS KMS seçildi: her kayıt için veri anahtarı üretiliyor, ana anahtar KMS'te duruyor; Hizmet Kaydı'nda AWS KMS satırı var.",
     'rule': "Şifreleme anahtarları {label} üzerinde tutulur.", 'agents': [A_CRYPTO, A_KEYM, A_CLOUD], 'showIf': KEYCOND,
     'options': [
         o('aws_kms', 'AWS KMS', "Amazon'un anahtar yönetim hizmeti; zarf şifreleme ve anahtar politikaları.", "Altyapı AWS'de ya da bölge seçimi esnek olmalıysa.",
           "Uygulama veri anahtarını AWS KMS'ten şifreli alıyor, ana anahtar KMS'ten çıkmıyor.",
           "Zarf şifreleme yapılır: veri anahtarları KMS'teki ana anahtarla şifrelenir, ana anahtar hizmetten dışarı çıkmaz; anahtar politikası en az yetkiyle yazılır."),
         o('gcp_kms', 'Google Cloud KMS', "Google Cloud'un anahtar yönetim hizmeti.", "Altyapı Google Cloud'daysa.",
           "Neon dışında kalan sırlar Cloud KMS ile şifreleniyor.",
           "Zarf şifreleme yapılır; anahtar halkası ve anahtar başına IAM izinleri en az yetkiyle verilir."),
         o('azure_key_vault', 'Azure Key Vault', "Microsoft'un anahtar ve gizli değer kasası.", "Altyapı Azure'daysa ya da kurum Microsoft ekosistemindeyse.",
           "Anahtarlar Key Vault'ta, erişim yönetilen kimlikle.",
           "Anahtarlar Key Vault'ta tutulur, uygulama yönetilen kimlikle erişir; silme koruması ve geçici silme açıktır."),
         o('hashicorp_vault', 'HashiCorp Vault', "Kendi kurduğunuz ya da yönetilen Vault; Transit motoruyla şifreleme hizmeti.", "Çok bulutlu ya da şirket içi altyapı.",
           "Uygulama şifreleme işini Vault Transit'e yaptırıyor, anahtarı hiç görmüyor.",
           "Şifreleme Vault Transit motoruyla yapılır; Vault'un mühür açma anahtarları ayrı kişilerde / ayrı ortamda tutulur."),
         o('cf_secrets_only', 'Yalnız Cloudflare gizli değerleri', "Anahtar, platformun gizli değer (secret) olarak saklanır; ayrı bir KMS yok.",
           "Küçük projede tek bir şifreleme anahtarı yeterliyse ve altyapı Cloudflare'deyse.",
           "Şifreleme anahtarı Worker'ın gizli değeri olarak tanımlı.",
           "Anahtar platformun gizli değeri olarak tutulur; bu yaklaşım zarf şifreleme, anahtar başına erişim kaydı ve kayıt bazında anahtar imhası (crypto-shredding) için yetersiz olabilir — bu gerekiyorsa KMS seçilir."),
         o('undecided', 'Henüz karar verilmedi', "Sağlayıcı seçimi bekliyor.", "Altyapı kararı netleşmediyse.", "Kural “karar bekliyor” olarak çıkar.",
           "Anahtar yönetim sağlayıcısı karar bekliyor; karar verilene kadar anahtar kodda, repoda ya da veritabanında tutulmaz."),
     ]},
    {'id': 'kms_region', 'section': 'db_engineering', 'after': 'kms_provider', 'type': 'select',
     'label': 'Anahtarların Tutulduğu Bölge', 'en': 'Key Region',
     'explanation': "Anahtar hizmetinin hangi bölgede çalışacağını belirler. Türkiye dışı bölgede kişisel veriyi çözen anahtar tutulması yurt dışı aktarım değerlendirmesi gerektirebilir.",
     'scenario': "KMS ya da kasa seçildiyse.", 'example': "AB bölgesi seçildi; Hizmet Kaydı'nda KMS satırının bölgesi AB.",
     'rule': "Şifreleme anahtarları {label} bölgesinde tutulur.", 'agents': [A_KEYM, A_KVKK],
     'showIf': [{'field': 'kms_provider', 'in': ['aws_kms', 'gcp_kms', 'azure_key_vault', 'hashicorp_vault', 'cf_secrets_only']}],
     'options': [
         o('eu', 'Avrupa Birliği', "AB'deki bir bölge.", "Veri AB'de işleniyorsa ya da GDPR kapsamındaysanız.", "Anahtarlar Frankfurt bölgesinde.",
           "Anahtar hizmetinin bölgesi AB'dir; yurt dışı aktarım dayanağı Hizmet Kaydı'nda belirtilir."),
         o('tr', 'Türkiye', "Sağlayıcının Türkiye'de bölgesi ya da şirket içi kurulum.", "Verinin yurt içinde kalması isteniyorsa; sağlayıcının Türkiye bölgesi olup olmadığı kontrol edilir.",
           "Vault şirketin Türkiye'deki sunucusunda.", "Anahtarlar Türkiye'de tutulur."),
         o('us', 'ABD', "ABD'deki bir bölge.", "Altyapının geri kalanı ABD'deyse.", "Anahtarlar ABD bölgesinde.",
           "Anahtar hizmetinin bölgesi ABD'dir; yurt dışı aktarım dayanağı Hizmet Kaydı'nda belirtilir."),
     ]},
    {'id': 'kms_separate_account', 'section': 'db_engineering', 'after': 'kms_region', 'type': 'boolean',
     'label': 'Anahtarlar Ayrı Hesapta', 'en': 'Keys in Separate Account',
     'explanation': "Anahtar hizmetinin uygulama ve veritabanından ayrı bir bulut hesabında / projesinde tutulup tutulmayacağını belirler.",
     'scenario': "Veritabanı ya da uygulama hesabı ele geçirilirse anahtarlara da erişilmesin isteniyorsa.",
     'example': "Anahtarlar ayrı güvenlik hesabında; uygulamanın yalnız şifre çözme izni var, anahtar silme izni yok.",
     'rule': "Şifreleme anahtarlarının uygulama ve veritabanından ayrı bir hesapta / projede tutulması {booltext}.", 'agents': [A_KEYM, A_CLOUD],
     'showIf': [{'field': 'kms_provider', 'in': ['aws_kms', 'gcp_kms', 'azure_key_vault', 'hashicorp_vault']}],
     'yes': {'scenario': "Hassas kişisel veri şifreleniyorsa.", 'example': "Uygulama hesabı sızsa bile anahtar politikası ayrı hesapta."},
     'no': {'scenario': "Küçük, düşük riskli projeler.", 'example': "Anahtarlar uygulamayla aynı hesapta, ayrı IAM rolüyle."}},
    # ---------------- B12 — yapay zekâ sağlayıcısı ----------------
    {'id': 'ai_provider', 'section': 'stack', 'after': 'forbidden_tech', 'type': 'select',
     'label': 'Yapay Zekâ Sağlayıcısı', 'en': 'AI Provider',
     'explanation': "Sitedeki canlı destek / yapay zekâ sohbet modülünün hangi dil modeli sağlayıcısını kullanacağını belirler. Seçilen sağlayıcı Hizmet Kaydı'na da girilmelidir.",
     'scenario': "Ek Modüller'de “Canlı destek ve AI sohbet” seçiliyse.",
     'example': "Anthropic seçildi; sohbet yanıtları Claude ile üretiliyor, Hizmet Kaydı'nda Anthropic satırı “veri işleyen” olarak duruyor.",
     'rule': "Yapay zekâ sohbet modülünde {label} kullanılır.", 'agents': [A_SWE, A_KVKK, A_APPSEC],
     'showIf': [{'field': 'modules_extra', 'in': ['support_ai']}],
     'options': [
         o('workers_ai', 'Cloudflare Workers AI', "Cloudflare ağında çalışan açık modeller.", "Altyapı Cloudflare'deyse ve açık modeller yeterliyse.", "Sohbet Workers AI ile, ayrı anahtar yok.",
           "Modeller Cloudflare Workers AI üzerinden çağrılır."),
         o('openai', 'OpenAI', "OpenAI API.", "GPT modelleri gerekiyorsa.", "Sohbet OpenAI API'siyle.", "Modeller OpenAI API üzerinden çağrılır."),
         o('anthropic', 'Anthropic (Claude)', "Anthropic API.", "Claude modelleri gerekiyorsa.", "Sohbet Claude ile.", "Modeller Anthropic API üzerinden çağrılır."),
         o('azure_openai_eu', 'Azure OpenAI (AB bölgesi)', "OpenAI modelleri Azure'un AB bölgesinde.", "Verinin AB'de işlenmesi isteniyorsa.", "Sohbet Azure OpenAI'nin AB kaynağında.",
           "Modeller Azure OpenAI'nin AB bölgesindeki kaynağından çağrılır."),
         o('mistral', 'Mistral AI', "Fransız sağlayıcı Mistral.", "AB merkezli sağlayıcı tercih ediliyorsa.", "Sohbet Mistral modelleriyle.", "Modeller Mistral AI API üzerinden çağrılır."),
         o('google_vertex_eu', 'Google Vertex AI (AB bölgesi)', "Gemini modelleri Vertex AI'nin AB bölgesinde.", "Altyapı Google Cloud'daysa ve AB bölgesi isteniyorsa.", "Sohbet Vertex AI AB bölgesinde.",
           "Modeller Google Vertex AI'nin AB bölgesinden çağrılır."),
         o('later', 'Sonra karar verilecek', "Sağlayıcı seçimi bekliyor.", "Modül sonraki aşamadaysa.", "Kural “karar bekliyor” olarak çıkar.",
           "Yapay zekâ sağlayıcısı karar bekliyor; seçilene kadar sohbet modülü bir sağlayıcıya bağlanmaz."),
     ]},
    {'id': 'ai_data_policy', 'section': 'stack', 'after': 'ai_provider', 'type': 'multiselect',
     'label': 'Yapay Zekâ Veri Kuralları', 'en': 'AI Data Policy',
     'explanation': "Dil modeline gönderilen verinin sınırlarını belirler.", 'scenario': "Sohbet modülü kullanıcı ya da şirket verisine erişiyorsa.",
     'example': "Kişisel veri istemden çıkarılıyor, şirket verisi yalnız o şirketin kullanıcısına gidiyor, istem kayıtları maskeli.",
     'rule': "Yapay zekâ sohbet modülünde veri kuralları: {labels}.", 'agents': [A_KVKK, A_APPSEC, A_DSEC],
     'showIf': [{'field': 'modules_extra', 'in': ['support_ai']}],
     'options': [
         o('no_pii_in_prompt', 'İstemde kişisel veri yok', "Ad, telefon, e-posta, kimlik no gibi veriler modele gönderilmeden çıkarılır ya da maskelenir.", "Genel sorulara yanıt veren asistan.",
           "“Siparişim nerede?” sorusunda sipariş numarası sunucuda çözülüyor, modele yalnız durum gidiyor.", "Modele gönderilen istemde kişisel veri bulunmaz; gerekiyorsa sunucuda maskelenir."),
         o('tenant_scoped_context', 'Bağlam yalnız kullanıcının şirketinden', "Arama ve bağlam yalnız kullanıcının kendi kiracısının verisinden.", "Çok kiracılı panellerde.",
           "A şirketinin kullanıcısı B şirketinin ilanını asistanda göremiyor.", "Modele verilen bağlam yalnız kullanıcının kendi kiracısının (şirketinin) verisinden alınır; kiracı kimliği sunucuda denetlenir."),
         o('no_training', 'Eğitimde kullanılmaz', "Sağlayıcı sözleşmesinde verinin model eğitiminde kullanılmayacağı teyit edilir.", "Bütün kurumsal kullanımlar.",
           "API sözleşmesinde eğitim dışı tutma maddesi var.", "Gönderilen veri sağlayıcı tarafından model eğitiminde kullanılmaz; bu, sağlayıcının sözleşme / ayarında teyit edilir."),
         o('eu_region', 'AB bölgesinde işleme', "Model çağrıları AB bölgesinde yapılır.", "Veri AB'de kalmalıysa.", "Azure OpenAI AB kaynağı kullanılıyor.",
           "Model çağrıları AB bölgesinde yapılır."),
         o('log_redaction', 'Kayıtlarda maskeleme', "İstem ve yanıt kayıtlarında kişisel veri maskelenir, kayıtlar sınırlı süre tutulur.", "Hata ayıklama için kayıt tutuluyorsa.",
           "Kayıtta e-posta “a***@***.com” olarak duruyor.", "İstem ve yanıt kayıtlarında kişisel veri maskelenir ve kayıtlar saklama süresi sonunda silinir."),
         o('human_handoff', 'İnsana devir', "Asistan çözemediğinde ya da kullanıcı isteyince konuşma bir çalışana devredilir.", "Destek ve satış sohbetleri.",
           "“Bir temsilciyle görüşmek istiyorum” deyince konuşma destek ekibine geçiyor.",
           "Kullanıcı istediğinde ya da asistan çözemediğinde konuşma bir çalışana devredilir; asistan kendini yapay zekâ olarak tanıtır."),
     ]},
    # ---------------- B29 — adım yükseltme ----------------
    {'id': 'stepup_actions', 'section': 'membership', 'after': 'member_2fa_methods', 'type': 'multiselect',
     'label': 'Yeniden Doğrulama İstenen İşlemler', 'en': 'Step-Up Actions',
     'explanation': "“Hassas işlemlerde zorunlu” seviyesi seçilen hesaplarda hangi işlemlerden önce ikinci doğrulama isteneceğini belirler.",
     'scenario': "İki Adımlı Doğrulama matrisinde en az bir satır “Hassas işlemlerde zorunlu” ise.",
     'example': "İlan fiyatı değiştirilirken ve ödeme yapılırken kod isteniyor; ilan görüntülerken istenmiyor.",
     'rule': "Şu işlemlerden önce ikinci doğrulama (step-up) istenir: {labels}.", 'agents': [A_AUTH, A_SWE],
     'showIf': [{'field': 'member_2fa', 'in': ['StepUp']}],
     'options': [
         o('price_owner', 'İlan fiyatı / sahiplik değişikliği', "Fiyat, sahip ya da yetkili değişikliği.", "İlan, ürün ya da içerik yayımlanan platformlar.", "Fiyat düşürülürken kod isteniyor.",
           "İlan / ürün fiyatı ve sahiplik değişikliğinden önce ikinci doğrulama istenir."),
         o('payment', 'Ödeme ve ödeme bilgisi', "Ödeme, kart ya da banka hesabı değişikliği.", "Ödeme alan ya da yapan hesaplar.", "IBAN değiştirilirken kod isteniyor.",
           "Ödemeden ve ödeme bilgisi değişikliğinden önce ikinci doğrulama istenir."),
         o('contact_change', 'E-posta / telefon değişikliği', "Hesabın kurtarma kanalları.", "Bütün üyelik sistemleri.", "Yeni e-posta kaydedilmeden önce kod isteniyor.",
           "E-posta ve telefon değişikliğinden önce ikinci doğrulama istenir; eski adrese bildirim gider."),
         o('crm_access', 'CRM erişimi', "Müşteri kayıtlarına giriş.", "Satış paneli olan platformlar.", "CRM sekmesi açılırken kod isteniyor (pencere süresi içinde bir kez).",
           "CRM'e girişte ikinci doğrulama istenir."),
         o('crm_bulk', 'Toplu CRM işlemi', "Toplu silme, dışa aktarma, atama.", "Satış paneli olan platformlar.", "500 kaydı toplu atarken kod isteniyor.",
           "Toplu CRM işlemlerinden önce ikinci doğrulama istenir."),
         o('campaign_send', 'Kampanya gönderimi', "Toplu e-posta / bildirim gönderimi.", "Pazarlama modülü olanlar.", "Kampanyayı gönder düğmesinde kod isteniyor.",
           "Kampanya gönderiminden önce ikinci doğrulama istenir."),
         o('api_key', 'API anahtarı oluşturma', "Entegrasyon anahtarı oluşturma / görüntüleme.", "Geliştirici erişimi olan platformlar.", "Yeni API anahtarı oluşturulurken kod isteniyor.",
           "API anahtarı oluşturma ve yenilemeden önce ikinci doğrulama istenir."),
         o('data_export', 'Verilerimi indir', "Kişisel verinin toplu indirilmesi.", "KVKK başvurusu ya da veri taşıma sunulan sistemler.", "Veri indirme bağlantısı istenirken kod isteniyor.",
           "Kişisel veri indirmeden önce ikinci doğrulama istenir."),
         o('account_delete', 'Hesap silme', "Hesabın kapatılması.", "Bütün üyelik sistemleri.", "Hesabı sil adımında kod isteniyor.",
           "Hesap silmeden önce ikinci doğrulama istenir."),
         o('role_change', 'Rol / yetki değişikliği', "Kurum içinde kullanıcıya rol verme.", "Kurum hesapları olan platformlar.", "Çalışana yönetici rolü verilirken kod isteniyor.",
           "Rol ve yetki değişikliğinden önce ikinci doğrulama istenir."),
     ]},
    {'id': 'stepup_window_min', 'section': 'membership', 'after': 'stepup_actions', 'type': 'number',
     'label': 'Yeniden Doğrulama Geçerlilik Süresi', 'en': 'Step-Up Window',
     'explanation': "İkinci doğrulamadan sonra kaç dakika boyunca başka hassas işlemde yeniden kod istenmeyeceğini belirler.",
     'scenario': "Yeniden doğrulama istenen işlemler seçildiyse.", 'example': "10 dakika: kod girildikten sonra 10 dakika içindeki ikinci fiyat değişikliğinde kod istenmez.",
     'rule': "Yeniden doğrulamanın geçerlilik süresi {value}; süre dolunca hassas işlemde yeniden doğrulama istenir.", 'agents': [A_AUTH],
     'showIf': [{'field': 'member_2fa', 'in': ['StepUp']}], 'unit': 'dk', 'min': 1, 'max': 60, 'default': 10},
    {'id': 'remember_device_days', 'section': 'membership', 'after': 'stepup_window_min', 'type': 'number',
     'label': 'Güvenilir Cihazı Hatırlama Süresi', 'en': 'Remember Device Days',
     'explanation': "“Bu cihazı hatırla” seçildiğinde ikinci doğrulamanın kaç gün boyunca istenmeyeceğini belirler. 0 yazılırsa cihaz hatırlanmaz.",
     'scenario': "İki adımlı doğrulama kullanılıyorsa.", 'example': "30 gün: aynı tarayıcıdan girişte 30 gün boyunca kod istenmez; parola değişince hatırlama iptal edilir.",
     'rule': "Güvenilir cihaz {value} boyunca hatırlanır; parola ya da iki adımlı doğrulama ayarı değişince bütün hatırlanan cihazlar iptal edilir.", 'agents': [A_AUTH],
     'showIf': [{'field': 'member_2fa', 'in': ['Optional', 'StepUp', 'Required']}], 'unit': 'gün', 'min': 0, 'max': 365, 'default': 30},
    # ---------------- B38 — kimlik doğrulama ----------------
    {'id': 'auth_plugins', 'section': 'auth', 'after': 'auth_provider', 'type': 'multiselect',
     'label': 'Better Auth Eklentileri', 'en': 'Better Auth Plugins',
     'explanation': "Better Auth'ta hangi eklentilerin kullanılacağını belirler.", 'scenario': "Kimlik Doğrulama Yöntemi “Better Auth” ise.",
     'example': "organization, two-factor ve passkey eklentileri açık.",
     'rule': "Better Auth'ta şu eklentiler kullanılır: {labels}.", 'agents': [A_AUTH, A_SWE],
     'showIf': [{'field': 'auth_provider', 'in': ['Better Auth']}],
     'options': [
         o('organization', 'Organization (kurum, üye, rol, davet)', "Kurum hesapları, üyelik ve davet.", "Şirket hesapları olan platformlar.", "Şirket yöneticisi çalışan davet ediyor.",
           "Kurum, üyelik, rol ve davet işlemleri organization eklentisiyle yapılır; rol denetimi sunucuda yapılır."),
         o('two_factor', 'Two-factor (TOTP, yedek kodlar)', "Doğrulama uygulaması ve yedek kodlar.", "İki adımlı doğrulama kullanılıyorsa.", "Hesap ayarlarında QR kodu.",
           "İki adımlı doğrulama two-factor eklentisiyle yapılır."),
         o('passkey', 'Passkey', "Parmak izi / yüz tanımayla giriş (WebAuthn).", "Parolasız giriş isteniyorsa.", "“Passkey ile giriş” düğmesi.", "Passkey girişi passkey eklentisiyle yapılır."),
         o('phone_number', 'Phone number (telefonla giriş)', "Telefon numarası ve tek kullanımlık kodla giriş.", "Telefonla giriş sunuluyorsa.", "Numara girilir, kod gelir.",
           "Telefonla giriş phone-number eklentisiyle yapılır."),
         o('social', 'Sosyal sağlayıcılar', "Google, Apple … ile giriş.", "Sosyal giriş sunuluyorsa.", "“Google ile devam et”.", "Sosyal giriş Better Auth'un sosyal sağlayıcı yapılandırmasıyla yapılır."),
         o('oidc_provider', 'OAuth / OIDC sağlayıcısı (OAuth Provider)', "Uygulamanın başka uygulamalara kimlik sağlayıcı olması (OAuth 2.1 + OpenID Connect).", "İş ortaklarına ya da mobil uygulamaya kimlik sağlanacaksa.",
           "İş ortağının uygulaması “Platform hesabıyla giriş yap” düğmesini kullanıyor.", "Uygulama OAuth Provider eklentisiyle OAuth 2.1 / OpenID Connect sağlayıcısı olur; istemciler kayıtlı ve kapsamları sınırlıdır."),
         o('admin', 'Admin (kullanıcı yönetimi)', "Yöneticinin kullanıcıları yasaklaması, rol vermesi, oturumlarını kapatması.", "Yönetim paneli varsa.", "Yönetici şüpheli hesabı askıya alıyor.",
           "Kullanıcı yönetimi admin eklentisiyle yapılır; yalnız yönetici rolü kullanabilir."),
         o('multi_session', 'Multi-session (birden çok hesap)', "Aynı tarayıcıda birden çok hesapla oturum.", "Birden çok şirkette çalışan kullanıcılar.", "Hesap değiştir menüsü.",
           "Aynı tarayıcıda birden çok oturum multi-session eklentisiyle yönetilir."),
     ]},
    {'id': 'auth_realms', 'section': 'auth', 'after': 'auth_plugins', 'type': 'select',
     'label': 'Kimlik Alanları (Üye ve Personel)', 'en': 'Auth Realms',
     'explanation': "Üyeler ile platform personelinin aynı kimlik sisteminde mi, ayrı alanlarda mı doğrulanacağını belirler.",
     'scenario': "Yönetim panelini kullanan personel ile siteye üye olan kullanıcılar birlikte varsa.",
     'example': "İki alan: üyeler Better Auth ile, personel kurumsal kimlikle ve Cloudflare Access arkasından giriyor.",
     'rule': "Kimlik doğrulama alanı: {label}.", 'agents': [A_AUTH, A_APPSEC],
     'options': [
         o('single', 'Tek alan', "Üye ve personel aynı kimlik sisteminde, rol ile ayrılır.", "Küçük ekip, basit yönetim paneli.", "Personel de üye tablosunda, yönetici rolüyle.",
           "Üye ve personel aynı kimlik sisteminde doğrulanır; personel yetkileri rol ile verilir ve personel hesaplarında iki adımlı doğrulama zorunludur."),
         o('members_and_staff', 'İki alan: üyeler ve personel ayrı', "Personel ayrı kimlik sistemiyle ve ayrı ağ geçidinden girer.", "Yönetim paneli hassas veri barındırıyorsa.",
           "Üye hesabı ele geçirilse bile yönetim paneline giriş yolu yok.",
           "Üyeler ve personel ayrı kimlik alanlarında doğrulanır; bir üye hesabı personel yetkisi alamaz, personel girişi ayrı ağ geçidinden yapılır."),
     ]},
    {'id': 'staff_gateway', 'section': 'auth', 'after': 'auth_realms', 'type': 'select',
     'label': 'Personel Erişim Ağ Geçidi', 'en': 'Staff Access Gateway',
     'explanation': "Yönetim paneline personelin hangi ağ düzeyi kontrolden geçerek ulaşacağını belirler.",
     'scenario': "Yönetim paneli internete açıksa.", 'example': "Cloudflare Access: panel adresine gidince önce kurumsal kimlikle doğrulama isteniyor.",
     'rule': "Yönetim paneline personel erişimi {label} üzerinden yapılır.", 'agents': [A_APPSEC, A_DEVOPS],
     'options': [
         o('cloudflare_access', 'Cloudflare Access (Zero Trust)', "Panelin önünde kimlik doğrulayan ağ geçidi.", "Altyapı Cloudflare'deyse.", "Panel adresi önce Access giriş ekranını açıyor.",
           "Yönetim paneli Cloudflare Access arkasındadır; erişim kurumsal kimlik ve cihaz koşullarıyla verilir, uygulama Access'in imzalı başlığını doğrular."),
         o('ip_allowlist', 'IP izin listesi', "Yalnız ofis / VPN IP'lerinden erişim.", "Sabit IP'li ofis.", "Evden erişim VPN'e bağlanınca açılıyor.",
           "Yönetim paneline yalnız izin listesindeki IP adreslerinden erişilir."),
         o('vpn', 'VPN', "Panel yalnız VPN içinden erişilebilir.", "Kurumsal VPN varsa.", "Panel adresi VPN dışında açılmıyor.", "Yönetim paneli yalnız VPN içinden erişilebilir."),
         o('none', 'Ek ağ geçidi yok', "Panel yalnız uygulama girişiyle korunur.", "Düşük riskli küçük siteler.", "Panel herkese açık adreste, giriş ekranıyla.",
           "Yönetim paneli için ek ağ geçidi yoktur; iki adımlı doğrulama, hız sınırı ve denetim kaydı zorunludur."),
     ]},
    # ---------------- B45 — kaynak kontrolü ve CI ----------------
    {'id': 'scm_plan', 'section': 'source', 'after': 'scm_provider', 'type': 'select',
     'label': 'GitHub Planı', 'en': 'GitHub Plan',
     'explanation': "Kullanılan GitHub planını belirler; özel depolarda bazı güvenlik ve yayın özellikleri plana bağlıdır ve plan yetmiyorsa ilgili kararlarda uyarı çıkar.",
     'scenario': "Kaynak Kontrolü GitHub ise.", 'example': "Team planı: özel depoda dal koruması ve kural setleri var; ortam onaylayıcısı yok.",
     'rule': "GitHub planı: {label}.", 'agents': [A_DEVOPS],
     'showIf': [{'field': 'scm_provider', 'in': ['GitHub']}],
     'options': [
         o('free', 'Free', "Ücretsiz plan.", "Herkese açık depo ya da çok küçük ekip.", "Özel depoda dal koruması yok.",
           "GitHub Free: kural setleri ve korumalı dallar yalnız herkese açık depoda; ortam onaylayıcısı ve bekleme süresi yalnız herkese açık depoda; özel depoda gizli anahtar taraması yok."),
         o('pro', 'Pro', "Bireysel ücretli plan.", "Tek geliştirici, özel depo.", "Özel depoda dal koruması var.",
           "GitHub Pro: özel depoda kural setleri ve korumalı dallar var; ortam onaylayıcısı ve bekleme süresi yalnız herkese açık depoda."),
         o('team', 'Team', "Ekip planı.", "Kurum hesabı, birkaç geliştirici.", "Özel depoda dal koruması ve kural seti var.",
           "GitHub Team: özel depoda kural setleri ve korumalı dallar var; ortam onaylayıcısı ve bekleme süresi yalnız herkese açık depoda; özel kurum deposunda gizli anahtar taraması GitHub Secret Protection ile."),
         o('enterprise', 'Enterprise', "Kurumsal plan.", "Büyük kurum, denetim gereksinimi.", "Ortam onaylayıcısı özel depoda da var.",
           "GitHub Enterprise: özel depoda kural setleri, korumalı dallar, ortam onaylayıcısı ve bekleme süresi var; gizli anahtar taraması GitHub Secret Protection ile."),
     ]},
    {'id': 'commit_signing', 'section': 'source', 'after': 'branch_strategy', 'type': 'select',
     'label': 'Commit İmzalama', 'en': 'Commit Signing',
     'explanation': "Commit'lerin imzalanıp imzalanmayacağını ve yöntemini belirler.", 'scenario': "Kimin hangi değişikliği yaptığının kanıtlanması gerekiyorsa.",
     'example': "SSH anahtarıyla imzalı commit'ler GitHub'da “Verified” görünüyor.",
     'rule': "Commit imzalama: {label}.", 'agents': [A_DEVOPS, A_APPSEC],
     'options': [
         o('ssh', 'SSH anahtarıyla', "Var olan SSH anahtarıyla imzalama.", "Kurulumu kolay imzalama isteniyorsa.", "git config gpg.format ssh.",
           "Commit'ler SSH anahtarıyla imzalanır; ana dala imzasız commit kabul edilmez (planın izin verdiği yerde kural setiyle)."),
         o('gpg', 'GPG anahtarıyla', "Klasik GPG imzası.", "Kurumda GPG anahtarları zaten varsa.", "Commit'ler GPG ile imzalı.",
           "Commit'ler GPG anahtarıyla imzalanır; ana dala imzasız commit kabul edilmez."),
         o('none', 'İmzalama yok', "Commit'ler imzalanmaz.", "Tek kişilik ya da düşük riskli projeler.", "Commit'ler imzasız.", "Commit imzalama kullanılmaz."),
     ]},
    {'id': 'commit_scopes', 'section': 'source', 'after': 'commit_signing', 'type': 'text',
     'label': 'Commit Kapsamları', 'en': 'Commit Scopes',
     'explanation': "Commit mesajlarında kullanılacak kapsam adlarının listesi (ör. Conventional Commits'teki “feat(ilan): …” parantez içi).",
     'scenario': "Commit mesaj standardı kapsam kullanıyorsa.", 'example': "ilan, crm, panel, odeme, altyapi",
     'rule': "Commit mesajlarında yalnız şu kapsamlar kullanılır: {value}.", 'agents': [A_DEVOPS],
     'placeholder': 'ör. ilan, crm, panel, odeme, altyapi'},
    {'id': 'ci_workflows', 'section': 'source', 'after': 'ci_provider', 'type': 'multiselect',
     'label': 'CI İş Akışları', 'en': 'CI Workflows',
     'explanation': "Sürekli entegrasyonda hangi iş akışlarının kurulacağını belirler.", 'scenario': "CI/CD kullanılıyorsa.",
     'example': "Her PR'da test, ana dala birleşince test ortamına yayın, etiketle sürüm yayını.",
     'rule': "Şu CI iş akışları kurulur: {labels}.", 'agents': [A_DEVOPS],
     'options': [
         o('pr', 'PR kontrolleri', "Her pull request'te tip denetimi, lint, test, derleme.", "Bütün projeler.", "PR'da kırmızı test birleştirmeyi engelliyor.",
           "Her pull request'te kalite kapısındaki kontroller çalışır; başarısız kontrol birleştirmeyi engeller."),
         o('main_staging', 'Ana dal → test ortamı', "Ana dala birleşince test (staging) ortamına otomatik yayın.", "Test ortamı varsa.", "Birleşmeden 5 dakika sonra staging güncel.",
           "Ana dala birleşen her değişiklik test ortamına otomatik yayınlanır."),
         o('nightly', 'Gece işleri', "Uzun testler, bağımlılık taraması, yedek denetimi.", "Uzun süren kontroller varsa.", "Her gece bağımlılık güvenlik taraması.",
           "Uzun süren testler ve taramalar her gece çalışır; sonuç bildirilir."),
         o('release_tag', 'Etiketle sürüm yayını', "Sürüm etiketi (tag) atılınca üretime yayın.", "Üretim yayını kontrollü yapılacaksa.", "v1.4.0 etiketi üretime yayın başlatıyor.",
           "Üretime yayın yalnız sürüm etiketiyle başlar; etiket biçimi Sürüm Etiketi Biçimi'nde tanımlıdır."),
         o('mobile', 'Mobil derleme', "Mobil uygulama derlemesi ve mağaza yüklemesi.", "Mobil uygulama varsa.", "Etiketle TestFlight'a yükleme.", "Mobil uygulama derlemesi ve test dağıtımı CI'da yapılır."),
         o('cleanup', 'Temizlik işleri', "Eski önizleme ortamları, artefaktlar ve önbelleklerin silinmesi.", "Önizleme ortamı açılıyorsa.", "Kapanan PR'ın önizleme ortamı siliniyor.",
           "Kapanan PR'ların önizleme ortamları ve eski artefaktlar düzenli silinir."),
     ]},
    {'id': 'release_tag_format', 'section': 'source', 'after': 'ci_workflows', 'type': 'text',
     'label': 'Sürüm Etiketi Biçimi', 'en': 'Release Tag Format',
     'explanation': "Üretim yayınını başlatan sürüm etiketinin biçimi.", 'scenario': "Etiketle sürüm yayını seçildiyse.", 'example': "v1.4.0 (anlamsal sürümleme)",
     'rule': "Sürüm etiketleri {value} biçimindedir.", 'agents': [A_DEVOPS],
     'showIf': [{'field': 'ci_workflows', 'in': ['release_tag']}], 'placeholder': 'ör. vMAJOR.MINOR.PATCH (v1.4.0)'},
    # ---------------- B41 — saklama tablosu ve GDPR temsilcisi ----------------
    {'id': 'gdpr_representative', 'section': 'privacy', 'after': 'privacy_regime', 'type': 'select',
     'label': 'GDPR Temsilcisi (AB Temsilcisi)', 'en': 'GDPR EU Representative',
     'explanation': "AB'de yerleşik olmayan ama AB'deki kişilere mal / hizmet sunan ya da onların davranışını izleyen işletmenin GDPR m. 27 kapsamında AB'de temsilci atayıp atamayacağını belirler.",
     'scenario': "Gizlilik rejimlerinde GDPR seçiliyse.", 'example': "Hukuk birimi karar verecek: kural “hukuk birimiyle değerlendirilir” olarak çıkar.",
     'rule': "GDPR temsilcisi: {label}.", 'agents': [A_KVKK],
     'showIf': [{'field': 'privacy_regime', 'in': ['GDPR']}],
     'options': [
         o('required', 'Atanacak', "AB'de temsilci atanır, iletişim bilgisi gizlilik politikasında yazılır.", "AB'deki kişilere düzenli hizmet sunuluyorsa.",
           "Gizlilik politikasında AB temsilcisinin adresi var.", "AB temsilcisi atanır ve iletişim bilgisi gizlilik politikasında yayımlanır."),
         o('not_required', 'Gerekmiyor', "Temsilci yükümlülüğü yok.", "AB'de yerleşik işletme ya da GDPR m. 27/2 istisnası.", "Temsilci yok.",
           "GDPR temsilcisi atanmaz; gerekçesi uyum kayıtlarında yazılıdır."),
         o('legal_to_decide', 'Hukuk birimi karar verecek', "Karar bekliyor.", "Kapsam belirsizse.", "Kural “karar bekliyor” olarak çıkar.",
           "GDPR temsilcisi gerekip gerekmediği hukuk birimiyle değerlendirilir; karar verilene kadar AB'ye yönelik pazarlama başlatılmaz."),
     ]},
    {'id': 'retention_schedule', 'section': 'privacy', 'after': 'privacy_retention', 'type': 'records',
     'label': 'Saklama Süreleri Tablosu', 'en': 'Retention Schedule',
     'explanation': "Her veri türünün ne kadar saklanacağı, dayanağı ve süre sonunda nasıl imha edileceği tek tabloda tutulur; saklama süresine değinen bütün kurallar bu tabloya başvurur (notlarda [[retention_schedule]] yazın).",
     'scenario': "Kişisel veri işleyen bütün projeler; saklama süresi birden çok notta yazılıyorsa özellikle.",
     'example': "Denetim kayıtları — 2 yıl — iç politika — silme; Fatura — 10 yıl — VUK / TTK — kısıtlı arşiv.",
     'rule': "Saklama süreleri tablosu: {rows}. Bir verinin saklama süresi yalnız bu tablodan alınır; süre sonunda tablodaki yöntemle imha edilir ve imha kaydı tutulur.",
     'agents': [A_KVKK, A_DSEC],
     'columns': [
         {'id': 'data_type', 'label': 'Veri türü', 'type': 'text', 'placeholder': 'ör. Denetim kayıtları'},
         {'id': 'period', 'label': 'Süre', 'type': 'text', 'placeholder': 'ör. 2 yıl'},
         {'id': 'basis', 'label': 'Dayanak', 'type': 'text', 'placeholder': 'ör. VUK m. 253, iç politika'},
         {'id': 'disposal', 'label': 'İmha yöntemi', 'type': 'select', 'options': [
             {'value': 'delete', 'label': 'Silme'}, {'value': 'anonymize', 'label': 'Anonimleştirme'},
             {'value': 'crypto_shred', 'label': 'Anahtar imhası (crypto-shredding)'}, {'value': 'restricted_archive', 'label': 'Kısıtlı arşiv'}]},
         {'id': 'source', 'label': 'Kaynak karar', 'type': 'text', 'placeholder': 'ör. Denetim Kaydı (approval_audit)'},
     ],
     'addLabel': 'Veri türü ekle'},
]

OPTION_ADD = [
    {'field': 'auth_provider', 'after': 'Cloudflare Access', 'option': o('Better Auth', 'Better Auth',
        "TypeScript için açık kaynak kimlik doğrulama kütüphanesi; kurum, iki adımlı doğrulama, passkey ve telefon girişi eklentileri var.",
        "Kimlik verisinin kendi veritabanınızda kalması ve eklentilerle genişletme isteniyorsa.", "Better Auth + organization eklentisiyle şirket hesapları.",
        "Kimlik doğrulama Better Auth ile kendi veritabanında yapılır; kullanılan eklentiler Better Auth Eklentileri kararındadır.")},
    {'field': 'auth_provider', 'after': 'Better Auth', 'option': o('Lucia', 'Lucia (kullanımdan kalktı)',
        "Lucia Mart 2025'te kütüphane olarak kullanımdan kaldırıldı; site artık oturum yönetimini kendiniz yazmanız için öğrenme kaynağıdır.",
        "Yalnız var olan Lucia projeleri; yeni projede önerilmez.", "Eski projede Lucia'nın oturum mantığı kendi koduna taşınıyor.",
        "Lucia kullanımdan kalktığı için yeni bağımlılık olarak eklenmez; oturum yönetimi Lucia'nın yayımladığı tek dosyalık örnek esas alınarak projenin kendi kodunda yazılır.")},
    {'field': 'auth_provider', 'after': 'Lucia', 'option': o('Keycloak', 'Keycloak',
        "Açık kaynak kimlik ve erişim yönetimi sunucusu (OIDC / SAML).", "Kendi sunucunuzda kurumsal SSO gerekiyorsa.", "Personel Keycloak üzerinden SSO ile giriyor.",
        "Kimlik doğrulama Keycloak ile OIDC üzerinden yapılır; Keycloak güncel tutulur ve yönetici konsolu internete kapalıdır.")},
    {'field': 'auth_provider', 'after': 'Keycloak', 'option': o('Ory', 'Ory',
        "Açık kaynak / yönetilen kimlik hizmetleri (Kratos, Hydra).", "API öncelikli, ölçeklenebilir kimlik altyapısı isteniyorsa.", "Kayıt ve giriş akışları Ory Kratos ile.",
        "Kimlik doğrulama Ory ile yapılır.")},
    {'field': 'auth_provider', 'after': 'Ory', 'option': o('WorkOS', 'WorkOS',
        "Kurumsal SSO, dizin eşitleme ve kullanıcı yönetimi hizmeti.", "B2B üründe müşterilerin kendi SSO'suyla girişi gerekiyorsa.", "Müşteri şirket Okta'sıyla giriyor.",
        "Kimlik doğrulama WorkOS ile yapılır; kurumsal SSO bağlantıları kurum başına tanımlanır.")},
    {'field': 'auth_provider', 'after': 'WorkOS', 'option': o('Auth0', 'Auth0',
        "Okta'nın yönetilen kimlik doğrulama hizmeti.", "Yönetilen, hazır kimlik hizmeti isteniyorsa.", "Giriş ekranı Auth0 Universal Login.",
        "Kimlik doğrulama Auth0 ile yapılır.")},
]

FIELD_SET = [
    {'field': 'member_session', 'drop': ['options', 'showIf'], 'set': {
        'type': 'matrix', 'label': 'Oturum Süreleri', 'en': 'Session Lifetimes',
        'explanation': "Oturumların ne kadar süre açık kalacağını alan bazında belirler: boşta kalınca kaç dakikada kapanacağı, en uzun kaç saat süreceği ve “Beni hatırla” ile kaç gün hatırlanacağı. Projede olmayan alanın satırını boş bırakın.",
        'scenario': "Üyelik ya da yönetim paneli olan bütün projeler; hassas veriye erişen alanlarda süreler kısa tutulur.",
        'example': "Üye hesabı: boşta 60 dk, beni hatırla 30 gün; Yönetim paneli: boşta 15 dk, en uzun 8 saat, beni hatırla yok.",
        'rule': "Oturum süreleri: {rows}. Oturum çerezi HttpOnly, Secure ve SameSite olacak; girişte oturum kimliği yenilenecek, çıkış yapıldığında oturum sunucu tarafında da geçersiz kılınacaktır.",
        'rowHead': 'Alan',
        'rows': [
            {'id': 'account', 'label': 'Üye hesabı', 'desc': 'Sitedeki üye alanı (üyelik açıksa).'},
            {'id': 'panels', 'label': 'Paneller (CRM, pazarlama, kurum paneli)', 'desc': 'Kurum kullanıcılarının iş panelleri.'},
            {'id': 'admin', 'label': 'Yönetim paneli', 'desc': 'Platform personelinin yönetim paneli.'},
        ],
        'cols': [
            {'id': 'idle_min', 'label': 'Boşta kalınca kapanma', 'type': 'number', 'unit': 'dk', 'min': 1, 'max': 1440},
            {'id': 'absolute_h', 'label': 'En uzun oturum', 'type': 'number', 'unit': 'saat', 'min': 1, 'max': 8760},
            {'id': 'remember_days', 'label': 'Beni hatırla', 'type': 'number', 'unit': 'gün', 'min': 0, 'max': 400},
        ],
        'mxMigrate': ['account'],
        'mxMigrateMap': {'Short': {'idle_min': 30}, 'Standard': {'remember_days': 30}, 'Long': {'remember_days': 90}},
    }},
]

PART = {'fields_into': FIELDS_INTO, 'option_add': OPTION_ADD, 'field_set': FIELD_SET}
