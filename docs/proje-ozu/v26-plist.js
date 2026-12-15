/* Madde listesi düzenleyicisi (2026-12-15, kullanıcı istekleri: "00.3 Çözülecek Problemler / 00.4 Hedefler / 00.5 Başarı Ölçütleri
   menüsünde maddeli ekleme yapılacaksa eğer kullanıcı birden fazla alan eklemesi yapabilsin"; "00.10 Hizmet Coğrafyası alanında yerel
   ilçe / semt veya tek il işaretlenmiş ise lokasyon bilgisi girilebilsin (çoklu ekleme)"). Önek bfl (pl… adları uygulamada dolu).
   BFL_C[anahtar]: madde madde çizilen metin kaydı — her madde kendi büyüyen metin kutusunda (mikrofon her kutuda çalışır), × sil,
   altta "+ … ekle". Enter imlecin sağındaki metni yeni maddeye taşır, boş olmayan maddenin başında Backspace onu öncekiyle birleştirir,
   çok satırlı yapıştırma maddelere bölünür. Boş madde kayda girmez, oturum boyunca BFL_DRAFT'ta durur.
   - mode "list" (project_problems, project_goals, project_success — kararın kendi kutusunun yerine, BFL_F): değer yine metindir;
     tek madde → düz metin (eski kayıtlarla aynı), birden çok madde → "- madde" satırları. Okurken satır başındaki "- • * 1. 1)"
     işaretleri atılır; eski düz metin tek madde okunur, kullanıcı düzenleyene kadar kayıt değişmez. Kural: değer "- " satırlarından
     oluşuyorsa {value} yerine "1) …; 2) …" yazılır (tek satır), aksi halde kural değişmez.
   - mode "csv" (mk_geo_detail = Ortak Bilgiler › Hizmet Bölgesi Ayrıntısı): 00.10 Hizmet Coğrafyası'nda Yerel / Tek il seçiliyken
     seçeneklerin altında "Lokasyonlar" kutusu; değer ", " ile birleşen tek satır (okuyucular — SEO denetimi, mkAud, locs(),
     vpRegFill — virgül / noktalı virgül / satır sonuyla böler). Ayrı alan açılmadı: 00. Proje 10 kararda kalır, tek kaynak korunur.
   Kaynak docs/proje-ozu/v26-plist.js → docs/proje-ozu/madde_listesi_ekle.py */
const BFL_C={
 project_problems:{mode:"list",one:"Problem",add:"+ Problem ekle",ph:["Örn. Ziyaretçiler fiyat bilgisine ulaşamadığı için telefonla soruyor.","Örn. Mesai dışında gelen talepler yanıtsız kalıyor.","Başka bir problem"]},
 project_goals:{mode:"list",one:"Hedef",add:"+ Hedef ekle",ph:["Örn. Yayından sonraki altı ayda taleplerin yarısını çevrim içi almak.","Örn. Hizmet aramalarında arama motorunun ilk sayfasında çıkmak.","Başka bir hedef"]},
 project_success:{mode:"list",one:"Ölçüt",add:"+ Ölçüt ekle",ph:["Örn. Altı ay içinde aylık çevrim içi talep sayısının 150'yi geçmesi.","Örn. Sitenin mobilde üç saniyeden kısa sürede açılması.","Başka bir ölçüt"]},
 mk_geo_detail:{mode:"csv",one:"Lokasyon",add:"+ Lokasyon ekle",ph:["Örn. Merkez ilçe","Örn. Bir semt ya da mahalle","Başka bir lokasyon"]}
},BFL_F={project_problems:1,project_goals:1,project_success:1},BFL_GEO=["local","city"],BFL_DRAFT={},BFL_MARK=/^(?:[-–—•*·▪]\s+|\d{1,2}[.)]\s+)/;
function bflClean(s,c){s=String(s??"").replace(/\s*[\r\n]+\s*/g," ").trim();return c&&c.mode==="csv"?s.replace(/\s*[,;]\s*/g," – ").replace(/^[\s–]+|[\s–]+$/g,""):s}
function bflParse(k,v){let c=BFL_C[k];v=String(v??"");return c.mode==="csv"?v.split(/[,;\n]+/).map(x=>x.trim()).filter(Boolean):v.split(/\r?\n/).map(x=>x.trim().replace(BFL_MARK,"").trim()).filter(Boolean)}
function bflSer(k,L){let c=BFL_C[k];L=L.map(x=>bflClean(x,c)).filter(Boolean);if(c.mode==="csv")return L.join(", ");return L.length>1?L.map(x=>"- "+x).join("\n"):(L[0]||"")}
function bflIsList(v){let a=String(v??"").split(/\r?\n/).filter(x=>x.trim());return a.length>1&&a.every(x=>/^- \S/.test(x.trim()))}
function bflRuleVal(k,v){return bflParse(k,v).map((x,i)=>`${i+1}) ${x.replace(/[\s.;]+$/,"")}`).join("; ")}
function bflRows(k){let L=bflParse(k,state[k]),d=BFL_DRAFT[k];if(d&&bflSer(k,d)===bflSer(k,L))L=d;return L.length?L:[""]}
function bflWords(k,L){let f=FI[k];return typeof wcText==="function"&&f&&f.words&&BFL_F[k]?wcText(f,L.map(x=>bflClean(x)).filter(Boolean).join(" ")):""}
function bflRowHtml(k,t,i){let c=BFL_C[k],n=i+1,q=E(JSON.stringify(k)),p=c.ph[Math.min(i,c.ph.length-1)],csv=c.mode==="csv";
 return `<div class="bflRow" role="group" aria-label="${E(c.one)} ${n}"><span class="bflNo" aria-hidden="true">${n}.</span>`+
  `<textarea class="control bflText" rows="${csv?1:Math.max(1,Math.ceil(String(t).length/80))}" spellcheck="true" aria-label="${E(c.one)} ${n}" placeholder="${E(p)}" oninput="bflIn(${q},this)" onkeydown="bflKey(${q},this,event)" onpaste="bflPaste(${q},this,event)">${E(t)}</textarea>`+
  `<button type="button" class="bflDel" aria-label="${E(c.one)} ${n} maddesini sil" title="Maddeyi sil" onclick="bflDel(${q},this)">×</button></div>`}
function bflList(k,hint){let c=BFL_C[k],q=E(JSON.stringify(k)),L=bflRows(k),f=FI[k];
 return `<div class="bflBox" data-k="${E(k)}">${hint?`<p class="bflHint">${hint}</p>`:""}<div class="bflList">${L.map((t,i)=>bflRowHtml(k,t,i)).join("")}</div><button type="button" class="bflAdd" onclick="bflAdd(${q})">${E(c.add)}</button>`+
  (BFL_F[k]&&f&&f.words?`<small class="fontInfo wordHint" id="wc-${E(k)}">${bflWords(k,L)}</small>`:"")+`</div>`}
function bflInput(f){let c=BFL_C[f.id];return bflList(f.id,`Her ${E(c.one.toLocaleLowerCase("tr"))} ayrı maddeye; Enter yeni madde açar. Tek madde yazarsanız düz metin olarak kaydedilir.`)}
/* 00.10 Hizmet Coğrafyası: Yerel / Tek il seçiliyken seçeneklerin altında lokasyon listesi (Ortak Bilgiler › Hizmet Bölgesi Ayrıntısı). */
function bflGeo(f){if(!f||f.id!=="operating_region"||!BFL_GEO.includes(state.operating_region)||!FI.mk_geo_detail)return "";
 let city=state.operating_region==="city",g=FI.mk_geo_detail,sec=SI[g.section],
  hint=city?"Hizmet verdiğiniz ili ve gerekiyorsa öncelikli ilçeleri ayrı ayrı ekleyin.":"Hizmet verdiğiniz ilçe ve semtleri ayrı ayrı ekleyin. Bir semti ilçesiyle yazmak için “İlçe – Semt”.";
 return `<div class="bflGeo"><h4 class="bflGeoT">Lokasyonlar</h4>${bflList("mk_geo_detail",hint)}<p class="bflGeoNote">Liste ${E(sec?sec.name:"Ortak Bilgiler")} › ${E(g.label)} kararına kaydedilir; Yerel SEO, lokasyon sayfaları, reklam konum hedeflemesi ve SEO denetimi bu listeyi kullanır. <button type="button" class="bflLink" onclick="goToField(${E(JSON.stringify(g.section))},'mk_geo_detail')">Karara git →</button></p></div>`}
function bflBox(k){return document.querySelector('.bflBox[data-k="'+k+'"]')}
function bflRead(b){return [...b.querySelectorAll(".bflText")].map(x=>x.value)}
function bflGrow(el){if(!el||(window.CSS&&CSS.supports&&CSS.supports("field-sizing","content")))return;el.style.height="auto";el.style.height=el.scrollHeight+2+"px"}
function bflNum(b){let c=BFL_C[b.dataset.k];[...b.querySelectorAll(".bflRow")].forEach((r,i)=>{let n=i+1;r.setAttribute("aria-label",c.one+" "+n);r.querySelector(".bflNo").textContent=n+".";
 let t=r.querySelector(".bflText");t.setAttribute("aria-label",c.one+" "+n);t.placeholder=c.ph[Math.min(i,c.ph.length-1)];r.querySelector(".bflDel").setAttribute("aria-label",c.one+" "+n+" maddesini sil")})}
function bflRule(k){let f=FI[k],el=f&&document.querySelector('.field[data-field-id="'+k+'"]');if(!el)return;let rb=el.querySelector(".rule"),r=rule(f);
 if(rb&&r)rb.innerHTML="<b>BU SEÇİMDEN OLUŞAN KURAL</b>"+(typeof ruleAgText==="function"?ruleAgText(f,r):E(r));else if(typeof refreshRule==="function")refreshRule(f)}
function bflSave(k,b){let L=bflRead(b),v=bflSer(k,L);BFL_DRAFT[k]=L;if(v)state[k]=v;else delete state[k];if(FI[k])faAuto(k);save();renderRules();renderProgress();
 let w=document.getElementById("wc-"+k);if(w&&BFL_F[k])w.textContent=bflWords(k,L);bflRule(k)}
function bflIn(k,el){if(!requireProject()){refreshField(el.closest("[data-field-id]").dataset.fieldId);return}bflGrow(el);bflSave(k,el.closest(".bflBox"))}
/* Yeni madde satırı ekler (after satırından sonra, yoksa sona); numaraları yeniler, yeni kutuyu döndürür. */
function bflInsert(k,b,after,text){let t=document.createElement("template");t.innerHTML=bflRowHtml(k,text||"",0);let r=t.content.firstElementChild;
 if(after)after.after(r);else b.querySelector(".bflList").appendChild(r);bflNum(b);let x=r.querySelector(".bflText");bflGrow(x);return x}
function bflAdd(k){if(!requireProject())return;let b=bflBox(k);if(!b)return;let L=b.querySelectorAll(".bflText"),last=L[L.length-1];
 if(last&&!last.value.trim()){last.focus();return}let x=bflInsert(k,b,null,"");BFL_DRAFT[k]=bflRead(b);x.focus()}
function bflKey(k,el,ev){if(ev.isComposing||ev.altKey||ev.ctrlKey||ev.metaKey)return;let b=el.closest(".bflBox"),row=el.closest(".bflRow");
 if(ev.key==="Enter"&&!ev.shiftKey){ev.preventDefault();if(!requireProject())return;let a=el.selectionStart,z=el.selectionEnd,rest=el.value.slice(z);
  el.value=el.value.slice(0,a).replace(/\s+$/,"");bflGrow(el);let x=bflInsert(k,b,row,rest.replace(/^\s+/,""));x.focus();x.setSelectionRange(0,0);bflSave(k,b);return}
 if(ev.key==="Backspace"&&el.selectionStart===0&&el.selectionEnd===0){let prev=row.previousElementSibling;if(!prev)return;ev.preventDefault();if(!requireProject())return;
  let p=prev.querySelector(".bflText"),n=p.value.replace(/\s+$/,"").length,sep=n&&el.value?" ":"";p.value=p.value.replace(/\s+$/,"")+sep+el.value;row.remove();bflNum(b);bflGrow(p);
  p.focus();p.setSelectionRange(n+sep.length,n+sep.length);bflSave(k,b)}}
function bflPaste(k,el,ev){let t=ev.clipboardData||window.clipboardData;t=t?t.getData("text"):"";if(!(BFL_C[k].mode==="csv"?/[\n,;]/:/\n/).test(t))return;ev.preventDefault();if(!requireProject())return;
 let b=el.closest(".bflBox"),a=el.selectionStart,z=el.selectionEnd,L=bflParse(k,el.value.slice(0,a)+"\n"+t+"\n"+el.value.slice(z)),x=el;
 if(!L.length)L=[""];el.value=L[0];bflGrow(el);L.slice(1).forEach(s=>{x=bflInsert(k,b,x.closest(".bflRow"),s)});x.focus();x.setSelectionRange(x.value.length,x.value.length);bflSave(k,b)}
function bflDel(k,btn){if(!requireProject())return;let b=btn.closest(".bflBox"),r=btn.closest(".bflRow"),rows=[...b.querySelectorAll(".bflRow")],i=rows.indexOf(r);
 if(rows.length>1)r.remove();else r.querySelector(".bflText").value="";bflNum(b);bflSave(k,b);
 let L=b.querySelectorAll(".bflText"),t=L[Math.min(i,L.length-1)];(t||b.querySelector(".bflAdd")).focus()}
/* Kural: liste biçimindeki değer tek satırlık numaralı metne çevrilir (Claude promptu, kural listesi ve talimat dosyası). */
{const _bflRB=ruleBase;ruleBase=function(f){let r=_bflRB.apply(this,arguments),v=f&&state[f.id];
 if(r&&BFL_F[f.id]&&typeof v==="string"&&bflIsList(v)&&!(typeof noneOn==="function"&&noneOn(f)))r=r.split(v).join(bflRuleVal(f.id,v));return r}}
