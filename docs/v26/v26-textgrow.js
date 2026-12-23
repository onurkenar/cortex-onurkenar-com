/* Tek satırlık metin kararlarında uzun değer (2026-12-23, kullanıcı isteği: "uzun değer kırpılıyor; kutu genişleyebilir olsun ve
   benzer alanlar da düzelsin"). Metin (text) ve adres (url) kararları tek satırlık <input> ile çiziliyordu; uzun değer sağdan
   kırpılıyor, tamamı görülemiyor ve düzenlenemiyordu (ör. Logo Ölçü Değerleri).
   Bu blok one() ve urlInput() çıktısındaki standart tek satırlık kutuyu, tek satır başlayan ve içerik uzadıkça satır kaydırarak
   büyüyen <textarea rows="1" class="control tgrow"> ile değiştirir; öznitelikler ve oninput aynen taşınır (setUrl, faAuto, save,
   renderRules … değişmez). Kısa değerde kutu eskisiyle aynı yükseklikte tek satırdır.
   - Değer yine tek satırlık dizedir: Enter yeni satır eklemez; yapıştırma ya da mikrofonla gelen satır sonları, satır içi
     oninput state'e yazmadan önce (belge düzeyi yakalama dinleyicisi) boşluğa çevrilir.
   - Biçim denetimi olan kararlar (v26-text-check: telefon, tarih, SMS başlığı, UTM; window.tcMsg) <input> kalır: denetim
     input.control arar ve bu değerler kısadır. Özel düzenleyicili kararlar (satır düzenleyiciler, renk, font …) etkilenmez.
   - Adres kutularında mikrofon önceden yoktu (yalnız metin input'u); textarea'ya data-nomic konur, davranış aynı kalır.
   - Yükseklik ResizeObserver'da, boyamadan önce ölçülür: ilk çizimde, genişlik değişince ve gizli kutu görünür olunca
     (display:none iken ölçülmez). Yeni kutular #fieldBox'taki MutationObserver ile yakalanır (yeniden çizim, içe aktarma …).
   Yalnız görünüm — DATA, alan tipi, state biçimi, kurallar, prompt ve dışa aktarım değişmez.
   Kurulum docs/v26/textgrow_ekle.py (--undo); v26-area-dash'ten önce, v26-tik-sabit'ten bağımsız.
   Test kancaları: window.tgOn(alan) — alan büyüyen kutuyla mı çiziliyor; window.tgFit(el) — yüksekliği yeniden ölçer. */
(function(){
if(typeof one!=="function")return;
const TXT=/<input class="control" value="([^"]*)" placeholder="([^"]*)" (oninput="state\['([\w-]+)'\]=this\.value;faAuto\('\4'\);save\(\);renderRules\(\);renderProgress\(\)")>/;
const URLI=/<input class="control" type="url" inputmode="url" autocomplete="off" spellcheck="false" value="([^"]*)" ([^<>]*?oninput="setUrl\('([\w-]+)',this\)")>/;
const SENT="ğ ğ ğ ğ ğ ğ ğ ğ ğ ğ ğ ğ x";
function fmtField(id){try{return typeof window.tcMsg==="function"&&!!window.tcMsg(id,SENT)}catch(e){return false}}
function on(f){return !!f&&(f.type==="text"||f.type==="url")&&!fmtField(f.id)}
window.tgOn=id=>{let f=typeof FI!=="undefined"?FI[id]:null;return on(f)};
function conv(f,h){if(typeof h!=="string"||!on(f))return h;
 if(f.type==="text")return h.replace(TXT,(m,v,ph,oi,id)=>id!==f.id?m:`<textarea class="control tgrow" rows="1" spellcheck="false" placeholder="${ph}" ${oi}>${v}</textarea>`);
 return h.replace(URLI,(m,v,rest,id)=>id!==f.id?m:`<textarea class="control tgrow" rows="1" inputmode="url" autocomplete="off" spellcheck="false" data-nomic ${rest}>${v}</textarea>`)}
const _one=one;one=function(f){return conv(f,_one.apply(this,arguments))};
/* yükseklik: tek satırda eski input'la aynı (CSS), uzunda scrollHeight kadar */
const W=new WeakMap();
function fit(el){if(!el.isConnected||!el.getClientRects().length)return;let w=el.clientWidth,v=el.value;let o=W.get(el);if(o&&o.w===w&&o.v===v)return;
 el.style.height="";let base=el.offsetHeight,cs=getComputedStyle(el),b=parseFloat(cs.borderTopWidth)+parseFloat(cs.borderBottomWidth),need=el.scrollHeight+b;
 el.style.height=Math.max(base,need)+"px";W.set(el,{w,v})}
window.tgFit=fit;
const RO=typeof ResizeObserver==="function"?new ResizeObserver(L=>L.forEach(x=>fit(x.target))):null;
function scan(root){(root||document).querySelectorAll("textarea.tgrow").forEach(el=>{if(el.dataset.tg)return;el.dataset.tg="1";if(RO)RO.observe(el);fit(el)})}
const MO=typeof MutationObserver==="function"?new MutationObserver(()=>scan()):null;
function watch(){let fb=document.getElementById("fieldBox");if(fb&&MO)MO.observe(fb,{childList:true,subtree:true});scan()}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",watch);else watch();
/* tek satırlık değer: Enter yeni satır eklemez; gelen satır sonları boşluğa çevrilir (satır içi oninput'tan önce, yakalama evresinde) */
document.addEventListener("keydown",e=>{let t=e.target;if(e.key==="Enter"&&!e.isComposing&&t&&t.classList&&t.classList.contains("tgrow"))e.preventDefault()},true);
document.addEventListener("input",e=>{let t=e.target;if(!t||!t.classList||!t.classList.contains("tgrow"))return;
 if(/[\r\n]/.test(t.value)){let p=t.selectionStart,a=t.value.slice(0,p).replace(/[ \t]*[\r\n]+[ \t]*/g," "),z=t.value.slice(p).replace(/[ \t]*[\r\n]+[ \t]*/g," ");t.value=a+z;try{t.setSelectionRange(a.length,a.length)}catch(x){}}
 fit(t)},true);
})();
