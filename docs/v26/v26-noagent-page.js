/* Ajan seçilmemiş kararlar sayfası (2026-12-15, kullanıcı isteği: "Yarım kalan ve Ajan seçilmemiş menülerini de sayfa olarak ekle").
   Kaynak docs/v26/v26-noagent-page.js → docs/v26/yarim_ajan_sayfasi_ekle.py. Sayfa #noAgentPage (showPage("noagent")), sınıf öneki nz;
   görünüm Onay bekleyenler sayfasının pq, rozetler Çelişkiler sayfasının cx sınıflarını kullanır.
   Üst şeritteki 👤 "Ajan seçilmemiş" açılır menüsü (v26-noagent, naToggle) aynen kalır; başlığına "Sayfada aç" eklenir.
   Modül şeridinde "Ajan seçilmemiş" (Yarım kalan'dan sonra, sayıyla), çekmecede #sideNaBtn.
   Liste window.naList() → [{f, A (atanmış ama projede olmayan ajanlar; boşsa ajan atanmamış)}]; "Projeye ekle" naAdd (agEnable),
   "Karara git" goToField (ajan atanmamış kararda ajan, kararın "Sorumlu ajan" satırından seçilir), ajan adı → Ajanlar sayfasında kartı (faGo).
   Veri ve kayıt biçimi değişmez. Test kancası: window.nzDebug. */
(function(){
if(typeof showPage!=="function"||typeof configPage==="undefined"||typeof window.naList!=="function")return;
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
const KIND={none:"Ajan atanmamış",off:"Ajan projede değil"};

/* ---------- Veri ---------- */
function list(){try{return ready()?window.naList():[]}catch(e){return[]}}
function items(){return list().map((x,n)=>{let s=SI[x.f.section],a=areaOf(s),kind=x.A.length?"off":"none";
 return {f:x.f,A:x.A,s,a,kind,sec:x.f.section,hay:nrm([fNum(x.f.id),s.name,x.f.label,x.f.en,areaName(a),KIND[kind],...x.A.map(g=>g.name)].filter(Boolean).join(" "))}})}
function match(x,skip){if(skip!=="area"&&ST.area!=="all"&&x.a!==ST.area)return false;if(skip!=="kind"&&ST.kind!=="all"&&x.kind!==ST.kind)return false;let w=nrm(ST.q);return !w||has(x.hay,w)}
const agIds=L=>[...new Set(L.flatMap(x=>x.A.map(a=>a.id)))];

/* ---------- Sayfa ---------- */
const PG=document.createElement("section");PG.id="noAgentPage";PG.setAttribute("aria-labelledby","nzTitle");
configPage.parentNode.insertBefore(PG,configPage);
const isOn=()=>PG.classList.contains("active");
const ICON="M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8ZM4 21a8 8 0 0 1 12.5-6.6M17 16l5 5M22 16l-5 5";
function nav(){let rail=document.getElementById("modRail");if(rail&&!rail.querySelector('[data-mod="noagent"]')){let b=document.createElement("button");b.type="button";b.className="mrBtn";b.dataset.mod="noagent";b.setAttribute("aria-label","Ajan seçilmemiş kararlar");b.innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="${ICON}"/></svg><span>Ajan seçilmemiş</span><small class="mrProg nzRailN" hidden></small>`;b.onclick=()=>window.nzGo();
  let p=["incomplete","mcprec","review","conflicts","pending","todo"].map(k=>rail.querySelector(`[data-mod="${k}"]`)).find(Boolean);rail.insertBefore(b,p?p.nextSibling:(rail.querySelector('[data-mod="library"]')||rail.querySelector('[data-mod="docs"]')))}
 if(!document.getElementById("sideNaBtn")){let t=["sideIcBtn","sideMrBtn","sideRvBtn","sideCfBtn","sidePendBtn","sideTodoBtn"].map(i=>document.getElementById(i)).find(Boolean),ref=t?t.nextSibling:(document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn")),par=t?t.parentNode:ref&&ref.parentNode;
  if(par){let s=document.createElement("button");s.type="button";s.id="sideNaBtn";s.innerHTML="👤 &nbsp; Ajan seçilmemiş";s.onclick=()=>window.nzGo();par.insertBefore(s,ref||null)}}}
function count(){let n=list().length;
 let b=document.querySelector('#modRail [data-mod="noagent"]'),r=b&&b.querySelector(".nzRailN");if(r){r.hidden=!n;r.textContent=n?n+" karar":""}
 if(b)b.title="Ajan seçilmemiş kararlar"+(n?" — "+n+" verilmiş kararın kuralında sorumlu ajan yok":" — bütün kararların sorumlu ajanı projede");
 let s=document.getElementById("sideNaBtn");if(s)s.innerHTML="👤 &nbsp; Ajan seçilmemiş"+(n?` <span class="pqSideN">${n}</span>`:"")}
function sync(){let on=isOn(),rail=document.getElementById("modRail");
 if(rail){let b=rail.querySelector('[data-mod="noagent"]');if(on)rail.querySelectorAll(".mrBtn").forEach(x=>{let a=x===b;x.classList.toggle("active",a);x.toggleAttribute("aria-current",a)});else if(b){b.classList.remove("active");b.removeAttribute("aria-current")}}
 let s=document.getElementById("sideNaBtn");if(s){s.classList.toggle("active",on);s.toggleAttribute("aria-current",on)}
 if(on)document.documentElement.classList.add("v26NoSide")}
const _sp=showPage;
showPage=function(p){if(p==="noagent"){if(typeof naClose==="function")naClose();_sp("config");configPage.classList.add("hidden");PG.classList.add("active");shell();window.scrollTo(0,0);sync();return}
 PG.classList.remove("active");_sp(p);sync()};
if(typeof areaBtn==="function"){const _ab=areaBtn;areaBtn=function(){_ab();if(isOn())sync()}}
window.nzGo=function(){if(typeof closeNav==="function")closeNav();showPage("noagent")};

function shell(){PG.innerHTML=`<div class="pqHead"><div><p class="pqEye">Kararlar · sorumlu ajan</p><h1 id="nzTitle" tabindex="-1">Ajan seçilmemiş kararlar</h1>
<p class="pqLead">Bu kararlar verildi ama kuralına sorumlu ajan yazılmıyor: karara ajan atanmamış ya da atanan ajan projede değil. Atanmış ajanı projeye eklemek kararı düzeltir; ajan atanmamış kararda ajanı kararın “Sorumlu ajan” satırından seçin.</p></div>
<div class="pqStats" id="nzStats" aria-live="polite"></div></div>
<div class="pqBar"><div class="pqTools"><label class="pqSr" for="nzQ">Ajan seçilmemiş kararlarda ara</label><input id="nzQ" type="search" autocomplete="off" placeholder="Karar, bölüm, numara ya da ajan adında ara…" value="${E2(ST.q)}">
<span id="nzBulk"></span><button type="button" class="btn" onclick="showPage('config')">← Kararlara dön</button></div>
<div class="pqChips" id="nzKinds" role="group" aria-label="Türe göre süz"></div><div class="pqChips" id="nzAreas" role="group" aria-label="Ana menü alanına göre süz"></div></div>
<div id="nzRes"></div>`;
 let i=PG.querySelector("#nzQ");i.addEventListener("input",()=>{ST.q=i.value;draw()});draw()}

function chip(t,v,lb,n){let on=ST[t]===v;return `<button type="button" class="pqChip${on?" on":""}" data-nz-${t}="${E2(v)}" aria-pressed="${on}">${E2(lb)} <span>${n}</span></button>`}
function itemHtml(x,k){let f=x.f,num=fNum(f.id);
 return `<li class="pqItem" data-nz-k="${k}"><div class="pqTop"><span class="pqK ${x.A.length?"cxWarn":"cxBad"}">${E2(KIND[x.kind])}</span><b>${num?`<span class="pqNum">${E2(num)}</span> `:""}${E2(f.label)}</b></div>
${x.A.length?`<div class="nzAg"><span>Atanan ajan${x.A.length>1?"lar":""}</span>${x.A.map(a=>`<button type="button" class="linkBtn" onclick="nzAgent(${q(a.id)})" title="Ajanlar sayfasında ajanın kartı">${E2(a.name)}</button>`).join("")}</div>`:`<p class="pqNote nzHint">Kararın “Sorumlu ajan” satırındaki “+ Ajan ekle” ile bir ajan seçin.</p>`}
<div class="pqActs">${x.A.length?`<button type="button" class="btn dark nzAdd" onclick="nzAdd(${q(x.A.map(a=>a.id))},${k})">Projeye ekle</button>`:""}<button type="button" class="btn nzGoF" onclick="nzField(${q(f.id)})">Karara git →</button></div></li>`}

function draw(focusK){if(!isOn())return;let st=PG.querySelector("#nzStats"),ck=PG.querySelector("#nzKinds"),ca=PG.querySelector("#nzAreas"),res=PG.querySelector("#nzRes"),bk=PG.querySelector("#nzBulk");if(!res)return;
 if(!ready()){st.innerHTML=ck.innerHTML=ca.innerHTML=bk.innerHTML="";res.innerHTML=`<div class="pqEmpty"><b>Proje henüz açılmadı.</b><p>Ajan seçilmemiş kararları görmek için önce Proje Adı'nı girin ya da proje dosyasını açın.</p><button type="button" class="btn" onclick="requireProject()">Proje Adı'na git →</button></div>`;return}
 let L=items(),kc={},ac={};
 L.forEach(x=>kc[x.kind]=(kc[x.kind]||0)+1);if(ST.kind!=="all"&&!kc[ST.kind])ST.kind="all";
 L.filter(x=>match(x,"area")).forEach(x=>ac[x.a]=(ac[x.a]||0)+1);if(ST.area!=="all"&&!ac[ST.area])ST.area="all";
 let V=L.filter(x=>match(x)),ids=agIds(V),filt=ST.area!=="all"||ST.kind!=="all"||!!nrm(ST.q);
 st.innerHTML=`<span><b>${L.length}</b> karar</span><span><b>${kc.none||0}</b> ajan atanmamış</span><span><b>${kc.off||0}</b> ajan projede değil</span><span><b>${agIds(L).length}</b> eklenebilecek ajan</span>`;
 let KS=["none","off"].filter(k=>kc[k]);
 ck.innerHTML=KS.length>1?chip("kind","all","Bütün türler",L.length)+KS.map(k=>chip("kind",k,KIND[k],kc[k])).join(""):"";
 let AR=Object.keys(ac).sort((a,b)=>(MT()[a]||99)-(MT()[b]||99));
 ca.innerHTML=L.length?chip("area","all","Bütün alanlar",L.filter(x=>match(x,"area")).length)+AR.map(a=>chip("area",a,areaLb(a),ac[a])).join(""):"";
 bk.innerHTML=ids.length>1?`<button type="button" class="btn dark" onclick="nzAddVisible()">${filt?"Görünen kararların":"Atanmış"} ${ids.length} ajanını projeye ekle</button>`:"";
 let h="";
 if(!L.length)h=`<div class="pqEmpty"><b>✓ Ajan seçilmemiş karar yok.</b><p>Verilmiş bütün kararların kuralında projedeki bir sorumlu ajan yazıyor.</p></div>`;
 else if(!V.length)h=`<div class="pqEmpty"><b>Süzgeçle eşleşen karar yok.</b><p><button type="button" class="linkBtn" onclick="nzReset()">Süzgeci temizle</button></p></div>`;
 else{let k=0,curA=null,curS=null,open=false;
  V.forEach(x=>{if(x.a!==curA){if(open){h+="</ol></section>";open=false}curA=x.a;curS=null;h+=`<h2 class="pqArea">${E2(areaLb(x.a))}</h2>`}
   if(x.sec!==curS){if(open)h+="</ol></section>";curS=x.sec;let n=V.filter(y=>y.sec===x.sec).length,sn=sNum(x.sec);
    h+=`<section class="pqSec"><div class="pqSecH"><h3>${sn?`<span class="pqNum">${E2(sn)}</span> `:""}${E2(x.s.name)} <small>${n}</small></h3></div><ol class="pqList">`;open=true}
   h+=itemHtml(x,k++)});
  if(open)h+="</ol></section>"}
 res.innerHTML=h;
 if(focusK!=null){let B=res.querySelectorAll(".nzGoF"),b=B[Math.min(focusK,B.length-1)];(b||PG.querySelector("#nzTitle")).focus({preventScroll:!!b})}}

PG.addEventListener("click",e=>{let c=e.target.closest("[data-nz-area],[data-nz-kind]");if(!c)return;let t=c.hasAttribute("data-nz-area")?"area":"kind";ST[t]=c.getAttribute("data-nz-"+t);draw();
 let n=PG.querySelector(`[data-nz-${t}="${CSS.escape(ST[t])}"]`);if(n)n.focus()});

/* ---------- İşlemler ---------- */
window.nzAdd=function(ids,k){if(typeof naAdd!=="function")return;naAdd(ids);count();draw(k)};
window.nzAddVisible=function(){if(!requireProject())return;let A=[],seen={};items().filter(x=>match(x)).forEach(x=>x.A.forEach(a=>{if(!seen[a.id]){seen[a.id]=1;A.push(a)}}));if(!A.length)return;
 if(A.length>1&&!confirm(`${A.length} ajan projeye eklensin mi?\n\n${A.slice(0,25).map(a=>"• "+a.name).join("\n")}${A.length>25?`\n… ve ${A.length-25} ajan daha`:""}\n\nEklenen ajanlar ve skill'leri kurallara, Claude promptuna ve ajan dosyalarına girer.`))return;window.nzAdd(A.map(a=>a.id),0)};
window.nzField=function(id){let f=FI[id];if(f)goToField(f.section,f.id)};
window.nzAgent=function(id){if(typeof faGo==="function")faGo(id);else if(typeof showPage==="function")showPage("agents")};
window.nzReset=function(){ST.q="";ST.area="all";ST.kind="all";let i=PG.querySelector("#nzQ");if(i)i.value="";draw()};

let T=0;const later=()=>{if(!T)T=requestAnimationFrame(()=>{T=0;count();if(!isOn())return;let a=document.activeElement,it=a&&a.closest&&a.closest(".pqItem"),k=it&&it.dataset.nzK!=null?+it.dataset.nzK:null;if(a&&a.id==="nzQ")draw();else draw(k)})};
["renderProgress","renderRules","renderAgents"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});

/* ---------- Açılır menüde "Sayfada aç" ---------- */
function addOpen(){let m=document.getElementById("naMenu");if(!m)return;
 if(!m.dataset.nzObs){m.dataset.nzObs="1";new MutationObserver(addOpen).observe(m,{childList:true})}
 let h=m.querySelector(".grCfHead");if(h&&!h.querySelector(".pqOpen")){let b=document.createElement("button");b.type="button";b.className="pqOpen";b.textContent="Sayfada aç ⤢";b.title="Ajan seçilmemiş kararları tam sayfada göster";b.onclick=()=>window.nzGo();h.insertBefore(b,h.querySelector(".grCfX"))}}
{const _t=window.naToggle;if(typeof _t==="function")window.naToggle=function(){let r=_t.apply(this,arguments);addOpen();return r}}

nav();count();setTimeout(count,0);
window.nzDebug={items,draw,ST,isOn,count};
})();
