#!/usr/bin/env python3
"""6. Meta menüsü — kod yamaları (2026-12-15; veri tarafı meta_menu_ekle.py, yapı seo_menu_kod.py'nin eşi).

- NAVS(): menü sırası. DATA'daki bölüm sırası (S) aynen kalır; `navAfter` taşıyan bölüm hedef bölümün hemen arkasına
  alınır (Pazarlama › Meta Ads → 6. Meta › Reklam & Katalog'da Meta Reklam Hesabı Kurulumu'nun arkası). Sol menü,
  önceki / sonraki, areaS(), alan dashboard'u, kılavuz ve Yapılacaklar bu sırayı kullanır; kurallar / prompt S sırasında kalır.
- mtRuleGroups (META SERVİSLERİ KURULUMU, Meta talimatı) KIND'e göre: Meta Ads kuralları Pazarlama'da kalır, tekrar etmez.
- Meta modül JSON'u (Dışa Aktar) ve paketlerin eksik karar listeleri KIND'e göre (modOwn, fieldsIn); ajan tablosu (secOf) KIND'e göre.
- "Bu nedir?" panelinde "Kuralın gittiği yerler" KIND'e göre (SEO › Kurulum'daki proje / pazarlama kararları için de doğru).
Ana betik yalnız HTML'de; v26 blokları hem kaynakta (docs/v26/*.js) hem HTML'de aynı metinle yamanır.
Tekrar çalıştırılırsa yeni metin zaten varsa o madde atlanır.
Kullanım: python3 -I docs/v26/meta_menu_kod.py web-proje-gelistirme.html
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = []  # (kaynak dosya ya da None, eski, yeni, beklenen sayı)


def add(src, old, new, n=1):
    P.append((src, old, new, n))


NAVS = ('function NAVS(){if(!NAVS.c||NAVS.n!==S.length){let L=[],aft={},ok=s=>s.navAfter&&SI[s.navAfter]&&s.navAfter!==s.id;'
        'S.forEach(s=>{if(ok(s))(aft[s.navAfter]=aft[s.navAfter]||[]).push(s)});'
        'const put=s=>{L.push(s);(aft[s.id]||[]).forEach(put)};S.forEach(s=>{if(!ok(s))put(s)});NAVS.c=L.length===S.length?L:S;NAVS.n=S.length}return NAVS.c} ')
NS = '(typeof NAVS==="function"?NAVS():S)'

# ---- ana betik (yalnız HTML) ----
add(None, 'function areaS(a){return S.filter(s=>AREA(s)===a)}', NAVS + 'function areaS(a){return NAVS().filter(s=>AREA(s)===a)}')
add(None, 'sideNav.classList.remove("searching");S.forEach(s=>{let t=GRP(s)', 'sideNav.classList.remove("searching");NAVS().forEach(s=>{let t=GRP(s)')
add(None, 'function renderStepNav(){let A=S.filter(x=>PART(x)===PART(SI[active]))', 'function renderStepNav(){let A=NAVS().filter(x=>PART(x)===PART(SI[active]))')
add(None, 'function mtRuleGroups(){return areaS("meta")', 'function mtRuleGroups(){return S.filter(s=>KIND(s)==="meta")')

# ---- v26 blokları (kaynak + HTML) ----
add("v26-guide.js", 'cnt(inArea("meta"))', 'cnt(s=>KIND(s)==="meta")')
add("v26-guide.js", 'function secsOf(a){return S.filter(s=>AREA(s)===a)}', 'function secsOf(a){return ' + NS + '.filter(s=>AREA(s)===a)}')
add("v26-todo.js", 'a==="marketing"?s.group:a==="audit"?GRP(s):"");', 'a==="marketing"?s.group:(a==="audit"||a==="meta")?GRP(s):"");')
# Yapılacaklar: 6. Meta'da bölümler ve gruplar menü sırasıyla (alan sırası F'de Meta Ads önde geliyordu)
add("v26-todo.js", '  secs[key].I.push(it)});\n',
    '  secs[key].I.push(it)});\n'
    ' /* 2026-12-15: 6. Meta menü sırası (NAVS) */ if(by.meta&&typeof NAVS==="function"){let ix={};NAVS().forEach((s,i)=>ix[s.id]=i);'
    'let c=(x,y)=>(ix[x.s.id]??0)-(ix[y.s.id]??0);by.meta.G.forEach(g=>g.S.sort(c));by.meta.G.sort((x,y)=>c(x.S[0],y.S[0]))}\n')
add("v26-area-dash.js", 'secs=S.filter(s=>AREA(s)===a)', 'secs=' + NS + '.filter(s=>AREA(s)===a)')
add("v26-area-dash.js", 'meta:"Meta İşletme Portföyü ve erişim, rıza, Piksel ve Conversions API, Facebook, Instagram, WhatsApp Business, reklam hesabı ve katalog kurulum kararları.",',
    'meta:"Hesap, rıza ve ölçüm (İşletme Portföyü ve erişim, KVKK ve ticari ileti, Piksel ve Conversions API); Facebook Sayfası, Instagram ve WhatsApp Business; reklam ve katalog (reklam hesabı, Meta Ads kampanya kararları, Commerce Manager); kurulum talimatı. Diğer menülerdeki Meta kararları “İlgili kararlar” kartında.",')
add("v26-downloads.js", 'function modOwn(k){let f=FI[k];if(f)return AREA(SI[f.section]);', 'function modOwn(k){let f=FI[k];if(f)return KIND(SI[f.section]);')
add("v26-downloads.js", 'function fieldsIn(areas){return areas.flatMap(fieldsOf)}',
    'function fieldsIn(areas){/* 2026-12-15: paket içeriği KIND\'e göre (menüde taşınan bölümler kendi paketinde kalır) */'
    'try{return areas.flatMap(a=>F.filter(f=>shown(f)&&navF(f)&&KIND(SI[f.section])===a))}catch(e){return []}}')
add("v26-phase-agents.js", 'const secOf=areas=>DATA.sections.filter(s=>areas.includes(AREA(s))).map(s=>s.id);',
    'const secOf=areas=>DATA.sections.filter(s=>areas.includes(KIND(s))).map(s=>s.id);')
add("v26-whatis.js", 'const areaOf=s=>{try{return s?AREA(s):""}catch(e){return ""}};',
    'const areaOf=s=>{try{return s?AREA(s):""}catch(e){return ""}};\nconst kindOf=s=>{try{return s?(typeof KIND==="function"?KIND(s):AREA(s)):""}catch(e){return ""}};')
add("v26-whatis.js", 'if(OUT[ar])a.push(`<p><span class="wiK">Kuralın gittiği yerler</span>${E(OUT[ar])}</p>`);',
    'if(OUT[kindOf(s)])a.push(`<p><span class="wiK">Kuralın gittiği yerler</span>${E(OUT[kindOf(s)])}</p>`);')

# ---- menü başlığı "Meta" (2026-12-15, kullanıcı isteği: "menü başlığını da Meta yap") — yalnız menü / gezinme etiketleri;
# kural ve prompt başlıkları (Proje Kuralları "Meta Servisleri", META SERVİSLERİ KURULUMU, JSON partName) değişmez ----
add(None, 'AREA_LB={marketing:"Pazarlama",audit:"SEO",google:"Google Servisleri",meta:"Meta Servisleri"', 'AREA_LB={marketing:"Pazarlama",audit:"SEO",google:"Google Servisleri",meta:"Meta"')
add(None, 'ca==="meta"?"Pazarlama › Meta Servisleri"', 'ca==="meta"?"Meta"')
add(None, '<button id="sideMetaBtn" type="button" class="sideSubBtn">Meta Servisleri</button>', '<button id="sideMetaBtn" type="button" class="sideSubBtn">Meta</button>')
add(None, '(AREA(s)==="marketing"||AREA(s)==="google"||AREA(s)==="meta"||AREA(s)==="ai"?"Pazarlama · ":AREA(s)==="audit"?"SEO · ":"")',
    '(AREA(s)==="marketing"||AREA(s)==="google"||AREA(s)==="ai"?"Pazarlama · ":AREA(s)==="audit"?"SEO · ":AREA(s)==="meta"?"Meta · ":"")')
add(None, '(g.a==="marketing"||g.a==="google"||g.a==="meta"||g.a==="ai"?"Pazarlama · ":"")', '(g.a==="marketing"||g.a==="google"||g.a==="ai"?"Pazarlama · ":g.a==="meta"?"Meta · ":"")')
add(None, '["marketing","Pazarlama Kararları"],["audit","SEO"],["google","Google Servisleri"],["meta","Meta Servisleri"]',
    '["marketing","Pazarlama Kararları"],["audit","SEO"],["google","Google Servisleri"],["meta","Meta"]')
add(None, 'mod("Meta Servisleri",', 'mod("Meta",')
add(("v26-todo.js", "v26-downloads.js"), '["marketing","Pazarlama"],["audit","SEO"],["google","Google Servisleri"],["meta","Meta Servisleri"]',
    '["marketing","Pazarlama"],["audit","SEO"],["google","Google Servisleri"],["meta","Meta"]', 2)
add("v26-guide.js", 'decLeaf("svc-meta","Meta Servisleri kararları"', 'decLeaf("svc-meta","Meta kararları"')


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "web-proje-gelistirme.html"
    html = open(path, encoding="utf-8").read()
    i = html.index("const DATA=")
    j = html.index("\n", i)
    head, data, tail = html[:i], html[i:j], html[j:]
    srcs = {}
    done = skip = 0
    for src, old, new, n in P:
        rest = head + tail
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
