/* Sosyal Paylaşım Kayıtları — anahtar kelime tablosu (2026-12-31, kullanıcı isteği: "Sosyal paylaşım kayıtlarına da anahtar kelime
   tablosu ekle"). Blog ve ürün / hizmet kayıtlarındaki tabloyla aynı hücreler (Kelime, Tür, Niyet, Öncelik, Durum, Hacim, KD, TBM, Güven)
   ve pr* sınıfları (v26-products.css); değer state.ip_posts[id].kw = [{k, tur, niyet, oncelik, durum, hacim, zorluk, cpc, guven}].
   Kayıt formunda "Anahtar kelimeler" bölümü (İçerik planı'ndan sonra), plan dosyasında paylasimlar[].kelimeler, içe aktarımda kelimeler[].
   Olay öznitelikleri data-skw* (ürünlerin data-kw* ve blogun data-bkw* öznitelikleriyle çakışmaz). Kaynak docs/v26/v26-social-kw.js
   → docs/v26/sosyal_kelime_ekle.py */
(function(){
const FID="ip_posts";
if(!FI[FID]||!window.SP)return;
const KW={tur:["Odak","Yardımcı","Uzun kuyruk","Marka","Etiket","Negatif"],niyet:["Bilgi","Ticari","İşlem","Marka"],oncelik:["P1","P2","P3"],durum:["Hedefleniyor","Planlı","Önerilen","Bırakıldı"],guven:["Kesin","Olası","Tahmin"]};
const KWL={k:"Kelime",tur:"Tür",niyet:"Niyet",oncelik:"Öncelik",durum:"Durum",hacim:"Hacim",zorluk:"KD",cpc:"TBM",guven:"Güven"},KWF=Object.keys(KWL);
const has=x=>x&&String(x.k||"").trim();
function kwOf(r){return Array.isArray(r&&r.kw)?r.kw:[]}
function kwIn(L){let o=[],seen=new Set();(Array.isArray(L)?L:[]).forEach(x=>{if(typeof x==="string")x={k:x};if(!x||typeof x!=="object")return;let k=String(x.k||x.kelime||"").trim(),n=norm(k);if(!k||seen.has(n))return;seen.add(n);
 let y={k};["tur","niyet","oncelik","durum","guven"].forEach(f=>{let v=norm(String(x[f]||"").trim()),m=v&&KW[f].find(z=>norm(z)===v);if(m)y[f]=m});["hacim","zorluk","cpc"].forEach(f=>{if(x[f]!=null&&String(x[f]).trim())y[f]=String(x[f]).trim()});o.push(y)});return o}
function kwOut(r){return kwOf(r).filter(has).map(x=>{let y={k:String(x.k).trim()};["tur","niyet","oncelik","durum","guven"].forEach(z=>{if(x[z])y[z]=x[z]});
 ["hacim","zorluk","cpc"].forEach(z=>{let v=String(x[z]||"").replace(/\./g,"").replace(",",".").trim();if(v&&Number.isFinite(+v))y[z]=+v});return y})}
function section(id,r){let L=kwOf(r),a=`data-r='${E(JSON.stringify(id))}'`,c=(f,h)=>`<label class="prKwC"><span class="prKwL" aria-hidden="true">${KWL[f]}</span>${h}</label>`,
 s=(n,f,v)=>c(f,`<select class="control" data-native data-skw="${n}" data-f="${f}" ${a} aria-label="Kelime ${n+1}: ${KWL[f]}"><option value="">—</option>${KW[f].map(x=>`<option${x===v?" selected":""}>${E(x)}</option>`).join("")}</select>`),
 t=(n,f,v,ph)=>c(f,`<input class="control" type="text" data-skw="${n}" data-f="${f}" ${a} value="${E(v||"")}" placeholder="${E(ph)}" aria-label="Kelime ${n+1}: ${KWL[f]}" autocomplete="off">`);
 return `${L.length?"":`<p class="prHint">Henüz kelime yok. Paylaşımın hedeflediği kelimeleri (platform içi arama, başlık ve açıklama metni) “+ Kelime ekle” ile ayrı satıra girin ya da aşağıdaki “Toplu ekle” kutusuna yapıştırın.</p>`}<div class="prKw" role="table" aria-label="Anahtar kelimeler"><div class="prKwH" role="row">${KWF.map(f=>`<span>${KWL[f]}</span>`).join("")}<span></span></div>${L.map((x,n)=>`<div class="prKwR" role="row">${t(n,"k",x.k,"Kelime")}${s(n,"tur",x.tur)}${s(n,"niyet",x.niyet)}${s(n,"oncelik",x.oncelik)}${s(n,"durum",x.durum)}${t(n,"hacim",x.hacim,"—")}${t(n,"zorluk",x.zorluk,"0–100")}${t(n,"cpc",x.cpc,"—")}${s(n,"guven",x.guven)}<button type="button" class="prDel" data-skwdel="${n}" ${a} aria-label="Kelime ${n+1} satırını sil" title="Sil">×</button></div>`).join("")}</div>`+
 `<button type="button" class="prAdd" data-skwadd ${a}>+ Kelime ekle</button><details class="prKwBulk"><summary>Toplu ekle (her satıra bir kelime)</summary><textarea class="control" rows="4" data-skwbulk aria-label="Toplu kelime ekle: her satıra bir kelime" placeholder="ana konu nedir&#10;ana konu nasıl yapılır"></textarea><button type="button" class="prAdd" data-skwbulkadd ${a}>Satır olarak ekle</button><p class="prHint">Her satır “Yardımcı” türünde ayrı bir kelime satırı olur; tabloda zaten olan kelime yeniden eklenmez. Tür, niyet ve diğer hücreleri sonra tabloda seçin.</p></details><p class="prHint">Hacim, KD ve TBM yalnız araçtan (Anahtar Kelime Planlayıcı, Semrush, Ahrefs) alınır; tahmin yazılmaz, kaynağı Güven sütununda belirtilir.</p>`}
function edit(id,fn){let S=SP.store(),r=S[id]=S[id]||{};let L=r.kw=kwOf(r).slice();fn(L);if(L.length)r.kw=L;else delete r.kw;state[FID]=S;
 try{faAuto(FID);save();renderRules();renderProgress()}catch(e){console.error("Paylaşım anahtar kelimesi saklanamadı",e)}}
document.addEventListener("input",e=>{let t=e.target;if(!t.closest||!t.closest(".spBox")||t.dataset.skw===undefined)return;if(!requireProject()){refreshField(FID);return}
 let id=JSON.parse(t.dataset.r),n=+t.dataset.skw,f=t.dataset.f;if(!KWF.includes(f))return;edit(id,L=>{L[n]=Object.assign({},L[n]);if(String(t.value).trim()==="")delete L[n][f];else L[n][f]=t.value})},true);
document.addEventListener("change",e=>{let t=e.target;if(t.matches&&t.matches(".spBox select[data-skw]"))t.dispatchEvent(new Event("input",{bubbles:true}))},true);
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".spBox button");if(!b||!(b.hasAttribute("data-skwadd")||b.hasAttribute("data-skwbulkadd")||b.dataset.skwdel!==undefined))return;if(!requireProject())return;let id=JSON.parse(b.dataset.r);
 if(b.hasAttribute("data-skwadd")){edit(id,L=>L.push({}));SP.open(id);refreshField(FID);let rr=document.querySelectorAll(`.prRec[data-pid="${CSS.escape(id)}"] .prKwR`);if(rr.length)rr[rr.length-1].querySelector("input").focus()}
 else if(b.hasAttribute("data-skwbulkadd")){let ta=b.parentElement.querySelector("textarea[data-skwbulk]"),add=String(ta&&ta.value||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean);if(!add.length){if(ta)ta.focus();return}
  edit(id,L=>{let seen=new Set(L.map(x=>norm(String(x&&x.k||"").trim())));add.forEach(w=>{let n=norm(w);if(!seen.has(n)){seen.add(n);L.push({k:w,tur:"Yardımcı"})}})});SP.open(id);refreshField(FID)}
 else{edit(id,L=>L.splice(+b.dataset.skwdel,1));SP.open(id);refreshField(FID)}},true);
window.SKW={
 section,
 filled:r=>kwOf(r).some(has),
 imp(x,r){let K=kwIn(x.kelimeler);if(K.length)r.kw=K},
 put(o,r){let K=kwOut(r);if(K.length)o.kelimeler=K},
 promptLines:()=>`\n- kelimeler (isteğe bağlı dizi: {k, tur, niyet, oncelik, durum}; tur: ${KW.tur.join(" / ")}; hacim, zorluk ve cpc yazma — yalnız araçtan girilir)`,
 rule(S){let n=0,w=0;Object.values(S).forEach(r=>{let L=kwOf(r).filter(has);if(L.length){n++;w+=L.length}});return n?` Anahtar kelime tablosu: ${n} paylaşımda ${w} kelime; Bırakıldı durumundakiler kullanılmaz, Negatif türündekiler metinde geçmez; hacim, KD ve TBM yalnız araç verisidir.`:""}
};
})();
