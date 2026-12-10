# -*- coding: utf-8 -*-
"""KVKK ve rıza haritası (2026-12-10). Kullanım: python3 -I docs/v26/kvkk_harita_ekle.py <html>
<style id="v26-kvkk-map"> ve <script id="v26-kvkk-map"> v26-mobile bloklarından önce eklenir; varsa yerinde yenilenir (tekrar çalıştırılabilir).
v26-kvkk-map.js'teki IT tablosundaki her karar kimliği DATA'da yoksa ya da privacy bölümü yoksa durur. Veriye dokunmaz."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
hp = sys.argv[1]
h = open(hp, encoding='utf-8').read()
JS = open(os.path.join(HERE, 'v26-kvkk-map.js'), encoding='utf-8').read().strip()
CSS = open(os.path.join(HERE, 'v26-kvkk-map.css'), encoding='utf-8').read().strip()
for t in (JS, CSS):
    if '</script' in t.lower() or '</style' in t.lower() or '<!--' in t:
        sys.exit('HATA: kaynakta kapanış etiketi ya da <!-- var')
i = h.index('const DATA=') + len('const DATA=')
D, _ = json.JSONDecoder().raw_decode(h, i)
FIDS = {f['id'] for f in D['fields']}
if not any(s['id'] == 'privacy' for s in D['sections']):
    sys.exit('HATA: privacy bölümü yok')
m = re.search(r'const IT=\{(.*?)\};', JS, re.S)
ids = re.findall(r'([a-z0-9_]+):"[crak]"', m.group(1))
miss = [x for x in ids if x not in FIDS]
if miss:
    sys.exit('HATA: veride olmayan karar: ' + ', '.join(miss))

def put(tag, body, anchor):
    global h
    blk = '<%s id="v26-kvkk-map">\n%s\n</%s>\n' % (tag, body, tag)
    r = re.compile(r'<%s id="v26-kvkk-map">.*?</%s>\n' % (tag, tag), re.S)
    if r.search(h):
        h = r.sub(lambda _: blk, h, count=1)
    else:
        if h.count(anchor) != 1:
            sys.exit('HATA: bağlantı noktası tek değil ' + anchor)
        h = h.replace(anchor, blk + anchor)

put('style', CSS, '<style id="v26-mobile">')
put('script', JS, '<script id="v26-mobile">')
open(hp, 'w', encoding='utf-8').write(h)
print('tamam · %d karar' % len(ids))
