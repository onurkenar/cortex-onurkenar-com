/* MCP önerileri sayfası (2026-12-15, kullanıcı isteği: "header menüden 'Onay bekleyenler' gibi 'öneri'lerinde listelediği maddelere erişeyim").
   Kaynak docs/v26/v26-mcprec-page.js → docs/v26/mcp_oneri_sayfasi_ekle.py. Sayfa #mcpRecPage (showPage("mcprec")), sınıf öneki my;
   görünüm Onay bekleyenler sayfasının pq sınıflarını, rozet renkleri Çelişkiler sayfasının cx sınıflarını kullanır.
   Üst şeritteki ⇄ "MCP önerileri" açılır menüsü (v26-mcp-rec, mrToggle) aynen kalır; başlığına "Sayfada aç" eklenir.
   Modül şeridinde "MCP önerileri" (Kontrol listesi'nden sonra, projeye eklenmemiş öneri sayısıyla), çekmecede #sideMrBtn.
   Liste window.mrList(); işlemler mrAdd (Projeye ekle — kendiliğinden ekleme yok), mrHide (Gizle), mrGo (MCP ayrıntısı), mrAll.
   Gizlenen tek öneriyi geri getirme state.mcpRecOff'tan o kimliği siler (mrUnhide'ın tek kayıtlık karşılığı). Test kancası: window.myDebug. */
(function(){
if(typeof showPage!=="function"||typeof configPage==="undefined"||typeof window.mrList!=="function")return;
const E2=x=>typeof E==="function"?E(x):String(x==null?"":x),q=v=>E2(JSON.stringify(v));
const ST={q:"",st:"all"};
const nrm=t=>typeof norm==="function"?norm(t):String(t||"").toLocaleLowerCase("tr");
const has=(h,w)=>typeof hit==="function"?hit(h,w):h.includes(w);

/* ---------- Veri ---------- */
function all(){try{return ready()?window.mrList():[]}catch(e){return[]}}
const ready=()=>typeof projectReady!=="function"||projectReady();
const fNum=id=>typeof window.fieldNum==="function"?window.fieldNum(id)||"":"";
const tyName=x=>{try{return mcType(x.conn.type)[1]}catch(e){return""}};
const risk=x=>{let r=x.guide&&x.guide.risk;if(!r)return"";try{return (typeof MC_RISK!=="undefined"&&MC_RISK[r])||r}catch(e){return r}};
const desc=x=>String((x.guide&&x.guide.about)||x.desc||"").replace(/\s+/g," ").trim();
function data(){let L=all(),S=L.filter(o=>!o.hidden).sort((a,b)=>(a.x.on-b.x.on)||b.src.length-a.src.length||a.x.name.localeCompare(b.x.name,"tr"));
 S.forEach(o=>o.hay=nrm([o.x.name,o.x.vendor,tyName(o.x),desc(o.x),risk(o.x),...o.src].filter(Boolean).join(" ")));
 return {S,H:L.filter(o=>o.hidden).sort((a,b)=>a.x.name.localeCompare(b.x.name,"tr")),todo:S.filter(o=>!o.x.on)}}
function match(o,skip){if(skip!=="st"&&ST.st!=="all"&&(ST.st==="on")!==!!o.x.on)return false;let w=nrm(ST.q);return !w||has(o.hay,w)}

/* ---------- Sayfa ---------- */
const PG=document.createElement("section");PG.id="mcpRecPage";PG.setAttribute("aria-labelledby","myTitle");
configPage.parentNode.insertBefore(PG,configPage);
const isOn=()=>PG.classList.contains("active");
const ICON="M4 8h13l-3-3M20 16H7l3 3";
function nav(){let rail=document.getElementById("modRail");if(rail&&!rail.querySelector('[data-mod="mcprec"]')){let b=document.createElement("button");b.type="button";b.className="mrBtn";b.dataset.mod="mcprec";b.setAttribute("aria-label","MCP önerileri");b.innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="${ICON}"/></svg><span>MCP önerileri</span><small class="mrProg myRailN" hidden></small>`;b.onclick=()=>window.myGo();
  let p=["review","conflicts","pending","todo"].map(k=>rail.querySelector(`[data-mod="${k}"]`)).find(Boolean);rail.insertBefore(b,p?p.nextSibling:(rail.querySelector('[data-mod="library"]')||rail.querySelector('[data-mod="docs"]')))}
 if(!document.getElementById("sideMrBtn")){let t=["sideRvBtn","sideCfBtn","sidePendBtn","sideTodoBtn"].map(i=>document.getElementById(i)).find(Boolean),ref=t?t.nextSibling:(document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn")),par=t?t.parentNode:ref&&ref.parentNode;
  if(par){let s=document.createElement("button");s.type="button";s.id="sideMrBtn";s.innerHTML="⇄ &nbsp; MCP önerileri";s.onclick=()=>window.myGo();par.insertBefore(s,ref||null)}}}
function count(){let D=data(),n=D.todo.length,a=D.S.length;
 let b=document.querySelector('#modRail [data-mod="mcprec"]'),r=b&&b.querySelector(".myRailN");if(r){r.hidden=!a;r.textContent=n?n+" öneri":a?"✓ hepsi projede":""}
 if(b)b.title="MCP önerileri"+(n?" — "+n+" öneri projeye eklenmedi (toplam "+a+")":a?" — önerilen "+a+" MCP'nin hepsi projede":" — kararlarınızdan türeyen öneri yok");
 let s=document.getElementById("sideMrBtn");if(s)s.innerHTML="⇄ &nbsp; MCP önerileri"+(n?` <span class="pqSideN">${n}</span>`:"")}
function sync(){let on=isOn(),rail=document.getElementById("modRail");
 if(rail){let b=rail.querySelector('[data-mod="mcprec"]');if(on)rail.querySelectorAll(".mrBtn").forEach(x=>{let a=x===b;x.classList.toggle("active",a);x.toggleAttribute("aria-current",a)});else if(b){b.classList.remove("active");b.removeAttribute("aria-current")}}
 let s=document.getElementById("sideMrBtn");if(s){s.classList.toggle("active",on);s.toggleAttribute("aria-current",on)}
 if(on)document.documentElement.classList.add("v26NoSide")}
const _sp=showPage;
showPage=function(p){if(p==="mcprec"){if(typeof mrClose==="function")mrClose();_sp("config");configPage.classList.add("hidden");PG.classList.add("active");shell();window.scrollTo(0,0);sync();return}
 PG.classList.remove("active");_sp(p);sync()};
if(typeof areaBtn==="function"){const _ab=areaBtn;areaBtn=function(){_ab();if(isOn())sync()}}
window.myGo=function(){if(typeof closeNav==="function")closeNav();showPage("mcprec")};

function shell(){PG.innerHTML=`<div class="pqHead"><div><p class="pqEye">Ajanlar · MCP bağlantıları</p><h1 id="myTitle" tabindex="-1">MCP önerileri</h1>
<p class="pqLead">Verdiğiniz kararlardan ve Hizmet Kaydı'ndan türetilen MCP bağlantıları. Hiçbiri kendiliğinden projeye eklenmez; eklediğiniz MCP'ler Proje Kuralları'na, Claude promptuna ve <b>.mcp.json</b>'a girer. Eklemeden önce ayrıntıdaki risk ve bağlantı notlarını okuyun.</p></div>
<div class="pqStats" id="myStats" aria-live="polite"></div></div>
<div class="pqBar"><div class="pqTools"><label class="pqSr" for="myQ">MCP önerilerinde ara</label><input id="myQ" type="search" autocomplete="off" placeholder="MCP adı, firma, açıklama ya da öneren kararda ara…" value="${E2(ST.q)}">
<span id="myBulk"></span><button type="button" class="btn" onclick="mrAll()">Bütün MCP bağlantıları →</button></div>
<div class="pqChips" id="mySt" role="group" aria-label="Duruma göre süz"></div></div>
<div id="myRes"></div>`;
 let i=PG.querySelector("#myQ");i.addEventListener("input",()=>{ST.q=i.value;draw()});draw()}

function chip(v,lb,n){let on=ST.st===v;return `<button type="button" class="pqChip${on?" on":""}" data-my-st="${v}" aria-pressed="${on}">${E2(lb)} <span>${n}</span></button>`}
function srcHtml(o){let F2=o.fids.map(id=>FI[id]).filter(Boolean);
 return `<ul class="mySrc">${o.src.map(t=>`<li>${E2(t)}</li>`).join("")}</ul>${F2.length?`<div class="myGoF"><span>Öneren karar${F2.length>1?"lar":""}:</span> ${F2.map(f=>`<button type="button" class="linkBtn" onclick="myField(${q(f.id)})">${E2((fNum(f.id)?fNum(f.id)+" ":"")+f.label)} →</button>`).join(" ")}</div>`:""}`}
function itemHtml(o,k){let x=o.x,ty=tyName(x),rk=risk(x),d=desc(x);
 return `<li class="pqItem" data-my-k="${k}"><div class="pqTop"><span class="pqK ${x.on?"cxOk":"myK"}">${x.on?"✓ Projede":"Önerildi"}</span><b>${E2(x.name)}</b><span class="myVend">${E2([x.vendor,ty,rk?"Risk: "+rk:""].filter(Boolean).join(" · "))}</span></div>
${d?`<div class="pqTx">${E2(d)}</div>`:""}<div class="myWhy"><span>Neden önerildi</span>${srcHtml(o)}</div>
<div class="pqActs">${x.on?"":`<button type="button" class="btn dark myAdd" onclick="myAdd(${q([x.id])},${k})">Projeye ekle</button>`}<button type="button" class="btn myOpen" onclick="mrGo(${q(x.id)})">Ayrıntı ve kurulum →</button>${x.on?"":`<button type="button" class="btn" onclick="myHide(${q(x.id)},${k})">Gizle</button>`}</div></li>`}
function hidHtml(H){if(!H.length)return"";return `<section class="pqSec pqRems" aria-labelledby="myHidH"><div class="pqSecH"><h2 id="myHidH">Gizlenen öneriler <small>${H.length}</small></h2>${H.length>1?`<button type="button" class="linkBtn" onclick="myUnhideAll()">Hepsini geri getir</button>`:""}</div>
<ol class="pqList">${H.map(o=>`<li class="pqItem"><div class="pqTop"><span class="pqK">Gizlendi</span><b>${E2(o.x.name)}</b><span class="myVend">${E2(o.x.vendor||"")}</span></div>
<div class="pqActs"><button type="button" class="btn" onclick="myUnhide(${q(o.id)})">Geri getir</button><button type="button" class="btn" onclick="mrGo(${q(o.id)})">Ayrıntı →</button></div></li>`).join("")}</ol></section>`}

function draw(focusK){if(!isOn())return;let st=PG.querySelector("#myStats"),cs=PG.querySelector("#mySt"),res=PG.querySelector("#myRes"),bk=PG.querySelector("#myBulk");if(!res)return;
 if(!ready()){st.innerHTML=cs.innerHTML=bk.innerHTML="";res.innerHTML=`<div class="pqEmpty"><b>Proje henüz açılmadı.</b><p>MCP önerilerini görmek için önce Proje Adı'nı girin ya da proje dosyasını açın.</p><button type="button" class="btn" onclick="requireProject()">Proje Adı'na git →</button></div>`;return}
 let D=data(),S=D.S,V=S.filter(o=>match(o)),on=S.filter(o=>o.x.on).length,vt=V.filter(o=>!o.x.on);
 st.innerHTML=`<span><b>${D.todo.length}</b> eklenmedi</span><span><b>${on}</b> projede</span><span><b>${D.H.length}</b> gizli</span>`;
 cs.innerHTML=S.length?chip("all","Tümü",S.filter(o=>match(o,"st")).length)+chip("todo","Önerildi",S.filter(o=>!o.x.on&&match(o,"st")).length)+chip("on","Projede",S.filter(o=>o.x.on&&match(o,"st")).length):"";
 bk.innerHTML=vt.length>1?`<button type="button" class="btn dark" onclick="myAddVisible()">${ST.st!=="all"||nrm(ST.q)?"Görünen önerileri ekle":"Önerilenlerin hepsini ekle"} (${vt.length})</button>`:"";
 let h="";
 if(!S.length)h=`<div class="pqEmpty"><b>Gösterilecek MCP önerisi yok.</b><p>Öneriler kararlarınızdan (ör. barındırma, veritabanı, analitik, kaynak kod) ve Hizmet Kaydı'ndan türetilir.</p><button type="button" class="btn" onclick="mrAll()">Bütün MCP bağlantılarını gör →</button></div>`;
 else if(!V.length)h=`<div class="pqEmpty"><b>Süzgeçle eşleşen öneri yok.</b><p><button type="button" class="linkBtn" onclick="myReset()">Süzgeci temizle</button></p></div>`;
 else{let k=0,G=[["Projeye eklenmemiş",V.filter(o=>!o.x.on)],["Projede",V.filter(o=>o.x.on)]];
  G.forEach(([t,L])=>{if(!L.length)return;h+=`<section class="pqSec"><div class="pqSecH"><h3>${E2(t)} <small>${L.length}</small></h3></div><ol class="pqList">${L.map(o=>itemHtml(o,k++)).join("")}</ol></section>`})}
 res.innerHTML=h+hidHtml(D.H);
 if(focusK!=null){let L=res.querySelectorAll(".myOpen"),b=L[Math.min(focusK,L.length-1)];(b||PG.querySelector("#myTitle")).focus({preventScroll:!!b})}}

PG.addEventListener("click",e=>{let c=e.target.closest("[data-my-st]");if(!c)return;ST.st=c.dataset.mySt;draw();let n=PG.querySelector(`[data-my-st="${ST.st}"]`);if(n)n.focus()});

/* ---------- İşlemler ---------- */
const refresh=()=>{if(typeof mrSync==="function")mrSync();count()};
window.myAdd=function(ids,k){if(typeof mrAdd!=="function")return;mrAdd(ids);refresh();draw(k)};
window.myAddVisible=function(){if(!requireProject())return;let L=data().S.filter(o=>match(o)&&!o.x.on);if(!L.length)return;
 if(L.length>1&&!confirm(`${L.length} MCP projeye eklensin mi?\n\n${L.map(o=>"• "+o.x.name).join("\n")}\n\nEklenenler Proje Kuralları'na, Claude promptuna ve .mcp.json'a girer.`))return;window.myAdd(L.map(o=>o.id),0)};
window.myHide=function(id,k){if(typeof mrHide!=="function")return;mrHide(id);refresh();draw(k)};
window.myUnhide=function(id){if(!requireProject())return;let o=Object.assign({},state.mcpRecOff||{});delete o[id];if(Object.keys(o).length)state.mcpRecOff=o;else delete state.mcpRecOff;save();
 if(typeof renderAgents==="function")renderAgents();if(typeof renderRules==="function")renderRules();refresh();draw()};
window.myUnhideAll=function(){if(typeof mrUnhide!=="function")return;mrUnhide();refresh();draw()};
window.myField=function(id){let f=FI[id];if(f)goToField(f.section,f.id)};
window.myReset=function(){ST.q="";ST.st="all";let i=PG.querySelector("#myQ");if(i)i.value="";draw()};

/* Kararlar ya da MCP seçimleri değişince sayaç ve açık sayfa tazelenir */
let T=0;const later=()=>{if(!T)T=requestAnimationFrame(()=>{T=0;count();if(!isOn())return;let a=document.activeElement,it=a&&a.closest&&a.closest(".pqItem"),k=it&&it.dataset.myK!=null?+it.dataset.myK:null;if(a&&a.id==="myQ")draw();else draw(k)})};
["renderProgress","renderRules"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});

/* ---------- Açılır menüde "Sayfada aç" ---------- */
function addOpen(){let m=document.getElementById("mrMenu");if(!m)return;
 if(!m.dataset.myObs){m.dataset.myObs="1";new MutationObserver(addOpen).observe(m,{childList:true})}
 let h=m.querySelector(".grCfHead");if(h&&!h.querySelector(".pqOpen")){let b=document.createElement("button");b.type="button";b.className="pqOpen";b.textContent="Sayfada aç ⤢";b.title="MCP önerilerini tam sayfada göster";b.onclick=()=>window.myGo();h.insertBefore(b,h.querySelector(".grCfX"))}}
{const _t=window.mrToggle;if(typeof _t==="function")window.mrToggle=function(){let r=_t.apply(this,arguments);addOpen();return r}}

nav();count();setTimeout(count,0);
window.myDebug={data,draw,ST,isOn,count};
})();
