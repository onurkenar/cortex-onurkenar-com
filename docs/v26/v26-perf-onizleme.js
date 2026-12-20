/* Performans — kart önizlemelerini gerektikçe çizme (2026-12-19). Tüm kararlar görünümünde (showSection) stil / layout kartlarındaki
   temsili çizimlerin içi ve sunum görselleri önce boş kutuyla çizilir. Kutunun ölçüsü CSS'teki en-boy oranından gelir (.dsm 16/9
   overflow:hidden, .pptThumb 16/10), içerik ölçüyü değiştirmez: sayfa yüksekliği ve kaydırma konumu aynı kalır. Görünen kartlar ilk
   boyamadan önce, kaydırınca görünecekler o karede, kalanı boşta dilimlerle dolar; hepsi dolunca DOM eskisiyle aynıdır. Yazdırma ve
   Ctrl/⌘+F hepsini hemen doldurur (window.lzFlush). Seçim (setv → refreshField) ve öteki görünümler eskisi gibi tam çizilir.
   Senaryo / Örnek metinleri geciktirilmez: varsayılan görünümde zaten gizlidir, yerleşimdeki payı ~%4 ölçüldü.
   Kurulum docs/v26/perf_onizleme_ekle.py; content-visibility neden kullanılmadı: docs/claude-notlar/arayuz.md. */
(function(){
if(typeof showSection!=="function"||typeof dsCardPreview!=="function"||typeof dsRender!=="function"||typeof imgUrl!=="function")return;
const PX="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==",RX=/^(<div class="dsmWrap[^>]*)(><div class="dsm [^>]*>)([\s\S]*)(<\/div><\/div>)$/;
let ON=false,IN=false,ST=[],Q=[],RID=0,RAF=0;
const ric=window.requestIdleCallback?f=>requestIdleCallback(f,{timeout:400}):f=>setTimeout(()=>f(null),30);
const _img=imgUrl;imgUrl=function(k){if(!IN||!DATA.pptImageStore||!DATA.pptImageStore[k])return _img.apply(this,arguments);ST.push(k);return PX+'" data-lz="'+(ST.length-1)};
const _ren=dsRender;dsRender=function(){let h=_ren.apply(this,arguments);if(!IN)return h;let m=RX.exec(h);if(!m)return h;ST.push({h:m[3]});return m[1]+' data-lz="'+(ST.length-1)+'"'+m[2]+m[4]};
const _card=dsCardPreview;dsCardPreview=function(){IN=ON;try{return _card.apply(this,arguments)}finally{IN=false}};
function fill(el){let x=ST[el.dataset.lz];el.removeAttribute("data-lz");if(typeof x==="string")el.src=_img(x);else if(x)el.firstElementChild.innerHTML=x.h}
/* Boş kutu kapsayıcı sorgusu (cqw) taşımaz: 162 kutuda stil ve düzen iç içe hesaplanmasın */
{let st=document.createElement("style");st.id="v26-perf-onizleme-css";st.textContent=".dsmWrap[data-lz]{container-type:normal!important}.dsmWrap[data-lz]>.dsm{padding:0!important}";document.head.appendChild(st)}
/* görünür aralık (önden pay ile): sıradaki kutuların konumu yalnız okunur, sonra topluca doldurulur */
function near(pad){if(!Q.length)return;let h=innerHeight,F=[],K=[];for(const el of Q){if(!el.isConnected)continue;let r=el.getBoundingClientRect();(r.width&&r.bottom>-pad&&r.top<h+pad?F:K).push(el)}Q=K;F.forEach(fill)}
function idle(d){RID=0;let n=0,t=performance.now();while(Q.length&&(n<12||(performance.now()-t<6))){let el=Q.shift();if(el.isConnected)fill(el);n++}next()}
function next(){if(Q.length&&!RID)RID=ric(idle)}
window.lzFlush=function(){let q=Q;Q=[];q.forEach(el=>{if(el.isConnected)fill(el)})};
window.lzLeft=()=>Q.length;
const _ss=showSection;showSection=function(){ST=[];Q=[];ON=true;let r;try{r=_ss.apply(this,arguments)}finally{ON=false}
 Q=[...document.getElementById("fieldBox").querySelectorAll("[data-lz]")];if(Q.length){near(200);next()}return r};
addEventListener("scroll",()=>{if(Q.length&&!RAF)RAF=requestAnimationFrame(()=>{RAF=0;near(600)})},{passive:true,capture:true});
addEventListener("resize",()=>{if(Q.length)near(600)},{passive:true});
addEventListener("beforeprint",()=>lzFlush());
addEventListener("keydown",e=>{if(Q.length&&((e.ctrlKey||e.metaKey)&&(e.key==="f"||e.key==="F"||e.key==="g"||e.key==="p")||e.key==="F3"))lzFlush()},true);
})();
