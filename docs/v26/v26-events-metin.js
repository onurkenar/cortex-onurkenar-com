/* Etkinlik Kayıtları — aktivite metinleri (2026-12-29, kullanıcı isteği; etkinlik kılavuzunun "Ayrıntı ve metinler" penceresi).
   Her aktivite satırında katlanır, salt okunur "Metinler": plan dosyasının etkinlik bloğu (window.etExport + ETX.plan) üretilir,
   şablonun gösterirken doldurduğu {link} {ad} {kisaAd} {tarih} {gun} {saat} {format} {ucret} burada şablonun etMetin / etUrl
   biçimiyle doldurulur. Kayıtta karşılığı boş olan yer tutucu olduğu gibi kalır ve vurgulanır. Metin yalnız açılınca üretilir;
   açık bölümler yeniden çizimde korunur. State, plan JSON, kural ve prompt değişmez.
   Kaynak docs/v26/v26-events-metin.{js,css} → docs/v26/etkinlik_metin_ekle.py */
(function(){
if(!FI.ip_events_rec||!window.ETX)return;
const OPEN=new Set(),AY=["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"],GUN=["Pazar","Pazartesi","Salı","Çarşamba","Perşembe","Cuma","Cumartesi"];
const TRE=/^([01]\d|2[0-3]):[0-5]\d$/,URLRE=/^(https?:\/\/\S+|\/(?!\/)\S*)$/i;
const PH=/\{\{[^{}]*\}\}|\{[a-zA-ZçğıöşüÇĞİÖŞÜ]+\}|\[KATILIM BAĞLANTISI\]|\[KAYIT BAĞLANTISI\]|\[3 ÇIKARIM\]/g;
/* yer tutucu → [etiket, kayıt alanı] */
const FLD={"[KATILIM BAĞLANTISI]":["Katılım bağlantısı","katilim"],"[KAYIT BAĞLANTISI]":["Oturum kaydı bağlantısı","kayit"],"[3 ÇIKARIM]":["Üç ana çıkarım","cikarim"],"{ad}":["Etkinlik adı","ad"],"{kisaAd}":["Kısa ad","kisaAd"],
 "{tarih}":["Başlangıç ve bitiş saati","bas"],"{saat}":["Başlangıç ve bitiş saati","bas"],"{format}":["Format","format"],"{ucret}":["Ücret","ucret"],"{link}":["Etkinlik sayfası","yol"],"{{ALAN_ADI}}":["Alan adı","@domain"]};
const fmtD=s=>{let d=new Date(s+"T12:00:00");return d.getDate()+" "+AY[d.getMonth()]+" "+d.getFullYear()+" "+GUN[d.getDay()]};
const full=v=>String(v||"").trim()!=="";
const store=()=>window.ET?ET.store():{};
/* plan verisi: aynı görevdeki çizimlerde bir kez üretilir */
let PB=null;
function base(){if(!PB){let B=mkPlanData();PB={marka:B.marka||{},etkinlikler:B.etkinlikler||{},ev:{}};setTimeout(()=>PB=null)}return PB}
function event(id){let P=base();if(id in P.ev)return P.ev[id];let o=window.etExport(P,id).L[0];if(!o)return P.ev[id]=null;
 let notes={};o.aktiviteler.forEach(a=>notes[a.id]=a.not||"");ETX.plan({marka:P.marka,etkinlikler:P.etkinlikler},[o]);return P.ev[id]={o,notes}}
const site=P=>String(P.marka.site||"").replace(/\/$/,"");
/* şablonun etUrl'si */
function etUrl(P,o,aid,kanal){let c=(P.etkinlikler.kanallar||[]).find(x=>x.k===kanal)||{kaynak:kanal,ortam:"social"},u=site(P)+(o.yol||"");
 return u+(u.includes("?")?"&":"?")+"utm_source="+c.kaynak+"&utm_medium="+c.ortam+"&utm_campaign="+(o.utm||("etkinlik-"+o.id.toLowerCase()))+"&utm_content="+String(aid).toLowerCase()}
function data(id,aid){let r=store()[id];if(!r)return null;let X=event(id);if(!X)return null;let P=base(),o=X.o,a=o.aktiviteler.find(x=>x.id===aid);if(!a)return null;
 let yol=String(o.yol||"").trim(),abs=/^https?:/i.test(yol),badYol=!!yol&&(abs||!URLRE.test(yol)),
  saat=TRE.test(o.bas||"")&&TRE.test(o.bit||"")?o.bas+"–"+o.bit:"",url=badYol?"":etUrl(P,o,a.id,a.kanal),
  V=[["{link}",url],["{ad}",full(r.ad)?o.ad:""],["{kisaAd}",full(r.kisaAd)||full(r.ad)?o.kisaAd:""],["{tarih}",saat?fmtD(o.d)+", "+saat:""],["{gun}",fmtD(o.d)],["{saat}",saat],["{format}",o.format],["{ucret}",o.ucret]],
  fill=v=>{v=String(v);if(badYol){let w=etUrl(P,o,a.id,"whatsapp");v=v.split(w).join("{link}")}V.forEach(([k,x])=>{if(full(x))v=v.split(k).join(x)});return v},
  warn=[];
 if(badYol)warn.push([abs?"Etkinlik sayfası tam adres yazılmış; plan bağlantıyı alan adının sonuna ekler. “/etkinlikler/…” gibi bir yol girin.":"Etkinlik sayfası “/” ile başlayan bir yol olmalı; bağlantı kurulmadı.","yol"]);
 else if(!yol&&(a.link||(a.alanlar||[]).some(x=>String(x[1]).includes("{link}"))))warn.push(["Etkinlik sayfası boş; bağlantı ana sayfaya gider.","yol"]);
 if(!saat)warn.push(["Başlangıç ve bitiş saati girilmeden bu etkinlik plan dosyasına aktarılmaz.","bas"]);
 let links=[];if(a.link){links.push(["UTM’li etkinlik bağlantısı",url||"{link}"]);
  if(a.kanal!=="whatsapp"&&(a.alanlar||[]).some(x=>/^WhatsApp/.test(x[0])))links.push(["WhatsApp Kanalı bağlantısı",url?etUrl(P,o,a.id,"whatsapp"):"{link}"])}
 let fields=(a.alanlar||[]).map(x=>[x[0],fill(x[1]),x[2]]),todo=(a.maddeler||[]).map(fill),n0=X.notes[aid],
  note=n0&&String(a.not||"").startsWith(n0)?fill(n0):"";
 return {links,fields,todo,note,warn}}
const mark=v=>E(v).replace(PH,m=>`<mark class="etPh">${m}</mark>`);
const clen=(label,t)=>[...(/bağlantı 23 sayılır/.test(label)?t.replace(/https?:\/\/\S+/g,"x".repeat(23)):t)].length;
const goBtn=f=>f==="@domain"?`<button type="button" class="linkBtn" data-etd>Alanı aç</button>`:`<button type="button" class="linkBtn" data-etf2="${E(f)}">Alanı aç</button>`;
function body(id,aid){let D=data(id,aid);if(!D)return `<p class="prHint">Metinler için etkinlik tarihi gerekli.</p>`;
 let all=[...D.links.map(x=>x[1]),...D.fields.map(x=>x[1]),...D.todo,D.note].join("\n"),miss=new Map();
 (all.match(PH)||[]).forEach(t=>{let f=FLD[t];miss.set(f?f[0]:t,f?f[1]:"")});
 let sec=(title,extra,text,btn)=>`<div class="etTxS"><h5><span>${E(title)}${extra}</span>${btn}</h5><div class="etTxt">${mark(text)}</div></div>`,
  cp=(k,label)=>`<button type="button" class="linkBtn" data-etcp="${k}" aria-label="${E(label+" — kopyala")}">Kopyala</button>`;
 return (D.warn.length?D.warn.map(([w,f])=>`<p class="etTxW">${E(w)} ${goBtn(f)}</p>`).join(""):"")+
  (miss.size?`<p class="etTxW etTxM"><b>Doldurulacak alanlar:</b> ${[...miss].map(([t,f])=>`<span>${E(t)}${f?" "+goBtn(f):""}</span>`).join(" · ")}</p>`:"")+
  D.links.map((x,i)=>sec(x[0],"",x[1],cp("l"+i,x[0]))).join("")+
  (D.todo.length?`<div class="etTxS"><h5><span>Yapılacaklar</span></h5><ul class="etTxt">${D.todo.map(t=>`<li>${mark(t)}</li>`).join("")}</ul></div>`:"")+
  D.fields.map((x,i)=>{let n=x[2]?clen(x[0],x[1]):0;return sec(x[0],x[2]?` <span class="etCnt${n>x[2]?" bad":""}">${n}/${x[2]}${n>x[2]?" · sınır aşıldı":""}</span>`:"",x[1],cp("f"+i,x[0]))}).join("")+
  (D.note?`<p class="prHint etTxN">${mark(D.note)}</p>`:"")+
  (D.fields.length?`<div class="etTxA"><button type="button" class="prAdd" data-etcp="all">Tümünü kopyala</button></div>`:"")+
  `<p class="etTxC" aria-live="polite"></p>`}
window.ETM={data,clen};
const _prog=ETX.prog;
ETX.prog=function(id,r,a){let o=OPEN.has(a.aid),h="";if(o)try{h=body(id,a.aid)}catch(e){console.error("Etkinlik metinleri",e)}
 return _prog.apply(this,arguments)+`<details class="etTx" data-tx="${E(a.aid)}" data-id="${E(id)}"${o?" open":""}><summary aria-label="${E(a.baslik+" — metinler")}">Metinler</summary><div class="etTxB">${h}</div></details>`};
const draw=d=>{let b=d.querySelector(".etTxB");if(b)b.innerHTML=body(d.dataset.id,d.dataset.tx)};
/* kayıt alanı değişince açık bölümler yenilenir */
let T=null;const _put=ETX.onPut;
ETX.onPut=function(id,p,d){_put.apply(this,arguments);clearTimeout(T);T=setTimeout(()=>d.querySelectorAll("details.etTx[open]").forEach(draw),250)};
document.addEventListener("toggle",e=>{let d=e.target;if(!(d instanceof HTMLDetailsElement)||!d.matches("details.etTx"))return;
 if(d.open){OPEN.add(d.dataset.tx);let b=d.querySelector(".etTxB");if(b&&!b.children.length)draw(d)}else OPEN.delete(d.dataset.tx)},true);
/* kopyalama ve "Alanı aç"; v26-events'in düğme dinleyicisinden önce (salt okunur, proje kilidi aranmaz) */
function copy(d,b){let D=data(d.dataset.id,d.dataset.tx),k=b.dataset.etcp;if(!D)return;
 let text=k==="all"?D.fields.map(x=>x[0]+":\n"+x[1]).join("\n\n"):k[0]==="l"?D.links[+k.slice(1)][1]:D.fields[+k.slice(1)][1],msg=d.querySelector(".etTxC");
 const done=()=>{let t=b.textContent;if(t!=="Kopyalandı"){b.textContent="Kopyalandı";setTimeout(()=>b.textContent=t,1500)}msg.textContent="Kopyalandı"},
  fail=()=>{let el=k==="all"?null:b.closest(".etTxS").querySelector(".etTxt");msg.textContent="Kopyalanamadı; metin seçildi, Ctrl / ⌘ + C ile kopyalayın.";
   if(!el){el=document.createElement("textarea");el.className="control";el.rows=6;el.readOnly=true;el.value=text;el.setAttribute("aria-label","Tüm metinler");msg.after(el);el.select();return}
   getSelection().selectAllChildren(el)};
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(text).then(done,fail);else fail()}
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".etBox details.etTx button");if(!b)return;e.stopImmediatePropagation();e.preventDefault();
 let d=b.closest("details.etTx");
 if(b.hasAttribute("data-etcp"))return copy(d,b);
 if(b.hasAttribute("data-etd"))return goToField("oc_identity","domain_name");
 let rec=b.closest(".prRec"),x=rec&&rec.querySelector(`[data-m="${b.dataset.etf2}"]`);if(x){x.scrollIntoView({block:"center"});x.focus({preventScroll:true})}},true);
})();
