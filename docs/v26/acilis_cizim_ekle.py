# -*- coding: utf-8 -*-
"""Açılışta görünürlüğü yeniden çizen blok (2026-12-14). <script id="v26-initfix"> v26-area-dash betiğinden önce eklenir;
varsa yerinde yenilenir. Ana betiğe ve veriye dokunmaz; tekrar çalıştırılabilir.
Kullanım: python3 -I docs/v26/acilis_cizim_ekle.py web-proje-gelistirme.html"""
import hashlib, os, sys
hp = sys.argv[1]
D = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(D, 'v26-initfix.js'), encoding='utf-8').read()
for bad in ('</script', '<!--'):
    if bad in src:
        sys.exit('HATA: kaynakta yasak dizi ' + bad)
h = open(hp, encoding='utf-8').read()
op, cl = '<script id="v26-initfix">\n', '</script>'
body = op + src.rstrip('\n') + '\n' + cl + '\n'
if h.count(op) == 1:
    i = h.index(op); j = h.index(cl, i) + len(cl) + 1
    h = h[:i] + body + h[j:]
elif h.count(op) == 0:
    a = '<script id="v26-area-dash">'
    if h.count(a) != 1:
        sys.exit('HATA: %s bulunamadı' % a)
    k = h.index(a)
    h = h[:k] + body + h[k:]
else:
    sys.exit('HATA: %s birden çok' % op)
open(hp, 'w', encoding='utf-8').write(h)
print('tamam · md5', hashlib.md5(h.encode('utf-8')).hexdigest())
