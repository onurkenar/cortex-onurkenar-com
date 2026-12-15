# -*- coding: utf-8 -*-
"""Çelişkiler sayfası (#conflictPage) — tekrar çalıştırılabilir (2026-12-15, kullanıcı isteği).
Kullanım: python3 -I docs/v26/celiski_sayfasi_ekle.py web-proje-gelistirme.html
Önce docs/v26/onay_sayfasi_ekle.py uygulanmış olmalı (ortak pq stili ve şerit sırası).
<style id="v26-conflict-page"> <style id="v26-pending-page"> sonrasına, <script id="v26-conflict-page"> <script id="v26-pending-page"> sonrasına;
varsa içerikleri kaynaktan yenilenir."""
import sys, os, hashlib

D = os.path.dirname(os.path.abspath(__file__))
hp = sys.argv[1]
h = open(hp, encoding='utf-8').read()
css = open(os.path.join(D, 'v26-conflict-page.css'), encoding='utf-8').read()
js = open(os.path.join(D, 'v26-conflict-page.js'), encoding='utf-8').read()
for bad in ('</script', '<!--', '</style'):
    assert bad not in js and bad not in css, bad


def block(tag, body, after):
    global h
    op, cl = '<%s id="v26-conflict-page">\n' % tag, '</%s>' % tag
    if op in h:
        assert h.count(op) == 1
        i = h.index(op) + len(op)
        h = h[:i] + body + h[h.index(cl, i):]
    else:
        assert h.count(after) == 1, after
        k = h.index(cl, h.index(after)) + len(cl)
        h = h[:k] + '\n' + op + body + cl + h[k:]


block('style', css, '<style id="v26-pending-page">')
block('script', js, '<script id="v26-pending-page">')
open(hp, 'w', encoding='utf-8').write(h)
print('tamam · md5', hashlib.md5(h.encode('utf-8')).hexdigest(), '· boyut', len(h.encode('utf-8')))
