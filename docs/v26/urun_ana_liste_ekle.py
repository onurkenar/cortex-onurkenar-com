#!/usr/bin/env python3
"""Ana ürün / hizmet listesi (2026-12-21, kullanıcı kararları: ürün adları tek yerden; Rapor › Ana Ürün Listesi kararı kalkar;
ana liste boşsa Yıllık plan'daki adlar bir kez yazılır).

DATA: rp_prod_master kaldırılır (kayıtlı eski değer state'te durur, okunmaz); vp_prod_list açıklaması güncellenir.
Kod: v26-svc-master.{js,css} yeni blok (v26-mobile'dan önce); v26-products.js (eşleşmeyen kaydı ana listeye ekleme),
v26-dataplan.js (uyarı metni), v26-report.js (ana liste = oc_services, çalışma sırası).

Kullanım:  python3 -I docs/v26/urun_ana_liste_ekle.py <html> [--undo] [--no-src]
Zincirde perf_menu / perf_onizleme'den SONRA; zincir geri alınırken onlardan ÖNCE --undo edilir. Tekrar çalıştırılabilir.
Kayıt `DATA.svcMasterKit` (özgün değerler); --undo DATA'yı, HTML bloklarını ve docs/v26 kaynaklarını birebir eski hâline döndürür.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT, NAME = "svcMasterKit", "v26-svc-master"
DROP = "rp_prod_master"
TEXT = {"vp_prod_list": {"explanation": " Adlar Ortak Bilgiler › Ürün / Hizmet Listesi'nden seçilir; listede olmayan bir ürünü tablonun altından ana listeye ekleyebilirsiniz."}}

# (DATA anahtarı, kimlik, özellik, eski parça, yeni parça)
PART = [
    ("sectionGuides", "rp_products", "purpose",
     "Cortex'te üç ürün listesi vardır (Ortak Bilgiler, İçerik Planlama, Yıllık plan); raporlar biri ana liste seçilerek ondan beslenir.",
     "Ürün adlarının ana listesi Ortak Bilgiler › Ürün / Hizmet Listesi'dir; İçerik Planlama, Yıllık plan ve raporlar aynı adları kullanır."),
    ("sections", "rp_products", "desc", "Raporlarda kullanılacak ana ürün listesini, ürün akışı kalıbını,", "Raporlardaki ürün akışı kalıbını,"),
    ("fields", "rp_prod_map", "explanation", "Satırları ana ürün listesinden doldurabilirsiniz.", "Satırları ana listeden (Ortak Bilgiler › Ürün / Hizmet Listesi) doldurabilirsiniz."),
]

# (kaynak dosya, eski metin, yeni metin)
CODE = [
    ("v26-products.js",
     'aria-label="${E(k)} ayrıntılarını sil" title="Sil">×</button></div>`).join("")}</div>`:"";',
     'aria-label="${E(k)} ayrıntılarını sil" title="Sil">×</button><span class="prOrphN"><input class="control" type="text" data-orphname autocomplete="off" placeholder="ya da kalemin adını yazın" aria-label="${E(k)} için ana listeye eklenecek ad"><button type="button" class="btn" data-orphadd=\'${E(JSON.stringify(k))}\'>Ana listeye ekle</button></span></div>`).join("")}</div>`:"";'),
    ("v26-products.js",
     ' else if(b.dataset.orphdel){',
     ' else if(b.dataset.orphadd){if(!requireProject()||!window.SVCM)return;let inp=b.parentElement.querySelector("[data-orphname]"),ad=String(inp&&inp.value||"").trim();if(!ad){if(inp)inp.focus();return}\n'
     '  let from=JSON.parse(b.dataset.orphadd),S=store(),nm=window.SVCM.add(ad),it=items().find(x=>x.ad===nm);if(!it)return;if(it.k!==from){if(filled(S[it.k])){inp.setAttribute("aria-invalid","true");inp.title="Bu kalemin ayrıntısı dolu; başka bir ad yazın.";inp.focus();return}S[it.k]=S[from];delete S[from];state[FID]=S}commit(it.k);refreshField(FID)}\n'
     ' else if(b.dataset.orphdel){'),
    ("v26-dataplan.js",
     "kalem yeniden adlandırılmış ya da silinmiş olabilir. Adı listedekiyle aynı yazın ya da satırı silin.`",
     "kalem yeniden adlandırılmış ya da silinmiş olabilir. Tablonun altındaki “Ana listede olmayanlar” kutusundan ana listeye ekleyin ya da bir kaleme bağlayın.`"),
    ("v26-report.js",
     '["rp_products","rp_prod_master","Ürün listesi ve kimlikler","Ürün bazında görüntülemeden ciroya akış için ana liste ve kimlik eşlemesi."]',
     '["oc_market","oc_services","Ürün listesi ve kimlikler","Ürün adları Ortak Bilgiler › Ürün / Hizmet Listesi\'nden gelir; ürün raporu için ardından Rapor › Ürün Kimliği Eşlemesi."]'),
    ("v26-report.js",
     '''function master(){let m=on("rp_prod_master")&&state.rp_prod_master||"oc_services";
 if(m==="oc_services")return lines(state.oc_services).map(x=>x.split("|")[0].trim()).filter(Boolean);
 let v=Array.isArray(state[m])?state[m]:[];return v.map(r=>r&&typeof r==="object"?txt(r.name||r.ad||r.title||Object.values(r).find(x=>typeof x==="string"&&x.trim())):"").filter(Boolean)}''',
     '''function master(){return lines(state.oc_services).map(x=>x.split("|")[0].trim()).filter(Boolean)}'''),
]


def die(m):
    sys.exit("HATA: " + m)


def load(t):
    a = t.index("<script>const DATA=") + len("<script>const DATA=")
    d, b = json.JSONDecoder().raw_decode(t, a)
    if json.dumps(d, ensure_ascii=False) != t[a:b]:
        die("DATA serileştirmesi birebir değil")
    return d, a, b


def part(d, undo):
    for key, i, k, old, new in PART:
        o = d[key][i] if isinstance(d[key], dict) else [x for x in d[key] if x["id"] == i][0]
        a, b = (new, old) if undo else (old, new)
        if o[k].count(a) != 1:
            die("%s · %s.%s: %d eşleşme" % (key, i, k, o[k].count(a)))
        o[k] = o[k].replace(a, b)


def data_undo(d):
    k = d.pop(KIT, None)
    if not k:
        return False
    part(d, True)
    F = {f["id"]: f for f in d["fields"]}
    for i, o in k["text"].items():
        F[i].update(o)
    prev = [n for n, f in enumerate(d["fields"]) if f["id"] == k["prev"]]
    if len(prev) != 1:
        die("geri almada önceki alan bulunamadı: " + str(k["prev"]))
    d["fields"].insert(prev[0] + 1, k["field"])
    return True


def data_apply(d):
    ids = [f["id"] for f in d["fields"]]
    if ids.count(DROP) != 1:
        die(DROP + " bir kez bulunmalı")
    n = ids.index(DROP)
    fld = d["fields"].pop(n)
    for f in d["fields"]:
        s = json.dumps([f.get(k) for k in ("showIf", "showIfAny", "recommend", "derive", "jump", "accountsFrom", "rowsFrom")], ensure_ascii=False)
        if DROP in s:
            die("%s alanı %s'e bağlı" % (f["id"], DROP))
    F = {f["id"]: f for f in d["fields"]}
    part(d, False)
    text = {}
    for i, o in TEXT.items():
        text[i] = {k: F[i][k] for k in o}
        for k, v in o.items():
            F[i][k] = F[i][k].rstrip() + v
    d[KIT] = {"field": fld, "prev": ids[n - 1], "text": text, "note": "docs/v26/urun_ana_liste_ekle.py (--undo)"}


def code(t, undo, what, only=None):
    for src, old, new in CODE:
        if only is not None and src != only:
            continue
        a, b = (new, old) if undo else (old, new)
        if t.count(b) == 1 and (a in b or t.count(a) == 0):
            continue
        if t.count(a) != 1:
            die("%s · %s: %d eşleşme: %s" % (what, src, t.count(a), a[:70]))
        t = t.replace(a, b)
    return t


def block(t, tag, body, undo):
    m = re.search(r'<%s id="%s">.*?</%s>\n' % (tag, NAME, tag), t, re.S)
    if m:
        t = t[:m.start()] + t[m.end():]
    if undo:
        return t
    if "</" + tag in body or "<!--" in body:
        die("blokta kapanış etiketi")
    at = '<%s id="v26-mobile">' % tag
    if t.count(at) != 1:
        die("bağlantı noktası: " + at)
    return t.replace(at, '<%s id="%s">\n%s</%s>\n' % (tag, NAME, body, tag) + at)


def main():
    if len(sys.argv) < 2:
        die("kullanım: urun_ana_liste_ekle.py <html> [--undo] [--no-src]")
    path, undo, nosrc = sys.argv[1], "--undo" in sys.argv, "--no-src" in sys.argv
    t = open(path, encoding="utf-8").read()
    d, a, b = load(t)
    data_undo(d)
    if not undo:
        data_apply(d)
    js = json.dumps(d, ensure_ascii=False)
    if "</script" in js or "<!--" in js:
        die("DATA'da </script ya da <!-- var")
    head, tail = t[:a], t[b:]
    rd = lambda x: open(os.path.join(HERE, NAME + x), encoding="utf-8").read()
    tail = code(tail, undo, "HTML")
    whole = head + "\0DATA\0" + tail
    whole = block(whole, "style", "" if undo else rd(".css"), undo)
    whole = block(whole, "script", "" if undo else rd(".js"), undo)
    src = {}
    for f in [] if nosrc else sorted({c[0] for c in CODE}):
        p = os.path.join(HERE, f)
        s0 = open(p, encoding="utf-8").read()
        s1 = code(s0, undo, "kaynak", only=f)
        if s1 != s0:
            src[p] = s1
    open(path, "w", encoding="utf-8").write(whole.replace("\0DATA\0", js))
    for p, s in src.items():
        open(p, "w", encoding="utf-8").write(s)
    print("%s: %s" % (NAME, "geri alındı" if undo else "uygulandı"), "· kaynak:", len(src))


if __name__ == "__main__":
    main()
