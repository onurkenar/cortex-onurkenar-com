/* 13.10 Meta Ads — hedef kitle / lead / ön koşul, kampanya + reklam seti + bütçe, kreatif ve rakip reklam kaydı (2026-11-15).
   Kullanıcı kararları: tam kapsam (persona + lead yeri dahil); kreatif taslakları hem ürün / hizmetlerden (13.2) hem sosyal
   paylaşımlardan (13.4); ekler bütçe + hedef lead maliyeti (öğrenme eşiği), ön koşul durum takibi, reklam önizlemesi, rakip reklam
   kaydı; kampanya adı Önek_Amaç_Konu_YYYYAA_v01. Bölüm ip_meta, dört alan (hepsi type "records", showIf mk_ads_channels ∋ meta):
   ip_meta_base  = {personalar ("Persona | Tanım | Mesaj"), leadYeri ("Yer | Rol | Not"), kitle ("Ayar | Değer"), ok: {pixel: {d, n}}, hedefLead}
   ip_meta_camps = {K-01: {amac (Kampanya Amaçları değeri), konu, ad, surum, sayfa, pay, gerekce, s: {S-01-1: {ad, kitle, pay}}}}
   ip_meta_kr    = {KR-01: {ad, kampanya, urun, post, aci, birincil, baslik, aciklama, buton, gorsel, olcu}}
   ip_meta_rival = {R-01: {rakip, platform, bicim, mesaj, cta, ilk, son, url, not}} (ayrıca showIf mk_meta_rival)
   Aktarım meta.{personalar, leadYeri, kitleAyarlari, onkosul, kampanyalar[{ad, amac, pay, sayfa, setler, setPay}], butce.dagilim /
   hedefLead, kreatifler[{kod, ad, birincil, baslik, aciklama, buton, gorsel}], ekPaneller (rakip reklam kaydı tablosu)} (KILAVUZ 18 ·
   Meta Ads). Persona kartları bağlantısı (2026-12-14, kullanıcı isteği: "Persona kartlarını Meta Ads personalarıyla bağla"): Personalar
   kutusunun altında Pazarlama › Hedef Kitle › Kitle Notları ve Persona Açıklaması kartlarının özeti (perMetaHtml: kartlardaki ve
   burada olmayan personalar, kartlarda olmayanlar) ve "Persona kartlarından al" (data-perpull: kart başına "Ad | Tanım (yoksa
   Sorun) | Ana mesaj"; aynı adlı satırın yalnız boş hücreleri doldurulur, olmayan persona eklenir, var olan satır silinmez).
   Kaynak docs/v26/v26-meta-ads.{js,css} → docs/v26/meta_ads_ekle.py (docs/v26/v26-meta.js Pazarlama › Meta Servisleri modülüdür, ayrı) */
(function(){
const FB="ip_meta_base",FC="ip_meta_camps",FK="ip_meta_kr",FR="ip_meta_rival";
if(!FI[FB]||!FI[FC]||!FI[FK]||!window.REC||!window.BL)return;
const BL=window.BL,OPEN=new Set(),SOPEN=new Set();
const sv=id=>{let f=FI[id];return f&&shown(f)?state[id]:undefined};
const clean=s=>String(s||"").replace(/\s*\(önerilen\)/g,"").trim();
const lines=s=>String(s||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
const cells=x=>x.split("|").map(y=>y.trim());
const len=s=>[...String(s||"")].length;
const uniq=a=>{let s=new Set;return a.filter(x=>{let k=String(x).toLocaleLowerCase("tr");if(!x||s.has(k))return false;s.add(k);return true})};
const first=s=>{let m=String(s||"").match(/^[^.!?]*[.!?]/);return (m?m[0]:String(s||"")).trim()};
const num=v=>{let n=parseFloat(String(v??"").replace(/\./g,"").replace(",","."));return isFinite(n)?n:0};
const pct=v=>parseFloat(String(v??"").replace(",","."))||0;
const DRE=/^\d{4}-\d{2}-\d{2}$/;
const OBJ={instant_form:["Lead","AnlikForm"],website:["Lead","WebForm"],messages:["Messages","Mesaj"],traffic:["Traffic","Trafik"],video:["Video","Video"],retargeting:["Retargeting","Ziyaretciler"],catalog:["Sales","Katalog"]};
const BTN=["Teklif Al","Daha Fazla Bilgi Al","Kaydol","Bize Ulaşın","Şimdi Ara","Mesaj Gönder","WhatsApp Mesajı Gönder","İndir","Şimdi Başvur","Rezervasyon Yap","Alışveriş Yap"];
const CTA2BTN={quote:"Teklif Al",info:"Daha Fazla Bilgi Al",consult:"Bize Ulaşın",discovery:"Rezervasyon Yap",demo:"Kaydol",booking:"Rezervasyon Yap",register:"Kaydol",form:"Şimdi Başvur",download:"İndir",contact:"Bize Ulaşın",call:"Şimdi Ara",whatsapp:"WhatsApp Mesajı Gönder",apply:"Şimdi Başvur"};
const ANG={fayda:"Fayda",sorun:"Sorun → çözüm",kanit:"Sosyal kanıt",post:"Paylaşımdan"};
const OLCU={p45:["4:5 görsel","r45"],sq:["1:1 görsel","r11"],v916:["9:16 video","r916"],carousel:["Carousel (1:1)","r11"],v45:["4:5 / 1:1 akış videosu","r45"],collection:["Koleksiyon","r11"]};
const DUR=["Yapılacak","Kontrol","Hazır","Gerekmez"];
const st=k=>{let v=state[k];return v&&typeof v==="object"&&!Array.isArray(v)?v:{}};
const opt=(fid)=>{let v=sv(fid),f=FI[fid];return Array.isArray(v)?v.map(x=>[x,clean(lab(f,x))]):[]};
function brand(){return String(state.mk_brand_name||state.project_name||"Marka").trim()||"Marka"}
function ctaLab(){return clean(lab(FI.oc_cta_primary,state.oc_cta_primary))||"Teklif Alın"}
const now=()=>"Hemen "+ctaLab().toLocaleLowerCase("tr")+".";
function rivals(){return lines(state.oc_competitors).map(x=>cells(x)[0]).filter(Boolean)}
function items(){return typeof window.prItems==="function"?window.prItems():[]}
function asc(s){return String(s||"").replace(/[çÇğĞıİöÖşŞüÜ]/g,c=>({ç:"c",Ç:"C",ğ:"g",Ğ:"G",ı:"i",İ:"I",ö:"o",Ö:"O",ş:"s",Ş:"S",ü:"u",Ü:"U"})[c])}
function suggest(r){let p=String(mkT("mk_prefix")||"ONEK").toUpperCase(),d=String(mkT("mk_period_start")||""),ym=/^\d{4}-\d{2}/.test(d)?d.slice(0,4)+d.slice(5,7):"YYYYAA",o=OBJ[r.amac]||["Lead","Genel"],k=asc(r.konu||o[1]).split(/[^A-Za-z0-9]+/).filter(Boolean).map(w=>w[0].toUpperCase()+w.slice(1)).join("")||o[1],v=/^v\d+$/i.test(r.surum||"")?r.surum.toLowerCase():"v01";return `${p}_${o[0]}_${k}_${ym}_${v}`}
const cname=r=>String(r.ad||"").trim()||suggest(r);
/* biçim */
const q=k=>`data-r='${E(JSON.stringify(k))}'`;
function inp(f,k,p,label,kind,val,meter,ph){let a=`data-f="${f}" data-m="${E(p)}" ${q(k)} aria-label="${E(label)}"`,ctl=kind==="text"?`<input class="control" type="text" ${a} value="${E(val||"")}" placeholder="${E(ph||"")}" autocomplete="off">`:`<textarea class="control" rows="${kind==="area"?4:4}" ${a} placeholder="${E(ph||"")}">${E(val||"")}</textarea>`;
 return `<label class="prF"><span>${E(label)}</span>${ctl}${meter||""}</label>`}
function sel(f,k,p,label,opts,val,empty){return `<label class="prF"><span>${E(label)}</span><select class="control" data-native data-f="${f}" data-m="${E(p)}" ${q(k)} aria-label="${E(label)}">${empty!==false?`<option value="">${E(empty||"Seçin")}</option>`:""}${opts.map(([v,t])=>`<option value="${E(v)}"${v===val?" selected":""}>${E(t)}</option>`).join("")}</select></label>`}
const sec=(t,x)=>`<fieldset class="prSec"><legend>${E(t)}</legend>${x}</fieldset>`;
const mtr=(v,mx,extra)=>`<small class="prMeter${len(v)>mx?" bad":v?" ok":""}">${len(v)} / en çok ${mx}${extra||""}</small>`;
const bmtr=v=>`<small class="prMeter${len(v)>125?" warn":v?" ok":""}">${len(v)} karakter · ilk 125 karakter “Daha fazla”dan önce görünür${len(v)>125?" — ana mesaj ilk 125 karakterde olmalı":""}</small>`;
function shell(f,cls,inner,head){return `<div class="field" data-field-id="${f.id}"><h2>${E(f.label)}</h2><div class="explain">${E(f.explanation)}</div><div class="prBox maBox ${cls}">${head||""}${inner}</div>${rule(f)?`<div class="rule"><b>BU SEÇİMDEN OLUŞAN KURAL</b>${E(rule(f))}</div>`:""}</div>`}
function commit(fid,key,redraw){let S=st(key);if(Object.keys(S).length)state[key]=S;else delete state[key];faAuto(fid);save();renderRules();renderProgress();if(redraw)refreshField(fid)}
/* ---------- 1) Hedef kitle, lead yeri, ön koşullar ---------- */
function leadSuggest(){let L=[],O=sv("mk_meta_objectives")||[],u=String(state.oc_cta_url||"/iletisim");
 if(O.includes("website"))L.push(`Site formu (${u}) | Birincil | Formda aydınlatma metni bağlantısı ve ayrı, işaretsiz ticari ileti onayı; Lead olayı yalnız başarılı gönderimde.`);
 if(O.includes("instant_form"))L.push(`Anlık form (Instant Form) | ${O.includes("website")?"İkincil, test":"Birincil"} | Telefonda doldurması kolay; nitelik için ${(sv("mk_meta_form")||[]).includes("questions")?"özel sorular":"nitelendirme soruları"} ve ${(sv("mk_meta_form")||[]).includes("high_intent")?"yüksek niyet inceleme ekranı":"inceleme ekranı"} kullanılır.`);
 if(O.includes("messages"))L.push("WhatsApp / Messenger | Mesajlaşma | Mesaj alabilen numara ve yanıt sorumlusu belirlenmeden kampanya açılmaz.");return L.join("\n")}
function perCards(){if(typeof window.perList!=="function"||!FI.mk_audience||!shown(FI.mk_audience))return null;
 return window.perList().map((r,i)=>({ad:perClean(r.ad)||"Persona "+(i+1),tanim:perClean(r.tanim)||perClean(r.sorun),mesaj:perClean(r.mesaj)}))}
function perMetaHtml(B){let C=perCards();if(!C)return"";let a=FI.mk_audience,go=`<button type="button" class="linkBtn" data-v26="view" onclick="goToField('${a.section}','mk_audience')">Persona kartlarına git →</button>`;
 if(!C.length)return `<div class="maPer"><span>Pazarlama › Hedef Kitle › Kitle Notları ve Persona Açıklaması'nda henüz persona kartı yok.</span>${go}</div>`;
 let M=lines(B.personalar).map(x=>cells(x)[0]).filter(Boolean),Mn=M.map(norm),Cn=C.map(x=>norm(x.ad)),miss=C.filter(x=>!Mn.includes(norm(x.ad))).map(x=>x.ad),extra=M.filter(x=>!Cn.includes(norm(x)));
 return `<div class="maPer${miss.length?" maPerWarn":""}"><span>Persona kartları (Pazarlama › Hedef Kitle): <b>${E(C.map(x=>x.ad).join(", "))}</b>.${miss.length?` Burada olmayan: ${E(miss.join(", "))}.`:" Hepsi burada."}${extra.length?` Kartlarda olmayan: ${E(extra.join(", "))}.`:""}</span><button type="button" class="prAdd" data-perpull>Persona kartlarından al</button>${go}</div>`}
function perPull(){let C=perCards()||[],B=st(FB),L=lines(B.personalar).map(cells);if(!C.length)return 0;let n=0;
 C.forEach(c=>{let r=L.find(x=>norm(x[0]||"")===norm(c.ad));if(r){if(!r[1]&&c.tanim){r[1]=c.tanim;n++}if(!r[2]&&c.mesaj){while(r.length<2)r.push("");r[2]=c.mesaj;n++}}else{L.push([c.ad,c.tanim,c.mesaj]);n++}});
 B.personalar=L.map(r=>{let x=r.slice();while(x.length&&!x[x.length-1])x.pop();return x.join(" | ")}).join("\n");if(!B.personalar)delete B.personalar;state[FB]=B;return n}
function baseBox(f){let B=st(FB),P=opt("mk_meta_prereq"),ok=B.ok||{},k="b";
 let pr=P.length?`<div class="maOk">${P.map(([v,l])=>{let o=ok[v]||{};return `<div class="maOkR"><span>${E(l)}</span><select class="control" data-native data-f="${FB}" data-ok="${E(v)}" data-okp="d" aria-label="${E(l)} — durum">${DUR.map(d=>`<option${(o.d||"Yapılacak")===d?" selected":""}>${E(d)}</option>`).join("")}</select><input class="control" type="text" data-f="${FB}" data-ok="${E(v)}" data-okp="n" value="${E(o.n||"")}" placeholder="Not" aria-label="${E(l)} — not"></div>`}).join("")}</div>`:`<p class="prHint">Meta › Meta Ads › Ön Koşullar seçilmemiş.</p>`;
 let a=inp(FB,k,"personalar","Personalar (her satıra: Persona | Tanım | Mesaj)","lines",B.personalar,"","KOBİ sahibi | 10–49 çalışan, süreçleri elle yürütür | “Tek rapor, 24 saatte dönüş”")+perMetaHtml(B)+inp(FB,k,"kitle","Kitle ayarları (her satıra: Ayar | Değer)","lines",B.kitle,"","Konum | İstanbul + 40 km")+
  inp(FB,k,"leadYeri","Lead nerede toplanır? (her satıra: Yer | Rol | Not)","lines",B.leadYeri,"")+(B.leadYeri?"":`<div class="blAct"><button type="button" class="prAdd" data-lead>Kampanya amaçlarından öner</button></div>`);
 let open=P.filter(([v])=>!["Hazır","Gerekmez"].includes((ok[v]||{}).d||"Yapılacak")).length;
 return shell(f,"maBase",sec("Hedef kitle ve lead",a)+sec(`Yayın öncesi ön koşullar (${P.length} madde · ${open} açık)`,pr))}
function baseRule(){let B=st(FB),P=opt("mk_meta_prereq"),ok=B.ok||{},pe=lines(B.personalar).map(x=>cells(x)[0]),ly=lines(B.leadYeri).map(x=>cells(x)[0]),op=P.filter(([v])=>!["Hazır","Gerekmez"].includes((ok[v]||{}).d||"Yapılacak")).map(x=>x[1]);
 return `Meta Ads hedef kitle ve lead: ${pe.length?`personalar ${pe.join(", ")}`:"persona yok"}${ly.length?`; lead yeri: ${ly.join(", ")}`:""}.${P.length?` Ön koşullar: ${P.length-op.length}/${P.length} hazır${op.length?` (açık: ${op.join(", ")})`:""}; açık ön koşul kapanmadan kampanya yayına alınmaz.`:""}`}
window.REC[FB]={isset:()=>{let B=st(FB);return !!(B.personalar||B.leadYeri||B.kitle||Object.keys(B.ok||{}).length)},rule:baseRule,sum:()=>{let n=lines(st(FB).personalar).length;return n?n+" persona":""},box:baseBox,
 closed:`<section class="gCard"><h3>Bu alt menü şu an kapalı</h3><p>Meta Ads, Pazarlama › Reklam Ortak Kuralları › Reklam Kanalları'nda Meta Ads seçiliyken kullanılır.</p><p><button type="button" class="btn dark" onclick="goToField('mk_ads','mk_ads_channels')">Kararı aç →</button></p></section>`};
/* ---------- 2) Kampanyalar, setler, bütçe ---------- */
function budget(){return mkNum("mk_meta_budget")||0}
function cpl(){return num(st(FB).hedefLead)}
function setRows(){let S=st(FC),T=budget(),C=cpl(),o=[];sortK(S).forEach(id=>{let r=S[id],cp=pct(r.pay),ss=Object.keys(r.s||{}),sp=ss.map(s=>pct(r.s[s].pay)),has=sp.some(Boolean);
 (ss.length?ss:[null]).forEach((s,i)=>{let share=ss.length?(has?cp*sp[i]/100:cp/ss.length):cp,ay=T*share/100,lead=C&&ay?ay/C:null;o.push({id,s,ad:cname(r)+(s?" · "+(r.s[s].ad||s):""),share,ay,gun:ay/30,lead,hafta:lead!=null?lead/30*7:null,ger:r.gerekce||""})})});return o}
function budgetHtml(){let T=budget(),C=cpl(),R=setRows(),tp=Object.values(st(FC)).reduce((a,r)=>a+pct(r.pay),0),f=n=>Math.round(n).toLocaleString("tr-TR");
 let tb=R.length?`<div class="tw maTw"><table><tr><th>Kampanya · set</th><th>Pay</th><th>Aylık</th><th>Günlük</th><th>Lead / ay</th><th>Öğrenme</th></tr>${R.map(x=>`<tr><td>${E(x.ad)}</td><td>%${Math.round(x.share*10)/10}</td><td>${T?f(x.ay)+" TL":"—"}</td><td>${T?f(x.gun)+" TL":"—"}</td><td>${x.lead!=null?f(x.lead):"—"}</td><td>${x.hafta==null?"—":x.hafta>=50?`<span class="prPct ok">çıkar</span>`:`<span class="prPct">sınırlı (${f(x.hafta)}/hafta)</span>`}</td></tr>`).join("")}</table></div>`:"";
 return `<div class="blGrid"><label class="prF"><span>Hedef lead maliyeti (CPL, TL)</span><input class="control" type="text" data-f="${FB}" data-m="hedefLead" ${q("b")} value="${E(st(FB).hedefLead||"")}" placeholder="örn. 400" aria-label="Hedef lead maliyeti"></label><p class="prHint">Aylık bütçe: ${T?f(T)+" TL (Meta › Meta Ads)":"Meta › Meta Ads › Aylık Bütçe boş"} · kampanya payları toplamı <b class="${tp&&Math.round(tp)!==100?"maBad":""}">%${Math.round(tp*10)/10}</b>.${C?` Bir reklam setinin öğrenmeden çıkması için haftada ≈ 50 lead gerekir: set başına aylık ≈ ${f(50/7*C*30)} TL (şablonun hesabıyla, ay 30 gün).`:""}</p></div>${tb}`}
function sortK(S){return Object.keys(S).sort((a,b)=>(+((a.match(/\d+/)||[0])[0]))-(+((b.match(/\d+/)||[0])[0]))||(a<b?-1:1))}
function sForm(cid,sid,s){let k=[cid,sid];return `<div class="blGrid">${inp(FC,k,"ad","Set adı","text",s.ad)}${sel(FC,k,"kitle","Kitle",opt("mk_meta_audience"),s.kitle,"Seçin")}</div><div class="blGrid">${inp(FC,k,"pay","Kampanya içi pay (%)","text",s.pay,"","örn. 50")}<div class="blAct"><button type="button" class="prAdd blDelRec" data-sdel ${q(k)}>Seti sil</button></div></div>`}
function cForm(id,r){let k=id,O=uniq((opt("mk_meta_objectives").map(x=>x[0])).concat(r.amac?[r.amac]:[])).map(v=>[v,clean(lab(FI.mk_meta_objectives,v))]),S=r.s||{};
 let a=`<div class="blGrid">${sel(FC,k,"amac","Kampanya amacı",O,r.amac,"Seçin")}${inp(FC,k,"konu","Konu (ada girer)","text",r.konu,"",(OBJ[r.amac]||[0,"Genel"])[1])}</div><div class="blGrid">${inp(FC,k,"ad","Kampanya adı (boşsa önerilen)","text",r.ad,`<small class="prMeter">Önerilen: <code class="maSug">${E(suggest(r))}</code></small>`,suggest(r))}${inp(FC,k,"surum","Sürüm","text",r.surum,"","v01")}</div>`+
  `<div class="blGrid">${inp(FC,k,"sayfa","Açılış (sayfa / form)","text",r.sayfa,"","/iletisim ya da Anlık form")}${inp(FC,k,"pay","Bütçe payı (%)","text",r.pay,"","örn. 60")}</div>`+inp(FC,k,"gerekce","Bütçe gerekçesi","text",r.gerekce);
 let sl=Object.keys(S).map(sid=>`<details class="prRec maS" data-sid="${E(sid)}"${SOPEN.has(sid)?" open":""}><summary><span class="prPath">${E(sid)}</span><span class="prName">${E(S[sid].ad||"Adsız set")}</span>${S[sid].pay?`<span class="prChip">%${E(S[sid].pay)}</span>`:""}</summary><div class="prBody">${SOPEN.has(sid)?sForm(id,sid,S[sid]):""}</div></details>`).join("");
 return sec("Kampanya",a)+sec(`Reklam setleri (${Object.keys(S).length})`,`<div class="prList">${sl}</div><div class="blAct"><button type="button" class="prAdd" data-sadd ${q(id)}>+ Set ekle</button></div>`)+`<div class="blAct"><button type="button" class="prAdd blDelRec" data-del ${q(id)}>Kampanyayı sil</button></div>`}
function cHead(id,r){let n=Object.keys(r.s||{}).length;return `<span class="prPath">${E(id)}</span><span class="prChip">${E(clean(lab(FI.mk_meta_objectives,r.amac))||"Amaç yok")}</span><span class="prName">${E(cname(r))}</span><span class="prChip">${n} set</span>${r.pay?`<span class="prChip">%${E(r.pay)}</span>`:""}`}
function campBox(f){let S=st(FC),ids=sortK(S);
 let rows=ids.map(id=>`<details class="prRec" data-cid="${E(id)}"${OPEN.has(id)?" open":""}><summary>${cHead(id,S[id])}</summary><div class="prBody">${OPEN.has(id)?cForm(id,S[id]):""}</div></details>`).join("");
 let head=`<div class="prHead"><p><b>${ids.length}</b> kampanya · amaçlar: ${E(opt("mk_meta_objectives").map(x=>x[1]).join(", ")||"seçilmedi")}.</p><div class="blAct"><button type="button" class="prAdd" data-add>+ Kampanya ekle</button><button type="button" class="prAdd" data-cderive>Kararlardan kampanya kur</button></div></div><p class="prHint maMsg" aria-live="polite"></p>`;
 return shell(f,"maCamp",(ids.length?`<div class="prList">${rows}</div>`:`<p class="prEmpty">Henüz kampanya yok. “Kararlardan kampanya kur” Kampanya Amaçları ve Kitle kararlarından kampanya ve setleri kurar.</p>`)+sec("Bütçe ve öğrenme",`<div class="maBud">${budgetHtml()}</div>`),head)}
function campRule(){let S=st(FC),ids=sortK(S),ns=ids.reduce((a,i)=>a+Object.keys(S[i].s||{}).length,0),C=cpl();
 return `Meta Ads kampanyaları: ${ids.length} kampanya, ${ns} reklam seti${ids.length?` — ${ids.slice(0,6).map(i=>cname(S[i])+(S[i].pay?` (%${S[i].pay})`:"")).join(", ")}`:""}. Kampanya adları Önek_Amaç_Konu_YYYYAA_v01 kalıbındadır; kreatif yenilendikçe sürüm eki artırılır.${C?` Hedef lead maliyeti ${C.toLocaleString("tr-TR")} TL; bir reklam seti öğrenmeden çıkmak için haftada yaklaşık 50 lead almalıdır, bütçe buna yetmiyorsa set sayısı azaltılır.`:""}`}
window.REC[FC]={isset:()=>Object.keys(st(FC)).length>0,rule:campRule,sum:()=>{let n=Object.keys(st(FC)).length;return n?n+" kampanya":""},box:campBox};
function cDerive(){let O=sv("mk_meta_objectives")||[];if(!O.length)return "Önce Meta › Meta Ads › Kampanya Amaçları'nı seçin.";let S=st(FC),Au=sv("mk_meta_audience")||[],made=0,u=String(state.oc_cta_url||"/iletisim");
 const nid=()=>"K-"+String(Object.keys(S).map(k=>+((k.match(/^K-(\d+)$/)||[])[1]||0)).reduce((a,b)=>Math.max(a,b),0)+1).padStart(2,"0");
 O.forEach(o=>{if(Object.values(S).some(r=>r.amac===o))return;let id=nid(),r={amac:o,konu:OBJ[o]?OBJ[o][1]:"Genel",sayfa:{website:u,instant_form:"Anlık form",messages:"WhatsApp / Messenger",retargeting:u,traffic:"/",video:"/",catalog:"/"}[o]||"/",s:{}};
  let A=o==="retargeting"?["visitors"]:Au.filter(a=>!(a==="visitors"&&O.includes("retargeting")));if(!A.length)A=["advantage"];
  A.forEach((a,i)=>{r.s["S-"+id.slice(2)+"-"+(i+1)]={ad:a==="visitors"?"Site ziyaretçileri (30 gün)":clean(lab(FI.mk_meta_audience,a)),kitle:a}});
  let ss=Object.keys(r.s);if(ss.length>1){let e=Math.floor(100/ss.length);ss.forEach((s,i)=>r.s[s].pay=String(i===ss.length-1?100-e*(ss.length-1):e))}S[id]=r;made++});
 let ks=sortK(S);if(ks.every(k=>!String(S[k].pay||"").trim())){let e=Math.floor(100/ks.length);ks.forEach((k,i)=>{S[k].pay=String(i===ks.length-1?100-e*(ks.length-1):e);S[k].gerekce=S[k].gerekce||"Eşit dağıtım; ilk iki haftanın lead maliyetine göre güncelleyin."})}
 state[FC]=S;commit(FC,FC,true);return `${made} kampanya kuruldu${made?"":" (amaçların hepsi zaten var)"}.`}
/* ---------- 3) Kreatifler ---------- */
function kForm(id,r){let k=id,C=st(FC),Ck=sortK(C).map(c=>[c,cname(C[c])]),Pr=items().map(x=>[x.k,x.ad]),Ol=opt("mk_meta_creative"),B=uniq(BTN.concat(r.buton?[r.buton]:[])).map(x=>[x,x]);
 let a=`<div class="blGrid">${inp(FK,k,"ad","Kreatif adı","text",r.ad)}${Ck.length?sel(FK,k,"kampanya","Kampanya",Ck,r.kampanya,"Bağlı değil"):""}</div><div class="blGrid">${Pr.length?sel(FK,k,"urun","Ürün / hizmet",Pr,r.urun,"İlişki yok"):""}${Ol.length?sel(FK,k,"olcu","Ölçü",Ol,r.olcu,"Seçin"):""}</div>`+
  inp(FK,k,"birincil","Birincil metin","area",r.birincil,bmtr(r.birincil))+`<div class="blGrid">${inp(FK,k,"baslik","Başlık","text",r.baslik,mtr(r.baslik,40))}${inp(FK,k,"aciklama","Açıklama","text",r.aciklama,mtr(r.aciklama,30))}</div>`+
  `<div class="blGrid">${sel(FK,k,"buton","Buton",B,r.buton,"Seçin")}${inp(FK,k,"gorsel","Görsel / video brifi","text",r.gorsel)}</div>`;
 return sec("Kreatif",a)+sec("Önizleme",`<div class="maPv">${prev(r)}</div>`)+`<div class="blAct"><button type="button" class="prAdd blDelRec" data-del ${q(id)}>Kreatifi sil</button></div>`}
function host(){return String(state.domain_name||"ornek.com").replace(/^https?:\/\//,"").replace(/\/.*$/,"").toUpperCase()||"ORNEK.COM"}
function prev(r){let t=String(r.birincil||""),cut=len(t)>125,sh=cut?[...t].slice(0,125).join("").replace(/\s+\S*$/,""):t,o=OLCU[r.olcu]||OLCU.sq,b=brand();
 return `<div class="maPrev" aria-label="Akış önizlemesi"><div class="maPH"><span class="maAv" aria-hidden="true">${E([...b][0]||"M")}</span><span><b>${E(b)}</b><small>Sponsorlu</small></span></div><div class="maTx">${sh?E(sh).replace(/\n/g,"<br>"):"Birincil metin burada görünür."}${cut?`… <span class="maMore">Daha fazla</span>`:""}</div><div class="maImg ${o[1]}"><span>${E(o[0])}</span><small>${E(r.gorsel||"Görsel brifi")}</small></div><div class="maFt"><span><small>${E(host())}</small><b>${E(r.baslik||"Başlık")}</b><small>${E(r.aciklama||"")}</small></span><span class="maBtn">${E(r.buton||"Daha Fazla Bilgi Al")}</span></div></div><p class="prHint">Facebook / Instagram akışı yaklaşık görünümüdür; Meta yerleşime göre başlık ve açıklamayı kısaltabilir ya da göstermeyebilir.</p>`}
function kHead(id,r){let ok=r.birincil&&r.baslik&&len(r.baslik)<=40&&len(r.aciklama)<=30;return `<span class="prPath">${E(id)}</span>${r.aci&&ANG[r.aci]?`<span class="prChip">${E(ANG[r.aci])}</span>`:""}<span class="prName">${E(r.ad||r.baslik||"Adsız kreatif")}</span><span class="prPct${ok?" ok":""}">${ok?"hazır":"eksik"}</span>`}
function krBox(f){let S=st(FK),ids=sortK(S),sp=window.SP&&FI.ip_posts&&shown(FI.ip_posts);
 let rows=ids.map(id=>`<details class="prRec" data-krid="${E(id)}"${OPEN.has(id)?" open":""}><summary>${kHead(id,S[id])}</summary><div class="prBody">${OPEN.has(id)?kForm(id,S[id]):""}</div></details>`).join("");
 let head=`<div class="prHead"><p><b>${ids.length}</b> kreatif · varyasyon: ${E(clean(lab(FI.mk_ads_variants,sv("mk_ads_variants")))||"seçilmedi")}.</p><div class="blAct"><button type="button" class="prAdd" data-add>+ Kreatif ekle</button><button type="button" class="prAdd" data-kprod>Ürün / hizmetlerden oluştur</button>${sp?`<button type="button" class="prAdd" data-kpost>Sosyal paylaşımlardan oluştur</button>`:""}</div></div><p class="prHint maMsg" aria-live="polite"></p>`;
 return shell(f,"maKr",ids.length?`<div class="prList">${rows}</div>`:`<p class="prEmpty">Henüz kreatif yok. Ürün / hizmet kayıtlarından${sp?" ya da sosyal paylaşımlardan":""} oluşturun ya da “+ Kreatif ekle” ile girin.</p>`,head)}
function krRule(){let S=st(FK),ids=sortK(S),by=a=>ids.filter(i=>S[i].aci===a).length;
 return `Meta Ads kreatifleri: ${ids.length} kreatif${ids.length?` (${Object.keys(ANG).filter(a=>by(a)).map(a=>ANG[a]+" "+by(a)).join(", ")||"elle"})`:""}. Birincil metnin ana mesajı ilk 125 karakterdedir; başlık en çok 40, açıklama en çok 30 karakterdir; her kreatifte tek buton vardır. Sosyal kanıt yalnız yazılı onaylı alıntıdan, rakam yalnız kaynağı olan veriden yazılır; görselde metin görselin küçük bir kısmını kaplar.`}
window.REC[FK]={isset:()=>Object.keys(st(FK)).length>0,rule:krRule,sum:()=>{let n=Object.keys(st(FK)).length;return n?n+" kreatif":""},box:krBox};
function nk(S){return "KR-"+String(Object.keys(S).map(k=>+((k.match(/^KR-(\d+)$/)||[])[1]||0)).reduce((a,b)=>Math.max(a,b),0)+1).padStart(2,"0")}
function leadCamp(){let C=st(FC);return sortK(C).find(k=>["instant_form","website"].includes(C[k].amac))||sortK(C)[0]||""}
function kProd(){let I=items();if(!I.length)return "Önce Ürün ve Hizmetler › Ürün / Hizmet Listesi'ni doldurun.";let S=st(FK),n={three:3,two:2,one:1}[sv("mk_ads_variants")]||2,btn=CTA2BTN[state.oc_cta_primary]||"Daha Fazla Bilgi Al",ol=(sv("mk_meta_creative")||[])[0]||"",kc=leadCamp(),made=0,skip=[];
 I.forEach(it=>{let P=(state.ip_products||{})[it.k]||{},fay=lines(P.faydalar).map(cells),pb=lines(P["x.problemler"]),kn=lines(P.kanit)[0]||"",lead=P.deger||first(P.ozet)||"",c=0;
  const add=(aci,o)=>{if(c>=n)return;c++;if(Object.values(S).some(x=>x.urun===it.k&&x.aci===aci))return;let id=nk(S);S[id]=Object.assign({ad:`${it.ad} · ${ANG[aci]}`,urun:it.k,aci,buton:btn,olcu:ol,kampanya:kc},o);Object.keys(S[id]).forEach(x=>{if(!S[id][x])delete S[id][x]});made++};
  const bas=[P.slogan,it.ad].find(x=>x&&len(x)<=40)||"",ac=[fay[0]&&fay[0][0],ctaLab()].find(x=>x&&len(x)<=30)||"";
  if(lead||fay.length)add("fayda",{birincil:[lead,fay.slice(0,3).map(f=>"• "+f[0]+(f[1]?": "+first(f[1]):"")).join("\n"),now()].filter(Boolean).join("\n\n"),baslik:bas,aciklama:ac,gorsel:`${it.ad}: ${fay[0]?fay[0][0]:"temel fayda"} anlatan sade görsel; logo köşede, metin görselin küçük bir kısmında.`});
  if(pb.length)add("sorun",{birincil:[pb[0].replace(/[.!]?$/,"?").replace(/\?\?$/,"?"),first(P.ozet),now()].filter(Boolean).join(" "),baslik:[`${it.ad} ile çözün`,it.ad].find(x=>len(x)<=40)||"",aciklama:ctaLab().length<=30?ctaLab():"",gorsel:`Önce / sonra karşılaştırması: “${pb[0]}” → ${it.ad}.`});
  if(kn)add("kanit",{birincil:[kn,first(P.ozet),now()].filter(Boolean).join("\n\n"),baslik:bas,aciklama:ac,gorsel:`Sosyal kanıt kartı: “${[...kn].slice(0,80).join("")}” (yalnız yazılı onaylı alıntı, kaynağıyla).`});
  if(!c)skip.push(it.ad)});
 state[FK]=S;commit(FK,FK,true);return `${made} kreatif oluşturuldu${skip.length?` — ${skip.join(", ")} için ürün kaydında değer önerisi / özet / fayda yok, atlandı`:""}. Sorun → çözüm yalnız “Karşılaşılan problemler”, sosyal kanıt yalnız onaylı kanıt girilmiş üründe kurulur.`}
function kPost(){if(!window.SP)return "Sosyal paylaşım kaydı yok.";let P=SP.store(),ids=SP.sorted().filter(i=>P[i].f!=="S"&&(P[i].cap||P[i].title)),S=st(FK),btn=CTA2BTN[state.oc_cta_primary]||"Daha Fazla Bilgi Al",kc=leadCamp(),made=0,OLF={R:"v916",C:"carousel",T:"p45",V:"v45"};
 ids.forEach(i=>{if(Object.values(S).some(x=>x.post===i))return;let r=P[i],id=nk(S),ol=OLF[r.f]&&(sv("mk_meta_creative")||[]).includes(OLF[r.f])?OLF[r.f]:(sv("mk_meta_creative")||[])[0]||"";
  S[id]={ad:`${i} · ${r.title||"Paylaşım"}`,post:i,aci:"post",birincil:String(r.cap||r.title||"").trim(),baslik:[r.hook,r.title].find(x=>x&&len(x)<=40)||"",aciklama:ctaLab().length<=30?ctaLab():"",buton:btn,olcu:ol,kampanya:kc,gorsel:`${i} paylaşımının görseli (${SP.fmtAd(r.f||"")})${r.plan?": "+lines(r.plan)[0]:""}`};if(r.urun)S[id].urun=r.urun;Object.keys(S[id]).forEach(x=>{if(!S[id][x])delete S[id][x]});made++});
 state[FK]=S;commit(FK,FK,true);return `${made} kreatif paylaşımlardan oluşturuldu${sv("mk_ads_boost")===true?"":" (Pazarlama › Organik İçerikten Reklam “Hayır”; yine de taslak olarak eklendi)"}. Birincil metni reklam için kısaltın; ana mesaj ilk 125 karakterde olmalı.`}
/* ---------- 4) Rakip reklam kaydı ---------- */
function rvF(){let L=sv("mk_comp_ads_log");return Array.isArray(L)&&L.length?L:["format","message","cta","dates","evidence"]}
function rForm(id,r){let k=id,F=rvF(),R=uniq(rivals().concat(r.rakip?[r.rakip]:[])).map(x=>[x,x]);
 let a=`<div class="blGrid">${R.length?sel(FR,k,"rakip","Rakip",R,r.rakip,"Seçin"):inp(FR,k,"rakip","Rakip","text",r.rakip)}${F.includes("format")?sel(FR,k,"bicim","Biçim",["Görsel","Video","Carousel","Koleksiyon","Metin"].map(x=>[x,x]),r.bicim,"Seçin"):""}</div>`+
  (F.includes("format")?inp(FR,k,"platform","Platform / yerleşim","text",r.platform,"","Facebook, Instagram akış, Reels"):"")+(F.includes("message")?inp(FR,k,"mesaj","Mesaj ve teklif","area",r.mesaj):"")+(F.includes("cta")?inp(FR,k,"cta","CTA ve açılış sayfası","text",r.cta):"")+
  (F.includes("dates")?`<div class="blGrid">${inp(FR,k,"ilk","İlk görülme","text",TRD.fmt(r.ilk),"","GG.AA.YYYY")}${inp(FR,k,"son","Son görülme (boşsa aktif)","text",TRD.fmt(r.son),"","GG.AA.YYYY")}</div>`:"")+(F.includes("evidence")?inp(FR,k,"url","Kaynak (Reklam Kütüphanesi bağlantısı)","text",r.url,"","https://www.facebook.com/ads/library/?id=…")+inp(FR,k,"not","Not / ekran görüntüsü dosyası","text",r.not):"");
 return a+`<div class="blAct"><button type="button" class="prAdd blDelRec" data-del ${q(id)}>Kaydı sil</button></div>`}
const rvHead=(id,r)=>`<span class="prPath">${E(id)}</span><span class="prName">${E(r.rakip||"Rakip seçilmedi")}</span>${r.bicim?`<span class="prChip">${E(r.bicim)}</span>`:""}<span class="prPath">${E(TRD.fmt(r.ilk))}${r.son?" – "+E(TRD.fmt(r.son)):r.ilk?" – aktif":""}</span>`;
function rvBox(f){let S=st(FR),ids=sortK(S);let rows=ids.map(id=>{let r=S[id];return `<details class="prRec" data-rvid="${E(id)}"${OPEN.has(id)?" open":""}><summary>${rvHead(id,r)}</summary><div class="prBody">${OPEN.has(id)?rForm(id,r):""}</div></details>`}).join("");
 let freq=clean(lab(FI.mk_meta_rival_freq,sv("mk_meta_rival_freq")));
 return shell(f,"maRv",ids.length?`<div class="prList">${rows}</div>`:`<p class="prEmpty">Henüz kayıt yok. Meta Reklam Kütüphanesi'nde (facebook.com/ads/library) rakibin sayfasını arayıp gördüğünüz reklamları ekleyin.</p>`,`<div class="prHead"><p><b>${ids.length}</b> rakip reklamı${freq?` · kontrol sıklığı: ${E(freq)}`:""}.</p><div class="blAct"><button type="button" class="prAdd" data-add>+ Reklam kaydı ekle</button></div></div>`)}
function rvRule(){let S=st(FR),ids=sortK(S),R=uniq(ids.map(i=>S[i].rakip).filter(Boolean));return `Rakip Meta reklam kaydı: ${ids.length} reklam${R.length?` (${R.join(", ")})`:""}. Kayıtlar Meta Reklam Kütüphanesi'nden kaynak bağlantısı ve tarihiyle tutulur; rakip reklamı birebir kopyalanmaz, mesaj ve teklif farkı karşı aksiyona dönüştürülür.`}
if(FI[FR])window.REC[FR]={isset:()=>Object.keys(st(FR)).length>0,rule:rvRule,sum:()=>{let n=Object.keys(st(FR)).length;return n?n+" rakip reklamı":""},box:rvBox};
/* ---------- olaylar ---------- */
const KEYOF={[FB]:FB,[FC]:FC,[FK]:FK,[FR]:FR};
function put(fid,k,p,v){let S=st(fid);if(fid===FB){if(v==="")delete S[p];else S[p]=v;state[FB]=S;commit(FB,FB,false);let b=document.querySelector(".maCamp .maBud");if(b&&p==="hedefLead"){let pv=b.querySelector('[data-m="hedefLead"]'),y=pv===document.activeElement;if(!y)b.innerHTML=budgetHtml();else{let t=b.querySelector(".tw");let w=document.createElement("div");w.innerHTML=budgetHtml();let nt=w.querySelector(".tw"),hint=w.querySelector(".prHint"),oh=b.querySelector(".prHint");if(oh&&hint)oh.replaceWith(hint);if(t&&nt)t.replaceWith(nt)}}return}
 if(Array.isArray(k)){let [cid,sid]=k,r=S[cid];if(!r||!r.s||!r.s[sid])return;if(v==="")delete r.s[sid][p];else r.s[sid][p]=v;state[fid]=S;commit(fid,fid,false);let d=document.querySelector(`.maS[data-sid="${CSS.escape(sid)}"]>summary`);if(d)d.innerHTML=`<span class="prPath">${E(sid)}</span><span class="prName">${E(r.s[sid].ad||"Adsız set")}</span>${r.s[sid].pay?`<span class="prChip">%${E(r.s[sid].pay)}</span>`:""}`;rbud();return}
 let r=S[k];if(!r)return;if(v==="")delete r[p];else r[p]=v;state[fid]=S;commit(fid,fid,false);
 if(fid===FC){let d=document.querySelector(`.maCamp .prRec[data-cid="${CSS.escape(k)}"]`);if(d){d.querySelector(":scope>summary").innerHTML=cHead(k,r);let g=d.querySelector(".maSug");if(g)g.textContent=suggest(r);let a=d.querySelector('[data-m="ad"]');if(a)a.placeholder=suggest(r)}rbud()}
 if(fid===FR){let d=document.querySelector(`.maRv .prRec[data-rvid="${CSS.escape(k)}"]>summary`);if(d)d.innerHTML=rvHead(k,r)}
 if(fid===FK){let d=document.querySelector(`.maKr .prRec[data-krid="${CSS.escape(k)}"]`);if(d){d.querySelector(":scope>summary").innerHTML=kHead(k,r);let pv=d.querySelector(".maPv");if(pv)pv.innerHTML=prev(r)}}}
function rbud(){let b=document.querySelector(".maCamp .maBud");if(b&&!b.contains(document.activeElement))b.innerHTML=budgetHtml()}
document.addEventListener("toggle",e=>{let d=e.target;if(!(d instanceof HTMLDetailsElement)||!d.closest(".maBox"))return;let x=d.dataset;
 const fill=(id,html)=>{let b=d.querySelector(":scope>.prBody");if(b&&!b.children.length)b.innerHTML=html()};
 if(x.cid){if(d.open){OPEN.add(x.cid);fill(x.cid,()=>cForm(x.cid,st(FC)[x.cid]||{}))}else OPEN.delete(x.cid)}
 else if(x.sid){let cid=d.closest("[data-cid]").dataset.cid;if(d.open){SOPEN.add(x.sid);fill(x.sid,()=>sForm(cid,x.sid,((st(FC)[cid]||{}).s||{})[x.sid]||{}))}else SOPEN.delete(x.sid)}
 else if(x.krid){if(d.open){OPEN.add(x.krid);fill(x.krid,()=>kForm(x.krid,st(FK)[x.krid]||{}))}else OPEN.delete(x.krid)}
 else if(x.rvid){if(d.open){OPEN.add(x.rvid);fill(x.rvid,()=>rForm(x.rvid,st(FR)[x.rvid]||{}))}else OPEN.delete(x.rvid)}},true);
document.addEventListener("input",e=>{let t=e.target;if(!t.closest||!t.closest(".maBox")||!t.dataset.f)return;if(!requireProject()){refreshField(t.dataset.f);return}
 if(t.dataset.ok){let B=st(FB),o=(B.ok=B.ok||{})[t.dataset.ok]=(B.ok[t.dataset.ok]||{});if(t.value===""||(t.dataset.okp==="d"&&t.value==="Yapılacak"))delete o[t.dataset.okp];else o[t.dataset.okp]=t.value;if(!Object.keys(o).length)delete B.ok[t.dataset.ok];if(!Object.keys(B.ok).length)delete B.ok;state[FB]=B;commit(FB,FB,false);if(t.dataset.okp==="d"){let P=opt("mk_meta_prereq"),ok=B.ok||{},op=P.filter(([v])=>!["Hazır","Gerekmez"].includes((ok[v]||{}).d||"Yapılacak")).length,lg=t.closest("fieldset");lg=lg&&lg.querySelector("legend");if(lg)lg.textContent=`Yayın öncesi ön koşullar (${P.length} madde · ${op} açık)`}return}
 if(!t.dataset.m)return;put(t.dataset.f,JSON.parse(t.dataset.r),t.dataset.m,t.value);let m=t.parentElement.querySelector(".prMeter"),p=t.dataset.m;if(m&&t.dataset.f===FK&&["birincil","baslik","aciklama"].includes(p)){let w=document.createElement("div");w.innerHTML=p==="birincil"?bmtr(t.value):mtr(t.value,p==="baslik"?40:30);m.replaceWith(w.firstChild)}},true);
document.addEventListener("change",e=>{let t=e.target;if(t.closest&&t.closest(".maBox")&&t.matches("select[data-f]"))t.dispatchEvent(new Event("input",{bubbles:true}))},true);
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".maBox button");if(!b)return;if(!requireProject())return;let box=b.closest(".maBox"),fid=box.classList.contains("maCamp")?FC:box.classList.contains("maKr")?FK:box.classList.contains("maRv")?FR:FB,S=st(fid),k=JSON.parse(b.dataset.r||"null"),msg=m=>{let p=document.querySelector(`.${box.classList[2]} .maMsg`);if(p)p.textContent=m};
 if(b.hasAttribute("data-perpull")){let n=perPull();commit(FB,FB,true);let m=document.querySelector(".maBase .maPer span");if(m&&!n)m.insertAdjacentText("beforeend"," Eklenecek ya da doldurulacak bilgi yok.");return}
 if(b.hasAttribute("data-lead")){let B=st(FB);B.leadYeri=leadSuggest();if(!B.leadYeri)delete B.leadYeri;state[FB]=B;commit(FB,FB,true)}
 else if(b.hasAttribute("data-cderive"))msg(cDerive());
 else if(b.hasAttribute("data-kprod"))msg(kProd());
 else if(b.hasAttribute("data-kpost"))msg(kPost());
 else if(b.hasAttribute("data-add")){let pre=fid===FC?"K-":fid===FK?"KR-":"R-",n=Object.keys(S).map(x=>+((x.match(/(\d+)$/)||[])[1]||0)).reduce((a,c)=>Math.max(a,c),0)+1,id=pre+String(n).padStart(2,"0");S[id]=fid===FC?{amac:(sv("mk_meta_objectives")||[])[0]||"",s:{}}:fid===FK?{buton:CTA2BTN[state.oc_cta_primary]||"Daha Fazla Bilgi Al",kampanya:leadCamp()}:{};Object.keys(S[id]).forEach(x=>{if(!S[id][x])delete S[id][x]});if(fid===FC)S[id].s={};state[fid]=S;OPEN.add(id);commit(fid,fid,true)}
 else if(b.hasAttribute("data-del")){if(!confirm("Bu kayıt silinsin mi?"))return;delete S[k];OPEN.delete(k);state[fid]=S;commit(fid,fid,true)}
 else if(b.hasAttribute("data-sadd")){let r=S[k];if(!r)return;r.s=r.s||{};let n=Object.keys(r.s).map(x=>+((x.match(/-(\d+)$/)||[])[1]||0)).reduce((a,c)=>Math.max(a,c),0)+1,sid="S-"+k.slice(2)+"-"+n;r.s[sid]={ad:""};state[FC]=S;OPEN.add(k);SOPEN.add(sid);commit(FC,FC,true)}
 else if(b.hasAttribute("data-sdel")){let [cid,sid]=k,r=S[cid];if(!r||!r.s)return;if(!confirm("Bu set silinsin mi?"))return;delete r.s[sid];SOPEN.delete(sid);state[FC]=S;commit(FC,FC,true)}},true);
/* ---------- aktarım ---------- */
function exportMeta(X){let B=st(FB),C=st(FC),K=st(FK),Rv=FI[FR]&&shown(FI[FR])?st(FR):{},tbl=v=>lines(v).map(x=>{let c=cells(x);return [c[0]||"",c[1]||"",c[2]||""]}).filter(r=>r[0]);
 if(shown(FI[FB])){let pe=tbl(B.personalar);if(pe.length)X.personalar=pe;let ly=tbl(B.leadYeri);if(ly.length)X.leadYeri=ly;let ka=lines(B.kitle).map(x=>{let c=cells(x);return [c[0]||"",c[1]||""]}).filter(r=>r[0]);if(ka.length)X.kitleAyarlari=ka;
  let P=opt("mk_meta_prereq");if(P.length)X.onkosul=P.map(([v,l])=>{let o=(B.ok||{})[v]||{};return [l,o.d||"Yapılacak",o.n||""]})}
 if(shown(FI[FC])&&Object.keys(C).length){X.kampanyalar=sortK(C).map(id=>{let r=C[id],ss=Object.keys(r.s||{}),o={ad:cname(r),amac:clean(lab(FI.mk_meta_objectives,r.amac))||"Potansiyel müşteriler",pay:pct(r.pay),setler:ss.map(s=>r.s[s].ad||clean(lab(FI.mk_meta_audience,r.s[s].kitle))||s)};if(r.sayfa)o.sayfa=r.sayfa;if(ss.some(s=>pct(r.s[s].pay)))o.setPay=ss.map(s=>pct(r.s[s].pay));return o});
  let R=setRows().filter(x=>x.share);if(R.length){X.butce=Object.assign({},X.butce,{dagilim:R.map(x=>[x.ad,Math.round(x.share*10)/10,x.ger])});if(cpl())X.butce.hedefLead=cpl();X.butce.ogrenmeNotu=X.butce.ogrenmeNotu||"Öğrenmeden çıkamayan setler birleştirilir ya da bütçesi artırılır."}}
 if(shown(FI[FK])&&Object.keys(K).length)X.kreatifler=sortK(K).map(id=>{let r=K[id],ol=OLCU[r.olcu];return {kod:id,ad:r.ad||id,birincil:r.birincil||"",baslik:r.baslik||"",aciklama:r.aciklama||"",buton:r.buton||"",gorsel:[r.gorsel,ol?"Ölçü: "+ol[0]:"",r.kampanya&&C[r.kampanya]?"Kampanya: "+cname(C[r.kampanya]):""].filter(Boolean).join(" · ")}});
 let rv=sortK(Rv);if(rv.length){X.ekPaneller=(X.ekPaneller||[]).concat([{baslik:`Rakip reklam kaydı (${rv.length})`,sonra:"son",bloklar:[{tip:"not",metin:"Meta Reklam Kütüphanesi'nden derlenmiştir; rakip reklamı birebir kopyalanmaz."},{tip:"tablo",basliklar:["Rakip","Biçim","Platform","Mesaj / teklif","CTA / sayfa","İlk","Son","Kaynak"],satirlar:rv.map(i=>{let r=Rv[i];return [r.rakip||"",r.bicim||"",r.platform||"",r.mesaj||"",r.cta||"",r.ilk||"",r.son||"aktif",r.url||""]})}]}])}}
if(typeof mkPlanData==="function"){const _pd=mkPlanData;mkPlanData=function(){let B=_pd.apply(this,arguments);try{if(B.meta)exportMeta(B.meta)}catch(e){console.error("Meta aktarımı",e)}return B}}
if(typeof mkIssues==="function"){const _mi=mkIssues;mkIssues=function(){let L=_mi.apply(this,arguments);if(!shown(FI[FC]))return L;let c=(fid,t)=>`<button type="button" class="linkBtn" onclick="goToField('ip_meta','${fid}')">İçerik Planlama › ${E(SI.ip_meta.name)} › ${t}</button>`,C=st(FC),K=st(FK),ci=Object.keys(C),ki=Object.keys(K);
 let tp=ci.reduce((a,i)=>a+pct(C[i].pay),0),ns=ci.filter(i=>!Object.keys(C[i].s||{}).length),sp=ci.filter(i=>{let s=Object.values(C[i].s||{}).map(x=>pct(x.pay));return s.some(Boolean)&&(Math.round(s.reduce((a,b)=>a+b,0))!==100||s.some(x=>!x))}),kb=ki.filter(i=>!K[i].birincil||!K[i].baslik),ko=ki.filter(i=>len(K[i].baslik)>40||len(K[i].aciklama)>30);
 if(tp&&Math.round(tp)!==100)L.push(`Meta kampanya paylarının toplamı %${Math.round(tp*10)/10}; %100 olmalı — ${c(FC,"Kampanyalar")}.`);if(ns.length)L.push(`${ns.length} Meta kampanyasında reklam seti yok — ${c(FC,"Kampanyalar")}.`);if(sp.length)L.push(`${sp.length} Meta kampanyasında set payları %100'e tamamlanmıyor ya da payı boş set var — ${c(FC,"Kampanyalar")}.`);
 if(kb.length)L.push(`${kb.length} Meta kreatifinde birincil metin ya da başlık yok — ${c(FK,"Kreatifler")}.`);if(ko.length)L.push(`${ko.length} Meta kreatifinde başlık 40 ya da açıklama 30 karakteri aşıyor — ${c(FK,"Kreatifler")}.`);return L}}
window.MTA={suggest,cDerive,kProd,kPost,leadSuggest,setRows};
})();
