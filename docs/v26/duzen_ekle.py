# -*- coding: utf-8 -*-
"""Düzen katmanı (2026-12-03) — yanlış yerdeki kararların taşınması, bölünmüş bölümlerin birleştirilmesi ve tekrarlayan
kararlar arasındaki bağlantı / çelişki uyarıları.

Kullanım: python3 -I docs/v26/duzen_ekle.py <html> [--undo]
1) DATA'ya docs/v26/duzen.json'u uygular: sectionMove (bölümü başka bölümün arkasına taşır), sectionAdd (yeni bölüm + rehber),
   sectionSet (ad, en, açıklama, grup), fieldMove (karar başka bölüme; after null = bölümün başı), guideMove (rehber kaynaklarını /
   dikkat maddelerini başka bölüme taşır), sectionMerge (boşalmış bölümün rehberi ve refs'i hedefe eklenir, bölüm silinir),
   refsAdd (Ortak Bilgiler bağlantıları), fieldSet (karar etiketi / en), textReplace / guideReplace (taşınan ya da yeniden adlandırılan bölümün eski adı geçen
   metinler). Bölüm kodları sıradan yeniden üretilir.
   Her işlemin geri alma kaydı DATA.layoutKit.log'dadır; betik her çalıştırmada önce geri alır, --undo yalnız geri alır
   (DATA birebir eski hâline döner, kodlar yeniden üretilir).
2) <script id="v26-overlap"> ← docs/v26/v26-overlap.js (v26-mobile betiğinden önce; varsa yerinde yenilenir; --undo kaldırır).
SIRA: bütün veri betiklerinden (tutarlilik_ekle.py dahil) SONRA, en son çalışır. Bir veri betiğini yeniden çalıştırmadan önce
bu betiği --undo ile çalıştırın (silinen bölümlere alan ekleyen betikler — ör. v3_ekle.py — aksi hâlde durur), sonra yeniden uygulayın."""
import copy, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
hp = sys.argv[1]
UNDO = '--undo' in sys.argv[2:]
h = open(hp, encoding='utf-8').read()
src = json.load(open(os.path.join(HERE, 'duzen.json'), encoding='utf-8'))
JS = open(os.path.join(HERE, 'v26-overlap.js'), encoding='utf-8').read().strip()
if '</script' in JS.lower() or '<!--' in JS:
    sys.exit('HATA: v26-overlap.js içinde </script ya da <!-- var')

MARK = 'const DATA='
if h.count(MARK) != 1:
    sys.exit('HATA: DATA satırı bulunamadı')
i = h.index(MARK) + len(MARK)
D, end = json.JSONDecoder().raw_decode(h, i)
S, F, G = D['sections'], D['fields'], D['sectionGuides']
MISSING = '__yok__'


def sidx(sid):
    for k, s in enumerate(S):
        if s['id'] == sid:
            return k
    return -1


def fidx(fid):
    for k, f in enumerate(F):
        if f['id'] == fid:
            return k
    return -1


def renumber():
    for k, s in enumerate(S):
        s['code'] = '%02d' % k


# ---------- geri alma ----------
def undo(kit):
    for e in reversed(kit.get('log', [])):
        op = e['op']
        if op == 'secMove':
            k = sidx(e['id'])
            s = S.pop(k)
            S.insert(sidx(e['prev']) + 1 if e['prev'] else 0, s)
        elif op == 'secAdd':
            k = sidx(e['id'])
            if k >= 0:
                S.pop(k)
            G.pop(e['id'], None)
        elif op == 'secSet':
            s = S[sidx(e['id'])]
            for key, v in e['orig'].items():
                if v == MISSING:
                    s.pop(key, None)
                else:
                    s[key] = copy.deepcopy(v)
        elif op == 'fldMove':
            k = fidx(e['id'])
            f = F.pop(k)
            f['section'] = e['section']
            F.insert(fidx(e['prev']) + 1 if e['prev'] else 0, f)
        elif op == 'guide':
            if e['orig'] is None:
                G.pop(e['id'], None)
            else:
                G[e['id']] = copy.deepcopy(e['orig'])
        elif op == 'fldSet':
            f = F[fidx(e['id'])]
            for key, v in e['orig'].items():
                f[key] = copy.deepcopy(v)
        elif op == 'secDel':
            S.insert(sidx(e['prev']) + 1 if e['prev'] else 0, copy.deepcopy(e['obj']))
            if e['guide'] is not None:
                G[e['id']] = copy.deepcopy(e['guide'])
        else:
            sys.exit('HATA: bilinmeyen geri alma işlemi ' + op)
    order = kit.get('gorder') or []
    if order:  # rehberlerin anahtar sırası birebir eski hâline
        old = dict(G)
        G.clear()
        for k in order:
            if k in old:
                G[k] = old.pop(k)
        G.update(old)
    kit['log'] = []


kit = D.get('layoutKit')
if kit:
    undo(kit)
    renumber()
if UNDO:
    D.pop('layoutKit', None)
else:
    kit = D['layoutKit'] = {'version': src['version'], 'gorder': list(G.keys()), 'log': []}
    LOG = kit['log']
    sec_done, guide_done = {}, set()

    def need_s(sid):
        k = sidx(sid)
        if k < 0:
            sys.exit('HATA: bölüm yok ' + sid)
        return S[k]

    def need_f(fid):
        k = fidx(fid)
        if k < 0:
            sys.exit('HATA: alan yok ' + fid)
        return F[k]

    def sec_set(sid, key, val):
        s = need_s(sid)
        done = sec_done.setdefault(sid, set())
        if key not in done:
            done.add(key)
            LOG.append({'op': 'secSet', 'id': sid, 'orig': {key: copy.deepcopy(s[key]) if key in s else MISSING}})
        s[key] = copy.deepcopy(val)

    def guide_snap(sid):
        if sid not in guide_done:
            guide_done.add(sid)
            LOG.append({'op': 'guide', 'id': sid, 'orig': copy.deepcopy(G.get(sid))})

    # 1. sectionMove
    for m in src.get('sectionMove', []):
        need_s(m['id']); need_s(m['after'])
        k = sidx(m['id'])
        LOG.append({'op': 'secMove', 'id': m['id'], 'prev': S[k - 1]['id'] if k else None})
        s = S.pop(k)
        S.insert(sidx(m['after']) + 1, s)

    # 2. sectionAdd
    for a in src.get('sectionAdd', []):
        o = a['obj']
        if sidx(o['id']) >= 0 or o['id'] in G:
            sys.exit('HATA: bölüm zaten var ' + o['id'])
        need_s(a['after'])
        S.insert(sidx(a['after']) + 1, copy.deepcopy(o))
        G[o['id']] = copy.deepcopy(a['guide'])
        LOG.append({'op': 'secAdd', 'id': o['id']})

    # 3. sectionSet
    for sid, kv in src.get('sectionSet', {}).items():
        for key, v in kv.items():
            if need_s(sid).get(key) != v:
                sec_set(sid, key, v)

    # 4. fieldMove
    for m in src.get('fieldMove', []):
        f = need_f(m['id'])
        need_s(m['section'])
        k = fidx(m['id'])
        LOG.append({'op': 'fldMove', 'id': m['id'], 'section': f['section'], 'prev': F[k - 1]['id'] if k else None})
        F.pop(k)
        f['section'] = m['section']
        if m['after']:
            af = need_f(m['after'])
            if af['section'] != m['section']:
                sys.exit('HATA: after alanı hedef bölümde değil %s → %s' % (m['id'], m['after']))
            F.insert(fidx(m['after']) + 1, f)
        else:
            # bölümün ilk alanından önce; bölüm boşsa sıradaki bölümün ilk alanından önce, o da yoksa sona
            order = [s['id'] for s in S]
            pos = order.index(m['section'])
            ins = None
            for sid in order[pos:]:
                ks = [n for n, x in enumerate(F) if x['section'] == sid]
                if ks:
                    ins = ks[0]
                    break
            F.insert(len(F) if ins is None else ins, f)

    # 5. guideMove
    for gm in src.get('guideMove', []):
        a, b = gm['from'], gm['to']
        if a not in G or b not in G:
            sys.exit('HATA: rehber yok %s / %s' % (a, b))
        guide_snap(a); guide_snap(b)
        for u in gm.get('urls', []):
            hit = [r for r in G[a].get('resources', []) if r.get('url') == u]
            if not hit:
                sys.exit('HATA: kaynak bulunamadı ' + u)
            G[a]['resources'] = [r for r in G[a]['resources'] if r.get('url') != u]
            G[b].setdefault('resources', []).append(hit[0])
        for p in gm.get('pitfalls', []):
            hit = [x for x in G[a].get('pitfalls', []) if x.startswith(p)]
            if len(hit) != 1:
                sys.exit('HATA: dikkat maddesi tek değil ' + p)
            G[a]['pitfalls'].remove(hit[0])
            G[b].setdefault('pitfalls', []).append(hit[0])

    # 6. sectionMerge
    for mg in src.get('sectionMerge', []):
        a, b = mg['from'], mg['into']
        sa, sb = need_s(a), need_s(b)
        if any(f['section'] == a for f in F):
            sys.exit('HATA: birleştirilecek bölümde alan kaldı ' + a)
        ga = G.get(a)
        if ga:
            guide_snap(b)
            gb = G.setdefault(b, {'purpose': '', 'criteria': [], 'pitfalls': [], 'resources': []})
            if ga.get('purpose') and ga['purpose'] not in gb.get('purpose', ''):
                gb['purpose'] = (gb.get('purpose', '').rstrip() + ' ' + ga['purpose']).strip()
            for key in ('criteria', 'pitfalls'):
                for x in ga.get(key, []):
                    if x not in gb.setdefault(key, []):
                        gb[key].append(x)
            urls = {r.get('url') for r in gb.setdefault('resources', [])}
            for r in ga.get('resources', []):
                if r.get('url') not in urls:
                    gb['resources'].append(r)
                    urls.add(r.get('url'))
        if sa.get('refs'):
            nr = list(sb.get('refs') or [])
            for x in sa['refs']:
                if x not in nr:
                    nr.append(x)
            if nr != (sb.get('refs') or []):
                sec_set(b, 'refs', nr)
        k = sidx(a)
        LOG.append({'op': 'secDel', 'id': a, 'obj': copy.deepcopy(sa), 'guide': copy.deepcopy(ga), 'prev': S[k - 1]['id'] if k else None})
        S.pop(k)
        G.pop(a, None)

    # 7. refsAdd (yalnız Ortak Bilgiler alanları)
    for sid, ids in src.get('refsAdd', {}).items():
        s = need_s(sid)
        nr = list(s.get('refs') or [])
        for fid in ids:
            if need_s(need_f(fid)['section']).get('area') != 'common':
                sys.exit('HATA: refsAdd ortak alan değil ' + fid)
            if fid not in nr:
                nr.append(fid)
        if nr != (s.get('refs') or []):
            sec_set(sid, 'refs', nr)

    # 7b. fieldSet (etiket, en — aynı adı taşıyan kararlar ayrışsın diye)
    for fid, kv in src.get('fieldSet', {}).items():
        f = need_f(fid)
        orig = {k: copy.deepcopy(f[k]) for k, v in kv.items() if k in f and f[k] != v}
        if any(k not in f for k in kv):
            sys.exit('HATA: fieldSet yalnız var olan anahtarı değiştirir ' + fid)
        if orig:
            LOG.append({'op': 'fldSet', 'id': fid, 'orig': orig})
            for k in orig:
                f[k] = copy.deepcopy(kv[k])

    # 8. textReplace (alanın metinlerinde) ve guideReplace (bölüm rehberinde) — taşınan / yeniden adlandırılan bölüm adları
    def repl(o, x, y):
        if isinstance(o, str):
            return o.replace(x, y)
        if isinstance(o, list):
            return [repl(v, x, y) for v in o]
        if isinstance(o, dict):
            return {k: repl(v, x, y) for k, v in o.items()}
        return o

    for r in src.get('textReplace', []):
        f = need_f(r['field'])
        g = repl(f, r['old'], r['new'])
        if g == f:
            sys.exit('HATA: metin bulunamadı %s: %s' % (r['field'], r['old']))
        LOG.append({'op': 'fldSet', 'id': f['id'], 'orig': {k: copy.deepcopy(f[k]) for k in f if g[k] != f[k]}})
        for k in f:
            f[k] = g[k]
    for r in src.get('guideReplace', []):
        if r['section'] not in G:
            sys.exit('HATA: rehber yok ' + r['section'])
        g = repl(G[r['section']], r['old'], r['new'])
        if g == G[r['section']]:
            sys.exit('HATA: rehberde metin bulunamadı %s: %s' % (r['section'], r['old']))
        guide_snap(r['section'])
        G[r['section']] = g

    renumber()

    # ---------- denetimler ----------
    SIDS = {s['id'] for s in S}
    FIDS = {f['id'] for f in F}
    for f in F:
        if f['section'] not in SIDS:
            sys.exit('HATA: alanın bölümü yok %s → %s' % (f['id'], f['section']))
        for c in (f.get('showIf') or []) + [c for g in (f.get('showIfAny') or []) for c in g]:
            if c['field'] not in FIDS:
                sys.exit('HATA: showIf alanı yok %s → %s' % (f['id'], c['field']))
    EMPTY_OK = {'ip_calendar', 'mk_planfile', 'au_findings'}  # au_findings: SEO Denetimi › Denetim Bulguları, bilerek kararsız (2026-12-03)
    for s in S:
        if s['id'] not in EMPTY_OK and not any(f['section'] == s['id'] for f in F):
            sys.exit('HATA: bölüm boş kaldı ' + s['id'])
        for r in s.get('refs') or []:
            if r not in FIDS:
                sys.exit('HATA: refs alanı yok %s → %s' % (s['id'], r))

    def area(s):
        if s.get('area') == 'common':
            return 'common'
        return s.get('sub') or s.get('area') or 'project'

    seen, last = set(), None
    for s in S:
        key = (area(s), s.get('group'))
        if key != last:
            if key in seen:
                sys.exit('HATA: grup bölünmüş %s (bölüm %s)' % (key, s['id']))
            seen.add(key)
            last = key

out = json.dumps(D, ensure_ascii=False)
for bad in ('</script', '<!--'):
    if bad in out:
        sys.exit('HATA: DATA içinde yasak dizi ' + bad)
h = h[:i] + out + h[end:]

# ---------- JS bloğu ----------
mm = re.search(r'<script id="v26-overlap">.*?</script>\n', h, flags=re.S)
if UNDO:
    if mm:
        h = h[:mm.start()] + h[mm.end():]
else:
    if h.count('<script id="v26-mobile">') != 1:
        sys.exit('HATA: v26-mobile betiği tek olmalı')
    js = '<script id="v26-overlap">\n' + JS + '\n</script>\n'
    h = h[:mm.start()] + js + h[mm.end():] if mm else h.replace('<script id="v26-mobile">', js + '<script id="v26-mobile">')
open(hp, 'w', encoding='utf-8').write(h)
print('tamam%s · md5 %s · boyut %d' % (' (geri alındı)' if UNDO else '', hashlib.md5(h.encode('utf-8')).hexdigest(), len(h.encode('utf-8'))))
