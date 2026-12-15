/* Kitle Notları ve Persona Açıklaması — persona kartları (2026-12-14, kullanıcı isteği: "3.1.2.14 Kitle Notları ve Persona
   Açıklaması bölümünde her persona ayrı bölüme eklensin"). PER_F'deki metin kararı (mk_audience) tek metin kutusu yerine çizilir:
   üstte "Genel kitle notları" (personaya özgü olmayan notlar), altında her persona ayrı kart — adı, kim olduğu, sorunu / ihtiyacı,
   itirazları, karar süreci, bilgi aradığı yerler, ana mesaj, ek not — "Personayı sil", altta "+ Persona ekle". Değer yine metindir:
   önce genel not satırları, sonra her persona bir satır "Persona: Ad | Tanım: … | Sorun: … | İtiraz: … | Karar süreci: … |
   Bilgi kaynakları: … | Ana mesaj: … | Not: …" (boş parçalar yazılmaz, girilen "|" → "/", satır sonu → boşluk; adı boş persona
   "Persona N" olarak yazılır) — kural, prompt, plan dosyası (mkAud), JSON ve Yapılacaklar değişmeden çalışır. Eski serbest metin
   okunurken: "Persona 1 – Ad: metin. İtirazı: … Karar: …" satırları personaya ayrılır (etiketli cümleler ilgili kutuya), diğer
   satırlar genel nottur; kayıt kullanıcı düzenleyene kadar değişmez. Bütün kutuları boş persona kayda girmez, oturum boyunca
   PER_DRAFT'ta durur.
   Persona Sayısı bağlantısı (2026-12-14, kullanıcı isteği: "Persona sayısı kararını persona kartlarıyla bağla"): mk_personas
   (one 1 · two_three 2–3 · segments 4+) verilmişse kartlar oturumda ilk açılışta en az o kadar boş kartla başlar (kayda girmez),
   kartların üstünde durum şeridi (.perCnt: karar, girilen persona sayısı, eksik / fazla, "Karara git"; karar yoksa girilen sayıya
   uyan seçeneği tek tıkla işaretleme), Persona Sayısı kararında kartlara bağlantı ve tanımlı persona adları (.perRelBox), kuralına
   "Kitle Notları'nda tanımlı personalar: …" cümlesi; sayı karara uymazsa iki kararda "Uyumsuzluk" (GR_EXTRA, çelişki sayacı).
   Meta Ads bağlantısı (2026-12-14, kullanıcı isteği: "Persona kartlarını Meta Ads personalarıyla bağla"): 13.10 Meta Ads › Hedef
   Kitle, Lead ve Ön Koşullar (ip_meta_base) görünürken kartların üstünde .perMeta notu (Meta Ads'teki personalar, kartlarda olup
   orada olmayanlar, "Meta Ads personalarına git"); aktarma düğmesi Meta Ads tarafında (v26-meta-ads.js › perPull).
   Kaynak docs/v26/v26-persona.js → docs/v26/persona_ekle.py */
const PER_F={mk_audience:1},PER_DRAFT={},
 PER_K=[["ad","Persona","Persona adı","input","Örn. Meşgul ebeveyn",["persona","ad","persona adi"]],
  ["tanim","Tanım","Kim? (kısa tanım)","ta","Yaş aralığı, rol, durum …",["tanim","kim","profil"]],
  ["sorun","Sorun","Sorunu / ihtiyacı","ta","Neyi çözmek istiyor?",["sorun","sorunu","ihtiyac","ihtiyaci","sorun ihtiyac"]],
  ["itiraz","İtiraz","İtirazları","ta","Neden almıyor? (fiyat, güven, süre …)",["itiraz","itirazi","itirazlar","itirazlari"]],
  ["karar","Karar süreci","Karar süreci","ta","Kim karar veriyor, neye bakıyor?",["karar","karar sureci","karari"]],
  ["bilgi","Bilgi kaynakları","Bilgi aradığı yerler","ta","Arama, yorumlar, sosyal medya, tavsiye …",["bilgi","bilgi kaynaklari","bilgi aradigi yerler","kaynaklar"]],
  ["mesaj","Ana mesaj","Ana mesaj","ta","Bu personaya verilecek ana mesaj",["ana mesaj","mesaj"]],
  ["not","Not","Ek not","ta","İsteğe bağlı",["not","ek not","notlar"]]];
(f=>{if(!f)return;f.placeholder="";f.scenario="Yukarıdaki seçimler kitlenin kim olduğunu söyler; bu alan neden satın aldığını ve neden almadığını anlatır. Her persona ayrı kartta yazılır: adı, kim olduğu, sorunu, itirazları, karar süreci, bilgi aradığı yerler ve ana mesajı ayrı kutulara. Tek bir personaya ait olmayan notlar Genel kitle notları kutusuna.";
 f.example="“Persona: Meşgul ebeveyn | Sorun: güvenilir bir hizmet sağlayıcı arıyor | İtiraz: fiyat ve bekleme süresi | Karar süreci: eşiyle birlikte, yorumlara bakarak | Ana mesaj: hafta sonu randevu, şeffaf fiyat.”"})(FI.mk_audience);
function perKey(l){let n=norm(l||"");let k=PER_K.find(x=>x[5].includes(n));return k?k[0]:""}
function perEmpty(){let r={};PER_K.forEach(k=>r[k[0]]="");return r}
function perClean(s){return String(s??"").replace(/[\r\n]+/g," ").replace(/\|/g,"/").replace(/\s{2,}/g," ").trim()}
function perAdd(r,k,v){v=String(v||"").trim();if(!v)return;r[k]=r[k]?r[k]+" "+v:v}
function perLegacy(rest,r){let re=/(^|[.;]\s+)([^.;:|]{2,30}):\s*/g,m,last=0,key="tanim",hits=[];
 while((m=re.exec(rest))){let k=perKey(m[2]);if(k&&k!=="ad")hits.push([m.index+m[1].length,re.lastIndex,k])}
 hits.forEach(h=>{perAdd(r,key,rest.slice(last,h[0]));key=h[2];last=h[1]});perAdd(r,key,rest.slice(last))}
function perParse(v){let G=[],L=[];String(v??"").split(/\r?\n/).forEach(x=>{x=x.trim();if(!x)return;let m;
 if(/^persona\s*:/i.test(x)){let r=perEmpty();x.split("|").map(s=>s.trim()).filter(Boolean).forEach((p,i)=>{let mm=/^([^:]{1,30}):\s*(.*)$/.exec(p),k=mm?perKey(mm[1]):"";
   if(k)perAdd(r,k,mm[2]);else perAdd(r,i?"not":"ad",p)});L.push(r)}
 else if((m=/^persona\b([^:]{0,60}):\s*(.*)$/i.exec(x))){let r=perEmpty();r.ad=m[1].replace(/^\s*\d*\s*[–—-]?\s*/,"").trim();perLegacy(m[2],r);L.push(r)}
 else G.push(x)});return {g:G.join("\n"),L}}
function perLine(r,i){let has=PER_K.some(k=>perClean(r[k[0]]));if(!has)return "";
 return PER_K.map(k=>{let v=perClean(r[k[0]]);if(k[0]==="ad")return "Persona: "+(v||"Persona "+(i+1));return v?k[1]+": "+v:""}).filter(Boolean).join(" | ")}
function perSer(d){let g=String(d.g||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean),n=0,P=[];
 d.L.forEach(r=>{let l=perLine(r,n);if(l){P.push(l);n++}});return g.concat(P).join("\n")}
function perData(f){let d=perParse(state[f.id]),dr=PER_DRAFT[f.id];if(dr&&perSer(dr)===perSer(d))d=dr;else{let N=perNeed(),m=N?N[0]:1;d={g:d.g,L:d.L.slice()};while(d.L.length<m)d.L.push(perEmpty())}
 if(!d.L.length)d={g:d.g,L:[perEmpty()]};return d}
const PER_N={one:[1,1,"1 persona"],two_three:[2,3,"2–3 persona"],segments:[4,Infinity,"4 ve üzeri persona"]};
function perNeed(){let f=FI.mk_personas;if(!f||!shown(f))return null;return PER_N[state.mk_personas]||null}
function perList(){return perParse(state.mk_audience).L}
function perFit(n){return n<=0?"":n===1?"one":n<=3?"two_three":"segments"}
function perOptLab(v){let o=((FI.mk_personas||{}).options||[]).find(x=>x.value===v);return o?o.label:v}
function perGap(n,N){return !N||!n?"":n<N[0]?"less":n>N[1]?"more":""}
function perCntHtml(){let f=FI.mk_personas,n=perList().length,N=perNeed(),go=f?`<button type="button" class="linkBtn" data-v26="view" onclick="goToField('${f.section}','mk_personas')">Persona Sayısı kararına git →</button>`:"";
 if(!f||!shown(f))return"";
 if(!N){let fit=perFit(n);return `<div class="perCnt perCnt-none" aria-live="polite"><span>Persona Sayısı kararı verilmedi${n?` · kartlarda <b>${n}</b> persona tanımlı`:""}.</span>${fit?`<button type="button" class="perCntUse" data-v26="view" onclick="perUseFit()">“${E(perOptLab(fit))}” olarak işaretle</button>`:""}${go}</div>`}
 let g=perGap(n,N),st=!n?`henüz persona tanımlanmadı — ${N[0]===N[1]?"bir":"en az "+N[0]} persona kartı doldurun`:g==="less"?`${N[0]-n} persona daha ekleyin`:g==="more"?`karardaki üst sınırı (${N[1]}) aşıyor — kararı “${E(perOptLab(perFit(n)))}” yapın ya da personaları birleştirin`:"karara uygun";
 return `<div class="perCnt perCnt-${!n||g?"warn":"ok"}" aria-live="polite"><span>Persona Sayısı: <b>${E(perOptLab(state.mk_personas))}</b> · kartlarda <b>${n}</b> persona tanımlı — ${st}.</span>${go}</div>`}
function perMetaNote(){let f=FI.ip_meta_base;if(!f||!shown(f))return"";let B=state.ip_meta_base&&typeof state.ip_meta_base==="object"?state.ip_meta_base:{},
  M=String(B.personalar||"").split(/\r?\n/).map(x=>x.split("|")[0].trim()).filter(Boolean),Mn=M.map(norm),C=perList().map((r,i)=>perClean(r.ad)||"Persona "+(i+1)),miss=C.filter(x=>!Mn.includes(norm(x))),n=typeof window.fieldNum==="function"?window.fieldNum("ip_meta_base")||"":"";
 return `<div class="perCnt perMeta${C.length&&miss.length?" perCnt-warn":" perCnt-none"}"><span>${n?E(n)+" ":""}Meta Ads personaları: ${M.length?`<b>${E(M.join(", "))}</b>.`:"henüz yok."}${C.length&&miss.length?` Meta Ads'te olmayan: ${E(miss.join(", "))} — orada “Persona kartlarından al” ile aktarın.`:""}</span><button type="button" class="linkBtn" data-v26="view" onclick="goToField('${f.section}','ip_meta_base')">Meta Ads personalarına git →</button></div>`}
function perUseFit(){let fit=perFit(perList().length);if(!fit||!requireProject())return;setv("mk_personas",fit)}
function perRelHtml(){let a=FI.mk_audience;if(!a||!shown(a))return"";let L=perList(),n=L.length,N=perNeed(),g=perGap(n,N),nm=L.map((r,i)=>perClean(r.ad)||"Persona "+(i+1));
 return `<div class="perRelBox${g?" perRel-warn":""}"><b>Persona kartları</b> <span>${n?`Kitle Notları ve Persona Açıklaması'nda <b>${n}</b> persona tanımlı: ${E(nm.join(", "))}.`:"Kitle Notları ve Persona Açıklaması'nda henüz persona tanımlanmadı."}${g==="less"?` Karara göre ${N[0]-n} persona eksik.`:g==="more"?` Karardaki üst sınırı (${N[1]}) aşıyor.`:""}</span> <button type="button" class="linkBtn" data-v26="view" onclick="goToField('${a.section}','mk_audience')">Persona kartlarına git →</button></div>`}
function perDeco(root){(root||document).querySelectorAll('.field[data-field-id="mk_personas"]').forEach(el=>{el.querySelectorAll(":scope .perRelBox").forEach(x=>x.remove());let h=perRelHtml();if(!h)return;
  let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild,o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)});
 document.querySelectorAll(".perBox .perMeta").forEach(x=>{let w=document.createElement("div");w.innerHTML=perMetaNote();if(w.firstElementChild)x.replaceWith(w.firstElementChild);else x.remove()});
 document.querySelectorAll(".perBox .perCnt:not(.perMeta)").forEach(x=>{let h=perCntHtml(),w=document.createElement("div");w.innerHTML=h;if(w.firstElementChild)x.replaceWith(w.firstElementChild);else x.remove()})}
{const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{perDeco(document)}catch(e){}return r};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_personas"||id==="mk_audience")perDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){if(id==="mk_personas"){let d=PER_DRAFT.mk_audience;if(d&&perSer(d)===String(state.mk_audience||"").trim())delete PER_DRAFT.mk_audience}
  let r=_sv.apply(this,arguments);if(id==="mk_personas")try{if(document.querySelector('.field[data-field-id="mk_audience"]'))refreshField("mk_audience");perDeco(document)}catch(e){}return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(f&&f.id==="mk_personas"&&r){let a=FI.mk_audience,L=a&&shown(a)?perList():[];if(L.length)r+=" Kitle Notları ve Persona Açıklaması'nda tanımlı personalar ("+L.length+"): "+L.map((x,i)=>perClean(x.ad)||"Persona "+(i+1)).join(", ")+"."}return r}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let a=FI.mk_audience,N=perNeed();if(!a||!shown(a)||!N)return[];let n=perList().length,g=perGap(n,N);if(!g)return[];
 let t="Persona sayısı",m=g==="less"?`Persona Sayısı “${perOptLab(state.mk_personas)}” ama Kitle Notları ve Persona Açıklaması'nda ${n} persona tanımlı: ${N[0]-n} persona daha ekleyin ya da kararı “${perOptLab(perFit(n))}” yapın.`
  :`Persona Sayısı “${perOptLab(state.mk_personas)}” ama Kitle Notları ve Persona Açıklaması'nda ${n} persona tanımlı: kararı “${perOptLab(perFit(n))}” yapın ya da personaları birleştirin.`;
 return [{id:"mk_audience",flag:"mk_personas",k:"Uyumsuzluk",t,m},{id:"mk_personas",flag:"mk_audience",k:"Uyumsuzluk",t,m}]});
function perCard(f,r,i){let n=i+1,q=E(JSON.stringify(f.id));
 return `<div class="perCard" role="group" aria-label="Persona ${n}"><div class="perTop"><b class="perNo">Persona ${n}</b><button type="button" class="perDel" aria-label="Persona ${n} kartını sil" onclick="perDel(${q},this)">Personayı sil</button></div><div class="perGrid">`+
  PER_K.map(k=>{let a=`class="control perIn" data-k="${k[0]}" aria-label="Persona ${n}: ${E(k[2])}" placeholder="${E(k[4])}" oninput="perIn(${q},this)"`;
   return `<label class="perCell perC-${k[0]}"><span class="perL">${E(k[2])}</span>${k[3]==="input"?`<input type="text" autocomplete="off" ${a} value="${E(r[k[0]]||"")}">`:`<textarea rows="2" ${a}>${E(r[k[0]]||"")}</textarea>`}</label>`}).join("")+`</div></div>`}
function perInput(f){let d=perData(f),q=E(JSON.stringify(f.id));
 return `<div class="perBox">${perCntHtml()}${perMetaNote()}<label class="perGen"><span class="perL">Genel kitle notları (isteğe bağlı)</span><textarea class="control perG" rows="2" placeholder="Tek bir personaya ait olmayan notlar" oninput="perIn(${q},this)">${E(d.g||"")}</textarea></label><div class="perList">${d.L.map((r,i)=>perCard(f,r,i)).join("")}</div><button type="button" class="perAddBtn" onclick="perNew(${q})">+ Persona ekle</button></div>`}
function perBoxEl(id){return document.querySelector('.field[data-field-id="'+id+'"] .perBox')}
function perRead(b){return {g:b.querySelector(".perG").value,L:[...b.querySelectorAll(".perCard")].map(c=>{let r=perEmpty();c.querySelectorAll(".perIn").forEach(x=>r[x.dataset.k]=x.value);return r})}}
function perRule(f){let el=document.querySelector('.field[data-field-id="'+f.id+'"]');if(!el)return;let rb=el.querySelector(".rule"),r=rule(f);
 if(rb&&r)rb.innerHTML="<b>BU SEÇİMDEN OLUŞAN KURAL</b>"+(typeof ruleAgText==="function"?ruleAgText(f,r):E(r));else if(typeof refreshRule==="function")refreshRule(f)}
function perSave(id,b){let d=perRead(b),v=perSer(d);PER_DRAFT[id]=d;if(v)state[id]=v;else delete state[id];faAuto(id);save();renderRules();renderProgress();perRule(FI[id]);try{perDeco(document);let pf=FI.mk_personas;if(pf&&document.querySelector('.field[data-field-id="mk_personas"] .rule'))perRule(pf)}catch(e){}}
function perIn(id,el){if(!requireProject()){refreshField(id);return}perSave(id,el.closest(".perBox"))}
function perNew(id){if(!requireProject())return;let b=perBoxEl(id);if(!b)return;let l=b.querySelector(".perList"),t=document.createElement("template");
 t.innerHTML=perCard(FI[id],perEmpty(),l.children.length);l.appendChild(t.content.firstElementChild);PER_DRAFT[id]=perRead(b);l.lastElementChild.querySelector(".perIn").focus()}
function perDel(id,btn){if(!requireProject())return;let b=btn.closest(".perBox"),c=btn.closest(".perCard"),C=[...b.querySelectorAll(".perCard")],i=C.indexOf(c);
 let has=[...c.querySelectorAll(".perIn")].some(x=>x.value.trim());if(has&&!confirm("Persona "+(i+1)+" kartı silinsin mi?"))return;
 if(C.length>1)c.remove();else c.querySelectorAll(".perIn").forEach(x=>x.value="");perSave(id,b);refreshField(id);
 let nb=perBoxEl(id);if(nb){let L=nb.querySelectorAll(".perCard"),t=L[Math.min(i,L.length-1)];(t?t.querySelector(".perIn"):nb.querySelector(".perAddBtn")).focus()}}
