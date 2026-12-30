/* Ajan seçilmemiş kararlar (2026-12-01, kullanıcı isteği: "ajan seçilmemiş maddeleri işaretli alanda göster (çelişkilerdeki gibi)").
   Üst şeritte Çelişkiler düğmesinin solunda "Ajan seçilmemiş N" düğmesi ve açılır liste.
   Sayılan: verilmiş ve görünür kararlar (SEO Denetimi hariç — denetim seçimleri kural değildir, ajan almaz),
   kuralına sorumlu ajan yazılmayanlar: (a) karara hiç ajan atanmamış, (b) atanan ajanların hiçbiri projede değil.
   Yalnız görünüm: (b)'de "Projeye ekle" atanmış ajanları projeye ekler (agEnable — faAdd ile aynı yol). */
(function(){
const AR=["brief","common","products","project","marketing","audit","google","meta","ai","creative","rivals","sales","linkedin","dataplan","plan","report"];
let SO=null;const so=()=>{if(!SO){SO={};DATA.sections.forEach((s,i)=>SO[s.id]=i)}return SO};
const ok=()=>typeof projectReady!=="function"||projectReady();
function path(f){let a=AREA(SI[f.section]),n=(window.NAV_NUM&&NAV_NUM.fld&&NAV_NUM.fld[f.id])||"";return (n?n+" ":"")+(AREA_LB[a]||"Kararlar")+" › "+SI[f.section].name+" › "+f.label}
function naList(){let out=[];DATA.fields.forEach(f=>{if(!f||!navF(f)||/^au_/.test(f.id))return;let s=SI[f.section];if(!s||!AR.includes(AREA(s)))return;
  try{if(!shown(f)||!isset(f))return}catch(e){return}
  let L=faGet(f),A=L.map(agGet).filter(Boolean);if(A.some(a=>a.on))return;out.push({f,A})});
 let o=so();return out.sort((x,y)=>AR.indexOf(AREA(SI[x.f.section]))-AR.indexOf(AREA(SI[y.f.section]))||(o[x.f.section]-o[y.f.section]))}
window.naList=naList;
function btn(){let bt=document.getElementById("naBtn"),acts=document.querySelector("header .actions");if(!acts)return null;
 if(!bt){acts.insertAdjacentHTML("afterbegin",`<button class="btn naBtn" id="naBtn" type="button" hidden aria-haspopup="dialog" aria-expanded="false" aria-controls="naMenu" onclick="naToggle()"></button>`);bt=document.getElementById("naBtn")}
 let cf=document.getElementById("grCfBtn");if(cf&&cf.parentNode===acts&&bt.nextElementSibling!==cf)acts.insertBefore(bt,cf);return bt}
function menuHtml(L){let off=L.filter(x=>x.A.length),ids=[...new Set(off.flatMap(x=>x.A.map(a=>a.id)))],g="";
 let h=`<div class="grCfHead"><b>Ajan seçilmemiş kararlar (${L.length})</b><button type="button" class="grCfX" aria-label="Kapat" onclick="naClose()">✕</button></div>
<p class="naIntro">Bu kararlar verildi ama kuralına sorumlu ajan yazılmıyor: karara ajan atanmamış ya da atanan ajan projede değil.${ids.length?` <button type="button" class="linkBtn" onclick="naAdd(${E(JSON.stringify(ids))})">Atanmış ${ids.length} ajanın hepsini projeye ekle</button>`:""}</p>`;
 L.forEach(x=>{let a=AREA(SI[x.f.section]);if(a!==g){h+=(g?`</ol>`:"")+`<div class="naGrp">${E(AREA_LB[a]||"Kararlar")}</div><ol class="grCfList naList">`;g=a}
  h+=`<li><span class="grCfK naK">${x.A.length?"Ajan projede değil":"Ajan atanmamış"}</span><b>${E(path(x.f))}</b>${x.A.length?`<p>Atanan: ${E(x.A.map(a=>a.name).join(", "))}</p>`:`<p>Karardaki “Sorumlu ajan” satırından ajan ekleyin.</p>`}<button type="button" class="linkBtn" onclick="naClose();goToField('${x.f.section}','${x.f.id}')">Karara git →</button>${x.A.length?` <button type="button" class="linkBtn" onclick="naAdd(${E(JSON.stringify(x.A.map(a=>a.id)))})">Projeye ekle</button>`:""}</li>`});
 return h+(g?`</ol>`:"")}
let T=0;function sync(){T=0;let bt=btn();if(!bt)return;let L=ok()?naList():[],n=L.length;bt.hidden=!n;
 bt.innerHTML=`👤 <span class="naTxt">Ajan seçilmemiş</span> <span class="naN">${n}</span>`;bt.setAttribute("aria-label","Ajan seçilmemiş "+n);bt.title=n+" verilmiş kararın kuralında sorumlu ajan yok";
 let m=document.getElementById("naMenu");if(m&&!m.hidden){if(n)m.innerHTML=menuHtml(L);else naClose()}}
const later=()=>{if(!T)T=requestAnimationFrame(sync)};window.naSync=sync;
window.naToggle=function(){let m=document.getElementById("naMenu");if(m&&!m.hidden)return naClose();
 if(!m){document.body.insertAdjacentHTML("beforeend",`<div id="naMenu" class="grCfMenu naMenu" role="dialog" aria-label="Ajan seçilmemiş kararlar" hidden></div>`);m=document.getElementById("naMenu")}
 m.innerHTML=menuHtml(naList());m.hidden=false;let bt=document.getElementById("naBtn"),r=bt.getBoundingClientRect();m.style.top=(r.bottom+8)+"px";m.style.right=Math.max(8,innerWidth-r.right)+"px";bt.setAttribute("aria-expanded","true");m.querySelector("button")?.focus()};
window.naClose=function(){let m=document.getElementById("naMenu");if(m)m.hidden=true;let bt=document.getElementById("naBtn");if(bt)bt.setAttribute("aria-expanded","false")};
window.naAdd=function(ids){if(!requireProject())return;let ch=ids.filter(id=>agEnable(id));if(!ch.length)return;save();
 let L=new Set(DATA.fields.filter(f=>faGet(f).some(id=>ids.includes(id))).map(f=>f.id));
 document.querySelectorAll(".field[data-field-id]").forEach(el=>{let id=el.dataset.fieldId;if(L.has(id)&&typeof refreshField==="function")refreshField(id)});
 renderRules();renderProgress();sync()};
document.addEventListener("keydown",e=>{if(e.key==="Escape"){let m=document.getElementById("naMenu");if(m&&!m.hidden){naClose();document.getElementById("naBtn")?.focus()}}});
document.addEventListener("click",e=>{let m=document.getElementById("naMenu");if(m&&!m.hidden&&!m.contains(e.target)&&!e.target.closest("#naBtn"))naClose()});
["renderProgress","renderRules","renderAgents"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",later);else later();
})();
