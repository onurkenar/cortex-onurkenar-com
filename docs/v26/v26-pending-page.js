/* Onay bekleyenler sayfası (2026-12-15, kullanıcı isteği: "Onay Bekleyenler menüsünü sayfa olarak da görebilmeliyim").
   Kaynak docs/v26/v26-pending-page.js → docs/v26/onay_sayfasi_ekle.py. Sayfa #pendingPage (showPage("pending")), sınıf öneki pq.
   Üst şeritteki ⏳ açılır menüsü (v26-cortex-h) aynen kalır; başlığına "Sayfada aç" düğmesi eklenir.
   Modül şeridinde "Onay bekleyenler" (Yapılacaklar'dan sonra, bekleyen sayısıyla; 2026-12-15 kullanıcı isteği), çekmecede #sidePendBtn.
   Liste: window.CH.pdList() (notlardaki [[?]] işaretli maddeler) + grAllConflicts() içindeki k === "Hatırlatma" kayıtları.
   Sayfada notun tamamı, arama, ana menü alanı süzgeci, alan → bölüm gruplaması, bölümü / görünenleri toplu onay var.
   Onay window.pdOk / pdOkAll, kapatma grAck ile — veri ve kayıt biçimi değişmez. Test kancası: window.pqDebug. */
(function(){
if(typeof showPage!=="function"||typeof configPage==="undefined")return;
const E2=x=>typeof E==="function"?E(x):String(x==null?"":x),q=v=>E2(JSON.stringify(v));
const PEND=/^\s*\[\[\?\]\]\s*/,LONG=420;
const ST={q:"",area:"all"};
const nrm=t=>typeof norm==="function"?norm(t):String(t||"").toLocaleLowerCase("tr");
const has=(h,w)=>typeof hit==="function"?hit(h,w):h.includes(w);

/* ---------- Veri ---------- */
function pend(){try{return window.CH&&typeof CH.pdList==="function"?CH.pdList():[]}catch(e){return[]}}
function rems(){try{return typeof grAllConflicts==="function"?grAllConflicts().filter(c=>c.k==="Hatırlatma"):[]}catch(e){return[]}}
const ready=()=>typeof projectReady!=="function"||projectReady();
const MT=()=>window.MT_NUM||{};
function areaOf(f){let s=SI[f.section];try{return typeof AREA==="function"?AREA(s):(s&&s.area)||"project"}catch(e){return"project"}}
function areaName(a){if(a==="project")return"Kararlar";try{if(typeof AREA_LB!=="undefined"&&AREA_LB[a])return AREA_LB[a]}catch(e){}return a}
const areaLb=a=>{let n=MT()[a];return (n?n+". ":"")+areaName(a)};
const fNum=id=>typeof window.fieldNum==="function"?window.fieldNum(id)||"":"";
const sNum=id=>typeof window.secNum==="function"?window.secNum(id)||"":"";
const plain=t=>{t=String(t||"").replace(PEND,"");return (typeof fnPlain==="function"?fnPlain(t):t).trim()};
let FIX=null;const fIdx=id=>{if(!FIX){FIX={};F.forEach((f,i)=>FIX[f.id]=i)}return FIX[id]==null?1e5:FIX[id]};
function items(){return pend().map(x=>{let f=FI[x.id];if(!f)return null;let a=areaOf(f),s=SI[f.section]||{},tx=plain(x.t);
 return {id:x.id,i:x.i,f,a,sec:f.section,tx,ord:(MT()[a]||99)*1e7+fIdx(x.id)*50+x.i,
  hay:nrm([fNum(x.id),s.name,f.label,f.en,areaName(a),tx].filter(Boolean).join(" "))}}).filter(Boolean).sort((a,b)=>a.ord-b.ord)}
function match(it){if(ST.area!=="all"&&it.a!==ST.area)return false;let w=nrm(ST.q);return !w||has(it.hay,w)}

/* ---------- Sayfa ---------- */
const PG=document.createElement("section");PG.id="pendingPage";PG.setAttribute("aria-labelledby","pqTitle");
configPage.parentNode.insertBefore(PG,configPage);
const isOn=()=>PG.classList.contains("active");
const ICON="M6 2h12M6 22h12M7 2v4a5 5 0 0 0 10 0V2M7 22v-4a5 5 0 0 1 10 0v4";
function nav(){let rail=document.getElementById("modRail");if(rail&&!rail.querySelector('[data-mod="pending"]')){let b=document.createElement("button");b.type="button";b.className="mrBtn";b.dataset.mod="pending";b.title="Onay bekleyenler — taslak notlar ve hatırlatmalar";b.setAttribute("aria-label","Onay bekleyenler");b.innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="${ICON}"/></svg><span>Onay bekleyenler</span><small class="mrProg pqRailN" hidden></small>`;b.onclick=()=>window.pqGo();
  let t=rail.querySelector('[data-mod="todo"]');rail.insertBefore(b,t?t.nextSibling:(rail.querySelector('[data-mod="library"]')||rail.querySelector('[data-mod="docs"]')))}
 if(!document.getElementById("sidePendBtn")){let t=document.getElementById("sideTodoBtn"),ref=t?t.nextSibling:(document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn"));let par=t?t.parentNode:ref&&ref.parentNode;
  if(par){let s=document.createElement("button");s.type="button";s.id="sidePendBtn";s.innerHTML="⏳ &nbsp; Onay bekleyenler";s.onclick=()=>window.pqGo();par.insertBefore(s,ref||null)}}}
function count(){let n=0;if(ready())n=pend().length+rems().length;
 let r=document.querySelector('#modRail [data-mod="pending"] .pqRailN');if(r){r.hidden=!n;r.textContent=n?n+" kayıt":""}
 let b=document.querySelector('#modRail [data-mod="pending"]');if(b)b.title="Onay bekleyenler"+(n?" — "+n+" kayıt":" — bekleyen yok");
 let s=document.getElementById("sidePendBtn");if(s)s.innerHTML="⏳ &nbsp; Onay bekleyenler"+(n?` <span class="pqSideN">${n}</span>`:"")}
function sync(){let on=isOn(),rail=document.getElementById("modRail");
 if(rail){let b=rail.querySelector('[data-mod="pending"]');if(on)rail.querySelectorAll(".mrBtn").forEach(x=>{let a=x===b;x.classList.toggle("active",a);x.toggleAttribute("aria-current",a)});else if(b){b.classList.remove("active");b.removeAttribute("aria-current")}}
 let s=document.getElementById("sidePendBtn");if(s){s.classList.toggle("active",on);s.toggleAttribute("aria-current",on)}
 if(on)document.documentElement.classList.add("v26NoSide")}
const _sp=showPage;
showPage=function(p){if(p==="pending"){if(typeof pdClose==="function")pdClose();_sp("config");configPage.classList.add("hidden");PG.classList.add("active");shell();window.scrollTo(0,0);sync();return}
 PG.classList.remove("active");_sp(p);sync()};
if(typeof areaBtn==="function"){const _ab=areaBtn;areaBtn=function(){_ab();if(isOn())sync()}}
window.pqGo=function(){if(typeof closeNav==="function")closeNav();showPage("pending")};

function shell(){PG.innerHTML=`<div class="pqHead"><div><p class="pqEye">Notlar · taslak işaretleri</p><h1 id="pqTitle" tabindex="-1">Onay bekleyenler</h1>
<p class="pqLead">Notlarda ve ek açıklamalarda “taslak — onaylanmadı” (<b class="pqMark">[[?]]</b>) işaretli maddeler ile kapatılana kadar görünen hatırlatmalar. Onaylanmamış not kurallara, Claude promptuna ve talimat dosyasına bu etiketle girer; onaylayınca etiket kalkar.</p></div>
<div class="pqStats" id="pqStats" aria-live="polite"></div></div>
<div class="pqBar"><div class="pqTools"><label class="pqSr" for="pqQ">Onay bekleyenlerde ara</label><input id="pqQ" type="search" autocomplete="off" placeholder="Karar, bölüm, numara ya da not metninde ara…" value="${E2(ST.q)}">
<span id="pqBulk"></span><button type="button" class="btn pqBack" onclick="showPage('config')">← Kararlara dön</button></div>
<div class="pqChips" id="pqChips" role="group" aria-label="Ana menü alanına göre süz"></div></div>
<div id="pqRes"></div>`;
 let i=PG.querySelector("#pqQ");i.addEventListener("input",()=>{ST.q=i.value;draw()});draw()}

function chip(a,t,n){let on=ST.area===a;return `<button type="button" class="pqChip${on?" on":""}" data-pq-area="${E2(a)}" aria-pressed="${on}">${E2(t)} <span>${n}</span></button>`}
function itemHtml(it,k){let lg=it.tx.length>LONG,num=fNum(it.id);
 return `<li class="pqItem" data-pq-k="${k}"><div class="pqTop"><span class="pqK">Onay bekliyor</span><b>${num?`<span class="pqNum">${E2(num)}</span> `:""}${E2(it.f.label)}</b></div>
<div class="pqTx${lg?" pqClamp":""}">${E2(it.tx)}</div>${lg?`<button type="button" class="linkBtn pqMore" aria-expanded="false">Tamamını göster</button>`:""}
<div class="pqActs"><button type="button" class="btn pqOk" onclick="pqOk(${q(it.id)},${it.i},${k})">Onayla</button><button type="button" class="btn pqGoF" onclick="pqField(${q(it.id)})">Karara git →</button></div></li>`}
function remHtml(H){if(!H.length)return"";return `<section class="pqSec pqRems" aria-labelledby="pqRemH"><div class="pqSecH"><h2 id="pqRemH">Hatırlatmalar <small>${H.length}</small></h2></div>
<p class="pqNote">Kapatılana kadar her açılışta görünür; kapatılan hatırlatma Çelişkiler › Kabul edilmiş riskler altında geri alınabilir.</p><ol class="pqList">${H.map(c=>{let f=FI[c.id],g=c.flag&&c.flag!==c.id&&FI[c.flag];
 return `<li class="pqItem"><div class="pqTop"><span class="pqK rem">Hatırlatma</span><b>${f?`${fNum(f.id)?`<span class="pqNum">${E2(fNum(f.id))}</span> `:""}${E2((SI[f.section]||{}).name||"")} › ${E2(f.label)}`:E2(c.id)}</b></div><div class="pqTx">${E2(c.m)}</div>
<div class="pqActs">${f?`<button type="button" class="btn" onclick="pqField(${q(f.id)})">Karara git →</button>`:""}${g?`<button type="button" class="btn" onclick="pqField(${q(g.id)})">Diğer karara git →</button>`:""}<button type="button" class="btn" data-ack="${E2(typeof grAckKey==="function"?grAckKey(c):"")}" data-id="${E2(c.id)}" data-m="${E2(c.m)}" onclick="pqAck(this)">Kapat</button></div></li>`}).join("")}</ol></section>`}

let LAST=[];
function draw(focusK){if(!isOn())return;let st=PG.querySelector("#pqStats"),ch=PG.querySelector("#pqChips"),res=PG.querySelector("#pqRes"),bk=PG.querySelector("#pqBulk");if(!res)return;
 if(!ready()){st.innerHTML="";ch.innerHTML="";bk.innerHTML="";LAST=[];res.innerHTML=`<div class="pqEmpty"><b>Proje henüz açılmadı.</b><p>Onay bekleyen notları görmek için önce Proje Adı'nı girin ya da proje dosyasını açın.</p><button type="button" class="btn" onclick="requireProject()">Proje Adı'na git →</button></div>`;return}
 let A=items(),H=rems(),V=A.filter(match);LAST=V;
 let nf=new Set(A.map(x=>x.id)).size;
 st.innerHTML=`<span><b>${A.length}</b> not</span><span><b>${nf}</b> karar</span><span><b>${H.length}</b> hatırlatma</span>`;
 let cnt={};A.forEach(x=>cnt[x.a]=(cnt[x.a]||0)+1);let AR=Object.keys(cnt).sort((a,b)=>(MT()[a]||99)-(MT()[b]||99));
 if(ST.area!=="all"&&!cnt[ST.area])ST.area="all",V=A.filter(match),LAST=V;
 ch.innerHTML=A.length?chip("all","Tümü",A.length)+AR.map(a=>chip(a,areaLb(a),cnt[a])).join(""):"";
 let filt=ST.area!=="all"||!!nrm(ST.q);
 bk.innerHTML=V.length>1?`<button type="button" class="btn dark pqAll" onclick="pqOkVisible()">${filt?"Görünenleri onayla":"Hepsini onayla"} (${V.length})</button>`:"";
 let h="";
 if(!A.length&&!H.length)h=`<div class="pqEmpty"><b>✓ Onay bekleyen not ya da hatırlatma yok.</b><p>Notlara <b class="pqMark">[[?]]</b> ile başlayan madde yazınca burada listelenir.</p></div>`;
 else if(A.length&&!V.length)h=`<div class="pqEmpty"><b>Süzgeçle eşleşen not yok.</b><p><button type="button" class="linkBtn" onclick="pqReset()">Süzgeci temizle</button></p></div>`;
 else{let k=0,curA=null,curS=null,open=false;
  V.forEach(it=>{if(it.a!==curA){if(open){h+="</ol></section>";open=false}curA=it.a;curS=null;h+=`<h2 class="pqArea">${E2(areaLb(it.a))}</h2>`}
   if(it.sec!==curS){if(open)h+="</ol></section>";curS=it.sec;let s=SI[it.sec]||{name:it.sec},n=V.filter(x=>x.sec===it.sec).length,sn=sNum(it.sec);
    h+=`<section class="pqSec"><div class="pqSecH"><h3>${sn?`<span class="pqNum">${E2(sn)}</span> `:""}${E2(s.name)} <small>${n}</small></h3>${n>1?`<button type="button" class="linkBtn" onclick="pqOkSec(${q(it.sec)})">Bu bölümdekileri onayla (${n})</button>`:""}</div><ol class="pqList">`;open=true}
   h+=itemHtml(it,k++)});
  if(open)h+="</ol></section>"}
 res.innerHTML=h+remHtml(H);
 if(focusK!=null){let L=res.querySelectorAll(".pqOk"),b=L[Math.min(focusK,L.length-1)];(b||PG.querySelector("#pqTitle")).focus({preventScroll:!!b})}}

PG.addEventListener("click",e=>{let c=e.target.closest("[data-pq-area]");if(c){ST.area=c.dataset.pqArea;draw();let n=PG.querySelector(`[data-pq-area="${CSS.escape(ST.area)}"]`);if(n)n.focus();return}
 let m=e.target.closest(".pqMore");if(m){let t=m.previousElementSibling,o=t.classList.toggle("pqClamp");m.textContent=o?"Tamamını göster":"Kısalt";m.setAttribute("aria-expanded",String(!o))}});

/* ---------- İşlemler ---------- */
const refresh=()=>{if(typeof pdSync==="function")pdSync()};
window.pqOk=function(id,i,k){if(!requireProject())return;if(typeof pdOk==="function")pdOk(id,i);draw(k)};
function okMany(L,what){if(!L.length||!requireProject())return;if(L.length>1&&!confirm(`${what}: ${L.length} not onaylansın mı? “Taslak — onaylanmadı” etiketi kalkar.`))return;
 if(L.length===items().length&&typeof pdOkAll==="function")pdOkAll();else L.forEach(x=>{if(typeof pdOk==="function")pdOk(x.id,x.i)});draw(0)}
window.pqOkVisible=()=>okMany(LAST.slice(),ST.area!=="all"||nrm(ST.q)?"Görünen notlar":"Bütün notlar");
window.pqOkSec=sec=>okMany(LAST.filter(x=>x.sec===sec),(SI[sec]||{name:sec}).name);
window.pqAck=function(b){if(typeof grAck==="function")grAck(b);refresh();draw()};
window.pqField=function(id){let f=FI[id];if(f)goToField(f.section,f.id)};
window.pqReset=function(){ST.q="";ST.area="all";let i=PG.querySelector("#pqQ");if(i)i.value="";draw()};

/* Başka yerden (açılır menü, alan notu, çelişkiler) değişince sayfa tazelenir */
let T=0;const later=()=>{if(!T)T=requestAnimationFrame(()=>{T=0;count();if(!isOn())return;let a=document.activeElement,k=a&&a.closest&&a.closest(".pqItem")?+a.closest(".pqItem").dataset.pqK:null;if(a&&a.id==="pqQ")draw();else draw(k)})};
["renderProgress","renderRules"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});
["pdOk","pdOkAll"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});

/* ---------- Açılır menüde "Sayfada aç" ---------- */
function addOpen(){let m=document.getElementById("pdMenu");if(!m)return;
 if(!m.dataset.pqObs){m.dataset.pqObs="1";new MutationObserver(addOpen).observe(m,{childList:true})}
 let h=m.querySelector(".grCfHead");if(h&&!h.querySelector(".pqOpen")){let b=document.createElement("button");b.type="button";b.className="pqOpen";b.textContent="Sayfada aç ⤢";b.title="Onay bekleyenleri tam sayfada göster";b.onclick=()=>window.pqGo();h.insertBefore(b,h.querySelector(".grCfX"))}}
{const _tg=window.pdToggle;if(typeof _tg==="function")window.pdToggle=function(){let r=_tg.apply(this,arguments);addOpen();return r}}

nav();count();setTimeout(count,0);
window.pqDebug={items,rems,draw,ST,isOn,count};
})();
