# -*- coding: utf-8 -*-
"""Kreatif tipografi ↔ site tipografi farkı (2026-12-15, kullanıcı isteği: proje geneli çakışma taraması, Tablo 2 › 5).
Kreatif Tipografi Kuralları (kt_type_rules, en çok üç ağırlık) site Tipografi Kuralları'ndan (brand_type_rules, en fazla 4 ağırlık)
bilerek daha sıkıdır; bu açıklamada ve “En çok üç ağırlık” seçeneğinde yazar. Çelişki uyarısı eklenmez.

Kullanım: python3 -I docs/v26/tipo_fark_ekle.py <html> [--undo] [--ov=<v26-overlap.js yolu>]
1) DATA: kt_type_rules'un explanation ve options alanları docs/kreatif-tasarim/kreatif-tasarim.json'dakiyle eşitlenir (kaynak
   docs/kreatif-tasarim/kaynak.py). Özgün kopya DATA.typoDiffKit'te; her çalıştırmada önce geri alır, --undo yalnız geri alır.
   Karar kimliği, adı, bölümü, sırası ve kayıtlı seçimler değişmez.
2) <script id="v26-overlap"> ← docs/v26/v26-overlap.js (OV_REL: kt_type_rules ↔ brand_type_rules “İlgili karar” kutusu). Blok
   duzen_ekle.py'nin kurduğu bloktur; yalnız içeriği yenilenir (--undo bloğa dokunmaz, OV_REL satırı kaynak dosyada kalır).
SIRA: zincirin sonunda (docs/v26/mp_ekle.py'den sonra). kt_ekle.py yeniden çalıştırılırsa kaynak zaten güncel olduğu için bu
betik gerekmez; yine de çalıştırılırsa değişiklik yapmaz."""
import copy, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
hp = sys.argv[1]
UNDO = '--undo' in sys.argv[2:]
OV = next((a[5:] for a in sys.argv[2:] if a.startswith('--ov=')), os.path.join(HERE, 'v26-overlap.js'))
h = open(hp, encoding='utf-8').read()
MARK = 'const DATA='
assert h.count(MARK) == 1, 'DATA satırı bulunamadı'
i = h.index(MARK) + len(MARK)
D, end = json.JSONDecoder().raw_decode(h, i)
FID, KEYS = 'kt_type_rules', ('explanation', 'options')
F = [f for f in D['fields'] if f['id'] == FID]
assert len(F) == 1, FID + ' bulunamadı'
f = F[0]
kit = D.pop('typoDiffKit', None)
if kit:
    for k in KEYS:
        f[k] = kit[k]
if not UNDO:
    src = json.load(open(os.path.join(ROOT, 'docs', 'kreatif-tasarim', 'kreatif-tasarim.json'), encoding='utf-8'))
    def find(o):
        if isinstance(o, dict):
            if o.get('id') == FID:
                return o
            o = list(o.values())
        if isinstance(o, list):
            for v in o:
                r = find(v)
                if r:
                    return r
    s = find(src)
    assert s, FID + ' kaynakta yok'
    assert [o['value'] for o in s['options']] == [o['value'] for o in f['options']], 'seçenek değerleri farklı'
    if any(f[k] != s[k] for k in KEYS):
        D['typoDiffKit'] = {k: copy.deepcopy(f[k]) for k in KEYS}
        for k in KEYS:
            f[k] = copy.deepcopy(s[k])
txt = json.dumps(D, ensure_ascii=False)
assert '</script' not in txt.lower() and '<!--' not in txt
h = h[:i] + txt + h[end:]
if not UNDO:
    JS = open(OV, encoding='utf-8').read().strip()
    assert '</script' not in JS.lower() and '<!--' not in JS
    pat = re.compile(r'<script id="v26-overlap">\n.*?\n</script>', re.S)
    assert len(pat.findall(h)) == 1, 'v26-overlap bloğu yok'
    h = pat.sub(lambda m: '<script id="v26-overlap">\n' + JS + '\n</script>', h)
open(hp, 'w', encoding='utf-8').write(h)
print('geri alındı' if UNDO else 'uygulandı', '| kit:', 'var' if 'typoDiffKit' in D else 'yok')
