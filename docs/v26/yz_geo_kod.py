#!/usr/bin/env python3
"""7. Yapay Zekâ — GEO / AIO taşıması ve yapay zekâ çakışmaları (2026-12-15), KOD tarafı. Veri: docs/v26/yz_geo_ekle.py.
Kaynak dosyalara ve HTML'e aynı birebir değişiklikleri uygular (her eski metin tam 1 kez); <script id="v26-yz-geo">
(docs/v26/v26-yz-geo.js) v26-area-dash betiğinden önce eklenir / yenilenir. --undo hepsini geri alır.
 - v26-ai.js: yzRuleGroups KIND'e göre (taşınan geo bölümü Yapay Zekâ kurallarına girmez; ggRuleGroups / mtRuleGroups gibi);
   robots_policy AiSearchAllow uyarısı → "tarayıcılar seçildi ama arama botu seçilmedi".
 - v26-p1.js: robots.txt ↔ Yapay Zekâ bot çelişki / uyumsuzluk uyarıları kalkar (tek kaynak Yapay Zekâ); llms.txt uyarısında yol.
 - v26-ai-related.js: geo_aio / llms_txt / llms_content karttan çıkar (menünün içinde), robots.txt grubu kalır; geo bölümünde kart.
 - v26-seo-related.js: SEO kartına "Yapay Zekâ › AI Arama (GEO / AIO)" grubu (Teknik SEO, İçerik & Semantik SEO, denetimin AI
   bölümü ve dashboard); SEC_REL'den geo (artık SEO menüsünde değil); Microsoft grubunun gerekçesi (Faz 3).
 - v26-overlap.js (Faz 3, Bing / IndexNow): OV_REL'e seo_bing ↔ yz_microsoft bağlantısı (iki kararda "İlgili karar" kutusu).
Kullanım: python3 -I docs/v26/yz_geo_kod.py web-proje-gelistirme.html [--undo] [--html-only]"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
HTML_ONLY = "--html-only" in sys.argv
path = args[0] if args else "web-proje-gelistirme.html"

R = []  # (kaynak dosya, eski, yeni)
def add(f, old, new): R.append((f, old, new))

# --- v26-ai.js
add("v26-ai.js", 'function yzRuleGroups(){return areaS("ai").map(', 'function yzRuleGroups(){return S.filter(s=>KIND(s)==="ai").map(')
add("v26-ai.js",
 ' if(sv.includes("crawlers")&&yzOn("robots_policy")&&!state.robots_policy.includes("AiSearchAllow"))I.push(`Yapay zekâ tarayıcıları seçildi ama ${auLink("robots_policy","Proje › robots.txt Standardı")} yapay zekâ arama botlarına izin vermiyor; iki karar birbiriyle uyumlu olmalı.`);',
 ' if(sv.includes("crawlers")&&FI.yz_bots_search&&shown(FI.yz_bots_search)&&!isset(FI.yz_bots_search))I.push(`Yapay zekâ tarayıcıları seçildi ama ${auLink("yz_bots_search","Yapay Zekâ › Arama / Yanıt Botlarına İzin")}’de bot seçilmedi; robots.txt’deki yapay zekâ satırları bu karardan yazılır.`);')

# --- v26-p1.js (robots.txt bloğu)
add("v26-p1.js",
 '"noindex, follow" / "yalnız canonical" ya da Dizine Kapatılacak Sayfa Türleri\'nde filtre sayfaları; eğitim botlarını engelle × 7. Yapay\n   Zekâ › Model Eğitimi Botları "İzin ver". Uyumsuzluk: Yapay Zekâ\'da eğitim botları engelli ya da arama botlarına izin verilmiş ama\n   robots.txt\'de karşılığı yok. Kural:',
 '"noindex, follow" / "yalnız canonical" ya da Dizine Kapatılacak Sayfa Türleri\'nde filtre sayfaları. Yapay zekâ botu uyarıları\n   2026-12-15\'te kalktı: bot izinlerinin tek kaynağı Yapay Zekâ › Yapay Zekâ Tarayıcıları (v26-yz-geo.js). Kural:')
add("v26-p1.js",
 ' if(has(ID,"AiTrainBlock")&&on("yz_bots_train")&&state.yz_bots_train==="allow")\n  W.push({id:ID,flag:"yz_bots_train",k:C,t:"Yapay zekâ botu kararı çelişiyor",m:"robots.txt model eğitimi botlarını engelliyor, 7. Yapay Zekâ › Model Eğitimi Botları “İzin ver”."});\n if(!has(ID,"AiTrainBlock")&&on("yz_bots_train")&&state.yz_bots_train==="block")\n  W.push({id:ID,flag:"yz_bots_train",k:U,t:"Eğitim botu engeli eksik",m:"7. Yapay Zekâ › Model Eğitimi Botları “Engelle” ama robots.txt Standardı\'nda “Yapay zekâ eğitim tarayıcılarını engelle” seçilmemiş."});\n if(!has(ID,"AiSearchAllow")&&on("yz_bots_search"))\n  W.push({id:ID,flag:"yz_bots_search",k:U,t:"Arama botu izni eksik",m:"7. Yapay Zekâ › Arama / Yanıt Botlarına İzin kararında botlar seçili ama robots.txt Standardı\'nda “Yapay zekâ arama tarayıcılarına izin ver” seçilmemiş."});\n',
 ' /* robots.txt ↔ Yapay Zekâ bot uyarıları 2026-12-15\'te kalktı: bot izinlerinin tek kaynağı Yapay Zekâ › Yapay Zekâ Tarayıcıları (v26-yz-geo.js). */\n')
add("v26-p1.js", 'seçili ama Kararlar › AI Arama (GEO / AIO) › llms.txt “Kullanma”', 'seçili ama Yapay Zekâ › AI Arama (GEO / AIO) › llms.txt “Kullanma”')

# --- v26-todo.js: Yapılacaklar seçenek koşullu alanda (_oc) listede olmayan değerleri yazmaz (isset / ruleBase ile aynı)
add("v26-todo.js", 'if(f.type==="multiselect")return v.map(x=>clean(lab(f,x))).join(", ");',
 'if(f.type==="multiselect")return (f._oc?v.filter(x=>opts(f).some(o=>o.value===x)):v).map(x=>clean(lab(f,x))).join(", ");')
add("v26-todo.js", ',v=state[f.id];\n  if(f.type==="multiselect"&&Array.isArray(v)&&v.length>1)it.subs=',
 ',v=state[f.id];if(f._oc&&Array.isArray(v))v=v.filter(x=>opts(f).some(o=>o.value===x));\n  if(f.type==="multiselect"&&Array.isArray(v)&&v.length>1)it.subs=')

# --- v26-ai-related.js
add("v26-ai-related.js",
 ' {k:"geo",t:"SEO › AI Arama (GEO / AIO), llms.txt ve robots.txt",why:"Yapay zekâ aramalarında alıntılanma standardı, llms.txt dosyası ve yapay zekâ arama / eğitim tarayıcılarına robots.txt izni; sitenin teknik SEO kararı olduğu için SEO menüsünde. Tarayıcı kararları bunlarla çelişmemeli.",ids:()=>["geo_aio","llms_txt","llms_content","robots_policy"]},',
 ' {k:"robots",t:"SEO › Teknik SEO › robots.txt Standardı",why:"robots.txt dosyasının genel kuralları (özel alanlar, parametreler, site haritası, test ortamı); sitenin teknik SEO kararı olduğu için SEO menüsünde. Yapay zekâ botlarına ilişkin satırlar bu menüdeki Yapay Zekâ Tarayıcıları & İçerik İzinleri kararından alınır.",ids:()=>["robots_policy"]},')
add("v26-ai-related.js",
 'const SEC_REL={yz_scope:["geo","tech","modules"],yz_chatgpt:["geo","audit"],yz_ads:["creative","plan"],yz_shop:["modules","geo"],yz_platforms:["geo","audit"],yz_crawlers:["geo","audit"],yz_assistant:["modules","tech","design"],yz_monitor:["audit","content","plan"],yz_report:["geo","tech","modules","design","creative"]};',
 'const SEC_REL={yz_scope:["robots","tech","modules"],yz_chatgpt:["audit"],yz_ads:["creative","plan"],yz_shop:["modules"],yz_platforms:["audit"],geo:["robots","seotext","audit"],yz_crawlers:["robots","audit"],yz_assistant:["modules","tech","design"],yz_monitor:["audit","content","plan"],yz_report:["robots","tech","modules","design","creative"]};')

# --- v26-seo-related.js
add("v26-seo-related.js",
 ' {k:"aibots",t:"Yapay Zekâ › Yapay Zekâ Tarayıcıları & İçerik İzinleri",',
 ' {k:"geoai",t:"Yapay Zekâ › AI Arama (GEO / AIO)",why:"GEO / AIO standardı, llms.txt ve llms.txt içeriği; yapay zekâ görünürlüğünün diğer kararlarıyla birlikte olsun diye 2026-12-15\'ten beri Yapay Zekâ menüsünde. robots.txt Standardı SEO\'da kalır.",ids:()=>secIds("geo")},\n {k:"aibots",t:"Yapay Zekâ › Yapay Zekâ Tarayıcıları & İçerik İzinleri",')
add("v26-seo-related.js", 'seo_content:["blog"],geo:["aibots"],', 'seo_content:["blog","geoai"],au_geo:["geoai","aibots"],')
add("v26-seo-related.js", 'const SEC_REL={seo:["hreflang","gsc","cms","domain","perf"],', 'const SEC_REL={seo:["hreflang","gsc","cms","domain","perf","geoai","aibots"],')

# --- Faz 3: Bing / IndexNow tekrarı
add("v26-seo-related.js",
 'Bing Webmaster doğrulaması, site haritası ve IndexNow SEO › Arama Motorları › Bing (Microsoft) bölümünde kurulur — aynı işi iki yerde seçmeyin.",ids:()=>["yz_microsoft"]}',
 'Bing Webmaster doğrulaması, site haritası ve IndexNow\'un tek kaynağı SEO › Arama Motorları › Bing (Microsoft) bölümüdür; Yapay Zekâ\'da yalnız AI Performance raporu izlenir.",ids:()=>["yz_microsoft"]}')
add("v26-overlap.js",
 ' ["mk_listen_sources","mk_measure_scope","Basın yansımaları"],',
 ' ["seo_bing","yz_microsoft","Bing (Webmaster kurulumu ve IndexNow SEO\'da; AI Performance raporu, Bing Places ve Microsoft Merchant Center Yapay Zekâ\'da)"],\n ["mk_listen_sources","mk_measure_scope","Basın yansımaları"],')

def blk():
    js = open(os.path.join(HERE, "v26-yz-geo.js"), encoding="utf-8").read().strip()
    assert "</script" not in js.lower() and "<!--" not in js
    return f'<script id="v26-yz-geo">\n{js}\n</script>\n'

def sub(text, old, new, where):
    a, b = (new, old) if UNDO else (old, new)
    if text.count(b) == 1 and text.count(a) == b.count(a):
        return text  # zaten uygulanmış / geri alınmış (yeni metin eskisini içerebilir)
    assert text.count(a) == 1, (where, a[:80], text.count(a))
    return text.replace(a, b)

def sub2(text, old, new, where):
    # silme (new == "") geri alınırken eski metin, işaretçi olarak bir sonraki satırın önüne konur
    if new != "":
        return sub(text, old, new, where)
    nxt = ' return W});\nconst _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);'
    if UNDO:
        if text.count(old + nxt) == 1:
            return text
        assert text.count(old) == 0 and text.count(nxt) == 1, where
        return text.replace(nxt, old + nxt)
    if text.count(old) == 0 and text.count(nxt) == 1:
        return text
    assert text.count(old) == 1 and text.count(old + nxt) == 1, where
    return text.replace(old, "")

# kaynaklar
if not HTML_ONLY:
    for fn in sorted({f for f, _, _ in R}):
        p = os.path.join(HERE, fn)
        t = open(p, encoding="utf-8").read()
        for f, o, n in R:
            if f == fn:
                t = sub(t, o, n, fn)
        open(p, "w", encoding="utf-8").write(t)

# HTML (DATA satırının dışı)
h = open(path, encoding="utf-8").read()
i = h.index("const DATA=")
j = h.index("\n", i)
head, data, tail = h[:i], h[i:j], h[j:]
rest = head + "\x00DATA\x00" + tail
for f, o, n in R:
    rest = sub(rest, o, n, "html:" + f)
pat = re.compile(r'<script id="v26-yz-geo">.*?</script>\n', re.S)
anchor = '<script id="v26-area-dash">'
found = pat.findall(rest)
assert len(found) <= 1
if UNDO:
    rest = pat.sub("", rest)
elif found:
    rest = pat.sub(lambda m: blk(), rest)
else:
    assert rest.count(anchor) == 1
    rest = rest.replace(anchor, blk() + anchor)
head, tail = rest.split("\x00DATA\x00")
open(path, "w", encoding="utf-8").write(head + data + tail)
print("kod geri alındı" if UNDO else "kod uygulandı")
