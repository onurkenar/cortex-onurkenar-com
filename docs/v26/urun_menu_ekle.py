#!/usr/bin/env python3
"""2. Ürün ve Hizmetler ana menüsü (2026-12-30, kullanıcı isteği: "ayrı Ürün ve Hizmetler ana menüsünü uygula, numaralar
kayabilir fakat şu ana kadar yapılan işlerde bağlantılar kopmamalı").

Menü alanı "products" (Ortak Bilgiler'den sonra): pr_list "Ürün / Hizmet Listesi" (yeni bölüm, area common; yalnız
`oc_services` alanı buraya taşınır, kimliği ve değeri aynı) → mk_prod (Pazarlama'dan, nav) → ip_products (İçerik Planlama'dan,
nav; adı "Ürün ve Hizmet Kayıtları"). KIND değişmez: kurallar, Claude promptu, JSON parçaları ve kayıtlı seçimler aynı.
Sonraki ana menülerin numarası bir kayar (MT_NUM).

Bağlantılar: goToField artık bölümü alan kimliğinden bulur (eski ('oc_market','oc_services') çağrıları çalışır); menü alanını
anlam için kullanan yerler KIND'e alınır; eski menü yolunu söyleyen metinler güncellenir.

Geri alma: DATA.productMenuKit; --undo DATA'yı, HTML'i ve kaynak dosyaları birebir geri alır. Zincirde en sondadır (bütün DATA
katmanlarından ve blok yamalarından sonra); öncekilerden biri yeniden çalışacaksa ÖNCE bunu --undo edin.
Kullanım: python3 -I docs/v26/urun_menu_ekle.py <html> [--undo] [--no-src]   (--no-src: test kopyası, kaynaklara yazma)
"""
import copy, glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
KIT = "productMenuKit"
SID = "pr_list"


def die(m):
    sys.exit("HATA: " + m)


# ---------------------------------------------------------------- DATA
SECTION = {
    "id": SID, "code": "", "name": "Ürün / Hizmet Listesi", "en": "Product / Service List",
    "desc": ("Satılan ürün ve hizmetlerin adlarını ve sayfa adreslerini tek listede tutar; tanıtım kararları, ürün kayıtları, "
             "reklam, içerik planı ve raporlar bu adları kullanır"),
    "group": "Ortak Bilgiler", "area": "common", "icon": "≣", "nav": "products", "navGroup": "Ürün ve Hizmetler",
}
ATTRS = {
    "mk_prod": {"nav": "products", "navGroup": "Ürün ve Hizmetler", "navAfter": SID},
    "ip_products": {"nav": "products", "navGroup": "Ürün ve Hizmetler", "navAfter": "mk_prod",
                    "name": "Ürün ve Hizmet Kayıtları"},
}
MARKET_DESC = ("İşletmenin hangi dillerde hizmet verdiğini, hizmet bölgesinin ayrıntısını ve kitlenin cihaz kullanımını tek "
               "yerde tutar; proje, pazarlama ve SEO denetimi kararları bu bilgilere göre verilir. İş modeli ve hizmet "
               "coğrafyası Proje › Proje Özü'nde, ürün ve hizmet listesi Ürün ve Hizmetler menüsündedir")
MARKET_PURPOSE = ("Bu bölüm işletmenin temel pazar bilgilerini tutar: hangi dillerde hizmet veriyor, hizmet bölgesinin "
                  "ayrıntısı ne, kitlesi siteye hangi cihazdan geliyor. Bu bilgiler bir kez burada verilir ve bütün bölümler "
                  "aynı cevabı kullanır. Kime satıldığı (iş modeli) ve hizmet coğrafyası Proje › Proje Özü'nde seçilir; "
                  "satılan ürün ve hizmetler Ürün ve Hizmetler menüsünde listelenir.")
LIST_GUIDE_TEXT = {
    "purpose": ("Bu bölüm satılan ürün ve hizmetlerin tek listesidir: her kalemin adı ve sitedeki sayfa adresi burada "
                "girilir. Ürün ve hizmet kayıtları, reklam taslakları, içerik planı, yıllık plan, hedef sorgular ve "
                "raporlar bu adları kullanır; ad başka bir yerde yeniden yazılmaz."),
    "criteria": ["Listeyi satışa hazır ve sitede sayfası olacak kalemlerle sınırlayın.",
                 "Müşterinin kullandığı adı yazın; iç kod ve kısaltma kullanmayın.",
                 "Sayfa adresini biliyorsanız ekleyin; reklam, yapısal veri ve iç bağlantılar bu adresi kullanır."],
    "pitfalls": ["Ürün / hizmet adlarını sitede, reklamlarda ve içerik planında farklı yazmak.",
                 "Varyantları (renk, beden, süre) ayrı kalem olarak listelemek; liste ve kayıtlar gereksiz büyür."],
}
EXAMPLES = {  # Rapor belgesi bölümlerinin "Dayandığı yer" metni
    ("rp_marka_parts", "urun_ve_hizmetler"): ("İşletme & Pazar, Ürün & Hizmet Tanıtımı", "Ürün / Hizmet Listesi, Ürün & Hizmet Tanıtımı"),
    ("rp_urun_parts", "urun_ve_hizmet_portfoyu"): ("İşletme & Pazar, Ürün ve Hizmet Öncelikleri, Ürün ve Hizmetler",
                                                   "Ürün / Hizmet Listesi, Ürün ve Hizmet Öncelikleri, Ürün ve Hizmet Kayıtları"),
    ("rp_seo_parts", "hedef_sorgular_ve_hedefler"): ("Hedef Sorgular, İşletme & Pazar", "Hedef Sorgular, İşletme & Pazar, Ürün / Hizmet Listesi"),
    ("rp_rakip_parts", "urun_ozellik_ve_fiyat_karsilastirmasi"): ("İşletme & Pazar, Ürün ve Hizmet Öncelikleri", "Ürün / Hizmet Listesi, Ürün ve Hizmet Öncelikleri"),
    ("rp_yatirimci_parts", "cozum_ve_urun"): ("İşletme & Pazar, Ürün & Hizmet Tanıtımı", "Ürün / Hizmet Listesi, Ürün & Hizmet Tanıtımı"),
    ("rp_urunperf_parts", "urun_portfoy_tablosu"): ("İşletme & Pazar, Ürün ve Hizmetler ·", "Ürün / Hizmet Listesi, Ürün ve Hizmet Kayıtları ·"),
}

# ---------------------------------------------------------------- kod yamaları: (eski, yeni, HTML'deki sayı)
P = []


def add(old, new, n=1):
    P.append((old, new, n))


# ana betik
add('function goToField(sec,id){if(id==="project_name"){pnFocus();return}',
    'function goToField(sec,id){if(id==="project_name"){pnFocus();return}if(FI[id]&&FI[id].section!==sec)sec=FI[id].section;')
add('common:""},AREA_LB={', 'common:"",products:""},AREA_LB={')
add('common:"Ortak Bilgiler"},AU=', 'common:"Ortak Bilgiler",products:"Ürün ve Hizmetler"},AU=')
add('ca==="brief"?"Proje":ca==="audit"', 'ca==="products"?"Ürün ve Hizmetler":ca==="brief"?"Proje":ca==="audit"')
add('AREA(s)==="common"?"ortak bilgiler ortak veriler":',
    'AREA(s)==="products"?"ürün hizmet ürünler hizmetler katalog "+(KIND(s)==="common"?"ortak bilgiler":KIND(s)==="marketing"?"pazarlama":"içerik planlama"):AREA(s)==="common"?"ortak bilgiler ortak veriler":')
add('AREA(SI[f.section])==="common"', 'KIND(SI[f.section])==="common"', 3)  # ortak kopya + içe aktarma
add('if(!s||(AREA(s)!=="common"&&', 'if(!s||(KIND(s)!=="common"&&')
add("<h3>Ortak Bilgiler'den gelen veriler</h3><p>Bu bölüm aşağıdaki bilgileri Ortak Bilgiler menüsünden kullanır;",
    '<h3>${L.some(f=>AREA(SI[f.section])==="products")?"Ortak verilerden gelenler":"Ortak Bilgiler\'den gelen veriler"}</h3><p>Bu bölüm aşağıdaki bilgileri ${L.some(f=>AREA(SI[f.section])==="products")?"Ortak Bilgiler ile Ürün ve Hizmetler menülerinden":"Ortak Bilgiler menüsünden"} kullanır;')
add('<small>Ortak Bilgiler › ${E(SI[f.section].name)}</small>',
    '<small>${AREA(SI[f.section])==="products"?"Ürün ve Hizmetler":"Ortak Bilgiler"} › ${E(SI[f.section].name)}</small>')
# modül şeridi, Dashboard, indirme sayaçları
add('["common","Ortak Bilgiler","goArea(\'common\')"],',
    '["common","Ortak Bilgiler","goArea(\'common\')"],["products","Ürün ve Hizmetler","goArea(\'products\')"],')
add('common:"M12 3c', 'products:"M21 8l-9-5-9 5v8l9 5 9-5V8ZM3 8l9 5 9-5M12 13v8", common:"M12 3c')
add('["common","Ortak Bilgiler"],["marketing","Pazarlama Kararları"]',
    '["common","Ortak Bilgiler"],["products","Ürün ve Hizmetler"],["marketing","Pazarlama Kararları"]')
add('oc=ap("common"),bf=ap("brief"),', 'oc=ap("common"),bf=ap("brief"),prd=ap("products"),')
add('${mod("Pazarlama Kararları",',
    '${mod("Ürün ve Hizmetler",`${prd[0]} / ${prd[1]} karar verildi.`,"Ürünleri aç","goArea(\'products\')")}${mod("Pazarlama Kararları",')
# numaralar
add('const MT_NUM={brief:"00",common:1,project:2,marketing:3,audit:4,google:5,meta:6,ai:7,creative:8,rivals:9,sales:10,linkedin:11,dataplan:12,plan:13,report:14};',
    'const MT_NUM={brief:"00",common:1,products:2,project:3,marketing:4,audit:5,google:6,meta:7,ai:8,creative:9,rivals:10,sales:11,linkedin:12,dataplan:13,plan:14,report:15};')
add('["sideCommonBtn","common"],', '["sideCommonBtn","common"],["sideProductsBtn","products"],')
# alan dashboard'u
add('const LB={brief:"Proje",common:"Ortak Bilgiler",', 'const LB={brief:"Proje",common:"Ortak Bilgiler",products:"Ürün ve Hizmetler",')
add('const DESC={', 'const DESC={\n products:"Satılan ürün ve hizmetlerin listesi, tanıtım sayfası kararları ve her kalemin kaydı: sayfa metinleri, anahtar kelimeler, brief, sosyal medya metinleri ve tanıtım maili. Reklam, içerik planı ve raporlar bu bilgileri kullanır.",')
add('dönemi ve kayıtları: ürün ve hizmetler, blog,', 'dönemi ve kayıtları: blog,')
# indirmeler, Yapılacaklar, kılavuz
add('["common","Ortak Bilgiler"],["project","Kararlar"]',
    '["common","Ortak Bilgiler"],["products","Ürün ve Hizmetler"],["project","Kararlar"]', 2)
add('const MODN={brief:["00","Proje"],common:["1","Ortak Bilgiler"],',
    'const MODN={brief:["00","Proje"],common:["1","Ortak Bilgiler"],products:["2","Ürün ve Hizmetler"],')
add('\n /* 3 — Kararlar */',
    '\n /* 2b — Ürün ve Hizmetler (2026-12-30) */\n T.push({id:"s-products",sh:"Ürün ve Hizmetler",t:"Ürün ve hizmetlerinizi tanımlayın",mod:"products",why:"Satılan ürün ve hizmetlerin listesi, tanıtım sayfası kararları ve her kalemin kaydı. Reklam taslakları, içerik planı, yıllık plan ve raporlar bu adları ve metinleri kullanır.",\n  kids:secsOf("products").map(s=>{let c=cnt(x=>x.id===s.id);return c.a?decLeaf("products-"+s.id,s.name,c):null}).filter(Boolean)});\n /* 3 — Kararlar */')
add('S.filter(s=>KIND(s)==="marketing").forEach', 'S.filter(s=>KIND(s)==="marketing"&&AREA(s)!=="products").forEach')
add('cnt(s=>KIND(s)==="marketing"&&s.group===gn)', 'cnt(s=>KIND(s)==="marketing"&&AREA(s)!=="products"&&s.group===gn)')
# Ajan seçilmemiş + Gözden geçirme
add('const AR=["brief","common",', 'const AR=["brief","common","products",', 2)
# alan anlamı korunacak yerler (MCP önerisi, sözlük)
add('function areaOf(fid){let f=FI[fid],s=f&&SI[f.section];return s?AREA(s):""}',
    'function areaOf(fid){let f=FI[fid],s=f&&SI[f.section];return s?(AREA(s)==="products"?KIND(s):AREA(s)):""}')
add('return s?(typeof AREA==="function"?AREA(s):s.area||"project"):""}',
    'return s?(typeof AREA==="function"?(AREA(s)==="products"?KIND(s):AREA(s)):s.area||"project"):""}')
# İlgili kararlar kartı mk_prod'da kalsın
add('window.deckRelCard=s=>s&&AREA(s)==="marketing"&&GRP(s)==="Satış Dokümanları"&&',
    'window.deckRelCard=s=>s&&(AREA(s)==="marketing"&&GRP(s)==="Satış Dokümanları"||s.id==="mk_prod")&&')
add('function ipRuleGroups(){return areaS("plan").map(', 'function ipRuleGroups(){return S.filter(s=>KIND(s)==="plan").map(')  # kayıt bölümü başka menüde
add('if(ar==="common"){let u=', 'if(kindOf(s)==="common"){let u=')  # "Bu nedir?": ortak bilgiyi kullanan bölümler
add('if((by.meta||by.google||', 'if((by.products||by.meta||by.google||')  # Yapılacaklar: menü sırası
add('["google","meta","dataplan","sales","report","creative"].forEach(', '["products","google","meta","dataplan","sales","report","creative"].forEach(')
# liste bağlantıları ve Rapor slaytlarının kaynak bölümü
add("goToField('oc_market','oc_services')", "goToField('pr_list','oc_services')", 2)
add('Ortak Bilgiler › <button type="button" class="linkBtn" onclick="goToField(\'pr_list\'',
    'Ürün ve Hizmetler › <button type="button" class="linkBtn" onclick="goToField(\'pr_list\'')
add('["oc_market","oc_services",', '["pr_list","oc_services",')
SLIDES = [('["vp_prod_list","vp_prod_rules","ip_products"],["oc_market"]', '["vp_prod_list","vp_prod_rules","ip_products"],["pr_list"]'),
          ('["oc_keywords"],["oc_market"]', '["oc_keywords"],["oc_market","pr_list"]'),
          ('[],["oc_market","vp_products"]', '[],["pr_list","vp_products"]'),
          ('[],["oc_market","mk_prod"]', '[],["pr_list","mk_prod"]')]
for o, n in SLIDES:
    add(o, n)

# eski bölüm adı ve prompt başlığı
add('<p>Ürün ve Hizmetler, ', '<p>Ürün ve Hizmet Kayıtları, ')
add('### Ürün / hizmetler (Ortak Bilgiler › “Ad | sayfa adresi”)', '### Ürün / hizmetler (Ürün ve Hizmetler › “Ad | sayfa adresi”)')

# eski menü yolunu söyleyen metinler (kod ve DATA; her yeni metin yalnız bu betikten gelir)
PHRASES = [
    ("Ortak Bilgiler › Ürün / Hizmet Listesi", "Ürün ve Hizmetler › Ürün / Hizmet Listesi"),
    ("İçerik Planlama › Ürün ve Hizmetler", "Ürün ve Hizmetler › Ürün ve Hizmet Kayıtları"),
    ("Pazarlama › Ürün / Hizmet Tanıtımı", "Ürün ve Hizmetler › Ürün / Hizmet Tanıtımı"),
    ("Pazarlama › Ürün & Hizmet Tanıtımı", "Ürün ve Hizmetler › Ürün & Hizmet Tanıtımı"),
    ("Pazarlama › Tanıtım Sayfası Alanları", "Ürün ve Hizmetler › Tanıtım Sayfası Alanları"),
]
DATA_PHRASES = PHRASES + [
    ("Ortak Bilgiler'deki Ürün / Hizmet Listesi", "Ürün ve Hizmetler menüsündeki Ürün / Hizmet Listesi"),
    ("(Ortak Bilgiler › Ürün / Hizmetler)", "(Ürün ve Hizmetler menüsü)"),
    ("Liste Ortak Bilgiler'deki ürün listesinden", "Liste Ürün / Hizmet Listesi'nden"),
    ("Fiyat Pazarlama › Fiyat Gösterimi", "Fiyat Ürün ve Hizmetler › Fiyat Gösterimi"),
    ("Kalemi Ortak Bilgiler'de yeniden", "Kalemi Ürün / Hizmet Listesi'nde yeniden"),
    ("Ortak Bilgiler'deki listeyi satırlara", "Ürün ve Hizmetler menüsündeki listeyi satırlara"),
    ("İçerik Planlama'daki blog, paylaşım, mailing, ürün,", "İçerik Planlama'daki blog, paylaşım, mailing, Ürün ve Hizmetler'deki ürün,"),
    ("İçerik Planlama'daki kayıt sayıları", "İçerik Planlama ve Ürün ve Hizmetler'deki kayıt sayıları"),
]

BLOCKS = [("style", "v26-urun-menu", "v26-urun-menu.css", '<style id="v26-mobile">'),
          ("script", "v26-urun-menu", "v26-urun-menu.js", '<script id="v26-area-dash">')]


def check_tables():
    """Kod yamaları ile menü yolu metinleri birbirine karışmamalı (geri alma sayımları için)."""
    for old, new, _ in P:
        for po, pn in PHRASES:
            if po in old or pn in new:
                die("yama ile metin çakışıyor: " + old[:80])


def sources():
    L = glob.glob(os.path.join(ROOT, "docs", "v26", "v26*.js")) + glob.glob(os.path.join(ROOT, "docs", "proje-ozu", "v26-*.js"))
    L.append(os.path.join(ROOT, "docs", "rapor-sunum", "rapor-haritasi.min.json"))
    return sorted(p for p in L if os.path.basename(p) != "v26-urun-menu.js")


def walk(o, path=()):
    if isinstance(o, dict):
        for k, v in o.items():
            if not path and (k.endswith("Kit") or k == "departments"):
                continue
            yield from walk(v, path + (k,))
    elif isinstance(o, list):
        for n, v in enumerate(o):
            yield from walk(v, path + (n,))
    elif isinstance(o, str):
        yield path, o


def put(d, path, val):
    for k in path[:-1]:
        d = d[k]
    d[path[-1]] = val


def get(d, path):
    for k in path:
        d = d[k]
    return d


def renum(secs):
    for n, s in enumerate(secs):
        s["code"] = "%02d" % n


def apply_data(data):
    secs, fields, guides = data["sections"], data["fields"], data["sectionGuides"]
    SI = {s["id"]: s for s in secs}
    FI = {f["id"]: f for f in fields}
    if SID in SI or KIT in data:
        die("katman zaten uygulanmış")
    if not all(s["code"] == "%02d" % n for n, s in enumerate(secs)):
        die("bölüm kodları sıralı değil")
    if FI["oc_services"]["section"] != "oc_market":
        die("oc_services beklenen bölümde değil")
    if any(s.get("navAfter") in ("mk_prod", "ip_products") for s in secs):
        die("mk_prod / ip_products'a bağlı navAfter var")
    market = guides["oc_market"]
    if not (len(market["criteria"]) == 3 and market["criteria"][2].startswith("Ürün / hizmet listesini")
            and len(market["pitfalls"]) == 3 and market["pitfalls"][2].startswith("Ürün / hizmet adlarını")):
        die("İşletme & Pazar rehberinin yapısı değişmiş")
    kit = {"attrs": {}, "market": {"desc": SI["oc_market"]["desc"], "guide": copy.deepcopy(market)}}
    for sid, new in ATTRS.items():
        kit["attrs"][sid] = {k: SI[sid].get(k) for k in new}
        SI[sid].update(new)
    res = [r for r in guides["mk_prod"]["resources"] if "structured-data/product" in r["url"] or "answer/7576553" in r["url"]]
    if len(res) != 2:
        die("rehber kaynakları bulunamadı")
    secs.insert(secs.index(SI["oc_market"]) + 1, dict(SECTION))
    renum(secs)
    guides[SID] = dict(LIST_GUIDE_TEXT, resources=copy.deepcopy(res))
    FI["oc_services"]["section"] = SID
    SI["oc_market"]["desc"] = MARKET_DESC
    market["purpose"] = MARKET_PURPOSE
    del market["criteria"][2]
    del market["pitfalls"][2]
    want = {}
    for (fid, val), (old, new) in EXAMPLES.items():
        o = [x for x in FI[fid]["options"] if x.get("value") == val]
        if len(o) != 1 or old not in o[0].get("example", ""):
            die("örnek metni bulunamadı: %s %s" % (fid, val))
        want[id(o[0])] = (old, new)
    changes = []
    for path, s in list(walk(data)):
        if path[0] == "sectionGuides" and path[1] == SID:
            continue
        t = s
        for old, new in DATA_PHRASES:
            t = t.replace(old, new)
        if path[-1] == "example" and path[0] == "fields":
            holder = get(data, path[:-1])
            if id(holder) in want:
                old, new = want[id(holder)]
                t = t.replace(old, new)
        if t != s:
            changes.append([list(path), s, t])
    for path, _, new in changes:
        put(data, path, new)
    kit["text"] = changes
    return kit


def undo_data(data):
    if KIT not in data:
        die("katman uygulanmamış")
    kit = data.pop(KIT)
    for path, old, new in kit["text"]:
        if get(data, path) != new:
            die("metin sonradan değişmiş (%s); önce sonraki katmanı geri alın" % path)
        put(data, path, old)
    secs, fields, guides = data["sections"], data["fields"], data["sectionGuides"]
    SI = {s["id"]: s for s in secs}
    {f["id"]: f for f in fields}["oc_services"]["section"] = "oc_market"
    if [f for f in fields if f["section"] == SID]:
        die("pr_list'te başka alan var")
    secs.remove(SI[SID])
    renum(secs)
    guides.pop(SID)
    guides["oc_market"] = kit["market"]["guide"]
    SI["oc_market"]["desc"] = kit["market"]["desc"]
    for sid, old in kit["attrs"].items():
        for k, v in old.items():
            if v is None:
                SI[sid].pop(k, None)
            else:
                SI[sid][k] = v
    return kit


def main():
    check_tables()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    undo, nosrc = "--undo" in sys.argv, "--no-src" in sys.argv
    path = args[0] if args else os.path.join(ROOT, "web-proje-gelistirme.html")
    html = open(path, encoding="utf-8").read()
    i = html.index("const DATA=") + len("const DATA=")
    data, end = json.JSONDecoder().raw_decode(html, i)
    if json.dumps(data, ensure_ascii=False) != html[i:end]:
        die("DATA serileştirmesi birebir değil")
    head, tail = html[:i], html[end:]
    rest = head + "\0DATA\0" + tail
    srcs = {}

    def read(p):
        if p not in srcs:
            srcs[p] = open(p, encoding="utf-8").read()
        return srcs[p]

    changed = set()
    if not undo:
        for old, new, n in P:
            if rest.count(old) != n:
                die("HTML: %d ≠ %d: %s" % (rest.count(old), n, old[:90]))
            if new in rest:
                die("yeni metin zaten var: " + new[:90])
            rest = rest.replace(old, new)
        phr = []
        for old, new in PHRASES:
            if new in rest:
                die("yeni metin zaten var: " + new)
            phr.append(rest.count(old))
            rest = rest.replace(old, new)
        for tag, bid, src, before in BLOCKS:
            body = open(os.path.join(HERE, src), encoding="utf-8").read().strip()
            if re.search(r"</script|</style|<!--", body, re.I) or rest.count('<%s id="%s">' % (tag, bid)) or rest.count(before) != 1:
                die("blok eklenemiyor: " + bid)
            rest = rest.replace(before, '<%s id="%s">\n%s\n</%s>\n%s' % (tag, bid, body, tag, before))
        kit = apply_data(data)
        kit["phr"] = phr
        kit["src"] = []
        if not nosrc:
            for p in sources():
                for old, new, _ in P + [(o, n, 0) for o, n in PHRASES]:
                    t = read(p)
                    c = t.count(old)
                    if c and new not in t:
                        srcs[p] = t.replace(old, new)
                        changed.add(p)
                        kit["src"].append([os.path.relpath(p, ROOT), old, new, c])
        data[KIT] = kit
    else:
        kit = undo_data(data)
        for tag, bid, _, _ in BLOCKS:
            rest, c = re.subn(r'<%s id="%s">\n.*?\n</%s>\n' % (tag, bid, tag), "", rest, flags=re.S)
            if c != 1:
                die("blok bulunamadı: " + bid)
        for (old, new), n in reversed(list(zip(PHRASES, kit["phr"]))):
            if rest.count(new) != n:
                die("HTML metni sonradan değişmiş: " + new)
            rest = rest.replace(new, old)
        for old, new, n in reversed(P):
            if rest.count(new) != n:
                die("HTML: %d ≠ %d (geri alma): %s" % (rest.count(new), n, new[:90]))
            rest = rest.replace(new, old)
        if not nosrc:
            for rel, old, new, c in reversed(kit["src"]):
                p = os.path.join(ROOT, rel)
                t = read(p)
                if t.count(new) != c:
                    die("kaynak sonradan değişmiş: %s: %s" % (rel, new[:60]))
                srcs[p] = t.replace(new, old)
                changed.add(p)
    head, tail = rest.split("\0DATA\0")
    new = json.dumps(data, ensure_ascii=False)
    if "</script" in new or "<!--" in new:
        die("DATA'da yasak dizi")
    for p in sorted(changed):
        open(p, "w", encoding="utf-8").write(srcs[p])
    open(path, "w", encoding="utf-8").write(head + new + tail)
    print("%s: %d kod yaması, %d DATA metni, %d kaynak dosya" % (
        "geri alındı" if undo else "uygulandı", len(P), len(kit["text"]), len(changed)))


if __name__ == "__main__":
    main()
