# -*- coding: utf-8 -*-
"""P3 — B35 (2026-12-01, Cortex Geliştirme Talimatı §2.7): HSTS, WAF ve istek / kod sınırlarının sayısal ayarları.
Davranış v26-p1.js'nin sekizinci bloğunda (Q3_CORE: HSTS ön yükleme şartları, OWASP Core Ruleset planı).
Doğrulanan (2026-12-01): hstspreload.org — ön yükleme için geçerli sertifika, HTTP'den HTTPS'e aynı host yönlendirmesi, bütün alt alan
adlarında HTTPS, başlıkta max-age en az 31536000 sn (1 yıl), includeSubDomains ve preload; listeden çıkmak aylar sürer ("cannot easily be
undone"), çoğu site için ön yükleme önerilmez, max-age 300 → 604800 → 2592000 sn kademeleriyle artırılması önerilir.
Cloudflare OWASP Core Ruleset — paranoya düzeyleri PL1–PL4 (varsayılan PL1, yüksek düzey daha çok hatalı engelleme), eşik varsayılanı
Medium (40 ve üzeri); kural seti Pro ve üstü planlarda (Free'de yalnız Free Managed Ruleset — P2 3. partide doğrulandı).
Dokümandan farklar: hsts_max_age saniye yerine gün (başlığa saniyeye çevrilerek yazılır); rate_limits satırları sabit sütunlu matris
(uç × sınır / pencere / anahtar / eylem); otp_limits tek satırlı sütunlu matris, önerilen değerler (3 / 10 / 20) kaynak değil başlangıç önerisidir."""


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


SEL = lambda L: [{'value': v, 'label': l} for v, l in L]
A_DEVOPS = 'poz:bilgi-teknolojileri:15.05/devops-sre-ve-yayin-yonetimi/kidemli-devops-muhendisi'
A_CODESEC = 'poz:siber-guvenlik:16.06/devsecops-ve-kod-guvenligi/kod-guvenligi-uzmani'
A_APPSEC = 'poz:siber-guvenlik:16.06/guvenli-yazilim-gelistirme-yasam-dongusu/kidemli-uygulama-guvenligi-uzmani'
A_CIAM = 'poz:siber-guvenlik:16.05/kimlik-dogrulama-ve-musteri-kimligi-guvenligi/ciam-guvenligi-uzmani'
WAF_ON = [{'field': 'cf_waf', 'in': [True]}]

FIELDS_INTO = [
    # ---------------- HSTS ----------------
    {'id': 'hsts_max_age', 'section': 'domain', 'after': 'ssl_mode', 'type': 'number', 'label': 'HSTS Süresi', 'en': 'HSTS max-age',
     'unit': 'gün', 'min': 1, 'max': 730, 'default': 365, 'agents': [A_DEVOPS, A_CODESEC],
     'explanation': "Tarayıcının siteyi yalnız HTTPS ile açmayı ne kadar süre hatırlayacağı (Strict-Transport-Security başlığındaki max-age; başlığa saniye olarak yazılır). İlk yayında kısa süreyle başlayıp kademeli artırmak güvenlidir.",
     'scenario': "Site HTTPS ile yayımlanıyorsa (her projede).", 'example': "365 gün: max-age=31536000.",
     'rule': "HSTS süresi {value} (Strict-Transport-Security max-age saniye olarak yazılır); ilk yayında 5 dakika → 1 hafta → 1 ay kademeleriyle artırılır, her kademe süresi dolmadan sonrakine geçilmez."},
    {'id': 'hsts_subdomains', 'section': 'domain', 'after': 'hsts_max_age', 'type': 'boolean', 'label': 'HSTS Alt Alan Adlarını Kapsar', 'en': 'HSTS includeSubDomains', 'agents': [A_DEVOPS],
     'explanation': "HSTS'nin bütün alt alan adlarına uygulanıp uygulanmayacağı (includeSubDomains). Açılırsa HTTPS'i olmayan hiçbir alt alan adı açılamaz.",
     'scenario': "Bütün alt alan adları HTTPS ise.", 'example': "panel., api., status. dahil hepsi HTTPS.",
     'rule': "HSTS başlığında includeSubDomains {booltext}.",
     'yes': {'scenario': "Bütün alt alan adları (iç kullanım dahil) HTTPS ile çalışıyorsa.", 'example': "Strict-Transport-Security: max-age=31536000; includeSubDomains."},
     'no': {'scenario': "HTTPS'i olmayan alt alan adı varsa.", 'example': "Eski bir iç araç yalnız HTTP ile çalışıyor."}},
    {'id': 'hsts_preload', 'section': 'domain', 'after': 'hsts_subdomains', 'type': 'select', 'label': 'HSTS Ön Yükleme Listesi', 'en': 'HSTS Preload',
     'agents': [A_DEVOPS, A_CODESEC],
     'explanation': "Alan adının tarayıcılara gömülü HSTS ön yükleme listesine (hstspreload.org) eklenip eklenmeyeceği. Listeden çıkmak aylar sürer; liste bütün alt alan adlarında HTTPS ister.",
     'scenario': "Alan adı ve bütün alt alan adları kalıcı olarak HTTPS'te kalacaksa.", 'example': "Doğrulamadan sonra: bütün alt alan adları kontrol edilir, max-age 1 yıl olunca başvurulur.",
     'rule': "HSTS ön yükleme: {label}.",
     'options': [
         o('never', 'Başvurulmayacak (önerilen)', "Alan adı ön yükleme listesine eklenmez.", "Çoğu site — hstspreload.org da çoğu site için önermiyor.", "Yalnız HSTS başlığı.",
           "Alan adı HSTS ön yükleme listesine eklenmez; başlıkta preload yönergesi kullanılmaz."),
         o('after_verification', 'Doğrulamadan sonra', "Bütün alt alan adları ve kademeli max-age tamamlanınca başvurulur.", "Banka, kimlik ya da yüksek güvenlik gerektiren alan adları.", "1 yıl max-age sonrası başvuru.",
           "Ön yükleme başvurusu yalnız bütün alt alan adları (iç kullanım dahil) HTTPS'e geçip max-age en az 1 yıla, includeSubDomains ve preload başlığa eklendikten sonra yapılır; listeden çıkmanın aylar süreceği yazılı olarak kabul edilir."),
         o('now', 'Hemen', "İlk yayında başvurulur.", "Yeni ve yalnız HTTPS kullanan alan adı.", "Yeni marka alan adı.",
           "Alan adı ilk yayında ön yükleme listesine başvurulur; başlık max-age en az 31536000, includeSubDomains ve preload içerir."),
     ]},
    # ---------------- WAF ----------------
    {'id': 'waf_owasp_level', 'section': 'cloudflare', 'after': 'cf_waf', 'type': 'select', 'label': 'OWASP Kural Seti Paranoya Düzeyi', 'en': 'OWASP Core Ruleset Paranoia Level',
     'showIf': WAF_ON, 'agents': [A_APPSEC, A_DEVOPS],
     'explanation': "Cloudflare OWASP Core Ruleset'in hassasiyeti. Yüksek düzey daha çok saldırı yakalar ama meşru istekleri de daha sık engeller. Kural seti Pro ve üstü planlardadır.",
     'scenario': "Cloudflare WAF kullanılıyorsa.", 'example': "PL1: varsayılan; önce log modunda izlenir.",
     'rule': "OWASP Core Ruleset paranoya düzeyi: {label}; hatalı engellemeler izlenip istisnalar dar kapsamlı tanımlanır.",
     'options': [
         o('pl1', 'PL1 (varsayılan)', "En az hatalı engelleme.", "Çoğu site.", "Varsayılan düzey.", None),
         o('pl2', 'PL2', "Daha çok kural; az hatalı engelleme.", "Form ve panel trafiği yoğunsa, izleyerek.", "Log modunda iki hafta izlenir.", None),
         o('pl3', 'PL3', "Sıkı; hatalı engelleme artar.", "Yüksek risk ve sürekli ayar yapılabiliyorsa.", "İstisna listesi düzenli güncellenir.", None),
         o('pl4', 'PL4 (en sıkı)', "En sıkı; çok hatalı engelleme.", "Yalnız çok yüksek güvenlik ve uzman bakımıyla.", "Kritik yönetim uçları.", None),
     ]},
    {'id': 'waf_rollout', 'section': 'cloudflare', 'after': 'waf_owasp_level', 'type': 'select', 'label': 'WAF Kurallarının Devreye Alınması', 'en': 'WAF Rollout',
     'showIf': WAF_ON, 'agents': [A_APPSEC, A_DEVOPS],
     'explanation': "Yeni WAF kurallarının önce yalnız kayıt (log) modunda mı, yoksa doğrudan engelleme modunda mı açılacağını belirler.",
     'scenario': "Cloudflare WAF kullanılıyorsa.", 'example': "Önce log: iki hafta kayıtlar incelenir, hatalı engelleme yoksa engellemeye geçilir.",
     'rule': "WAF kuralları: {label}.",
     'options': [
         o('log_first', 'Önce yalnız kayıt (önerilen)', "Kurallar önce log modunda.", "Mevcut trafiği olan sitelerde.", "İki hafta log.",
           "Yeni WAF kuralları önce log modunda açılır; tetiklenen istekler incelenir, hatalı engelleme istisnayla giderilir, sonra engelleme moduna geçilir."),
         o('block_now', 'Doğrudan engelleme', "Kurallar hemen engeller.", "Yeni sitede, trafik başlamadan.", "İlk günden engelleme.",
           "WAF kuralları doğrudan engelleme modunda açılır; tetiklenen istekler izlenir ve hatalı engellemede kural geçici olarak log moduna alınır."),
     ]},
    # ---------------- İstek sınırları ----------------
    {'id': 'rate_limits', 'section': 'security_eng', 'after': 'csp_mode', 'type': 'matrix', 'label': 'İstek Sınırları', 'en': 'Rate Limits', 'rowHead': 'Uç',
     'agents': [A_APPSEC, A_DEVOPS],
     'explanation': "Kötüye kullanılabilen uçlarda belirli sürede izin verilen istek sayısı, sayımın neye göre yapılacağı ve sınır aşılınca ne olacağı. Boş bırakılan satır kurala yazılmaz.",
     'scenario': "Giriş, kod isteği, form ya da herkese açık API varsa.", 'example': "Giriş: 10 istek / 10 dakika, IP + hesap başına, aşılınca doğrulama sorusu.",
     'rule': "İstek sınırları: {rows}. Sınır sunucuda (ya da kenarda) uygulanır, aşılınca 429 döner ve Retry-After başlığı verilir.",
     'mxNote': "Boş bırakılan satır kurala yazılmaz; projede o uç yoksa boş bırakın.",
     'rows': [{'id': i, 'label': l} for i, l in [('login', 'Giriş'), ('otp_request', 'Kod isteği'), ('form_submit', 'Form gönderimi'), ('search', 'Arama'),
              ('detail', 'İlan / ürün detayı'), ('api', 'Herkese açık API')]],
     'cols': [num('limit', 'Sınır', 'adet', None, 1, 100000),
              {'id': 'window', 'label': 'Pencere', 'type': 'select', 'options': SEL([('1m', '1 dakika'), ('10m', '10 dakika'), ('1h', '1 saat'), ('1d', '1 gün')])},
              {'id': 'key', 'label': 'Sayım', 'type': 'select', 'options': SEL([('ip', 'IP başına'), ('account', 'Hesap başına'), ('ip_account', 'IP + hesap'), ('phone', 'Numara / e-posta başına')])},
              {'id': 'action', 'label': 'Aşılınca', 'type': 'select', 'options': SEL([('block', 'Engelle'), ('challenge', 'Doğrulama sorusu'), ('log', 'Yalnız kaydet')])}]},
    # ---------------- Kod sınırları ----------------
    {'id': 'otp_limits', 'section': 'auth', 'after': 'turnstile_security', 'type': 'matrix', 'label': 'Tek Kullanımlık Kod Gönderim Sınırları', 'en': 'OTP Send Limits', 'rowHead': 'Sınır',
     'showIf': [{'field': 'gr_otp_channel', 'in': ['whatsapp', 'sms', 'email', 'voice']}], 'agents': [A_CIAM, A_APPSEC],
     'explanation': "Tek kullanımlık kodun aynı numaraya / adrese ve aynı IP'ye kaç kez gönderilebileceği. Kod gönderimi ücretli kanallarda maliyet saldırısına (SMS pompalama) açıktır. Önerilen değerler başlangıç içindir.",
     'scenario': "Tek kullanımlık kod gönderiliyorsa.", 'example': "Numara başına 15 dakikada 3, günde 10; IP başına günde 20.",
     'rule': "Kod gönderim sınırları: {rows}. Sınır aşılınca kod gönderilmez, kullanıcıya bekleme süresi gösterilir ve olay güvenlik kaydına yazılır.",
     'rows': [{'id': 'target', 'label': 'En çok gönderim'}],
     'cols': [num('per_dest_15m', 'Numara / adres başına 15 dakikada', 'adet', 3, 1, 50), num('per_dest_day', 'Numara / adres başına günde', 'adet', 10, 1, 200),
              num('per_ip_day', 'IP başına günde', 'adet', 20, 1, 1000)]},
]

PART = {'fields_into': FIELDS_INTO}
