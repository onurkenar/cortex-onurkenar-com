#!/usr/bin/env python3
"""14. Rapor menü alanını uygulamaya bağlar (2026-12-16, kullanıcı isteği: "tüm bu süreci sistematik bir şekilde (doğru sıralama ile)
cortexte yeni "Rapor" modülü açarak oluşturalım"). Veriye dokunmaz (rapor_ekle.py); docs/veri-plan/arayuz_ekle.py ve İçerik Planlama
arayüzünden SONRA çalışır. "Uygulandı" işaretleri sayesinde tekrar çalıştırma dosyayı değiştirmez; bloklar her çalıştırmada yenilenir.
Kullanım: python3 -I docs/rapor-sunum/arayuz_ekle.py web-proje-gelistirme.html
- ana betikte /*V26-REPORT:BEGIN*/…END*/ ← docs/v26/v26-report-core.js; <script id="v26-report"> ← v26-report.js (RP_MAP yer
  tutucusuna docs/rapor-sunum/rapor-haritasi.min.json yazılır), <style id="v26-report"> ← v26-report.css (ikisi de v26-mobile'dan önce)
- kancalar: KIND / LAST / AREA_LB "report"; exOwn (JSON'da Pazarlama Kararları); şerit başlığı; grup etiketi; arama kelimeleri;
  sayfa başlığı öneki; Proje Kuralları'nda "Rapor" başlığı; Claude promptunda RAPOR VE SUNUM; talimat dosyasında faz; Özet kartı;
  İndirmeler alan listesi; modül şeridi (MODS + ICON); Dokümantasyon paragrafı.
- v26 kaynakları ve HTML'deki blokları (ikisinde de tam 1 eşleşme): menü numarası (MT_NUM.report = 14, şerit / çekmece sırası),
  alan dashboard'u, Yapılacaklar ve Adım Adım Kılavuz, ajan seçilmemiş, Onay bekleyenler, Dışa Aktar (ajan tablosu, alan listeleri,
  rpmd dosyası, şerit sırası), MCP önerisi, "Bu nedir?" çıktı listesi.
Kaynak dosyalar yalnız HTML'deki bütün değişiklikler başarılı olursa yazılır."""
import json, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
V = ROOT + "/docs/v26/"
CORE = open(V + "v26-report-core.js", encoding="utf-8").read().strip()
JS = open(V + "v26-report.js", encoding="utf-8").read().strip()
CSS = open(V + "v26-report.css", encoding="utf-8").read().strip()
MAP = json.dumps(json.load(open(ROOT + "/docs/rapor-sunum/rapor-haritasi.min.json", encoding="utf-8")), ensure_ascii=False, separators=(",", ":"))
PH = "/*RP_MAP*/{}/*RP_MAP_END*/"
ICON = "M6 3h9l5 5v13H6zM14 3v5h5M9 18v-4M12.5 18v-7M16 18v-2"
LABEL = "Rapor"
SDESC = ("Rapor ve sunum: marka, ürün / hizmet, dijital pazarlama, SEO, içerik, satış, rakip ve yatırımcı sunumları; aylık faaliyet ve "
         "ürün performans raporları; kısa, orta ve uzun vadeli aktivite planı. Belgeler öteki menülerdeki kararlardan, kurumsal kimlik "
         "renk ve fontlarıyla kurulur; Cortex'te seçili araçlardan (GA4, Search Console, Ads, SEO araçları, CRM) veri okuyan promptlar üretilir.")
GUIDE_AFTER = 'decLeaf("plan-decide","İçerik Planlama kararları",cnt(s=>AREA(s)==="plan"&&s.id!=="mk_planfile"))]});'
GUIDE_STEP = ('\n /* 6h — Rapor (2026-12-16) */\n T.push({id:"s-report",sh:"Rapor",t:"Sunum, rapor ve planları kurgulayın",mod:"report",'
              'why:"Marka, ürün, dijital pazarlama, rakip ve yatırımcı sunumları ile aylık faaliyet ve ürün performans raporları öteki menülerdeki kararlardan üretilir. Kurumsal kimlik (renk kodları, fontlar, logo) ve ölçüm araçları önce verilir; Rapor menüsü belgeleri, dönemi, veri erişimini ve belge başına ayarları tutar.",kids:[\n'
              '  decLeaf("report-decide","Rapor kararları",cnt(inArea("report")),"Belgeler ve okuyucular, kurumsal kimlik uygulaması, veri erişimi, dönem ve karşılaştırma, ürün kimlikleri, belge başına bölümler ve derinlik, promptlar ve Rapor Kaydı.")]});')
RPMD = ('rpmd:{k:"rpmd",t:"Rapor ve sunum promptları",ty:"MD",d:"Rapor menüsünde seçilen bütün sunum, rapor ve planların promptları tek dosyada: '
        'kurumsal kimlik, dönem, Cortex\'te seçili veri kaynakları ve slayt iskeleti içinde; Claude Code ya da claude.ai\'a belge belge verilir.",'
        'name:()=>(typeof exSlug==="function"&&exSlug(state.mk_brand_name||state.project_name)||"proje")+"-rapor-promptlari.md",gen:()=>window.RP?RP.all():"",ok:()=>has("rpOutBox"),...areaRow(["report"],"' + LABEL + '"),copy:true},\n ')
SRC = {
 "v26-nav-numbers.js": [('dataplan:12,plan:13}', 'dataplan:12,plan:13,report:14}', 'plan:13,report:14}'),
                        ('"plan","dlx"]', '"plan","report","dlx"]', '"plan","report","dlx"]'),
                        ('"sidePlanBtn","sideDlBtn"]', '"sidePlanBtn","sideReportBtn","sideDlBtn"]', '"sideReportBtn","sideDlBtn"]'),
                        ('["sideDataplanBtn","dataplan"]]', '["sideDataplanBtn","dataplan"],["sideReportBtn","report"]]', '["sideReportBtn","report"]]')],
 "v26-area-dash.js": [('dataplan:"Yıllık İçerik & Reklam Planı"};\nconst DESC={\n', 'dataplan:"Yıllık İçerik & Reklam Planı",report:"' + LABEL + '"};\nconst DESC={\n report:"' + SDESC + '",\n', 'report:"' + LABEL + '"};\nconst DESC={')],
 "v26-todo.js": [('["plan","İçerik Planlama"]],\n PH=', '["plan","İçerik Planlama"],["report","' + LABEL + '"]],\n PH=', '["report","' + LABEL + '"]],\n PH='),
                 ('a==="dataplan"||a==="sales")?GRP(s)', 'a==="dataplan"||a==="sales"||a==="report")?GRP(s)', 'a==="sales"||a==="report")?GRP(s)'),
                 ('by.dataplan||by.sales', 'by.dataplan||by.sales||by.report', 'by.sales||by.report'),
                 ('["google","meta","dataplan","sales"]', '["google","meta","dataplan","sales","report"]', '"sales","report"]'),
                 ('RC={vp_review:', 'RC={rp_schedule:{reminder:"1m",scheduled:"1m"},vp_review:', 'RC={rp_schedule:')],
 "v26-guide.js": [('dataplan:["13","Yıllık İçerik & Reklam Planı"]};', 'dataplan:["13","Yıllık İçerik & Reklam Planı"],report:["14","' + LABEL + '"]};', 'report:["14","'),
                  (GUIDE_AFTER, GUIDE_AFTER + GUIDE_STEP, 'id:"s-report"')],
 "v26-noagent.js": [('"dataplan","plan"];\nlet SO=null;', '"dataplan","plan","report"];\nlet SO=null;', '"plan","report"];\nlet SO=null;')],
 "v26-review.js": [('"dataplan","plan"];\nconst ok=', '"dataplan","plan","report"];\nconst ok=', '"plan","report"];\nconst ok=')],
 "v26-phase-agents.js": [('claude:["project","common","marketing","creative","rivals","sales","linkedin","dataplan"],prompts:["project","common","marketing","google","meta","ai","creative","rivals","sales","linkedin","dataplan","plan"],marketing:["marketing","creative","rivals","sales","linkedin","dataplan","plan"],',
                          'claude:["project","common","marketing","creative","rivals","sales","linkedin","dataplan","report"],prompts:["project","common","marketing","google","meta","ai","creative","rivals","sales","linkedin","dataplan","plan","report"],marketing:["marketing","creative","rivals","sales","linkedin","dataplan","plan","report"],',
                          '"dataplan","report"],prompts')],
 "v26-downloads.js": [('["plan","İçerik Planlama"]];\nconst ALB=', '["plan","İçerik Planlama"],["report","' + LABEL + '"]];\nconst ALB=', '["report","' + LABEL + '"]];\nconst ALB='),
                      ('"dataplan","plan"],"Pazarlama")', '"dataplan","plan","report"],"Pazarlama")', '"plan","report"],"Pazarlama")'),
                      ('"dataplan","plan"],items:[', '"dataplan","plan","report"],items:[', '"plan","report"],items:['),
                      ('let ref=rail.querySelector(\'[data-mod="plan"]\')||', 'let ref=rail.querySelector(\'[data-mod="report"]\')||rail.querySelector(\'[data-mod="plan"]\')||', 'let ref=rail.querySelector(\'[data-mod="report"]\')||'),
                      ('p=document.getElementById("sidePlanBtn")||', 'p=document.getElementById("sideReportBtn")||document.getElementById("sidePlanBtn")||', 'p=document.getElementById("sideReportBtn")||'),
                      ('vpmd:{k:"vpmd",', RPMD + 'vpmd:{k:"vpmd",', 'rpmd:{k:"rpmd"'),
                      ('"lnmd","vpmd","vpawmd"]},', '"lnmd","vpmd","vpawmd","rpmd"]},', '"vpawmd","rpmd"]},'),
                      ('"vpmd","vpawmd","mkplan","cvics"]', '"vpmd","vpawmd","rpmd","mkplan","cvics"]', '"vpawmd","rpmd","mkplan"')],
 "v26-mcp-rec.js": [('a==="linkedin"||a==="dataplan"}),"Pazarlama ve içerik', 'a==="linkedin"||a==="dataplan"||a==="report"}),"Pazarlama ve içerik', 'a==="dataplan"||a==="report"}),"Pazarlama ve içerik'),
                    ('a==="dataplan",audit:', 'a==="dataplan"||a==="report",audit:', 'a==="report",audit:')],
 "v26-whatis.js": [(' dataplan:"Yıllık içerik ve reklam planı kuralları, Claude promptu ve pazarlama promptu"};',
                    ' dataplan:"Yıllık içerik ve reklam planı kuralları, Claude promptu ve pazarlama promptu",\n report:"Rapor ve sunum kuralları, belge promptları, Claude promptu ve pazarlama promptu"};',
                    ' report:"Rapor ve sunum kuralları')],
}
DOC_OLD = 'fazında yer alır.</p></div><div class="rulegroup"><h3>Görünüm</h3>'
DOC_NEW = ('fazında yer alır.</p><p><b>Rapor</b> (modül şeridinde 14. menü) öteki menülerdeki kararlardan sunum, rapor ve plan üretir: marka, '
           'ürün / hizmet, dijital pazarlama, SEO, içerik, satış, rakip ve yatırımcı sunumları; aylık faaliyet ve ürün performans raporları; '
           'kısa, orta ve uzun vadeli aktivite planı. Belgeler kurumsal kimlikteki renk kodları ve fontlarla kurulur; veri, Cortex’te seçili '
           'araçlardan (GA4, Search Console, Ads, SEO araçları, CRM) okunur. Kararlar Proje Kuralları’nda <b>Rapor</b> başlığı altında, Claude '
           'promptunda ve pazarlama promptunda “RAPOR VE SUNUM” bölümünde, talimat dosyasının “Rapor ve sunum” fazında yer alır; belge '
           'promptları Rapor › Promptlar, Teslim ve Rapor Kaydı’ndan alınır.</p></div><div class="rulegroup"><h3>Görünüm</h3>')
PHASE_OLD = 'G:IP});\n return out}'
PHASE_NEW = ('G:IP});\n let RPR=typeof rpRuleGroups==="function"?rpRuleGroups():[];if(RPR.length)out.push({t:"Rapor ve sunum",'
             'a:"Seçilen sunum, rapor ve planları Cortex kararlarından, kurumsal kimlik renk ve fontlarıyla hazırlamak; veriyi seçili araçlardan '
             'yalnız okuma izniyle toplamak, aylık raporu her ay bir önceki takvim ayı için üretmek ve Rapor Kaydı\'nı güncel tutmak.",G:RPR});\n return out}')
KW = (' rapor sunum aylık faaliyet raporu yatırımcı sunumu marka sunumu ürün tanıtımı ürün performans dijital pazarlama sunumu '
      'rakip analizi aktivite planı kurumsal kimlik prompt')


def fail(m):
    sys.exit("HATA: " + m)


def once(s, old, new, done, where="html"):
    if done in s:
        return s
    n = s.count(old)
    if n != 1:
        fail(f"{where}: {n} eşleşme (beklenen 1): {old[:90]!r}")
    return s.replace(old, new)


def put(s, pattern, block, anchor):
    m = re.search(pattern, s, flags=re.S)
    if m:
        return s[:m.start()] + block + s[m.end():]
    if s.count(anchor) != 1:
        fail("bağlantı noktası tek değil: " + anchor[:60])
    return s.replace(anchor, block + anchor)


def main():
    if len(sys.argv) != 2:
        fail("kullanım: arayuz_ekle.py <html>")
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    if JS.count(PH) != 1:
        fail("v26-report.js'te RP_MAP yer tutucusu yok")
    js = JS.replace(PH, "/*RP_MAP*/" + MAP + "/*RP_MAP_END*/")
    for t in (CORE, js, CSS):
        if "</script" in t.lower() or "<!--" in t or "</style" in t.lower():
            fail("kaynakta </script, </style ya da <!-- var")
    if 'id="v26-dataplan"' not in s:
        fail("önce docs/veri-plan/arayuz_ekle.py çalıştırılmalı")
    if '"sub": "report"' not in s and '"sub":"report"' not in s:
        fail("önce docs/rapor-sunum/rapor_ekle.py çalıştırılmalı")
    out = {}
    for fn, reps in SRC.items():
        src = open(V + fn, encoding="utf-8").read()
        for old, new, done in reps:
            src = once(src, old, new, done, fn)
            s = once(s, old, new, done, "html (" + fn + ")")
        out[fn] = src
    s = put(s, r"/\*V26-REPORT:BEGIN\*/.*?/\*V26-REPORT:END\*/\n", "/*V26-REPORT:BEGIN*/\n" + CORE + "\n/*V26-REPORT:END*/\n", "function mkRuleGroups(){")
    s = put(s, r'<script id="v26-report">.*?</script>\n', '<script id="v26-report">\n' + js + "\n</script>\n", '<script id="v26-mobile">')
    s = put(s, r'<style id="v26-report">.*?</style>\n', '<style id="v26-report">\n' + CSS + "\n</style>\n", '<style id="v26-mobile">')
    s = once(s, 's.sub==="linkedin"||s.sub==="dataplan")?s.sub', 's.sub==="linkedin"||s.sub==="dataplan"||s.sub==="report")?s.sub', 's.sub==="report")?s.sub')
    s = once(s, 'linkedin:"",dataplan:"",common:""}', 'linkedin:"",dataplan:"",report:"",common:""}', 'report:"",common:""}')
    s = once(s, 'dataplan:"Yıllık İçerik & Reklam Planı",common:"Ortak Bilgiler"},AU=', 'dataplan:"Yıllık İçerik & Reklam Planı",report:"' + LABEL + '",common:"Ortak Bilgiler"},AU=', 'report:"' + LABEL + '",common:"Ortak Bilgiler"},AU=')
    s = once(s, 'a==="linkedin"||a==="dataplan"?"marketing":a==="audit"', 'a==="linkedin"||a==="dataplan"||a==="report"?"marketing":a==="audit"', 'a==="report"?"marketing":a==="audit"')
    s = once(s, 'ca==="dataplan"?"Yıllık İçerik & Reklam Planı":ca==="common"?', 'ca==="dataplan"?"Yıllık İçerik & Reklam Planı":ca==="report"?"' + LABEL + '":ca==="common"?', 'ca==="report"?"')
    s = once(s, 'g.a==="dataplan"?"Yıllık Plan · ":', 'g.a==="dataplan"?"Yıllık Plan · ":g.a==="report"?"Rapor · ":', 'g.a==="report"?"Rapor · ":')
    s = once(s, 'AREA(s)==="dataplan"?" yıllık plan', 'AREA(s)==="report"?"' + KW + '":AREA(s)==="dataplan"?" yıllık plan', 'AREA(s)==="report"?" rapor sunum')
    s = once(s, 'AREA(s)==="dataplan"?"Yıllık Plan · ":', 'AREA(s)==="dataplan"?"Yıllık Plan · ":AREA(s)==="report"?"Rapor · ":', 'AREA(s)==="report"?"Rapor · ":')
    s = once(s, 'vpr=vpRuleGroups(),rg=g=>', 'vpr=vpRuleGroups(),rpr=rpRuleGroups(),rg=g=>', 'rpr=rpRuleGroups(),rg=g=>')
    s = once(s, """'<h2 class="areaHead">İçerik Planlama</h2>'+ip.map(rg).join(""):"")""",
             """'<h2 class="areaHead">İçerik Planlama</h2>'+ip.map(rg).join(""):"")+(rpr.length?'<h2 class="areaHead">Rapor</h2>'+rpr.map(rg).join(""):"")""",
             '<h2 class="areaHead">Rapor</h2>')
    s = once(s, '${ipPrompt(ip)}', '${ipPrompt(ip)}${rpPrompt(rpr)}', '${rpPrompt(rpr)}')
    s = once(s, PHASE_OLD, PHASE_NEW, 't:"Rapor ve sunum"')
    s = once(s, 'vpm=ap("dataplan"),', 'vpm=ap("dataplan"),rpm=ap("report"),', 'rpm=ap("report"),')
    s = once(s, '"Planı aç","goArea(\'plan\')")}', '"Planı aç","goArea(\'plan\')")}${mod("' + LABEL + '",`${rpm[0]} / ${rpm[1]} karar verildi.`,"Rapor menüsünü aç","goArea(\'report\')")}', 'goArea(\'report\')")}')
    s = once(s, '["plan","İçerik Planlama"]];\nfunction dlStat', '["plan","İçerik Planlama"],["report","' + LABEL + '"]];\nfunction dlStat', '["report","' + LABEL + '"]];\nfunction dlStat')
    s = once(s, '["plan","İçerik Planlama","goArea(\'plan\')"],', '["plan","İçerik Planlama","goArea(\'plan\')"],["report","' + LABEL + '","goArea(\'report\')"],', '["report","' + LABEL + '","goArea(\'report\')"]')
    s = once(s, ' dataplan:"M4 5h16v15H4z', ' report:"' + ICON + '",\n dataplan:"M4 5h16v15H4z', ' report:"' + ICON)
    s = once(s, DOC_OLD, DOC_NEW, '<p><b>Rapor</b> (modül şeridinde ')
    for fn, src in out.items():
        open(V + fn, "w", encoding="utf-8").write(src)
    open(p, "w", encoding="utf-8").write(s)
    print("tamam")


if __name__ == "__main__":
    main()
