/* Çelişkiler sayfası (2026-12-15, kullanıcı isteği: "Çelişkiler menüsünü de sayfa olarak görebilmeliyim").
   Kaynak docs/v26/v26-conflict-page.js → docs/v26/celiski_sayfasi_ekle.py. Sayfa #conflictPage (showPage("conflicts")), sınıf öneki cf;
   görünüm Onay bekleyenler sayfasının pq sınıflarını kullanır (v26-pending-page stili gerekir).
   Üst şeritteki ⚠ açılır menüsü (v26-rules-check / grCfToggle) aynen kalır; başlığına "Sayfada aç" eklenir.
   Modül şeridinde "Çelişkiler" (Onay bekleyenler'den sonra, açık çelişki sayısıyla), çekmecede #sideCfBtn.
   Liste: grAllConflicts() (kabul edilmemiş çelişki, uyarı ve hatırlatmalar), grAcked() (kabul edilmiş riskler).
   İşlemler: "Riski kabul et" grAck, "Geri al" grUnack, "Karara git" goToField. Toplu kabul bilerek yok (her risk ayrı değerlendirilir).
   Veri ve kayıt biçimi değişmez. Test kancası: window.cfDebug. */
(function(){
if(typeof showPage!=="function"||typeof configPage==="undefined")return;
const E2=x=>typeof E==="function"?E(x):String(x==null?"":x),q=v=>E2(JSON.stringify(v));
const ST={q:"",area:"all",kind:"all"};
const nrm=t=>typeof norm==="function"?norm(t):String(t||"").toLocaleLowerCase("tr");
const has=(h,w)=>typeof hit==="function"?hit(h,w):h.includes(w);

/* ---------- Veri ---------- */
function list(){try{return typeof grAllConflicts==="function"?grAllConflicts():[]}catch(e){return[]}}
function acked(){try{return typeof grAcked==="function"?grAcked():[]}catch(e){return[]}}
const ready=()=>typeof projectReady!=="function"||projectReady();
const MT=()=>window.MT_NUM||{};
function areaOf(f){let s=SI[f.section];try{return typeof AREA==="function"?AREA(s):(s&&s.area)||"project"}catch(e){return"project"}}
function areaName(a){if(a==="project")return"Kararlar";try{if(typeof AREA_LB!=="undefined"&&AREA_LB[a])return AREA_LB[a]}catch(e){}return a}
const areaLb=a=>{let n=MT()[a];return (n?n+". ":"")+areaName(a)};
const fNum=id=>typeof window.fieldNum==="function"?window.fieldNum(id)||"":"";
const sNum=id=>typeof window.secNum==="function"?window.secNum(id)||"":"";
const fName=f=>{let n=fNum(f.id);return (n?n+" ":"")+f.label};
const fPath=f=>{let s=SI[f.section];return (fNum(f.id)?fNum(f.id)+" ":"")+(s?s.name+" › ":"")+f.label};
let FIX=null;const fIdx=id=>{if(!FIX){FIX={};F.forEach((f,i)=>FIX[f.id]=i)}return FIX[id]==null?1e5:FIX[id]};
const OTHER="__other";
function items(){return list().map((c,n)=>{let f=FI[c.id],g=c.id2&&FI[c.id2];let a=f?areaOf(f):OTHER,sec=f?f.section:OTHER;
 return {c,f,g,a,sec,k:String(c.k||"Çelişki"),ord:(f?(MT()[a]||99)*1e7+fIdx(f.id)*50:9e9)+n%50,
  hay:nrm([f&&fNum(f.id),f&&(SI[f.section]||{}).name,f&&f.label,f&&f.en,g&&fPath(g),c.k,c.m,f?areaName(a):""].filter(Boolean).join(" "))}}).sort((a,b)=>a.ord-b.ord)}
function match(it,skip){if(skip!=="area"&&ST.area!=="all"&&it.a!==ST.area)return false;if(skip!=="kind"&&ST.kind!=="all"&&it.k!==ST.kind)return false;let w=nrm(ST.q);return !w||has(it.hay,w)}

/* ---------- Sayfa ---------- */
const PG=document.createElement("section");PG.id="conflictPage";PG.setAttribute("aria-labelledby","cfTitle");
configPage.parentNode.insertBefore(PG,configPage);
const isOn=()=>PG.classList.contains("active");
const ICON="M12 3 2.5 20h19L12 3ZM12 10v4M12 17.5v.01";
function nav(){let rail=document.getElementById("modRail");if(rail&&!rail.querySelector('[data-mod="conflicts"]')){let b=document.createElement("button");b.type="button";b.className="mrBtn";b.dataset.mod="conflicts";b.setAttribute("aria-label","Çelişkiler");b.innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="${ICON}"/></svg><span>Çelişkiler</span><small class="mrProg cxRailN" hidden></small>`;b.onclick=()=>window.cfGo();
  let p=rail.querySelector('[data-mod="pending"]')||rail.querySelector('[data-mod="todo"]');rail.insertBefore(b,p?p.nextSibling:(rail.querySelector('[data-mod="library"]')||rail.querySelector('[data-mod="docs"]')))}
 if(!document.getElementById("sideCfBtn")){let t=document.getElementById("sidePendBtn")||document.getElementById("sideTodoBtn"),ref=t?t.nextSibling:(document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn")),par=t?t.parentNode:ref&&ref.parentNode;
  if(par){let s=document.createElement("button");s.type="button";s.id="sideCfBtn";s.innerHTML="⚠ &nbsp; Çelişkiler";s.onclick=()=>window.cfGo();par.insertBefore(s,ref||null)}}}
function count(){let n=ready()?list().length:0,a=ready()?acked().length:0;
 let b=document.querySelector('#modRail [data-mod="conflicts"]'),r=b&&b.querySelector(".cxRailN");if(r){r.hidden=!n;r.textContent=n?n+" açık":""}
 if(b)b.title="Çelişkiler"+(n?" — "+n+" açık":" — açık çelişki yok")+(a?", "+a+" kabul edilmiş risk":"");
 let s=document.getElementById("sideCfBtn");if(s)s.innerHTML="⚠ &nbsp; Çelişkiler"+(n?` <span class="pqSideN cxSideN">${n}</span>`:"")}
function sync(){let on=isOn(),rail=document.getElementById("modRail");
 if(rail){let b=rail.querySelector('[data-mod="conflicts"]');if(on)rail.querySelectorAll(".mrBtn").forEach(x=>{let a=x===b;x.classList.toggle("active",a);x.toggleAttribute("aria-current",a)});else if(b){b.classList.remove("active");b.removeAttribute("aria-current")}}
 let s=document.getElementById("sideCfBtn");if(s){s.classList.toggle("active",on);s.toggleAttribute("aria-current",on)}
 if(on)document.documentElement.classList.add("v26NoSide")}
const _sp=showPage;
showPage=function(p){if(p==="conflicts"){if(typeof grCfClose==="function")grCfClose();_sp("config");configPage.classList.add("hidden");PG.classList.add("active");shell();window.scrollTo(0,0);sync();return}
 PG.classList.remove("active");_sp(p);sync()};
if(typeof areaBtn==="function"){const _ab=areaBtn;areaBtn=function(){_ab();if(isOn())sync()}}
window.cfGo=function(){if(typeof closeNav==="function")closeNav();showPage("conflicts")};

function shell(){PG.innerHTML=`<div class="pqHead"><div><p class="pqEye">Kurallar · tutarlılık denetimi</p><h1 id="cfTitle" tabindex="-1">Çelişkiler</h1>
<p class="pqLead">Bir kararın proje kuralıyla ya da başka bir kararla çeliştiği yerler, uyarılar ve hatırlatmalar. Kararı düzeltince kayıt kendiliğinden kalkar; bilerek sürdürülen seçim için “Riski kabul et” denir — kabul edilen risk kurala tarihiyle yazılır ve aşağıda geri alınabilir.</p></div>
<div class="pqStats" id="cfStats" aria-live="polite"></div></div>
<div class="pqBar"><div class="pqTools"><label class="pqSr" for="cfQ">Çelişkilerde ara</label><input id="cfQ" type="search" autocomplete="off" placeholder="Karar, bölüm, numara ya da açıklamada ara…" value="${E2(ST.q)}">
<button type="button" class="btn" onclick="showPage('config')">← Kararlara dön</button></div>
<div class="pqChips" id="cfKinds" role="group" aria-label="Türe göre süz"></div><div class="pqChips" id="cfAreas" role="group" aria-label="Ana menü alanına göre süz"></div></div>
<div id="cfRes"></div>`;
 let i=PG.querySelector("#cfQ");i.addEventListener("input",()=>{ST.q=i.value;draw()});draw()}

function chip(t,v,lb,n){let on=ST[t]===v;return `<button type="button" class="pqChip${on?" on":""}" data-cf-${t}="${E2(v)}" aria-pressed="${on}">${E2(lb)} <span>${n}</span></button>`}
const kindCls=k=>k==="Hatırlatma"?" rem":/uyar|bilgi/i.test(k)?" cxWarn":" cxBad";
function itemHtml(it,k){let c=it.c,f=it.f,g=it.g;
 return `<li class="pqItem" data-cf-k="${k}"><div class="pqTop"><span class="pqK${kindCls(it.k)}">${E2(it.k)}</span><b>${f?E2(fName(f)):E2(c.id)}</b></div>
${g?`<p class="cxAlso">ve <b>${E2(fPath(g))}</b></p>`:""}<div class="pqTx">${E2(c.m)}</div>
<div class="pqActs">${f?`<button type="button" class="btn" onclick="cfField(${q(f.id)})">Karara git →</button>`:""}${g?`<button type="button" class="btn" onclick="cfField(${q(g.id)})">Diğer karara git →</button>`:""}<button type="button" class="btn cxAck" data-ack="${E2(typeof grAckKey==="function"?grAckKey(c):"")}" data-id="${E2(c.id)}" data-m="${E2(c.m)}" onclick="cxAck(this,${k})">Riski kabul et</button></div></li>`}
function ackHtml(A){if(!A.length)return"";return `<section class="pqSec pqRems" aria-labelledby="cfAckH"><div class="pqSecH"><h2 id="cfAckH">Kabul edilmiş riskler <small>${A.length}</small></h2></div>
<p class="pqNote">Bu uyarılar bilerek kabul edildi; kurallarda “Kabul edilmiş risk (tarih: açıklama)” olarak yer alır. Geri alınca uyarı yeniden açılır.</p><ol class="pqList">${A.map(x=>{let f=FI[x.id];
 return `<li class="pqItem"><div class="pqTop"><span class="pqK cxOk">${E2(x.d||"Kabul edildi")}</span><b>${f?E2(fPath(f)):E2(x.id)}</b></div><div class="pqTx">${E2(x.m)}</div>
<div class="pqActs">${f?`<button type="button" class="btn" onclick="cfField(${q(f.id)})">Karara git →</button>`:""}<button type="button" class="btn" onclick="cfUnack(${q(x.key)})">Geri al</button></div></li>`}).join("")}</ol></section>`}

function draw(focusK){if(!isOn())return;let st=PG.querySelector("#cfStats"),ck=PG.querySelector("#cfKinds"),ca=PG.querySelector("#cfAreas"),res=PG.querySelector("#cfRes");if(!res)return;
 if(!ready()){st.innerHTML=ck.innerHTML=ca.innerHTML="";res.innerHTML=`<div class="pqEmpty"><b>Proje henüz açılmadı.</b><p>Çelişkileri görmek için önce Proje Adı'nı girin ya da proje dosyasını açın.</p><button type="button" class="btn" onclick="requireProject()">Proje Adı'na git →</button></div>`;return}
 let A=items(),K=acked();
 let kc={},ac={};A.forEach(x=>kc[x.k]=(kc[x.k]||0)+1);if(ST.kind!=="all"&&!kc[ST.kind])ST.kind="all";
 A.filter(x=>match(x,"area")).forEach(x=>ac[x.a]=(ac[x.a]||0)+1);if(ST.area!=="all"&&!ac[ST.area])ST.area="all";
 let V=A.filter(x=>match(x)),nf=new Set(A.flatMap(x=>[x.c.id,x.c.id2].filter(Boolean))).size;
 st.innerHTML=`<span><b>${A.length}</b> açık</span><span><b>${nf}</b> karar</span><span><b>${K.length}</b> kabul edilmiş</span>`;
 let KS=Object.keys(kc).sort((a,b)=>kc[b]-kc[a]||a.localeCompare(b,"tr"));
 ck.innerHTML=KS.length>1?chip("kind","all","Bütün türler",A.length)+KS.map(k=>chip("kind",k,k,kc[k])).join(""):"";
 let AR=Object.keys(ac).sort((a,b)=>(MT()[a]||99)-(MT()[b]||99));
 ca.innerHTML=A.length?chip("area","all","Bütün alanlar",A.filter(x=>match(x,"area")).length)+AR.map(a=>chip("area",a,a===OTHER?"Diğer":areaLb(a),ac[a])).join(""):"";
 let h="";
 if(!A.length)h=`<div class="pqEmpty"><b>✓ Açık çelişki yok.</b><p>Kararlar proje kurallarıyla ve birbirleriyle tutarlı.</p></div>`;
 else if(!V.length)h=`<div class="pqEmpty"><b>Süzgeçle eşleşen kayıt yok.</b><p><button type="button" class="linkBtn" onclick="cfReset()">Süzgeci temizle</button></p></div>`;
 else{let k=0,curA=null,curS=null,open=false;
  V.forEach(it=>{if(it.a!==curA){if(open){h+="</ol></section>";open=false}curA=it.a;curS=null;h+=`<h2 class="pqArea">${E2(it.a===OTHER?"Diğer":areaLb(it.a))}</h2>`}
   if(it.sec!==curS){if(open)h+="</ol></section>";curS=it.sec;let s=SI[it.sec]||{name:"Bölümü belirsiz kayıtlar"},n=V.filter(x=>x.sec===it.sec).length,sn=it.sec===OTHER?"":sNum(it.sec);
    h+=`<section class="pqSec"><div class="pqSecH"><h3>${sn?`<span class="pqNum">${E2(sn)}</span> `:""}${E2(s.name)} <small>${n}</small></h3></div><ol class="pqList">`;open=true}
   h+=itemHtml(it,k++)});
  if(open)h+="</ol></section>"}
 res.innerHTML=h+ackHtml(K);
 if(focusK!=null){let L=res.querySelectorAll(".cxAck"),b=L[Math.min(focusK,L.length-1)];(b||PG.querySelector("#cfTitle")).focus({preventScroll:!!b})}}

PG.addEventListener("click",e=>{let c=e.target.closest("[data-cf-area],[data-cf-kind]");if(!c)return;let t=c.hasAttribute("data-cf-area")?"area":"kind";ST[t]=c.getAttribute("data-cf-"+t);draw();
 let n=PG.querySelector(`[data-cf-${t}="${CSS.escape(ST[t])}"]`);if(n)n.focus()});

/* ---------- İşlemler ---------- */
window.cxAck=function(b,k){if(typeof grAck!=="function"||!requireProject())return;grAck(b);if(typeof pdSync==="function")pdSync();count();draw(k)};
window.cfUnack=function(key){if(typeof grUnack!=="function"||!requireProject())return;grUnack(key);if(typeof pdSync==="function")pdSync();count();draw()};
window.cfField=function(id){let f=FI[id];if(f)goToField(f.section,f.id)};
window.cfReset=function(){ST.q="";ST.area="all";ST.kind="all";let i=PG.querySelector("#cfQ");if(i)i.value="";draw()};

/* Kararlar değişince sayaç ve açık sayfa tazelenir */
let T=0;const later=()=>{if(!T)T=requestAnimationFrame(()=>{T=0;count();if(!isOn())return;let a=document.activeElement,k=a&&a.closest&&a.closest(".pqItem")&&a.closest(".pqItem").dataset.cfK!=null?+a.closest(".pqItem").dataset.cfK:null;if(a&&a.id==="cfQ")draw();else draw(k)})};
["renderProgress","renderRules"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});

/* ---------- Açılır menüde "Sayfada aç" ---------- */
function addOpen(){let m=document.getElementById("grCfMenu");if(!m)return;
 if(!m.dataset.cfObs){m.dataset.cfObs="1";new MutationObserver(addOpen).observe(m,{childList:true})}
 let h=m.querySelector(".grCfHead");if(h&&!h.querySelector(".pqOpen")){let b=document.createElement("button");b.type="button";b.className="pqOpen";b.textContent="Sayfada aç ⤢";b.title="Çelişkileri tam sayfada göster";b.onclick=()=>window.cfGo();h.insertBefore(b,h.querySelector(".grCfX"))}}
{const _tg=window.grCfToggle;if(typeof _tg==="function")window.grCfToggle=function(){let r=_tg.apply(this,arguments);addOpen();return r}}

nav();count();setTimeout(count,0);
window.cfDebug={items,acked,draw,ST,isOn,count};
})();
