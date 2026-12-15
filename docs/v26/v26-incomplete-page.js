/* Yarım kalan maddeler sayfası (2026-12-15, kullanıcı isteği: "Yarım kalan ve Ajan seçilmemiş menülerini de sayfa olarak ekle").
   Kaynak docs/v26/v26-incomplete-page.js → docs/v26/yarim_ajan_sayfasi_ekle.py. Sayfa #incPage (showPage("incomplete")), sınıf öneki iz;
   görünüm Onay bekleyenler sayfasının pq, rozetler Çelişkiler sayfasının cx sınıflarını kullanır.
   Üst şeritteki ◐ "Yarım kalan" açılır menüsü (v26-review, icToggle) aynen kalır; başlığına "Sayfada aç" eklenir.
   Modül şeridinde "Yarım kalan" (MCP önerileri'nden sonra, sayıyla), çekmecede #sideIcBtn.
   Liste window.incList() → {sec (yarım bölümler), mx (boş satırlı tablolar), req (verilmemiş zorunlu kararlar), off (uyarılmayan bölümler)};
   "Bu bölüm için uyarma" / "Yeniden uyar" icOff, "Karara git" goToField. Menüdeki 6 kararlık kısaltma sayfada yok: bütün eksik kararlar listelenir.
   Veri ve kayıt biçimi değişmez. Test kancası: window.izDebug. */
(function(){
if(typeof showPage!=="function"||typeof configPage==="undefined"||typeof window.incList!=="function")return;
const E2=x=>typeof E==="function"?E(x):String(x==null?"":x),q=v=>E2(JSON.stringify(v));
const ST={q:"",area:"all",kind:"all"};
const nrm=t=>typeof norm==="function"?norm(t):String(t||"").toLocaleLowerCase("tr");
const has=(h,w)=>typeof hit==="function"?hit(h,w):h.includes(w);
const ready=()=>typeof projectReady!=="function"||projectReady();
const MT=()=>window.MT_NUM||{};
function areaOf(s){try{return typeof AREA==="function"?AREA(s):(s&&s.area)||"project"}catch(e){return"project"}}
function areaName(a){if(a==="project")return"Kararlar";try{if(typeof AREA_LB!=="undefined"&&AREA_LB[a])return AREA_LB[a]}catch(e){}return a}
const areaLb=a=>{let n=MT()[a];return (n?n+". ":"")+areaName(a)};
const fNum=id=>typeof window.fieldNum==="function"?window.fieldNum(id)||"":"";
const sNum=id=>typeof window.secNum==="function"?window.secNum(id)||"":"";
const fLb=f=>(fNum(f.id)?fNum(f.id)+" ":"")+f.label;
const KIND={sec:"Yarım bölüm",mx:"Boş satırlı tablo",req:"Zorunlu karar"};

/* ---------- Veri ---------- */
function inc(){try{return ready()?window.incList():{sec:[],mx:[],req:[],off:[],n:0}}catch(e){return{sec:[],mx:[],req:[],off:[],n:0}}}
let SO=null;const so=id=>{if(!SO){SO={};DATA.sections.forEach((s,i)=>SO[s.id]=i)}return SO[id]==null?1e4:SO[id]};
function items(){let I=inc(),L=[];
 I.sec.forEach(it=>L.push({kind:"sec",s:it.s,it}));I.mx.forEach(it=>L.push({kind:"mx",s:SI[it.f.section],it}));I.req.forEach(f=>L.push({kind:"req",s:SI[f.section],f}));
 L.forEach(x=>{x.a=areaOf(x.s);x.ord=(MT()[x.a]||99)*1e6+so(x.s.id)*10+({sec:0,mx:1,req:2})[x.kind];
  let t=x.kind==="sec"?[x.s.name,...x.it.miss.map(fLb)]:x.kind==="mx"?[fLb(x.it.f),...x.it.rows.map(r=>r.label)]:[fLb(x.f)];
  x.hay=nrm([sNum(x.s.id),x.s.name,areaName(x.a),KIND[x.kind],...t].join(" "))});
 return {L:L.sort((a,b)=>a.ord-b.ord),off:I.off||[]}}
function match(x,skip){if(skip!=="area"&&ST.area!=="all"&&x.a!==ST.area)return false;if(skip!=="kind"&&ST.kind!=="all"&&x.kind!==ST.kind)return false;let w=nrm(ST.q);return !w||has(x.hay,w)}

/* ---------- Sayfa ---------- */
const PG=document.createElement("section");PG.id="incPage";PG.setAttribute("aria-labelledby","izTitle");
configPage.parentNode.insertBefore(PG,configPage);
const isOn=()=>PG.classList.contains("active");
const ICON="M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18ZM12 3v18";
function nav(){let rail=document.getElementById("modRail");if(rail&&!rail.querySelector('[data-mod="incomplete"]')){let b=document.createElement("button");b.type="button";b.className="mrBtn";b.dataset.mod="incomplete";b.setAttribute("aria-label","Yarım kalan maddeler");b.innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="${ICON}"/></svg><span>Yarım kalan</span><small class="mrProg izRailN" hidden></small>`;b.onclick=()=>window.izGo();
  let p=["mcprec","review","conflicts","pending","todo"].map(k=>rail.querySelector(`[data-mod="${k}"]`)).find(Boolean);rail.insertBefore(b,p?p.nextSibling:(rail.querySelector('[data-mod="library"]')||rail.querySelector('[data-mod="docs"]')))}
 if(!document.getElementById("sideIcBtn")){let t=["sideMrBtn","sideRvBtn","sideCfBtn","sidePendBtn","sideTodoBtn"].map(i=>document.getElementById(i)).find(Boolean),ref=t?t.nextSibling:(document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn")),par=t?t.parentNode:ref&&ref.parentNode;
  if(par){let s=document.createElement("button");s.type="button";s.id="sideIcBtn";s.innerHTML="◐ &nbsp; Yarım kalan";s.onclick=()=>window.izGo();par.insertBefore(s,ref||null)}}}
function count(){let n=inc().n||0;
 let b=document.querySelector('#modRail [data-mod="incomplete"]'),r=b&&b.querySelector(".izRailN");if(r){r.hidden=!n;r.textContent=n?n+" madde":""}
 if(b)b.title="Yarım kalan maddeler"+(n?" — "+n+" madde: bölüm, tablo ya da zorunlu karar":" — yarım kalan madde yok");
 let s=document.getElementById("sideIcBtn");if(s)s.innerHTML="◐ &nbsp; Yarım kalan"+(n?` <span class="pqSideN">${n}</span>`:"")}
function sync(){let on=isOn(),rail=document.getElementById("modRail");
 if(rail){let b=rail.querySelector('[data-mod="incomplete"]');if(on)rail.querySelectorAll(".mrBtn").forEach(x=>{let a=x===b;x.classList.toggle("active",a);x.toggleAttribute("aria-current",a)});else if(b){b.classList.remove("active");b.removeAttribute("aria-current")}}
 let s=document.getElementById("sideIcBtn");if(s){s.classList.toggle("active",on);s.toggleAttribute("aria-current",on)}
 if(on)document.documentElement.classList.add("v26NoSide")}
const _sp=showPage;
showPage=function(p){if(p==="incomplete"){if(typeof icClose==="function")icClose();_sp("config");configPage.classList.add("hidden");PG.classList.add("active");shell();window.scrollTo(0,0);sync();return}
 PG.classList.remove("active");_sp(p);sync()};
if(typeof areaBtn==="function"){const _ab=areaBtn;areaBtn=function(){_ab();if(isOn())sync()}}
window.izGo=function(){if(typeof closeNav==="function")closeNav();showPage("incomplete")};

function shell(){PG.innerHTML=`<div class="pqHead"><div><p class="pqEye">Kararlar · tamamlanma denetimi</p><h1 id="izTitle" tabindex="-1">Yarım kalan maddeler</h1>
<p class="pqLead">Başlanmış ama bitirilmemiş bölümler, bazı satırları seçilmemiş tablolar ve verilmemiş zorunlu kararlar. Bir bölümü bilerek yarım bırakıyorsanız “Bu bölüm için uyarma”yı seçin; uyarılmayan bölümler aşağıda listelenir ve yeniden açılabilir.</p></div>
<div class="pqStats" id="izStats" aria-live="polite"></div></div>
<div class="pqBar"><div class="pqTools"><label class="pqSr" for="izQ">Yarım kalan maddelerde ara</label><input id="izQ" type="search" autocomplete="off" placeholder="Bölüm, karar, numara ya da tablo satırında ara…" value="${E2(ST.q)}">
<button type="button" class="btn" onclick="showPage('config')">← Kararlara dön</button></div>
<div class="pqChips" id="izKinds" role="group" aria-label="Türe göre süz"></div><div class="pqChips" id="izAreas" role="group" aria-label="Ana menü alanına göre süz"></div></div>
<div id="izRes"></div>`;
 let i=PG.querySelector("#izQ");i.addEventListener("input",()=>{ST.q=i.value;draw()});draw()}

function chip(t,v,lb,n){let on=ST[t]===v;return `<button type="button" class="pqChip${on?" on":""}" data-iz-${t}="${E2(v)}" aria-pressed="${on}">${E2(lb)} <span>${n}</span></button>`}
const goF=(f,lb)=>`<button type="button" class="linkBtn izF" onclick="izField(${q(f.id)})">${E2(lb||fLb(f))}</button>`;
function secBody(it,offMode){let n=it.fs.length,d=it.done.length,p=n?Math.round(d/n*100):0;
 return `<div class="izBar" role="img" aria-label="${d} / ${n} karar verildi"><i style="width:${p}%"></i></div>
<div class="izMiss"><span>Bekleyen ${it.miss.length} karar</span>${it.miss.map(f=>goF(f)).join("")}</div>
<div class="pqActs">${offMode?`<button type="button" class="btn" onclick="izOff(${q(it.s.id)},0)">Yeniden uyar</button>`:`<button type="button" class="btn dark izGoNext" onclick="izField(${q(it.miss[0].id)})">Sıradaki eksik karara git →</button><button type="button" class="btn" onclick="izOff(${q(it.s.id)},1)">Bu bölüm için uyarma</button>`}</div>`}
function itemHtml(x,k){let s=x.s,sn=sNum(s.id);
 if(x.kind==="sec")return `<li class="pqItem" data-iz-k="${k}"><div class="pqTop"><span class="pqK cxWarn">${x.it.done.length} / ${x.it.fs.length} karar verildi</span><b>${sn?`<span class="pqNum">${E2(sn)}</span> `:""}${E2(s.name)}</b><span class="izKind">Yarım bölüm</span></div>${secBody(x.it)}</li>`;
 if(x.kind==="mx")return `<li class="pqItem" data-iz-k="${k}"><div class="pqTop"><span class="pqK cxWarn">${x.it.rows.length} satır seçilmedi</span><b>${E2(fLb(x.it.f))}</b><span class="izKind">Tablo</span></div>
<div class="izMiss"><span>Seçilmeyen satırlar</span><div class="pqTx">${E2(x.it.rows.map(r=>r.label).join(", "))}</div></div><div class="pqActs"><button type="button" class="btn dark izGoNext" onclick="izField(${q(x.it.f.id)})">Karara git →</button></div></li>`;
 return `<li class="pqItem" data-iz-k="${k}"><div class="pqTop"><span class="pqK cxBad">Zorunlu</span><b>${E2(fLb(x.f))}</b><span class="izKind">Verilmemiş zorunlu karar</span></div><div class="pqActs"><button type="button" class="btn dark izGoNext" onclick="izField(${q(x.f.id)})">Karara git →</button></div></li>`}
function offHtml(O){if(!O.length)return"";return `<section class="pqSec pqRems" aria-labelledby="izOffH"><div class="pqSecH"><h2 id="izOffH">Uyarılmayan yarım bölümler <small>${O.length}</small></h2></div>
<p class="pqNote">“Bu bölüm için uyarma” seçilen bölümler: üst şeritte, sol menüde ve rehberde uyarı göstermez. Yeniden uyarınca listeye döner.</p><ol class="pqList">${O.map(it=>{let sn=sNum(it.s.id);
 return `<li class="pqItem"><div class="pqTop"><span class="pqK">${it.done.length} / ${it.fs.length} karar verildi</span><b>${sn?`<span class="pqNum">${E2(sn)}</span> `:""}${E2(it.s.name)}</b><span class="izKind">${E2(areaLb(areaOf(it.s)))}</span></div>${secBody(it,1)}</li>`}).join("")}</ol></section>`}

function draw(focusK){if(!isOn())return;let st=PG.querySelector("#izStats"),ck=PG.querySelector("#izKinds"),ca=PG.querySelector("#izAreas"),res=PG.querySelector("#izRes");if(!res)return;
 if(!ready()){st.innerHTML=ck.innerHTML=ca.innerHTML="";res.innerHTML=`<div class="pqEmpty"><b>Proje henüz açılmadı.</b><p>Yarım kalan maddeleri görmek için önce Proje Adı'nı girin ya da proje dosyasını açın.</p><button type="button" class="btn" onclick="requireProject()">Proje Adı'na git →</button></div>`;return}
 let {L,off}=items(),kc={},ac={};
 L.forEach(x=>kc[x.kind]=(kc[x.kind]||0)+1);if(ST.kind!=="all"&&!kc[ST.kind])ST.kind="all";
 L.filter(x=>match(x,"area")).forEach(x=>ac[x.a]=(ac[x.a]||0)+1);if(ST.area!=="all"&&!ac[ST.area])ST.area="all";
 let V=L.filter(x=>match(x));
 st.innerHTML=`<span><b>${kc.sec||0}</b> yarım bölüm</span><span><b>${kc.mx||0}</b> tablo</span><span><b>${kc.req||0}</b> zorunlu</span><span><b>${off.length}</b> uyarılmayan</span>`;
 let KS=["sec","mx","req"].filter(k=>kc[k]);
 ck.innerHTML=KS.length>1?chip("kind","all","Bütün türler",L.length)+KS.map(k=>chip("kind",k,KIND[k],kc[k])).join(""):"";
 let AR=Object.keys(ac).sort((a,b)=>(MT()[a]||99)-(MT()[b]||99));
 ca.innerHTML=L.length?chip("area","all","Bütün alanlar",L.filter(x=>match(x,"area")).length)+AR.map(a=>chip("area",a,areaLb(a),ac[a])).join(""):"";
 let h="";
 if(!L.length)h=`<div class="pqEmpty"><b>✓ Yarım kalan madde yok.</b><p>Başlanan bölümlerin bütün kararları, tabloların bütün satırları ve zorunlu kararlar verilmiş.</p></div>`;
 else if(!V.length)h=`<div class="pqEmpty"><b>Süzgeçle eşleşen madde yok.</b><p><button type="button" class="linkBtn" onclick="izReset()">Süzgeci temizle</button></p></div>`;
 else{let k=0,curA=null;h+="";
  V.forEach(x=>{if(x.a!==curA){if(curA!==null)h+="</ol></section>";curA=x.a;h+=`<h2 class="pqArea">${E2(areaLb(x.a))}</h2><section class="pqSec"><ol class="pqList">`}h+=itemHtml(x,k++)});
  h+="</ol></section>"}
 res.innerHTML=h+offHtml(off);
 if(focusK!=null){let B=res.querySelectorAll(".izGoNext"),b=B[Math.min(focusK,B.length-1)];(b||PG.querySelector("#izTitle")).focus({preventScroll:!!b})}}

PG.addEventListener("click",e=>{let c=e.target.closest("[data-iz-area],[data-iz-kind]");if(!c)return;let t=c.hasAttribute("data-iz-area")?"area":"kind";ST[t]=c.getAttribute("data-iz-"+t);draw();
 let n=PG.querySelector(`[data-iz-${t}="${CSS.escape(ST[t])}"]`);if(n)n.focus()});

/* ---------- İşlemler ---------- */
window.izOff=function(sid,on){if(typeof icOff!=="function"||!requireProject())return;let it=document.activeElement&&document.activeElement.closest(".pqItem"),k=it&&it.dataset.izK!=null?+it.dataset.izK:null;icOff(sid,on);count();draw(k)};
window.izField=function(id){let f=FI[id];if(f)goToField(f.section,f.id)};
window.izReset=function(){ST.q="";ST.area="all";ST.kind="all";let i=PG.querySelector("#izQ");if(i)i.value="";draw()};

let T=0;const later=()=>{if(!T)T=requestAnimationFrame(()=>{T=0;count();if(!isOn())return;let a=document.activeElement,it=a&&a.closest&&a.closest(".pqItem"),k=it&&it.dataset.izK!=null?+it.dataset.izK:null;if(a&&a.id==="izQ")draw();else draw(k)})};
["renderProgress","renderRules","renderSideNav"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});

/* ---------- Açılır menüde "Sayfada aç" ---------- */
function addOpen(){let m=document.getElementById("icMenu");if(!m)return;
 if(!m.dataset.izObs){m.dataset.izObs="1";new MutationObserver(addOpen).observe(m,{childList:true})}
 let h=m.querySelector(".grCfHead");if(h&&!h.querySelector(".pqOpen")){let b=document.createElement("button");b.type="button";b.className="pqOpen";b.textContent="Sayfada aç ⤢";b.title="Yarım kalan maddeleri tam sayfada göster";b.onclick=()=>window.izGo();h.insertBefore(b,h.querySelector(".grCfX"))}}
{const _t=window.icToggle;if(typeof _t==="function")window.icToggle=function(){let r=_t.apply(this,arguments);addOpen();return r}}

nav();count();setTimeout(count,0);
window.izDebug={items,draw,ST,isOn,count};
})();
