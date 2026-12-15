/* 00. Proje menü alanı (2026-12-15, kullanıcı isteği: "00. Proje isminde bir ana kategori … 1. Ortak Bilgiler menüsünün üstünde,
   en fazla 10 madde … diğer maddelerin kararları çoğu zaman bu 10 maddeye bakılarak verilecek"). Veri: bölüm project_brief
   "Proje Özü" (nav:"brief", KIND project) — docs/proje-ozu/ozu_ekle.py. Bu blok yalnız görünüm:
   - ≤ 900 px çekmecede #sideBriefBtn ("Proje", Ortak Bilgiler'in üstünde) → goArea("brief"); etkin alanda active.
   - Sol menü başlık şeridindeki geri düğmesi 00. Proje'de "Kararlar menüsü →" olur (goArea("project")).
   - Proje Özü kararlarında "Bu madde N kararı etkiler" satırı (.bfImpact): showIf / recommend ile bu alana bağlı görünür ya da
     gizli bütün kararlar, menü alanına göre sayılır; "Göster" listeyi açar (karar adına tıklayınca o karara gider).
   - Ortak Bilgiler kartı (ocRefBox): refs'teki 00. Proje alanları ayrı "Proje menüsünden gelen veriler" kartında.
   - Açılış: proje hazırsa Proje Özü rehberi açılır (Dashboard yerine; kullanıcı kararı 2026-12-15).
   Kaynak docs/proje-ozu/v26-brief.{js,css} → docs/proje-ozu/ozu_kod.py */
(function(){
if(typeof goArea!=="function"||typeof SI==="undefined")return;
const SID="project_brief",isB=s=>!!s&&AREA(s)==="brief";
/* çekmece düğmesi */
function nav(){if(document.getElementById("sideBriefBtn"))return;let ref=document.getElementById("sideCommonBtn");if(!ref)return;
 let b=document.createElement("button");b.type="button";b.id="sideBriefBtn";b.textContent="◉  Proje";b.onclick=()=>goArea("brief");ref.parentNode.insertBefore(b,ref)}
function sync(){let b=document.getElementById("sideBriefBtn");if(!b)return;let on=!configPage.classList.contains("hidden")&&curArea()==="brief";b.classList.toggle("active",on);b.toggleAttribute("aria-current",on)}
const _ab=areaBtn;areaBtn=function(){let r=_ab.apply(this,arguments);sync();return r};
/* başlık şeridi */
const _rsn=renderSideNav;renderSideNav=function(){let r=_rsn.apply(this,arguments);try{if(curArea()==="brief"){let k=sideNav.querySelector(":scope>.areaBand .linkBtn");if(k){k.textContent="Kararlar menüsü →";k.setAttribute("onclick","goArea('project')")}}}catch(e){}return r};
/* etki satırı: bu alana bağlı kararlar */
let DEP=null;
function deps(){if(DEP)return DEP;DEP={};const add=(src,f,k)=>{if(!src)return;let o=DEP[src]=DEP[src]||{};o[f.id]=o[f.id]||new Set();o[f.id].add(k)};
 F.forEach(f=>{(f.showIf||[]).forEach(c=>add(c.field,f,"k"));let r=f.recommend;(Array.isArray(r)?r:r?[r]:[]).forEach(x=>add(x&&x.field,f,"o"));
  if(f.derive&&f.derive.from)add(f.derive.from,f,"t")});return DEP}
const lbA=a=>a==="project"?"Kararlar":(AREA_LB[a]||a);
function impHtml(fid){let d=deps()[fid];if(!d)return "";let ids=Object.keys(d).filter(id=>FI[id]&&id!==fid);if(!ids.length)return "";
 let by={},nk=0,no=0;ids.forEach(id=>{let a=AREA(SI[FI[id].section]);(by[a]=by[a]||[]).push(id);if(d[id].has("k"))nk++;if(d[id].has("o")||d[id].has("t"))no++});
 let ord=Object.keys(by).sort((x,y)=>{let M=window.MT_NUM||{},o=k=>M[k]!=null?+M[k]:99;return o(x)-o(y)});
 let chips=ord.map(a=>`<span class="bfChip">${E(lbA(a))} <b>${by[a].length}</b></span>`).join("");
 let list=ord.map(a=>`<li><b>${E(lbA(a))}</b>${by[a].map(id=>{let f=FI[id],n=(window.NAV_NUM&&NAV_NUM.fld&&NAV_NUM.fld[id])||"";return `<button type="button" class="linkBtn" data-v26="view" onclick="goToField('${E(f.section)}','${E(id)}')">${E((n?n+" ":"")+SI[f.section].name+" › "+f.label)}</button>`}).join("")}</li>`).join("");
 let why=[nk?`${nk} karar bu seçime göre açılır / kapanır`:"",no?`${no} karar için öneri üretir`:""].filter(Boolean).join(", ");
 return `<details class="bfImpact" data-v26="view"><summary data-v26="view"><span class="bfT">Bu madde <b>${ids.length}</b> kararı etkiler</span>${chips}<span class="bfWhy">${E(why)}</span><span class="bfMore">Göster</span></summary><ul>${list}</ul></details>`}
function decorate(){if(typeof fieldBox==="undefined"||!fieldBox||!isB(SI[active]))return;
 fieldBox.querySelectorAll(".field[data-field-id]").forEach(el=>{if(el.querySelector(":scope>.bfImpact"))return;let h=impHtml(el.dataset.fieldId);if(!h)return;let h2=el.querySelector(":scope>h2");if(h2)h2.insertAdjacentHTML("afterend",h)})}
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{decorate()}catch(e){console.error("bfImpact",e)}return r};
if(typeof refreshField==="function"){const _rx=refreshField;refreshField=function(){let r=_rx.apply(this,arguments);try{decorate()}catch(e){}return r}}
/* Ortak Bilgiler kartı: refs'teki 00. Proje alanları (İş Modeli, Hizmet Coğrafyası) ayrı kartta, Ortak Bilgiler kartından önce */
const inB=id=>{let f=FI[id];return !!f&&isB(SI[f.section])};
if(typeof ocRefBox==="function"){const _orb=ocRefBox;ocRefBox=function(s){if(!s||!s.refs||!s.refs.some(inB))return _orb.apply(this,arguments);
 let h=_orb.call(this,{...s,refs:s.refs.filter(id=>!inB(id))}),L=s.refs.filter(inB).map(id=>FI[id]).filter(f=>f&&shown(f)&&f.section!==s.id);if(!L.length)return h;
 return `<section class="gCard ocRef bfRef"><h3>Proje menüsünden gelen veriler</h3><p>Bu bölüm aşağıdaki bilgileri Proje › Proje Özü'nden kullanır; burada yeniden girilmez. Değiştirmek için “Düzenle” bağlantısını kullanın.</p><dl class="ocList">${L.map(f=>`<div class="ocRow"><dt>${E(f.label)}<small>Proje › ${E(SI[f.section].name)}</small></dt><dd>${ocVal(f)}</dd><button type="button" class="linkBtn" onclick="goToField('${f.section}','${f.id}')">Düzenle →</button></div>`).join("")}</dl></section>`+h}}
window.BF={deps,impHtml};
nav();sync();
/* açılış: proje hazırsa Proje Özü (rehber) */
try{if(typeof projectReady==="function"&&projectReady()&&SI[SID])goStep(SID)}catch(e){console.error("brief start",e)}
})();
