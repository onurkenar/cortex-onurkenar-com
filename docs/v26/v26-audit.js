/* SEO Denetimi geliştirmesi (2026-12-03, kullanıcı isteği: "4. SEO Denetimi maddesini geliştir" → dört geliştirmenin hepsi).
   Kaynak docs/v26/v26-audit.{js,css} → python3 -I docs/v26/denetim_arayuz_ekle.py <html>. Veri (yeni kontroller, Denetimin Amacı,
   öneri kaynakları, Denetim Bulguları bölümü) docs/seo-denetimi/seo-denetimi.json → denetim_guncelle.py.
   1) Öneriler: Denetlenecek Site "Başka bir site" iken kontrol listelerine yalnız SEO Denetimi kararlarından öneri gelir
      (proje kararları başka siteyi anlatmaz) — recNote sarmalanır.
   2) Denetimin Amacı: "Yayın öncesi" iken denetlenen adres Ortak Bilgiler › Test Adresi (auSite / auUrlTxt sarmalanır);
      ek alan adı ve test adresi kontrolleri seçiliyse Ortak Bilgiler'deki değerler prompta yazılır; amaçla ilgili eksikler (auIssues).
   3) Proje karşılaştırması: AU_CMP'ye Alan Adı & DNS, Medya, Google › Search Console, Yapay Zekâ tarayıcıları ve platformları,
      İlan Portalı; Ortak Bilgiler › Ek Alan Adları; her kuralın başında menüdeki karar numarası (window.fieldNum).
   4) Bulgu takibi: Claude'un bulgu dosyası (JSON) içe aktarılır → state.au_findings (SEO Denetimi JSON parçası);
      bulgu başına durum ve not, seçili / açık bulgular için düzeltme promptu (window.auFixPrompt; Adım Adım Kılavuz da kullanır),
      yeniden denetimde önceki bulgular prompta yazılır, aynı kimlikle "resolved" gelen bulgu Doğrulandı olur.
   5) Bulgu takibi geliştirmesi (2026-12-10, kullanıcı isteği: "4. SEO Denetimini nasıl geliştirebiliriz?" → dokuz önerinin hepsi):
      sorumlu (bölümün kontrol listesi ajanı) + hedef tarih (P0 7, P1 14, P2 30, P3 60 gün) → Yapılacaklar görevi ve .ics
      (window.TODO_EXT, v26-todo.js); bulgu → proje kararı ("decisions", menü numarası kimliğe çevrilir; kart ve düzeltme promptu);
      etki × çaba matrisi ve hızlı kazanımlar; denetimden denetime ilerleme (runs: açık sayıları, puan, bölüm puanları) ve
      başlangıç ölçümleri ("metrics" ya da elle); hızlı yeniden denetim promptu; SEO aracı site denetimi CSV'si (Ahrefs, Semrush,
      Screaming Frog …); Sayfa Kapsamı "şablon örnekleri" iken Proje › Sayfa Türleri prompta; tek sayfalık rapor (HTML, yazdırılabilir).
   Bulgu yokken ve yeni kararlar verilmemişken denetim promptu yalnız karşılaştırma bölümündeki numaralar ve yeni bölümler kadar değişir. */
(function(){
"use strict";
if(typeof auPrompt!=="function"||typeof auIssues!=="function"||typeof auExportBox!=="function")return;
const has=id=>typeof auOn==="function"&&auOn(id),
 val=id=>String(state[id]==null?"":state[id]).trim(),
 sel=(id,v)=>has(id)&&Array.isArray(state[id])&&state[id].includes(v),
 purpose=()=>has("au_purpose")?state.au_purpose:"general",
 own=()=>state.au_site!=="other",
 today=()=>{if(window.TODO_TODAY)return window.TODO_TODAY;let d=new Date();return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")},
 vis=id=>{let f=FI[id];return !!f&&shown(f)&&!!isset(f)};

/* 1 — başka sitede proje kararlarından öneri yok */
if(typeof recNote==="function"){const _rn=recNote;window.recNote=function(f){if(f&&/^au_/.test(f.id)&&!own()&&f.recommend){let r=f.recommend;f.recommend=[].concat(r).filter(m=>/^au_/.test(m.field));try{return _rn.apply(this,arguments)}finally{f.recommend=r}}return _rn.apply(this,arguments)}}

/* 2 — yayın öncesi denetimde test adresi */
const stagingOn=()=>purpose()==="prelaunch"&&own()&&vis("staging_url");
const _site=auSite;window.auSite=function(){return stagingOn()?val("staging_url"):_site.apply(this,arguments)};
if(typeof auUrlTxt==="function"){const _ut=auUrlTxt;window.auUrlTxt=function(){if(!stagingOn())return _ut.apply(this,arguments);let live=vis("domain_name")?val("domain_name"):"";return `Denetlenecek site: ${val("staging_url")} (Ortak Bilgiler › Test Adresi — yayın öncesi sürüm).${live?` Yayına alınacağı adres: ${live} (Ortak Bilgiler › Canlı Site Adresi); bu adreste eski bir site yayındaysa karşılaştırma için kullan.`:""}`}}

/* 3 — karşılaştırma kapsamı ve karar numaraları */
["domain","media","gg_gsc","yz_crawlers","yz_platforms","biz_listings"].forEach(x=>{if(SI[x]&&!AU_CMP.includes(x))AU_CMP.push(x)});
const num=id=>{try{let n=typeof window.fieldNum==="function"?window.fieldNum(id):"";return n?"["+n+"] ":""}catch(e){return""}};
window.auCmp=function(){let g=S.filter(s=>AU_CMP.includes(s.id)).map(s=>({s,rs:F.filter(f=>f.section===s.id&&isset(f)&&shown(f)).map(f=>{let r=rule(f);return r?num(f.id)+r:""}).filter(Boolean)})).filter(x=>x.rs.length);
 let od=FI.oc_domains;if(od&&shown(od)&&isset(od)){let r=rule(od);if(r)g.push({s:{code:SI[od.section].code,name:"Ek Alan Adları (Ortak Bilgiler)"},rs:[num(od.id)+r]})}return g};

/* 4 — bulgular */
const FSID="au_findings";
const ST={open:"Açık",fixed:"Düzeltildi",verified:"Doğrulandı",accepted:"Kabul edildi"},PR=["P0","P1","P2","P3"],
 LIM={items:1000,str:4000,urls:50,file:5*1024*1024,csv:30*1024*1024},
 cut=(x,n)=>String(x==null?"":x).replace(/\u0000/g,"").trim().slice(0,n||LIM.str),
 pri=p=>{let i=PR.indexOf(p);return i<0?9:i},
 PDAY={P0:7,P1:14,P2:30,P3:60},LV=["Düşük","Orta","Yüksek"],
 nrm=v=>typeof norm==="function"?norm(v==null?"":v):String(v||"").toLowerCase(),
 lvl=v=>{let n=nrm(v);return /yuksek|high|critical|kritik/.test(n)?2:/orta|medium|moderate/.test(n)?1:/dusuk|low|minor/.test(n)?0:-1},
 QW=x=>{let i=lvl(x.imp),e=lvl(x.eff);return i>=0&&e>=0&&((i===2&&e<=1)||(i===1&&e===0))},
 qws=x=>{let i=lvl(x.imp),e=lvl(x.eff);return i<0||e<0?-9:i-e},
 isD=s=>/^\d{4}-\d{2}-\d{2}$/.test(String(s||"")),
 addD=(ds,n)=>{let [y,m,d]=String(ds).split("-").map(Number);if(!y)return "";let x=new Date(y,m-1,d+n);return x.getFullYear()+"-"+String(x.getMonth()+1).padStart(2,"0")+"-"+String(x.getDate()).padStart(2,"0")},
 numv=v=>{if(v==null||v==="")return null;if(typeof v==="number")return isFinite(v)?v:null;let s=String(v).trim().replace(/\s/g,"").replace(/%$/,"");if(/^-?\d{1,3}(\.\d{3})+(,\d+)?$/.test(s))s=s.replace(/\./g,"").replace(",",".");else s=s.replace(",",".");let n=parseFloat(s);return isFinite(n)?n:null},
 nn=v=>{let n=Number(v);return isFinite(n)?n:0},nd=v=>v==null||v===""?"—":String(nn(v)),
 fnum=(v,d)=>v==null?"—":Number(v).toLocaleString("tr-TR",{maximumFractionDigits:d==null?2:d});
/* ölçümler: anahtar, ad, birim, yön (1 artış iyi, -1 azalış iyi), JSON adları, ondalık */
const MET=[["clicks","Search Console tıklama","",1,["gsc_clicks","clicks"],0],["impr","Search Console gösterim","",1,["gsc_impressions","impressions"],0],["ctr","Tıklama oranı","%",1,["gsc_ctr_percent","ctr"],2],["pos","Ortalama konum","",-1,["gsc_avg_position","position"],1],["indexed","Dizindeki sayfa","",1,["indexed_pages","indexed"],0],["lcp","LCP (p75)","ms",-1,["lcp_p75_ms","lcp"],0],["inp","INP (p75)","ms",-1,["inp_p75_ms","inp"],0],["cls","CLS (p75)","",-1,["cls_p75","cls"],3]];
/* CSV içe aktarılabilen araçlar: ad, kimlik öneki */
const TOOLS={ahrefs:["Ahrefs","AH"],semrush:["Semrush","SR"],screamingfrog:["Screaming Frog","SF"],seranking:["SE Ranking","SE"],sitebulb:["Sitebulb","SB"],other:["Diğer araç","AR"]};
const DEVS=["poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/uygulama-gelistirme-uzmani","poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi"];
let SEL=new Set(),OPENR=new Set(),FL={st:"active",p:"",ie:"",order:"p"},MSG="",TAB="list",FOCUS="",CSVTOOL="",CSVFULL=false;
function data(){let x=state.au_findings;return x&&typeof x==="object"&&x.items&&typeof x.items==="object"?x:null}
function runs(){let D=data();return D&&Array.isArray(D.runs)?D.runs.filter(r=>r&&typeof r==="object"):[]}
function list(){let D=data();if(!D)return [];return Object.keys(D.items).filter(id=>/^[A-Za-z0-9._-]{1,48}$/.test(id)&&D.items[id]&&typeof D.items[id]==="object").map(id=>{let o=Object.assign({},D.items[id],{id});if(!PR.includes(o.p))o.p="P2";if(!ST[o.st])o.st="open";if(!Array.isArray(o.urls))o.urls=[];if(!Array.isArray(o.dec))o.dec=[];o.dec=o.dec.filter(k=>/^[a-z0-9_]+$/.test(k)&&FI[k]);return o}).sort((a,b)=>pri(a.p)-pri(b.p)||a.id.localeCompare(b.id,"tr",{numeric:true}))}
const openCnt=D=>{let c={P0:0,P1:0,P2:0,P3:0};Object.values(D.items).forEach(o=>{if(o&&o.st==="open"&&c[o.p]!=null)c[o.p]++});return c};
function nextId(){let max=list().reduce((m,x)=>{let r=String(x.id).match(/^SEO-(\d+)$/);return r?Math.max(m,+r[1]):m},0);return "SEO-"+String(max+1).padStart(3,"0")}

/* sorumlu ve hedef tarih: varsayılan sorumlu bulgunun denetim bölümündeki kontrol listesinin ajanı, hedef tarih önceliğe göre */
const AUS=()=>S.filter(s=>typeof AREA==="function"&&AREA(s)==="audit"&&!["au_scope","au_report",FSID].includes(s.id));
function secId(x){let v=String(x.sec||"").trim();if(/^au_[a-z_]+$/.test(v)&&SI[v])return v;let n=nrm(v);if(!n)return "";let A=AUS();let s=A.find(s=>nrm(s.name)===n)||A.find(s=>{let m=nrm(s.name);return n.includes(m)||m.includes(n)});return s?s.id:""}
const agOk=id=>{try{return !!agGet(id)}catch(e){return false}},agName=id=>{try{let a=agGet(id);return a?a.name:""}catch(e){return ""}};
function defOwn(x){let sid=secId(x)||"au_report",f=F.find(f=>f.section===sid&&f.type==="multiselect")||F.find(f=>f.section===sid),L=[];try{L=f?faGet(f):[]}catch(e){}return L[0]||""}
const ownerOf=x=>x.own===undefined?defOwn(x):x.own;
function owners(){let s=new Set();F.forEach(f=>{if(/^au_/.test(f.id))try{faGet(f).forEach(id=>s.add(id))}catch(e){}});DEVS.forEach(id=>{if(agOk(id))s.add(id)});return [...s].filter(agOk)}
const dueOf=x=>isD(x.due)?x.due:addD(isD(x.first)?x.first:today(),PDAY[x.p]||30);
const late=x=>x.st==="open"&&dueOf(x)<today();

/* ilgili proje kararları: Claude menü numarasını (ör. 2.5.1.4) ya da karar kimliğini yazar; içe aktarırken kimliğe çevrilir */
function decIds(a){if(!Array.isArray(a))a=a?[a]:[];let inv=null,out=[];a.slice(0,10).forEach(v=>{let s=String(v||"").trim(),m=s.match(/\d+(?:\.\d+)+/),id="";
 if(m){if(!inv){inv={};try{let N=window.NAV_NUM&&window.NAV_NUM.fld;if(N)Object.keys(N).forEach(k=>{inv[String(N[k]).replace(/\.$/,"")]=k})}catch(e){}}id=inv[m[0]]||""}
 if(!id){let w=s.replace(/^\[|\]$/g,"").trim();if(/^[a-z0-9_]+$/.test(w)&&FI[w])id=w}
 if(id&&!out.includes(id))out.push(id)});return out}
const decLab=id=>{let f=FI[id],n="";try{n=typeof window.fieldNum==="function"?window.fieldNum(id):""}catch(e){}return (n?n+" ":"")+(f?f.label:id)};

function normP(v){let s=String(v||"").toUpperCase(),m=s.match(/P\s*([0-3])/);if(m)return "P"+m[1];let n=nrm(v);return /kritik|critical/.test(n)?"P0":/yuksek|high/.test(n)?"P1":/dusuk|low/.test(n)?"P3":"P2"}
function normId(v,k){let s=cut(v,40).replace(/[^A-Za-z0-9._-]/g,"");return s||("SEO-"+String(k+1).padStart(3,"0"))}
function metOf(m){if(!m||typeof m!=="object"||Array.isArray(m))return null;let o={};MET.forEach(([k,,,,ks])=>{for(let a of ks){let n=numv(m[a]);if(n!=null){o[k]=n;break}}});let c=Object.keys(o).length;if(m.period)o.per=cut(m.period,80);return c?o:null}
function scoresOf(sc){if(!sc||typeof sc!=="object"||Array.isArray(sc))return null;let o={},c=0;Object.keys(sc).slice(0,20).forEach(k=>{let n=numv(sc[k]);if(n!=null&&n>=0&&n<=100){o[cut(k,80)]=Math.round(n);c++}});return c?o:null}
function parse(txt,name){let j;try{j=JSON.parse(txt)}catch(e){throw new Error("Dosya JSON olarak okunamadı.")}
 if(Array.isArray(j))j={findings:j};if(!j||typeof j!=="object")throw new Error("Dosyada bulgu yok.");
 if(Array.isArray(j.fixed)&&!Array.isArray(j.findings))return {fixed:j.fixed.map(x=>normId(x,0))};
 let A=j.findings||j.bulgular;if(!Array.isArray(A))throw new Error("Dosyada “findings” listesi yok. Denetim promptunun ürettiği bulgu dosyasını seçin.");
 if(A.length>LIM.items)throw new Error("Dosyada "+A.length+" bulgu var; en çok "+LIM.items+" bulgu içe aktarılabilir.");
 let seen=new Set(),items=A.filter(o=>o&&typeof o==="object").map((o,k)=>{let id=normId(o.id||o.kimlik,k);while(seen.has(id))id=id+"-"+(k+1);seen.add(id);
  let st=String(o.status||o.durum||"").toLocaleLowerCase("tr").trim(),keep=/^(fixed|accepted)$|duzeltildi|düzeltildi|kabul/.test(st);
  return {id,t:cut(o.title||o.baslik,300),sec:cut(o.section||o.bolum,120),chk:cut(o.check||o.kontrol,160),p:(o.priority||o.oncelik)?normP(o.priority||o.oncelik):"",imp:cut(o.impact||o.etki,60),eff:cut(o.effort||o.caba,60),ev:cut(o.evidence||o.kanit),urls:(Array.isArray(o.urls||o.adresler)?(o.urls||o.adresler):[]).map(u=>cut(u,500)).filter(Boolean).slice(0,LIM.urls),n:Math.max(0,parseInt(o.count||o.sayi,10)||0),rec:cut(o.recommendation||o.oneri),ver:cut(o.verification||o.dogrulama,1500),basis:cut(o.basis||o.dayanak,600),pt:cut(o.page_type||o.sayfa_turu,120),dec:decIds(o.decisions||o.kararlar),keep,res:!keep&&/resolved|verified|dogrulandi|doğrulandı|cozuldu|çözüldü|duzeldi|düzeldi/.test(st)}});
 let sc=numv(j.score);
 return {items,site:cut(j.site,300),date:isD(j.date)?j.date:dateOf(name),score:sc!=null&&sc>=0&&sc<=100?Math.round(sc):null,scores:scoresOf(j.section_scores||j.scores),m:metOf(j.metrics)}}
function merge(P){let D=data()||{v:1,runs:[],items:{}},d=today(),ad=P.date&&P.date<=d?P.date:d,n={add:0,upd:0,res:0,reo:0,fix:0},keys=["t","sec","chk","p","imp","eff","ev","urls","n","rec","ver","basis","pt","dec"];
 if(P.fixed){P.fixed.forEach(id=>{let o=D.items[id];if(o&&o.st==="open"){o.st="fixed";o.sd=d;n.fix++}})}
 else P.items.forEach(x=>{let o=D.items[x.id];
  if(x.res){if(o){if(o.st!=="accepted"){o.st="verified";o.sd=d}o.last=ad;n.res++}return}
  /* var olan bulguda yalnız dolu gelen alanlar yazılır: yeniden denetimde Claude bir alanı boş bırakırsa eski değer kalır */
  if(o){keys.forEach(k=>{let v=x[k];if(v===""||v===0||(Array.isArray(v)&&!v.length))return;o[k]=v});o.last=ad;if((o.st==="fixed"||o.st==="verified")&&!x.keep){o.st="open";o.sd=d;o.reo=1;n.reo++}else n.upd++}
  else{if(Object.keys(D.items).length>=LIM.items)return;let y={};keys.forEach(k=>y[k]=x[k]);if(!y.p)y.p="P2";if(!y.t)y.t=x.id;D.items[x.id]=Object.assign(y,{st:"open",sd:d,first:ad,last:ad});n.add++}});
 if(!P.fixed){let r={d:P.date||d,site:P.site||"",n:P.items.length,add:n.add,res:n.res};if(P.score!=null)r.score=P.score;if(P.scores)r.sc=P.scores;if(P.m)r.m=P.m;r.op=openCnt(D);D.runs=(D.runs||[]).concat([r]).slice(-30)}
 state.au_findings=D;return n}
function msgOf(n){let a=[];if(n.add)a.push(n.add+" yeni bulgu");if(n.upd)a.push(n.upd+" bulgu güncellendi");if(n.res)a.push(n.res+" bulgu doğrulandı (düzelmiş)");if(n.reo)a.push(n.reo+" bulgu yeniden açıldı");if(n.fix)a.push(n.fix+" bulgu Düzeltildi olarak işaretlendi");return a.length?a.join(", ")+".":"Dosyada eşleşen ya da yeni bulgu yok."}
function persist(){if(typeof save==="function")save();redraw()}
function redraw(){let el=document.getElementById("auFind");if(el)el.outerHTML=box();let lk=document.getElementById("auFindLink");if(lk)lk.outerHTML=linkBox();let ex=document.querySelector("#auExport .mkIssues, #auExport .mkOk");if(ex&&typeof auIssues==="function"){let I=auIssues();ex.outerHTML=I.length?`<ul class="mkIssues">${I.map(x=>`<li>${x}</li>`).join("")}</ul>`:`<p class="mkOk">Eksik bilgi yok.</p>`}
 if(FOCUS){let r=document.getElementById("auf-"+FOCUS);FOCUS="";if(r){r.scrollIntoView({block:"center"});let s=r.querySelector("summary");if(s)s.focus()}}}
function importText(txt,name){if(!requireProject())return;let P;try{P=parse(txt,name)}catch(e){MSG="⚠ "+e.message;redraw();return}let n=merge(P);MSG=msgOf(n);persist()}

/* 7 — SEO aracının site denetimi CSV'si (Ahrefs, Semrush, Screaming Frog …): sorun adına göre gruplanır, her sorun bir bulgu */
function decodeBuf(buf){let b=new Uint8Array(buf);if(b[0]===0xFF&&b[1]===0xFE)return new TextDecoder("utf-16le").decode(b.subarray(2));if(b[0]===0xFE&&b[1]===0xFF)return new TextDecoder("utf-16be").decode(b.subarray(2));
 let s=b[0]===0xEF&&b[1]===0xBB&&b[2]===0xBF?b.subarray(3):b;try{return new TextDecoder("utf-8",{fatal:true}).decode(s)}catch(e){try{return new TextDecoder("windows-1254").decode(s)}catch(e2){return new TextDecoder().decode(s)}}}
function csvRows(t){t=String(t).replace(/^﻿/,"");let first=t.split(/\r?\n/,1)[0]||"",cnt=c=>first.split(c).length-1,dl=["\t",";",","].sort((a,b)=>cnt(b)-cnt(a))[0],R=[],row=[],f="",q=false;
 for(let i=0;i<t.length;i++){let c=t[i];if(q){if(c==='"'){if(t[i+1]==='"'){f+='"';i++}else q=false}else f+=c}
  else if(c==='"'&&f==="")q=true;else if(c===dl){row.push(f);f=""}
  else if(c==="\n"||c==="\r"){if(c==="\r"&&t[i+1]==="\n")i++;row.push(f);f="";if(row.some(x=>x.trim()))R.push(row);row=[];if(R.length>200000)break}else f+=c}
 row.push(f);if(row.some(x=>x.trim()))R.push(row);return R}
const COLS={issue:["issue name","issue","issue title","sorun","sorun adi","problem","check"],prio:["issue priority","priority","importance","severity","oncelik","onem"],type:["issue type","type","sorun turu"],url:["address","url","page url","page","source url","adres","sayfa","sayfa adresi"],count:["urls","pages","count","number of pages","affected pages","pages affected","url count","sayfa sayisi","adet"],desc:["description","issue description","details","aciklama"],fix:["how to fix","how to fix it","recommendation","fix","solution","nasil duzeltilir","oneri","cozum"],cat:["category","issue category","kategori"]};
function colMap(H){let h=H.map(x=>nrm(x)),m={};Object.keys(COLS).forEach(k=>{m[k]=-1;for(let a of COLS[k]){let i=h.indexOf(a);if(i>=0){m[k]=i;break}}});return m}
function toolP(s){let n=nrm(s);return /critical|kritik/.test(n)?"P0":/high|error|hata|yuksek/.test(n)?"P1":/medium|warning|uyari|orta/.test(n)?"P2":/low|notice|opportunit|dusuk|bilgi|info/.test(n)?"P3":"P2"}
function toolGroups(R){if(R.length<2)throw new Error("Dosyada başlık satırından sonra veri yok.");let M=colMap(R[0]);
 if(M.issue<0)throw new Error("Dosyada sorun adı sütunu bulunamadı (sütunlar: "+R[0].slice(0,12).map(x=>cut(x,40)).filter(Boolean).join(", ")+"). Aracın site denetimindeki sorun listesini (Issues) CSV olarak dışa aktarın.");
 let G=new Map(),hasP=M.prio>=0||M.type>=0;
 R.slice(1).forEach(r=>{let name=cut(r[M.issue],300);if(!name)return;let k=nrm(name)||name,g=G.get(k);if(!g){if(G.size>=LIM.items)return;g={name,urls:[],n:0,p:hasP?"P3":"P2",desc:"",fix:"",cat:"",rows:0};G.set(k,g)}g.rows++;
  if(hasP){let p=toolP(M.prio>=0?r[M.prio]:r[M.type]);if(pri(p)<pri(g.p))g.p=p}
  let u=M.url>=0?cut(r[M.url],500):"";if(u&&g.urls.length<LIM.urls&&!g.urls.includes(u))g.urls.push(u);
  let c=M.count>=0?numv(r[M.count]):null;if(c!=null)g.n=Math.max(g.n,Math.round(c));
  if(!g.desc&&M.desc>=0)g.desc=cut(r[M.desc],1500);if(!g.fix&&M.fix>=0)g.fix=cut(r[M.fix],1500);if(!g.cat&&M.cat>=0)g.cat=cut(r[M.cat],120)});
 if(M.count<0)G.forEach(g=>{g.n=M.url>=0?g.rows:0});
 if(!G.size)throw new Error("Dosyada sorun satırı yok.");return [...G.values()]}
function mergeTool(G,tool,full){let D=data()||{v:1,runs:[],items:{}},d=today(),T=TOOLS[tool]||TOOLS.other,nm=T[0],n={add:0,upd:0,res:0,reo:0,fix:0},seen=new Set();
 if(!D.tools||typeof D.tools!=="object")D.tools={};
 let rx=new RegExp("^"+T[1]+"-(\\d+)$"),seq=Object.keys(D.items).reduce((m,id)=>{let r=id.match(rx);return r?Math.max(m,+r[1]):m},0),nid=()=>{let id;do{id=T[1]+"-"+String(++seq).padStart(3,"0")}while(D.items[id]);return id};
 G.forEach(g=>{let key=tool+"|"+(nrm(g.name)||g.name),id=D.tools[key];if(!id||!D.items[id]){if(Object.keys(D.items).length>=LIM.items)return;id=nid();D.tools[key]=id}seen.add(id);
  let x={t:g.name,sec:nm+" site denetimi"+(g.cat?" › "+g.cat:""),chk:g.name,p:g.p,imp:LV[g.p==="P0"||g.p==="P1"?2:g.p==="P2"?1:0],ev:`${nm} site denetimi dışa aktarımı (${d})${g.n?": "+g.n+" adres":""}.`+(g.desc?" "+g.desc:""),urls:g.urls,n:g.n,rec:g.fix||g.desc||"",ver:`${nm} site denetimini yeniden çalıştırın; sorun listede görünmemeli ya da etkilenen adres sayısı 0 olmalı.`,basis:nm+" denetim kuralı",src:nm},o=D.items[id];
  if(o){Object.assign(o,x);o.last=d;if(o.st==="fixed"||o.st==="verified"){o.st="open";o.sd=d;o.reo=1;n.reo++}else n.upd++}
  else{D.items[id]=Object.assign(x,{eff:"",pt:"",dec:[],st:"open",sd:d,first:d,last:d});n.add++}});
 if(full)Object.keys(D.items).forEach(id=>{let o=D.items[id];if(o&&o.src===nm&&!seen.has(id)&&(o.st==="open"||o.st==="fixed")){o.st="verified";o.sd=d;o.last=d;n.res++}});
 D.runs=(D.runs||[]).concat([{d,src:nm,n:G.length,add:n.add,res:n.res,op:openCnt(D)}]).slice(-30);state.au_findings=D;return n}
function csvAny(buf,name){if(!requireProject())return;let R;try{R=csvRows(decodeBuf(buf))}catch(e){MSG="⚠ Dosya okunamadı.";redraw();return}
 let M=R.length?cxMap(R[0]):null;if(M){let A=cxFindings(R,M);if(!A.length){MSG="⚠ Bulgu tablosunda satır yok.";redraw();return}importText(JSON.stringify({findings:A}),name);return}
 importCsv(buf)}
function importCsv(buf){if(!requireProject())return;let G;try{G=toolGroups(csvRows(decodeBuf(buf)))}catch(e){MSG="⚠ "+e.message;redraw();return}let tool=CSVTOOL||defTool(),n=mergeTool(G,tool,CSVFULL);MSG=(TOOLS[tool]||TOOLS.other)[0]+": "+G.length+" sorun okundu. "+msgOf(n);persist()}
function defTool(){let s=Array.isArray(state.mk_st_tools)?state.mk_st_tools:[];return ["ahrefs","semrush","screamingfrog","seranking"].find(k=>s.includes(k))||"other"}

/* ölçüm ekleme (elle) */
function addMet(){if(!requireProject())return;let g=id=>{let e=document.getElementById(id);return e?e.value:""},d=g("aufMd"),m={};MET.forEach(([k])=>{let n=numv(g("aufM-"+k));if(n!=null)m[k]=n});
 if(!Object.keys(m).length){MSG="⚠ En az bir ölçüm değeri girin.";redraw();return}if(!isD(d))d=today();let p=cut(g("aufMp"),80);if(p)m.per=p;
 let D=data()||{v:1,runs:[],items:{}};D.runs=(D.runs||[]).concat([{d,src:"Elle girilen ölçüm",m,manual:1}]).sort((a,b)=>String(a.d).localeCompare(String(b.d))).slice(-30);state.au_findings=D;MSG="Ölçüm kaydedildi ("+d+").";persist()}

const AUF=window.AUF={
 pick(){if(!requireProject())return;let i=document.createElement("input");i.type="file";i.accept=".json,.csv,.tsv,application/json,text/csv";i.onchange=()=>{let f=i.files&&i.files[0];if(!f)return;if(/\.(csv|tsv|txt)$/i.test(f.name)){if(f.size>LIM.csv){MSG="⚠ Dosya 30 MB'tan büyük.";redraw();return}f.arrayBuffer().then(b=>csvAny(b,f.name));return}if(f.size>LIM.file){MSG="⚠ Dosya 5 MB'tan büyük.";redraw();return}f.text().then(t=>importText(t,f.name))};i.click()},
 paste(){let t=document.getElementById("aufPaste");if(t&&t.value.trim())importText(t.value)},
 csvPick(){if(!requireProject())return;let i=document.createElement("input");i.type="file";i.accept=".csv,.tsv,.txt,text/csv,text/tab-separated-values";i.onchange=()=>{let f=i.files&&i.files[0];if(!f)return;if(f.size>LIM.csv){MSG="⚠ Dosya 30 MB'tan büyük; aracın sorun özeti (Issues) dışa aktarımını kullanın.";redraw();return}f.arrayBuffer().then(b=>csvAny(b,f.name))};i.click()},
 csvTool(v){CSVTOOL=TOOLS[v]?v:""},csvFull(on){CSVFULL=!!on},
 tab(k){TAB=k;redraw();let b=document.querySelector(`#auFind [data-auf-tab="${k}"]`);if(b)b.focus()},
 st(id,v){if(!requireProject()){redraw();return}let D=data();if(!D||!D.items[id]||!ST[v])return;D.items[id].st=v;D.items[id].sd=today();delete D.items[id].reo;persist()},
 own(id,v){if(!requireProject()){redraw();return}let D=data();if(!D||!D.items[id])return;let o=D.items[id],x=Object.assign({},o);if(v===defOwn(x))delete o.own;else o.own=v;persist()},
 due(id,v){if(!requireProject()){redraw();return}let D=data();if(!D||!D.items[id])return;let o=D.items[id];if(!isD(v)){delete o.due}else{let x=Object.assign({},o);delete x.due;if(v===dueOf(x))delete o.due;else o.due=v}persist()},
 note(id,v){if(!requireProject())return;let D=data();if(!D||!D.items[id])return;let t=cut(v,2000);if(t)D.items[id].note=t;else delete D.items[id].note;if(typeof save==="function")save()},
 rt(id,on){on?OPENR.add(id):OPENR.delete(id)},
 tog(id,on){on?SEL.add(id):SEL.delete(id);fixSync()},
 selTop(){SEL=new Set(list().filter(x=>x.st==="open"&&(x.p==="P0"||x.p==="P1")).map(x=>x.id));redraw()},
 selQw(){SEL=new Set(list().filter(x=>x.st==="open"&&QW(x)).map(x=>x.id));redraw()},
 selNone(){SEL.clear();redraw()},
 filt(k,v){FL[k]=v;if(k==="ie"&&v)TAB="list";redraw()},
 order(v){FL.order=v==="qw"?"qw":"p";redraw()},
 open(id){FOCUS=id;OPENR.add(id);TAB="list";FL.st="";FL.p="";FL.ie="";if(SI[FSID]){if(active===FSID&&document.getElementById("auFind")){redraw();return}goStep(FSID);setTimeout(redraw,0)}else redraw()},
 clear(){if(!requireProject())return;if(!confirm("Bütün denetim bulguları, denetim geçmişi ve ölçümler silinsin mi? Bu işlem geri alınamaz (önce SEO Denetimi JSON'unu indirebilirsiniz)."))return;delete state.au_findings;SEL.clear();OPENR.clear();MSG="Bulgular silindi.";persist()},
 runDel(i){if(!requireProject())return;let D=data();if(!D||!D.runs||!D.runs[i])return;if(!confirm("Bu denetim / ölçüm kaydı geçmişten silinsin mi? Bulgular değişmez."))return;D.runs.splice(i,1);persist()},
 addMet,
 async copy(btn,kind){let t=kind==="quick"?quickPrompt():fixPrompt(),ok=true;try{await navigator.clipboard.writeText(t)}catch(e){ok=false}if(!ok){let a=kind==="quick"?null:document.getElementById("aufFixTxt");if(a){a.value=t;a.focus();a.select()}else{let d=document.getElementById(kind==="quick"?"aufQPrev":"aufPrev");if(d){d.open=true;let b=d.querySelector("textarea");b.value=t;b.focus();b.select()}}}if(btn){let o=btn.innerHTML;btn.textContent=ok?"Kopyalandı ✓":"Kopyalanamadı — önizlemeden kopyalayın";setTimeout(()=>btn.innerHTML=o,ok?1200:3500)}},
 dl(kind){let b=typeof auBase==="function"?auBase():"site";if(kind==="quick")mkSave(quickPrompt(),"seo-hizli-yeniden-denetim-"+b+".md","text/markdown");else mkSave(fixPrompt(),"seo-duzeltme-"+b+".md","text/markdown")},
 prev(d,kind){if(d.open)d.querySelector("textarea").value=kind==="quick"?quickPrompt():fixPrompt()},
 csv(){let q=v=>'"'+String(v==null?"":v).replace(/"/g,'""')+'"',L=list(),h=["Kimlik","Öncelik","Durum","Başlık","Bölüm","Kontrol","Sayfa türü","Etki","Çaba","Sorumlu","Hedef tarih","Etkilenen adres","Örnek adres","Kanıt","Öneri","Doğrulama","Dayanak","İlgili kararlar","Kaynak","Not"];mkSave("﻿"+[h.map(q).join(";")].concat(L.map(x=>[x.id,x.p,ST[x.st]||x.st,x.t,x.sec,x.chk,x.pt||"",x.imp,x.eff,agName(ownerOf(x)),x.st==="open"?dueOf(x):"",x.n||"",(x.urls||[]).join(" | "),x.ev,x.rec,x.ver,x.basis,x.dec.map(decLab).join(", "),x.src||"Claude denetimi",x.note||""].map(q).join(";"))).join("\r\n"),bname("bulgular.csv",today()),"text/csv")},
 report(mode){let h=reportHtml(),name=bname("bulgu-raporu.html",today());if(mode==="dl"){mkSave(h,name,"text/html");return}let u=URL.createObjectURL(new Blob([h],{type:"text/html"})),w=window.open(u,"_blank","noopener");if(!w)mkSave(h,name,"text/html");setTimeout(()=>URL.revokeObjectURL(u),60000)}
};

function fixSet(){let L=list(),s=L.filter(x=>SEL.has(x.id));s=s.length?s:L.filter(x=>x.st==="open");if(FL.order==="qw")s=s.slice().sort((a,b)=>qws(b)-qws(a)||pri(a.p)-pri(b.p));return s}
function decLines(x,p){x.dec.forEach(id=>{let f=FI[id];if(f&&shown(f)&&isset(f)){let r=rule(f);p(`- İlgili proje kararı ${decLab(id)} (düzeltme bu kurala uymalı): ${r}`)}else p(`- İlgili proje kararı ${decLab(id)}: karar henüz verilmedi ya da şu an gizli; bu bulguyu düzeltmeden önce bana sor.`)})}
function fixPrompt(){let T=fixSet(),site=auSite()||"(adres belirtilmedi)",P=[],p=x=>P.push(x);
 p("SEO DÜZELTMELERİ — "+site);p("Hazırlanma tarihi: "+today()+" · Cortex Configurator ile üretildi");p("");
 p("GÖREV");p(`Aşağıdaki ${T.length} SEO denetim bulgusunu sitenin kaynak kodunda (ya da gerekiyorsa yönetim panelinde, adım adım tarif ederek) düzelt. Bulgular Cortex Configurator'da kimlikleriyle takip ediliyor; kimlikleri değiştirme.`);p("");
 p("ÇALIŞMA KURALLARI");["Önce her bulgunun kanıtını yeniden kontrol et; sorun artık yoksa düzeltme yapma, “Zaten düzelmiş” diye raporla.",FL.order==="qw"?"Hızlı kazanımlarla başla: etkisi yüksek, çabası düşük bulgular önce, sonra öncelik sırası (P0, P1, P2, P3). Aynı şablondan kaynaklanan bulguları şablonda bir kez düzelt.":"Öncelik sırasıyla çalış: P0, P1, P2, P3. Aynı şablondan kaynaklanan bulguları şablonda bir kez düzelt.","CLAUDE-TALIMATLARI.md'deki proje kararlarıyla çelişen bir düzeltme gerekiyorsa uygulamadan önce bana sor. Bulgunun altında yazan “İlgili proje kararı” kurallarına uy.","Yalnız bu bulgularla ilgili değişiklik yap; ilgisiz yeniden düzenleme yapma. Canlı sunucuya, Search Console'a ya da analitik hesaplarına doğrudan yazma; panelde yapılması gereken değişiklikleri menü yoluyla adım adım yaz.","Her düzeltmeden sonra bulgudaki doğrulama yöntemini çalıştır ve sonucunu not et.","Sonunda bir tablo ver: kimlik, sonuç (Düzeltildi / Zaten düzelmiş / Panelde yapılmalı / Ertelendi — gerekçesiyle), değişen dosyalar, doğrulama sonucu. Ardından düzeltilen kimlikleri Cortex'e aktarmam için şu biçimde bir JSON ver: {\"fixed\": [\"SEO-001\", \"SEO-004\"]}"].forEach((x,i)=>p(`${i+1}. ${x}`));
 p("");p("BULGULAR");if(!T.length)p("Açık bulgu yok.");
 T.forEach(x=>{p("");p(`${x.id} [${x.p}] ${x.t}`);if(x.sec||x.chk)p("- Bölüm / kontrol: "+[x.sec,x.chk].filter(Boolean).join(" › "));if(x.pt)p("- Sayfa türü: "+x.pt);if(x.imp||x.eff)p("- Etki / çaba: "+[x.imp,x.eff].filter(Boolean).join(" / ")+(QW(x)?" (hızlı kazanım)":""));if(x.ev)p("- Kanıt: "+x.ev);let u=x.urls||[];if(u.length)p("- Etkilenen adresler"+(x.n?` (${x.n})`:"")+":\n"+u.slice(0,10).map(y=>"   - "+y).join("\n")+(u.length>10?`\n   - … ${u.length-10} adres daha`:""));if(x.rec)p("- Öneri: "+x.rec);if(x.ver)p("- Doğrulama: "+x.ver);if(x.basis)p("- Dayanak: "+x.basis);decLines(x,p);{let ow=agName(ownerOf(x));if(ow||x.st==="open")p("- Sorumlu: "+(ow||"atanmamış")+(x.st==="open"?" · Hedef tarih: "+dueOf(x):""))}if(x.note)p("- Not: "+x.note);if(x.reo)p("- Bu bulgu daha önce düzeltildi olarak işaretlenmişti ama son denetimde yeniden görüldü.")});
 return P.join("\n")}
/* düzeltme promptu otomatik (2026-12-11, kullanıcı isteği: "4.11'de düzeltme promptu otomatik olarak oluşmalı"):
   Bulgular ve Promptlar sekmesinde her zaman görünen kutu; bulgu içe aktarılınca, durum / sorumlu / hedef tarih / sıralama
   değişince (yeniden çizimle) ve bulgu işaretlenince (fixSync) kendiliğinden yeniden oluşur. */
function fixBox(short){let T=fixSet(),sel=list().some(x=>SEL.has(x.id)),n=T.length;
 if(!n)return `<div class="aufAuto" id="aufFixBox"><h4>Düzeltme promptu</h4><p class="aufEmpty">Açık bulgu yok; düzeltme promptu oluşmadı. Yeni bulgu içe aktarıldığında ya da bir bulgu yeniden açıldığında prompt burada kendiliğinden oluşur.</p></div>`;
 return `<div class="aufAuto" id="aufFixBox"><h4>Düzeltme promptu <span class="aufAutoTag">otomatik</span></h4><p id="aufFixInfo">${fixInfo(sel,n)}</p>
 <div class="mkBtns"><button type="button" class="btn dark" onclick="AUF.copy(this)">Düzeltme promptunu kopyala (<span id="aufFixN">${n}</span>)</button><button type="button" class="btn" onclick="AUF.dl()">Promptu indir (.md)</button>${short?`<button type="button" class="btn" onclick="AUF.tab('prompts')">Sıralama ve seçim seçenekleri</button>`:""}</div>
 <textarea id="aufFixTxt" class="mkPromptBox aufFixTxt" readonly aria-label="Düzeltme promptu (otomatik)">${E(fixPrompt())}</textarea></div>`}
function fixInfo(sel,n){return `${sel?`İşaretlediğiniz ${n} bulgu`:`Bütün açık bulgular (${n})`} ${FL.order==="qw"?"hızlı kazanımlar önce":"öncelik sırasıyla"}. Bulgu içe aktarıldığında, bir bulgunun durumu, sorumlusu ya da hedef tarihi değiştiğinde ve bulgu işaretlendiğinde kendiliğinden güncellenir; kopyalayıp Claude Code'a yapıştırın.${sel?"":" Yalnız bazı bulguları düzeltmek için soldaki kutuları işaretleyin."}`}
function fixSync(){let T=fixSet(),n=T.length,b=document.getElementById("aufFixN");if(b)b.textContent=n;let t=document.getElementById("aufFixTxt");if(t)t.value=fixPrompt();let i=document.getElementById("aufFixInfo");if(i)i.innerHTML=fixInfo(list().some(x=>SEL.has(x.id)),n)}
window.auFixPrompt=function(guide){return list().some(x=>x.st==="open")?fixPrompt():(guide?"":fixPrompt())};

/* bulgu dosyasının biçimi: denetim promptu ve hızlı yeniden denetim aynı biçimi ister */
function schemaText(){let cmp=has("au_compare")&&state.au_compare===true,sc=has("au_score")&&state.au_score===true;
 return "{\n  \"site\": \"https://…\",\n  \"date\": \"YYYY-AA-GG\",\n  \"score\": null,\n  \"section_scores\": {},\n  \"metrics\": {\n    \"period\": \"son 28 gün\",\n    \"gsc_clicks\": null,\n    \"gsc_impressions\": null,\n    \"gsc_ctr_percent\": null,\n    \"gsc_avg_position\": null,\n    \"indexed_pages\": null,\n    \"lcp_p75_ms\": null,\n    \"inp_p75_ms\": null,\n    \"cls_p75\": null\n  },\n  \"findings\": [\n    {\n      \"id\": \"SEO-001\",\n      \"title\": \"Kısa başlık\",\n      \"section\": \"Denetim bölümü\",\n      \"check\": \"Kontrol adı\",\n      \"page_type\": \"Sayfa türü (şablon)\",\n      \"priority\": \"P0 | P1 | P2 | P3\",\n      \"impact\": \"Yüksek | Orta | Düşük\",\n      \"effort\": \"Yüksek | Orta | Düşük\",\n      \"evidence\": \"Kanıt (durum kodu, HTML alıntısı, araç çıktısı)\",\n      \"urls\": [\"örnek adres\"],\n      \"count\": 0,\n      \"recommendation\": \"Öneri\",\n      \"verification\": \"Düzeltmenin nasıl doğrulanacağı\",\n      \"basis\": \"Google / Bing belgesi adresi ya da “öneri”\",\n      \"decisions\": [],\n      \"status\": \"open | resolved\"\n    }\n  ]\n}\n"
 +"Alanlar: “section” denetim promptundaki bölüm adıdır. “impact” ve “effort” Yüksek / Orta / Düşük olmalı (Cortex etki × çaba matrisini bunlarla kurar). "
 +(sc?"“score” genel sağlık puanı, “section_scores” bölüm adı → puan (0–100) olsun; puan yöntemini değiştirme. ":"“score” ve “section_scores” boş kalır (bölüm puanı istenmedi). ")
 +"“metrics” yalnız gerçek veri kaynağından okuduğun değerlerdir (Search Console performans ve dizine ekleme raporları, Chrome UX Report / PageSpeed Insights saha verisi); erişimin yoksa null bırak, tahmin etme ve site: aramasını sayfa sayısı olarak yazma. "
 +"“page_type” bulgunun görüldüğü sayfa türüdür (site genelindeyse “Site geneli”). "
 +(cmp?"“decisions” bulgunun ilgili olduğu proje kararlarının köşeli parantezdeki numaralarıdır (PROJE KARARLARI bölümünden, ör. [\"2.5.1.4\"]); ilgili karar yoksa boş liste. ":"“decisions” boş liste kalır. ")
 +"Kişisel veri yazma; adreslerde e-posta, telefon ya da oturum parametresi varsa maskele."}

/* RAPOR DOSYALARI (2026-12-11, kullanıcı isteği): denetim çıktılarının adları ve içlerindeki başlık / bölüm yapısı.
   Seçili çıktılara göre (Denetim Raporu Çıktıları; seçim yoksa yalnız Markdown rapor); bulgu tablosu (CSV) 4.11'in içe aktaracağı biçimde. */
function filesBlock(prev){let fm=has("au_format")&&Array.isArray(state.au_format)?state.au_format:[],on=v=>ALW.includes(v)||fm.includes(v),slug=brandSlug(),bn=brandName(),
 cg=has("au_compare")&&state.au_compare===true,sc=has("au_score")&&state.au_score===true,rm=has("au_roadmap")&&state.au_roadmap===true,rc=has("au_recheck")&&state.au_recheck!=="none",ck=on("checklist"),
 aud=has("au_audience")?state.au_audience:"mixed",snip=has("au_fix")&&state.au_fix==="snippets",js=true,L=[],p=x=>L.push(x),dir=nowDir();
 p("RAPOR DOSYALARI");
 p(`Klasör: her denetimde seo-denetimi/ altında yeni bir klasör aç; adı denetime başladığın tarih ve saattir (yerel saat, YYYY-AA-GG-SS-DD; ör. seo-denetimi/${dir}/). Bu denetimin bütün dosyalarını — aşağıdaki beş dosya, ham çıktılar ve ekran görüntüleri — yalnız bu klasöre kaydet; önceki denetimlerin klasörlerine dokunma, üzerine yazma. Aynı dakikada klasör varsa adın sonuna -2 ekle.`);
 p(`Dosya adı biçimi: <tarih>-${slug}-<dosya>; <tarih> raporu oluşturduğun günün tarihidir (YYYY-AA-GG) ve klasör adındaki tarihle aynıdır. Örnek: seo-denetimi/${dir}/${today()}-${slug}-rapor.md. Dosya adlarında Türkçe karakter, boşluk ve büyük harf kullanma. Claude Code dışında çalışıyorsan her dosyayı ayrı bir kod bloğunda, bloğun üstüne klasör ve dosya adını yazarak ver.`);
 let F=[["rapor.md","ayrıntılı denetim raporu (Markdown)"],["rapor.html","rapor sayfası (HTML, yazdırılabilir)"],["yonetici-ozeti.md","yönetici özeti (Markdown)"],["bulgular.csv","bulgu tablosu (CSV)"],["bulgular.json","bulgu dosyası (JSON)"]];
 p("Her denetimde bu beş dosyanın hepsini üret (hiçbirini atlama):");F.forEach(([f,t])=>p(`- ${fname(f)} — ${t}`));
 let H=[],h=(t,a)=>H.push([t,a]);
 h("Yönetici özeti",["Genel durum (3–5 cümle)"+(sc?"; genel puan ve önceki denetimle farkı":""),"Öncelik başına açık bulgu sayısı tablosu (Öncelik | Açık bulgu)","En önemli 3–5 bulgu (kimlikleriyle) ve ilk adımlar"]);
 h("Kapsam ve yöntem",["Denetlenen site, denetim tarihi, denetimin amacı ve ortam","İncelenen adresler; sayfa türleri ve her türden seçilen örnek adresler","Kullanılan araçlar, komutlar ve veri kaynakları","Erişilemeyen veriler ve denetimin sınırları"].concat(sc?["Puanlama yöntemi (kontrol başına Geçti / Kısmen / Kaldı ağırlıkları)"]:[]));
 h("Kontrol durum tablosu",["Tablo: Bölüm | Kontrol | Sonuç (Geçti / Kısmen / Kaldı / Veri yok) | Bulgu kimlikleri — seçili her kontrol bir satır"]);
 h("Bulgular",["Denetim bölümlerine göre alt başlık: ### <bölüm adı>"+(sc?" — puan":"")+"; bulgusu olmayan bölümde “Bulgu yok” yaz","Her bulgu: #### SEO-001 · P1 · <kısa başlık>; altında sırayla: Sayfa türü · Etki / çaba · Sorun · Kanıt · Etkilenen adresler (sayı ve en çok 10 örnek) · Neden önemli · Öneri"+(snip?" (örnek kod ya da yapılandırma kod bloğunda)":"")+" · Doğrulama · Dayanak"+(cg?" · İlgili proje kararı (köşeli parantezdeki numara)":""),"Bulguları öncelik sırasıyla yaz (P0 önce); kimlik, başlık, öncelik, etki ve çaba bulgu dosyalarıyla birebir aynı"]);
 h("Hızlı kazanımlar",["Tablo: Kimlik | Bulgu | Etki | Çaba | İlk adım — etkisi yüksek, çabası düşük bulgular"]);
 if(prev)h("Önceki bulguların durumu",["Tablo: Kimlik | Bulgu | Önceki durum | Sonuç (Düzeldi / Sürüyor / Doğrulanamadı) | Kanıt"]);
 if(cg)h("Proje kararlarına uyum",["Tablo: Karar numarası | Kural (kısa) | Sonuç (Uyuyor / Kısmen / Uymuyor / Doğrulanamadı) | Kanıt | Bulgu kimliği"]);
 h("Doğrulanamayan kontroller ve gereken erişimler",["Tablo: Kontrol | Neden doğrulanamadı | Gereken erişim ya da dosya"]);
 if(rm)h("Uygulama yol haritası",["### İlk 30 gün, ### 31–60 gün, ### 61–90 gün; her işte bulgu kimliği, sorumlu rol (geliştirici, içerik, pazarlama), bağımlılık ve beklenen etki"]);
 if(ck)h("Yeniden denetim kontrol listesi",["Her bulgu için bir satır: - [ ] SEO-001 — düzeltildiğini kanıtlayan adım (komut, araç ya da kontrol edilecek ekran)"]);
 if(rc)h("Yeniden denetim planı",["Tarih, kapsam ve karşılaştırılacak ölçümler"]);
 h("Ekler",["Ham çıktılar: bu denetimin klasöründeki dosyaların listesi ve ne içerdikleri"].concat(aud!=="tech"?["Sözlük: raporda geçen teknik terimlerin bir cümlelik açıklaması"]:[]));
 let md=()=>{p(`# SEO Denetim Raporu — ${bn}`);p("Başlığın altında bilgi tablosu: Site | Denetim tarihi | Denetimin amacı | Kapsam | Ortam | Hazırlayan (Claude, Cortex Configurator promptuyla).");p("## İçindekiler — aşağıdaki bölümlere bağlantılı liste");H.forEach(([t,a],i)=>{p(`## ${i+1}. ${t}`);a.forEach(x=>p("   - "+x))})};
 {p("");p(fname("rapor.md")+" — başlıklar ve bölümler bu sırayla:");md()}
 {p("");p(fname("rapor.html")+" — rapor sayfası:");
  ["Markdown raporla aynı başlık, bölüm, numara ve içerik.",
   "Tek dosya: <!DOCTYPE html>, <html lang=\"tr\">, <meta charset=\"utf-8\">, viewport etiketi, <title>SEO Denetim Raporu — "+bn+" — <tarih></title>; CSS <style> içinde. Dış yazı tipi, betik, CDN, izleme kodu ya da uzak görsel yok — dosya çevrim dışı açılmalı.",
   "Başlığın altında bilgi tablosu, ardından özet kartları: açık bulgu, öncelikli (P0–P1) açık bulgu, hızlı kazanım"+(sc?", genel puan":"")+".",
   "İçindekiler bölüm başlıklarına bağlantılı; her bölümün id'si var, her bulgu başlığının id'si kimliğidir (ör. id=\"seo-001\").",
   "Öncelik etiketleri renkli (P0 kırmızı, P1 turuncu, P2 mavi, P3 gri) ve metinle de yazılı — renk tek başına anlam taşımaz; tabloların başlık satırı var; kod örnekleri <pre><code> içinde ve HTML kaçışlı.",
   "Okunur ve erişilebilir: başlık seviyeleri atlanmaz, metin kontrastı en az WCAG AA, satır uzunluğu en çok ~90 karakter, sayfa 360 px genişlikte de okunur.",
   "Yazdırma: @media print ve @page { size: A4; margin: 16mm }; tablo satırları ve bulgu kutuları sayfalar arasında bölünmez; bağlantıların adresi yazdırılan sayfada görünür."].forEach(x=>p("- "+x))}
 {p("");p(fname("yonetici-ozeti.md")+" — yönetici özeti (en çok 1–2 sayfa, teknik terimleri açıklayarak), başlıklar bu sırayla:");
  [`# SEO Denetimi — Yönetici Özeti: ${bn}`,"Başlığın altında tek satır: site · denetim tarihi"+(sc?" · genel puan (varsa önceki puan)":""),"## Genel durum — 3–5 cümle, teknik terim kullanmadan","## Sayılarla durum — tablo: Öncelik | Açık bulgu | Ne anlama geliyor","## En önemli bulgular ve iş etkisi — 5–7 satırlık tablo: Kimlik | Bulgu | İş etkisi | Öncelik | Çaba","## Hızlı kazanımlar — en çok 5 madde","## İlk 30 günde yapılacaklar — numaralı liste, her maddede sorumlu rol","## Gereken kaynak ve kararlar — kimden ne gerekiyor (erişim, bütçe, onay)","## Sonraki adım ve yeniden denetim"].forEach(x=>p("   "+x))}
 {p("");p(fname("bulgular.csv")+" — bulgu tablosu (Cortex Configurator › Denetim Bulguları › İçe aktar bu dosyayı okur):");
  ["UTF-8 (BOM'lu), ayraç noktalı virgül (;), satır sonu CRLF. İlk satır başlıktır; sütun adlarını değiştirme, çevirme ve bu sırayla yaz:\n   "+CSVH.join(";"),
   "Bir satır bir bulgudur — aynı sorunu adres başına tekrarlama; değerler rapordaki"+(js?" ve JSON'daki":"")+" aynı kimlikli bulguyla aynı.",
   "priority: P0 / P1 / P2 / P3; impact ve effort: Yüksek / Orta / Düşük; count: tam sayı; status: open ya da resolved (önceki denetimin düzelen bulgusu).",
   "urls: en çok 10 adres, “ | ” ile ayrılmış; decisions: proje kararı numaraları virgülle (ör. 2.5.1.4, 2.5.1.6) ya da boş; page_type: sayfa türü ya da “Site geneli”.",
   "Noktalı virgül, çift tırnak ya da satır sonu içeren alanı çift tırnak içine al, içteki çift tırnağı iki kez yaz.",
   "Örnek satır:\n   SEO-001;Ürün sayfalarında birden çok H1;Sayfa İçi SEO & İçerik;Başlık hiyerarşisi;Ürün detayı;P1;Yüksek;Düşük;\"Şablonda iki <h1> etiketi var\";https://…/urun-a | https://…/urun-b;120;Logodaki H1'i kaldırın;Ürün sayfasında tek <h1> olduğunu kontrol edin;öneri;;open"].concat(js?["Puan ve ölçümler (score, section_scores, metrics) yalnız JSON dosyasında yer alır."]:[]).forEach(x=>p("- "+x))}
 return "\n\n"+L.join("\n")}

/* 6 — hızlı yeniden denetim promptu: yalnız açık / düzeltildi bulgular ve son denetimden bu yana kritik değişiklikler */
function lastRun(){let R=runs().filter(r=>!r.manual);return R[R.length-1]||null}
/* son Claude denetimi (SEO aracı CSV'si ve elle ölçüm değil): promptlardaki "son denetimden bu yana" tarihi */
function lastAudit(){let R=runs().filter(r=>!r.manual&&!r.src);return R[R.length-1]||lastRun()}
function quickPrompt(){let L=list().filter(x=>x.st==="open"||x.st==="fixed"),site=auSite()||"(adres belirtilmedi)",last=lastAudit(),acc=has("au_access")&&Array.isArray(state.au_access)?state.au_access:[],P=[],p=x=>P.push(x);
 p("SEO HIZLI YENİDEN DENETİM — "+site);p("Hazırlanma tarihi: "+today()+" · Cortex Configurator ile üretildi");p("");
 p("GÖREV");p(`Bu site ${last?last.d+" tarihinde":"daha önce"} denetlendi. Tam denetim yapma: yalnız aşağıdaki ${L.length} bulguyu yeniden kontrol et ve son denetimden bu yana ortaya çıkan kritik sorunlara bak. Sonucu bulgu dosyası biçiminde ver; Cortex Configurator bu dosyayı içe aktarıp bulguların durumunu günceller.`);p("");
 p("ÇALIŞMA KURALLARI");["Yalnız okuma yap; siteye, Search Console'a ya da analitik hesaplarına yazma.","Sunucuyu yormamak için istekleri yavaş gönder (saniyede en çok bir istek) ve robots.txt'ye uy.","Her sonuç için kanıt ver (durum kodu, HTML alıntısı, araç çıktısı); kanıtın yoksa bulguyu açık bırak ve kanıt alanına “doğrulanamadı” yaz.","Düzelmiş bulguyu aynı kimlikle \"status\": \"resolved\", süren bulguyu aynı kimlikle \"status\": \"open\" yaz ve kanıtı güncelle.",`Yeni bulgu yalnız P0 ya da P1 düzeyindeyse yaz (taramayı, dizine eklemeyi ya da dönüşümü doğrudan bozan sorunlar); yeni kimliklere ${nextId()} ile başla.`,"Kişisel veri yazma; adreslerdeki e-posta, telefon ve oturum parametrelerini maskele."].forEach((x,i)=>p(`${i+1}. ${x}`));
 p("");p("SON DENETİMDEN BU YANA KONTROL ET");let C=["robots.txt ve site haritası erişilebilir ve doğru mu (durum kodu, site haritasındaki adresler 200, noindex adres yok)?","Ana sayfada ve her sayfa türünden bir örnekte canonical, robots meta etiketi, başlık ve meta açıklama değişmiş mi?"];
 if(acc.includes("gsc"))C.push("Search Console ("+(last?last.d+" sonrası":"son 28 gün")+"): sayfa dizine ekleme raporunda yeni hata ya da ani artış, el ile işlemler ve güvenlik sorunları, Core Web Vitals raporunda kötü adres artışı, performansta ani tıklama / gösterim düşüşü. Bulgu dosyasının “metrics” alanını doldur.");
 else C.push("Search Console erişimi yok: “metrics” alanını yalnız herkese açık saha verisi (PageSpeed Insights / Chrome UX Report) varsa doldur.");
 if(acc.includes("bwt"))C.push("Bing Webmaster Tools: tarama hataları ve site uyarıları.");
 C.forEach(x=>p("- "+x));
 p("");p("YENİDEN KONTROL EDİLECEK BULGULAR");if(!L.length)p("Açık ya da düzeltildi işaretli bulgu yok; yalnız yukarıdaki kontrolleri yap.");
 L.slice(0,200).forEach(x=>p(`- ${x.id} [${x.p}] ${x.t} — durum: ${ST[x.st]}${x.sd?" ("+x.sd+")":""}${(x.urls||[])[0]?" — örnek: "+x.urls[0]:""}${x.ver?" — doğrulama: "+x.ver:""}`));if(L.length>200)p(`- … ${L.length-200} bulgu daha (önce P0–P1)`);
 p("");p("ÇIKTI");p("Önce kısa bir özet tablo ver (kimlik, sonuç, kanıt). Sonra seo-denetimi/ altında bu kontrolün tarih ve saatiyle yeni bir klasör aç (YYYY-AA-GG-SS-DD; ör. seo-denetimi/"+nowDir()+"/) ve sonucu oraya "+bname("bulgular.json")+" adıyla kaydet (<tarih> bugünün tarihi, YYYY-AA-GG; önceki klasörlere dokunma; Claude Code dışında çalışıyorsan içeriğini ayrı bir kod bloğunda ver); alan adlarını değiştirme:");p(schemaText());
 return P.join("\n")}

/* 2026-12-11 (kullanıcı isteği: "bu 5 raporu her denetimde oluşturmasını istiyorum"): rapor.md, rapor.html, yönetici özeti,
   bulgular.csv ve bulgular.json her denetimde istenir; Denetim Raporu Çıktıları'nda bu beş seçenek işaretli ve kilitli görünür (ALW),
   kayıtlı seçim değiştirilmez; yalnız ek çıktı (yeniden denetim kontrol listesi) seçilir. */
const ALW=["md","html","table","exec","json"];
function jsonOn(){return true}
function csvOn(){return true}
/* 2026-12-11 (kullanıcı isteği): denetim çıktılarının adı "<tarih>-<marka>-<dosya>"; <tarih> raporun oluşturulduğu gün (YYYY-AA-GG),
   <marka> bu projenin sitesinde marka adı (yoksa proje adı), başka sitede alan adı — Türkçe harfsiz, küçük harf, tireli (exSlug) */
function brandSlug(){let b=own()?String(state.mk_brand_name||state.project_name||"").trim():"",sl=t=>typeof exSlug==="function"?exSlug(t):String(t||"").toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/^-+|-+$/g,"");let s=sl(b);if(!s)s=sl(typeof auBase==="function"?auBase():"");return s||"site"}
/* her denetim seo-denetimi/ altında oluşturma tarih ve saatiyle açılan yeni klasöre kaydedilir: seo-denetimi/YYYY-AA-GG-SS-DD/ */
const bname=(f,d)=>(d||"<tarih>")+"-"+brandSlug()+"-"+f,fname=(f,d)=>"seo-denetimi/<klasör>/"+bname(f,d),
 nowDir=()=>{let x=new Date(),z=n=>String(n).padStart(2,"0");return today()+"-"+z(x.getHours())+"-"+z(x.getMinutes())};
const brandName=()=>own()?(String(state.mk_brand_name||state.project_name||"").trim()||auSite()):(typeof auBase==="function"?auBase():auSite());
/* bulgu tablosunun (CSV) sütunları — JSON'daki alan adlarıyla aynı; 4.11 İçe aktar Türkçe başlıkları da tanır (Cortex'in kendi dışa aktarımı) */
const CSVH=["id","title","section","check","page_type","priority","impact","effort","evidence","urls","count","recommendation","verification","basis","decisions","status"];
const CC={id:["id","kimlik"],title:["title","baslik","bulgu"],section:["section","bolum"],check:["check","kontrol"],page_type:["page type","sayfa turu"],priority:["priority","oncelik"],impact:["impact","etki"],effort:["effort","caba"],evidence:["evidence","kanit"],urls:["urls","adresler","ornek adres","ornek adresler"],count:["count","sayi","etkilenen adres","etkilenen adres sayisi"],recommendation:["recommendation","oneri"],verification:["verification","dogrulama","dogrulama yontemi"],basis:["basis","dayanak"],decisions:["decisions","kararlar","ilgili kararlar"],status:["status","durum"]};
function cxMap(H){let h=H.map(x=>nrm(x)),m={};Object.keys(CC).forEach(k=>{m[k]=-1;for(let a of CC[k]){let i=h.indexOf(a);if(i>=0){m[k]=i;break}}});return m.id>=0&&(m.title>=0||m.priority>=0)?m:null}
function cxFindings(R,M){return R.slice(1).filter(r=>String(r[M.id]||"").trim()).map(r=>{let o={},g=k=>M[k]>=0?String(r[M[k]]==null?"":r[M[k]]).trim():"";Object.keys(CC).forEach(k=>{let v=g(k);if(v!=="")o[k]=v});
 if(o.urls)o.urls=o.urls.split(/\s*\|\s*|\r?\n/).map(x=>x.trim()).filter(Boolean);if(o.decisions)o.decisions=o.decisions.split(/\s*[,;|]\s*|\s{2,}/).map(x=>x.trim()).filter(Boolean);return o})}
const dateOf=n=>{let m=String(n||"").match(/(?:^|[\/\\])(\d{4}-\d{2}-\d{2})-[^\/\\]*$/);return m?m[1]:""};
/* ---------- 4.11 görünümü ---------- */
const TABS=[["list","Bulgular"],["matrix","Etki × çaba"],["progress","İlerleme ve ölçüm"],["prompts","Promptlar"],["import","İçe aktar"],["report","Rapor"]];
function rowHtml(x){let u=x.urls||[],ow=ownerOf(x),O=owners();if(ow&&!O.includes(ow)&&agOk(ow))O.unshift(ow);let dO=defOwn(x),lt=late(x);
 return `<div class="aufRow st-${x.st}" id="auf-${x.id}"><input type="checkbox" aria-label="${E(x.id)} düzeltme promptuna ekle" ${SEL.has(x.id)?"checked":""} onchange="AUF.tog('${x.id}',this.checked)"><details${OPENR.has(x.id)?" open":""} ontoggle="AUF.rt('${x.id}',this.open)"><summary><span class="aufPr aufP${x.p}">${x.p}</span><span class="aufId">${E(x.id)}</span><span class="aufT">${E(x.t)}</span>${QW(x)&&x.st==="open"?`<span class="aufQw" title="Etkisi yüksek, çabası düşük">Hızlı kazanım</span>`:""}<span class="aufSt">${E(ST[x.st]||x.st)}${x.reo?" · yeniden görüldü":""}${lt?` · <span class="aufLate">hedef tarih geçti</span>`:""}</span></summary>
 <div class="aufBody">${x.sec||x.chk?`<p><b>Bölüm:</b> ${E([x.sec,x.chk].filter(Boolean).join(" › "))}</p>`:""}${x.pt?`<p><b>Sayfa türü:</b> ${E(x.pt)}</p>`:""}${x.imp||x.eff?`<p><b>Etki / çaba:</b> ${E([x.imp||"?",x.eff||"?"].join(" / "))}</p>`:""}${x.ev?`<p><b>Kanıt:</b> ${E(x.ev)}</p>`:""}${u.length?`<p><b>Etkilenen adresler${x.n?` (${x.n})`:""}:</b></p><ul class="aufUrls">${u.slice(0,10).map(y=>`<li>${E(y)}</li>`).join("")}${u.length>10?`<li>… ${u.length-10} adres daha</li>`:""}</ul>`:""}${x.rec?`<p><b>Öneri:</b> ${E(x.rec)}</p>`:""}${x.ver?`<p><b>Doğrulama:</b> ${E(x.ver)}</p>`:""}${x.basis?`<p><b>Dayanak:</b> ${E(x.basis)}</p>`:""}
 ${x.dec.length?`<p class="aufDec"><b>İlgili proje kararları:</b> ${x.dec.map(id=>`<button type="button" class="linkBtn" onclick="goToField('${FI[id].section}','${id}')">${E(decLab(id))} →</button>`).join(" ")}</p>`:""}${x.src?`<p class="aufSrc">Kaynak: ${E(x.src)}</p>`:""}
 <div class="aufCtl"><label>Durum <select data-native onchange="AUF.st('${x.id}',this.value)">${Object.keys(ST).map(k=>`<option value="${k}"${x.st===k?" selected":""}>${ST[k]}</option>`).join("")}</select></label>
 <label>Sorumlu <select data-native onchange="AUF.own('${x.id}',this.value)"><option value=""${ow?"":" selected"}>Atanmamış</option>${O.map(id=>`<option value="${E(id)}"${id===ow?" selected":""}>${E(agName(id))}${id===dO?" (varsayılan)":""}</option>`).join("")}</select></label>
 <label>Hedef tarih <input type="date" value="${E(dueOf(x))}" onchange="AUF.due('${x.id}',this.value)"${x.due?"":` title="Önceliğe göre önerilen: ${x.p} için ${PDAY[x.p]} gün"`}></label>
 <span class="aufDates">İlk görülme ${E(x.first||"-")} · son ${E(x.last||"-")}${x.sd?` · durum ${E(x.sd)}`:""}</span></div>
 <label class="aufNote">Not<textarea rows="2" onchange="AUF.note('${x.id}',this.value)">${E(x.note||"")}</textarea></label></div></details></div>`}
function listTab(L){let c={},pc={};L.forEach(x=>{c[x.st]=(c[x.st]||0)+1;if(x.st==="open")pc[x.p]=(pc[x.p]||0)+1});
 let V=L.filter(x=>(FL.st==="active"?(x.st==="open"||x.st==="fixed"):FL.st?x.st===FL.st:true)&&(!FL.p||x.p===FL.p)&&(!FL.ie||(FL.ie==="qw"?QW(x):FL.ie==="late"?late(x):(lvl(x.imp)+"-"+lvl(x.eff))===FL.ie))),
  nQ=L.filter(x=>x.st==="open"&&QW(x)).length,nL=L.filter(late).length,
  chip=(k,t,n)=>`<button type="button" class="aufChip${FL.st===k?" on":""}" aria-pressed="${FL.st===k}" onclick="AUF.filt('st','${k}')">${E(t)} <b>${n}</b></button>`,
  pchip=p=>`<button type="button" class="aufChip aufP${p}${FL.p===p?" on":""}" aria-pressed="${FL.p===p}" onclick="AUF.filt('p','${FL.p===p?"":p}')">${p} açık <b>${pc[p]||0}</b></button>`,
  xchip=(k,t,n)=>`<button type="button" class="aufChip${FL.ie===k?" on":""}" aria-pressed="${FL.ie===k}" onclick="AUF.filt('ie','${FL.ie===k?"":k}')">${E(t)} <b>${n}</b></button>`,
  ie=FL.ie&&FL.ie!=="qw"&&FL.ie!=="late"?FL.ie.split("-"):null;
 return `<div class="aufChips" role="group" aria-label="Duruma göre süz">${chip("active","Açık + Düzeltildi",(c.open||0)+(c.fixed||0))}${chip("open","Açık",c.open||0)}${chip("fixed","Düzeltildi",c.fixed||0)}${chip("verified","Doğrulandı",c.verified||0)}${chip("accepted","Kabul edildi",c.accepted||0)}${chip("","Tümü",L.length)}</div>
 <div class="aufChips" role="group" aria-label="Önceliğe ve takvime göre süz">${PR.map(pchip).join("")}${xchip("qw","Hızlı kazanımlar",nQ)}${nL?xchip("late","Hedef tarihi geçen",nL):""}${ie?`<button type="button" class="aufChip on" aria-pressed="true" onclick="AUF.filt('ie','')">Etki ${E(LV[+ie[0]]||"?")} · çaba ${E(LV[+ie[1]]||"?")} ✕</button>`:""}</div>
 <div class="aufList">${V.slice(0,300).map(rowHtml).join("")||`<p class="aufEmpty">Bu süzgeçte bulgu yok.</p>`}${V.length>300?`<p class="aufEmpty">İlk 300 bulgu gösteriliyor; süzgeçleri daraltın.</p>`:""}</div>
 <p class="aufHint2">Açık bulgular Yapılacaklar › Karar Görevleri'nde (4. SEO Denetimi) sorumlusu ve hedef tarihiyle görev olur; orada işaretlenen bulgu “Düzeltildi” olur, hedef tarihler takvim dosyasına (.ics) girer.</p>${fixBox(true)}`}
function matrixTab(L){let O=L.filter(x=>x.st==="open"),G={},unk=0;O.forEach(x=>{let i=lvl(x.imp),e=lvl(x.eff);if(i<0||e<0){unk++;return}let k=i+"-"+e;G[k]=(G[k]||0)+1});
 const Q={"2-0":"Hızlı kazanımlar","2-2":"Büyük projeler","0-0":"Küçük işler","0-2":"Sonraya bırak"};
 let cells="";[2,1,0].forEach(i=>{cells+=`<div class="aufMxH">${LV[i]}</div>`;[0,1,2].forEach(e=>{let k=i+"-"+e,n=G[k]||0,qw=(i===2&&e<=1)||(i===1&&e===0);cells+=`<button type="button" class="aufMxC${qw?" qw":""}${(i===0&&e===2)?" lo":""}" ${n?"":"disabled"} onclick="AUF.filt('ie','${k}')" aria-label="Etki ${LV[i]}, çaba ${LV[e]}: ${n} açık bulgu">${Q[k]?`<small>${Q[k]}</small>`:""}<b>${n}</b></button>`})});
 cells+=`<div></div>${[0,1,2].map(e=>`<div class="aufMxF">${LV[e]}</div>`).join("")}`;
 let nQ=O.filter(QW).length;
 return `<p>Açık bulgular etkiye (dikey) ve çabaya (yatay) göre. Kutuya tıklayınca o bulgular listelenir. <b>Hızlı kazanım</b>: etkisi yüksek ve çabası düşük ya da orta, ya da etkisi orta ve çabası düşük bulgular (yeşil kutular) — önce bunlarla başlamak az emekle çok sonuç verir.</p>
 <div class="aufMx" role="group" aria-label="Etki × çaba matrisi"><div class="aufMxY">Etki</div><div class="aufMxG">${cells}</div><div class="aufMxX">Çaba</div></div>
 ${unk?`<p class="aufHint">${unk} açık bulgunun etkisi ya da çabası belirtilmemiş (ör. SEO aracından aktarılanların çabası); matriste yok. Bulgu dosyasında “impact” ve “effort” Yüksek / Orta / Düşük olmalı.</p>`:""}
 <div class="mkBtns"><button type="button" class="btn" ${nQ?"":"disabled"} onclick="AUF.filt('ie','qw')">Hızlı kazanımları listele (${nQ})</button><button type="button" class="btn" ${nQ?"":"disabled"} onclick="AUF.selQw();AUF.order('qw');AUF.tab('prompts')">Hızlı kazanımlar için düzeltme promptu</button></div>`}
function spark(R){let P=R.filter(r=>r.op);if(P.length<2)return "";let mx=Math.max(1,...P.map(r=>PR.reduce((s,p)=>s+nn(r.op[p]),0)));
 return `<div class="aufBars" aria-hidden="true">${P.map(r=>{let t=PR.reduce((s,p)=>s+nn(r.op[p]),0);return `<div class="aufBar"><div class="aufBarS" style="height:${Math.round(t/mx*100)}%">${PR.map(p=>nn(r.op[p])?`<i class="aufP${p}" style="flex:${nn(r.op[p])}"></i>`:"").join("")}</div><span>${t}</span><small>${E(String(r.d).slice(5))}</small></div>`}).join("")}</div>`}
function progressTab(){let R=runs(),A=R.filter(r=>!r.manual),M=R.filter(r=>r.m),sc=A.filter(r=>r.score!=null),h="";
 if(A.length){let f=A[0],l=A[A.length-1],ot=r=>r.op?PR.reduce((s,p)=>s+nn(r.op[p]),0):null,o1=ot(f),o2=ot(l);
  h+=`<h4>Denetimden denetime</h4><p>${A.length} içe aktarma${A.length>1&&o1!=null&&o2!=null?` · açık bulgu ${o1} → ${o2}`:""}${sc.length>1?` · puan ${nd(sc[0].score)} → ${nd(sc[sc.length-1].score)}`:sc.length?` · puan ${nd(sc[0].score)}`:""}.</p>${spark(A)}
  <div class="aufTblW"><table class="aufTbl"><thead><tr><th scope="col">Tarih</th><th scope="col">Kaynak</th><th scope="col">Dosyadaki bulgu</th><th scope="col">Yeni</th><th scope="col">Düzelen</th><th scope="col">Açık (P0 / P1 / P2 / P3)</th><th scope="col">Puan</th><th scope="col"><span class="sr">Sil</span></th></tr></thead><tbody>${R.map((r,i)=>r.manual?"":`<tr><td>${E(r.d)}</td><td>${E(r.src||"Claude denetimi")}</td><td>${nd(r.n)}</td><td>${nd(r.add)}</td><td>${nd(r.res)}</td><td>${r.op?PR.map(p=>nn(r.op[p])).join(" / "):"—"}</td><td>${nd(r.score)}</td><td><button type="button" class="linkBtn" onclick="AUF.runDel(${i})" aria-label="${E(r.d)} kaydını sil">Sil</button></td></tr>`).join("")}</tbody></table></div>`;
  let s1=sc.find(r=>r.sc),s2=[...sc].reverse().find(r=>r.sc);if(s2){let K=Object.keys(s2.sc);h+=`<h4>Bölüm puanları</h4><div class="aufTblW"><table class="aufTbl"><thead><tr><th scope="col">Bölüm</th>${s1&&s1!==s2?`<th scope="col">${E(s1.d)}</th>`:""}<th scope="col">${E(s2.d)}</th>${s1&&s1!==s2?`<th scope="col">Fark</th>`:""}</tr></thead><tbody>${K.map(k=>{let a=s1&&s1!==s2&&s1.sc[k]!=null?nn(s1.sc[k]):null,b=nn(s2.sc[k]),d=a!=null?b-a:null;return `<tr><th scope="row">${E(k)}</th>${s1&&s1!==s2?`<td>${a??"—"}</td>`:""}<td>${b}</td>${s1&&s1!==s2?`<td class="${d>0?"up":d<0?"dn":""}">${d==null?"—":(d>0?"+":"")+d}</td>`:""}</tr>`}).join("")}</tbody></table></div><p class="aufHint2">Puan yalnız aynı yöntemle yapılan denetimleri karşılaştırmaya yarar.</p>`}}
 else h+=`<p>Henüz denetim sonucu aktarılmadı. Her bulgu dosyası içe aktarıldığında öncelik başına açık bulgu sayısı, puanlar ve ölçümler burada denetimden denetime karşılaştırılır.</p>`;
 h+=`<h4>Başlangıç ölçümleri ve son durum</h4>`;
 if(M.length){let rows=MET.map(([k,t,u,dir,,dg])=>{let W=M.filter(r=>r.m[k]!=null);if(!W.length)return "";let a=W[0],b=W[W.length-1],va=a.m[k],vb=b.m[k],d=W.length>1?vb-va:null,good=d==null||d===0?"":(d*dir>0?"up":"dn"),pct=d!=null&&va?` (${d>0?"+":""}${fnum(d/Math.abs(va)*100,1)}%)`:"";
   return `<tr><th scope="row">${E(t)}</th><td>${fnum(va,dg)}${u?" "+u:""} <small>${E(a.d)}</small></td><td>${W.length>1?`${fnum(vb,dg)}${u?" "+u:""} <small>${E(b.d)}</small>`:"—"}</td><td class="${good}">${d==null?"—":(d>0?"+":"")+fnum(d,dg)+pct}</td></tr>`}).join("");
  h+=`<div class="aufTblW"><table class="aufTbl"><thead><tr><th scope="col">Ölçüm</th><th scope="col">Başlangıç</th><th scope="col">Son</th><th scope="col">Fark</th></tr></thead><tbody>${rows}</tbody></table></div><p class="aufHint2">Yeşil fark iyiye, kırmızı kötüye gidişi gösterir (konum, LCP, INP ve CLS'de düşüş iyidir). Ölçüm dönemleri aynı uzunlukta olmalı (ör. son 28 gün); mevsimsellik ve kampanyalar farkı etkileyebilir.</p>`}
 else h+=`<p>Henüz ölçüm yok. Denetim promptu bulgu dosyasında Search Console ve Core Web Vitals değerlerini (“metrics”) ister; erişim yoksa değerleri aşağıdan elle girebilirsiniz. İlk ölçüm başlangıç (baseline) olur, sonrakiler onunla karşılaştırılır.</p>`;
 h+=`<details class="mkHow"><summary>Ölçüm ekle (elle)</summary><div class="aufMet"><label>Tarih <input type="date" id="aufMd" value="${E(today())}"></label><label>Dönem <input type="text" id="aufMp" placeholder="ör. son 28 gün"></label>${MET.map(([k,t,u])=>`<label>${E(t)}${u?" ("+u+")":""} <input type="text" inputmode="decimal" id="aufM-${k}"></label>`).join("")}</div><div class="mkBtns"><button type="button" class="btn" onclick="AUF.addMet()">Ölçümü kaydet</button></div></details>`;
 if(M.some(r=>r.manual))h+=`<details class="mkHow"><summary>Elle girilen ölçümler (${M.filter(r=>r.manual).length})</summary><ul class="aufUrls">${R.map((r,i)=>r.manual?`<li>${E(r.d)}${r.m.per?" · "+E(r.m.per):""}: ${MET.filter(([k])=>r.m[k]!=null).map(([k,t,u,,,dg])=>E(t)+" "+fnum(r.m[k],dg)+(u?" "+u:"")).join(", ")} <button type="button" class="linkBtn" onclick="AUF.runDel(${i})">Sil</button></li>`:"").join("")}</ul></details>`;
 return h}
function promptsTab(){let L=list(),nO=L.filter(x=>x.st==="open").length,nF=L.filter(x=>x.st==="fixed").length;
 return `<h4>Düzeltme promptu</h4><p>İşaretlediğiniz bulgular (işaret yoksa bütün açık bulgular) tek prompta dönüşür; ilgili proje kararının kuralı da bulgunun altına yazılır. Claude düzeltmeden sonra <code>{"fixed": [...]}</code> biçiminde bir JSON verir; onu İçe aktar sekmesinden aktarınca bulgular “Düzeltildi” olur, sonraki denetimde doğrulanır.</p>
 <div class="aufChips" role="group" aria-label="Sıralama"><button type="button" class="aufChip${FL.order==="p"?" on":""}" aria-pressed="${FL.order==="p"}" onclick="AUF.order('p')">Önceliğe göre</button><button type="button" class="aufChip${FL.order==="qw"?" on":""}" aria-pressed="${FL.order==="qw"}" onclick="AUF.order('qw')">Hızlı kazanımlar önce</button></div>
 <div class="mkBtns"><button type="button" class="btn" onclick="AUF.selTop()">Açık P0–P1'leri işaretle</button><button type="button" class="btn" onclick="AUF.selQw()">Hızlı kazanımları işaretle</button><button type="button" class="btn" onclick="AUF.selNone()">İşaretleri kaldır</button></div>${fixBox(false)}
 <h4>Hızlı yeniden denetim promptu</h4><p>Tam denetim yerine yalnız ${nO} açık ve ${nF} düzeltildi işaretli bulguyu, robots.txt ve site haritasını ve Search Console'daki son değişiklikleri kontrol eder; yeni bulgu yalnız P0–P1 düzeyindeyse yazılır. Aylık bakım ve düzeltmelerin doğrulanması için tam denetimden daha az zaman ve kullanım harcar. Sonuç aynı bulgu dosyası biçimindedir.</p>
 <div class="mkBtns"><button type="button" class="btn dark" onclick="AUF.copy(this,'quick')">Hızlı yeniden denetim promptunu kopyala</button><button type="button" class="btn" onclick="AUF.dl('quick')">Promptu indir (.md)</button></div>
 <details class="mkHow" id="aufQPrev" ontoggle="AUF.prev(this,'quick')"><summary>Hızlı yeniden denetim promptunu önizle</summary><textarea class="mkPromptBox" readonly aria-label="Hızlı yeniden denetim promptu"></textarea></details>`}
function importTab(empty){let hint=jsonOn()||csvOn()?"":`<p class="aufHint">Bulgu dosyasının üretilmesi için ${auLink("au_format","Denetim Raporu Çıktıları")}'nda “Makine okunur bulgu listesi (JSON)” ya da “Bulgu tablosu (CSV)” seçili olmalı (puan ve ölçümler yalnız JSON'da gelir).</p>`,
 sel0=CSVTOOL||defTool(),st=Array.isArray(state.mk_st_tools)?state.mk_st_tools:[];
 return `<h4>Claude'un bulgu dosyası</h4><p>Denetim sonunda üretilen <code>${E(bname("bulgular.json"))}</code> ya da <code>${E(bname("bulgular.csv"))}</code> dosyası (seo-denetimi/ altında denetimin tarih-saat klasöründe). Dosya adındaki tarih denetim tarihi olarak kaydedilir; JSON puan ve ölçümleri de taşır.</p>${hint}<div class="mkBtns"><button type="button" class="btn${empty?" dark":""}" onclick="AUF.pick()">Bulgu dosyasını içe aktar (.json / .csv)</button></div><details class="mkHow"><summary>JSON'u yapıştırarak içe aktar</summary><textarea id="aufPaste" class="mkPromptBox" aria-label="Bulgu JSON'u" placeholder='{"findings": [{"id": "SEO-001", "title": "…", "priority": "P0", …}]}'></textarea><div class="mkBtns"><button type="button" class="btn" onclick="AUF.paste()">İçe aktar</button></div></details>
 <h4>SEO aracının site denetimi (CSV)</h4><p>Ahrefs, Semrush, Screaming Frog, SE Ranking ya da Sitebulb'ın site denetimindeki sorun listesini CSV olarak dışa aktarıp buraya verin: her sorun bir bulgu olur (öncelik aracın önem derecesinden, etkilenen adresler satırlardan), Claude'un bulgularıyla aynı listede takip edilir. Dosyada sorun adı sütunu olmalı (ör. “Issue”, “Issue Name”); sütun adları araçtan araca değişir, tanınmayan dosyada sütunlar listelenir. Aynı araçtan yeniden aktarınca aynı sorun aynı kimliği alır.</p>
 <div class="aufCsv"><label>Araç <select data-native onchange="AUF.csvTool(this.value)">${Object.keys(TOOLS).map(k=>`<option value="${k}"${k===sel0?" selected":""}>${E(TOOLS[k][0])}${st.includes(k)?" (projede seçili)":""}</option>`).join("")}</select></label><label class="aufChk"><input type="checkbox" ${CSVFULL?"checked":""} onchange="AUF.csvFull(this.checked)"> Tam rapor: bu araçtan önceden aktarılıp bu dosyada olmayan sorunlar düzelmiş (Doğrulandı) sayılsın</label></div>
 <div class="mkBtns"><button type="button" class="btn" onclick="AUF.csvPick()">CSV dosyasını içe aktar</button></div>
 ${empty?"":`<h4>Bulguları sil</h4><div class="mkBtns"><button type="button" class="btn aufDel" onclick="AUF.clear()">Bütün bulguları ve geçmişi sil</button></div>`}`}
function reportTab(L){let aud=has("au_audience")?(FI.au_audience.options.find(o=>o.value===state.au_audience)||{}).label:"";
 return `<p>Bulgulardan yöneticiye ya da müşteriye verilecek tek sayfalık bir rapor üretilir: özet sayılar ve puan, öncelikli bulgular, hızlı kazanımlar, 30 / 60 / 90 günlük yol haritası (sorumlu ve hedef tarihleriyle), denetimden denetime ilerleme ve başlangıç ölçümleriyle karşılaştırma. Sayfa kendi başına açılır (internet bağlantısı istemez); tarayıcının yazdır menüsünden PDF olarak kaydedilebilir.${aud?` Okuyucu: ${E(aud)} (${auLink("au_audience","Rapor Okuyucusu")}) — teknik okuyucuda bütün açık bulguların kanıtları ekte yer alır.`:""}</p>
 <div class="mkBtns"><button type="button" class="btn dark" onclick="AUF.report('open')">Rapor sayfasını aç (yazdır / PDF)</button><button type="button" class="btn" onclick="AUF.report('dl')">Rapor sayfasını indir (.html)</button><button type="button" class="btn" onclick="AUF.csv()">Bulguları CSV indir</button></div>
 <p class="aufHint2">Rapor kişisel veri içermez ama bulgu adresleri ve notlar olduğu gibi yazılır; paylaşmadan önce gözden geçirin.</p>`}
function box(){let L=list(),R=runs(),last=lastRun(),note=MSG?`<p class="aufMsg" role="status">${E(MSG)}</p>`:"";MSG="";
 if(!L.length&&!R.length)return `<section class="gCard auFind" id="auFind"><h3>Bulgu listesi</h3><p>Claude'un denetim sonunda ürettiği bulgu dosyasını (<code>…-bulgular.json</code> ya da <code>…-bulgular.csv</code>) ya da SEO aracınızın site denetimi CSV'sini buraya aktarın: her bulgunun durumunu (Açık, Düzeltildi, Doğrulandı, Kabul edildi), sorumlusunu ve hedef tarihini takip edersiniz; etki × çaba matrisiyle hızlı kazanımları görür, seçtiğiniz bulgular için düzeltme promptu alırsınız. Yeniden denetimde önceki bulgular prompta eklenir, düzelenler kendiliğinden “Doğrulandı” olur; puan ve ölçümler denetimden denetime karşılaştırılır.</p>${note}${importTab(true)}<details class="mkHow"><summary>Başlangıç ölçümlerini şimdi gir (isteğe bağlı)</summary>${progressTab()}</details></section>`;
 if(!TABS.some(t=>t[0]===TAB))TAB="list";
 let open=L.filter(x=>x.st==="open").length,nL=L.filter(late).length,
  tabs=`<div class="aufTabs" role="tablist" aria-label="Denetim bulguları">${TABS.map(([k,t])=>`<button type="button" role="tab" class="aufTab" data-auf-tab="${k}" aria-selected="${TAB===k}" tabindex="${TAB===k?0:-1}" onclick="AUF.tab('${k}')" onkeydown="AUF.tabKey(event)">${E(t)}</button>`).join("")}</div>`,
  body=TAB==="matrix"?matrixTab(L):TAB==="progress"?progressTab():TAB==="prompts"?promptsTab():TAB==="import"?importTab(false):TAB==="report"?reportTab(L):listTab(L);
 return `<section class="gCard auFind" id="auFind"><h3>Bulgu listesi</h3><p>${L.length} bulgu · ${open} açık${nL?` · <span class="aufLate">${nL} bulgunun hedef tarihi geçti</span>`:""}${last?` · son içe aktarma ${E(last.d)}${last.site?" · "+E(last.site):""}`:""}.</p>${note}${tabs}<div class="aufPanel" role="tabpanel" aria-label="${E((TABS.find(t=>t[0]===TAB)||TABS[0])[1])}">${body}</div></section>`}
AUF.tabKey=function(e){let k=TABS.findIndex(t=>t[0]===TAB),n=e.key==="ArrowRight"?k+1:e.key==="ArrowLeft"?k-1:e.key==="Home"?0:e.key==="End"?TABS.length-1:null;if(n==null)return;e.preventDefault();AUF.tab(TABS[(n+TABS.length)%TABS.length][0])};

/* 9 — rapor sayfası (kendi başına açılan HTML, yazdırılabilir) */
function reportHtml(){let L=list(),R=runs(),A=R.filter(r=>!r.manual),M=R.filter(r=>r.m),site=auSite()||"",brand=String(state.mk_brand_name||state.project_name||"").trim(),aud=has("au_audience")?state.au_audience:"mixed",t=today(),
 O=L.filter(x=>x.st==="open"),pc=p=>O.filter(x=>x.p===p).length,cF=L.filter(x=>x.st==="fixed").length,cV=L.filter(x=>x.st==="verified").length,cA=L.filter(x=>x.st==="accepted").length,
 sc=A.filter(r=>r.score!=null),s1=sc[0],s2=sc[sc.length-1],crit=O.filter(x=>x.p==="P0"||x.p==="P1"),qw=O.filter(QW).sort((a,b)=>qws(b)-qws(a)||pri(a.p)-pri(b.p)),last=lastRun(),
 own=x=>agName(ownerOf(x))||"Atanmamış",tbl=(H,rows)=>rows.length?`<table><thead><tr>${H.map(h=>`<th>${E(h)}</th>`).join("")}</tr></thead><tbody>${rows.join("")}</tbody></table>`:"",
 B=[["Gecikmiş (hedef tarihi geçmiş)",x=>dueOf(x)<t],["İlk 30 gün",x=>dueOf(x)>=t&&dueOf(x)<=addD(t,30)],["31–60 gün",x=>dueOf(x)>addD(t,30)&&dueOf(x)<=addD(t,60)],["61–90 gün",x=>dueOf(x)>addD(t,60)&&dueOf(x)<=addD(t,90)],["90 günden sonra",x=>dueOf(x)>addD(t,90)]];
 let summary=`${O.length} açık bulgu var${crit.length?`; bunlardan ${crit.length} tanesi öncelikli (P0–P1) ve önce ele alınmalı`:"; öncelikli (P0–P1) açık bulgu yok"}.${cF?` ${cF} bulgu düzeltildi, bir sonraki denetimde doğrulanacak.`:""}${cV?` ${cV} bulgunun düzeldiği doğrulandı.`:""}${qw.length?` Az emekle çok etki sağlayacak ${qw.length} hızlı kazanım var.`:""}${s1&&s2&&s1!==s2?` Genel puan ${nd(s1.score)} → ${nd(s2.score)}.`:s2?` Genel puan ${nd(s2.score)}.`:""}`;
 let met="";if(M.length){let rows=MET.map(([k,tt,u,dir,,dg])=>{let W=M.filter(r=>r.m[k]!=null);if(!W.length)return "";let a=W[0],b=W[W.length-1],d=W.length>1?b.m[k]-a.m[k]:null;return `<tr><td>${E(tt)}</td><td>${fnum(a.m[k],dg)}${u?" "+u:""} (${E(a.d)})</td><td>${W.length>1?fnum(b.m[k],dg)+(u?" "+u:"")+" ("+E(b.d)+")":"—"}</td><td class="${d==null||d===0?"":(d*dir>0?"up":"dn")}">${d==null?"—":(d>0?"+":"")+fnum(d,dg)}</td></tr>`}).filter(Boolean);met=tbl(["Ölçüm","Başlangıç","Son","Fark"],rows)}
 let prog=A.length?tbl(["Tarih","Kaynak","Yeni","Düzelen","Açık (P0 / P1 / P2 / P3)","Puan"],A.map(r=>`<tr><td>${E(r.d)}</td><td>${E(r.src||"Claude denetimi")}</td><td>${nd(r.add)}</td><td>${nd(r.res)}</td><td>${r.op?PR.map(p=>nn(r.op[p])).join(" / "):"—"}</td><td>${nd(r.score)}</td></tr>`)):"";
 let road=B.map(([nm,fn])=>{let X=O.filter(fn).sort((a,b)=>dueOf(a).localeCompare(dueOf(b))||pri(a.p)-pri(b.p));return X.length?`<h3>${E(nm)} <small>${X.length} bulgu</small></h3><ul>${X.slice(0,40).map(x=>`<li><b>${E(x.p)}</b> ${E(x.t)} <span class="m">— ${E(own(x))}, ${E(dueOf(x))}</span></li>`).join("")}${X.length>40?`<li class="m">… ${X.length-40} bulgu daha</li>`:""}</ul>`:""}).join("");
 let app=aud==="exec"?"":O.length?`<h2>Ek: bütün açık bulgular</h2>${O.map(x=>`<div class="f"><h3>${E(x.id)} · ${E(x.p)} · ${E(x.t)}</h3>${x.sec||x.chk?`<p class="m">${E([x.sec,x.chk,x.pt].filter(Boolean).join(" › "))}</p>`:""}${x.ev?`<p><b>Kanıt:</b> ${E(x.ev)}</p>`:""}${(x.urls||[]).length?`<p><b>Örnek adresler${x.n?` (${x.n})`:""}:</b> ${x.urls.slice(0,5).map(E).join(", ")}</p>`:""}${x.rec?`<p><b>Öneri:</b> ${E(x.rec)}</p>`:""}${x.ver?`<p><b>Doğrulama:</b> ${E(x.ver)}</p>`:""}</div>`).join("")}`:"";
 let css="*{box-sizing:border-box}body{font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:#16191d;margin:0;background:#f4f5f7;line-height:1.5}main{max-width:960px;margin:0 auto;padding:32px 28px;background:#fff}h1{font-size:26px;margin:0 0 4px}h2{font-size:18px;margin:28px 0 10px;padding-bottom:4px;border-bottom:2px solid #16191d}h3{font-size:15px;margin:16px 0 6px}h3 small,.m{color:#5b6470;font-weight:400}.k{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:16px 0}.k div{border:1px solid #e1e4e8;border-radius:10px;padding:10px 12px}.k b{display:block;font-size:24px}.k span{font-size:12.5px;color:#5b6470}.lead{font-size:15px}table{width:100%;border-collapse:collapse;font-size:13px;margin:6px 0 10px}th,td{text-align:left;border-bottom:1px solid #e6e8eb;padding:6px 8px;vertical-align:top}th{background:#f4f5f7}.up{color:#1f6b45;font-weight:600}.dn{color:#9b1c1c;font-weight:600}ul{padding-left:20px}li{margin:3px 0}.f{border:1px solid #e6e8eb;border-radius:8px;padding:8px 12px;margin:8px 0;break-inside:avoid}.f h3{margin:2px 0}.f p{margin:4px 0;font-size:13px;word-break:break-word}footer{margin-top:28px;font-size:12px;color:#5b6470}@media print{body{background:#fff}main{padding:0;max-width:none}h2{break-after:avoid}tr,li{break-inside:avoid}}@page{size:A4;margin:16mm}";
 return `<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>SEO denetim raporu — ${E(brand||site||"site")}</title><style>${css}<\/style><\/head><body><main>
<h1>SEO denetim raporu${brand?" — "+E(brand):""}</h1><p class="m">${site?E(site)+" · ":""}Rapor tarihi ${E(t)}${last?" · son denetim "+E(last.d):""}</p>
<div class="k"><div><b>${O.length}</b><span>açık bulgu</span></div><div><b>${pc("P0")+pc("P1")}</b><span>öncelikli açık (P0–P1)</span></div><div><b>${qw.length}</b><span>hızlı kazanım</span></div><div><b>${cF}</b><span>düzeltildi, doğrulama bekliyor</span></div><div><b>${cV}</b><span>düzeldiği doğrulandı</span></div>${s2?`<div><b>${nd(s2.score)}</b><span>genel puan${s1&&s1!==s2?` (ilk ${nd(s1.score)})`:""}</span></div>`:""}</div>
<h2>Özet</h2><p class="lead">${E(summary)}</p><p class="m">Açık bulgular önceliğe göre: P0 ${pc("P0")} · P1 ${pc("P1")} · P2 ${pc("P2")} · P3 ${pc("P3")}${cA?` · kabul edilen risk ${cA}`:""}.</p>
${crit.length?`<h2>Öncelikli bulgular</h2>${tbl(["Kimlik","Bulgu","Öncelik","Etki","Öneri","Sorumlu","Hedef tarih"],crit.map(x=>`<tr><td>${E(x.id)}</td><td>${E(x.t)}</td><td>${E(x.p)}</td><td>${E(x.imp||"—")}</td><td>${E(String(x.rec||"").slice(0,240))}</td><td>${E(own(x))}</td><td>${E(dueOf(x))}</td></tr>`))}`:""}
${qw.length?`<h2>Hızlı kazanımlar</h2><p class="m">Etkisi yüksek, çabası düşük bulgular — önce bunlarla başlamak az emekle görünür sonuç verir.</p><ul>${qw.slice(0,15).map(x=>`<li><b>${E(x.p)}</b> ${E(x.t)} <span class="m">— etki ${E(x.imp)}, çaba ${E(x.eff)}</span></li>`).join("")}</ul>`:""}
${road?`<h2>Yol haritası</h2><p class="m">Açık bulgular hedef tarihlerine göre (hedef tarih verilmemişse önceliğe göre önerilen tarih: P0 7, P1 14, P2 30, P3 60 gün).</p>${road}`:""}
${prog?`<h2>Denetimden denetime ilerleme</h2>${prog}`:""}
${met?`<h2>Ölçümler: başlangıç ve son durum</h2>${met}<p class="m">Yeşil fark iyiye, kırmızı kötüye gidişi gösterir. Ölçüm dönemleri aynı uzunlukta olmalı; mevsimsellik ve kampanyalar farkı etkileyebilir.</p>`:""}
${app}
<footer>Bu rapor Cortex Configurator ile, SEO denetim bulgularından üretildi. Puanlar yalnız aynı yöntemle yapılan denetimleri karşılaştırmaya yarar; arama motoru sıralaması için garanti değildir.</footer>
</main><\/body><\/html>`}

/* Yapılacaklar entegrasyonu (1): her bulgu 4. SEO Denetimi altında görev; işaretlenen bulgu Düzeltildi olur */
(window.TODO_EXT=window.TODO_EXT||[]).push(function(){let L=list();if(!L.length)return null;let s=SI[FSID]||SI.au_report;if(!s)return null;
 return {a:"audit",s,items:L.map(x=>{let ow=ownerOf(x),act=x.st==="open"||x.st==="fixed";return {k:"auf|"+x.id,t:x.id+" "+x.t,sum:[x.p,ST[x.st],ow?"sorumlu "+agName(ow):"",act?"hedef "+dueOf(x):""].filter(Boolean).join(" · "),r:x.rec||"",ag:ow?[ow]:[],done:x.st!=="open",dd:x.st!=="open"?(x.sd||""):"",due:x.st==="open"?dueOf(x):"",
  set(on){let D=data();if(!D||!D.items[x.id])return;let o=D.items[x.id];if(on){if(o.st==="open"){o.st="fixed";o.sd=today();delete o.reo}}else if(o.st!=="open"){o.st="open";o.sd=today()}},
  go(){AUF.open(x.id)}}})}});

/* bulgular ayrı menü maddesi: SEO Denetimi › Denetim Bulguları (au_findings, kararsız bölüm; 2026-12-03 kullanıcı isteği
   "bulgu takibini ayrı bir menü yap"). Denetim Raporu & Prompt'ta yalnız kısa özet ve bağlantı kalır. */
function linkBox(){let L=list(),c={};L.forEach(x=>{c[x.st]=(c[x.st]||0)+1});let nL=L.filter(late).length;
 let num=typeof window.secNum==="function"?window.secNum(FSID):"",nm=(SI[FSID]&&SI[FSID].name)||"Denetim Bulguları";
 return `<section class="gCard auFindLink" id="auFindLink"><h3>Denetim bulguları</h3><p>${L.length?`${L.length} bulgu · ${c.open||0} açık · ${c.fixed||0} düzeltildi · ${c.verified||0} doğrulandı${c.accepted?` · ${c.accepted} kabul edildi`:""}${nL?` · ${nL} bulgunun hedef tarihi geçti`:""}.`:"Henüz bulgu dosyası aktarılmadı."} Bulgu dosyasını ya da SEO aracının CSV'sini içe aktarma, durum, sorumlu ve hedef tarih takibi, etki × çaba matrisi, ilerleme ve ölçümler, düzeltme ve hızlı yeniden denetim promptları ve rapor sayfası ayrı bölümde.</p><div class="mkBtns"><button type="button" class="btn" onclick="goStep('${FSID}')">${num?E(num)+" ":""}${E(nm)} →</button></div></section>`}
const _box=auExportBox;window.auExportBox=function(){return _box.apply(this,arguments)+(SI[FSID]?linkBox():box())};
if(SI[FSID]&&typeof guideHtml==="function"){
 const _gh=guideHtml;guideHtml=function(s){let h=_gh.apply(this,arguments);if(s&&s.id===FSID&&!F.some(f=>f.section===FSID)){h=h.replace(/<div class="gStart">[\s\S]*?<div class="gBtns">[\s\S]*?<\/button><\/div><\/div>/,"");h=h.replace(/^(<div class="guide">)/,"$1"+box())}return h};
 if(typeof renderConfig==="function"){const _rc=renderConfig;renderConfig=function(){let r=_rc.apply(this,arguments);if(active===FSID&&typeof desc!=="undefined"&&desc)desc.textContent=SI[FSID].desc.replace(/\.\s*$/,"")+".";return r}}
}
const stgMiss=(what,then)=>FI.staging_url&&!shown(FI.staging_url)&&FI.environment?`${what} seçildi ama ${auLink("environment")} kararında test ortamı seçili olmadığı için Ortak Bilgiler › Test Adresi girilemiyor; ${then}.`:`${what} seçildi ama ${auLink("staging_url","Ortak Bilgiler › Test Adresi")} boş; ${then}.`;
const _iss=auIssues;window.auIssues=function(){let I=_iss.apply(this,arguments),pp=purpose();
 if(pp==="prelaunch"&&!own())I.push(`Yayın öncesi denetim seçildi ama ${auLink("au_site","Denetlenecek Site")} “Başka bir site”; test adresi yalnız bu projenin sitesi için kullanılır.`);
 else if(pp==="prelaunch"&&!vis("staging_url"))I.push(stgMiss("Yayın öncesi denetim","denetim canlı adreste yapılır"));
 if(pp==="migration"&&!has("au_old_urls"))I.push(`Site taşıma denetimi seçildi ama ${auLink("au_old_urls")} boş; Claude eski adresleri eski site haritası, Search Console ve web arşivinden bulmaya çalışır.`);
 if(sel("au_crawl_checks","staging")&&!vis("staging_url"))I.push(stgMiss("Test ortamı kontrolü","Claude yaygın alt alan adlarını dener"));
 if(sel("au_crawl_checks","alt_domains")&&!vis("oc_domains"))I.push(`Ek alan adları kontrolü seçildi ama ${auLink("oc_domains","Ortak Bilgiler › Ek Alan Adları")} boş; Claude yalnız bulabildiği alan adlarını kontrol eder.`);
 if(data()&&list().length&&!jsonOn()&&!csvOn())I.push(`Önceki bulgular takip ediliyor ama ${auLink("au_format","Denetim Raporu Çıktıları")}'nda JSON ya da CSV seçili değil; yeniden denetimin sonucu bulgu dosyası olmadan içe aktarılamaz (promptta bulgu dosyası yine istenir).`);
 return I};
/* 8 — şablon örneklemesi: Sayfa Kapsamı "şablon örnekleri" iken Proje › Sayfa Türleri prompta yazılır */
function pageTypes(){let f=FI.page_types;if(!own()||!f||!window.FT||!vis("page_types"))return [];try{return FT.rxRows(f).filter(r=>r.kind!=="panel"&&r.kind!=="email").map(r=>cut(r.name,80)).filter(Boolean)}catch(e){return []}}
const _pr=auPrompt;window.auPrompt=function(){let t=_pr.apply(this,arguments),ins=(mark,txt)=>{let k=t.indexOf(mark);t=k<0?t+txt:t.slice(0,k)+txt+t.slice(k)};
 t=t.split("<marka>").join(brandSlug());
 {let ck=sel("au_format","checklist"),o=(FI.au_format.options||[]).find(o=>o.value==="checklist");
  t=t.replace(/\n- Denetim çıktı(?:ları|sı): [^\n]*(?:\n   - [^\n]*)*/,"\n- Denetim çıktıları: her denetimde beş dosya — ayrıntılı rapor (Markdown), rapor sayfası (HTML), yönetici özeti, bulgu tablosu (CSV) ve bulgu dosyası (JSON); klasörü, adları ve yapıları RAPOR DOSYALARI bölümünde."+(ck&&o&&o.ruleDetail?"\n   - Ek çıktı: "+o.ruleDetail:""))}
 t=t.split("Ham çıktıları ve raporu seo-denetimi/ klasörüne kaydet").join("Ham çıktıları ve raporu bu denetimin klasörüne kaydet (seo-denetimi/<tarih-saat>/ — RAPOR DOSYALARI)");
 /* ana betiğin kısa "Rapor yapısı" listesinin yerine dosya adları ve başlık / bölüm yapısı (RAPOR DOSYALARI) */
 let prevOn=list().some(x=>x.st==="open"||x.st==="fixed");t=t.replace(/\n- Rapor yapısı:(\n   \d+\. [^\n]*)+/,"\n- Dosya adları, başlıklar ve bölümler: RAPOR DOSYALARI bölümündeki gibi.");
 ins(t.includes("\n\nEK NOTLAR VE BİLİNEN SORUNLAR")?"\n\nEK NOTLAR VE BİLİNEN SORUNLAR":"\n\nBAŞLAMADAN ÖNCE",filesBlock(prevOn));
 let ctx=[];if((purpose()==="prelaunch"||sel("au_crawl_checks","staging"))&&own()&&vis("staging_url"))ctx.push("- Test adresi (Ortak Bilgiler › Test Adresi): "+val("staging_url"));
 if((purpose()==="migration"||sel("au_crawl_checks","alt_domains"))&&own()&&vis("oc_domains"))ctx.push("- Ek alan adları (Ortak Bilgiler › Ek Alan Adları; “alan adı | rol | hedef | not”):\n"+val("oc_domains").split(/\r?\n/).map(x=>x.trim()).filter(Boolean).map(x=>"   - "+x).join("\n"));
 if(ctx.length)ins(t.includes("\n\nSİTE HAKKINDA BİLİNENLER")?"\n\nSİTE HAKKINDA BİLİNENLER":"\n\nÇALIŞMA KURALLARI","\n"+ctx.join("\n"));
 if(has("au_pages")&&state.au_pages==="templates"){let P=pageTypes();if(P.length){let o=(FI.au_pages.options||[]).find(o=>o.value==="templates"),det=o&&o.ruleDetail||"",k=det?t.indexOf(det):-1,
  add=` Projede tanımlı sayfa türleri (Proje › Sayfa Türleri): ${P.join(", ")}. Her türden en az bir (mümkünse 2–3) örnek sayfa seç; listede olmayan bir sayfa türü sitede varsa onu da ekle.`+(jsonOn()||csvOn()||list().some(x=>x.st==="open"||x.st==="fixed")?" Bulgu dosyasında her bulgunun “page_type” alanına bu adlardan birini (site genelindeyse “Site geneli”) yaz.":"");
  if(k>=0)t=t.slice(0,k+det.length)+add+t.slice(k+det.length);else ins("\n\nÇALIŞMA KURALLARI","\n- Sayfa türü örneklemesi:"+add)}}
  let L=list().filter(x=>x.st==="open"||x.st==="fixed"),blk="";
 if(L.length){let last=lastAudit();
  blk+="\n\nÖNCEKİ DENETİMİN BULGULARI (YENİDEN DOĞRULA)\nBu site daha önce denetlendi"+(last?" (son bulgu dosyası: "+last.d+")":"")+". Aşağıdaki bulguları yeniden kontrol et: düzelmişse bulgu dosyasında aynı kimlikle \"status\": \"resolved\" yaz; sürüyorsa aynı kimlikle \"status\": \"open\" yaz ve kanıtı güncelle. Yeni bulgulara "+nextId()+" kimliğinden devam et; raporda “Önceki bulguların durumu” başlıklı bir tablo ver.\n"+L.slice(0,150).map(x=>`- ${x.id} [${x.p}] ${x.t} — durum: ${ST[x.st]}${x.sd?" ("+x.sd+")":""}${(x.urls||[])[0]?" — örnek: "+x.urls[0]:""}`).join("\n")+(L.length>150?`\n- … ${L.length-150} bulgu daha (bulgu dosyasındaki bütün açık kimlikleri kontrol et)`:"")}
 if(jsonOn()||L.length)blk+="\n\nBULGU DOSYASI (JSON)\nRaporla birlikte "+fname("bulgular.json")+" dosyasını üret (adı RAPOR DOSYALARI bölümündeki biçimde; Claude Code dışında çalışıyorsan dosya içeriğini ayrı bir kod bloğunda ver). Cortex Configurator bu dosyayı içe aktarıp bulguları takip eder; alan adlarını değiştirme:\n"+schemaText();
 if(blk)ins("\n\nBAŞLAMADAN ÖNCE",blk);
 return t};
/* beş zorunlu çıktı kartta işaretli ve kilitli; tıklama seçimi değiştirmez */
if(typeof setv==="function"){const _sv=setv;setv=function(id,v){if(id==="au_format"&&ALW.includes(v))return;return _sv.apply(this,arguments)}}
function alwDeco(){let el=document.querySelector('.field[data-field-id="au_format"]'),f=FI.au_format;if(!el||!f)return;let os=[...el.querySelectorAll(":scope>.options>.option")];
 opts(f).forEach((o,i)=>{let c=os[i];if(!c||!ALW.includes(o.value))return;c.classList.add("selected","aufAlw");c.setAttribute("aria-disabled","true");let t=c.querySelector(".tick");if(t)t.textContent="✓";if(!c.querySelector(".aufAlwNote"))c.insertAdjacentHTML("beforeend",`<small class="aufAlwNote">Her denetimde üretilir — kaldırılamaz.</small>`)})}
["renderFields","refreshField"].forEach(n=>{if(typeof window[n]==="function"){const _f=window[n];window[n]=function(){let r=_f.apply(this,arguments);try{alwDeco()}catch(e){}return r}}});
window.auQuickPrompt=quickPrompt;window.auReportHtml=reportHtml;
/* test kancası */
window.AUF_T={importText,importCsv:(t,n)=>csvAny(new TextEncoder().encode(t).buffer,n),brandSlug,filesBlock,list,runs,fixPrompt,quickPrompt,reportHtml,defOwn,dueOf,secId,decIds};
})();
