/* Yarım kalan maddeler uyarısı ve "Sonra kontrol et" listesi (2026-12-14, kullanıcı isteği: "yarım kalan maddeler için uyarı
   sistemi kur; daha sonra geriye dönüp kontrol etmem için bazı maddelerde kontrol checkbox'ı koy ve bunun için bir liste oluştur.
   Header'da bu listeye ulaşabildiğim bir alan olsun").
   1) Yarım kalan: görünür bir bölümde en az bir karar verilmiş (türetilen kararlar sayılmaz) ama görünür kararlardan biri ya da
      birkaçı verilmemişse bölüm yarım kalmıştır. Ayrıca seçenekli tablolarda (matris) bazı satırları seçilmemiş kararlar ve
      verilmemiş zorunlu kararlar. Üst şeritte "◐ Yarım kalan N" (yalnız N > 0) → liste (eksik kararlar, "Sıradaki eksik karara git",
      "Bu bölüm için uyarma"); sol menüde yarım bölümün sayı rozeti kehribar ve verilmemiş kararlarında ◐; bölüm rehberinin başında
      uyarı kutusu; tüm kararlar görünümünde verilmemiş kararın başlığında "Bekliyor"; matriste boş satırlar kutusu.
      "Uyarma" kaydı state.incOff = {bölüm id: "YYYY-AA-GG"} (yalnız kayıt varken).
   2) Kontrol listesi: her kararın başlığında "Sonra kontrol et" kutusu (data-v26="view": kilitliyken de tıklanır, kayıt
      requireProject ister). Kayıt state.reviewList = {karar id: {d: "YYYY-AA-GG", n?: not}} (yalnız kayıt varken; JSON'da Proje
      Kararları parçası). Üst şeritte her zaman "☑ Kontrol listesi N" → liste (menü numarası ve yolu, şu anki değer, işaretlenme
      tarihi, not, "Karara git", "Kontrol edildi" — listeden çıkarır, "Listeyi temizle"); sol menüde işaretli kararın yanında ⚑.
   Yalnız görünüm ve iş takibi: kurallar, Claude promptu, talimat dosyası, Yapılacaklar ve dışa aktarılan kurallar değişmez.
   Kaynak docs/v26/v26-review.{js,css} → docs/v26/kontrol_listesi_ekle.py. Test kancaları window.incList(), window.rvList(). */
(function(){
if(window.RV_CORE)return;window.RV_CORE=1;
const AR=["brief","common","products","project","marketing","audit","google","meta","ai","creative","rivals","sales","linkedin","dataplan","plan","report"];
const ok=()=>typeof projectReady!=="function"||projectReady();
let SO=null;const so=()=>{if(!SO){SO={};DATA.sections.forEach((s,i)=>SO[s.id]=i)}return SO};
const today=()=>{let d=new Date();return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")};
const trd=d=>/^\d{4}-\d\d-\d\d$/.test(d||"")?d.split("-").reverse().join("."):"";
const fnum=id=>{try{return (typeof window.fieldNum==="function"&&window.fieldNum(id))||""}catch(e){return""}};
const snum=id=>{try{return String((typeof window.secNum==="function"&&window.secNum(id))||"").replace(/\.$/,"")}catch(e){return""}};
const alab=a=>(typeof AREA_LB!=="undefined"&&AREA_LB[a])||"Kararlar";
const vis=f=>{try{return !!f&&navF(f)&&shown(f)}catch(e){return false}};
const got=f=>{try{return !!isset(f)}catch(e){return false}};
const J=x=>E(JSON.stringify(x));
const RW=f=>f.rowsFrom?(f.rows||[]).filter(r=>Array.isArray(state[f.rowsFrom])&&state[f.rowsFrom].includes(r.id)):(f.rows||[]);
function mxGap(f){if(!f||f.type!=="matrix"||f.cols||!got(f))return[];let v=state[f.id];if(!v||typeof v!=="object")return[];
 return RW(f).filter(r=>v[r.id]==null||v[r.id]==="")}
function fpath(f){let s=SI[f.section],n=fnum(f.id);return (n?n+" ":"")+alab(AREA(s))+" › "+s.name+" › "+f.label}
function spath(s){let n=snum(s.id);return (n?n+" ":"")+alab(AREA(s))+" › "+s.name}

/* ---------- 1. Yarım kalan ---------- */
let INC=null;
function compute(){let off=(state.incOff&&typeof state.incOff==="object")?state.incOff:{},by={},sec=[],offL=[],mx=[],req=[];
 if(!ok())return{sec,off:offL,mx,req,n:0,by:{}};
 DATA.fields.forEach(f=>{if(!f||!vis(f))return;let s=SI[f.section];if(!s||!AR.includes(AREA(s)))return;(by[s.id]=by[s.id]||[]).push(f)});
 let part={};
 Object.keys(by).forEach(sid=>{let fs=by[sid],done=fs.filter(got),miss=fs.filter(f=>!got(f));
  fs.forEach(f=>{let g=mxGap(f);if(g.length)mx.push({f,rows:g})});
  if(miss.length&&done.some(f=>!f.derive)){let it={s:SI[sid],fs,done,miss};if(off[sid])offL.push(it);else{sec.push(it);part[sid]=it}}});
 Object.keys(by).forEach(sid=>{if(part[sid]||off[sid])return;by[sid].forEach(f=>{if(f.required&&!got(f))req.push(f)})});
 let o=so(),bs=(a,b)=>AR.indexOf(AREA(a))-AR.indexOf(AREA(b))||(o[a.id]-o[b.id]);
 sec.sort((a,b)=>bs(a.s,b.s));offL.sort((a,b)=>bs(a.s,b.s));mx.sort((a,b)=>bs(SI[a.f.section],SI[b.f.section]));req.sort((a,b)=>bs(SI[a.section],SI[b.section]));
 return{sec,off:offL,mx,req,n:sec.length+mx.length+req.length,part}}
function inc(){if(!INC)INC=compute();return INC}
window.incList=()=>{INC=null;return inc()};
function secHtml(it,offMode){let s=it.s,m=it.miss,first=m[0];
 return `<li><span class="grCfK icK">${it.done.length} / ${it.fs.length} karar verildi</span><b>${E(spath(s))}</b>
<p>Bekleyen: ${m.slice(0,6).map(f=>`<button type="button" class="linkBtn icGo" onclick="icClose();goToField('${s.id}','${f.id}')">${E((fnum(f.id)?fnum(f.id)+" ":"")+f.label)}</button>`).join(", ")}${m.length>6?` <span class="icMore">+${m.length-6} karar daha</span>`:""}</p>
${offMode?`<button type="button" class="linkBtn" onclick="icOff(${J(s.id)},0)">Yeniden uyar</button>`:`<button type="button" class="linkBtn" onclick="icClose();goToField('${s.id}','${first.id}')">Sıradaki eksik karara git →</button> <button type="button" class="linkBtn icMute" onclick="icOff(${J(s.id)},1)">Bu bölüm için uyarma</button>`}</li>`}
function menuHtml(){let I=inc(),h=`<div class="grCfHead"><b>Yarım kalan maddeler (${I.n})</b><button type="button" class="grCfX" aria-label="Kapat" onclick="icClose()">✕</button></div>
<p class="naIntro">Başlanmış ama bitirilmemiş bölümler, bazı satırları seçilmemiş tablolar ve verilmemiş zorunlu kararlar. Bir bölümü bilerek yarım bırakıyorsanız “Bu bölüm için uyarma”yı seçin.</p>`;
 if(!I.n)h+=`<p class="naIntro icNone">Yarım kalan madde yok.</p>`;
 if(I.sec.length)h+=`<div class="naGrp">Yarım kalan bölümler (${I.sec.length})</div><ol class="grCfList icList">${I.sec.map(x=>secHtml(x)).join("")}</ol>`;
 if(I.mx.length)h+=`<div class="naGrp">Boş satırı olan tablolar (${I.mx.length})</div><ol class="grCfList icList">${I.mx.map(x=>`<li><span class="grCfK icK">${x.rows.length} satır seçilmedi</span><b>${E(fpath(x.f))}</b><p>${E(x.rows.map(r=>r.label).join(", "))}</p><button type="button" class="linkBtn" onclick="icClose();goToField('${x.f.section}','${x.f.id}')">Karara git →</button></li>`).join("")}</ol>`;
 if(I.req.length)h+=`<div class="naGrp">Verilmemiş zorunlu kararlar (${I.req.length})</div><ol class="grCfList icList">${I.req.map(f=>`<li><span class="grCfK icK">Zorunlu</span><b>${E(fpath(f))}</b><button type="button" class="linkBtn" onclick="icClose();goToField('${f.section}','${f.id}')">Karara git →</button></li>`).join("")}</ol>`;
 if(I.off.length)h+=`<details class="icOffBox"><summary>Uyarılmayan yarım bölümler (${I.off.length})</summary><ol class="grCfList icList">${I.off.map(x=>secHtml(x,1)).join("")}</ol></details>`;
 return h}
window.icOff=function(sid,on){if(!requireProject())return;let o={...((state.incOff&&typeof state.incOff==="object")?state.incOff:{})};
 if(on)o[sid]=today();else delete o[sid];if(Object.keys(o).length)state.incOff=o;else delete state.incOff;save();INC=null;sync(true)};
window.icToggle=function(){let m=document.getElementById("icMenu");if(m&&!m.hidden)return icClose();
 if(!m){document.body.insertAdjacentHTML("beforeend",`<div id="icMenu" class="grCfMenu icMenu" role="dialog" aria-label="Yarım kalan maddeler" hidden></div>`);m=document.getElementById("icMenu")}
 INC=null;m.innerHTML=menuHtml();m.hidden=false;place(m,"icBtn");m.querySelector("button")?.focus()};
window.icClose=function(){let m=document.getElementById("icMenu");if(m)m.hidden=true;document.getElementById("icBtn")?.setAttribute("aria-expanded","false")};

/* ---------- 2. Kontrol listesi ---------- */
function rv(){let r=state.reviewList;return r&&typeof r==="object"&&!Array.isArray(r)?r:{}}
function rvSet(r){if(Object.keys(r).length)state.reviewList=r;else delete state.reviewList;save()}
window.rvList=()=>{let r=rv(),o=so();return Object.keys(r).map(id=>({id,f:FI[id]||null,...r[id]})).sort((a,b)=>{
 if(!a.f||!b.f)return a.f?-1:b.f?1:0;let x=SI[a.f.section],y=SI[b.f.section];return AR.indexOf(AREA(x))-AR.indexOf(AREA(y))||(o[x.id]-o[y.id])||DATA.fields.indexOf(a.f)-DATA.fields.indexOf(b.f)})};
window.rvToggle=function(id,ev){if(ev){ev.preventDefault();ev.stopPropagation()}if(!requireProject())return;let r={...rv()};
 if(r[id])delete r[id];else r[id]={d:today()};rvSet(r);sync(true)};
window.rvNote=function(id,v){let r={...rv()};if(!r[id])return;let t=String(v||"").trim().slice(0,500);r[id]={...r[id]};if(t)r[id].n=t;else delete r[id].n;rvSet(r)};
window.rvDone=function(id){let r={...rv()};delete r[id];rvSet(r);sync(true)};
window.rvClear=function(){if(!Object.keys(rv()).length)return;if(!confirm("Kontrol listesindeki bütün işaretler kaldırılsın mı?"))return;rvSet({});sync(true)};
function valTxt(f){try{if(!got(f))return"Karar verilmedi";let d=document.createElement("div");d.innerHTML=ocVal(f);let t=d.textContent.replace(/\s+/g," ").trim();return t.length>160?t.slice(0,157)+"…":t}catch(e){return""}}
function rvHtml(){let L=rvList(),h=`<div class="grCfHead"><b>Kontrol listesi (${L.length})</b><button type="button" class="grCfX" aria-label="Kapat" onclick="rvClose()">✕</button></div>`;
 if(!L.length)return h+`<p class="naIntro">Listede madde yok. Sonra dönüp bakmak istediğiniz bir kararın başlığındaki <b>“Sonra kontrol et”</b> kutusunu işaretleyin; karar burada listelenir.</p>`;
 h+=`<p class="naIntro">Sonra dönüp bakmak için işaretlediğiniz kararlar. Kontrol ettiğiniz maddeyi “Kontrol edildi” ile listeden çıkarın. <button type="button" class="linkBtn" onclick="rvClear()">Listeyi temizle</button></p><ol class="grCfList rvList">`;
 L.forEach(x=>{if(!x.f){h+=`<li><span class="grCfK rvK">Karar artık yok</span><b>${E(x.id)}</b><button type="button" class="linkBtn" onclick="rvDone(${J(x.id)})">Listeden çıkar</button></li>`;return}
  let f=x.f,hid=!vis(f);
  h+=`<li><span class="grCfK rvK">${E(trd(x.d)?trd(x.d)+" tarihinde işaretlendi":"İşaretlendi")}</span>${hid?` <span class="grCfK icK">Koşulu kapalı — şu an görünmüyor</span>`:""}<b>${E(fpath(f))}</b>
<p class="rvVal">${E(valTxt(f))}</p>
<label class="rvNoteL"><span>Not</span><input type="text" class="rvNoteIn" maxlength="500" value="${E(x.n||"")}" placeholder="Neyi kontrol edeceksiniz? (isteğe bağlı)" onchange="rvNote(${J(x.id)},this.value)"></label>
<button type="button" class="linkBtn" onclick="rvClose();goToField('${f.section}','${f.id}')">Karara git →</button> <button type="button" class="linkBtn rvOk" onclick="rvDone(${J(x.id)})">✓ Kontrol edildi</button></li>`});
 return h+`</ol>`}
window.rvOpen=function(){let m=document.getElementById("rvMenu");if(m&&!m.hidden)return rvClose();
 if(!m){document.body.insertAdjacentHTML("beforeend",`<div id="rvMenu" class="grCfMenu rvMenu" role="dialog" aria-label="Kontrol listesi" hidden></div>`);m=document.getElementById("rvMenu")}
 m.innerHTML=rvHtml();m.hidden=false;place(m,"rvBtn");m.querySelector("button")?.focus()};
window.rvClose=function(){let m=document.getElementById("rvMenu");if(m)m.hidden=true;document.getElementById("rvBtn")?.setAttribute("aria-expanded","false")};

/* ---------- Ortak: üst şerit, menü, alanlar ---------- */
function place(m,bid){let bt=document.getElementById(bid);if(!bt)return;let r=bt.getBoundingClientRect();m.style.top=(r.bottom+8)+"px";m.style.right=Math.max(8,innerWidth-r.right)+"px";bt.setAttribute("aria-expanded","true")}
function btns(){let acts=document.querySelector("header .actions");if(!acts)return null;
 let ic=document.getElementById("icBtn"),rb=document.getElementById("rvBtn");
 if(!ic){acts.insertAdjacentHTML("afterbegin",`<button class="btn icBtn" id="icBtn" type="button" hidden aria-haspopup="dialog" aria-expanded="false" aria-controls="icMenu" onclick="icToggle()"></button>`);ic=document.getElementById("icBtn")}
 if(!rb){acts.insertAdjacentHTML("afterbegin",`<button class="btn rvBtn" id="rvBtn" type="button" hidden aria-haspopup="dialog" aria-expanded="false" aria-controls="rvMenu" onclick="rvOpen()"></button>`);rb=document.getElementById("rvBtn")}
 let ref=["mrBtn","naBtn","grCfBtn"].map(i=>document.getElementById(i)).find(b=>b&&b.parentNode===acts);
 if(ref){if(ic.nextElementSibling!==ref)acts.insertBefore(ic,ref);if(rb.nextElementSibling!==ic)acts.insertBefore(rb,ic)}
 return{ic,rb}}
function side(){if(typeof sideNav==="undefined"||!sideNav)return;let I=inc(),r=rv();
 sideNav.querySelectorAll(".menuSection[data-section]").forEach(el=>{let it=I.part&&I.part[el.dataset.section];el.classList.toggle("icPart",!!it);
  let b=el.querySelector(".menuBadge");if(b){if(it)b.title=`Yarım kaldı: ${it.done.length} / ${it.fs.length} karar verildi`;else if(b.title&&/^Yarım kaldı/.test(b.title))b.removeAttribute("title")}});
 sideNav.querySelectorAll(".subItem[data-fid]").forEach(b=>b.classList.toggle("rvOn",!!r[b.dataset.fid]))}
const rvBox=id=>{let on=!!rv()[id];return `<button type="button" class="rvChk${on?" on":""}" data-v26="view" data-rv="${E(id)}" role="checkbox" aria-checked="${on}" onclick="rvToggle('${E(id)}',event)" title="${on?"Kontrol listesinden çıkar":"Sonra dönüp kontrol etmek için listeye ekle"}"><span aria-hidden="true">${on?"☑":"☐"}</span>${on?"Kontrol listesinde":"Sonra kontrol et"}</button>`};
function deco(){let fb=document.getElementById("fieldBox");if(!fb)return;let I=inc(),r=rv();
 fb.querySelectorAll(".field[data-field-id]").forEach(el=>{let id=el.dataset.fieldId,f=FI[id];if(!f)return;let h=el.querySelector(":scope>h2");if(!h)return;
  let b=h.querySelector(":scope>.rvChk"),on=!!r[id];
  if(!b||b.classList.contains("on")!==on){if(b)b.remove();let wi=h.querySelector(":scope>.wiBtn");if(wi)wi.insertAdjacentHTML("beforebegin",rvBox(id));else h.insertAdjacentHTML("beforeend",rvBox(id))}
  let part=I.part&&I.part[f.section],wait=!!part&&!got(f),c=h.querySelector(":scope>.icWait");
  if(wait&&!c)h.querySelector(":scope>.rvChk").insertAdjacentHTML("beforebegin",`<span class="icWait" title="Bu bölüm yarım kaldı; bu karar henüz verilmedi">◐ Bekliyor</span>`);else if(!wait&&c)c.remove();
  let g=I.mx.find(x=>x.f.id===id),t=g?`◐ Yarım kaldı: ${g.rows.length} satırda seçim yapılmadı — ${g.rows.map(x=>x.label).join(", ")}.`:"",box=el.querySelector(":scope>.icMx");
  if(t&&!box)h.insertAdjacentHTML("afterend",`<p class="icMx" role="note">${E(t)}</p>`);else if(!t&&box)box.remove();else if(box&&box.textContent!==t)box.textContent=t});
}
let T=0;function sync(force){T=0;INC=null;let B=btns();if(!B)return;let rd=ok(),I=inc(),n=rd?I.n:0,k=Object.keys(rv()).length;
 B.ic.hidden=!n;B.ic.innerHTML=`◐ <span class="icTxt">Yarım kalan</span> <span class="icN">${n}</span>`;B.ic.title=`${n} yarım kalan madde: bölüm, tablo ya da zorunlu karar`;B.ic.setAttribute("aria-label",`Yarım kalan maddeler: ${n}`);
 B.rb.hidden=!rd;B.rb.innerHTML=`☑ <span class="rvTxt">Kontrol listesi</span> <span class="rvN${k?"":" zero"}">${k}</span>`;B.rb.title=k?`Sonra kontrol etmek için işaretlenen ${k} karar`:"Kontrol listesi — kararların başlığındaki “Sonra kontrol et” kutusuyla madde ekleyin";B.rb.setAttribute("aria-label",`Kontrol listesi: ${k} madde`);
 let m=document.getElementById("icMenu");if(m&&!m.hidden){if(n||I.off.length){let st=m.scrollTop;m.innerHTML=menuHtml();m.scrollTop=st}else icClose()}
 let rm=document.getElementById("rvMenu");if(rm&&!rm.hidden&&!(document.activeElement&&rm.contains(document.activeElement)&&document.activeElement.tagName==="INPUT")){let st=rm.scrollTop;rm.innerHTML=rvHtml();rm.scrollTop=st}
 side();deco()}
const later=()=>{if(!T)T=requestAnimationFrame(()=>sync())};window.rvSync=()=>sync(true);
/* Bölüm rehberinin başında uyarı kutusu */
if(typeof guideHtml==="function"){const _g=guideHtml;guideHtml=function(s){let h=_g.apply(this,arguments);try{if(!s||!ok())return h;INC=null;let it=inc().part[s.id];if(!it)return h;let m=it.miss,first=m[0];
 return `<div class="icBanner" role="note"><b>◐ Bu bölüm yarım kaldı</b> — ${it.done.length} / ${it.fs.length} karar verildi, ${m.length} karar bekliyor: ${E(m.slice(0,5).map(f=>f.label).join(", "))}${m.length>5?` ve ${m.length-5} karar daha`:""}. <button type="button" class="linkBtn" data-v26="view" onclick="goToField('${s.id}','${first.id}')">Sıradaki eksik karara git →</button> <button type="button" class="linkBtn icMute" data-v26="view" onclick="icOff(${J(s.id)},1)">Bu bölüm için uyarma</button></div>`+h}catch(e){return h}}}
["renderProgress","renderRules","renderSideNav"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});
document.addEventListener("keydown",e=>{if(e.key!=="Escape")return;[["icMenu","icBtn",icClose],["rvMenu","rvBtn",rvClose]].forEach(([m,b,c])=>{let el=document.getElementById(m);if(el&&!el.hidden){c();document.getElementById(b)?.focus()}})});
document.addEventListener("click",e=>{[["icMenu","#icBtn",icClose],["rvMenu","#rvBtn",rvClose]].forEach(([m,b,c])=>{let el=document.getElementById(m);if(el&&!el.hidden&&!el.contains(e.target)&&!e.target.closest(b)&&!e.target.closest(".rvChk"))c()})});
function attach(){let fb=document.getElementById("fieldBox");if(fb)new MutationObserver(later).observe(fb,{childList:true,subtree:true});later()}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",attach);else attach();
})();
