#!/usr/bin/env python3
"""13. Yıllık İçerik & Reklam Planı menü alanını uygulamaya bağlar (2026-12-14, Faz 1). docs/linkedin/arayuz_ekle.py'den SONRA
çalışır (kancalar onun metnine yazılır; "uygulandı" işaretleri önektir, tekrar çalıştırma dosyayı değiştirmez). Veriye dokunmaz
(vp_ekle.py). Kullanım: python3 -I docs/veri-plan/arayuz_ekle.py web-proje-gelistirme.html
- ana betikte /*V26-DATAPLAN:BEGIN*/…END*/ ← docs/v26/v26-dataplan-core.js; <script id="v26-dataplan"> ← v26-dataplan.js,
  <style id="v26-dataplan"> ← v26-dataplan.css (ikisi de v26-mobile'dan önce)
- kancalar: AREA / LAST / AREA_LB "dataplan"; şerit başlığı; arama kelimeleri; Proje Kuralları'nda başlık; Claude promptunda
  YILLIK İÇERİK VE REKLAM PLANI; talimat dosyasında faz; JSON'da Pazarlama Kararları; Özet kartı; İndirmeler alan listesi; modül
  şeridi (MODS + ICON); Dokümantasyon paragrafı.
- v26 kaynakları ve HTML'deki blokları (her ikisinde tam 1 eşleşme): menü numarası (MT_NUM.dataplan = 13, çekmece), alan
  dashboard'u, Yapılacaklar (RC) ve Adım Adım Kılavuz, ajan seçilmemiş, Dışa Aktar ajan tablosu ve alan listeleri, MCP önerisi,
  "Bu nedir?" çıktı listesi."""
import re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
V = ROOT + "/docs/v26/"
CORE = open(V + "v26-dataplan-core.js", encoding="utf-8").read().strip()
JS = open(V + "v26-dataplan.js", encoding="utf-8").read().strip()
CSS = open(V + "v26-dataplan.css", encoding="utf-8").read().strip()
ICON = "M4 5h16v15H4zM4 9h16M9 3v4M15 3v4M7 17l3-3 2 2 4-4"
LABEL = "Yıllık İçerik & Reklam Planı"
LABEL_H = "Yıllık İçerik &amp; Reklam Planı"
SDESC = ("Yıllık içerik ve reklam planı: geçmiş 16 ayın Search Console, GA4 ve Google Ads verisiyle satın alma niyetli kelime "
         "fırsatları, rakip içerik açığı, haftalık ve aylık blog / sosyal medya planı, Meta ve Google reklam planı; seçimlerden "
         "uygulama promptları üretilir.")
GUIDE_STEP = ('\n /* 6f — Yıllık İçerik & Reklam Planı (2026-12-14) */\n T.push({id:"s-dataplan",sh:"Yıllık plan",t:"Yıllık içerik ve reklam planını kurgulayın",mod:"dataplan",'
              'why:"Geçmiş dönemin arama, ziyaret ve reklam verisiyle satın almaya yakın kelimeler, rakip içerik açıkları ve sıralamada geride kalınan konular bulunur; blog, sosyal medya ve reklam planı haftalık ve aylık kurulur. Pazarlama kararları (yayın sıklığı, bütçe, dönüşüm olayları) ve 8.1 plan dönemi önce verilir.",kids:[\n'
              '  decLeaf("dataplan-decide","Yıllık plan kararları",cnt(inArea("dataplan")),"Kapsam ve hedefler, veri kaynakları ve erişim, satın alma niyeti ve puanlama, kelime fırsatı eşikleri, rakip içerik açığı, içerik planı kuralları, Meta ve Google reklam planı.")]});')
LN_GUIDE_END = 'Son bölümden LinkedIn reklam promptunu indirin.")]});'
VPAW = ('vpawmd:{k:"vpawmd",t:"Marka bilinirliği planı promptu",ty:"MD",d:"Yıllık planın marka bilinirliği aşaması tek başına: hedef ve başlangıç değerleri, kampanya dönemleri, aylık farkındalık takvimi, video / PR / influencer / etkinlik planı, brand lift uygunluğu ve 13.10 / 13.13 / 8.4 / 8.8 / 8.10\'a aktarılacak JSON.",'
        'name:()=>window.VP?VP.fname().replace(/\\.md$/,"-bilinirlik.md"):"yillik-plan-bilinirlik.md",gen:()=>VP.stageMd("awareness"),ok:()=>has("vpExportBox"),'
        'ok0:()=>Array.isArray(state.vp_channels)&&state.vp_channels.includes("awareness"),why:()=>"13.1 Plana Girecek Kanallar\'da “Marka bilinirliği” seçilmedi.",fix:{t:"Marka bilinirliğini aç",go:()=>goToField("vp_scope","vp_channels")},copy:true},\n ')
VPMD = ('vpmd:{k:"vpmd",t:"Yıllık plan uygulama promptları",ty:"MD",d:"Yıllık İçerik & Reklam Planı kararlarından aşamalı uygulama promptları: veri toplama, '
        'fırsat ve rakip açığı raporu, haftalık / aylık içerik planı, reklam planı, birleştirme ve aylık kontrol; Claude Code ya da claude.ai\'a sırayla verilecek tek dosya.",'
        'name:()=>window.VP?VP.fname():"yillik-plan.md",gen:()=>VP.md(),ok:()=>has("vpExportBox"),...areaRow(["dataplan"],"' + LABEL + '"),copy:true},\n ')
SRC = {
 "v26-nav-numbers.js": [('sales:11,linkedin:12};', 'sales:11,linkedin:12,dataplan:13};', 'linkedin:12,dataplan:13};'),
                        ('["sideLinkedinBtn","linkedin"]]', '["sideLinkedinBtn","linkedin"],["sideDataplanBtn","dataplan"]]', '["sideDataplanBtn","dataplan"]]')],
 "v26-area-dash.js": [('sales:"Satış İstihbaratı",linkedin:"LinkedIn"};', 'sales:"Satış İstihbaratı",linkedin:"LinkedIn",dataplan:"' + LABEL + '"};', 'linkedin:"LinkedIn",dataplan:"'),
                      (' linkedin:"LinkedIn reklamları:', ' dataplan:"' + SDESC + '",\n linkedin:"LinkedIn reklamları:', ' dataplan:"Yıllık içerik ve reklam planı:')],
 "v26-todo.js": [('["linkedin","LinkedIn"]],', '["linkedin","LinkedIn"],["dataplan","' + LABEL + '"]],', '["linkedin","LinkedIn"],["dataplan","'),
                 ('RC={si_refresh:', 'RC={vp_review:{monthly_quarterly:"1m",quarterly:"3m",yearly:"1y"},vp_meta_refresh:{"2w":"2w","4w":"1m"},si_refresh:', 'RC={vp_review:'),
                 ('RO={"ln_optimize|weekly":"1w",', 'RO={"vp_aw_metrics|brand_search":"1m","vp_aw_metrics|share_of_search":"1m","vp_aw_metrics|mentions":"1m","ln_optimize|weekly":"1w",', 'RO={"vp_aw_metrics|brand_search"')],
 "v26-guide.js": [('linkedin:["12","LinkedIn"]};', 'linkedin:["12","LinkedIn"],dataplan:["13","' + LABEL + '"]};', 'dataplan:["13","'),
                  (LN_GUIDE_END, LN_GUIDE_END + GUIDE_STEP, 'id:"s-dataplan"')],
 "v26-noagent.js": [('"sales","linkedin"];', '"sales","linkedin","dataplan"];', '"linkedin","dataplan"];')],
 "v26-phase-agents.js": [('claude:["project","common","marketing","creative","rivals","sales","linkedin"],prompts:["project","common","marketing","plan","google","meta","ai","creative","rivals","sales","linkedin"],marketing:["marketing","plan","creative","rivals","sales","linkedin"],',
                          'claude:["project","common","marketing","creative","rivals","sales","linkedin","dataplan"],prompts:["project","common","marketing","plan","google","meta","ai","creative","rivals","sales","linkedin","dataplan"],marketing:["marketing","plan","creative","rivals","sales","linkedin","dataplan"],',
                          '"linkedin","dataplan"],prompts')],
 "v26-downloads.js": [('["linkedin","LinkedIn"]];\nconst ', '["linkedin","LinkedIn"],["dataplan","' + LABEL + '"]];\nconst ', '["dataplan","' + LABEL + '"]];\nconst '),
                      ('Satış İstihbaratı ve LinkedIn kararları', 'Satış İstihbaratı, LinkedIn ve Yıllık İçerik & Reklam Planı kararları', 'LinkedIn ve Yıllık İçerik & Reklam Planı kararları'),
                      ('"sales","linkedin"],"Pazarlama"),', '"sales","linkedin","dataplan"],"Pazarlama"),', '"linkedin","dataplan"],"Pazarlama"),'),
                      ('areas:["marketing","plan","creative","rivals","sales","linkedin"],items:[', 'areas:["marketing","plan","creative","rivals","sales","linkedin","dataplan"],items:[', '"linkedin","dataplan"],items:['),
                      ('[data-mod="linkedin"]\')||rail', '[data-mod="dataplan"]\')||rail.querySelector(\'[data-mod="linkedin"]\')||rail', '[data-mod="dataplan"]\')||rail'),
                      ('lnmd:{k:"lnmd",t:"LinkedIn reklam promptu",ty:"MD",', VPMD + 'lnmd:{k:"lnmd",t:"LinkedIn reklam promptu",ty:"MD",', 'vpmd:{k:"vpmd"'),
                      ('lnmd:{k:"lnmd",t:"LinkedIn reklam promptu",ty:"MD",', VPAW + 'lnmd:{k:"lnmd",t:"LinkedIn reklam promptu",ty:"MD",', 'vpawmd:{k:"vpawmd"'),
                      ('"salmd","lnmd"]},', '"salmd","lnmd","vpmd"]},', '"lnmd","vpmd"'),
                      ('"lnmd","vpmd"]},', '"lnmd","vpmd","vpawmd"]},', '"vpmd","vpawmd"]},'),
                      ('"salmd","lnmd","mkplan","cvics"]', '"salmd","lnmd","vpmd","mkplan","cvics"]', '"lnmd","vpmd",'),
                      ('"lnmd","vpmd","mkplan","cvics"]', '"lnmd","vpmd","vpawmd","mkplan","cvics"]', '"vpmd","vpawmd","mkplan"'),
                      ('getElementById("sideLinkedinBtn")||document.getElementById("sideSalesBtn")', 'getElementById("sideDataplanBtn")||document.getElementById("sideLinkedinBtn")||document.getElementById("sideSalesBtn")', 'getElementById("sideDataplanBtn")||')],
 "v26-mcp-rec.js": [('["mk_st_tools",["ubersuggest"],["ubersuggest-by-neil-patel"]],', '["mk_st_tools",["ubersuggest"],["ubersuggest-by-neil-patel"]],\n["vp_sources",["ga4"],["google-analytics"]],\n["vp_sources",["gads","kwplanner"],["google-ads"]],\n["vp_sources",["semrush"],["semrush"]],\n["vp_sources",["ahrefs"],["ahrefs"]],', '["vp_sources",["ga4"],["google-analytics"]]'),
                    ('["vp_sources",["ahrefs"],["ahrefs"]],', '["vp_sources",["ahrefs"],["ahrefs"]],\n["vp_aw_platforms",["youtube","demand_gen"],["google-ads"]],\n["vp_aw_platforms",["tiktok"],["tiktok-for-business"]],\n["vp_aw_metrics",["brand_search","direct"],["google-analytics"]],\n["vp_aw_metrics",["share_of_search"],["semrush","similarweb"]],\n["vp_aw_metrics",["mentions"],["pending-brand24","meltwater"]],\n["vp_aw_pr",["releases","expert","data_story"],["meltwater"]],\n["vp_aw_creative","*",["canva"]],', '["vp_aw_platforms",["youtube","demand_gen"]'),
                    ('["vp_aw_creative","*",["canva"]],', '["vp_aw_creative","*",["canva"]],\n["vp_sources",["ai_vis"],["peec-ai","profound"]],\n["vp_tt_plan","*",["tiktok-for-business"]],', '["vp_sources",["ai_vis"]'),
                    ('a==="sales"||a==="linkedin"}),"Pazarlama', 'a==="sales"||a==="linkedin"||a==="dataplan"}),"Pazarlama', 'a==="linkedin"||a==="dataplan"}),"Pazarlama'),
                    ('a==="sales"||a==="linkedin",', 'a==="sales"||a==="linkedin"||a==="dataplan",', 'a==="linkedin"||a==="dataplan",')],
 "v26-whatis.js": [(' linkedin:"LinkedIn reklam kuralları, LinkedIn reklam promptu, Claude promptu ve pazarlama promptu"};',
                    ' linkedin:"LinkedIn reklam kuralları, LinkedIn reklam promptu, Claude promptu ve pazarlama promptu",\n dataplan:"Yıllık içerik ve reklam planı kuralları, Claude promptu ve pazarlama promptu"};',
                    ' dataplan:"Yıllık içerik ve reklam planı kuralları')],
}
DOC_OLD = 'içeren tek bir prompt üretir.</p></div>'
DOC_NEW = ('içeren tek bir prompt üretir.</p><p><b>' + LABEL_H + '</b> (modül şeridinde 13. menü) geçmiş 16 ayın Search Console, GA4 ve Google Ads verisine '
           've SEO araçlarına dayanan yıllık planın kararlarını tutar: kapsam ve hedefler, veri kaynakları ve erişim yolu, satın alma niyeti ve fırsat puanı, '
           'kelime fırsatı eşikleri, rakip içerik açığı, içerik planı kuralları, Meta ve Google reklam planı. Dönem 8.1 Plan &amp; Dönem’den, yayın sıklığı ve '
           'reklam bütçesi Pazarlama kararlarından, rakipler 10.1 Rakip Listesi’nden gelir. Kararlar Proje Kuralları’nda <b>' + LABEL_H + '</b> başlığı altında, '
           'Claude promptunda ve pazarlama promptunda “YILLIK İÇERİK VE REKLAM PLANI” bölümünde ve talimat dosyasının “Yıllık içerik ve reklam planı” fazında yer alır.</p></div>')
PHASE = ('G:LNR});\n let VPR=typeof vpRuleGroups==="function"?vpRuleGroups():[];if(VPR.length)out.push({t:"Yıllık içerik ve reklam planı",'
         'a:"Geçmiş 16 ayın Search Console, GA4 ve Google Ads verisini seçilen erişim yoluyla toplamak; satın alma niyetli kelime fırsatlarını ve rakip içerik açığını raporlamak; '
         'blog, sosyal medya ve reklam planını haftalık ve aylık kurup 8. İçerik Planlama\'ya aktarılabilir biçimde teslim etmek.",G:VPR});')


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
    for t in (CORE, JS, CSS):
        if "</script" in t.lower() or "<!--" in t:
            fail("kaynakta </script ya da <!-- var")
    if 'id="v26-linkedin"' not in s:
        fail("önce docs/linkedin/arayuz_ekle.py çalıştırılmalı")
    for fn, reps in SRC.items():
        src = open(V + fn, encoding="utf-8").read()
        for old, new, done in reps:
            src = once(src, old, new, done, fn)
            s = once(s, old, new, done, "html (" + fn + ")")
        open(V + fn, "w", encoding="utf-8").write(src)
    s = put(s, r"/\*V26-DATAPLAN:BEGIN\*/.*?/\*V26-DATAPLAN:END\*/\n", "/*V26-DATAPLAN:BEGIN*/\n" + CORE + "\n/*V26-DATAPLAN:END*/\n", "function mkRuleGroups(){")
    s = put(s, r'<script id="v26-dataplan">.*?</script>\n', '<script id="v26-dataplan">\n' + JS + "\n</script>\n", '<script id="v26-mobile">')
    s = put(s, r'<style id="v26-dataplan">.*?</style>\n', '<style id="v26-dataplan">\n' + CSS + "\n</style>\n", '<style id="v26-mobile">')
    s = once(s, 's.sub==="sales"||s.sub==="linkedin")?s.sub', 's.sub==="sales"||s.sub==="linkedin"||s.sub==="dataplan")?s.sub', 's.sub==="dataplan")?s.sub')
    s = once(s, 'linkedin:"",common:""}', 'linkedin:"",dataplan:"",common:""}', 'dataplan:"",common:""}')
    s = once(s, 'linkedin:"LinkedIn",common:"Ortak Bilgiler"}', 'linkedin:"LinkedIn",dataplan:"' + LABEL + '",common:"Ortak Bilgiler"}', 'dataplan:"' + LABEL + '",common:')
    s = once(s, 'ca==="linkedin"?"LinkedIn":', 'ca==="linkedin"?"LinkedIn":ca==="dataplan"?"' + LABEL + '":', 'ca==="dataplan"?"')
    s = once(s, 'AREA(s)==="linkedin"?" linkedin', 'AREA(s)==="dataplan"?" yıllık plan içerik planı reklam planı search console analytics ads anahtar kelime fırsat rakip açığı satın alma niyeti pmax meta google 2027":AREA(s)==="linkedin"?" linkedin', 'AREA(s)==="dataplan"?" yıllık')
    s = once(s, 'lnr=lnRuleGroups(),rg=g=>', 'lnr=lnRuleGroups(),vpr=vpRuleGroups(),rg=g=>', 'vpr=vpRuleGroups(),rg=g=>')
    s = once(s, """'<h2 class="areaHead">LinkedIn</h2>'+lnr.map(rg).join(""):"")""",
             """'<h2 class="areaHead">LinkedIn</h2>'+lnr.map(rg).join(""):"")+(vpr.length?'<h2 class="areaHead">""" + LABEL_H + """</h2>'+vpr.map(rg).join(""):"")""",
             '<h2 class="areaHead">' + LABEL_H + '</h2>')
    s = once(s, '${lnPrompt(lnr)}', '${lnPrompt(lnr)}${vpPrompt(vpr)}', '${vpPrompt(vpr)}')
    s = once(s, 'G:LNR});', PHASE, 't:"Yıllık içerik ve reklam planı"')
    s = once(s, 'a==="sales"||a==="linkedin"?"marketing"', 'a==="sales"||a==="linkedin"||a==="dataplan"?"marketing"', 'a==="dataplan"?"marketing"')
    s = once(s, 'areas:["marketing","google","meta","ai","plan","creative","rivals","sales","linkedin"],', 'areas:["marketing","google","meta","ai","plan","creative","rivals","sales","linkedin","dataplan"],', '"ai","plan","creative","rivals","sales","linkedin","dataplan"],')
    s = once(s, 'lnm=ap("linkedin"),', 'lnm=ap("linkedin"),vpm=ap("dataplan"),', 'vpm=ap("dataplan"),')
    s = once(s, '"LinkedIn\'i aç","goArea(\'linkedin\')")}', '"LinkedIn\'i aç","goArea(\'linkedin\')")}${mod("' + LABEL + '",`${vpm[0]} / ${vpm[1]} karar verildi.`,"Planı aç","goArea(\'dataplan\')")}', 'goArea(\'dataplan\')")}')
    s = once(s, '["linkedin","LinkedIn"]];\nfunction dlStat', '["linkedin","LinkedIn"],["dataplan","' + LABEL + '"]];\nfunction dlStat', '["dataplan","' + LABEL + '"]];\nfunction dlStat')
    s = once(s, '["linkedin","LinkedIn","goArea(\'linkedin\')"],', '["linkedin","LinkedIn","goArea(\'linkedin\')"],["dataplan","' + LABEL + '","goArea(\'dataplan\')"],', '["dataplan","' + LABEL + '","goArea(\'dataplan\')"]')
    s = once(s, ' linkedin:"M4 4h16v16H4z', ' dataplan:"' + ICON + '",\n linkedin:"M4 4h16v16H4z', ' dataplan:"' + ICON)
    s = once(s, DOC_OLD, DOC_NEW, '(modül şeridinde 13. menü)')
    open(p, "w", encoding="utf-8").write(s)
    print("tamam")


if __name__ == "__main__":
    main()
