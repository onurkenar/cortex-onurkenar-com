/* Tasarım Tipografi Tablosu formu (2026-12-23, kullanıcı isteği: "her bir maddeyi hazır bir formdan ayrı ayrı seçmeliyim, text alan
   yerine seçimli olmalı, önerilen yapılarda otomatik uygulanabilmeli"). Kreatif Tasarım › Kurumsal Kimlik › Tasarım Tipografi Tablosu
   (brand_type_table) satır satır seçimli formla düzenlenir.
   - Değer yine düz metindir (alan tipi textarea, state biçimi aynı): satır başına "Seviye | Ağırlık | Boyut | Satır aralığı", yüzey
     grubu başlığı "Kreatif (1080 px kanvas):" gibi ":" ile biten satır, isteğe bağlı sütun başlığı satırı. Form metni okur (parse),
     her satırı ve hücreyi özgün metniyle tutar; yalnız değiştirilen satır yeniden yazılır. Dokunulmayan kayıt bayt bayt aynı kalır:
     kural ({value}), Claude promptu, JSON / proje dosyası ve Rapor çıktıları değişmez, veri taşıma yoktur.
   - Tanınmayan satırlar (biçime uymayan metin) kaybolmaz: "Tanınmayan satırlar" kutusunda durur, yerleri korunur.
   - Satır: Seviye, Ağırlık, Boyut, Satır aralığı seçimleri (hazır liste + "Özel değer…"), birim (px / pt / rem; satır aralığında
     ayrıca oran), ↑ ↓ ile sıralama, × ile silme, grup başına "+ Satır ekle". Grup başlığında Yüzey seçimi.
   - Önerilen yapılar yalnız EKLER, mevcut satırı silmez ve değiştirmez (aynı seviye grupta varsa atlanır ve bildirilir): yanlışlıkla
     tıklamada kullanıcının elle girdiği kılavuz değerleri kaybolmaz; değiştirmek isteyen satırı siler ya da seçer.
     · Web: Tipografi Ölçeği (oran) + Gövde Metni Boyutu ve Satır Aralığı'ndan hesaplanır, birim Yazı Boyutu Birimi'nden (rem / px;
       pt seçiliyse px). Hedef "Web sitesi" grubu, yoksa yüzeyi belirtilmemiş satırlar, o da yoksa yeni "Web sitesi:" grubu.
       İki karar seçilmemişse düğme devre dışı, nedeni ve kararlara bağlantı görünür.
     · Kreatif (1080 px kanvas) ve Sunum (16:9, pt): hazır yapılar, kararlardan bağımsız (Sunum dipnotu 10 / 14 pt, yer tutucu örneğiyle aynı).
   - ↑ / ↓ sonrası odak taşınan satırın düğmesinde kalır, odak halkası görünür (art arda taşınabilir).
   - Kreatif grubunda 1080 px'te başlık < 56, gövde < 28, dipnot < 24 px ise satırda bilgi notu (engellemez).
   - "Tabloyu metin olarak düzenle / yapıştır" açılır kutusunda kararın özgün metin kutusu durur (yapıştırma, mikrofon); yazılan
     metin forma yansır. Mikrofon form seçimlerinde yok (data-nomic), metin kutularında var.
   - Claude yanıtını içe aktar, JSON içe aktarma ve başka yazımlar state'i değiştirir; form her çizimde state'ten yeniden okunur.
   Kurulum docs/v26/typo_table_ekle.py (--undo); v26-area-dash'ten önce. DATA'ya dokunmaz. Test kancası window.TT. */
(function(){
if(typeof one!=="function")return;
const K="brand_type_table",COLS="Seviye | Ağırlık | Boyut | Satır aralığı";
const LV=["H1","H2","H3","H4","H5","H6","Gövde","Giriş Metni","Küçük Metin","Dipnot","Alıntı","CTA","Menü","Form Etiketi","Etiket"];
const fold=s=>String(s??"").toLocaleLowerCase("tr").replace(/ı/g,"i").replace(/ş/g,"s").replace(/ğ/g,"g").replace(/ü/g,"u").replace(/ö/g,"o").replace(/ç/g,"c").replace(/\s+/g," ").trim();
const LVSYN={"body":"Gövde","paragraf":"Gövde","govde metni":"Gövde","lead":"Giriş Metni","giris":"Giriş Metni","small":"Küçük Metin","kucuk":"Küçük Metin","caption":"Dipnot","footnote":"Dipnot","button":"CTA","buton":"CTA","dugme":"CTA","nav":"Menü","menu":"Menü","label":"Form Etiketi","quote":"Alıntı","alinti":"Alıntı","badge":"Etiket"};
const WT=[[100,"Thin"],[200,"Extralight"],[300,"Light"],[400,"Regular"],[500,"Medium"],[600,"Semibold"],[700,"Bold"],[800,"Extrabold"],[900,"Black"]];
const WSYN={"thin":100,"hairline":100,"ince":100,"extralight":200,"extra light":200,"ultralight":200,"light":300,"hafif":300,"regular":400,"normal":400,"book":400,"roman":400,"medium":500,"orta":500,
 "semibold":600,"semi bold":600,"semi-bold":600,"demibold":600,"demi bold":600,"yari kalin":600,"bold":700,"kalin":700,"extrabold":800,"extra bold":800,"ultrabold":800,"heavy":800,"black":900};
const UF={px:1,pt:4/3,rem:16};
const PRE={px:[10,11,12,13,14,15,16,17,18,19,20,21,22,24,25,26,27,28,30,31,32,34,36,39,40,42,44,47,48,49,52,56,59,60,62,64,72,80,96],
 pt:[8,9,10,11,12,13,14,16,18,20,22,24,26,28,30,32,34,36,40,44,48,54,60,72],rem:[0.75,0.8,0.875,1,1.0625,1.125,1.25,1.5,1.75,2,2.25,2.5,3,3.5,4],
 "":[1,1.1,1.15,1.2,1.25,1.3,1.4,1.5,1.6,1.7,1.8,2]};
const SF={web:{name:"Web sitesi",head:"Web sitesi:"},kreatif:{name:"Kreatif (1080 px kanvas)",head:"Kreatif (1080 px kanvas):"},
 sunum:{name:"Sunum (16:9, pt)",head:"Sunum (16:9, pt):"},baski:{name:"Baskı ve PDF (pt)",head:"Baskı ve PDF (pt):"}};
const HEADS=["H1","H2","H3","H4","H5","H6"],SMALL=["Dipnot","Küçük Metin"];
const PRESET={
 kreatif:[["H1",700,64,72],["H2",600,56,64],["H3",600,56,64],["H4",500,56,64],["H5",500,56,64],["H6",500,56,64],["Gövde",400,32,42],["Dipnot",400,24,30],["CTA",600,32,40]],
 sunum:[["H1",700,40,48],["H2",600,28,34],["H3",600,24,30],["H4",600,22,28],["H5",500,20,26],["H6",500,20,26],["Gövde",400,20,28],["Dipnot",400,10,14]]};
const esc=s=>typeof E==="function"?E(s):String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const num=x=>String(+(+x).toFixed(3));
let M=[],SEQ=0,MSG="";

function surf(t){let f=fold(t);return /kreatif|sosyal|carousel|1080/.test(f)?"kreatif":/sunum|slayt|16:9|deck/.test(f)?"sunum":/baski|pdf|brosur|katalog|print/.test(f)?"baski":/web|site|arayuz|ekran/.test(f)?"web":"custom"}
function lvKey(s){let f=fold(s);let a=LV.find(x=>fold(x)===f);return a||LVSYN[f]||null}
function pW(s){let m=/(?:^|\D)([1-9]00)(?:\D|$)/.exec(s);if(m)return +m[1];let f=fold(String(s).replace(/\(.*?\)/g,""));return WSYN[f]||null}
function pN(s){let m=/^\s*(\d+(?:[.,]\d+)?)\s*(px|pt|rem)?\s*$/i.exec(String(s??""));return m?{n:parseFloat(m[1].replace(",",".")),u:(m[2]||"").toLowerCase()}:null}
function cls(line){let t=line.trim();if(!t)return {k:"blank",raw:line};
 if(t.includes("|")){let c=t.split("|").map(x=>x.trim());
  if(c.length===4&&(fold(c[0])==="seviye"||fold(c[1])==="agirlik"))return {k:"cols",raw:line};
  if(c.length===4&&c[0])return {k:"row",raw:line,c,id:++SEQ};
  return {k:"raw",raw:line}}
 if(/:\s*$/.test(t)&&t.length<=80){let name=t.replace(/\s*:\s*$/,"");return {k:"grp",raw:line,name,s:surf(name),id:++SEQ}}
 return {k:"raw",raw:line}}
function parse(v){v=String(v??"");return v===""?[]:v.split("\n").map(cls)}
function build(it){return it.raw!=null?it.raw:it.k==="row"?it.c.join(" | "):it.k==="grp"?(SF[it.s]?SF[it.s].head:it.name+":"):""}
function ser(L){if(!L.some(it=>it.k==="row"||it.k==="raw"))return "";return L.map(build).join("\n")}
function groups(){let G=[],cur={hi:-1,s:"",rows:[]};G.push(cur);
 M.forEach((it,i)=>{if(it.k==="grp"){cur={hi:i,s:it.s,name:it.name,rows:[]};G.push(cur)}else if(it.k==="row")cur.rows.push(i)});
 return G.filter(g=>g.hi>=0||g.rows.length)}
function wStyle(){for(let it of M)if(it.k==="row"){let w=it.c[1];if(/\(\s*[1-9]00\s*\)/.test(w))return "np";if(/^[1-9]00$/.test(w.trim()))return "n";if(pW(w))return "a"}return "np"}
function fW(n,st){let a=(WT.find(x=>x[0]===n)||[n,String(n)])[1];return st==="n"?String(n):st==="a"?a:`${a} (${n})`}
function fN(n,u){return num(n)+(u?" "+u:"")}
function webUnit(){let u=state.type_unit;return u==="rem"?"rem":"px"}
function gUnit(g){if(g.s==="web")return webUnit();if(g.s==="kreatif")return "px";if(g.s==="sunum"||g.s==="baski")return "pt";
 for(let i of g.rows.slice().reverse()){let p=pN(M[i].c[2]);if(p&&p.u)return p.u}return "px"}
function lhRatio(){let f=typeof FI!=="undefined"&&FI.brand_body_text,v=state.brand_body_text,o=f&&(f.options||[]).find(x=>x.value===v),m=o&&/\/\s*(\d+(?:\.\d+)?)/.exec(o.label);return m?+m[1]:1.5}
function webPreset(){let r=parseFloat(state.brand_type_scale),B=parseFloat(state.brand_body_text);if(!(r>1)||!(B>0))return null;
 let lb=lhRatio(),R=(n,w,lh,lv)=>[lv,w,Math.round(B*Math.pow(r,n)),lh];
 let L=[R(5,700,1.2,"H1"),R(4,700,1.2,"H2"),R(3,600,1.3,"H3"),R(2,600,1.4,"H4"),R(1,600,1.5,"H5"),R(0,600,1.5,"H6"),["Gövde",400,B,lb],R(-1,400,1.5,"Küçük Metin"),
  ["Dipnot",400,Math.max(12,Math.round(B/r/r)),1.5],R(-0.25,600,1.5,"CTA"),R(-0.5,600,1.5,"Menü"),R(-0.25,500,1.5,"Form Etiketi")];
 let u=webUnit();return L.map(([lv,w,s,k])=>{let lh=Math.round(s*k*10)/10;return u==="rem"?[lv,w,num(s/16),num(lh/16),u]:[lv,w,s,lh,u]})}
function presetRows(s){if(s==="web")return webPreset();return (PRESET[s]||[]).map(x=>x.concat(s==="sunum"?"pt":"px"))}
function minOf(lv){let k=lvKey(lv);return HEADS.includes(k)?56:SMALL.includes(k)?24:k?28:null}
function warn(g,it){if(g.s!=="kreatif")return "";let p=pN(it.c[2]),m=minOf(it.c[0]);if(!p||p.u!=="px"||!m||p.n>=m)return "";
 return `Kreatif Tipografi'nin en küçük sınırının (1080 px kanvasta ${m} px) altında; telefonda okunması zorlaşır.`}

/* ---- çizim ---- */
function optN(cur,u){let L=(PRE[u]||[]).slice();if(cur&&!L.includes(cur.n))L.push(cur.n);L.sort((a,b)=>a-b);
 return L.map(n=>`<option value="${n}"${cur&&cur.n===n?" selected":""}>${esc(num(n))}</option>`).join("")}
function cellN(it,i,what,lab){let raw=it.c[i],p=pN(raw),u=p?p.u:"",tk=it.id+":"+what,lh=what==="lh";
 let us=(lh?["px","pt","rem",""]:["px","pt","rem"]).concat(!lh&&p&&!p.u?[""]:[]);
 let uo=us.map(x=>`<option value="${x}"${p&&p.u===x?" selected":""}>${x||(lh?"oran":"birimsiz")}</option>`).join("")+(p?"":`<option value="?" selected>—</option>`);
 let so=(p?"":`<option value="__raw" selected>${esc(raw||"(boş)")}</option>`)+optN(p,p?u:"px")+`<option value="__own">Özel değer…</option>`;
 return `<span class="ttPair tt-${what}"><select class="ttS" data-tk="${tk}" data-v="tt:${tk}" data-r="${it.id}" data-c="${what}" aria-label="${esc(lab)}" onchange="TT.ch(this)">${so}</select>`+
  `<select class="ttS ttU" data-tk="${tk}u" data-v="tt:${tk}u" data-r="${it.id}" data-c="${what}u" aria-label="${esc(lab)} birimi" onchange="TT.ch(this)">${uo}</select></span>`}
function rowHtml(g,it,k,n){let lv=lvKey(it.c[0]),w=pW(it.c[1]),name=it.c[0]||"Satır",lab=`${name} satırı`;
 let lo=(lv?"":`<option value="__raw" selected>${esc(it.c[0])}</option>`)+LV.map(x=>`<option value="${esc(x)}"${x===lv?" selected":""}>${esc(x)}</option>`).join("")+`<option value="__own">Özel seviye…</option>`;
 let wo=(w?"":`<option value="__raw" selected>${esc(it.c[1]||"(boş)")}</option>`)+WT.map(([v,a])=>`<option value="${v}"${v===w?" selected":""}>${a} (${v})</option>`).join("");
 let ws=warn(g,it);
 return `<div class="ttRow" role="group" aria-label="${esc(lab)}" data-r="${it.id}">`+
  `<select class="ttS ttLv" data-tk="${it.id}:lv" data-v="tt:${it.id}:lv" data-r="${it.id}" data-c="lv" aria-label="${esc(lab)} — seviye" onchange="TT.ch(this)">${lo}</select>`+
  `<select class="ttS ttW" data-tk="${it.id}:w" data-v="tt:${it.id}:w" data-r="${it.id}" data-c="w" aria-label="${esc(lab)} — ağırlık" onchange="TT.ch(this)">${wo}</select>`+
  cellN(it,2,"sz",lab+" — boyut")+cellN(it,3,"lh",lab+" — satır aralığı")+
  `<span class="ttAct"><button type="button" class="ttIco" data-tk="${it.id}:up" aria-label="${esc(name)} satırını yukarı taşı" title="Yukarı taşı" onclick="TT.mv(${it.id},-1)"${k?"":" disabled"}>↑</button>`+
  `<button type="button" class="ttIco" data-tk="${it.id}:dn" aria-label="${esc(name)} satırını aşağı taşı" title="Aşağı taşı" onclick="TT.mv(${it.id},1)"${k<n-1?"":" disabled"}>↓</button>`+
  `<button type="button" class="ttIco ttDel" data-tk="${it.id}:del" aria-label="${esc(name)} satırını sil" title="Satırı sil" onclick="TT.del(${it.id})">×</button></span>`+
  (ws?`<small class="ttWarn">${esc(ws)}</small>`:"")+`</div>`}
function noteHtml(g){if(g.s!=="web"||!state.type_unit)return "";let u=webUnit(),bad=g.rows.filter(i=>{let p=pN(M[i].c[2]);return p&&p.u&&p.u!==u}).length;
 return bad?`<small class="ttNote">Yazı Boyutu Birimi kararı: ${esc(state.type_unit)}. Bu gruptaki ${bad} satır başka birimde.</small>`:""}
function grpHtml(g){let it=g.hi>=0?M[g.hi]:null,gk=it?it.id:0,cur=it?(it.s==="custom"?"__c":it.s):"";
 let so=(it?"":`<option value=""${cur===""?" selected":""}>Yüzey belirtilmemiş</option>`)+Object.keys(SF).map(s=>`<option value="${s}"${cur===s?" selected":""}>${esc(SF[s].name)}</option>`).join("")+
  (it&&it.s==="custom"?`<option value="__c" selected>${esc(it.name)}</option>`:"")+(it?`<option value="">Başlığı kaldır</option>`:"");
 let note=noteHtml(g);
 return `<fieldset class="ttGrp" data-g="${gk}"><legend class="ttLeg"><label>Yüzey <select class="ttS ttSurf" data-tk="g${gk}:s" data-v="tt:g${gk}:s" data-g="${gk}" aria-label="Yüzey grubu" onchange="TT.sf(this)">${so}</select></label></legend>`+
  (g.rows.length?`<div class="ttCols" aria-hidden="true"><span>Seviye</span><span>Ağırlık</span><span>Boyut</span><span>Satır aralığı</span><span></span></div>`:"")+
  g.rows.map((i,k)=>rowHtml(g,M[i],k,g.rows.length)).join("")+note+
  `<div class="ttGrpAct"><button type="button" class="ttAdd" data-tk="g${gk}:add" onclick="TT.add(${gk})">+ Satır ekle</button>`+
  (it&&!g.rows.length?`<button type="button" class="ttAdd ttRm" data-tk="g${gk}:rm" onclick="TT.rmg(${gk})">Boş grubu kaldır</button>`:"")+`</div></fieldset>`}
function presetHtml(){let w=webPreset(),why="";
 if(!w){let miss=[];if(!(parseFloat(state.brand_type_scale)>1))miss.push(["brand_type_scale","Tipografi Ölçeği"]);if(!(parseFloat(state.brand_body_text)>0))miss.push(["brand_body_text","Gövde Metni Boyutu ve Satır Aralığı"]);
  why=`<small class="ttWhy" id="ttWhy">Web ölçeği için önce ${miss.map(m=>`<button type="button" class="ttLnk" onclick="goToField('brand','${m[0]}')">${esc(m[1])}</button>`).join(" ve ")} kararını verin.</small>`}
 let wl=w?`Web ölçeğini ekle (${esc(state.brand_type_scale)} oran · ${esc(state.brand_body_text)} px gövde · ${webUnit()})`:"Web ölçeğini ekle";
 return `<div class="ttPre"><span class="ttPreT">Önerilen yapılar <small>(yalnız eksik seviyeleri ekler, mevcut satırları değiştirmez)</small></span>`+
  `<div class="ttPreB"><button type="button" class="btn ttPb" data-tk="p:web" onclick="TT.pre('web')"${w?"":` disabled aria-describedby="ttWhy"`}>${wl}</button>`+
  `<button type="button" class="btn ttPb" data-tk="p:kreatif" onclick="TT.pre('kreatif')">Kreatif (1080 px) yapısını ekle</button>`+
  `<button type="button" class="btn ttPb" data-tk="p:sunum" onclick="TT.pre('sunum')">Sunum (16:9, pt) yapısını ekle</button></div>${why}</div>`}
function formHtml(){let G=groups(),raw=M.filter(it=>it.k==="raw").map(it=>it.raw);
 let used=new Set(G.map(g=>g.s)),av=Object.keys(SF).filter(s=>!used.has(s));
 return presetHtml()+(G.length?G.map(grpHtml).join(""):`<p class="ttEmpty">Henüz satır yok. Önerilen yapılardan birini ekleyin ya da yeni bir yüzey grubu açın.</p>`)+
  (av.length?`<div class="ttNew"><label>Yeni yüzey grubu <select class="ttS" id="ttNewS" data-tk="new:s" data-v="tt:new:s" aria-label="Yeni yüzey grubu">${av.map(s=>`<option value="${s}">${esc(SF[s].name)}</option>`).join("")}</select></label><button type="button" class="ttAdd" data-tk="new:add" onclick="TT.addg()">+ Grup ekle</button></div>`:"")+
  (raw.length?`<div class="ttRawW"><label class="ttRawL" for="ttRaw">Tanınmayan satırlar <small>(biçime uymayan metin; olduğu gibi korunur, kurala girer)</small></label><textarea class="control ttRaw" id="ttRaw" data-tk="raw" rows="${Math.min(8,raw.length+1)}" oninput="TT.raw(this,0)" onchange="TT.raw(this,1)">${esc(raw.join("\n"))}</textarea></div>`:"")+
  `<p class="ttMsg" role="status" aria-live="polite">${esc(MSG)}</p>`}
function boxHtml(ta){M=parse(state[K]);MSG="";
 ta=ta.replace('<textarea class="control"','<textarea class="control ttText" rows="8" aria-label="Tasarım Tipografi Tablosu — metin"');
 return `<div class="ttBox" data-k="${K}"><p class="ttHint">Her satırda seviye, ağırlık, boyut ve satır aralığını seçin; aynı tabloda birden çok yüzey (web, kreatif, sunum) ayrı gruplarda durur. Kayıt yine “Seviye | Ağırlık | Boyut | Satır aralığı” satırlarıdır.</p>`+
  `<div class="ttForm">${formHtml()}</div><details class="ttTxt"><summary>Tabloyu metin olarak düzenle / yapıştır</summary>${ta}<small class="ttHint">Kılavuzdan kopyaladığınız tabloyu buraya yapıştırabilirsiniz; satırlar forma aktarılır.</small></details></div>`}

/* ---- yazma ---- */
function box(){return document.querySelector('.ttBox[data-k="'+K+'"]')}
function sync(){let v=String(state[K]??"");if(ser(M)!==v)M=parse(v)}
function draw(){let b=box();if(!b)return;let f=b.querySelector(".ttForm"),a=document.activeElement,tk=a&&b.contains(a)&&a.dataset?a.dataset.tk:null;
 f.innerHTML=formHtml();if(tk){let x=f.querySelector('[data-tk="'+CSS.escape(tk)+'"]');if(x&&!x.disabled)x.focus({preventScroll:true})}}
function ruleUp(){let f=FI[K],el=f&&document.querySelector('.field[data-field-id="'+K+'"]');if(!el)return;let rb=el.querySelector(".rule"),r=rule(f);
 if(rb&&r)rb.innerHTML="<b>BU SEÇİMDEN OLUŞAN KURAL</b>"+(typeof ruleAgText==="function"?ruleAgText(f,r):esc(r));else if(typeof refreshRule==="function")refreshRule(f)}
function commit(redraw){let v=ser(M);if(v)state[K]=v;else delete state[K];if(FI[K]&&typeof faAuto==="function")faAuto(K);save();renderRules();renderProgress();ruleUp();
 let b=box(),t=b&&b.querySelector(".ttText");if(t&&document.activeElement!==t)t.value=v;if(redraw!==false)draw()}
function guard(){if(typeof requireProject==="function"&&!requireProject()){sync();draw();return false}sync();return true}
const ix=id=>M.findIndex(it=>it.id===id);
function setCell(it,i,v){it.c[i]=v;it.raw=null}
/* hücre seçimi: form yeniden çizilmez (odaktaki liste yerinde kalır — WebKit yeniden odaklarken sayfayı bir an kaydırıyordu);
   seçim kutuları sabit data-v="tt:<data-tk>" taşır (2026-12-23 düzeltmesi): v26-tik-sabit tıklanan öğeyi data-v ya da aria-label ile
   bulur; seviye değişince aria-label güncellendiği ve başka grupta aynı adlı satır olabildiği için yanlış satırı tutup sayfayı kaydırıyordu;
   yalnız satırın etiketleri, birim değişince sayı listesi, satır uyarısı ve grup notu güncellenir */
function patch(it,el,c){let row=el.closest(".ttRow");if(!row)return draw();let g=groups().find(x=>x.rows.includes(ix(it.id)));if(!g)return draw();
 if(c==="lv"){let name=it.c[0]||"Satır",lab=name+" satırı";row.setAttribute("aria-label",lab);
  row.querySelectorAll("select[data-c]").forEach(x=>{let L={lv:" — seviye",w:" — ağırlık",sz:" — boyut",szu:" — boyut birimi",lh:" — satır aralığı",lhu:" — satır aralığı birimi"};x.setAttribute("aria-label",lab+L[x.dataset.c])});
  row.querySelectorAll(".ttIco").forEach(x=>x.setAttribute("aria-label",name+" satırını "+(x.classList.contains("ttDel")?"sil":x.dataset.tk.endsWith(":up")?"yukarı taşı":"aşağı taşı")))}
 if(c==="szu"||c==="lhu"){let w=c.slice(0,2),ns=row.querySelector('select[data-c="'+w+'"]'),p=pN(it.c[w==="sz"?2:3]);
  if(ns&&p)ns.innerHTML=optN(p,p.u)+`<option value="__own">Özel değer…</option>`;let us=el.querySelector('option[value="?"]');if(us&&p)us.remove()}
 if(el.querySelector('option[value="__raw"]')&&el.value!=="__raw")el.querySelector('option[value="__raw"]').remove();
 let ws=warn(g,it),wl=row.querySelector(".ttWarn");if(ws){if(!wl){wl=document.createElement("small");wl.className="ttWarn";row.appendChild(wl)}wl.textContent=ws}else if(wl)wl.remove();
 let fs=row.closest(".ttGrp"),old=fs&&fs.querySelector(":scope>.ttNote"),nh=noteHtml(g);if(fs){if(old)old.remove();if(nh){let t=document.createElement("template");t.innerHTML=nh;fs.querySelector(".ttGrpAct").before(t.content.firstElementChild)}}
 let m=box()&&box().querySelector(".ttMsg");if(m)m.textContent=""}
function ch(el){if(!guard())return;let id=+el.dataset.r,c=el.dataset.c,i=ix(id);if(i<0){draw();return}let it=M[i],v=el.value;
 if(v==="__raw"){draw();return}
 if(v==="__own"){let q=c==="lv"?"Seviye adı":"Değer (sayı)",cur=c==="lv"?it.c[0]:(pN(it.c[c==="sz"?2:3])||{}).n;
  let b=el.closest(".ttRow,.ttPair");let inp=document.createElement("input");inp.type="text";inp.className="ttIn";inp.setAttribute("data-nomic","");inp.dataset.tk=id+":"+c+"own";
  inp.setAttribute("aria-label",el.getAttribute("aria-label")+" — "+q.toLocaleLowerCase("tr"));inp.placeholder=q;if(c!=="lv")inp.inputMode="decimal";inp.value=cur==null?"":String(cur);
  inp.onkeydown=e=>{if(e.key==="Enter"){e.preventDefault();inp.blur()}else if(e.key==="Escape"){inp.dataset.x="1";draw()}};
  inp.onblur=()=>{if(inp.dataset.x||!inp.isConnected)return;own(id,c,inp.value)};el.replaceWith(inp);inp.focus();inp.select();return}
 if(c==="lv")setCell(it,0,v);
 else if(c==="w")setCell(it,1,fW(+v,wStyle()));
 else if(c==="sz"||c==="lh"){let k=c==="sz"?2:3,p=pN(it.c[k]),u=p?p.u:"";
  if(!p&&c==="sz"){let g=groups().find(g=>g.rows.includes(i));u=g?gUnit(g):"px"}setCell(it,k,fN(+v,u))}
 else if(c==="szu"||c==="lhu"){let k=c==="szu"?2:3,p=pN(it.c[k]);if(v==="?"){draw();return}
  if(!p){setCell(it,k,fN((PRE[v]||PRE.px)[0],v))}else{let n=p.n;if(UF[p.u]&&UF[v])n=Math.round(p.n*UF[p.u]/UF[v]*(v==="rem"?1000:10))/(v==="rem"?1000:10);setCell(it,k,fN(n,v))}}
 MSG="";commit(false);patch(it,el,c)}
function own(id,c,val){if(!guard())return;let i=ix(id);if(i<0){draw();return}let it=M[i];val=String(val).replace(/\|/g,"/").trim();
 if(c==="lv"){if(val)setCell(it,0,val)}else{let p=pN(val),k=c==="sz"?2:3,o=pN(it.c[k]);
  if(p)setCell(it,k,fN(p.n,p.u||(o?o.u:(c==="sz"?"px":""))));else if(val){MSG="Geçerli bir sayı yazın (ör. 27.2).";draw();return}}
 MSG="";commit()}
function mv(id,d){if(!guard())return;let i=ix(id),g=groups().find(g=>g.rows.includes(i));if(!g)return;let k=g.rows.indexOf(i),j=g.rows[k+d];if(j==null)return;
 [M[i],M[j]]=[M[j],M[i]];MSG="";commit();let b=box(),x=b&&b.querySelector('[data-tk="'+id+(d<0?":up":":dn")+'"]');if(x&&x.disabled){x=b.querySelector('[data-tk="'+id+(d<0?":dn":":up")+'"]')}if(x){if(document.activeElement!==x)x.focus({preventScroll:true});x.classList.add("ttFoc");x.addEventListener("blur",()=>x.classList.remove("ttFoc"),{once:true})}}
function del(id){if(!guard())return;let i=ix(id);if(i<0)return;let g=groups().find(g=>g.rows.includes(i));if(!g)return;let k=g.rows.indexOf(i),gid=g.hi>=0?M[g.hi].id:0,name=M[i].c[0];
 M.splice(i,1);MSG=`${name} satırı silindi.`;commit();
 let b=box();if(!b)return;let fs=b.querySelector('.ttGrp[data-g="'+gid+'"]'),r=fs?[...fs.querySelectorAll(".ttDel")]:[],x=r[Math.min(k,r.length-1)]||(fs&&fs.querySelector(".ttAdd"))||b.querySelector(".ttPb:not([disabled])");if(x)x.focus({preventScroll:true})}
function newRow(g,lv){let u=gUnit(g),P=presetRows(g.s==="custom"||!g.s?(u==="pt"?"sunum":"web"):g.s)||[],have=new Set(g.rows.map(i=>lvKey(M[i].c[0])||fold(M[i].c[0])));
 lv=lv||(P.map(x=>x[0]).find(x=>!have.has(x))||LV.find(x=>!have.has(x))||"Gövde");let p=P.find(x=>x[0]===lv)||P.find(x=>x[0]==="Gövde");
 let sz=p?+p[2]:(u==="pt"?20:u==="rem"?1:16),lh=p?+p[3]:Math.round(sz*1.5*10)/10;if(p&&p[4]!==u&&UF[p[4]]&&UF[u]){sz=Math.round(sz*UF[p[4]]/UF[u]*(u==="rem"?1000:1))/(u==="rem"?1000:1);lh=Math.round(lh*UF[p[4]]/UF[u]*(u==="rem"?1000:10))/(u==="rem"?1000:10)}
 return {k:"row",raw:null,id:++SEQ,c:[lv,fW(p?p[1]:400,wStyle()),fN(sz,u),fN(lh,u)]}}
function gOf(gk){return groups().find(g=>gk?(g.hi>=0&&M[g.hi].id===gk):g.hi<0)}
function add(gk){if(!guard())return;let g=gOf(gk);if(!g){draw();return}let r=newRow(g),pos=g.rows.length?g.rows[g.rows.length-1]+1:(g.hi>=0?g.hi+1:M.length);
 if(!M.length||!M.some(it=>it.k==="cols"||it.k==="row"))M.splice(0,0,{k:"cols",raw:COLS}),pos++;M.splice(pos,0,r);MSG=`${r.c[0]} satırı eklendi.`;commit();focusRow(r.id)}
function focusRow(id){let b=box(),x=b&&b.querySelector('[data-tk="'+id+':lv"]');if(x)x.focus({preventScroll:true})}
function addg(){if(!guard())return;let s=(document.getElementById("ttNewS")||{}).value;if(!SF[s])return;let h={k:"grp",raw:null,name:SF[s].name,s,id:++SEQ};
 if(!M.some(it=>it.k==="cols"||it.k==="row"))M.push({k:"cols",raw:COLS});M.push(h);let g=groups().find(x=>x.hi>=0&&M[x.hi]===h),r=newRow(g);M.push(r);MSG=`${SF[s].name} grubu eklendi.`;commit();focusRow(r.id)}
function rmg(gk){if(!guard())return;let g=gOf(gk);if(!g||g.hi<0||g.rows.length)return;M.splice(g.hi,1);MSG="Boş grup kaldırıldı.";commit();let b=box(),x=b&&(b.querySelector("#ttNewS")||b.querySelector(".ttAdd"));if(x)x.focus({preventScroll:true})}
function sf(el){if(!guard())return;let gk=+el.dataset.g,g=gOf(gk),v=el.value;if(!g||v==="__c"){draw();return}
 if(g.hi<0){if(v&&SF[v])M.splice(g.rows[0],0,{k:"grp",raw:null,name:SF[v].name,s:v,id:++SEQ})}
 else if(!v)M.splice(g.hi,1);else{let it=M[g.hi];it.s=v;it.name=SF[v].name;it.raw=null}
 MSG="";commit()}
function pre(s){if(!guard())return;let P=presetRows(s);if(!P){draw();return}
 let G=groups(),g=G.find(x=>x.hi>=0&&x.s===s)||(s==="web"?G.find(x=>x.hi<0&&x.rows.length):null),newG=false;
 if(!g){if(!M.some(it=>it.k==="cols"||it.k==="row"))M.push({k:"cols",raw:COLS});let h={k:"grp",raw:null,name:SF[s].name,s,id:++SEQ};M.push(h);g=groups().find(x=>x.hi>=0&&M[x.hi]===h);newG=true}
 let have=new Set(g.rows.map(i=>lvKey(M[i].c[0])||fold(M[i].c[0]))),st=wStyle(),add=P.filter(x=>!have.has(x[0])).map(([lv,w,sz,lh,u])=>({k:"row",raw:null,id:++SEQ,c:[lv,fW(w,st),fN(+sz,u),fN(+lh,u)]}));
 let pos=g.rows.length?g.rows[g.rows.length-1]+1:(g.hi>=0?g.hi+1:M.length);M.splice(pos,0,...add);
 let skip=P.length-add.length,gn=g.hi>=0?M[g.hi].name:"yüzeyi belirtilmemiş satırlar";
 MSG=add.length?`${gn}: ${add.length} satır eklendi${skip?`; ${skip} seviye zaten vardı, değiştirilmedi`:""}.`:`${gn}: bütün seviyeler zaten var (${skip}); hiçbir satır değiştirilmedi.`;
 if(!add.length&&!newG){draw();return}commit()}
function raw(el,fin){if(!guard())return;let L=el.value===""?[]:el.value.split("\n"),P=[];M.forEach((it,i)=>{if(it.k==="raw")P.push(i)});
 /* satır yerleri korunur: n. yeni satır n. eski tanınmayan satırın yerine; fazlası sonuncunun arkasına, eksikte sondakiler kalkar */
 let k=Math.min(L.length,P.length);for(let n=0;n<k;n++)M[P[n]]={k:"raw",raw:L[n]};
 if(L.length>P.length){let at=P.length?P[P.length-1]+1:M.length;M.splice(at,0,...L.slice(k).map(x=>({k:"raw",raw:x})))}
 else for(let n=P.length-1;n>=k;n--)M.splice(P[n],1);
 commit(false);if(fin){M=parse(state[K]);draw()}}
/* metin kutusu (açılır kutu): özgün oninput state'e yazar; form gecikmeli yeniden okunur */
let tT=0;document.addEventListener("input",e=>{let t=e.target;if(!t||!t.classList||!t.classList.contains("ttText"))return;clearTimeout(tT);tT=setTimeout(()=>{M=parse(state[K]);draw()},250)},false);
const _one=one;one=function(f){let h=_one.apply(this,arguments);if(!f||f.id!==K||f.type!=="textarea"||typeof h!=="string")return h;
 let pre='<textarea class="control" placeholder="'+esc(f.placeholder||"")+'"',i=h.indexOf(pre),j=i<0?-1:h.indexOf("</textarea>",i);if(i<0||j<0)return h;
 return h.slice(0,i)+boxHtml(h.slice(i,j+11))+h.slice(j+11)};
window.TT={ch,mv,del,add,addg,rmg,sf,pre,raw,parse:v=>parse(v).map(x=>Object.assign({},x)),ser:v=>ser(parse(v)),webPreset,get M(){return M},draw};
})();
