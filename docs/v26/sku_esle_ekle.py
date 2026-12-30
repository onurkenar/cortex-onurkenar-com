#!/usr/bin/env python3
"""Ürün / hizmet eşleştirmesi kodla (SKU) (2026-12-30, kullanıcı isteği: "Ürün ve hizmetlerin olduğu tüm alanlarda eşleştirmeler
ürün hizmet kodu SKU koduyla yapılmalı").

- Ana liste (oc_services) "Ad | sayfa adresi | SKU" olur; düzenleyiciye kod sütunu eklenir, boş kod UH-001 biçiminde verilir.
- Ürün kayıtlarının anahtarı ve plan kimliği koddur; içerik / reklam kayıtlarındaki "urun", Fırsat Havuzu, hukuk işaretleri,
  anahtar kelime grupları ve yıllık plan / ürün kimliği tabloları koda bağlanır. Eski kayıtlar tarayıcıda taşınır (v26-sku.js).
- DATA'da yalnız oc_services'in kural, açıklama, örnek ve sade anlatım metinleri değişir (geri alma DATA.skuKit).

Zincirde urun_menu_ekle.py'den SONRA uygulanır, geri almada ondan ÖNCE --undo.
Kullanım: python3 -I docs/v26/sku_esle_ekle.py <html> [--undo] [--no-src]   (--no-src: test kopyası, kaynaklara yazma)
"""
import copy, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = "skuKit"

# (kaynak dosya, eski, yeni) — her eski metin HTML'de ve kaynağında tam 1 kez bulunur
P = [
    # ana liste düzenleyicisi
    ("v26-svc.js", 'return {name:p[0]||"",url:p.slice(1).filter(Boolean).join(" / ")}',
     'return {name:p[0]||"",url:p[1]||"",sku:p.slice(2).filter(Boolean).join("-")}'),
    ("v26-svc.js", 'if(!name)return "";return url?name+" | "+url:name}',
     'if(!name)return "";let sku=svcClean(w.sku);return sku?name+(url?" | "+url:" |")+" | "+sku:url?name+" | "+url:name}'),
    ("v26-svc.js", 'inp("svcUrl","svcCU",',
     'inp("svcSku","svcCS",w.sku||"","Ürün / hizmet kodu (SKU)","ürün / hizmet kodu (SKU)",ph("Otomatik","Örn. MD-100"))+\n  inp("svcUrl","svcCU",'),
    ("v26-svc.js", '<div class="svcBox"><div class="svcHead"',
     '<div class="svcBox"><p class="svcKodNote">Kod (SKU) boş bırakılırsa otomatik verilir (UH-001). Ürün bağlantıları adla değil bu kodla kurulur.</p><div class="svcHead"'),
    ("v26-svc.js", '<span>Ürün / hizmet adı</span><span>Sayfa adresi (isteğe bağlı)</span>',
     '<span>Ürün / hizmet adı</span><span>Kod (SKU)</span><span>Sayfa adresi (isteğe bağlı)</span>'),
    ("v26-svc.js", 'url:r.querySelector(".svcUrl").value}))}',
     'url:r.querySelector(".svcUrl").value,sku:r.querySelector(".svcSku").value}))}'),
    # ürün kayıtları
    ("v26-products.js", 'ad=p[0]||"",k=prSlug(ad),n=2;while(seen[k])k=prSlug(ad)+"-"+n++;seen[k]=1;return {k,ad,yol:p[1]||""}',
     'ad=p[0]||"",sku=p.slice(2).filter(Boolean).join("-"),base=sku||prSlug(ad),k=base,n=2;while(seen[k])k=base+"-"+n++;seen[k]=1;return {k,ad,yol:p[1]||"",sku}'),
    ("v26-products.js", 'let b="U-"+(x.k.replace(', 'let b=x.sku||"U-"+(x.k.replace('),
    ("v26-products.js", 'function recForm(it,r){let k=it.k,g=p=>r[p]||""',
     'function recForm(it,r){let k=it.k,g=p=>p==="kod"?it.sku||"":r[p]||""'),
    ("v26-products.js", 'map(x=>{let r=S[x.k],t=', 'map(x=>{let r=Object.assign({},S[x.k],{kod:x.sku||""}),t='),
    ("v26-products.js", 'if(t.dataset.k){if(!requireProject())', 'if(t.dataset.k==="kod")return;\n if(t.dataset.k){if(!requireProject())'),
    ("v26-products.js", '<span class="prChip">${E((TYPES[kat]||TYPES.service)[1])}</span>',
     '<span class="prChip">${E((TYPES[kat]||TYPES.service)[1])}</span>${it.sku?`<code class="prPath" title="Ürün / hizmet kodu (SKU)">${E(it.sku)}</code>`:""}'),
    # anahtar kelime grupları
    ("v26-keywords.js", 'else if((m=x.match(/^Niyet:', 'else if((m=x.match(/^SKU:\\s*(.*)$/i)))r.s=m[1].trim();\n  else if((m=x.match(/^Niyet:'),
    ("v26-keywords.js", 'if(r.n)a.push("Niyet: "', 'if(r.g==="product"&&c(r.s))a.push("SKU: "+c(r.s));if(r.n)a.push("Niyet: "'),
    ("v26-keywords.js", 'L[j].g="product";L[j].p=v.slice(8)}else{L[j].g=v;L[j].p=""}',
     'L[j].g="product";L[j].p=v.slice(8)}else{L[j].g=v;L[j].p=""}L[j].s="";'),
    ("v26-keywords.js", 'o.g="product";o.p=name;', 'o.g="product";o.p=name;o.s="";'),
    # fırsat havuzu ve plan bağlamı
    ("v26-dataplan.js", "(Ürün / Hizmet Öncelikleri'ndeki adıyla)", '(ürün / hizmet kodu — SKU"+(window.SKU?window.SKU.list():"")+")'),
    ("v26-dataplan.js", 'if(x.urun)r.prod=clip(x.urun,120);', 'if(x.urun)r.prod=clip(window.SKU?window.SKU.ref(x.urun):x.urun,120);'),
    ("v26-dataplan.js", 'map(r=>[txt(r.name),r.priority', 'map(r=>[txt(r.name)+(window.SKU?window.SKU.tag(r.name):""),r.priority'),
    # içe aktarma ve dışa aktarma
    ("v26-blog.js", 'let k=pm[x.urun]||x.urun;', 'let k=pm[x.urun]||(window.SKU?window.SKU.ref(x.urun):x.urun);'),
    ("v26-social.js", 'r.urun=pm[r.urun]||r.urun;', 'r.urun=pm[r.urun]||(window.SKU?window.SKU.ref(r.urun):r.urun);'),
    ("v26-mailing.js", 'r.urun=pm[x.urun]||String(x.urun);', 'r.urun=pm[x.urun]||String(window.SKU?window.SKU.ref(x.urun):x.urun);'),
    ("v26-kayit-dis.js", 'forEach(x=>n.urun[x.k]=x.ad);', 'forEach(x=>n.urun[x.k]=x.ad+(x.sku?" ("+x.sku+")":""));'),
]

# oc_services metinleri: (yol, eski parça, yeni parça); eski None ise sona eklenir
TEXT = [
    (("rule",), "(ad | sayfa adresi): {value}.", "(ad | sayfa adresi | ürün / hizmet kodu — SKU): {value}."),
    (("rule",), None, " Ürün / hizmet eşleştirmeleri (kayıtlar, içerikler, reklam grupları, anahtar kelimeler, site ve GA4 item_id, "
     "Merchant / Meta kataloğu, sipariş sistemi, CRM) adla değil bu kodla yapılır; ad değişse de kod değişmez."),
    (("explanation",), None, " Her kalemin bir kodu (SKU) vardır: kendi stok kodunuzu yazın ya da boş bırakın, UH-001 biçiminde "
     "otomatik verilir. Ürün bağlantıları bu kodla kurulur."),
    (("example",), None, " Kalemin adı sonradan değişse de kodu aynı kaldığı için kaydı, reklam grubu ve ölçüm eşleşmesi bağlı kalır."),
    (("sd", "u"), None, " Kod kutusunu bilmiyorsanız boş bırakın; sistem kendisi verir."),
]

BLOCKS = [("style", "v26-sku", "v26-sku.css", '<style id="v26-mobile">'),
          ("script", "v26-sku", "v26-sku.js", '<script id="v26-area-dash">')]


def die(m):
    sys.exit("HATA: " + m)


def apply_data(data):
    if KIT in data:
        die("katman zaten uygulanmış")
    f = [x for x in data["fields"] if x["id"] == "oc_services"]
    if len(f) != 1:
        die("oc_services bulunamadı")
    f = f[0]
    kit = {k: copy.deepcopy(f[k]) for k in dict.fromkeys(p[0] for p, _, _ in TEXT)}
    for path, old, new in TEXT:
        d = f
        for k in path[:-1]:
            d = d[k]
        s = d[path[-1]]
        if old is None:
            d[path[-1]] = s + new
        else:
            if s.count(old) != 1:
                die("metin bulunamadı: %s" % old)
            d[path[-1]] = s.replace(old, new)
    return {"old": kit, "new": {k: copy.deepcopy(f[k]) for k in kit}}


def undo_data(data):
    if KIT not in data:
        die("katman uygulanmamış")
    kit = data.pop(KIT)
    f = [x for x in data["fields"] if x["id"] == "oc_services"][0]
    for k, v in kit["new"].items():
        if f[k] != v:
            die("oc_services.%s sonradan değişmiş; önce sonraki katmanı geri alın" % k)
        f[k] = kit["old"][k]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    undo, nosrc = "--undo" in sys.argv, "--no-src" in sys.argv
    if not args:
        die("kullanım: sku_esle_ekle.py <html> [--undo] [--no-src]")
    path = args[0]
    html = open(path, encoding="utf-8").read()
    i = html.index("const DATA=") + len("const DATA=")
    data, end = json.JSONDecoder().raw_decode(html, i)
    if json.dumps(data, ensure_ascii=False) != html[i:end]:
        die("DATA serileştirmesi birebir değil")
    rest = html[:i] + "\0DATA\0" + html[end:]
    srcs = {}

    def read(p):
        if p not in srcs:
            srcs[p] = open(p, encoding="utf-8").read()
        return srcs[p]

    for f, old, new in (reversed(P) if undo else P):
        a, b = (new, old) if undo else (old, new)
        if rest.count(a) != 1:
            die("HTML: %d eşleşme: %s" % (rest.count(a), a[:90]))
        rest = rest.replace(a, b)
        if not nosrc:
            p = os.path.join(HERE, f)
            t = read(p)
            if t.count(a) != 1:
                die("kaynak %s: %d eşleşme: %s" % (f, t.count(a), a[:90]))
            srcs[p] = t.replace(a, b)
    for tag, bid, src, before in BLOCKS:
        if undo:
            rest, c = re.subn(r'<%s id="%s">\n.*?\n</%s>\n' % (tag, bid, tag), "", rest, flags=re.S)
            if c != 1:
                die("blok bulunamadı: " + bid)
        else:
            body = open(os.path.join(HERE, src), encoding="utf-8").read().strip()
            if re.search(r"</script|</style|<!--", body, re.I) or rest.count('<%s id="%s">' % (tag, bid)) or rest.count(before) != 1:
                die("blok eklenemiyor: " + bid)
            rest = rest.replace(before, '<%s id="%s">\n%s\n</%s>\n%s' % (tag, bid, body, tag, before))
    if undo:
        undo_data(data)
    else:
        data[KIT] = apply_data(data)
    head, tail = rest.split("\0DATA\0")
    new = json.dumps(data, ensure_ascii=False)
    if "</script" in new or "<!--" in new:
        die("DATA'da yasak dizi")
    for p, s in srcs.items():
        open(p, "w", encoding="utf-8").write(s)
    open(path, "w", encoding="utf-8").write(head + new + tail)
    print("sku eşleştirme: %s · %d kod yaması · %d kaynak dosya" % ("geri alındı" if undo else "uygulandı", len(P), len(srcs)))


if __name__ == "__main__":
    main()
