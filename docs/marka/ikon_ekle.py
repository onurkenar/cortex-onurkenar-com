#!/usr/bin/env python3
"""Cortex sekme simgesi (2026-12-19, kullanıcının verdiği çizim). Tek kaynak: docs/marka/cortex-ikon.svg (özgün, değiştirilmez).

Kullanım:
  python3 -I docs/marka/ikon_ekle.py <html>          head'e simge satırlarını yazar (tekrar çalıştırılabilir)
  python3 -I docs/marka/ikon_ekle.py <html> --undo   satırları kaldırır (dosya birebir eski hâline döner)
  python3 -I docs/marka/ikon_ekle.py --uret [klasör] favicon.ico (16 + 32, saydam) ve apple-touch-icon.png (180, beyaz dolu
                                                     zemin) üretir; varsayılan yayin/public. Chrome ve ImageMagick ister.

Çizim, renk ve oran aynı kalır; yalnız çevresindeki boşluk kırpılır (VIEW) ve kimlik / boş defs / title çıkarılır.
Head'deki SVG data: URI'dir: dosya file:// ile açılınca da görünür, ek istek yoktur. .ico ve apple-touch-icon yalnız
yayında vardır (kök yol); yerelde tarayıcı SVG'yi kullandığı için onları istemez.
16 px dahil bütün boylarda özgün çizim kullanılır (kullanıcı kararı 2026-12-19); sadeleştirilmiş küçük boy yoktur.
DATA'ya dokunmaz; veri betikleri zincirinin parçası değildir.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(HERE, "cortex-ikon.svg")
VIEW = "104 5 422 422"
APPLE, APPLE_IN = 180, 144  # kare ve içindeki çizim (px): her yanda 18 px boşluk
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
NS = "http://www.w3.org/2000/svg"
LINE = re.compile(r'<link rel="icon" type="image/svg\+xml" href="data:image/svg\+xml,[^"]*">'
                  r'<link rel="icon" href="/favicon\.ico" sizes="32x32"><link rel="apple-touch-icon" href="/apple-touch-icon\.png">')


def svg():
    """Kaynağı okur; yalnız bilinen çizim öğelerini ve özniteliklerini geçirir (beklenmeyen bir şey varsa durur)."""
    r = ET.parse(SRC).getroot()
    ok = {"fill", "stroke", "stroke-width", "x", "y", "width", "height", "rx", "cx", "cy", "r", "d"}

    def out(e):
        tag = e.tag.replace("{%s}" % NS, "")
        if tag in ("title", "defs") and not len(e):
            return ""
        at = {k: v for k, v in e.attrib.items() if k != "id"}
        if tag not in ("g", "rect", "circle", "path") or set(at) - ok:
            sys.exit("HATA: beklenmeyen öğe ya da öznitelik: %s %s" % (tag, sorted(set(at) - ok)))
        a = "<" + tag + "".join(" %s='%s'" % (k, v) for k, v in at.items())
        kids = "".join(out(c) for c in e)
        return a + (">" + kids + "</" + tag + ">" if kids else "/>")
    return "<svg xmlns='%s' viewBox='%s'>%s</svg>" % (NS, VIEW, "".join(out(c) for c in r))


def links():
    uri = urllib.parse.quote(svg(), safe=" '=:/(),.-")
    return ('<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%s">'
            '<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="/apple-touch-icon.png">' % uri)


def head(path, undo):
    s = open(path, encoding="utf-8", newline="").read()
    n = len(LINE.findall(s))
    if n > 1:
        sys.exit("HATA: simge satırı birden çok")
    s = LINE.sub("", s)
    k = s.index("</head>")
    if re.search(r'<link[^>]*rel="[^"]*icon', s[:s.index("<body")]):
        sys.exit("HATA: head'de bu betiğin yazmadığı bir simge satırı var")
    if not undo:
        t = s.index("</title>") + len("</title>")
        if t > k or not LINE.fullmatch(links()):
            sys.exit("HATA: head yapısı beklenen gibi değil")
        s = s[:t] + links() + s[t:]
    open(path, "w", encoding="utf-8", newline="").write(s)
    print("geri alındı" if undo else "uygulandı (%d bayt)" % len(links()))


def shot(body, size, out, tmp, clear):
    h = os.path.join(tmp, "i.html")
    open(h, "w", encoding="utf-8").write("<!doctype html><style>body{margin:0}svg{position:absolute}</style>" + body)
    big = os.path.join(tmp, "b.png")
    if os.path.exists(big):
        os.remove(big)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=600,400", "--user-data-dir=" + os.path.join(tmp, "p"), "--screenshot=" + big]
                   + (["--default-background-color=00000000"] if clear else []) + ["file://" + h], capture_output=True, timeout=90)
    subprocess.run(["magick", big, "-crop", "%dx%d+0+0" % (size, size), "+repage", "-strip"]
                   + (["PNG32:" + out] if clear else ["-alpha", "off", "PNG24:" + out]), check=True)


def uret(dst):
    at = lambda q, w, p=0: q.replace("<svg ", "<svg width='%d' height='%d' style='left:%dpx;top:%dpx' " % (w, w, p, p), 1)
    big = svg()
    tmp = tempfile.mkdtemp()
    try:
        p = [os.path.join(tmp, "%d.png" % n) for n in (16, 32)]
        shot(at(big, 16), 16, p[0], tmp, True)
        shot(at(big, 32), 32, p[1], tmp, True)
        subprocess.run(["magick", *p, os.path.join(dst, "favicon.ico")], check=True)
        bg = "<div style='position:absolute;inset:0;background:#fff'></div>"
        shot(bg + at(big, APPLE_IN, (APPLE - APPLE_IN) // 2), APPLE, os.path.join(dst, "apple-touch-icon.png"), tmp, False)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for f in ("favicon.ico", "apple-touch-icon.png"):
        print(f, os.path.getsize(os.path.join(dst, f)), "bayt")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if "--uret" in sys.argv:
        uret(a[0] if a else os.path.join(ROOT, "yayin", "public"))
    elif len(a) == 1:
        head(a[0], "--undo" in sys.argv)
    else:
        sys.exit(__doc__)
