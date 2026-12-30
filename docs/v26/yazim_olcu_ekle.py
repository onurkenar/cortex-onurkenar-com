# -*- coding: utf-8 -*-
"""Sayfa metinlerinde yazım kuralları ve ölçü uyarıları (2026-12-30, kullanıcı isteği).

<style id="v26-yazim"> ← v26-yazim.css (v26-mobile stilinden önce), <script id="v26-yazim"> ← v26-yazim.js (v26-area-dash'ten
önce). Ayrıca üç istem satırına yazım kuralını ekler (karar istemi, toplu istem, blog planı istemi). DATA'ya dokunmaz.
v26-fieldtools, v26-blog ve v26-products'tan sonra uygulanır; geri almada onlardan önce --undo. Tekrar çalıştırılabilir.

Kullanım:  python3 -I docs/v26/yazim_olcu_ekle.py <html> [--undo]
"""
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BLOCKS = [("style", "v26-yazim.css", '<style id="v26-mobile">'),
          ("script", "v26-yazim.js", '<script id="v26-area-dash">')]
NOW = 'L.push("Şu an: "+(v||"karar verilmedi"));'
# (ad, eski, yeni) — her eski metin tam bir kez geçmeli
P = [
    ("karar istemi", NOW + "\n let n=noteTxt(id);",
     NOW + "if(window.YW&&YW.prompt(id))L.push(YW.prompt(id));\n let n=noteTxt(id);"),
    ("toplu istem", NOW + "\n let n=noteTxt(f.id);",
     NOW + "if(window.YW&&YW.prompt(f.id))L.push(YW.prompt(f.id));\n let n=noteTxt(f.id);"),
    ("blog istemi", "- yayinAdres ve gorselUrl alanlarını yazma",
     '${window.YW?"- "+window.YW.prompt("ip_blogs")+"\\n":""}- yayinAdres ve gorselUrl alanlarını yazma'),
]


def die(m):
    sys.exit("HATA: " + m)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1 or set(a for a in sys.argv[1:] if a.startswith("--")) - {"--undo"}:
        die("kullanım: yazim_olcu_ekle.py <html> [--undo]")
    path, undo = args[0], "--undo" in sys.argv
    t = open(path, encoding="utf-8", newline="").read()
    for tag, name, anchor in BLOCKS:
        src = open(os.path.join(HERE, name), encoding="utf-8").read()
        if "</style" in src or "</script" in src or "<!--" in src:
            die(name + ": yasak dizgi")
        head = '<%s id="v26-yazim">' % tag
        block = head + "\n" + src + "</%s>\n" % tag
        pat = re.compile(re.escape(head) + r".*?</%s>\n" % tag, re.S)
        n = t.count(head)
        if n > 1 or t.count(anchor) != 1:
            die("%s: blok %d, çapa %d" % (name, n, t.count(anchor)))
        if undo:
            t = pat.sub(lambda m: "", t, count=1) if n else t
        elif n:
            t = pat.sub(lambda m: block, t, count=1)
        else:
            t = t.replace(anchor, block + anchor)
    for ad, old, new in P:
        if t.count(new) == 1:
            if undo:
                t = t.replace(new, old)
            continue
        if t.count(old) != 1:
            die("%s: beklenen metin %d kez geçiyor" % (ad, t.count(old)))
        if not undo:
            t = t.replace(old, new)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(t)
    print("yazim-olcu: %s · md5 %s" % ("geri alındı" if undo else "uygulandı", hashlib.md5(t.encode("utf-8")).hexdigest()))


main()
