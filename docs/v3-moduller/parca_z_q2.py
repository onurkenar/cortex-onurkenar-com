# -*- coding: utf-8 -*-
"""Etiketsiz B maddeleri — 2. parti (2026-12-01, Cortex Geliştirme Talimatı §2: B33, B36, B37, B39, B43, B46, B47, B48;
B31 parca_cms_mobil.py'de). Davranış v26-p1.js'nin yedinci bloğunda (Q2_CORE: uyarılar, Hizmet Kaydı eşleşmesi, kural cümleleri).
Doğrulanan (2026-12-01): PostgreSQL 18 belgesi — uuidv7() çekirdekte ("Generates a version 7 (time-ordered) UUID"), eklenti gerekmez;
NIST SP 800-63B-4 (26 Ağustos 2025) §3.1.1.2 — tek faktörlü parolada en az 15, yalnız çok faktörlü doğrulamanın parçası olan parolada
en az 8 karakter; en az 64 karakterlik parolaya izin verilmeli, parola kırpılmadan doğrulanmalı.
Dokümandan farklar:
- B39 parola alt sınırının önerilen değeri 12 değil 15 (NIST 800-63B-4, tek faktörlü); 8–14 seçilirse uyarı.
- B46 post_monitoring boolean kaldı (yayın kontrolleri ve öneriler ona bağlı); "Evet" iken açılan post_monitoring_items ve rollout_steps eklendi.
- B36 cdn_third_party Hizmet Kaydı'ndan zaten türüyor (G3); yalnız sayı alanları eklendi.
- B43 pentest_test_accounts zaten Roller tablosundan kurala yazılıyor (B27); yalnız csp_mode eklendi.
- B48 GFS katman sayıları tek satırlı sütunlu matris; backup_access iki kişi kuralı G7'de (TWO_O)."""


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


def num(i, l, u, d=None, mn=0, mx=None):
    c = {'id': i, 'label': l, 'type': 'number', 'min': mn, 'decimals': 0}
    if u:
        c['unit'] = u
    if d is not None:
        c['default'] = d
    if mx is not None:
        c['max'] = mx
    return c


A_DBA = 'poz:bilgi-teknolojileri:15.02/veritabani-yonetimi/kidemli-veritabani-yoneticisi'
A_SWE = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'
A_DEVOPS = 'poz:bilgi-teknolojileri:15.05/devops-sre-ve-yayin-yonetimi/kidemli-devops-muhendisi'
A_SRE = 'poz:bilgi-teknolojileri:15.05/devops-sre-ve-yayin-yonetimi/site-guvenilirlik-muhendisi'
A_APPSEC = 'poz:siber-guvenlik:16.06/guvenli-yazilim-gelistirme-yasam-dongusu/kidemli-uygulama-guvenligi-uzmani'
A_CODESEC = 'poz:siber-guvenlik:16.06/devsecops-ve-kod-guvenligi/kod-guvenligi-uzmani'
A_CIAM = 'poz:siber-guvenlik:16.05/kimlik-dogrulama-ve-musteri-kimligi-guvenligi/ciam-guvenligi-uzmani'
A_KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'
A_DOC = 'poz:bilgi-teknolojileri:15.05/yazilim-kalitesi-test-ve-dokumantasyon/teknik-dokumantasyon-uzmani'
A_BKP = 'poz:bilgi-teknolojileri:15.02/yedekleme-depolama-ve-felaket-kurtarma/kidemli-depolama-ve-yedekleme-uzmani'
MEM = [{'field': 'member_mode', 'in': ['Open', 'Approval', 'Invite']}]
LIST_ANY = [[{'field': 'modules_extra', 'in': ['listings']}], [{'field': 'sector_regulations', 'in': ['realestate']}]]
SEL = lambda L: [{'value': v, 'label': l} for v, l in L]

FIELDS_INTO = [
    # ---------------- B33 ----------------
    {'id': 'db_extensions', 'section': 'database', 'after': 'orm', 'type': 'multiselect', 'label': 'PostgreSQL Eklentileri ve Özellikleri', 'en': 'PostgreSQL Extensions',
     'showIf': [{'field': 'db_engine', 'in': ['PostgreSQL']}], 'agents': [A_DBA],
     'explanation': "Kullanılacak PostgreSQL eklentilerini ve yerleşik özellikleri belirler. Eklenti sağlayıcıda desteklenmeli; migration'da açıkça kurulur.",
     'scenario': "Ana veritabanı PostgreSQL ise.", 'example': "PostGIS ile harita sınırı içindeki ilanlar; pg_trgm ile yazım hatasına dayanıklı arama.",
     'rule': "PostgreSQL eklentileri ve özellikleri: {labels}. Eklentiler migration'da CREATE EXTENSION ile kurulur ve sağlayıcının desteklediği sürümle sabitlenir.",
     'options': [
         o('postgis', 'PostGIS (konum ve harita sorguları)', "Nokta, alan ve mesafe sorguları.", "Harita, yakınlık ya da bölge aramaları varsa.", "Haritadaki çerçeve içindeki ilanlar.",
           "Konum verisi geography / geometry türünde, GiST indeksiyle tutulur; koordinatlar WGS 84 (SRID 4326)."),
         o('pgcrypto', 'pgcrypto', "Veritabanında karma ve şifreleme işlevleri.", "Veritabanı içinde karma ya da şifreleme gerekiyorsa.", "digest() ile karma.",
           "pgcrypto yalnız gerekli işlevler için kullanılır; anahtar SQL metnine yazılmaz (anahtar sunucuda kısa süre görünür, bu yüzden hassas kolon şifrelemesi uygulama düzeyinde yapılır)."),
         o('pg_trgm', 'pg_trgm (benzerlik araması)', "Trigram ile benzer metin araması.", "Ad, adres, başlıkta bulanık arama varsa.", "“Kadıkoy” araması “Kadıköy”ü bulur.",
           "Bulanık arama alanlarında pg_trgm GIN indeksi kullanılır."),
         o('uuid_v7', 'Zaman sıralı UUID (UUIDv7)', "PostgreSQL 18'de yerleşik uuidv7() işlevi; daha eski sürümde uygulamada üretilir.", "Birincil anahtar UUID olacaksa.", "id uuid DEFAULT uuidv7().",
           "Birincil anahtarlar zaman sıralı UUIDv7'dir (PostgreSQL 18 ve sonrasında uuidv7(), öncesinde uygulamada üretilir); sıralı olduğu için indeks parçalanması azalır, oluşturma zamanı kimlikten okunabildiği için dışarıya açık kimliklerde bu bilgi gizli değildir."),
         o('pg_stat_statements', 'pg_stat_statements (sorgu istatistikleri)', "Yavaş ve sık sorguların istatistiği.", "Performans izlenecekse.", "En yavaş 10 sorgu haftalık incelenir.",
           "pg_stat_statements açılır; en yavaş ve en sık sorgular düzenli incelenir."),
         # 2026-12-02 (Cortex Geliştirme Talimatı H10)
         o('unaccent', 'unaccent (aksan / karakter duyarsız arama)', "Aksanlı ve özel harfleri sadeleştirerek karaktersiz yazılan aramaları eşleştirir.",
           "Kullanıcılar Türkçe karakter kullanmadan arama yapıyorsa.", "“sisli” araması “Şişli”yi, “kadikoy” araması “Kadıköy”ü bulur.",
           "Aramaya konu tablolarda sadeleştirilmiş bir arama sütunu, veritabanında üretilen sütun (generated column) olarak tutulur. Metin önce dile özgü kurala göre küçük harfe çevrilir (Türkçede İ→i, I→ı), sonra unaccent ile sadeleştirilir. unaccent, IMMUTABLE bir sarmalayıcı işlevle çağrılır. pg_trgm GIN indeksi bu sütun üzerindedir. Kullanıcının arama metni de aynı işlemden geçer."),
         o('pgvector', 'pgvector (vektör / anlamsal arama)', "Yapay zekâ gömmeleriyle (embedding) anlam benzerliği araması yapar.",
           "Doğal dille anlamsal arama veya benzer kayıt önerisi yapılacaksa.", "“Sessiz çalışan, küçük bir kahve makinesi” araması anlamca benzer kayıtları bulur.",
           "Vektör boyutu seçilen yapay zekâ modeline göre belirlenir. HNSW indeksi kullanılır. Gömmeler arka plan işinde üretilir; mevcut kayıtlar kurulumdan sonra toplu işlenir."),
     ]},
    {'id': 'db_region', 'section': 'database', 'after': 'db_extensions', 'type': 'select', 'label': 'Veritabanı Bölgesi', 'en': 'Database Region', 'agents': [A_DBA, A_KVKK],
     'explanation': "Ana veritabanının barındırıldığı bölgeyi belirler. Yurt dışı bölge kişisel veri aktarımı sayılır (KVKK m. 9).",
     'scenario': "Yönetilen veritabanı ya da bulut kullanılacaksa.", 'example': "AB (Frankfurt): uygulama sunucusuna yakın, KVKK m. 9 dayanağı Hizmet Kaydı'nda yazılı.",
     'rule': "Ana veritabanının bölgesi: {label}.",
     'options': [
         o('eu_central', 'AB — Orta Avrupa (ör. Frankfurt)', "AB'de orta bölge.", "Türkiye'ye yakın AB bölgesi isteniyorsa.", "eu-central-1.",
           "Veritabanı AB'de orta Avrupa bölgesindedir; yurt dışı aktarım dayanağı Hizmet ve Veri İşleyen Kaydı'nda yazılıdır."),
         o('eu_west', 'AB — Batı Avrupa', "AB'de batı bölgesi.", "Sağlayıcının orta bölgesi yoksa.", "eu-west.",
           "Veritabanı AB'de batı Avrupa bölgesindedir; yurt dışı aktarım dayanağı Hizmet ve Veri İşleyen Kaydı'nda yazılıdır."),
         o('tr', 'Türkiye', "Türkiye'deki veri merkezi.", "Veri Türkiye'de kalmalıysa.", "İstanbul veri merkezi.", "Veritabanı Türkiye'deki veri merkezindedir."),
         o('us', 'ABD', "ABD bölgesi.", "Hedef kitle ABD'deyse.", "us-east.",
           "Veritabanı ABD'dedir; yurt dışı aktarım dayanağı Hizmet ve Veri İşleyen Kaydı'nda yazılıdır."),
     ]},
    {'id': 'db_plan', 'section': 'database', 'after': 'db_region', 'type': 'text', 'label': 'Veritabanı Planı', 'en': 'Database Plan', 'agents': [A_DBA],
     'placeholder': 'ör. Launch planı, 1 GB depolama; büyüyünce Scale',
     'explanation': "Sağlayıcıda kullanılacak plan ve sınırları (depolama, işlem süresi, dal sayısı).", 'scenario': "Yönetilen veritabanı kullanılacaksa.",
     'example': "Launch planı; depolama sınırı aşılmadan önce uyarı.", 'rule': "Veritabanı planı: {value}. Plan sınırlarına yaklaşınca uyarı verilir."},
    {'id': 'db_branching', 'section': 'database', 'after': 'db_plan', 'type': 'multiselect', 'label': 'Veritabanı Dalları', 'en': 'Database Branching', 'agents': [A_DBA, A_DEVOPS],
     'explanation': "Sağlayıcı veritabanı dalı (branch) destekliyorsa hangi amaçlarla kullanılacağını belirler.", 'scenario': "Dal destekleyen yönetilen veritabanı varsa.",
     'example': "Her pull request için önizleme dalı; birleştirilince silinir.", 'rule': "Veritabanı dalları: {labels}. Dallarda gerçek kişisel veri bulunmaz ya da maskelenir.",
     'options': [
         o('preview_per_pr', 'Pull request başına önizleme dalı', "Her PR kendi veritabanı dalını alır.", "Önizleme ortamı varsa.", "PR kapanınca dal silinir.",
           "Her pull request için ayrı dal açılır, PR kapanınca silinir; dal verisi maskeli ya da sentetiktir."),
         o('staging_branch', 'Staging dalı', "Hazırlık ortamı için sürekli dal.", "Staging ortamı varsa.", "Staging migration'ları burada denenir.", "Staging ortamı ayrı daldadır; migration önce burada çalıştırılır."),
         o('restore_branch', 'Geri yükleme dalı', "Belirli ana dönen dal açarak veri kurtarma.", "Hızlı geri yükleme isteniyorsa.", "Silinen kayıt geçmiş andan açılan dalda bulunup taşınır.",
           "Veri kurtarmada önce geçmiş andan dal açılır, veri oradan doğrulanarak taşınır; ana veritabanı doğrudan geri sarılmaz."),
     ]},
    {'id': 'db_access', 'section': 'database', 'after': 'db_branching', 'type': 'multiselect', 'label': 'Veritabanı Erişim Kuralları', 'en': 'Database Access Rules', 'agents': [A_DBA, A_APPSEC],
     'explanation': "Veritabanına kimin, nereden ve hangi rolle bağlanacağını belirler.", 'scenario': "Her projede.",
     'example': "Uygulama rolü RLS'yi atlayamaz; migration'lar ayrı rolle çalışır.", 'rule': "Veritabanı erişimi: {labels}.",
     'options': [
         o('ip_allowlist', 'IP izin listesi', "Yalnız tanımlı adreslerden bağlantı.", "Sağlayıcı destekliyorsa.", "Yalnız uygulama sunucusu ve VPN.", "Veritabanına yalnız izin listesindeki adreslerden bağlanılır."),
         o('tls_verify_full', 'TLS ve sertifika doğrulaması (verify-full)', "Bağlantıda sunucu sertifikası ve ad doğrulanır.", "Her uzak bağlantıda.", "sslmode=verify-full.",
           "Bağlantılar TLS ile ve sunucu sertifikası doğrulanarak (sslmode=verify-full) kurulur."),
         o('no_bypassrls_app_role', 'Uygulama rolü RLS\'yi atlayamaz', "Uygulamanın rolü BYPASSRLS ve tablo sahibi değildir.", "Satır düzeyi güvenlik varsa.", "app_user rolü yalnız DML yetkili.",
           "Uygulama rolü tablo sahibi değildir ve BYPASSRLS yetkisi yoktur; RLS politikaları FORCE ile tablo sahibine de uygulanır."),
         o('separate_migration_role', 'Migration için ayrı rol', "Şema değişikliği yalnız migration rolüyle.", "Her projede.", "CI migration rolüyle çalışır.",
           "Şema değişikliği yalnız ayrı migration rolüyle yapılır; uygulama rolünün DDL yetkisi yoktur."),
     ]},
    # ---------------- B36 ----------------
    {'id': 'cdn_hit_ratio_target', 'section': 'cdn', 'after': 'cdn_monitoring', 'type': 'number', 'label': 'Önbellek İsabet Oranı Hedefi', 'en': 'Cache Hit Ratio Target',
     'showIf': [{'field': 'cdn_monitoring', 'in': ['hit_ratio']}], 'unit': '%', 'min': 50, 'max': 100, 'default': 90, 'agents': [A_SRE],
     'explanation': "Statik dosyalarda hedeflenen önbellek isabet oranı. Altına düşünce önbellek kuralları incelenir.", 'scenario': "CDN izlemede isabet oranı seçiliyse.",
     'example': "%90: 10 istekten 9'u kenardan karşılanır.", 'rule': "Statik dosyalarda önbellek isabet oranı hedefi {value}; altına düşünce önbellek anahtarı ve süreleri incelenir."},
    {'id': 'stale_if_error_hours', 'section': 'cdn', 'after': 'cdn_hit_ratio_target', 'type': 'number', 'label': 'Kaynak Hatasında Bayat İçerik Süresi', 'en': 'stale-if-error Window',
     'showIf': [{'field': 'cdn_cache_rules', 'in': ['stale_error']}], 'unit': 'saat', 'min': 1, 'max': 168, 'default': 24, 'agents': [A_SRE],
     'explanation': "Kaynak sunucu hata verdiğinde herkese açık sayfaların en çok ne kadar süre önbellekten (bayat) sunulacağı.", 'scenario': "Önbellek kurallarında stale-if-error seçiliyse.",
     'example': "24 saat: stale-if-error=86400.", 'rule': "Kaynak hatasında herkese açık sayfalar en çok {value} önbellekten sunulur (stale-if-error)."},
    # ---------------- B37 ----------------
    {'id': 'feature_flag_tool', 'section': 'env_config', 'after': 'env_rules', 'type': 'select', 'label': 'Özellik Bayrağı Aracı', 'en': 'Feature Flag Tool',
     'showIf': [{'field': 'env_rules', 'in': ['Feature Flags']}], 'agents': [A_DEVOPS],
     'explanation': "Özellik bayraklarının kendi altyapımızda mı, bir hizmetle mi yönetileceğini belirler.", 'scenario': "Özellik bayrağı kullanılacaksa.",
     'example': "Kendi KV / veritabanı tablosu: bayraklar panelden açılıp kapanır.", 'rule': "Özellik bayrakları: {label}.",
     'options': [
         o('own_kv_db', 'Kendi altyapımız (KV / veritabanı)', "Bayraklar kendi tablomuzda ya da KV'de.", "Az sayıda bayrak varsa.", "flags tablosu.",
           "Özellik bayrakları kendi KV / veritabanı tablomuzda tutulur; değişiklik panelden yetkiyle yapılır ve kaydedilir."),
         o('launchdarkly', 'LaunchDarkly', "Barındırılan bayrak hizmeti.", "Hedefleme ve deney ihtiyacı büyükse.", "Yüzde bazlı açılış.",
           "Özellik bayrakları LaunchDarkly ile yönetilir; sunucu anahtarı gizli değerdir, istemciye yalnız istemci anahtarı verilir."),
         o('growthbook', 'GrowthBook', "Açık kaynak bayrak ve deney aracı.", "Kendi barındırma ya da bulut sürümü.", "A/B deneyi bayrakla.",
           "Özellik bayrakları GrowthBook ile yönetilir; kendi barındırılıyorsa veri sunucumuzda kalır."),
         o('unleash', 'Unleash', "Açık kaynak bayrak aracı.", "Kendi barındırma isteniyorsa.", "Ortama göre bayrak.",
           "Özellik bayrakları Unleash ile yönetilir; API anahtarları ortama göre ayrıdır."),
     ]},
    {'id': 'queues', 'section': 'jobs', 'after': 'background_jobs', 'type': 'records', 'label': 'Kuyruklar', 'en': 'Queues', 'addLabel': 'Kuyruk ekle',
     'showIf': [{'field': 'background_jobs', 'in': ['Queue']}], 'agents': [A_SWE],
     'explanation': "Projede kullanılacak iş kuyruklarını, amaçlarını, önceliklerini ve kurum başına hız sınırlarını listeler.", 'scenario': "Arka plan işlerinde kuyruk seçiliyse.",
     'example': "notifications — bildirim gönderimi — yüksek — kurum başına 100/dk.", 'rule': "Kuyruklar: {rows}.",
     'columns': [
         {'id': 'name', 'label': 'Kuyruk', 'type': 'text', 'placeholder': 'ör. notifications'},
         {'id': 'purpose', 'label': 'Amaç', 'type': 'text', 'placeholder': 'ör. bildirim gönderimi'},
         {'id': 'priority', 'label': 'Öncelik', 'type': 'select', 'options': SEL([('high', 'Yüksek'), ('normal', 'Normal'), ('low', 'Düşük')])},
         {'id': 'tenant_rate', 'label': 'Kurum başına hız sınırı', 'type': 'text', 'placeholder': 'ör. 100/dk'},
     ]},
    {'id': 'cron_jobs', 'section': 'jobs', 'after': 'queues', 'type': 'records', 'label': 'Zamanlanmış Görevler', 'en': 'Cron Jobs', 'addLabel': 'Görev ekle',
     'showIf': [{'field': 'background_jobs', 'in': ['Cron']}], 'agents': [A_SWE],
     'explanation': "Zamanlanmış görevleri, sıklıklarını ve saat dilimlerini listeler.", 'scenario': "Arka plan işlerinde cron seçiliyse.",
     'example': "Süresi dolan ilanları kapat — her gün 03:00 — Europe/Istanbul.", 'rule': "Zamanlanmış görevler: {rows}. Görevler idempotenttir; aynı görev iki kez çalışırsa sonuç değişmez.",
     'columns': [
         {'id': 'task', 'label': 'Görev', 'type': 'text', 'placeholder': 'ör. süresi dolan ilanları kapat'},
         {'id': 'schedule', 'label': 'Sıklık', 'type': 'text', 'placeholder': 'ör. her gün 03:00 (0 3 * * *)'},
         {'id': 'tz', 'label': 'Saat dilimi', 'type': 'select', 'options': SEL([('Europe/Istanbul', 'Europe/Istanbul'), ('UTC', 'UTC')])},
     ]},
    {'id': 'job_retry_max', 'section': 'jobs', 'after': 'cron_jobs', 'type': 'number', 'label': 'En Çok Deneme Sayısı', 'en': 'Max Retry Attempts',
     'showIf': [{'field': 'background_jobs', 'in': ['Retry']}], 'min': 1, 'max': 20, 'default': 5, 'agents': [A_SWE],
     'explanation': "Başarısız bir işin en çok kaç kez yeniden deneneceği; sonra hatalı işler kuyruğuna gider.", 'scenario': "Yeniden deneme politikası seçiliyse.",
     'example': "5 deneme, sonra dead letter.", 'rule': "Başarısız işler en çok {value} kez denenir; sonra hatalı işler kuyruğuna alınır ve uyarı üretilir."},
    {'id': 'job_retry_delays', 'section': 'jobs', 'after': 'job_retry_max', 'type': 'text', 'label': 'Deneme Aralıkları', 'en': 'Retry Backoff',
     'showIf': [{'field': 'background_jobs', 'in': ['Retry']}], 'agents': [A_SWE], 'placeholder': 'ör. 1 dk, 5 dk, 30 dk, 2 saat, 12 saat',
     'explanation': "Denemeler arasındaki bekleme süreleri (artan aralıklarla).", 'scenario': "Yeniden deneme politikası seçiliyse.", 'example': "1 dk, 5 dk, 30 dk, 2 saat, 12 saat.",
     'rule': "Deneme aralıkları: {value} (rastgele sapmayla, aynı anda yığılma olmadan)."},
    # ---------------- B39 ----------------
    {'id': 'member_field_timing', 'section': 'membership', 'after': 'member_signup_fields', 'type': 'matrix', 'label': 'Bilgiler Ne Zaman Alınır', 'en': 'Progressive Data Collection',
     'showIf': MEM, 'rowsFrom': 'member_signup_fields', 'rowHead': 'Bilgi', 'agents': [A_KVKK, A_SWE],
     'rows': [{'id': v, 'label': l} for v, l in [('Email', 'E-posta adresi'), ('FullName', 'Ad soyad'), ('Phone', 'Telefon numarası'), ('Username', 'Kullanıcı adı'), ('BirthDate', 'Doğum tarihi'),
              ('Company', 'Firma / unvan'), ('Address', 'Adres'), ('TCKN', 'T.C. kimlik numarası')]],
     'explanation': "Kayıtta istenen her bilginin kayıt sırasında mı, yoksa ihtiyaç doğduğunda mı (üyelik yükseltme, fatura, sipariş) alınacağını belirler (kademeli toplama — veri en aza indirme).",
     'scenario': "Kayıt alanlarından bazıları yalnız belirli işlemlerde gerekiyorsa.", 'example': "Adres kayıtta değil, ilk siparişte; T.C. kimlik numarası yalnız faturada.",
     'rule': "Kayıt bilgileri ihtiyaç anında alınır: {rows}. Bir bilgi ancak gerektiren işlem başladığında istenir; o işlem yapılmadıysa toplanmaz.",
     'options': [
         o('signup', 'Kayıtta', "Kayıt formunda.", "Hesap için zorunlu bilgiler.", "E-posta kayıtta.", None),
         o('on_upgrade', 'Üyelik yükseltmede', "Satıcı / ilan veren / kurum hesabına geçişte.", "Yükseltmede gereken bilgiler.", "Firma unvanı kurum hesabına geçişte.", None),
         o('on_invoice', 'Fatura kesilirken', "İlk faturalı işlemde.", "Fatura için gereken bilgiler.", "T.C. kimlik / vergi no faturada.", None),
         o('on_order', 'Sipariş / rezervasyonda', "İlk sipariş ya da rezervasyonda.", "Teslimat ya da hizmet için gereken bilgiler.", "Adres ilk siparişte.", None),
     ]},
    {'id': 'member_upgrade_checks', 'section': 'membership', 'after': 'member_field_timing', 'type': 'multiselect', 'label': 'Hesap Yükseltme Kontrolleri', 'en': 'Account Upgrade Checks',
     'showIf': MEM, 'agents': [A_CIAM, A_KVKK],
     'explanation': "Üyenin ilan veren, satıcı ya da kurum hesabına geçerken hangi kontrollerden geçeceğini belirler.", 'scenario': "Üyelikte farklı hesap türleri varsa.",
     'example': "Emlak ofisi hesabı: yetki belgesi ve vergi numarası kontrolü, ardından onay.", 'rule': "Hesap yükseltme kontrolleri: {labels}. Kontrol tamamlanmadan yükseltilmiş yetkiler açılmaz.",
     'options': [
         dict(o('eids_identity', 'EİDS kimlik doğrulaması', "İlan vermeden önce EİDS ile kimlik doğrulaması.", "Emlak / taşıt ilanı veriliyorsa.", "İlk ilanda EİDS doğrulaması.",
           "İlan veren hesabına geçişte kimlik EİDS üzerinden doğrulanır (İlan Portalı ve EİDS kararlarıyla)."), showIfAny=LIST_ANY),
         o('company_docs_tax_id', 'Şirket belgeleri ve vergi numarası', "Vergi levhası, unvan ve vergi numarası doğrulaması.", "Kurum hesabı varsa.", "VKN algoritmik ve belgeyle kontrol edilir.",
           "Kurum hesabında vergi numarası, unvan ve vergi levhası doğrulanır; belgeler kısıtlı erişimli alanda saklanır."),
         dict(o('authority_certificate', 'Yetki belgesi', "Mesleki yetki belgesinin numarası ve geçerliliği.", "Emlak işletmeleri hesap açıyorsa.", "Taşınmaz ticareti yetki belgesi no.",
           "Yetki belgesi numarası ve geçerlilik tarihi alınır; süresi dolunca ilan verme yetkisi askıya alınır."), showIfAny=LIST_ANY),
         o('invite_and_approval', 'Davet ve yönetici onayı', "Kurum yöneticisinin daveti ve onayıyla katılım.", "Kurum ekip üyeleri için.", "Ekip üyesi kurum yöneticisinin davetiyle katılır.",
           "Kuruma katılım yalnız kurum yöneticisinin davetiyle ve onayıyla olur; davet tek kullanımlık ve süreli bağlantıyla gönderilir."),
         dict(o('seller_application', 'Satıcı başvurusu', "Pazar yerinde satıcı başvurusu ve inceleme.", "Pazar yeri modülü varsa.", "Başvuru incelenip onaylanır.",
           "Satıcı hesabı başvuru, belge incelemesi ve aracı hizmet sözleşmesinin onayından sonra açılır."), showIf=[{'field': 'modules_extra', 'in': ['marketplace']}]),
     ]},
    {'id': 'explicit_consent_purposes', 'section': 'membership', 'after': 'member_consents', 'type': 'multiselect', 'label': 'Açık Rıza Amaçları', 'en': 'Explicit Consent Purposes',
     'showIf': MEM + [{'field': 'member_consents', 'in': ['ExplicitConsent']}], 'agents': [A_KVKK],
     'explanation': "Açık rızanın hangi amaçlar için ayrı ayrı alınacağını belirler. Her amaç ayrı ve önceden işaretlenmemiş kutudur; rıza vermemek üyeliği engellemez.",
     'scenario': "Kayıtta açık rıza alınıyorsa.", 'example': "“Kişiselleştirilmiş öneriler” ve “reklam kitlesi oluşturma” için iki ayrı kutu.",
     'rule': "Açık rıza amaçları (her biri ayrı kutu, önceden işaretsiz, istenince geri alınabilir): {labels}.",
     'options': [
         o('personalized_recommendations', 'Kişiselleştirilmiş öneriler', "Davranışa göre öneri.", "Öneri motoru varsa.", "“Size uygun ilanlar”.", None),
         o('segmentation_profiling', 'Segmentasyon ve profilleme', "Kullanıcıyı davranışa göre segmentlere ayırma.", "Pazarlama segmentleri varsa.", "“Yatırımcı” segmenti.", None),
         o('targeted_campaigns', 'Hedefli kampanyalar', "Profile göre kampanya iletisi.", "Kişiye özel kampanya varsa.", "Bölgeye göre kampanya.", None),
         o('ad_audiences', 'Reklam kitlesi oluşturma', "Verinin reklam platformlarına özel kitle olarak gönderilmesi.", "Müşteri listesiyle reklam yapılacaksa.", "Meta özel kitlesi.",
           "Reklam kitlesine yalnız bu amaçla açık rıza veren kişiler eklenir; veri karma (hash) olarak gönderilir, rıza geri alınınca kitleden çıkarılır."),
     ]},
    {'id': 'deletion_grace_days', 'section': 'membership', 'after': 'member_deletion', 'type': 'number', 'label': 'Silme Bekleme Süresi', 'en': 'Deletion Grace Period',
     'showIf': MEM + [{'field': 'member_deletion', 'in': ['Grace']}], 'unit': 'gün', 'min': 1, 'max': 30, 'default': 14, 'agents': [A_SWE, A_KVKK],
     'explanation': "Hesap silme talebinden sonra kalıcı silmeye kadar geçen bekleme süresi. Bu sürede üye geri dönebilir.", 'scenario': "Bekleme süreli silme seçiliyse.",
     'example': "14 gün: hesap hemen pasifleşir, 14 gün sonra silinir.", 'rule': "Hesap silme talebinden sonra bekleme süresi {value}; süre sonunda veriler silinir ya da anonimleştirilir."},
    {'id': 'deletion_preconditions', 'section': 'membership', 'after': 'deletion_grace_days', 'type': 'multiselect', 'label': 'Silmeden Önce Yapılacaklar', 'en': 'Deletion Preconditions',
     'showIf': MEM + [{'field': 'member_deletion', 'in': ['Grace', 'Instant']}], 'agents': [A_SWE],
     'explanation': "Hesap silinmeden önce tamamlanması gereken işlemleri belirler.", 'scenario': "Üyelerin kurum sahipliği ya da yayındaki kaydı olabiliyorsa.",
     'example': "Kurum sahibi hesabını silmeden önce sahipliği başka yöneticiye devreder.", 'rule': "Hesap silinmeden önce: {labels}.",
     'options': [
         o('transfer_ownership', 'Kurum sahipliğinin devri', "Kurum sahibi sahipliği devretmeden silemez.", "Kurum hesapları varsa.", "Sahiplik başka yöneticiye.",
           "Kurum sahibi hesabını silmeden önce sahipliği başka bir yöneticiye devreder; kurum sahipsiz kalmaz."),
         dict(o('close_listings', 'Yayındaki ilanların kapatılması', "Silmeden önce ilanlar yayından kalkar.", "İlan veriliyorsa.", "Silmeyle ilanlar da kapanır.",
           "Silme talebinde üyenin yayındaki ilanları hemen yayından kaldırılır."), showIfAny=LIST_ANY),
         o('settle_orders', 'Açık sipariş ve ödemelerin tamamlanması', "Açık sipariş, iade ya da bakiye varken silme bekletilir.", "Satış ya da ödeme varsa.", "Açık iade bitince silinir.",
           "Açık sipariş, iade ya da bakiye varken silme işlem tamamlanana kadar bekletilir; üyeye nedeni gösterilir."),
     ]},
    {'id': 'password_min_length', 'section': 'membership', 'after': 'member_password_rules', 'type': 'number', 'label': 'En Kısa Parola Uzunluğu', 'en': 'Minimum Password Length',
     'showIf': [{'field': 'member_login_methods', 'in': ['EmailPassword', 'UsernamePassword']}], 'min': 8, 'max': 64, 'default': 15, 'agents': [A_CIAM],
     'explanation': "Parolanın en az kaç karakter olacağı. NIST SP 800-63B-4: parola tek başına kullanılıyorsa en az 15, yalnız çok faktörlü doğrulamanın parçasıysa en az 8 karakter; en az 64 karaktere izin verilir.",
     'scenario': "E-posta / kullanıcı adı ve parolayla giriş varsa.", 'example': "15 karakter; parola yöneticisi ve yapıştırma serbest.",
     'rule': "Parola en az {value} karakter olur; en az 64 karaktere izin verilir ve parola kırpılmadan doğrulanır."},
    {'id': 'password_history', 'section': 'membership', 'after': 'password_min_length', 'type': 'number', 'label': 'Hatırlanan Eski Parola Sayısı', 'en': 'Password History',
     'showIf': [{'field': 'member_password_rules', 'in': ['NoReuse']}], 'min': 1, 'max': 24, 'default': 5, 'agents': [A_CIAM],
     'explanation': "Yeni parolanın kaç eski parolayla karşılaştırılacağı.", 'scenario': "Eski parolaların tekrar kullanılmaması seçiliyse.",
     'example': "5: son 5 parola tekrar kullanılamaz.", 'rule': "Son {value} parolanın karması saklanır; yeni parola bunlardan biri olamaz."},
    {'id': 'dsr_download_rules', 'section': 'membership', 'after': 'member_account_features', 'type': 'multiselect', 'label': '“Verilerimi İndir” Kuralları', 'en': 'Data Download Rules',
     'showIf': MEM + [{'field': 'member_account_features', 'in': ['DataExport']}], 'agents': [A_KVKK, A_CIAM],
     'explanation': "Üyenin kendi verisini indirmesinin güvenlik kurallarını belirler.", 'scenario': "Hesap panelinde “Verilerimi indir” varsa.",
     'example': "İki adımlı doğrulamadan sonra parolalı ZIP; bağlantı 24 saat geçerli.", 'rule': "“Verilerimi indir” kuralları: {labels}.",
     'options': [
         o('2fa_required', 'İki adımlı doğrulama zorunlu', "İndirme öncesi ikinci adım.", "Her durumda önerilir.", "Kod girilmeden dosya hazırlanmaz.", "Veri dosyası iki adımlı doğrulamadan sonra hazırlanır."),
         o('encrypted_zip', 'Şifreli dosya', "Dosya şifreli arşivle verilir.", "Hassas veri varsa.", "AES şifreli ZIP.", "Veri dosyası şifreli arşivdir; parola ayrı kanaldan gösterilir."),
         o('ttl_24h', 'Bağlantı 24 saat geçerli', "İndirme bağlantısı süreli.", "Her durumda önerilir.", "24 saat sonra bağlantı çalışmaz.", "İndirme bağlantısı tek kullanımlıktır ve 24 saat geçerlidir; süre sonunda dosya silinir."),
         o('one_per_30_days', 'Otomatik dosya 30 günde bir', "Sık otomatik indirme sınırlanır; ek talepler başvuruyla.", "Kötüye kullanım riski varsa.", "Ay içinde ikinci talep başvuru formuna gider.",
           "Otomatik veri dosyası 30 günde bir üretilir; ek talepler ilgili kişi başvurusu olarak alınır ve yasal süre içinde yanıtlanır (bu sınır başvuru hakkını kısıtlamaz)."),
         o('audit_log', 'İndirme kaydı', "Kim, ne zaman indirdi.", "Her durumda önerilir.", "İndirme geçmişi panelde.", "Her veri dosyası talebi ve indirmesi denetim kaydına yazılır."),
     ]},
    {'id': 'dsr_scope_exclusions', 'section': 'membership', 'after': 'dsr_download_rules', 'type': 'text', 'label': 'İndirme Kapsamı Dışında Kalanlar', 'en': 'Data Download Exclusions',
     'showIf': MEM + [{'field': 'member_account_features', 'in': ['DataExport']}], 'agents': [A_KVKK], 'placeholder': 'ör. başka kişilere ait mesaj içerikleri; güvenlik kayıtları',
     'explanation': "Veri dosyasına konmayacak bilgiler (başka kişilerin verisi, güvenlik kayıtları gibi).", 'scenario': "“Verilerimi indir” varsa.",
     'example': "Mesajlaşmada karşı tarafın yazdıkları dosyaya girmez.", 'rule': "Veri dosyasına girmeyenler: {value}. Bu kapsam “Verilerimi indir” açıklamasında üyeye gösterilir."},
    # ---------------- B43 ----------------
    {'id': 'csp_mode', 'section': 'security_eng', 'after': 'security_controls', 'type': 'select', 'label': 'CSP Yayın Modu', 'en': 'CSP Rollout Mode',
     'showIf': [{'field': 'security_controls', 'in': ['CSP']}], 'agents': [A_CODESEC, A_APPSEC],
     'explanation': "Content Security Policy'nin önce yalnız raporlama modunda mı, yoksa doğrudan uygulamada mı yayımlanacağını belirler. CSP izin listesi Hizmet Kaydı'ndan üretilir.",
     'scenario': "Güvenlik kontrollerinde CSP seçiliyse.", 'example': "Önce Report-Only: ihlaller iki hafta toplanır, sonra uygulama moduna geçilir.",
     'rule': "CSP yayını: {label}.",
     'options': [
         o('report_only_first', 'Önce yalnız raporlama (Report-Only) (önerilen)', "Content-Security-Policy-Report-Only ile ihlaller toplanır, sonra uygulanır.", "Mevcut sitede ya da çok üçüncü taraf betik varken.", "İki hafta rapor, sonra zorunlu.",
           "CSP önce Content-Security-Policy-Report-Only başlığıyla yayımlanır, ihlal raporları toplanıp izin listesi düzeltilir; ardından Content-Security-Policy ile uygulanır."),
         o('enforce', 'Doğrudan uygulama', "İlk yayından itibaren uygulanır.", "Yeni sitede ve üçüncü taraf betik azken.", "İlk günden zorunlu.",
           "CSP ilk yayından itibaren Content-Security-Policy başlığıyla uygulanır; ihlal raporları yine toplanır."),
     ]},
    # ---------------- B46 ----------------
    {'id': 'post_monitoring_items', 'section': 'golive', 'after': 'post_monitoring', 'type': 'multiselect', 'label': 'Yayın Sonrası İzleme Kapsamı', 'en': 'Post-Launch Monitoring Scope',
     'showIf': [{'field': 'post_monitoring', 'in': [True]}], 'agents': [A_SRE, A_DEVOPS],
     'explanation': "Yayından sonra nelerin izleneceğini ve kademeli açılışın nasıl yapılacağını belirler.", 'scenario': "Yayın sonrası izleme açıksa.",
     'example': "%10 → %50 → %100 kademeli açılış; hata oranı eşiği aşılırsa otomatik geri dönüş.", 'rule': "Yayın sonrası izleme: {labels}.",
     'options': [
         o('gradual_rollout_auto_rollback', 'Kademeli açılış ve otomatik geri dönüş', "Trafik kademeli açılır; eşik aşılırsa geri dönülür.", "Kritik değişikliklerde.", "%10 → %50 → %100.",
           "Yeni sürüm trafiğe kademeli açılır; hata oranı ya da gecikme eşiği aşılırsa önceki sürüme otomatik dönülür."),
         o('48h_watch', 'İlk 48 saat yoğun izleme', "Yayından sonra 48 saat nöbet.", "Büyük sürümlerde.", "48 saat uyarı eşikleri sıkı.", "Yayından sonra 48 saat boyunca ekip nöbettedir ve uyarı eşikleri sıkılaştırılır."),
         o('uptime', 'Erişilebilirlik (uptime)', "Dışarıdan erişim kontrolü.", "Her projede.", "1 dakikada bir kontrol.", None),
         o('error_tracking', 'Hata izleme', "Yeni hata türleri ve oranları.", "Her projede.", "Yeni sürümdeki yeni hatalar.", None),
         o('rum', 'Gerçek kullanıcı ölçümü (RUM)', "Core Web Vitals sahada.", "Performans önemliyse.", "LCP / INP saha verisi.", None),
         o('business_metrics', 'İş metrikleri', "Dönüşüm, kayıt, sipariş sayıları.", "Gelir ya da dönüşüm etkileniyorsa.", "Kayıt sayısı düşerse uyarı.", None),
         o('security_watch', 'Güvenlik izleme', "WAF, giriş denemeleri, anormal trafik.", "Her projede.", "Başarısız giriş artışı uyarısı.", None),
         o('postmortem', 'Sorun olursa olay sonrası inceleme', "Kesinti ya da ciddi hatada suçlamasız inceleme.", "Her projede.", "Postmortem şablonu.",
           "Kesinti ya da ciddi hatadan sonra suçlamasız olay sonrası incelemesi yazılır ve aksiyonları takip edilir."),
     ]},
    {'id': 'rollout_steps', 'section': 'golive', 'after': 'post_monitoring_items', 'type': 'text', 'label': 'Kademeli Açılış Adımları', 'en': 'Rollout Steps',
     'showIf': [{'field': 'post_monitoring_items', 'in': ['gradual_rollout_auto_rollback']}], 'agents': [A_DEVOPS], 'placeholder': 'ör. %10 → %50 → %100, adımlar arası 30 dk',
     'explanation': "Kademeli açılışta trafik yüzdeleri ve bekleme süreleri.", 'scenario': "Kademeli açılış seçiliyse.", 'example': "%10 → %50 → %100, adımlar arası 30 dakika.",
     'rule': "Kademeli açılış adımları: {value}."},
    # ---------------- B47 ----------------
    {'id': 'error_tracking_tool', 'section': 'observability', 'after': 'monitoring_stack', 'type': 'select', 'label': 'Hata İzleme Aracı', 'en': 'Error Tracking Tool',
     'showIf': [{'field': 'monitoring_stack', 'in': ['Error Tracking']}], 'agents': [A_SRE],
     'explanation': "Uygulama hatalarının hangi araçla toplanacağını belirler. Araç Hizmet ve Veri İşleyen Kaydı'na yazılır; hata kayıtlarında kişisel veri maskelenir.",
     'scenario': "Gözlemlenebilirlikte hata izleme seçiliyse.", 'example': "Sentry (AB bölgesi): hata kaydında e-posta ve token maskeli.",
     'rule': "Hata izleme aracı: {label}. Hata kayıtlarından kişisel veri ve gizli değerler gönderilmeden önce temizlenir.",
     'options': [
         o('sentry', 'Sentry', "Barındırılan ya da kendi sunucumuzda hata izleme.", "Web ve mobil birlikte.", "Sentry AB bölgesi.", None),
         o('crashlytics', 'Firebase Crashlytics', "Mobil çökme raporları.", "Mobil uygulama varsa.", "iOS / Android çökme raporu.", None),
         o('workers_observability', 'Cloudflare Workers Observability', "Workers'ın yerleşik log ve hata görünümü.", "Uygulama Cloudflare Workers'ta çalışıyorsa.", "Workers logları.", None),
         o('datadog', 'Datadog', "APM ile birlikte hata izleme.", "Datadog zaten kullanılıyorsa.", "Datadog Error Tracking.", None),
         o('other', 'Diğer', "Listede olmayan araç.", "Başka araç kullanılacaksa.", "Not alanında yazılır.", None),
     ]},
    {'id': 'error_tracking_region', 'section': 'observability', 'after': 'error_tracking_tool', 'type': 'select', 'label': 'Hata Verisinin Bölgesi', 'en': 'Error Data Region',
     'showIf': [{'field': 'monitoring_stack', 'in': ['Error Tracking']}], 'agents': [A_SRE, A_KVKK],
     'explanation': "Hata kayıtlarının hangi bölgede tutulacağı (yurt dışı ise KVKK m. 9 aktarım dayanağı gerekir).", 'scenario': "Hata izleme kullanılacaksa.",
     'example': "AB: araç AB veri bölgesinde açılır.", 'rule': "Hata verisi bölgesi: {label}.",
     'options': [
         o('eu', 'AB', "Aracın AB veri bölgesi.", "AB bölgesi sunuluyorsa.", "Sentry EU.", "Hata verisi aracın AB bölgesinde tutulur; aktarım dayanağı Hizmet Kaydı'nda yazılıdır."),
         o('us', 'ABD', "Aracın ABD bölgesi.", "Başka bölge yoksa.", "Varsayılan ABD.", "Hata verisi ABD'de tutulur; aktarım dayanağı Hizmet Kaydı'nda yazılıdır ve kayıtlarda kişisel veri maskelenir."),
         o('self_hosted', 'Kendi sunucumuz', "Araç kendi altyapımızda barındırılır.", "Veri dışarı çıkmamalıysa.", "Kendi barındırılan Sentry.", "Hata izleme aracı kendi altyapımızda barındırılır."),
     ]},
    {'id': 'uptime_tool', 'section': 'observability', 'after': 'error_tracking_region', 'type': 'select', 'label': 'Erişilebilirlik İzleme Aracı', 'en': 'Uptime Monitoring Tool',
     'showIf': [{'field': 'monitoring_stack', 'in': ['Uptime']}], 'agents': [A_SRE],
     'explanation': "Sitenin dışarıdan erişilebilirliğini kontrol eden aracı belirler.", 'scenario': "Gözlemlenebilirlikte uptime izleme seçiliyse.",
     'example': "Better Stack: 1 dakikada bir kontrol, kesintide nöbetçiye arama.", 'rule': "Erişilebilirlik izleme: {label}; kontrol birden çok bölgeden yapılır.",
     'options': [
         o('better_stack', 'Better Stack', "Uptime, durum sayfası ve nöbet.", "Durum sayfası da isteniyorsa.", "1 dk kontrol.", None),
         o('uptimerobot', 'UptimeRobot', "Basit uptime izleme.", "Küçük projeler.", "5 dk kontrol.", None),
         o('cloudflare_health_checks', 'Cloudflare Health Checks', "Cloudflare'in kaynak sağlık kontrolü.", "Cloudflare kullanılıyorsa (plan kontrol edilir).", "Kaynak sunucu kontrolü.", None),
         o('datadog_synthetics', 'Datadog Synthetic Monitoring', "Datadog ile dışarıdan test.", "Datadog kullanılıyorsa.", "API testi.", None),
         o('other', 'Diğer', "Listede olmayan araç.", "Başka araç kullanılacaksa.", "Not alanında yazılır.", None),
     ]},
    {'id': 'status_page', 'section': 'observability', 'after': 'uptime_tool', 'type': 'select', 'label': 'Durum Sayfası', 'en': 'Status Page', 'agents': [A_SRE],
     'explanation': "Kesinti ve bakım bilgisinin yayımlanacağı durum sayfasını belirler. Durum sayfası ana altyapıdan bağımsız çalışmalı.",
     'scenario': "Kullanıcıların kesintiden haberdar edilmesi gerekiyorsa.", 'example': "status.ornek.com harici hizmette barındırılır, ana site çökse de açılır.",
     'rule': "Durum sayfası: {label}.",
     'options': [
         o('own_subdomain', 'Kendi alt alan adımızda (harici barındırma)', "status alt alan adı, ana altyapıdan bağımsız hizmette.", "Marka adresi isteniyorsa.", "status.ornek.com.",
           "Durum sayfası status alt alan adında, ana altyapıdan bağımsız bir hizmette barındırılır; bu ad ayrılmış adlardadır."),
         o('external', 'Hizmetin kendi adresinde', "Durum sayfası hizmetin verdiği adreste.", "Hızlı kurulum isteniyorsa.", "ornek.statuspage.io.", "Durum sayfası hizmetin kendi adresinde yayımlanır; adres sitenin alt bilgisinde yazılır."),
         o('none', 'Durum sayfası yok', "Kesinti bilgisi başka kanaldan verilir.", "Küçük projeler.", "Sosyal medyadan duyuru.", "Durum sayfası yoktur; kesinti bilgisi e-posta ve sosyal medyadan verilir."),
     ]},
    # ---------------- B48 ----------------
    {'id': 'backup_gfs', 'section': 'backup_recovery', 'after': 'backup_retention_plan', 'type': 'matrix', 'label': 'Yedek Katmanları', 'en': 'Backup Retention Tiers (GFS)',
     'showIf': [{'field': 'backup_retention_plan', 'in': ['standard', 'long', 'custom']}], 'rowHead': 'Katman', 'agents': [A_BKP],
     'rows': [{'id': 'target', 'label': 'Saklanan yedek sayısı'}],
     'explanation': "Katmanlı saklamada (büyükbaba-baba-oğul) kaç günlük, haftalık ve aylık yedek tutulacağı. Saklama planının sayısal karşılığıdır.",
     'scenario': "Katmanlı, uzun ya da özel saklama planı seçiliyse.", 'example': "7 günlük, 4 haftalık, 12 aylık.",
     'rule': "Yedek katmanları: {rows}.",
     'cols': [num('daily', 'Günlük', 'adet', 7, 1, 60), num('weekly', 'Haftalık', 'adet', 4, 0, 52), num('monthly', 'Aylık', 'adet', 12, 0, 120)]},
    {'id': 'backup_region', 'section': 'backup_recovery', 'after': 'backup_location', 'type': 'select', 'label': 'Yurt Dışı Yedek Bölgesi', 'en': 'Backup Region Abroad',
     'showIf': [{'field': 'backup_location', 'in': ['abroad']}], 'agents': [A_BKP, A_KVKK],
     'explanation': "Yedekler yurt dışında tutulacaksa hangi bölgede tutulacağını belirler.", 'scenario': "Yedeklerin ülkesi “Yurt dışı” ise.",
     'example': "AB: yedekler AB'de, aktarım dayanağı Hizmet Kaydı'nda.", 'rule': "Yurt dışı yedek bölgesi: {label}.",
     'options': [
         o('eu', 'AB', "Avrupa Birliği'ndeki bölge.", "Yakın ve yaygın seçenek.", "Frankfurt.", None),
         o('us', 'ABD', "ABD'deki bölge.", "Sağlayıcı yalnız ABD sunuyorsa.", "us-east.", None),
         o('other', 'Diğer', "Başka bölge.", "Özel durum.", "Not alanında yazılır.", None),
     ]},
]

OPTION_ADD = [
    # ---------------- B46 ----------------
    {'field': 'docs_required', 'option': o('AGENTS', 'CLAUDE.md / AGENTS.md', "Yapay zekâ kod ajanları için proje talimatları.", "Claude Code ya da başka ajanlarla çalışılıyorsa.", "Kökte CLAUDE.md.",
        "CLAUDE.md / AGENTS.md kökte tutulur; komutlar, mimari özeti ve uyulacak kurallar günceldir.")},
    {'field': 'docs_required', 'option': o('Runbooks', 'Runbook\'lar', "Olay ve bakım işlemleri için adım adım el kitapları.", "Canlı operasyonu olan projeler.", "“Veritabanı geri yükleme” runbook'u.",
        "Sık olaylar ve bakım işleri için runbook yazılır; her runbook son tatbikat tarihini taşır.")},
    {'field': 'docs_required', 'option': o('Data Dictionary', 'Veri sözlüğü', "Tablo ve alanların anlamı, sahibi, kişisel veri durumu.", "Veritabanı olan projeler.", "listings.price: TL, KDV dahil.", None)},
    {'field': 'docs_required', 'option': o('i18n', 'Çeviri ve yerelleştirme rehberi', "Çeviri anahtarları, dil kuralları, çeviri iş akışı.", "Çok dilli projeler.", "Anahtar adlandırma kuralı.", None)},
    {'field': 'docs_required', 'option': o('Dependencies', 'Bağımlılık envanteri', "Kullanılan paketler, lisanslar ve güncelleme politikası.", "Her projede.", "DEPENDENCIES.md.", None)},
    {'field': 'docs_required', 'option': o('Postmortems', 'Olay sonrası incelemeler', "Kesinti ve ciddi hataların suçlamasız incelemeleri.", "Canlı operasyonu olan projeler.", "docs/postmortems/.", None)},
    {'field': 'golive_gate', 'option': o('DNS', 'DNS ve alan adı', "DNS kayıtları, TTL, SPF / DKIM / DMARC kontrolü.", "Her yayında.", "Kayıtlar doğrulandı.", None)},
    {'field': 'golive_gate', 'option': o('Data Migration', 'Veri taşıma', "Taşınan verinin sayım ve örnekleme kontrolü.", "Eski sistemden veri taşınıyorsa.", "Kayıt sayıları tutuyor.",
        "Taşınan veride kaynak ve hedef kayıt sayıları ile örnek kayıtlar karşılaştırılır; fark sıfır olmadan yayına çıkılmaz.")},
    {'field': 'golive_gate', 'option': o('Legal Texts', 'Hukuki metinler', "Yayımlanması gereken hukuki metinler yayında ve bağlantılı.", "Her yayında.", "Gizlilik ve çerez politikası yayında.", None)},
    {'field': 'golive_gate', 'option': o('Status Page', 'Durum sayfası', "Durum sayfası çalışıyor ve bağlantısı sitede.", "Durum sayfası varsa.", "status alt alan adı açılıyor.", None)},
    {'field': 'golive_gate', 'option': o('On-call', 'Nöbet ve uyarı yönlendirmesi', "Uyarılar nöbetçiye gidiyor, iletişim listesi güncel.", "Canlı operasyonu olan projeler.", "Test uyarısı nöbetçiye ulaştı.", None)},
    {'field': 'golive_gate', 'option': o('Redirect Map', 'Yönlendirme haritası', "Eski adreslerin yeni adreslere 301 yönlendirmesi.", "Mevcut site yenileniyorsa.", "Eski URL listesi 301 ile eşlendi.",
        "Eski sitenin bütün dizinlenmiş adresleri yeni adreslere 301 ile eşlenir; yayından sonra 404 raporu izlenir.")},
]

PART = {'fields_into': FIELDS_INTO, 'option_add': OPTION_ADD}
