#!/usr/bin/env python3
"""Dosyaya otomatik kaydedemeyen tarayıcı metinleri ve üst şerit sığdırma (2026-12-21).

  1. Açılış penceresi, kilit notu (v26-ux-refresh-js) ve Adım Adım Kılavuz (v26-todo): File System Access yoksa (PF_OK false: Firefox,
     Safari) seçimlerin yalnız bu tarayıcıda saklandığını ve yedeğin Dışa Aktar'dan indirileceğini söyler. PF_OK true iken metin aynıdır.
  2. <style id="v26-ust-sigdir"> (v26-lazy-css'ten önce): üst şeritte "Sürüm vXX.YY" kırpılmaz.
Metinler kaynaklara da yazılır (v26.js, v26-guide.js); --no-src yalnız HTML'e uygular. Diğer betiklerle sıra bağımlılığı yoktur.

Kullanım:  python3 -I tarayici_uyum_ekle.py [html] [--no-src] [--undo]
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
HTML = ARGS[0] if ARGS else os.path.join(HERE, "..", "..", "web-proje-gelistirme.html")
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
CSS = open(os.path.join(HERE, "v26-ust-sigdir.css"), encoding="utf-8").read().strip()
assert "</style" not in CSS
TAG, ANCHOR = '<style id="v26-ust-sigdir">', '<style id="v26-lazy-css">'
BLOCK = TAG + "\n" + CSS + "\n</style>\n"

def k(var, yok, q='"'):  # şablon içinde koşullu metin
    return "${PF_OK?" + q + var + q + ":" + q + yok + q + "}"
UX = [  # v26.js
    ("Kararlarınız bir proje dosyasına kaydedilir. Yeni bir proje oluşturun ya da daha önce kaydettiğiniz proje dosyasını (.json) açın; proje adı dosyadan gelir.",
     "Kararlarınız yalnız bu tarayıcıda saklanır; bu tarayıcı dosyaya otomatik kaydedemez (Chrome ve Edge kaydeder). Yedek için Dışa Aktar'dan “Tam yedek” dosyasını indirin.", "<p>", "</p>"),
    ("Proje dosyasını oluştur", "Projeyi başlat", 'onclick="ssCreate()">', "</button>"),
    ("Daha önce kaydettiğiniz proje dosyasını açın. Proje adı ve bütün seçimler dosyadan gelir; bundan sonraki her seçim bu dosyaya otomatik kaydedilir.",
     "Daha önce indirdiğiniz proje dosyasını (.json) yükleyin. Proje adı ve bütün seçimler dosyadan gelir; sonraki seçimler bu dosyaya yazılmaz.", "<p>", "</p>"),
    ("Proje dosyasını aç", "Proje dosyasını yükle", 'onclick="ssOpenFile()">', "</button>"),
    ("Her seçim otomatik kaydedilir", "Seçimler bu tarayıcıda saklanır", "<i>1</i>", "</span>"),
    ("Kararları işaretlemek için bir proje oluşturun ya da kayıtlı proje dosyanızı açın; her seçim bu dosyaya otomatik kaydedilir.",
     "Kararları işaretlemek için bir proje başlatın ya da indirdiğiniz proje dosyasını yükleyin; seçimler yalnız bu tarayıcıda saklanır.", "<b>Proje başlatılmadı.</b> ", "</span>"),
    ("Proje dosyasını aç", "Proje dosyasını yükle", 'onclick="pfImport()">', "</button></span></div>`};\nconst _requireProject"),
]
GUIDE = [  # v26-guide.js
    ('t:"Bu uygulamada proje dosyasını oluşturun"', 't:PF_OK?"Bu uygulamada proje dosyasını oluşturun":"Bu uygulamada projeyi başlatın ve yedeğini alın"'),
    ("<p>Proje dosyası verdiğiniz bütün kararları ve bu kılavuzdaki işaretleri kaydeder; tarayıcı kapansa da kaybolmaz. Proje adını yazıp dosyayı proje klasörünüze kaydedin.</p>",
     "<p>" + k("Proje dosyası verdiğiniz bütün kararları ve bu kılavuzdaki işaretleri kaydeder; tarayıcı kapansa da kaybolmaz. Proje adını yazıp dosyayı proje klasörünüze kaydedin.",
               "Bu tarayıcı dosyaya otomatik kaydedemez (Chrome ve Edge kaydeder); kararlarınız ve bu kılavuzdaki işaretler yalnız bu tarayıcıda saklanır. Proje adını yazın; yedek için Dışa Aktar'dan “Tam yedek” dosyasını indirip proje klasörünüzde saklayın.") + "</p>"),
    ('<span class="gdCnt ok">Proje dosyası hazır</span>', '<span class="gdCnt ok">' + k("Proje dosyası hazır", "Proje başlatıldı") + "</span>"),
    ('link(`data-gd-act="pfile"`,"Proje dosyasını oluştur →")', 'link(`data-gd-act="pfile"`,PF_OK?"Proje dosyasını oluştur →":"Projeyi başlat →")'),
    ("İşaretler proje dosyasına kaydedilir.", k("İşaretler proje dosyasına kaydedilir.", "İşaretler bu tarayıcıda saklanır.")),
]
PAIRS_UX = [(pre + a + post, pre + k(a, b) + post) for a, b, pre, post in UX]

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
    print("v26-ust-sigdir " + ("uygulanmamış" if UNDO else "zaten uygulanmış") + "; değişiklik yok."); sys.exit(0)
if UNDO:
    assert s.count(BLOCK) == 1, "CSS bloğu kaynakla aynı değil"; s = s.replace(BLOCK, "")
else:
    assert s.count(ANCHOR) == 1; s = s.replace(ANCHOR, BLOCK + ANCHOR)
W = [(HTML, swap(s, PAIRS_UX + GUIDE, "HTML"))]
if not NOSRC:
    for f, pairs in (("v26.js", PAIRS_UX), ("v26-guide.js", GUIDE)):
        p = os.path.join(HERE, f); W.append((p, swap(rd(p), pairs, f)))
for p, t in W:
    open(p, "w", encoding="utf-8", newline="").write(t)
print(("geri alındı: " if UNDO else "uygulandı: ") + ", ".join(os.path.basename(p) for p, _ in W))
