/* 9. Kreatif Tasarım menü alanı — arayüz bağlantıları (2026-12-03). Menü alanı "creative" (AREA), şerit düğmesi MODS'tan
   (data-mod="creative", numara MT_NUM.creative = 9), ≤ 900 px çekmecede #sideCreativeBtn → goArea("creative") (#sidePlanBtn'den
   sonra). Pazarlama promptuna KREATİF TASARIM KURALLARI eklenir (içerik üreten oturum marka çizgisine uysun).
   Kaynak docs/v26/v26-creative.{js,css} → docs/kreatif-tasarim/arayuz_ekle.py */
(function(){
function nav(){if(document.getElementById("sideCreativeBtn"))return;let p=document.getElementById("sidePlanBtn"),ref=p?p.nextElementSibling:(document.getElementById("sideTodoBtn")||document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn"));if(!ref&&!p)return;
 let s=document.createElement("button");s.type="button";s.id="sideCreativeBtn";s.textContent="✎  Kreatif Tasarım";s.onclick=()=>goArea("creative");if(p)p.after(s);else ref.parentNode.insertBefore(s,ref)}
function sync(){let s=document.getElementById("sideCreativeBtn");if(!s)return;let on=!configPage.classList.contains("hidden")&&curArea()==="creative";s.classList.toggle("active",on);s.toggleAttribute("aria-current",on)}
const _ab=areaBtn;areaBtn=function(){let r=_ab.apply(this,arguments);sync();return r};
if(typeof mkMarketingPrompt==="function"){const _mp=mkMarketingPrompt;mkMarketingPrompt=function(){let t=_mp.apply(this,arguments);return t+(typeof ktPrompt==="function"?ktPrompt(ktRuleGroups()):"")}}
nav();sync();if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",()=>{nav();sync()});
})();
