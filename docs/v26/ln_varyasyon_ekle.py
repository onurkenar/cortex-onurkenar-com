# -*- coding: utf-8 -*-
"""LinkedIn varyasyon sayısı çakışması (2026-12-15, çakışma taraması Tablo 1 › 6).

Reklam Ortak Kuralları › Kreatif Varyasyon Sayısı (mk_ads_variants) LinkedIn seçiliyken de açılıyordu; LinkedIn ›
Varyasyon Sayısı (ln_variants) aynı soruyu farklı seçeneklerle soruyordu (LinkedIn-yalnız kayıtta iki ayrı varyasyon kuralı).
Bu katman:
  1) mk_ads_variants'ın showIf kanal listesinden "linkedin"i çıkarır (yalnız LinkedIn seçiliyse ortak karar gizlenir;
     kayıtlı değer silinmez — §34),
  2) iki kararın açıklamasına birbirini gösteren cümle ekler,
  3) mk_ads_variants'ın kural metnini LinkedIn'i kapsamayacak biçimde yazar.
İki karar arasındaki "İlgili karar" bağlantısı docs/v26/v26-overlap.js'teki OV_REL'dedir (duzen_ekle.py kurar).
Menü, grup, sıra ve bölüm değişmez.

Kullanım: python3 -I docs/v26/ln_varyasyon_ekle.py <html> [--undo]
Geri alma kaydı DATA.lnVariantKit ({alan: {anahtar: eski değer}}); --undo DATA'yı birebir geri alır.
SIRA: veri zincirinin sonunda (mp_ekle.py'den sonra); yalnız iki alanın özelliklerine dokunur."""
import copy, hashlib, json, sys

hp = sys.argv[1]
UNDO = '--undo' in sys.argv[2:]
KIT = 'lnVariantKit'
MARK = 'const DATA='

ADS_EXPL = " LinkedIn reklamlarının varyasyon sayısı LinkedIn › Varyasyon Sayısı kararındadır."
LN_EXPL = " LinkedIn için Reklam Ortak Kuralları › Kreatif Varyasyon Sayısı yerine bu karar uygulanır."
ADS_RULE_OLD = "Kreatif varyasyon sayısı: {label}. "
ADS_RULE_NEW = ("Kreatif varyasyon sayısı (LinkedIn dışındaki reklam kanallarında; LinkedIn'de LinkedIn › Varyasyon Sayısı "
                "kararı geçerlidir): {label}. ")

h = open(hp, encoding='utf-8').read()
if h.count(MARK) != 1:
    sys.exit('HATA: DATA satırı bulunamadı')
i = h.index(MARK) + len(MARK)
D, n = json.JSONDecoder().raw_decode(h[i:])
end = i + n
F = {f['id']: f for f in D['fields']}
for k in ('mk_ads_variants', 'ln_variants'):
    if k not in F:
        sys.exit('HATA: alan yok: ' + k)
A, L = F['mk_ads_variants'], F['ln_variants']

if UNDO:
    if KIT not in D:
        sys.exit('HATA: katman uygulanmamış')
    for fid, old in D[KIT].items():
        for key, val in old.items():
            if val is None:
                F[fid].pop(key, None)
            else:
                F[fid][key] = val
    del D[KIT]
else:
    if KIT in D:
        sys.exit('HATA: katman zaten uygulanmış')
    kit = {'mk_ads_variants': {k: copy.deepcopy(A.get(k)) for k in ('showIf', 'explanation', 'rule')},
           'ln_variants': {'explanation': L.get('explanation')}}
    S = A.get('showIf') or []
    ch = [c for c in S if c.get('field') == 'mk_ads_channels']
    if len(ch) != 1 or 'linkedin' not in ch[0]['in']:
        sys.exit('HATA: mk_ads_variants showIf beklenen biçimde değil')
    ch[0]['in'] = [v for v in ch[0]['in'] if v != 'linkedin']
    if A['rule'].count(ADS_RULE_OLD) != 1 or not A['rule'].startswith(ADS_RULE_OLD):
        sys.exit('HATA: mk_ads_variants kural metni beklenen biçimde değil')
    A['rule'] = ADS_RULE_NEW + A['rule'][len(ADS_RULE_OLD):]
    for f, add in ((A, ADS_EXPL), (L, LN_EXPL)):
        if not f.get('explanation') or add.strip() in f['explanation']:
            sys.exit('HATA: açıklama beklenen biçimde değil: ' + f['id'])
        f['explanation'] = f['explanation'].rstrip() + add
    D[KIT] = kit

out = json.dumps(D, ensure_ascii=False)
for bad in ('</script', '<!--'):
    if bad in out:
        sys.exit('HATA: DATA içinde yasak dizi ' + bad)
h = h[:i] + out + h[end:]
open(hp, 'w', encoding='utf-8').write(h)
print('tamam%s · md5 %s' % (' (geri alındı)' if UNDO else '', hashlib.md5(h.encode('utf-8')).hexdigest()))
