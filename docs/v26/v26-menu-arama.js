/* Sol menü araması: seçenek içeriğinde arama + arama kutusunda mikrofon (2026-12-25, kullanıcı isteği). Yalnız görünüm / giriş
   kolaylığı: veri, kural, prompt, kayıt biçimi ve ad / numara araması değişmez.
   - Ad / numara eşleşmeleri eskisi gibi ağaçta; seçenek içeriğinden bulunanlar ağacın SONUNDA ayrı "Seçenek içeriğinde" grubunda
     (#optHits). Ağaçta zaten görünen karar yinelenmez. Yalnız menüde bulunan (görünür) kararlar ve o an sunulan seçenekler listelenir.
   - Her kelime kararın adında ya da TEK bir seçeneğin metninde (etiket, değer, Türkçe ad notu, açıklamanın başı) geçmeli; en az biri
     seçenekte. Sayılar tam kelime eşleşir. Dizin ilk aramada bir kez kurulur; tarama 160 ms gecikmeli.
   - Mikrofon: tanıma motoru v26-mic'tir (MIC.start); kutu data-mic="own" alır. Desteklemeyen tarayıcıda düğme gizli.
   Kaynak docs/v26/v26-menu-arama.{js,css} → docs/v26/menu_arama_ekle.py */
(function(){
"use strict";
const inp=typeof sideSearchInput!=="undefined"?sideSearchInput:null;
if(!inp||typeof norm!=="function"||typeof F==="undefined")return;
const DELAY=160,STEP=30,HEAD=160;
let IDX=null,timer=0,limit=STEP,lastQ="";
function build(){IDX=new Map();F.forEach(f=>{let tops=[...(f.options||[]),...Object.values(f.optionMap||{}).flat()];if(!tops.length)return;
 let L=[],seen=new Set();
 const add=(o,top,parent)=>{if(!o)return;let label=String(o.label||o.value||"");if(!label)return;let key=top+"\u0001"+label;if(seen.has(key))return;seen.add(key);
  let k=" "+norm(label+" "+(o.value&&o.value!==label?o.value:"")+" "+(o.sdTr||""))+" ";
  L.push({top,label:parent?parent+" › "+label:label,k,x:" "+norm(String(o.explanation||"").slice(0,HEAD))+" "});
  (o.children||[]).forEach(c=>add(c,top,label))};
 tops.forEach(o=>add(o,o.value,""));IDX.set(f.id,{f,L})})}
/* sayı tam kelime; 3 harf ve altı kelime başı (menü aramasındaki hit ile aynı); uzun kelime her yerde */
const has=(h,w)=>/^\d+$/.test(w)?h.includes(" "+w+" "):w.length>3?h.includes(w):h.includes(" "+w);
function find(toks,phrase){if(!IDX)build();let out=[];
 sideNav.querySelectorAll(".menuSection").forEach(sec=>{let secOn=sec.style.display!=="none";
  sec.querySelectorAll(".subItem").forEach(btn=>{if(secOn&&btn.style.display!=="none")return;
   let e=IDX.get(btn.dataset.fid);if(!e)return;let name=" "+(btn.dataset.search||"")+" ",best=null,rank=9,cur=null;
   for(const o of e.L){if(rank===0)break;let r=9;
    if(toks.every(w=>has(o.k,w)))r=o.k.includes(" "+phrase+" ")?0:1;
    else if(toks.some(w=>has(o.k,w))&&toks.every(w=>has(o.k,w)||has(name,w)))r=2;
    else if(toks.some(w=>has(o.x,w))&&toks.every(w=>has(o.k,w)||has(o.x,w)||has(name,w)))r=3;
    if(r>=rank)continue;
    if(!cur)cur=new Set((typeof opts==="function"?opts(e.f):e.f.options||[]).map(x=>x.value));
    if(!cur.has(o.top))continue;best=o;rank=r}
   if(best)out.push({btn,sec,o:best,rank,f:e.f})})});
 return out.sort((a,b)=>a.rank-b.rank)}
const clear=()=>{let x=document.getElementById("optHits");if(x)x.remove()};
const el=(tag,cls,text)=>{let x=document.createElement(tag);x.className=cls;if(text!=null)x.textContent=text;return x};
function query(){let raw=inp.value.trim();
 if(raw.split(/\s+/).some(t=>/^\d+(\.\d+)+\.?$/.test(t)))return null;   // madde numarası araması
 let phrase=norm(raw);if(phrase.replace(/ /g,"").length<3)return null;
 return {phrase,toks:phrase.split(" ")}}
function render(){clearTimeout(timer);clear();let q=query();if(!q)return;
 if(q.phrase!==lastQ){lastQ=q.phrase;limit=STEP}
 let R=find(q.toks,q.phrase);if(!R.length)return;
 let box=el("div","optHits");box.id="optHits";box.setAttribute("role","group");box.setAttribute("aria-label","Seçenek içeriğinde bulunanlar");
 box.append(el("div","ohTitle","Seçenek içeriğinde ("+R.length+")"));
 R.slice(0,limit).forEach(r=>{let b=el("button","ohItem");b.type="button";b.dataset.fid=r.f.id;
  let num=r.btn.querySelector(".subText>.navNum"),name=el("span","ohName");
  if(num)name.append(el("span","navNum",num.textContent.trim()+" "));name.append(r.f.label);
  let t=r.sec.querySelector(".menuTitle"),sn="";if(t){let c=t.cloneNode(true);c.querySelectorAll(".navNum").forEach(n=>n.remove());sn=c.textContent.trim()}
  b.append(name,el("span","ohPath",sn),el("span","ohOpt","seçenek: "+r.o.label));
  b.onclick=()=>{if(window.MIC&&MIC.isOn())MIC.stop();r.btn.click()};box.append(b)});
 if(R.length>limit){let m=el("button","ohMore",(R.length-limit)+" sonuç daha göster");m.type="button";
  m.onclick=()=>{limit+=STEP;render();let n=sideNav.querySelectorAll("#optHits .ohItem")[limit-STEP];if(n)n.focus()};box.append(m)}
 sideNav.append(box)}
const later=()=>{clearTimeout(timer);if(!query()){clear();return}timer=setTimeout(render,DELAY)};
/* v26-perf-menu bu sarmalayıcıyı da sarar (DOMContentLoaded); koşullu karar değişince çağrılan oninput() da buradan geçer */
const prev=inp.oninput;inp.oninput=function(){let r=prev?prev.apply(this,arguments):undefined;later();return r};

/* Mikrofon düğmesi */
const M=window.MIC;if(!M)return;
inp.dataset.mic="own";
const b=el("button","sideMic");b.type="button";b.id="sideMic";b.dataset.v26="view";
b.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3Z"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M8.5 21h7"/></svg>';
inp.after(b);
function sync(){let ok=M.supported(),on=M.isOn()&&M.target()===inp;b.hidden=!ok;inp.parentNode.classList.toggle("hasMic",ok);
 b.classList.toggle("rec",on);b.setAttribute("aria-pressed",on?"true":"false");
 let t=on?"Dinlemeyi durdur (Alt+M ya da Esc)":"Sesle ara (Alt+M)";b.setAttribute("aria-label",t);b.title=t}
b.addEventListener("mousedown",e=>e.preventDefault());
b.addEventListener("click",()=>{if(M.isOn()){M.stop();return}
 inp.focus({preventScroll:true});inp.select();M.start(inp)});   // söylenen, eski aramanın yerine geçer
window.addEventListener("wpc:mic",sync);sync();
})();
