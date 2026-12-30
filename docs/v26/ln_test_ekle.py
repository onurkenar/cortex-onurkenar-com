# -*- coding: utf-8 -*-
"""Test Edilecek Değişkenler LinkedIn'de de görünsün (2026-12-30, kullanıcı isteği).

ln_varyasyon_ekle.py (2026-12-15) Reklam Ortak Kuralları › Kreatif Varyasyon Sayısı'nı (mk_ads_variants) yalnız LinkedIn
seçiliyken gizledi. Test Edilecek Değişkenler (mk_ads_tests) showIf'inde mk_ads_variants'a bağlı olduğu için o da gizleniyordu.
Bu katman mk_ads_tests'in koşulunu şöyle yapar: reklam kanallarından biri seçili VE (Kreatif Varyasyon Sayısı 3 ya da 2
VEYA LinkedIn seçili). LinkedIn'de varyasyon sayısı LinkedIn › Varyasyon Sayısı'ndan gelir ve en az 2'dir, test her zaman
yapılır. Mekanizma: showIf (hepsi) + showIfAny (gruplardan biri; v26-field-types). Açıklamaya bir cümle eklenir.
Kural metni, menü, grup, sıra ve bölüm değişmez.

Kullanım: python3 -I docs/v26/ln_test_ekle.py <html> [--undo]
Geri alma kaydı DATA.lnTestKit ({anahtar: eski değer}); --undo DATA'yı birebir geri alır.
SIRA: ln_varyasyon_ekle.py'den sonra (veri zincirinin sonunda); geri almada ondan önce."""
import copy, hashlib, json, sys

hp = sys.argv[1]
UNDO = '--undo' in sys.argv[2:]
KIT = 'lnTestKit'
FID = 'mk_ads_tests'
MARK = 'const DATA='
EXPL = (" LinkedIn seçiliyse bu karar Kreatif Varyasyon Sayısı'na bakılmadan açılır; LinkedIn'in varyasyon sayısı "
        "LinkedIn › Varyasyon Sayısı kararındadır.")
CHANNELS = ["google", "meta", "linkedin", "tiktok", "microsoft", "x", "pinterest", "programmatic"]

h = open(hp, encoding='utf-8').read()
if h.count(MARK) != 1:
    sys.exit('HATA: DATA satırı bulunamadı')
i = h.index(MARK) + len(MARK)
D, n = json.JSONDecoder().raw_decode(h[i:])
end = i + n
F = {f['id']: f for f in D['fields']}
if FID not in F:
    sys.exit('HATA: alan yok: ' + FID)
f = F[FID]

if UNDO:
    if KIT not in D:
        sys.exit('HATA: katman uygulanmamış')
    for key, val in D[KIT].items():
        if val is None:
            f.pop(key, None)
        else:
            f[key] = val
    del D[KIT]
else:
    if KIT in D:
        sys.exit('HATA: katman zaten uygulanmış')
    if 'lnVariantKit' not in D:
        sys.exit('HATA: önce ln_varyasyon_ekle.py uygulanmalı')
    S = f.get('showIf') or []
    want = [{"field": "mk_ads_channels", "in": CHANNELS}, {"field": "mk_ads_variants", "in": ["three", "two"]}]
    if S != want or f.get('showIfAny'):
        sys.exit('HATA: mk_ads_tests koşulu beklenen biçimde değil: ' + json.dumps(S, ensure_ascii=False))
    if not f.get('explanation') or EXPL.strip() in f['explanation']:
        sys.exit('HATA: açıklama beklenen biçimde değil')
    D[KIT] = {k: copy.deepcopy(f.get(k)) for k in ('showIf', 'showIfAny', 'explanation')}
    f['showIf'] = [{"field": "mk_ads_channels", "in": CHANNELS}]
    f['showIfAny'] = [[{"field": "mk_ads_variants", "in": ["three", "two"]}],
                      [{"field": "mk_ads_channels", "in": ["linkedin"]}]]
    f['explanation'] = f['explanation'].rstrip() + EXPL

out = json.dumps(D, ensure_ascii=False)
for bad in ('</script', '<!--'):
    if bad in out:
        sys.exit('HATA: DATA içinde yasak dizi ' + bad)
h = h[:i] + out + h[end:]
open(hp, 'w', encoding='utf-8').write(h)
print('tamam%s · md5 %s' % (' (geri alındı)' if UNDO else '', hashlib.md5(h.encode('utf-8')).hexdigest()))
