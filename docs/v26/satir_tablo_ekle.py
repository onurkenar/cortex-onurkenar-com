#!/usr/bin/env python3
"""Özel Ölçü Tablosu ve Özel Adlandırma Şablonu seçimli satır formları (2026-12-23). Yalnız görünüm / giriş kolaylığı.

  <style id="v26-row-tables"> (v26-mobile stilinden önce, kaynak v26-row-tables.css) ve
  <script id="v26-row-tables"> (v26-area-dash'ten hemen önce, kaynak v26-row-tables.js): Tasarım Teslim Standardı ›
  Özel Ölçü Tablosu (mk_sizes_custom) ve Özel Adlandırma Şablonu (mk_file_naming_custom) satır satır seçimli formla
  düzenlenir; değer yine düz metindir, dokunulmayan kayıt bayt bayt aynı kalır. Ayrıntı kaynağın başında.
  2026-12-25: " | " biçimli 12 karar daha aynı formla (liste kaynağın başında).
Sıra bağımlılığı yok: bloklar yalnız kendi metinleriyle eklenir / kaldırılır; başka betiğin aradığı metne dokunmaz.
DATA'ya dokunmaz (alan tipi, seçenek, kural, id aynı). v26-typo-table, v26-textgrow ve v26-tik-sabit ile aralarında sıra yok;
pratikte uygulamada en sonda, geri almada en önce.

Kullanım:  python3 -I satir_tablo_ekle.py [html] [--undo]
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
HTML = ARGS[0] if ARGS else os.path.join(HERE, "..", "..", "web-proje-gelistirme.html")
UNDO = "--undo" in sys.argv
JS = open(os.path.join(HERE, "v26-row-tables.js"), encoding="utf-8").read().strip()
CSS = open(os.path.join(HERE, "v26-row-tables.css"), encoding="utf-8").read().strip()
for x in (JS, CSS):
    assert "</script" not in x and "</style" not in x and "<!--" not in x
PARTS = [('<style id="v26-row-tables">', '<style id="v26-mobile">', CSS, "</style>"),
         ('<script id="v26-row-tables">', '<script id="v26-area-dash">', JS, "</script>")]

s = open(HTML, encoding="utf-8", newline="").read()
st = [s.count(p[0]) for p in PARTS]
assert st in ([0, 0], [1, 1]), "v26-row-tables blokları yarım: %r" % st
applied = st == [1, 1]
if applied != UNDO:
    print("v26-row-tables " + ("uygulanmamış" if UNDO else "zaten uygulanmış") + "; değişiklik yok."); sys.exit(0)
for tag, anchor, body, close in PARTS:
    block = tag + "\n" + body + "\n" + close + "\n"
    if UNDO:
        assert s.count(block) == 1, tag + " bloğu kaynakla aynı değil"
        s = s.replace(block, "")
    else:
        assert s.count(anchor) == 1, anchor + " bulunamadı ya da birden çok"
        s = s.replace(anchor, block + anchor)
open(HTML, "w", encoding="utf-8", newline="").write(s)
print("v26-row-tables " + ("kaldırıldı" if UNDO else "eklendi") + ": " + HTML)
