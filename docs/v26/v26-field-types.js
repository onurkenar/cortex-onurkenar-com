/* Genel alan tipleri (2026-12-01, Cortex Geliştirme Talimatı G6 + G5).
   number  — alan özellikleri unit (ms, sn, dk, saat, gün, %, KB, MB, GB, px, adet), min, max, default, decimals (varsayılan 0);
             değer sayıdır. Okunamayan metin de kaydedilir (yumuşak doğrulama: aria-invalid + uyarı). Kuralda {value} = sayı + birim.
   matrix  — rows:[{id,label,desc?}] sabit satırlar ve iki biçimden biri:
             options → hücrede tek seçim, değer {satır: seçenek değeri}; seçeneklerin ruleDetail'i hangi satırlarda seçildiğiyle kurala eklenir;
             cols:[{id,label,type number|select|text|boolean,unit?,min?,max?,decimals?,options?}] → değer {satır:{sütun: değer}}.
             Matris showIf kaynağı olabilir: satırlardan biri koşuldaki değerlerden birini taşıyorsa koşul sağlanır.
             mxMigrate:[satır kimlikleri] — alan önceden tek seçimliyse eski metin değeri bu satırlara kopyalanır (okununca bir kez);
             sütunlu matriste mxMigrateMap {eski değer: {sütun: değer}} ile çevrilir (eşlemesi olmayan eski değer silinir).
   records — genel tablo: columns:[{id,label,type text|number|select|multiselect|boolean|url|date,options?,unit?,min?,max?,decimals?}];
             layout:"cards" → her satır açılır kart (çok sütunlu kayıtlar; özet çipleri summaryCols); window.FT_RULE[alan] kural metnini
             alanın kendi bloğuna bırakır (ör. G3 Hizmet Kaydı);
             window.REC kaydı olan (13. menüdeki) kayıt alanlarına dokunulmaz. Değer satır nesneleri dizisi; boş satır kayda girmez
             (ekranda oturum boyunca FT_DRAFT'ta durur).
   rowsFrom: matris satırları başka bir çoklu seçimde seçilenlerle sınırlanır.
   showIfAny:[[koşullar],[koşullar]] — showIf'e ek olarak gruplardan en az biri sağlanmalı ("veya"); koşulda path:"satır.sütun" ile
             sütunlu matris hücresine bakılabilir (ör. Modül Profili › crm › Katman modeli).
   Seçenekte showIf / showIfAny — koşulu sağlanmayan seçenek kartlarda gizlenir; önceden seçilmişse silinmez ama kurala girmez.
   lockCells:{satır:[seçenek]} — seçenekli matriste o satırda seçilemeyen hücreler (ör. hukuki metin makine çevirisiyle yayımlanmaz).
   derive kaynağı çoklu seçimse haritadaki ilk eşleşen değer alınır (ör. Sağdan Sola Destek ← Diller ∋ ar).
   Kuralda {rows} = matris / tablo özeti. Kaynak docs/v26/v26-field-types.{js,css} → docs/v26/alan_tipleri_ekle.py */
(function(){
if(window.FT_CORE)return;window.FT_CORE=1;
const FT_DRAFT={};
const clean=s=>String(s??"").replace(/\s*\(önerilen\)/g,"");
const nf=(n,d,g)=>Number(n).toLocaleString("tr-TR",{maximumFractionDigits:Math.max(d||0,0),useGrouping:g!==false});
const set=x=>x!==undefined&&x!==null&&String(x).trim()!=="";
const T=f=>!f?"":f.type==="number"?"n":f.type==="matrix"&&Array.isArray(f.rows)?"m":(f.type==="records"&&Array.isArray(f.columns)&&!(window.REC&&window.REC[f.id]))?"r":"";
const optsOf=c=>Array.isArray(c.options)?c.options:[];
const labOf=(c,v)=>clean((optsOf(c).find(o=>o.value===v)||{}).label||v);

/* ---- sayı ---- */
function numParse(raw,dec){let s=String(raw??"").trim().replace(/\s+/g,"").replace(/^\+/,"");if(!s)return null;
 if(s.includes(","))s=s.replace(/\./g,"").replace(",",".");else if(!dec&&/^-?\d{1,3}(\.\d{3})+$/.test(s))s=s.replace(/\./g,"");
 return /^-?\d+(\.\d+)?$/.test(s)?Number(s):NaN}
const unitTxt=c=>c.unit?(c.unit==="%"?"%":" "+c.unit):"";
function numShow(c,v){if(!set(v))return"";return typeof v==="number"?(c.unit==="%"?"%"+nf(v,c.decimals):nf(v,c.decimals)+unitTxt(c)):String(v)+unitTxt(c)}
function numEdit(c,v){return typeof v==="number"?nf(v,c.decimals,false):(v==null?"":String(v))}
function numWarn(c,v){if(!set(v))return"";if(typeof v!=="number")return "Sayı olarak okunamadı; değer yine kaydedildi.";
 if(!c.decimals&&!Number.isInteger(v))return "Tam sayı yazın.";
 if(c.min!=null&&v<c.min)return "En az "+numShow(c,c.min)+" olmalı.";if(c.max!=null&&v>c.max)return "En çok "+numShow(c,c.max)+" olmalı.";return""}
function numRange(c){let a=[];if(c.min!=null&&c.max!=null)a.push("Aralık: "+numShow(c,c.min)+" – "+numShow(c,c.max));else if(c.min!=null)a.push("En az "+numShow(c,c.min));else if(c.max!=null)a.push("En çok "+numShow(c,c.max));
 if(c.default!=null)a.push("Önerilen: "+numShow(c,c.default));if(c.decimals)a.push(c.decimals+" ondalık basamağa kadar");return a.join(" · ")}
function numCtl(c,v,attrs){let w=numWarn(c,v);return `<span class="ftNum"><input class="control ftNumIn" inputmode="decimal" autocomplete="off" value="${E(numEdit(c,v))}"${w?' aria-invalid="true"':""} ${attrs}>${c.unit?`<span class="ftUnit" aria-hidden="true">${E(c.unit)}</span>`:""}</span>`}
function numField(f){let v=state[f.id],w=numWarn(f,v),r=numRange(f);
 return `<div class="ftNumWrap">${numCtl(f,v,`aria-label="${E(f.label+(f.unit?" ("+f.unit+")":""))}" aria-describedby="ftn-${f.id}" placeholder="${E(f.default!=null?numEdit(f,f.default):"")}" oninput="ftNumIn('${f.id}',this)" onchange="ftNumDone('${f.id}')"`)}${f.default!=null&&!set(v)?`<button type="button" class="ftDef" data-v26 onclick="ftNumDef('${f.id}')">Önerileni kullan: ${E(numShow(f,f.default))}</button>`:""}</div><small class="ftHint${w?" bad":""}" id="ftn-${f.id}" data-r="${E(r)}">${E(w||r)}</small>`}
function ftRule(f){let el=document.querySelector('.field[data-field-id="'+f.id+'"]');if(!el)return;let rb=el.querySelector(".rule"),r=rule(f);
 if(rb&&r)rb.innerHTML="<b>BU SEÇİMDEN OLUŞAN KURAL</b>"+(typeof ruleAgText==="function"?ruleAgText(f,r):E(r));else if(typeof refreshRule==="function")refreshRule(f)}
function after(id){faAuto(id);save();renderRules();renderProgress();ftRule(FI[id])}
window.ftNumIn=function(id,el){if(!requireProject()){refreshField(id);return}let f=FI[id],n=numParse(el.value,f.decimals);
 if(n===null)delete state[id];else state[id]=isNaN(n)?el.value.trim():n;let w=numWarn(f,state[id]);el.setAttribute("aria-invalid",w?"true":"false");
 let h=document.getElementById("ftn-"+id);if(h){h.textContent=w||h.dataset.r||"";h.classList.toggle("bad",!!w)}
 let b=el.closest(".field")&&el.closest(".field").querySelector(".ftDef");if(b&&set(state[id]))b.remove();after(id)};
window.ftNumDone=function(id){if(GATES.has(id))renderConfig()};
window.ftNumDef=function(id){if(!requireProject())return;let f=FI[id];state[id]=f.default;faAuto(id);save();if(GATES.has(id))renderConfig();else{renderFields();renderProgress()}renderRules()};

/* ---- hücre (matris sütunu, tablo sütunu) ---- */
function cellSet(x){return set(x)||x===true||x===false}
const dShow=x=>/^\d{4}-\d{2}-\d{2}$/.test(String(x))?String(x).split("-").reverse().join("."):String(x);
function cellShow(c,x){if(!cellSet(x))return"";if(c.type==="number")return numShow(c,x);if(c.type==="select")return labOf(c,x);if(c.type==="multiselect")return (Array.isArray(x)?x:[x]).map(v=>labOf(c,v)).join(", ");if(c.type==="date")return dShow(x);if(c.type==="boolean")return x?"evet":"hayır";return String(x)}
function cellRead(c,el){if(c.type==="multiselect"){let a=[...el.closest(".rxMs").querySelectorAll("input:checked")].map(i=>i.value);return a.length?a:undefined}
 if(c.type==="number"){let n=numParse(el.value,c.decimals);return n===null?undefined:isNaN(n)?el.value.trim():n}
 if(c.type==="boolean")return el.value===""?undefined:el.value==="1";let v=el.value.trim();return v===""?undefined:v}
function cellCtl(c,x,js,aria){let a=`aria-label="${E(aria)}"`;
 if(c.type==="number")return numCtl(c,x,`${a} placeholder="${E(c.default!=null?numEdit(c,c.default):"")}" oninput="${js}"`);
 if(c.type==="select")return `<select class="control" data-native ${a} onchange="${js}"><option value="">—</option>${optsOf(c).map(o=>`<option value="${E(o.value)}"${o.value===x?" selected":""}>${E(clean(o.label))}</option>`).join("")}</select>`;
 if(c.type==="multiselect")return `<div class="rxMs" role="group" ${a}>${optsOf(c).map(o=>`<label class="rxChk"><input type="checkbox" value="${E(o.value)}"${Array.isArray(x)&&x.includes(o.value)?" checked":""} onchange="${js}"><span>${E(clean(o.label))}</span></label>`).join("")}</div>`;
 if(c.type==="date")return `<input class="control" type="date" value="${E(x??"")}" ${a} onchange="${js}">`;
 if(c.type==="boolean")return `<select class="control" data-native ${a} onchange="${js}"><option value="">—</option><option value="1"${x===true?" selected":""}>Evet</option><option value="0"${x===false?" selected":""}>Hayır</option></select>`;
 return `<input class="control" ${c.type==="url"?'type="url" ':""}value="${E(x??"")}" placeholder="${E(c.placeholder||"")}" ${a} oninput="${js}">`}
function cellMark(c,el,x){if(c.type==="number")el.setAttribute("aria-invalid",numWarn(c,x)?"true":"false")}

/* ---- matris ---- */
/* rowsFrom: satırlar başka bir çoklu seçimde seçilenlerle sınırlanır (ör. Onay Matrisi ← Onaya Tabi İşlemler); seçilmeyen satırın değeri silinmez, yalnız gösterilmez */
const RW=f=>f.rowsFrom?f.rows.filter(r=>Array.isArray(state[f.rowsFrom])&&state[f.rowsFrom].includes(r.id)):f.rows;
function mxMig(f){let v=state[f.id];if(typeof v==="string"&&v.trim()&&f.cols&&f.mxMigrateMap){let m=f.mxMigrateMap[v],o={};if(m)(f.mxMigrate||[]).forEach(r=>{if(f.rows.some(x=>x.id===r))o[r]={...m}});if(Object.keys(o).length)state[f.id]=o;else delete state[f.id];return}
 if(typeof v==="string"&&v.trim()&&!f.cols){let o={};(f.mxMigrate||[]).forEach(r=>{if(f.rows.some(x=>x.id===r))o[r]=v});if(Object.keys(o).length)state[f.id]=o;else delete state[f.id]}
 else if(v!=null&&(typeof v!=="object"||Array.isArray(v)))delete state[f.id]}
function mxVal(f){mxMig(f);let v=state[f.id];return v&&typeof v==="object"&&!Array.isArray(v)?v:{}}
function mxHas(f){let v=mxVal(f);return f.cols?RW(f).some(r=>v[r.id]&&f.cols.some(c=>cellSet(v[r.id][c.id]))):RW(f).some(r=>set(v[r.id]))}
function mxVals(f){let v=mxVal(f);return f.cols?[]:RW(f).map(r=>v[r.id]).filter(set)}
function mxRows(f){let v=mxVal(f);return f.cols
 ?RW(f).filter(r=>v[r.id]&&f.cols.some(c=>cellSet(v[r.id][c.id]))).map(r=>r.label+": "+f.cols.filter(c=>cellSet(v[r.id][c.id])).map(c=>c.label+" "+cellShow(c,v[r.id][c.id])).join(", "))
 :RW(f).filter(r=>set(v[r.id])).map(r=>r.label+": "+labOf(f,v[r.id]))}
function mxRule(f){let v=mxVal(f),t=(f.rule||"{label}: {rows}.").replaceAll("{label}",f.label).replaceAll("{rows}",mxRows(f).join("; "));
 if(!f.cols){let d=optsOf(f).map(o=>{let rs=RW(f).filter(r=>v[r.id]===o.value).map(r=>r.label);return o.ruleDetail&&rs.length?clean(o.label)+" ("+rs.join(", ")+"): "+o.ruleDetail:""}).filter(Boolean);if(d.length)t+=" "+d.join(" ")}
 return t}
function mxBox(f){let v=mxVal(f),O=optsOf(f),id=f.id,rh=E(f.rowHead||"Hesap / alan");
 if(f.rowsFrom&&!RW(f).length){let g=FI[f.rowsFrom];return `<p class="mxNote">Satırlar ${g?`“${E(g.label)}”`:"kaynak karar"} kararında seçilenlerden gelir; önce orada seçim yapın.</p>`}
 if(f.cols)return `<div class="mxBox cols" data-mx="${id}"><div class="mxScroll"><table class="mxT"><thead><tr><th scope="col">${rh}</th>${f.cols.map(c=>`<th scope="col">${E(c.label)}${c.unit?` <small>(${E(c.unit)})</small>`:""}</th>`).join("")}</tr></thead><tbody>${RW(f).map(r=>`<tr data-r="${r.id}"><th scope="row"><b>${E(r.label)}</b>${r.desc?`<small>${E(r.desc)}</small>`:""}</th>${f.cols.map(c=>`<td data-l="${E(c.label)}">${cellCtl(c,(v[r.id]||{})[c.id],`ftMxC('${id}','${r.id}','${c.id}',this)`,r.label+" · "+c.label)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>${f.mxNote?`<p class="mxNote">${E(f.mxNote)}</p>`:""}</div>`;
 return `<div class="mxBox" data-mx="${id}" role="group" aria-label="${E(f.label)}"><div class="mxScroll"><table class="mxT"><thead><tr><th scope="col">${rh}</th>${O.map(o=>`<th scope="col">${E(clean(o.label))}</th>`).join("")}<th scope="col"><span class="mxSr">Temizle</span></th></tr></thead><tbody>${RW(f).map(r=>`<tr data-r="${r.id}"${set(v[r.id])?' class="on"':""}><th scope="row"><b>${E(r.label)}</b>${r.desc?`<small>${E(r.desc)}</small>`:""}</th>${O.map(o=>`<td data-l="${E(clean(o.label))}"><label class="mxCell"><input type="radio" name="mx-${id}-${r.id}" value="${E(o.value)}"${v[r.id]===o.value?" checked":""}${f.lockCells&&(f.lockCells[r.id]||[]).includes(o.value)?" disabled title=\"Bu satırda seçilemez\"":""} aria-label="${E(r.label+": "+clean(o.label))}" onchange="ftMx('${id}','${r.id}',this.value)"><span>${E(clean(o.label))}</span></label></td>`).join("")}<td class="mxC"><button type="button" class="mxClr"${set(v[r.id])?"":" disabled"} aria-label="${E(r.label)} seçimini temizle" title="Seçimi temizle" onclick="ftMx('${id}','${r.id}',null)">×</button></td></tr>`).join("")}</tbody></table></div>${O.some(o=>o.explanation)?`<details class="mxLegend"><summary>Seçeneklerin açıklaması</summary><dl>${O.map(o=>`<dt>${E(clean(o.label))}</dt><dd>${E(o.explanation||"")}</dd>`).join("")}</dl></details>`:""}<p class="mxNote">${E(f.mxNote||"Boş bırakılan satır kurala yazılmaz; projede karşılığı olmayan satırı boş bırakın.")}</p></div>`}
window.ftMx=function(id,r,val){if(!requireProject()){refreshField(id);return}let f=FI[id],o={...mxVal(f)};if(val!=null&&f.lockCells&&(f.lockCells[r]||[]).includes(val)){refreshField(id);return}if(val==null)delete o[r];else o[r]=val;
 if(Object.keys(o).length)state[id]=o;else delete state[id];faAuto(id);save();if(GATES.has(id))renderConfig();else{renderFields();renderProgress()}renderRules();
 setTimeout(()=>{let t=document.querySelector(`.mxBox[data-mx="${id}"] tr[data-r="${r}"]`);let i=t&&(t.querySelector("input:checked")||t.querySelector("input"));if(i)i.focus()},0)};
window.ftMxC=function(id,r,c,el){if(!requireProject()){refreshField(id);return}let f=FI[id],col=f.cols.find(x=>x.id===c),o=JSON.parse(JSON.stringify(mxVal(f))),x=cellRead(col,el);
 o[r]=o[r]||{};if(x===undefined)delete o[r][c];else o[r][c]=x;if(!Object.keys(o[r]).length)delete o[r];if(Object.keys(o).length)state[id]=o;else delete state[id];cellMark(col,el,x);after(id)};

/* ---- genel tablo ---- */
/* sütunda isteğe bağlı showIf [{field, in}] (2026-12-14): koşulu sağlanmayan sütun tabloda, kartta ve kural metninde gösterilmez; değeri silinmez */
const colsOf=f=>(f.columns||[]).filter(c=>!Array.isArray(c.showIf)||c.showIf.every(q=>{let v=state[q.field];return (Array.isArray(v)?v:[v]).some(x=>(q.in||[]).includes(x))}));
const rowSet=(f,row)=>row&&f.columns.some(c=>cellSet(row[c.id]));
function rxRows(f){let v=state[f.id];return Array.isArray(v)?v.filter(x=>rowSet(f,x)):[]}
function rxText(f){let C=colsOf(f);return rxRows(f).map(row=>{let a=C.filter(c=>cellSet(row[c.id])),h=a[0]&&a[0]===C[0]?cellShow(C[0],row[C[0].id]):"",rest=a.filter(c=>c!==C[0]||!h).map(c=>c.label+": "+cellShow(c,row[c.id]));return h?(rest.length?h+" ("+rest.join("; ")+")":h):rest.join("; ")})}
function rxRule(f){if(window.FT_RULE&&window.FT_RULE[f.id])return window.FT_RULE[f.id](f);return (f.rule||"{label}: {rows}.").replaceAll("{label}",f.label).replaceAll("{rows}",rxText(f).join(" · "))}
function rxDraft(f){let d=FT_DRAFT[f.id],s=rxRows(f);if(!d||JSON.stringify(d.filter(x=>rowSet(f,x)))!==JSON.stringify(s))d=s.map(x=>({...x}));if(!d.length)d=[{}];FT_DRAFT[f.id]=d;return d}
const FT_OPEN={};
function rxCards(f){let C=colsOf(f),d=rxDraft(f),id=f.id,O=FT_OPEN[id]||(FT_OPEN[id]=new Set()),S=(f.summaryCols||[]).map(k=>C.find(c=>c.id===k)).filter(Boolean);
 return `<div class="rxBox cards" data-rx="${id}">${d.map((row,i)=>{let op=O.has(i)||!rowSet(f,row);return `<details class="rxCard" data-i="${i}"${op?" open":""} ontoggle="ftRxTg('${id}',${i},this.open)"><summary><span class="rxCN">${i+1}</span><b class="rxCT">${E(cellShow(C[0],row[C[0].id])||"Yeni kayıt")}</b>${S.map(c=>cellSet(row[c.id])?`<span class="rxChip" data-c="${c.id}" data-v="${E(String(row[c.id]))}">${E(cellShow(c,row[c.id]))}</span>`:"").join("")}</summary><div class="rxGrid">${C.map(c=>`<div class="rxF${c.type==="multiselect"?" wide":""}"><span class="rxL">${E(c.label)}${c.unit?` (${E(c.unit)})`:""}</span>${cellCtl(c,row[c.id],`ftRx('${id}',${i},'${c.id}',this)`,(i+1)+". kayıt · "+c.label)}</div>`).join("")}</div><button type="button" class="rxDel" onclick="ftRxDel('${id}',${i})">Kaydı sil</button></details>`}).join("")}<button type="button" class="rxAdd" onclick="ftRxAdd('${id}')">+ ${E(f.addLabel||"Kayıt ekle")}</button>${window.FT_TOOLS&&window.FT_TOOLS[id]?window.FT_TOOLS[id](f):""}</div>`}
window.ftRxTg=function(id,i,o){let O=FT_OPEN[id]||(FT_OPEN[id]=new Set());o?O.add(i):O.delete(i)};
function rxBox(f){if(f.layout==="cards")return rxCards(f);let C=colsOf(f),d=rxDraft(f),id=f.id;
 return `<div class="rxBox" data-rx="${id}"><div class="mxScroll"><table class="mxT rxT"><thead><tr><th scope="col" class="rxN">#</th>${C.map(c=>`<th scope="col">${E(c.label)}${c.unit?` <small>(${E(c.unit)})</small>`:""}</th>`).join("")}<th scope="col"><span class="mxSr">Sil</span></th></tr></thead><tbody>${d.map((row,i)=>`<tr data-i="${i}"><td class="rxN">${i+1}</td>${C.map(c=>`<td data-l="${E(c.label)}">${cellCtl(c,row[c.id],`ftRx('${id}',${i},'${c.id}',this)`,(i+1)+". satır · "+c.label)}</td>`).join("")}<td class="mxC"><button type="button" class="mxClr" aria-label="${i+1}. satırı sil" title="Satırı sil" onclick="ftRxDel('${id}',${i})">×</button></td></tr>`).join("")}</tbody></table></div><button type="button" class="rxAdd" onclick="ftRxAdd('${id}')">+ ${E(f.addLabel||"Satır ekle")}</button></div>`}
function rxSave(id){let f=FI[id],s=FT_DRAFT[id].filter(x=>rowSet(f,x)).map(x=>({...x}));if(s.length)state[id]=s;else delete state[id]}
window.ftRx=function(id,i,c,el){if(!requireProject()){refreshField(id);return}let f=FI[id],col=f.columns.find(x=>x.id===c),d=FT_DRAFT[id]||rxDraft(f),x=cellRead(col,el);
 d[i]=d[i]||{};if(x===undefined)delete d[i][c];else d[i][c]=x;cellMark(col,el,x);rxSave(id);after(id);
 if(f.layout==="cards"&&c===f.columns[0].id){let t=el.closest(".rxCard");t=t&&t.querySelector(".rxCT");if(t)t.textContent=cellShow(col,x)||"Yeni kayıt"}};
window.ftRxAdd=function(id){if(!requireProject())return;let f=FI[id],d=FT_DRAFT[id]||rxDraft(f);d.push({});(FT_OPEN[id]||(FT_OPEN[id]=new Set())).add(d.length-1);refreshField(id);
 setTimeout(()=>{let r=document.querySelectorAll(`.rxBox[data-rx="${id}"] tbody tr, .rxBox[data-rx="${id}"] .rxCard`);let i=r.length&&r[r.length-1].querySelector("input,select");if(i)i.focus()},0)};
window.ftRxDel=function(id,i){if(!requireProject())return;let f=FI[id],d=FT_DRAFT[id]||rxDraft(f);d.splice(i,1);FT_OPEN[id]=new Set([...(FT_OPEN[id]||[])].filter(k=>k!==i).map(k=>k>i?k-1:k));if(!d.length)d.push({});rxSave(id);faAuto(id);save();renderRules();renderProgress();refreshField(id)};

/* ---- sarmalayıcılar ---- */
function condOk(c){let s=FI[c.field];if(!s||!_sh(s))return false;let v=state[c.field];
 if(c.path){let [r,k]=c.path.split(".");v=v&&typeof v==="object"&&v[r]?v[r][k]:undefined}else if(T(s)==="m")v=mxVals(s);
 return Array.isArray(v)?v.some(x=>c.in.includes(x)):c.in.includes(v)}
F.forEach(f=>(f.showIfAny||[]).forEach(g=>g.forEach(c=>{if(typeof GATES!=="undefined")GATES.add(c.field)})));
const _sh=shown;shown=function(f){if(f&&f.showIfAny&&!f.showIfAny.some(g=>g.every(c=>condOk(c)&&shown(FI[c.field]))))return false;if(f&&f.showIf&&f.showIf.some(c=>T(FI[c.field])==="m")){if(!_sh({showIf:f.showIf.filter(c=>T(FI[c.field])!=="m")}))return false;
  if(!f.showIf.filter(c=>T(FI[c.field])==="m").every(c=>shown(FI[c.field])&&mxVals(FI[c.field]).some(x=>c.in.includes(x))))return false;
  return _sh({...f,showIf:null})}return _sh.apply(this,arguments)};
/* seçenek düzeyinde koşul */
const ocond=o=>(!o.showIf||o.showIf.every(c=>condOk(c)&&shown(FI[c.field])))&&(!o.showIfAny||o.showIfAny.some(g=>g.every(c=>condOk(c)&&shown(FI[c.field]))));
F.forEach(f=>{if((f.options||[]).some(o=>o.showIf||o.showIfAny))f._oc=1});
const _op=opts;opts=function(f){let L=_op.apply(this,arguments);return f&&f._oc?L.filter(ocond):L};
function ocSwap(f,fn,self,args){let v=state[f.id];if(!f._oc||!Array.isArray(v))return fn.apply(self,args);let vis=opts(f).map(o=>o.value),k=v.filter(x=>vis.includes(x));
 if(k.length===v.length)return fn.apply(self,args);state[f.id]=k;try{return fn.apply(self,args)}finally{state[f.id]=v}}
const _is=isset;isset=function(f){if(f&&f._oc&&Array.isArray(state[f.id]))return ocSwap(f,_is2,this,arguments);return _is2.apply(this,arguments)};
function _is2(f){let t=T(f);if(!t||t==="n")return _is.apply(this,arguments);if(typeof noneOn==="function"&&noneOn(f))return true;return t==="m"?mxHas(f):rxRows(f).length>0}
const _rb=ruleBase;ruleBase=function(f){if(f&&f._oc&&Array.isArray(state[f.id]))return ocSwap(f,_rb2,this,arguments);return _rb2.apply(this,arguments)};
function _rb2(f){let t=T(f);if(!t)return _rb.apply(this,arguments);if(!isset(f))return"";if(typeof noneOn==="function"&&noneOn(f))return noneRule(f);
 if(t==="n"){let s=numShow(f,state[f.id]);return (f.rule||"{label}: {value}.").replaceAll("{value}",s).replaceAll("{label}",s)}return t==="m"?mxRule(f):rxRule(f)};
const _one=one;one=function(f){let t=T(f);if(!t)return _one.apply(this,arguments);if(t==="m")mxMig(f);let h=_one.apply(this,arguments),
 re=new RegExp('<input class="control" value="[^"]*" placeholder="[^"]*" oninput="state\\[\''+f.id+'\'\\]=this\\.value;[^"]*">');
 return h.replace(re,()=>t==="n"?numField(f):t==="m"?mxBox(f):rxBox(f))};
const _rs=window.recSum;window.recSum=function(f){let t=T(f);if(!t)return _rs?_rs(f):"";if(!isset(f))return"";
 if(t==="n")return numShow(f,state[f.id]);if(t==="m"){let s=mxRows(f).join("; ");return s.length>160?s.slice(0,157)+"…":s}
 let R=rxRows(f),C=f.columns[0];return R.length+" satır: "+R.slice(0,3).map(x=>cellShow(C,x[C.id])||"—").join(", ")+(R.length>3?"…":"")};
if(typeof ocDv==="function"){const _dv=ocDv;ocDv=function(f){let d=f&&f.derive,v=d&&state[d.from];if(d&&d.map&&Array.isArray(v)){if(!FI[d.from]||!isset(FI[d.from]))return null;let k=Object.keys(d.map).find(x=>v.includes(x));return k===undefined?null:d.map[k]}return _dv.apply(this,arguments)}}
window.FT={numParse,numShow,numWarn,mxVals,mxRows,mxRule,rxRows,rxText,T,cellShow,labOf,dShow};
})();
