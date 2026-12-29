# -*- coding: utf-8 -*-
"""Sosyal Paylaşım Kayıtları ek alanları (2026-12-29): platform başına metin / etiket, hesap adresi, Onaylı, Yayınlandı, Süre,
Hukuk görüşü, "Format ve yerleşim".
Kullanım: python3 -I docs/v26/sosyal_alan_ekle.py <html> [--undo] [--no-src]
- <style id="v26-social-plat"> / <script id="v26-social-plat"> ← docs/v26/v26-social-plat.{css,js} (betik v26-social'dan önce;
  varsa yerinde yenilenir).
- v26-social.js (form, özet, doluluk, kayıt, içe aktarma, kural, plan aktarımı) ve v26-legal.js (inceleme listesi: platform metinleri
  taranır, kayıttaki hukuk görüşü sayıma ve aktarıma girer) kaynaklarına ve HTML bloklarına küçük yamalar; her eski metin tam 1 kez.
- --no-src: kaynak dosyalara yazmaz (test kopyası). Tekrar çalıştırılabilir; --undo geri alır.
sosyal_ekle.py / hukuk_ekle.py yeniden çalıştırılırsa yamalı kaynakları yazdıkları için yamalar korunur."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

SOCIAL = [
    # durum rozetleri
    ('<span class="prName">${E(r.title||"Başlıksız paylaşım")}</span>',
     '<span class="prName">${E(r.title||"Başlıksız paylaşım")}</span>${window.SPX?SPX.badges(r):""}'),
    # format ve yerleşim + süre
    ('(h?sel(id,"huni","Huni",h,g("huni")):"")+\n',
     '(h?sel(id,"huni","Huni",h,g("huni")):"")+(window.SPX?SPX.formatExtra(id,r):"")+\n'),
    ('inp(id,"cap","Gönderi metni","lines",g("cap"),null,cap)+inp(id,"tags","Etiketler (#Etiket #Etiket)","text",g("tags"))',
     'inp(id,"cap",window.SPX?"Ortak metin":"Gönderi metni","lines",g("cap"),null,cap)+inp(id,"tags",window.SPX?"Ortak etiketler (#Etiket #Etiket)":"Etiketler (#Etiket #Etiket)","text",g("tags"))'),
    ('["İçerik planı",ip],["Bağlantılar",', '["İçerik planı",ip],...(window.SPX?SPX.sections(id,r):[]),["Bağlantılar",'),
    # doluluk
    ('P.filter(p=>String(r[p]||"").trim()).length',
     'P.filter(p=>String(r[p]||"").trim()||(p==="cap"&&window.SPX&&SPX.allCap(r))).length'),
    # yerinde güncelleme
    ('if(p==="f"){let h=d.querySelector(".spFH");if(h)h.textContent=fmtHint(v)}}',
     'if(p==="f"){let h=d.querySelector(".spFH");if(h)h.textContent=fmtHint(v)}if(window.SPX)SPX.onPut(id,p,d,k)}'),
    # içe aktarma
    ('if(x.dl===true||x.dl==="1")r.dl="1";\n', 'if(x.dl===true||x.dl==="1")r.dl="1";if(window.SPX)SPX.imp(x,r);\n'),
    ('- cta, link (hedef sayfa), tags ("#Etiket #Etiket")', '- cta, link (hedef sayfa), tags ("#Etiket #Etiket")${window.SPX?SPX.promptLines():""}'),
    # kural
    ('bağlantı davranışına göre uyarlanır. ${storyNote()}`}',
     'bağlantı davranışına göre uyarlanır. ${storyNote()}${window.SPX?SPX.rule(S):""}`}'),
    # plan aktarımı
    ('if(r.ozelGun&&og&&og.has(r.ozelGun))o.ozelGun=r.ozelGun;return o})}',
     'if(r.ozelGun&&og&&og.has(r.ozelGun))o.ozelGun=r.ozelGun;if(window.SPX)SPX.mark(o,id);return o})}'),
    ('try{let L=exportList(B);if(L.length)B.paylasimlar=L;', 'try{let L=exportList(B);if(window.SPX)L=SPX.exp(L,B);if(L.length)B.paylasimlar=L;'),
]

LEGAL = [
    ('tx:j(r.title,r.hook,r.cap,r.cta),ref2:r.ref})})}',
     'tx:j(r.title,r.hook,r.cap,r.cta,...(window.SPX?SPX.texts(r):[])),ref2:r.ref,hk:String(r.hukuk||""),hkn:String(r.hukukNot||"")})})}'),
    ('why.unshift(["kapsam","Kapsamda: "+TUR[x.tur],[]]);return ',
     'why.unshift(["kapsam","Kapsamda: "+TUR[x.tur],[]]);if(x.hk&&x.hk!=="yok"&&window.SPX)why.push(["kayit","Kayıtta hukuk görüşü: "+SPX.legalLabel(x.hk),[]]);return '),
    ('function rvBox(f){', 'const done=x=>x.hk==="uygun"||x.hk==="yok";\nfunction rvBox(f){'),
    ('<span class="prPct">${x.why.length} neden</span>',
     '<span class="prPct">${x.why.length} neden${x.hk&&window.SPX?" · "+E(SPX.legalLabel(x.hk)):""}</span>'),
    ('<p><b>${on.length}</b> içerik hukuk incelemesi bekliyor',
     '<p><b>${on.filter(x=>!done(x)).length}</b> içerik hukuk incelemesi bekliyor${on.some(done)?` · ${on.filter(done).length} paylaşımda görüş girilmiş`:""}'),
    ('function prompt(){let L=items().filter(x=>!(st(FV)[x.key]||{}).x),',
     'function prompt(){let L=items().filter(x=>!(st(FV)[x.key]||{}).x&&!done(x)),'),
    ('on=L.filter(x=>!(S[x.key]||{}).x),by=', 'on=L.filter(x=>!(S[x.key]||{}).x&&!done(x)),by='),
    ('let n=items().filter(x=>!(st(FV)[x.key]||{}).x).length;return n?',
     'let n=items().filter(x=>!(st(FV)[x.key]||{}).x&&!done(x)).length;return n?'),
    ('let S=st(FV),L=items().filter(x=>!(S[x.key]||{}).x);if(L.length)',
     'let S=st(FV),L=items().filter(x=>!(S[x.key]||{}).x&&x.hk!=="yok");if(L.length)'),
    ('x.d:today(),durum:"bek",kisi:', 'x.d:today(),durum:{uygun:"uygun",degisiklik:"duzelt"}[x.hk]||"bek",kisi:'),
    ('((S[x.key]||{}).not?" Not: "+S[x.key].not:"")', '((S[x.key]||{}).not?" Not: "+S[x.key].not:"")+(x.hkn?" Kayıt notu: "+x.hkn:"")'),
    ('İnceleme listesi İçerik Planlama\'dan çıkarıldı: ${L.length} içerik “Beklemede”.',
     'İnceleme listesi İçerik Planlama\'dan çıkarıldı: ${L.length} içerik, ${L.filter(x=>!done(x)&&x.hk!=="degisiklik").length} tanesi “Beklemede”.'),
    ('let n=items().filter(x=>!(st(FV)[x.key]||{}).x).length;if(n)L.push',
     'let n=items().filter(x=>!(st(FV)[x.key]||{}).x&&!done(x)).length;if(n)L.push'),
]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def swap(t, pairs, name):
    for a, b in pairs:
        if UNDO:
            a, b = b, a
        # uygulanmışsa: yeni metin tam 1 kez ve (eski metin yeninin parçasıysa ya da hiç yoksa)
        done = t.count(b) == 1 and (a in b or a not in t)
        if done:
            continue
        if t.count(a) != 1:
            sys.exit("HATA (%s): tam 1 kez olmalı (%d): %s" % (name, t.count(a), a[:90]))
        t = t.replace(a, b)
    return t


def block(tag, bid):
    return re.compile(r'<%s id="%s">(.*?)</%s>' % (tag, bid, tag), re.S)


s = read(p)
srcs = {}
for bid, fname, pairs in (("v26-social", "v26-social.js", SOCIAL), ("v26-legal", "v26-legal.js", LEGAL)):
    path = ROOT + "/docs/v26/" + fname
    src = read(path)
    new_src = swap(src, pairs, fname)
    m = list(block("script", bid).finditer(s))
    if len(m) != 1:
        sys.exit("HATA: blok tek olmalı: " + bid)
    body = swap(m[0].group(1), pairs, bid)
    s = s[:m[0].start(1)] + body + s[m[0].end(1):]
    srcs[path] = (src, new_src)

JS = read(ROOT + "/docs/v26/v26-social-plat.js").strip()
CSS = read(ROOT + "/docs/v26/v26-social-plat.css").strip()
for t in (JS, CSS):
    if "</script" in t.lower() or "</style" in t.lower() or "<!--" in t:
        sys.exit("HATA: kaynakta </script, </style ya da <!-- var")
for tag, body, anchor in (("style", CSS, '<style id="v26-mobile">'), ("script", JS, '<script id="v26-social">')):
    new = '<%s id="v26-social-plat">\n%s\n</%s>\n' % (tag, body, tag)
    m = re.search(r'<%s id="v26-social-plat">.*?</%s>\n?' % (tag, tag), s, flags=re.S)
    if m:
        s = s[:m.start()] + ("" if UNDO else new) + s[m.end():]
    elif not UNDO:
        if s.count(anchor) != 1:
            sys.exit("HATA: tek olmalı: " + anchor)
        s = s.replace(anchor, new + anchor)

with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC:
    for path, (old, new) in srcs.items():
        if new != old:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
print("tamam%s · md5 %s · boyut %d" % (" (geri alındı)" if UNDO else "", hashlib.md5(s.encode("utf-8")).hexdigest(), len(s.encode("utf-8"))))
