/* Anahtar kelime grupları (2026-12-01, kullanıcı isteği: "Anahtar kelimeler ve hedef sorgular her bir alana 1 hedef girilmeli, örneğin 1 anahtar
   kelime bir hücreye eklenmeli, marka, ürün / hizmet bazında detaylı olarak anahtar kelime grupları oluşturulmalı").
   Ortak Bilgiler › Hedef Sorgular (oc_keywords) metin kutusu yerine gruplu satır düzenleyicisiyle çizilir: her satır tek kelime / sorgu,
   hücreler hedef sayfa, niyet, öncelik, grup; gruplar Marka, Ürün ve Hizmetler › Ürün / Hizmet Listesi'ndeki her kalem, Kategori / genel,
   Yerel, Bilgi / soru, Rakip (+ eski kayıtlarda Gruplanmamış). DEĞER YİNE METİNDİR — her kelime bir satır:
   "kelime | /hedef-sayfa/ | Grup: Ürün / hizmet › Mutfak dolabı | Niyet: İşlem | Öncelik: Yüksek" (boş parçalar yazılmaz, girilen "|" → "/").
   Eski "sorgu | hedef sayfa" satırları aynen okunur (Gruplanmamış); auKw, kural, prompt ve JSON değişmeden okur. Boş satır kayda girmez
   (KW_DRAFT, oturumluk). Kurala grup özeti eklenir ("Anahtar kelime grupları: …"). Kaynak docs/v26/v26-keywords.js → docs/v26/kimlik_ekle.py */
(function(){
const FID="oc_keywords",E2=s=>E(String(s==null?"":s));
const G=[["brand","Marka"],["product","Ürün / hizmet"],["category","Kategori / genel"],["local","Yerel"],["info","Bilgi / soru"],["competitor","Rakip"]];
const GL=Object.fromEntries(G);
const INT=[["","Niyet"],["info","Bilgi"],["commercial","Ticari araştırma"],["transactional","İşlem"],["navigational","Gezinme / marka"]];
const PRI=[["","Öncelik"],["high","Yüksek"],["mid","Orta"],["low","Düşük"]];
const lab=(L,v)=>(L.find(x=>x[0]===v)||["",""])[1];
const val=(L,l)=>{l=norm(String(l||"").trim());let x=L.find(y=>y[0]&&norm(y[1])===l);return x?x[0]:""};
function prods(){return String(state.oc_services||"").split(/\r?\n/).map(x=>x.split("|")[0].trim()).filter(Boolean)}
function parse(t){return String(t||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean).map(line=>{let p=line.split("|").map(x=>x.trim()),r={k:p[0]||"",g:"",p:"",u:"",n:"",o:""};
 p.slice(1).forEach(x=>{let m;if(!x)return;if((m=x.match(/^Grup:\s*(.*)$/i))){let g=m[1].trim(),pm=g.match(/^Ürün\s*\/\s*hizmet\s*›\s*(.+)$/i);if(pm){r.g="product";r.p=pm[1].trim()}else{r.g=val(G,g)||"";if(!r.g)r.g="category"}}
  else if((m=x.match(/^SKU:\s*(.*)$/i)))r.s=m[1].trim();
  else if((m=x.match(/^Niyet:\s*(.*)$/i)))r.n=val(INT,m[1]);else if((m=x.match(/^Öncelik:\s*(.*)$/i)))r.o=val(PRI,m[1]);else if(!r.u)r.u=x;else r.u+=" / "+x});return r}).filter(r=>r.k)}
function line(r){let c=s=>String(s||"").replace(/\|/g,"/").replace(/\s+/g," ").trim(),k=c(r.k);if(!k)return "";let a=[k];if(c(r.u))a.push(c(r.u));
 if(r.g)a.push("Grup: "+(r.g==="product"?"Ürün / hizmet › "+(c(r.p)||"Belirtilmedi"):GL[r.g]));if(r.g==="product"&&c(r.s))a.push("SKU: "+c(r.s));if(r.n)a.push("Niyet: "+lab(INT,r.n));if(r.o)a.push("Öncelik: "+lab(PRI,r.o));return a.join(" | ")}
function join(L){return L.map(line).filter(Boolean).join("\n")}
let KW_DRAFT=null;
function rows(){let cur=String(state[FID]||"");if(KW_DRAFT&&join(KW_DRAFT)===join(parse(cur)))return KW_DRAFT;KW_DRAFT=parse(cur);return KW_DRAFT}
function gk(r){return r.g==="product"?"product:"+(r.p||""):(r.g||"")}
function groups(L){let P=prods(),order=["brand"].concat(P.map(p=>"product:"+p),["category","local","info","competitor"]),seen={};
 L.forEach((r,j)=>{let k=gk(r);(seen[k]=seen[k]||[]).push(j)});Object.keys(seen).forEach(k=>{if(!order.includes(k))order.splice(k.startsWith("product:")?1+P.length:order.length,0,k)});
 if(seen[""]&&!order.includes(""))order.push("");return order.map(k=>({k,idx:seen[k]||[]}))}
function gName(k){if(k==="")return "Gruplanmamış";if(k.startsWith("product:")){let p=k.slice(8);return (p||"Ürün / hizmet")+" — ürün / hizmet"}return GL[k]||k}
function opt(L,v,ph){return L.map(([x,l])=>`<option value="${E2(x)}"${x===v?" selected":""}>${E2(x?l:ph||l)}</option>`).join("")}
function gOpts(r){let P=prods(),cur=gk(r),o=[["","Grup seçin"]].concat([["brand","Marka"]],P.map(p=>["product:"+p,p+" (ürün / hizmet)"]),[["product:","Ürün / hizmet (adı yok)"],["category","Kategori / genel"],["local","Yerel"],["info","Bilgi / soru"],["competitor","Rakip"]]);
 if(cur.startsWith("product:")&&!o.some(x=>x[0]===cur))o.push([cur,cur.slice(8)+" (listede yok)"]);return o.map(([x,l])=>`<option value="${E2(x)}"${x===cur?" selected":""}>${E2(l)}</option>`).join("")}
function rowHtml(r,j){return `<div class="kwRow" data-j="${j}"><input class="control" type="text" aria-label="Anahtar kelime" placeholder="Tek kelime ya da sorgu" value="${E2(r.k)}" oninput="kwIn(${j},'k',this)">
 <input class="control" type="text" aria-label="Hedef sayfa" placeholder="/hedef-sayfa/" spellcheck="false" value="${E2(r.u)}" oninput="kwIn(${j},'u',this)">
 <select class="control" data-native aria-label="Arama niyeti" onchange="kwIn(${j},'n',this)">${opt(INT,r.n)}</select>
 <select class="control" data-native aria-label="Öncelik" onchange="kwIn(${j},'o',this)">${opt(PRI,r.o)}</select>
 <select class="control" data-native aria-label="Grup" onchange="kwGrp(${j},this.value)">${gOpts(r)}</select>
 <button type="button" class="idmX" aria-label="Kelimeyi sil" title="Kelimeyi sil" onclick="kwDel(${j})">×</button></div>`}
function editor(){let L=rows(),Gs=groups(L),filled=Gs.filter(g=>g.idx.length),empty=Gs.filter(g=>!g.idx.length&&g.k!=="");
 let n=L.filter(r=>String(r.k).trim()).length;
 return `<div class="kwEd"><div class="kwTop"><span class="kwN">${n} anahtar kelime · ${filled.filter(g=>g.idx.some(j=>String(L[j].k).trim())).length} grup</span>
 <details class="kwBulk"><summary>Toplu ekle</summary><div class="kwBulkIn"><textarea class="control" rows="4" id="kwBulkTa" placeholder="Her satıra bir kelime — virgül ya da noktalı virgülle ayrılanlar da ayrı satır olur"></textarea>
 <label>Grup <select class="control" data-native id="kwBulkG">${gOpts({g:"",p:""})}</select></label><button type="button" class="btn" onclick="kwBulk()">Ekle</button></div></details></div>
 ${filled.map(g=>`<section class="kwGrp" aria-label="${E2(gName(g.k))}"><h4>${E2(gName(g.k))} <small>${g.idx.filter(j=>String(L[j].k).trim()).length}</small></h4>
 <div class="kwHead" aria-hidden="true"><span>Anahtar kelime</span><span>Hedef sayfa</span><span>Niyet</span><span>Öncelik</span><span>Grup</span><span></span></div>
 ${g.idx.map(j=>rowHtml(L[j],j)).join("")}<button type="button" class="linkBtn" onclick="kwAdd(${E2(JSON.stringify(g.k))})">+ ${E2(gName(g.k).replace(/ — ürün \/ hizmet$/,""))} grubuna kelime ekle</button></section>`).join("")}
 ${empty.length?`<div class="kwNew"><span>Grup başlat:</span> ${empty.map(g=>`<button type="button" class="kwChip" onclick="kwAdd(${E2(JSON.stringify(g.k))})">+ ${E2(gName(g.k).replace(/ — ürün \/ hizmet$/," (ürün / hizmet)"))}</button>`).join("")}</div>`:""}
 ${!prods().length?`<p class="kwNote">Ürün / hizmet grupları Ürün ve Hizmetler › <button type="button" class="linkBtn" onclick="goToField('pr_list','oc_services')">Ürün / Hizmet Listesi</button>'ndeki kalemlerden oluşur.</p>`:""}</div>`}
function mount(root){let el=(root||document).querySelector('.field[data-field-id="'+FID+'"]');if(!el)return;let ta=[...el.querySelectorAll("textarea.control")].find(t=>!t.classList.contains("fnText")&&!t.closest(".fnBox,.g8Box,.kwEd"));
 let old=el.querySelector(".kwEd"),h=document.createElement("div");h.innerHTML=editor();let ed=h.firstElementChild;
 if(old)old.replaceWith(ed);else if(ta){ta.hidden=true;ta.setAttribute("aria-hidden","true");let w=ta.closest(".wordHint")||ta;w.after(ed)}}
function store(){if(!requireProject())return false;let t=join(KW_DRAFT||[]);if(t)state[FID]=t;else delete state[FID];save();renderRules();renderProgress();let f=FI[FID];if(f)refreshRule(f);
 let el=document.querySelector('.field[data-field-id="'+FID+'"] .kwN');if(el){let L=KW_DRAFT||[];el.textContent=L.filter(r=>String(r.k).trim()).length+" anahtar kelime · "+groups(L).filter(g=>g.idx.some(j=>String(L[j].k).trim())).length+" grup"}return true}
window.kwIn=function(j,p,el){let L=rows();if(!L[j])return;let old=L[j][p];L[j][p]=el.value;if(!store()){L[j][p]=old;el.value=old||""}};
window.kwGrp=function(j,v){let L=rows();if(!L[j])return;if(v.startsWith("product:")){L[j].g="product";L[j].p=v.slice(8)}else{L[j].g=v;L[j].p=""}L[j].s="";if(!L[j].u&&L[j].g==="product"){let it=String(state.oc_services||"").split(/\r?\n/).map(x=>x.split("|").map(y=>y.trim())).find(x=>x[0]===L[j].p);if(it&&it[1])L[j].u=it[1]}store();mount()};
window.kwAdd=function(k){if(!requireProject())return;let L=rows(),r={k:"",u:"",n:"",o:"",g:"",p:""};if(k.startsWith("product:")){r.g="product";r.p=k.slice(8);let it=String(state.oc_services||"").split(/\r?\n/).map(x=>x.split("|").map(y=>y.trim())).find(x=>x[0]===r.p);if(it&&it[1])r.u=it[1]}else r.g=k;
 if(k==="brand")r.n="navigational";L.push(r);mount();let x=document.querySelector('.kwRow[data-j="'+(L.length-1)+'"] input');if(x)x.focus()};
window.kwDel=function(j){let L=rows();if(!L[j])return;let r=L.splice(j,1)[0];if(!store()){L.splice(j,0,r);return}mount()};
window.kwBulk=function(){if(!requireProject())return;let ta=document.getElementById("kwBulkTa"),g=(document.getElementById("kwBulkG")||{}).value||"";if(!ta)return;
 let L=rows(),have=new Set(L.map(r=>norm(r.k))),add=ta.value.split(/[\n;,]+/).map(x=>x.replace(/\|/g,"/").trim()).filter(Boolean);let n=0;
 add.forEach(k=>{if(have.has(norm(k)))return;have.add(norm(k));let r={k,u:"",n:"",o:"",g:"",p:""};if(g.startsWith("product:")){r.g="product";r.p=g.slice(8)}else r.g=g;L.push(r);n++});
 if(store()){ta.value="";mount()}};
/* kurala grup özeti */
function summary(){let L=parse(state[FID]);if(!L.some(r=>r.g))return "";return "Anahtar kelime grupları: "+groups(L).filter(g=>g.idx.length).map(g=>gName(g.k)+" ("+g.idx.length+")").join(", ")+". Her kelime yalnız kendi grubunun hedef sayfasıyla eşlenir; aynı kelime iki sayfaya hedeflenmez."}
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);if(!r||!f||f.id!==FID)return r;let s=summary();return s?r.replace(/\s*$/,"")+" "+s:r};
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{mount()}catch(e){}return r};
const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);if(id===FID)try{mount()}catch(e){}return r};
/* --- Ürün / Hizmet Listesi'nde hedef anahtar kelimeler (2026-12-01, kullanıcı isteği: "1.3.5 Ürün / Hizmet Listesi'nde de hedef anahtar
   kelimeler olmalı"). Her kalem satırına "Hedef anahtar kelimeler" hücresi (virgülle); tek kaynak yine Hedef Sorgular: yazılanlar o kalemin
   ürün / hizmet grubuna yazılır (yeni kelimenin hedef sayfası kalemin adresi; var olan kelimenin niyet / önceliği korunur, başka gruptaki aynı
   kelime bu gruba taşınır, listeden çıkan silinir). Kalem adı değişince grup da yeni adı alır. Ürün / hizmet değerinin biçimi değişmez. --- */
function prodKws(name){return parse(state[FID]).filter(r=>r.g==="product"&&r.p===name).map(r=>r.k)}
function setProd(name,list,url){let L=parse(state[FID]),seen=new Set(),keep=[];list=list.map(x=>x.replace(/\|/g,"/").replace(/\s+/g," ").trim()).filter(x=>{let n=norm(x);if(!x||seen.has(n))return false;seen.add(n);return true});
 let mine=L.filter(r=>r.g==="product"&&r.p===name),rest=L.filter(r=>!(r.g==="product"&&r.p===name));
 let rows=list.map(k=>{let n=norm(k),m=mine.find(r=>norm(r.k)===n);if(m)return m;let o=rest.find(r=>norm(r.k)===n);if(o){rest.splice(rest.indexOf(o),1);o.g="product";o.p=name;o.s="";if(!o.u&&url)o.u=url;return o}return {k,u:url||"",n:"",o:"",g:"product",p:name}});
 let firstIdx=L.findIndex(r=>r.g==="product"&&r.p===name),out=rest.slice();if(firstIdx<0)out=out.concat(rows);else{let pos=L.slice(0,firstIdx).filter(r=>rest.includes(r)).length;out.splice(pos,0,...rows)}
 let t=join(out);if(t)state[FID]=t;else delete state[FID];KW_DRAFT=null}
function svcDeco(){let el=document.querySelector('.field[data-field-id="oc_services"] .svcBox');if(!el)return;let hd=el.querySelector(".svcHead");if(hd&&!hd.querySelector(".svcKwH"))hd.insertAdjacentHTML("beforeend",'<span class="svcKwH">Hedef anahtar kelimeler</span>');
 el.querySelectorAll(".svcRow").forEach((r,i)=>{if(r.querySelector(".svcKw"))return;let nm=r.querySelector(".svcName").value.trim();
  r.querySelector(".svcCU").insertAdjacentHTML("afterend",`<label class="svcCell svcKw"><span class="svcL" aria-hidden="true">Hedef anahtar kelimeler</span><input class="control svcKwIn" type="text" autocomplete="off" aria-label="Kalem ${i+1}: hedef anahtar kelimeler (virgülle ayırın)" placeholder="${i?"virgülle ayırın":"Örn. mutfak dolabı, mutfak dolabı fiyatları"}" value="${E2(nm?prodKws(nm).join(", "):"")}"></label>`)});
 if(!el.querySelector(".svcKwNote"))el.querySelector(".svcAdd").insertAdjacentHTML("afterend",`<p class="svcKwNote">Hedef anahtar kelimeler Ortak Bilgiler › <button type="button" class="linkBtn" onclick="goToField('oc_search','oc_keywords')">Hedef Sorgular</button>'daki o ürün / hizmetin grubuna yazılır; niyet, öncelik ve hedef sayfayı orada düzenleyebilirsiniz.</p>`)}
let KT=null;
document.addEventListener("input",e=>{let x=e.target;if(!x.classList||!x.classList.contains("svcKwIn"))return;if(!requireProject()){x.value="";return}let row=x.closest(".svcRow"),nm=row.querySelector(".svcName").value.replace(/\|/g,"/").trim(),url=row.querySelector(".svcUrl").value.trim();
 clearTimeout(KT);KT=setTimeout(()=>{if(!nm)return;setProd(nm,x.value.split(/[,;\n]+/),url);save();renderRules();renderProgress();let f=FI.oc_services;if(f)refreshRule(f)},450)});
/* kalem adı değişince grubun adı da değişir */
const _svcSave=svcSave;svcSave=function(id,b){let old=id==="oc_services"?svcParse(state.oc_services).map(w=>w.name.trim()):null,r=_svcSave.apply(this,arguments);
 if(old){let nw=svcRead(b).map(w=>svcClean(w.name));if(nw.length===old.length){let d=nw.map((n,i)=>[old[i],n]).filter(([o,n])=>o&&n&&o!==n);if(d.length===1){let [o,n]=d[0],L=parse(state[FID]),ch=0;L.forEach(r=>{if(r.g==="product"&&r.p===o){r.p=n;ch++}});if(ch){state[FID]=join(L);KW_DRAFT=null;save();renderRules()}}}}return r};
const _svcAdd=svcAdd;svcAdd=function(){let r=_svcAdd.apply(this,arguments);try{svcDeco()}catch(e){}return r};
const _rf3=renderFields;renderFields=function(){let r=_rf3.apply(this,arguments);try{svcDeco()}catch(e){}return r};
const _rfd3=refreshField;refreshField=function(id){let r=_rfd3.apply(this,arguments);if(id==="oc_services")try{svcDeco()}catch(e){}return r};
/* Ürün / Hizmet Listesi kuralına kalemlerin hedef anahtar kelimeleri */
const _rule2=rule;rule=function(f){let r=_rule2.apply(this,arguments);if(!r||!f||f.id!=="oc_services")return r;let P=svcParse(state.oc_services).map(w=>w.name.trim()).filter(Boolean),T=P.map(p=>[p,prodKws(p)]).filter(x=>x[1].length);
 return T.length?r.replace(/\s*$/,"")+" Kalemlerin hedef anahtar kelimeleri: "+T.map(([p,k])=>p+" — "+k.join(", ")).join("; ")+".":r};
window.KW={parse,line,join,groups,summary,mount,prodKws,setProd,svcDeco};
})();
