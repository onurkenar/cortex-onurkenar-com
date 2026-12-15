#!/usr/bin/env python3
"""00. Proje menü alanı ve mikrofonla yazma — kod yamaları (2026-12-15; veri tarafı ozu_ekle.py).

Menü alanı "brief" (00. Proje, Ortak Bilgiler'in üstünde): AREA(s)="brief" (bölümün nav'ı), KIND(s)="project" — kurallar, prompt,
JSON parçaları ve talimat fazları proje kararı olarak kalır (KIND'e bakan kod değişmez). Bu betik:
- DATA satırının kuyruğu: açılış bölümü active = project_brief (bölüm yoksa project).
- Ana betik: LAST / AREA_LB'ye brief, sol menü şerit etiketi "Proje", Proje bağlantısı kaldırılınca Proje Özü, menü aramasında
  "Proje · " öneki, Ortak Bilgiler kartı (ocRefBox) ve "Bu bilgileri kullanan bölümler" (ocUsedBox) brief'i tanır, JSON'lardaki
  ortak kopya (exCommon) ve içe aktarma 00. Proje kararlarını da kapsar.
- v26 blokları: modül şeridi (MODS, ikon), Dashboard (Proje Özü kutusu; halka, sıradaki karar ve eksik zorunlu kararlar
  Proje Özü + Kararlar), indirme sayaçları (DL_AREAS, AREAS), menü numaraları (MT_NUM brief:"00"; tek bölümlü 00. Proje'de
  kararlar 00.1 … 00.10, bölüm satırı numarasız), çekmece numarası, alan dashboard'u (LB, DESC), Yapılacaklar / kılavuz
  (AREAS, MODN, "Projeyi tanımlayın" adımı; Kararlar adımı yalnız AREA project), Ajan seçilmemiş ve Gözden geçirme (AR).
- Yeni bloklar: <style id="v26-brief">, <style id="v26-mic"> (v26-mobile'dan önce); <script id="v26-brief">,
  <script id="v26-mic"> (v26-area-dash'ten önce). Kaynak docs/proje-ozu/v26-{brief,mic}.{js,css}; yeniden çalıştırılırsa blok
  içeriği kaynakla değiştirilir.
- yayin/public/_headers ve yayin/src/index.js: Permissions-Policy microphone=(self) (canlıda mikrofon için).
Ana betik yalnız HTML'de; v26 blokları HTML'de ve — eski metin kaynakta da varsa — docs/v26/*.js kaynağında yamanır.
Tekrar çalıştırılabilir: yeni metin zaten varsa madde atlanır.
Kullanım: python3 -I docs/proje-ozu/ozu_kod.py web-proje-gelistirme.html [--yalniz-html]
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
V26 = os.path.join(ROOT, "docs", "v26")
P = []  # (kaynak dosyalar, eski, yeni, HTML'deki beklenen sayı)


def add(src, old, new, n=1):
    P.append((src if isinstance(src, tuple) else ((src,) if src else ()), old, new, n))


# ---- ana betik (yalnız HTML) ----
add(None, 'LAST={project:"project",marketing:""', 'LAST={brief:"",project:"project",marketing:""')
add(None, 'AREA_LB={marketing:"Pazarlama",', 'AREA_LB={brief:"Proje",marketing:"Pazarlama",')
add(None, '<div class="areaBand"><b>${ca==="audit"?"SEO":', '<div class="areaBand"><b>${ca==="brief"?"Proje":ca==="audit"?"SEO":')
add(None, 'state={};save();active=openSection="project";', 'state={};save();active=openSection=SI.project_brief?"project_brief":"project";')
add(None, 'g.a==="dataplan"?"Yıllık Plan · ":""', 'g.a==="dataplan"?"Yıllık Plan · ":g.a==="brief"?"Proje · ":""')
add(None, 'AREA(s)==="dataplan"?"Yıllık Plan · ":""', 'AREA(s)==="dataplan"?"Yıllık Plan · ":AREA(s)==="brief"?"Proje · ":""')
add(None, 'if(!s||(AREA(s)!=="common"&&s.id!=="oc_rivals"))return "";', 'if(!s||(AREA(s)!=="common"&&AREA(s)!=="brief"&&s.id!=="oc_rivals"))return "";')
add(None, 'function exCommon(){let o={};F.forEach(f=>{if((AREA(SI[f.section])==="common"||f.id==="oc_competitors")&&isset(f))',
    'function exCommon(){let o={};F.forEach(f=>{if((AREA(SI[f.section])==="common"||AREA(SI[f.section])==="brief"||f.id==="oc_competitors")&&isset(f))')
add(None, 'let f=FI[k];if(f&&(AREA(SI[f.section])==="common"||k==="oc_competitors")&&empty(s[k]))s[k]=v',
    'let f=FI[k];if(f&&(AREA(SI[f.section])==="common"||AREA(SI[f.section])==="brief"||k==="oc_competitors")&&empty(s[k]))s[k]=v', 2)

# ---- v26.js (modül şeridi, Dashboard, indirme sayaçları) ----
add("v26.js", 'const MODS=[["overview","Dashboard","v26Overview()"],["common"', 'const MODS=[["overview","Dashboard","v26Overview()"],["brief","Proje","goArea(\'brief\')"],["common"')
add("v26.js", 'overview:"M4 13h6V4H4v9Zm10 7h6v-9h-6v9ZM4 20h6v-4H4v4ZM14 4v4h6V4h-6Z",',
    'overview:"M4 13h6V4H4v9Zm10 7h6v-9h-6v9ZM4 20h6v-4H4v4ZM14 4v4h6V4h-6Z",  brief:"M7 3h7l5 5v13H7V3ZM14 3v5h5M10 12h6M10 16h4",')
add("v26.js", 'const DL_AREAS=[["project","Proje Kararları"],', 'const DL_AREAS=[["brief","Proje Özü"],["project","Proje Kararları"],')
add("v26.js", 'let V=areaFields("project"),n=V.filter(isset).length,t=V.length,p=t?Math.round(n/t*100):0,name=String(state.project_name||"").trim(),nx=nextField("project")',
    'let V=areaFields("brief").concat(areaFields("project")),n=V.filter(isset).length,t=V.length,p=t?Math.round(n/t*100):0,name=String(state.project_name||"").trim(),nx=V.find(f=>!isset(f))||null')
add("v26.js", 'oc=ap("common"),', 'oc=ap("common"),bf=ap("brief"),')
add("v26.js", '<div class="ovBox"><b class="k">ORTAK BİLGİLER</b>',
    '<div class="ovBox"><b class="k">PROJE ÖZÜ</b><span>${bf[0]} / ${bf[1]} madde dolduruldu. Diğer menülerdeki kararlar bu maddelere göre verilir.</span><button type="button" class="lk" onclick="goArea(\'brief\')">Proje Özü\'ne git →</button></div>\n <div class="ovBox"><b class="k">ORTAK BİLGİLER</b>')

# ---- menü numaraları ----
NN = "v26-nav-numbers.js"
add(NN, 'const MT_NUM={common:1,', 'const MT_NUM={brief:"00",common:1,')
add(NN, 'const A=MT_NUM[a];if(!A)return;const three=gs.length>1;\n  gs.forEach((g,gi)=>{const gp=three?[A,gi+1]:[A];if(three)setNum(g.querySelector(".ngHead .ngT"),fmt(gp));\n   [...g.children].filter(x=>x.classList.contains("menuSection")).forEach((sec,si)=>{const sp=gp.concat(si+1);\n    setNum(sec.querySelector(".menuParent .menuTitle"),fmt(sp));if(sec.dataset.section)NUM.sec[sec.dataset.section]=fmt(sp);\n    sec.querySelectorAll(".submenu>.subItem").forEach((b,di)=>{const n=fmt(sp.concat(di+1));',
    'const A=MT_NUM[a];if(!A)return;const three=gs.length>1,\n   /* 2026-12-15: tek bölümlü 00. Proje — kararlar 00.1 … 00.10, bölüm satırı numarasız */ flat=a==="brief"&&gs.reduce((k,g)=>k+[...g.children].filter(x=>x.classList.contains("menuSection")).length,0)===1;\n  gs.forEach((g,gi)=>{const gp=three?[A,gi+1]:[A];if(three)setNum(g.querySelector(".ngHead .ngT"),fmt(gp));\n   [...g.children].filter(x=>x.classList.contains("menuSection")).forEach((sec,si)=>{const sp=flat?gp:gp.concat(si+1);\n    setNum(sec.querySelector(".menuParent .menuTitle"),flat?"":fmt(sp));if(sec.dataset.section)NUM.sec[sec.dataset.section]=fmt(sp);\n    sec.querySelectorAll(".submenu>.subItem").forEach((b,di)=>{const n=flat?A+"."+(di+1):fmt(sp.concat(di+1));')
add(NN, '[["sideCommonBtn","common"],["sideMkPlanBtn"', '[["sideBriefBtn","brief"],["sideCommonBtn","common"],["sideMkPlanBtn"')

# ---- alan dashboard'u ----
AD = "v26-area-dash.js"
add(AD, 'const LB={common:"Ortak Bilgiler",', 'const LB={brief:"Proje",common:"Ortak Bilgiler",')
add(AD, 'const DESC={\n common:"Marka, kurum',
    'const DESC={\n brief:"Projenin özü: ne yapmak istediğinizi kendi cümlelerinizle anlattığınız tanım, neden, problemler, hedefler ve başarı ölçütleri ile proje türü, ek modüller, sektör, iş modeli ve hizmet coğrafyası. Diğer menülerdeki kararların çoğu bu maddelere bakılarak verilir; metin kutularını mikrofonla konuşarak da doldurabilirsiniz.",\n common:"Marka, kurum')

# ---- indirmeler + Yapılacaklar (AREAS iki blokta) ----
add(("v26-downloads.js", "v26-todo.js"), 'const AREAS=[["common","Ortak Bilgiler"],["project","Kararlar"]',
    'const AREAS=[["brief","Proje"],["common","Ortak Bilgiler"],["project","Kararlar"]', 2)

# ---- kılavuz ----
GD = "v26-guide.js"
add(GD, 'const MODN={common:["1","Ortak Bilgiler"],', 'const MODN={brief:["00","Proje"],common:["1","Ortak Bilgiler"],')
add(GD, '\n /* 2 — Ortak Bilgiler */\n T.push({id:"s-common"',
    '\n /* 1b — Proje (2026-12-15) */\n T.push({id:"s-brief",sh:"Proje",t:"Projeyi tanımlayın",mod:"brief",why:"Ne yapmak istediğinizi kendi cümlelerinizle anlatın (tanım, neden, problemler, hedefler, başarı ölçütleri) ve proje türünü, ek modülleri, sektörü, iş modelini ve hizmet coğrafyasını seçin. Bu maddeler sonraki menülerde hangi kararların sorulacağını ve hangi seçeneklerin önerileceğini belirler; bu yüzden ilk doldurulan menüdür. Metin kutularını mikrofonla konuşarak da doldurabilirsiniz.",\n  kids:secsOf("brief").map(s=>{let c=cnt(x=>x.id===s.id);return c.a?decLeaf("brief-"+s.id,s.name,c,"Tanım, neden, problemler, hedefler, başarı ölçütleri, proje türü, ek modüller, sektör, iş modeli, hizmet coğrafyası."):null}).filter(Boolean)});\n /* 2 — Ortak Bilgiler */\n T.push({id:"s-common"')
add(GD, 'let c=cnt(s=>KIND(s)==="project"&&gs.includes(s.group));return c.a?decLeaf("proj-"+(i+1),t,c,i===0?"Proje tanımı, tür, modüller, teknoloji yığını, mimari, alan adı ve sunucu.":""):null',
    'let c=cnt(s=>KIND(s)==="project"&&AREA(s)==="project"&&gs.includes(s.group));return c.a?decLeaf("proj-"+(i+1),t,c,i===0?"Proje adı, ortamlar, sektör ayrıntıları, teknoloji yığını, mimari, alan adı ve sunucu.":""):null')
add(GD, 'why:"Sitenin teknik ve tasarım kararları. “Proje” bölümündeki tür ve modül seçimleri sonraki soruların hangilerinin sorulacağını belirlediği için önce o doldurulur.',
    'why:"Sitenin teknik ve tasarım kararları. Proje › Proje Özü\'ndeki tür ve modül seçimleri hangi soruların sorulacağını belirlediği için Kararlar ondan sonra verilir.')

# ---- Ajan seçilmemiş + Gözden geçirme ----
add(("v26-noagent.js", "v26-review.js"), 'const AR=["common","project",', 'const AR=["brief","common","project",', 2)

BLOCKS = [("style", "v26-brief", "v26-brief.css", '<style id="v26-mobile">'),
          ("style", "v26-mic", "v26-mic.css", '<style id="v26-mobile">'),
          ("script", "v26-brief", "v26-brief.js", '<script id="v26-area-dash">'),
          ("script", "v26-mic", "v26-mic.js", '<script id="v26-area-dash">')]
DATA_OLD = 'active="project",MOD_MIG=null;'
DATA_NEW = 'active=S.some(s=>s.id==="project_brief")?"project_brief":"project",MOD_MIG=null;'
HEADERS = [(os.path.join(ROOT, "yayin", "public", "_headers"), "microphone=()", "microphone=(self)"),
           (os.path.join(ROOT, "yayin", "src", "index.js"), "microphone=()", "microphone=(self)")]


def blocks(rest):
    n = 0
    for tag, bid, src, before in BLOCKS:
        body = open(os.path.join(HERE, src), encoding="utf-8").read().strip()
        assert "</script" not in body.lower() and "<!--" not in body and "</style" not in body.lower()
        new = f'<{tag} id="{bid}">\n{body}\n</{tag}>\n'
        m = re.search(r'<%s id="%s">.*?</%s>\n?' % (tag, re.escape(bid), tag), rest, re.S)
        if m:
            if m.group(0) != new:
                rest = rest[:m.start()] + new + rest[m.end():]
                n += 1
            continue
        assert rest.count(before) == 1, before
        rest = rest.replace(before, new + before)
        n += 1
    return rest, n


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    only_html = "--yalniz-html" in sys.argv  # test kopyası: docs/v26 kaynaklarına ve yayın başlıklarına yazma
    path = args[0] if args else os.path.join(ROOT, "web-proje-gelistirme.html")
    html = open(path, encoding="utf-8").read()
    i = html.index("const DATA=")
    j = html.index("\n", i)
    head, data, tail = html[:i], html[i:j], html[j:]
    # DATA satırının kuyruğu (JSON'dan sonra)
    if DATA_NEW not in data:
        assert data.count(DATA_OLD) == 1 and data.rindex(DATA_OLD) > len(data) - 400
        data = data[::-1].replace(DATA_OLD[::-1], DATA_NEW[::-1], 1)[::-1]
    srcs, done, skip, srcskip = {}, 0, 0, []
    for files, old, new, n in P:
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
        for sf in files:
            sp = os.path.join(V26, sf)
            t = srcs.get(sp) or open(sp, encoding="utf-8").read()
            if new in t:
                continue
            if t.count(old) != 1:  # kaynak HTML'in gerisinde (başka oturum yalnız HTML'i yamamış) — kaynak atlanır
                srcskip.append(f"{sf}: {old[:60]}")
                continue
            srcs[sp] = t.replace(old, new)
        done += 1
    both, nb = blocks(head + "\0DATA\0" + tail)
    head, tail = both.split("\0DATA\0")
    for sp, t in ([] if only_html else srcs.items()):
        open(sp, "w", encoding="utf-8").write(t)
    open(path, "w", encoding="utf-8").write(head + data + tail)
    hn = 0
    for hp, old, new in ([] if only_html else HEADERS):
        t = open(hp, encoding="utf-8").read()
        if new in t:
            continue
        assert t.count(old) == 1, hp
        open(hp, "w", encoding="utf-8").write(t.replace(old, new))
        hn += 1
    print(f"uygulandı: {done}, zaten uygulanmış: {skip}, blok: {nb}, kaynak dosya: {len(srcs)}, başlık dosyası: {hn}")
    for x in srcskip:
        print("  kaynakta yok (yalnız HTML):", x)


if __name__ == "__main__":
    main()
