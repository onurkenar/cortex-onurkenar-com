# -*- coding: utf-8 -*-
"""14. Rapor menüsü — veri katmanı (2026-12-16; tasarım docs/rapor-sunum/README.md, içerik haritası ICERIK-HARITASI.md).
Kaynak docs/rapor-sunum/rapor.json (kaynak.py üretir). docs/veri-plan/vp_ekle.py'nin kopyası (+ navGroup).

Kullanım: python3 -I docs/rapor-sunum/rapor_ekle.py <html> [--undo]

- sectionAdd: yeni bölümler (area marketing, sub "report", group "Rapor", navGroup) ve rehberleri; Yıllık İçerik & Reklam
  Planı'nın (sub "dataplan") son bölümünden sonra, Ortak Bilgiler'den önce. Bölüm kodları yeniden numaralanır.
- fields: yeni alanlar (öneki rp_). Taşınan alan yok; öteki menülerin kararlarına dokunulmaz.
Her değişen nesnenin özgün kopyası DATA.reportKit'te saklanır; her çalıştırmada önce geri alır, --undo yalnız geri alır.
SIRA: en son veri betiği — docs/v26/eko_kod.py'den SONRA. Zincirdeki bir betiği yeniden çalıştırmadan önce önce bunu --undo.
Sonra: docs/rapor-sunum/arayuz_ekle.py (arayüz)."""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) < 2:
    sys.exit('kullanım: rapor_ekle.py <html> [--undo]')
hp = sys.argv[1]
UNDO = '--undo' in sys.argv[2:]
h = open(hp, encoding='utf-8').read()
src = json.load(open(os.path.join(HERE, 'rapor.json'), encoding='utf-8'))
MARK = 'const DATA='
if h.count(MARK) != 1:
    sys.exit('HATA: DATA satırı bulunamadı')
i = h.index(MARK) + len(MARK)
D, end = json.JSONDecoder().raw_decode(h, i)
S, F, G = D['sections'], D['fields'], D['sectionGuides']
NONE = '__yok__'
PH = {'select': '{label}', 'multiselect': '{labels}', 'boolean': '{booltext}', 'text': '{value}', 'textarea': '{value}',
      'url': '{value}', 'number': '{value}', 'records': '{rows}', 'matrix': '{rows}', 'accounts': '{value}', 'color': '{value}'}


def fail(m):
    sys.exit('HATA: ' + m)


def sidx(sid):
    return next((k for k, s in enumerate(S) if s['id'] == sid), -1)


def fidx(fid):
    return next((k for k, f in enumerate(F) if f['id'] == fid), -1)


def undo(kit):
    for fid in kit['added']['fields']:
        k = fidx(fid)
        if k >= 0:
            F.pop(k)
    for sid in kit['added']['sections']:
        k = sidx(sid)
        if k >= 0:
            S.pop(k)
    for gid in kit['added']['guides']:
        G.pop(gid, None)
    for fid, o in kit['orig']['fields'].items():
        k = fidx(fid)
        if k < 0:
            fail('geri almada alan yok: ' + fid)
        F[k] = copy.deepcopy(o)
    for sid, o in kit['orig']['sections'].items():
        k = sidx(sid)
        if k < 0:
            fail('geri almada bölüm yok: ' + sid)
        S[k] = copy.deepcopy(o)
    for gid, o in kit['orig']['guides'].items():
        if o == NONE:
            G.pop(gid, None)
        else:
            G[gid] = copy.deepcopy(o)
    so = {x: n for n, x in enumerate(kit['orig']['sectionOrder'])}
    fo = {x: n for n, x in enumerate(kit['orig']['fieldOrder'])}
    if set(so) != {s['id'] for s in S} or set(fo) != {f['id'] for f in F}:
        fail('geri almada bölüm / alan kümesi özgün hâliyle tutmuyor')
    S.sort(key=lambda s: so[s['id']])
    F.sort(key=lambda f: fo[f['id']])
    for s in S:
        s['code'] = kit['orig']['codes'][s['id']]


if 'reportKit' in D:
    undo(D.pop('reportKit'))

if not UNDO:
    kit = {'version': src['version'], 'orig': {'sectionOrder': [s['id'] for s in S], 'fieldOrder': [f['id'] for f in F],
                                                'codes': {s['id']: s['code'] for s in S}, 'sections': {}, 'fields': {}, 'guides': {}},
           'added': {'sections': [], 'fields': [], 'guides': []}}
    FI = {f['id']: f for f in F}
    SI = {s['id']: s for s in S}
    ADD_S, ADD_F = set(), set()
    snapS = lambda sid: sid in ADD_S or sid in kit['orig']['sections'] or kit['orig']['sections'].__setitem__(sid, copy.deepcopy(SI[sid]))
    snapF = lambda fid: fid in ADD_F or fid in kit['orig']['fields'] or kit['orig']['fields'].__setitem__(fid, copy.deepcopy(FI[fid]))

    def snapG(gid):
        if gid not in kit['added']['guides'] and gid not in kit['orig']['guides']:
            kit['orig']['guides'][gid] = copy.deepcopy(G[gid]) if gid in G else NONE

    area, sub, grp = src['area'], src['sub'], src['group']
    if any(s.get('sub') == sub for s in S):
        fail('veride zaten sub "%s" bölümü var' % sub)
    agents = set(json.load(open(os.path.join(os.path.dirname(HERE), 'ajan-kaydi', 'AGENT_REGISTRY.json'), encoding='utf-8'))['definitions'] and
                 [x for d in json.load(open(os.path.join(os.path.dirname(HERE), 'ajan-kaydi', 'AGENT_REGISTRY.json'), encoding='utf-8'))['definitions'] for x in d.get('implementations', [])])

    # 1) yeni bölümler + rehber
    for a in src['sectionAdd']:
        if a['id'] in SI or a['id'] in G:
            fail('eklenecek bölüm zaten var: ' + a['id'])
        for k in ('purpose', 'criteria', 'pitfalls', 'resources'):
            if not a['guide'].get(k):
                fail('rehber eksik %s.%s' % (a['id'], k))
        obj = {'id': a['id'], 'code': '', 'name': a['name'], 'desc': a['desc'], 'en': a['en'], 'icon': a['icon'],
               'group': grp, 'area': area, 'sub': sub}
        if a.get('refs'):
            obj['refs'] = list(a['refs'])
        if a.get('navGroup'):
            obj['navGroup'] = a['navGroup']
        S.append(obj)
        SI[a['id']] = obj
        ADD_S.add(a['id'])
        kit['added']['sections'].append(a['id'])
        G[a['id']] = copy.deepcopy(a['guide'])
        kit['added']['guides'].append(a['id'])
    # 2) var olan bölümler
    for sid in src['order']:
        if sid not in SI:
            fail('bölüm yok: ' + sid)
        if sid not in ADD_S:
            snapS(sid)
            SI[sid].update({'area': area, 'sub': sub, 'group': grp})
    for sid, vals in src.get('sectionSet', {}).items():
        if sid not in SI:
            fail('sectionSet: bölüm yok ' + sid)
        snapS(sid)
        SI[sid].update(vals)
    for sid, g in src.get('guideSet', {}).items():
        if sid not in SI:
            fail('guideSet: bölüm yok ' + sid)
        for k in ('purpose', 'criteria', 'pitfalls', 'resources'):
            if not g.get(k):
                fail('guideSet eksik %s.%s' % (sid, k))
        snapG(sid)
        G[sid] = copy.deepcopy(g)
    # 3) bölüm sırası: afterSub'ın son bölümünden sonra
    blk = [SI[x] for x in src['order']]
    for s in blk:
        S.remove(s)
    last = max(k for k, s in enumerate(S) if s.get('sub') == src['afterSub'])
    for n, s in enumerate(blk):
        S.insert(last + 1 + n, s)
    # 4) yeni alanlar (denetimli)
    newF = {}
    for sid, L in src['fields'].items():
        if sid not in SI:
            fail('alan bölümü yok: ' + sid)
        for f in L:
            f = copy.deepcopy(f)
            fid = f['id']
            if fid in FI or fid in newF:
                fail('alan zaten var: ' + fid)
            for k in ('label', 'en', 'type', 'explanation', 'scenario', 'example', 'rule', 'agents'):
                if not f.get(k):
                    fail('%s eksik %s' % (fid, k))
            if PH.get(f['type']) not in f['rule']:
                fail('%s rule yer tutucusu' % fid)
            for a in f['agents']:
                if a not in agents:
                    fail('%s ajan yok %s' % (fid, a))
            for o in f.get('options') or []:
                for k in ('value', 'label', 'explanation', 'scenario', 'example'):
                    if not o.get(k):
                        fail('%s seçenek %s eksik' % (fid, k))
            if f['type'] == 'matrix' and not (f.get('rows') and (f.get('cols') or f.get('options'))):
                fail('%s matris satır / sütun' % fid)
            if f['type'] == 'records' and f.get('columns') is not None:
                ids = [c['id'] for c in f.get('columns', [])]
                if not ids or len(ids) != len(set(ids)):
                    fail('%s sütunlar' % fid)
            f['section'] = sid
            newF[fid] = f
    # 5) taşınacak alanlar
    for sid, L in src.get('moves', {}).items():
        for fid in L:
            if fid not in FI:
                fail('taşınacak alan yok: ' + fid)
            snapF(fid)
            FI[fid]['section'] = sid
    for fid, conds in src.get('showIfAdd', {}).items():
        if fid not in FI:
            fail('showIfAdd: alan yok ' + fid)
        snapF(fid)
        FI[fid]['showIf'] = [c for c in (FI[fid].get('showIf') or []) if c['field'] not in {x['field'] for x in conds}] + copy.deepcopy(conds)
    for fid, vals in src.get('fieldSet', {}).items():
        if fid not in FI:
            fail('fieldSet: alan yok ' + fid)
        snapF(fid)
        FI[fid].update(copy.deepcopy(vals))
        for o in FI[fid].get('options') or []:
            for k in ('value', 'label', 'explanation', 'scenario', 'example'):
                if not o.get(k):
                    fail('fieldSet %s seçenek %s eksik' % (fid, k))
        if PH.get(FI[fid]['type']) and PH[FI[fid]['type']] not in FI[fid].get('rule', ''):
            fail('fieldSet %s rule yer tutucusu' % fid)
    for fid, keys in src.get('fieldDrop', {}).items():
        snapF(fid)
        for k in keys:
            FI[fid].pop(k, None)
    # 6) alan sırası: bu menünün bölümlerinin alanları blok olarak, afterSub'ın son alanından sonra
    lnSec = set(src['order'])
    blkF = []
    for sid in src['order']:
        old = [f for f in F if f['section'] == sid and f['id'] not in newF]
        if sid in src.get('moves', {}):
            old = [f for f in F if f['section'] == sid and f['id'] not in newF and f['id'] not in src['moves'][sid]] + [FI[x] for x in src['moves'][sid]]
        part = old + [newF[f['id']] for f in src['fields'].get(sid, [])]
        want = src.get('sectionFieldOrder', {}).get(sid)
        if want:
            if sorted(want) != sorted(f['id'] for f in part):
                fail('sectionFieldOrder %s alan kümesi tutmuyor' % sid)
            part = sorted(part, key=lambda f: want.index(f['id']))
        blkF += part
    for f in blkF:
        if f in F:
            F.remove(f)
    rivS = {s['id'] for s in S if s.get('sub') == src['afterSub']}
    lastF = max(k for k, f in enumerate(F) if f['section'] in rivS)
    for n, f in enumerate(blkF):
        F.insert(lastF + 1 + n, f)
    for fid in newF:
        FI[fid] = newF[fid]
        ADD_F.add(fid)
        kit['added']['fields'].append(fid)
    # 7) metin
    TR = src.get('textReplace', [])

    def rep(o):
        if isinstance(o, str):
            for a, b in TR:
                o = o.replace(a, b)
            return o
        if isinstance(o, list):
            return [rep(x) for x in o]
        if isinstance(o, dict):
            return {k: rep(v) for k, v in o.items()}
        return o
    nrep = 0
    for f in F:
        r = rep(f)
        if r != f:
            snapF(f['id'])
            f.clear(); f.update(r); nrep += 1
    for s in S:
        r = rep(s)
        if r != s:
            snapS(s['id'])
            s.clear(); s.update(r); nrep += 1
    for gid in list(G):
        r = rep(G[gid])
        if r != G[gid]:
            snapG(gid)
            G[gid] = r; nrep += 1
    # 8) denetimler
    for k, s in enumerate(S):
        s['code'] = '%02d' % k
    ids = {f['id'] for f in F}
    for s in S:
        if s.get('sub') == sub and not any(f['section'] == s['id'] for f in F):
            fail('boş bölüm: ' + s['id'])
    for f in F:
        if f['section'] not in SI:
            fail('alanın bölümü yok: ' + f['id'])
        for c in (f.get('showIf') or []):
            if c['field'] not in ids:
                fail('showIf alanı yok: %s → %s' % (f['id'], c['field']))
            g = FI[c['field']]
            vals = [True, False] if g['type'] == 'boolean' else [o['value'] for o in g.get('options') or []]
            if any(v not in vals for v in c['in']):
                fail('showIf değeri yok %s' % f['id'])
        for rc in (f.get('recommend') or []) if isinstance(f.get('recommend'), list) else ([f['recommend']] if f.get('recommend') else []):
            if rc['field'] not in ids:
                fail('recommend alanı yok: %s → %s' % (f['id'], rc['field']))
            mine = [o['value'] for o in f.get('options') or []]
            for v in rc['map'].values():
                if any(x not in mine for x in v):
                    fail('recommend değeri yok: ' + f['id'])
        d = f.get('derive')
        if d and f['id'].startswith('rp_'):
            if d.get('from') not in ids:
                fail('derive alanı yok: %s → %s' % (f['id'], d.get('from')))
            g = FI[d['from']]
            dsrc = [o['value'] for o in g.get('options') or []]
            mine = [True, False] if f['type'] == 'boolean' else [o['value'] for o in f.get('options') or []]
            if any(k not in dsrc for k in d.get('map', {})) or any(v not in mine for v in d.get('map', {}).values()):
                fail('derive değeri yok: ' + f['id'])
    for s in S:
        if s.get('sub') == sub:
            for r in s.get('refs') or []:
                if r not in ids or SI.get(FI[r]['section'], {}).get('area') != 'common':
                    fail('refs Ortak Bilgiler alanı değil: %s → %s' % (s['id'], r))
    # grup ardışık mı
    seen, prev = set(), None
    for s in S:
        key = (s.get('area'), s.get('group'))
        if key != prev and key in seen:
            fail('grup bölünmüş %s (bölüm %s)' % (key, s['id']))
        seen.add(key); prev = key
    out = json.dumps(D, ensure_ascii=False)
    if '</script' in out.lower() or '<!--' in out:
        fail('DATA içinde </script ya da <!--')
    D['reportKit'] = kit
    print('uygulandı: %d bölüm (%d yeni), %d yeni alan, %d alan taşındı, %d nesnede metin düzeltmesi'
          % (len(src['order']), len(src['sectionAdd']), len(newF), sum(len(v) for v in src.get('moves', {}).values()), nrep))
else:
    print('geri alındı')
h = h[:i] + json.dumps(D, ensure_ascii=False) + h[end:]
open(hp, 'w', encoding='utf-8').write(h)
