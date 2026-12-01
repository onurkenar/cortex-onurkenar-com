# -*- coding: utf-8 -*-
"""DMARC kaydı ve alt alan adları (2026-12-01, kullanıcı isteği: "DMARC kaydı ile ilgili maddeler yazılmalı (subdomainler dahil)").
Sunucu & Altyapı › E-posta (mail) bölümünde DMARC Geçişi'nden sonra beş karar. Kayıt önizlemesi (_dmarc TXT metni) davranış tarafında:
docs/v26/v26-ids.js (dmarcRecord) → DMARC Geçişi kuralının sonuna "Yayımlanacak kayıt: …".
Doğrulanan (2026-12-01, resmî kaynaklar):
- RFC 9989 (DMARC, Mayıs 2026, Proposed Standard; RFC 7489 ve RFC 9091'i geçersiz kılar), RFC 9990 (toplu raporlar), RFC 9991 (hata raporları):
  eklenen etiketler np (var olmayan alt alan adı politikası), psd, t (test modu: t=y politikayı bir alt seviyede uygular — pct'nin yerine);
  kaldırılan etiketler pct, rf, ri. sp yalnız organizasyon alan adının VAR OLAN alt alan adlarına uygulanır; alt alan adının kendi _dmarc
  kaydı varsa o uygulanır; yoksa organizasyon kaydı: alt alan adı varsa sp, yoksa np, ikisi de yoksa p.
- RFC 9990 §4: rapor adresi başka organizasyon alan adındaysa hedefte "<politika alan adı>._report._dmarc.<hedef host>" TXT "v=DMARC1" kaydı gerekir.
- RFC 7505: Null MX = tek "MX 0 ." kaydı. GOV.UK "Protect domains that don't send email" (son güncelleme 1 Mart 2021): v=spf1 -all,
  DMARC p=reject; sp=reject, boş DKIM anahtarı (*._domainkey "v=DKIM1; p="), Null MX. CISA BOD 18-01.
- Gmail (support.google.com/mail/answer/81126 ve 14229414): günde 5.000+ gönderen SPF ve DKIM, en az p=none DMARC, From hizalaması,
  tek tıkla abonelikten çıkma (RFC 8058), spam oranı < %0,3; Kasım 2025'ten beri uymayan ileti reddedilebilir.
  Yahoo (senders.yahooinc.com/best-practices) aynı şartlar. Outlook.com: 5 Mayıs 2025'ten beri uymayan toplu ileti 550 5.7.515 ile reddedilir.
Dokümantasyondan farklar: psd etiketi yalnız kamu son ek (public suffix) yöneticileri içindir, eklenmedi."""


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


A_DEVOPS = 'poz:bilgi-teknolojileri:15.05/devops-sre-ve-yayin-yonetimi/kidemli-devops-muhendisi'
A_APPSEC = 'poz:siber-guvenlik:16.06/guvenli-yazilim-gelistirme-yasam-dongusu/kidemli-uygulama-guvenligi-uzmani'
A_SRE = 'poz:bilgi-teknolojileri:15.05/devops-sre-ve-yayin-yonetimi/site-guvenilirlik-muhendisi'

FIELDS_INTO = [
    {'id': 'dmarc_rua', 'section': 'mail', 'after': 'dmarc_rollout', 'type': 'text', 'label': 'DMARC Rapor Adresi', 'en': 'DMARC Aggregate Report Address (rua)',
     'placeholder': 'Örn. dmarc-raporlari@ornek.com', 'agents': [A_DEVOPS, A_APPSEC],
     'explanation': "Alıcı sunucuların günlük DMARC toplu raporlarını (hangi sunucu sizin adınıza ne kadar e-posta gönderdi, SPF / DKIM sonucu) göndereceği adres — kayıttaki rua=mailto:… değeri. Rapor yoksa yetkisiz göndericiler görülemez ve politika güvenle sıkılaştırılamaz.",
     'scenario': "Her alan adında; raporlar bir analiz aracına gidecekse aracın verdiği adresi yazın.",
     'example': "dmarc@ornek.com — haftalık incelemede pazarlama aracının DKIM imzası eksik görülüp düzeltildi.",
     'rule': "DMARC toplu raporları (rua) {value} adresine gider; raporlar en az haftada bir incelenir. Adres başka bir alan adındaysa o alan adında “<alan adınız>._report._dmarc.<rapor alan adı>” TXT kaydı (v=DMARC1) yayımlanır, yoksa raporlar gönderilmez (RFC 9990 §4)."},
    {'id': 'dmarc_sp', 'section': 'mail', 'after': 'dmarc_rua', 'type': 'select', 'label': 'Alt Alan Adı Politikası (sp)', 'en': 'DMARC Subdomain Policy (sp)',
     'agents': [A_DEVOPS, A_APPSEC],
     'explanation': "Kendi _dmarc kaydı olmayan, var olan alt alan adlarına (bildirim.ornek.com, panel.ornek.com …) hangi politikanın uygulanacağı. Yazılmazsa ana politika (p) geçerlidir. Gönderim yapan alt alan adı kendi kaydını yayımlarsa o kayıt geçerli olur.",
     'scenario': "Alt alan adlarından e-posta gönderiliyorsa ya da sahte gönderim riskine karşı alt alan adları kilitlenecekse.",
     'example': "p=none ile izlenirken sp=reject: ana alan adı raporlanır, gönderim yapmayan alt alan adları adına gelen sahte e-postalar reddedilir.",
     'rule': "DMARC alt alan adı politikası: {label}.",
     'options': [
         o('inherit', 'Ana politikayla aynı (sp yazılmaz)', "Alt alan adları ana alan adının p değerini alır.", "Bütün alt alan adları ana alan adıyla birlikte sıkılaştırılacaksa.", "p=quarantine iken alt alan adları da quarantine.",
           "Kayıtta sp etiketi kullanılmaz; kendi _dmarc kaydı olmayan alt alan adlarına p uygulanır."),
         o('reject', 'reject (önerilen)', "Kendi kaydı olmayan alt alan adları adına gelen doğrulanmamış e-posta reddedilir.", "Gönderim yapan her alt alan adına ayrı _dmarc kaydı verilecekse.", "sp=reject; bildirim.ornek.com kendi kaydıyla p=none'dan başlıyor.",
           "Kayıtta sp=reject yazılır; e-posta gönderen her alt alan adı kendi _dmarc kaydını yayımlar (aksi hâlde o alt alan adının e-postaları reddedilir)."),
         o('quarantine', 'quarantine', "Doğrulanmamış e-posta istenmeyen klasörüne gider.", "Alt alan adı envanteri henüz tamamlanmadıysa ara adım olarak.", "sp=quarantine.",
           "Kayıtta sp=quarantine yazılır; alt alan adı envanteri tamamlanınca reject'e geçilir."),
         o('none', 'none (yalnız izleme)', "Alt alan adları yalnız raporlanır.", "Alt alan adlarından çok sayıda bilinmeyen gönderici varsa, yalnız ilk haftalarda.", "sp=none.",
           "Kayıtta sp=none yazılır; raporlar temizlenince sıkılaştırma tarihi planlanır."),
     ]},
    {'id': 'dmarc_np', 'section': 'mail', 'after': 'dmarc_sp', 'type': 'select', 'label': 'Var Olmayan Alt Alan Adı Politikası (np)', 'en': 'DMARC Non-existent Subdomain Policy (np)',
     'agents': [A_DEVOPS, A_APPSEC],
     'explanation': "DNS'te hiç bulunmayan alt alan adları (ör. fatura-odeme.ornek.com) adına gönderilen e-postalara uygulanacak politika. RFC 9989 (Mayıs 2026) ile standarda girdi; yazılmazsa sp, o da yoksa p uygulanır. Dolandırıcılar sık sık gerçek görünen ama var olmayan alt alan adları kullanır.",
     'scenario': "Her alan adında önerilir; var olmayan alt alan adından meşru e-posta gönderilmez.",
     'example': "np=reject: “guvenlik.ornek.com” diye bir kayıt yokken bu adla gelen sahte e-posta reddedilir.",
     'rule': "DMARC var olmayan alt alan adı politikası: {label}.",
     'options': [
         o('reject', 'reject (önerilen)', "Var olmayan alt alan adları adına gelen e-posta reddedilir.", "Çoğu alan adı.", "np=reject.",
           "Kayıtta np=reject yazılır (RFC 9989); alıcı desteklemiyorsa sp ya da p uygulanır."),
         o('inherit', 'Yazılmaz (sp / p uygulanır)', "Etiket kullanılmaz.", "Kaydın kısa kalması isteniyorsa ve sp zaten reject ise.", "sp=reject olduğu için np yazılmadı.",
           "Kayıtta np etiketi kullanılmaz; var olmayan alt alan adlarına sp, o da yoksa p uygulanır."),
     ]},
    {'id': 'dmarc_align', 'section': 'mail', 'after': 'dmarc_np', 'type': 'select', 'label': 'DMARC Hizalama Modu', 'en': 'DMARC Alignment (adkim / aspf)',
     'agents': [A_DEVOPS, A_APPSEC],
     'explanation': "From adresindeki alan adının DKIM imzası ve SPF (Return-Path) alan adıyla nasıl eşleşeceği. Gevşek (r) modda aynı organizasyon alan adı yeterlidir (bildirim.ornek.com imzası ornek.com için geçer); sıkı (s) modda alan adları birebir aynı olmalıdır.",
     'scenario': "Birden çok gönderim aracı ve alt alan adı varsa gevşek; tek gönderici ve yüksek sahtecilik riski varsa sıkı.",
     'example': "adkim=s; aspf=r — DKIM imzası tam From alan adıyla atılıyor, SPF için alt alan adı yeterli.",
     'rule': "DMARC hizalaması: {label}.",
     'options': [
         o('relaxed', 'Gevşek (varsayılan, r)', "Aynı organizasyon alan adı yeterli.", "Çok sayıda gönderim aracı ve alt alan adı varsa.", "adkim ve aspf yazılmaz.",
           "Kayıtta adkim / aspf yazılmaz (gevşek hizalama); her gönderim aracı organizasyon alan adıyla hizalı DKIM imzası atar."),
         o('strict_dkim', 'DKIM sıkı, SPF gevşek', "DKIM imzası From alan adıyla birebir aynı olmalı.", "Gönderim araçları özel DKIM alan adını destekliyorsa.", "adkim=s.",
           "Kayıtta adkim=s yazılır; her akış kendi alt alan adı için DKIM imzası atar."),
         o('strict', 'İkisi de sıkı (s)', "DKIM ve SPF alan adları From ile birebir aynı olmalı.", "Tek gönderici, e-posta göndermeyen alan adları ya da yüksek sahtecilik riski.", "adkim=s; aspf=s.",
           "Kayıtta adkim=s; aspf=s yazılır; sıkılaştırmadan önce raporlarda bütün meşru göndericilerin hizalı olduğu görülür."),
     ]},
    {'id': 'dmarc_subdomains', 'section': 'mail', 'after': 'dmarc_align', 'type': 'multiselect', 'label': 'Alt Alan Adları ve Gönderim Yapmayan Alan Adları', 'en': 'DMARC: Subdomains & Non-sending Domains',
     'agents': [A_DEVOPS, A_APPSEC, A_SRE],
     'explanation': "Alt alan adlarının ve e-posta göndermeyen alan adlarının (yedek alan adları, eski markalar, kampanya alan adları) sahte gönderime karşı nasıl korunacağı.",
     'scenario': "Birden çok alt alan adı, gönderim aracı ya da e-posta göndermeyen alan adı varsa.",
     'example': "kampanya-ornek.com e-posta göndermiyor: v=spf1 -all, Null MX, boş DKIM anahtarı ve p=reject ile kilitlendi.",
     'rule': "DMARC alt alan adı ve gönderim yapmayan alan adı kuralları: {labels}.",
     'options': [
         o('sending_own', 'Gönderim yapan her alt alan adında SPF, DKIM ve kendi DMARC kaydı (önerilen)', "E-posta gönderen her alt alan adı (gönderim akışları) kendi SPF ve DKIM kayıtlarını ve gerekirse kendi _dmarc kaydını yayımlar.", "İşlemsel ve pazarlama e-postaları ayrı alt alan adlarından gidiyorsa.", "_dmarc.bulten.ornek.com: v=DMARC1; p=none; rua=… — raporlar temizlenince quarantine.",
           "E-posta gönderen her alt alan adında SPF ve DKIM kurulur ve kendi _dmarc kaydı yayımlanır; böylece bir akışın politikası diğerini etkilemeden sıkılaştırılır."),
         o('parked', 'Gönderim yapmayan alan ve alt alan adları kilitlenir (önerilen)', "E-posta göndermeyen her alan adına SPF “v=spf1 -all”, Null MX (MX 0 .), boş DKIM anahtarı (*._domainkey “v=DKIM1; p=”) ve DMARC p=reject; sp=reject yazılır.", "Yedek, eski ya da kampanya alan adları varsa.", "eski-marka.com: dört kayıtla kilitlendi.",
           "E-posta göndermeyen alan ve alt alan adlarında: SPF “v=spf1 -all”, Null MX “MX 0 .” (RFC 7505), boş DKIM anahtarı “*._domainkey TXT v=DKIM1; p=” ve “_dmarc TXT v=DMARC1; p=reject; sp=reject” yayımlanır (GOV.UK rehberi)."),
         o('inventory', 'Alt alan adı envanteri ve yeni alt alan adı kontrolü', "Bütün alt alan adları ve e-posta gönderip göndermedikleri bir listede tutulur; yeni alt alan adı açılırken DMARC durumu kontrol edilir.", "Çok sayıda alt alan adı ya da kurum alt alan adı varsa.", "panel.ornek.com açılırken “e-posta gönderecek mi?” sorusu yanıtlandı.",
           "Alt alan adı envanteri tutulur; yeni alt alan adı açılırken e-posta gönderip göndermeyeceği belirlenir, gönderecekse SPF / DKIM / DMARC, göndermeyecekse kilitleme kayıtları eklenir."),
         o('test_mode', 'Sıkılaştırmada test modu (t=y)', "Politika değiştirilirken t=y ile bir alt seviyede uygulanır (reject → quarantine, quarantine → none); eski pct etiketi RFC 9989'da kaldırıldı.", "Kademeli geçişte ara adım isteniyorsa.", "p=reject; t=y iki hafta, sonra t kaldırıldı.",
           "Politika sıkılaştırılırken önce t=y ile yayımlanır, raporlar temizse t kaldırılır; pct, rf ve ri etiketleri kullanılmaz (RFC 9989'da kaldırıldı)."),
         o('reports', 'Rapor analizi ve izleme', "Toplu raporlar bir analiz aracında ya da haftalık incelemede okunur; yetkisiz gönderici ve hizalama hatası kayda geçer.", "Her alan adı.", "Haftalık rapor özeti: 3 kaynak, 1 hizalanmamış araç.",
           "DMARC toplu raporları en az haftada bir incelenir; bilinmeyen gönderici ve hizalama hatası ayrı kayıt olarak takip edilir, politika ancak raporlar temizken sıkılaştırılır."),
         o('bulk_rules', 'Büyük gönderici şartları (Gmail, Yahoo, Outlook.com)', "Günde 5.000'den çok e-posta gönderiliyorsa SPF ve DKIM, en az p=none DMARC, From hizalaması, tek tıkla abonelikten çıkma (RFC 8058) ve spam oranı < %0,3 şarttır; Outlook.com uymayan iletiyi 5 Mayıs 2025'ten beri reddeder.", "Bülten ya da toplu pazarlama e-postası gönderiliyorsa.", "Bülten List-Unsubscribe-Post başlığıyla gidiyor, abonelikten çıkma 48 saatte işleniyor.",
           "Toplu gönderimde SPF ve DKIM birlikte, en az p=none DMARC ve From hizalaması sağlanır; pazarlama iletilerinde List-Unsubscribe ve List-Unsubscribe-Post (tek tık, RFC 8058) başlıkları ve görünür abonelikten çıkma bağlantısı bulunur, talepler 48 saat içinde işlenir, spam oranı %0,3'ün altında tutulur."),
     ]},
]

GUIDE_ADD = {'mail': [
    {'title': 'RFC 9989 – Domain-based Message Authentication, Reporting, and Conformance (DMARC)', 'url': 'https://www.rfc-editor.org/rfc/rfc9989',
     'note': 'Mayıs 2026 DMARC standardı (RFC 7489 ve 9091\'in yerine): np ve t etiketleri eklendi, pct / rf / ri kaldırıldı; sp ve np\'nin alt alan adlarına uygulanışı.'},
    {'title': 'RFC 9990 – DMARC Aggregate Reporting', 'url': 'https://www.rfc-editor.org/rfc/rfc9990',
     'note': 'Toplu raporlar; başka alan adındaki rapor adresi için _report._dmarc yetki kaydı (§4).'},
    {'title': 'RFC 7505 – A "Null MX" No Service Resource Record', 'url': 'https://www.rfc-editor.org/rfc/rfc7505',
     'note': 'E-posta almayan alan adı için “MX 0 .” kaydı.'},
    {'title': 'GOV.UK – Protect domains that don\'t send email', 'url': 'https://www.gov.uk/guidance/protect-domains-that-dont-send-email',
     'note': 'Gönderim yapmayan alan adları için SPF, DMARC, boş DKIM anahtarı ve Null MX kayıtları.'},
    {'title': 'Google – Email sender guidelines', 'url': 'https://support.google.com/mail/answer/81126',
     'note': 'Günde 5.000+ gönderen için SPF, DKIM, DMARC, hizalama, tek tıkla abonelikten çıkma ve spam oranı şartları.'},
    {'title': 'Yahoo – Sender Best Practices', 'url': 'https://senders.yahooinc.com/best-practices/',
     'note': 'Toplu gönderici şartları: SPF, DKIM, en az p=none DMARC, tek tıkla abonelikten çıkma.'},
]}

# Parola uzunluğu önerisi 15 karakter (2026-12-01, kullanıcı kararı: "Parola uzunluğu: 15 yap") — NIST SP 800-63B-4 §3.1.1.2: parola tek
# faktörse en az 15, çok faktörlünün parçasıysa en az 8. En Kısa Parola Uzunluğu (password_min_length) da 15 önerir; iki karar aynı öneriyi verir.
FIELD_SET = [{'field': 'member_password_min', 'set': {
    'explanation': "Parolanın en az kaç karakter olacağını belirler. Güncel güvenlik önerilerinde uzunluk, karmaşık karakter kurallarından daha etkilidir; uzun ama akılda kalan parola cümleleri (ör. “mavi kedi sabah kahvesi”) desteklenmelidir. NIST SP 800-63B-4: parola tek giriş yöntemiyse en az 15, iki adımlı doğrulamanın parçasıysa en az 8 karakter.",
    'example': "Kayıt formundaki parola alanının altında “En az 15 karakter. Akılda kalan bir cümle kullanabilirsiniz.” yazar.",
    'options': [
        {"value": "8", "label": "8 karakter", "explanation": "Kabul edilebilir en düşük sınırdır. Yalnız iki adımlı doğrulama da kullanılıyorsa veya hesapta önemli veri yoksa yeterlidir.",
         "scenario": "İkinci adım doğrulamanın da kullanıldığı veya hesapta önemli veri bulunmayan düşük riskli siteler için.",
         "example": "Bir mahalle kütüphanesi sitesinde 8 karakterden kısa parola girilince alanın altında “En az 8 karakter” uyarısı çıkar."},
        {"value": "12", "label": "12 karakter", "explanation": "8 ile 15 arasında bir ara sınırdır; iki adımlı doğrulama da kullanılıyorsa yeterlidir, parola tek koruma ise NIST'in en az 15 karakter önerisinin altında kalır.",
         "scenario": "İki adımlı doğrulamanın zorunlu olduğu ve kullanıcının uzun parolaya alışık olmadığı üyelik siteleri için.",
         "example": "Bir e-ticaret sitesinde “Yazlık-Ev-Bodrum” gibi 12 karakterden uzun parolalar kabul edilir, “Parola123” reddedilir."},
        {"value": "15", "label": "15 karakter (önerilen)", "explanation": "Parola tek giriş yöntemiyse güncel NIST önerisi bu sınırdır (SP 800-63B-4); uzun parola cümleleriyle kullanıcıyı zorlamadan deneme-yanılma saldırılarına karşı güçlü koruma sağlar.",
         "scenario": "Müşteri bilgisi, sipariş geçmişi, ödeme, sağlık veya hassas kişisel veri barındıran üyelik siteleri ve parolanın tek koruma olduğu portallar için.",
         "example": "Bir sağlık danışmanlığı portalında hasta “mavi kedi sabah kahvesi” gibi uzun bir parola cümlesi belirler."},
    ]}}]

PART = {'fields_into': FIELDS_INTO, 'guide_add': GUIDE_ADD, 'field_set': FIELD_SET}
