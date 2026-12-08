/* 10. Rakipler menü alanı — arayüz bağlantıları (2026-12-08). Menü alanı "rivals" (AREA), şerit düğmesi MODS'tan (data-mod="rivals",
   numara MT_NUM.rivals = 10), ≤ 900 px çekmecede #sideRivalsBtn → goArea("rivals") (#sideCreativeBtn'den sonra).
   - Pazarlama promptuna RAKİP ANALİZİ VE TAKİBİ eklenir (rakip kuralları önceden pazarlama kurallarındaydı).
   - Ortak Bilgiler kartı: refs'teki Rakipler menüsü alanları (Rakip Listesi) ayrı kartta "Rakipler menüsünden gelen veriler".
   - Eski kayıt uyumu: SEO Denetimi'ndeki rakip seçenekleri au_rival_checks'e taşınır (rvaMig, ocSync sarmalı); Rakip Listesi
     artık Pazarlama Kararları JSON'unda — eski Proje Kararları JSON'u içe aktarılınca içindeki liste boşsa alınır.
   Kaynak docs/v26/v26-rivalmenu.{js,css} → docs/rakipler/arayuz_ekle.py */
(function(){
function nav(){if(document.getElementById("sideRivalsBtn"))return;let p=document.getElementById("sideCreativeBtn")||document.getElementById("sidePlanBtn"),ref=p?null:(document.getElementById("sideTodoBtn")||document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn"));if(!p&&!ref)return;
 let s=document.createElement("button");s.type="button";s.id="sideRivalsBtn";s.textContent="◎  Rakipler";s.onclick=()=>goArea("rivals");if(p)p.after(s);else ref.parentNode.insertBefore(s,ref)}
function sync(){let s=document.getElementById("sideRivalsBtn");if(!s)return;let on=!configPage.classList.contains("hidden")&&curArea()==="rivals";s.classList.toggle("active",on);s.toggleAttribute("aria-current",on)}
const _ab=areaBtn;areaBtn=function(){let r=_ab.apply(this,arguments);sync();return r};
if(typeof mkMarketingPrompt==="function"){const _mp=mkMarketingPrompt;mkMarketingPrompt=function(){let t=_mp.apply(this,arguments);return t+(typeof rvaPrompt==="function"?rvaPrompt(rvaRuleGroups()):"")}}
if(typeof ocSync==="function"){const _os=ocSync;ocSync=function(){try{rvaMig()}catch(e){}return _os.apply(this,arguments)}}
try{rvaMig()}catch(e){}
const inR=id=>{let f=FI[id];return !!f&&AREA(SI[f.section])==="rivals"};
if(typeof ocRefBox==="function"){const _orb=ocRefBox;ocRefBox=function(s){if(!s||!s.refs||!s.refs.some(inR))return _orb.apply(this,arguments);
 let h=_orb({...s,refs:s.refs.filter(id=>!inR(id))}),L=s.refs.filter(inR).map(id=>FI[id]).filter(f=>f&&shown(f)&&f.section!==s.id);if(!L.length)return h;
 return h+`<section class="gCard ocRef rvaRef"><h3>Rakipler menüsünden gelen veriler</h3><p>Bu bölüm aşağıdaki bilgileri Rakipler menüsünden kullanır; burada yeniden girilmez. Değiştirmek için “Düzenle” bağlantısını kullanın.</p><dl class="ocList">${L.map(f=>`<div class="ocRow"><dt>${E(f.label)}<small>Rakipler › ${E(SI[f.section].name)}</small></dt><dd>${ocVal(f)}</dd><button type="button" class="linkBtn" onclick="goToField('${f.section}','${f.id}')">Düzenle →</button></div>`).join("")}</dl></section>`}}
if(typeof exImport==="function"){const _ei=exImport;exImport=function(d,fn){let mv=d&&d.part==="project"&&d.state&&typeof d.state==="object"&&!Array.isArray(d.state)?RVA_MOVED.filter(k=>k in d.state):[],r=_ei.apply(this,arguments);
 if(r&&mv.length){let empty=v=>v===undefined||v===null||String(v).trim()==="",ch=0,nt=d.state.fieldNotes&&typeof d.state.fieldNotes==="object"?d.state.fieldNotes:{};
  mv.forEach(k=>{if(empty(state[k])&&!empty(d.state[k])){state[k]=d.state[k];ch=1;if(typeof nt[k]==="string"&&!(state.fieldNotes&&state.fieldNotes[k])){state.fieldNotes={...(state.fieldNotes||{}),[k]:nt[k]}}}});
  if(ch){save();renderConfig();renderRules()}}return r}}
nav();sync();if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",()=>{nav();sync()});
})();
