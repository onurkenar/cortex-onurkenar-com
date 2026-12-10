# -*- coding: utf-8 -*-
"""Satış İstihbaratı kaynak dosyalarının ortak tanımları (pozisyonlar, O(), R())."""
SDR1 = 'poz:satis:08.02/kurumsal-musteri-kazanimi/satis-gelistirme-temsilcisi'
SDR2 = 'poz:satis:08.03/ic-satis/satis-gelistirme-temsilcisi'
SEG = 'poz:pazarlama:market_research_analytics/musteri-icgoruleri-muduru/segmentasyon-uzmani'
REVOPS = 'poz:satis:08.01/gelir-operasyonlari/kidemli-gelir-operasyonlari-uzmani'
ROUTE = 'poz:satis:08.01/gelir-operasyonlari/lead-yonlendirme-uzmani'
DQ = 'poz:satis:08.01/crm-ve-pipeline-yonetimi/crm-veri-kalitesi-analisti'
KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'
MAIL = 'poz:pazarlama:marketing_operations_crm_martech/crm-ve-lead-yonetimi-muduru/e-posta-pazarlama-uzmani'
PROC = 'poz:satis:08.01/gelir-operasyonlari/satis-surecleri-analisti'


def O(v, l, e, s, x, r, **k):
    d = {'value': v, 'label': l, 'explanation': e, 'scenario': s, 'example': x, 'ruleDetail': r}
    d.update(k)
    return d


R = lambda t, u, n: {'title': t, 'url': u, 'note': n}
KVKK_DUYURU = R('KVKK — Üçüncü kişilerden elde edilen kişisel verilerin reklam ve pazarlama amaçlı kullanılması (21.07.2026)',
                'https://www.kvkk.gov.tr/Icerik/8830/ucuncu-kisilerden-elde-edilen-kisisel-verilerin-reklam-ve-pazarlama-amacli-kullanilmasina-iliskin-kamuoyu-duyurusu',
                'Üçüncü kişiden alınan iletişim bilgisi pazarlamada tek başına hukuki dayanak değildir; aydınlatma en geç ilk iletişimde yapılır.')

