# -*- coding: utf-8 -*-
"""Proje Geneli Kurallar arayüzü (G2 + G2a, 2026-12-01). docs/v26/v26-global-rules.{css,js}'i uygulamaya yazar.
Kullanım: python3 -I docs/v26/proje_kurallari_ekle.py web-proje-gelistirme.html
- <style id="v26-global-rules"> v26-mobile stilinden önce; <script id="v26-global-rules"> tutarlılık betiğinden (v26-consistency)
  hemen sonra (rule / setv / ocSync / renderFields / renderRules / refreshField'i onun üstünden sarar).
- Blok varsa yerinde yeniler; tekrar çalıştırılabilir. Veri tarafı: docs/v3-moduller/parca_kurallar.py → v3_ekle.py."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def die(m):
    sys.exit('HATA: ' + m)


def put(html, tag, bid, body, before=None, after_block=None):
    blk = '<%s id="%s">\n%s\n</%s>' % (tag, bid, body.rstrip('\n'), tag)
    pat = re.compile(r'<%s id="%s">.*?</%s>' % (tag, re.escape(bid), tag), re.S)
    m = list(pat.finditer(html))
    if len(m) > 1:
        die('blok iki kez: ' + bid)
    if m:
        return html[:m[0].start()] + blk + html[m[0].end():]
    if after_block:
        pa = re.compile(r'<%s id="%s">.*?</%s>' % (tag, re.escape(after_block), tag), re.S)
        mm = list(pa.finditer(html))
        if len(mm) != 1:
            die('bağlanılacak blok yok: ' + after_block)
        return html[:mm[0].end()] + '\n' + blk + html[mm[0].end():]
    if html.count(before) != 1:
        die('yer bulunamadı: ' + before)
    i = html.index(before)
    return html[:i] + blk + '\n' + html[i:]


def main():
    hp = sys.argv[1]
    html = open(hp, encoding='utf-8').read()
    css = open(os.path.join(HERE, 'v26-global-rules.css'), encoding='utf-8').read()
    js = open(os.path.join(HERE, 'v26-global-rules.js'), encoding='utf-8').read()
    for s in (css, js):
        if '</script' in s or '</style' in s:
            die('kaynakta kapanış etiketi var')
    html = put(html, 'style', 'v26-global-rules', css, before='<style id="v26-mobile">')
    html = put(html, 'script', 'v26-global-rules', js, after_block='v26-consistency')
    open(hp, 'w', encoding='utf-8').write(html)
    print('tamam · boyut', len(html.encode('utf-8')))


main()
