/* 11. Satış İstihbaratı menü alanı — arayüz bağlantıları (2026-12-10). Menü alanı "sales" (AREA), şerit düğmesi MODS'tan
   (data-mod="sales", numara MT_NUM.sales = 11), ≤ 900 px çekmecede #sideSalesBtn → goArea("sales") (#sideRivalsBtn'den sonra).
   - Pazarlama promptuna SATIŞ İSTİHBARATI VE DIŞA DÖNÜK SATIŞ eklenir.
   - Eski kayıt uyumu: Şirket Veri Tabanı ve B2B Dizin Profilleri Ortak Bilgiler'den taşındı (artık Pazarlama Kararları JSON'unda) —
     eski Proje Kararları JSON'u içe aktarılınca içindeki değer boşsa alınır.
   Kaynak docs/v26/v26-salesmenu.js → docs/satis-istihbarati/arayuz_ekle.py */
(function(){
function nav(){if(document.getElementById("sideSalesBtn"))return;let p=document.getElementById("sideRivalsBtn")||document.getElementById("sideCreativeBtn"),ref=p?null:(document.getElementById("sideTodoBtn")||document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn"));if(!p&&!ref)return;
 let s=document.createElement("button");s.type="button";s.id="sideSalesBtn";s.textContent="➜  Satış İstihbaratı";s.onclick=()=>goArea("sales");if(p)p.after(s);else ref.parentNode.insertBefore(s,ref)}
function sync(){let s=document.getElementById("sideSalesBtn");if(!s)return;let on=!configPage.classList.contains("hidden")&&curArea()==="sales";s.classList.toggle("active",on);s.toggleAttribute("aria-current",on)}
const _ab=areaBtn;areaBtn=function(){let r=_ab.apply(this,arguments);sync();return r};
if(typeof mkMarketingPrompt==="function"){const _mp=mkMarketingPrompt;mkMarketingPrompt=function(){let t=_mp.apply(this,arguments);return t+(typeof salPrompt==="function"?salPrompt(salRuleGroups()):"")}}
if(typeof exImport==="function"){const _ei=exImport;exImport=function(d,fn){let mv=d&&d.part==="project"&&d.state&&typeof d.state==="object"&&!Array.isArray(d.state)?SAL_MOVED.filter(k=>k in d.state):[],r=_ei.apply(this,arguments);
 if(r&&mv.length){let empty=v=>v===undefined||v===null||(typeof v==="object"?!Object.keys(v).length:String(v).trim()===""),ch=0;mv.forEach(k=>{if(empty(state[k])&&!empty(d.state[k])){state[k]=d.state[k];ch=1}});if(ch){save();renderConfig();renderRules()}}return r}}
nav();sync();if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",()=>{nav();sync()});
})();
