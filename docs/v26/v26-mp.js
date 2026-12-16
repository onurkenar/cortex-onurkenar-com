/* 10. Satış › Pazar Yerleri ve İlan ve Hizmet Portalları — arayüz (2026-12-15; veri docs/v26/mp_ekle.py).
   - Pazaryeri Mağazalarım (si_sellers): aktif / planlanan pazar yerleri ve portallar. Aynı değer iki listede olamaz: birine eklenince
     ötekinden çıkar (setv sarmalanır); içe aktarmayla ikisinde de varsa uyarı (GR_EXTRA).
   - Platform bölümleri (hideEmpty): hiçbir kararı görünmeyen bölüm sol menüden düşer (renderSideNav sarmalanır, numaralar yenilenir).
   - Mağaza adresleri (oc_marketplaces / oc_classifieds, kutuda showWhen, alanda otherWhen): yalnız AKTİF platformun kutusu görünür;
     Amazon Türkiye / yurt dışı kutuları Amazon mağaza seçimine (mk_amz_stores) bağlı; "Diğer" kutusu giriş kararında seçim varken
     görünür. Gizli kutudaki adres silinmez, kurala ve dışa aktarıma girmez (accRows / accList / accInput sarmalanır).
   - Eski kayıtlar bir kez taşınır (ocSync sarmalı, state.mpMig): Amazon'da / Etsy'de Satış evet → aktif, ileride → planlanan;
     adresi dolu platform aktif listeye; Dolap adresi İlan Portalı Mağazaları'ndan Pazar Yeri Mağazaları'na kopyalanır;
     "Pazarama, PttAVM ve İdefix Reklam Planı" üç yeni karara kopyalanır. Eski anahtarlar silinmez.
   - İlgili kararlar kartı: Satış › Pazar Yerleri / İlan ve Hizmet Portalları bölümlerinde ve Satış dashboard'unda.
   Kaynak docs/v26/v26-mp.{js,css} → docs/v26/mp_kod.py */
(function(){
if(window.MP_ON)return;window.MP_ON=1;
const PAIRS=[["si_mp_active","si_mp_planned"],["si_cls_active","si_cls_planned"],["si_fl_active","si_fl_planned"],["si_flh_active","si_flh_planned"],
 ["si_edu_active","si_edu_planned"],["si_tut_active","si_tut_planned"],["si_job_active","si_job_planned"]];
const arr=id=>Array.isArray(state[id])?state[id]:[];
const on=id=>!!(FI[id]&&shown(FI[id]));
/* --- 1) aktif / planlanan çakışması --- */
const _setv=setv;setv=function(id,v,multi){let r=_setv.apply(this,arguments);try{let p=PAIRS.find(x=>x.includes(id));if(p&&multi&&arr(id).includes(v)){let o=p[0]===id?p[1]:p[0];if(arr(o).includes(v)){state[o]=arr(o).filter(x=>x!==v);if(!state[o].length)delete state[o];save();renderFields();renderProgress();renderRules()}}}catch(e){console.error("Pazar yeri seçimi",e)}return r};
/* --- 2) adres kutuları --- */
function boxOk(f,a){let w=a.showWhen;if(!w)return true;if(Array.isArray(w))return w.some(x=>boxOk(f,Object.assign({},a,{showWhen:x})));if(!on(w.field)||!arr(w.field).includes(w.value))return false;
 if(w.value==="amazon"&&on("mk_amz_stores")&&arr("mk_amz_stores").length){let st=arr("mk_amz_stores");if(a.k==="amazon_tr")return st.includes("tr");if(a.k==="amazon_global")return st.some(x=>x!=="tr")}return true}
const gated=f=>!!(f&&f.accounts&&f.accounts.some(a=>a.showWhen));
const otherOk=f=>!f.otherWhen||f.otherWhen.some(id=>on(id)&&(arr(id).length||state[id]==="yes"));
/* Adres kutusunu açan aktif listeler (kutulardaki showWhen alanları); bağlantı ilk GÖRÜNÜR listeye gider (çıkmaz bağlantı olmaz). */
const actF=f=>{let L=[];(f.accounts||[]).forEach(a=>[].concat(a.showWhen||[]).forEach(w=>{if(w&&w.field&&!L.includes(w.field))L.push(w.field)}));return L};
const tgt=f=>{let L=actF(f).map(id=>FI[id]).filter(Boolean);return L.find(x=>shown(x))||L[0]};
F.forEach(f=>{if(!gated(f)||!f.jump||Object.getOwnPropertyDescriptor(f,"jump").get)return;let base=f.jump;
 Object.defineProperty(f,"jump",{configurable:true,enumerable:true,set(v){base=v},get(){let t=tgt(f);if(!t||!base||t.id===base.field||shown(FI[base.field]||{}))return base;
  return {field:t.id,text:((SI[t.section]||{}).name||"")+"'da aktif platformları seçin"}}})});
const _accRows=accRows;accRows=function(f){if(!gated(f))return _accRows.apply(this,arguments);return [f.accounts.filter(a=>boxOk(f,a))]};
const _accList=accList;accList=function(f){if(!gated(f))return _accList.apply(this,arguments);let v=accVal(f);
 return f.accounts.filter(a=>boxOk(f,a)&&String(v[a.k]||"").trim()).map(a=>[a.label,String(v[a.k]).trim()]).concat(otherOk(f)?mkCols(v.diger).filter(x=>x[0]).map(x=>x[1]?[x[0],x[1]]:["Diğer",x[0]]):[])};
const _accInput=accInput;accInput=function(f){if(!gated(f))return _accInput.apply(this,arguments);let v=accVal(f),hid=f.accounts.filter(a=>!boxOk(f,a)&&String(v[a.k]||"").trim()),
 vis=f.accounts.filter(a=>boxOk(f,a)),g=tgt(f),gs=g&&SI[g.section]||{},ok=otherOk(f),x=ok?f:Object.assign({},f,{noOther:true});
 let note=(!vis.length?`<p class="accNote">Adres kutuları yalnız <button type="button" class="linkBtn" style="margin:0" data-v26="view" onclick="goToField('${g?g.section:""}','${g?g.id:""}')">${E(gs.name||"Satış")}</button>'da aktif seçilen platformlar için açılır.</p>`:"")+
  (hid.length?`<p class="accNote">${hid.length} adres gizli (${E(hid.map(a=>a.label).join(", "))}): platform aktif listesinde değil. Adresler silinmedi; platform yeniden aktif seçilince görünür.</p>`:"");
 let h=_accInput.call(this,x);return note?h.replace('<div class="accField">','<div class="accField">'+note):h};
/* --- 3) boş platform bölümleri menüden düşer --- */
const _rsn=renderSideNav;renderSideNav=function(){let r=_rsn.apply(this,arguments),ch=0;
 S.forEach(s=>{if(!s.hideEmpty)return;if(F.some(f=>f.section===s.id&&shown(f)&&(typeof navF!=="function"||navF(f))))return;let el=sideNav.querySelector(`.menuSection[data-section="${s.id}"]`);if(el){el.remove();ch=1}});
 if(ch&&typeof window.navNumber==="function")window.navNumber();return r};
/* --- 4) eski kayıtların taşınması (bir kez) --- */
const BOX={amazon_tr:"amazon",amazon_global:"amazon"};
function add(id,v){let a=arr(id);if(!a.includes(v)){state[id]=a.concat([v]);return 1}return 0}
function mig(){if(state.mpMig)return false;let acc=x=>{let v=state[x];return v&&typeof v==="object"?v:typeof v==="string"&&v.trim()?{diger:v}:{}},om=acc("oc_marketplaces"),oc=acc("oc_classifieds"),
 has=o=>Object.keys(o).some(k=>k!=="diger"&&String(o[k]||"").trim());
 if(!(state.mk_amz_sell||state.mk_etsy_sell||state.mk_mpx_ads||has(om)||has(oc)))return false;
 let both=(v,act)=>{if(!arr("si_mp_active").includes(v)&&!arr("si_mp_planned").includes(v))add(act?"si_mp_active":"si_mp_planned",v)};
 [["mk_amz_sell","amazon"],["mk_etsy_sell","etsy"]].forEach(([k,v])=>{if(state[k]==="yes")both(v,1);else if(state[k]==="later")both(v,0)});
 Object.keys(om).forEach(k=>{if(k==="diger"||!String(om[k]||"").trim())return;both(BOX[k]||k,1)});
 if(String(oc.dolap||"").trim()){if(!String(om.dolap||"").trim()){let o=state.oc_marketplaces&&typeof state.oc_marketplaces==="object"?state.oc_marketplaces:(state.oc_marketplaces?{diger:String(state.oc_marketplaces)}:{});o.dolap=oc.dolap;state.oc_marketplaces=o}both("dolap",1)}
 Object.keys(oc).forEach(k=>{if(k==="diger"||k==="dolap"||!String(oc[k]||"").trim())return;if(!arr("si_cls_active").includes(k)&&!arr("si_cls_planned").includes(k))add("si_cls_active",k)});
 if(state.mk_mpx_ads)["mk_pzr_ads","mk_ptt_ads","mk_idx_ads"].forEach(k=>{if(state[k]===undefined)state[k]=state.mk_mpx_ads});
 state.mpMig=new Date().toISOString().slice(0,10);return true}
/* İlan portalı ücretli görünürlük (2026-12-15, kullanıcı onayı): mk_cls_ads'tan çıkan portala özgü seçimler bir kez mk_cls_ads_old'a
   alınır (silinmez) ve aktif / planlanan seçilen her portalın karşılık gelen seçeneğine bir kez eklenir; portal sonradan seçilirse o zaman. */
const CLS_MAP={membership:{sahibinden:["mk_sahibinden","store"],hepsiemlak:["mk_hepsiemlak","office"],emlakjet:["mk_emlakjet","package"],arabam:["mk_arabam","corporate"]},
 boost:{sahibinden:["mk_sahibinden","doping"],hepsiemlak:["mk_hepsiemlak","boost"],emlakjet:["mk_emlakjet","showcase"],arabam:["mk_arabam","turbo"]},
 portal_ads:{sahibinden:["mk_sahibinden","brand_ads"],hepsiemlak:["mk_hepsiemlak","brand_ads"],emlakjet:["mk_emlakjet","display_ads"]},
 letgo_vitamin:{letgo:["mk_lg_listing","vitamin"]}};
function clsMig(){let ch=0,cur=arr("mk_cls_ads"),old=cur.filter(v=>CLS_MAP[v]);
 if(old.length){state.mk_cls_ads_old=Array.from(new Set(arr("mk_cls_ads_old").concat(old)));let rest=cur.filter(v=>!CLS_MAP[v]);if(rest.length)state.mk_cls_ads=rest;else delete state.mk_cls_ads;ch=1}
 let st=arr("mk_cls_ads_old");if(!st.length)return ch;let done=state.mpClsMig||{};
 new Set(arr("si_cls_active").concat(arr("si_cls_planned"))).forEach(p=>{if(done[p])return;st.forEach(v=>{let x=CLS_MAP[v]&&CLS_MAP[v][p];if(x&&FI[x[0]])add(x[0],x[1])});done[p]=1;ch=1});
 if(ch)state.mpClsMig=done;return ch}
/* İlan ve hizmet portalı giriş kararı (2026-12-16, kullanıcı onayı): portal kararları artık yalnız portal aktif / planlanan
   seçiliyse görünür. Kayıtlı seçimi olan ama giriş kararında seçili olmayan portal bir kez Aktif listeye eklenir (state.mpClsSel);
   hiçbir değer silinmez. Boş projeye dokunulmaz: işaret yalnız portal verisi ya da giriş kararı varken konur. */
const CLS_FLD={mk_sahibinden:"sahibinden",mk_hepsiemlak:"hepsiemlak",mk_emlakjet:"emlakjet",mk_arabam:"arabam",mk_armut:"armut",mk_lg_setup:"letgo",mk_lg_listing:"letgo",mk_lg_delivery:"letgo"};
function filled(v){return Array.isArray(v)?v.length>0:v&&typeof v==="object"?Object.keys(v).length>0:v!==undefined&&v!==null&&String(v).trim()!==""}
function clsSel(){if(state.mpClsSel)return 0;let ids=Object.keys(CLS_FLD).filter(k=>filled(state[k]));
 if(!ids.length&&!state.si_cls_active&&!state.si_cls_planned)return 0;
 let sel=new Set(arr("si_cls_active").concat(arr("si_cls_planned")));ids.forEach(k=>{let p=CLS_FLD[k];if(!sel.has(p)){add("si_cls_active",p);sel.add(p)}});
 state.mpClsSel=new Date().toISOString().slice(0,10);return 1}
if(typeof ocSync==="function"){const _os=ocSync;ocSync=function(){let r=_os.apply(this,arguments);try{if(mig()){try{["si_mp_active","si_mp_planned","si_cls_active"].forEach(id=>FI[id]&&typeof faAuto==="function"&&faAuto(id))}catch(e){}}}catch(e){console.error("Pazar yeri taşıması",e)}try{clsSel()}catch(e){console.error("Portal seçimi taşıması",e)}try{clsMig()}catch(e){console.error("İlan portalı taşıması",e)}return r}}
/* --- 5) uyarı: iki listede birden --- */
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[];PAIRS.forEach(([a,p])=>{if(!on(a))return;let x=arr(a).filter(v=>arr(p).includes(v));
 if(x.length)W.push({id:a,k:"Uyumsuzluk",t:"Satış",m:"Hem aktif hem planlanan seçilmiş: "+x.map(v=>((FI[a].options||[]).find(o=>o.value===v)||{}).label||v).join(", ")+". Mağazası açıksa yalnız aktif listesinde bırakın."})});return W});
/* --- 6) İlgili kararlar kartı --- */
const REL=[
 {k:"stores",t:"Ortak Bilgiler › Dijital Hesaplar",why:"Pazar yeri ve ilan portalı mağaza adresleri; alan, kapı sorusu Evet ise görünür ve yalnız Pazaryeri Mağazalarım'da / İlan ve Hizmet Portallarım'da aktif seçilen platformların kutuları açılır. Sitedeki mağaza bağlantıları buradan alınır.",ids:()=>["oc_marketplaces","oc_classifieds"]},
 {k:"ads",t:"Pazarlama › Reklam Kanalları",why:"Pazar yeri reklamları (Trendyol, HepsiAd, N11, Amazon Ads, Etsy Ads …) Reklam Kanalları'nda seçilince platform bölümlerindeki reklam kararları açılır; aktif pazar yerlerinden öneri gelir.",ids:()=>["mk_ads_channels"]},
 {k:"plan",t:"Yıllık İçerik & Reklam Planı › Pazar yeri reklam planı",why:"Pazar yeri reklamlarının yıllık plana nasıl gireceği (çok satanlar, reklam maliyeti oranı, kampanya günleri, stok, komisyon); aktif pazar yerlerinden öneri gelir.",ids:()=>["vp_channels","vp_mp_plan"]},
 {k:"own",t:"Kararlar › Kendi pazar yeriniz ve ETBİS",why:"Kendi sitenizi pazar yeri olarak kuruyorsanız satıcı kuralları İş Modülleri › Pazar Yeri Modülü'nde; pazar yerlerinde satış ETBİS bildirimlerini de etkiler.",ids:()=>["mp_model","etbis_policy"]},
];
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function num(id){try{return typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){return ""}}
function row(f){let s=SI[f.section]||{},n=num(f.id),v="";try{v=shown(f)?ocVal(f):'<span class="ocEmpty">Koşulu kapalı</span>'}catch(e){v=""}
 return `<div class="ocRow"><dt>${n?`<span class="srNum">${esc(n)}</span> `:""}${esc(f.label)}<small>${esc((AREA_LB[AREA(s)]||"Kararlar")+" › "+(s.name||""))}</small></dt><dd>${v}</dd><button type="button" class="linkBtn" onclick="goToField('${esc(f.section)}','${esc(f.id)}')">Karara git →</button></div>`}
function group(g){let L=g.ids().map(id=>FI[id]).filter(Boolean);if(!L.length)return "";return `<div class="srGrp"><h4>${esc(g.t)}</h4><p class="srWhy">${esc(g.why)}</p><dl class="ocList">${L.map(row).join("")}</dl></div>`}
function card(dash){let G=REL.map(group).filter(Boolean);if(!G.length)return "";
 return `<section class="gCard ocRef seoRel mpRel${dash?" seoRelDash":""}"><h3>İlgili kararlar</h3><p>Pazar yeri ve ilan portallarını ilgilendiren ama kendi menüsünde verilen kararlar. Burada yalnız gösterilir; değiştirmek için “Karara git” bağlantısını kullanın.</p>${G.join("")}</section>`}
const relSec=s=>s&&(s.id==="si_sellers"||s.id==="si_portals"||(s.nav==="sales"&&(s.navGroup==="Pazar Yerleri"||s.navGroup==="İlan ve Hizmet Portalları")));
window.mpRelCard=s=>relSec(s)?card(false):"";
if(typeof ocRefBox==="function"){const _orb=ocRefBox;ocRefBox=function(s){let h=_orb.apply(this,arguments);try{h+=window.mpRelCard(s)}catch(e){}return h}}
function put(){let ad=document.getElementById("areaDash"),st=typeof adState==="function"?adState():null;if(!ad||ad.hidden||!st||!st.on||st.area!=="sales")return;
 let side=ad.querySelector(".ovSide");if(!side)return;let h=card(true),old=side.querySelector(".mpRelWrap"),sig=String(h.length)+"|"+h.slice(-80);
 if(old){if(old.dataset.sig===sig)return;old.remove()}if(!h)return;side.insertAdjacentHTML("beforeend",`<div class="seoRelWrap mpRelWrap">${h}</div>`);let n=side.querySelector(".mpRelWrap");if(n)n.dataset.sig=sig}
let busy=0;const obs=()=>{if(busy)return;busy=1;requestAnimationFrame(()=>{busy=0;try{put()}catch(e){}})};
function attach(){let el=document.getElementById("areaDash");if(el&&!el.dataset.mpRel){el.dataset.mpRel="1";new MutationObserver(obs).observe(el,{childList:true})}obs()}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",attach);else setTimeout(attach,0);
/* "N önceki kararınız gizlendi" notu (hiddenNote → under) yalnız showIf'e bakıyordu; pazar yeri / portal giriş kararlarına
   showIfAny ile bağlı kararlar da sayılsın (yalnız bu dört giriş kararı için; diğer alanların davranışı aynı). */
const GATE_IDS=[].concat(...PAIRS,["si_fl_sell","si_fl_hire"]);
if(typeof under==="function"){const _under=under;under=function(f,id){if(_under(f,id))return true;
 return !!f&&GATE_IDS.includes(id)&&Array.isArray(f.showIfAny)&&f.showIfAny.some(g=>(Array.isArray(g)?g:[g]).some(c=>c&&c.field===id))}}
/* Öneri ve karşı liste (2026-12-16, kullanıcı bildirimi): aktif listede seçili pazar yeri / portal planlanan listesinde önerilmez
   (ve tersi). Alanın recommend'i çalışma anında karşı listedeki değerler çıkarılarak okunur (getter; DATA değişmez) — öneri notu
   (recNote), eksik sayısı (recPick / recNeed), "Öneriyi uygula" ve "Kararlarınıza uygun" süzgeci aynı kaynaktan okuduğu için hepsi
   kapsanır. recAdd ayrıca karşı listedeki değeri hiç eklemez: setv sarmalı onu aktif listeden çıkarırdı. Uyumsuzluk uyarısı aynı. */
PAIRS.forEach(p=>p.forEach((id,n)=>{let f=FI[id];if(!f||!f.recommend||Object.getOwnPropertyDescriptor(f,"recommend").get)return;let o=p[1-n],base=f.recommend;
 Object.defineProperty(f,"recommend",{configurable:true,enumerable:true,set(v){base=v},get(){let ex=arr(o);if(!ex.length||!base)return base;
  return [].concat(base).map(m=>m&&m.map?Object.assign({},m,{map:Object.fromEntries(Object.keys(m.map).map(k=>[k,[].concat(m.map[k]).filter(x=>!ex.includes(x))]))}):m)}})}));
if(typeof recAdd==="function"){const _ra=recAdd;recAdd=function(id,vals){let p=PAIRS.find(x=>x.includes(id));if(p){let o=p[0]===id?p[1]:p[0];vals=[].concat(vals||[]).filter(x=>!arr(o).includes(x))}return _ra.call(this,id,vals)}}
/* İlan ve hizmet portalı kuralı (2026-12-16, kullanıcı kararı; veri docs/v26/cls_gorunur_ekle.py): si_cls_active / si_cls_planned
   proje türü, sektör ya da modül işaret ediyorsa görünür (showIfAny). §34: kayıtlı seçimi olan projede kural sağlanmasa da görünür
   kalır ve not çıkar; seçim kaldırılınca gizlenir. Kararlar gizliyken Pazaryeri Mağazalarım'da bilgi satırı. */
/* 2026-12-16 Faz 1 (platform kapı soruları, docs/v26/platform_kapi_ekle.py): kural artık kapı sorusu si_cls_use'da; kapıda
   kayıtlı "Evet" varsa kural sağlanmasa da kapı görünür kalır ve not çıkar. Veri katmanı yoksa eski davranış (listeler). */
const CLS_G=FI.si_cls_use?["si_cls_use"]:["si_cls_active","si_cls_planned"];
const clsSel_=()=>CLS_G.some(id=>arr(id).length>0||state[id]==="yes");
const cOk=c=>{let v=state[c.field];return (Array.isArray(v)?v.some(x=>c.in.includes(x)):c.in.includes(v))&&shown(FI[c.field])};
const clsRule=()=>{let f=FI[CLS_G[0]];return !f||!Array.isArray(f.showIfAny)||f.showIfAny.some(g=>(Array.isArray(g)?g:[g]).every(cOk))};
{const _sh=shown;shown=function(f){let r=_sh.apply(this,arguments);if(!r&&f&&CLS_G.includes(f.id)&&Array.isArray(f.showIfAny)&&clsSel_())return _sh.call(this,Object.assign({},f,{showIfAny:null}));return r}}
if(typeof hiddenNote==="function"){const _hn=hiddenNote;hiddenNote=function(f){let h=_hn.apply(this,arguments);try{if(f&&CLS_G.includes(f.id)&&clsSel_()&&!clsRule())
 h=`<div class="warnNote" role="note">Proje türü / sektör ilan ve hizmet portalı kullanımına işaret etmiyor; kullanmıyorsanız seçimi kaldırın.</div>`+h}catch(e){}return h}}
const CLS_INFO=()=>`<div class="recNote mpClsInfo" role="note"><span>İlan ve hizmet portalları proje türünüze ya da sektörünüze göre açılır.</span> <button type="button" class="btn" data-v26="view" onclick='goToField("project_brief","project_type")'>Proje Türü</button> <button type="button" class="btn" data-v26="view" onclick='goToField("project_brief","sector")'>Sektör</button></div>`;
{const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{if(active==="si_sellers"&&!activeFieldId&&FI[CLS_G[0]]&&!shown(FI[CLS_G[0]])&&typeof fieldBox!=="undefined"&&fieldBox&&!fieldBox.querySelector(".mpClsInfo")){
 let L=fieldBox.querySelector(".v26Lock,.lockNote");if(L)L.insertAdjacentHTML("afterend",CLS_INFO());else fieldBox.insertAdjacentHTML("afterbegin",CLS_INFO())}}catch(e){console.error("Portal bilgi satırı",e)}return r}}
/* Platform kapı soruları — kayıtların taşınması (2026-12-16, Faz 1; bir kez, state.platGateMig). Kapısı boş türde liste ya da
   Ortak Bilgiler adresi doluysa kapı "yes" yapılır; dolu adres kutusunun platformu iki listede de yoksa aktif listeye eklenir.
   oc_freelance'ta amaç bilinmez: yalnız hizmet satışı (si_fl_sell) "yes" yapılır ve serbest çalışan bulma sorusunda not çıkar.
   Hiçbir değer silinmez; boş projeye dokunulmaz (işaret yalnız veri varken konur). Taşıma kullanıcı seçimi sayılmaz: sorumlu ajan
   projeye eklenmez (faAuto yok), prompt yalnız kapı ve liste kurallarıyla değişir. */
const GMIG=[{g:"si_mp_use",L:["si_mp_active","si_mp_planned"],oc:"oc_marketplaces",box:BOX},{g:"si_cls_use",L:["si_cls_active","si_cls_planned"],oc:"oc_classifieds"},
 {g:"si_fl_sell",L:["si_fl_active","si_fl_planned"],oc:"oc_freelance",fl:1},{g:"si_fl_hire",L:["si_flh_active","si_flh_planned"]},
 {g:"si_edu_use",L:["si_edu_active","si_edu_planned"],oc:"oc_eduplatforms"},{g:"si_tut_use",L:["si_tut_active","si_tut_planned"],oc:"oc_tutoring"},
 {g:"si_job_use",L:["si_job_active","si_job_planned"],oc:"oc_jobboards"}];
function gateMig(){if(state.platGateMig||!FI.si_mp_use)return 0;let any=0,fl=0,ch=[],acc=x=>{let v=state[x];return v&&typeof v==="object"?v:typeof v==="string"&&v.trim()?{diger:v}:{}};
 GMIG.forEach(m=>{if(!FI[m.g])return;let o=m.oc?acc(m.oc):{},bx=Object.keys(o).filter(k=>k!=="diger"&&String(o[k]||"").trim()),
  other=String(o.diger||"").trim(),lst=m.L.some(id=>arr(id).length);if(!bx.length&&!other&&!lst)return;any=1;
  if(state[m.g]===undefined){state[m.g]="yes";ch.push(m.g);if(m.fl&&(bx.length||other))fl=1}
  bx.forEach(k=>{let v=(m.box&&m.box[k])||k;if(!m.L.some(id=>arr(id).includes(v))&&((FI[m.L[0]]||{}).options||[]).some(op=>op.value===v)){add(m.L[0],v);if(!ch.includes(m.L[0]))ch.push(m.L[0])}})});
 if(!any)return 0;let d=new Date().toISOString().slice(0,10);state.platGateMig=fl?{d,fl:1}:d;return ch}
if(typeof ocSync==="function"){const _os2=ocSync;ocSync=function(){let r=_os2.apply(this,arguments);try{gateMig()}catch(e){console.error("Platform kapı taşıması",e)}return r}}
const flNote=()=>{let m=state.platGateMig;return !!(m&&typeof m==="object"&&m.fl&&state.si_fl_hire===undefined)};
if(typeof hiddenNote==="function"){const _hn2=hiddenNote;hiddenNote=function(f){let h=_hn2.apply(this,arguments);try{if(f&&(f.id==="si_fl_hire"||f.id==="si_fl_sell")&&flNote())
 h=`<div class="recNote mpFlNote" role="note"><span>Ortak Bilgiler'deki freelancer profilleriniz hizmet satışı amacıyla taşındı (Freelancer Platformlarım). Freelancer platformlarından serbest çalışan da buluyorsanız İşe Alım Platformlarım'daki “Freelancer Platformlarından Serbest Çalışan Bulma” sorusunda Evet seçin.</span>${f.id==="si_fl_sell"?` <button type="button" class="btn" data-v26="view" onclick='goToField("si_hiring","si_fl_hire")'>Soruya git</button>`:""}</div>`+h}catch(e){}return h}}
window.MP={boxOk,mig,clsMig,clsSel,card,clsRule,gateMig,tgt};
})();
