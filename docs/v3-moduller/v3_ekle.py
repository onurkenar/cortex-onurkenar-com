# -*- coding: utf-8 -*-
"""Revize Modüler V3 seçimlerini (kaynak.py → v3-moduller.json) uygulamaya yazar (2026-11-12).
Kullanım: python3 -I docs/v3-moduller/v3_ekle.py web-proje-gelistirme.html docs/v3-moduller/v3-moduller.json [--check]
--check: yalnız denetler, dosyaya yazmaz (parça yazarken kullanın).
- onay_ekle.py'nin genişletilmiş hâli: birden çok yeni bölüm (yeni "İş Modülleri" grubu dahil), var olan bölümlere alan,
  var olan alanlara seçenek (option_add), öneri haritasına ekleme (recommend_add), rehber kaynakları.
- Geri alma kaydı DATA.v3Kit.orig; her çalıştırmada önce geri alır, sonra uygular (tekrar çalıştırılabilir).
- Bölüm kodları sıradan yeniden üretilir."""
import json, sys, re, hashlib

MARK = 'const DATA='
TXT = ('value', 'label', 'explanation', 'scenario', 'example')
FK = ('id', 'label', 'en', 'type', 'explanation', 'scenario', 'example', 'rule', 'agents')
OPT_KEYS = set(TXT) | {'ruleDetail', 'exclusive', 'rule', 'showIf', 'showIfAny'}  # rule: var olan bazı seçeneklerde (field_set ile taşınanlar)
FIELD_KEYS = set(FK) | {'section', 'after', 'options', 'showIf', 'recommend', 'yes', 'no', 'placeholder', 'words', 'derive',
                        'unit', 'min', 'max', 'default', 'decimals', 'rows', 'rowHead', 'cols', 'columns', 'addLabel', 'mxMigrate', 'mxMigrateMap', 'layout', 'summaryCols', 'optionsFrom', 'rowsFrom', 'showIfAny', 'lockCells', 'mxNote'}
# 2026-12-01 (G6 + G5): sayı, matris ve genel tablo tipleri — arayüz docs/v26/v26-field-types.js
UNITS = ('ms', 'sn', 'dk', 'saat', 'gün', 'iş günü', 'ay', '%', 'KB', 'MB', 'GB', 'px', 'adet')
CELL_TYPES = ('number', 'select', 'multiselect', 'text', 'boolean', 'url', 'date')
OPTIONAL_KEYS = ('options', 'showIf', 'recommend', 'yes', 'no', 'placeholder', 'words', 'derive',
                 'unit', 'min', 'max', 'default', 'decimals', 'rows', 'rowHead', 'cols', 'columns', 'addLabel', 'mxMigrate', 'mxMigrateMap', 'layout', 'summaryCols', 'optionsFrom', 'rowsFrom', 'showIfAny', 'lockCells', 'mxNote')
SEC_KEYS = {'id', 'after', 'group', 'icon', 'name', 'en', 'desc', 'guide'}
NEW_GROUP = 'İş Modülleri'


def die(m):
    sys.exit('HATA: ' + m)


def undo(D):
    old = D.pop('v3Kit', None)
    if not old:
        return
    o = old.get('orig') or {}
    D['sections'] = [x for x in D['sections'] if x['id'] not in set(o.get('addedSections') or [])]
    for g in o.get('addedGuides') or []:
        D['sectionGuides'].pop(g, None)
    D['fields'] = [f for f in D['fields'] if f['id'] not in set(o.get('addedFields') or [])]
    for fid, orig in (o.get('fieldSetOrig') or {}).items():
        for k, f in enumerate(D['fields']):
            if f['id'] == fid:
                D['fields'][k] = orig
    F = {f['id']: f for f in D['fields']}
    for fid, v in o.get('optionAdded') or []:
        if fid in F:
            F[fid]['options'] = [x for x in F[fid]['options'] if x['value'] != v]
    for fid, rec in (o.get('recommendOrig') or {}).items():
        if fid in F:
            if rec is None:
                F[fid].pop('recommend', None)
            else:
                F[fid]['recommend'] = rec
    for sid, urls in (o.get('guideRes') or {}).items():
        g = D['sectionGuides'].get(sid)
        if g:
            g['resources'] = [r for r in g.get('resources') or [] if r['url'] not in set(urls)]


def chk_opt(fid, x):
    if set(x) - OPT_KEYS:
        die('seçenekte bilinmeyen anahtar: %s / %s' % (fid, sorted(set(x) - OPT_KEYS)))
    if not all(isinstance(x.get(k), str) and x[k].strip() for k in TXT):
        die('seçenekte boş: %s / %s' % (fid, x.get('value')))
    if 'ruleDetail' in x and not str(x['ruleDetail']).strip():
        die('boş ruleDetail: %s / %s' % (fid, x['value']))


def chk_num(fid, c):
    """sayı özellikleri: birim, min / max / default sayı, decimals"""
    if c.get('unit') is not None and c['unit'] not in UNITS:
        die('birim desteklenmiyor: %s / %s' % (fid, c['unit']))
    for k in ('min', 'max', 'default', 'decimals'):
        if c.get(k) is not None and (isinstance(c[k], bool) or not isinstance(c[k], (int, float))):
            die('%s sayı olmalı: %s' % (k, fid))
    if c.get('min') is not None and c.get('max') is not None and c['min'] > c['max']:
        die('min > max: ' + fid)
    d = c.get('default')
    if d is not None and ((c.get('min') is not None and d < c['min']) or (c.get('max') is not None and d > c['max'])):
        die('varsayılan aralık dışında: ' + fid)


def chk_cells(fid, L, what):
    if not isinstance(L, list) or not L:
        die('%s boş: %s' % (what, fid))
    seen = set()
    for c in L:
        if not re.match(r'^[a-z][a-z0-9_]*$', str(c.get('id'))) or c['id'] in seen or not str(c.get('label') or '').strip():
            die('%s kimliği / adı hatalı: %s / %s' % (what, fid, c.get('id')))
        seen.add(c['id'])
        if c.get('type') not in CELL_TYPES:
            die('%s tipi desteklenmiyor: %s / %s' % (what, fid, c.get('type')))
        if c['type'] in ('select', 'multiselect'):
            if len(c.get('options') or []) < 2 or any(not str(o.get('value') or '').strip() or not str(o.get('label') or '').strip() for o in c['options']):
                die('%s seçenekleri eksik: %s / %s' % (what, fid, c['id']))
        if c['type'] == 'number':
            chk_num(fid, c)


def chk_type(f):
    """tipe göre alan denetimi (yeni alan ve field_set sonucu için ortak)"""
    if f['type'] == 'boolean':
        if '{booltext}' not in f['rule']:
            die('boolean kuralında {booltext} yok: ' + f['id'])
        for k in ('yes', 'no'):
            if not (f.get(k) or {}).get('scenario') or not (f.get(k) or {}).get('example'):
                die('boolean %s eksik: %s' % (k, f['id']))
        if f.get('options'):
            die('boolean alanda seçenek olmaz: ' + f['id'])
    elif f['type'] in ('select', 'multiselect'):
        ph = '{labels}' if f['type'] == 'multiselect' else '{label}'
        if ph not in f['rule']:
            die('kuralda %s yok: %s' % (ph, f['id']))
        chk_opts(f)
    elif f['type'] == 'textarea':  # 2026-11-27: serbest metin (ör. projeye özel tablolar)
        if '{value}' not in f['rule']:
            die('textarea kuralında {value} yok: ' + f['id'])
        if f.get('options') or not str(f.get('placeholder') or '').strip():
            die('textarea: seçenek olmaz, placeholder zorunlu: ' + f['id'])
    elif f['type'] in ('text', 'url'):  # 2026-12-01: kısa serbest metin (ör. commit kapsamları); 2026-12-03: url (adres; arayüz urlInput ile yumuşak doğrular)
        if '{value}' not in f['rule'] or f.get('options') or not str(f.get('placeholder') or '').strip():
            die('text: kuralda {value} olmalı, seçenek olmaz, placeholder zorunlu: ' + f['id'])
    elif f['type'] == 'font':  # 2026-12-01: yazı tipi (Google / Adobe listesi + elle)
        if '{value}' not in f['rule'] or f.get('options'):
            die('font: kuralda {value} olmalı, seçenek olmaz: ' + f['id'])
    elif f['type'] == 'number':
        if '{value}' not in f['rule'] or f.get('options'):
            die('number: kuralda {value} olmalı, seçenek olmaz: ' + f['id'])
        chk_num(f['id'], f)
    elif f['type'] == 'matrix':
        if '{rows}' not in f['rule']:
            die('matrix kuralında {rows} yok: ' + f['id'])
        rows = f.get('rows') or []
        if len(rows) < (1 if f.get('cols') else 2) or len({r.get('id') for r in rows}) != len(rows) or any(not re.match(r'^[A-Za-z][A-Za-z0-9_]*$' if f.get('rowsFrom') else r'^[a-z][a-z0-9_]*$', str(r.get('id'))) or not str(r.get('label') or '').strip() for r in rows):  # rowsFrom: satır kimliği kaynak seçeneğin değeri (büyük harf olabilir)
            die('matrix satırları hatalı (seçenekli matriste en az 2, sütunlu matriste en az 1; benzersiz kimlik ve ad): ' + f['id'])
        if bool(f.get('options')) == bool(f.get('cols')):
            die('matrix: options ya da cols (yalnız biri) olmalı: ' + f['id'])
        if f.get('options'):
            chk_opts(f)
        else:
            chk_cells(f['id'], f['cols'], 'sütun')
        if any(r not in {x['id'] for x in rows} for r in f.get('mxMigrate') or []):
            die('mxMigrate satırları hatalı: ' + f['id'])
        mm = f.get('mxMigrateMap')
        if f.get('cols') and f.get('mxMigrate') and not isinstance(mm, dict):
            die('sütunlu matriste mxMigrate için mxMigrateMap (eski değer → {sütun: değer}) gerekir: ' + f['id'])
        if mm and (not f.get('cols') or any(not isinstance(v, dict) or set(v) - {c['id'] for c in f['cols']} for v in mm.values())):
            die('mxMigrateMap hatalı: ' + f['id'])
    elif f['type'] == 'records':
        if '{rows}' not in f['rule'] or f.get('options'):
            die('records: kuralda {rows} olmalı, seçenek olmaz: ' + f['id'])
        chk_cells(f['id'], f.get('columns'), 'sütun')
        if f.get('layout') not in (None, 'table', 'cards') or any(k not in {c['id'] for c in f['columns']} for k in f.get('summaryCols') or []):
            die('records layout / summaryCols hatalı: ' + f['id'])
    else:
        die('desteklenmeyen tip: ' + f['id'])


def chk_opts(f):
    if len(f.get('options') or []) < 2:
        die('en az 2 seçenek: ' + f['id'])
    vals, labs = [], []
    for x in f['options']:
        chk_opt(f['id'], x)
        if x['value'] in vals or x['label'] in labs:
            die('seçenek iki kez: %s / %s' % (f['id'], x['value']))
        if x.get('exclusive') and f['type'] != 'multiselect':
            die('exclusive yalnız multiselect: ' + f['id'])
        vals.append(x['value'])
        labs.append(x['label'])


def main():
    hp, sp = sys.argv[1:3]
    check = '--check' in sys.argv[3:]
    html = open(hp, encoding='utf-8').read()
    if html.count(MARK) != 1:
        die('DATA satırı bulunamadı')
    i = html.index(MARK) + len(MARK)
    D, end = json.JSONDecoder().raw_decode(html, i)
    src = json.load(open(sp, encoding='utf-8'))
    try:
        reg = json.load(open('docs/ajan-kaydi/AGENT_REGISTRY.json', encoding='utf-8'))
        POZ = {p for d in reg['definitions'] for p in d['implementations']}
    except OSError:
        die('docs/ajan-kaydi/AGENT_REGISTRY.json okunamadı (proje kökünden çalıştırın)')

    undo(D)
    F = {f['id']: f for f in D['fields']}
    sids = [x['id'] for x in D['sections']]
    groups = {x['group'] for x in D['sections'] if x.get('group')}

    # --- alan denetimi
    new = src['fields_into'] + src['fields']
    own = {}
    for f in new:
        if set(f) - FIELD_KEYS:
            die('alanda bilinmeyen anahtar: %s / %s' % (f.get('id'), sorted(set(f) - FIELD_KEYS)))
        for k in FK:
            if not f.get(k) or (isinstance(f[k], str) and not f[k].strip()):
                die('alanda boş: %s / %s' % (f.get('id'), k))
        if not re.match(r'^[a-z][a-z0-9_]*$', f['id']):
            die('alan kimliği biçimi: ' + f['id'])
        if f['id'] in F or f['id'] in own:
            die('alan kimliği çakışıyor: ' + f['id'])
        bad = [a for a in f['agents'] if a not in POZ]
        if bad:
            die('ajan kimliği şemada yok: %s → %s' % (f['id'], bad))
        chk_type(f)
        own[f['id']] = f

    # --- var olan alanı değiştirme (field_set; 2026-12-01, G5: member_2fa → matris)
    fset = []
    for a in src.get('field_set') or []:
        fid = a.get('field')
        if fid not in F or fid in own or any(fid == b[0] for b in fset):
            die('field_set alanı yok / iki kez: %s' % fid)
        if set(a) - {'field', 'set', 'drop'} or 'id' in (a.get('set') or {}) or 'section' in (a.get('set') or {}):
            die('field_set anahtarı hatalı: ' + fid)
        nf = json.loads(json.dumps(F[fid]))
        for k in a.get('drop') or []:
            nf.pop(k, None)
        nf.update(a.get('set') or {})
        if set(nf) - FIELD_KEYS - {'section'}:
            die('field_set sonucu bilinmeyen anahtar: %s / %s' % (fid, sorted(set(nf) - FIELD_KEYS - {'section'})))
        if any(x not in POZ for x in nf.get('agents') or []):
            die('field_set ajan kimliği şemada yok: ' + fid)
        chk_type(nf)
        fset.append((fid, nf))

    # --- seçenek eklemeleri
    oadd = []
    for a in src.get('option_add') or []:
        fid, x = a['field'], a['option']
        if fid not in F or F[fid]['type'] not in ('select', 'multiselect'):
            die('option_add alanı yok / seçenekli değil: ' + fid)
        chk_opt(fid, x)
        if x.get('exclusive'):
            die('option_add exclusive olamaz: ' + fid)
        if any(o['value'] == x['value'] or o['label'] == x['label'] for o in F[fid]['options']) or (fid, x['value']) in [(p, q['value']) for p, q, _ in oadd]:
            die('option_add seçeneği zaten var: %s / %s' % (fid, x['value']))
        if a.get('after') and a['after'] not in [o['value'] for o in F[fid]['options']] + [q['value'] for p, q, _ in oadd if p == fid]:
            die('option_add after yok: %s / %s' % (fid, a['after']))
        oadd.append((fid, x, a.get('after')))

    A = dict(F)
    A.update(own)
    A.update(dict(fset))
    extra_vals = {}
    for fid, x, _ in oadd:
        extra_vals.setdefault(fid, []).append(x['value'])

    def vals_of(fid):
        if A[fid].get('type') == 'boolean':
            return [True, False]
        return [x['value'] for x in A[fid].get('options') or []] + extra_vals.get(fid, [])

    for f in new + [nf for _, nf in fset]:  # 2026-12-01: dinamik seçenek / satır kaynağı
        for k in ('optionsFrom', 'rowsFrom'):
            src_id = f.get(k)
            if not src_id:
                continue
            if src_id not in A or A[src_id].get('type') != 'multiselect':
                die('%s kaynağı çoklu seçim değil: %s → %s' % (k, f['id'], src_id))
            mine = [x['value'] for x in f.get('options') or []] if k == 'optionsFrom' else [r['id'] for r in f.get('rows') or []]
            if any(v not in vals_of(src_id) for v in mine):
                die('%s değerleri kaynakta yok: %s' % (k, f['id']))
    for f in new + [nf for _, nf in fset]:  # 2026-12-01: "veya" koşulu ve kilitli matris hücresi
        for g in f.get('showIfAny') or []:
            if not isinstance(g, list) or not g:
                die('showIfAny grubu boş: ' + f['id'])
            for c in g:
                if c.get('field') not in A or not c.get('in'):
                    die('showIfAny koşulu hatalı: %s → %s' % (f['id'], c))
                if c.get('path'):
                    m = A[c['field']]
                    r, k = (c['path'].split('.') + [''])[:2]
                    col = next((x for x in m.get('cols') or [] if x['id'] == k), None)
                    if m.get('type') != 'matrix' or r not in [x['id'] for x in m.get('rows') or []] or not col or any(v not in [o['value'] for o in col.get('options') or []] for v in c['in']):
                        die('showIfAny path hatalı: %s → %s' % (f['id'], c))
                elif any(v not in vals_of(c['field']) for v in c['in']):
                    die('showIfAny değeri yok: %s → %s' % (f['id'], c))
        for x in f.get('options') or []:  # 2026-12-01: seçenek düzeyinde koşul
            for c in (x.get('showIf') or []) + [c for g in x.get('showIfAny') or [] for c in g]:
                if c.get('field') not in A or not c.get('in') or any(v not in vals_of(c['field']) for v in c['in']):
                    die('seçenek koşulu hatalı: %s / %s → %s' % (f['id'], x['value'], c))
        lc = f.get('lockCells')
        if lc and (f.get('type') != 'matrix' or not f.get('options') or any(r not in [x['id'] for x in f['rows']] or any(v not in [o['value'] for o in f['options']] for v in vs) for r, vs in lc.items())):
            die('lockCells hatalı: ' + f['id'])
    chk = new + [nf for _, nf in fset] + [x for x in F.values() if any(c.get('field') in dict(fset) for c in x.get('showIf') or [])]
    for f in chk:
        for c in f.get('showIf') or []:
            if c['field'] not in A or not c.get('in') or any(v not in vals_of(c['field']) for v in c['in']):
                die('showIf hatalı: %s → %s %s' % (f['id'], c.get('field'), c.get('in')))
        dv = f.get('derive')  # 2026-12-01: türetilen karar (G2 gr_team_phase ← company_size)
        if dv:
            if set(dv) != {'from', 'map'} or dv['from'] not in A:
                die('derive hatalı: ' + f['id'])
            if any(k not in vals_of(dv['from']) for k in dv['map']) or any(v not in vals_of(f['id']) for v in dv['map'].values()):
                die('derive değeri yok: ' + f['id'])
        R = f.get('recommend')
        for r in (R if isinstance(R, list) else [R] if R else []):
            if r['field'] not in A:
                die('öneri kaynağı yok: %s → %s' % (f['id'], r['field']))
            for k, L in r['map'].items():
                if k not in vals_of(r['field']) and not (A[r['field']].get('type') == 'boolean' and k in ('true', 'false')):
                    die('öneri kaynak değeri yok: %s → %s / %s' % (f['id'], r['field'], k))
                if any(v not in vals_of(f['id']) for v in L):
                    die('öneri hedef değeri yok: %s / %s' % (f['id'], L))

    # --- bölüm denetimi
    nsec = src['sections']
    nids = [s['id'] for s in nsec]
    for s in nsec:
        if set(s) - SEC_KEYS:
            die('bölümde bilinmeyen anahtar: %s / %s' % (s['id'], sorted(set(s) - SEC_KEYS)))
        for k in ('id', 'after', 'group', 'icon', 'name', 'en', 'desc'):
            if not str(s.get(k) or '').strip():
                die('bölümde boş: %s / %s' % (s.get('id'), k))
        if s['id'] in sids or nids.count(s['id']) > 1:
            die('bölüm kimliği çakışıyor: ' + s['id'])
        if s['group'] not in groups and s['group'] != NEW_GROUP:
            die('grup yok: ' + s['group'])
        g = s.get('guide') or {}
        if not g.get('purpose') or len(g.get('criteria') or []) < 3 or len(g.get('pitfalls') or []) < 3 or len(g.get('resources') or []) < 3:
            die('bölüm rehberi eksik (amaç, ≥3 ölçüt, ≥3 dikkat, ≥3 kaynak): ' + s['id'])
        for r in g['resources']:
            if not str(r.get('url', '')).startswith('https://') or not r.get('title') or not r.get('note'):
                die('kaynak hatalı: %s / %s' % (s['id'], r))
        if not any(f['section'] == s['id'] for f in src['fields']):
            die('bölümde alan yok: ' + s['id'])
    for f in src['fields']:
        if f.get('section') not in nids:
            die('yeni alanın bölümü yok: %s → %s' % (f['id'], f.get('section')))
    for f in src['fields_into']:
        if f.get('section') not in sids:
            die('fields_into bölümü yok: %s → %s' % (f['id'], f.get('section')))
        aft = f.get('after')
        ok = (aft in F and F[aft]['section'] == f['section']) or any(g['id'] == aft and g['section'] == f['section'] for g in src['fields_into'])
        if not ok:
            die('fields_into after hatalı: %s → %s' % (f['id'], aft))
    for sid, L in (src.get('guide_add') or {}).items():
        if sid not in sids:
            die('guide_add bölümü yok: ' + sid)
        for r in L:
            if not str(r.get('url', '')).startswith('https://') or not r.get('title') or not r.get('note'):
                die('kaynak hatalı: %s' % r)

    print('denetim tamam: %d bölüm, %d yeni alan, %d var olan bölüme alan, %d seçenek, %d rehber kaynağı' % (
        len(nsec), len(src['fields']), len(src['fields_into']), len(oadd), sum(len(v) for v in (src.get('guide_add') or {}).values())))
    if check:
        return

    def mkf(f, sec):
        x = {k: f[k] for k in FK}
        x['section'] = sec
        for k in OPTIONAL_KEYS:
            if f.get(k) not in (None, []):
                x[k] = f[k]
        return x

    added = []
    # var olan alanı değiştir (özgünü geri alma kaydına)
    fsorig = {}
    for fid, nf in fset:
        k = [g['id'] for g in D['fields']].index(fid)
        fsorig[fid] = D['fields'][k]
        D['fields'][k] = nf
    F = {f['id']: f for f in D['fields']}
    # var olan alanlara seçenek
    for fid, x, aft in oadd:
        L = F[fid]['options']
        j = [o['value'] for o in L].index(aft) + 1 if aft else (len(L) - 1 if L and L[-1].get('exclusive') else len(L))
        L.insert(j, x)
    # öneri haritası ekleri
    rorig = {}
    for r in src.get('recommend_add') or []:
        f = F[r['field']]
        rorig[r['field']] = json.loads(json.dumps(f.get('recommend')))
        R = f.get('recommend')
        lst = R if isinstance(R, list) else [R] if R else []
        tgt = next((x for x in lst if x['field'] == r['source']), None)
        if tgt is None:
            tgt = {'field': r['source'], 'map': {}}
            lst.append(tgt)
        for k, vs in r['map'].items():
            if k not in [o['value'] for o in F[r['source']]['options']]:
                die('recommend_add kaynak değeri yok: ' + k)
            cur = tgt['map'].setdefault(k, [])
            for v in vs:
                if v not in vals_of(r['field']):
                    die('recommend_add hedef değeri yok: ' + v)
                if v not in cur:
                    cur.append(v)
        f['recommend'] = lst[0] if len(lst) == 1 else lst
    # var olan bölümlere alan (sırayla, after zinciri)
    for f in src['fields_into']:
        j = [g['id'] for g in D['fields']].index(f['after']) + 1
        D['fields'].insert(j, mkf(f, f['section']))
        added.append(f['id'])
    # rehber kaynakları
    gres = {}
    for sid, L in (src.get('guide_add') or {}).items():
        g = D['sectionGuides'].get(sid)
        if not g:
            die('rehber yok: ' + sid)
        have = {r['url'] for r in g.get('resources') or []}
        for r in L:
            if r['url'] in have:
                continue
            g.setdefault('resources', []).append({'title': r['title'], 'url': r['url'], 'note': r['note']})
            have.add(r['url'])
            gres.setdefault(sid, []).append(r['url'])
    # yeni bölümler
    for s in nsec:
        cur = [x['id'] for x in D['sections']]
        if s['after'] not in cur:
            die('bölüm after yok: %s → %s' % (s['id'], s['after']))
        D['sections'].insert(cur.index(s['after']) + 1, {'id': s['id'], 'code': '', 'name': s['name'], 'desc': s['desc'], 'en': s['en'], 'group': s['group'], 'icon': s['icon']})
        D['sectionGuides'][s['id']] = s['guide']
        pos = max(k for k, f in enumerate(D['fields']) if f['section'] == s['after']) + 1
        for f in src['fields']:
            if f['section'] == s['id']:
                D['fields'].insert(pos, mkf(f, s['id']))
                pos += 1
                added.append(f['id'])
    # grup bütünlüğü: aynı gruptaki bölümler art arda
    seen, last = set(), None
    for x in D['sections']:
        g = (x.get('area') or 'project', x.get('sub'), x.get('group'))
        if g != last:
            if g in seen:
                die('grup bölündü: %s (%s)' % (x.get('group'), x['id']))
            seen.add(g)
            last = g
    for k, x in enumerate(D['sections']):
        x['code'] = '%02d' % k
    D['v3Kit'] = {'version': src.get('version', 1), 'orig': {
        'addedSections': nids, 'addedGuides': nids, 'addedFields': added,
        'optionAdded': [[fid, x['value']] for fid, x, _ in oadd], 'recommendOrig': rorig, 'guideRes': gres,
        'fieldSetOrig': fsorig}}

    out = json.dumps(D, ensure_ascii=False)
    for bad in ('</script', '<!--'):
        if bad in out:
            die('DATA içinde yasak dizi: ' + bad)
    html = html[:i] + out + html[end:]
    open(hp, 'w', encoding='utf-8').write(html)
    print('yazıldı: %d alan, %d bölüm · md5 %s · boyut %d' % (len(added), len(nids), hashlib.md5(html.encode('utf-8')).hexdigest(), len(html.encode('utf-8'))))


main()
