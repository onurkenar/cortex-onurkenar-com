# -*- coding: utf-8 -*-
"""Karar başlığı araçları ve Claude uygulama promptu (2026-12-14). <style id="v26-fieldtools"> v26-mobile stilinden önce, <script id="v26-fieldtools">
v26-area-dash betiğinden önce eklenir; varsa yerinde yenilenir. Ana betiğe ve veriye dokunmaz; tekrar çalıştırılabilir.
Kullanım: python3 -I docs/v26/karar_araclari_ekle.py web-proje-gelistirme.html"""
import hashlib, os, sys
hp = sys.argv[1]
D = os.path.dirname(os.path.abspath(__file__))
src = {'style': open(os.path.join(D, 'v26-fieldtools.css'), encoding='utf-8').read(),
       'script': open(os.path.join(D, 'v26-fieldtools.js'), encoding='utf-8').read()}
for bad in ('</script', '<!--', '</style'):
    if bad in src['script'] or bad in src['style']:
        sys.exit('HATA: kaynakta yasak dizi ' + bad)
anchors = {'style': '<style id="v26-mobile">', 'script': '<script id="v26-area-dash">'}
h = open(hp, encoding='utf-8').read()
for tag in ('style', 'script'):
    op, cl = '<%s id="v26-fieldtools">\n' % tag, '</%s>' % tag
    body = op + src[tag].rstrip('\n') + '\n' + cl + '\n'
    if h.count(op) == 1:
        i = h.index(op); j = h.index(cl, i) + len(cl) + 1
        h = h[:i] + body + h[j:]
    elif h.count(op) == 0:
        a = anchors[tag]
        if h.count(a) != 1:
            sys.exit('HATA: %s bulunamadı' % a)
        k = h.index(a)
        h = h[:k] + body + h[k:]
    else:
        sys.exit('HATA: %s birden çok' % op)
open(hp, 'w', encoding='utf-8').write(h)
print('tamam · md5', hashlib.md5(h.encode('utf-8')).hexdigest())
