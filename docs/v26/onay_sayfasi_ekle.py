# -*- coding: utf-8 -*-
"""Onay bekleyenler sayfası (#pendingPage) — tekrar çalıştırılabilir (2026-12-15, kullanıcı isteği).
Kullanım: python3 -I docs/v26/onay_sayfasi_ekle.py web-proje-gelistirme.html
<style id="v26-pending-page"> <style id="v26-mobile"> öncesine, <script id="v26-pending-page"> <script id="v26-area-dash"> öncesine;
varsa içerikleri kaynaktan yenilenir."""
import sys, os, hashlib

D = os.path.dirname(os.path.abspath(__file__))
hp = sys.argv[1]
h = open(hp, encoding='utf-8').read()
css = open(os.path.join(D, 'v26-pending-page.css'), encoding='utf-8').read()
js = open(os.path.join(D, 'v26-pending-page.js'), encoding='utf-8').read()
for bad in ('</script', '<!--', '</style'):
    assert bad not in js and bad not in css, bad


def block(tag, body, before):
    global h
    op, cl = '<%s id="v26-pending-page">\n' % tag, '</%s>' % tag
    if op in h:
        assert h.count(op) == 1
        i = h.index(op) + len(op)
        h = h[:i] + body + h[h.index(cl, i):]
    else:
        assert h.count(before) == 1, before
        k = h.index(before)
        h = h[:k] + op + body + cl + '\n' + h[k:]


block('style', css, '<style id="v26-mobile">')
block('script', js, '<script id="v26-area-dash">')
open(hp, 'w', encoding='utf-8').write(h)
print('tamam · md5', hashlib.md5(h.encode('utf-8')).hexdigest(), '· boyut', len(h.encode('utf-8')))
