/* Kontrol listesi sayfası (2026-12-15, kullanıcı isteği: "Yapılacaklar menüsünü de sayfa olarak görebilmeliyim" — üst şeritteki
   ☑ "Kontrol listesi" açılır menüsü; Yapılacaklar'ın zaten ayrı sayfası var).
   Kaynak docs/v26/v26-review-page.js → docs/v26/kontrol_sayfasi_ekle.py. Sayfa #reviewPage (showPage("review")), sınıf öneki rx;
   görünüm Onay bekleyenler sayfasının pq sınıflarını kullanır (v26-pending-page stili gerekir).
   ☑ açılır menüsü (v26-review, rvOpen) aynen kalır; başlığına "Sayfada aç" eklenir. Modül şeridinde "Kontrol listesi"
   (Çelişkiler'den sonra, madde sayısıyla), çekmecede #sideRvBtn.
   Liste window.rvList() (state.reviewList); işlemler rvNote (not), rvDone ("Kontrol edildi"), rvClear ("Listeyi temizle", kendi onayıyla),
   "Karara git" goToField. Veri ve kayıt biçimi değişmez. Test kancası: window.rxDebug. */
(function(){
if(typeof showPage!=="function"||typeof configPage==="undefined"||typeof window.rvList!=="function")return;
const E2=x=>typeof E==="function"?E(x):String(x==null?"":x),q=v=>E2(JSON.stringify(v));
const ST={q:"",area:"all"},LONG=300;
const nrm=t=>typeof norm==="function"?norm(t):String(t||"").toLocaleLowerCase("tr");
const has=(h,w)=>typeof hit==="function"?hit(h,w):h.includes(w);

/* ---------- Veri ---------- */
function list(){try{return window.rvList()}catch(e){return[]}}
const ready=()=>typeof projectReady!=="function"||projectReady();
const MT=()=>window.MT_NUM||{};
function areaOf(f){let s=SI[f.section];try{return typeof AREA==="function"?AREA(s):(s&&s.area)||"project"}catch(e){return"project"}}
function areaName(a){if(a==="project")return"Kararlar";try{if(typeof AREA_LB!=="undefined"&&AREA_LB[a])return AREA_LB[a]}catch(e){}return a}
const areaLb=a=>{let n=MT()[a];return (n?n+". ":"")+areaName(a)};
const fNum=id=>typeof window.fieldNum==="function"?window.fieldNum(id)||"":"";
const sNum=id=>typeof window.secNum==="function"?window.secNum(id)||"":"";
const vis=f=>{try{return !!f&&navF(f)&&shown(f)}catch(e){return false}};
const trd=d=>/^\d{4}-\d\d-\d\d$/.test(d||"")?d.split("-").reverse().join("."):"";
/* Kararın şu anki değeri düz metin olarak (DOMParser: ayrıştırılan HTML çalıştırılmaz) */
function val(f){try{if(!isset(f))return"";let h=typeof ocVal==="function"?ocVal(f):String(state[f.id]==null?"":state[f.id]);
 return new DOMParser().parseFromString(String(h),"text/html").body.textContent.replace(/\s+/g," ").trim()}catch(e){return""}}
const OTHER="__other";
function items(){return list().map((x,n)=>{let f=x.f,a=f?areaOf(f):OTHER,v=f?val(f):"";
 return {...x,a,sec:f?f.section:OTHER,v,hid:f?!vis(f):false,
  hay:nrm([f&&fNum(f.id),f&&(SI[f.section]||{}).name,f&&f.label,f&&f.en,x.n,v,f?areaName(a):x.id].filter(Boolean).join(" "))}})}
function match(it,skip){if(skip!=="area"&&ST.area!=="all"&&it.a!==ST.area)return false;let w=nrm(ST.q);return !w||has(it.hay,w)}

/* ---------- Sayfa ---------- */
const PG=document.createElement("section");PG.id="reviewPage";PG.setAttribute("aria-labelledby","rxTitle");
configPage.parentNode.insertBefore(PG,configPage);
const isOn=()=>PG.classList.contains("active");
const ICON="M9 11l3 3 8-8M20 12v7a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h11";
function nav(){let rail=document.getElementById("modRail");if(rail&&!rail.querySelector('[data-mod="review"]')){let b=document.createElement("button");b.type="button";b.className="mrBtn";b.dataset.mod="review";b.setAttribute("aria-label","Kontrol listesi");b.innerHTML=`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="${ICON}"/></svg><span>Kontrol listesi</span><small class="mrProg rxRailN" hidden></small>`;b.onclick=()=>window.rxGo();
  let p=rail.querySelector('[data-mod="conflicts"]')||rail.querySelector('[data-mod="pending"]')||rail.querySelector('[data-mod="todo"]');rail.insertBefore(b,p?p.nextSibling:(rail.querySelector('[data-mod="library"]')||rail.querySelector('[data-mod="docs"]')))}
 if(!document.getElementById("sideRvBtn")){let t=document.getElementById("sideCfBtn")||document.getElementById("sidePendBtn")||document.getElementById("sideTodoBtn"),ref=t?t.nextSibling:(document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn")),par=t?t.parentNode:ref&&ref.parentNode;
  if(par){let s=document.createElement("button");s.type="button";s.id="sideRvBtn";s.innerHTML="☑ &nbsp; Kontrol listesi";s.onclick=()=>window.rxGo();par.insertBefore(s,ref||null)}}}
function count(){let n=ready()?list().length:0;
 let b=document.querySelector('#modRail [data-mod="review"]'),r=b&&b.querySelector(".rxRailN");if(r){r.hidden=!n;r.textContent=n?n+" madde":""}
 if(b)b.title="Kontrol listesi"+(n?" — sonra kontrol edilecek "+n+" karar":" — kararların başlığındaki “Sonra kontrol et” ile madde ekleyin");
 let s=document.getElementById("sideRvBtn");if(s)s.innerHTML="☑ &nbsp; Kontrol listesi"+(n?` <span class="pqSideN rxSideN">${n}</span>`:"")}
function sync(){let on=isOn(),rail=document.getElementById("modRail");
 if(rail){let b=rail.querySelector('[data-mod="review"]');if(on)rail.querySelectorAll(".mrBtn").forEach(x=>{let a=x===b;x.classList.toggle("active",a);x.toggleAttribute("aria-current",a)});else if(b){b.classList.remove("active");b.removeAttribute("aria-current")}}
 let s=document.getElementById("sideRvBtn");if(s){s.classList.toggle("active",on);s.toggleAttribute("aria-current",on)}
 if(on)document.documentElement.classList.add("v26NoSide")}
const _sp=showPage;
showPage=function(p){if(p==="review"){if(typeof rvClose==="function")rvClose();_sp("config");configPage.classList.add("hidden");PG.classList.add("active");shell();window.scrollTo(0,0);sync();return}
 PG.classList.remove("active");_sp(p);sync()};
if(typeof areaBtn==="function"){const _ab=areaBtn;areaBtn=function(){_ab();if(isOn())sync()}}
window.rxGo=function(){if(typeof closeNav==="function")closeNav();showPage("review")};

function shell(){PG.innerHTML=`<div class="pqHead"><div><p class="pqEye">İş takibi · sonra dönülecek kararlar</p><h1 id="rxTitle" tabindex="-1">Kontrol listesi</h1>
<p class="pqLead">Kararların başlığındaki <b>“Sonra kontrol et”</b> kutusuyla işaretlediğiniz kararlar. Kontrol ettiğiniz maddeyi “Kontrol edildi” ile listeden çıkarın. Liste yalnız iş takibidir: kurallara, Claude promptuna ve talimat dosyasına girmez.</p></div>
<div class="pqStats" id="rxStats" aria-live="polite"></div></div>
<div class="pqBar"><div class="pqTools"><label class="pqSr" for="rxQ">Kontrol listesinde ara</label><input id="rxQ" type="search" autocomplete="off" placeholder="Karar, bölüm, numara, değer ya da notta ara…" value="${E2(ST.q)}">
<span id="rxBulk"></span><button type="button" class="btn" onclick="showPage('config')">← Kararlara dön</button></div>
<div class="pqChips" id="rxAreas" role="group" aria-label="Ana menü alanına göre süz"></div></div>
<div id="rxRes"></div>`;
 let i=PG.querySelector("#rxQ");i.addEventListener("input",()=>{ST.q=i.value;draw()});draw()}

function chip(v,lb,n){let on=ST.area===v;return `<button type="button" class="pqChip${on?" on":""}" data-rx-area="${E2(v)}" aria-pressed="${on}">${E2(lb)} <span>${n}</span></button>`}
function itemHtml(it,k){let f=it.f;
 if(!f)return `<li class="pqItem" data-rx-k="${k}"><div class="pqTop"><span class="pqK cxBad">Karar artık yok</span><b>${E2(it.id)}</b></div>
<div class="pqActs"><button type="button" class="btn rxOk" onclick="rxDone(${q(it.id)},${k})">Listeden çıkar</button></div></li>`;
 let num=fNum(f.id),lg=it.v.length>LONG,dt=trd(it.d);
 return `<li class="pqItem" data-rx-k="${k}"><div class="pqTop"><span class="pqK rxK">${E2(dt?dt+" tarihinde işaretlendi":"İşaretlendi")}</span>${it.hid?`<span class="pqK cxWarn">Koşulu kapalı — şu an görünmüyor</span>`:""}<b>${num?`<span class="pqNum">${E2(num)}</span> `:""}${E2(f.label)}</b></div>
<div class="rxVal"><span>Şu anki değer</span>${it.v?`<div class="pqTx${lg?" pqClamp":""}">${E2(it.v)}</div>${lg?`<button type="button" class="linkBtn pqMore" aria-expanded="false">Tamamını göster</button>`:""}`:`<div class="pqTx rxNone">Karar verilmedi</div>`}</div>
<label class="rxNote"><span>Not</span><input type="text" maxlength="500" value="${E2(it.n||"")}" placeholder="Neyi kontrol edeceksiniz? (isteğe bağlı)" data-rx-note="${E2(it.id)}"></label>
<div class="pqActs"><button type="button" class="btn" onclick="rxField(${q(f.id)})">Karara git →</button><button type="button" class="btn dark rxOk" onclick="rxDone(${q(it.id)},${k})">✓ Kontrol edildi</button></div></li>`}

function draw(focusK){if(!isOn())return;let st=PG.querySelector("#rxStats"),ca=PG.querySelector("#rxAreas"),res=PG.querySelector("#rxRes"),bk=PG.querySelector("#rxBulk");if(!res)return;
 if(!ready()){st.innerHTML=ca.innerHTML=bk.innerHTML="";res.innerHTML=`<div class="pqEmpty"><b>Proje henüz açılmadı.</b><p>Kontrol listesini görmek için önce Proje Adı'nı girin ya da proje dosyasını açın.</p><button type="button" class="btn" onclick="requireProject()">Proje Adı'na git →</button></div>`;return}
 let A=items(),ac={};A.forEach(x=>ac[x.a]=(ac[x.a]||0)+1);if(ST.area!=="all"&&!ac[ST.area])ST.area="all";
 let V=A.filter(x=>match(x));
 st.innerHTML=`<span><b>${A.length}</b> madde</span><span><b>${A.filter(x=>x.n).length}</b> notlu</span><span><b>${A.filter(x=>x.hid).length}</b> şu an gizli</span>`;
 let AR=Object.keys(ac).sort((a,b)=>(MT()[a]||99)-(MT()[b]||99));
 ca.innerHTML=A.length?chip("all","Tümü",A.length)+AR.map(a=>chip(a,a===OTHER?"Diğer":areaLb(a),ac[a])).join(""):"";
 bk.innerHTML=A.length?`<button type="button" class="btn rxClear" onclick="rxClear()">Listeyi temizle</button>`:"";
 let h="";
 if(!A.length)h=`<div class="pqEmpty"><b>Listede madde yok.</b><p>Sonra dönüp bakmak istediğiniz bir kararın başlığındaki <b>“Sonra kontrol et”</b> kutusunu işaretleyin; karar burada listelenir.</p></div>`;
 else if(!V.length)h=`<div class="pqEmpty"><b>Süzgeçle eşleşen madde yok.</b><p><button type="button" class="linkBtn" onclick="rxReset()">Süzgeci temizle</button></p></div>`;
 else{let k=0,curA=null,curS=null,open=false;
  V.forEach(it=>{if(it.a!==curA){if(open){h+="</ol></section>";open=false}curA=it.a;curS=null;h+=`<h2 class="pqArea">${E2(it.a===OTHER?"Diğer":areaLb(it.a))}</h2>`}
   if(it.sec!==curS){if(open)h+="</ol></section>";curS=it.sec;let s=SI[it.sec]||{name:"Artık bulunmayan kararlar"},n=V.filter(x=>x.sec===it.sec).length,sn=it.sec===OTHER?"":sNum(it.sec);
    h+=`<section class="pqSec"><div class="pqSecH"><h3>${sn?`<span class="pqNum">${E2(sn)}</span> `:""}${E2(s.name)} <small>${n}</small></h3></div><ol class="pqList">`;open=true}
   h+=itemHtml(it,k++)});
  if(open)h+="</ol></section>"}
 res.innerHTML=h;
 if(focusK!=null){let L=res.querySelectorAll(".rxOk"),b=L[Math.min(focusK,L.length-1)];(b||PG.querySelector("#rxTitle")).focus({preventScroll:!!b})}}

PG.addEventListener("click",e=>{let c=e.target.closest("[data-rx-area]");if(c){ST.area=c.dataset.rxArea;draw();let n=PG.querySelector(`[data-rx-area="${CSS.escape(ST.area)}"]`);if(n)n.focus();return}
 let m=e.target.closest(".pqMore");if(m){let t=m.previousElementSibling,o=t.classList.toggle("pqClamp");m.textContent=o?"Tamamını göster":"Kısalt";m.setAttribute("aria-expanded",String(!o))}});
PG.addEventListener("change",e=>{let i=e.target.closest("[data-rx-note]");if(!i||!requireProject())return;if(typeof rvNote==="function")rvNote(i.dataset.rxNote,i.value)});
PG.addEventListener("keydown",e=>{let i=e.target.closest&&e.target.closest("[data-rx-note]");if(i&&e.key==="Enter"){e.preventDefault();i.blur()}});

/* ---------- İşlemler ---------- */
window.rxDone=function(id,k){if(typeof rvDone!=="function"||!requireProject())return;rvDone(id);count();draw(k)};
window.rxClear=function(){if(typeof rvClear!=="function"||!requireProject())return;rvClear();count();draw()};
window.rxField=function(id){let f=FI[id];if(f)goToField(f.section,f.id)};
window.rxReset=function(){ST.q="";ST.area="all";let i=PG.querySelector("#rxQ");if(i)i.value="";draw()};

/* Liste ya da kararlar değişince sayaç ve açık sayfa tazelenir; not yazılırken sayfa yeniden çizilmez */
let T=0;const later=()=>{if(!T)T=requestAnimationFrame(()=>{T=0;count();if(!isOn())return;let a=document.activeElement;
 if(a&&a.closest&&a.closest("[data-rx-note]"))return;let it=a&&a.closest&&a.closest(".pqItem"),k=it&&it.dataset.rxK!=null?+it.dataset.rxK:null;if(a&&a.id==="rxQ")draw();else draw(k)})};
["renderProgress","renderRules","renderSideNav"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});
["rvToggle","rvDone","rvClear"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});

/* ---------- Açılır menüde "Sayfada aç" ---------- */
function addOpen(){let m=document.getElementById("rvMenu");if(!m)return;
 if(!m.dataset.rxObs){m.dataset.rxObs="1";new MutationObserver(addOpen).observe(m,{childList:true})}
 let h=m.querySelector(".grCfHead");if(h&&!h.querySelector(".pqOpen")){let b=document.createElement("button");b.type="button";b.className="pqOpen";b.textContent="Sayfada aç ⤢";b.title="Kontrol listesini tam sayfada göster";b.onclick=()=>window.rxGo();h.insertBefore(b,h.querySelector(".grCfX"))}}
{const _o=window.rvOpen;if(typeof _o==="function")window.rvOpen=function(){let r=_o.apply(this,arguments);addOpen();return r}}

nav();count();setTimeout(count,0);
window.rxDebug={items,draw,ST,isOn,count};
})();
