#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Yapısal Veri (Schema) bölümü geliştirmesini uygular (2026-11-29).

Kullanım (proje kökünden): python3 -I docs/schema/schema_ekle.py web-proje-gelistirme.html docs/schema/schema.json
Geri almak:                python3 -I docs/schema/schema_ekle.py web-proje-gelistirme.html --undo

Ne yapar:
- schema_types: var olan seçeneklere (değer ve etiket aynı) ruleDetail / açıklama ekler, yeni türleri kaynak sırasıyla
  ekler, alan açıklamasını, kuralını ve öneri kaynaklarını (recommend) yazar.
- schema_listing ve schema_ops alanlarını schema bölümüne ekler.
- schema bölüm rehberine ölçüt, dikkat ve kaynak ekler.
- DATA.optGroups[schema_types] seçenek grup süzgeçlerini yazar.
- <script id="v26-schema"> (docs/v26/v26-schema.js) bloğunu v26-mobile betiğinden önce ekler ya da yerinde yeniler.
- V26 betiğindeki `const OPT_GROUPS=…` satırına `window.OPT_GROUPS` kancası ekler (yalnız eksikse; geri almada kalır, zararsızdır).
Geri alma kaydı DATA.schemaKit.orig: dokunulan alanların, rehberin ve optGroups'un özgün hâli; her çalıştırmada önce geri
alır, sonra uygular (tekrar çalıştırılabilir; boş kaynakla çalıştırılırsa DATA özgün hâline döner).
Denetimler: showIf / recommend kaynak alanları ve değerleri, hedef değerler, grup değerleri, sorumlu ajanlar
(docs/ajan-kaydi/AGENT_REGISTRY.json), her seçenekte explanation / scenario / example, yasak diziler.
Sıra: v3_ekle.py → seo_araclari_ekle.py → schema_ekle.py → yapilacaklar_ekle.py → tutarlilik_ekle.py (en son).
"""
import copy
import json
import re
import sys

ROOT = __file__.rsplit('/docs/', 1)[0]


def die(m):
    sys.exit('HATA: ' + m)


def main():
    if len(sys.argv) != 3:
        sys.exit('kullanım: schema_ekle.py <html> <json | --undo>')
    hp, jp = sys.argv[1:]
    undo = jp == '--undo'
    s = open(hp, encoding='utf-8').read()
    src = None if undo else json.load(open(jp, encoding='utf-8'))
    k = 'const DATA='
    i = s.index(k) + len(k)
    D, e = json.JSONDecoder().raw_decode(s, i)
    try:
        reg = json.load(open(ROOT + '/docs/ajan-kaydi/AGENT_REGISTRY.json', encoding='utf-8'))
        POZ = {p for d in reg['definitions'] for p in d['implementations']}
    except Exception:
        die('docs/ajan-kaydi/AGENT_REGISTRY.json okunamadı')

    # ---------------------------------------------------------------- geri al
    kit = D.pop('schemaKit', None)
    if kit:
        o = kit['orig']
        D['fields'] = [f for f in D['fields'] if f['id'] not in o['added']]
        for fid, f0 in o['fields'].items():
            j = [x['id'] for x in D['fields']].index(fid)
            D['fields'][j] = f0
        D['sectionGuides']['schema'] = o['guide']
        if o['optGroups'] is None:
            D.pop('optGroups', None)
        else:
            D['optGroups'] = o['optGroups']

    if undo:
        if not kit:
            die('geri alınacak schemaKit yok')
        s = s[:i] + json.dumps(D, ensure_ascii=False) + s[e:]
        s = re.sub(r'<script id="v26-schema">.*?</script>\n', '', s, flags=re.S)
        open(hp, 'w', encoding='utf-8').write(s)
        print('geri alındı')
        return

    F = {f['id']: f for f in D['fields']}
    if 'schema_types' not in F or 'schema' not in D['sectionGuides']:
        die('schema_types alanı ya da schema rehberi yok')
    orig = {'fields': {'schema_types': copy.deepcopy(F['schema_types'])}, 'added': [],
            'guide': copy.deepcopy(D['sectionGuides']['schema']),
            'optGroups': copy.deepcopy(D['optGroups']) if 'optGroups' in D else None}

    def need_meta(where, x):
        for key in ('explanation', 'scenario', 'example'):
            if not str(x.get(key) or '').strip():
                die('%s: %s boş' % (where, key))

    # ---------------------------------------------------------------- schema_types
    st = F['schema_types']
    cur = {o['value']: o for o in st['options']}
    new_opts, seen = [], set()
    for t in src['types']:
        v = t['value']
        if v in seen:
            die('tekrar eden tür: ' + v)
        seen.add(v)
        if v in cur:
            o = dict(cur[v])
            for key, val in t.items():
                if key in ('value', 'label'):
                    if key == 'label' and val != o['label']:
                        die('var olan seçeneğin etiketi değişemez: ' + v)
                    continue
                o[key] = val
        else:
            o = dict(t)
        need_meta('schema_types/' + v, o)
        new_opts.append(o)
    rest = [o for o in st['options'] if o['value'] not in seen]
    if rest:
        die('kaynakta olmayan var olan tür(ler): ' + ', '.join(o['value'] for o in rest))
    old_order = [o['value'] for o in st['options']]
    if [v for v in [o['value'] for o in new_opts] if v in old_order] != old_order:
        die('var olan türlerin göreli sırası değişti')
    st['options'] = new_opts
    for key, val in src['typesField'].items():
        st[key] = val
    need_meta('schema_types', st)

    # ---------------------------------------------------------------- yeni alanlar
    for nf in src['fields']:
        if nf['id'] in F:
            die('alan zaten var: ' + nf['id'])
        f = {k2: v2 for k2, v2 in nf.items() if k2 != 'after'}
        need_meta(nf['id'], f)
        if '{labels}' not in f['rule']:
            die(nf['id'] + ': kuralda {labels} yok')
        for o in f['options']:
            need_meta(nf['id'] + '/' + o['value'], o)
            if not o.get('ruleDetail'):
                die(nf['id'] + '/' + o['value'] + ': ruleDetail yok')
        ids = [x['id'] for x in D['fields']]
        if nf['after'] not in F or F[nf['after']]['section'] != f['section']:
            die(nf['id'] + ': after yok ya da başka bölümde: ' + nf['after'])
        D['fields'].insert(ids.index(nf['after']) + 1, f)
        F = {x['id']: x for x in D['fields']}
        orig['added'].append(nf['id'])

    # ---------------------------------------------------------------- denetimler (alanlar)
    def vals(fid):
        f = F[fid]
        if f['type'] == 'boolean':
            return {'true', 'false'}
        return {o['value'] for o in f.get('options', [])}

    for fid in ['schema_types'] + [x['id'] for x in src['fields']]:
        f = F[fid]
        for a in f.get('agents', []):
            if a not in POZ:
                die(fid + ': ajan yok ' + a)
        for c in f.get('showIf', []):
            if c['field'] not in F:
                die(fid + ': showIf alanı yok ' + c['field'])
            bad = [x for x in c['in'] if x not in vals(c['field'])]
            if bad:
                die('%s: showIf değeri yok %s %s' % (fid, c['field'], bad))
        tv = vals(fid)
        rec = f.get('recommend')
        for r in (rec if isinstance(rec, list) else [rec] if rec else []):
            if r['field'] not in F:
                die(fid + ': recommend kaynağı yok ' + r['field'])
            sv = vals(r['field'])
            for key, L in r['map'].items():
                if key not in sv:
                    die('%s: recommend kaynak değeri yok %s=%s' % (fid, r['field'], key))
                bad = [x for x in L if x not in tv]
                if bad:
                    die('%s: recommend hedef değeri yok %s' % (fid, bad))

    # ---------------------------------------------------------------- grup süzgeçleri
    og = D.setdefault('optGroups', {})
    for fid, G in src['groups'].items():
        tv = vals(fid)
        for gk, (name, L) in G.items():
            if gk == 'rec':
                die('rec anahtarı arayüze ayrılmıştır')
            bad = [x for x in L if x not in tv]
            if bad:
                die('grup değeri yok %s/%s %s' % (fid, gk, bad))
        og[fid] = G

    # ---------------------------------------------------------------- rehber
    g = D['sectionGuides']['schema']
    g['criteria'] = g['criteria'] + [x for x in src['guide']['criteriaAdd'] if x not in g['criteria']]
    g['pitfalls'] = g['pitfalls'] + [x for x in src['guide']['pitfallsAdd'] if x not in g['pitfalls']]
    urls = {r['url'] for r in g['resources']}
    for r in src['guide']['resourcesAdd']:
        if r['url'] in urls:
            die('rehberde zaten var: ' + r['url'])
        g['resources'].append(r)

    D['schemaKit'] = {'version': src['version'], 'orig': orig}

    # ---------------------------------------------------------------- yaz
    out = json.dumps(D, ensure_ascii=False)
    for bad in ('</script', '<!--'):
        if bad in out.lower():
            die('DATA içinde yasak dizi: ' + bad)
    s = s[:i] + out + s[e:]

    hook_a = 'const OPT_GROUPS={project_type:PT_GROUPS};'
    hook_b = 'const OPT_GROUPS=window.OPT_GROUPS={project_type:PT_GROUPS};'
    if hook_b not in s:
        if s.count(hook_a) != 1:
            die('V26 OPT_GROUPS satırı bulunamadı')
        s = s.replace(hook_a, hook_b)
    js = open(ROOT + '/docs/v26/v26-schema.js', encoding='utf-8').read().strip()
    if '</script' in js.lower() or '<!--' in js:
        die('betikte yasak dizi')
    block = '<script id="v26-schema">\n' + js + '\n</script>\n'
    m = re.search(r'<script id="v26-schema">.*?</script>\n', s, flags=re.S)
    if m:
        s = s[:m.start()] + block + s[m.end():]
    else:
        anchor = '<script id="v26-mobile">'
        if s.count(anchor) != 1 or s.index('<script id="v26-ux-refresh-js">') > s.index(anchor):
            die('v26-mobile / v26-ux-refresh-js betiği beklenen yerde değil')
        s = s.replace(anchor, block + anchor)
    open(hp, 'w', encoding='utf-8').write(s)
    print('tamam: %d tür (%d yeni), %d yeni alan, %d rehber kaynağı · boyut %d' % (
        len(st['options']), len(st['options']) - len(old_order), len(src['fields']),
        len(src['guide']['resourcesAdd']), len(s.encode('utf-8'))))


if __name__ == '__main__':
    main()
