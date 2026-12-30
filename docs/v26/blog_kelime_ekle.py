# -*- coding: utf-8 -*-
"""Blog Yazısı Kayıtları'na anahtar kelime tablosu (2026-12-31, kullanıcı isteği: "hizmet sayfalarındaki gibi anahtar kelime
ekleyebilmeliyim"). Ürün / hizmet kayıtlarının tablosuyla aynı hücreler (Kelime, Tür, Niyet, Öncelik, Durum, Hacim, KD, TBM, Güven),
"+ Kelime ekle" ve "Toplu ekle"; değer state.ip_blogs[id].kw = [{k, tur, niyet, oncelik, durum, hacim, zorluk, cpc, guven}].
Odak anahtar kelime (r.anahtar) ayrı kutu olarak kalır (v26-yazim onu okur); yeni "Anahtar kelimeler" bölümüne taşınır.
"Yardımcı anahtar kelimeler" metin kutusu kalkar: eski metin bir kez “Yardımcı” satırlarına taşınır, r.yardimci artık tablodaki
Yardımcı satırlarından türer (plan dışa aktarımı, Kayıt dışa aktarımı ve eski okuyucular değişmeden çalışır). Plan dosyasına
ayrıca kelimeler[] gider (ürün kayıtlarıyla aynı biçim); içe aktarım kelimeler[]'i okur.

docs/v26/v26-blog.js kaynağını VE HTML'deki <script id="v26-blog"> bloğunu aynı tam-eşleşme değişiklikleriyle yamalar
(blog_ekle.py çalıştırılmaz: HTML bloğunda yazim_olcu_ekle.py'nin kaynağa girmeyen eki var). Tablonun CSS'i v26-products'tan
(pr* sınıfları). Kullanım: python3 -I docs/v26/blog_kelime_ekle.py <html> [--undo] [--html-only]"""
import hashlib, re, sys

ROOT = __file__.rsplit("/docs/", 1)[0]
SRC = ROOT + "/docs/v26/v26-blog.js"
MARK = "blog_kelime_ekle.py"

KWBLOCK = r'''
/* Anahtar kelime tablosu (2026-12-31, kullanıcı isteği: "hizmet sayfalarındaki gibi anahtar kelime ekleyebilmeliyim"): ürün kayıtlarının
   tablosuyla aynı hücreler ve pr* sınıfları; değer r.kw = [{k, tur, niyet, oncelik, durum, hacim, zorluk, cpc, guven}]. Eski "yardimci"
   metni bir kez “Yardımcı” satırlarına taşınır; yardimci artık tablodaki Yardımcı satırlarından türer. Kaynak: docs/v26/blog_kelime_ekle.py */
const KW={tur:["Odak","Yardımcı","Uzun kuyruk","Marka","Etiket","Negatif"],niyet:["Bilgi","Ticari","İşlem","Marka"],oncelik:["P1","P2","P3"],durum:["Hedefleniyor","Planlı","Önerilen","Bırakıldı"],guven:["Kesin","Olası","Tahmin"]};
const KWL={k:"Kelime",tur:"Tür",niyet:"Niyet",oncelik:"Öncelik",durum:"Durum",hacim:"Hacim",zorluk:"KD",cpc:"TBM",guven:"Güven"},KWF=Object.keys(KWL);
function kwOf(r){return Array.isArray(r&&r.kw)?r.kw:[]}
function kwSync(r){if(!r||!Array.isArray(r.kw))return;let y=r.kw.filter(x=>x&&x.tur==="Yardımcı"&&x.durum!=="Bırakıldı"&&String(x.k||"").trim()).map(x=>String(x.k).trim());if(y.length)r.yardimci=y.join("\n");else delete r.yardimci;if(!r.kw.length)delete r.kw}
function kwMig(r){if(!r||!String(r.yardimci||"").trim())return false;let L=kwOf(r).slice(),have=new Set(L.map(x=>norm(String(x&&x.k||"").trim()))),ch=false;
 String(r.yardimci).split(/\r?\n/).map(x=>x.trim()).filter(Boolean).forEach(k=>{let n=norm(k);if(!have.has(n)){have.add(n);L.push({k,tur:"Yardımcı"});ch=true}});if(ch)r.kw=L;return ch}
function kwMigAll(){let S=store(),ch=0;Object.values(S).forEach(r=>{if(!r||typeof r!=="object")return;let a=r.yardimci,m=kwMig(r);kwSync(r);if(m||r.yardimci!==a)ch++});
 if(ch){state[FID]=S;if(typeof projectReady!=="function"||projectReady())try{save()}catch(e){console.error("Blog anahtar kelimeleri taşınamadı",e)}}}
function kwIn(L){let o=[],have=new Set();(Array.isArray(L)?L:[]).forEach(x=>{if(typeof x==="string")x={k:x};if(!x||typeof x!=="object")return;let k=String(x.k||x.kelime||"").trim(),n=norm(k);if(!k||have.has(n))return;have.add(n);
 let y={k};["tur","niyet","oncelik","durum","guven"].forEach(f=>{let v=norm(String(x[f]||"").trim()),m=v&&KW[f].find(z=>norm(z)===v);if(m)y[f]=m});["hacim","zorluk","cpc"].forEach(f=>{if(x[f]!=null&&String(x[f]).trim())y[f]=String(x[f]).trim()});o.push(y)});return o}
function kwOut(r){return kwOf(r).filter(x=>x&&String(x.k||"").trim()).map(x=>{let y={k:String(x.k).trim()};["tur","niyet","oncelik","durum","guven"].forEach(z=>{if(x[z])y[z]=x[z]});
 ["hacim","zorluk","cpc"].forEach(z=>{let v=String(x[z]||"").replace(/\./g,"").replace(",",".").trim();if(v&&Number.isFinite(+v))y[z]=+v});return y})}
function kwTable(id,r){let L=kwOf(r),a=`data-r='${E(JSON.stringify(id))}'`,c=(f,h)=>`<label class="prKwC"><span class="prKwL" aria-hidden="true">${KWL[f]}</span>${h}</label>`,
 s=(n,f,v)=>c(f,`<select class="control" data-native data-bkw="${n}" data-f="${f}" ${a} aria-label="Kelime ${n+1}: ${KWL[f]}"><option value="">—</option>${KW[f].map(x=>`<option${x===v?" selected":""}>${E(x)}</option>`).join("")}</select>`),
 t=(n,f,v,ph)=>c(f,`<input class="control" type="text" data-bkw="${n}" data-f="${f}" ${a} value="${E(v||"")}" placeholder="${E(ph)}" aria-label="Kelime ${n+1}: ${KWL[f]}" autocomplete="off">`);
 return `${L.length?"":`<p class="prHint">Henüz kelime yok. Her kelimeyi “+ Kelime ekle” ile ayrı satıra girin ya da aşağıdaki “Toplu ekle” kutusuna yapıştırın.</p>`}<div class="prKw" role="table" aria-label="Anahtar kelimeler"><div class="prKwH" role="row">${KWF.map(f=>`<span>${KWL[f]}</span>`).join("")}<span></span></div>${L.map((x,n)=>`<div class="prKwR" role="row">${t(n,"k",x.k,"Kelime")}${s(n,"tur",x.tur)}${s(n,"niyet",x.niyet)}${s(n,"oncelik",x.oncelik)}${s(n,"durum",x.durum)}${t(n,"hacim",x.hacim,"—")}${t(n,"zorluk",x.zorluk,"0–100")}${t(n,"cpc",x.cpc,"—")}${s(n,"guven",x.guven)}<button type="button" class="prDel" data-bkwdel="${n}" ${a} aria-label="Kelime ${n+1} satırını sil" title="Sil">×</button></div>`).join("")}</div>`+
 `<button type="button" class="prAdd" data-bkwadd ${a}>+ Kelime ekle</button><details class="prKwBulk"><summary>Toplu ekle (her satıra bir kelime)</summary><textarea class="control" rows="4" data-bkwbulk aria-label="Toplu kelime ekle: her satıra bir kelime" placeholder="ana konu nedir&#10;ana konu nasıl yapılır"></textarea><button type="button" class="prAdd" data-bkwbulkadd ${a}>Satır olarak ekle</button><p class="prHint">Her satır “Yardımcı” türünde ayrı bir kelime satırı olur; tabloda zaten olan kelime yeniden eklenmez. Tür, niyet ve diğer hücreleri sonra tabloda seçin.</p></details><p class="prHint">Hacim, KD ve TBM yalnız araçtan (Anahtar Kelime Planlayıcı, Semrush, Ahrefs) alınır; tahmin yazılmaz, kaynağı Güven sütununda belirtilir.</p>`}
function kwEdit(id,fn){let S=store(),r=S[id]=S[id]||{},snap=JSON.stringify(r);fn(r);kwSync(r);state[FID]=S;
 if(!commit(id)){let o=store();o[id]=JSON.parse(snap);state[FID]=o;commit(null);refreshField(FID);console.error("Blog anahtar kelimesi saklanamadı: tarayıcı deposu dolu")}}
document.addEventListener("input",e=>{let t=e.target;if(!t.closest||!t.closest(".blBox")||t.dataset.bkw===undefined)return;if(!requireProject()){refreshField(FID);return}
 let id=JSON.parse(t.dataset.r),n=+t.dataset.bkw,f=t.dataset.f;if(!KWF.includes(f))return;kwEdit(id,r=>{let L=r.kw=kwOf(r);L[n]=L[n]||{};if(String(t.value).trim()==="")delete L[n][f];else L[n][f]=t.value})},true);
document.addEventListener("change",e=>{let t=e.target;if(t.matches&&t.matches(".blBox select[data-bkw]"))t.dispatchEvent(new Event("input",{bubbles:true}))},true);
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".blBox button");if(!b||!(b.hasAttribute("data-bkwadd")||b.hasAttribute("data-bkwbulkadd")||b.dataset.bkwdel!==undefined))return;if(!requireProject())return;let id=JSON.parse(b.dataset.r);
 if(b.hasAttribute("data-bkwadd")){kwEdit(id,r=>{r.kw=kwOf(r).concat([{}])});OPEN.add(id);refreshField(FID);let rr=document.querySelectorAll(`.prRec[data-bid="${CSS.escape(id)}"] .prKwR`);if(rr.length)rr[rr.length-1].querySelector("input").focus()}
 else if(b.hasAttribute("data-bkwbulkadd")){let ta=b.parentElement.querySelector("textarea[data-bkwbulk]"),add=String(ta&&ta.value||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean);if(!add.length){if(ta)ta.focus();return}
  kwEdit(id,r=>{let L=r.kw=kwOf(r),have=new Set(L.map(x=>norm(String(x&&x.k||"").trim())));add.forEach(w=>{let n=norm(w);if(!have.has(n)){have.add(n);L.push({k:w,tur:"Yardımcı"})}})});OPEN.add(id);refreshField(FID)}
 else{kwEdit(id,r=>{kwOf(r).splice(+b.dataset.bkwdel,1)});OPEN.add(id);refreshField(FID)}},true);'''

OLD_FILLED = 'function filled(r){return !!r&&Object.values(r).some(v=>String(v||"").trim()!=="")}'
NEW_FILLED = 'function filled(r){return !!r&&Object.entries(r).some(([k,v])=>k==="kw"?kwOf(r).some(x=>x&&String(x.k||"").trim()):String(v||"").trim()!=="")}'

EDITS = [
    (OLD_FILLED, NEW_FILLED + KWBLOCK),
    ('inp(id,"baslik","Başlık","text",g("baslik"),L.baslik)+inp(id,"anahtar","Odak anahtar kelime","text",g("anahtar"),L.anahtar)+',
     'inp(id,"baslik","Başlık","text",g("baslik"),L.baslik)+'),
    ('secs.push(["SEO alanları",',
     'secs.push(["Anahtar kelimeler",inp(id,"anahtar","Odak anahtar kelime","text",g("anahtar"),L.anahtar)+kwTable(id,r)]);\n secs.push(["SEO alanları",'),
    ('inp(id,"yardimci","Yardımcı anahtar kelimeler (her satıra bir kelime)","lines",g("yardimci"))+inp(id,"etiketler",',
     'inp(id,"etiketler",'),
    ('function box(f){let S=store(),', 'function box(f){kwMigAll();let S=store(),'),
    ('["h2","yardimci","etiketler","toc"].forEach(k=>{if(Array.isArray(x[k]))r[k]=x[k].map(String).join("\\n");else if(x[k])r[k]=String(x[k])});',
     '["h2","yardimci","etiketler","toc"].forEach(k=>{if(Array.isArray(x[k]))r[k]=x[k].map(String).join("\\n");else if(x[k])r[k]=String(x[k])});if(Array.isArray(x.kelimeler)){let K=kwIn(x.kelimeler);if(K.length)r.kw=K}'),
    (' if(!commit(null)){let o=JSON.parse(snap);',
     ' Object.values(S).forEach(r=>{if(r&&typeof r==="object"){kwMig(r);kwSync(r)}});\n if(!commit(null)){let o=JSON.parse(snap);'),
    ('["yardimci","etiketler","h2"].forEach(k=>{if(r[k])o[k]=lines(r[k])});',
     '["yardimci","etiketler","h2"].forEach(k=>{if(r[k])o[k]=lines(r[k])});{let kw=kwOut(r);if(kw.length)o.kelimeler=kw}'),
    ('- yardimci (dizi), etiketler (dizi)',
     '- yardimci (dizi), kelimeler (isteğe bağlı dizi: {k, tur, niyet, oncelik, durum}; tur: Odak / Yardımcı / Uzun kuyruk / Marka / Etiket / Negatif; hacim, zorluk ve cpc yazma — yalnız araçtan girilir), etiketler (dizi)'),
]


def apply(t, undo):
    done = MARK in t
    if undo:
        if not done:
            return t, False
        for old, new in reversed(EDITS):
            assert t.count(new) == 1, ("geri alınamadı", new[:80])
            t = t.replace(new, old)
        return t, True
    if done:
        return t, False
    for old, new in EDITS:
        assert t.count(old) == 1, ("tek olmalı", old[:80], t.count(old))
        t = t.replace(old, new)
    return t, True


def main():
    undo = "--undo" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    html = args[0]
    src = open(SRC, encoding="utf-8").read()
    h = open(html, encoding="utf-8").read()
    m = re.search(r'(<script id="v26-blog">\n)(.*?)(\n</script>)', h, re.S)
    assert m and len(re.findall(r'<script id="v26-blog">', h)) == 1, "v26-blog bloğu tek olmalı"
    blk, c1 = apply(m.group(2), undo)
    src2, c2 = apply(src, undo)
    for t in (blk, src2):
        assert "</script" not in t.lower() and "<!--" not in t
    if c1:
        h = h[:m.start(2)] + blk + h[m.end(2):]
        open(html, "w", encoding="utf-8").write(h)
    if c2 and "--html-only" not in sys.argv:
        open(SRC, "w", encoding="utf-8").write(src2)
    print(("geri alındı" if undo else "uygulandı") + " · blok %s · kaynak %s · md5 %s" % (
        "değişti" if c1 else "aynı", "değişti" if c2 else "aynı", hashlib.md5(h.encode("utf-8")).hexdigest()))


main()
