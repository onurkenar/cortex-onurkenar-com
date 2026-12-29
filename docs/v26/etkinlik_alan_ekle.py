# -*- coding: utf-8 -*-
"""Etkinlik Kayıtları ek alanları (2026-12-29): katılım / oturum kaydı bağlantısı ve üç çıkarım, aktivite başına Yapıldı / Süre /
Hukuk durumu, süzgeç, "Tarihi geçti" ve metin–tarih uyarısı, kalan gün durumu.
Kullanım: python3 -I docs/v26/etkinlik_alan_ekle.py <html> [--undo] [--no-src]
- <style id="v26-events-plus"> / <script id="v26-events-plus"> ← docs/v26/v26-events-plus.{css,js} (betik v26-events'ten önce).
- v26-events.js ve v26-legal.js kaynaklarına ve HTML bloklarına küçük yamalar; her eski metin tam 1 kez.
- Sıra: sosyal_alan_ekle.py'DEN SONRA uygulanır (v26-legal'deki sosyal yamasının üstüne kurulur), geri almada ondan ÖNCE.
- --no-src: kaynak dosyalara yazmaz (test kopyası). Tekrar çalıştırılabilir.
etkinlik_ekle.py / hukuk_ekle.py yeniden çalıştırılırsa yamalı kaynakları yazdıkları için yamalar korunur."""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
UNDO, NOSRC = "--undo" in sys.argv, "--no-src" in sys.argv
p = [a for a in sys.argv[1:] if not a.startswith("--")][0]

EVENTS = [
    ('["Program ve içerik",prg],', '["Program ve içerik",prg],...(window.ETX?[["Bağlantılar ve çıkarımlar",ETX.links(id,r)]]:[]),'),
    ('data-aid="${E(a.aid)}"><code class="prPath" title=', 'data-aid="${E(a.aid)}"${window.ETX&&!ETX.match(id,r,a)?" hidden":""}><code class="prPath" title='),
    ('· ${E(a.aid)}</small></span>`+', '· ${E(a.aid)}</small>${window.ETX?ETX.flags(r,a):""}</span>`+'),
    ('${q([id,a.aid])}>Çıkar</button></span></li>`;', '${q([id,a.aid])}>Çıkar</button></span>${window.ETX?ETX.prog(id,r,a):""}</li>`;'),
    ('plan dosyasında, şablonun Etkinlikler sekmesinde açılır.</p><ul class="etAL">${on.map(row).join("")}</ul>`+',
     'plan dosyasında, şablonun Etkinlikler sekmesinde açılır.</p>${window.ETX?ETX.bar(id,r,on):""}<ul class="etAL">${on.map(row).join("")}</ul>`+'),
    ('<span class="prChip etN">${n} aktivite</span>', '<span class="prChip etN">${n} aktivite</span>${window.ETX?ETX.head(id,r):""}'),
    ('let w=d.querySelector(".etW");if(w)w.textContent=warn(S[id]).join(" ");',
     'let w=d.querySelector(".etW");if(w)w.textContent=warn(S[id]).join(" ");if(window.ETX)ETX.onPut(id,p,d);'),
    ('if(li)li.classList.toggle("etEd",!!(O[aid]&&(O[aid].d||O[aid].t||O[aid].s)))}',
     'if(li)li.classList.toggle("etEd",!!(O[aid]&&(O[aid].d||O[aid].t||O[aid].s)));if(window.ETX)ETX.onAct(id,aid)}'),
    ('let [id,aid]=JSON.parse(t.dataset.r),v=t.value.trim();', 'let [id,aid]=JSON.parse(t.dataset.r),v=t.type==="checkbox"?(t.checked?"1":""):t.value.trim();'),
    ('if(t.dataset.a==="t"&&v&&!TRE.test(v))return;', 'if(t.dataset.a==="t"&&v&&!TRE.test(v))return;if(window.ETX&&!ETX.valid(t,v))return;'),
    ('Kayıtlar plan dosyasının Etkinlikler bölümüne aktarılır.`}', 'Kayıtlar plan dosyasının Etkinlikler bölümüne aktarılır.${window.ETX?ETX.rule(S,ids):""}`}'),
    # süre / not kutusunda yeniden çizim yok: hatalı yazılan değer kutuda (kırmızı çerçeveyle) kalsın
    ('else if(t.dataset.a){let [id]=JSON.parse(t.dataset.r);setTimeout', 'else if(t.dataset.a&&t.dataset.a!=="sure"&&t.dataset.a!=="hnot"){let [id]=JSON.parse(t.dataset.r);setTimeout'),
    ('if(L.length)B.etkinlikler.liste=L}', 'if(L.length){B.etkinlikler.liste=L;if(window.ETX)ETX.plan(B,L)}}'),
]

LEGAL = [
    ('tx:j(r.ad,r.ozet,r.ucret,r.sunulanlar,r.notlar)})})}',
     'tx:j(r.ad,r.ozet,r.ucret,r.sunulanlar,r.notlar)})});if(window.ETX)o.push(...ETX.legalItems())}'),
    ('"Kayıtta hukuk görüşü: "+SPX.legalLabel(x.hk)', '"Kayıtta hukuk görüşü: "+(x.hkl||SPX.legalLabel(x.hk))'),
    ('" · "+E(SPX.legalLabel(x.hk))', '" · "+E(x.hkl||SPX.legalLabel(x.hk))'),
    ('const done=x=>x.hk==="uygun"||x.hk==="yok";', 'const done=x=>x.hk==="uygun"||x.hk==="yok"||x.hk==="sartli";'),
    ('paylaşımda görüş girilmiş', 'kayıtta görüş girilmiş'),
    ('durum:{uygun:"uygun",degisiklik:"duzelt"}[x.hk]||"bek"', 'durum:{uygun:"uygun",degisiklik:"duzelt",inc:"inc",sartli:"sartli",duzelt:"duzelt",red:"red"}[x.hk]||"bek"'),
    ('${L.filter(x=>!done(x)&&x.hk!=="degisiklik").length} tanesi “Beklemede”', '${L.filter(x=>!x.hk||x.hk==="bek"||x.hk==="bekliyor").length} tanesi “Beklemede”'),
]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def swap(t, pairs, name):
    for a, b in pairs:
        if UNDO:
            a, b = b, a
        done = t.count(b) == 1 and (a in b or a not in t)
        if done:
            continue
        if t.count(a) != 1:
            sys.exit("HATA (%s): tam 1 kez olmalı (%d): %s" % (name, t.count(a), a[:90]))
        t = t.replace(a, b)
    return t


s = read(p)
srcs = {}
for bid, fname, pairs in (("v26-events", "v26-events.js", EVENTS), ("v26-legal", "v26-legal.js", LEGAL)):
    path = ROOT + "/docs/v26/" + fname
    src = read(path)
    new_src = swap(src, pairs, fname)
    m = list(re.finditer(r'<script id="%s">(.*?)</script>' % bid, s, flags=re.S))
    if len(m) != 1:
        sys.exit("HATA: blok tek olmalı: " + bid)
    body = swap(m[0].group(1), pairs, bid)
    s = s[:m[0].start(1)] + body + s[m[0].end(1):]
    srcs[path] = (src, new_src)

JS = read(ROOT + "/docs/v26/v26-events-plus.js").strip()
CSS = read(ROOT + "/docs/v26/v26-events-plus.css").strip()
for t in (JS, CSS):
    if "</script" in t.lower() or "</style" in t.lower() or "<!--" in t:
        sys.exit("HATA: kaynakta </script, </style ya da <!-- var")
# stil v26-events stilinden SONRA gelmeli (ızgara satırlarını ezer)
for tag, body, anchor in (("style", CSS, '<style id="v26-mobile">'), ("script", JS, '<script id="v26-events">')):
    new = '<%s id="v26-events-plus">\n%s\n</%s>\n' % (tag, body, tag)
    m = re.search(r'<%s id="v26-events-plus">.*?</%s>\n?' % (tag, tag), s, flags=re.S)
    if m:
        s = s[:m.start()] + ("" if UNDO else new) + s[m.end():]
    elif not UNDO:
        if s.count(anchor) != 1:
            sys.exit("HATA: tek olmalı: " + anchor)
        s = s.replace(anchor, new + anchor)
if not UNDO and s.index('<style id="v26-events-plus">') < s.index('<style id="v26-events">'):
    sys.exit("HATA: v26-events-plus stili v26-events'ten sonra olmalı")

with open(p, "w", encoding="utf-8") as f:
    f.write(s)
if not NOSRC:
    for path, (old, new) in srcs.items():
        if new != old:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
print("tamam%s · md5 %s · boyut %d" % (" (geri alındı)" if UNDO else "", hashlib.md5(s.encode("utf-8")).hexdigest(), len(s.encode("utf-8"))))
