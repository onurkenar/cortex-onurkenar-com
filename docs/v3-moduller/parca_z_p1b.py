# -*- coding: utf-8 -*-
"""P1 maddeleri — 2. parti (2026-12-01, Cortex Geliştirme Talimatı §3: B24, B26, B27, B40, B10, B5, B6).
Davranış (dinamik seçenek, satır süzgeci, taşıma, uyarılar, rol çipleri, otomatik ayrılmış adlar, anahtar etkinlik yıldızı) arayüzde:
docs/v26/v26-p1.js. CSS / UI Sistemi'nin (css_system) var olan seçenek metinleri css_system_options.json'dan (DATA'nın 2026-12-01 kopyası)
okunur; kimlik css_system kalır (kayıtlı seçimler ve öneri bağlantısı korunur), doküman kimliği css_framework'tür.

Dokümandan farklar:
- B24: cmp_provider eklenmedi — aynı karar var (Çerez / Onay Platformu, cookie_manager); OneTrust ve iubenda ona eklendi, "own" = Custom.
  analytics_primary seçenekleri Analitik Aracı'nda seçilenlerle sınırlanır (optionsFrom). Hotjar engellemesi Yasaklı Teknolojiler notunda
  Hotjar geçiyorsa uyarı olarak.
- B26: css_framework kimliği yerine css_system kaldı (etiket "CSS Yaklaşımı"); MUI ve shadcn/ui bileşen kütüphanesine taşındı;
  shadcn/ui'ye React Aria temeli de eklendi (ui.shadcn.com: Base UI, React Aria, Radix).
- B40: approval_scope matrise çevrilmedi (Onay modülü arayüzü onu liste olarak okur); ayrı approval_matrix (satırlar seçilen işlemler,
  rowsFrom). no_admin_bypass boolean eklenmedi — Roller ve Görevler Ayrılığı'nda aynı seçenek var.
- B6: brand_admin_location seçim değil metin (paneller projeye göre değişir); tenant_branding_scope white-label (B15) yerine çok
  kurumlu / çok kiracılı panel modeline bağlandı."""
import json, os

def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x

HERE = os.path.dirname(os.path.abspath(__file__))
CSS_OPTS = json.load(open(os.path.join(HERE, 'css_system_options.json'), encoding='utf-8'))

A_SWE = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'
A_AUTH = 'poz:siber-guvenlik:16.05/kimlik-dogrulama-ve-musteri-kimligi-guvenligi/kidemli-kimlik-dogrulama-uzmani'
A_APPSEC = 'poz:siber-guvenlik:16.06/guvenli-yazilim-gelistirme-yasam-dongusu/kidemli-uygulama-guvenligi-uzmani'
A_KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'
A_SOD = 'poz:uyum-risk:06.03/gorevler-ayriligi-ve-yetki-kontrolleri/gorevler-ayriligi-uzmani'
A_ICK = 'poz:uyum-risk:06.03/kontrol-tasarimi-ve-test/kidemli-ic-kontrol-uzmani'

MULTI = [{'field': 'panel_tenancy', 'in': ['multi_org', 'multi_tenant']}]
AT_OPTS = [o('GA4', 'Google Analytics 4', "Ana rapor ve hedefler GA4'te.", "GA4 seçiliyse.", "Dönüşüm hedefleri GA4 anahtar etkinliklerinden.", None),
           o('GTM', 'Google Tag Manager', "Etiket yöneticisi; ölçüm aracı değildir, ana araç seçilmemeli.", "Yalnız GTM'den rapor alınmaz.", "—", None),
           o('Search Console', 'Search Console', "Arama performansı.", "Yalnız organik arama raporlanıyorsa.", "Tıklama ve gösterim Search Console'dan.", None),
           o('Cloudflare Analytics', 'Cloudflare Analytics', "Çerezsiz, sunucu tarafı ziyaret ölçümü.", "Çerezsiz ölçüm yeterliyse.", "Ziyaret sayıları Cloudflare'den.", None),
           o('Microsoft Clarity', 'Microsoft Clarity', "Isı haritası ve oturum kaydı.", "Davranış analizi ana amaçsa.", "Tıklama haritaları Clarity'den.", None),
           o('Hotjar', 'Hotjar', "Isı haritası ve anket.", "Davranış analizi ana amaçsa.", "Hotjar raporları esas.", None),
           o('Plausible', 'Plausible', "Çerezsiz, gizlilik odaklı analitik.", "Basit, çerezsiz ölçüm yeterliyse.", "Ziyaret ve hedefler Plausible'da.", None),
           o('Other', 'Diğer', "Listede olmayan araç.", "Başka bir araç kullanılıyorsa.", "Not alanında araç adı yazılır.", None)]

GA4_NEW = [
    ('add_to_favorites', 'Favoriye ekleme — add_to_favorites', "Kullanıcı bir ilanı / ürünü favorilere ekler.", "İlan, ürün ya da içerik kaydetme özelliği varsa.", "Kalp simgesine basınca add_to_favorites (item_id ile) gönderilir."),
    ('save_search', 'Arama kaydetme — save_search', "Kullanıcı arama süzgecini kaydeder / bildirim açar.", "Kayıtlı arama ve bildirim özelliği varsa.", "“Bu aramayı kaydet” sonrası save_search."),
    ('compare_add', 'Karşılaştırmaya ekleme — compare_add', "Kaydı karşılaştırma listesine ekleme.", "Karşılaştırma özelliği varsa.", "“Karşılaştır” düğmesinde compare_add."),
    ('view_listing', 'İlan görüntüleme — view_listing', "İlan detay sayfası görüntülenir.", "İlan platformları.", "İlan sayfası açılınca view_listing (listing_id, kategori)."),
    ('view_project', 'Proje görüntüleme — view_project', "Proje / portföy detay sayfası.", "Proje sayfaları olan siteler.", "Proje sayfasında view_project."),
    ('virtual_tour_start', 'Sanal tur başlatma — virtual_tour_start', "360° ya da sanal tur başlatılır.", "Sanal tur sunuluyorsa.", "Tur oynatılınca virtual_tour_start."),
    ('listing_start', 'İlan vermeye başlama — listing_start', "İlan oluşturma akışının ilk adımı.", "Kullanıcıların ilan verdiği platformlar.", "“İlan ver” sihirbazı açılınca listing_start."),
    ('listing_publish', 'İlan yayımlama — listing_publish', "İlan başarıyla yayımlanır.", "İlan platformları.", "İlan onaylanıp yayına girince listing_publish."),
    ('seller_signup', 'Satıcı / ilan veren kaydı — seller_signup', "Satıcı ya da kurumsal ilan veren hesabı açılır.", "Satıcı / ilan veren kaydı ayrıysa.", "Kurumsal kayıt tamamlanınca seller_signup."),
    ('promotion_purchase', 'Öne çıkarma satın alma — promotion_purchase', "Ücretli öne çıkarma / doping satın alınır.", "Ücretli görünürlük satılıyorsa.", "Öne çıkarma ödemesi onaylanınca promotion_purchase (value, currency)."),
    ('crm_upgrade', 'Paket yükseltme — crm_upgrade', "Kurum paketi / CRM planı yükseltilir.", "Ücretli kurum paketleri varsa.", "Paket yükseltme ödemesi sonrası crm_upgrade."),
    ('booking_complete', 'Rezervasyon tamamlama — booking_complete', "Rezervasyon / randevu kesinleşir.", "Rezervasyon modülü varsa.", "Randevu onaylanınca booking_complete."),
    ('advisory_booking', 'Danışmanlık randevusu — advisory_booking', "Danışmanla görüşme randevusu alınır.", "Danışmanlık satışı varsa.", "Danışman takviminden saat seçilince advisory_booking."),
    ('event_register', 'Etkinlik kaydı — event_register', "Etkinliğe kayıt tamamlanır.", "Etkinlik modülü varsa.", "Kayıt formu kaydedilince event_register."),
    ('course_enroll', 'Kursa kayıt — course_enroll', "Kursa kayıt / satın alma.", "Eğitim modülü varsa.", "Kursa kayıt olunca course_enroll."),
    ('job_apply', 'İş başvurusu — job_apply', "İş ilanına başvuru gönderilir.", "Kariyer modülü varsa.", "Başvuru kaydedilince job_apply."),
]
GA4_ADD = []
prev = 'search'
for v, l, ex, sc, eg in GA4_NEW:
    ev = l.split('— ')[-1]
    GA4_ADD.append({'field': 'gg_ga4_events', 'after': prev, 'option': o(v, l, ex, sc, eg,
        "İşlem sunucuda başarıyla tamamlandıktan sonra %s olayı (kişisel veri olmadan, ilgili kayıt kimliğiyle) gönderilir." % ev)})
    prev = v

FIELDS_INTO = [
    # ---------------- B24 ----------------
    {'id': 'analytics_primary', 'section': 'analytics', 'after': 'analytics_tool', 'type': 'select', 'label': 'Ana Ölçüm Aracı', 'en': 'Primary Analytics Tool',
     'explanation': "Birden çok analitik aracı varsa raporların, hedeflerin ve karşılaştırmaların hangisine göre yapılacağını belirler. Seçenekler Analitik Aracı kararında seçilenlerdir.",
     'scenario': "Analitik Aracı'nda birden çok araç seçiliyse.", 'example': "GA4 ve Clarity seçili; ana araç GA4 — dönüşüm hedefleri GA4'ten raporlanır, Clarity yalnız ısı haritası için.",
     'rule': "Ana ölçüm aracı {label}; raporlar, hedefler ve dönüşüm sayıları bu araçtaki veriye göre değerlendirilir.", 'agents': [A_SWE],
     'optionsFrom': 'analytics_tool', 'options': AT_OPTS,
     'recommend': {'field': 'analytics_tool', 'map': {'GA4': ['GA4'], 'Plausible': ['Plausible'], 'Cloudflare Analytics': ['Cloudflare Analytics']}}},
    {'id': 'analytics_panel_policy', 'section': 'analytics', 'after': 'analytics_primary', 'type': 'select', 'label': 'Panellerde Ölçüm', 'en': 'Analytics in Panels',
     'explanation': "Giriş yapılan panellerde (CRM, kurum paneli, yönetim) ölçüm yapılıp yapılmayacağını ve hangi araçla yapılacağını belirler.",
     'scenario': "Panellerde kişisel ya da ticari veri görüntüleniyorsa.", 'example': "Yalnız birinci taraf: panelde üçüncü taraf etiket yok; kullanım ölçümü kendi sunucumuzda.",
     'rule': "Panellerde ölçüm: {label}.", 'agents': [A_KVKK, A_APPSEC],
     'options': [
         o('same_as_public', 'Herkese açık siteyle aynı', "Paneller de aynı araçlarla ölçülür.", "Panelde hassas veri yoksa.", "Panelde de GA4 etiketi var.",
           "Paneller herkese açık siteyle aynı araçlarla ölçülür; panelde URL'ye ya da olaya kişisel veri yazılmaz."),
         o('first_party_only', 'Yalnız birinci taraf ölçüm', "Panelde üçüncü taraf etiket / betik yüklenmez; ölçüm kendi sunucumuzda.", "Panelde müşteri ya da şirket verisi varsa.", "Panel kullanımı kendi olay tablomuzda.",
           "Panellerde üçüncü taraf analitik ve pazarlama betiği yüklenmez; kullanım ölçümü birinci taraf olarak sunucuda yapılır."),
         o('none', 'Panellerde ölçüm yok', "Panellerde ölçüm yapılmaz.", "Panel kullanım verisi gerekmiyorsa.", "Panelde hiçbir etiket yok.", "Panellerde ölçüm yapılmaz."),
     ]},
    {'id': 'tenant_analytics', 'section': 'analytics', 'after': 'analytics_panel_policy', 'type': 'select', 'label': 'Kurumlara Sunulan İstatistik', 'en': 'Tenant Analytics',
     'explanation': "Platformu kullanan kurumlara (şirketlere) kendi verileriyle ilgili hangi istatistiğin sunulacağını belirler.",
     'scenario': "Çok kurumlu / çok kiracılı panellerde.", 'example': "Kendi istatistik ekranı: şirket kendi ilanlarının görüntülenme ve mesaj sayılarını görüyor, GA4'e erişimi yok.",
     'rule': "Kurumlara sunulan istatistik: {label}.", 'agents': [A_SWE, A_KVKK], 'showIf': MULTI,
     'options': [
         o('none', 'Sunulmaz', "Kurumlara istatistik ekranı yok.", "İlk sürüm.", "—", "Kurumlara istatistik sunulmaz."),
         o('own_stats_screen_only', 'Yalnız kendi istatistik ekranı', "Kurum yalnız kendi verisinin özetini panelde görür.", "Kurumlar performanslarını görmek istiyorsa.", "Şirket kendi ilanlarının görüntülenme sayısını görüyor.",
           "Kurumlar yalnız kendi verilerinin özetini panelde görür; başka kurumun verisi gösterilmez, karşılaştırma yalnız asgari kurum sayısının üstündeki anonim ortalamayla yapılır."),
         o('ga4_access', 'GA4 erişimi verilir', "Kuruma GA4 mülküne erişim verilir.", "Kurumun kendi sitesi / alt alanı ayrı mülkteyse.", "Kuruma kendi GA4 mülkünde görüntüleyici yetkisi.",
           "Kurumlara yalnız kendilerine ait GA4 mülkünde erişim verilir; ortak mülke erişim verilmez."),
     ]},
    {'id': 'tenant_benchmark_min_n', 'section': 'analytics', 'after': 'tenant_analytics', 'type': 'number', 'label': 'Karşılaştırmada Asgari Kurum Sayısı', 'en': 'Benchmark Minimum N',
     'explanation': "Kurumlara gösterilen sektör / bölge ortalamasının en az kaç kurumun verisinden hesaplanacağını belirler; daha az kurum varsa ortalama gösterilmez (tek bir rakibin verisi ortaya çıkmasın diye).",
     'scenario': "Kurumlara kendi istatistik ekranında karşılaştırma gösteriliyorsa.", 'example': "5: bölgede 4 şirket varsa “bölge ortalaması” gösterilmiyor.",
     'rule': "Kurum karşılaştırmalarında ortalama en az {value} verisinden hesaplanır; daha azsa gösterilmez.", 'agents': [A_KVKK],
     'showIf': [{'field': 'tenant_analytics', 'in': ['own_stats_screen_only']}], 'unit': 'adet', 'min': 2, 'max': 100, 'default': 5},
    {'id': 'consent_scope', 'section': 'privacy', 'after': 'cookie_manager', 'type': 'select', 'label': 'Onay Kaydının Kapsamı', 'en': 'Consent Scope',
     'explanation': "Çerez onayının yalnız o alt alan adında mı, bütün alt alan adlarında mı geçerli olacağını belirler.",
     'scenario': "Site birden çok alt alan adında çalışıyorsa (www, panel, blog).", 'example': "Üst alan adı: www'de verilen onay blog alt alanında da geçerli.",
     'rule': "Çerez onayı {label} geçerlidir.", 'agents': [A_KVKK, A_APPSEC],
     'options': [
         o('per_host', 'Her alt alan adında ayrı', "Onay yalnız verildiği alt alan adında geçerli.", "Alt alanlar farklı amaçlıysa.", "Panelde yeniden onay soruluyor.",
           "Çerez onayı her alt alan adında ayrı alınır ve saklanır."),
         o('parent_domain', 'Bütün alt alan adlarında', "Onay üst alan adı çereziyle bütün alt alanlarda geçerli.", "Alt alanlar aynı hizmetin parçasıysa.", "www'de verilen onay panelde de geçerli.",
           "Çerez onayı üst alan adında saklanır ve bütün alt alan adlarında geçerlidir; onay metni bunu açıkça söyler."),
     ]},
    {'id': 'consent_categories', 'section': 'privacy', 'after': 'consent_scope', 'type': 'multiselect', 'label': 'Onay Kategorileri', 'en': 'Consent Categories',
     'explanation': "Çerez onay penceresinde hangi kategorilerin sunulacağını belirler. Hizmet Kaydı'nda bir hizmet bir kategoriye atanmışsa o kategori burada da seçilmelidir (değilse uyarı çıkar).",
     'scenario': "Çerez onay penceresi kullanılıyorsa.", 'example': "Zorunlu, İşlevsel, Analitik, Pazarlama; Hizmet Kaydı'ndaki GA4 analitik kategorisinde.",
     'rule': "Çerez onay penceresinde şu kategoriler sunulur: {labels}. Zorunlu dışındaki kategoriler varsayılan olarak kapalıdır.", 'agents': [A_KVKK],
     'options': [
         o('necessary', 'Zorunlu', "Sitenin çalışması için gereken çerezler; onay gerekmez, bilgi verilir.", "Bütün siteler.", "Oturum çerezi.", None),
         o('functional', 'İşlevsel', "Tercih, dil, harita gibi işlevler.", "İşlevsel üçüncü taraf hizmet varsa.", "Harita gömme.", None),
         o('analytics', 'Analitik', "Ziyaret ölçümü.", "Analitik araç varsa.", "GA4.", None),
         o('marketing', 'Pazarlama', "Reklam ve yeniden hedefleme.", "Reklam pikseli varsa.", "Meta Pikseli.", None),
     ]},
    # ---------------- B26 ----------------
    {'id': 'component_library', 'section': 'stack', 'after': 'css_system', 'type': 'select', 'label': 'Bileşen Kütüphanesi', 'en': 'Component Library',
     'explanation': "Buton, form, tablo, pencere gibi hazır arayüz bileşenlerinin hangi kütüphaneden geleceğini belirler. CSS Yaklaşımı ayrı bir karardır.",
     'scenario': "Panel ya da çok sayıda form / tablo içeren projeler.", 'example': "shadcn/ui + Tailwind CSS: bileşen kodu projede, stiller Tailwind sınıflarıyla.",
     'rule': "Arayüz bileşenlerinde {label} kullanılır.", 'agents': [A_SWE],
     'recommend': {'field': 'design_system', 'map': {'Material Design': ['MUI']}},
     'options': [
         o('shadcn/ui', 'shadcn/ui', "Bileşen kodu projeye kopyalanır ve serbestçe değiştirilir.", "Markaya özel görünüm + hızlı başlangıç.", "Button bileşeni components/ui altında.",
           "shadcn/ui bileşenleri projeye kopyalanır; temel katmanı Bileşen Temeli kararındadır, bileşenler tasarım token'larını kullanır."),
         o('MUI', 'MUI', "Material Design tabanlı hazır React bileşenleri.", "Hızlı, düzenli panel ekranları.", "Tablolar MUI DataGrid ile.", "MUI bileşenleri kullanılır; tema MUI tema dosyasında tanımlanır."),
         o('Mantine', 'Mantine', "Kapsamlı React bileşen ve hook kütüphanesi.", "Zengin hazır bileşen isteniyorsa.", "Formlar Mantine form ile.", "Mantine bileşenleri kullanılır."),
         o('Chakra', 'Chakra UI', "Erişilebilir React bileşen kütüphanesi.", "Tema ile hızlı bileşen.", "Modal Chakra ile.", "Chakra UI bileşenleri kullanılır."),
         o('none', 'Kütüphane yok', "Bileşenler projede sıfırdan yazılır.", "Küçük site ya da tam özel tasarım.", "Buton kendi bileşenimiz.", "Hazır bileşen kütüphanesi kullanılmaz; bileşenler projede yazılır."),
         o('Other', 'Diğer', "Listede olmayan kütüphane.", "Başka bir kütüphane kullanılıyorsa.", "Not alanında adı yazılır.", None),
     ]},
    {'id': 'component_primitive', 'section': 'stack', 'after': 'component_library', 'type': 'select', 'label': 'Bileşen Temeli (shadcn/ui)', 'en': 'Component Primitive',
     'explanation': "shadcn/ui bileşenlerinin altındaki erişilebilir temel bileşen katmanını belirler (klavye, odak, ekran okuyucu davranışı buradan gelir).",
     'scenario': "Bileşen Kütüphanesi shadcn/ui ise.", 'example': "Radix: Dialog ve Dropdown Radix üzerine kurulu.",
     'rule': "shadcn/ui bileşenleri {label} temelini kullanır; aynı projede iki temel karıştırılmaz.", 'agents': [A_SWE],
     'showIf': [{'field': 'component_library', 'in': ['shadcn/ui']}],
     'options': [
         o('Radix', 'Radix', "Radix UI temel bileşenleri.", "Varsayılan, yaygın kullanım.", "Dialog Radix ile.", None),
         o('Base UI', 'Base UI', "MUI ekibinin başsız (headless) temel bileşenleri.", "Base UI tercih ediliyorsa.", "Dialog Base UI ile.", None),
         o('React Aria', 'React Aria', "Adobe'nin erişilebilirlik odaklı temel bileşenleri.", "Erişilebilirlik gereksinimi yüksekse.", "Dialog React Aria ile.", None),
     ]},
    {'id': 'ui_libraries', 'section': 'stack', 'after': 'component_primitive', 'type': 'multiselect', 'label': 'Yardımcı Arayüz Kütüphaneleri', 'en': 'UI Libraries',
     'explanation': "Tablo, veri çekme, form, doğrulama, animasyon, tarih ve grafik için kullanılacak kütüphaneler. Listede olmayan kütüphane eklenmeden önce onay alınır.",
     'scenario': "Panel, form ve veri ekranı olan projeler.", 'example': "TanStack Table + React Hook Form + Zod.",
     'rule': "Yardımcı arayüz kütüphaneleri: {labels}. Aynı işi yapan ikinci bir kütüphane eklenmez.", 'agents': [A_SWE],
     'options': [o(v, v, ex, sc, eg) for v, ex, sc, eg in [
         ('TanStack Table', "Başsız tablo (sıralama, süzme, sayfalama).", "Veri tabloları varsa.", "İlan listesi tablosu."),
         ('TanStack Query', "Sunucu verisi çekme ve önbellek.", "İstemcide veri çekiliyorsa.", "Liste verisi önbellekli."),
         ('React Hook Form', "Form durumu ve doğrulama.", "Çok sayıda form varsa.", "İlan formu."),
         ('Zod', "Şema doğrulama (istemci ve sunucu).", "Girdi doğrulaması ortak şemayla yapılacaksa.", "Form şeması API'de de kullanılıyor."),
         ('Motion', "Animasyon kütüphanesi.", "Arayüz animasyonu varsa.", "Açılan menü animasyonu."),
         ('date-fns', "Tarih işlemleri.", "Tarih biçimleme / hesaplama varsa.", "“3 gün önce” yazısı."),
         ('Recharts', "Grafik kütüphanesi.", "Panelde grafik varsa.", "Görüntülenme grafiği.")]]},
    {'id': 'design_tools', 'section': 'stack', 'after': 'ui_libraries', 'type': 'multiselect', 'label': 'Tasarım Araçları', 'en': 'Design Tools',
     'explanation': "Arayüz tasarımı ve bileşen üretimi için kullanılan araçlar.", 'scenario': "Tasarım ve geliştirme birlikte yürüyorsa.", 'example': "shadcn/studio MCP + Figma.",
     'rule': "Tasarım araçları: {labels}.", 'agents': [A_SWE],
     'options': [
         o('studio_mcp', 'shadcn/studio MCP', "shadcn/studio bileşenlerini yapay zekâ kodlama aracına bağlayan MCP sunucusu.", "Claude ile bileşen üretiliyorsa.", "Claude bileşeni shadcn/studio bloğundan alıyor.", None),
         o('studio_ide', 'shadcn/studio IDE eklentisi (Pro lisans)', "Editörde shadcn/studio bileşenlerine erişim; ücretli Pro lisans gerektirir — shadcn/studio Lisansı \"Ücretsiz\" iken uyarı verir.", "Geliştirici editörden blok ekliyorsa ve Pro lisans alınmışsa.", "VS Code'dan Pro blok ekleme.", None),
         o('theme_generator', 'Tema oluşturucu (Theme Generator)', "shadcn teması (renk / köşe / yazı) üretme aracı.", "Tema token'ları görsel olarak hazırlanacaksa.", "Tema CSS değişkenleri araçtan.", None),
         o('figma', 'Figma', "Tasarım dosyaları Figma'da.", "Tasarımcı varsa.", "Ekranlar Figma'da.", None),
         o('v0', 'v0', "Vercel'in arayüz üretme aracı.", "Hızlı ilk taslak.", "Ekran taslağı v0'da.", None),
     ]},
    {'id': 'design_tools_license', 'section': 'stack', 'after': 'design_tools', 'type': 'select', 'label': 'shadcn/studio Lisansı', 'en': 'Design Tools License',
     'explanation': "shadcn/studio ücretsiz mi, Pro lisansla mı kullanılacağını belirler; Pro bloklar lisanslıdır ve lisans koşulları dışında dağıtılmaz.",
     'scenario': "shadcn/studio araçlarından biri seçiliyse.", 'example': "Pro: ücretli bloklar projede, lisans faturası kayıtta.",
     'rule': "shadcn/studio {label} lisansla kullanılır.", 'agents': [A_SWE],
     'showIf': [{'field': 'design_tools', 'in': ['studio_mcp', 'studio_ide', 'theme_generator']}],
     'options': [
         o('free', 'Ücretsiz', "Yalnız ücretsiz bileşen ve bloklar.", "Pro gerekmiyorsa.", "Ücretsiz bloklar.", "Yalnız ücretsiz shadcn/studio bileşenleri kullanılır."),
         o('pro', 'Pro', "Ücretli bloklar ve şablonlar.", "Pro bloklar kullanılıyorsa.", "Pro blok projede.", "shadcn/studio Pro lisansla kullanılır; Pro bloklar lisans koşulları dışında yeniden dağıtılmaz ve herkese açık depoya konmaz."),
     ]},
    # ---------------- B27 ----------------
    {'id': 'roles', 'section': 'panels', 'after': 'panel_authz', 'type': 'records', 'label': 'Rol Tablosu', 'en': 'Roles',
     'explanation': "Sistemdeki bütün rollerin tek listesi: hangi alanda (şirket, bireysel, son kullanıcı, personel) oldukları, iki adımlı doğrulama seviyesi, başvuru / onay gerekip gerekmediği ve kişisel veriye erişip erişmedikleri. Sızma testi hesap listesi bu tablodan üretilir.",
     'scenario': "Birden çok rolün olduğu panel ve üyelik sistemleri.", 'example': "Şirket yöneticisi — şirket — Her girişte zorunlu — onay gerekmez — kişisel veri erişimi var.",
     'rule': "Roller: {rows}. Yetkiler yalnız bu rollerle verilir; tabloda olmayan rol oluşturulmaz.", 'agents': [A_AUTH, A_SOD, A_APPSEC],
     'columns': [
         {'id': 'name', 'label': 'Rol', 'type': 'text', 'placeholder': 'ör. Şirket yöneticisi'},
         {'id': 'area', 'label': 'Alan', 'type': 'select', 'options': [{'value': 'company', 'label': 'Şirket'}, {'value': 'individual', 'label': 'Bireysel'}, {'value': 'end_user', 'label': 'Son kullanıcı'}, {'value': 'staff', 'label': 'Personel'}]},
         {'id': 'description', 'label': 'Açıklama', 'type': 'text', 'placeholder': 'ör. Şirketin ilan ve çalışanlarını yönetir'},
         {'id': 'mfa', 'label': 'İki adımlı doğrulama', 'type': 'select', 'options': [{'value': 'Off', 'label': 'Kullanılmayacak'}, {'value': 'Optional', 'label': 'Üyenin tercihine bağlı'}, {'value': 'StepUp', 'label': 'Hassas işlemlerde zorunlu'}, {'value': 'Required', 'label': 'Her girişte zorunlu'}]},
         {'id': 'approval', 'label': 'Başvuru / onay gerekir', 'type': 'boolean'},
         {'id': 'pii', 'label': 'Kişisel veriye erişir', 'type': 'boolean'},
     ], 'addLabel': 'Rol ekle'},
    {'id': 'permission_levels', 'section': 'panels', 'after': 'roles', 'type': 'multiselect', 'label': 'İzin Düzeyleri', 'en': 'Permission Levels',
     'explanation': "Rollere verilebilecek izin düzeyleri.", 'scenario': "Rol tabanlı yetki kullanılıyorsa.", 'example': "Görüntüle, Düzenle, Yönet.",
     'rule': "İzin düzeyleri: {labels}; her düzey bir öncekini kapsar ve sunucuda denetlenir.", 'agents': [A_AUTH, A_SOD],
     'options': [o('view', 'Görüntüle', "Yalnız okuma.", "Raporlama ve denetim rolleri.", "Muhasebeci ilanları görüyor ama değiştiremiyor.", None),
                 o('edit', 'Düzenle', "Kayıt oluşturma ve değiştirme.", "İçerik ve ilan giren roller.", "Danışman kendi ilanını düzenliyor.", None),
                 o('manage', 'Yönet', "Silme, yetki verme, ayar.", "Yönetici roller.", "Şirket yöneticisi çalışan ekliyor.", None)]},
    {'id': 'record_visibility_scopes', 'section': 'panels', 'after': 'permission_levels', 'type': 'multiselect', 'label': 'Kayıt Görünürlük Kapsamları', 'en': 'Record Visibility Scopes',
     'explanation': "Bir kullanıcının hangi kayıtları görebileceğinin kapsamları (kendi kayıtları, seçili ekip üyelerininki, bütün şirket).",
     'scenario': "Kurum içinde birden çok kullanıcı varsa.", 'example': "Danışman yalnız kendi müşterilerini, ekip lideri ekibininkini, yönetici bütün şirketinkini görür.",
     'rule': "Kayıt görünürlük kapsamları: {labels}; kapsam her sorguda sunucuda uygulanır.", 'agents': [A_AUTH, A_APPSEC],
     'options': [o('own', 'Yalnız kendi kayıtları', "Kullanıcı yalnız kendi oluşturduğu / atandığı kayıtları görür.", "Danışman, satış temsilcisi.", "Danışman kendi lead'lerini görüyor.", None),
                 o('selected_members', 'Seçili üyelerin kayıtları', "Ekip lideri seçili üyelerin kayıtlarını görür.", "Ekip yapısı varsa.", "Ekip lideri 3 danışmanın kayıtlarını görüyor.", None),
                 o('company_all', 'Bütün şirket', "Şirketin bütün kayıtları.", "Şirket yöneticisi.", "Yönetici bütün lead'leri görüyor.", None)]},
    {'id': 'lister_types', 'section': 'panels', 'after': 'record_visibility_scopes', 'type': 'multiselect', 'label': 'İlan Veren Türleri', 'en': 'Lister Types',
     'explanation': "Platformda kimlerin ilan verebileceğini belirler.", 'scenario': "İlan ya da pazar yeri modülü varsa.", 'example': "Mülk sahibi, yakını, bağımsız danışman ve şirketler ilan verebilir.",
     'rule': "İlan verebilecekler: {labels}.", 'agents': [A_AUTH],
     'showIf': [{'field': 'modules_extra', 'in': ['listings', 'marketplace']}],
     'options': [o('individual_owner', 'Bireysel sahip', "Kendi mülkünü / ürününü ilan eden kişi.", "Sahibinden ilan kabul ediliyorsa.", "Ev sahibi kendi dairesini ilan ediyor.", None),
                 o('owner_relative', 'Malikin yakını', "Malikin eşi veya 1.–2. derece kan hısımı; yakınlık EİDS ile doğrulanır, yetki belgesi gerekmez.", "Malik yakınlarının ilan vermesine izin veriliyorsa.", "Annesinin evini ilan eden kişi (EİDS yakınlık doğrulamasıyla).", None),
                 o('independent_agent_sole_prop', 'Bağımsız danışman (şahıs işletmesi)', "Şirkete bağlı olmayan yetki belgeli danışman.", "Bağımsız danışmanlar varsa.", "Tek kişilik emlak ofisi.", None),
                 o('company', 'Şirket', "Kurum hesabıyla ilan veren şirket.", "Kurumsal ilan verenler varsa.", "Emlak şirketi çalışanlarıyla ilan veriyor.", None)]},
    # ---------------- B40 ----------------
    {'id': 'approval_matrix', 'section': 'approvals', 'after': 'approval_scope', 'type': 'matrix', 'label': 'Onay Matrisi', 'en': 'Approval Matrix',
     'explanation': "Onaya tabi her işlem için kimin hazırlayıp kimin onaylayacağını, hedef süreyi ve iki aşamalı olup olmadığını belirler. Satırlar Onaya Tabi İşlemler'de seçilenlerdir; rol adları Rol Tablosu'ndakilerle aynı yazılmalıdır.",
     'scenario': "Onay akışı modülü açıksa.", 'example': "Fiyat değişikliği: hazırlayan Danışman, onaylayan Şirket yöneticisi, 1 iş günü, tek aşama.",
     'rule': "Onay matrisi: {rows}.", 'agents': [A_SOD, A_ICK],
     'showIf': [{'field': 'approval_enabled', 'in': [True]}], 'rowHead': 'İşlem', 'rowsFrom': 'approval_scope',
     'rows': [{'id': v, 'label': l} for v, l in [('content_publish', 'İçerik yayını'), ('price', 'Fiyat, indirim ve kampanya değişikliği'), ('refund', 'Ödeme ve iade'),
              ('order_cancel', 'Sipariş iptali ve değişikliği'), ('role_change', 'Kullanıcı, rol ve yetki değişikliği'), ('bulk_data', 'Toplu veri işlemi'),
              ('settings', 'Sistem ayarı ve entegrasyon'), ('contract', 'Sözleşme, teklif ve belge'), ('personal_data', 'Kişisel veri talebi (KVKK / GDPR)')]],
     'cols': [{'id': 'maker', 'label': 'Hazırlayan rol', 'type': 'text'}, {'id': 'checker', 'label': 'Onaylayan rol', 'type': 'text'},
              {'id': 'target_days', 'label': 'Hedef süre', 'type': 'number', 'unit': 'iş günü', 'min': 0, 'max': 60}, {'id': 'two_stage', 'label': 'İki aşamalı', 'type': 'boolean'}]},
    {'id': 'break_glass', 'section': 'approvals', 'after': 'approval_roles', 'type': 'select', 'label': 'Acil Durum Erişimi (Break-Glass)', 'en': 'Break-Glass Access',
     'explanation': "Onay akışının acil durumda nasıl atlanabileceğini belirler.", 'scenario': "Onay akışı modülü açıksa.", 'example': "İki kişi: acil durumda iki yetkili birlikte onaylayınca işlem onaysız uygulanır ve kayda geçer.",
     'rule': "Acil durum erişimi: {label}.", 'agents': [A_SOD, A_ICK], 'showIf': [{'field': 'approval_enabled', 'in': [True]}],
     'options': [
         o('two_person', 'İki kişinin birlikte onayıyla', "Acil yol iki yetkilinin birlikte onayıyla açılır.", "Ekipte en az iki yetkili varsa.", "İki yönetici birlikte acil erişimi onaylıyor.",
           "Acil durumda onay akışı yalnız iki yetkilinin birlikte onayıyla atlanır; gerekçe, işlem ve onaylar ayrı kayda geçer ve sonradan gözden geçirilir."),
         o('single_with_post_review', 'Tek kişi + sonradan gözden geçirme', "Tek yetkili açar, işlem sonradan gözden geçirilir.", "Küçük ekip.", "Yönetici acil fiyat düzeltmesi yaptı, ertesi gün gözden geçirildi.",
           "Acil durumda tek yetkili onay akışını atlayabilir; gerekçe zorunludur, işlem kayda geçer ve en geç bir iş günü içinde gözden geçirilir."),
         o('none', 'Acil yol yok', "Onay akışı hiçbir durumda atlanamaz.", "Sıkı denetim gerekiyorsa.", "Acil durumda da onay bekleniyor.", "Onay akışını atlayan acil durum yolu yoktur."),
     ]},
    # ---------------- B10 ----------------
    {'id': 'reserved_names', 'section': 'cms', 'after': 'cms_content_rules', 'type': 'records', 'label': 'Ayrılmış Adlar', 'en': 'Reserved Names',
     'explanation': "İlan, sayfa ya da kullanıcı adresi olarak kullanılamayacak adların tek listesi (alt alan adı ve kök yol). Panel envanterindeki paneller, sistem yolları ve e-posta gönderim alt alan adı kendiliğinden eklenir; buraya yalnız ek adlar yazılır. Notlarda [[reserved_names]] ile başvurun.",
     'scenario': "Kullanıcıların adres (slug) ya da alt alan adı alabildiği her proje.", 'example': "“destek” kök yolu tanıtım sayfası için ayrıldı; ilan başlığı “Destek” olsa da adresi /destek olamaz.",
     'rule': "Ayrılmış adlar (ilan, sayfa, kullanıcı adresi ve alt alan adı olarak verilmez): {rows}.", 'agents': [A_SWE, A_APPSEC],
     'columns': [
         {'id': 'name', 'label': 'Ad', 'type': 'text', 'placeholder': 'ör. destek'},
         {'id': 'scope', 'label': 'Kapsam', 'type': 'select', 'options': [{'value': 'subdomain', 'label': 'Alt alan adı'}, {'value': 'root_path', 'label': 'Kök yol'}, {'value': 'both', 'label': 'İkisi'}]},
         {'id': 'locale', 'label': 'Dil', 'type': 'select', 'options': [{'value': 'all', 'label': 'Tümü'}, {'value': 'tr', 'label': 'tr'}, {'value': 'en', 'label': 'en'}, {'value': 'ru', 'label': 'ru'}, {'value': 'ar', 'label': 'ar'}]},
         {'id': 'reason', 'label': 'Neden', 'type': 'select', 'options': [{'value': 'panel', 'label': 'Panel'}, {'value': 'system_path', 'label': 'Sistem yolu'}, {'value': 'email', 'label': 'E-posta'}, {'value': 'lang_code', 'label': 'Dil kodu'}, {'value': 'landing', 'label': 'Tanıtım sayfası'}, {'value': 'category', 'label': 'Kategori'}]},
         {'id': 'source', 'label': 'Kaynak karar', 'type': 'text', 'placeholder': 'ör. Panel envanteri'},
     ], 'addLabel': 'Ad ekle'},
    # ---------------- B6 ----------------
    {'id': 'brand_values_source', 'section': 'public', 'after': 'design_system', 'type': 'select', 'label': 'Marka Değerlerinin Kaynağı', 'en': 'Brand Values Source',
     'explanation': "Renk, yazı tipi, logo gibi marka değerlerinin koddaki token'larda mı, yönetim panelinde mi tutulacağını belirler.",
     'scenario': "Marka görünümünü geliştirici dışında biri değiştirecekse.", 'example': "Yönetim paneli + kod varsayılanı: pazarlama ekibi ana rengi panelden değiştiriyor, panel boşsa koddaki değer geçerli.",
     'rule': "Marka değerlerinin kaynağı: {label}.", 'agents': [A_SWE],
     'options': [
         o('code_tokens', 'Koddaki token\'lar', "Değerler kodda; değişiklik yayın gerektirir.", "Marka nadiren değişiyorsa.", "Ana renk tokens.css'te.", "Marka değerleri koddaki tasarım token'larındadır; değişiklik kod incelemesi ve yayınla yapılır."),
         o('admin_panel', 'Yönetim paneli', "Değerler panelden yönetilir.", "Marka sık güncelleniyorsa.", "Pazarlama ekibi logoyu panelden değiştiriyor.", "Marka değerleri yönetim panelinden yönetilir; değişiklikler aşağıdaki denetimlerden geçer."),
         o('admin_panel_with_code_defaults', 'Yönetim paneli + kod varsayılanı', "Panelden yönetilir, panel boşsa koddaki varsayılan geçerli.", "Hem esneklik hem güvenli varsayılan isteniyorsa.", "Panelde renk silinince koddaki renk dönüyor.",
           "Marka değerleri yönetim panelinden yönetilir; panelde değer yoksa koddaki varsayılan token geçerlidir."),
     ]},
    {'id': 'brand_admin_controls', 'section': 'public', 'after': 'brand_values_source', 'type': 'multiselect', 'label': 'Marka Yönetimi Denetimleri', 'en': 'Brand Admin Controls',
     'explanation': "Marka değerleri panelden değiştirilirken uygulanacak denetimler.", 'scenario': "Marka değerleri panelden yönetiliyorsa.", 'example': "Taslak ve önizleme, onay, sürümleme, kontrast kontrolü.",
     'rule': "Panelden marka değişikliğinde şu denetimler uygulanır: {labels}.", 'agents': [A_SWE, A_APPSEC],
     'showIf': [{'field': 'brand_values_source', 'in': ['admin_panel', 'admin_panel_with_code_defaults']}],
     'options': [
         o('draft_preview', 'Taslak ve önizleme', "Değişiklik önce taslak olarak önizlenir.", "Her zaman.", "Yeni renk önizleme bağlantısında görülüyor.", "Marka değişikliği önce taslak olarak kaydedilir ve önizlenir; yayın ayrı adımdır."),
         o('approval', 'Onay', "Değişiklik yayından önce onaylanır (Onay akışı modülüyle).", "Marka tutarlılığı önemliyse.", "Logo değişikliği yönetici onayına düştü.",
           "Marka değişikliği yayından önce onaya düşer; onay akışında “Sistem ayarı ve entegrasyon” işlemi olarak yürür."),
         o('versioning_rollback', 'Sürümleme ve geri alma', "Her değişiklik sürümlenir, önceki sürüme dönülebilir.", "Her zaman.", "Önceki tema sürümüne tek tıkla dönüldü.", "Her marka değişikliği sürümlenir ve önceki sürüme geri dönülebilir."),
         o('contrast_gate', 'Kontrast kapısı', "WCAG kontrastını geçmeyen renk kaydedilmez.", "Her zaman.", "Açık sarı metin rengi reddedildi.", "Panelden girilen renkler kaydedilmeden önce WCAG kontrastına göre denetlenir; geçmeyen renk kaydedilmez."),
         o('font_upload_woff2_only', 'Yazı tipi yalnız WOFF2', "Yazı tipi yüklemesi yalnız WOFF2 biçiminde.", "Panelden yazı tipi yükleniyorsa.", "TTF yüklemesi reddedildi.", "Panelden yalnız WOFF2 yazı tipi yüklenir."),
         o('font_license_required', 'Yazı tipi lisansı zorunlu', "Yüklemede lisans belgesi / beyanı istenir.", "Ticari yazı tipi kullanılıyorsa.", "Yükleme formunda lisans dosyası alanı var.", "Yazı tipi yüklenirken web kullanım lisansı belgesi istenir ve kayıtta tutulur."),
         o('auto_subset', 'Otomatik alt küme', "Yazı tipi yalnız kullanılan karakterlerle küçültülür.", "Performans önemliyse.", "Türkçe + Latin alt kümesi.", "Yüklenen yazı tipi Türkçe karakterleri koruyarak alt kümeye indirilir."),
         o('cls_check', 'Düzen kayması (CLS) kontrolü', "Yeni yazı tipi sayfa kaymasına yol açıyorsa uyarı.", "Performans önemliyse.", "Yedek yazı tipi ölçüleri ayarlandı.", "Yazı tipi değişikliğinde düzen kayması (CLS) ölçülür; size-adjust ile yedek yazı tipi eşitlenir."),
         o('tokens_json_export', 'Token dışa aktarımı (JSON)', "Panel değerleri token JSON'u olarak dışa aktarılır.", "Mobil uygulama ya da başka kanal aynı markayı kullanıyorsa.", "Mobil uygulama tokens.json'u indiriyor.", "Marka değerleri token JSON'u olarak dışa aktarılabilir."),
     ]},
    {'id': 'brand_admin_location', 'section': 'public', 'after': 'brand_admin_controls', 'type': 'text', 'label': 'Marka Yönetiminin Paneldeki Yeri', 'en': 'Brand Admin Location',
     'explanation': "Marka değerlerinin hangi panel ve menüden yönetileceği.", 'scenario': "Marka değerleri panelden yönetiliyorsa.", 'example': "Yönetim paneli › İçerik Yönetimi › Kurumsal Kimlik",
     'rule': "Marka değerleri {value} menüsünden yönetilir.", 'agents': [A_SWE],
     'showIf': [{'field': 'brand_values_source', 'in': ['admin_panel', 'admin_panel_with_code_defaults']}], 'placeholder': 'ör. Yönetim paneli › İçerik Yönetimi › Kurumsal Kimlik'},
    {'id': 'tenant_branding_scope', 'section': 'public', 'after': 'brand_admin_location', 'type': 'multiselect', 'label': 'Kurumların Özelleştirebileceği Marka Öğeleri', 'en': 'Tenant Branding Scope',
     'explanation': "Platformu kullanan kurumların (şirketlerin) kendi sayfalarında / panellerinde hangi marka öğelerini değiştirebileceğini belirler.",
     'scenario': "Çok kurumlu / çok kiracılı panellerde.", 'example': "Şirket kendi logosunu, kapak görselini ve vurgu rengini değiştirebiliyor.",
     'rule': "Kurumların özelleştirebileceği marka öğeleri: {labels}; platformun kendi markası (alt bilgi, yasal metinler) değiştirilemez.", 'agents': [A_SWE, A_APPSEC],
     'showIf': MULTI,
     'options': [o(v, l, ex, sc, eg) for v, l, ex, sc, eg in [
         ('logo', 'Logo', "Kurum logosu.", "Kurum sayfası varsa.", "Şirket sayfasında şirket logosu."),
         ('cover', 'Kapak görseli', "Kurum sayfası kapak görseli.", "Kurum sayfası varsa.", "Şirket sayfasının üst görseli."),
         ('accent_color', 'Vurgu rengi', "Kurum sayfasında vurgu rengi (kontrast denetimiyle).", "Kurumlar renk istiyorsa.", "Şirket düğmeleri kendi renginde."),
         ('brand_name', 'Görünen ad', "Kurumun görünen adı.", "Her zaman.", "“ABC Emlak”."),
         ('custom_domain', 'Kendi alan adı', "Kurum sayfası kendi alan adında.", "Kurumsal paket varsa.", "abcemlak.com platformdaki sayfaya bağlı."),
         ('sender_domain', 'E-posta gönderen alan adı', "Kurumun e-postaları kendi alan adından.", "Kurum e-posta gönderiyorsa.", "Bildirimler @abcemlak.com'dan."),
         ('whatsapp_number', 'WhatsApp numarası', "Kurumun kendi WhatsApp numarası.", "WhatsApp iletişimi varsa.", "İlan sayfasında şirketin numarası."),
         ('mobile_app', 'Mobil uygulama', "Kuruma özel mobil uygulama.", "Beyaz etiket uygulama sunuluyorsa.", "Şirket adına mağazada uygulama.")]]},
]

OPTION_ADD = GA4_ADD + [
    {'field': 'cookie_manager', 'after': 'Usercentrics', 'option': o('OneTrust', 'OneTrust', "Kurumsal çerez ve onay yönetimi platformu.", "Büyük kurum, çok ülkeli siteler.", "Onay penceresi OneTrust ile.",
        "Çerez onayı OneTrust ile yönetilir; zorunlu olmayan betikler onaydan önce yüklenmez.")},
    {'field': 'cookie_manager', 'after': 'OneTrust', 'option': o('iubenda', 'iubenda', "Çerez onayı ve hukuki metin hizmeti.", "Küçük ve orta ölçekli siteler.", "Onay penceresi iubenda ile.",
        "Çerez onayı iubenda ile yönetilir; zorunlu olmayan betikler onaydan önce yüklenmez.")},
]

FIELD_SET = [
    {'field': 'css_system', 'set': {
        'label': 'CSS Yaklaşımı', 'en': 'CSS Framework',
        'explanation': "Renk, boşluk ve sayfa düzeni gibi görsel stillerin hangi yöntemle yazılacağını belirler. Hazır bileşen kütüphanesi (shadcn/ui, MUI …) ayrı karardır: Bileşen Kütüphanesi.",
        'rule': "CSS katmanında {label} kullanılacaktır.",
        'options': [x for x in CSS_OPTS if x['value'] not in ('MUI', 'shadcn/ui')],
        'recommend': {'field': 'design_system', 'map': {'Tailwind Tokens': ['Tailwind CSS']}}}},
]

PART = {'fields_into': FIELDS_INTO, 'option_add': OPTION_ADD, 'field_set': FIELD_SET}
