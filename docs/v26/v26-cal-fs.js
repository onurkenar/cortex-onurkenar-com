/* Takvim tam ekran (2026-12-30, kullanıcı isteği): takvim kartının sağ üstünde "Tam ekran" düğmesi. Açılınca takvim kartı
   (.cvBox) sayfayı kaplar (html.cvFull) ve tarayıcı destekliyorsa belge tam ekrana alınır; desteklemeyen tarayıcıda (iPhone
   Safari) yalnız kaplama kullanılır. Durum <html> sınıfında durur: görünüm / süzgeç / ay değişince takvim yeniden çizilse de tam
   ekran sürer. Çıkış: aynı düğme, Esc, tarayıcının tam ekrandan çıkışı, bir kayda tıklama ya da başka sayfaya geçiş. Kenar
   çubuğunun tam ekranı (#fsBtn) açıkken girilip çıkılırsa belge tam ekranda kalır. Yalnız görünüm; state ve dışa aktarım
   değişmez. Kaynak docs/v26/v26-cal-fs.{js,css} → docs/v26/takvim_tam_ekran_ekle.py */
(function(){
if(!window.cvEvents||typeof guideHtml!=="function")return;
const H=document.documentElement,CLS="cvFull";
let own=false,pending=false;
const isOn=()=>H.classList.contains(CLS);
const docFs=()=>!!(document.fullscreenElement||document.webkitFullscreenElement);
function parts(){let on=isOn(),t=on?"Tam ekrandan çık":"Tam ekran";return {on,t,tip:on?t+" (Esc)":t,ic:on?FS_IC.off:FS_IC.on}}
function btn(){let p=parts();return `<button type="button" class="cvFsBtn" data-cvfs data-v26="view" aria-pressed="${p.on}" aria-label="${p.t}" title="${p.tip}">${p.ic}</button>`}
function sync(){let b=document.querySelector(".cvBox [data-cvfs]");if(!b)return;let p=parts();b.innerHTML=p.ic;b.setAttribute("aria-pressed",p.on);b.setAttribute("aria-label",p.t);b.title=p.tip}
function focusBtn(){let b=document.querySelector(".cvBox [data-cvfs]");if(b)b.focus({preventScroll:true})}
function enter(){H.classList.add(CLS);sync();
 let f=H.requestFullscreen||H.webkitRequestFullscreen;
 if(docFs()||!f||!(document.fullscreenEnabled||document.webkitFullscreenEnabled))return;
 own=true;try{let p=f.call(H);if(p&&p.catch)p.catch(()=>{own=false})}catch(e){own=false}}
function exit(){if(!isOn())return;H.classList.remove(CLS);sync();
 if(own&&docFs()){try{let p=(document.exitFullscreen||document.webkitExitFullscreen).call(document);if(p&&p.catch)p.catch(()=>{})}catch(e){}}}
/* tarayıcı tam ekrandan çıkınca (Esc) kaplama da kalkar; kayda tıklanarak çıkıldıysa açılan kayıt görünür yere kaydırılır */
function changed(){if(docFs())return;own=false;
 if(isOn()){H.classList.remove(CLS);sync();focusBtn()}
 if(pending){pending=false;setTimeout(()=>{let r=document.activeElement&&document.activeElement.closest&&document.activeElement.closest(".prRec");if(r)r.scrollIntoView({block:"start"})},100)}}
document.addEventListener("fullscreenchange",changed);document.addEventListener("webkitfullscreenchange",changed);
/* window yakalama: takvimin kendi (document) dinleyicisinden önce çalışır */
window.addEventListener("click",e=>{let t=e.target.closest&&e.target.closest(".cvBox [data-cvfs],.cvBox [data-cv],.cvBox [data-cvv],.cvBox [data-cvm]");if(!t)return;
 if(t.hasAttribute("data-cvfs")){e.preventDefault();e.stopPropagation();isOn()?exit():enter();focusBtn();return}
 if(!isOn())return;
 if(t.dataset.cv!==undefined){pending=own&&docFs();exit();return}
 keep()},true);
window.addEventListener("change",e=>{if(isOn()&&e.target.closest&&e.target.closest(".cvBox"))keep()},true);
/* takvim yeniden çizilirken kaydırma yeri ve odak korunur */
function keep(){let box=document.querySelector(".cvBox"),y=box?box.scrollTop:0,a=document.activeElement,sel=null;
 if(a&&a.dataset){if(a.dataset.cvs)sel=`[data-cvs="${a.dataset.cvs}"]`;else if(a.dataset.cvv)sel=`[data-cvv="${a.dataset.cvv}"]`;else if(a.dataset.cvm)sel=`[data-cvm="${a.dataset.cvm}"]`}
 setTimeout(()=>{let b=document.querySelector(".cvBox");if(!b||!isOn())return;b.scrollTop=y;if(sel&&(!document.activeElement||document.activeElement===document.body)){let n=b.querySelector(sel);if(n&&!n.disabled)n.focus({preventScroll:true});else focusBtn()}},0)}
document.addEventListener("keydown",e=>{if(e.key==="Escape"&&isOn()){e.preventDefault();exit();focusBtn()}});
/* odak kaplamanın arkasında kalan sayfaya gitmesin */
document.addEventListener("focusin",e=>{if(!isOn())return;let t=e.target;if(t.closest&&!t.closest(".cvBox")&&t.closest("main,aside,header,#modRail"))focusBtn()});
/* düğme: rehber her çizildiğinde takvim kartına eklenir */
const _g=guideHtml;guideHtml=function(s){let h=_g.apply(this,arguments);if(s&&s.id==="ip_calendar")h=h.replace(/<section class="gCard cvBox"[^>]*>/,m=>m+btn());return h};
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);if(isOn()&&!document.querySelector(".cvBox"))exit();return r};
const _sp=showPage;showPage=function(p){if(p!=="config")exit();return _sp.apply(this,arguments)};
let first=document.querySelector(".cvBox");if(first&&!first.querySelector("[data-cvfs]"))first.insertAdjacentHTML("afterbegin",btn());
})();
