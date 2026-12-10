#!/usr/bin/env python3
"""11. Satış İstihbaratı menü alanını uygulamaya bağlar (2026-12-10). docs/rakipler/arayuz_ekle.py'den SONRA çalışır (kancalar onun
metnine yazılır; "uygulandı" işaretleri önektir, tekrar çalıştırma dosyayı değiştirmez). Veriye dokunmaz (satis_ekle.py).
Kullanım: python3 -I docs/satis-istihbarati/arayuz_ekle.py web-proje-gelistirme.html
- ana betikte /*V26-SALESMENU:BEGIN*/…END*/ ← docs/v26/v26-salesmenu-core.js; <script id="v26-salesmenu"> ← v26-salesmenu.js
- kancalar: AREA / LAST / AREA_LB "sales"; şerit başlığı; arama kelimeleri; Proje Kuralları'nda "Satış İstihbaratı" başlığı; Claude
  promptunda SATIŞ İSTİHBARATI VE DIŞA DÖNÜK SATIŞ; talimat dosyasında "Satış istihbaratı ve dışa dönük satış" fazı; JSON'da
  Pazarlama Kararları; Özet kartı; İndirmeler alan listesi; modül şeridi (MODS + ICON); Dokümantasyon paragrafı.
- v26 kaynakları ve HTML'deki blokları (her ikisinde tam 1 eşleşme): menü numarası (MT_NUM.sales = 11, çekmece), alan dashboard'u,
  Yapılacaklar ve Adım Adım Kılavuz, ajan seçilmemiş, Dışa Aktar ajan tablosu, İndirmeler, MCP önerisi; v26-rivals.js'teki
  "Rakip Aksiyonları & Adaylar" adı ve aday kuralının kaynak cümlesi."""
import re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
V = ROOT + "/docs/v26/"
CORE = open(V + "v26-salesmenu-core.js", encoding="utf-8").read().strip()
JS = open(V + "v26-salesmenu.js", encoding="utf-8").read().strip()
SJS = open(V + "v26-sales.js", encoding="utf-8").read().strip()
SCSS = open(V + "v26-sales.css", encoding="utf-8").read().strip()
ICON = "M4 8h16v11H4zM9 8V5.5h6V8M4 13h16"
LABEL = "Satış İstihbaratı"
SDESC = ("İdeal müşteri profili ve hedef hesaplar, satın alma sinyalleri, aday bulma araçları ve soğuk erişim kuralları, veri zenginleştirme "
         "ve doğrulama, soğuk erişim dizileri ve ölçüm, potansiyel müşteri adayları ve firmanın şirket / dizin profilleri.")
TR_RIV = [("Rakip Aksiyonları & Adaylar", "Rakip Aksiyonları"),
          ("Adaylar rakip rehber / pazaryeri sitelerinde listelenen işletmelerden yalnız kamuya açık bilgilerle derlenir;",
           "Adaylar rakip rehber / pazaryeri sitelerinden, aday bulma araçlarından ve etkinliklerden yalnız iş iletişim bilgileriyle derlenir (kişisel veri kuralları Satış İstihbaratı › Aday Bulma Araçları ve Soğuk Erişim Kuralları'nda);")]
GUIDE_STEP = ('\n /* 6d — Satış İstihbaratı (2026-12-10) */\n T.push({id:"s-sales",sh:"Satış İstihbaratı",t:"Dışa dönük satışı kurgulayın",mod:"sales",'
              'why:"İdeal müşteri profili, hedef hesaplar, satın alma sinyalleri, aday bulma araçları ve soğuk erişim kuralları satış ekibinin kime, ne zaman ve hangi kurallarla ulaşacağını belirler. Rakip listesinden sonra, soğuk erişim başlamadan önce yapılır.",kids:[\n'
              '  decLeaf("sales-decide","Satış İstihbaratı kararları",cnt(inArea("sales")),"ICP ve hedef hesaplar, sinyaller, aday bulma araçları ve kişisel veri kuralları, veri zenginleştirme, soğuk erişim dizileri ve ölçüm, adaylar ve şirket profilleri.")]});')
RIV_GUIDE_OLD = 'karşı aksiyonlar ve potansiyel müşteri adayları.")]});'
KT = 'ktmd:{k:"ktmd",t:"Marka kreatif kılavuzu",ty:"MD",'
SAL = 'salmd:{k:"salmd",t:"Satış oyun kitabı",ty:"MD",d:"Satış İstihbaratı kararları: hedef kitleler, ideal müşteri profili, sinyaller, araç ve kişisel veri kuralları, erişim dizileri, rakip kartları ve öncelikli hesaplar; satış ekibine ve satış işini yürüten Claude oturumuna verilecek tek dosya.",name:()=>window.SAL?SAL.fname():"satis-oyun-kitabi.md",gen:()=>SAL.playbookMd(),ok:()=>has("salExportBox"),...areaRow(["sales"],"Satış İstihbaratı"),copy:true},\n '
SRC = {
 "v26-nav-numbers.js": [('creative:9,rivals:10};', 'creative:9,rivals:10,sales:11};', 'rivals:10,sales:11};'),
                        ('["sideRivalsBtn","rivals"]]', '["sideRivalsBtn","rivals"],["sideSalesBtn","sales"]]', '["sideSalesBtn","sales"]]')],
 "v26-area-dash.js": [('creative:"Kreatif Tasarım",rivals:"Rakipler"};', 'creative:"Kreatif Tasarım",rivals:"Rakipler",sales:"' + LABEL + '"};', 'rivals:"Rakipler",sales:"'),
                      ('karşı aksiyonlar ve potansiyel müşteri adayları."};', 'karşı aksiyonlar.",\n sales:"' + SDESC + '"};', ' sales:"İdeal müşteri')],
 "v26-todo.js": [('["creative","Kreatif Tasarım"],["rivals","Rakipler"]],', '["creative","Kreatif Tasarım"],["rivals","Rakipler"],["sales","' + LABEL + '"]],', '["rivals","Rakipler"],["sales","'),
                 (' RC={kt_review:', ' RC={si_refresh:{"90d":"3m","180d":"6m"},kt_review:', 'RC={si_refresh:'),
                 (' RO={', ' RO={"si_tiers|tiered":"3m","si_tiers|abm":"3m","si_signal_sources|kap":"1w","si_signal_sources|ekap":"1w","si_signal_sources|review_intent":"1w","si_signal_sources|news":"1w","si_b2g_sources|ekap":"1w","si_verify|bounce_feedback":"1m",', 'RO={"si_tiers|tiered"')],
 "v26-guide.js": [('rivals:["10","Rakipler"]};', 'rivals:["10","Rakipler"],sales:["11","' + LABEL + '"]};', 'sales:["11","'),
                  (RIV_GUIDE_OLD, 'karşı aksiyonlar.")]});' + GUIDE_STEP, 'id:"s-sales"')],
 "v26-noagent.js": [('"creative","rivals"];', '"creative","rivals","sales"];', '"rivals","sales"];')],
 "v26-phase-agents.js": [('claude:["project","common","marketing","creative","rivals"],prompts:["project","common","marketing","plan","google","meta","ai","creative","rivals"],marketing:["marketing","plan","creative","rivals"],',
                          'claude:["project","common","marketing","creative","rivals","sales"],prompts:["project","common","marketing","plan","google","meta","ai","creative","rivals","sales"],marketing:["marketing","plan","creative","rivals","sales"],',
                          '"creative","rivals","sales"],prompts')],
 "v26-downloads.js": [(KT, SAL + KT, 'salmd:{k:"salmd"'),
                      ('"yzmd","ktmd"]},', '"yzmd","ktmd","salmd"]},', '"ktmd","salmd"]},'),
                      ('items:["mkjson","mkprompt","ktmd","mkplan","cvics"]', 'items:["mkjson","mkprompt","ktmd","salmd","mkplan","cvics"]', '"ktmd","salmd","mkplan"'),
                      ('["rivals","Rakipler"]];\nconst ', '["rivals","Rakipler"],["sales","' + LABEL + '"]];\nconst ', '["sales","' + LABEL + '"]];\nconst '),
                      ('Kreatif Tasarım ve Rakipler kararları', 'Kreatif Tasarım, Rakipler ve Satış İstihbaratı kararları', 'Rakipler ve Satış İstihbaratı kararları'),
                      ('"creative","rivals"],"Pazarlama"),', '"creative","rivals","sales"],"Pazarlama"),', '"rivals","sales"],"Pazarlama"),'),
                      ('areas:["marketing","plan","creative","rivals"],items:[', 'areas:["marketing","plan","creative","rivals","sales"],items:[', '"rivals","sales"],items:['),
                      ('[data-mod="rivals"]\')||rail', '[data-mod="sales"]\')||rail.querySelector(\'[data-mod="rivals"]\')||rail', '[data-mod="sales"]\')||rail'),
                      ('getElementById("sideRivalsBtn")||document.getElementById("sideCreativeBtn")', 'getElementById("sideSalesBtn")||document.getElementById("sideRivalsBtn")||document.getElementById("sideCreativeBtn")', 'getElementById("sideSalesBtn")||')],
 "v26-mcp-rec.js": [(' ["crm_sync",["hubspot"],["hubspot"]],', ' ["mk_prospect_tools",["apollo"],["apollo"]],["mk_prospect_tools",["zoominfo"],["zoominfo"]],["mk_prospect_tools",["lusha"],["lusha"]],["mk_prospect_tools",["crunchbase"],["crunchbase-mcp"]],\n ["si_signal_sources",["crunchbase"],["crunchbase-mcp"]],["si_signal_sources",["traffic"],["similarweb"]],\n ["crm_sync",["hubspot"],["hubspot"]],', '["mk_prospect_tools",["apollo"],["apollo"]]'),
                    ('a==="creative"||a==="rivals"}),"Pazarlama', 'a==="creative"||a==="rivals"||a==="sales"}),"Pazarlama', 'a==="rivals"||a==="sales"}),"Pazarlama'),
                    ('a==="creative"||a==="rivals",', 'a==="creative"||a==="rivals"||a==="sales",', 'a==="rivals"||a==="sales",')],
}
DOC_OLD = 'SEO denetiminin rakip kontrolleri kural değildir, denetim promptuna yazılır.</p></div>'
DOC_NEW = ('SEO denetiminin rakip kontrolleri kural değildir, denetim promptuna yazılır.</p><p><b>Satış İstihbaratı</b> (modül şeridinde 11. menü) dışa dönük B2B satışı bir arada tutar: '
           'İdeal Müşteri Profili ve Hedef Hesaplar (uygun müşteri ölçütleri, hedef dışı firmalar, satın alma komitesi, hesap katmanları, hedef hesap listesi), Satın Alma Sinyalleri ve Tetikleyiciler, '
           'Aday Bulma Araçları ve Soğuk Erişim Kuralları (Apollo.io, ZoomInfo, Lusha, Cognism, Kaspr, Seamless.AI, Hunter.io, LinkedIn Sales Navigator, Crunchbase; KVKK ve ticari ileti kuralları), '
           'Veri Zenginleştirme ve Doğrulama, Soğuk Erişim Dizileri ve Ölçüm, Potansiyel Müşteri Adayları ve Şirket ve Dizin Profilleri (Crunchbase, PitchBook, Dealroom, GoodFirms, Clutch, G2, Capterra …). '
           'Kararlar Proje Kuralları’nda <b>Satış İstihbaratı</b> başlığı altında, Claude promptunda ve pazarlama promptunda “SATIŞ İSTİHBARATI VE DIŞA DÖNÜK SATIŞ” bölümünde ve talimat dosyasının “Satış istihbaratı ve dışa dönük satış” fazında yer alır.</p></div>')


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
    for t in (CORE, JS, SJS, SCSS):
        if "</script" in t.lower() or "<!--" in t:
            fail("kaynakta </script ya da <!-- var")
    if 'id="v26-rivalmenu"' not in s:
        fail("önce docs/rakipler/arayuz_ekle.py çalıştırılmalı")
    for fn, reps in SRC.items():
        src = open(V + fn, encoding="utf-8").read()
        for old, new, done in reps:
            src = once(src, old, new, done, fn)
            s = once(s, old, new, done, "html (" + fn + ")")
        open(V + fn, "w", encoding="utf-8").write(src)
    # v26-rivals.js: HTML bloğu ve kaynak ayrı ayrı
    def trs(t):
        for a, b in TR_RIV:
            t = t.replace(a, b)
        return t
    m = re.search(r'(<script id="v26-rivals">)(.*?)(</script>)', s, flags=re.S)
    if not m:
        fail('<script id="v26-rivals"> yok')
    s = s[:m.start(2)] + trs(m.group(2)) + s[m.end(2):]
    rf = V + "v26-rivals.js"
    rv = open(rf, encoding="utf-8").read()
    if trs(rv) != rv:
        open(rf, "w", encoding="utf-8").write(trs(rv))
    s = put(s, r"/\*V26-SALESMENU:BEGIN\*/.*?/\*V26-SALESMENU:END\*/\n", "/*V26-SALESMENU:BEGIN*/\n" + CORE + "\n/*V26-SALESMENU:END*/\n", "function mkRuleGroups(){")
    s = put(s, r'<script id="v26-salesmenu">.*?</script>\n', '<script id="v26-salesmenu">\n' + JS + "\n</script>\n", '<script id="v26-mobile">')
    s = put(s, r'<script id="v26-sales">.*?</script>\n', '<script id="v26-sales">\n' + SJS + "\n</script>\n", '<script id="v26-mobile">')
    s = put(s, r'<style id="v26-sales">.*?</style>\n', '<style id="v26-sales">\n' + SCSS + "\n</style>\n", '<style id="v26-mobile">')
    s = once(s, 's.sub==="creative"||s.sub==="rivals")?s.sub', 's.sub==="creative"||s.sub==="rivals"||s.sub==="sales")?s.sub', 's.sub==="sales")?s.sub')
    s = once(s, 'rivals:"",common:""}', 'rivals:"",sales:"",common:""}', 'sales:"",common:""}')
    s = once(s, 'rivals:"Rakipler",common:"Ortak Bilgiler"}', 'rivals:"Rakipler",sales:"' + LABEL + '",common:"Ortak Bilgiler"}', 'sales:"' + LABEL + '",common:')
    s = once(s, 'ca==="rivals"?"Rakipler":', 'ca==="rivals"?"Rakipler":ca==="sales"?"' + LABEL + '":', 'ca==="sales"?"')
    s = once(s, 'karşı aksiyon competitor":""', 'karşı aksiyon competitor":AREA(s)==="sales"?" satış istihbaratı aday bulma prospecting icp ideal müşteri hedef hesap abm sinyal soğuk erişim outbound apollo crunchbase":""', 'AREA(s)==="sales"?" satış')
    s = once(s, 'rva=rvaRuleGroups(),rg=g=>', 'rva=rvaRuleGroups(),sal=salRuleGroups(),rg=g=>', 'sal=salRuleGroups(),rg=g=>')
    s = once(s, """(rva.length?'<h2 class="areaHead">Rakipler</h2>'+rva.map(rg).join(""):"")""",
             """(rva.length?'<h2 class="areaHead">Rakipler</h2>'+rva.map(rg).join(""):"")+(sal.length?'<h2 class="areaHead">""" + LABEL + """</h2>'+sal.map(rg).join(""):"")""",
             '<h2 class="areaHead">' + LABEL + '</h2>')
    s = once(s, '${rvaPrompt(rva)}', '${rvaPrompt(rva)}${salPrompt(sal)}', '${salPrompt(sal)}')
    s = once(s, 'G:RVA});\n return out}', 'G:RVA});\n let SAL=typeof salRuleGroups==="function"?salRuleGroups():[];if(SAL.length)out.push({t:"Satış istihbaratı ve dışa dönük satış",a:"Hedef hesap listesini, satın alma sinyallerini, aday bulma ve zenginleştirme araçlarının entegrasyonlarını, soğuk erişim dizilerini ve ölçümü kararlara göre kurmak; aday verisinde KVKK ve ticari ileti kurallarını uygulamak.",G:SAL});\n return out}', 't:"Satış istihbaratı ve dışa dönük satış"')
    s = once(s, 'a==="creative"||a==="rivals"?"marketing"', 'a==="creative"||a==="rivals"||a==="sales"?"marketing"', 'a==="rivals"||a==="sales"?"marketing"')
    s = once(s, 'areas:["marketing","google","meta","ai","plan","creative","rivals"],', 'areas:["marketing","google","meta","ai","plan","creative","rivals","sales"],', '"creative","rivals","sales"],')
    s = once(s, 'rvm=ap("rivals"),', 'rvm=ap("rivals"),slm=ap("sales"),', 'slm=ap("sales"),')
    s = once(s, '"Rakipleri aç","goArea(\'rivals\')")}', '"Rakipleri aç","goArea(\'rivals\')")}${mod("' + LABEL + '",`${slm[0]} / ${slm[1]} karar verildi.`,"Satış İstihbaratı\'nı aç","goArea(\'sales\')")}', 'goArea(\'sales\')")}')
    s = once(s, '["rivals","Rakipler"]];\nfunction dlStat', '["rivals","Rakipler"],["sales","' + LABEL + '"]];\nfunction dlStat', '["sales","' + LABEL + '"]];\nfunction dlStat')
    s = once(s, '["rivals","Rakipler","goArea(\'rivals\')"],', '["rivals","Rakipler","goArea(\'rivals\')"],["sales","' + LABEL + '","goArea(\'sales\')"],', '["sales","' + LABEL + '","goArea(\'sales\')"]')
    s = once(s, ' rivals:"M12 3v3', ' sales:"' + ICON + '",\n rivals:"M12 3v3', ' sales:"' + ICON)
    s = once(s, DOC_OLD, DOC_NEW, '<p><b>Satış İstihbaratı</b> (modül şeridinde')
    open(p, "w", encoding="utf-8").write(s)
    print("tamam")


if __name__ == "__main__":
    main()
