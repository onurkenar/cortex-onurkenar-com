#!/usr/bin/env python3
"""12. LinkedIn menü alanını uygulamaya bağlar (2026-12-10). docs/satis-istihbarati/arayuz_ekle.py'den SONRA çalışır (kancalar onun
metnine yazılır; "uygulandı" işaretleri önektir, tekrar çalıştırma dosyayı değiştirmez). Veriye dokunmaz (linkedin_ekle.py).
Kullanım: python3 -I docs/linkedin/arayuz_ekle.py web-proje-gelistirme.html
- ana betikte /*V26-LINKEDIN:BEGIN*/…END*/ ← docs/v26/v26-linkedin-core.js; <script id="v26-linkedin"> ← v26-linkedin.js,
  <style id="v26-linkedin"> ← v26-linkedin.css (ikisi de v26-mobile'dan önce)
- kancalar: AREA / LAST / AREA_LB "linkedin"; şerit başlığı; arama kelimeleri; Proje Kuralları'nda "LinkedIn" başlığı; Claude
  promptunda LINKEDIN REKLAMLARI; talimat dosyasında "LinkedIn reklamları" fazı; JSON'da Pazarlama Kararları; Özet kartı; İndirmeler
  alan listesi; modül şeridi (MODS + ICON); Dokümantasyon paragrafı.
- v26 kaynakları ve HTML'deki blokları (her ikisinde tam 1 eşleşme): menü numarası (MT_NUM.linkedin = 12, çekmece), alan dashboard'u,
  Yapılacaklar ve Adım Adım Kılavuz, ajan seçilmemiş, Dışa Aktar ajan tablosu ve satırı, MCP önerisi, "Bu nedir?" çıktı listesi."""
import re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
V = ROOT + "/docs/v26/"
CORE = open(V + "v26-linkedin-core.js", encoding="utf-8").read().strip()
import json as _j
JS = open(V + "v26-linkedin.js", encoding="utf-8").read().strip()
JS = JS.replace("/*LN_OBJ_FMT*/{}", "/*LN_OBJ_FMT*/" + _j.dumps(_j.load(open(ROOT + "/docs/linkedin/linkedin.json", encoding="utf-8"))["objFmt"], ensure_ascii=False, separators=(",", ":")))
if "/*LN_OBJ_FMT*/{" not in JS or "/*LN_OBJ_FMT*/{}" in JS:
    sys.exit("HATA: OBJ_FMT yazılamadı")
CSS = open(V + "v26-linkedin.css", encoding="utf-8").read().strip()
ICON = "M4 4h16v16H4zM8 10.5V16M8 7.6v.01M11.5 16v-5.5M11.5 13a2.5 2.5 0 0 1 5 0V16"
LABEL = "LinkedIn"
SDESC = ("LinkedIn reklamları: hesap ve erişim, kampanya hedefleri ve yapısı, teklif ve bütçe, hedefleme ve eşleşen kitleler, reklam türleri "
         "ve ölçüleri, reklam metni ve kreatif, Lead Gen Form ve CRM, Insight Tag ve Conversions API, test ve optimizasyon; seçimlerden "
         "LinkedIn reklam kurulum ve uygulama promptu üretilir.")
GUIDE_STEP = ('\n /* 6e — LinkedIn (2026-12-10) */\n T.push({id:"s-linkedin",sh:"LinkedIn",t:"LinkedIn reklamlarını kurgulayın",mod:"linkedin",'
              'why:"LinkedIn reklamlarının hedefi, kitlesi, reklam türleri, metin kuralları ve ölçümü kampanya açılmadan önce belirlenir; son bölümden Campaign Manager kurulumu, reklam metinleri ve site kodu için tek bir prompt alınır. Pazarlama › Reklam Kanalları\'nda LinkedIn seçiliyse yapılır.",kids:[\n'
              '  decLeaf("linkedin-decide","LinkedIn kararları",cnt(inArea("linkedin")),"Hesap ve erişim, kampanya hedefleri, teklif ve bütçe, hedefleme, reklam türleri, kreatif, Lead Gen Form, Insight Tag ve Conversions API, test. Son bölümden LinkedIn reklam promptunu indirin.")]});')
SAL_GUIDE_END = 'veri zenginleştirme, soğuk erişim dizileri ve ölçüm, adaylar ve şirket profilleri.")]});'
SALMD = 'salmd:{k:"salmd",t:"Satış oyun kitabı",ty:"MD",'
LNMD = ('lnmd:{k:"lnmd",t:"LinkedIn reklam promptu",ty:"MD",d:"LinkedIn kararları: kampanya planı, hedefleme, seçilen reklam türlerinin ölçüleri ve '
        'metin sınırları, Campaign Manager kurulum adımları, reklam metni üretim görevi ve sitedeki Insight Tag / Conversions API işleri; '
        'reklamları kuran ya da reklam metnini yazan Claude oturumuna verilecek tek dosya.",name:()=>window.LN?LN.fname():"linkedin-reklam.md",'
        'gen:()=>LN.md(),ok:()=>has("lnExportBox"),...areaRow(["linkedin"],"LinkedIn"),copy:true},\n ')
SRC = {
 "v26-nav-numbers.js": [('rivals:10,sales:11};', 'rivals:10,sales:11,linkedin:12};', 'sales:11,linkedin:12};'),
                        ('["sideSalesBtn","sales"]]', '["sideSalesBtn","sales"],["sideLinkedinBtn","linkedin"]]', '["sideLinkedinBtn","linkedin"]]')],
 "v26-area-dash.js": [('rivals:"Rakipler",sales:"Satış İstihbaratı"};', 'rivals:"Rakipler",sales:"Satış İstihbaratı",linkedin:"' + LABEL + '"};', 'sales:"Satış İstihbaratı",linkedin:"'),
                      (' sales:"İdeal müşteri', ' linkedin:"' + SDESC + '",\n sales:"İdeal müşteri', ' linkedin:"LinkedIn reklamları:')],
 "v26-todo.js": [('["rivals","Rakipler"],["sales","Satış İstihbaratı"]],', '["rivals","Rakipler"],["sales","Satış İstihbaratı"],["linkedin","' + LABEL + '"]],', '["sales","Satış İstihbaratı"],["linkedin","'),
                 (' RO={', ' RO={"ln_optimize|weekly":"1w","ln_optimize|creative_refresh":"1m","ln_reporting|lead_sync_check":"1m","ln_account_setup|access_review":"3m",', 'RO={"ln_optimize|weekly"')],
 "v26-guide.js": [('sales:["11","Satış İstihbaratı"]};', 'sales:["11","Satış İstihbaratı"],linkedin:["12","' + LABEL + '"]};', 'linkedin:["12","'),
                  (SAL_GUIDE_END, SAL_GUIDE_END + GUIDE_STEP, 'id:"s-linkedin"')],
 "v26-area-dash.js#up": [('${esc(LB[a].toLocaleUpperCase("tr"))} · DASHBOARD', '${esc(a==="linkedin"?"LINKEDIN":LB[a].toLocaleUpperCase("tr"))} · DASHBOARD', 'a==="linkedin"?"LINKEDIN"')],
 "v26-noagent.js": [('"rivals","sales"];', '"rivals","sales","linkedin"];', '"sales","linkedin"];')],
 "v26-phase-agents.js": [('claude:["project","common","marketing","creative","rivals","sales"],prompts:["project","common","marketing","plan","google","meta","ai","creative","rivals","sales"],marketing:["marketing","plan","creative","rivals","sales"],',
                          'claude:["project","common","marketing","creative","rivals","sales","linkedin"],prompts:["project","common","marketing","plan","google","meta","ai","creative","rivals","sales","linkedin"],marketing:["marketing","plan","creative","rivals","sales","linkedin"],',
                          '"sales","linkedin"],prompts')],
 "v26-downloads.js": [(SALMD, LNMD + SALMD, 'lnmd:{k:"lnmd"'),
                      ('"ktmd","salmd"]},', '"ktmd","salmd","lnmd"]},', '"salmd","lnmd"]},'),
                      ('items:["mkjson","mkprompt","ktmd","salmd","mkplan","cvics"]', 'items:["mkjson","mkprompt","ktmd","salmd","lnmd","mkplan","cvics"]', '"salmd","lnmd","mkplan"'),
                      ('["sales","Satış İstihbaratı"]];\nconst ', '["sales","Satış İstihbaratı"],["linkedin","' + LABEL + '"]];\nconst ', '["linkedin","' + LABEL + '"]];\nconst '),
                      ('Rakipler ve Satış İstihbaratı kararları', 'Rakipler, Satış İstihbaratı ve LinkedIn kararları', 'Satış İstihbaratı ve LinkedIn kararları'),
                      ('"rivals","sales"],"Pazarlama"),', '"rivals","sales","linkedin"],"Pazarlama"),', '"sales","linkedin"],"Pazarlama"),'),
                      ('areas:["marketing","plan","creative","rivals","sales"],items:[', 'areas:["marketing","plan","creative","rivals","sales","linkedin"],items:[', '"sales","linkedin"],items:['),
                      ('[data-mod="sales"]\')||rail', '[data-mod="linkedin"]\')||rail.querySelector(\'[data-mod="sales"]\')||rail', '[data-mod="linkedin"]\')||rail'),
                      ('getElementById("sideSalesBtn")||document.getElementById("sideRivalsBtn")', 'getElementById("sideLinkedinBtn")||document.getElementById("sideSalesBtn")||document.getElementById("sideRivalsBtn")', 'getElementById("sideLinkedinBtn")||')],
 "v26-mcp-rec.js": [('a==="rivals"||a==="sales"}),"Pazarlama', 'a==="rivals"||a==="sales"||a==="linkedin"}),"Pazarlama', 'a==="sales"||a==="linkedin"}),"Pazarlama'),
                    ('a==="rivals"||a==="sales",', 'a==="rivals"||a==="sales"||a==="linkedin",', 'a==="sales"||a==="linkedin",')],
 "v26-whatis.js": [(' sales:"Satış istihbaratı kuralları, satış oyun kitabı, Claude promptu ve pazarlama promptu"};',
                    ' sales:"Satış istihbaratı kuralları, satış oyun kitabı, Claude promptu ve pazarlama promptu",\n linkedin:"LinkedIn reklam kuralları, LinkedIn reklam promptu, Claude promptu ve pazarlama promptu"};',
                    ' linkedin:"LinkedIn reklam kuralları')],
}
DOC_OLD = 'talimat dosyasının “Satış istihbaratı ve dışa dönük satış” fazında yer alır.</p></div>'
DOC_NEW = ('talimat dosyasının “Satış istihbaratı ve dışa dönük satış” fazında yer alır.</p><p><b>LinkedIn</b> (modül şeridinde 12. menü) LinkedIn reklamlarını bir arada tutar: '
           'hesap ve erişim, kampanya hedefleri ve yapısı, teklif ve bütçe, hedefleme ve eşleşen kitleler, reklam türleri ve ölçüleri, reklam metni ve kreatif, Lead Gen Form ve CRM, Insight Tag ve Conversions API, test ve optimizasyon. '
           'Kararlar Proje Kuralları’nda <b>LinkedIn</b> başlığı altında, Claude promptunda ve pazarlama promptunda “LINKEDIN REKLAMLARI” bölümünde ve talimat dosyasının “LinkedIn reklamları” fazında yer alır; '
           'son bölüm (Uygulama Promptu) seçimlerden Campaign Manager kurulum adımlarını, reklam metni üretim görevini ve sitedeki Insight Tag / Conversions API işlerini içeren tek bir prompt üretir.</p></div>')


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
    if 'id="v26-salesmenu"' not in s:
        fail("önce docs/satis-istihbarati/arayuz_ekle.py çalıştırılmalı")
    for fn, reps in SRC.items():
        fn = fn.split("#")[0]
        src = open(V + fn, encoding="utf-8").read()
        for old, new, done in reps:
            src = once(src, old, new, done, fn)
            s = once(s, old, new, done, "html (" + fn + ")")
        open(V + fn, "w", encoding="utf-8").write(src)
    s = put(s, r"/\*V26-LINKEDIN:BEGIN\*/.*?/\*V26-LINKEDIN:END\*/\n", "/*V26-LINKEDIN:BEGIN*/\n" + CORE + "\n/*V26-LINKEDIN:END*/\n", "function mkRuleGroups(){")
    s = put(s, r'<script id="v26-linkedin">.*?</script>\n', '<script id="v26-linkedin">\n' + JS + "\n</script>\n", '<script id="v26-mobile">')
    s = put(s, r'<style id="v26-linkedin">.*?</style>\n', '<style id="v26-linkedin">\n' + CSS + "\n</style>\n", '<style id="v26-mobile">')
    s = once(s, 's.sub==="rivals"||s.sub==="sales")?s.sub', 's.sub==="rivals"||s.sub==="sales"||s.sub==="linkedin")?s.sub', 's.sub==="linkedin")?s.sub')
    s = once(s, 'rivals:"",sales:"",common:""}', 'rivals:"",sales:"",linkedin:"",common:""}', 'linkedin:"",common:""}')
    s = once(s, 'sales:"Satış İstihbaratı",common:"Ortak Bilgiler"}', 'sales:"Satış İstihbaratı",linkedin:"' + LABEL + '",common:"Ortak Bilgiler"}', 'linkedin:"' + LABEL + '",common:')
    s = once(s, 'ca==="sales"?"Satış İstihbaratı":', 'ca==="sales"?"Satış İstihbaratı":ca==="linkedin"?"' + LABEL + '":', 'ca==="linkedin"?"')
    s = once(s, 'AREA(s)==="sales"?" satış istihbaratı', 'AREA(s)==="linkedin"?" linkedin reklam campaign manager sponsored content insight tag lead gen form b2b reklam":AREA(s)==="sales"?" satış istihbaratı', 'AREA(s)==="linkedin"?" linkedin')
    s = once(s, 'sal=salRuleGroups(),rg=g=>', 'sal=salRuleGroups(),lnr=lnRuleGroups(),rg=g=>', 'lnr=lnRuleGroups(),rg=g=>')
    s = once(s, """(sal.length?'<h2 class="areaHead">Satış İstihbaratı</h2>'+sal.map(rg).join(""):"")""",
             """(sal.length?'<h2 class="areaHead">Satış İstihbaratı</h2>'+sal.map(rg).join(""):"")+(lnr.length?'<h2 class="areaHead">""" + LABEL + """</h2>'+lnr.map(rg).join(""):"")""",
             '<h2 class="areaHead">' + LABEL + '</h2>')
    s = once(s, '${salPrompt(sal)}', '${salPrompt(sal)}${lnPrompt(lnr)}', '${lnPrompt(lnr)}')
    s = once(s, 'G:SAL});\n return out}', 'G:SAL});\n let LNR=typeof lnRuleGroups==="function"?lnRuleGroups():[];if(LNR.length)out.push({t:"LinkedIn reklamları",a:"Sitede LinkedIn Insight Tag\'ini onaya bağlı kurmak, dönüşüm olaylarını ve Conversions API\'yi bağlamak, Lead Gen Form verisini CRM\'e aktarmak; Campaign Manager\'daki kampanya ve reklam kurulumunu kararlara göre kontrol listesi olarak vermek.",G:LNR});\n return out}', 't:"LinkedIn reklamları"')
    s = once(s, 'a==="rivals"||a==="sales"?"marketing"', 'a==="rivals"||a==="sales"||a==="linkedin"?"marketing"', 'a==="sales"||a==="linkedin"?"marketing"')
    s = once(s, 'areas:["marketing","google","meta","ai","plan","creative","rivals","sales"],', 'areas:["marketing","google","meta","ai","plan","creative","rivals","sales","linkedin"],', '"rivals","sales","linkedin"],')
    s = once(s, 'slm=ap("sales"),', 'slm=ap("sales"),lnm=ap("linkedin"),', 'lnm=ap("linkedin"),')
    s = once(s, '"Satış İstihbaratı\'nı aç","goArea(\'sales\')")}', '"Satış İstihbaratı\'nı aç","goArea(\'sales\')")}${mod("' + LABEL + '",`${lnm[0]} / ${lnm[1]} karar verildi.`,"LinkedIn\'i aç","goArea(\'linkedin\')")}', 'goArea(\'linkedin\')")}')
    s = once(s, '["sales","Satış İstihbaratı"]];\nfunction dlStat', '["sales","Satış İstihbaratı"],["linkedin","' + LABEL + '"]];\nfunction dlStat', '["linkedin","' + LABEL + '"]];\nfunction dlStat')
    s = once(s, '["sales","Satış İstihbaratı","goArea(\'sales\')"],', '["sales","Satış İstihbaratı","goArea(\'sales\')"],["linkedin","' + LABEL + '","goArea(\'linkedin\')"],', '["linkedin","' + LABEL + '","goArea(\'linkedin\')"]')
    s = once(s, ' sales:"M4 8h16v11H4z', ' linkedin:"' + ICON + '",\n sales:"M4 8h16v11H4z', ' linkedin:"' + ICON)
    s = once(s, '(s.group||"Proje yapılandırması")).toLocaleUpperCase("tr");', '(s.group||"Proje yapılandırması")).toLocaleUpperCase("tr").replace(/LİNKEDIN/g,"LINKEDIN");', '.replace(/LİNKEDIN/g,"LINKEDIN");')
    s = once(s, DOC_OLD, DOC_NEW, '<p><b>LinkedIn</b> (modül şeridinde')
    open(p, "w", encoding="utf-8").write(s)
    print("tamam")


if __name__ == "__main__":
    main()
