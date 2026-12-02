/* Ek açıklama (2026-11-13, kullanıcı isteği: "seçimlere ilave açıklama ekleyebilmeliyim").
   Her karara (serbest metin alanları hariç) isteğe bağlı açıklama: state.fieldNotes = {alan id: metin}; boşalınca silinir.
   Açıklama karar verilmişse kuralın sonuna "Ek açıklama: …" olarak eklenir (rule → fnAdd); böylece Proje Kuralları,
   Claude promptu, talimat dosyası, JSON, Yapılacaklar ve SEO denetim promptu aynı metni alır. Kaynak docs/v26/v26-notes.js
   → docs/v26/ek_aciklama_ekle.py
   2026-12-01 (Cortex geliştirme talimatı G11 + G1): not bütün alan tiplerinde (text / textarea dahil) çalışır;
   notta [[alan_id]] ya da [[sec:bölüm_id]] yazılabilir — ekranda, kuralda, promptta ve JSON kurallarında o anki
   menü numarası + adla gösterilir (xrefText; state'te kimlik olarak kalır); "[[" yazınca arama listesi açılır;
   notlardaki elle yazılmış menü numaraları (ör. 2.6.3.7) kullanıcı onayıyla [[kimlik]]'e çevrilir (xrefScan /
   xrefOpen; eşleşmeyenler raporda, değiştirilmez; state.xrefMig = uygulama tarihi). */
const FN_OPEN={};
function fnOk(f){return !!f}
function fnGet(id){let n=state.fieldNotes;return n&&typeof n==="object"&&typeof n[id]==="string"?n[id]:""}
/* 2026-12-01 (kullanıcı isteği: "Ek açıklama alanında n adet not girilebilmeli ve ek açıklama alanları zengin metin editörü olmalı"):
   bir karara birden çok not; her not biçimli metin (kalın, italik, madde ve numaralı liste, bağlantı) — ekranda biçimli düzenleyici,
   kayıtta Markdown alt kümesi (**kalın**, *italik*, "- " / "1. " satırları, [metin](https://…)). Kayıt biçimi metin olarak kalır:
   notlar FN_SEP ile tek metinde birleşir (state.fieldNotes[id] yine metin — eski kayıt, içe aktarma, JSON parçaları ve [[referans]]
   taşıması değişmez). Kurala tek notta "Ek açıklama: …", birden çok notta "Ek açıklamalar: (1) … (2) …" olarak düz metin girer
   (fnPlain: biçim işaretleri atılır, bağlantı "metin (adres)" olur; eski düz notlar aynen kalır). Yapıştırılan içerik düz metne çevrilir. */
const FN_SEP="\n\n⸻\n\n";
function fnList(id){return fnGet(id).split(FN_SEP).map(x=>x.replace(/^\s+|\s+$/g,"")).filter(Boolean)}
function fnPlain(md){return String(md||"").replace(/\[([^\]\n]+)\]\(((?:https?:\/\/|mailto:)[^)\s]+)\)/g,"$1 ($2)").replace(/\*\*([^*\n]+?)\*\*/g,"$1").replace(/(^|[\s(])\*([^\s*][^*\n]*?[^\s*]|[^\s*])\*(?=$|[\s.,;:!?)])/g,"$1$2")}
/* H3 (2026-12-02): GFM tablosu — başlık satırı + ayırıcı + satırlar */
const FN_TSEP=/^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$/;
function fnCells(l){return l.trim().replace(/^\|/,"").replace(/\|$/,"").split("|").map(c=>c.trim())}
function fnTbl(ls,i){if(!/^\s*\|/.test(ls[i]||"")||!FN_TSEP.test(ls[i+1]||""))return null;let h=fnCells(ls[i]),rows=[],j=i+2;while(j<ls.length&&/^\s*\|/.test(ls[j])){rows.push(fnCells(ls[j]));j++}return {h,rows,next:j}}
/* H5: notun başındaki [[?]] → onay bekliyor */
const FN_PEND=/^\s*\[\[\?\]\]\s*/;
function fnIsPend(t){return FN_PEND.test(String(t||""))}
/* H4 (2026-12-02): madde ve numaralı satırlar çıktıda satır sonuyla korunur (girintili), tablo satırları "- başlık: değer; …" olur;
   paragraflar tek satırda birleşir. Satır sonları boşluğa çevrilince eski tek satırlık metinle aynıdır (Yapılacaklar parmak izi). */
function fnOne(t){let pend=fnIsPend(t),src=xrefText(fnPlain(String(t||"").replace(FN_PEND,""))),ls=src.split("\n"),out="",last="",i=0;
 const add=(x,li)=>{x=x.replace(/\s+/g," ").trim();if(!x)return;out+=out?(li||last==="li"?"\n   ":" "):"";out+=x;last=li?"li":"p"};
 while(i<ls.length){let tb=fnTbl(ls,i);if(tb){tb.rows.forEach(r=>{let c=tb.h.map((h,k)=>[h,r[k]||""]).filter(x=>x[1].trim()).map(([h,v])=>(h?h+": ":"")+v).join("; ");if(c)add("- "+c,true)});i=tb.next;continue}
  let l=ls[i].trim();i++;if(!l)continue;add(l,/^(-|\d+[.)])\s+/.test(l))}
 let x=out.trim();if(x&&!/[.!?…)\]"”]$/.test(x))x+=".";return x&&pend?"(taslak — onaylanmadı) "+x:x}
function fnClean(t){let L=String(t||"").split(FN_SEP).map(fnOne).filter(Boolean);return L.length>1?L.map((x,i)=>"("+(i+1)+") "+x).join("\n\n   "):(L[0]||"")}
function fnAdd(f,r){if(!r||!fnOk(f))return r;let t=fnClean(fnGet(f.id));return t?r.replace(/\s+$/,"")+(fnList(f.id).length>1?" Ek açıklamalar: ":" Ek açıklama: ")+t:r}
function fnHint(f){return isset(f)?"Kuralın sonuna “Ek açıklama:” olarak eklenir; Proje Kuralları’na, Claude promptuna, talimat dosyasına ve JSON’a girer.":"Karar verildiğinde kuralın sonuna “Ek açıklama:” olarak eklenir."}
/* Markdown alt kümesi → düzenleyici HTML'i (her şey E() ile kaçırılır; bağlantı yalnız http(s) / mailto) */
function fnInl(s){return E(s).replace(/\[([^\]\n]+)\]\(((?:https?:\/\/|mailto:)[^)\s]+)\)/g,(m,t,u)=>`<a href="${u}" target="_blank" rel="noopener noreferrer">${t}</a>`).replace(/\*\*([^*\n]+?)\*\*/g,"<b>$1</b>").replace(/(^|[\s(])\*([^\s*][^*\n]*?[^\s*]|[^\s*])\*(?=$|[\s.,;:!?)])/g,"$1<i>$2</i>")}
function fnMdHtml(md){let out="",ls=String(md||"").replace(FN_PEND,"").split("\n"),i=0;while(i<ls.length){let l=ls[i];
  let tb=fnTbl(ls,i);if(tb){out+='<table class="fnTbl"><thead><tr>'+tb.h.map(h=>"<th>"+fnInl(h)+"</th>").join("")+"</tr></thead><tbody>"+tb.rows.map(r=>"<tr>"+tb.h.map((_,k)=>"<td>"+fnInl(r[k]||"")+"</td>").join("")+"</tr>").join("")+"</tbody></table>";i=tb.next;continue}
  if(/^\s*-\s+/.test(l)){out+="<ul>";while(i<ls.length&&/^\s*-\s+/.test(ls[i])){out+="<li>"+fnInl(ls[i].replace(/^\s*-\s+/,""))+"</li>";i++}out+="</ul>";continue}
  if(/^\s*\d+[.)]\s+/.test(l)){out+="<ol>";while(i<ls.length&&/^\s*\d+[.)]\s+/.test(ls[i])){out+="<li>"+fnInl(ls[i].replace(/^\s*\d+[.)]\s+/,""))+"</li>";i++}out+="</ol>";continue}
  out+=l.trim()?"<div>"+fnInl(l)+"</div>":"<div><br></div>";i++}return out}
/* düzenleyici DOM'u → Markdown */
function fnSer(n){let md="";n.childNodes.forEach(c=>{if(c.nodeType===3){md+=c.nodeValue.replace(/ /g," ");return}if(c.nodeType!==1)return;let t=c.tagName,inn=()=>fnSer(c);
  if(t==="BR"){md+="\n";return}
  if(t==="B"||t==="STRONG"){let x=inn();md+=x.trim()?"**"+x.trim()+"**"+(/\s$/.test(x)?" ":""):x;return}
  if(t==="I"||t==="EM"){let x=inn();md+=x.trim()?"*"+x.trim()+"*"+(/\s$/.test(x)?" ":""):x;return}
  if(t==="A"){let h=c.getAttribute("href")||"",x=inn().trim();md+=/^(https?:\/\/|mailto:)\S+$/.test(h)&&x?"["+x.replace(/[\[\]]/g,"")+"]("+h+")":x;return}
  if(t==="TABLE"){if(md&&!md.endsWith("\n"))md+="\n";let rows=[...c.querySelectorAll("tr")].map(tr=>[...tr.children].map(td=>fnSer(td).replace(/\n+/g," ").replace(/\|/g,"/").trim()));if(rows.length){let n=Math.max(...rows.map(r=>r.length));const ln=r=>"| "+Array.from({length:n},(_,k)=>r[k]||"").join(" | ")+" |";md+=ln(rows[0])+"\n|"+Array(n).fill("---").join("|")+"|\n"+rows.slice(1).map(ln).join("\n")+(rows.length>1?"\n":"")}return}
  if(t==="UL"||t==="OL"){if(md&&!md.endsWith("\n"))md+="\n";let k=0;c.childNodes.forEach(li=>{if(li.nodeType!==1)return;let x=fnSer(li).replace(/\n+/g," ").trim();if(x)md+=(t==="OL"?(++k)+". ":"- ")+x+"\n"});return}
  if(t==="DIV"||t==="P"||t==="LI"){if(md&&!md.endsWith("\n"))md+="\n";if(c.childNodes.length===1&&c.firstChild.nodeName==="BR"){md+="\n";return}md+=inn().replace(/\n$/,"")+"\n";return}
  md+=inn()});return md}
function fnMd(el){return fnSer(el).replace(/[ \t]+\n/g,"\n").replace(/\n{3,}/g,"\n\n").replace(/^\s+|\s+$/g,"")}
const FN_EXTRA={};
function fnNote(f,md,i,n){let q=E(JSON.stringify(f.id)),pd=fnIsPend(md);return `<div class="fnNote${pd?" pend":""}" data-i="${i}" data-pending="${pd?1:0}"><div class="fnBar" role="toolbar" aria-label="${i+1}. not için biçim">
 <button type="button" data-fc="bold" aria-label="Kalın" title="Kalın (⌘B)"><b>K</b></button><button type="button" data-fc="italic" aria-label="İtalik" title="İtalik (⌘I)"><i>İ</i></button>
 <button type="button" data-fc="insertUnorderedList" aria-label="Madde listesi" title="Madde listesi">• Liste</button><button type="button" data-fc="insertOrderedList" aria-label="Numaralı liste" title="Numaralı liste">1. Liste</button>
 <button type="button" data-fc="table" aria-label="Tablo ekle" title="Tablo ekle (3 sütun)">Tablo</button><button type="button" data-fc="link" aria-label="Bağlantı ekle" title="Bağlantı ekle">Bağlantı</button><button type="button" data-fc="removeFormat" aria-label="Biçimi temizle" title="Biçimi temizle">Temizle</button>
 <button type="button" class="fnPendB" data-fp="1" aria-pressed="${pd}" title="Bu notu onay bekleyen taslak olarak işaretle">${pd?"⏳ Onay bekliyor":"Onay bekliyor olarak işaretle"}</button><span class="fnNo">${n>1?(i+1)+". not":""}</span><button type="button" class="fnDel" data-fd="1" aria-label="${i+1}. notu sil" title="Notu sil">Notu sil</button></div>
 <div class="control fnRich" contenteditable="true" role="textbox" aria-multiline="true" aria-label="${E(f.label)} için ${i+1}. ek açıklama" data-fid="${E(f.id)}" data-ph="Bu seçimle ilgili ayrıntı, istisna ya da gerekçe yazın…">${fnMdHtml(md)}</div>
 <div class="fnPrev"${/\[\[(?!\?\]\])/.test(md)?"":" hidden"}>${xrefPrev(md.replace(FN_PEND,""))}</div></div>`}
function fnBox(f){if(!fnOk(f))return "";let L=fnList(f.id),has=L.length>0,q=E(JSON.stringify(f.id)),open=FN_OPEN[f.id]!==undefined?FN_OPEN[f.id]:has,ex=FN_EXTRA[f.id]||0,N=L.concat(Array(Math.max(ex,L.length?0:1)).fill(""));
 return `<details class="fnBox${has?" has":""}"${open?" open":""} ontoggle="fnTog(${q},this.open)"><summary data-v26="fn">Ek açıklama <span class="fnSt">${has?(L.length>1?L.length+" not":"eklendi"):"isteğe bağlı"}${L.filter(fnIsPend).length?` · <b class="fnPendN">${L.filter(fnIsPend).length} onay bekliyor</b>`:""}</span></summary><div class="fnIn" data-fid="${E(f.id)}">${N.map((md,i)=>fnNote(f,md,i,N.length)).join("")}<div class="fnFoot"><button type="button" class="linkBtn fnAddN" onclick="fnNew(${q})">+ Not ekle</button></div><small class="fnHint">${fnHint(f)} Kalın, italik, liste ve bağlantı kullanılabilir; başka bir karara bağlantı için <b>[[</b> yazın.</small>${xrefMigBtn(f.id)}</div></details>`}
function fnTog(id,o){FN_OPEN[id]=o}
function fnSet(id,v){if(!requireProject())return;let n=state.fieldNotes&&typeof state.fieldNotes==="object"&&!Array.isArray(state.fieldNotes)?state.fieldNotes:(state.fieldNotes={});if(String(v).trim())n[id]=String(v);else delete n[id];if(!Object.keys(n).length)delete state.fieldNotes;save();fnSync(id);renderRules()}
function fnCollect(id){let box=document.querySelector('.fnIn[data-fid="'+id+'"]');if(!box)return;let L=[...box.querySelectorAll(".fnRich")].map(x=>{let m=fnMd(x),nt=x.closest(".fnNote");return m&&nt&&nt.dataset.pending==="1"?"[[?]] "+m:m}).filter(Boolean);FN_EXTRA[id]=[...box.querySelectorAll(".fnRich")].filter(x=>!fnMd(x)).length;fnSet(id,L.join(FN_SEP))}
function fnNew(id){if(!requireProject())return;FN_EXTRA[id]=(FN_EXTRA[id]||0)+1;FN_OPEN[id]=true;refreshField(id);setTimeout(()=>{let r=document.querySelectorAll('.fnIn[data-fid="'+id+'"] .fnRich');let x=r[r.length-1];if(x)x.focus()},0)}
function fnDelN(id,i){if(!requireProject())return;let box=document.querySelector('.fnIn[data-fid="'+id+'"]');if(!box)return;let R=[...box.querySelectorAll(".fnRich")];let md=R[i]?fnMd(R[i]):"";if(md&&!confirm("Bu not silinsin mi?"))return;if(R[i])R[i].closest(".fnNote").remove();fnCollect(id);FN_EXTRA[id]=0;refreshField(id)}
document.addEventListener("mousedown",e=>{let b=e.target.closest&&e.target.closest(".fnBar button");if(b)e.preventDefault()},true);
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".fnBar button");if(!b)return;let note=b.closest(".fnNote"),ed=note&&note.querySelector(".fnRich"),id=ed&&ed.dataset.fid;if(!ed)return;e.preventDefault();e.stopPropagation();
 if(b.dataset.fd){fnDelN(id,+note.dataset.i);return}if(!requireProject())return;
 if(b.dataset.fp){let on=note.dataset.pending!=="1";note.dataset.pending=on?"1":"0";note.classList.toggle("pend",on);b.setAttribute("aria-pressed",String(on));b.textContent=on?"⏳ Onay bekliyor":"Onay bekliyor olarak işaretle";fnCollect(id);if(typeof window.pdSync==="function")window.pdSync();return}
 ed.focus();let c=b.dataset.fc;if(c==="table"){document.execCommand("insertHTML",false,'<table class="fnTbl"><thead><tr><th>Başlık 1</th><th>Başlık 2</th><th>Başlık 3</th></tr></thead><tbody><tr><td>&nbsp;</td><td>&nbsp;</td><td>&nbsp;</td></tr></tbody></table><div><br></div>');fnCollect(id);return}
 if(c==="link"){let u=(prompt("Bağlantı adresi (https://… ya da mailto:…)","https://")||"").trim();if(!/^(https?:\/\/|mailto:)\S+$/.test(u))return;let s=getSelection();if(s&&s.isCollapsed)document.execCommand("insertText",false,u);else document.execCommand("createLink",false,u)}
 else if(c==="removeFormat"){document.execCommand("removeFormat");document.execCommand("unlink")}else document.execCommand(c);fnCollect(id)},true);
document.addEventListener("input",e=>{let ed=e.target;if(ed.classList&&ed.classList.contains("fnRich"))fnCollect(ed.dataset.fid)});
document.addEventListener("paste",e=>{let ed=e.target.closest&&e.target.closest(".fnRich");if(!ed)return;e.preventDefault();let t=(e.clipboardData||window.clipboardData).getData("text/plain");document.execCommand("insertText",false,t)});
document.addEventListener("keydown",e=>{let ed=e.target;if(!ed.classList||!ed.classList.contains("fnRich")||!(e.metaKey||e.ctrlKey))return;let k=e.key.toLowerCase();if(k==="b"||k==="i"){e.preventDefault();if(!requireProject())return;document.execCommand(k==="b"?"bold":"italic");fnCollect(ed.dataset.fid)}});
function fnSync(id){let f=FI[id],el=document.querySelector('.field[data-field-id="'+id+'"]');if(!f||!el)return;let L=fnList(id),has=L.length>0,b=el.querySelector(".fnBox");if(b){b.classList.toggle("has",has);let s=b.querySelector(".fnSt");if(s)s.textContent=has?(L.length>1?L.length+" not":"eklendi"):"isteğe bağlı"}
 el.querySelectorAll(".fnNote").forEach(nt=>{let ed=nt.querySelector(".fnRich"),pv=nt.querySelector(".fnPrev");if(!ed||!pv)return;let t=fnMd(ed);pv.hidden=!/\[\[(?!\?\]\])/.test(t);pv.innerHTML=xrefPrev(t)});
 let rb=el.querySelector(".rule"),r=rule(f);if(rb&&r)rb.innerHTML="<b>BU SEÇİMDEN OLUŞAN KURAL</b>"+ruleAgText(f,r)}
/* --- G1: kimlikle çapraz referans --- */
const XREF_RE=/\[\[(sec:)?([A-Za-z0-9_]+)\]\]/g;
function xrefNum(){let N=window.NAV_NUM||{};return{sec:N.sec||{},fld:N.fld||{}}}
function xrefOne(sec,id){let N=xrefNum();if(!sec&&FI[id]){let n=N.fld[id];return(n?n+" ":"")+FI[id].label}let s=SI[id];if(s){let n=N.sec[id];return(n?n+" ":"")+s.name}return null}
function xrefText(t){return String(t||"").replace(XREF_RE,(m,sec,id)=>xrefOne(sec,id)||m)}
function xrefPrev(t){let bad=[];let h=E(String(t||"")).replace(/\[\[(sec:)?([A-Za-z0-9_]+)\]\]/g,(m,sec,id)=>{let x=xrefOne(sec,id);if(!x){bad.push(id);return `<span class="xrBad" title="Bu kimlik bulunamadı">${m}</span>`}return `<button type="button" class="xrLink" data-v26="xr" onclick="xrefGo(${E(JSON.stringify((sec||"")+id))})">${E(x)}</button>`});return `<b>Görünüm:</b> ${h}${bad.length?` <span class="xrBadNote">· bulunamayan referans: ${bad.length}</span>`:""}`}
function xrefGo(k){let sec=k.startsWith("sec:"),id=sec?k.slice(4):k;if(!sec&&FI[id])goToField(FI[id].section,id);else if(SI[id])goStep(id)}
/* "[[" arama listesi */
let XR={el:null,ta:null,start:0,items:[],i:0};
function xrefCands(q){let N=xrefNum(),out=[],nq=norm(q);const ok=(h)=>!nq||hit(h,nq);
 S.forEach(s=>{let n=N.sec[s.id];if(!n)return;let h=norm(n+" "+s.name+" "+s.id);if(ok(h)||(q&&n.startsWith(q)))out.push({k:"sec:"+s.id,n,l:s.name,t:"Bölüm"})});
 F.forEach(f=>{let n=N.fld[f.id];if(!n)return;let h=norm(n+" "+f.label+" "+f.id+" "+(f.en||""));if(ok(h)||(q&&n.startsWith(q)))out.push({k:f.id,n,l:f.label,t:"Karar"})});
 const key=n=>n.replace(/\.$/,"").split(".").map(x=>x.padStart(3,"0")).join(".");out.sort((a,b)=>key(a.n)<key(b.n)?-1:1);return out.slice(0,10)}
function xrefClose(){if(XR.el)XR.el.remove();XR.el=null;XR.ta=null}
function xrefDraw(){let L=XR.el;if(!L)return;L.innerHTML=XR.items.length?XR.items.map((x,j)=>`<li role="option" aria-selected="${j===XR.i}" class="${j===XR.i?"on":""}" data-j="${j}"><span class="xrN">${E(x.n)}</span> ${E(x.l)} <small>${x.t}</small></li>`).join(""):`<li class="xrNone">Eşleşen karar ya da bölüm yok</li>`}
function xrefPick(j){let x=XR.items[j],ta=XR.ta;if(!x||!ta)return;if(ta.isContentEditable){let nd=XR.node,ins="[["+x.k+"]]";if(nd&&nd.nodeType===3){let v=nd.nodeValue;nd.nodeValue=v.slice(0,XR.start)+ins+v.slice(XR.end);let r=document.createRange();r.setStart(nd,XR.start+ins.length);r.collapse(true);let sl=getSelection();sl.removeAllRanges();sl.addRange(r)}xrefClose();ta.dispatchEvent(new Event("input",{bubbles:true}));ta.focus();return}let v=ta.value,c=ta.selectionStart,ins="[["+x.k+"]]";ta.value=v.slice(0,XR.start)+ins+v.slice(c);let p=XR.start+ins.length;ta.setSelectionRange(p,p);xrefClose();ta.dispatchEvent(new Event("input",{bubbles:true}));ta.focus()}
document.addEventListener("input",e=>{let ed=e.target;if(!ed.classList||!ed.classList.contains("fnRich"))return;let sl=getSelection();if(!sl||!sl.rangeCount){xrefClose();return}let nd=sl.anchorNode,off=sl.anchorOffset;if(!nd||nd.nodeType!==3){xrefClose();return}let b=nd.nodeValue.slice(0,off),m=b.match(/\[\[([^\[\]\n]{0,40})$/);if(!m){xrefClose();return}XR.ta=ed;XR.node=nd;XR.start=off-m[0].length;XR.end=off;XR.items=xrefCands(m[1].trim());XR.i=0;if(!XR.el){XR.el=document.createElement("ul");XR.el.className="xrList";XR.el.setAttribute("role","listbox");XR.el.setAttribute("aria-label","Bağlanacak karar ya da bölüm");XR.el.addEventListener("mousedown",ev=>{let li=ev.target.closest("li[data-j]");if(li){ev.preventDefault();xrefPick(+li.dataset.j)}});ed.closest(".fnIn").appendChild(XR.el)}xrefDraw()});
document.addEventListener("input",e=>{let ta=e.target;if(!ta.classList||!ta.classList.contains("fnText"))return;let c=ta.selectionStart,b=ta.value.slice(0,c),m=b.match(/\[\[([^\[\]\n]{0,40})$/);if(!m){xrefClose();return}
 XR.ta=ta;XR.start=c-m[0].length;XR.items=xrefCands(m[1].trim());XR.i=0;if(!XR.el){XR.el=document.createElement("ul");XR.el.className="xrList";XR.el.setAttribute("role","listbox");XR.el.setAttribute("aria-label","Bağlanacak karar ya da bölüm");XR.el.addEventListener("mousedown",ev=>{let li=ev.target.closest("li[data-j]");if(li){ev.preventDefault();xrefPick(+li.dataset.j)}});ta.parentElement.appendChild(XR.el)}xrefDraw()});
document.addEventListener("keydown",e=>{if(!XR.el||e.target!==XR.ta)return;if(e.key==="ArrowDown"||e.key==="ArrowUp"){e.preventDefault();let n=XR.items.length;if(n){XR.i=(XR.i+(e.key==="ArrowDown"?1:n-1))%n;xrefDraw()}}else if((e.key==="Enter"||e.key==="Tab")&&XR.items.length){e.preventDefault();xrefPick(XR.i)}else if(e.key==="Escape"){e.preventDefault();xrefClose()}},true);
document.addEventListener("focusout",e=>{if(XR.ta&&e.target===XR.ta)setTimeout(()=>{if(document.activeElement!==XR.ta)xrefClose()},120)});
/* notlardaki elle yazılmış numaralar → [[kimlik]] (kullanıcı onayıyla) */
const XR_NUM=/(^|[^\d.,])([1-8](?:\.\d{1,2}){2,3})(?![.,]?\d)/g;
function xrefInv(){let N=xrefNum(),m={};Object.entries(N.fld).forEach(([id,n])=>m[n]={k:id,l:FI[id]&&FI[id].label});Object.entries(N.sec).forEach(([id,n])=>{let k=n.replace(/\.$/,"");if(!m[k])m[k]={k:"sec:"+id,l:SI[id]&&SI[id].name}});return m}
function xrefConv(t,inv){let done=[],miss=[];let out=String(t).replace(XR_NUM,(all,pre,num,off,str)=>{let x=inv[num];if(!x){miss.push(num);return all}done.push({num,k:x.k,l:x.l});return pre+"[["+x.k+"]]"});
 /* numaradan sonra aynı ad yazılmışsa tekrar etmesin */
 out=out.replace(/\[\[(sec:)?([A-Za-z0-9_]+)\]\](\s*[›:–-]?\s*)(["“']?)([^\n]{1,120})/g,(m,sec,id,sp,q,rest)=>{let l=sec?(SI[id]&&SI[id].name):(FI[id]&&FI[id].label);if(!l)return m;let nl=norm(l),nr=norm(rest);if(nr.startsWith(nl)){let cut=0,acc="";for(;cut<rest.length&&norm(acc).length<nl.length;cut++)acc+=rest[cut];if(norm(acc)===nl){let after=rest.slice(cut).replace(/^["”']/,"");return "[["+(sec||"")+id+"]]"+after}}return m});
 return{out,done,miss}}
function xrefScan(){let n=state.fieldNotes;if(!n||typeof n!=="object")return[];let inv=xrefInv();if(!Object.keys(inv).length)return[];return Object.keys(n).map(id=>{let r=xrefConv(n[id],inv);return r.done.length||r.miss.length?{id,old:n[id],...r}:null}).filter(Boolean)}
function xrefMigBtn(id){let t=fnGet(id);if(!t||!new RegExp(XR_NUM.source).test(t))return "";return `<button type="button" class="linkBtn xrMig" data-v26="xr" onclick="xrefOpen()">Nottaki menü numaralarını referansa çevir →</button>`}
function xrefMd(L){let d=new Date().toISOString().slice(0,10);return `# Not referansı taşıma raporu\n\n- Tarih: ${d}\n- Proje: ${state.project_name||"—"}\n\n`+L.map(r=>`## ${xrefOne("",r.id)||r.id}\n\n`+(r.done.length?r.done.map(x=>`- ${x.num} → [[${x.k}]] (${x.l||""})`).join("\n")+"\n":"")+(r.miss.length?r.miss.map(x=>`- ${x} → eşleşmedi, değiştirilmedi`).join("\n")+"\n":"")).join("\n")}
function xrefOpen(){let L=xrefScan(),dl=document.getElementById("xrDlg");if(dl)dl.remove();dl=document.createElement("dialog");dl.id="xrDlg";dl.className="xrDlg";
 let nd=L.reduce((a,r)=>a+r.done.length,0),nm=L.reduce((a,r)=>a+r.miss.length,0);
 dl.innerHTML=`<h2>Notlardaki menü numaraları</h2><p>Notlarda elle yazılmış ${nd+nm} numara bulundu: <b>${nd}</b> tanesi bugünkü menüdeki bir karar ya da bölümle eşleşiyor ve <code>[[kimlik]]</code> referansına çevrilebilir; <b>${nm}</b> tanesi eşleşmedi ve değiştirilmeyecek. Referansa çevrilen numaralar bundan sonra menü değişse de doğru numarayı gösterir. Numaralar bugünkü menüye göre eşlenir; not yazıldıktan sonra menü kaydıysa eşleşme yanlış olabilir — uygulamadan önce listeyi kontrol edin.</p>${L.length?`<div class="xrRows">${L.map(r=>`<section><h3>${E(xrefOne("",r.id)||r.id)}</h3><ul>${r.done.map(x=>`<li>${E(x.num)} → <b>${E(xrefOne(x.k.startsWith("sec:")?"sec:":"",x.k.replace(/^sec:/,""))||x.k)}</b></li>`).join("")}${r.miss.map(x=>`<li class="xrMiss">${E(x)} → eşleşmedi</li>`).join("")}</ul></section>`).join("")}</div>`:"<p>Çevrilecek numara yok.</p>"}<div class="xrAct"><button type="button" class="btn primary" ${nd?"":"disabled"} onclick="xrefApply()">Eşleşenleri çevir</button><button type="button" class="btn" ${L.length?"":"disabled"} onclick="xrefDl()">Raporu indir (.md)</button><button type="button" class="btn" onclick="this.closest('dialog').close()">Kapat</button></div>`;
 dl.addEventListener("close",()=>dl.remove());document.body.appendChild(dl);dl.showModal();window.__xrL=L}
function xrefDl(){let b=new Blob([xrefMd(window.__xrL||xrefScan())],{type:"text/markdown"}),a=document.createElement("a");a.href=URL.createObjectURL(b);a.download="not-referans-raporu.md";a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)}
function xrefApply(){if(!requireProject())return;let L=xrefScan();L.forEach(r=>{if(r.done.length)state.fieldNotes[r.id]=r.out});state.xrefMig=new Date().toISOString().slice(0,10);save();renderRules();if(typeof refreshField==="function")L.forEach(r=>{try{refreshField(r.id)}catch(e){}});let d=document.getElementById("xrDlg");if(d)d.close()}
window.xrefText=xrefText;window.xrefScan=xrefScan;window.xrefOpen=xrefOpen;window.xrefConv=xrefConv;window.xrefInv=xrefInv;
