/* Tembel veri (2026-12-16, Faz 2 — kullanıcı kararı A / A1): yayın kopyasında skillDirectory, skillCatalog ve deptFlows
   ayrı dosyalardadır (yayin/veri_bol.py: data/<ad>.<özet>.json, DATA'da aynı anahtarlı boş yer tutucu, sayfa başında
   window.WPC_LAZY={files:{ad:adres}}). Yerel dosyada (file://) WPC_LAZY yoktur: bu blok yalnız wpcInd()'i tanımlar,
   başka hiçbir şeyi değiştirmez — uygulama bugünkü gibi eşzamanlı çalışır.
   Yayında: ilk boyamadan sonra dosyalar indirilir; gelince yer tutucular yerinde doldurulur (const başvuruları aynı
   nesneyi gösterir), türetilmiş dizinler ve önbellekler yeniden kurulur, state.skdir → state.skills göçü bir kez
   çalışır ve kaydedilir, ekranlar yeniden çizilir. Veri gelene kadar: Kurallar / Claude promptu, Dışa Aktar ve genel
   bakıştaki paketler, skill ya da departman akışı verisine dokunan Ajanlar görünümleri ve sekme sayaçları yerine ortak
   gösterge (wpcInd) çıkar (Yapılacaklar sayfası da: kılavuzun adım sayısı skill'lere bağlı) — sayaç boş ya da 0 göstermez. Kopyalama / indirme / proje dosyasına yazma veriyi bekler:
   tıklanan işlem veri gelince yeniden çalıştırılır (aynı çıktı). İndirme hatasında açık hata ve "Tekrar dene". */
(function(){
const W=window.WPC_LAZY,H=document.documentElement;
const E3=x=>typeof E==="function"?E(x):String(x==null?"":x);
let ERR="";
window.wpcInd=function(cls){return `<span class="wpcLoad${cls?" "+cls:""}${ERR?" err":""}" role="status"><span class="wpcSpin" aria-hidden="true"></span><span class="wpcLoadT">${ERR?"Veriler yüklenemedi":"Yükleniyor…"}</span></span>`};
window.WPC_PEND=false;
if(!W||!W.files||!Object.keys(W.files).length)return;
const KEYS=Object.keys(W.files);
window.WPC_PEND=true;H.classList.add("wpcPend");
let done;const READY=new Promise(r=>done=r);window.WPC_READY=READY;

/* Dokunma izi: veri gelmeden bu işlevlerden biri çağrılırsa görünüm eksik veriyle çizilmiştir → gösterge. */
let T=0;
["skAll","skOn","skGet","skBase","skIdx","dsBase","skEntries","skDirP","sdIsOn","sdView","skPosDef","renderSkills","wfView","dfBar","dfView"].forEach(n=>{
 const o=window[n];if(typeof o!=="function")return;window[n]=function(){if(window.WPC_PEND)T=1;return o.apply(this,arguments)}});

const box=()=>`<div class="wpcPageLoad">${wpcInd()}<button type="button" class="btn wpcRetry" onclick="wpcRetry()">Tekrar dene</button></div>`;
/* Ajanlar: sekme sayaçları (skill verisine bağlı olanlar) ve görünüm. */
const _at=agTabs;
agTabs=function(){let t=T,h=_at.apply(this,arguments);T=t;if(!window.WPC_PEND)return h;
 return h.replace(/(AG\.kind='(skills)'[^>]*>[^<]*) <small>[^<]*<\/small>/g,(m,a)=>a+" <small>"+wpcInd("sm")+"</small>")};
/* Veri gelmeden çizilen Ajanlar görünümleri (AG durumuyla) veri gelince aynı sırayla yeniden çizilir: gizli kalan
   içerik ve kategori listesi (agCats) de eksik veriyle kalmaz. */
const _ra=renderAgents,AGR=[];
renderAgents=function(){if(!window.WPC_PEND)return _ra.apply(this,arguments);T=0;let r,j=JSON.stringify(AG),i=AGR.indexOf(j);if(i>=0)AGR.splice(i,1);AGR.push(j);
 try{r=_ra.apply(this,arguments)}finally{if(T&&typeof agentsBox!=="undefined")agentsBox.innerHTML=lockNote()+agTabs()+box()}return r};
/* Sayfa düzeyinde gösterge: Kurallar, Dışa Aktar, genel bakıştaki paketler. */
function pageBoxes(){["rulesPage","dlxPage","dlPkgs","todoPage"].forEach(id=>{let p=document.getElementById(id);if(p&&!p.querySelector(":scope>.wpcPageLoad"))p.insertAdjacentHTML("afterbegin",box())})}
let MQ=false;const MO=new MutationObserver(()=>{if(MQ)return;MQ=true;queueMicrotask(()=>{MQ=false;if(window.WPC_PEND)pageBoxes()})});
MO.observe(document.body,{childList:true,subtree:true});pageBoxes();
const _sp=showPage;showPage=function(){let r=_sp.apply(this,arguments);if(window.WPC_PEND)pageBoxes();return r};

/* Bekleyen işlemler: veri gelmeden kopyalama / indirme istenirse son tıklama veri gelince yeniden çalıştırılır. */
let last=null;const Q=[];
document.addEventListener("click",e=>{last={el:e.target,t:Date.now()}},true);
function hold(){let a=last;if(a&&Date.now()-a.t<4000&&!Q.some(x=>x.el===a.el))Q.push(a);last=null;bar()}
const _ac=HTMLAnchorElement.prototype.click;
HTMLAnchorElement.prototype.click=function(){if(window.WPC_PEND&&this.hasAttribute("download")){hold();return}return _ac.apply(this,arguments)};
const CB=navigator.clipboard;
if(CB&&typeof CB.writeText==="function"){const _wt=CB.writeText.bind(CB);
 try{Object.defineProperty(CB,"writeText",{configurable:true,writable:true,value:function(t){if(window.WPC_PEND){hold();return new Promise(()=>{})}return _wt(t)}})}catch(e){}}
if(typeof pfWrite==="function"){const _pw=pfWrite;pfWrite=async function(){if(window.WPC_PEND)await READY;return _pw.apply(this,arguments)}}

/* Durum şeridi: bekleyen işlem ya da hata varsa. */
function bar(){let b=document.getElementById("wpcBar"),off=!window.WPC_PEND||(!ERR&&!Q.length);
 if(off){if(b)b.remove();return}
 if(!b){b=document.createElement("div");b.id="wpcBar";document.body.appendChild(b)}
 b.setAttribute("role",ERR?"alert":"status");b.className=ERR?"err":"";
 b.innerHTML=ERR?`<span>Skill ve departman verileri yüklenemedi (${E3(ERR)}). Kurallar, Claude promptu, Ajanlar ve Dışa Aktar bu veri olmadan hazırlanamaz.</span><button type="button" class="btn wpcRetry" onclick="wpcRetry()">Tekrar dene</button>`
  :`${wpcInd()}<span>İşleminiz veri yüklenince tamamlanacak.</span>`}
function paint(){document.querySelectorAll(".wpcLoad").forEach(el=>{el.classList.toggle("err",!!ERR);let t=el.querySelector(".wpcLoadT");if(t)t.textContent=ERR?"Veriler yüklenemedi":"Yükleniyor…"});H.classList.toggle("wpcErr",!!ERR);bar()}

/* Yer tutucuyu yerinde doldur: dizi → içine ekle, nesne → anahtar anahtar ata (sıra yer tutucudakiyle aynı). */
function fill(P,v){if(Array.isArray(P)){P.push(...v);return}Object.keys(v).forEach(k=>{if(Array.isArray(P[k])&&Array.isArray(v[k])&&!P[k].length)P[k].push(...v[k]);else P[k]=v[k]})}
function arrive(V){
 if(V.skillCatalog){fill(DATA.skillCatalog,V.skillCatalog);
  SKC.forEach(c=>{if(c.src){c.body=skUnguard(c.body);if(c.files)c.files=c.files.map(f=>[f[0],skUnguard(f[1])])}});
  SKC.forEach(c=>SKC_BY[c.id]=c)}
 if(V.skillDirectory){fill(DATA.skillDirectory,V.skillDirectory);
  SDI.forEach(x=>SD_BY[x.id]=x);(SD.cats||[]).forEach(c=>SD_CAT[c.id]=c);
  SDI.forEach(p=>p.sk.forEach((s,i)=>DS_BY["dz:"+p.id+"/"+s[0]]=[p,i]))}
 if(V.deptFlows)fill(DATA.deptFlows,V.deptFlows);
 [DS_CACHE,DS_HAY].forEach(o=>Object.keys(o).forEach(k=>delete o[k]));
 SK_IDX=null;SK_TC=null;SKP_DEF=null;SD_HAY=null;PAG=null;AG_MEMO=null;AG_DIRTY=true;
 window.WPC_PEND=false;H.classList.remove("wpcPend","wpcErr");ERR="";
 const st0=JSON.stringify(state);skMig();
 renderRules();
 let q=Q.splice(0);q.forEach(a=>{if(a.el&&a.el.isConnected)a.el.click()});
 let pg=[...document.querySelectorAll("[id$='Page'].active")].map(x=>x.id);
 MO.disconnect();document.querySelectorAll(".wpcPageLoad").forEach(x=>x.remove());
 const setAG=j=>{Object.keys(AG).forEach(k=>delete AG[k]);Object.assign(AG,JSON.parse(j))};
 if(AGR.length){let cur=JSON.stringify(AG);AGR.splice(0).forEach(j=>{setAG(j);try{renderAgents()}catch(e){console.error(e)}});setAG(cur);if(pg.includes("agentsPage"))renderAgents()}
 if(window.DLX&&typeof DLX.redraw==="function")DLX.redraw();
 if(document.getElementById("dlPkgs")&&typeof window.dlPkgRender==="function")window.dlPkgRender();
 /* Yapılacaklar (Adım Adım Kılavuz'un adım sayısı skill'lere bağlı) açıksa yeniden çizilir; gizliyse açılınca kendisi çizer. */
 if(pg.includes("todoPage")&&typeof window.todoRedraw==="function")window.todoRedraw();
 /* veri gelince state değiştiyse (skdir göçü, ajanların varsayılan skill'leri) kaydedilir */
 if(JSON.stringify(state)!==st0)save();
 bar();done()}
let busy=false;
async function load(){if(busy||!window.WPC_PEND)return;busy=true;ERR="";paint();
 try{let R=await Promise.all(KEYS.map(k=>fetch(W.files[k]).then(r=>{if(!r.ok)throw new Error("HTTP "+r.status);return r.json()})));
  var V={};KEYS.forEach((k,i)=>V[k]=R[i])}
 catch(e){ERR=e instanceof TypeError?"ağ hatası":String(e&&e.message||e);console.error("tembel veri",e);busy=false;paint();return}
 busy=false;arrive(V)}
window.wpcRetry=load;
window.wpcDebug={KEYS,Q,load,arrive};
requestAnimationFrame(()=>setTimeout(load,0));
})();
