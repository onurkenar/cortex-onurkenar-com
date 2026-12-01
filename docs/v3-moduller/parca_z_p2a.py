# -*- coding: utf-8 -*-
"""P2 maddeleri — 1. parti (2026-12-01, Cortex Geliştirme Talimatı §3: B1, B3, B7, B9; B4 ve B13 parca_ilan.py'de).
Dokümandan farklar:
- B1: modül alt bilgileri Ek Modüller'de seçilenler için sütunlu matris (module_profile, rowsFrom); "panel" metin (panel listesi projeye göre
  değişir); "phase" G8 gelene kadar basit seçim. Katman özellikleri CRM için (crm_tier_free / crm_tier_paid), yalnız Modül Profili'nde
  CRM "Ücretsiz + ücretli katman" iken (showIfAny + path).
- B3: corporate_idp (B8) henüz yok; "Workspace / M365 kullanılmıyor" uyarısı B8 ile bağlanacak. lms canlı ders için ayrı sağlayıcı listesi
  eklenmedi — toplantı hesap modeli iki modülde ortak.
- B7: font_hosting, type_scale, type_body_min eklenmedi — aynı kararlar var (Font Kaynağı ve Yükleme, Tipografi Ölçeği, Gövde Metni Boyutu);
  yalnız Kiril / Arapça fontu ve yazı birimi yeni. Google Fonts CDN'i "hepsi kendi sunucumuzdan" iken seçilemez (v26-global-rules HIDE).
- B9: alanlar Dil Yapısı çok dilli ya da dile hazır iken; Sağdan Sola Destek Diller'de Arapça varsa türetilir (çoklu seçimden derive)."""


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


A_SWE = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'
A_KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'
A_INT = 'poz:bilgi-teknolojileri:15.05/entegrasyon-ve-api-yonetimi/kidemli-entegrasyon-muhendisi'
A_SEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru'

MODS = [('ecommerce', 'E-Ticaret'), ('marketplace', 'Pazar yeri'), ('booking', 'Rezervasyon / Randevu'), ('lms', 'Eğitim (LMS)'), ('crm', 'CRM'),
        ('support_ai', 'Canlı destek ve AI sohbet'), ('community', 'Topluluk'), ('forum', 'Forum'), ('portal', 'Müşteri / Kullanıcı Portalı'),
        ('events', 'Etkinlik / Konferans'), ('listings', 'İlan / Listeleme'), ('career', 'Kariyer'), ('ticket', 'Destek talebi ve bilgi bankası'),
        ('survey', 'Anket ve geri bildirim'), ('subscription', 'Abonelik ve paketler'), ('consulting', 'Online danışmanlık'), ('certificates', 'Kurum sertifikaları'),
        ('notify', 'Bildirim merkezi'), ('mailing', 'E-posta aboneliği'), ('social_publish', 'Sosyal medya paylaşımı'), ('automation', 'Pazarlama otomasyonu'),
        ('einvoice', 'E-Fatura / E-Arşiv')]
SEL = lambda L: [{'value': v, 'label': l} for v, l in L]
CRM_FEAT = [('inbox', 'Talep kutusu'), ('contact_card', 'Kişi kartı'), ('single_pipeline', 'Tek huni'), ('notes_tasks', 'Not ve görev'), ('multi_pipeline', 'Çoklu huni'),
            ('lead_scoring', 'Lead puanlama'), ('mql_sql', 'MQL / SQL aşamaları'), ('assignment', 'Atama kuralları'), ('automation', 'Otomasyon'), ('quotes', 'Teklif'),
            ('advanced_reports', 'Gelişmiş rapor'), ('csv_import', 'CSV içe aktarma'), ('team_visibility', 'Ekip görünürlük kuralları')]
CRM_TIER = [[{'field': 'module_profile', 'path': 'crm.tier_model', 'in': ['freemium']}]]
MEET_ANY = [[{'field': 'cs_video', 'in': ['meet', 'zoom', 'teams', 'jitsi', 'manual']}], [{'field': 'lms_features', 'in': ['live']}]]
MULTI_LANG = [{'field': 'locales', 'in': ['Multi Language', 'Locale Ready']}]

FIELDS_INTO = [
    # ---------------- B1 ----------------
    {'id': 'module_profile', 'section': 'project', 'after': 'modules_extra', 'type': 'matrix', 'label': 'Modül Profili', 'en': 'Module Profile',
     'explanation': "Seçilen her ek modül için arayüzdeki adı, kod öneki, kime hizmet ettiği, ücret katmanı, yüzleri, bağlı olduğu panel ve aşaması. Satırlar Ek Modüller'de seçilenlerdir; aynı işi yapan iki modülün adı burada ayrıştırılır (ör. “Uzman Danışmanlık” ≠ “Gayrimenkul Danışmanı”).",
     'scenario': "Birden çok ek modül seçildiyse; özellikle modül hem platformun kendi işi hem üyelere sunulan hizmetse.",
     'example': "CRM: arayüz adı “Müşteri Yönetimi”, kod öneki crm_, üyelere hizmet, ücretsiz + ücretli katman, admin ve üye yüzü, Kurum Paneli, MVP.",
     'rule': "Modül profilleri: {rows}.", 'agents': [A_SWE],
     'rowHead': 'Modül', 'rowsFrom': 'modules_extra', 'rows': [{'id': v, 'label': l} for v, l in MODS],
     'cols': [
         {'id': 'display_name', 'label': 'Arayüz adı', 'type': 'text'},
         {'id': 'code_prefix', 'label': 'Kod öneki', 'type': 'text', 'placeholder': 'ör. advisory_'},
         {'id': 'audience', 'label': 'Kime', 'type': 'select', 'options': SEL([('internal', 'Platform içi'), ('member_service', 'Üyelere hizmet'), ('both', 'İkisi')])},
         {'id': 'tier_model', 'label': 'Katman modeli', 'type': 'select', 'options': SEL([('free', 'Ücretsiz'), ('paid', 'Ücretli'), ('freemium', 'Ücretsiz + ücretli katman')])},
         {'id': 'faces', 'label': 'Yüzler', 'type': 'multiselect', 'options': SEL([('admin', 'Admin yüzü'), ('member', 'Üye yüzü')])},
         {'id': 'panel', 'label': 'Panel', 'type': 'text', 'placeholder': 'ör. Kurum Paneli'},
         {'id': 'phase', 'label': 'Aşama', 'type': 'select', 'options': SEL([('mvp', 'MVP'), ('phase2', 'Faz 2'), ('phase3', 'Faz 3'), ('evaluate', 'Değerlendirilecek')])},
     ]},
    {'id': 'crm_tier_free', 'section': 'project', 'after': 'module_profile', 'type': 'multiselect', 'label': 'CRM — Ücretsiz Katman Özellikleri', 'en': 'CRM Free Tier Features',
     'explanation': "Modül Profili'nde CRM “Ücretsiz + ücretli katman” iken ücretsiz katmanda sunulacak özellikler.", 'scenario': "CRM üyelere katmanlı sunuluyorsa.",
     'example': "Ücretsiz: talep kutusu, kişi kartı, tek huni, not / görev.", 'rule': "CRM ücretsiz katmanı: {labels}.", 'agents': [A_SWE], 'showIfAny': CRM_TIER,
     'options': [o(v, l, "CRM özelliği: " + l.lower() + ".", "Ücretsiz katmanda sunulacaksa.", l + " ücretsiz kullanıcıda açık.") for v, l in CRM_FEAT]},
    {'id': 'crm_tier_paid', 'section': 'project', 'after': 'crm_tier_free', 'type': 'multiselect', 'label': 'CRM — Ücretli Katman Özellikleri', 'en': 'CRM Paid Tier Features',
     'explanation': "Ücretli katmanda ek olarak açılacak özellikler; yetki sunucuda paket bilgisinden denetlenir.", 'scenario': "CRM üyelere katmanlı sunuluyorsa.",
     'example': "Ücretli: çoklu huni, lead puanlama, atama kuralları, otomasyon, gelişmiş rapor.",
     'rule': "CRM ücretli katmanı: {labels}; katman yetkisi istemcide değil sunucuda, kurumun paket bilgisinden denetlenir.", 'agents': [A_SWE], 'showIfAny': CRM_TIER,
     'options': [o(v, l, "CRM özelliği: " + l.lower() + ".", "Ücretli katmanda sunulacaksa.", l + " yalnız ücretli pakette.") for v, l in CRM_FEAT]},
    # ---------------- B3 ----------------
    {'id': 'meeting_account_model', 'section': 'project', 'after': 'lms_features', 'type': 'select', 'label': 'Görüntülü Görüşme Hesap Modeli', 'en': 'Meeting Account Model',
     'explanation': "Danışmanlık görüşmelerinde ve canlı derslerde toplantının kimin hesabında açılacağını belirler.",
     'scenario': "Görüntülü Görüşme Altyapısı seçiliyse ya da Eğitim Özellikleri'nde canlı ders varsa.",
     'example': "Sağlayıcının kendi hesabı: danışman Google hesabını bir kez bağlıyor, randevu alınınca toplantı onun takviminde açılıyor.",
     'rule': "Görüntülü görüşmeler {label} ile açılır.", 'agents': [A_INT, A_KVKK], 'showIfAny': MEET_ANY,
     'options': [
         o('platform_workspace', 'Platformun kendi Workspace / M365 hesabı', "Toplantılar platformun kurumsal hesabında açılır.", "Platform Google Workspace ya da Microsoft 365 kullanıyorsa.", "Bütün görüşmeler platformun hesabında.",
           "Toplantılar platformun kurumsal Google Workspace / Microsoft 365 hesabında açılır; danışman / eğitmen bu hesaba konuk olarak katılır."),
         o('provider_own_oauth', 'Sağlayıcının kendi hesabı (OAuth)', "Danışman / eğitmen kendi hesabını OAuth ile bağlar, toplantı onun takviminde açılır.", "Sağlayıcılar kendi takvimini kullanıyorsa.", "Danışman Google hesabını bağladı.",
           "Toplantı danışmanın / eğitmenin kendi hesabında OAuth ile açılır; yalnız gereken kapsamlar istenir, bağlantı kullanıcı tarafından kaldırılabilir ve belirteçler şifreli saklanır."),
         o('manual_link', 'Elle bağlantı', "Sağlayıcı toplantı bağlantısını kendisi yapıştırır.", "Entegrasyon gerekmiyorsa.", "Danışman randevuya Zoom bağlantısını ekliyor.",
           "Toplantı bağlantısını sağlayıcı elle girer; bağlantı yalnız randevu taraflarına gösterilir."),
         o('embedded_sdk', 'Gömülü görüşme (SDK)', "Görüşme sitenin içinde, sağlayıcının SDK'sıyla.", "Görüşmenin site içinde kalması isteniyorsa.", "Görüşme sitedeki odada açılıyor.",
           "Görüşme sitenin içinde sağlayıcının SDK'sıyla açılır; oda yalnız randevu taraflarına açıktır."),
     ]},
    {'id': 'meeting_fallback', 'section': 'project', 'after': 'meeting_account_model', 'type': 'boolean', 'label': 'Elle Bağlantı Yedeği', 'en': 'Manual Link Fallback',
     'explanation': "Otomatik toplantı açılamazsa sağlayıcının bağlantıyı elle girebilmesi.", 'scenario': "Otomatik toplantı açılıyorsa.",
     'example': "Google bağlantısı koptu; danışman Meet bağlantısını elle yapıştırdı.",
     'rule': "Otomatik toplantı açılamazsa elle bağlantı yedeği {booltext}.", 'agents': [A_INT], 'showIfAny': MEET_ANY,
     'yes': {'scenario': "Görüşmenin kaçırılmaması önemliyse.", 'example': "Hata ekranında “Bağlantıyı elle gir” alanı."},
     'no': {'scenario': "Yalnız otomatik akış isteniyorsa.", 'example': "Hata olursa randevu ertelenir."}},
    {'id': 'meeting_recording', 'section': 'project', 'after': 'meeting_fallback', 'type': 'select', 'label': 'Görüşme Kaydı', 'en': 'Meeting Recording',
     'explanation': "Görüşmelerin kaydedilip kaydedilmeyeceğini belirler.", 'scenario': "Görüntülü görüşme varsa.", 'example': "Kapalı: kayıt düğmesi yok.",
     'rule': "Görüşme kaydı: {label}.", 'agents': [A_KVKK], 'showIfAny': MEET_ANY,
     'options': [
         o('off', 'Kapalı', "Görüşmeler kaydedilmez.", "Varsayılan; kişisel veri en aza indirilir.", "Kayıt düğmesi yok.", "Görüşmeler kaydedilmez."),
         o('both_consent', 'İki tarafın onayıyla', "Kayıt yalnız iki taraf da onaylarsa başlar.", "Eğitim içeriği tekrar izlenecekse.", "Kayıt isteği karşı tarafa onay olarak gidiyor.",
           "Kayıt yalnız iki taraf da onayladıktan sonra başlar; kayıt süresi ve erişim aydınlatma metninde yazılır."),
         o('host_choice', 'Toplantı sahibinin kararı', "Kaydı toplantı sahibi başlatır, katılımcı bilgilendirilir.", "Webinarlar.", "Kayıt başlayınca herkese bildirim.",
           "Kaydı toplantı sahibi başlatır; katılımcılar kayıt başlamadan bilgilendirilir."),
     ]},
    {'id': 'meeting_invitee_email', 'section': 'project', 'after': 'meeting_recording', 'type': 'select', 'label': 'Davetli E-postasının Takvime Eklenmesi', 'en': 'Invitee Email',
     'explanation': "Müşterinin / öğrencinin e-posta adresinin sağlayıcının takvim davetine eklenip eklenmeyeceğini belirler (adres sağlayıcıya görünür olur).",
     'scenario': "Toplantı sağlayıcının takviminde açılıyorsa.", 'example': "Onayla: müşteri “E-postam davete eklensin” kutusunu işaretlerse eklenir.",
     'rule': "Davetlinin e-posta adresi takvim davetine {label} eklenir.", 'agents': [A_KVKK], 'showIfAny': MEET_ANY,
     'options': [o('never', 'Hiç', "Adres eklenmez; bağlantı platform üzerinden iletilir.", "Gizlilik önemliyse.", "Davette yalnız danışman var.", None),
                 o('with_consent', 'Onayla', "Kullanıcı onay verirse eklenir.", "Önerilen yaklaşım.", "Onay kutusu işaretliyse eklenir.", None),
                 o('always', 'Her zaman', "Adres her davete eklenir.", "Kurum içi kullanım.", "Davette öğrencinin adresi var.", None)]},
    {'id': 'meeting_oauth_scopes', 'section': 'project', 'after': 'meeting_invitee_email', 'type': 'multiselect', 'label': 'İstenecek Google İzinleri', 'en': 'Meeting OAuth Scopes',
     'explanation': "Sağlayıcının hesabı bağlanırken istenecek Google izinleri; yalnız gerekenler seçilir.", 'scenario': "Hesap modeli sağlayıcının kendi hesabıysa.",
     'example': "calendar.events ve calendar.freebusy: toplantı açılıyor ve boş saatler okunuyor.",
     'rule': "Hesap bağlanırken yalnız şu Google izinleri istenir: {labels}.", 'agents': [A_INT, A_KVKK],
     'showIf': [{'field': 'meeting_account_model', 'in': ['provider_own_oauth']}],
     'options': [o('calendar.events', 'calendar.events', "Takvim etkinliği oluşturma ve düzenleme.", "Toplantı açılacaksa.", "Randevu takvime ekleniyor.", None),
                 o('calendar.freebusy', 'calendar.freebusy', "Yalnız dolu / boş bilgisi.", "Boş saatler gösterilecekse.", "Uygun saatler takvimden.", None),
                 o('drive.readonly', 'drive.readonly', "Drive dosyalarını okuma (ör. kayıtlar).", "Kayıtlar Drive'dan alınacaksa.", "Kayıt dosyası paylaşılıyor.", None)]},
    # ---------------- B7 ----------------
    {'id': 'font_cyrillic', 'section': 'brand', 'after': 'brand_type_rules', 'type': 'font', 'label': 'Kiril Yazı Tipi', 'en': 'Cyrillic Font',
     'explanation': "Ana yazı tipinde Kiril harfleri yoksa Rusça sayfalarda kullanılacak ikinci aile.", 'scenario': "Diller'de Rusça seçiliyse.",
     'example': "Urbanist Kiril içermiyor; Rusça sayfalarda Manrope kullanılıyor.",
     'rule': "Kiril yazı sistemi için {value} kullanılır; ana yazı tipiyle aynı ağırlıklar ve satır yüksekliği korunur.", 'agents': [A_SWE],
     'showIf': [{'field': 'mk_languages', 'in': ['ru']}]},
    {'id': 'font_arabic', 'section': 'brand', 'after': 'font_cyrillic', 'type': 'font', 'label': 'Arapça Yazı Tipi', 'en': 'Arabic Font',
     'explanation': "Arapça sayfalarda kullanılacak yazı tipi (sağdan sola).", 'scenario': "Diller'de Arapça seçiliyse.", 'example': "Arapça sayfalarda Noto Sans Arabic.",
     'rule': "Arapça yazı sistemi için {value} kullanılır; satır yüksekliği Arapça için ayrıca ayarlanır.", 'agents': [A_SWE],
     'showIf': [{'field': 'mk_languages', 'in': ['ar']}]},
    {'id': 'type_unit', 'section': 'brand', 'after': 'font_arabic', 'type': 'select', 'label': 'Yazı Boyutu Birimi', 'en': 'Type Unit',
     'explanation': "Yazı boyutlarının hangi birimle tanımlanacağını belirler.", 'scenario': "Bütün projeler.", 'example': "rem: kullanıcı tarayıcıda yazıyı büyütünce bütün metin birlikte büyüyor.",
     'rule': "Yazı boyutları {label} birimiyle tanımlanır.", 'agents': [A_SWE],
     'options': [o('rem', 'rem (önerilen)', "Kök yazı boyutuna göre; tarayıcı ayarına uyar.", "Bütün web projeleri.", "1rem = 16px varsayılan.",
                   "Yazı boyutları rem ile tanımlanır; kullanıcının tarayıcı yazı boyutu ayarına uyulur."),
                 o('px', 'px', "Sabit piksel.", "Tasarım dosyasıyla birebir eşleşme isteniyorsa.", "Gövde 16px.",
                   "Yazı boyutları px ile tanımlanır; tarayıcı yakınlaştırmasıyla birlikte ölçeklendiği test edilir."),
                 o('pt', 'pt', "Baskı birimi.", "Yalnız baskı / PDF çıktısında.", "PDF raporda 11pt.", "pt yalnız baskı ve PDF çıktısında kullanılır.")]},
    # ---------------- B9 ----------------
    {'id': 'default_locale_prefix', 'section': 'i18n', 'after': 'locale_rules', 'type': 'select', 'label': 'Varsayılan Dilin Adresi', 'en': 'Default Locale Prefix',
     'explanation': "Varsayılan dilin adreste önek alıp almayacağını belirler.", 'scenario': "Çok dilli sitelerde.", 'example': "Öneksiz: Türkçe /ilanlar, İngilizce /en/listings.",
     'rule': "Varsayılan dil adreste {label}.", 'agents': [A_SEO, A_SWE], 'showIf': MULTI_LANG,
     'options': [o('none', 'önek almaz', "Varsayılan dil kök adreste.", "Ana pazar tek dilse.", "/ilanlar Türkçe.", "Varsayılan dil önek almaz; diğer diller /en, /ru gibi önekle yayımlanır."),
                 o('prefixed', 'önek alır', "Bütün diller önekli.", "Diller eşit ağırlıktaysa.", "/tr/ilanlar ve /en/listings.", "Bütün diller önekle yayımlanır; kök adres tercih edilen dile yönlendirir.")]},
    {'id': 'panel_locale_mode', 'section': 'i18n', 'after': 'default_locale_prefix', 'type': 'select', 'label': 'Panellerde Dil Seçimi', 'en': 'Panel Locale Mode',
     'explanation': "Giriş yapılan panellerde dilin neye göre belirleneceği.", 'scenario': "Çok dilli sitede panel varsa.", 'example': "Kullanıcı ayarı: panel adresi öneksiz, dil profil ayarından.",
     'rule': "Panellerde dil {label}.", 'agents': [A_SWE], 'showIf': MULTI_LANG,
     'options': [o('url_prefix', 'adres önekinden alınır', "Panel adresinde dil öneki.", "Panel sayfaları paylaşılıyorsa.", "/en/panel.", None),
                 o('user_setting', 'kullanıcı ayarından alınır', "Dil profil ayarında; adres öneksiz.", "Önerilen; panel adresleri dile bağlı değil.", "Profil › Dil.", None),
                 o('browser', 'tarayıcı dilinden alınır', "Tarayıcı diline göre, kullanıcı değiştirebilir.", "Basit paneller.", "Tarayıcı Rusça ise panel Rusça.", None)]},
    {'id': 'translation_publish_policy', 'section': 'i18n', 'after': 'panel_locale_mode', 'type': 'matrix', 'label': 'Çeviri Yayın Politikası', 'en': 'Translation Publish Policy',
     'explanation': "İçerik türü başına çevirinin nasıl yayımlanacağını belirler. Hukuki metinler makine çevirisiyle yayımlanamaz (o hücre kilitli).",
     'scenario': "Çok dilli sitelerde.", 'example': "İlan: makine çevirisi etiketle; hukuki metin: yalnız onaylı çeviri; blog: çevrilmez.",
     'rule': "Çeviri yayın politikası: {rows}.", 'agents': [A_SEO, A_KVKK], 'showIf': MULTI_LANG, 'rowHead': 'İçerik türü',
     'rows': [{'id': v, 'label': l} for v, l in [('listing', 'İlan'), ('consultant_page', 'Danışman / profil sayfası'), ('category_location', 'Kategori / lokasyon'),
                                                ('blog', 'Blog'), ('legal', 'Hukuki metin'), ('faq', 'SSS')]],
     'options': [
         o('machine_auto_labeled', 'Makine çevirisi, etiketli', "Otomatik çevrilir, “makine çevirisi” etiketiyle yayımlanır.", "Çok sayıda kullanıcı içeriği.", "İlan altında “Otomatik çeviri” notu.",
           "Makine çevirisiyle yayımlanır ve sayfada “makine çevirisi” etiketi gösterilir; özgün dile bağlantı verilir."),
         o('approved_only', 'Yalnız onaylı çeviri', "Çeviri insan tarafından onaylanmadan yayımlanmaz.", "Hukuki ve kurumsal metinler.", "Gizlilik politikası çevirisi onay bekliyor.",
           "Yalnız onaylanmış çeviri yayımlanır; onaylanmamış dil sürümü gösterilmez."),
         o('not_translated', 'Çevrilmez', "Bu içerik yalnız özgün dilinde.", "Yerel içerik.", "Blog yalnız Türkçe.", "Çevrilmez; diğer dillerde gösterilmez ya da özgün dile yönlendirilir."),
     ], 'lockCells': {'legal': ['machine_auto_labeled']}},
    {'id': 'rtl_support', 'section': 'i18n', 'after': 'translation_publish_policy', 'type': 'boolean', 'label': 'Sağdan Sola (RTL) Destek', 'en': 'RTL Support',
     'explanation': "Arapça gibi sağdan sola yazılan dillerde sayfa yönünün çevrilmesi. Diller'de Arapça varsa kendiliğinden açılır.",
     'scenario': "Arapça ya da İbranice içerik varsa.", 'example': "Arapça sayfada dir=\"rtl\"; menü ve oklar ters yönde.",
     'rule': "Sağdan sola (RTL) destek {booltext}.", 'agents': [A_SWE],
     'derive': {'from': 'mk_languages', 'map': {'ar': True}},
     'yes': {'scenario': "Arapça içerik varsa.", 'example': "dir=\"rtl\", mantıksal CSS özellikleri (margin-inline-start)."},
     'no': {'scenario': "Yalnız soldan sağa diller.", 'example': "RTL stili yok."}},
    {'id': 'subdomain_locale', 'section': 'i18n', 'after': 'rtl_support', 'type': 'select', 'label': 'Alt Alan Adlarında Dil', 'en': 'Subdomain Locale',
     'explanation': "Alt alan adlarındaki (ör. kurum sayfaları) dil yapısı.", 'scenario': "Çok dilli sitede alt alan adı varsa.", 'example': "Ana siteyle aynı önek: abc.ornek.com/en.",
     'rule': "Alt alan adlarında dil: {label}.", 'agents': [A_SEO], 'showIf': MULTI_LANG,
     'options': [o('same_prefix', 'ana siteyle aynı önek yapısı', "Alt alan adında da /en, /ru önekleri.", "Alt alanlar çok dilli içerik sunuyorsa.", "abc.ornek.com/en.", None),
                 o('none', 'dil öneki yok', "Alt alan adı tek dilde.", "Alt alanlar tek dilliyse.", "abc.ornek.com yalnız Türkçe.", None)]},
]

PART = {'fields_into': FIELDS_INTO}
