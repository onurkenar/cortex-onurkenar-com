/* Performans — sol menüyü gereksiz çizmeme (2026-12-19). Yalnız çizim zamanı değişir; menünün DOM'u, kurallar, promptlar, state ve
   JSON aynıdır. renderSideNav, menünün bağlı olduğu hiçbir şey değişmediyse (state, açık / etkin bölüm, menü alanı, dashboard, tembel
   veri) menüyü yeniden kurmaz; yalnız etkin karar değiştiyse "active" sınıfını taşır. Arama kullanılınca, grup elle açılıp kapatılınca
   (.ngHead) ya da menü boşsa sonraki çizim tamdır. Sarmalayıcı en dışta olmalı (v26-area-dash da renderSideNav'ı sarar) — bu yüzden
   DOMContentLoaded'da kurulur. window.navDirty() bir sonraki çizimi tam yaptırır: menüye state dışında bir şeye bağlı yeni bir öğe
   ekleyen betik o şey değişince bunu çağırmalı. Toplu prompt kartının boyutu v26-fieldtools'taki stvSync kancasıyla düzelir (kart
   çizilmeden önce state imzası denetlenir; boyut bir çizim geriden gelmez). Kurulum docs/v26/perf_menu_ekle.py. */
(function(){
let SIG=null,AF=null,DIRTY=true;
window.navDirty=function(){DIRTY=true};
function navSig(){try{let d=typeof window.adState==="function"?window.adState():null;
 return JSON.stringify(state)+"|"+openSection+"|"+active+"|"+curArea()+"|"+(window.WPC_PEND?1:0)+"|"+(d&&d.on?d.area:"")}catch(e){return null}}
function wrapNav(){if(typeof renderSideNav!=="function"||typeof sideNav==="undefined"||!sideNav)return;const _r=renderSideNav;
 renderSideNav=function(){let s=navSig(),q=typeof sideSearchInput!=="undefined"&&sideSearchInput&&sideSearchInput.value;
  if(!DIRTY&&s!==null&&s===SIG&&!q&&!sideNav.classList.contains("searching")&&sideNav.firstElementChild){
   if(activeFieldId!==AF){sideNav.querySelectorAll(".subItem.active").forEach(b=>b.classList.remove("active"));
    if(activeFieldId)sideNav.querySelectorAll('.subItem[data-fid="'+CSS.escape(activeFieldId)+'"]').forEach(b=>b.classList.add("active"));AF=activeFieldId}
   return}
  let r=_r.apply(this,arguments);SIG=q?null:s;AF=activeFieldId;DIRTY=false;return r};
 /* arama öğelere satır içi görünürlük yazar: silinse de sonraki çizim tam */
 if(typeof sideSearchInput!=="undefined"&&sideSearchInput&&typeof sideSearchInput.oninput==="function"){const _oi=sideSearchInput.oninput;sideSearchInput.oninput=function(){DIRTY=true;return _oi.apply(this,arguments)}}
 sideNav.addEventListener("click",e=>{if(e.target.closest&&e.target.closest(".ngHead"))DIRTY=true},true)}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",wrapNav);else wrapNav();
})();
