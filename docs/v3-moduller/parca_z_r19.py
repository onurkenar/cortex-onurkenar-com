"""Gizli anahtar tarama aracı (2026-12-04, Cortex Geliştirme Talimatı H11, öncelik P3).

Sorun: B45 (v26-p1.js) GitHub Planı Free / Pro iken Otomatik Güvenlik Taramaları'nda "Gizli anahtar taraması" seçiliyse her durumda
"GitHub planı yetmiyor" uyarısı veriyordu; tarama ayrı bir araçla (ör. gitleaks) yapılsa da uyarı kalıyordu.

- Yeni karar secrets_tool "Gizli Anahtar Tarama Aracı" (Penetrasyon (Sızma) Testi, Otomatik Güvenlik Taramaları'ndan sonra; yalnız
  o kararda "Gizli anahtar taraması" seçiliyken görünür). Kural "Gizli anahtar taraması: {label}." + seçeneğin ruleDetail'i.
- v26-p1.js B45: karar verilmişse ona bakılır (GitHub Secret Protection + Free / Pro → "Plan gerektirir"; diğerleri → "Bilgi");
  verilmemişse Otomatik Güvenlik Taramaları, GitHub Planı ve Uygulama Güvenlik Kontrolleri notlarında gitleaks / TruffleHog /
  detect-secrets / ggshield aranır. Taşıma yok: kayıtlı değerler değişmez.
"""
CODE = 'poz:siber-guvenlik:16.06/devsecops-ve-kod-guvenligi/kod-guvenligi-uzmani'
VULN = 'poz:siber-guvenlik:16.08/guvenlik-acigi-ve-maruziyet-yonetimi/zafiyet-analisti'


def o(v, l, ex, sc, eg, rd):
    return {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg, 'ruleDetail': rd}


FIELDS_INTO = [
    {'id': 'secrets_tool', 'section': 'pentest', 'after': 'pentest_tools', 'type': 'select',
     'label': 'Gizli Anahtar Tarama Aracı', 'en': 'Secret Scanning Tool', 'agents': [CODE, VULN],
     'showIf': [{'field': 'pentest_tools', 'in': ['secrets']}],
     'explanation': "Depoya yanlışlıkla eklenen API anahtarı, parola ve jetonları hangi aracın bulacağı. GitHub'ın kendi taraması "
                    "(Secret Protection) özel depoda yalnız GitHub Team ya da Enterprise Cloud ile ve ayrıca satın alınınca çalışır; "
                    "daha düşük planda tarama açık kaynak bir araçla commit öncesi kancada ve CI'da yapılır.",
     'scenario': "Otomatik Güvenlik Taramaları'nda gizli anahtar taraması seçilen her proje; özellikle depo özel ve GitHub planı Free "
                 "ya da Pro ise.",
     'example': "Depo özel, plan GitHub Pro: gitleaks commit öncesi kancada ve her pull request'te çalışır, bulgu çıkarsa birleştirme durur.",
     'rule': "Gizli anahtar taraması: {label}.",
     'options': [
         o('github_secret_protection', 'GitHub Secret Protection',
           "GitHub'ın yerleşik gizli bilgi taraması ve gönderim koruması (push protection). Herkese açık depoda ücretsizdir; özel depoda "
           "GitHub Team ya da Enterprise Cloud ve Secret Protection gerekir.",
           "Depo herkese açıksa ya da kurum GitHub Team / Enterprise Cloud kullanıp Secret Protection'ı satın aldıysa.",
           "Geliştirici AWS anahtarı içeren commit'i göndermeye çalışınca GitHub gönderimi engeller ve uyarı gösterir.",
           "GitHub Secret Protection depoda açılır: gizli bilgi taraması ve gönderim koruması (push protection) etkin, bulunan sırlar "
           "uyarı olarak güvenlik sekmesine düşer; gönderim korumasını atlamak gerekçe ister ve kaydı tutulur. Depo özelse plan GitHub "
           "Team ya da Enterprise Cloud ve Secret Protection lisansı olmalıdır."),
         o('gitleaks', 'gitleaks',
           "Açık kaynak gizli bilgi tarayıcısı; commit öncesi kancada, CI'da ve geçmiş commit'lerde çalışır, kural dosyasıyla projeye "
           "uyarlanır.",
           "GitHub planı Free ya da Pro olan özel depolar; GitHub dışı (GitLab, Bitbucket) depolar.",
           "pre-commit kancası anahtar içeren dosyayı commit etmeden durdurur; CI'daki gitleaks adımı pull request'i kırmızıya çevirir.",
           "gitleaks hem commit öncesi kancada (pre-commit) hem CI'da her pull request'te çalışır; bulgu çıkarsa birleştirme durur. "
           "İlk kurulumda deponun bütün geçmişi taranır; bulunan sır iptal edilip yenilenir (yalnız silmek yetmez). Yanlış alarmlar "
           "gerekçeli olarak .gitleaksignore / izin listesine yazılır, kural dosyası (.gitleaks.toml) depoda tutulur."),
         o('trufflehog', 'TruffleHog',
           "Açık kaynak gizli bilgi tarayıcısı; bulduğu anahtarın hâlâ geçerli olup olmadığını sağlayıcıya sorarak doğrulayabilir.",
           "Çok sayıda üçüncü taraf anahtarı kullanılan, geçerli sızıntıları önceliklendirmek isteyen projeler.",
           "CI'da TruffleHog yalnız doğrulanmış (hâlâ çalışan) anahtarlarda pull request'i durdurur.",
           "TruffleHog commit öncesi kancada ve CI'da her pull request'te çalışır; doğrulanmış (geçerli) sır bulunursa birleştirme durur, "
           "doğrulanamayanlar incelenmek üzere raporlanır. İlk kurulumda deponun bütün geçmişi taranır; bulunan sır iptal edilip yenilenir."),
         o('other', 'Diğer',
           "Başka bir araç (ör. detect-secrets, ggshield ya da kurumun kullandığı ticari tarayıcı).",
           "Kurumun hâlihazırda kullandığı bir tarama aracı varsa.",
           "Kurum ggshield kullanıyor; aynı araç bu projenin CI'ına da eklenir.",
           "Seçilen araç commit öncesi kancada ve CI'da her pull request'te çalışır, bulgu çıkarsa birleştirme durur; aracın adı ve "
           "yapılandırması Ek açıklama'ya yazılır. İlk kurulumda deponun bütün geçmişi taranır; bulunan sır iptal edilip yenilenir."),
     ]},
]

PART = {'fields_into': FIELDS_INTO}
