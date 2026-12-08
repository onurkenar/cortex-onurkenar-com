# -*- coding: utf-8 -*-
"""10. Rakipler menüsü — veri katmanı (2026-12-08, kullanıcı isteği: "Rakipler ile ilgili maddeleri tek bir ana başlık altında topla";
kararlar: yeni ana menü "Rakipler"; 8. İçerik Planlama'daki rakip kayıtları ve SEO Denetimi'ndeki rakip kontrolü de taşınır).

Kullanım: python3 -I docs/rakipler/rakipler_ekle.py <html> [--undo]

docs/rakipler/rakipler.json'u DATA'ya uygular:
- sectionSet / sectionAdd: Rakip Listesi (oc_rivals, Ortak Bilgiler'den), Rakip Analizi (mk_comp, Pazarlama'dan), yeni
  "Rakip Reklam ve Sosyal Medya Takibi" (rv_ads) ve "SEO'da Rakip Karşılaştırması" (rv_seo), Rakip Aksiyonları & Adaylar
  (ip_rivals, İçerik Planlama'dan) area "marketing", sub "rivals", group "Rakipler" olur; sıra `order`, Kreatif Tasarım'ın son
  bölümünden sonra (Ortak Bilgiler'den önce). Bölüm kodları sıradan yeniden üretilir.
- fieldSet: Google / Meta rakip takibi kararlarının etiketleri (aynı bölümde ayırt edilsin diye; kurallar etiketi kullanmaz).
- fieldMove: Google / Meta rakip reklam takibi ve sıklıkları, Rakip Meta Reklam Kaydı (ip_meta_rival), LinkedIn rakip takibi → rv_ads;
  Rakip Analizi (Araçla) (mk_st_comp) → rv_seo. Kimlikler aynı.
- fieldSplit: SEO Denetimi › au_off_checks'in rakip seçenekleri (competitors, gap, serp) yeni karar au_rival_checks'e (rv_seo)
  geçer; öneri haritaları iki karara bölünür. Eski kayıtları arayüz (docs/v26/v26-rivalmenu-core.js, rvaMig) bir kez taşır.
- guideMove: au_offpage rehberinin rakip maddeleri rv_seo rehberine.
- textReplace: alanlarda, bölümlerde ve rehberlerde eski menü yolları ("Ortak Bilgiler › Rakipler", "Pazarlama › Rakip Analizi" …).
Her değişen nesnenin özgün kopyası DATA.rivalsKit'te saklanır; betik her çalıştırmada önce geri alır, --undo yalnız geri alır
(DATA birebir eski hâline döner). Arayüz: docs/rakipler/arayuz_ekle.py (veriye dokunmaz).
SIRA: en son veri betiği — docs/v26/duzen_ekle.py'den SONRA. Bir veri betiğini (ya da duzen_ekle.py'yi) yeniden çalıştırmadan önce
bu betiği --undo ile çalıştırın, sonra zinciri, en sonda bu betiği yeniden uygulayın."""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) < 2:
    sys.exit('kullanım: rakipler_ekle.py <html> [--undo]')
hp = sys.argv[1]
UNDO = '--undo' in sys.argv[2:]
h = open(hp, encoding='utf-8').read()
src = json.load(open(os.path.join(HERE, 'rakipler.json'), encoding='utf-8'))

MARK = 'const DATA='
if h.count(MARK) != 1:
    sys.exit('HATA: DATA satırı bulunamadı')
i = h.index(MARK) + len(MARK)
D, end = json.JSONDecoder().raw_decode(h, i)
S, F, G = D['sections'], D['fields'], D['sectionGuides']
NONE = '__yok__'


def fail(m):
    sys.exit('HATA: ' + m)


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


# ---------- geri alma ----------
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
    codes = kit['orig']['codes']
    for s in S:
        s['code'] = codes[s['id']]


if 'rivalsKit' in D:
    undo(D.pop('rivalsKit'))

if not UNDO:
    kit = {'version': src['version'], 'orig': {'sectionOrder': [s['id'] for s in S], 'fieldOrder': [f['id'] for f in F],
                                                'codes': {s['id']: s['code'] for s in S}, 'sections': {}, 'fields': {}, 'guides': {}},
           'added': {'sections': [], 'fields': [], 'guides': []}}
    ADDED_F, ADDED_S = set(), set()
    FI = {f['id']: f for f in F}
    SI = {s['id']: s for s in S}

    def snapS(sid):
        if sid not in ADDED_S and sid not in kit['orig']['sections']:
            kit['orig']['sections'][sid] = copy.deepcopy(SI[sid])

    def snapF(fid):
        if fid not in ADDED_F and fid not in kit['orig']['fields']:
            kit['orig']['fields'][fid] = copy.deepcopy(FI[fid])

    def snapG(gid):
        if gid in kit['added']['guides']:
            return
        if gid not in kit['orig']['guides']:
            kit['orig']['guides'][gid] = copy.deepcopy(G[gid]) if gid in G else NONE

    grp, area, sub = src['group'], src['area'], src['sub']
    if any(s.get('sub') == sub for s in S):
        fail('veride zaten sub "%s" bölümü var' % sub)
    for sid in src['order']:
        if sid not in SI and sid not in [a['id'] for a in src['sectionAdd']]:
            fail('bölüm yok: ' + sid)

    # 1) var olan bölümleri alana al, ad / açıklama
    for sid in src['order']:
        if sid in SI:
            snapS(sid)
            SI[sid].update({'area': area, 'sub': sub, 'group': grp})
    for sid, vals in src['sectionSet'].items():
        if sid not in SI:
            fail('sectionSet: bölüm yok ' + sid)
        snapS(sid)
        SI[sid].update(vals)

    # 1b) aynı bölümde ayırt edilsin diye etiketler (kurallar etiketi kullanmaz)
    for fid, vals in src.get('fieldSet', {}).items():
        if fid not in FI:
            fail('fieldSet: alan yok ' + fid)
        snapF(fid)
        FI[fid].update(vals)

    # 2) yeni bölümler + rehber
    for a in src['sectionAdd']:
        if a['id'] in SI or a['id'] in G:
            fail('eklenecek bölüm zaten var: ' + a['id'])
        obj = {'id': a['id'], 'code': '', 'name': a['name'], 'desc': a['desc'], 'en': a['en'], 'icon': a['icon'],
               'group': grp, 'area': area, 'sub': sub, 'refs': list(a.get('refs', []))}
        for r in obj['refs']:
            if r not in FI:
                fail('refs alanı yok: ' + r)
        S.append(obj)
        SI[a['id']] = obj
        ADDED_S.add(a['id'])
        kit['added']['sections'].append(a['id'])
        G[a['id']] = copy.deepcopy(a['guide'])
        kit['added']['guides'].append(a['id'])

    # 3) bölüm sırası: Kreatif Tasarım'ın son bölümünden sonra
    blk = [SI[x] for x in src['order']]
    for s in blk:
        S.remove(s)
    last = max(k for k, s in enumerate(S) if s.get('sub') == 'creative')
    for n, s in enumerate(blk):
        S.insert(last + 1 + n, s)

    # 4) alan taşıma + bölme
    sp = src['fieldSplit']
    fo = FI[sp['from']]
    snapF(fo['id'])
    vals = sp['values']
    have = [o['value'] for o in fo['options']]
    for v in vals:
        if v not in have:
            fail('bölünecek seçenek yok: %s.%s' % (fo['id'], v))
    nf = dict(sp['field'])
    nid = nf['id']
    if nid in FI:
        fail('yeni alan zaten var: ' + nid)
    nf['section'] = sp['into']
    nf['options'] = [copy.deepcopy(o) for o in fo['options'] if o['value'] in vals]

    def splitRec(rec, keep):
        L = rec if isinstance(rec, list) else [rec]
        out = []
        for r in L:
            m = {k: [x for x in v if x in keep] for k, v in r['map'].items()}
            m = {k: v for k, v in m.items() if v}
            if m:
                out.append({**r, 'map': m})
        return out
    if 'recommend' in fo:
        rn = splitRec(fo['recommend'], vals)
        if rn:
            nf['recommend'] = rn
        ro = splitRec(fo['recommend'], [x for x in have if x not in vals])
        if ro:
            fo['recommend'] = ro
        else:
            fo.pop('recommend')
    fo['options'] = [o for o in fo['options'] if o['value'] not in vals]
    fo.update(sp['fromSet'])
    for a in nf['agents']:
        if not a.startswith('poz:'):
            fail('ajan kimliği: ' + a)
    # taşınacak alanlar bir blok olarak Rakip Analizi'nin son alanından sonra
    moves = [m['id'] for m in src['fieldMove']]
    for fid in moves:
        if fid not in FI:
            fail('taşınacak alan yok: ' + fid)
        snapF(fid)
    MF = [FI[x] for x in moves]
    for f in MF:
        F.remove(f)
    for m in src['fieldMove']:
        FI[m['id']]['section'] = m['section']
    seq = [f for f in MF if f['section'] == 'rv_ads'] + [f for f in MF if f['section'] == 'rv_seo'] + [nf]
    lastc = max(k for k, f in enumerate(F) if f['section'] == 'mk_comp')
    for n, f in enumerate(seq):
        F.insert(lastc + 1 + n, f)
    FI[nid] = nf
    ADDED_F.add(nid)
    kit['added']['fields'].append(nid)

    # 5) rehber maddeleri
    for gm in src['guideMove']:
        snapG(gm['from'])
        gf, gt = G[gm['from']], G[gm['to']]
        for key in ('criteria', 'pitfalls'):
            for pre in gm.get(key, []):
                hit = [x for x in gf.get(key, []) if x.startswith(pre)]
                if len(hit) != 1:
                    fail('rehber maddesi bulunamadı: %s.%s "%s"' % (gm['from'], key, pre))
                gf[key].remove(hit[0])
                if hit[0] not in gt.setdefault(key, []):
                    gt[key].insert(0, hit[0])

    # 6) eski menü yolları
    TR = src['textReplace']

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
            f.clear()
            f.update(r)
            nrep += 1
    for s in S:
        r = rep(s)
        if r != s:
            snapS(s['id'])
            s.clear()
            s.update(r)
            nrep += 1
    for gid in list(G):
        r = rep(G[gid])
        if r != G[gid]:
            snapG(gid)
            G[gid] = r
            nrep += 1

    # 7) denetimler
    for k, s in enumerate(S):
        s['code'] = '%02d' % k
    ids = {f['id'] for f in F}
    for s in S:
        if s.get('sub') == sub and not any(f['section'] == s['id'] for f in F):
            fail('boş bölüm: ' + s['id'])
    for f in F:
        if f['section'] not in SI:
            fail('alanın bölümü yok: ' + f['id'])
        for c in f.get('showIf', []) or []:
            if c['field'] not in ids:
                fail('showIf alanı yok: %s → %s' % (f['id'], c['field']))
    blob = json.dumps({'s': [SI[x] for x in src['order']], 'f': seq, 'g': [G[x] for x in src['order'] if x in G]}, ensure_ascii=False).lower()
    if '</script' in blob or '<!--' in blob:
        fail('metinde </script ya da <!-- var')
    D['rivalsKit'] = kit
    print('uygulandı: %d bölüm (%d yeni), %d alan taşındı, 1 alan bölündü (%s → %s), %d nesnede metin düzeltmesi'
          % (len(src['order']), len(src['sectionAdd']), len(moves), sp['from'], nid, nrep))
else:
    print('geri alındı')

h = h[:i] + json.dumps(D, ensure_ascii=False) + h[end:]
open(hp, 'w', encoding='utf-8').write(h)
