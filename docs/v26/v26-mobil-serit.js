/* V26 dar ekranda üst şerit (2026-12-30): sayaç satırının taşma / kaydırma durumunu sınıfla bildirir (görünüm CSS'te)
   ve klavye odağı sabit düğmelerin altında kalan sayacı görünür yere kaydırır. Kaynak: docs/v26/v26-mobil-serit.js */
(function(){
const A=document.querySelector("header .actions");if(!A)return;
const mq=window.matchMedia("(max-width:900px)"),PAY=24;let raf=0;
function upd(){raf=0;
const mb=document.getElementById("moreBtn"),cm=document.getElementById("copyMaster"),on=!!(mq.matches&&mb&&cm&&A.scrollWidth>A.clientWidth+1);
if(on){const g=parseFloat(getComputedStyle(A).columnGap)||0;A.style.setProperty("--mtG",g+"px");A.style.setProperty("--mtC",cm.offsetWidth+"px");A.style.setProperty("--mtP",(mb.offsetWidth+g+cm.offsetWidth)+"px")}
A.classList.toggle("mtTas",on);A.classList.toggle("mtSol",on&&A.scrollLeft>1);A.classList.toggle("mtSag",on&&A.scrollLeft<A.scrollWidth-A.clientWidth-1)}
function plan(){if(!raf)raf=requestAnimationFrame(upd)}
function odak(t){
const mb=document.getElementById("moreBtn");
if(!A.classList.contains("mtTas")||!mb||t===mb||t.id==="copyMaster"||t.parentNode!==A||!t.matches(":focus-visible"))return;
const sol=A.getBoundingClientRect().left+PAY,sag=mb.getBoundingClientRect().left-PAY,r=t.getBoundingClientRect();
if(r.right>sag)A.scrollLeft+=Math.ceil(r.right-sag);else if(r.left<sol)A.scrollLeft-=Math.ceil(sol-r.left)}
A.addEventListener("focusin",e=>requestAnimationFrame(()=>odak(e.target)));
A.addEventListener("scroll",plan,{passive:true});
window.addEventListener("resize",plan);
new MutationObserver(plan).observe(A,{subtree:true,childList:true,characterData:true,attributes:true,attributeFilter:["hidden"]});
if(window.ResizeObserver)new ResizeObserver(plan).observe(A);
if(document.fonts)document.fonts.ready.then(plan);
plan();
})();
