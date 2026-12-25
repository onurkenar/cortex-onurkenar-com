/* Seçimde sayfa zıplaması (2026-12-23). Karar kartına tıklayınca bölüm yeniden çizilir; v26-design-library'deki setv sarmalayıcısı
   tıklanan kartı yerinde tutmak için konumunu çizimden hemen sonra ölçüp scrollBy yapıyordu. Kartın üstündeki kutuların bir kısmı
   (toplu prompt kartı .ftBulk, sade dil kutusu .sdBox, prompt kutusu .ftPr, rvChk, wiBtn) 50–100 ms sonra eşzamansız eklendiği için
   ölçü geçici, kısa sayfaya göreydi: kart 200–550 px kayıyor, altta kalan kararlarda ara karede sayfa ~2000 px zıplıyordu.
   Bu blok tıklanan öğeyi (yoksa kararını) tıklama anındaki ekran konumunda tutar: eklemeler bitene kadar her karede boyamadan önce
   farkı scrollBy ile kapatır — requestAnimationFrame'de, #fieldBox'a her eklemeden hemen sonra MutationObserver'da (mikro görev:
   ekleme bir görevde, rAF'te ya da ResizeObserver'da olsun boyamadan önce çalışır; Firefox ve WebKit'te ResizeObserver tek başına
   bir kare geç kalıyordu) ve #fieldBox boyu değişince ResizeObserver'da. Kullanıcı kendisi kaydırırsa (tekerlek, dokunma, kaydırma tuşu, başka yere
   basma), kod bilerek başka yere götürürse (scrollTo / scrollIntoView) ya da bölüm / görünüm / sayfa değişirse bırakır.
   Bekleme evresi (2026-12-25): hızlı evre bitince (≈ 0,6 sn) döngü durur ama tutma sürer — #fieldBox'ta değişiklik oldukça
   (MutationObserver / ResizeObserver, boyamadan önce) düzeltir; kutu 800 ms sessiz kalınca ya da 8 sn dolunca bırakır. Sade Dil terim
   işaretlemesi bölümü boşta yukarıdan aşağı ~1–4 sn işler; WebKit'te bir terimi <span>'a almak satır kırılımını değiştirebildiği için
   (ör. Yazı Tipi Kaynağı açıklaması 2 → 3 satır) tıklanan kartın üstü ~650 ms sonra 17 px uzuyor, kart kayıyordu. Bu evrede kaydırma
   konumu son bırakılandan farklıysa (kaydırma çubuğu, Tab, tarayıcının kaydırma çapası) düzeltmez, bırakır.
   Yalnız kaydırma konumunu düzeltir; seçim, kural ve prompt çıktısı değişmez. Kurulum docs/v26/tik_sabit_ekle.py (--undo). */
(function(){
const FB=()=>document.getElementById("fieldBox");
let P=null,RAF=0,IT=0;
const ctx=()=>[typeof active!=="undefined"?active:"",typeof activeFieldId!=="undefined"?activeFieldId:"",typeof showAll!=="undefined"?showAll:"",document.body.className.includes("sectionGuide")];
const same=(a,b)=>a.every((x,i)=>x===b[i]);
function sig(el){let oc=el.getAttribute("onclick");return el.tagName+"|"+(oc!=null?oc:(el.getAttribute("data-v")||el.getAttribute("aria-label")||el.getAttribute("name")||""))}
function find(){let fb=FB();if(!fb)return null;let box=P.fid?fb.querySelector('.field[data-field-id="'+CSS.escape(P.fid)+'"]'):null;
 if(P.sig){let L=[...(box||fb).querySelectorAll(P.tag)].filter(x=>sig(x)===P.sig),el=L[P.k];if(el&&el.getClientRects().length)return [el,P.t0]}
 return box&&box.getClientRects().length?[box,P.f0]:null}
function stop(){P=null;if(RAF){cancelAnimationFrame(RAF);RAF=0}if(IT){clearTimeout(IT);IT=0}if(RO)RO.disconnect();if(MO)MO.disconnect()}
function fix(){if(!P)return false;let now=performance.now();
 if(!same(P.c,ctx())||!FB()||!FB().checkVisibility()){stop();return false}
 if(P.pas&&Math.abs(scrollY-P.y)>1){stop();return false}
 let h=document.documentElement.scrollHeight;if(h!==P.h){P.h=h;P.last=now}
 let r=find();if(!r){stop();return false}
 let d=Math.round(r[0].getBoundingClientRect().top-r[1]);
 if(Math.abs(d)>1){let y=scrollY;window.scrollBy(0,d);if(scrollY!==y)P.last=now}
 P.y=scrollY;return true}
function tick(){RAF=0;if(!fix())return;let now=performance.now();
 if(now-P.s<2500&&(now-P.s<600||now-P.last<400))RAF=requestAnimationFrame(tick);else{P.pas=true;P.act=now;idle()}}
/* bekleme evresi: döngü yok; değişiklik geldikçe gözlemciler düzeltir, sessizlik ya da süre dolunca bırak */
function idle(){IT=0;if(!P)return;let now=performance.now();if(now-P.act>800||now-P.s>8000){stop();return}IT=setTimeout(idle,200)}
const seen=()=>{if(P){if(P.pas)P.act=performance.now();fix()}};
const RO=typeof ResizeObserver==="function"?new ResizeObserver(seen):null;
const MO=typeof MutationObserver==="function"?new MutationObserver(seen):null;
function pin(e){let fb=FB(),t=e.target;if(!fb||!t||!t.closest||!fb.contains(t))return;
 let el=t.closest("[onclick],button,a,label,select,input,textarea,.option");if(!el||!fb.contains(el))el=t;
 let box=el.closest(".field[data-field-id]"),fid=box?box.dataset.fieldId:null,tag=el.tagName,s=sig(el);
 let L=[...(box||fb).querySelectorAll(tag)].filter(x=>sig(x)===s),k=L.indexOf(el),now=performance.now();
 if(IT){clearTimeout(IT);IT=0}
 P={fid,tag,sig:k<0?null:s,k,pas:false,y:scrollY,act:now,t0:el.getBoundingClientRect().top,f0:box?box.getBoundingClientRect().top:0,c:ctx(),s:now,last:now,h:document.documentElement.scrollHeight};
 if(RO){RO.disconnect();RO.observe(fb)}if(MO){MO.disconnect();MO.observe(fb,{childList:true,subtree:true})}
 if(!RAF)RAF=requestAnimationFrame(tick)}
document.addEventListener("click",pin,true);
document.addEventListener("change",pin,true);
/* kullanıcı kendisi kaydırıyor ya da başka bir yere basıyor: bırak (yeni tıklama yeniden tutar) */
const off=()=>{if(P)stop()};
addEventListener("wheel",off,{passive:true,capture:true});
addEventListener("touchmove",off,{passive:true,capture:true});
addEventListener("pointerdown",off,{passive:true,capture:true});
addEventListener("keydown",e=>{if(P&&["ArrowUp","ArrowDown","PageUp","PageDown","Home","End"," "].includes(e.key))stop()},true);
/* kod bilerek başka yere götürüyor (alana git, sayfa başı): bırak */
for(const [o,k] of [[window,"scrollTo"],[window,"scroll"],[Element.prototype,"scrollIntoView"],[Element.prototype,"scrollTo"]]){const g=o[k];if(typeof g==="function")o[k]=function(){if(P)stop();return g.apply(this,arguments)}}
})();
