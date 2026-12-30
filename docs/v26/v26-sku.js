/* Ürün / hizmet eşleştirmesi kodla (2026-12-30, kullanıcı isteği: "Ürün ve hizmetlerin olduğu tüm alanlarda eşleştirmeler ürün hizmet kodu
   SKU koduyla yapılmalı").
   Kodun tek kaynağı ana listedir (oc_services, "Ad | sayfa adresi | SKU"). Boş kod UH-001 biçiminde otomatik verilir; kayıttaki eski "kod"
   kutusu doluysa o kod alınır. Ürün bağlantıları bu kodu taşır: ip_products anahtarı, içerik ve reklam kayıtlarındaki "urun", Fırsat Havuzu
   "prod", hukuk işaretleri, anahtar kelime grubu ("SKU: …") ve tablo satırları (ukod). Ada ya da eski "U-…" kimliğine bağlı eski kayıtlar
   koda taşınır; kod elle değiştirilince bağlı kayıtlar yeni koda geçer. Taşıma yalnız proje hazırken ve kalem yazılırken değil, satırdan
   çıkınca yapılır. Test kancası window.SKU. Kaynak docs/v26/v26-sku.{js,css} → docs/v26/sku_esle_ekle.py */
(function(){
const MID="oc_services",PID="ip_products";
if(!FI[MID])return;
const txt=v=>String(v??"").trim(),low=s=>txt(s).toLocaleLowerCase("tr"),obj=v=>v&&typeof v==="object"&&!Array.isArray(v);
const slug=s=>norm(String(s||"")).replace(/[^a-z0-9]+/g,"-").replace(/^-+|-+$/g,"")||"kalem";
const TABLES=[["vp_prod_list","name"],["vp_promo_list","product"],["rp_prod_map","name"]];
const NOREF={ip_products:1,ip_rivals:1}; /* rakiplerdeki "urun" serbest metindir */
const list=()=>svcParse(state[MID]).filter(w=>w.name);
const trows=id=>(Array.isArray(state[id])?state[id]:[]).filter(obj);
const full=r=>obj(r)&&Object.entries(r).some(([k,v])=>k==="kw"||k==="kitle"?Array.isArray(v)&&v.length:txt(v)!=="");
/* kod eklenmeden önceki anahtar (addan) ve plan kimliği (U-…) — eski kayıtları tanımak için */
function legacy(){let seen={},K=[];svcParse(state[MID]).forEach(w=>{let b=slug(w.name),k=b,n=2;while(seen[k])k=b+"-"+n++;seen[k]=1;if(w.name)K.push(k)});
 let used={},ids=K.map(k=>{let b="U-"+(k.replace(/-/g,"").toUpperCase().replace(/[^A-Z0-9]/g,"").slice(0,4)||"KLM"),id=b,n=2;while(used[id])id=b+n++;used[id]=1;return id});return {K,ids}}
function oldMap(L){let {K,ids}=legacy(),S=new Set(L.map(w=>low(w.sku))),M=new Map();L.forEach((w,i)=>{if(w.sku)[K[i],ids[i]].forEach(o=>{if(o&&!S.has(low(o))&&!M.has(o))M.set(o,w.sku)})});return M}
function walkRefs(fn){const walk=o=>{if(Array.isArray(o))return o.forEach(walk);if(!obj(o))return;Object.keys(o).forEach(k=>{if(k==="urun"&&typeof o[k]==="string")fn(o,k);else walk(o[k])})};
 Object.keys(state).filter(k=>/^ip_/.test(k)&&!NOREF[k]).forEach(k=>walk(state[k]))}
const pool=()=>obj(state.vp_pool)&&obj(state.vp_pool.items)?Object.values(state.vp_pool.items).filter(obj):[];
const kwRows=()=>window.KW&&FI.oc_keywords&&txt(state.oc_keywords)?window.KW.parse(state.oc_keywords):[];
/* bağlı kayıtları eski değerden yeni koda taşır */
function move(M){let ch=0;if(!M.size)return 0;
 let S=obj(state[PID])?state[PID]:null;
 if(S){let mv=[...M].filter(([o,n])=>o!==n&&S[o]!==undefined).map(([o,n])=>{let r=S[o];delete S[o];return [n,r]});
  mv.forEach(([k,r])=>{let T=S[k];if(T!==undefined&&full(T)){if(!full(r))return;
    if(obj(r)&&Object.keys(r).every(x=>T[x]===undefined||JSON.stringify(T[x])===JSON.stringify(r[x]))){Object.assign(T,r);ch++;return}
    let z=k+"-eski",i=2;while(S[z]!==undefined)z=k+"-eski-"+i++;S[z]=T}S[k]=r;ch++})}
 walkRefs((o,k)=>{if(M.has(o[k])&&M.get(o[k])!==o[k]){o[k]=M.get(o[k]);ch++}});
 let G=obj(state.ip_lg_review)?state.ip_lg_review:null;
 if(G)[...M].forEach(([o,n])=>{let a="urun:"+o,b="urun:"+n;if(a!==b&&G[a]!==undefined){if(G[b]===undefined)G[b]=G[a];delete G[a];ch++}});
 pool().forEach(r=>{if(typeof r.prod==="string"&&M.has(r.prod)&&M.get(r.prod)!==r.prod){r.prod=M.get(r.prod);ch++}});
 if(obj(state.oc_cross)){const to=c=>M.has(c)?M.get(c):c,N={};Object.keys(state.oc_cross).forEach(k=>{const n=to(k),v=(Array.isArray(state.oc_cross[k])?state.oc_cross[k]:[]).map(to);N[n]=[...new Set((N[n]||[]).concat(v))].filter(c=>c!==n)});
  if(JSON.stringify(N)!==JSON.stringify(state.oc_cross)){state.oc_cross=N;ch++}}
 return ch}
/* görülmüş kodlar (oturumluk): liste kodsuz olarak yeniden yazılırsa (Claude yanıtını içe aktarma, eski parça dosyası, satırı silip
   yeniden ekleme) aynı adlı kalem eski kodunu geri alır; yoksa yeni kod verilir ve bağlı kayıtlar sahipsiz kalırdı. */
const SEEN=new Map();
const nameKeys=W=>{const c={};return W.map(w=>{const b=low(w.name);c[b]=(c[b]||0)+1;return b+"\u0001"+c[b]})};
function remember(){const L=list(),K=nameKeys(L);L.forEach((w,i)=>{if(w.sku)SEEN.set(K[i],w.sku)})}
/* eski kayıttaki elle yazılmış "kod", taşınırken otomatik koda göre önceliklidir (liste kodları kayıtlardan önce verilmiş olabilir) */
function adopt(M){let S=obj(state[PID])?state[PID]:null,ch=0;if(!S)return 0;
 [...new Set(M)].forEach(o=>{let r=S[o];if(!/^UH-\d+$/.test(o)||!obj(r))return;let k=svcClean(String(r.kod||"").replace(/\s+/g," "));if(!k||low(k)===low(o)||S[k]!==undefined)return;
  let W=svcParse(state[MID]);if(W.some(w=>low(w.sku)===low(k)))return;let w=W.find(x=>x.name&&x.sku===o);if(!w)return;w.sku=k;state[MID]=svcSer(W);delete r.kod;relink(o,k);ch++});
 return ch}
/* eksik ve yinelenen kodlar */
function assign(){let W=svcParse(state[MID]),L=W.filter(w=>w.name),taken=new Set(),need=[],NK=nameKeys(L);
 L.forEach(w=>{let l=low(w.sku);if(!l||taken.has(l)){w.sku="";need.push(w)}else taken.add(l)});
 if(!need.length)return 0;
 let S=obj(state[PID])?state[PID]:{},{K}=legacy(),max=0;
 const see=v=>{let m=/^UH-(\d+)/i.exec(txt(v));if(m)max=Math.max(max,+m[1])};
 taken.forEach(see);Object.keys(S).forEach(see);SEEN.forEach(see);walkRefs((o,k)=>see(o[k]));trows("vp_prod_list").concat(trows("vp_promo_list"),trows("rp_prod_map")).forEach(r=>see(r.ukod));
 kwRows().forEach(r=>see(r.s));pool().forEach(r=>see(r.prod));Object.entries(obj(state.oc_cross)?state.oc_cross:{}).forEach(([k,v])=>[k].concat(v).forEach(see));Object.keys(obj(state.ip_lg_review)?state.ip_lg_review:{}).forEach(k=>see(k.replace(/^urun:/,"")));
 need.forEach(w=>{let r=S[K[L.indexOf(w)]],want=r?svcClean(String(r.kod||"").replace(/\s+/g," ")):"";
  let old=SEEN.get(NK[L.indexOf(w)]);
  if(want&&!taken.has(low(want)))w.sku=want;else if(old&&!taken.has(low(old)))w.sku=old;else{do{w.sku="UH-"+String(++max).padStart(3,"0")}while(taken.has(low(w.sku)))}taken.add(low(w.sku))});
 state[MID]=svcSer(W);return need.length}
/* tablo satırları: ukod = bağlı kalemin kodu, uad = bağlandığı andaki ad */
function tables(L){let N=new Map(),C=new Map(),ch=0;L.forEach(w=>{if(!N.has(low(w.name)))N.set(low(w.name),w);C.set(low(w.sku),w)});
 TABLES.forEach(([id,col])=>trows(id).forEach(r=>{let n=txt(r[col]),hit=N.get(low(n)),before=[r[col],r.ukod,r.uad,r.sku].join("\u0001");
  const link=w=>{let old=r.ukod;r.ukod=w.sku;r.uad=r[col];if(id==="rp_prod_map"&&(old!==w.sku&&!txt(r.sku)||old&&r.sku===old))r.sku=w.sku};
  if(r.ukod&&n&&n===txt(r.uad)){let w=C.get(low(r.ukod));if(w){if(w.name!==n)r[col]=w.name;link(w)}else if(hit)link(hit)}
  else if(hit)link(hit);else if(r.ukod!==undefined){delete r.ukod;delete r.uad}
  if([r[col],r.ukod,r.uad,r.sku].join("\u0001")!==before)ch++}));return ch}
/* anahtar kelime grupları: kod esas, ad koddan yazılır */
function keywords(L){let R=kwRows(),N=new Map(),C=new Map(),ch=0;L.forEach(w=>{if(!N.has(low(w.name)))N.set(low(w.name),w);C.set(low(w.sku),w)});
 R.forEach(r=>{if(r.g!=="product")return;let w=r.s&&C.get(low(r.s));if(w){if(r.p!==w.name){r.p=w.name;ch++}return}let h=N.get(low(r.p));if(h&&r.s!==h.sku){r.s=h.sku;ch++}});
 if(ch)state.oc_keywords=window.KW.join(R);return ch}
/* Fırsat Havuzu: ürün adı yazılmışsa koda çevrilir */
function poolNames(L){let N=new Map(),ch=0;L.forEach(w=>{if(!N.has(low(w.name)))N.set(low(w.name),w)});pool().forEach(r=>{let w=typeof r.prod==="string"&&N.get(low(r.prod));if(w){r.prod=w.sku;ch++}});return ch}
function sync(){if(typeof projectReady==="function"&&!projectReady())return 0;if(!list().length)return 0;
 remember();let ch=assign(),L=list(),M=oldMap(L),S0=obj(state[PID])?state[PID]:{},moved=[...M].filter(([o])=>S0[o]!==undefined).map(x=>x[1]);ch+=move(M);
 ch+=adopt(moved);L=list();remember();
 let S=obj(state[PID])?state[PID]:null;
 if(S){L.forEach(w=>{let r=S[w.sku];if(obj(r)&&r.kod!==undefined&&low(svcClean(r.kod))===low(w.sku)){delete r.kod;ch++;if(!full(r))delete S[w.sku]}});if(!Object.keys(S).length)delete state[PID]}
 return ch+tables(L)+keywords(L)+poolNames(L)}
const master=()=>document.querySelector('.field[data-field-id="'+MID+'"] .svcBox');
/* yazılmakta olan kaleme kod verilmez: odak kodu boş satırdaysa ya da bir kod kutusundaysa beklenir. Odak ürün kaydı formundayken de
   beklenir: formun anahtarı taşımayla eskirse yazılan değer ayrı bir kayda düşer. */
function busy(){let a=document.activeElement;if(!a||!a.closest)return false;if(a.closest(".prBox"))return true;
 let row=a.closest('.field[data-field-id="'+MID+'"] .svcRow');if(!row)return false;let s=row.querySelector(".svcSku");return !s||a===s||!txt(s.value)}
function fill(){let b=master();if(!b)return;let L=list(),i=0;b.querySelectorAll(".svcRow").forEach(r=>{let n=r.querySelector(".svcName"),s=r.querySelector(".svcSku");if(!n||!txt(n.value))return;let w=L[i++];if(w&&s&&s!==document.activeElement&&s.value!==w.sku)s.value=w.sku})}
let RUN=false;
function run(){if(RUN||busy())return 0;RUN=true;let ch=0;try{ch=sync()}catch(e){console.error("Ürün kodu eşleştirmesi",e)}RUN=false;if(ch){fill();if(document.querySelector('.field[data-field-id="'+PID+'"] .prBox'))setTimeout(()=>refreshField(PID),0)}return ch}
function draw(){save();renderRules();renderProgress()}
remember();
if(typeof ocSync==="function"){const _os=ocSync;ocSync=function(){remember();let r=_os.apply(this,arguments);if(run())setTimeout(()=>save(),0);return r}}
if(typeof exImport==="function"){const _ei=exImport;exImport=function(d){let r=_ei.apply(this,arguments);if(r&&run()){draw();renderConfig()}return r}}
document.addEventListener("focusout",e=>{let row=e.target.closest&&e.target.closest('.field[data-field-id="'+MID+'"] .svcRow');if(!row)return;
 setTimeout(()=>{if(row.contains(document.activeElement))return;if(run()){draw();svcRule(FI[MID])}},0)});
document.addEventListener("focusout",e=>{if(!e.target.closest||!e.target.closest(".prBox"))return;
 setTimeout(()=>{let a=document.activeElement;if(a&&a.closest&&a.closest(".prBox"))return;if(run())draw()},0)});
/* kodu elle değiştirme: ana listede ya da ürün kaydında */
let SNAP=null;
const kind=t=>t&&t.classList&&t.classList.contains("svcSku")&&t.closest('.field[data-field-id="'+MID+'"]')?"list":t&&t.matches&&t.matches(".prBox .prKod input")?"rec":"";
document.addEventListener("focusin",e=>{if(kind(e.target))SNAP={el:e.target,o:svcClean(e.target.value)}});
const say=(el,m)=>{let box=el.closest(".field");if(!box)return;let p=box.querySelector(".skuMsg");if(!p){p=document.createElement("p");p.className="skuMsg";p.setAttribute("role","status");el.closest(".svcBox,.prKod").appendChild(p)}p.textContent=m};
document.addEventListener("change",e=>{let t=e.target,k=kind(t);if(!k)return;if(typeof requireProject==="function"&&!requireProject())return;
 let o=SNAP&&SNAP.el===t?SNAP.o:"",n=svcClean(t.value),L=list();
 if(k==="rec"){let key=JSON.parse(t.dataset.r),I=window.prItems(),i=I.findIndex(x=>x.k===key);if(i<0)return;o=I[i].sku;
  if(n===o)return;if(!n){t.value=o;say(t,"Kod boş bırakılamaz; eski kod geri yazıldı.");return}
  if(L.some((w,j)=>j!==i&&low(w.sku)===low(n))){t.value=o;say(t,`“${n}” kodu başka bir kalemde kullanılıyor.`);return}
  let W=svcParse(state[MID]),w=W.filter(x=>x.name)[i];w.sku=n;state[MID]=svcSer(W);relink(o||key,n);draw();refreshField(PID);
  let d=document.querySelector(`.prRec[data-key="${CSS.escape(n)}"]`);if(d){d.open=true;let inp=d.querySelector(".prKod input");if(inp)say(inp,`Kod “${n}” oldu; bağlı kayıtlar yeni koda taşındı.`)}else requestAnimationFrame(()=>{});return}
 if(n===o)return;let b=t.closest(".svcBox");
 if(!n){if(o){t.value=o;svcSave(MID,b);say(t,"Kod boş bırakılamaz; eski kod geri yazıldı.")}return}
 let others=[...b.querySelectorAll(".svcSku")].filter(x=>x!==t).map(x=>low(x.value));
 if(others.includes(low(n))){t.value=o;svcSave(MID,b);say(t,`“${n}” kodu başka bir kalemde kullanılıyor.`);SNAP={el:t,o};return}
 SNAP={el:t,o:n};if(o){relink(o,n);say(t,`Kod “${o}” → “${n}”: bağlı kayıtlar yeni koda taşındı.`)}draw();svcRule(FI[MID])});
function relink(o,n){move(new Map([[o,n]]));
 TABLES.forEach(([id])=>trows(id).forEach(r=>{if(r.ukod===o){r.ukod=n;if(id==="rp_prod_map"&&r.sku===o)r.sku=n}}));
 let R=kwRows(),c=0;R.forEach(r=>{if(r.s===o){r.s=n;c++}});if(c)state.oc_keywords=window.KW.join(R);
 if(typeof faAuto==="function")faAuto(MID)}
/* dışa dönük yardımcılar */
const byName=n=>list().find(w=>low(w.name)===low(n));
const tag=n=>{let w=byName(n);return w&&w.sku?" [SKU: "+w.sku+"]":""};
function ref(v){let s=txt(v);if(!s)return v;let L=list(),w=L.find(x=>x.sku&&low(x.sku)===low(s))||L.find(x=>low(x.name)===low(s));if(w&&w.sku)return w.sku;
 let m=/\(([^()]+)\)\s*$/.exec(s);if(m){let h=L.find(x=>x.sku&&low(x.sku)===low(m[1]));if(h)return h.sku}
 return oldMap(L).get(s)||v}
const codes=()=>{let L=list().filter(w=>w.sku).slice(0,60);return L.length?": "+L.map(w=>w.sku+" = "+w.name).join("; "):""};
/* yıllık plan tablolarının kuralında kodlar */
if(typeof rule==="function"){const _r=rule;rule=function(f){let r=_r.apply(this,arguments);if(!r||!f||(f.id!=="vp_prod_list"&&f.id!=="vp_promo_list"))return r;
 let seen=new Set(),T=trows(f.id).filter(x=>x.ukod&&!seen.has(x.ukod)&&seen.add(x.ukod)).map(x=>`${x.uad} = ${x.ukod}`);return T.length?r.replace(/\s*$/,"")+" Ürün / hizmet kodları (SKU): "+T.join("; ")+".":r}}
window.SKU={run,sync,ref,tag,list:codes,relink};
if(run()){draw();renderConfig()}
})();
