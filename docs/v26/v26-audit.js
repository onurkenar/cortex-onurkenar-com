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
   Bulgu yokken ve yeni kararlar verilmemişken denetim promptu yalnız karşılaştırma bölümündeki numaralar ve yeni bölümler kadar değişir. */
(function(){
"use strict";
if(typeof auPrompt!=="function"||typeof auIssues!=="function"||typeof auExportBox!=="function")return;
const has=id=>typeof auOn==="function"&&auOn(id),
 val=id=>String(state[id]==null?"":state[id]).trim(),
 sel=(id,v)=>has(id)&&Array.isArray(state[id])&&state[id].includes(v),
 purpose=()=>has("au_purpose")?state.au_purpose:"general",
 own=()=>state.au_site!=="other",
 today=()=>{let d=new Date();return d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0")+"-"+String(d.getDate()).padStart(2,"0")},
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
const ST={open:"Açık",fixed:"Düzeltildi",verified:"Doğrulandı",accepted:"Kabul edildi"},PR=["P0","P1","P2","P3"],
 LIM={items:1000,str:4000,urls:50,file:5*1024*1024},
 cut=(x,n)=>String(x==null?"":x).replace(/\u0000/g,"").trim().slice(0,n||LIM.str),
 pri=p=>{let i=PR.indexOf(p);return i<0?9:i};
let SEL=new Set(),FL={st:"active",p:""},MSG="";
function data(){let x=state.au_findings;return x&&typeof x==="object"&&x.items&&typeof x.items==="object"?x:null}
function list(){let D=data();if(!D)return [];return Object.keys(D.items).filter(id=>/^[A-Za-z0-9._-]{1,48}$/.test(id)&&D.items[id]&&typeof D.items[id]==="object").map(id=>{let o=Object.assign({},D.items[id],{id});if(!PR.includes(o.p))o.p="P2";if(!ST[o.st])o.st="open";if(!Array.isArray(o.urls))o.urls=[];return o}).sort((a,b)=>pri(a.p)-pri(b.p)||a.id.localeCompare(b.id,"tr",{numeric:true}))}
function normP(v){let s=String(v||"").toUpperCase(),m=s.match(/P\s*([0-3])/);if(m)return "P"+m[1];let n=typeof norm==="function"?norm(v):s.toLowerCase();return /kritik|critical/.test(n)?"P0":/yuksek|high/.test(n)?"P1":/dusuk|low/.test(n)?"P3":"P2"}
function normId(v,k){let s=cut(v,40).replace(/[^A-Za-z0-9._-]/g,"");return s||("SEO-"+String(k+1).padStart(3,"0"))}
function parse(txt){let j;try{j=JSON.parse(txt)}catch(e){throw new Error("Dosya JSON olarak okunamadı.")}
 if(Array.isArray(j))j={findings:j};if(!j||typeof j!=="object")throw new Error("Dosyada bulgu yok.");
 if(Array.isArray(j.fixed)&&!Array.isArray(j.findings))return {fixed:j.fixed.map(x=>normId(x,0))};
 let A=j.findings||j.bulgular;if(!Array.isArray(A))throw new Error("Dosyada “findings” listesi yok. Denetim promptunun ürettiği bulgu dosyasını seçin.");
 if(A.length>LIM.items)throw new Error("Dosyada "+A.length+" bulgu var; en çok "+LIM.items+" bulgu içe aktarılabilir.");
 let seen=new Set(),items=A.filter(o=>o&&typeof o==="object").map((o,k)=>{let id=normId(o.id||o.kimlik,k);while(seen.has(id))id=id+"-"+(k+1);seen.add(id);
  let st=String(o.status||o.durum||"").toLowerCase();
  return {id,t:cut(o.title||o.baslik,300)||id,sec:cut(o.section||o.bolum,120),chk:cut(o.check||o.kontrol,160),p:normP(o.priority||o.oncelik),imp:cut(o.impact||o.etki,60),eff:cut(o.effort||o.caba,60),ev:cut(o.evidence||o.kanit),urls:(Array.isArray(o.urls||o.adresler)?(o.urls||o.adresler):[]).map(u=>cut(u,500)).filter(Boolean).slice(0,LIM.urls),n:Math.max(0,parseInt(o.count||o.sayi,10)||0),rec:cut(o.recommendation||o.oneri),ver:cut(o.verification||o.dogrulama,1500),basis:cut(o.basis||o.dayanak,600),res:/resolved|cozuldu|çözüldü|fixed|duzeldi|düzeldi/.test(st)}});
 return {items,site:cut(j.site,300),date:/^\d{4}-\d{2}-\d{2}$/.test(String(j.date||""))?j.date:""}}
function merge(P){let D=data()||{v:1,runs:[],items:{}},d=today(),n={add:0,upd:0,res:0,reo:0,fix:0},keys=["t","sec","chk","p","imp","eff","ev","urls","n","rec","ver","basis"];
 if(P.fixed){P.fixed.forEach(id=>{let o=D.items[id];if(o&&o.st==="open"){o.st="fixed";o.sd=d;n.fix++}})}
 else P.items.forEach(x=>{let o=D.items[x.id];
  if(x.res){if(o){if(o.st!=="accepted"){o.st="verified";o.sd=d}o.last=d;n.res++}return}
  if(o){keys.forEach(k=>o[k]=x[k]);o.last=d;if(o.st==="fixed"||o.st==="verified"){o.st="open";o.sd=d;o.reo=1;n.reo++}else n.upd++}
  else{if(Object.keys(D.items).length>=LIM.items)return;let y={};keys.forEach(k=>y[k]=x[k]);D.items[x.id]=Object.assign(y,{st:"open",sd:d,first:d,last:d});n.add++}});
 if(!P.fixed){D.runs=(D.runs||[]).concat([{d:P.date||d,site:P.site||"",n:P.items.length}]).slice(-20)}
 state.au_findings=D;return n}
function msgOf(n){let a=[];if(n.add)a.push(n.add+" yeni bulgu");if(n.upd)a.push(n.upd+" bulgu güncellendi");if(n.res)a.push(n.res+" bulgu doğrulandı (düzelmiş)");if(n.reo)a.push(n.reo+" bulgu yeniden açıldı");if(n.fix)a.push(n.fix+" bulgu Düzeltildi olarak işaretlendi");return a.length?a.join(", ")+".":"Dosyada eşleşen ya da yeni bulgu yok."}
function persist(){if(typeof save==="function")save();redraw()}
function redraw(){let el=document.getElementById("auFind");if(el)el.outerHTML=box();let lk=document.getElementById("auFindLink");if(lk)lk.outerHTML=linkBox();let ex=document.querySelector("#auExport .mkIssues, #auExport .mkOk");if(ex&&typeof auIssues==="function"){let I=auIssues();ex.outerHTML=I.length?`<ul class="mkIssues">${I.map(x=>`<li>${x}</li>`).join("")}</ul>`:`<p class="mkOk">Eksik bilgi yok.</p>`}}
function importText(txt){if(!requireProject())return;let P;try{P=parse(txt)}catch(e){MSG="⚠ "+e.message;redraw();return}let n=merge(P);MSG=msgOf(n);persist()}

const AUF=window.AUF={
 pick(){if(!requireProject())return;let i=document.createElement("input");i.type="file";i.accept=".json,application/json";i.onchange=()=>{let f=i.files&&i.files[0];if(!f)return;if(f.size>LIM.file){MSG="⚠ Dosya 5 MB'tan büyük.";redraw();return}f.text().then(importText)};i.click()},
 paste(){let t=document.getElementById("aufPaste");if(t&&t.value.trim())importText(t.value)},
 st(id,v){if(!requireProject()){redraw();return}let D=data();if(!D||!D.items[id]||!ST[v])return;D.items[id].st=v;D.items[id].sd=today();delete D.items[id].reo;persist()},
 note(id,v){if(!requireProject())return;let D=data();if(!D||!D.items[id])return;let t=cut(v,2000);if(t)D.items[id].note=t;else delete D.items[id].note;if(typeof save==="function")save()},
 tog(id,on){on?SEL.add(id):SEL.delete(id);let b=document.getElementById("aufFixN");if(b)b.textContent=fixSet().length},
 selTop(){SEL=new Set(list().filter(x=>x.st==="open"&&(x.p==="P0"||x.p==="P1")).map(x=>x.id));redraw()},
 selNone(){SEL.clear();redraw()},
 filt(k,v){FL[k]=v;redraw()},
 clear(){if(!requireProject())return;if(!confirm("Bütün denetim bulguları ve durumları silinsin mi? Bu işlem geri alınamaz (önce SEO Denetimi JSON'unu indirebilirsiniz)."))return;delete state.au_findings;SEL.clear();MSG="Bulgular silindi.";persist()},
 async copy(btn){let t=fixPrompt(),ok=true;try{await navigator.clipboard.writeText(t)}catch(e){ok=false}if(!ok){let d=document.getElementById("aufPrev");if(d){d.open=true;let b=d.querySelector("textarea");b.value=t;b.focus();b.select()}}if(btn){let o=btn.textContent;btn.textContent=ok?"Kopyalandı ✓":"Kopyalanamadı — önizlemeden kopyalayın";setTimeout(()=>btn.textContent=o,ok?1200:3500)}},
 dl(){mkSave(fixPrompt(),"seo-duzeltme-"+(typeof auBase==="function"?auBase():"site")+".md","text/markdown")},
 prev(d){if(d.open)d.querySelector("textarea").value=fixPrompt()},
 csv(){let q=v=>'"'+String(v==null?"":v).replace(/"/g,'""')+'"',L=list(),h=["Kimlik","Öncelik","Durum","Başlık","Bölüm","Kontrol","Etki","Çaba","Etkilenen adres","Örnek adres","Öneri","Not"];mkSave("﻿"+[h.map(q).join(";")].concat(L.map(x=>[x.id,x.p,ST[x.st]||x.st,x.t,x.sec,x.chk,x.imp,x.eff,x.n||"",(x.urls||[])[0]||"",x.rec,x.note||""].map(q).join(";"))).join("\r\n"),"seo-bulgulari-"+(typeof auBase==="function"?auBase():"site")+".csv","text/csv")}
};

function fixSet(){let L=list(),s=L.filter(x=>SEL.has(x.id));return s.length?s:L.filter(x=>x.st==="open")}
function fixPrompt(){let T=fixSet(),site=auSite()||"(adres belirtilmedi)",P=[],p=x=>P.push(x);
 p("SEO DÜZELTMELERİ — "+site);p("Hazırlanma tarihi: "+today()+" · Cortex Configurator ile üretildi");p("");
 p("GÖREV");p(`Aşağıdaki ${T.length} SEO denetim bulgusunu sitenin kaynak kodunda (ya da gerekiyorsa yönetim panelinde, adım adım tarif ederek) düzelt. Bulgular Cortex Configurator'da kimlikleriyle takip ediliyor; kimlikleri değiştirme.`);p("");
 p("ÇALIŞMA KURALLARI");["Önce her bulgunun kanıtını yeniden kontrol et; sorun artık yoksa düzeltme yapma, “Zaten düzelmiş” diye raporla.","Öncelik sırasıyla çalış: P0, P1, P2, P3. Aynı şablondan kaynaklanan bulguları şablonda bir kez düzelt.","CLAUDE-TALIMATLARI.md'deki proje kararlarıyla çelişen bir düzeltme gerekiyorsa uygulamadan önce bana sor.","Yalnız bu bulgularla ilgili değişiklik yap; ilgisiz yeniden düzenleme yapma. Canlı sunucuya, Search Console'a ya da analitik hesaplarına doğrudan yazma; panelde yapılması gereken değişiklikleri menü yoluyla adım adım yaz.","Her düzeltmeden sonra bulgudaki doğrulama yöntemini çalıştır ve sonucunu not et.","Sonunda bir tablo ver: kimlik, sonuç (Düzeltildi / Zaten düzelmiş / Panelde yapılmalı / Ertelendi — gerekçesiyle), değişen dosyalar, doğrulama sonucu. Ardından düzeltilen kimlikleri Cortex'e aktarmam için şu biçimde bir JSON ver: {\"fixed\": [\"SEO-001\", \"SEO-004\"]}"].forEach((x,i)=>p(`${i+1}. ${x}`));
 p("");p("BULGULAR");if(!T.length)p("Açık bulgu yok.");
 T.forEach(x=>{p("");p(`${x.id} [${x.p}] ${x.t}`);if(x.sec||x.chk)p("- Bölüm / kontrol: "+[x.sec,x.chk].filter(Boolean).join(" › "));if(x.imp||x.eff)p("- Etki / çaba: "+[x.imp,x.eff].filter(Boolean).join(" / "));if(x.ev)p("- Kanıt: "+x.ev);let u=x.urls||[];if(u.length)p("- Etkilenen adresler"+(x.n?` (${x.n})`:"")+":\n"+u.slice(0,10).map(y=>"   - "+y).join("\n")+(u.length>10?`\n   - … ${u.length-10} adres daha`:""));if(x.rec)p("- Öneri: "+x.rec);if(x.ver)p("- Doğrulama: "+x.ver);if(x.basis)p("- Dayanak: "+x.basis);if(x.note)p("- Not: "+x.note);if(x.reo)p("- Bu bulgu daha önce düzeltildi olarak işaretlenmişti ama son denetimde yeniden görüldü.")});
 return P.join("\n")}
window.auFixPrompt=function(guide){return list().some(x=>x.st==="open")?fixPrompt():(guide?"":fixPrompt())};

function jsonOn(){return sel("au_format","json")}
function box(){let L=list(),D=data(),c={},pc={};L.forEach(x=>{c[x.st]=(c[x.st]||0)+1;if(x.st==="open")pc[x.p]=(pc[x.p]||0)+1});
 let V=L.filter(x=>(FL.st==="active"?(x.st==="open"||x.st==="fixed"):FL.st?x.st===FL.st:true)&&(!FL.p||x.p===FL.p)),
  last=D&&D.runs&&D.runs.length?D.runs[D.runs.length-1]:null,
  note=MSG?`<p class="aufMsg" role="status">${E(MSG)}</p>`:"";MSG="";
 let hint=jsonOn()?"":`<p class="aufHint">Bulgu dosyasının üretilmesi için ${auLink("au_format","Denetim Raporu Çıktıları")}'nda “Makine okunur bulgu listesi (JSON)” seçili olmalı.</p>`;
 let imp=`<div class="mkBtns"><button type="button" class="btn${L.length?"":" dark"}" onclick="AUF.pick()">Bulgu dosyasını içe aktar (.json)</button></div><details class="mkHow"><summary>JSON'u yapıştırarak içe aktar</summary><textarea id="aufPaste" class="mkPromptBox" aria-label="Bulgu JSON'u" placeholder='{"findings": [{"id": "SEO-001", "title": "…", "priority": "P0", …}]}'></textarea><div class="mkBtns"><button type="button" class="btn" onclick="AUF.paste()">İçe aktar</button></div></details>`;
 if(!L.length)return `<section class="gCard auFind" id="auFind"><h3>Bulgu listesi</h3><p>Claude'un denetim sonunda ürettiği bulgu dosyasını (<code>seo-denetimi/bulgular.json</code>) buraya aktarın: her bulgunun durumunu (Açık, Düzeltildi, Doğrulandı, Kabul edildi) takip eder, seçtiğiniz bulgular için düzeltme promptu alırsınız; yeniden denetimde önceki bulgular prompta eklenir ve düzelenler kendiliğinden “Doğrulandı” olur.</p>${hint}${note}${imp}</section>`;
 let chip=(k,t,n)=>`<button type="button" class="aufChip${FL.st===k?" on":""}" aria-pressed="${FL.st===k}" onclick="AUF.filt('st','${k}')">${E(t)} <b>${n}</b></button>`,
  pchip=p=>`<button type="button" class="aufChip aufP${p}${FL.p===p?" on":""}" aria-pressed="${FL.p===p}" onclick="AUF.filt('p','${FL.p===p?"":p}')">${p} açık <b>${pc[p]||0}</b></button>`;
 let rows=V.slice(0,300).map(x=>{let u=x.urls||[];return `<div class="aufRow st-${x.st}"><input type="checkbox" aria-label="${E(x.id)} düzeltme promptuna ekle" ${SEL.has(x.id)?"checked":""} onchange="AUF.tog('${x.id}',this.checked)"><details><summary><span class="aufPr aufP${x.p}">${x.p}</span><span class="aufId">${E(x.id)}</span><span class="aufT">${E(x.t)}</span><span class="aufSt">${E(ST[x.st]||x.st)}${x.reo?" · yeniden görüldü":""}</span></summary><div class="aufBody">${x.sec||x.chk?`<p><b>Bölüm:</b> ${E([x.sec,x.chk].filter(Boolean).join(" › "))}</p>`:""}${x.imp||x.eff?`<p><b>Etki / çaba:</b> ${E([x.imp,x.eff].filter(Boolean).join(" / "))}</p>`:""}${x.ev?`<p><b>Kanıt:</b> ${E(x.ev)}</p>`:""}${u.length?`<p><b>Etkilenen adresler${x.n?` (${x.n})`:""}:</b></p><ul class="aufUrls">${u.slice(0,10).map(y=>`<li>${E(y)}</li>`).join("")}${u.length>10?`<li>… ${u.length-10} adres daha</li>`:""}</ul>`:""}${x.rec?`<p><b>Öneri:</b> ${E(x.rec)}</p>`:""}${x.ver?`<p><b>Doğrulama:</b> ${E(x.ver)}</p>`:""}${x.basis?`<p><b>Dayanak:</b> ${E(x.basis)}</p>`:""}<div class="aufCtl"><label>Durum <select data-native onchange="AUF.st('${x.id}',this.value)">${Object.keys(ST).map(k=>`<option value="${k}"${x.st===k?" selected":""}>${ST[k]}</option>`).join("")}</select></label><span class="aufDates">İlk görülme ${E(x.first||"-")} · son ${E(x.last||"-")}${x.sd?` · durum ${E(x.sd)}`:""}</span></div><label class="aufNote">Not<textarea rows="2" onchange="AUF.note('${x.id}',this.value)">${E(x.note||"")}</textarea></label></div></details></div>`}).join("");
 return `<section class="gCard auFind" id="auFind"><h3>Bulgu listesi</h3><p>${L.length} bulgu${last?` · son içe aktarma ${E(last.d)}${last.site?" · "+E(last.site):""}`:""}. Durumu değiştirmek ve not eklemek için bulguyu açın. Yeniden denetimde açık ve düzeltildi işaretli bulgular denetim promptuna eklenir.</p>${note}<div class="aufChips" role="group" aria-label="Duruma göre süz">${chip("active","Açık + Düzeltildi",(c.open||0)+(c.fixed||0))}${chip("open","Açık",c.open||0)}${chip("fixed","Düzeltildi",c.fixed||0)}${chip("verified","Doğrulandı",c.verified||0)}${chip("accepted","Kabul edildi",c.accepted||0)}${chip("","Tümü",L.length)}</div><div class="aufChips" role="group" aria-label="Önceliğe göre süz">${PR.map(pchip).join("")}</div><div class="aufList">${rows||`<p class="aufEmpty">Bu süzgeçte bulgu yok.</p>`}${V.length>300?`<p class="aufEmpty">İlk 300 bulgu gösteriliyor; süzgeçleri daraltın.</p>`:""}</div><h4>Düzeltme promptu</h4><p>İşaretlediğiniz bulgular (işaret yoksa bütün açık bulgular) önceliğe göre tek prompta dönüşür. Claude düzeltmeden sonra <code>{"fixed": [...]}</code> biçiminde bir JSON verir; onu içe aktarınca bulgular “Düzeltildi” olur, sonraki denetimde doğrulanır.</p><div class="mkBtns"><button type="button" class="btn" onclick="AUF.selTop()">Açık P0–P1'leri işaretle</button><button type="button" class="btn" onclick="AUF.selNone()">İşaretleri kaldır</button><button type="button" class="btn dark" onclick="AUF.copy(this)">Düzeltme promptunu kopyala (<span id="aufFixN">${fixSet().length}</span>)</button><button type="button" class="btn" onclick="AUF.dl()">Promptu indir (.md)</button></div><details class="mkHow" id="aufPrev" ontoggle="AUF.prev(this)"><summary>Düzeltme promptunu önizle</summary><textarea class="mkPromptBox" readonly aria-label="Düzeltme promptu"></textarea></details><h4>Yeni sonuç aktar</h4>${hint}${imp}<div class="mkBtns"><button type="button" class="btn" onclick="AUF.csv()">Bulguları CSV indir</button><button type="button" class="btn aufDel" onclick="AUF.clear()">Bütün bulguları sil</button></div></section>`}

/* bulgular ayrı menü maddesi: SEO Denetimi › Denetim Bulguları (au_findings, kararsız bölüm; 2026-12-03 kullanıcı isteği
   "bulgu takibini ayrı bir menü yap"). Denetim Raporu & Prompt'ta yalnız kısa özet ve bağlantı kalır. */
const FSID="au_findings";
function linkBox(){let L=list(),c={};L.forEach(x=>{c[x.st]=(c[x.st]||0)+1});
 let num=typeof window.secNum==="function"?window.secNum(FSID):"",nm=(SI[FSID]&&SI[FSID].name)||"Denetim Bulguları";
 return `<section class="gCard auFindLink" id="auFindLink"><h3>Denetim bulguları</h3><p>${L.length?`${L.length} bulgu · ${c.open||0} açık · ${c.fixed||0} düzeltildi · ${c.verified||0} doğrulandı${c.accepted?` · ${c.accepted} kabul edildi`:""}.`:"Henüz bulgu dosyası aktarılmadı."} Bulgu dosyasını içe aktarma, durum takibi ve düzeltme promptu ayrı bölümde.</p><div class="mkBtns"><button type="button" class="btn" onclick="goStep('${FSID}')">${num?E(num)+" ":""}${E(nm)} →</button></div></section>`}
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
 if(data()&&!jsonOn())I.push(`Önceki bulgular takip ediliyor ama ${auLink("au_format","Denetim Raporu Çıktıları")}'nda JSON seçili değil; yeniden denetimin sonucu bulgu dosyası olmadan içe aktarılamaz (promptta bulgu dosyası yine istenir).`);
 return I};
const _pr=auPrompt;window.auPrompt=function(){let t=_pr.apply(this,arguments),ins=(mark,txt)=>{let k=t.indexOf(mark);t=k<0?t+txt:t.slice(0,k)+txt+t.slice(k)};
 let ctx=[];if((purpose()==="prelaunch"||sel("au_crawl_checks","staging"))&&own()&&vis("staging_url"))ctx.push("- Test adresi (Ortak Bilgiler › Test Adresi): "+val("staging_url"));
 if((purpose()==="migration"||sel("au_crawl_checks","alt_domains"))&&own()&&vis("oc_domains"))ctx.push("- Ek alan adları (Ortak Bilgiler › Ek Alan Adları; “alan adı | rol | hedef | not”):\n"+val("oc_domains").split(/\r?\n/).map(x=>x.trim()).filter(Boolean).map(x=>"   - "+x).join("\n"));
 if(ctx.length)ins(t.includes("\n\nSİTE HAKKINDA BİLİNENLER")?"\n\nSİTE HAKKINDA BİLİNENLER":"\n\nÇALIŞMA KURALLARI","\n"+ctx.join("\n"));
 t=t.replace("Proje kararlarına uyum tablosu.","Proje kararlarına uyum tablosu: her kural için köşeli parantezdeki karar numarası, sonuç (Uyuyor / Kısmen / Uymuyor / Doğrulanamadı) ve kanıt.");
 let L=list().filter(x=>x.st==="open"||x.st==="fixed"),D=data(),blk="";
 if(L.length){let max=list().reduce((m,x)=>{let n=parseInt(String(x.id).replace(/\D+/g,""),10);return n>m?n:m},0),last=D.runs&&D.runs.length?D.runs[D.runs.length-1].d:"";
  blk+="\n\nÖNCEKİ DENETİMİN BULGULARI (YENİDEN DOĞRULA)\nBu site daha önce denetlendi"+(last?" (son bulgu dosyası: "+last+")":"")+". Aşağıdaki bulguları yeniden kontrol et: düzelmişse bulgu dosyasında aynı kimlikle \"status\": \"resolved\" yaz; sürüyorsa aynı kimlikle \"status\": \"open\" yaz ve kanıtı güncelle. Yeni bulgulara "+(max?"SEO-"+String(max+1).padStart(3,"0")+" kimliğinden":"yeni kimliklerle")+" devam et; raporda “Önceki bulguların durumu” başlıklı bir tablo ver.\n"+L.slice(0,150).map(x=>`- ${x.id} [${x.p}] ${x.t} — durum: ${ST[x.st]}${x.sd?" ("+x.sd+")":""}${(x.urls||[])[0]?" — örnek: "+x.urls[0]:""}`).join("\n")+(L.length>150?`\n- … ${L.length-150} bulgu daha (bulgu dosyasındaki bütün açık kimlikleri kontrol et)`:"")}
 if(jsonOn()||L.length)blk+="\n\nBULGU DOSYASI (JSON)\nRaporla birlikte seo-denetimi/bulgular.json dosyasını üret (Claude Code dışında çalışıyorsan dosya içeriğini ayrı bir kod bloğunda ver). Cortex Configurator bu dosyayı içe aktarıp bulguları takip eder; alan adlarını değiştirme:\n{\n  \"site\": \"https://…\",\n  \"date\": \"YYYY-AA-GG\",\n  \"findings\": [\n    {\n      \"id\": \"SEO-001\",\n      \"title\": \"Kısa başlık\",\n      \"section\": \"Denetim bölümü\",\n      \"check\": \"Kontrol adı\",\n      \"priority\": \"P0 | P1 | P2 | P3\",\n      \"impact\": \"Yüksek | Orta | Düşük\",\n      \"effort\": \"Yüksek | Orta | Düşük\",\n      \"evidence\": \"Kanıt (durum kodu, HTML alıntısı, araç çıktısı)\",\n      \"urls\": [\"örnek adres\"],\n      \"count\": 0,\n      \"recommendation\": \"Öneri\",\n      \"verification\": \"Düzeltmenin nasıl doğrulanacağı\",\n      \"basis\": \"Google / Bing belgesi adresi ya da “öneri”\",\n      \"status\": \"open | resolved\"\n    }\n  ]\n}\nKişisel veri yazma; adreslerde e-posta, telefon ya da oturum parametresi varsa maskele.";
 if(blk)ins("\n\nBAŞLAMADAN ÖNCE",blk);
 return t};
})();
