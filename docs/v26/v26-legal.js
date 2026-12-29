/* 13.13 Hukuk & İş Gücü (2026-11-15). Kullanıcı kararları: hukuk — genel değerlendirmeler + 13. menü kayıtlarından çıkan inceleme
   listesi (başlangıç görüşü "Beklemede" olarak plan dosyasına); iş gücü — kapasite planı (içerik türü başına tahmini süre × kayıt
   sayısı, rol kapasitesiyle karşılaştırma); ekler riskli ifade taraması, onay akışına bağlama (akis.hukukZorunlu), kapasite aşım
   uyarısı, Claude hukuk ön inceleme talimatı (avukat görüşü yerine geçmez). Bölüm ip_legal, üç alan (type "records"):
   ip_lg_general = {HG-01: {d, durum, kisi, kapsam, gorus, dayanak, maddeler}}   — Hukuk Değerlendirmesi açıkken (REC.hide)
   ip_lg_review  = {"tur:ref": {x (listeden çıkarıldı), kisi, not}}               — inceleme listesi her seferinde hesaplanır;
   ref şablonun Hukuk sekmesindeki içerik tablosuyla eşleşir: blog kimliği, paylaşım seri no, mailing kimliği, ürün U-kimliği,
   etkinlik kimliği, Google Ads kampanya kimliği (grupların metinleri birlikte taranır), Meta kampanya adı
   ip_lb_plan    = {sure: {tur: dk}, rol: {tur: rol}, kap: {rol: saat}}         — showIf mk_labor_on
   Aktarım hukuk.genel[] / kayitlar[] (durum "bek") / kisiler / notlar, akis.hukukZorunlu, isGucu.notlar (kapasite özeti).
   2026-12-29 (kullanıcı isteği): blog yazısının İçerik (HTML) alanı da taranır — yalnız okurun gördüğü metin ve alt / title
   (etiket, sınıf, adres, script / style taranmaz). İçindekiler ve öne çıkan görselin alternatif metni, başlığı,
   altyazısı ve açıklaması da taranır (bağlantı ve dosya adı taranmaz). Ön inceleme talimatına gövdenin tamamı değil, işaretlenen yerlerden en çok beş
   kısa alıntı girer.
   Kaynak docs/v26/v26-legal.{js,css} → docs/v26/hukuk_ekle.py */
(function(){
const FG="ip_lg_general",FV="ip_lg_review",FP="ip_lb_plan";
if(!FI[FG]||!FI[FV]||!window.REC||!window.BL)return;
const BL=window.BL,OPEN=new Set();
const sv=id=>{let f=FI[id];return f&&shown(f)?state[id]:undefined};
const clean=s=>String(s||"").replace(/\s*\(önerilen\)/g,"").trim();
const lines=s=>String(s||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
const DRE=/^\d{4}-\d{2}-\d{2}$/;
const st=k=>{let v=state[k];return v&&typeof v==="object"&&!Array.isArray(v)?v:{}};
const labs=fid=>{let v=sv(fid);return Array.isArray(v)?v.map(x=>[x,clean(lab(FI[fid],x))]):[]};
const today=()=>new Date().toISOString().slice(0,10);
const legalOn=()=>state.mk_legal_on===true||state.mk_flow==="legal";
const q=k=>`data-r='${E(JSON.stringify(k))}'`;
function ctl(f,k,p,label,kind,val,opts,ph){let a=`data-f="${f}" data-m="${E(p)}" ${q(k)} aria-label="${E(label)}"`;
 if(kind==="sel")return `<label class="prF"><span>${E(label)}</span><select class="control" data-native ${a}><option value="">Seçin</option>${(opts||[]).map(o=>{let [v,t]=Array.isArray(o)?o:[o,o];return `<option value="${E(v)}"${v===val?" selected":""}>${E(t)}</option>`}).join("")}</select></label>`;
 return `<label class="prF"><span>${E(label)}</span>${kind==="text"?`<input class="control" type="text" ${a} value="${E(val??"")}" placeholder="${E(ph||"")}" autocomplete="off">`:`<textarea class="control" rows="3" ${a} placeholder="${E(ph||"")}">${E(val||"")}</textarea>`}</label>`}
const sec=(t,x)=>`<fieldset class="prSec"><legend>${E(t)}</legend>${x}</fieldset>`;
function shell(f,cls,head,inner){return `<div class="field" data-field-id="${f.id}"><h2>${E(f.label)}</h2><div class="explain">${E(f.explanation)}</div><div class="prBox lgBox ${cls}">${head}${inner}</div>${rule(f)?`<div class="rule"><b>BU SEÇİMDEN OLUŞAN KURAL</b>${E(rule(f))}</div>`:""}</div>`}
function commit(fid,redraw){let S=st(fid);if(Object.keys(S).length)state[fid]=S;else delete state[fid];faAuto(fid);save();renderRules();renderProgress();if(redraw)refreshField(fid)}
const sortK=S=>Object.keys(S).sort((a,b)=>(+((a.match(/\d+/)||[0])[0]))-(+((b.match(/\d+/)||[0])[0])));
const DUR=[["bek","Beklemede"],["inc","İncelemede"],["uygun","Uygun"],["sartli","Şartlı uygun"],["duzelt","Düzeltme gerekli"],["red","Uygun değil"]],DL=Object.fromEntries(DUR);
const TUR={blog:"Blog yazısı",sosyal:"Sosyal paylaşım",mailing:"Mailing",etkinlik:"Etkinlik",urun:"Ürün / hizmet",ads:"Google Ads",meta:"Meta Ads"};
/* ---------- 1) Genel değerlendirmeler ---------- */
function gForm(id,r){let k=id;return `<div class="lgGrid">${ctl(FG,k,"d","Tarih","text",r.d,null,"YYYY-AA-GG")}${ctl(FG,k,"durum","Durum","sel",r.durum||"bek",DUR)}${ctl(FG,k,"kisi","Değerlendiren","text",r.kisi)}${ctl(FG,k,"kapsam","Kapsam","text",r.kapsam,null,"Dönem içerikleri (ilk tur)")}</div>${ctl(FG,k,"gorus","Görüş","area",r.gorus)}${ctl(FG,k,"dayanak","Dayanak","text",r.dayanak,null,labs("mk_legal_basis").map(x=>x[1]).join(", "))}${ctl(FG,k,"maddeler","Maddeler (her satıra bir düzeltme / aksiyon)","area",r.maddeler)}<div class="blAct"><button type="button" class="prAdd blDelRec" data-del ${q(id)}>Değerlendirmeyi sil</button></div>`}
const gHead=(id,r)=>`<span class="prPath">${E(id)}</span><span class="prName">${E(r.kapsam||"Kapsam yazılmadı")}</span><span class="prChip">${E(DL[r.durum||"bek"])}</span>${r.d?`<span class="prPath">${E(r.d)}</span>`:""}`;
function genBox(f){let S=st(FG),ids=sortK(S);return shell(f,"lgGen",`<div class="prHead"><p><b>${ids.length}</b> genel değerlendirme · birim: ${E(clean(lab(FI.mk_legal_unit,state.mk_legal_unit))||"Hukuk")}.</p><div class="blAct"><button type="button" class="prAdd" data-add>+ Değerlendirme ekle</button></div></div><p class="prHint">Buradaki metinler hukuki görüşün kaydıdır; görüşü yetkili hukukçu verir.</p>`,ids.length?`<div class="prList">${ids.map(id=>`<details class="prRec" data-gid="${E(id)}"${OPEN.has(id)?" open":""}><summary>${gHead(id,S[id])}</summary><div class="prBody">${OPEN.has(id)?gForm(id,S[id]):""}</div></details>`).join("")}</div>`:`<p class="prEmpty">Henüz genel değerlendirme yok.</p>`)}
function genRule(){let S=st(FG),ids=sortK(S);return ids.length?`Hukuk genel değerlendirmeleri: ${ids.map(i=>`${S[i].kapsam||i} (${DL[S[i].durum||"bek"]}${S[i].kisi?", "+S[i].kisi:""})`).join("; ")}.`:""}
const CLOSED=`<section class="gCard"><h3>Bu alt menü şu an kapalı</h3><p>Hukuk, Pazarlama › Hukuk Değerlendirmesi “Evet” ya da Onay Akışı “Taslak → Hukuk → Onay → Yayın” iken kullanılır.</p><p><button type="button" class="btn dark" onclick="goToField('mk_legal','mk_legal_on')">Kararı aç →</button></p></section>`;
window.REC[FG]={isset:()=>Object.keys(st(FG)).length>0,rule:genRule,sum:()=>{let n=Object.keys(st(FG)).length;return n?n+" genel değerlendirme":""},box:genBox,hide:()=>!legalOn(),closed:CLOSED};
/* ---------- 2) İnceleme listesi (riskli ifade taraması) ---------- */
const W=(x,f)=>new RegExp("(?<![\\p{L}\\d])(?:"+x+")(?![\\p{L}])",f||"giu");
const PAT=[["iddia","Üstünlük / kesinlik iddiası",W("en (?:iyi|ucuz|hızlı|güvenilir|kaliteli|uygun)|garanti\\p{L}*|yüzde yüz|(?:1|bir) numara|lider\\p{L}*|kesin sonuç|mucize\\p{L}*|risksiz|tek (?:çözüm|adres|firma)|%\\s?100")],
 ["fiyat","Fiyat / indirim / ücretsiz",W("ücretsiz|bedava|indirim\\p{L}*|%\\s?\\d+\\s?(?:indirim|kazanç)|\\d[\\d.]*\\s?(?:TL|₺)|fiyat\\p{L}*")],
 ["duzen","Sağlık / finans ifadesi",W("tedavi\\p{L}*|iyileş\\p{L}*|zayıfla\\p{L}*|hastalı\\p{L}*|şifa\\p{L}*|getiri\\p{L}*|faiz\\p{L}*|kredi\\p{L}*|yatırım tavsiye\\p{L}*|borç\\p{L}*")],
 ["kisisel","Kişisel veri / müşteri adı",W("müşterimiz\\p{L}*|referans\\p{L}*|yorumları")]];
const QUOTE=/“[^”]{3,}”\s*[—-]\s*\S+/gu,RIVW=W("rakip\\p{L}*|diğer firmalar|karşılaştır\\p{L}*","iu");
function riv(){return typeof ocRivals==="function"?ocRivals().map(x=>x.ad).filter(n=>n&&n.length>2):[]}
function scan(text){let t=String(text||""),hit=[];PAT.forEach(([k,l,re])=>{let m=[...new Set((t.match(re)||[]).concat(k==="kisisel"?t.match(QUOTE)||[]:[]).map(x=>x.trim().toLocaleLowerCase("tr")))];if(m.length)hit.push([k,l,m.slice(0,5)])});
 let R=riv().filter(n=>t.toLocaleLowerCase("tr").includes(n.toLocaleLowerCase("tr")));if(R.length||RIVW.test(t))hit.push(["rakip","Karşılaştırma / rakip adı",R.length?R:[(t.match(RIVW)||[""])[0].toLocaleLowerCase("tr")]]);return hit}
/* HTML gövdesinin görünen metni (DOMParser betik çalıştırmaz, kaynak yüklemez); liste her tuş vuruşunda yeniden hesaplandığı için önbellekli */
const HC=new Map();
function htmlText(h){if(!h)return "";let t=HC.get(h);if(t===undefined){let d=new DOMParser().parseFromString(String(h).replace(/<(?=\/?(?:p|div|h[1-6]|li|ul|ol|br|hr|tr|td|th|table|section|article|blockquote|figure|figcaption|dt|dd|pre)\b)/gi,"\n<"),"text/html");
 d.querySelectorAll("script,style,template,noscript").forEach(e=>e.remove());
 let a=[...d.querySelectorAll("[alt],[title]")].flatMap(e=>[e.getAttribute("alt"),e.getAttribute("title")]).filter(Boolean);
 t=[d.body.textContent,...a].join("\n").replace(/[^\S\n]+/g," ").replace(/ ?\n[ \n]*/g,"\n").trim();if(HC.size>1000)HC.clear();HC.set(h,t)}return t}
function excerpt(x){let low=x.hx.toLocaleLowerCase("tr"),o=[],end=-1,pos=[...new Set(x.why.flatMap(w=>w[2]).map(z=>z?low.indexOf(z.toLocaleLowerCase("tr")):-1).filter(i=>i>=0))].sort((a,b)=>a-b);
 for(let i of pos){if(i<end)continue;end=i+100;o.push("…"+x.hx.slice(Math.max(0,i-60),end).replace(/\n/g," ").trim()+"…");if(o.length===5)break}return o.join("\n")}
/* aynı metin yeniden taranmaz; rakip listesi değişince önbellek boşalır. Dönen dizi kopyadır (items() ekleme yapar) */
const SC=new Map();let SCR="";
function scanC(t){let r=riv().join("|");if(r!==SCR||SC.size>1000){SC.clear();SCR=r}let h=SC.get(t);if(!h){h=scan(t);SC.set(t,h)}return h.slice()}
const SCOPE={ads:["ads","meta"],product:["urun"],event_forms:["etkinlik"],commercial_msg:["mailing"]},TRIG={comparative:"rakip",personal_data:"kisisel",regulated:"duzen"};
function items(){let o=[],pre=String(mkT("mk_prefix")||"ÖNEK").toUpperCase(),j=(...a)=>a.filter(Boolean).join("\n");
 if(FI.ip_blogs&&shown(FI.ip_blogs)){let S=BL.store();BL.sorted().forEach(id=>{let r=S[id];o.push({tur:"blog",ref:id,d:r.tarih,ad:r.baslik||id,tx:j(r.baslik,r.metaTitle,r.metaDesc,r.ozet,r.h2,r.cta,r.toc,r.gorselAlt,r.gorselBaslik,r.gorselAltyazi,r.gorselAciklama),hx:htmlText(r.html),hn:String(r.html||"").length})})}
 if(window.SP&&FI.ip_posts&&shown(FI.ip_posts)){let S=SP.store();SP.sorted().forEach((id,n)=>{let r=S[id];o.push({tur:"sosyal",ref:`${pre}-SM-${String(n+1).padStart(3,"0")}`,d:r.tarih,ad:r.title||id,tx:j(r.title,r.hook,r.cap,r.cta,...(window.SPX?SPX.texts(r):[])),ref2:r.ref,hk:String(r.hukuk||""),hkn:String(r.hukukNot||"")})})}
 if(window.ML&&FI.ip_mails&&shown(FI.ip_mails)){let S=ML.store();ML.sorted().forEach(id=>{let r=S[id];o.push({tur:"mailing",ref:id,d:r.tarih,ad:r.subject||id,tx:j(r.subject,r.preheader,r.giris,r.bolumler,r.ctaM)})})}
 if(FI.ip_products&&shown(FI.ip_products)&&typeof window.prItems==="function"){let P=state.ip_products||{},M=typeof window.prIdMap==="function"?window.prIdMap():{};window.prItems().forEach(it=>{let r=P[it.k];if(!r)return;o.push({tur:"urun",ref:M[it.k]||it.k,d:"",ad:it.ad,tx:j(it.ad,r.slogan,r.ozet,r.deger,r.faydalar,r.kanit,r.fiyat,r.sss,r["x.rakamlar"],r["x.vakalar"])})})}
 if(window.ET&&FI.ip_events_rec&&shown(FI.ip_events_rec)){let S=ET.store();ET.sorted().forEach(id=>{let r=S[id];o.push({tur:"etkinlik",ref:id,d:r.d,ad:r.ad||id,tx:j(r.ad,r.ozet,r.ucret,r.sunulanlar,r.notlar)})});if(window.ETX)o.push(...ETX.legalItems())}
 if(window.GA&&FI.ip_gads_rec&&shown(FI.ip_gads_rec)){let S=GA.store();GA.sorted().forEach(id=>{let r=S[id],G=Object.values(r.g||{});o.push({tur:"ads",ref:id,d:"",ad:String(r.ad||"").trim()||GA.suggest(r),tx:j(...G.map(x=>j(x.basliklar,x.uzunBasliklar,x.aciklamalar)),r.callout,r.sitelinks)})})}
 if(window.MTA&&FI.ip_meta_kr&&shown(FI.ip_meta_kr)){let K=st("ip_meta_kr"),C=st("ip_meta_camps");Object.keys(K).forEach(id=>{let r=K[id],c=C[r.kampanya],cn=c?String(c.ad||"").trim()||MTA.suggest(c):"";o.push({tur:"meta",ref:cn||id,d:"",ad:`${id} · ${r.ad||r.baslik||""}`,tx:j(r.birincil,r.baslik,r.aciklama)})})}
 let sc=sv("mk_legal_scope")||[],all=sc.includes("all"),types=new Set(sc.flatMap(s=>SCOPE[s]||[])),trig=sc.filter(s=>TRIG[s]).map(s=>TRIG[s]),anyTrig=!sc.length||all||["iddia","fiyat"].some(()=>true);
 return o.map(x=>{let h=scanC(j(x.tx,x.hx));if(x.ref2)h.push(["kisisel","Referans firma adı",[x.ref2]]);let why=h.filter(z=>!sc.length||all||trig.includes(z[0])||["iddia","fiyat","rakip"].includes(z[0]));
  if(all||types.has(x.tur))why.unshift(["kapsam","Kapsamda: "+TUR[x.tur],[]]);if(x.hk&&x.hk!=="yok"&&window.SPX)why.push(["kayit","Kayıtta hukuk görüşü: "+(x.hkl||SPX.legalLabel(x.hk)),[]]);return Object.assign(x,{key:x.tur+":"+x.ref,why})}).filter(x=>x.why.length&&anyTrig)}
const done=x=>x.hk==="uygun"||x.hk==="yok"||x.hk==="sartli";
function rvBox(f){let L=items(),S=st(FV),on=L.filter(x=>!(S[x.key]||{}).x),off=L.filter(x=>(S[x.key]||{}).x);
 const row=x=>`<details class="prRec" data-lk="${E(x.key)}"${OPEN.has(x.key)?" open":""}><summary><span class="prChip">${E(TUR[x.tur])}</span><code class="prPath">${E(x.ref)}</code><span class="prName">${E(x.ad)}</span><span class="prPct">${x.why.length} neden${x.hk&&window.SPX?" · "+E(x.hkl||SPX.legalLabel(x.hk)):""}</span></summary><div class="prBody">${OPEN.has(x.key)?rvForm(x,S[x.key]||{}):""}</div></details>`;
 return shell(f,"lgRev",`<div class="prHead"><p><b>${on.filter(x=>!done(x)).length}</b> içerik hukuk incelemesi bekliyor${on.some(done)?` · ${on.filter(done).length} kayıtta görüş girilmiş`:""}${off.length?` · ${off.length} listeden çıkarıldı`:""}. Liste İçerik Planlama kayıtlarından her açılışta yeniden hesaplanır: Hukuk Kapsamı'ndaki içerik türleri ve metinde riskli ifade (üstünlük iddiası, fiyat / ücretsiz, sağlık / finans, kişisel veri, rakip adı) geçenler.</p><div class="blAct"><button type="button" class="prAdd" data-lprompt>Claude ön inceleme talimatını kopyala</button></div></div><p class="prHint">Tarama yalnız ifadeleri işaretler; hukuki değerlendirme yerine geçmez. Listeler plan dosyasının Hukuk sekmesine “Beklemede” görüş olarak gider.</p>`,(on.length?`<div class="prList">${on.map(row).join("")}</div>`:`<p class="prEmpty">İnceleme bekleyen içerik yok.</p>`)+(off.length?`<details class="lgOff"><summary>Listeden çıkarılanlar (${off.length})</summary><div class="prList">${off.map(row).join("")}</div></details>`:""))}
function rvForm(x,o){return `<ul class="lgWhy">${x.why.map(([k,l,m])=>`<li><b>${E(l)}</b>${m.length?`: ${m.map(z=>`<code>${E(z)}</code>`).join(" ")}`:""}</li>`).join("")}</ul><div class="lgGrid">${ctl(FV,x.key,"kisi","İnceleyecek kişi","text",o.kisi)}${ctl(FV,x.key,"not","Not","text",o.not)}</div><div class="blAct"><button type="button" class="prAdd" data-lx ${q(x.key)}>${o.x?"Listeye geri al":"Listeden çıkar (inceleme gerekmiyor)"}</button></div>`}
function prompt(){let L=items().filter(x=>!(st(FV)[x.key]||{}).x&&!done(x)),B=labs("mk_legal_basis").map(x=>x[1]);
 return `Aşağıdaki pazarlama içeriklerini Türk hukuku açısından ön incelemeden geçir (bu bir hukuki görüş değildir; son kararı hukukçu verir). Dayanaklar: ${B.join(", ")||"KVKK, Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği, 6563 sayılı Kanun (İYS)"}.
Her içerik için JSON ver: {"tur", "ref", "durum": "uygun" | "sartli" | "duzelt" | "red", "gorus", "dayanak", "maddeler": [düzeltme önerileri]}. Kanıtsız üstünlük iddiası, fiyat / indirim doğruluğu, sağlık / finans vaadi, onaysız kişisel veri / müşteri adı, rakip markası ve ticari ileti izni (İYS, çıkış bağlantısı) noktalarına bak.
${L.map(x=>`--- ${TUR[x.tur]} ${x.ref} · ${x.ad}\nİşaretlenen: ${x.why.map(w=>w[1]+(w[2].length?" ("+w[2].join(", ")+")":"")).join("; ")}\nMetin:\n${String(x.tx).slice(0,1500)}${x.hn?`\nİçerik (HTML): ${x.hn.toLocaleString("tr-TR")} karakter; tamamı bu talimata eklenmedi, gövdeyi ayrıca incele.${excerpt(x)?`\nİşaretlenen ifadelerin çevresinden alıntılar:\n${excerpt(x)}`:""}`:""}`).join("\n\n")}`}
function rvRule(){let L=items(),S=st(FV),on=L.filter(x=>!(S[x.key]||{}).x&&!done(x)),by=t=>on.filter(x=>x.tur===t).length;return on.length?`Hukuk inceleme listesi: ${on.length} içerik (${Object.keys(TUR).filter(t=>by(t)).map(t=>TUR[t]+" "+by(t)).join(", ")}). Kapsamdaki içerikler ve riskli ifade içerenler yayından önce hukuk görüşünden geçer; görüşü olmayan içerik yayınlanmaz.`:""}
window.REC[FV]={isset:()=>items().length>0,rule:rvRule,sum:()=>{let n=items().filter(x=>!(st(FV)[x.key]||{}).x&&!done(x)).length;return n?n+" içerik incelemede":""},box:rvBox,hide:()=>!legalOn()};
/* ---------- 3) Kapasite planı ---------- */
const PT=[["blog","Blog yazısı",240,["editor","copywriter","seo"]],["sosyal","Sosyal paylaşım",60,["social","designer","copywriter"]],["mailing","Mailing",90,["crm","copywriter"]],["etkinlik","Etkinlik",960,["manager","social"]],["urun","Ürün / hizmet sayfası",180,["copywriter","editor","web"]],["ads","Google Ads grubu",45,["ads"]],["meta","Meta kreatifi",60,["designer","ads"]]];
function counts(){let c={};c.blog=FI.ip_blogs&&shown(FI.ip_blogs)?BL.sorted().length:0;c.sosyal=window.SP&&FI.ip_posts&&shown(FI.ip_posts)?SP.sorted().length:0;c.mailing=window.ML&&FI.ip_mails&&shown(FI.ip_mails)?ML.sorted().length:0;c.etkinlik=window.ET&&FI.ip_events_rec&&shown(FI.ip_events_rec)?ET.sorted().length:0;
 c.urun=FI.ip_products&&shown(FI.ip_products)?Object.keys(state.ip_products||{}).length:0;c.ads=window.GA&&FI.ip_gads_rec&&shown(FI.ip_gads_rec)?Object.values(GA.store()).reduce((a,r)=>a+Object.keys(r.g||{}).length,0):0;c.meta=FI.ip_meta_kr&&shown(FI.ip_meta_kr)?Object.keys(st("ip_meta_kr")).length:0;return c}
function roles(){let r=labs("mk_roles");return r.length?r:[["manager","Pazarlama yöneticisi"]]}
function plan(){let S=st(FP),C=counts(),R=roles(),rv=R.map(x=>x[0]),rate=state.mk_labor_cost==="rate"?mkNum("mk_labor_rate"):0;
 let rows=PT.map(([t,l,dk,pref])=>{let m=+(S.sure||{})[t]||dk,ro=(S.rol||{})[t]||pref.find(p=>rv.includes(p))||rv[0];return {t,l,n:C[t]||0,dk:m,rol:ro,saat:(C[t]||0)*m/60}});
 let by={};rows.forEach(x=>by[x.rol]=(by[x.rol]||0)+x.saat);let rr=R.map(([v,l])=>{let h=by[v]||0,k=+(S.kap||{})[v]||0;return {v,l,h,k,p:k?h/k*100:null}});return {rows,rr,rate,tot:rows.reduce((a,x)=>a+x.saat,0)}}
const f1=n=>(Math.round(n*10)/10).toLocaleString("tr-TR");
function planBox(f){let S=st(FP),P=plan(),R=roles();
 let t1=`<div class="tw lgTw"><table><tr><th>İçerik</th><th>Kayıt</th><th>Süre / adet (dk)</th><th>Rol</th><th>Saat</th>${P.rate?"<th>Maliyet</th>":""}</tr>${P.rows.map(x=>`<tr><td>${E(x.l)}</td><td>${x.n}</td><td><input class="control" type="text" data-f="${FP}" data-pg="sure" data-t="${x.t}" value="${E(x.dk)}" aria-label="${E(x.l)} süre"></td><td><select class="control" data-native data-f="${FP}" data-pg="rol" data-t="${x.t}" aria-label="${E(x.l)} rol">${R.map(([v,l])=>`<option value="${E(v)}"${v===x.rol?" selected":""}>${E(l)}</option>`).join("")}</select></td><td>${f1(x.saat)}</td>${P.rate?`<td>${Math.round(x.saat*P.rate).toLocaleString("tr-TR")} TL</td>`:""}</tr>`).join("")}<tr><th>Toplam</th><th></th><th></th><th></th><th>${f1(P.tot)}</th>${P.rate?`<th>${Math.round(P.tot*P.rate).toLocaleString("tr-TR")} TL</th>`:""}</tr></table></div>`;
 let t2=`<div class="tw lgTw"><table><tr><th>Rol</th><th>Planlanan saat</th><th>Dönem kapasitesi (saat)</th><th>Doluluk</th></tr>${P.rr.map(x=>`<tr><td>${E(x.l)}</td><td>${f1(x.h)}</td><td><input class="control" type="text" data-f="${FP}" data-pg="kap" data-t="${x.v}" value="${E((S.kap||{})[x.v]||"")}" placeholder="örn. 120" aria-label="${E(x.l)} kapasite"></td><td>${x.p==null?"—":`<span class="prPct${x.p>100?"":" ok"}">%${Math.round(x.p)}${x.p>100?" — aşım":""}</span>`}</td></tr>`).join("")}</table></div>`;
 return shell(f,"lgPlan",`<div class="prHead"><p>Dönemin tahmini iş yükü: <b>${f1(P.tot)} saat</b>${P.rate?` · ≈ ${Math.round(P.tot*P.rate).toLocaleString("tr-TR")} TL (saat ${P.rate.toLocaleString("tr-TR")} TL)`:""}. Kayıt sayıları İçerik Planlama'dan; gerçekleşen süreler şablonun İş Gücü sekmesinde “⏱ Süre gir” ile girilir.</p></div>`,sec("İçerik türüne göre",t1)+sec("Rol kapasitesi",t2))}
function planRule(){let P=plan(),ov=P.rr.filter(x=>x.p!=null&&x.p>100);return P.tot?`İş gücü kapasite planı: dönemde tahmini ${f1(P.tot)} saat (${P.rows.filter(x=>x.n).map(x=>`${x.l} ${x.n} × ${x.dk} dk`).join(", ")})${P.rate?`, ≈ ${Math.round(P.tot*P.rate).toLocaleString("tr-TR")} TL`:""}.${ov.length?` Kapasite aşımı: ${ov.map(x=>`${x.l} %${Math.round(x.p)}`).join(", ")} — iş dağılımı ya da takvim gözden geçirilir.`:""} Gerçekleşen süreler İş Gücü sekmesinde dakika olarak girilir ve tahminle karşılaştırılır.`:""}
if(FI[FP])window.REC[FP]={isset:()=>plan().tot>0||Object.keys(st(FP)).length>0,rule:planRule,sum:()=>{let P=plan();return P.tot?f1(P.tot)+" saat":""},box:planBox};
/* ---------- olaylar ---------- */
function put(fid,k,p,v){let S=st(fid);if(fid===FG){let r=S[k]=S[k]||{};if(v==="")delete r[p];else r[p]=v;state[FG]=S;commit(FG,false);let d=document.querySelector(`.lgGen [data-gid="${CSS.escape(k)}"]>summary`);if(d)d.innerHTML=gHead(k,r);return}
 if(fid===FV){let r=S[k]=S[k]||{};if(v==="")delete r[p];else r[p]=v;if(!Object.keys(r).length)delete S[k];state[FV]=S;commit(FV,false)}}
document.addEventListener("toggle",e=>{let d=e.target;if(!(d instanceof HTMLDetailsElement)||!d.closest(".lgBox"))return;let id=d.dataset.gid||d.dataset.lk;if(!id)return;if(!d.open){OPEN.delete(id);return}OPEN.add(id);let b=d.querySelector(":scope>.prBody");if(b&&!b.children.length)b.innerHTML=d.dataset.gid?gForm(id,st(FG)[id]||{}):rvForm(items().find(x=>x.key===id)||{why:[],key:id},st(FV)[id]||{})},true);
document.addEventListener("input",e=>{let t=e.target;if(!t.closest||!t.closest(".lgBox")||!t.dataset.f)return;if(!requireProject()){refreshField(t.dataset.f);return}
 if(t.dataset.pg){let S=st(FP),o=S[t.dataset.pg]=S[t.dataset.pg]||{},v=t.value.trim();if(v==="")delete o[t.dataset.t];else o[t.dataset.t]=t.dataset.pg==="rol"?v:String(+v.replace(",",".")||"");if(!o[t.dataset.t])delete o[t.dataset.t];if(!Object.keys(o).length)delete S[t.dataset.pg];state[FP]=S;commit(FP,false);if(t.tagName==="SELECT")refreshField(FP);return}
 if(t.dataset.m)put(t.dataset.f,JSON.parse(t.dataset.r),t.dataset.m,t.value)},true);
document.addEventListener("change",e=>{let t=e.target;if(!t.closest||!t.closest(".lgBox"))return;if(t.dataset.pg&&t.tagName==="INPUT"){refreshField(FP);return}if(t.matches("select[data-f]"))t.dispatchEvent(new Event("input",{bubbles:true}))},true);
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".lgBox button");if(!b)return;
 if(b.hasAttribute("data-lprompt")){let tx=prompt();window.__lgPrompt=tx;(navigator.clipboard?navigator.clipboard.writeText(tx):Promise.reject()).then(()=>{b.textContent="Talimat kopyalandı"},()=>{});return}
 if(!requireProject())return;
 if(b.hasAttribute("data-add")){let S=st(FG),n=sortK(S).map(k=>+((k.match(/\d+/)||[0])[0])).reduce((a,c)=>Math.max(a,c),0)+1,id="HG-"+String(n).padStart(2,"0");S[id]={d:today(),durum:"bek"};state[FG]=S;OPEN.add(id);commit(FG,true);return}
 if(b.hasAttribute("data-del")){let k=JSON.parse(b.dataset.r),S=st(FG);if(!confirm("Bu değerlendirme silinsin mi?"))return;delete S[k];state[FG]=S;commit(FG,true);return}
 if(b.hasAttribute("data-lx")){let k=JSON.parse(b.dataset.r),S=st(FV),r=S[k]=S[k]||{};if(r.x)delete r.x;else r.x=1;if(!Object.keys(r).length)delete S[k];state[FV]=S;commit(FV,true)}},true);
/* ---------- aktarım ---------- */
function exportAll(B){if(B.hukuk&&legalOn()){let H=B.hukuk,G=st(FG),bs=labs("mk_legal_basis").map(x=>x[1]).join(", ");
  let gn=sortK(G).map(i=>{let r=G[i];return {id:i.toLowerCase(),d:DRE.test(r.d||"")?r.d:today(),durum:DL[r.durum]?r.durum:"bek",kisi:r.kisi||"",kapsam:r.kapsam||"",gorus:r.gorus||"",dayanak:r.dayanak||"",maddeler:lines(r.maddeler)}});if(gn.length)H.genel=gn;
  let S=st(FV),L=items().filter(x=>!(S[x.key]||{}).x&&x.hk!=="yok");if(L.length)H.kayitlar=L.map((x,i)=>({id:"hk-"+String(i+1).padStart(3,"0"),tur:x.tur,ref:x.ref,d:DRE.test(x.d||"")?x.d:today(),durum:{uygun:"uygun",degisiklik:"duzelt",inc:"inc",sartli:"sartli",duzelt:"duzelt",red:"red"}[x.hk]||"bek",kisi:(S[x.key]||{}).kisi||"",gorus:"Ön tarama: "+x.why.map(w=>w[1]).join("; ")+"."+((S[x.key]||{}).not?" Not: "+S[x.key].not:"")+(x.hkn?" Kayıt notu: "+x.hkn:""),dayanak:bs,maddeler:x.why.filter(w=>w[2].length).map(w=>`${w[1]}: ${w[2].join(", ")} — kanıt / izin yoksa düzeltin`)}));
  let K=[...new Set(gn.map(g=>g.kisi).concat(L.map(x=>(S[x.key]||{}).kisi)).filter(Boolean))];if(K.length)H.kisiler=[...new Set((H.kisiler||[]).concat(K))];
  if(L.length)H.notlar=(Array.isArray(H.notlar)?H.notlar:[]).concat([`İnceleme listesi İçerik Planlama'dan çıkarıldı: ${L.length} içerik, ${L.filter(x=>!x.hk||x.hk==="bek"||x.hk==="bekliyor").length} tanesi “Beklemede”. İşaretler otomatik ön taramadır; görüşü hukukçu yazar.`]);
  if(state.mk_flow==="legal"||state.mk_flow_legal_required===true)B.akis=Object.assign({},B.akis,{hukukZorunlu:true})}
 if(B.isGucu&&FI[FP]&&shown(FI[FP])){let P=plan();if(P.tot){let ov=P.rr.filter(x=>x.p!=null&&x.p>100);B.isGucu.notlar=["Süreler içerik penceresindeki ⏱ Süre gir düğmesinden dakika olarak girilir.",`Dönem tahmini: ${f1(P.tot)} saat — ${P.rows.filter(x=>x.n).map(x=>`${x.l} ${x.n} × ${x.dk} dk`).join(", ")}.`,`Rol başına: ${P.rr.filter(x=>x.h).map(x=>`${x.l} ${f1(x.h)} sa${x.k?` / kapasite ${f1(x.k)} sa`:""}`).join(", ")}.`].concat(ov.length?[`Kapasite aşımı: ${ov.map(x=>x.l+" %"+Math.round(x.p)).join(", ")}.`]:[])}}}
if(typeof mkPlanData==="function"){const _pd=mkPlanData;mkPlanData=function(){let B=_pd.apply(this,arguments);try{exportAll(B)}catch(e){console.error("Hukuk / iş gücü aktarımı",e)}return B}}
if(typeof mkIssues==="function"){const _mi=mkIssues;mkIssues=function(){let L=_mi.apply(this,arguments);let c=(fid,t)=>`<button type="button" class="linkBtn" onclick="goToField('ip_legal','${fid}')">İçerik Planlama › Hukuk & İş Gücü › ${t}</button>`;
 if(FI[FP]&&shown(FI[FP])){let ov=plan().rr.filter(x=>x.p!=null&&x.p>100);if(ov.length)L.push(`İş gücü kapasite aşımı: ${ov.map(x=>`${x.l} %${Math.round(x.p)}`).join(", ")} — ${c(FP,"Kapasite Planı")}.`)}
 if(legalOn()&&(state.mk_flow==="legal"||state.mk_flow_legal_required===true)){let n=items().filter(x=>!(st(FV)[x.key]||{}).x&&!done(x)).length;if(n)L.push(`${n} içerik hukuk incelemesi bekliyor; onay akışında hukuk zorunlu — ${c(FV,"İnceleme Listesi")}.`)}return L}}
window.LG={items,scan,plan,prompt};
})();
