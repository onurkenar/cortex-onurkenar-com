/* v26-tarih · Kayıt listelerinde tarih gösterimi GG.AA.YYYY (2026-12-30). Yalnız görünüm: state, JSON, plan dosyası ve CSV ISO kalır.
   Şablonlar TRD.fmt ile yazar; tarih kutusuna yazılan GG.AA.YYYY, modül dinleyicilerine (document, capture) ISO olarak okunur:
   kutunun kendi değeri değiştirilmez, olay boyunca "value" okuması gölgelenir (imleç ve change olayı bozulmaz). */
(function(){
const ISO=/^(\d{4})-(\d{2})-(\d{2})$/,TR=/^\s*(\d{1,2})\.(\d{1,2})\.(\d{4})\s*$/;
function fmt(v){if(v==null||v==="")return "";const m=ISO.exec(String(v));return m?m[3]+"."+m[2]+"."+m[1]:String(v)}
function iso(v){const m=TR.exec(String(v));if(!m)return v;const d=+m[1],a=+m[2],y=+m[3],x=new Date(Date.UTC(y,a-1,d));
 return x.getUTCFullYear()===y&&x.getUTCMonth()===a-1&&x.getUTCDate()===d?x.toISOString().slice(0,10):v}
window.TRD={fmt,iso};
const SEL='input[placeholder="GG.AA.YYYY"],input[data-b="br.teslim"],input[data-s="br.teslim"]';
const NATIVE=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,"value");
let held=null;
function release(){if(held){delete held.value;held=null}}
function hold(e){release();const t=e.target;if(!t||!t.matches||!t.matches(SEL))return;
 const raw=NATIVE.get.call(t),v=iso(raw);if(v===raw)return;
 Object.defineProperty(t,"value",{configurable:true,get:()=>v,set(x){release();t.value=x}});held=t;setTimeout(release,0)}
window.addEventListener("input",hold,true);window.addEventListener("change",hold,true);
window.addEventListener("input",release);
window.addEventListener("change",e=>{release();const t=e.target;if(!t||!t.matches||!t.matches(SEL))return;
 const s=fmt(iso(t.value.trim()));if(s!==t.value)t.value=s});
})();
