/* Etkinlik Kayıtları — anahtar kelime tablosu (2026-12-31, kullanıcı isteği: "Etkinlik kayıtlarına da anahtar kelime
   tablosu ekle"). Blog, sosyal paylaşım ve ürün / hizmet kayıtlarındaki tabloyla aynı hücreler (Kelime, Tür, Niyet, Öncelik, Durum, Hacim,
   KD, TBM, Güven) ve pr* sınıfları (v26-products.css); değer state.ip_events[id].kw = [{k, tur, niyet, oncelik, durum, hacim, zorluk, cpc,
   guven}]. Kayıt formunda "Anahtar kelimeler" bölümü (Program ve içerik'ten sonra; etkinlik sayfası ve duyurular için), plan dosyasında
   etkinlikler.liste[].kelimeler. Etkinliklerde içe aktarma yok. Olay öznitelikleri data-ekw* (data-kw* / data-bkw* / data-ekw* ile
   çakışmaz). Kaynak docs/v26/v26-events-kw.js → docs/v26/etkinlik_kelime_ekle.py */
(function(){
const FID="ip_events_rec",KEY="ip_events";
if(!FI[FID]||!window.ET)return;
const KW={tur:["Odak","Yardımcı","Uzun kuyruk","Marka","Etiket","Negatif"],niyet:["Bilgi","Ticari","İşlem","Marka"],oncelik:["P1","P2","P3"],durum:["Hedefleniyor","Planlı","Önerilen","Bırakıldı"],guven:["Kesin","Olası","Tahmin"]};
const KWL={k:"Kelime",tur:"Tür",niyet:"Niyet",oncelik:"Öncelik",durum:"Durum",hacim:"Hacim",zorluk:"KD",cpc:"TBM",guven:"Güven"},KWF=Object.keys(KWL);
const has=x=>x&&String(x.k||"").trim();
function kwOf(r){return Array.isArray(r&&r.kw)?r.kw:[]}
function kwOut(r){return kwOf(r).filter(has).map(x=>{let y={k:String(x.k).trim()};["tur","niyet","oncelik","durum","guven"].forEach(z=>{if(x[z])y[z]=x[z]});
 ["hacim","zorluk","cpc"].forEach(z=>{let v=String(x[z]||"").replace(/\./g,"").replace(",",".").trim();if(v&&Number.isFinite(+v))y[z]=+v});return y})}
function section(id,r){let L=kwOf(r),a=`data-r='${E(JSON.stringify(id))}'`,c=(f,h)=>`<label class="prKwC"><span class="prKwL" aria-hidden="true">${KWL[f]}</span>${h}</label>`,
 s=(n,f,v)=>c(f,`<select class="control" data-native data-ekw="${n}" data-f="${f}" ${a} aria-label="Kelime ${n+1}: ${KWL[f]}"><option value="">—</option>${KW[f].map(x=>`<option${x===v?" selected":""}>${E(x)}</option>`).join("")}</select>`),
 t=(n,f,v,ph)=>c(f,`<input class="control" type="text" data-ekw="${n}" data-f="${f}" ${a} value="${E(v||"")}" placeholder="${E(ph)}" aria-label="Kelime ${n+1}: ${KWL[f]}" autocomplete="off">`);
 return `${L.length?"":`<p class="prHint">Henüz kelime yok. Etkinlik sayfasının ve duyuruların hedeflediği kelimeleri “+ Kelime ekle” ile ayrı satıra girin ya da aşağıdaki “Toplu ekle” kutusuna yapıştırın.</p>`}<div class="prKw" role="table" aria-label="Anahtar kelimeler"><div class="prKwH" role="row">${KWF.map(f=>`<span>${KWL[f]}</span>`).join("")}<span></span></div>${L.map((x,n)=>`<div class="prKwR" role="row">${t(n,"k",x.k,"Kelime")}${s(n,"tur",x.tur)}${s(n,"niyet",x.niyet)}${s(n,"oncelik",x.oncelik)}${s(n,"durum",x.durum)}${t(n,"hacim",x.hacim,"—")}${t(n,"zorluk",x.zorluk,"0–100")}${t(n,"cpc",x.cpc,"—")}${s(n,"guven",x.guven)}<button type="button" class="prDel" data-ekwdel="${n}" ${a} aria-label="Kelime ${n+1} satırını sil" title="Sil">×</button></div>`).join("")}</div>`+
 `<button type="button" class="prAdd" data-ekwadd ${a}>+ Kelime ekle</button><details class="prKwBulk"><summary>Toplu ekle (her satıra bir kelime)</summary><textarea class="control" rows="4" data-ekwbulk aria-label="Toplu kelime ekle: her satıra bir kelime" placeholder="ana konu nedir&#10;ana konu nasıl yapılır"></textarea><button type="button" class="prAdd" data-ekwbulkadd ${a}>Satır olarak ekle</button><p class="prHint">Her satır “Yardımcı” türünde ayrı bir kelime satırı olur; tabloda zaten olan kelime yeniden eklenmez. Tür, niyet ve diğer hücreleri sonra tabloda seçin.</p></details><p class="prHint">Hacim, KD ve TBM yalnız araçtan (Anahtar Kelime Planlayıcı, Semrush, Ahrefs) alınır; tahmin yazılmaz, kaynağı Güven sütununda belirtilir.</p>`}
function edit(id,fn){let S=ET.store(),r=S[id]=S[id]||{};let L=r.kw=kwOf(r).slice();fn(L);if(L.length)r.kw=L;else delete r.kw;state[KEY]=S;
 try{ET.commit(false)}catch(e){console.error("Etkinlik anahtar kelimesi saklanamadı",e)}}
document.addEventListener("input",e=>{let t=e.target;if(!t.closest||!t.closest(".etBox")||t.dataset.ekw===undefined)return;if(!requireProject()){refreshField(FID);return}
 let id=JSON.parse(t.dataset.r),n=+t.dataset.ekw,f=t.dataset.f;if(!KWF.includes(f))return;edit(id,L=>{L[n]=Object.assign({},L[n]);if(String(t.value).trim()==="")delete L[n][f];else L[n][f]=t.value})},true);
document.addEventListener("change",e=>{let t=e.target;if(t.matches&&t.matches(".etBox select[data-ekw]"))t.dispatchEvent(new Event("input",{bubbles:true}))},true);
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".etBox button");if(!b||!(b.hasAttribute("data-ekwadd")||b.hasAttribute("data-ekwbulkadd")||b.dataset.ekwdel!==undefined))return;if(!requireProject())return;let id=JSON.parse(b.dataset.r);
 if(b.hasAttribute("data-ekwadd")){edit(id,L=>L.push({}));ET.open(id);refreshField(FID);let rr=document.querySelectorAll(`.prRec[data-eid="${CSS.escape(id)}"] .prKwR`);if(rr.length)rr[rr.length-1].querySelector("input").focus()}
 else if(b.hasAttribute("data-ekwbulkadd")){let ta=b.parentElement.querySelector("textarea[data-ekwbulk]"),add=String(ta&&ta.value||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean);if(!add.length){if(ta)ta.focus();return}
  edit(id,L=>{let seen=new Set(L.map(x=>norm(String(x&&x.k||"").trim())));add.forEach(w=>{let n=norm(w);if(!seen.has(n)){seen.add(n);L.push({k:w,tur:"Yardımcı"})}})});ET.open(id);refreshField(FID)}
 else{edit(id,L=>L.splice(+b.dataset.ekwdel,1));ET.open(id);refreshField(FID)}},true);
window.EKW={
 section,
 filled:r=>kwOf(r).some(has),
 put(o,r){let K=kwOut(r);if(K.length)o.kelimeler=K},
 rule(S){let n=0,w=0;Object.values(S).forEach(r=>{let L=kwOf(r).filter(has);if(L.length){n++;w+=L.length}});return n?` Anahtar kelime tablosu: ${n} etkinlikte ${w} kelime; Bırakıldı durumundakiler kullanılmaz, Negatif türündekiler metinde geçmez; hacim, KD ve TBM yalnız araç verisidir.`:""}
};
})();
