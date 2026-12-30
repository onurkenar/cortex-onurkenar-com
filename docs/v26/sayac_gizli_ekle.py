# -*- coding: utf-8 -*-
"""Gizli ip_products kaydı karar sayaçlarından çıkar (2026-12-30, kullanıcı isteği: "gizli kaydı sayaçlardan çıkar").

Ürün / Hizmet Listesi ile tek ekranda birleşen "Ürün ve Hizmet Kayıtları" menüde görünmediği hâlde karar sayılıyordu
(menüde 12 madde, sayaçta 13). Yalnız SAYIM yerleri yamalanır: modül şeridi, üst ilerleme, menü ve ana dashboard,
Dışa Aktar, Yapılacaklar, hazır prompt kartı, ana menü istemi kartındaki sayılar. Karar; listelerde, kurallarda,
promptlarda, notlarda ve dışa aktarmada olduğu gibi kalır (navF'e dokunulmaz). Ürün ve Hizmetler dashboard'ına
"Sayfa içeriği girilmemiş: N kalem" notu eklenir. DATA'ya dokunmaz. Zincirde urun_birlesik'ten sonra uygulanır,
geri almada EN ÖNCE --undo. Tekrar çalıştırılabilir.

Kullanım:  python3 -I docs/v26/sayac_gizli_ekle.py <html> [--undo]
"""
import hashlib
import sys

X = '&&f.id!=="ip_products"'

DOLU = ('r=>!!r&&Object.entries(r).some(([k,v])=>k==="kw"?Array.isArray(v)&&v.some(x=>x&&String(x.k||"").trim())'
        ':String(v||"").trim()!=="")')
NOT_ = ('${(()=>{if(a!=="products"||!FI.ip_products||!shown(FI.ip_products)||typeof window.prItems!=="function")return "";'
        'const R=state.ip_products||{},dolu=' + DOLU + ',m=window.prItems().filter(i=>!dolu(R[i.k])).length;'
        'return m?`<p class="adEksik">Sayfa içeriği girilmemiş: <b>${m} kalem</b>. <button type="button" class="linkBtn" '
        'data-v26="view" onclick="goToField(\'pr_list\',\'oc_services\')">Listede doldur →</button></p>`:""})()}')

# (ad, eski, yeni) — her eski metin dosyada tam bir kez geçmeli
P = [
    ("üst ilerleme",
     'V=F.filter(f=>shown(f)&&navF(f)&&PART(SI[f.section])===ca),n=V.filter(isset).length',
     'V=F.filter(f=>shown(f)&&navF(f)' + X + '&&PART(SI[f.section])===ca),n=V.filter(isset).length'),
    ("ana dashboard",
     'function areaFields(a){return F.filter(f=>shown(f)&&navF(f)&&AREA(SI[f.section])===a)}',
     'function areaFields(a){return F.filter(f=>shown(f)&&navF(f)' + X + '&&AREA(SI[f.section])===a)}'),
    ("modül şeridi",
     'const railF=a=>F.filter(f=>shown(f)&&navF(f)&&AREA(SI[f.section])===a);',
     'const railF=a=>F.filter(f=>shown(f)&&navF(f)' + X + '&&AREA(SI[f.section])===a);'),
    ("menü dashboard'u kararları",
     'const vis=f=>shown(f)&&navF(f),\n areaF=',
     'const vis=f=>shown(f)&&navF(f)' + X + ',\n areaF='),
    ("menü dashboard'u bölümleri",
     'if(secs.some(s=>inNav.has(s.id)))secs=secs.filter(s=>inNav.has(s.id));',
     'if(secs.some(s=>inNav.has(s.id)))secs=secs.filter(s=>inNav.has(s.id));secs=secs.filter(s=>s.id!=="ip_products");'),
    ("sayfa içeriği notu",
     ':"Bölümleri aşağıdan açabilirsiniz."}</p><div class="ovBtns">',
     ':"Bölümleri aşağıdan açabilirsiniz."}</p>' + NOT_ + '<div class="ovBtns">'),
    ("Dışa Aktar durumu",
     'function fieldsOf(a){try{return F.filter(f=>shown(f)&&navF(f)&&AREA(SI[f.section])===a)}',
     'function fieldsOf(a){try{return F.filter(f=>shown(f)&&navF(f)' + X + '&&AREA(SI[f.section])===a)}'),
    ("Dışa Aktar paketleri",
     'areas.flatMap(a=>F.filter(f=>shown(f)&&navF(f)&&KIND(SI[f.section])===a))',
     'areas.flatMap(a=>F.filter(f=>shown(f)&&navF(f)' + X + '&&KIND(SI[f.section])===a))'),
    ("JSON dosya sayısı",
     '&&shown(f)&&navF(f)&&isset(f)).length}',
     '&&shown(f)&&navF(f)' + X + '&&isset(f)).length}'),
    ("Yapılacaklar",
     'return s&&test(s)&&navF(f)&&shown(f)}),D=L.filter(isset)',
     'return s&&test(s)&&navF(f)&&shown(f)' + X + '}),D=L.filter(isset)'),
    ("hazır prompt kartı",
     'function pjCard(x){let V=pjF(x.a),',
     'function pjCard(x){let V=pjF(x.a).filter(f=>f.id!=="ip_products"),'),
    ("ana menü istemi hazırlık",
     'let O=BULK_OPEN,cnt=O?A.open:A.n,P=areaParts(a,O);',
     'let O=BULK_OPEN,cnt=O?A.open:A.n,P=areaParts(a,O);const XN=a==="products"&&FI.ip_products&&shown(FI.ip_products)?1:0,XO=XN&&!isset(FI.ip_products)?1:0;'),
    ("ana menü istemi özeti",
     '${A.secs} bölüm, ${A.n} madde${A.open?` · ${A.open} karar bekliyor`:" · hepsi verildi"}. Bütün maddeleri tek seferde karara bağlatır.</span>',
     '${A.secs-XN} bölüm, ${A.n-XN} madde${A.open-XO?` · ${A.open-XO} karar bekliyor`:" · hepsi verildi"}. Bütün maddeleri tek seferde karara bağlatır${XN?"; sayfa içeriklerini de ister":""}.</span>'),
    ("ana menü istemi anahtarı",
     '${A.open&&A.open<A.n||O?swBtn(',
     '${A.open-XO&&A.open<A.n||O?swBtn('),
    ("ana menü istemi düğmesi",
     '(O?"Verilmemişleri":"Tümünü")+` kopyala (${cnt})`',
     '(O?"Verilmemişleri":"Tümünü")+` kopyala (${cnt-(O?XO:XN)})`'),
]


def die(m):
    sys.exit("HATA: " + m)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1 or set(a for a in sys.argv[1:] if a.startswith("--")) - {"--undo"}:
        die("kullanım: sayac_gizli_ekle.py <html> [--undo]")
    path, undo = args[0], "--undo" in sys.argv
    t = open(path, encoding="utf-8", newline="").read()
    done = 0
    for ad, old, new in P:
        a, b = (new, old) if undo else (old, new)
        # hedef hâli zaten duruyorsa atla (eski metin yeninin içinde geçebilir)
        if t.count(new) == (0 if undo else 1):
            continue
        if t.count(a) != 1:
            die("%s: beklenen metin %d kez geçiyor" % (ad, t.count(a)))
        t = t.replace(a, b)
        done += 1
    if undo:
        for ad, old, new in P:
            if t.count(old) != 1:
                die("%s: geri alma sonrası özgün metin %d kez" % (ad, t.count(old)))
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(t)
    print("sayac-gizli: %s (%d yama) · md5 %s" % ("geri alındı" if undo else "uygulandı", done, hashlib.md5(t.encode("utf-8")).hexdigest()))


main()
