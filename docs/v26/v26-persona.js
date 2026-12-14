/* Kitle Notları ve Persona Açıklaması — persona kartları (2026-12-14, kullanıcı isteği: "3.1.2.14 Kitle Notları ve Persona
   Açıklaması bölümünde her persona ayrı bölüme eklensin"). PER_F'deki metin kararı (mk_audience) tek metin kutusu yerine çizilir:
   üstte "Genel kitle notları" (personaya özgü olmayan notlar), altında her persona ayrı kart — adı, kim olduğu, sorunu / ihtiyacı,
   itirazları, karar süreci, bilgi aradığı yerler, ana mesaj, ek not — "Personayı sil", altta "+ Persona ekle". Değer yine metindir:
   önce genel not satırları, sonra her persona bir satır "Persona: Ad | Tanım: … | Sorun: … | İtiraz: … | Karar süreci: … |
   Bilgi kaynakları: … | Ana mesaj: … | Not: …" (boş parçalar yazılmaz, girilen "|" → "/", satır sonu → boşluk; adı boş persona
   "Persona N" olarak yazılır) — kural, prompt, plan dosyası (mkAud), JSON ve Yapılacaklar değişmeden çalışır. Eski serbest metin
   okunurken: "Persona 1 – Ad: metin. İtirazı: … Karar: …" satırları personaya ayrılır (etiketli cümleler ilgili kutuya), diğer
   satırlar genel nottur; kayıt kullanıcı düzenleyene kadar değişmez. Bütün kutuları boş persona kayda girmez, oturum boyunca
   PER_DRAFT'ta durur. Kaynak docs/v26/v26-persona.js → docs/v26/persona_ekle.py */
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
function perData(f){let d=perParse(state[f.id]),dr=PER_DRAFT[f.id];if(dr&&perSer(dr)===perSer(d))d=dr;if(!d.L.length)d={g:d.g,L:[perEmpty()]};return d}
function perCard(f,r,i){let n=i+1,q=E(JSON.stringify(f.id));
 return `<div class="perCard" role="group" aria-label="Persona ${n}"><div class="perTop"><b class="perNo">Persona ${n}</b><button type="button" class="perDel" aria-label="Persona ${n} kartını sil" onclick="perDel(${q},this)">Personayı sil</button></div><div class="perGrid">`+
  PER_K.map(k=>{let a=`class="control perIn" data-k="${k[0]}" aria-label="Persona ${n}: ${E(k[2])}" placeholder="${E(k[4])}" oninput="perIn(${q},this)"`;
   return `<label class="perCell perC-${k[0]}"><span class="perL">${E(k[2])}</span>${k[3]==="input"?`<input type="text" autocomplete="off" ${a} value="${E(r[k[0]]||"")}">`:`<textarea rows="2" ${a}>${E(r[k[0]]||"")}</textarea>`}</label>`}).join("")+`</div></div>`}
function perInput(f){let d=perData(f),q=E(JSON.stringify(f.id));
 return `<div class="perBox"><label class="perGen"><span class="perL">Genel kitle notları (isteğe bağlı)</span><textarea class="control perG" rows="2" placeholder="Tek bir personaya ait olmayan notlar" oninput="perIn(${q},this)">${E(d.g||"")}</textarea></label><div class="perList">${d.L.map((r,i)=>perCard(f,r,i)).join("")}</div><button type="button" class="perAddBtn" onclick="perNew(${q})">+ Persona ekle</button></div>`}
function perBoxEl(id){return document.querySelector('.field[data-field-id="'+id+'"] .perBox')}
function perRead(b){return {g:b.querySelector(".perG").value,L:[...b.querySelectorAll(".perCard")].map(c=>{let r=perEmpty();c.querySelectorAll(".perIn").forEach(x=>r[x.dataset.k]=x.value);return r})}}
function perRule(f){let el=document.querySelector('.field[data-field-id="'+f.id+'"]');if(!el)return;let rb=el.querySelector(".rule"),r=rule(f);
 if(rb&&r)rb.innerHTML="<b>BU SEÇİMDEN OLUŞAN KURAL</b>"+(typeof ruleAgText==="function"?ruleAgText(f,r):E(r));else if(typeof refreshRule==="function")refreshRule(f)}
function perSave(id,b){let d=perRead(b),v=perSer(d);PER_DRAFT[id]=d;if(v)state[id]=v;else delete state[id];faAuto(id);save();renderRules();renderProgress();perRule(FI[id])}
function perIn(id,el){if(!requireProject()){refreshField(id);return}perSave(id,el.closest(".perBox"))}
function perNew(id){if(!requireProject())return;let b=perBoxEl(id);if(!b)return;let l=b.querySelector(".perList"),t=document.createElement("template");
 t.innerHTML=perCard(FI[id],perEmpty(),l.children.length);l.appendChild(t.content.firstElementChild);PER_DRAFT[id]=perRead(b);l.lastElementChild.querySelector(".perIn").focus()}
function perDel(id,btn){if(!requireProject())return;let b=btn.closest(".perBox"),c=btn.closest(".perCard"),C=[...b.querySelectorAll(".perCard")],i=C.indexOf(c);
 let has=[...c.querySelectorAll(".perIn")].some(x=>x.value.trim());if(has&&!confirm("Persona "+(i+1)+" kartı silinsin mi?"))return;
 if(C.length>1)c.remove();else c.querySelectorAll(".perIn").forEach(x=>x.value="");perSave(id,b);refreshField(id);
 let nb=perBoxEl(id);if(nb){let L=nb.querySelectorAll(".perCard"),t=L[Math.min(i,L.length-1)];(t?t.querySelector(".perIn"):nb.querySelector(".perAddBtn")).focus()}}
