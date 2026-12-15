#!/usr/bin/env python3
"""4. SEO menüsü — kod yamaları (2026-12-15; veri tarafı seo_menu_ekle.py).

AREA(s) artık MENÜ alanıdır: bölümde `nav` varsa onu döndürür. Eski anlam KIND(s)'tedir (kural, prompt, JSON parçası,
talimat fazları, MCP önerileri). GRP(s) = navGroup || group (yalnız menü başlıkları). Menü etiketi "SEO Denetimi" → "SEO".
Ana betik yalnız HTML'de; v26 blokları hem kaynakta (docs/v26/*.js) hem HTML'de aynı metinle yamanır.
Tekrar çalıştırılırsa yeni metin zaten varsa o madde atlanır.
Kullanım: python3 -I docs/v26/seo_menu_kod.py web-proje-gelistirme.html
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = []  # (kaynak dosya ya da None, eski, yeni, beklenen sayı)


def add(src, old, new, n=1):
    P.append((src, old, new, n))


# ---- ana betik (yalnız HTML) ----
add(None, 'const SI=Object.fromEntries(S.map(s=>[s.id,s])),AREA=s=>s&&(',
    'const SI=Object.fromEntries(S.map(s=>[s.id,s])),KIND=s=>s&&(')
add(None, '(s&&s.area)||"project",LAST={',
    '(s&&s.area)||"project",AREA=s=>s&&s.nav?s.nav:KIND(s),GRP=s=>(s&&(s.navGroup||s.group))||"",LAST={')
add(None, 'AREA_LB={marketing:"Pazarlama",audit:"SEO Denetimi",', 'AREA_LB={marketing:"Pazarlama",audit:"SEO",')
add(None, 'S.forEach(s=>{let g=groups[groups.length-1];if(!g||g.t!==(s.group||"")||g.a!==AREA(s))groups.push(g={t:s.group||"",a:AREA(s),list:[]});g.list.push(s)});',
    'S.forEach(s=>{let t=GRP(s),a=AREA(s),g=groups.find(x=>x.t===t&&x.a===a);if(!g)groups.push(g={t,a,list:[]});g.list.push(s)});')
add(None, 'ca==="audit"?"Pazarlama › SEO Denetimi":', 'ca==="audit"?"SEO":')
add(None, '(g.a==="marketing"||g.a==="audit"||g.a==="google"', '(g.a==="marketing"||g.a==="google"')
add(None, '(AU(s)?" seo denetimi audit":', '(AREA(s)==="audit"?" seo denetimi audit kurulum arama motoru optimizasyonu":')
add(None, '((AREA(s)==="marketing"||AREA(s)==="audit"||AREA(s)==="google"||AREA(s)==="meta"||AREA(s)==="ai"?"Pazarlama · ":"")+(s.group||"Proje yapılandırması"))',
    '((AREA(s)==="marketing"||AREA(s)==="google"||AREA(s)==="meta"||AREA(s)==="ai"?"Pazarlama · ":AREA(s)==="audit"?"SEO · ":"")+(GRP(s)||"Proje yapılandırması"))')
add(None, 'function renderRules(){ocSync();let gs=S.filter(s=>AREA(s)==="project"||AREA(s)==="common")',
    'function renderRules(){ocSync();let gs=S.filter(s=>KIND(s)==="project"||KIND(s)==="common")')
add(None, 'if(f){let a=AREA(SI[f.section]);return a==="marketing"', 'if(f){let a=KIND(SI[f.section]);return a==="marketing"')
add(None, 'function exRules(areas){return S.filter(s=>areas.includes(AREA(s)))', 'function exRules(areas){return S.filter(s=>areas.includes(KIND(s)))')
add(None, 'A.includes(AREA(SI[f.section]))&&shown(f)&&navF(f)&&isset(f)).length}', 'A.includes(KIND(SI[f.section]))&&shown(f)&&navF(f)&&isset(f)).length}')
add(None, 'function exHtml(){let secs=A=>S.filter(s=>A.includes(AREA(s))).length;', 'function exHtml(){let secs=A=>S.filter(s=>A.includes(KIND(s))).length;')
add(None, 'function mkRuleGroups(){return areaS("marketing").filter(s=>!AU(s))', 'function mkRuleGroups(){return S.filter(s=>KIND(s)==="marketing"&&!AU(s))')
add(None, 'AU_CMP=["accessibility","i18n","seo","schema",', 'AU_CMP=["accessibility","i18n","seo","seo_content","schema",')  # seo_bol_ekle.py
add(None, '<button id="sideAuditBtn" type="button" class="sideSubBtn">SEO Denetimi</button>', '<button id="sideAuditBtn" type="button" class="sideSubBtn">SEO</button>')

# ---- v26 blokları (kaynak + HTML) ----
add("v26.js", '["audit","SEO Denetimi","goArea(\'audit\')"]', '["audit","SEO","goArea(\'audit\')"]')
add("v26.js", 'mod("SEO Denetimi",', 'mod("SEO",')
add("v26.js", '["marketing","Pazarlama Kararları"],["audit","SEO Denetimi"]', '["marketing","Pazarlama Kararları"],["audit","SEO"]')
add("v26.js", 'S.filter(s=>AREA(s)==="project").forEach(s=>{let g=groups[groups.length-1];if(!g||g.t!==(s.group||""))groups.push(g={t:s.group||"",list:[]});',
    'S.filter(s=>AREA(s)==="project").forEach(s=>{let g=groups[groups.length-1];if(!g||g.t!==GRP(s))groups.push(g={t:GRP(s),list:[]});')
add(("v26-todo.js", "v26-downloads.js"), '["marketing","Pazarlama"],["audit","SEO Denetimi"]', '["marketing","Pazarlama"],["audit","SEO"]', 2)
add("v26-todo.js", 'gname=a==="project"?((PH.find(p=>p[1].includes(s.group))||["Diğer proje kararları"])[0]):(a==="marketing"?s.group:"");',
    'gname=a==="project"?((PH.find(p=>p[1].includes(s.group))||["Diğer proje kararları"])[0]):(a==="marketing"?s.group:a==="audit"?GRP(s):"");')
add("v26-guide.js", 'cnt(s=>AREA(s)==="project"&&gs.includes(s.group))', 'cnt(s=>KIND(s)==="project"&&gs.includes(s.group))')
add("v26-guide.js", 'let mg=[];secsOf("marketing").forEach(', 'let mg=[];S.filter(s=>KIND(s)==="marketing").forEach(')
add("v26-guide.js", 'cnt(s=>AREA(s)==="marketing"&&s.group===gn)', 'cnt(s=>KIND(s)==="marketing"&&s.group===gn)')
add("v26-guide.js", 'cnt(inArea("audit"))', 'cnt(AU)', 2)
add("v26-guide.js", 'audit:["4","SEO Denetimi"]', 'audit:["4","SEO"]')
add("v26-prompt-md.js", 'function groups(area){return S.filter(s=>AREA(s)===area)', 'function groups(area){return S.filter(s=>KIND(s)===area)')
add("v26-audit.js", 'S.filter(s=>typeof AREA==="function"&&AREA(s)==="audit"&&', 'S.filter(s=>AU(s)&&')
add("v26-audit.js", "Karar Görevleri'nde (4. SEO Denetimi)", "Karar Görevleri'nde (SEO › Denetim)")
add("v26-area-dash.js", 'satış dokümanları, kanallar, reklam, ölçüm, SEO araçları ile süreç ve ekip kararları.',
    'satış dokümanları, kanallar, reklam, ölçüm ile süreç ve ekip kararları (SEO araçları SEO › Kurulum altında).')
add("v26-area-dash.js", 'audit:"SEO denetiminin kapsamı; tarama, sayfa içi SEO, yapısal veri, performans, uluslararası ve yerel SEO, AI arama görünürlüğü, otorite ve ölçüm kararları ile denetim promptu."',
    'audit:"Kurulum: sitenin SEO kuralları (SEO / Semantik, yapısal veri, AI arama, yerel SEO) ve SEO araçlarının kurulumu. Denetim: yayındaki sitenin denetim kapsamı, kontrolleri, denetim promptu ve bulguları."')
# sol menüde Kurulum / Denetim grup başlıkları (v25-marketing-sub tek grup olduğu için gizliyordu)
add("v26-audit.css", '[data-theme="dark"] .aufAlwNote{color:#8fd3b0}\n',
    '[data-theme="dark"] .aufAlwNote{color:#8fd3b0}\n/* 2026-12-15: 4. SEO iki gruplu (Kurulum, Denetim) — grup başlıkları görünür, aramada önek "SEO · " */\n'
    '#sideNav:not(.searching) .navGroup[data-area="audit"] .navGroupTitle:not(.v26Hidden){display:block}\n'
    '#sideNav.searching .navGroup[data-area="audit"] .navGroupTitle:before{content:"SEO · "}\n')
add("v26-noagent.js", 'const AR=["common","project","marketing","google",', 'const AR=["common","project","marketing","audit","google",')
add("v26-whatis.js", 'else if(f.rule&&ar!=="audit")', 'else if(f.rule&&!AU(s))')
add("v26-whatis.js", 'if(ar!=="audit"){let ag=[]', 'if(!AU(s)){let ag=[]')
add("v26-whatis.js", '${ar==="audit"?\'<span class="wiB">Denetim seçimi</span>\':""}', '${AU(s)?\'<span class="wiB">Denetim seçimi</span>\':""}')
add("v26-mcp-rec.js", 'return s?AREA(s):""}\n[["auPrompt"', 'return s?KIND(s):""}\n[["auPrompt"')
add("v26-mcp-rec.js", 'return ds?((AREA(s)==="project"&&s.group==="Tasarım & Arayüz")||AREA(s)==="creative"):ok(AREA(s))})',
    'return ds?((KIND(s)==="project"&&s.group==="Tasarım & Arayüz")||KIND(s)==="creative"):ok(KIND(s))})')
add("v26-phase-agents.js", '(AREA(s)==="project"&&s.group==="Tasarım & Arayüz")||AREA(s)==="creative"', '(KIND(s)==="project"&&s.group==="Tasarım & Arayüz")||KIND(s)==="creative"')
add("v26-area-dash.js", 'secs.forEach(s=>{let g=groups[groups.length-1];if(!g||g.t!==(s.group||""))groups.push(g={t:s.group||"",list:[]});g.list.push(s)});',
    'secs.forEach(s=>{let t=GRP(s),g=groups.find(x=>x.t===t);if(!g)groups.push(g={t,list:[]});g.list.push(s)});')
add("v26-area-dash.js", 'audit:"SEO Denetimi",google:"Google"', 'audit:"SEO",google:"Google"')
add("v26-fieldtools.js", 'x.group===s.group);return {kind:"grup",num:parts.slice(0,2).join(".")+".",name:s.group||AL',
    'GRP(x)===GRP(s));return {kind:"grup",num:parts.slice(0,2).join(".")+".",name:GRP(s)||AL')
add("v26-fieldtools.js", 'let g=gs.find(x=>x.g===s.group);if(!g)gs.push(g={g:s.group,secs:[]})', 'let g=gs.find(x=>x.g===GRP(s));if(!g)gs.push(g={g:GRP(s),secs:[]})')
add("v26-fieldtools.js", 'secs.forEach(s=>{if(!g.includes(s.group))g.push(s.group)})', 'secs.forEach(s=>{if(!g.includes(GRP(s)))g.push(GRP(s))})')
add("v26-prompt-library.js", 'function pjF(a){return F.filter(f=>shown(f)&&navF(f)&&AREA(SI[f.section])===a)}',
    'function pjF(a){return F.filter(f=>shown(f)&&navF(f)&&KIND(SI[f.section])===a)}')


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
        if new in rest:  # yeni metin eskiyi içerebilir (sona ekleme) — önce bu kontrol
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
