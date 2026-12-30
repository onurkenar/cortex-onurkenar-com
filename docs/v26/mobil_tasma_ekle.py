# -*- coding: utf-8 -*-
"""Dar ekranda yatay taşma düzeltmesi (2026-12-30, kullanıcı isteği).

<style id="v26-mobil-tasma"> ← docs/v26/v26-mobil-tasma.css, v26-mobile stilinden önce. Yalnız CSS;
DATA'ya, betiklere ve kural metnine dokunmaz. Tekrar çalıştırılabilir (blok yerinde yenilenir); --undo kaldırır.
Sıra bağımsızdır.

Kullanım:  python3 -I docs/v26/mobil_tasma_ekle.py <html> [--undo]
"""
import hashlib
import os
import re
import sys

A = '<style id="v26-mobile">'
B = '<style id="v26-mobil-tasma">'


def die(m):
    sys.exit("HATA: " + m)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1 or set(a for a in sys.argv[1:] if a.startswith("--")) - {"--undo"}:
        die("kullanım: mobil_tasma_ekle.py <html> [--undo]")
    path, undo = args[0], "--undo" in sys.argv
    css = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "v26-mobil-tasma.css"), encoding="utf-8").read()
    if "</style" in css or "</script" in css or "<!--" in css:
        die("CSS'te yasak dizgi")
    t = open(path, encoding="utf-8", newline="").read()
    if t.count(A) != 1:
        die("v26-mobile stili %d kez geçiyor" % t.count(A))
    n = t.count(B)
    if n > 1:
        die("v26-mobil-tasma %d kez geçiyor" % n)
    block = B + css + "</style>\n"
    pat = re.compile(re.escape(B) + r".*?</style>\n", re.S)
    if undo:
        if n:
            t = pat.sub(lambda m: "", t, count=1)
    elif n:
        t = pat.sub(lambda m: block, t, count=1)
    else:
        t = t.replace(A, block + A)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(t)
    print("mobil-tasma: %s · md5 %s" % ("geri alındı" if undo else "uygulandı", hashlib.md5(t.encode("utf-8")).hexdigest()))


main()
