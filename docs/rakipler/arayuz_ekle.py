#!/usr/bin/env python3
"""10. Rakipler menü alanını uygulamaya bağlar (2026-12-08). docs/kreatif-tasarim/arayuz_ekle.py'den ve öteki v26 betiklerinden
SONRA çalışır (kancalar onların metnine yazılır; "uygulandı" işaretleri önektir, tekrar çalıştırma dosyayı değiştirmez).

Kullanım:
    python3 -I docs/rakipler/arayuz_ekle.py web-proje-gelistirme.html

Yaptıkları:
- ana betikte /*V26-RIVALMENU:BEGIN*/…END*/ ← docs/v26/v26-rivalmenu-core.js (rvaRuleGroups, rvaPrompt, rvaMig; mkRuleGroups'tan
  önce); <style id="v26-rivalmenu"> ve <script id="v26-rivalmenu"> ← v26-rivalmenu.{css,js} (v26-mobile'dan önce)
- kancalar: AREA / LAST / AREA_LB'ye "rivals" ("Rakipler"); auF au_rival_checks'i denetim seçimi sayar (kural değildir, ajan
  eklemez); sol menü başlık şeridi; arama kelimeleri; Proje Kuralları'nda "Rakipler" başlığı ve Claude promptunda RAKİP ANALİZİ VE
  TAKİBİ; talimat dosyasında "Rakip analizi ve takibi" fazı; JSON'da Pazarlama Kararları (rivals → marketing; au_ alanları her
  zaman SEO Denetimi), Rakip Listesi pazarlama ve denetim JSON'larının common kopyasında; Rakip Listesi bölümünde "Bu bilgileri
  kullanan bölümler"; denetim promptunda au_rival_checks Otorite & Bağlantı bölümünde; Özet kartı; İndirmeler alan listesi;
  modül şeridinde "Rakipler" (MODS + ICON); Dokümantasyon paragrafı.
- v26 kaynak dosyaları ve HTML'deki blokları aynı değişiklikle (her ikisinde tam 1 eşleşme): menü numarası (MT_NUM.rivals = 10,
  çekmece düğmesi), alan dashboard'u, Yapılacaklar ve Adım Adım Kılavuz, ajan seçilmemiş kararlar (au_ hariç), Dışa Aktar'daki
  ajan tablosu, İndirmeler (Pazarlama paketi; şerit ve çekmecede Dışa Aktar Rakipler'den sonra), MCP önerisi (au_rival_checks),
  Rakip Aksiyonları & Adaylar betiğindeki menü yolları (v26-rivals.js).
Veriye dokunmaz (docs/rakipler/rakipler_ekle.py).
"""
import json
import re
import sys

ROOT = __file__.rsplit("/docs/", 1)[0]
V = ROOT + "/docs/v26/"
CORE = open(V + "v26-rivalmenu-core.js", encoding="utf-8").read().strip()
JS = open(V + "v26-rivalmenu.js", encoding="utf-8").read().strip()
CSS = open(V + "v26-rivalmenu.css", encoding="utf-8").read().strip()
TR = json.load(open(ROOT + "/docs/rakipler/rakipler.json", encoding="utf-8"))["textReplace"]
ICON = "M12 3v3M12 18v3M3 12h3M18 12h3M12 6.5a5.5 5.5 0 1 0 0 11a5.5 5.5 0 1 0 0-11ZM12 10.5a1.5 1.5 0 1 0 0 3a1.5 1.5 0 1 0 0-3Z"


def fail(m):
    sys.exit("HATA: " + m)


def once(s, old, new, done, where="html", n_exp=1):
    if done in s:
        return s
    n = s.count(old)
    if n != n_exp:
        fail(f"{where}: {n} eşleşme (beklenen {n_exp}): {old[:90]!r}")
    return s.replace(old, new)


def put(s, pattern, block, anchor):
    m = re.search(pattern, s, flags=re.S)
    if m:
        return s[:m.start()] + block + s[m.end():]
    if s.count(anchor) != 1:
        fail("bağlantı noktası tek değil: " + anchor[:60])
    return s.replace(anchor, block + anchor)


GUIDE_STEP = ('\n /* 6c — Rakipler (2026-12-08) */\n T.push({id:"s-rivals",sh:"Rakipler",t:"Rakiplerinizi ve rakip takibini belirleyin",mod:"rivals",'
              'why:"Rakip listesi reklam, SEO ve içerik planının ortak kaynağıdır; rakip analizi, rakip reklam ve SEO takibi ve karşı aksiyonlar bu listeye dayanır. Pazarlama kararlarından sonra, kampanyalar ve içerik üretimi başlamadan önce yapılır.",kids:[\n'
              '  decLeaf("rivals-decide","Rakipler kararları",cnt(inArea("rivals")),"Rakip listesi ve her rakibin ayrıntıları, rakip analizi, Google / Meta / LinkedIn rakip takibi, SEO\'da rakip karşılaştırması, karşı aksiyonlar ve potansiyel müşteri adayları.")]});')

SRC = {
 "v26-nav-numbers.js": [
  ('plan:8,creative:9};', 'plan:8,creative:9,rivals:10};', 'creative:9,rivals:10};'),
  ('["sideCreativeBtn","creative"]]', '["sideCreativeBtn","creative"],["sideRivalsBtn","rivals"]]', '["sideRivalsBtn","rivals"]]')],
 "v26-area-dash.js": [
  ('plan:"İçerik Planlama",creative:"Kreatif Tasarım"};', 'plan:"İçerik Planlama",creative:"Kreatif Tasarım",rivals:"Rakipler"};', 'creative:"Kreatif Tasarım",rivals:"Rakipler"};'),
  ('brief ve görsel üretimi, şablon sistemi ve marka kreatif kılavuzu."};',
   'brief ve görsel üretimi, şablon sistemi ve marka kreatif kılavuzu.",\n rivals:"Rakip listesi ve her rakibin ayrıntıları (profil, ürün, kanal, ölçek, şube, fiyat, reklam), rakip analizi, Google, Meta ve LinkedIn rakip takibi, SEO\'da rakip karşılaştırması, karşı aksiyonlar ve potansiyel müşteri adayları."};',
   ' rivals:"Rakip listesi'),
  ('reklamlar, rakipler ve dışa aktarım."', 'reklamlar ve dışa aktarım."', 'mailing, etkinlikler, reklamlar ve dışa aktarım."')],
 "v26-todo.js": [
  ('["plan","İçerik Planlama"],["creative","Kreatif Tasarım"]],', '["plan","İçerik Planlama"],["creative","Kreatif Tasarım"],["rivals","Rakipler"]],', '["creative","Kreatif Tasarım"],["rivals","Rakipler"]],')],
 "v26-guide.js": [
  ('creative:["9","Kreatif Tasarım"]};', 'creative:["9","Kreatif Tasarım"],rivals:["10","Rakipler"]};', 'rivals:["10","Rakipler"]};'),
  ('Son bölümden marka kreatif kılavuzunu (.md) indirin.")]});', 'Son bölümden marka kreatif kılavuzunu (.md) indirin.")]});' + GUIDE_STEP, 'id:"s-rivals"')],
 "v26-noagent.js": [
  ('const AR=["common","project","marketing","google","meta","ai","plan","creative"];', 'const AR=["common","project","marketing","google","meta","ai","plan","creative","rivals"];', '"creative","rivals"];'),
  ('DATA.fields.forEach(f=>{if(!f||!navF(f))return;', 'DATA.fields.forEach(f=>{if(!f||!navF(f)||/^au_/.test(f.id))return;', '!navF(f)||/^au_/.test(f.id))return;')],
 "v26-phase-agents.js": [
  ('const DLX_AR={claude:["project","common","marketing","creative"],prompts:["project","common","marketing","plan","google","meta","ai","creative"],marketing:["marketing","plan","creative"],',
   'const DLX_AR={claude:["project","common","marketing","creative","rivals"],prompts:["project","common","marketing","plan","google","meta","ai","creative","rivals"],marketing:["marketing","plan","creative","rivals"],',
   'claude:["project","common","marketing","creative","rivals"]')],
 "v26-downloads.js": [
  ('["plan","İçerik Planlama"],["creative","Kreatif Tasarım"]];\nconst ', '["plan","İçerik Planlama"],["creative","Kreatif Tasarım"],["rivals","Rakipler"]];\nconst ', '["rivals","Rakipler"]];\nconst '),
  ('d:"Pazarlama, Google, Meta, Yapay Zekâ, İçerik Planlama ve Kreatif Tasarım kararları, kuralları ve pazarlama promptu.",name:()=>exName("marketing"),gen:()=>J(exData("marketing")),ok:()=>has("exData"),...areaRow(["marketing","google","meta","ai","plan","creative"],"Pazarlama"),',
   'd:"Pazarlama, Google, Meta, Yapay Zekâ, İçerik Planlama, Kreatif Tasarım ve Rakipler kararları, kuralları ve pazarlama promptu.",name:()=>exName("marketing"),gen:()=>J(exData("marketing")),ok:()=>has("exData"),...areaRow(["marketing","google","meta","ai","plan","creative","rivals"],"Pazarlama"),',
   '"creative","rivals"],"Pazarlama"),'),
  ('areas:["marketing","plan","creative"],items:[', 'areas:["marketing","plan","creative","rivals"],items:[', 'areas:["marketing","plan","creative","rivals"],items:['),
  ('let ref=rail.querySelector(\'[data-mod="creative"]\')||', 'let ref=rail.querySelector(\'[data-mod="rivals"]\')||rail.querySelector(\'[data-mod="creative"]\')||', '[data-mod="rivals"]\')||rail'),
  ('p=document.getElementById("sideCreativeBtn")||document.getElementById("sidePlanBtn");', 'p=document.getElementById("sideRivalsBtn")||document.getElementById("sideCreativeBtn")||document.getElementById("sidePlanBtn");', 'getElementById("sideRivalsBtn")||document.getElementById("sideCreativeBtn")')],
 "v26-mcp-rec.js": [
  ('["au_off_checks",["backlinks","link_risk","lost","competitors","gap"],["ahrefs","semrush"]]', '["au_off_checks",["backlinks","link_risk","lost"],["ahrefs","semrush"]],["au_rival_checks",["competitors","gap"],["ahrefs","semrush"]]', '["au_rival_checks",["competitors","gap"]'),
  ('areaOf(f)==="audit"||/^mk_st_/.test(f)', 'areaOf(f)==="audit"||/^(mk_st_|au_)/.test(f)', '/^(mk_st_|au_)/.test(f)'),
  ('return a==="marketing"||a==="plan"||a==="creative"}),"Pazarlama ve içerik işlerinde', 'return a==="marketing"||a==="plan"||a==="creative"||a==="rivals"}),"Pazarlama ve içerik işlerinde', 'a==="creative"||a==="rivals"}),"Pazarlama'),
  ('marketing:a=>a==="marketing"||a==="plan"||a==="creative",', 'marketing:a=>a==="marketing"||a==="plan"||a==="creative"||a==="rivals",', 'a==="creative"||a==="rivals",')],
}

DOC_OLD = 'marka kreatif kılavuzu (.md) olarak da alınır.</p></div>'
DOC_NEW = ('marka kreatif kılavuzu (.md) olarak da alınır.</p><p><b>Rakipler</b> (modül şeridinde 10. menü) rakiplerle ilgili bütün kararları bir arada tutar: '
           'Rakip Listesi (her rakibin adı, sitesi, türü ve Rakip Analizi açıkken profil, ürün, kanal, ölçek, şube, fiyat ve reklam ayrıntıları), Rakip Analizi, '
           'Rakip Reklam ve Sosyal Medya Takibi (Google Reklam Şeffaflık Merkezi, Açık Artırma Bilgileri, Meta Reklam Kütüphanesi, rakip Meta reklam kaydı, LinkedIn rakip takibi), '
           'SEO’da Rakip Karşılaştırması (SEO araçlarıyla rakip analizi ve SEO denetiminin rakip kontrolleri) ve Rakip Aksiyonları &amp; Adaylar. '
           'Rakip listesi tek kaynaktır; Google Ads, Meta Ads, SEO Araçları, içerik planı ve SEO denetimi bu listeyi kullanır. Kararlar Proje Kuralları’nda <b>Rakipler</b> başlığı altında, '
           'Claude promptunda ve pazarlama promptunda “RAKİP ANALİZİ VE TAKİBİ” bölümünde ve talimat dosyasının “Rakip analizi ve takibi” fazında yer alır; '
           'SEO denetiminin rakip kontrolleri kural değildir, denetim promptuna yazılır.</p></div>')


def main():
    if len(sys.argv) != 2:
        fail("kullanım: arayuz_ekle.py <html>")
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for t in (CORE, JS, CSS):
        if "</script" in t.lower() or "<!--" in t:
            fail("kaynakta </script ya da <!-- var")
    if 'id="v26-creative"' not in s:
        fail("önce docs/kreatif-tasarim/arayuz_ekle.py çalıştırılmalı")
    if "function rvaRuleGroups" in s.replace(CORE, "") and "/*V26-RIVALMENU:BEGIN*/" not in s:
        fail("rvaRuleGroups adı başka yerde kullanılıyor")

    for fn, reps in SRC.items():
        src = open(V + fn, encoding="utf-8").read()
        for old, new, done in reps:
            src = once(src, old, new, done, fn)
            s = once(s, old, new, done, "html (" + fn + ")")
        open(V + fn, "w", encoding="utf-8").write(src)

    # Rakip Aksiyonları & Adaylar betiğindeki menü yolları — HTML'deki blok ve kaynak dosya ayrı ayrı (biri önceden güncellenmiş olabilir)
    def trs(t):
        for a, b in TR:
            t = t.replace(a, b)
        return t
    m = re.search(r'(<script id="v26-rivals">)(.*?)(</script>)', s, flags=re.S)
    if not m:
        fail('<script id="v26-rivals"> bloğu yok')
    s = s[:m.start(2)] + trs(m.group(2)) + s[m.end(2):]
    rf = V + "v26-rivals.js"
    rv = open(rf, encoding="utf-8").read()
    if trs(rv) != rv:
        open(rf, "w", encoding="utf-8").write(trs(rv))

    s = put(s, r"/\*V26-RIVALMENU:BEGIN\*/.*?/\*V26-RIVALMENU:END\*/\n", "/*V26-RIVALMENU:BEGIN*/\n" + CORE + "\n/*V26-RIVALMENU:END*/\n", "function mkRuleGroups(){")
    s = put(s, r'<style id="v26-rivalmenu">.*?</style>\n', '<style id="v26-rivalmenu">\n' + CSS + "\n</style>\n", '<style id="v26-mobile">')
    s = put(s, r'<script id="v26-rivalmenu">.*?</script>\n', '<script id="v26-rivalmenu">\n' + JS + "\n</script>\n", '<script id="v26-mobile">')

    s = once(s, 's.sub==="plan"||s.sub==="creative")?s.sub', 's.sub==="plan"||s.sub==="creative"||s.sub==="rivals")?s.sub', 's.sub==="rivals")?s.sub')
    s = once(s, 'creative:"",common:""}', 'creative:"",rivals:"",common:""}', 'rivals:"",common:""}')
    s = once(s, 'creative:"Kreatif Tasarım",common:"Ortak Bilgiler"}', 'creative:"Kreatif Tasarım",rivals:"Rakipler",common:"Ortak Bilgiler"}', 'rivals:"Rakipler",common:"Ortak Bilgiler"}')
    s = once(s, 'auF=f=>AU(SI[f.section]);', 'auF=f=>AU(SI[f.section])||f.id==="au_rival_checks";', 'f.id==="au_rival_checks";')
    s = once(s, 'ca==="creative"?"Kreatif Tasarım":', 'ca==="creative"?"Kreatif Tasarım":ca==="rivals"?"Rakipler":', 'ca==="rivals"?"Rakipler":')
    s = once(s, 'AREA(s)==="creative"?" kreatif tasarım marka çizgisi görsel kılavuz reels post broşür afiş şablon":""',
             'AREA(s)==="creative"?" kreatif tasarım marka çizgisi görsel kılavuz reels post broşür afiş şablon":AREA(s)==="rivals"?" rakipler rakip analizi rekabet rakip reklam takibi karşı aksiyon competitor":""',
             'AREA(s)==="rivals"?" rakipler')
    s = once(s, 'kt=ktRuleGroups(),rg=g=>', 'kt=ktRuleGroups(),rva=rvaRuleGroups(),rg=g=>', 'rva=rvaRuleGroups(),rg=g=>')
    s = once(s, """(kt.length?'<h2 class="areaHead">Kreatif Tasarım</h2>'+kt.map(rg).join(""):"")""",
             """(kt.length?'<h2 class="areaHead">Kreatif Tasarım</h2>'+kt.map(rg).join(""):"")+(rva.length?'<h2 class="areaHead">Rakipler</h2>'+rva.map(rg).join(""):"")""",
             '<h2 class="areaHead">Rakipler</h2>')
    s = once(s, '${ktPrompt(kt)}', '${ktPrompt(kt)}${rvaPrompt(rva)}', '${rvaPrompt(rva)}')
    s = once(s, 'G:KT});\n return out}',
             'G:KT});\n let RVA=typeof rvaRuleGroups==="function"?rvaRuleGroups():[];if(RVA.length)out.push({t:"Rakip analizi ve takibi",a:"Rakip listesini ve ayrıntılarını içerik planına ve raporlara aktarmak; rakip reklam ve SEO takibini, karşı aksiyonları ve potansiyel müşteri adaylarını kararlara göre kurmak. Rakip içeriği ve reklamı kopyalanmaz; herkese açık olmayan veriye erişilmez.",G:RVA});\n return out}',
             't:"Rakip analizi ve takibi"')
    s = once(s, 'function exOwn(k){let f=FI[k];if(f){let a=AREA(SI[f.section]);return a==="marketing"||a==="google"||a==="meta"||a==="ai"||a==="plan"||a==="creative"?"marketing"',
             'function exOwn(k){let f=FI[k];if(f&&/^au_/.test(k))return "audit";if(f){let a=AREA(SI[f.section]);return a==="marketing"||a==="google"||a==="meta"||a==="ai"||a==="plan"||a==="creative"||a==="rivals"?"marketing"',
             'if(f&&/^au_/.test(k))return "audit";')
    s = once(s, 'areas:["marketing","google","meta","ai","plan","creative"],', 'areas:["marketing","google","meta","ai","plan","creative","rivals"],', 'areas:["marketing","google","meta","ai","plan","creative","rivals"],')
    s = once(s, 'hesaplar, rakipler,', 'hesaplar,', 'rakip listesi ve rakip analizi, ürün tanıtımı')
    s = once(s, 'rakip analizi, ürün tanıtımı', 'rakip listesi ve rakip analizi, ürün tanıtımı', 'rakip listesi ve rakip analizi, ürün tanıtımı')
    s = once(s, 'if(AREA(SI[f.section])==="common"&&isset(f))o[f.id]=state[f.id]', 'if((AREA(SI[f.section])==="common"||f.id==="oc_competitors")&&isset(f))o[f.id]=state[f.id]', '||f.id==="oc_competitors")&&isset(f))o[f.id]')
    s = once(s, 'if(f&&AREA(SI[f.section])==="common"&&empty(s[k]))s[k]=v', 'if(f&&(AREA(SI[f.section])==="common"||k==="oc_competitors")&&empty(s[k]))s[k]=v', '||k==="oc_competitors")&&empty(s[k]))s[k]=v', n_exp=2)
    s = once(s, 'if(!s||AREA(s)!=="common")return "";', 'if(!s||(AREA(s)!=="common"&&s.id!=="oc_rivals"))return "";', 's.id!=="oc_rivals"))return "";')
    s = once(s, 'let fs=auFs(s);if(!fs.length)return;', 'let fs=auFs(s).concat(s.id==="au_offpage"&&auOn("au_rival_checks")?[FI.au_rival_checks]:[]);if(!fs.length)return;', 'auOn("au_rival_checks")?[FI.au_rival_checks]')
    s = once(s, 'function auRivals(P){let v=auOn("au_off_checks")?state.au_off_checks:[]', 'function auRivals(P){let v=auOn("au_rival_checks")?state.au_rival_checks:[]', 'auOn("au_rival_checks")?state.au_rival_checks:[]')
    s = once(s, '"- Karşılaştırılacak rakipler (Ortak Bilgiler › Rakipler):', '"- Karşılaştırılacak rakipler (Rakipler › Rakip Listesi):', 'rakipler (Rakipler › Rakip Listesi):')
    s = once(s, 'if(auOn("au_off_checks")&&["competitors","gap","serp"].some(x=>state.au_off_checks.includes(x))&&!ocRivals().length)',
             'if(auOn("au_rival_checks")&&["competitors","gap","serp"].some(x=>state.au_rival_checks.includes(x))&&!ocRivals().length)',
             'state.au_rival_checks.includes(x))&&!ocRivals()')
    s = once(s, 'auLink("oc_competitors","Ortak Bilgiler › Rakipler")', 'auLink("oc_competitors","Rakipler › Rakip Listesi")', 'auLink("oc_competitors","Rakipler › Rakip Listesi")')

    s = once(s, 'kt=ap("creative"),', 'kt=ap("creative"),rvm=ap("rivals"),', 'rvm=ap("rivals"),')
    s = once(s, '"Kuralları aç","goArea(\'creative\')")}', '"Kuralları aç","goArea(\'creative\')")}${mod("Rakipler",`${rvm[0]} / ${rvm[1]} karar verildi.`,"Rakipleri aç","goArea(\'rivals\')")}', '"Rakipleri aç","goArea(\'rivals\')")}')
    s = once(s, '["creative","Kreatif Tasarım"]];\nfunction dlStat', '["creative","Kreatif Tasarım"],["rivals","Rakipler"]];\nfunction dlStat', '["rivals","Rakipler"]];\nfunction dlStat')
    s = once(s, '["creative","Kreatif Tasarım","goArea(\'creative\')"],', '["creative","Kreatif Tasarım","goArea(\'creative\')"],["rivals","Rakipler","goArea(\'rivals\')"],', '["rivals","Rakipler","goArea(\'rivals\')"]')
    s = once(s, ' creative:"M4 20l4.5', ' rivals:"' + ICON + '",\n creative:"M4 20l4.5', ' rivals:"M12 3v3')
    s = once(s, DOC_OLD, DOC_NEW, '<p><b>Rakipler</b> (modül şeridinde')

    open(p, "w", encoding="utf-8").write(s)
    print("tamam")


if __name__ == "__main__":
    main()
