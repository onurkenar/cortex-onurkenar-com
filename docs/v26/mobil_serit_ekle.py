# -*- coding: utf-8 -*-
"""Dar ekranda üst şerit: "⋯" ve "Dışa Aktar" sabit, sayaçlar kayar (2026-12-30, kullanıcı isteği).

<style id="v26-mobil-serit"> ← docs/v26/v26-mobil-serit.css (v26-mobile stilinden önce),
<script id="v26-mobil-serit"> ← docs/v26/v26-mobil-serit.js (v26-mobile betiğinden önce).
DATA'ya ve var olan bloklara dokunmaz. Tekrar çalıştırılabilir (bloklar yerinde yenilenir); --undo kaldırır.
Sıra bağımsızdır.

Kullanım:  python3 -I docs/v26/mobil_serit_ekle.py <html> [--undo]
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def die(m):
    sys.exit("HATA: " + m)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1 or set(a for a in sys.argv[1:] if a.startswith("--")) - {"--undo"}:
        die("kullanım: mobil_serit_ekle.py <html> [--undo]")
    path, undo = args[0], "--undo" in sys.argv
    t = open(path, encoding="utf-8", newline="").read()
    for tag, ext in (("style", "css"), ("script", "js")):
        src = open(os.path.join(HERE, "v26-mobil-serit." + ext), encoding="utf-8").read()
        if "</script" in src.lower() or "</style" in src.lower() or "<!--" in src:
            die("kaynakta </script, </style ya da <!-- var")
        anchor, head = '<%s id="v26-mobile">' % tag, '<%s id="v26-mobil-serit">' % tag
        if t.count(anchor) != 1:
            die("tek olmalı: " + anchor)
        n = t.count(head)
        if n > 1:
            die("%s %d kez geçiyor" % (head, n))
        block = head + "\n" + src.strip("\n") + "\n</%s>\n" % tag
        pat = re.compile(re.escape(head) + r".*?</%s>\n" % tag, re.S)
        if undo:
            if n:
                t = pat.sub(lambda m: "", t, count=1)
        elif n:
            t = pat.sub(lambda m: block, t, count=1)
        else:
            t = t.replace(anchor, block + anchor)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(t)
    print("mobil-serit: %s · md5 %s" % ("geri alındı" if undo else "uygulandı", hashlib.md5(t.encode("utf-8")).hexdigest()))


main()
