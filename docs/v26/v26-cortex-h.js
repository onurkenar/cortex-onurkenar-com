/* Cortex Geliştirme Talimatı 7. bölüm (2026-12-02, kullanıcının "cortex-gelistirme-talimati" dokümanı, "geliştirmeleri yap"):
   H2 türetilmiş alanlara not kutusu + sorumlu ajan + kural kutusu; H5 "Onay bekleyenler" üst şerit listesi (notlarda [[?]] işareti
   v26-notes.js'te); H6 çelişki kuralları K49–K56 (GR_EXTRA + K49 bilgi kutusu); H7 seçenek açıklamasının projeye göre geçersiz kılınması
   (state.optExplain[alan][seçenek]); H8 tek numara kaynağı — window.fieldNum(id) / secNum(id), window.NAV_NUM okununca menü numaraları
   güncel görünürlükle yeniden hesaplanır (görünür kararlar değiştiyse sol menü yeniden çizilir). Test kancası window.CH. */
(function(){
const E2=x=>typeof E==="function"?E(x):String(x==null?"":x);
const q=v=>E2(JSON.stringify(v));
const live=id=>{let f=FI[id];try{return !!f&&shown(f)&&isset(f)}catch(e){return false}};
const sv=id=>{let f=FI[id];try{return f&&shown(f)?state[id]:undefined}catch(e){return undefined}};
const nt=id=>{let n=typeof fnGet==="function"?fnGet(id):"";n=typeof fnPlain==="function"?fnPlain(n):n;let v=state[id];return (typeof v==="string"?v+"\n":"")+n};

/* ---------- H8: tek numara kaynağı ---------- */
const RAW=window.NAV_NUM||{sec:{},fld:{}};let VER=0,SEEN=-1,SIG="",BUSY=0;
function visSig(){try{return DATA.fields.filter(f=>{try{return navF(f)&&shown(f)}catch(e){return false}}).map(f=>f.id).join(",")}catch(e){return ""}}
function fresh(){if(BUSY||SEEN===VER)return;SEEN=VER;let s=visSig();if(s!==SIG&&typeof renderSideNav==="function"){BUSY=1;try{renderSideNav()}catch(e){}finally{BUSY=0}}}
if(typeof renderSideNav==="function"){const _rsn=renderSideNav;renderSideNav=function(){let r=_rsn.apply(this,arguments);if(!BUSY)SIG=visSig();else SIG=visSig();return r}}
if(typeof renderProgress==="function"){const _rp=renderProgress;renderProgress=function(){VER++;return _rp.apply(this,arguments)}}
window.NAV_NUM={get sec(){fresh();return RAW.sec},get fld(){fresh();return RAW.fld}};
window.fieldNum=id=>{fresh();return RAW.fld[id]||""};
window.secNum=id=>{fresh();return RAW.sec[id]||""};
setTimeout(()=>{SIG=visSig()},0);

/* ---------- H2: türetilmiş alanlar ---------- */
if(typeof one==="function"){const _one=one;one=function(f){let h=_one.apply(this,arguments);try{if(f&&f.derive&&/class="field ocDerivedF"/.test(h)&&!/class="fnBox/.test(h)){let r=rule(f);
 let add=(typeof fnBox==="function"?fnBox(f):"")+(typeof faRow==="function"?faRow(f):"")+(r?`<div class="rule"><b>BU SEÇİMDEN OLUŞAN KURAL</b>${typeof ruleAgText==="function"?ruleAgText(f,r):E2(r)}</div>`:"");h=h.replace(/<\/div>\s*$/,add+"</div>")}}catch(e){}return h}}

/* ---------- H7: seçenek açıklaması projeye göre ---------- */
const OX=()=>{let o=state.optExplain;return o&&typeof o==="object"&&!Array.isArray(o)?o:{}};
if(typeof opts==="function"){const _opts=opts;opts=function(f){let L=_opts.apply(this,arguments);let O=f&&OX()[f.id];if(!O||!Array.isArray(L))return L;return L.map(o=>O[o.value]?Object.assign({},o,{explanation:O[o.value],oxCustom:true}):o)}}
function oxOrig(f,v){let o=(f.options||[]).find(o=>o.value===v)||{},D=DATA.descs||{};return o.explanation||D[o.label]||D[o.value]||""}
function oxBox(f){if(!f||(f.type!=="select"&&f.type!=="multiselect"))return "";let v=state[f.id],sel=(Array.isArray(v)?v:(v==null||v===""?[]:[v])).filter(x=>(f.options||[]).some(o=>o.value===x));if(!sel.length)return "";
 let O=OX()[f.id]||{},n=sel.filter(x=>O[x]).length;
 return `<details class="oxBox"${n?" open":""}><summary data-v26="ox">Seçenek açıklamasını bu projeye göre düzenle${n?` <span class="oxN">${n} düzenlendi</span>`:""}</summary><div class="oxIn">${sel.map(x=>{let o=(f.options||[]).find(o=>o.value===x);return `<label class="oxRow"><span><b>${E2(String(o.label).replace(/\s*\(önerilen\)/g,""))}</b>${O[x]?` <button type="button" class="linkBtn" data-v26="ox" onclick="oxReset(${q(f.id)},${q(x)})">Varsayılana dön</button>`:""}</span><textarea class="control" rows="2" data-v26="ox" placeholder="${E2(oxOrig(f,x))}" oninput="oxSet(${q(f.id)},${q(x)},this.value)">${E2(O[x]||"")}</textarea></label>`}).join("")}<small>Yalnız bu projede geçerli; genel şablon değişmez. Boş bırakılırsa varsayılan açıklama kullanılır.</small></div></details>`}
let OXT=0;
window.oxSet=function(fid,v,t){if(!requireProject())return;let O=Object.assign({},OX()),m=Object.assign({},O[fid]||{});if(String(t).trim())m[v]=String(t);else delete m[v];if(Object.keys(m).length)O[fid]=m;else delete O[fid];if(Object.keys(O).length)state.optExplain=O;else delete state.optExplain;
 clearTimeout(OXT);OXT=setTimeout(()=>{save();renderRules()},400)};
window.oxReset=function(fid,v){window.oxSet(fid,v,"");clearTimeout(OXT);save();renderRules();refreshField(fid)};

/* ---------- H6: çelişki kuralları K49–K56 ---------- */
const TWO=["approval_matrix","break_glass","kms_provider","backup_access"];
const RX_ROLE={end_user:/son kullanıcı|kiracı|alıcı|ziyaretçi/i,provider:/ilan veren|hizmet veren|lister|satıcı/i,org_admin:/sahip|yönetici|kurum/i,staff:/personel|staff|çalışan/i};
function lvl(t){if(/hassas|step.?up|kritik işlem|adım adım/i.test(t))return "StepUp";if(/isteğe bağlı|opsiyonel|optional/i.test(t))return "Optional";if(/zorunlu|required|her giriş/i.test(t))return "Required";if(/\bkapalı\b|\boff\b|kullanılmaz/i.test(t))return "Off";return ""}
function k56(){let v=sv("member_2fa");if(!v||typeof v!=="object")return [];let f=FI.member_2fa,out=[],n=typeof fnPlain==="function"?fnPlain(typeof fnGet==="function"?fnGet("member_2fa"):""):"";
 n.split(/[.;\n]+/).forEach(s=>{let L=lvl(s);if(!L)return;Object.entries(RX_ROLE).forEach(([r,rx])=>{if(!rx.test(s)||!v[r]||v[r]===L)return;let row=(f.rows||[]).find(x=>x.id===r),lb=o=>((f.options||[]).find(x=>x.value===o)||{}).label||o;
  out.push({id:"member_2fa",k:"Çelişki",t:"Matris ile not uyuşmuyor",m:"Notta "+(row?row.label:r)+" için “"+lb(L)+"” yazıyor, matriste “"+lb(v[r])+"” seçili (K56)."})})});
 return out.filter((x,i,a)=>a.findIndex(y=>y.m===x.m)===i)}
function hExtra(){let C=[];
 if(sv("gr_team_phase")==="solo"&&!((sv("gr_solo_fallback")||[]).length)&&TWO.some(live)&&!/istisna/i.test(nt("gr_team_phase")))
  C.push({id:"gr_team_phase",k:"Çelişki",t:"Tek kişilik dönem istisnası yok",m:"İki kişi onayı gerektiren kararlar var ("+TWO.filter(live).map(id=>FI[id].label).join(", ")+") ama ne yerine geçen kontrol seçili ne de notta istisna kuralı var (K49)."});
 if(sv("pagination_mode")==="load_more_with_links")["robots_policy","robots_meta_rules","noindex_page_types"].forEach(rid=>{let r=nt(rid);if(/sayfa=/i.test(r)&&/noindex/i.test(r))C.push({id:rid,id2:"pagination_mode",k:"Çelişki",t:"Sayfalama ile robots çelişiyor",m:"“Daha fazla göster + bağlantı” seçili: ?sayfa= sayfaları dizine açık ve kendine kanonik olmalı, ama robots kuralında / notunda ?sayfa= noindex listesinde (K50)."})})
 if(sv("facet_param_policy")==="robots_block"){let r=nt("robots_policy");if(/Disallow:\s*\/\*\?/i.test(r)&&/(sıralama|siralama|görünüm|gorunum)/i.test(r)&&/(kanonik|canonical)/i.test(r))C.push({id:"robots_policy",id2:"facet_param_policy",k:"Uyarı",t:"Genel Disallow parametre kuralı",m:"Robots notunda genel “Disallow: /*?” var ama sıralama / görünüm parametreleri kanonikle yönetiliyor; parametre bazlı satırlar beklenir (K51)."})}
 if(sv("listing_removal_policy")==="immediate_remove")["golive_gate","sitemap_policy"].forEach(id=>{if(/kiralanan ilan/i.test(nt(id)))C.push({id,id2:"listing_removal_policy",k:"Çelişki",t:"Kaldırılan ilan politikasıyla çelişiyor",m:"İlan hemen kaldırılıyor ama "+FI[id].label+" notunda “kiralanan ilan” ifadesi geçiyor (K52)."})});
 let bv=sv("brand_values_source");if(bv&&bv!=="code_tokens")["brand_type_rules","frontend"].forEach(id=>{if(/next\/font/i.test(nt(id)))C.push({id,id2:"brand_values_source",k:"Çelişki",t:"Fontlar panelden yönetiliyor",m:"Marka değerleri panelden yönetiliyor ama "+(FI[id]?FI[id].label:id)+" notunda next/font geçiyor; fontlar panelden yüklenir (K53)."})});
 if(sv("design_tools_license")==="free"){let ide=(sv("design_tools")||[]).includes("studio_ide"),pro=Object.keys(state.fieldNotes||{}).filter(id=>/pro blok|\/ftc/i.test(nt(id)));if(ide||pro.length)C.push({id:"design_tools_license",k:"Uyarı",t:"Pro lisans gerekiyor",m:(ide?"shadcn/studio IDE eklentisi Pro lisans gerektirir":"")+(ide&&pro.length?"; ":"")+(pro.length?"notlarda Pro blok / /ftc geçiyor ("+pro.map(id=>FI[id]?FI[id].label:id).join(", ")+")":"")+" — lisans “Ücretsiz” (K54)."})}
 if((sv("eids_scope")||[]).length){let lp=FI.landing_pages,rows=Array.isArray(sv("landing_pages"))?state.landing_pages:[],svc=rows.some(r=>/(hazır ofis|hazir ofis|coworking|sanal ofis)/i.test(Object.values(r||{}).join(" ")));let n=nt("eids_scope");
  if(svc&&/(hazır ofis|hazir ofis|coworking|sanal ofis)/i.test(n)&&!/(tabi değil|tabi olmayan|hariç|kapsam dışı|uygulanmaz)/i.test(n))C.push({id:"eids_scope",id2:"landing_pages",k:"Çelişki",t:"Hizmet ilanları EİDS'e tabi gösterilmiş",m:"Tanıtım sayfalarında hazır ofis / coworking / sanal ofis var; bunlar hizmet ilanıdır ama EİDS Kapsamı notunda EİDS'e tabi gösteriliyor (K55)."})}
 return C.concat(k56())}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(hExtra);
/* K49 bilgi kutusu: tek kişilik dönemde iki kişi onaylı kararlar */
function k49Info(f){if(!f||!TWO.includes(f.id)||sv("gr_team_phase")!=="solo"||!live(f.id))return "";let fb=(sv("gr_solo_fallback")||[]).map(v=>((FI.gr_solo_fallback.options||[]).find(o=>o.value===v)||{}).label||v);
 return `<div class="chInfo" role="note">👥 Tek kişilik dönem: bu karardaki iki kişi onayı yerine ${fb.length?"otomatik istisna uygulanıyor — "+E2(fb.join(", ").replace(/\s*\(önerilen\)/g,"")):"istisna tanımlı değil (Proje Geneli Kurallar › Tek Kişilik Dönemde Yerine Geçen Kontroller)"}.</div>`}

/* ---------- alan süsleri (H7 kutusu, K49 bilgisi) ---------- */
function deco(root){(root||document).querySelectorAll(".field[data-field-id]").forEach(el=>{let f=FI[el.dataset.fieldId];if(!f)return;
 el.querySelectorAll(":scope>.oxBox,:scope>.chInfo").forEach(x=>x.remove());let o=el.querySelector(":scope>.options");let h=oxBox(f);if(h&&o)o.insertAdjacentHTML("afterend",h);
 let i=k49Info(f);if(i){let ex=el.querySelector(":scope>.explain");(ex||el.firstElementChild).insertAdjacentHTML("afterend",i)}})}
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{deco()}catch(e){}return r};
const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{let el=document.querySelector('.field[data-field-id="'+id+'"]');if(el)deco(el.parentElement)}catch(e){}return r};

/* ---------- H5: onay bekleyenler ---------- */
function pdList(){let N=state.fieldNotes||{},out=[];Object.keys(N).forEach(id=>{let f=FI[id];if(!f||typeof fnList!=="function")return;fnList(id).forEach((t,i)=>{if(fnIsPend(t))out.push({id,i,t})})});return out}
const path=f=>{let s=SI[f.section],n=window.fieldNum(f.id);return (n?n+" ":"")+(s?s.name+" › ":"")+f.label};
function pdApprove(id,idx){if(!requireProject())return;let L=fnList(id);if(idx==null)L=L.map(t=>t.replace(FN_PEND_RE,""));else if(L[idx])L[idx]=L[idx].replace(FN_PEND_RE,"");fnSet(id,L.join(FN_SEP));refreshField(id)}
const FN_PEND_RE=/^\s*\[\[\?\]\]\s*/;
window.pdOk=function(id,i){pdApprove(id,i);pdSync();pdMenu()};
window.pdOkAll=function(){if(!requireProject())return;let ids=[...new Set(pdList().map(x=>x.id))];ids.forEach(id=>pdApprove(id,null));pdSync();pdMenu()};
function btn(){let bt=document.getElementById("pdBtn"),acts=document.querySelector("header .actions");if(!acts)return null;
 if(!bt){acts.insertAdjacentHTML("afterbegin",`<button class="btn pdBtn" id="pdBtn" type="button" hidden aria-haspopup="dialog" aria-expanded="false" aria-controls="pdMenu" onclick="pdToggle()"></button>`);bt=document.getElementById("pdBtn")}
 let nx=document.getElementById("mrBtn")||document.getElementById("naBtn")||document.getElementById("grCfBtn");if(nx&&nx.parentNode===acts&&bt.nextElementSibling!==nx)acts.insertBefore(bt,nx);return bt}
function menuHtml(){let L=pdList(),H=remList();return `<div class="grCfHead"><b>${L.length?"Onay bekleyen notlar ("+L.length+")":"Hatırlatmalar ("+H.length+")"}</b><button type="button" class="grCfX" aria-label="Kapat" onclick="pdClose()">✕</button></div>
${L.length?`<p class="naIntro">Bu notlar “taslak — onaylanmadı” etiketiyle kurallara, Claude promptuna ve talimat dosyasına girer. Onaylayınca etiket kalkar.${L.length>1?` <button type="button" class="linkBtn" onclick="pdOkAll()">Hepsini onayla</button>`:""}</p>`:`<p class="naIntro">Kapatılana kadar her açılışta görünür; kapatılan hatırlatma Çelişkiler › Kabul edilmiş riskler altında geri alınabilir.</p>`}<ol class="grCfList">${L.map(x=>{let f=FI[x.id],ex=(typeof fnPlain==="function"?fnPlain(x.t.replace(FN_PEND_RE,"")):x.t).replace(/\s+/g," ").slice(0,160);
 return `<li><span class="grCfK pdK">Onay bekliyor</span><b>${E2(path(f))}</b><p>${E2(ex)}${ex.length>=160?"…":""}</p><button type="button" class="linkBtn" onclick="pdOk(${q(x.id)},${x.i})">Onayla</button> <button type="button" class="linkBtn" onclick="pdClose();goToField(${q(f.section)},${q(f.id)})">Karara git →</button></li>`}).join("")}</ol>${remHtml(H,L.length)}`}
/* hatırlatmalar (2026-12-02, H10 K59): çelişki listesindeki k === "Hatırlatma" kayıtları; "Kapat" G10 kabul kaydını (state.ackWarn) kullanır */
function remList(){try{return typeof grAllConflicts==="function"?grAllConflicts().filter(c=>c.k==="Hatırlatma"):[]}catch(e){return[]}}
function remHtml(H,np){if(!H.length)return "";return `${np?`<div class="grAckHead"><b>Hatırlatmalar (${H.length})</b></div>`:""}<ol class="grCfList">${H.map(c=>{let f=FI[c.id],g=c.flag&&c.flag!==c.id&&FI[c.flag];
 return `<li><span class="grCfK pdK">Hatırlatma</span><b>${E2(f?path(f):c.id)}</b><p>${E2(c.m)}</p><button type="button" class="linkBtn" onclick="pdClose();goToField(${q(f.section)},${q(f.id)})">Karara git →</button>${g?` <button type="button" class="linkBtn" onclick="pdClose();goToField(${q(g.section)},${q(g.id)})">Diğer karara git →</button>`:""} <button type="button" class="linkBtn" data-ack="${E2(grAckKey(c))}" data-id="${E2(c.id)}" data-m="${E2(c.m)}" onclick="grAck(this);pdSync()">Kapat</button></li>`}).join("")}</ol>`}
function pdMenu(){let m=document.getElementById("pdMenu");if(m&&!m.hidden){if(pdList().length+remList().length)m.innerHTML=menuHtml();else pdClose()}}
let T=0;function pdSync(){T=0;let bt=btn();if(!bt)return;let rd=typeof projectReady==="function"&&!projectReady(),np=rd?0:pdList().length,nr=rd?0:remList().length,n=np+nr;bt.hidden=!n;bt.innerHTML=`⏳ <span class="pdTxt">Onay bekleyenler</span> <span class="pdN">${n}</span>`;bt.title=np+" not onay bekliyor"+(nr?", "+nr+" hatırlatma":"");pdMenu()}
window.pdSync=pdSync;
window.pdToggle=function(){let m=document.getElementById("pdMenu");if(m&&!m.hidden)return pdClose();if(!m){document.body.insertAdjacentHTML("beforeend",`<div id="pdMenu" class="grCfMenu pdMenu" role="dialog" aria-label="Onay bekleyen notlar" hidden></div>`);m=document.getElementById("pdMenu")}
 m.innerHTML=menuHtml();m.hidden=false;let bt=document.getElementById("pdBtn"),r=bt.getBoundingClientRect();m.style.top=(r.bottom+8)+"px";m.style.right=Math.max(8,innerWidth-r.right)+"px";bt.setAttribute("aria-expanded","true");m.querySelector("button")?.focus()};
window.pdClose=function(){let m=document.getElementById("pdMenu");if(m)m.hidden=true;let bt=document.getElementById("pdBtn");if(bt)bt.setAttribute("aria-expanded","false")};
document.addEventListener("keydown",e=>{if(e.key==="Escape"){let m=document.getElementById("pdMenu");if(m&&!m.hidden){pdClose();document.getElementById("pdBtn")?.focus()}}});
document.addEventListener("click",e=>{let m=document.getElementById("pdMenu");if(m&&!m.hidden&&!m.contains(e.target)&&!e.target.closest("#pdBtn"))pdClose()});
const later=()=>{if(!T)T=requestAnimationFrame(pdSync)};
["renderProgress","renderRules"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",later);else later();
window.CH={hExtra,k56,pdList,oxBox,visSig};
})();
