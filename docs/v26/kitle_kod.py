#!/usr/bin/env python3
"""10. Satış — B2C Tüketici Hedef Profili ve kitleye göre görünürlük (2026-12-16), KOD tarafı. Veri: docs/v26/kitle_ekle.py.
Kaynak dosyalara ve HTML'e aynı birebir değişiklikleri uygular (her eski metin tam 1 kez); <script id="v26-kitle">
(docs/v26/v26-kitle.js) v26-area-dash betiğinden önce, <style id="v26-kitle-css"> (docs/v26/v26-kitle.css) v26-mobile stilinden
önce eklenir / yenilenir. --undo hepsini geri alır.
 - v26-overlap.js: OV_REL — si_b2c_criteria ↔ mk_audience / mk_personas / mk_income ("İlgili kararlar" kartı, yalnız görünüm),
   si_committee ↔ mk_b2b_roles / mk_b2b_process, si_b2c_scoring ↔ si_b2c_signals (taşınan sinyal kararı).
 - v26-sales.js: secRules(sid, ex) dışlama listesi; B2B hesap araştırma promptundaki SATIN ALMA SİNYALLERİ yalnız kurumsal
   sinyaller (tüketici sinyalleri 2026-12-16'dan beri aynı bölümde); Satış Oyun Kitabı "İdeal müşteri profili ve segmentler"
   bloğuna Tüketici Hedef Profili kuralları.
 - v26-rivals.js: eksikler listesindeki "Adaylar" bağlantısı yalnız Potansiyel Müşteri Adayları kararı görünürken (gizli karara
   giden çıkmaz bağlantı olmasın).
Kullanım: python3 -I docs/v26/kitle_kod.py web-proje-gelistirme.html [--undo] [--html-only]"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
HTML_ONLY = "--html-only" in sys.argv
path = args[0] if args else "web-proje-gelistirme.html"

R = []
def add(f, old, new): R.append((f, old, new))

add("v26-overlap.js",
 ' ["mk_listen_report","vp_aw_metrics","Marka anmaları ve ses payı"],',
 ' ["si_b2c_criteria","mk_audience","Kitle notları ve persona açıklaması"],["si_b2c_criteria","mk_personas","Persona sayısı (segment adları persona adlarıyla aynı)"],["si_b2c_criteria","mk_income","Gelir / fiyat segmenti"],\n'
 ' ["si_committee","mk_b2b_roles","Karar verici rolleri"],["si_committee","mk_b2b_process","Satın alma süreci"],["si_b2c_scoring","si_b2c_signals","Tüketici satın alma sinyalleri ve ilgi puanı"],\n'
 ' ["mk_listen_report","vp_aw_metrics","Marka anmaları ve ses payı"],')
add("v26-sales.js",
 'function secRules(sid){return (FI&&Object.values(FI)||[]).filter(f=>f.section===sid&&shown(f)',
 'function secRules(sid,ex){return (FI&&Object.values(FI)||[]).filter(f=>f.section===sid&&!(ex&&ex.includes(f.id))&&shown(f)')
add("v26-sales.js",
 ' secRules("si_signals").length?"SATIN ALMA SİNYALLERİ\\n"+secRules("si_signals").map(x=>"- "+x).join("\\n")+"\\n":"",',
 ' secRules("si_signals",B2C_SIG).length?"SATIN ALMA SİNYALLERİ\\n"+secRules("si_signals",B2C_SIG).map(x=>"- "+x).join("\\n")+"\\n":"",')
add("v26-sales.js",
 'function secRules(sid,ex){',
 'const B2C_SIG=["si_b2c_signals","si_b2c_signal_sources","si_b2c_signal_sla"];\nfunction secRules(sid,ex){')
add("v26-sales.js",
 '  if(p==="segments")blk("İdeal müşteri profili ve segmentler",secRules("si_icp"));',
 '  if(p==="segments")blk("İdeal müşteri profili ve segmentler",[...secRules("si_icp"),...secRules("si_b2c_icp")]);')
add("v26-rivals.js",
 ' let D=st(FD),bad=Object.keys(D).filter(',
 ' let D=shown(FI[FD])?st(FD):{},bad=Object.keys(D).filter(')

def rd(fn):
    t = open(os.path.join(HERE, fn), encoding="utf-8").read().strip()
    assert "</script" not in t.lower() and "<!--" not in t and "</style" not in t.lower()
    return t
def blocks():
    return (f'<script id="v26-kitle">\n{rd("v26-kitle.js")}\n</script>\n', f'<style id="v26-kitle-css">\n{rd("v26-kitle.css")}\n</style>\n')
def sub(text, old, new, where):
    a, b = (new, old) if UNDO else (old, new)
    if text.count(b) == 1 and text.count(a) == b.count(a):
        return text
    assert text.count(a) == 1, (where, a[:80], text.count(a))
    return text.replace(a, b)

if not HTML_ONLY:
    for fn in sorted({f for f, _, _ in R}):
        p = os.path.join(HERE, fn)
        t = open(p, encoding="utf-8").read()
        for f, o, n in (R if not UNDO else list(reversed(R))):
            if f == fn:
                t = sub(t, o, n, fn)
        open(p, "w", encoding="utf-8").write(t)
h = open(path, encoding="utf-8").read()
i = h.index("const DATA=")
j = h.index("\n", i)
head, data, tail = h[:i], h[i:j], h[j:]
rest = head + "\x00DATA\x00" + tail
for f, o, n in (R if not UNDO else list(reversed(R))):
    rest = sub(rest, o, n, "html:" + f)
js, css = blocks()
for pat, anchor, b in ((re.compile(r'<script id="v26-kitle">.*?</script>\n', re.S), '<script id="v26-area-dash">', js),
                       (re.compile(r'<style id="v26-kitle-css">.*?</style>\n', re.S), '<style id="v26-mobile">', css)):
    found = pat.findall(rest)
    assert len(found) <= 1
    if UNDO:
        rest = pat.sub("", rest)
    elif found:
        rest = pat.sub(lambda m: b, rest)
    else:
        assert rest.count(anchor) == 1, anchor
        rest = rest.replace(anchor, b + anchor)
head, tail = rest.split("\x00DATA\x00")
open(path, "w", encoding="utf-8").write(head + data + tail)
print("kod geri alındı" if UNDO else "kod uygulandı")
