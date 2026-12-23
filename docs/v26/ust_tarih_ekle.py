#!/usr/bin/env python3
"""Üst şeritte tarih, prompt kartı düğmesi ve simgeye inen düğmelerin adı (2026-12-21). Yalnız görünüm.

  1. <style id="v26-ust-tarih"> (v26-lazy-css'ten önce, kaynak v26-ust-tarih.css): "Son güncelleme" tarihi yarım görünmez;
     prompt kartında "Yanıtı içe aktar" sığmazsa alt satıra iner.
  2. v26-version: "Son güncelleme:" ön eki ayrı öğe; sürüm ve tarih sol şeritteki logonun ipucu metninde de var.
  3. v26-mcp-rec ve v26-noagent: metin gizliyken de tam ekran okuyucu adı (aria-label).
  4. v26-global-rules: "Çelişkiler" / "Kabul edilen riskler" metni ayrı öğe + aria-label.
  5. <script id="v26-ust-sigar"> (v26-area-dash'ten önce, kaynak v26-ust-sigar.js): durum düğmelerinin her görünür / gizli
     birleşiminde şerit tek satırda kalır; sığmadıkça sırayla daraltır.
Kaynaklara da yazılır (v26-version.js, v26-mcp-rec.js, v26-noagent.js, v26-global-rules.js); --no-src yalnız HTML'e uygular.
Sıra: uygulamada zincirin en sonunda (tarayici_uyum_ekle.py'den de sonra), geri almada en önce. v26-ust-sigar bloğu
v26-perf-ds ile v26-area-dash arasına girdiği için uygulanmışken perf_tasarim_ekle.py --undo hata verir.

Kullanım:  python3 -I ust_tarih_ekle.py [html] [--no-src] [--undo]
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
HTML = ARGS[0] if ARGS else os.path.join(HERE, "..", "..", "web-proje-gelistirme.html")
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
CSS = open(os.path.join(HERE, "v26-ust-tarih.css"), encoding="utf-8").read().strip()
assert "</style" not in CSS
TAG, ANCHOR, PREV = '<style id="v26-ust-tarih">', '<style id="v26-lazy-css">', '<style id="v26-ust-sigdir">'
BLOCK = TAG + "\n" + CSS + "\n</style>\n"
JS = open(os.path.join(HERE, "v26-ust-sigar.js"), encoding="utf-8").read().strip()
assert "</script" not in JS and "<!--" not in JS
JBLOCK, JANCHOR = '<script id="v26-ust-sigar">' + JS + "\n</script>\n", '<script id="v26-area-dash">'
SRC = {
    "v26-version.js": [
        ("<span>Son güncelleme: '+", "<span><i>Son güncelleme: </i>'+"),
        ('top.insertBefore(el,a||null);\n', 'top.insertBefore(el,a||null);\n var lg=document.querySelector("#modRail .mrLogo");if(lg)lg.title=el.title;\n'),
    ],
    "v26-mcp-rec.js": [
        ('bt.title=n?n+" MCP önerisi projeye eklenmedi', 'bt.setAttribute("aria-label","MCP önerileri"+(n?" "+n:all?", hepsi projede":""));bt.title=n?n+" MCP önerisi projeye eklenmedi'),
    ],
    "v26-global-rules.js": [
        ('⚠ Çelişkiler <span class="grCfN">${n}</span>`:`✓ Kabul edilen riskler <span class="grCfN">${a}</span>`;',
         '⚠ <span class="grCfTxt">Çelişkiler</span> <span class="grCfN">${n}</span>`:`✓ <span class="grCfTxt">Kabul edilen riskler</span> <span class="grCfN">${a}</span>`;bt.setAttribute("aria-label",n?"Çelişkiler "+n:"Kabul edilen riskler "+a);'),
    ],
    "v26-noagent.js": [
        ('<span class="naN">${n}</span>`;bt.title=', '<span class="naN">${n}</span>`;bt.setAttribute("aria-label","Ajan seçilmemiş "+n);bt.title='),
    ],
}

def swap(s, pairs, name):
    for a, b in pairs:
        old, new = (b, a) if UNDO else (a, b)
        assert s.count(old) == 1, f"{name}: {s.count(old)} kez geçiyor: {old[:90]!r}"
        s = s.replace(old, new)
    return s
def rd(p): return open(p, encoding="utf-8", newline="").read()
s = rd(HTML)
applied = s.count(TAG) == 1
if applied != UNDO:
    print("v26-ust-tarih " + ("uygulanmamış" if UNDO else "zaten uygulanmış") + "; değişiklik yok."); sys.exit(0)
if UNDO:
    assert s.count(BLOCK) == 1, "CSS bloğu kaynakla aynı değil"; s = s.replace(BLOCK, "")
    assert s.count(JBLOCK) == 1, "betik bloğu kaynakla aynı değil"; s = s.replace(JBLOCK, "")
else:
    assert s.count(PREV) == 1, "önce tarayici_uyum_ekle.py uygulanmalı"
    assert s.count(ANCHOR) == 1; s = s.replace(ANCHOR, BLOCK + ANCHOR)
    assert s.count(JANCHOR) == 1; s = s.replace(JANCHOR, JBLOCK + JANCHOR)
W = [(HTML, swap(s, [p for v in SRC.values() for p in v], "HTML"))]
if not NOSRC:
    for f, pairs in SRC.items():
        p = os.path.join(HERE, f); W.append((p, swap(rd(p), pairs, f)))
for p, t in W:
    open(p, "w", encoding="utf-8", newline="").write(t)
print(("geri alındı: " if UNDO else "uygulandı: ") + ", ".join(os.path.basename(p) for p, _ in W))
