#!/usr/bin/env python3
"""Sol menü aramasında seçenek içeriği ve mikrofon (2026-12-25). Yalnız görünüm / giriş kolaylığı; DATA'ya dokunmaz.

  <style id="v26-menu-arama"> (v26-mobile stilinden önce) ve <script id="v26-menu-arama"> (v26-area-dash'ten hemen önce);
  ayrıca v26-mic betiğinde dört küçük ek: data-mic="own" kutusu kendi düğmesiyle dinlenir (yüzer düğme çıkmaz, proje
  kilidi istenmez) ve durum değişince "wpc:mic" olayı yayınlanır.
v26-mic bloğunu yeniden kuran betikten (docs/proje-ozu/ozu_kod.py) önce --undo edilmelidir: uygulamada zincirin sonunda,
geri almada en önce.

Kullanım:  python3 -I menu_arama_ekle.py [html] [--undo]
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
HTML = ARGS[0] if ARGS else os.path.join(HERE, "..", "..", "web-proje-gelistirme.html")
UNDO = "--undo" in sys.argv
JS = open(os.path.join(HERE, "v26-menu-arama.js"), encoding="utf-8").read().strip()
CSS = open(os.path.join(HERE, "v26-menu-arama.css"), encoding="utf-8").read().strip()
for x in (JS, CSS):
    assert "</script" not in x and "</style" not in x and "<!--" not in x
PARTS = [('<style id="v26-menu-arama">', '<style id="v26-mobile">', CSS, "</style>"),
         ('<script id="v26-menu-arama">', '<script id="v26-area-dash">', JS, "</script>")]
OWN = 'el.dataset.mic==="own"'
MIC = [  # (eski, yeni)
    ('function ok(el){if(!el||el.nodeType!==1||',
     'function ok(el){if(el&&el.dataset&&' + OWN + ')return el.isConnected&&el.offsetParent!==null;if(!el||el.nodeType!==1||'),
    ('function show(el){if(!ok(el))return;', 'function show(el){if(!ok(el)||' + OWN + ')return;'),
    ('btn.setAttribute("aria-label",t);btn.title=t}', 'btn.setAttribute("aria-label",t);btn.title=t;window.dispatchEvent(new Event("wpc:mic"))}'),
    ('function start(el){if(tgt)return;if(!ok(el))return;if(typeof requireProject==="function"&&!requireProject())return;\n cur=el;btn.hidden=false;label();',
     'function start(el){if(tgt)return;if(!ok(el))return;if(el.dataset.mic!=="own"&&typeof requireProject==="function"&&!requireProject())return;\n cur=el;btn.hidden=' + OWN + ';tip.classList.toggle("own",btn.hidden);label();'),
]

s = open(HTML, encoding="utf-8", newline="").read()
st = [s.count(p[0]) for p in PARTS]
assert st in ([0, 0], [1, 1]), "v26-menu-arama blokları yarım: %r" % st
applied = st == [1, 1]
if applied != UNDO:
    print("v26-menu-arama " + ("uygulanmamış" if UNDO else "zaten uygulanmış") + "; değişiklik yok."); sys.exit(0)

def swap(s, old, new):
    assert s.count(old) == 1, "tam 1 kez bulunmalı (%d): %s" % (s.count(old), old[:70])
    return s.replace(old, new)

for old, new in MIC:
    s = swap(s, new, old) if UNDO else swap(s, old, new)
for tag, anchor, body, close in PARTS:
    block = tag + "\n" + body + "\n" + close + "\n"
    s = swap(s, block, "") if UNDO else swap(s, anchor, block + anchor)
open(HTML, "w", encoding="utf-8", newline="").write(s)
print("v26-menu-arama " + ("kaldırıldı" if UNDO else "eklendi") + ": " + HTML)
