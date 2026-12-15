# -*- coding: utf-8 -*-
"""Kontrol listesi sayfası (#reviewPage) — tekrar çalıştırılabilir (2026-12-15, kullanıcı isteği).
Kullanım: python3 -I docs/v26/kontrol_sayfasi_ekle.py web-proje-gelistirme.html
Önce onay_sayfasi_ekle.py ve celiski_sayfasi_ekle.py uygulanmış olmalı (ortak pq / cx stili ve şerit sırası); v26-review bloğu
(kontrol listesi çekirdeği) bu bloktan önce çalışmalı — betik sırayı denetler.
<style id="v26-review-page"> <style id="v26-conflict-page"> sonrasına, <script id="v26-review-page"> <script id="v26-conflict-page"> sonrasına;
varsa içerikleri kaynaktan yenilenir."""
import sys, os, hashlib

D = os.path.dirname(os.path.abspath(__file__))
hp = sys.argv[1]
h = open(hp, encoding='utf-8').read()
css = open(os.path.join(D, 'v26-review-page.css'), encoding='utf-8').read()
js = open(os.path.join(D, 'v26-review-page.js'), encoding='utf-8').read()
for bad in ('</script', '<!--', '</style'):
    assert bad not in js and bad not in css, bad


def block(tag, body, after):
    global h
    op, cl = '<%s id="v26-review-page">\n' % tag, '</%s>' % tag
    if op in h:
        assert h.count(op) == 1
        i = h.index(op) + len(op)
        h = h[:i] + body + h[h.index(cl, i):]
    else:
        assert h.count(after) == 1, after
        k = h.index(cl, h.index(after)) + len(cl)
        h = h[:k] + '\n' + op + body + cl + h[k:]


block('style', css, '<style id="v26-conflict-page">')
block('script', js, '<script id="v26-conflict-page">')
assert h.index('<script id="v26-review">') < h.index('<script id="v26-review-page">'), 'v26-review çekirdeği önce gelmeli'
open(hp, 'w', encoding='utf-8').write(h)
print('tamam · md5', hashlib.md5(h.encode('utf-8')).hexdigest(), '· boyut', len(h.encode('utf-8')))
