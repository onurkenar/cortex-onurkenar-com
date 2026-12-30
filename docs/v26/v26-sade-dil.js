/* Sade dil (2026-12-17, görev "Sade Dil" — Genel Soru Cevap oturumundan, kullanıcı onaylı: "Kategorizasyon ve teknik maddeler
   konusunda hiçbir bilgisi olmayan kişinin maddeleri anlayabileceği seviyede açıklamalar olması").
   Yalnız görünüm: kural, Claude promptu, kayıt ve dışa aktarma değişmez. Veri DATA.glossary (terimler sözlüğü), alanlarda f.sd
   {s: "Basitçe", u: "Emin değilseniz", w: "u" | "b" | "t" = Siz / Siz + teknik ekip / Teknik ekibiniz}, seçeneklerde o.sdTr
   (İngilizce genel seçenek adının Türkçe karşılığı; etiketin kendisi kurala girdiği için değişmez).
   1) Terim işaretleme: karar açıklaması, senaryo, örnek, seçenek açıklaması ve "Bu nedir?" paneli metinlerinde sözlük terimleri
      noktalı alt çizgiyle işaretlenir (her metin bloğunda terimin yalnız ilk geçtiği yer). Başlık, seçenek adı, düğme ve bağlantıya
      dokunulmaz. Eşleştirme tek, bir kez derlenen düzenli ifadeyle metin düğümlerinde yapılır (innerHTML'e metin eklenmez — XSS yok);
      işlenen blok data-sd ile işaretlenir, ikinci kez taranmaz. #fieldBox üzerinde MutationObserver (ana betik sarmalanmaz).
      Çizim hızı (Faz 3, 2026-12-18): bir taramada belge sırasıyla ilk ~8 ms içinde işlenen bloklar hemen işaretlenir (sayfanın
      üstü), kalanlar boşta (requestIdleCallback, yoksa setTimeout) ≤ 12 ms'lik dilimlerle işaretlenir.
   2) Açılır tanım (#sdTip): fareyle üzerine gelince, klavye odağıyla ve dokununca / tıklayınca açılır; tıklama seçeneği seçmez.
      Escape kapatır. "Sözlükte aç" sözlük sayfasına gider.
   3) Karar kutusunda açıklamanın altında «Basitçe», «Emin değilseniz», «Kim karar verir?» (.sdBox). Teknik ekibe bırakılabilen
      kararda toplu Claude promptuna (v26-fieldtools .ftBulk) giden düğme: sdBulk().
   4) "Bu nedir?" paneli: wiOpen sarmalanır — «Basitçe» satırları ve "Bu kararda geçen terimler" listesi eklenir, metinler işaretlenir.
   5) Terimler Sözlüğü sayfası #glossaryPage (showPage("glossary")): arama (norm + hit), kategori çipleri, harf grupları.
      Giriş: modül şeridinde "Sözlük" (Dışa Aktar'dan önce), çekmecede #sideGlBtn, açılır tanımdaki bağlantı.
   6) Sol menüde Kararlar'ın teknik gruplarına «Teknik» rozeti (renderSideNav sarmalanır; grubun aria-label'ına eklenir).
   Kaynak docs/v26/v26-sade-dil.{js,css} → docs/v26/sade_dil_ekle.py (--undo). Test kancaları: window.sdDebug. */
(function(){
if(window.SD_CORE)return;window.SD_CORE=1;
if(typeof DATA==="undefined"||typeof FI==="undefined")return;
const GL=Array.isArray(DATA.glossary)?DATA.glossary:[];
const E2=x=>typeof E==="function"?E(x):String(x==null?"":x).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);
const q=v=>E2(JSON.stringify(v));
const nrm=t=>typeof norm==="function"?norm(String(t==null?"":t)):String(t==null?"":t).toLocaleLowerCase("tr");
const has=(h,w)=>typeof hit==="function"?hit(h,w):h.includes(w);
const GI={};GL.forEach(g=>{GI[g.id]=g});
const TECH=["Teknik Mimari","Sunucu & Altyapı","Güvenlik & Gizlilik","Performans & Test","Geliştirme Süreci","Yayın & Operasyon"];
const WHO={u:"Siz",b:"Siz + teknik ekip",t:"Teknik ekibiniz"};
const ready=()=>typeof projectReady!=="function"||projectReady();

/* ---------- Eşleştirici: tek düzenli ifade, bir kez derlenir ---------- */
let RX,AMAP,SFX;const WCH=/[\p{L}\p{N}_]/u;
const capTr=s=>s.charAt(0).toLocaleUpperCase("tr")+s.slice(1);
const esc=s=>s.replace(/[.*+?^${}()|[\]\\\/]/g,"\\$&");
function build(){if(RX!==undefined)return RX;AMAP=new Map();SFX=new Map();let alts=[];
 GL.forEach(g=>{(g.nt?[]:[g.t]).concat(g.a||[]).forEach(a0=>{let a=String(a0||"").trim(),sfx=/~$/.test(a);a=a.replace(/~$/,"");if(a.length<2)return;
  let vs=[a];if(/^\p{Ll}/u.test(a))vs.push(capTr(a));
  vs.forEach(v=>{let M=sfx?SFX:AMAP,L=M.get(v);if(L){if(!L.includes(g.id))L.push(g.id);return}if((sfx?AMAP:SFX).has(v))return;M.set(v,[g.id]);alts.push({v,sfx})})})});
 if(!alts.length){RX=null;return RX}
 alts.sort((x,y)=>y.v.length-x.v.length);
 try{RX=new RegExp("(?:"+alts.map(x=>esc(x.v)+(x.sfx?"\\p{Ll}*":"")).join("|")+")(?![\\p{L}\\p{N}_])","gu")}catch(e){console.error("sade-dil",e);RX=null}
 return RX}
/* Terimin menü alanı kapsamı: ar = yalnız bu alanlarda, nar = bu alanlar dışında (aynı kısaltma farklı alanda farklı anlam) */
const inArea=(g,a)=>!a||((!g.ar||g.ar.includes(a))&&(!g.nar||!g.nar.includes(a)));
const pick=(L,a)=>{if(!L)return null;for(const id of L)if(inArea(GI[id],a))return id;return null};
function look(w,a){let id=pick(AMAP.get(w),a);if(id)return id;if(AMAP.has(w))return null;for(let k=w.length;k>=2;k--){let L=SFX.get(w.slice(0,k));if(L)return pick(L,a)}return null}
function areaOfEl(el){let fe=el&&el.closest?el.closest("[data-field-id]"):null,f=fe&&FI[fe.dataset.fieldId];return f?areaOfF(f):""}
function areaOfF(f){try{let s=SI[f.section];return s?(typeof AREA==="function"?(AREA(s)==="products"?KIND(s):AREA(s)):s.area||"project"):""}catch(e){return ""}}
/* Metindeki terimler (ilk geçiş sırasıyla) */
function termsIn(txt,out,a){let rx=build();if(!rx||!txt)return out;rx.lastIndex=0;let s=String(txt),m;
 while((m=rx.exec(s))){if(m.index>0&&WCH.test(s.charAt(m.index-1)))continue;let id=look(m[0],a);if(id&&!out.includes(id))out.push(id)}return out}

/* ---------- İşaretleme (metin düğümleri) ---------- */
const SKIP=new Set(["B","STRONG","H1","H2","H3","H4","H5","H6","BUTTON","A","LABEL","SUMMARY","CODE","PRE","TEXTAREA","INPUT","SELECT","OPTION","SCRIPT","STYLE","SPAN","SMALL","SVG","DT"]);
function deco(el,area){if(!el||el.dataset.sd)return 0;el.dataset.sd="1";let rx=build();if(!rx)return 0;let used=new Set(),n=0,ar=area===undefined?areaOfEl(el):area;
 let tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT,{acceptNode:t=>{for(let p=t.parentNode;p&&p!==el;p=p.parentNode)if(SKIP.has(p.nodeName)||(p.classList&&p.classList.contains("sdT")))return NodeFilter.FILTER_REJECT;return t.nodeValue.length>1?NodeFilter.FILTER_ACCEPT:NodeFilter.FILTER_REJECT}});
 let L=[];while(tw.nextNode())L.push(tw.currentNode);
 L.forEach(t=>{let s=t.nodeValue,m,last=0,fr=null;rx.lastIndex=0;
  while((m=rx.exec(s))){let i=m.index,w=m[0];if(i>0&&WCH.test(s.charAt(i-1)))continue;let id=look(w,ar);if(!id||used.has(id))continue;used.add(id);
   fr=fr||document.createDocumentFragment();if(i>last)fr.appendChild(document.createTextNode(s.slice(last,i)));
   let sp=document.createElement("span");sp.className="sdT";sp.tabIndex=0;sp.setAttribute("role","button");sp.setAttribute("aria-haspopup","true");sp.dataset.sdt=id;sp.dataset.v26="view";sp.textContent=w;fr.appendChild(sp);last=i+w.length;n++}
  if(fr){if(last<s.length)fr.appendChild(document.createTextNode(s.slice(last)));t.parentNode.replaceChild(fr,t)}});
 return n}
const FB_SEL=".field>.explain,.fieldMeta>p,.options>.option>p,.optMeta>p,.sdBox .sdTx,.mxLegend dd";

/* ---------- Karar kutusu: Basitçe / Emin değilseniz / Kim karar verir? ---------- */
function sdBoxHtml(f){let x=f&&f.sd;if(!x||!(x.s||x.u||x.w))return "";let sid=f.section,w=WHO[x.w]?x.w:"";
 return `<div class="sdBox" data-v26="view">${x.s?`<p><b class="sdK">Basitçe:</b> <span class="sdTx">${E2(x.s)}</span></p>`:""}${x.u?`<p><b class="sdK">Emin değilseniz:</b> <span class="sdTx">${E2(x.u)}</span></p>`:""}`
  +(w?`<p class="sdWho"><b class="sdK">Kim karar verir?</b> <span class="sdWhoB sdW-${w}">${E2(WHO[w])}</span>${w==="t"?` <span class="sdWhoN">Bu kararı geliştiricinize bırakabilirsiniz; <button type="button" class="linkBtn sdBulkBtn" data-v26="view" onclick="sdBulk(${q(sid)},event)">toplu Claude promptuyla gönderin</button>.</span>`:w==="b"?` <span class="sdWhoN">Hedefi siz belirleyin, ayrıntıyı teknik ekibinizle birlikte netleştirin.</span>`:""}</p>`:"")+`</div>`}
function optEls(fe){let o=fe.querySelector(":scope>.options");return o?[...o.children].filter(x=>x.classList&&x.classList.contains("option")):[]}
function fieldDeco(fe){if(fe.dataset.sdf)return;fe.dataset.sdf="1";let f=FI[fe.dataset.fieldId];if(!f)return;
 if(f.sd&&!fe.querySelector(":scope>.sdBox")){let ex=fe.querySelector(":scope>.explain");if(ex)ex.insertAdjacentHTML("afterend",sdBoxHtml(f))}
 if((f.type==="select"||f.type==="multiselect")&&Array.isArray(f.options)&&f.options.some(o=>o.sdTr)){let O;try{O=typeof opts==="function"?opts(f):f.options}catch(e){O=f.options}
  let els=optEls(fe);if(els.length===O.length)els.forEach((el,i)=>{let tr=O[i]&&O[i].sdTr;if(!tr)return;let b=el.querySelector(":scope>b");if(b&&!el.querySelector(":scope>.sdTr")){let s=document.createElement("small");s.className="sdTr";s.lang="tr";s.textContent=tr;b.after(s)}})}}
let BUSY=false;
let DQ=[],DQT=0;const NOW=()=>performance.now();
function dqRun(dl){let t0=NOW();try{while(DQ.length){let el=DQ.shift();if(el.isConnected&&!el.dataset.sd)deco(el);
 if(dl&&typeof dl.timeRemaining==="function"?dl.timeRemaining()<3||NOW()-t0>12:NOW()-t0>12)break}}catch(e){console.error("sade-dil",e)}
 DQT=0;if(DQ.length)dqSched()}
function dqSched(){if(DQT)return;DQT=1;if(window.requestIdleCallback)requestIdleCallback(dqRun,{timeout:500});else setTimeout(()=>dqRun(null),30)}
function scan(root){if(BUSY)return;BUSY=true;try{root=root||document.getElementById("fieldBox");if(!root)return;
 root.querySelectorAll(".field[data-field-id]:not([data-sdf])").forEach(fieldDeco);
 let t0=NOW(),late=false,BG=typeof window.sdBudget==="function"?window.sdBudget():8;root.querySelectorAll(FB_SEL).forEach(el=>{if(el.dataset.sd)return;if(!late&&NOW()-t0<BG)deco(el);else{late=true;if(!(typeof window.sdQd==="function"&&window.sdQd(el)))DQ.push(el)}});if(typeof window.sdBudgetUse==="function")window.sdBudgetUse(NOW()-t0);
 if(DQ.length)dqSched()}catch(e){console.error("sade-dil",e)}finally{BUSY=false}}
const FBX=document.getElementById("fieldBox");
if(FBX&&typeof MutationObserver==="function"){new MutationObserver(()=>scan(FBX)).observe(FBX,{childList:true,subtree:true});scan(FBX)}

/* ---------- Açılır tanım ---------- */
let TIP=null,TCUR=null,PIN=false,HT=0,ST=0;
const hoverOk=()=>!window.matchMedia||window.matchMedia("(hover:hover) and (pointer:fine)").matches;
function tipEl(){if(!TIP){TIP=document.createElement("div");TIP.id="sdTip";TIP.className="sdTip";TIP.setAttribute("role","tooltip");TIP.hidden=true;
  TIP.addEventListener("mouseenter",()=>clearTimeout(HT));TIP.addEventListener("mouseleave",()=>{if(!PIN)hideSoon()})}
 let host=document.querySelector("dialog[open]")||document.body;if(TIP.parentNode!==host)host.appendChild(TIP);return TIP}
const akaL=g=>{let t=nrm(g.t),s=new Set([t]);return (g.a||[]).map(String).filter(x=>x&&!/~$/.test(x)).filter(x=>{let k=nrm(x);if(s.has(k))return false;s.add(k);return true})};
function akaTxt(g){let a=akaL(g);return a.length?a.slice(0,3).join(" · "):""}
function tipHtml(g){let a=akaTxt(g);return `<div class="sdTipH"><b>${E2(g.t)}</b>${a?`<small>${E2(a)}</small>`:""}</div><p>${E2(g.d)}</p>${g.w?`<p class="sdTipW"><span>Neden önemli?</span> ${E2(g.w)}</p>`:""}<button type="button" class="sdTipGo" data-v26="view">Sözlükte aç →</button>`}
function place(el,t){let r=el.getBoundingClientRect(),vw=window.innerWidth,vh=window.innerHeight;t.style.maxWidth=Math.min(340,vw-16)+"px";t.style.left="0px";t.style.top="0px";
 let o=t.getBoundingClientRect(),w=o.width,h=o.height,x=Math.min(Math.max(8,r.left),vw-w-8),y=r.bottom+6;if(y+h>vh-8&&r.top-h-6>8)y=r.top-h-6;
 t.style.left=Math.round(x-o.left)+"px";t.style.top=Math.round(y-o.top)+"px"}
function show(el,pin){let g=GI[el.dataset.sdt];if(!g)return;let t=tipEl();clearTimeout(HT);clearTimeout(ST);
 if(TCUR&&TCUR!==el){TCUR.removeAttribute("aria-describedby");TCUR.setAttribute("aria-expanded","false")}
 TCUR=el;PIN=!!pin;t.innerHTML=tipHtml(g);t.dataset.id=g.id;t.classList.toggle("pin",PIN);
 t.querySelector(".sdTipGo").onclick=e=>{e.preventDefault();e.stopPropagation();let id=g.id;hide();window.sdGloss(id)};
 t.hidden=false;el.setAttribute("aria-describedby","sdTip");el.setAttribute("aria-expanded","true");place(el,t)}
function hide(){clearTimeout(HT);clearTimeout(ST);if(TIP)TIP.hidden=true;if(TCUR){TCUR.removeAttribute("aria-describedby");TCUR.setAttribute("aria-expanded","false")}TCUR=null;PIN=false}
function hideSoon(){clearTimeout(HT);HT=setTimeout(()=>{if(!PIN)hide()},220)}
const termOf=e=>e.target&&e.target.closest?e.target.closest(".sdT"):null;
document.addEventListener("click",e=>{let el=termOf(e);
 if(el){e.preventDefault();e.stopPropagation();if(TCUR===el&&PIN&&TIP&&!TIP.hidden)hide();else show(el,true);return}
 if(TIP&&!TIP.hidden&&!TIP.contains(e.target))hide()},true);
document.addEventListener("keydown",e=>{let el=termOf(e);
 if(el&&(e.key==="Enter"||e.key===" "||e.key==="Spacebar")){e.preventDefault();e.stopPropagation();if(TCUR===el&&PIN&&TIP&&!TIP.hidden)hide();else show(el,true);return}
 if(e.key==="Escape"&&TIP&&!TIP.hidden){e.preventDefault();e.stopPropagation();let c=TCUR;hide();if(c&&document.body.contains(c))try{c.focus({preventScroll:true})}catch(er){}}},true);
document.addEventListener("focusin",e=>{let el=termOf(e);if(el){e.stopPropagation();if(!(PIN&&TCUR===el))show(el,false)}},true);
document.addEventListener("focusout",e=>{let el=termOf(e);if(el&&!PIN&&!(TIP&&e.relatedTarget&&TIP.contains(e.relatedTarget)))hideSoon()},true);
document.addEventListener("mouseover",e=>{let el=termOf(e);if(!el||!hoverOk())return;clearTimeout(HT);if(PIN&&TCUR!==el)return;if(TCUR===el&&TIP&&!TIP.hidden)return;clearTimeout(ST);ST=setTimeout(()=>show(el,false),120)},true);
document.addEventListener("mouseout",e=>{let el=termOf(e);if(!el||!hoverOk())return;clearTimeout(ST);if(e.relatedTarget&&(el.contains(e.relatedTarget)||(TIP&&TIP.contains(e.relatedTarget))))return;if(!PIN)hideSoon()},true);
window.addEventListener("scroll",()=>{if(TIP&&!TIP.hidden){if(PIN&&TCUR&&document.body.contains(TCUR))place(TCUR,TIP);else hide()}},true);
window.addEventListener("resize",()=>{if(TIP&&!TIP.hidden)hide()});

/* ---------- Toplu Claude promptu ---------- */
window.sdBulk=function(sid,e){if(e){e.preventDefault();e.stopPropagation()}hide();
 let go=()=>{let d=document.querySelector('.ftBulk details[data-ftk="sec"]')||document.querySelector(".ftBulk details");let c=document.querySelector(".ftBulk");if(!c)return false;
  if(d&&!d.open)d.open=true;try{c.scrollIntoView({block:"start"})}catch(er){}let s=d&&d.querySelector("summary");if(s)try{s.focus({preventScroll:true})}catch(er){}c.classList.add("sdFlash");setTimeout(()=>c.classList.remove("sdFlash"),1600);return true};
 if(typeof active!=="undefined"&&active!==sid&&typeof SI!=="undefined"&&SI[sid]&&typeof menuClick==="function"){if(typeof openSection!=="undefined"&&openSection===sid){}menuClick(sid)}
 if(typeof showSection==="function")showSection();setTimeout(go,0)};

/* ---------- "Bu nedir?" paneli ---------- */
const TCACHE={};
function fieldTerms(f){if(TCACHE[f.id])return TCACHE[f.id];let out=[],ar=areaOfF(f),add=t=>termsIn(t,out,ar);
 [f.label,f.explanation,f.scenario,f.example,f.sd&&f.sd.s,f.sd&&f.sd.u].forEach(add);
 ["yes","no"].forEach(k=>{let o=f[k];if(o&&typeof o==="object"){add(o.scenario);add(o.example)}});
 let D=DATA.descs||{};(Array.isArray(f.options)?f.options:[]).forEach(o=>{add(o.label);add(o.explanation||D[o.label]||D[o.value]);add(o.scenario);add(o.example)});
 return TCACHE[f.id]=out}
function wiTermsHtml(f){let L=fieldTerms(f).map(id=>GI[id]).filter(Boolean);if(!L.length)return "";
 return `<section class="wiSec sdWi"><h3>Bu kararda geçen terimler <small>${L.length}</small></h3><dl class="sdWiL">${L.map(g=>`<div><dt><button type="button" class="sdWiT" data-v26="view" onclick="sdGloss(${q(g.id)},event)">${E2(g.t)}</button>${akaTxt(g)?`<small>${E2(akaTxt(g))}</small>`:""}</dt><dd>${E2(g.d)}</dd></div>`).join("")}</dl></section>`}
function wiSimpleHtml(f){let x=f.sd;if(!x||!(x.s||x.u||x.w))return "";
 return `<div class="sdWiS">${x.s?`<p><span class="wiK">Basitçe</span><span class="sdTx">${E2(x.s)}</span></p>`:""}${x.u?`<p><span class="wiK">Emin değilseniz</span><span class="sdTx">${E2(x.u)}</span></p>`:""}${WHO[x.w]?`<p><span class="wiK">Kim karar verir?</span><span class="sdWhoB sdW-${x.w}">${E2(WHO[x.w])}</span></p>`:""}</div>`}
if(typeof window.wiOpen==="function"){const _wo=window.wiOpen;window.wiOpen=function(id,ev){let r=_wo.apply(this,arguments);try{let f=FI[id],sc=document.getElementById("wiScroll");
  if(f&&sc){let b=sc.querySelector(".wiBody");if(b){let s1=b.querySelector(":scope>.wiSec");let sh=wiSimpleHtml(f);if(sh&&s1){let h3=s1.querySelector(":scope>h3");if(h3)h3.insertAdjacentHTML("afterend",sh);else s1.insertAdjacentHTML("afterbegin",sh)}
   let th=wiTermsHtml(f);if(th){if(s1)s1.insertAdjacentHTML("afterend",th);else b.insertAdjacentHTML("afterbegin",th)}
   let ar=areaOfF(f);b.querySelectorAll("p,dd,li").forEach(el=>{if(!el.dataset.sd&&!el.closest(".sdWi"))deco(el,ar)})}}}catch(e){console.error("sade-dil wi",e)}return r};
 if(typeof wiOpen!=="undefined")try{wiOpen=window.wiOpen}catch(e){}}

/* ---------- Sol menü: «Teknik» rozeti ---------- */
function techBadge(){let nav=document.getElementById("sideNav");if(!nav)return;
 nav.querySelectorAll('.navGroup[data-area="project"]').forEach(g=>{if(g.dataset.sdTech)return;let lb=g.getAttribute("aria-label")||"",t=g.querySelector(".navGroupTitle");
  let name=TECH.find(x=>lb===x||lb.endsWith(" "+x)||(t&&t.textContent.trim().endsWith(x)));if(!name||!t)return;g.dataset.sdTech="1";
  let b=document.createElement("span");b.className="sdTech";b.textContent="Teknik";b.title="Teknik konular: bu gruptaki kararları geliştiricinize bırakabilirsiniz";t.appendChild(b);
  g.setAttribute("aria-label",(lb||name)+" — teknik konular")})}
if(typeof renderSideNav==="function"){const _rs=renderSideNav;renderSideNav=function(){let r=_rs.apply(this,arguments);try{techBadge()}catch(e){console.error("sade-dil nav",e)}return r}}
try{techBadge()}catch(e){}

/* ---------- Terimler Sözlüğü sayfası ---------- */
const GS={q:"",c:"all"};
const PG=typeof configPage!=="undefined"&&configPage&&configPage.parentNode?document.createElement("section"):null;
const CATS=[];GL.forEach(g=>{if(g.c&&!CATS.includes(g.c))CATS.push(g.c)});
let HAY=null;const hay=()=>{if(!HAY){HAY={};GL.forEach(g=>{HAY[g.id]=nrm([g.t].concat((g.a||[]).map(x=>String(x).replace(/~$/,"")),[g.d,g.w,g.x]).filter(Boolean).join(" "))})}return HAY};
let NHAY=null;const nhay=()=>{if(!NHAY){NHAY={};GL.forEach(g=>{NHAY[g.id]=nrm([g.t].concat((g.a||[]).map(x=>String(x).replace(/~$/,""))).join(" "))})}return NHAY};
const sorted=()=>GL.slice().sort((a,b)=>a.t.localeCompare(b.t,"tr",{sensitivity:"base"}));
const L0=g=>{let c=g.t.charAt(0).toLocaleUpperCase("tr");return /\p{L}/u.test(c)?c:"#"};
function match(g,skip){if(skip!=="c"&&GS.c!=="all"&&g.c!==GS.c)return false;let w=nrm(GS.q).trim();return !w||has(hay()[g.id],w)}
function cardHtml(g){let a=akaTxt(g);return `<article class="sdGItem" id="sdg-${E2(g.id)}" tabindex="-1"><div class="sdGTop"><h3>${E2(g.t)}</h3>${g.c?`<span class="sdGCat">${E2(g.c)}</span>`:""}</div>${a?`<p class="sdGAka">${E2(akaL(g).join(" · "))}</p>`:""}
<p class="sdGD">${E2(g.d)}</p>${g.w?`<p class="sdGW"><span>Neden önemli?</span> ${E2(g.w)}</p>`:""}${g.x?`<p class="sdGX"><span>Örnek</span> ${E2(g.x)}</p>`:""}</article>`}
function draw(){if(!PG)return;let L=sorted().filter(g=>match(g)),res=PG.querySelector("#sdGRes"),st=PG.querySelector("#sdGStats"),ch=PG.querySelector("#sdGCats");
 if(st)st.innerHTML=`<span><b>${GL.length}</b> terim</span>${GS.q||GS.c!=="all"?`<span><b>${L.length}</b> sonuç</span>`:""}`;
 if(ch){let n=c=>GL.filter(g=>(c==="all"||g.c===c)&&match(g,"c")).length;ch.innerHTML=[["all","Tümü"]].concat(CATS.map(c=>[c,c])).map(([v,lb])=>`<button type="button" class="pqChip${GS.c===v?" on":""}" data-sdc="${E2(v)}" aria-pressed="${GS.c===v}">${E2(lb)} <span>${n(v)}</span></button>`).join("")}
 if(!res)return;if(!L.length){res.innerHTML=`<p class="pqEmpty sdGEmpty">Aramanıza uyan terim yok. Başka bir kelimeyle ya da kısaltmanın açılımıyla deneyin.</p>`;return}
 let G=[];if(GS.q.trim()){let w=nrm(GS.q).trim(),A=L.filter(g=>has(nhay()[g.id],w)),B=L.filter(g=>!A.includes(g));if(A.length)G.push({k:"Adı ya da kısaltması eşleşenler",l:A});if(B.length)G.push({k:"Açıklamasında geçenler",l:B})}
 else L.forEach(g=>{let k=L0(g),x=G[G.length-1];if(!x||x.k!==k)G.push(x={k,l:[]});x.l.push(g)});
 res.innerHTML=(GS.q||GS.c!=="all"?"":`<nav class="sdGAz" aria-label="Harfe git">${G.map(x=>`<a href="#sdgL-${G.indexOf(x)}" data-v26="view">${E2(x.k)}</a>`).join("")}</nav>`)
  +G.map((x,j)=>`<section class="sdGSec${x.k.length>1?" sdGSecQ":""}" aria-labelledby="sdgL-${j}"><h2 id="sdgL-${j}">${E2(x.k)}</h2>${x.l.map(cardHtml).join("")}</section>`).join("")}
function shell(){if(!PG)return;PG.innerHTML=`<div class="pqHead"><div><p class="pqEye">Yardım · sade dil</p><h1 id="sdGTitle" tabindex="-1">Terimler Sözlüğü</h1>
<p class="pqLead">Kararlarda geçen teknik terim ve kısaltmaların herkesin anlayacağı dille açıklaması. Karar metinlerinde noktalı alt çizgili kelimelerin üzerine gelince ya da dokununca bu tanımlar kısaca açılır.</p></div>
<div class="pqStats" id="sdGStats" aria-live="polite"></div></div>
<div class="pqBar"><div class="pqTools"><label class="pqSr" for="sdGQ">Sözlükte ara</label><input id="sdGQ" type="search" autocomplete="off" placeholder="Terim, kısaltma ya da açıklamada ara… (ör. DNS, önbellek, alan adı)" value="${E2(GS.q)}">
<button type="button" class="btn" data-v26="view" onclick="showPage('config')">← Kararlara dön</button></div>
<div class="pqChips" id="sdGCats" role="group" aria-label="Kategoriye göre süz"></div></div><div id="sdGRes"></div>`;
 let i=PG.querySelector("#sdGQ");i.addEventListener("input",()=>{GS.q=i.value;draw()});
 PG.querySelector("#sdGCats").addEventListener("click",e=>{let b=e.target.closest("[data-sdc]");if(!b)return;GS.c=GS.c===b.dataset.sdc&&b.dataset.sdc!=="all"?"all":b.dataset.sdc;draw()});
 PG.querySelector("#sdGRes").addEventListener("click",e=>{let a=e.target.closest(".sdGAz a");if(!a)return;e.preventDefault();let t=document.getElementById(a.getAttribute("href").slice(1));if(t)try{t.scrollIntoView({block:"start"})}catch(er){}});
 draw()}
const isOn=()=>!!(PG&&PG.classList.contains("active"));
const ICON="M4 4.5A1.5 1.5 0 0 1 5.5 3H19v15H5.5A1.5 1.5 0 0 0 4 19.5v-15ZM4 19.5A1.5 1.5 0 0 0 5.5 21H19v-3M8 7h7M8 10.5h5";
function nav(){let rail=document.getElementById("modRail");if(rail&&!rail.querySelector('[data-mod="glossary"]')){let b=document.createElement("button");b.type="button";b.className="mrBtn";b.dataset.mod="glossary";b.setAttribute("aria-label","Terimler Sözlüğü");b.title="Terimler Sözlüğü — "+GL.length+" terim";
  b.innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="${ICON}"/></svg><span>Sözlük</span>`;b.onclick=()=>window.sdGloss();
  let d=rail.querySelector('[data-mod="docs"]');rail.insertBefore(b,d||null)}
 if(!document.getElementById("sideGlBtn")){let ref=document.getElementById("sideDocsBtn"),par=ref&&ref.parentNode;if(par){let s=document.createElement("button");s.type="button";s.id="sideGlBtn";s.innerHTML="📖 &nbsp; Terimler Sözlüğü";s.onclick=()=>window.sdGloss();par.insertBefore(s,ref)}}}
function sync(){let on=isOn(),rail=document.getElementById("modRail");
 if(rail){let b=rail.querySelector('[data-mod="glossary"]');if(on)rail.querySelectorAll(".mrBtn").forEach(x=>{let a=x===b;x.classList.toggle("active",a);x.toggleAttribute("aria-current",a)});else if(b){b.classList.remove("active");b.removeAttribute("aria-current")}}
 let s=document.getElementById("sideGlBtn");if(s){s.classList.toggle("active",on);s.toggleAttribute("aria-current",on)}
 if(on)document.documentElement.classList.add("v26NoSide")}
if(PG&&typeof showPage==="function"){PG.id="glossaryPage";PG.setAttribute("aria-labelledby","sdGTitle");configPage.parentNode.insertBefore(PG,configPage);
 const _sp=showPage;showPage=function(p){if(p==="glossary"){hide();_sp("config");configPage.classList.add("hidden");PG.classList.add("active");if(!PG.firstChild)shell();else draw();window.scrollTo(0,0);sync();return}
  PG.classList.remove("active");_sp.apply(this,arguments);sync()};
 if(typeof areaBtn==="function"){const _ab=areaBtn;areaBtn=function(){let r=_ab.apply(this,arguments);try{nav();if(isOn())sync()}catch(e){}return r}}
 try{nav()}catch(e){}}
window.sdGloss=function(id,e){if(e){e.preventDefault();e.stopPropagation()}if(typeof wiClose==="function")try{wiClose()}catch(er){}if(typeof closeNav==="function")try{closeNav()}catch(er){}
 if(id){GS.q="";GS.c="all"}showPage("glossary");if(PG&&PG.firstChild){let i=PG.querySelector("#sdGQ");if(i&&id)i.value=""}
 if(id&&PG){draw();let t=PG.querySelector("#sdg-"+(window.CSS&&CSS.escape?CSS.escape(id):id));if(t){try{t.scrollIntoView({block:"center"})}catch(er){}t.classList.add("sdFlash");setTimeout(()=>t.classList.remove("sdFlash"),1600);try{t.focus({preventScroll:true})}catch(er){}}}
 else{let h=PG&&PG.querySelector("#sdGTitle");if(h)try{h.focus({preventScroll:true})}catch(er){}}};

/* İlk karar çiziminde gecikme olmasın: ifade boşta önceden derlenir ve bir kez çalıştırılır */
(window.requestIdleCallback||(f=>setTimeout(f,400)))(()=>{try{termsIn("Sunucu, DNS ve önbellek kullanılır.",[],"project")}catch(e){}},{timeout:2500});
window.sdDebug={terms:()=>GL.length,rx:()=>build(),termsIn:(t,a)=>termsIn(t,[],a),fieldTerms:id=>FI[id]?fieldTerms(FI[id]):[],scan:()=>scan(),deco,show:el=>show(el,true),hide,tip:()=>TIP,box:id=>FI[id]?sdBoxHtml(FI[id]):"",pending:()=>DQ.length,flush:()=>{while(DQ.length){let el=DQ.shift();if(el.isConnected&&!el.dataset.sd)deco(el)}}};
})();
