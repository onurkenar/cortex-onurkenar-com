#!/usr/bin/env python3
"""Hedef arama motorları — kod yamaları (2026-12-15; veri katmanı seo_motor_ekle.py).

  v26-ids.js       Seznam doğrulama etiketi (seznam-wmt) DM_VER'e; Yandex Metrica izin satırı (yalnız analitik izniyle,
                   Webvisor'da ym-disable-keys / ym-hide-content)
  v26-transfer.js  Yurt dışı aktarım rehberine Yandex Metrica (Türkiye / KVKK hükmü yok — 2026-12-15'te koşullar, DPA ve
                   Türkiye gizlilik politikası kontrol edildi)
  v26-seo-related.js  İlgili kararlar kartına "Yapay Zekâ › Microsoft Copilot ve Bing" grubu (Teknik SEO ve SEO dashboard'u)

Her yama hem docs/v26 kaynağına hem HTML'deki bloğa uygulanır (tam eşleşme, sayı denetimi); tekrar çalıştırılabilir.
Kullanım: python3 -I docs/v26/seo_motor_kod.py web-proje-gelistirme.html [--undo]
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = []


def add(src, old, new):
    P.append((src, old, new))


add("v26-ids.js", '["yandex_verify","yandex-verification"],',
    '["yandex_verify","yandex-verification"],["seznam_verify","seznam-wmt"],')
add("v26-ids.js", 'hotjar:an.includes("Hotjar")||!!id("hotjar")}}',
    'hotjar:an.includes("Hotjar")||!!id("hotjar"),ym:an.includes("Yandex Metrica")||!!id("yandex_metrica")}}')
HJ = 'if(U.hotjar)L.push("Hotjar"+(id("hotjar")?" ("+id("hotjar")+")":"")+": yalnız analitik izni verilince yüklenir.");'
add("v26-ids.js", HJ,
    HJ + '\n  if(U.ym)L.push("Yandex Metrica"+(id("yandex_metrica")?" (sayaç "+id("yandex_metrica")+")":"")+": yalnız analitik izni '
         'verilince yüklenir; Webvisor (oturum kaydı) açıksa kişisel veri girilen alanlara ym-disable-keys, kişisel veri gösteren '
         'öğelere ym-hide-content sınıfı verilir (https://yandex.com/support/metrica/en/webvisor/settings).");')
TR = ' {k:"hotjar",ad:"Hotjar",re:/hotjar/i,on:()=>has("analytics_tool","Hotjar"),tr:"yok",act:NO,url:""},'
add("v26-transfer.js", TR,
    TR + '\n {k:"yandex_metrica",ad:"Yandex Metrica",re:/yandex|metri[ck]a/i,on:()=>has("analytics_tool","Yandex Metrica"),tr:"yok",'
         'act:NO+" Türkiye\'deki müşteriler için sözleşen taraf Yandex\'in İstanbul\'daki şirketidir; Metrica koşullarında ve veri '
         'işleme sözleşmesinde verinin saklandığı ülke yazmaz, Yandex\'in Türkiye gizlilik politikası Rusya dahil üçüncü ülkelere '
         'aktarımdan söz eder.",url:"https://yandex.com/legal/metrica_agreement/en/"},')
GSC = (' {k:"gsc",t:"Google › Search Console",why:"Site doğrulama, site haritası gönderimi, dizine ekleme ve arama performansı; '
       'Google hesaplarıyla birlikte kurulur.",ids:()=>secIds("gg_gsc")},')
add("v26-seo-related.js", GSC,
    GSC + '\n {k:"microsoft",t:"Yapay Zekâ › Microsoft Copilot ve Bing",why:"Bing Webmaster Tools, IndexNow ve Bing Places; '
          'Copilot görünürlüğüyle birlikte kurulduğu için Yapay Zekâ menüsünde.",ids:()=>["yz_microsoft"]},')
add("v26-seo-related.js", 'const SEC_REL={seo:["hreflang","gsc"],', 'const SEC_REL={seo:["hreflang","gsc","microsoft"],')


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    path = args[0] if args else "web-proje-gelistirme.html"
    rev = "--undo" in sys.argv
    html = open(path, encoding="utf-8").read()
    i = html.index("const DATA=")
    j = html.index("\n", i)
    head, data, tail = html[:i], html[i:j], html[j:]
    srcs, done, skip = {}, 0, 0
    for src, old, new in (reversed(P) if rev else P):
        if rev:
            old, new = new, old
        rest = head + tail
        sp = os.path.join(HERE, src)
        t = srcs.get(sp) or open(sp, encoding="utf-8").read()
        if (not rev and new in rest) or (rev and old not in rest):
            skip += 1
            continue
        assert rest.count(old) == 1, f"HTML: {rest.count(old)} ≠ 1: {old[:90]}"
        assert old not in data
        if old in head:
            head = head.replace(old, new)
        else:
            tail = tail.replace(old, new)
        # kaynak önceki çalıştırmada (ör. test kopyasında) yamandıysa dokunma; yeni metin eskiyi içerebilir (sona ekleme)
        if (old in t) if rev else (new not in t):
            assert t.count(old) == 1, f"{src}: {t.count(old)} ≠ 1: {old[:90]}"
            srcs[sp] = t.replace(old, new)
        done += 1
    for sp, t in srcs.items():
        assert "</script" not in t and "<!--" not in t
        open(sp, "w", encoding="utf-8").write(t)
    open(path, "w", encoding="utf-8").write(head + data + tail)
    print(f"{'geri alındı' if rev else 'uygulandı'}: {done}, atlandı: {skip}, kaynak dosya: {len(srcs)}")


if __name__ == "__main__":
    main()
