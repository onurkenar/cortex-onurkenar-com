# -*- coding: utf-8 -*-
"""P2 maddeleri — 3. parti (2026-12-01, Cortex Geliştirme Talimatı §3: B30, B32, B34, B44; B42 parca_guvenlik.py'de).
Davranış v26-p1.js'nin beşinci bloğunda (uyarılar, "Projeye Özel Tablolar'dan aktar" düğmesi, performans bütçesine başvuru cümlesi).
Doğrulanan (2026-12-01): web.dev — TTFB iyi ≤ 0,8 sn, FCP iyi ≤ 1,8 sn (LCP 2,5 sn, INP 200 ms, CLS 0,1 Core Web Vitals eşikleri);
Cloudflare Next.js rehberi (güncelleme 5 Kasım 2026) — varsayılan yol vinext (beta), alternatif OpenNext, next-on-pages rehberde yok;
Cloudflare WAF — Free planda yalnız Free Managed Ruleset, Cloudflare Managed Ruleset ve OWASP Core Ruleset Pro ve üstünde.
Dokümandan farklar: CWV, performans bütçesi, SLO ve test kapsamı sayı alanları tek satırlı sütunlu matris olarak (her grup bir karar);
Next.js adaptörüne vinext eklendi; db_tables_custom yerinde kalır, yeni tabloya "aktar" düğmesiyle taşınır."""


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


A_SWE = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'
A_DEVOPS = 'poz:bilgi-teknolojileri:15.05/devops-sre-ve-yayin-yonetimi/kidemli-devops-muhendisi'
A_SRE = 'poz:bilgi-teknolojileri:15.05/devops-sre-ve-yayin-yonetimi/site-guvenilirlik-muhendisi'
A_CLOUD = 'poz:bilgi-teknolojileri:15.02/bulut-platformlari-ve-finops/kidemli-bulut-muhendisi'
A_FINOPS = 'poz:bilgi-teknolojileri:15.02/bulut-platformlari-ve-finops/finops-analisti'
A_APPSEC = 'poz:siber-guvenlik:16.06/guvenli-yazilim-gelistirme-yasam-dongusu/kidemli-uygulama-guvenligi-uzmani'
A_KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'
A_DBA = 'poz:bilgi-teknolojileri:15.02/veritabani-yonetimi/kidemli-veritabani-yoneticisi'
SEL = lambda L: [{'value': v, 'label': l} for v, l in L]
CF = [{'field': 'deploy_platform', 'in': ['Cloudflare']}]
ONE = [{'id': 'target', 'label': 'Hedef'}]

def num(i, l, u, d=None, dec=0, mn=0, mx=None):
    c = {'id': i, 'label': l, 'type': 'number', 'min': mn, 'decimals': dec}
    if u:
        c['unit'] = u
    if d is not None:
        c['default'] = d
    if mx is not None:
        c['max'] = mx
    return c

# 2026-12-02: eksik Cloudflare ürünleri (kullanıcı isteği; plan bilgileri developers.cloudflare.com, 2026-12-02)
CF_EXTRA = [
    o('Turnstile', 'Turnstile', "Form ve giriş için insan doğrulaması (CAPTCHA yerine).", "Kayıt, giriş, iletişim ve ilan formları botlardan korunacaksa.",
      "İletişim formunda görünmez Turnstile; sunucu siteverify ile doğruluyor.", "Turnstile belirteci her form gönderiminde sunucuda siteverify ile doğrulanır; tarayıcıdaki sonuç tek başına kabul edilmez."),
    o('Web Analytics', 'Web Analytics / RUM', "Çerezsiz ziyaret ve Core Web Vitals ölçümü.", "Çerez onayı gerektirmeyen ziyaret sayımı ve gerçek kullanıcı performans verisi isteniyorsa.",
      "Web Analytics panelinde sayfa görüntüleme ve LCP / INP / CLS dağılımı.", None),
    o('Analytics Engine', 'Workers Analytics Engine', "Worker'dan yazılan sunucu tarafı olay / ölçüm verisi.", "Panel kullanımı ya da API sayaçları birinci taraf olarak ölçülecekse.",
      "Panel olayları writeDataPoint ile yazılıyor, SQL API ile raporlanıyor.", "Analytics Engine'e kişisel veri (ad, e-posta, telefon, kimlik no) yazılmaz; kullanıcı yalnız takma kimlikle anılır."),
    o('AI Gateway', 'AI Gateway', "Yapay zekâ sağlayıcı çağrıları için önbellek, hız sınırı, kayıt ve sağlayıcı değiştirme.", "Sitede yapay zekâ sağlayıcısına istek gidiyorsa.",
      "Sohbet modülünün istekleri AI Gateway üzerinden sağlayıcıya gidiyor.", "Yapay zekâ çağrıları AI Gateway üzerinden yapılır; istek / yanıt kaydında kişisel veri saklanıyorsa saklama süresi ve maskeleme Yapay Zekâ Veri Kuralları'na göre ayarlanır."),
    o('WAF', 'WAF (Managed / OWASP / özel kurallar)', "Web uygulama güvenlik duvarı kural setleri.", "Herkese açık site ve API saldırılara karşı korunacaksa.",
      "Cloudflare Managed Ruleset ve OWASP Core Ruleset açık, özel kurallarla panel yolu sınırlı.", "Cloudflare Managed Ruleset ve OWASP Core Ruleset Pro ve üstü planda kullanılabilir; Free planda yalnız Free Managed Ruleset vardır."),
    o('Bot Management', 'Bot Fight Mode / Bot Management', "Bot ve kazıma koruması (Super Bot Fight Mode dahil).", "Kazıma, kimlik bilgisi denemesi ya da sahte kayıt riski varsa.",
      "Super Bot Fight Mode'da “kesin otomatik” trafik engelleniyor, doğrulanmış botlara izin veriliyor.", "Free planda yalnız Bot Fight Mode (istisna tanımlanamaz) vardır; Super Bot Fight Mode Pro ve üstü planda, puan tabanlı Bot Management ise Enterprise ekidir."),
    o('Observability', 'Workers Observability', "Worker logları, izleme ve hata görünürlüğü.", "Worker'ların log ve hatalarının panelden izlenmesi isteniyorsa.",
      "wrangler yapılandırmasında observability açık; hatalar Workers Logs'ta.", "Worker loglarına kişisel veri ve gizli değer yazılmaz."),
]

FIELDS_INTO = [
    # ---------------- B30 ----------------
    {'id': 'db_tables', 'section': 'db_engineering', 'after': 'db_tables_custom', 'type': 'records', 'label': 'Tablo Listesi', 'en': 'Database Tables',
     'explanation': "Projeye özel tabloların yapılandırılmış listesi: sahiplik, satır düzeyi güvenlik (RLS), kişisel veri ve şifreli kolonlar, çeviri tablosu, saklama süresi. Projeye Özel Tablolar metnindeki satırlar “aktar” düğmesiyle buraya taşınabilir.",
     'scenario': "Çok kiracılı ya da kişisel veri tutan veritabanları.", 'example': "listings — İlan — company_id — RLS evet — kişisel veri: contact_phone — çeviri tablosu evet — 2 yıl.",
     'rule': "Tablo listesi: {rows}.", 'agents': [A_DBA, A_KVKK],
     'columns': [
         {'id': 'name', 'label': 'Tablo', 'type': 'text', 'placeholder': 'ör. listings'},
         {'id': 'module', 'label': 'Modül', 'type': 'text', 'placeholder': 'ör. İlan'},
         {'id': 'owner', 'label': 'Sahiplik', 'type': 'select', 'options': SEL([('company_id', 'Şirket (company_id)'), ('owner_user_id', 'Kullanıcı (owner_user_id)'), ('platform', 'Platform')])},
         {'id': 'rls', 'label': 'Satır düzeyi güvenlik (RLS)', 'type': 'boolean'},
         {'id': 'pii', 'label': 'Kişisel veri kolonları', 'type': 'text', 'placeholder': 'ör. contact_phone, email'},
         {'id': 'encrypted', 'label': 'Şifreli kolonlar', 'type': 'text', 'placeholder': 'ör. national_id'},
         {'id': 'translation', 'label': 'Çeviri tablosu', 'type': 'boolean'},
         {'id': 'retention', 'label': 'Saklama süresi', 'type': 'text', 'placeholder': 'ör. 2 yıl'},
     ], 'layout': 'cards', 'summaryCols': ['module', 'owner'], 'addLabel': 'Tablo ekle'},
    # ---------------- B32 ----------------
    {'id': 'cf_next_adapter', 'section': 'cloudflare', 'after': 'cf_r2', 'type': 'select', 'label': 'Next.js Çalıştırma Yolu (Cloudflare)', 'en': 'Next.js Adapter',
     'explanation': "Next.js uygulamasının Cloudflare Workers'ta hangi araçla çalıştırılacağını belirler.", 'scenario': "Yayın platformu Cloudflare ve ön yüz Next.js ise.",
     'example': "vinext: var olan Next.js uygulamasına vinext init eklendi, Workers'a yayınlanıyor.",
     'rule': "Next.js uygulaması Cloudflare'de {label} ile çalıştırılır.", 'agents': [A_DEVOPS, A_SWE], 'showIf': CF,
     'recommend': {'field': 'deploy_platform', 'map': {'Cloudflare': ['opennext']}},
     'options': [
         o('vinext', 'vinext (Cloudflare\'in varsayılan önerisi, beta)', "BETA — Next.js API'sini Vite üzerinde yeniden uygulayan eklenti; Cloudflare'in Next.js rehberinde varsayılan yol, ancak beta olduğu için canlı projede OpenNext önerilir.", "Yeni proje ya da uyumluluk denetimini geçen uygulama.",
           "npx vinext check uyumluluk raporu temiz çıktı.", "vinext beta olduğu için üretime geçmeden önce vinext check uyumluluk denetimi çalıştırılır ve uyumsuz özellik listesi kayda geçer."),
         o('opennext', 'OpenNext (canlı proje için önerilen)', "Next.js çıktısını Workers'a uyarlayan, kararlı açık kaynak adaptör; canlı projede önerilen yol.", "Var olan OpenNext kurulumu ya da vinext uyumsuzluğu.", "@opennextjs/cloudflare ile yayın.",
           "Next.js uygulaması OpenNext Cloudflare adaptörüyle yayınlanır."),
         o('next_on_pages', 'next-on-pages (eski Pages yolu)', "Eski Cloudflare Pages adaptörü; güncel Next.js rehberinde yer almıyor.", "Yalnız var olan eski projeler.", "Eski proje taşınana kadar.",
           "next-on-pages yalnız var olan eski projede kullanılır; yeni geliştirme vinext ya da OpenNext'e taşınır."),
         o('static_export', 'Statik dışa aktarım', "next export ile statik dosyalar; sunucu tarafı özellik yok.", "İçerik sitesi, sunucu işlevi yoksa.", "Çıktı R2 / statik dosyalardan sunuluyor.",
           "Uygulama statik olarak dışa aktarılır; sunucu tarafı işlevler ayrı Worker'da yazılır."),
     ]},
    {'id': 'cf_workers_plan', 'section': 'cloudflare', 'after': 'cf_next_adapter', 'type': 'select', 'label': 'Workers Planı', 'en': 'Workers Plan',
     'explanation': "Cloudflare Workers planı (istek, işlem süresi ve ürün sınırları plana bağlıdır).", 'scenario': "Yayın platformu Cloudflare ise.", 'example': "Paid: Queues, Durable Objects ve yüksek işlem süresi sınırı.",
     'rule': "Workers planı: {label}.", 'agents': [A_FINOPS], 'showIf': CF,
     'options': [o('free', 'Free', "Ücretsiz plan.", "Düşük trafik, deneme.", "Günlük istek sınırı var.", None),
                 o('paid', 'Paid', "Ücretli Workers planı.", "Üretim uygulaması.", "Queues ve Durable Objects açık.", None)]},
    {'id': 'cf_zone_plan', 'section': 'cloudflare', 'after': 'cf_workers_plan', 'type': 'select', 'label': 'Alan Adı (Zone) Planı', 'en': 'Zone Plan',
     'explanation': "Alan adının Cloudflare planı; WAF yönetilen kural setleri plana bağlıdır (Free'de yalnız Free Managed Ruleset).", 'scenario': "Alan adı Cloudflare'deyse.",
     'example': "Pro: Cloudflare Managed Ruleset ve OWASP Core Ruleset kullanılabiliyor.", 'rule': "Alan adı planı: {label}.", 'agents': [A_FINOPS, A_APPSEC], 'showIf': CF,
     'options': [o('free', 'Free', "Ücretsiz plan; WAF'ta yalnız Free Managed Ruleset.", "Küçük site.", "—", None),
                 o('pro', 'Pro', "Cloudflare Managed Ruleset ve OWASP Core Ruleset.", "Üretim sitesi.", "Yönetilen kural seti açık.", None),
                 o('business', 'Business', "Pro + ek özellikler.", "Yüksek trafik.", "—", None),
                 o('enterprise', 'Enterprise', "Kurumsal plan.", "Büyük kurum.", "—", None)]},
    {'id': 'cf_products', 'section': 'cloudflare', 'after': 'cf_zone_plan', 'type': 'multiselect', 'label': 'Kullanılan Cloudflare Ürünleri', 'en': 'Cloudflare Products',
     'explanation': "Projede kullanılacak Cloudflare ürünleri; Containers, Workers AI ve Cloudflare for SaaS Hizmet Kaydı'na da girilmelidir.", 'scenario': "Yayın platformu Cloudflare ise.",
     'example': "R2, Images, Queues, Hyperdrive, Turnstile.", 'rule': "Kullanılan Cloudflare ürünleri: {labels}.", 'agents': [A_CLOUD, A_FINOPS], 'showIf': CF,
     'options': [o(v, v, "Cloudflare ürünü: " + v + ".", "Projede " + v + " gerekiyorsa.", v + " projede kullanılıyor.", None) for v in
                 ['Hyperdrive', 'R2', 'Images', 'Stream', 'Queues', 'Cron', 'Workflows', 'Durable Objects', 'KV', 'D1', 'Containers', 'Access / Zero Trust', 'for SaaS', 'Logpush', 'Secrets Store', 'Browser Rendering', 'Workers AI']]
                + CF_EXTRA},
    {'id': 'cf_worker_split', 'section': 'cloudflare', 'after': 'cf_products', 'type': 'records', 'label': 'Worker Dağılımı', 'en': 'Worker Split',
     'explanation': "Hangi Worker'ın hangi uygulama / alt alan adlarını sunduğu.", 'scenario': "Birden çok Worker varsa.", 'example': "web — www, apex; panel — panel.ornek.com; api — api.ornek.com.",
     'rule': "Worker dağılımı: {rows}.", 'agents': [A_DEVOPS], 'showIf': CF,
     'columns': [{'id': 'name', 'label': 'Worker', 'type': 'text', 'placeholder': 'ör. web'}, {'id': 'scope', 'label': 'Uygulama / alt alan adları', 'type': 'text', 'placeholder': 'ör. www.ornek.com, ornek.com'}],
     'addLabel': 'Worker ekle'},
    # ---------------- B34 ----------------
    {'id': 'upload_limits', 'section': 'storage', 'after': 'upload_security', 'type': 'matrix', 'label': 'Dosya Boyutu Sınırları', 'en': 'Upload Limits',
     'explanation': "Yüklenebilecek dosyaların en büyük boyutu; sınır sunucuda denetlenir.", 'scenario': "Dosya yükleme varsa.", 'example': "Görsel 15 MB, video 500 MB, belge 10 MB.",
     'rule': "Dosya boyutu sınırları: {rows}; sınır sunucuda denetlenir, aşan dosya reddedilir.", 'agents': [A_SWE, A_APPSEC], 'rows': [{'id': 'max', 'label': 'En büyük'}],
     'cols': [num('image_mb', 'Görsel', 'MB', 15, 0, 1, 500), num('video_mb', 'Video', 'MB', 500, 0, 1, 10000), num('doc_mb', 'Belge', 'MB', 10, 0, 1, 1000)]},
    {'id': 'upload_types', 'section': 'storage', 'after': 'upload_limits', 'type': 'multiselect', 'label': 'İzin Verilen Dosya Türleri', 'en': 'Upload Types',
     'explanation': "Kullanıcıların yükleyebileceği dosya türleri; tür içerikten (MIME / imza) denetlenir.", 'scenario': "Dosya yükleme varsa.", 'example': "JPEG, PNG, HEIC, WebP, PDF, MP4.",
     'rule': "Yüklenebilecek dosya türleri: {labels}; tür uzantıdan değil içerikten denetlenir.", 'agents': [A_APPSEC],
     'options': [o(v, l, ex, sc, eg, rd) for v, l, ex, sc, eg, rd in [
         ('jpeg', 'JPEG', "Fotoğraf.", "Görsel yükleme.", "İlan fotoğrafı.", None), ('png', 'PNG', "Görsel.", "Görsel yükleme.", "Logo.", None),
         ('heic', 'HEIC', "iPhone fotoğrafı.", "Mobil yükleme.", "Telefon fotoğrafı.", "HEIC dosyaları sunucuda JPEG / WebP'ye dönüştürülür."),
         ('webp', 'WebP', "Web görseli.", "Görsel yükleme.", "—", None), ('pdf', 'PDF', "Belge.", "Belge yükleme.", "Yetki belgesi.", "PDF'ler aktif içerik (JavaScript) için taranır ve indirme olarak sunulur."),
         ('mp4', 'MP4', "Video.", "Video yükleme.", "Tanıtım videosu.", None),
         ('svg', 'SVG', "Vektör görsel; içinde betik olabilir.", "Yalnız güvenilen kullanıcılar.", "Kurum logosu.", "SVG yüklenirse temizlenir (betik ve dış bağlantılar çıkarılır) ve ayrı alan adından ya da Content-Disposition: attachment ile sunulur."),
         ('html', 'HTML', "HTML dosyası; XSS riski.", "Önerilmez.", "—", "HTML dosyası yüklenirse yalnız indirme olarak ve ayrı alan adından sunulur; sayfa içinde açılmaz.")]]},
    {'id': 'user_svg_upload', 'section': 'storage', 'after': 'upload_types', 'type': 'boolean', 'label': 'Kullanıcılar SVG Yükleyebilir', 'en': 'User SVG Upload',
     'explanation': "Kullanıcıların SVG yükleyip yükleyemeyeceği (SVG betik içerebilir).", 'scenario': "Dosya yükleme varsa.", 'example': "Hayır: SVG yalnız yönetici tarafından, temizlenerek yüklenir.",
     'rule': "Kullanıcıların SVG yüklemesi {booltext}.", 'agents': [A_APPSEC],
     'yes': {'scenario': "Kurumlar vektör logo yüklüyorsa.", 'example': "SVG temizlenerek kabul ediliyor."},
     'no': {'scenario': "Önerilen.", 'example': "SVG yükleme reddediliyor."}},
    {'id': 'av_scan_engine', 'section': 'storage', 'after': 'user_svg_upload', 'type': 'select', 'label': 'Virüs Tarama Motoru', 'en': 'AV Scan Engine',
     'explanation': "Yüklenen dosyaların hangi motorla taranacağı.", 'scenario': "Yükleme standartlarında virüs taraması seçiliyse.", 'example': "ClamAV (Cloudflare Containers): yükleme kuyruğa giriyor, temizse yayımlanıyor.",
     'rule': "Virüs taraması: {label}.", 'agents': [A_APPSEC, A_DEVOPS], 'showIf': [{'field': 'upload_security', 'in': ['Virus Scan']}],
     'options': [o('clamav_containers', 'ClamAV (Cloudflare Containers)', "ClamAV Cloudflare Containers'ta çalışır.", "Altyapı Cloudflare'deyse.", "Tarama Container'da.", None),
                 o('clamav_server', 'ClamAV (kendi sunucusu)', "ClamAV ayrı sunucuda.", "Sunucu altyapısı varsa.", "Tarama sunucusu.", None),
                 o('commercial_api_eu', 'Ticari tarama API\'si (AB)', "AB bölgesinde ticari tarama hizmeti.", "Yönetilen hizmet isteniyorsa.", "Dosya API'ye gönderiliyor.", "Ticari tarama hizmeti Hizmet Kaydı'na girilir; dosyalar AB bölgesinde işlenir."),
                 o('provider_builtin', 'Depolama sağlayıcısının yerleşik taraması', "Depolama hizmetinin kendi taraması.", "Sağlayıcı sunuyorsa.", "Yerleşik tarama açık.", None)]},
    {'id': 'quarantine_flow', 'section': 'storage', 'after': 'av_scan_engine', 'type': 'boolean', 'label': 'Karantina Akışı', 'en': 'Quarantine Flow',
     'explanation': "Yüklenen dosyanın tarama bitene kadar karantinada bekleyip bekletilmeyeceği.", 'scenario': "Virüs taraması varsa.", 'example': "Dosya “inceleniyor” durumunda; temizse yayımlanıyor, değilse siliniyor.",
     'rule': "Yüklenen dosyaların tarama bitene kadar karantinada bekletilmesi {booltext}.", 'agents': [A_APPSEC], 'showIf': [{'field': 'upload_security', 'in': ['Virus Scan']}],
     'yes': {'scenario': "Önerilen.", 'example': "Tarama bitmeden dosya herkese açık olmuyor."}, 'no': {'scenario': "Tarama anlık ise.", 'example': "Dosya taramayla birlikte yayımlanıyor."}},
    # ---------------- B44 ----------------
    {'id': 'cwv_targets', 'section': 'performance', 'after': 'cwv', 'type': 'matrix', 'label': 'Web Performansı Hedefleri (Sayısal)', 'en': 'CWV Targets',
     'explanation': "Core Web Vitals ve yardımcı metriklerin sayısal hedefleri (75. yüzdelik). Önerilenler web.dev'in “iyi” eşikleridir.", 'scenario': "Bütün siteler.",
     'example': "LCP 2,5 sn, INP 200 ms, CLS 0,1, TTFB 800 ms, FCP 1,8 sn.",
     'rule': "Web performansı hedefleri (75. yüzdelik, gerçek kullanıcı verisi): {rows}.", 'agents': [A_SRE, A_SWE], 'rows': [{'id': 'target', 'label': 'Hedef'}],
     'cols': [num('lcp_s', 'LCP', 'sn', 2.5, 1, 0, 10), num('inp_ms', 'INP', 'ms', 200, 0, 0, 2000), num('cls', 'CLS', None, 0.1, 2, 0, 1),
              num('ttfb_ms', 'TTFB', 'ms', 800, 0, 0, 5000), num('cache_ttfb_ms', 'Önbellekten TTFB', 'ms', None, 0, 0, 5000), num('fcp_s', 'FCP', 'sn', 1.8, 1, 0, 10)]},
    {'id': 'lighthouse_thresholds', 'section': 'performance', 'after': 'lighthouse', 'type': 'matrix', 'label': 'Lighthouse Eşikleri', 'en': 'Lighthouse Thresholds',
     'explanation': "Lighthouse kalite kapısında sayfa türüne göre en düşük puanlar (0–100).", 'scenario': "Lighthouse kalite kapısı açıksa.", 'example': "Herkese açık: Performance 90, Accessibility 100; Paneller: Performance 80.",
     'rule': "Lighthouse eşikleri: {rows}; eşiğin altında kalan sayfa yayına çıkmaz.", 'agents': [A_SRE], 'showIf': [{'field': 'lighthouse', 'in': [True]}],
     'rows': [{'id': 'public', 'label': 'Herkese açık sayfalar'}, {'id': 'panels', 'label': 'Paneller'}],
     'cols': [num('performance', 'Performance', None, 90, 0, 0, 100), num('accessibility', 'Accessibility', None, 100, 0, 0, 100),
              num('best_practices', 'Best Practices', None, 100, 0, 0, 100), num('seo', 'SEO', None, 100, 0, 0, 100)]},
    {'id': 'perf_budget', 'section': 'performance', 'after': 'cwv_targets', 'type': 'matrix', 'label': 'Performans Bütçesi', 'en': 'Performance Budget',
     'explanation': "Sayfa başına en büyük JavaScript, CSS, görsel boyutu, istek ve üçüncü taraf alan adı sayısı. CWV ve Lighthouse kuralları bu değerlere başvurur; başka yerde ayrıca yazılmaz.",
     'scenario': "Bütün siteler.", 'example': "JS 170 KB, CSS 50 KB (sıkıştırılmış).",
     'rule': "Performans bütçesi (sayfa başına, sıkıştırılmış): {rows}; derlemede aşılırsa uyarı verilir.", 'agents': [A_SRE, A_SWE], 'rows': [{'id': 'target', 'label': 'En çok'}],
     'cols': [num('js_kb', 'JavaScript', 'KB', 170, 0, 0, 5000), num('css_kb', 'CSS', 'KB', 50, 0, 0, 2000), num('img_mb', 'Görsel', 'MB', None, 1, 0, 50),
              num('requests', 'İstek', 'adet', None, 0, 0, 500), num('third_party', 'Üçüncü taraf alan adı', 'adet', None, 0, 0, 50)]},
    {'id': 'slo_numbers', 'section': 'performance_eng', 'after': 'slo_targets', 'type': 'matrix', 'label': 'SLO Sayıları', 'en': 'SLO Numbers',
     'explanation': "Hizmet seviyesi hedeflerinin sayıları (30 günlük pencere).", 'scenario': "SLO tanımlanıyorsa.", 'example': "Erişilebilirlik %99,9, p95 400 ms, 5xx %0,1.",
     'rule': "SLO sayıları (30 günlük pencere): {rows}.", 'agents': [A_SRE], 'rows': [{'id': 'target', 'label': 'Hedef'}],
     'cols': [num('uptime_pct', 'Erişilebilirlik', '%', 99.9, 3, 90, 100), num('p95_ms', 'p95 yanıt', 'ms', None, 0, 0, 10000), num('err5xx_pct', '5xx oranı', '%', None, 2, 0, 100),
              num('db_p95_ms', 'Veritabanı p95', 'ms', None, 0, 0, 10000), num('otp_p95_s', 'Kod teslimi p95', 'sn', None, 0, 0, 600)]},
    {'id': 'coverage_targets', 'section': 'testing', 'after': 'tests', 'type': 'matrix', 'label': 'Test Kapsamı Hedefi', 'en': 'Coverage Targets',
     'explanation': "Test kapsamı hedefi: iş kuralı (domain) katmanı ve genel.", 'scenario': "Birim / entegrasyon testi varsa.", 'example': "Domain %90, genel %70.",
     'rule': "Test kapsamı hedefi: {rows}; hedefin altına düşen değişiklik birleştirilmez.", 'agents': [A_SWE], 'rows': [{'id': 'target', 'label': 'En az'}],
     'cols': [num('domain_pct', 'Domain katmanı', '%', None, 0, 0, 100), num('overall_pct', 'Genel', '%', None, 0, 0, 100)]},
]

# 2026-12-02: WAF ya da Bot koruması ürünü seçiliyse Cloudflare WAF kararı Evet türetilir; Turnstile seçiliyse Bot Koruması önerisi
FIELD_SET = [
    {'field': 'cf_waf', 'set': {'derive': {'from': 'cf_products', 'map': {'WAF': True, 'Bot Management': True}}}},
    {'field': 'turnstile_security', 'set': {'recommend': {'field': 'cf_products', 'map': {'Turnstile': ['Cloudflare Turnstile']}}}},
]

PART = {'fields_into': FIELDS_INTO, 'field_set': FIELD_SET}
