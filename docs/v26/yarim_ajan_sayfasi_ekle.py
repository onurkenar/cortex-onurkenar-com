# -*- coding: utf-8 -*-
"""Yarım kalan maddeler (#incPage) ve Ajan seçilmemiş kararlar (#noAgentPage) sayfaları — tekrar çalıştırılabilir (2026-12-15, kullanıcı isteği).
Kullanım: python3 -I docs/v26/yarim_ajan_sayfasi_ekle.py web-proje-gelistirme.html
Önce onay_sayfasi_ekle.py, celiski_sayfasi_ekle.py, kontrol_sayfasi_ekle.py ve mcp_oneri_sayfasi_ekle.py uygulanmış olmalı
(ortak pq / cx stili, şerit sırası); v26-review (yarım kalan çekirdeği) ve v26-noagent bu bloklardan önce çalışmalı — betik denetler.
<style id="v26-incomplete-page"> <style id="v26-mcprec-page"> sonrasına; <script id="v26-incomplete-page"> ve <script id="v26-noagent-page">
<script id="v26-mcprec-page"> sonrasına (bu sırayla); varsa içerikleri kaynaktan yenilenir."""
import sys, os, hashlib

D = os.path.dirname(os.path.abspath(__file__))
hp = sys.argv[1]
h = open(hp, encoding='utf-8').read()
src = {n: open(os.path.join(D, n), encoding='utf-8').read() for n in ('v26-incomplete-page.css', 'v26-incomplete-page.js', 'v26-noagent-page.js')}
for n, t in src.items():
    for bad in ('</script', '<!--', '</style'):
        assert bad not in t, (n, bad)


def block(tag, bid, body, after):
    global h
    op, cl = '<%s id="%s">\n' % (tag, bid), '</%s>' % tag
    if op in h:
        assert h.count(op) == 1
        i = h.index(op) + len(op)
        h = h[:i] + body + h[h.index(cl, i):]
    else:
        assert h.count(after) == 1, after
        k = h.index(cl, h.index(after)) + len(cl)
        h = h[:k] + '\n' + op + body + cl + h[k:]


block('style', 'v26-incomplete-page', src['v26-incomplete-page.css'], '<style id="v26-mcprec-page">')
block('script', 'v26-incomplete-page', src['v26-incomplete-page.js'], '<script id="v26-mcprec-page">')
block('script', 'v26-noagent-page', src['v26-noagent-page.js'], '<script id="v26-incomplete-page">')
for core, page in (('v26-review', 'v26-incomplete-page'), ('v26-noagent', 'v26-noagent-page')):
    assert h.index('<script id="%s">' % core) < h.index('<script id="%s">' % page), core + ' önce gelmeli'
open(hp, 'w', encoding='utf-8').write(h)
print('tamam · md5', hashlib.md5(h.encode('utf-8')).hexdigest(), '· boyut', len(h.encode('utf-8')))
