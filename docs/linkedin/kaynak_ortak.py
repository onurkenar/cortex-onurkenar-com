# -*- coding: utf-8 -*-
"""12. LinkedIn kaynak dosyalarının ortak tanımları (pozisyonlar, O(), R(), kapı)."""
LI = 'poz:pazarlama:social_media_marketing/kanal-yonetimi-yoneticisi/linkedin-uzmani'
PAID = 'poz:pazarlama:digital_demand_generation/performans-pazarlama-muduru/ucretli-sosyal-medya-uzmani'
PERF = 'poz:pazarlama:digital_demand_generation/performans-pazarlama-muduru'
PLAN = 'poz:pazarlama:digital_demand_generation/performans-pazarlama-muduru/medya-planlama-uzmani'
MEAS = 'poz:pazarlama:digital_demand_generation/web-pazarlama-muduru/dijital-olcumleme-uzmani'
LEAD = 'poz:pazarlama:digital_demand_generation/talep-yaratma-muduru/lead-generation-uzmani'
ABM = 'poz:pazarlama:digital_demand_generation/talep-yaratma-muduru/abm-uzmani'
COPY = 'poz:pazarlama:content_marketing/icerik-uretimi-muduru/copywriter'
ADDES = 'poz:tasarim:19.03/kampanya-ve-reklam-tasarimi/reklam-tasarimcisi'
CRM = 'poz:pazarlama:marketing_operations_crm_martech/crm-ve-lead-yonetimi-muduru/crm-uzmani'
API = 'poz:bilgi-teknolojileri:15.05/entegrasyon-ve-api-yonetimi/api-ve-entegrasyon-uzmani'
KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'
CRO = 'poz:pazarlama:growth_conversion/cro-ve-deney-yonetimi-muduru'

GATE = [{'field': 'mk_ads_channels', 'in': ['linkedin']}]


def O(v, l, e, s, x, r='', **k):
    d = {'value': v, 'label': l, 'explanation': e, 'scenario': s, 'example': x, 'ruleDetail': r}
    d.update(k)
    return d


R = lambda t, u, n: {'title': t, 'url': u, 'note': n}


def M(fid, label, en, typ, expl, scen, ex, rule, agents, options=None, **k):
    d = {'id': fid, 'label': label, 'en': en, 'type': typ, 'explanation': expl, 'scenario': scen, 'example': ex, 'rule': rule,
         'agents': agents, 'showIf': list(GATE)}
    if options is not None:
        d['options'] = options
    d.update(k)
    return d
