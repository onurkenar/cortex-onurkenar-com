# -*- coding: utf-8 -*-
"""Seçenek kartı web sitesi bağlantıları (2026-12-10). <style id="v26-optlinks"> ve <script id="v26-optlinks">'ı
v26-mobile bloklarından önce ekler; varsa yerinde yeniler. Ana betiğe ve veriye dokunmaz; tekrar çalıştırılabilir.
Kullanım: python3 -I docs/v26/secenek_baglanti_ekle.py web-proje-gelistirme.html"""
import hashlib, os, sys
hp = sys.argv[1]
D = os.path.dirname(os.path.abspath(__file__))
src = {'style': open(os.path.join(D, 'v26-optlinks.css'), encoding='utf-8').read(),
       'script': open(os.path.join(D, 'v26-optlinks.js'), encoding='utf-8').read()}
h = open(hp, encoding='utf-8').read()
for tag in ('style', 'script'):
    op, cl = '<%s id="v26-optlinks">\n' % tag, '</%s>' % tag
    body = op + src[tag].rstrip('\n') + '\n' + cl + '\n'
    if h.count(op) == 1:
        i = h.index(op); j = h.index(cl, i) + len(cl) + 1
        h = h[:i] + body + h[j:]
    elif h.count(op) == 0:
        anchor = '<%s id="v26-mobile">' % tag
        if h.count(anchor) != 1:
            sys.exit('HATA: %s bulunamadı' % anchor)
        k = h.index(anchor)
        h = h[:k] + body + h[k:]
    else:
        sys.exit('HATA: %s birden çok' % op)
for bad in ('</script', '<!--'):
    if bad in src['script'] or bad in src['style']:
        sys.exit('HATA: kaynakta yasak dizi ' + bad)
open(hp, 'w', encoding='utf-8').write(h)
print('tamam · md5', hashlib.md5(h.encode('utf-8')).hexdigest())
