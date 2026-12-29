#!/usr/bin/env python3
"""Ürün ve Hizmet Kayıtları'na (ip_products) ürün / hizmet kodu (SKU) kutusu (2026-12-29, kullanıcı isteği).

Kayıt formunun en üstüne, "Sayfa alanları ve CTA" bölümünden önce tek satırlık "Ürün / hizmet kodu (SKU)" kutusu; anahtar
state.ip_products[kalem].kod. Kod, kayıt kuralında "Kod: …" olarak yazılır (Proje Kuralları ve Claude promptu). Doluluk
yüzdesine, plan dosyasına ve rp_prod_map (araç kimlikleri) kararına girmez. DATA değişmez; eski kayıtlar aynen okunur.

Kod: v26-products.{js,css} (hem HTML bloğu hem docs/v26 kaynağı; eski metinlerin her biri tam 1 kez bulunmalı).
Kullanım:  python3 -I docs/v26/sku_ekle.py <html> [--undo] [--no-src]
Zincirde sıra bağımlılığı yoktur (urun_ana_liste_ekle.py'nin değiştirdiği parçalara dokunmaz). Tekrar çalıştırılabilir.
--no-src: yalnız HTML (test kopyası); docs/v26 kaynaklarına yazmaz.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "v26-products"

# (kaynak dosya, HTML bloğu etiketi, eski metin, yeni metin)
CODE = [
    ("v26-products.js", "script",
     ''' return secs.map(([t,h])=>`<fieldset class="prSec"><legend>${E(t)}</legend>${h}</fieldset>`).join("")}''',
     ''' let kod=`<div class="prKod">${inp(k,"kod","Ürün / hizmet kodu (SKU)","text",g("kod"),null,"ör. ABC-1024")}</div>`;
 return kod+secs.map(([t,h])=>`<fieldset class="prSec"><legend>${E(t)}</legend>${h}</fieldset>`).join("")}'''),
    ("v26-products.js", "script",
     '''return `${x.ad} (${t}${x.yol?", "+x.yol:""})`});''',
     '''let kod=String(r.kod||"").replace(/\\s+/g," ").trim();return `${x.ad} (${t}${x.yol?", "+x.yol:""}${kod?", Kod: "+kod:""})`});'''),
    ("v26-products.js", "script",
     '''if(t.dataset.k==="kat"){let d=''',
     '''if(t.dataset.k==="kod"){let f=FI[FID],r=rule(f),b=document.querySelector(`.field[data-field-id="${FID}"] .rule`);if(b&&r)b.innerHTML="<b>BU SEÇİMDEN OLUŞAN KURAL</b>"+E(r);else if(b)b.remove();else refreshRule(f)}
  if(t.dataset.k==="kat"){let d='''),
    ("v26-products.css", "style",
     ".prF .control{max-width:none;width:100%;box-sizing:border-box}\n",
     ".prF .control{max-width:none;width:100%;box-sizing:border-box}\n.prKod{max-width:420px}\n"),
]


def die(m):
    sys.exit("HATA: " + m)


def swap(t, old, new, undo, what):
    """old → new (undo'da tersi); zaten istenen durumdaysa dokunmaz."""
    a, b = (new, old) if undo else (old, new)
    done = t.count(b) == 1 and (a in b or a not in t)  # a in b: yeni metin eskisini içeriyor (CSS satır eki)
    if done:
        return t
    if t.count(a) != 1:
        die("%s: %d eşleşme: %s" % (what, t.count(a), a[:70]))
    return t.replace(a, b)


def main():
    if len(sys.argv) < 2:
        die("kullanım: sku_ekle.py <html> [--undo] [--no-src]")
    path, undo, nosrc = sys.argv[1], "--undo" in sys.argv, "--no-src" in sys.argv
    t = open(path, encoding="utf-8").read()
    src = {}
    for f, tag, old, new in CODE:
        m = list(re.finditer(r'<%s id="%s">\n.*?</%s>\n' % (tag, NAME, tag), t, re.S))
        if len(m) != 1:
            die("blok bir kez bulunmalı: <%s id=%s>" % (tag, NAME))
        a, b = m[0].span()
        t = t[:a] + swap(t[a:b], old, new, undo, "HTML " + f) + t[b:]
        if not nosrc:
            p = os.path.join(HERE, f)
            src[p] = swap(src.get(p) or open(p, encoding="utf-8").read(), old, new, undo, "kaynak " + f)
    open(path, "w", encoding="utf-8").write(t)
    for p, s in src.items():
        open(p, "w", encoding="utf-8").write(s)
    print("sku: %s · kaynak: %d" % ("geri alındı" if undo else "uygulandı", len(src)))


if __name__ == "__main__":
    main()
