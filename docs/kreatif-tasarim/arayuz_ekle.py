#!/usr/bin/env python3
"""9. Kreatif Tasarım menü alanını uygulamaya bağlar (2026-12-03). docs/v26/icerik_planlama_ekle.py'den ve öteki v26 betiklerinden
SONRA çalışır (kancalar onların metnine yazılır; "uygulandı" işaretleri önektir, tekrar çalıştırma dosyayı değiştirmez).

Kullanım:
    python3 -I docs/kreatif-tasarim/arayuz_ekle.py web-proje-gelistirme.html

Yaptıkları:
- ana betikte /*V26-CREATIVE:BEGIN*/…END*/ ← docs/v26/v26-creative-core.js (ktRuleGroups, ktPrompt, ktSetupMd, ktExportBox;
  mkRuleGroups'tan önce); <style id="v26-creative"> ve <script id="v26-creative"> ← v26-creative.{css,js} (v26-mobile'dan önce)
- kancalar: AREA / LAST / AREA_LB'ye "creative" ("Kreatif Tasarım"); sol menü başlık şeridi; arama kelimeleri; Proje Kuralları'nda
  "Kreatif Tasarım" başlığı ve Claude promptunda KREATİF TASARIM KURALLARI; talimat dosyasında "Kreatif tasarım ve marka çizgisi"
  fazı; JSON'da Pazarlama Kararları (kt_ → marketing, areas'a "creative", creativeGuide), proje dosyasında creativeGuide;
  kt_report bölümünde ktExportBox; Özet kartı; İndirmeler alan listesi; modül şeridinde "Kreatif Tasarım" (MODS + ICON);
  Dokümantasyon paragrafı.
- v26 kaynak dosyaları ve HTML'deki blokları aynı değişiklikle (her ikisinde tam 1 eşleşme): menü numarası (MT_NUM.creative = 9,
  çekmece düğmesi), alan dashboard'u, Yapılacaklar (ana menü listesi, kt_review yinelenen görevi) ve Adım Adım Kılavuz,
  ajan seçilmemiş kararlar, Dışa Aktar'daki ajan tablosu, İndirmeler (ktmd satırı — Pazarlama, Claude Design ve Promptlar
  paketleri; şerit ve çekmecede Dışa Aktar Kreatif Tasarım'dan sonra), MCP önerisi (kt_tool → Figma / Canva / Adobe).
Veriye dokunmaz (docs/kreatif-tasarim/kt_ekle.py).
"""
import re
import sys

ROOT = __file__.rsplit("/docs/", 1)[0]
V = ROOT + "/docs/v26/"
CORE = open(V + "v26-creative-core.js", encoding="utf-8").read().strip()
JS = open(V + "v26-creative.js", encoding="utf-8").read().strip()
CSS = open(V + "v26-creative.css", encoding="utf-8").read().strip()
ICON = "M4 20l4.5-1 10-10a2.1 2.1 0 0 0-3-3l-10 10L4 20ZM14 7l3 3M4 4h7M4 8h4"


def fail(m):
    sys.exit("HATA: " + m)


def once(s, old, new, done, where="html"):
    if done in s:
        return s
    n = s.count(old)
    if n != 1:
        fail(f"{where}: {n} eşleşme: {old[:90]!r}")
    return s.replace(old, new)


def put(s, pattern, block, anchor):
    m = re.search(pattern, s, flags=re.S)
    if m:
        return s[:m.start()] + block + s[m.end():]
    if s.count(anchor) != 1:
        fail("bağlantı noktası tek değil: " + anchor[:60])
    return s.replace(anchor, block + anchor)


# v26 kaynak dosyası → [(eski, yeni, uygulandı işareti)]; aynı değişiklik HTML'deki bloğa da yapılır
SRC = {
 "v26-nav-numbers.js": [
  ('ai:7,plan:8};', 'ai:7,plan:8,creative:9};', 'plan:8,creative:9};'),
  ('["sidePlanBtn","plan"]]', '["sidePlanBtn","plan"],["sideCreativeBtn","creative"]]', '["sideCreativeBtn","creative"]]')],
 "v26-area-dash.js": [
  ('ai:"Yapay Zekâ",plan:"İçerik Planlama"};', 'ai:"Yapay Zekâ",plan:"İçerik Planlama",creative:"Kreatif Tasarım"};', 'plan:"İçerik Planlama",creative:"Kreatif Tasarım"};'),
  ('reklamlar, rakipler ve dışa aktarım."};', 'reklamlar, rakipler ve dışa aktarım.",\n creative:"Markanın kreatif çizgisi: kompozisyon ve güvenli alanlar, kreatif tipografi ve renk, grafik öğeler, fotoğraf, hareket ve ses kimliği, sosyal medya şablonları, dijital reklam, basılı uygulamalar, şablon sistemi ve marka kreatif kılavuzu."};', ' creative:"Markanın kreatif çizgisi')],
 "v26-todo.js": [
  ('["ai","Yapay Zekâ"],["plan","İçerik Planlama"]],', '["ai","Yapay Zekâ"],["plan","İçerik Planlama"],["creative","Kreatif Tasarım"]],', '["plan","İçerik Planlama"],["creative","Kreatif Tasarım"]],'),
  ('RC={restore_testing:', 'RC={kt_review:{"6m":"6m","12m":"1y",campaign:"camp"},restore_testing:', 'RC={kt_review:')],
 "v26-guide.js": [
  ('plan:["8","İçerik Planlama"]};', 'plan:["8","İçerik Planlama"],creative:["9","Kreatif Tasarım"]};', 'creative:["9","Kreatif Tasarım"]};'),
  ('decLeaf("plan-decide","İçerik Planlama kararları",cnt(s=>AREA(s)==="plan"&&s.id!=="mk_planfile"))]});',
   'decLeaf("plan-decide","İçerik Planlama kararları",cnt(s=>AREA(s)==="plan"&&s.id!=="mk_planfile"))]});\n /* 6b — Kreatif Tasarım (2026-12-03) */\n T.push({id:"s-creative",sh:"Kreatif Tasarım",t:"Kreatif Tasarım kurallarını belirleyin",mod:"creative",why:"Markanın Reels, gönderi, reklam, broşür gibi bütün kreatiflerindeki ortak çizgi. Ortak Bilgiler\'deki renk, font ve logoya ve Pazarlama\'daki kanal ve format seçimlerine dayanır; içerik üretimi başlamadan önce yapılır.",kids:[\n  decLeaf("creative-decide","Kreatif Tasarım kararları",cnt(inArea("creative")),"Üretilecek kreatif çıktılar, marka çizgisi, kompozisyon, tipografi ve renk, fotoğraf, video, şablonlar ve kontrol listesi. Son bölümden marka kreatif kılavuzunu (.md) indirin.")]});',
   'id:"s-creative"')],
 "v26-area-dash.js#2": [
  ('ses kimliği, sosyal medya şablonları, dijital reklam, basılı uygulamalar, şablon sistemi ve marka kreatif kılavuzu."};', 'ses kimliği, video üretimi, sosyal medya şablonları, dijital reklam, basılı uygulamalar, tasarım teslim standardı, şablon sistemi ve marka kreatif kılavuzu."};', 'video üretimi, sosyal medya şablonları')],
 "v26-area-dash.js#3": [
  ('tasarım teslim standardı, şablon sistemi ve marka kreatif kılavuzu."};', 'tasarım teslim standardı, brief ve görsel üretimi, şablon sistemi ve marka kreatif kılavuzu."};', 'brief ve görsel üretimi, şablon sistemi')],
 "v26-noagent.js": [
  ('const AR=["common","project","marketing","google","meta","ai","plan"];', 'const AR=["common","project","marketing","google","meta","ai","plan","creative"];', '"plan","creative"];')],
 "v26-phase-agents.js": [
  ('const DLX_AR={claude:["project","common","marketing"],prompts:["project","common","marketing","plan","google","meta","ai"],marketing:["marketing","plan"],',
   'const DLX_AR={claude:["project","common","marketing","creative"],prompts:["project","common","marketing","plan","google","meta","ai","creative"],marketing:["marketing","plan","creative"],',
   'claude:["project","common","marketing","creative"]'),
  ('if(k==="design")return DATA.sections.filter(s=>AREA(s)==="project"&&s.group==="Tasarım & Arayüz")', 'if(k==="design")return DATA.sections.filter(s=>(AREA(s)==="project"&&s.group==="Tasarım & Arayüz")||AREA(s)==="creative")', 's.group==="Tasarım & Arayüz")||AREA(s)==="creative")')],
 "v26-downloads.js": [
  ('["meta","Meta Servisleri"],["ai","Yapay Zekâ"],["plan","İçerik Planlama"]];\nconst ', '["meta","Meta Servisleri"],["ai","Yapay Zekâ"],["plan","İçerik Planlama"],["creative","Kreatif Tasarım"]];\nconst ', '["plan","İçerik Planlama"],["creative","Kreatif Tasarım"]];\nconst '),
  ('d:"Pazarlama, Google, Meta, Yapay Zekâ ve İçerik Planlama kararları, kuralları ve pazarlama promptu.",name:()=>exName("marketing"),gen:()=>J(exData("marketing")),ok:()=>has("exData"),...areaRow(["marketing","google","meta","ai","plan"],"Pazarlama"),copy:true},',
   'd:"Pazarlama, Google, Meta, Yapay Zekâ, İçerik Planlama ve Kreatif Tasarım kararları, kuralları ve pazarlama promptu.",name:()=>exName("marketing"),gen:()=>J(exData("marketing")),ok:()=>has("exData"),...areaRow(["marketing","google","meta","ai","plan","creative"],"Pazarlama"),copy:true},\n ktmd:{k:"ktmd",t:"Marka kreatif kılavuzu",ty:"MD",d:"Kreatif Tasarım kuralları; renk, font, logo, görsel dil ve teslim kararlarıyla birlikte tasarımcıya, ajansa ve içerik üreten Claude oturumuna verilecek tek kılavuz.",name:()=>ktFile(),gen:()=>ktSetupMd(),ok:()=>has("ktSetupMd"),...areaRow(["creative"],"Kreatif Tasarım"),copy:true},',
   'ktmd:{k:"ktmd"'),
  ('zip:"claude-design",fields:designFields,items:["dsjson","dscss"]}', 'zip:"claude-design",fields:designFields,items:["dsjson","dscss","ktmd"]}', 'items:["dsjson","dscss","ktmd"]}'),
  ('items:["start","master","md","mkprompt","auprompt","ggmd","mtmd","yzmd"]}', 'items:["start","master","md","mkprompt","auprompt","ggmd","mtmd","yzmd","ktmd"]}', '"yzmd","ktmd"]}'),
  ('areas:["marketing","plan"],items:["mkjson","mkprompt","mkplan","cvics"]}', 'areas:["marketing","plan","creative"],items:["mkjson","mkprompt","ktmd","mkplan","cvics"]}', 'items:["mkjson","mkprompt","ktmd",'),
  ('let ref=rail.querySelector(\'[data-mod="plan"]\')||', 'let ref=rail.querySelector(\'[data-mod="creative"]\')||rail.querySelector(\'[data-mod="plan"]\')||', '[data-mod="creative"]\')||rail'),
  ('function sidePlace(){let s=document.getElementById("sideDlBtn"),p=document.getElementById("sidePlanBtn");', 'function sidePlace(){let s=document.getElementById("sideDlBtn"),p=document.getElementById("sideCreativeBtn")||document.getElementById("sidePlanBtn");', 'getElementById("sideCreativeBtn")||document.getElementById("sidePlanBtn")')],
 "v26-mcp-rec.js": [
  ('["mk_flyer_source",["figma"],["figma"]],["mk_flyer_source",["canva"],["canva"]],', '["mk_flyer_source",["figma"],["figma"]],["mk_flyer_source",["canva"],["canva"]],\n ["kt_tool",["figma","mixed"],["figma"]],["kt_tool",["canva","mixed"],["canva"]],["kt_tool",["adobe"],["adobe-creativity"]],', '["kt_tool",["figma","mixed"]'),
  ('return a==="marketing"||a==="plan"}),"Pazarlama ve içerik işlerinde', 'return a==="marketing"||a==="plan"||a==="creative"}),"Pazarlama ve içerik işlerinde', 'a==="plan"||a==="creative"}),"Pazarlama'),
  ('marketing:a=>a==="marketing"||a==="plan",', 'marketing:a=>a==="marketing"||a==="plan"||a==="creative",', 'marketing:a=>a==="marketing"||a==="plan"||a==="creative",'),
  ('return ds?(AREA(s)==="project"&&s.group==="Tasarım & Arayüz"):ok(AREA(s))', 'return ds?((AREA(s)==="project"&&s.group==="Tasarım & Arayüz")||AREA(s)==="creative"):ok(AREA(s))', 's.group==="Tasarım & Arayüz")||AREA(s)==="creative"):ok')],
}


def main():
    if len(sys.argv) != 2:
        fail("kullanım: arayuz_ekle.py <html>")
    p = sys.argv[1]
    s = open(p, encoding="utf-8").read()
    for t in (CORE, JS, CSS):
        if "</script" in t.lower() or "<!--" in t:
            fail("kaynakta </script ya da <!-- var")
    if 'id="v26-content-plan"' not in s:
        fail("önce docs/v26/icerik_planlama_ekle.py çalıştırılmalı")

    # kaynak dosyalarını ve HTML'deki bloklarını birlikte güncelle
    for fn, reps in SRC.items():
        fn = fn.split("#")[0]
        src = open(V + fn, encoding="utf-8").read()
        for old, new, done in reps:
            src = once(src, old, new, done, fn)
            s = once(s, old, new, done, "html (" + fn + ")")
        open(V + fn, "w", encoding="utf-8").write(src)

    s = put(s, r"/\*V26-CREATIVE:BEGIN\*/.*?/\*V26-CREATIVE:END\*/\n", "/*V26-CREATIVE:BEGIN*/\n" + CORE + "\n/*V26-CREATIVE:END*/\n", "function mkRuleGroups(){")
    s = put(s, r'<style id="v26-creative">.*?</style>\n', '<style id="v26-creative">\n' + CSS + "\n</style>\n", '<style id="v26-mobile">')
    s = put(s, r'<script id="v26-creative">.*?</script>\n', '<script id="v26-creative">\n' + JS + "\n</script>\n", '<script id="v26-mobile">')

    s = once(s, 's.sub==="plan")?s.sub', 's.sub==="plan"||s.sub==="creative")?s.sub', 's.sub==="creative")?s.sub')
    s = once(s, 'plan:"",common:""}', 'plan:"",creative:"",common:""}', 'creative:"",common:""}')
    s = once(s, 'plan:"İçerik Planlama",common:"Ortak Bilgiler"}', 'plan:"İçerik Planlama",creative:"Kreatif Tasarım",common:"Ortak Bilgiler"}', 'creative:"Kreatif Tasarım",common:"Ortak Bilgiler"}')
    s = once(s, 'ca==="plan"?"İçerik Planlama":', 'ca==="plan"?"İçerik Planlama":ca==="creative"?"Kreatif Tasarım":', 'ca==="creative"?"Kreatif Tasarım":')
    s = once(s, 'AREA(s)==="plan"?" içerik planlama icerik plani takvim donem dışa aktarım plan dosyası":""',
             'AREA(s)==="plan"?" içerik planlama icerik plani takvim donem dışa aktarım plan dosyası":AREA(s)==="creative"?" kreatif tasarım marka çizgisi görsel kılavuz reels post broşür afiş şablon":""',
             'AREA(s)==="creative"?" kreatif')
    s = once(s, 'ip=ipRuleGroups(),rg=g=>', 'ip=ipRuleGroups(),kt=ktRuleGroups(),rg=g=>', 'kt=ktRuleGroups(),rg=g=>')
    s = once(s, """(ip.length?'<h2 class="areaHead">İçerik Planlama</h2>'+ip.map(rg).join(""):"")""",
             """(ip.length?'<h2 class="areaHead">İçerik Planlama</h2>'+ip.map(rg).join(""):"")+(kt.length?'<h2 class="areaHead">Kreatif Tasarım</h2>'+kt.map(rg).join(""):"")""",
             '<h2 class="areaHead">Kreatif Tasarım</h2>')
    s = once(s, '${ipPrompt(ip)}', '${ipPrompt(ip)}${ktPrompt(kt)}', '${ktPrompt(kt)}')
    s = once(s, 'G:IP});\n return out}',
             'G:IP});\n let KT=typeof ktRuleGroups==="function"?ktRuleGroups():[];if(KT.length)out.push({t:"Kreatif tasarım ve marka çizgisi",a:"Sitedeki kreatif görselleri (kampanya bannerları, blog kapakları, paylaşım görselleri, e-posta şablonları) ve kreatif şablonları marka çizgisine göre üretmek; kreatif kuralları tasarım token\'ları ve bileşenlerle çelişmeyecek biçimde uygulamak.",G:KT});\n return out}',
             't:"Kreatif tasarım ve marka çizgisi"')
    s = once(s, 'a==="ai"||a==="plan"?"marketing"', 'a==="ai"||a==="plan"||a==="creative"?"marketing"', 'a==="plan"||a==="creative"?"marketing"')
    s = once(s, '/^(mk|gg|mt|yz|ip)_/', '/^(mk|gg|mt|yz|ip|kt)_/', '/^(mk|gg|mt|yz|ip|kt)_/')
    s = once(s, 'areas:["marketing","google","meta","ai","plan"],', 'areas:["marketing","google","meta","ai","plan","creative"],', 'areas:["marketing","google","meta","ai","plan","creative"],')
    s = once(s, 've yapay zekâ görünürlüğü ayarları (ChatGPT ve diğer yapay zekâ platformları)', 've yapay zekâ görünürlüğü ayarları (ChatGPT ve diğer yapay zekâ platformları), kreatif tasarım kuralları (marka çizgisi)', 'kreatif tasarım kuralları (marka çizgisi)')
    s = once(s, 'mtPf(),...yzPf()};', 'mtPf(),...yzPf(),...ktPf()};', 'yzPf(),...ktPf()};')
    s = once(s, '...yzPf(),...dsPf()', '...yzPf(),...ktPf(),...dsPf()', 'ktPf(),...dsPf()')
    s = once(s, '+(s.id==="yz_report"?yzExportBox():"")', '+(s.id==="yz_report"?yzExportBox():"")+(s.id==="kt_report"?ktExportBox():"")', 'ktExportBox():""')

    s = once(s, 'ip=ap("plan"),', 'ip=ap("plan"),kt=ap("creative"),', 'kt=ap("creative"),')
    s = once(s, '"Planı aç","goArea(\'plan\')")}', '"Planı aç","goArea(\'plan\')")}${mod("Kreatif Tasarım",`${kt[0]} / ${kt[1]} karar verildi.`,"Kuralları aç","goArea(\'creative\')")}', '"Kuralları aç","goArea(\'creative\')")}')
    s = once(s, '["plan","İçerik Planlama"]];\nfunction dlStat', '["plan","İçerik Planlama"],["creative","Kreatif Tasarım"]];\nfunction dlStat', '["creative","Kreatif Tasarım"]];\nfunction dlStat')
    s = once(s, '["plan","İçerik Planlama","goArea(\'plan\')"],', '["plan","İçerik Planlama","goArea(\'plan\')"],["creative","Kreatif Tasarım","goArea(\'creative\')"],', '["creative","Kreatif Tasarım","goArea(\'creative\')"]')
    s = once(s, ' plan:"M7 3v3', ' creative:"' + ICON + '",\n plan:"M7 3v3', ' creative:"M4 20l4.5')
    s = once(s, 'Yapay zekâ görünürlüğü ve ayarları” fazında yer alır; <b>Kurulum Planı &amp; Talimat</b> bölümünden ayrı bir talimat (.md) olarak da alınır.</p></div>',
             'Yapay zekâ görünürlüğü ve ayarları” fazında yer alır; <b>Kurulum Planı &amp; Talimat</b> bölümünden ayrı bir talimat (.md) olarak da alınır.</p><p><b>Kreatif Tasarım</b> (modül şeridinde 9. menü) markanın bütün kreatif çıktılarındaki — Reels ve kısa video, sosyal medya gönderisi, carousel, story, reklam kreatifleri, banner, e-posta ve web görselleri, sunum, broşür, afiş, açık hava, kırtasiye, ambalaj — ortak görsel dili (marka çizgisi) karar olarak sunar: kompozisyon ve güvenli alanlar, kreatif tipografi ve renk kullanımı, grafik öğeler, fotoğraf yönetimi, hareket ve ses kimliği, sosyal medya şablonları, dijital reklam ve basılı uygulamalar, şablon sistemi ve kalite kontrol. Renk, font ve logo Ortak Bilgiler’den, logo kuralları ve ikon stili Kurumsal Kimlik’ten gelir; Tasarım Teslim Standardı (ölçü tablosu, logo ve CTA konumu, teslim formatları, dosya adlandırma) ve Video Üretimi bölümleri de bu menüdedir. Kararlar Proje Kuralları’nda <b>Kreatif Tasarım</b> başlığı altında, Claude promptunda ve pazarlama promptunda “KREATİF TASARIM KURALLARI” bölümünde ve talimat dosyasının “Kreatif tasarım ve marka çizgisi” fazında yer alır; <b>Kreatif Kılavuz &amp; Çıktılar</b> bölümünden marka kreatif kılavuzu (.md) olarak da alınır.</p></div>',
             '<p><b>Kreatif Tasarım</b> (modül şeridinde')

    # 2026-12-03: Tasarım Teslim Standardı ve Video Üretimi bu menüye taşındı (önceki kurulumlar için)
    s = once(s, 'Renk, font ve logo Ortak Bilgiler’den, logo kuralları ve ikon stili Kurumsal Kimlik’ten gelir. Kararlar',
             'Renk, font ve logo Ortak Bilgiler’den, logo kuralları ve ikon stili Kurumsal Kimlik’ten gelir; Tasarım Teslim Standardı (ölçü tablosu, logo ve CTA konumu, teslim formatları, dosya adlandırma) ve Video Üretimi bölümleri de bu menüdedir. Kararlar',
             'Tasarım Teslim Standardı (ölçü tablosu, logo ve CTA konumu')

    s = once(s, 've Video Üretimi bölümleri de bu menüdedir. Kararlar',
             've Video Üretimi bölümleri ile brief ve görsel üretimini düzenleyen Brief & Görsel Üretimi bölümü de bu menüdedir; Pazarlama, Kararlar ve Kreatif Tasarım’daki örtüşen kararlar (video reklam standardı, föy, blog kapağı, e-posta genişliği, tasarım araçları, F / Z deseni) birbirine “İlgili karar” bağlantısıyla bağlıdır ve çelişen seçimlerde iki kararda da uyarı çıkar. Kararlar',
             'Brief & Görsel Üretimi bölümü de bu menüdedir')

    open(p, "w", encoding="utf-8").write(s)
    print("tamam")


if __name__ == "__main__":
    main()
