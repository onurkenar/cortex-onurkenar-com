# -*- coding: utf-8 -*-
"""Üçüncü Taraf Hizmet ve Veri İşleyen Kaydı — G3 (2026-12-01, kullanıcının "Cortex Geliştirme Talimatı" dokümanı; fazlar 6. bölümdeki
sırayla: G11 → G1 → G2 + G2a → G6 + G5 → G3 → …).
Bölüm service_registry (Sunucu & Altyapı grubunun sonu), tek alan svc_registry: genel tablo (records + columns, kart düzeni;
arayüz docs/v26/v26-field-types.js). Tablodan türeyen yedi çıktı (yurt dışı aktarım, veri işleyen / DPA, CSP, açık CDN kaynakları,
çerez kategorileri, plan ve bütçe, onaylı servis kaydı) ve çelişki uyarıları veri değil, arayüz bloğudur:
docs/v26/v26-service-registry.js → docs/v26/hizmet_kaydi_ekle.py.

Dokümandan farklar:
- CSP izin listesi alan adı olmadan üretilemeyeceği için "Alan adları (CSP)" sütunu eklendi (domains).
- CSP yönergelerine style-src ve font-src eklendi (ör. yazı tipi sağlayıcıları).
- "Analitik / pazarlama hizmeti panellerde yüklenmez" koşulu B9 (panellerde üçüncü taraf yok kuralı) gelince bağlanacak.
- Talimattaki örnek projenin ilk verisi (Cloudflare, Neon, Sentry …) DATA'ya yazılmaz; kayıt "İçe aktar (JSON)" ile doldurulur.

Doğrulanan kaynaklar (2026-12-01, hepsi 200): 6698 sayılı Kanun PDF (m. 9 yurt dışına aktarım), KVKK Standart Sözleşmeler ve
Standart Sözleşme Bildirim Modülü duyurusu (imzadan sonra beş iş günü içinde bildirim — Backup bölümündeki doğrulamayla aynı),
KVKK Çerez Uygulamaları Rehberi, MDN CSP, OWASP CSP ve Third Party JavaScript Management Cheat Sheet'leri."""

S = 'service_registry'
A_KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'
A_TPR = 'poz:uyum-risk:06.05/ucuncu-taraf-risk-izleme/ucuncu-taraf-risk-uzmani'
A_APPSEC = 'poz:siber-guvenlik:16.06/guvenli-yazilim-gelistirme-yasam-dongusu/kidemli-uygulama-guvenligi-uzmani'
A_DEVOPS = 'poz:bilgi-teknolojileri:15.05/devops-sre-ve-yayin-yonetimi/kidemli-devops-muhendisi'
A_FINOPS = 'poz:bilgi-teknolojileri:15.02/bulut-platformlari-ve-finops/finops-analisti'


def ch(v, l):
    return {'value': v, 'label': l}


COLUMNS = [
    {'id': 'name', 'label': 'Hizmet', 'type': 'text', 'placeholder': 'ör. Sentry'},
    {'id': 'purpose', 'label': 'Amaç', 'type': 'text', 'placeholder': 'ör. Hata izleme'},
    {'id': 'category', 'label': 'Kategori', 'type': 'select', 'options': [
        ch('infra', 'Altyapı'), ch('analytics', 'Analitik'), ch('functional', 'İşlevsel'), ch('comms', 'İletişim'),
        ch('payment', 'Ödeme'), ch('identity', 'Kimlik'), ch('mobile', 'Mobil'), ch('devtool', 'Geliştirme aracı')]},
    {'id': 'plan', 'label': 'Plan', 'type': 'text', 'placeholder': 'ör. Team'},
    {'id': 'cost_model', 'label': 'Ücret modeli', 'type': 'select', 'options': [
        ch('free', 'Ücretsiz'), ch('monthly', 'Aylık'), ch('usage', 'Kullanım başı'), ch('one_time', 'Tek seferlik'), ch('commission', 'Komisyon')]},
    {'id': 'data_region', 'label': 'Verinin tutulduğu bölge', 'type': 'select', 'options': [
        ch('tr', 'Türkiye'), ch('eu', 'AB'), ch('us', 'ABD'), ch('global', 'Küresel'), ch('unknown', 'Belirsiz')]},
    {'id': 'personal_data', 'label': 'Kişisel veri işler mi?', 'type': 'boolean'},
    {'id': 'role', 'label': 'KVKK rolü', 'type': 'select', 'options': [
        ch('processor', 'Veri işleyen'), ch('controller', 'Ayrı veri sorumlusu'), ch('none', 'Kişisel veri yok')]},
    {'id': 'transfer_basis', 'label': 'Aktarım dayanağı', 'type': 'select', 'options': [
        ch('domestic', 'Yurt içi'), ch('kvkk_scc', 'KVKK m. 9 standart sözleşme'), ch('adequacy', 'Yeterlilik kararı'), ch('none', 'Aktarım yok')]},
    {'id': 'dpa_status', 'label': 'Sözleşme (DPA) durumu', 'type': 'select', 'options': [
        ch('not_required', 'Gerekmez'), ch('pending', 'Bekliyor'), ch('signed', 'İmzalandı'), ch('notified', "Kurul'a bildirildi")]},
    {'id': 'domains', 'label': 'Alan adları (CSP)', 'type': 'text', 'placeholder': 'ör. *.sentry.io, browser.sentry-cdn.com'},
    {'id': 'csp', 'label': 'CSP yönergeleri', 'type': 'multiselect', 'options': [
        ch('script-src', 'script-src'), ch('connect-src', 'connect-src'), ch('frame-src', 'frame-src'), ch('img-src', 'img-src'),
        ch('style-src', 'style-src'), ch('font-src', 'font-src'), ch('form-action', 'form-action')]},
    {'id': 'csp_scope', 'label': 'Yüklendiği yer', 'type': 'multiselect', 'options': [
        ch('public', 'Herkese açık sayfalar'), ch('panels', 'Paneller'), ch('checkout', 'Ödeme adımı'), ch('maps', 'Harita sayfaları')]},
    {'id': 'consent_category', 'label': 'Çerez / onay kategorisi', 'type': 'select', 'options': [
        ch('necessary', 'Zorunlu'), ch('functional', 'İşlevsel'), ch('analytics', 'Analitik'), ch('marketing', 'Pazarlama'), ch('none', 'Çerez yok')]},
    {'id': 'approved_at', 'label': 'Onay tarihi', 'type': 'date'},
    {'id': 'status', 'label': 'Durum', 'type': 'select', 'options': [
        ch('proposed', 'Önerildi'), ch('approved', 'Onaylandı'), ch('in_use', 'Kullanımda'), ch('removed', 'Kaldırıldı')]},
]

GUIDE = {
    'purpose': "Projede kullanılan bütün üçüncü taraf hizmetler (barındırma, veritabanı, e-posta, analitik, harita, ödeme, kimlik, hata izleme, "
               "geliştirme araçları) tek tabloda tutulur: ne için kullanıldığı, planı ve ücret modeli, verinin hangi ülkede durduğu, kişisel "
               "veri işleyip işlemediği, KVKK'daki rolü, yurt dışı aktarım dayanağı, sözleşme durumu, tarayıcıda yüklendiği alan adları ve "
               "çerez kategorisi. Yurt dışı aktarım listesi, veri işleyen ve sözleşme listesi, İçerik Güvenliği Politikası (CSP) izin listesi, "
               "açık CDN kaynakları, çerez kategori eşlemesi, plan ve bütçe listesi ve onaylı servis kaydı bu tablodan üretilir ve ilgili "
               "kararların kuralına kendiliğinden eklenir; yeni bir hizmet eklenince yedisi birlikte güncellenir, hiçbiri elle yazılmaz.",
    'criteria': [
        "Hizmet kişisel veri işliyor mu? İşliyorsa veri Türkiye dışında mı tutuluyor ve aktarım dayanağı (yeterlilik kararı ya da KVKK m. 9 standart sözleşme) seçildi mi?",
        "Hizmet sizin adınıza mı veri işliyor (veri işleyen) yoksa veriyi kendi amacıyla mı kullanıyor (ayrı veri sorumlusu)? Sözleşme imzalandı mı, standart sözleşme Kurul'a bildirildi mi?",
        "Tarayıcıda hangi alan adlarından betik, bağlantı, çerçeve ya da görsel yükleniyor ve bunlar hangi sayfa türlerinde (herkese açık, paneller, ödeme adımı, harita) gerekiyor?",
        "Hizmet çerez ya da benzeri teknoloji kullanıyorsa hangi onay kategorisine giriyor (zorunlu, işlevsel, analitik, pazarlama)?",
        "Plan ve ücret modeli (ücretsiz, aylık, kullanım başı, komisyon) bütçede görünüyor mu?",
        "Hizmet onaylandı mı, kullanımda mı, yoksa yalnız önerildi mi? Onaylanmamış hizmet entegre edilmez.",
    ],
    'pitfalls': [
        "Aynı hizmeti beş ayrı notta (gizlilik, KVKK envanteri, CSP, çerez, bütçe) elle tekrar yazmak: biri güncellenip diğerleri unutulunca kurallar birbirini tutmaz.",
        "Kişisel veriyi yurt dışında tutan hizmette aktarım dayanağını boş bırakmak: KVKK m. 9 kapsamında yeterlilik kararı ya da uygun güvence (standart sözleşme) gerekir; standart sözleşme imzadan sonra beş iş günü içinde Kurul'a bildirilir.",
        "CSP'ye joker karakterli geniş izin vermek ya da kayıtta olmayan alan adı eklemek: XSS'e karşı korumanın büyük kısmı kaybolur.",
        "Analitik ya da pazarlama betiğini onaydan önce yüklemek: KVKK Çerez Rehberi'ne göre zorunlu olmayan çerez ve benzeri teknolojiler için önceden açık rıza alınır.",
        "Kaldırılan hizmeti kayıtta “kullanımda” bırakmak: CSP ve aydınlatma metninde gereksiz izin kalır.",
        "Ücretsiz plan sınırlarını kaydetmemek: kullanım arttığında beklenmedik fatura ya da hizmet kesintisi olur.",
    ],
    'resources': [
        {'title': '6698 sayılı Kişisel Verilerin Korunması Kanunu (m. 9 — yurt dışına aktarım)', 'url': 'https://www.mevzuat.gov.tr/mevzuatmetin/1.5.6698.pdf',
         'note': "Yeterlilik kararı, uygun güvenceler (standart sözleşme dahil) ve arızi aktarım hâlleri."},
        {'title': 'KVKK — Standart Sözleşmeler', 'url': 'https://www.kvkk.gov.tr/Icerik/7929/Standart-Sozlesmeler',
         'note': "Yurt dışına aktarımda kullanılacak standart sözleşme metinleri (veri sorumlusu / veri işleyen türlerine göre)."},
        {'title': 'KVKK — Standart Sözleşme Bildirim Modülü duyurusu', 'url': 'https://www.kvkk.gov.tr/Icerik/8043/Standart-Sozlesme-Bildirim-Modulu-Hakkinda-Kamuoyu-Duyurusu',
         'note': "İmzalanan standart sözleşmenin Kurum'a bildirimi."},
        {'title': 'KVKK — Çerez Uygulamaları Hakkında Rehber', 'url': 'https://kvkk.gov.tr/Icerik/7353/Cerez-Uygulamalari-Hakkinda-Rehber',
         'note': "Zorunlu olmayan çerezler için önceden açık rıza, kategori bazında tercih."},
        {'title': 'MDN — Content Security Policy (CSP)', 'url': 'https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP',
         'note': "Yönergeler (script-src, connect-src, frame-src, img-src …) ve izin listesi mantığı."},
        {'title': 'OWASP — Content Security Policy Cheat Sheet', 'url': 'https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html',
         'note': "Sıkı CSP, nonce / hash, raporlama ve yaygın hatalar."},
        {'title': 'OWASP — Third Party JavaScript Management Cheat Sheet', 'url': 'https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Javascript_Management_Cheat_Sheet.html',
         'note': "Üçüncü taraf betiklerin envanteri, onayı ve sınırlandırılması."},
    ],
}

SECTIONS = [
    {'id': S, 'group': 'Sunucu & Altyapı', 'icon': '☷', 'name': 'Hizmet ve Veri İşleyen Kaydı', 'en': 'Third-Party Service Registry',
     'desc': "Projede kullanılan üçüncü taraf hizmetlerin tek kaydı. Yurt dışı aktarım, veri işleyen ve sözleşme listesi, CSP izin listesi, "
             "açık CDN kaynakları, çerez kategorileri, plan ve bütçe listesi ve onaylı servis kaydı bu tablodan üretilir.",
     'guide': GUIDE},
]

FIELDS = [
    {'id': 'svc_registry', 'section': S, 'type': 'records', 'label': 'Üçüncü Taraf Hizmet Kaydı', 'en': 'Third-Party Service Registry',
     'explanation': "Projede kullanılan ya da kullanılması önerilen her üçüncü taraf hizmet bir kayıttır. Kayıtlar yurt dışı aktarım "
                    "(Gizlilik / Veri Koruma), veri işleyen ve sözleşme listesi (Kişisel Veri Envanteri), CSP izin listesi (Uygulama Güvenlik "
                    "Kontrolleri), açık CDN kaynakları, çerez kategori eşlemesi (Onay Modu), plan ve bütçe (Yayın Platformu) ve onaylı servis "
                    "kaydı (Yeni Bağımlılık Politikası) kurallarına kendiliğinden eklenir. O kararlar henüz verilmediyse bu bilgiler bu "
                    "kararın kuralında yazılır.",
     'scenario': "Projede birden fazla dış hizmet (barındırma, e-posta, analitik, harita, ödeme, hata izleme) kullanılıyorsa ya da kişisel "
                 "veri yurt dışındaki bir hizmete gidiyorsa kayıt tutulmalıdır.",
     'example': "Sentry eklendi: amaç hata izleme, bölge ABD, kişisel veri işler, veri işleyen, dayanak standart sözleşme, alan adı "
                "*.sentry.io, connect-src, herkese açık sayfalar ve paneller, kategori zorunlu. Gizlilik kuralında yurt dışı aktarım "
                "listesine, CSP kuralında connect-src'ye ve onaylı servis kaydına aynı anda eklenir.",
     'rule': "Üçüncü taraf hizmet ve veri işleyen kaydı: {rows}.",
     'agents': [A_KVKK, A_TPR, A_APPSEC, A_DEVOPS, A_FINOPS],
     'columns': COLUMNS, 'layout': 'cards', 'summaryCols': ['purpose', 'category', 'data_region', 'status'],
     'addLabel': 'Hizmet ekle'},
]

PART = {'sections': SECTIONS, 'fields': FIELDS}
