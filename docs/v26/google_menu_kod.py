#!/usr/bin/env python3
"""5. Google menüsü — kod yamaları (2026-12-15; veri tarafı google_menu_ekle.py, yapı meta_menu_kod.py'nin eşi).

NAVS(), modOwn / fieldsIn / secOf / kindOf (KIND'e göre) genel mekanizmaları meta_menu_kod.py'de kuruldu; burada yalnız Google:
- ggRuleGroups (GOOGLE SERVİSLERİ KURULUMU, Google talimatı, googleSetup) KIND'e göre: Pazarlama › Google Ads kuralları
  Pazarlama'da kalır, Google kurulum talimatında tekrar etmez.
- Kılavuzun Google adımı KIND google; Yapılacaklar'da 5. Google grup başlıkları (GRP) ve menü sırası (NAVS).
- Menü başlığı "Google" (6. Meta'daki gibi; yalnız menü / gezinme etiketleri — Proje Kuralları başlığı "Google Servisleri",
  GOOGLE SERVİSLERİ KURULUMU, JSON partName ve paket adları değişmez).
Ana betik yalnız HTML'de; v26 blokları hem kaynakta (docs/v26/*.js) hem HTML'de aynı metinle yamanır.
Tekrar çalıştırılırsa yeni metin zaten varsa o madde atlanır. meta_menu_kod.py'den SONRA çalıştırın.
Kullanım: python3 -I docs/v26/google_menu_kod.py web-proje-gelistirme.html
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = []  # (kaynak dosya ya da None, eski, yeni, beklenen sayı)


def add(src, old, new, n=1, later=()):
    P.append((src, old, new, n, later))


# ---- ana betik (yalnız HTML) ----
add(None, 'function ggRuleGroups(){return areaS("google")', 'function ggRuleGroups(){return S.filter(s=>KIND(s)==="google")')
add(None, 'AREA_LB={marketing:"Pazarlama",audit:"SEO",google:"Google Servisleri",meta:"Meta"', 'AREA_LB={marketing:"Pazarlama",audit:"SEO",google:"Google",meta:"Meta"')
add(None, 'ca==="google"?"Pazarlama › Google Servisleri"', 'ca==="google"?"Google"')
add(None, '<button id="sideGoogleBtn" type="button" class="sideSubBtn">Google Servisleri</button>', '<button id="sideGoogleBtn" type="button" class="sideSubBtn">Google</button>')
add(None, '(AREA(s)==="marketing"||AREA(s)==="google"||AREA(s)==="ai"?"Pazarlama · ":AREA(s)==="audit"?"SEO · ":AREA(s)==="meta"?"Meta · ":"")',
    '(AREA(s)==="marketing"||AREA(s)==="ai"?"Pazarlama · ":AREA(s)==="audit"?"SEO · ":AREA(s)==="meta"?"Meta · ":AREA(s)==="google"?"Google · ":"")',
    later=('AREA(s)==="meta"?"Meta · ":AREA(s)==="google"?"Google · ":AREA(s)==="dataplan"?',))  # Yıllık plan oturumu genişletti
add(None, '(g.a==="marketing"||g.a==="google"||g.a==="ai"?"Pazarlama · ":g.a==="meta"?"Meta · ":"")',
    '(g.a==="marketing"||g.a==="ai"?"Pazarlama · ":g.a==="meta"?"Meta · ":g.a==="google"?"Google · ":"")',
    later=('g.a==="meta"?"Meta · ":g.a==="google"?"Google · ":g.a==="dataplan"?',))
add(None, '["marketing","Pazarlama Kararları"],["audit","SEO"],["google","Google Servisleri"],["meta","Meta"]',
    '["marketing","Pazarlama Kararları"],["audit","SEO"],["google","Google"],["meta","Meta"]')
add(None, 'mod("Google Servisleri",', 'mod("Google",')

# ---- v26 blokları (kaynak + HTML) ----
add(("v26-todo.js", "v26-downloads.js"), '["marketing","Pazarlama"],["audit","SEO"],["google","Google Servisleri"],["meta","Meta"]',
    '["marketing","Pazarlama"],["audit","SEO"],["google","Google"],["meta","Meta"]', 2)
add("v26-guide.js", 'decLeaf("svc-google","Google Servisleri kararları",cnt(inArea("google"))', 'decLeaf("svc-google","Google kararları",cnt(s=>KIND(s)==="google")')
# 2026-12-15: 12. Yıllık plan oturumu bu iki satırı "dataplan" ile genişletti; o sürüm varsa madde uygulanmış sayılır (later).
add("v26-todo.js", 'a==="marketing"?s.group:(a==="audit"||a==="meta")?GRP(s):"");', 'a==="marketing"?s.group:(a==="audit"||a==="meta"||a==="google")?GRP(s):"");',
    later=('a==="marketing"?s.group:(a==="audit"||a==="meta"||a==="google"||a==="dataplan")?GRP(s):"");',))
add("v26-todo.js",
    ' /* 2026-12-15: 6. Meta menü sırası (NAVS) */ if(by.meta&&typeof NAVS==="function"){let ix={};NAVS().forEach((s,i)=>ix[s.id]=i);'
    'let c=(x,y)=>(ix[x.s.id]??0)-(ix[y.s.id]??0);by.meta.G.forEach(g=>g.S.sort(c));by.meta.G.sort((x,y)=>c(x.S[0],y.S[0]))}\n',
    ' /* 2026-12-15: 5. Google ve 6. Meta menü sırası (NAVS) */ if((by.meta||by.google)&&typeof NAVS==="function"){let ix={};NAVS().forEach((s,i)=>ix[s.id]=i);'
    'let c=(x,y)=>(ix[x.s.id]??0)-(ix[y.s.id]??0);["google","meta"].forEach(a=>{if(!by[a])return;by[a].G.forEach(g=>g.S.sort(c));by[a].G.sort((x,y)=>c(x.S[0],y.S[0]))})}\n',
    later=(' /* 2026-12-15: Google, Meta ve Yıllık plan menü sırası (NAVS) */',))
add("v26-area-dash.js", 'google:"Google hesapları ve erişim, Cloud projesi, Onay Modu, Tag Manager, Analytics 4, Search Console, Ads, Merchant Center, İşletme Profili ve Looker Studio kurulum kararları.",',
    'google:"Hesap, erişim ve Google Cloud; Tag Manager ve Onay Modu; Analytics 4 ve Data Studio raporlaması; Search Console ve İşletme Profili; Ads (hesap kurulumu ve Google Ads kampanya kararları) ve Merchant Center; kurulum talimatı. Diğer menülerdeki Google kararları “İlgili kararlar” kartında.",')


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "web-proje-gelistirme.html"
    html = open(path, encoding="utf-8").read()
    i = html.index("const DATA=")
    j = html.index("\n", i)
    head, data, tail = html[:i], html[i:j], html[j:]
    srcs = {}
    done = skip = 0
    for src, old, new, n, later in P:
        rest = head + tail
        if any(x in rest for x in later):
            skip += 1
            continue
        if new in rest and (old not in new or rest.count(new) == n):
            skip += 1
            continue
        c = rest.count(old)
        assert c == n, f"HTML: {c} ≠ {n}: {old[:90]}"
        assert old not in data
        if old in head:
            assert head.count(old) == n
            head = head.replace(old, new)
        else:
            assert tail.count(old) == n
            tail = tail.replace(old, new)
        for sf in ([src] if isinstance(src, str) else list(src or ())):
            sp = os.path.join(HERE, sf)
            t = srcs.get(sp) or open(sp, encoding="utf-8").read()
            if new in t and (old not in new or t.count(new) == (n if isinstance(src, str) else 1)):
                continue
            k = n if isinstance(src, str) else 1
            assert t.count(old) == k, f"{sf}: {t.count(old)} ≠ {k}: {old[:90]}"
            srcs[sp] = t.replace(old, new)
        done += 1
    for sp, t in srcs.items():
        open(sp, "w", encoding="utf-8").write(t)
    open(path, "w", encoding="utf-8").write(head + data + tail)
    print(f"uygulandı: {done}, zaten uygulanmış: {skip}, kaynak dosya: {len(srcs)}")


if __name__ == "__main__":
    main()
