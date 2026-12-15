# -*- coding: utf-8 -*-
"""Rakipler › Rakip Analizi › mk_comp_ads_log ad netleştirmesi (2026-12-15, proje geneli çakışma taraması, Tablo 2 › 2).

"Rakip Reklam Kaydı" (mk_comp_ads_log — kayıtta hangi bilgilerin tutulacağını seçen karar) ile "Rakip Meta Reklam Kaydı"
(ip_meta_rival — kayıtların kendisi) karışıyordu. Kaynak docs/rakipler/rakipler.json'a işlendi (fieldSet + textReplace); bu betik
zinciri yeniden kurmadan güncel DATA'ya aynı farkı uygular ve rivalsKit.orig'e mk_comp_ads_log'un özgün hâlini yazar — böylece
rakipler_ekle.py --undo DATA'yı yine birebir eski hâline döndürür, zincir yeniden kurulunca aynı sonuç rakipler.json'dan gelir.
Karar kimliği, kayıtlı seçimler, kural metni ve prompt değişmez (kural etiketi kullanmaz).

Kullanım: python3 -I docs/rakipler/ad_netlestir.py <html> [--undo]   (tekrar çalıştırılabilir)"""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
hp = sys.argv[1]
UNDO = '--undo' in sys.argv[2:]
src = json.load(open(os.path.join(HERE, 'rakipler.json'), encoding='utf-8'))
h = open(hp, encoding='utf-8').read()
M = 'const DATA='
assert h.count(M) == 1
i = h.index(M) + len(M)
D, end = json.JSONDecoder().raw_decode(h, i)
FI = {f['id']: f for f in D['fields']}
kit = D.get('rivalsKit')
if not kit:
    sys.exit('HATA: Rakipler katmanı (rivalsKit) uygulanmamış')
FID, RID = 'mk_comp_ads_log', 'ip_meta_rival'
SET = src['fieldSet'][FID]
OLD_T, NEW_T = "Rakip Analizi › Rakip Reklam Kaydı'nda seçilen bilgiler", "Rakip Analizi › Rakip Reklam Kaydında Tutulacak Bilgiler kararında seçilen bilgiler"
LOG = 'renameLog'
f, r = FI[FID], FI[RID]

if UNDO:
    lg = kit.pop(LOG, None)
    if lg:
        f.update(lg['orig'])
        r['explanation'] = r['explanation'].replace(NEW_T, OLD_T)
        if lg.get('snap'):
            kit['orig']['fields'].pop(FID, None)
        print('geri alındı')
    else:
        print('uygulanmamış')
elif LOG in kit:
    print('zaten uygulanmış')
else:
    if r['explanation'].count(OLD_T) != 1:
        sys.exit('HATA: ip_meta_rival açıklamasında eski yol tek değil')
    snap = FID not in kit['orig']['fields']
    if snap:
        kit['orig']['fields'][FID] = copy.deepcopy(f)
    kit[LOG] = {'orig': {k: f[k] for k in SET}, 'snap': snap}
    f.update(SET)
    r['explanation'] = r['explanation'].replace(OLD_T, NEW_T)
    blob = json.dumps([f, r], ensure_ascii=False).lower()
    if '</script' in blob or '<!--' in blob:
        sys.exit('HATA: metinde </script ya da <!--')
    print('uygulandı:', f['label'])
open(hp, 'w', encoding='utf-8').write(h[:i] + json.dumps(D, ensure_ascii=False) + h[end:])
