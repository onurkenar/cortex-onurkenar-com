#!/usr/bin/env python3
"""Kreatif Tasarım menüsü — tasarım bölümleri taşındı, gruplar (2026-12-23, Genel Soru Cevap oturumundan; kullanıcı isteği:
"Kararlar'daki tasarım bölümlerini Kreatif Tasarım menüsüne taşıyın; kurumsal kimlik, görsel ve kreatif tasarım maddeleri
tek menüde olsun").

Yalnız GÖRÜNÜM (meta_menu_ekle.py / kararlar_menu_ekle.py'nin eşi). Kural, prompt ve JSON sırası, alan kimlikleri, kayıtlı
seçimler, bölüm kodları ve veri `group`'u değişmez: Kararlar'dan taşınan bölümler KIND "project" olarak kalır (Proje Kuralları,
ana Claude promptu, talimat fazları "Tasarım ve arayüz", Proje Kararları JSON'u).

A) Veri: `nav: "creative"` (menü alanı, AREA()) Kararlar'ın Tasarım & Arayüz bölümlerine; `navGroup` Kreatif'in 19 bölümüne.
   DATA'da tasarım bölümleri Kreatif bölümlerinden önce geldiği için `navAfter` gerekmez: menü sırası aşağıdaki gibidir.
     Kurumsal Kimlik      : brand
     Web Sitesi Tasarımı  : design_style, design_params, design_approach, accessibility
     Kreatif Temeller     : kt_scope, kt_layout, kt_typecolor, kt_graphic, kt_photo, kt_motion, mk_video
     Kanal Uygulamaları   : kt_social, kt_digital, kt_print
     Üretim ve Onay       : mk_production, mk_creative, kt_gov, kt_report
   Site İçerik Standartları (public, Kararlar › İçerik & Yönetim) taşınmaz.
B) Metin: "Kararlar › Kurumsal Kimlik" yolları (TEXTS; kaynak docs/kreatif-tasarim/kaynak.py da düzeltildi — kt_ekle.py
   yeniden çalışırsa metin zaten yenidir, katman o metni atlar).
C) Kod (CODE, HTML + docs/v26 kaynakları):
   - Kreatif kuralları ve kılavuz promptu (ktRuleGroups) yalnız Kreatif bölümlerini (KIND "creative") alır — taşınan bölümler
     Proje Kuralları'nda kalır, iki kez yazılmaz.
   - Adım Adım Kılavuz: tasarım kararları "Kararlar'ı verin › Tasarım ve arayüz"da kalır (site kurma sırası), bağlantılar
     Kreatif menüsüne gider; "Kreatif Tasarım kararları" yalnız Kreatif bölümlerini sayar.
   - Yapılacaklar: Kreatif menüsü grupları (GRP) ve menü sırası (NAVS).
   - Menü panolarında "Sıradaki karar" menü sırasıyla seçilir (önceden DATA'daki alan sırası: Kreatif'te Kurumsal Kimlik
     yerine Erişilebilirlik çıkıyordu). Kararlar ve Kreatif Tasarım panolarının tanıtım cümlesi; Yapay Zekâ › İlgili kararlar kartındaki yol; Dokümantasyon'daki
     grup örneği.

Sıra: menu_ad_ekle.py'den sonra, ust_tarih_ekle.py'den önce; geri alırken ust_tarih'ten hemen sonra (menu_ad'dan önce).
Her çalıştırmada önce kendini geri alır (tekrar çalıştırılabilir). Kayıt `DATA.kreatifMenuKit`.
Kullanım:  python3 -I docs/v26/kreatif_menu_ekle.py <html> [--undo] [--no-src]
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = "kreatifMenuKit"
AREA = "creative"
GROUPS = [
    ("Kurumsal Kimlik", ["brand"]),
    ("Web Sitesi Tasarımı", ["design_style", "design_params", "design_approach", "accessibility"]),
    ("Kreatif Temeller", ["kt_scope", "kt_layout", "kt_typecolor", "kt_graphic", "kt_photo", "kt_motion", "mk_video"]),
    ("Kanal Uygulamaları", ["kt_social", "kt_digital", "kt_print"]),
    ("Üretim ve Onay", ["mk_production", "mk_creative", "kt_gov", "kt_report"]),
]
MOVED = ["brand", "design_style", "design_params", "design_approach", "accessibility"]
OLD_GROUP = "Tasarım & Arayüz"

_T = "Kurumsal Kimlik › Tipografi Kuralları"
TEXTS = [  # (alan, seçenek value ya da None = alan açıklaması, eski parça, yeni parça)
    ("kt_type_rules", None, "(Kararlar › " + _T + ")", "(Kreatif Tasarım › " + _T + ")"),
    ("kt_type_rules", "weights", "(Kararlar › " + _T + ")", "(Kreatif Tasarım › " + _T + ")"),
]

# (kaynak dosya ya da None = yalnız HTML, eski metin, yeni metin)
CODE = [
    ("v26-creative-core.js",
     'function ktRuleGroups(){return areaS("creative").map(',
     'function ktRuleGroups(){return /* 2026-12-23: menüye taşınan tasarım bölümleri Proje Kuralları\'nda */areaS("creative").filter(s=>KIND(s)==="creative").map('),
    ("v26-guide.js",
     'cnt(s=>KIND(s)==="project"&&AREA(s)==="project"&&gs.includes(s.group))',
     'cnt(s=>KIND(s)==="project"&&(AREA(s)==="project"||AREA(s)==="creative")&&gs.includes(s.group))'),
    ("v26-guide.js",
     'return c.a?decLeaf("proj-"+(i+1),t,c,i===0?',
     'return c.a?decLeaf("proj-"+(i+1),t,c,gs.includes("Tasarım & Arayüz")?"Kurumsal kimlik, sayfa tasarım stili, tasarım parametreleri, tema ve hareket, erişilebilirlik. Bu bölümler Kreatif Tasarım menüsündedir (Kurumsal Kimlik, Web Sitesi Tasarımı).":i===0?'),
    ("v26-guide.js",
     'cnt(inArea("creative"))',
     'cnt(s=>KIND(s)==="creative")'),
    ("v26-todo.js",
     'a==="dataplan"||a==="sales"||a==="report")?GRP(s):""',
     'a==="dataplan"||a==="sales"||a==="report"||a==="creative")?GRP(s):""'),
    ("v26-todo.js",
     'if((by.meta||by.google||by.dataplan||by.sales||by.report)&&',
     'if((by.meta||by.google||by.dataplan||by.sales||by.report||by.creative)&&'),
    ("v26-todo.js",
     '["google","meta","dataplan","sales","report"].forEach',
     '["google","meta","dataplan","sales","report","creative"].forEach'),
    ("v26-ai-related.js",
     't:"Kararlar › Tasarım stili"',
     't:"Kreatif Tasarım › Tasarım stili"'),
    ("v26-ai-related.js",
     "tasarım kararı olduğu için Kararlar › Tasarım & Arayüz'de.",
     "tasarım kararı olduğu için Kreatif Tasarım › Web Sitesi Tasarımı'nda."),
    ("v26-area-dash.js",
     'project:"Sitenin yapılandırma kararları: başlangıç, tasarım ve arayüz, içerik ve yönetim,',
     'project:"Sitenin yapılandırma kararları: başlangıç, içerik ve yönetim,'),
    ("v26-area-dash.js",
     'p=pc(n,t),nx=V.find(f=>!isset(f)),',
     'p=pc(n,t),nx=/* 2026-12-23: sıradaki karar menü sırasıyla (NAVS) */(()=>{let ix={};(typeof NAVS==="function"?NAVS():S).forEach((s,i)=>ix[s.id]=i);return V.filter(f=>!isset(f)).sort((x,y)=>(ix[x.section]??0)-(ix[y.section]??0))[0]})(),'),
    ("v26-area-dash.js",
     'creative:"Markanın kreatif çizgisi: kompozisyon',
     'creative:"Kurumsal kimlik, web sitesi tasarımı ve erişilebilirlik; markanın kreatif çizgisi: kompozisyon'),
    (None,
     "Sol menüde bölümler konularına göre (Tasarım &amp; Arayüz, SEO, Teknik Mimari, Sunucu…)",
     "Sol menüde bölümler konularına göre (İçerik &amp; Yönetim, SEO, Teknik Mimari, Sunucu…)"),
]
SRC = ["v26-creative-core.js", "v26-guide.js", "v26-todo.js", "v26-ai-related.js", "v26-area-dash.js"]


def die(m):
    sys.exit("HATA: " + m)


def one(t, s, what):
    n = t.count(s)
    if n != 1:
        die("%s: %d kez bulundu (1 bekleniyordu)" % (what, n))


def load(t):
    a = t.index("<script>const DATA=") + len("<script>const DATA=")
    d, b = json.JSONDecoder().raw_decode(t, a)
    if json.dumps(d, ensure_ascii=False) != t[a:b]:
        die("DATA serileştirmesi birebir değil")
    return d, a, b


def code(t, undo, what, only=None):
    for src, old, new in CODE:
        if only is not None and src != only:
            continue
        a, b = (new, old) if undo else (old, new)
        if t.count(b) == 1 and t.count(a) == 0:
            continue
        one(t, a, "%s: %s" % (what, a[:60]))
        t = t.replace(a, b)
    return t


def holder(F, fid, val):
    f = F[fid]
    if val is None:
        return f
    o = [o for o in f.get("options") or [] if o.get("value") == val]
    if len(o) != 1:
        die("seçenek yok: %s/%s" % (fid, val))
    return o[0]


def data_undo(d):
    kit = d.get(KIT)
    if not kit:
        return False
    SI = {s["id"]: s for s in d["sections"]}
    F = {f["id"]: f for f in d["fields"]}
    for sid, keys in kit["orig"].items():
        s = SI[sid]
        for k, (had, v) in keys.items():
            if had:
                s[k] = v
            else:
                s.pop(k, None)
    for fid, val, old, new in kit["texts"]:
        h = holder(F, fid, val)
        x = h.get("explanation", "")
        if x.count(new) != 1:
            die("metin değişmiş, geri alınamıyor: %s/%s" % (fid, val))
        h["explanation"] = x.replace(new, old)
    del d[KIT]
    return True


def data_apply(d):
    secs = d["sections"]
    SI = {s["id"]: s for s in secs}
    F = {f["id"]: f for f in d["fields"]}
    want = [x for _, L in GROUPS for x in L]
    miss = [x for x in want if x not in SI]
    if miss:
        die("bölüm yok: %s" % miss)
    kt = [s["id"] for s in secs if s.get("sub") == AREA]
    if sorted(kt) != sorted(x for x in want if x not in MOVED):
        die("Kreatif bölümleri değişmiş: %s" % sorted(set(kt) ^ set(x for x in want if x not in MOVED)))
    for x in MOVED:
        s = SI[x]
        if s.get("area") or s.get("sub") or s.get("nav") or s.get("navGroup") or s.get("navAfter") or s.get("group") != OLD_GROUP:
            die("%s Kararlar › %s bölümü değil" % (x, OLD_GROUP))
    rest = [s["id"] for s in secs if s.get("group") == OLD_GROUP and not s.get("area") and not s.get("nav")
            and not s.get("navGroup") and s["id"] not in MOVED]
    if rest:
        die("Tasarım & Arayüz'de taşınmayan bölüm kaldı: %s" % rest)
    order = [s["id"] for s in secs]
    if [order.index(x) for x in want] != sorted(order.index(x) for x in want):
        die("DATA'daki bölüm sırası istenen menü sırasıyla aynı değil (navAfter gerekir)")
    orig = {}
    for g, L in GROUPS:
        for x in L:
            s = SI[x]
            new = {"navGroup": g}
            if x in MOVED:
                new["nav"] = AREA
            elif s.get("nav") or s.get("navGroup") or s.get("navAfter"):
                die("%s başka bir menüye ya da gruba taşınmış" % x)
            orig[x] = {k: [k in s, s.get(k)] for k in new}
            s.update(new)
    done = []
    for fid, val, old, new in TEXTS:
        if fid not in F:
            die("alan yok: " + fid)
        h = holder(F, fid, val)
        x = h.get("explanation", "")
        if x.count(new) == 1 and old not in x:
            continue  # kaynak zaten yeni (kt_ekle.py yeni kaynakla çalıştırılmış)
        if x.count(old) != 1:
            die("metin bulunamadı: %s/%s" % (fid, val))
        h["explanation"] = x.replace(old, new)
        done.append([fid, val, old, new])
    d[KIT] = {"orig": orig, "texts": done, "note": "docs/v26/kreatif_menu_ekle.py (--undo)"}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        die("kullanım: kreatif_menu_ekle.py <html> [--undo] [--no-src]")
    path, undo = args[0], "--undo" in sys.argv
    t = open(path, encoding="utf-8").read()
    d, a, b = load(t)
    had = data_undo(d)
    if not undo:
        data_apply(d)
    js = json.dumps(d, ensure_ascii=False)
    if "</script" in js or "<!--" in js:
        die("DATA'da </script ya da <!-- var")
    t = code(t[:a] + js + t[b:], undo, "HTML")
    open(path, "w", encoding="utf-8").write(t)
    n = 0
    for f in [] if "--no-src" in sys.argv else SRC:
        p = os.path.join(HERE, f)
        s0 = open(p, encoding="utf-8").read()
        s = code(s0, undo, f, only=f)
        if s != s0:
            open(p, "w", encoding="utf-8").write(s)
            n += 1
    print(("geri alındı" if undo else "uygulandı") + (" (önceki uygulama geri alındı)" if had and not undo else "")
          + ": %d bölüm, %d metin, %d kod yaması · kaynak: %d" % (
              0 if undo else sum(len(L) for _, L in GROUPS), 0 if undo else len(d[KIT]["texts"]), len(CODE), n))


if __name__ == "__main__":
    main()
