/* Karar başlığı araçları ve Claude uygulama promptu (2026-12-14, kullanıcı isteği: "sonra kontrol et'i sağa yasla, başlığı kopyalayacak
   ikon ekle — başlığı “1.2.9 Harita Bağlantısı” şeklinde kopyalamalı; ek olarak her madde için 2–3 cümleden oluşan Claude uygulama
   promptu hazırla (kolay kopyalanabilir), ör. “2.4.4.3 Lead Kaynakları maddesindeki seçenekleri projenin xyz maddesindeki kararlara
   bağlı olarak hazırla”").
   1) Başlık: etiketin hemen arkasına "Başlığı kopyala" düğmesi (.ftCopy) — panoya "<menü numarası> <etiket>" yazar; "Sonra kontrol et"
      (.rvChk) ve "Bu nedir?" başlığın sağına yaslanır (CSS).
   2) Her kararda katlanır "Claude uygulama promptu" kutusu (.ftPr) — 2026-12-14 ikinci sürüm (kullanıcı isteği: "prompt maddeler
      arasındaki en uygun seçenekleri seçme / açıklama yazma / kural belirleme üzerine olmalı, nedenini belirterek ilgili alanları
      gerekçeli kararla doldurmalı"): Claude'dan bu maddenin seçeneklerinden en uygununu seçmesini (tipe göre: tek / çoklu seçim,
      Evet / Hayır, sayı, tablo, metin, içerik), her seçimi bağlı kararlara dayanarak gerekçelendirmesini, verilmemiş bağlı kararlar
      için de gerekçeli öneri yapmasını ve yanıtı "Seçim · Gerekçe · Ek açıklama · Oluşacak kural" başlıklarıyla vermesini ister.
      Kısa sürüm (aynı gün, kullanıcı isteği: "promptları kısa yaz"): tek talimat paragrafı + satır satır bağlam — Proje (ad · tür ·
      iş modeli · sektör · coğrafya), Bağlı kararlar (ilk 6, "numara ad = değer"), Ortak bilgi (ilk 3), Seçenekler (yalnız adlar, * önerilen),
      satır / sütun / kutular, Cortex önerisi, Şu an, Mevcut ek açıklama (kararın notu, referanslar çözülmüş). Kutu sorumlu ajanın hemen
      altında, kural kutusundan önce durur (uzun kuralda ekranın altında kalmasın). Tek karar görünümünde açık, diğerlerinde kapalı başlar;
      "Kopyala" kutu kapalıyken de çalışır.
   Yalnız görünüm: kural, Claude promptu, kayıt ve dışa aktarma değişmez. Düğmeler data-v26="view" (kilitliyken de çalışır, seçim yapmaz).
   Kaynak docs/v26/v26-fieldtools.{js,css} → docs/v26/karar_araclari_ekle.py. Test kancaları: window.ftTitle(id), window.ftPrompt(id). */
(function(){
if(window.FTL_CORE)return;window.FTL_CORE=1;
const num=id=>{try{return typeof window.fieldNum==="function"?window.fieldNum(id)||"":""}catch(e){return ""}};
const T=id=>{let f=FI[id];if(!f)return "";let n=num(id);return (n?n+" ":"")+String(f.label||id).trim()};
const vis=f=>{try{return shown(f)}catch(e){return true}};
const has=f=>{try{return isset(f)}catch(e){return false}};
const strip=h=>{let d=new DOMParser().parseFromString("<div>"+String(h||"")+"</div>","text/html").body;d.querySelectorAll("li").forEach(li=>li.append("; "));return d.textContent.replace(/;\s*$/,"").replace(/\s+/g," ").trim()};
const cut=(t,n)=>t.length>n?t.slice(0,n-1).replace(/[\s,;]+\S*$/,"")+" …":t;
const list=a=>a.length<2?a.join(""):a.slice(0,-1).join(", ")+" ve "+a[a.length-1];
const sec=f=>(typeof SI!=="undefined"&&f)?SI[f.section]:null;
const area=f=>{try{let s=sec(f);return s?AREA(s):""}catch(e){return ""}};
function deps(f){let ids=[],add=id=>{if(id&&id!==f.id&&FI[id]&&!ids.includes(id))ids.push(id)};
 (f.showIf||[]).forEach(c=>add(c.field));
 (Array.isArray(f.showIfAny)?f.showIfAny:[]).forEach(g=>(Array.isArray(g)?g:[g]).forEach(c=>add(c&&c.field)));
 [].concat(f.recommend||[]).forEach(m=>add(m&&m.field));
 if(f.derive)add(f.derive.from);add(f.dependsOn);add(f.rowsFrom);add(f.optionsFrom);
 return ids.filter(id=>!(typeof navF==="function")||navF(FI[id])!==false)}
function refs(f){let s=sec(f);if(!s||area(f)==="common")return [];return (s.refs||[]).filter(id=>FI[id]&&id!==f.id)}
function valTxt(f){if(!has(f))return "";let v="";try{v=typeof ocVal==="function"?strip(ocVal(f)):""}catch(e){}return v?cut(v,160):""}
const clean=t=>String(t||"").replace(/\s*\(önerilen\)/g,"").trim();
const oDesc=o=>{let d=(typeof DATA!=="undefined"&&DATA.descs)||{};return o.explanation||d[o.label]||d[o.value]||""};
const optsOf=f=>{try{return typeof opts==="function"?opts(f):(f.options||[])}catch(e){return f.options||[]}};
/* Kararlarınıza göre Cortex'in önerdiği değerler (recNote ile aynı eşleme) */
function recVals(f){let out=[];[].concat(f.recommend||[]).forEach(m=>{let src=FI[m&&m.field];if(!src||!vis(src))return;let sv=state[m.field];
 (Array.isArray(sv)?sv:[sv]).forEach(k=>{((m.map||{})[k]||[]).forEach(x=>{if(!out.includes(x))out.push(x)})})});
 let O=optsOf(f);return out.map(x=>{let o=O.find(o=>o.value===x);return o?clean(o.label):(f.type==="boolean"?(x===true?"Evet":x===false?"Hayır":""):"")}).filter(Boolean)}
function how(f){let t=f.type;
 if(t==="select")return ["en uygun tek seçeneği seç","Seçim"];
 if(t==="multiselect")return ["uygun seçenekleri seç, gereksizleri dışarıda bırak","Seçim"];
 if(t==="boolean")return ["Evet mi Hayır mı olacağına karar ver","Seçim (Evet / Hayır)"];
 if(t==="number")return [`uygun sayıyı belirle${f.unit?` (${f.unit})`:""}${f.min!=null||f.max!=null?`, aralık ${f.min!=null?f.min:"…"}–${f.max!=null?f.max:"…"}`:""}`,"Değer"];
 if(t==="matrix")return ["tablonun her satırına uygun değeri ver","Tablo (satır: değer)"];
 if(t==="records"||t==="accounts"||t==="hours"||t==="palette"||t==="panels")return ["girilecek içeriği hazırla; bilmediğin gerçek veriyi uydurma, <doldurulacak> yaz","İçerik"];
 if(t==="color")return ["uygun rengi öner","Renk (#RRGGBB)"];
 if(t==="font")return ["Türkçe destekli uygun yazı tipini öner","Yazı tipi"];
 if(t==="url")return ["girilecek adresi belirle; bilmiyorsan uydurma","Adres"];
 return [`alana yazılacak metni hazırla${f.words?` (~${f.words} kelime)`:""}`,"Metin"]}
const sv=(g,n)=>{let v=valTxt(g);return v?cut(v,n||90):(vis(g)?"verilmedi":"koşulu kapalı")};
function noteTxt(id){let n="";try{n=typeof fnGet==="function"?fnGet(id):((state.fieldNotes||{})[id]||"")}catch(e){}if(!n)return "";
 try{n=typeof fnClean==="function"?fnClean(n):(typeof fnPlain==="function"?fnPlain(n):n)}catch(e){}
 try{if(typeof xrefText==="function")n=xrefText(n)}catch(e){}return cut(String(n).replace(/\s+/g," ").trim(),240)}
function prompt(id){let f=FI[id];if(!f)return "";let h=how(f),v=valTxt(f),D=deps(f),R=refs(f).slice(0,3),rec=recVals(f),L=[];
 let s=sec(f);
 L.push(`Cortex'teki “${T(id)}”${s?` (${s.name})`:""} maddesi için ${h[0]}; her kararın nedenini proje bilgilerine ve bağlı kararlara dayanarak kısaca yaz${D.length?", verilmemiş bağlı karar varsa onu da gerekçesiyle öner":""}${v?", mevcut değeri değerlendir":""}. Emin olmadığını sor. Yanıt: ${h[1]} · Gerekçe · Ek açıklama (1–2 cümle) · Kural (1 cümle).`);
 let P=["project_name","project_type","business_model","sector","operating_region"].filter(k=>FI[k]&&k!==id&&has(FI[k])).map(k=>cut(valTxt(FI[k]),60));
 if(P.length)L.push("Proje: "+P.join(" · "));
 if(D.length)L.push("Bağlı: "+D.slice(0,6).map(k=>`${T(k)} = ${sv(FI[k])}`).join("; ")+(D.length>6?` (+${D.length-6})`:""));
 if(R.length)L.push("Ortak bilgi: "+R.map(k=>`${T(k)} = ${sv(FI[k],60)}`).join("; "));
 let O=optsOf(f);if(O.length)L.push("Seçenekler: "+O.map(o=>clean(o.label)+(/\(önerilen\)/.test(o.label||"")?"*":"")).join(", ")+(O.some(o=>/\(önerilen\)/.test(o.label||""))?" (* önerilen)":""));
 if(f.type==="matrix"&&f.rows)L.push("Satırlar: "+f.rows.map(r=>r.label).join(", ")+(f.cols?" · Sütunlar: "+f.cols.map(c=>c.label).join(", "):""));
 if(Array.isArray(f.columns))L.push("Sütunlar: "+f.columns.map(c=>c.label).join(", "));
 if(Array.isArray(f.accounts))L.push("Kutular: "+f.accounts.map(a=>a.label).join(", "));
 if(rec.length)L.push("Cortex önerisi: "+rec.join(", "));
 L.push("Şu an: "+(v||"karar verilmedi"));
 let n=noteTxt(id);if(n)L.push("Mevcut ek açıklama: "+n);
 return L.join("\n")}
/* ocVal nesne değerleri (2026-12-14, kullanıcı bildirimi: "Claude uygulama promptundaki [object Object] hatasını düzelt"): ana
   betikteki ocVal kayıt (records), tablo (matrix), palet, panel gibi nesne / boş değerleri String(v) ile yazıyordu — prompt,
   "Bu nedir?", Ortak Bilgiler kartı ve Kontrol listesi "[object Object]" ya da "undefined" gösteriyordu. Bu alanlarda özet
   window.recSum'dan (kayıt ve tablo özetleri: "2 persona", "Satır: değer; …"), yoksa kuralın metninden gelir. */
if(typeof ocVal==="function"){const _ov=ocVal,own=["color","hours","accounts"];
 ocVal=function(f){try{let v=f&&state[f.id];if(f&&isset(f)&&!own.includes(f.type)&&!(typeof noneOn==="function"&&noneOn(f))&&(v==null||(typeof v==="object"&&!(Array.isArray(v)&&v.every(x=>x==null||typeof x!=="object"))))){
   let s="";try{s=typeof window.recSum==="function"?String(window.recSum(f)||""):""}catch(e){}
   if(!s)try{s=strip(rule(f))}catch(e){}
   if(s)return E(cut(s.replace(/\s+/g," ").trim(),300))}}catch(e){}
  return _ov.apply(this,arguments)}}
/* Toplu uygulama promptu (2026-12-15, kullanıcı isteği: "maddelerin açıklamalarını yaptıran promptlar gibi, alt maddeleri ve ana
   maddeleri de tek seferde yaptıran promptlar hazırla"): bölümün (ör. 3.9.1 Yayım & Dağıtım) bütün kararlarını ve bölümün bağlı olduğu
   grubun (ör. 3.9. Süreç & Ekip — tek gruplu menüde bütün menü, ör. 6. Meta) bütün bölümlerini tek seferde karara bağlatan promptlar.
   Karar promptuyla aynı bağlam (proje, bağlı kararlar, seçenekler, Cortex önerisi, şu anki değer, ek açıklama) madde başına kısaltılmış
   olarak; proje ve Ortak Bilgiler bir kez; aynı promptta yer alan bağlı karar "(bu listede)" diye işaretlenir; türetilen kararda seçim
   istenmez; koşulu kapalı maddeler açılma koşuluyla ayrıca listelenir. Bölüm rehberinde ("Kararlara başlayın" kutusundan sonra) ve
   "Tüm kararlar" görünümünün başında .ftBulk kartı; metin kutu açılınca üretilir, "Kopyala" her tıklamada güncel metni üretir.
   Yalnız görünüm. Test kancaları: window.ftSecPrompt(sectionId), window.ftGrpPrompt(sectionId), window.ftBulkInfo(sectionId). */
const TYP={select:"tek seçim",multiselect:"çoklu seçim",boolean:"Evet / Hayır",number:"sayı",matrix:"tablo",records:"içerik (kayıt / tablo)",accounts:"içerik (kutular)",hours:"içerik (çalışma saatleri)",palette:"içerik (renk paleti)",panels:"içerik (panel envanteri)",color:"renk (#RRGGBB)",font:"yazı tipi",url:"adres",text:"metin",textarea:"metin"};
const snum=id=>{try{return typeof window.secNum==="function"?window.secNum(id)||"":""}catch(e){return ""}};
const nav=f=>{try{return typeof navF!=="function"||navF(f)!==false}catch(e){return true}};
const SN=s=>{let n=snum(s.id);return (n?n+" ":"")+s.name};
const secFields=s=>F.filter(f=>f.section===s.id&&nav(f));
function grpOf(s){let a="";try{a=AREA(s)}catch(e){}let n=snum(s.id),parts=n.split(".").filter(Boolean),M=(window.MT_NUM||{})[a],AL=a==="project"?"Kararlar":((typeof AREA_LB!=="undefined"&&AREA_LB[a])||a);
 let secs=DATA.sections.filter(x=>{try{return AREA(x)===a&&snum(x.id)&&secFields(x).length}catch(e){return false}});
 if(parts.length>=3){let g=secs.filter(x=>x.group===s.group);return {kind:"grup",num:parts.slice(0,2).join(".")+".",name:s.group||AL,area:(M?M+". ":"")+AL,secs:g}}
 return {kind:"menü",num:M?M+".":"",name:AL,area:"",secs}}
function condTxt(f){let c=(f.showIf||[]).map(x=>{let g=FI[x.field];if(!g)return "";let vs=(x.in||[]).map(v=>g.type==="boolean"?(v===true?"Evet":v===false?"Hayır":String(v)):(()=>{let o=optsOf(g).find(o=>o.value===v);return o?clean(o.label):String(v)})());return `${T(x.field)} = ${vs.join(" / ")}`}).filter(Boolean);
 if(Array.isArray(f.showIfAny)&&f.showIfAny.length)c.push("ya da başka bir koşul");return c.join(" ve ")||"başka bir karara bağlı"}
function block(f,set,head){let L=[],h=TYP[f.type]||"metin",v=valTxt(f);L.push(`${head} ${T(f.id)} — ${h}`);
 let dsrc=f.derive&&FI[f.derive.from];if(dsrc&&has(dsrc)){L.push(`Türetilir: ${T(dsrc.id)} kararından gelir (şu an: ${v||"—"}); seçim yapma, yalnız tutarlılığını doğrula.`);return L}
 let D=deps(f);if(D.length)L.push("Bağlı: "+D.slice(0,5).map(k=>set.has(k)?`${T(k)} (bu listede)`:`${T(k)} = ${sv(FI[k],70)}`).join("; ")+(D.length>5?` (+${D.length-5})`:""));
 let O=optsOf(f);if(O.length){let a=O.slice(0,40).map(o=>clean(o.label)+(/\(önerilen\)/.test(o.label||"")?"*":""));L.push("Seçenekler: "+a.join(", ")+(O.length>40?` (+${O.length-40})`:""))}
 if(f.type==="matrix"&&f.rows)L.push("Satırlar: "+f.rows.map(r=>r.label).join(", ")+(f.cols?" · Sütunlar: "+f.cols.map(c=>c.label).join(", "):""));
 if(Array.isArray(f.columns))L.push("Sütunlar: "+f.columns.map(c=>c.label).join(", "));
 if(Array.isArray(f.accounts))L.push("Kutular: "+f.accounts.map(a=>a.label).join(", "));
 if(f.type==="number"&&(f.unit||f.min!=null||f.max!=null||f.default!=null))L.push("Sayı: "+[f.unit?"birim "+f.unit:"",f.min!=null||f.max!=null?`aralık ${f.min!=null?f.min:"…"}–${f.max!=null?f.max:"…"}`:"",f.default!=null?"önerilen "+f.default:""].filter(Boolean).join(", "));
 if((f.type==="text"||f.type==="textarea")&&f.words)L.push(`Uzunluk: ~${f.words} kelime`);
 let rec=recVals(f);if(rec.length)L.push("Cortex önerisi: "+rec.join(", "));
 L.push("Şu an: "+(v||"karar verilmedi"));
 let n=noteTxt(f.id);if(n)L.push("Mevcut ek açıklama: "+n);return L}
function intro(scope,cnt,multiSec){return [`Cortex'teki ${scope} ${cnt} maddeyi tek seferde karara bağla. Maddeleri sırayla ele al; önce diğer maddeleri açan ya da etkileyen kararları ver, kararların birbiriyle tutarlı olmasına dikkat et. Her maddede tipine göre karar ver: tek seçimde en uygun tek seçenek, çoklu seçimde uygun seçenekler (gereksizleri dışarıda bırak), Evet / Hayır, sayı (birim ve aralıkta), tablonun her satırı, metin; içerik alanlarında bilmediğin gerçek veriyi uydurma, <doldurulacak> yaz. Her kararın nedenini proje bilgilerine ve bağlı kararlara dayanarak kısaca yaz; mevcut değeri olanı değerlendir (uygunsa koru, değilse gerekçesiyle değiştir); bu listede olmayan bağlı karar verilmemişse onu da gerekçesiyle öner. Emin olmadığın yerde sor.`,
 `Yanıt biçimi — ${multiSec?"bölüm başlıklarını koruyarak ":""}her madde için: “numara ve başlık” · Seçim · Gerekçe · Ek açıklama (1–2 cümle) · Kural (1 cümle). En sonda: maddeler arası tutarlılık notu, açılan / kapanan koşullu maddeler ve öneri bekleyen bağlı kararlar.`]}
function ctx(secs,ids){let L=[];let P=["project_name","project_type","business_model","sector","operating_region"].filter(k=>FI[k]&&!ids.has(k)&&has(FI[k])).map(k=>cut(valTxt(FI[k]),60));
 if(P.length)L.push("Proje: "+P.join(" · "));
 let R=[];secs.forEach(s=>{try{if(AREA(s)==="common")return}catch(e){}(s.refs||[]).forEach(id=>{if(FI[id]&&!ids.has(id)&&!R.includes(id))R.push(id)})});
 if(R.length)L.push("Ortak bilgi: "+R.slice(0,8).map(k=>`${T(k)} = ${sv(FI[k],60)}`).join("; ")+(R.length>8?` (+${R.length-8})`:""));return L}
function hiddenTxt(fs){let H=fs.filter(f=>!vis(f));return H.length?["","Koşulu kapalı maddeler (kararlarına göre açılırsa bunları da ver): "+H.map(f=>`${f.label} (açılma koşulu: ${condTxt(f)})`).join("; ")]:[]}
function bulk(secs,scope,multiSec){let all=[];secs.forEach(s=>all.push(...secFields(s)));let V=all.filter(vis),ids=new Set(all.map(f=>f.id));if(!V.length)return "";
 let L=[...intro(scope,V.length,multiSec),"",...ctx(secs,ids)];
 secs.forEach(s=>{let fs=secFields(s),vs=fs.filter(vis);if(!vs.length&&!fs.length)return;
  if(multiSec){L.push("",`## ${SN(s)} (${vs.length} madde)`);if(s.desc)L.push(cut(String(s.desc),200))}
  vs.forEach(f=>{L.push("");L.push(...block(f,ids,multiSec?"###":"##"))});
  if(multiSec)L.push(...hiddenTxt(fs))});
 if(!multiSec)L.push(...hiddenTxt(all));
 return L.join("\n")}
function secPrompt(sid){let s=SI[sid];if(!s)return "";let g=grpOf(s);return bulk([s],`“${SN(s)}” bölümündeki (${[g.area,g.num+" "+g.name].filter(x=>x.trim()).join(" › ")})`,false)}
function grpPrompt(sid){let s=SI[sid];if(!s)return "";let g=grpOf(s);if(!g.secs.length)return "";
 return bulk(g.secs,`“${g.num} ${g.name}” ${g.kind==="grup"?`grubundaki${g.area?" ("+g.area+")":""}`:"menüsündeki"} ${g.secs.length} bölümde yer alan`,true)}
function info(sid){let s=SI[sid];if(!s)return null;let g=grpOf(s),c=x=>x.reduce((n,y)=>n+secFields(y).filter(vis).length,0);return {sec:SN(s),secN:c([s]),grp:(g.num+" "+g.name).trim(),grpKind:g.kind,grpSecs:g.secs.length,grpN:c(g.secs)}}
/* Ana menü toplu promptu (2026-12-15, kullanıcı isteği: "ana menü için de toplu prompt ekle"): bir ana menünün (ör. 3. Pazarlama,
   2. Kararlar) bütün grup ve bölümlerindeki maddeler tek promptta — gruplu menüde ## grup › ### bölüm › #### madde, tek gruplu
   menüde ## bölüm › ### madde. İki biçim: bütün maddeler ve yalnız karar verilmemiş maddeler (open=true; büyük menülerde kısa
   tutmak için — verilmiş bağlı kararlar "Bağlı" satırlarında değerleriyle yine görünür). Bölüm rehberindeki toplu kartta "Ana menü"
   seçenekleri (yalnız gruplu menüde; tek gruplu menüde "Bütün menü" zaten budur, orada yalnız "verilmemiş maddeler" eklenir) ve
   ana menü dashboard'unun (#areaDash) sağ sütununda .ftAreaBox kutusu. Test kancaları: window.ftAreaPrompt(alan, yalnızAçık),
   window.ftAreaInfo(alan). */
function areaLab(a){return a==="project"?"Kararlar":((typeof AREA_LB!=="undefined"&&AREA_LB[a])||a)}
function areaSecs(a){return DATA.sections.filter(x=>{try{return AREA(x)===a&&snum(x.id)&&secFields(x).length}catch(e){return false}})}
function areaInfo(a){let secs=areaSecs(a),M=(window.MT_NUM||{})[a],g=[];secs.forEach(s=>{if(!g.includes(s.group))g.push(s.group)});
 let V=[];secs.forEach(s=>V.push(...secFields(s).filter(vis)));
 return {area:a,name:(M?M+". ":"")+areaLab(a),secs:secs.length,groups:snum((secs[0]||{}).id||"").split(".").filter(Boolean).length>=3?g.length:1,n:V.length,open:V.filter(f=>!has(f)).length}}
function areaPrompt(a,open){let secs=areaSecs(a);if(!secs.length)return "";let I=areaInfo(a),multi=I.groups>1;
 let all=[];secs.forEach(s=>all.push(...secFields(s)));let ids=new Set(all.map(f=>f.id));
 let pick=f=>vis(f)&&(!open||!has(f));let P=all.filter(pick);if(!P.length)return "";
 let sc=`“${I.name}” ana menüsündeki (${multi?I.groups+" grup, ":""}${I.secs} bölüm)${open?" henüz karar verilmemiş":""}`;
 let L=[...intro(sc,P.length,true),...(open?["Verilmiş kararlar bu promptta yok; “Bağlı” satırlarında değerleriyle görünür — onları değiştirmeden yeni kararları onlarla tutarlı ver."]:[]),"",...ctx(secs,ids)];
 let gs=[];secs.forEach(s=>{let g=gs.find(x=>x.g===s.group);if(!g)gs.push(g={g:s.group,secs:[]});g.secs.push(s)});
 gs.forEach(G=>{let gfs=[];G.secs.forEach(s=>gfs.push(...secFields(s).filter(pick)));if(!gfs.length)return;
  if(multi){let n=snum(G.secs[0].id).split(".").filter(Boolean).slice(0,2).join(".")+".";L.push("",`## ${n} ${G.g} (${gfs.length} madde)`)}
  G.secs.forEach(s=>{let fs=secFields(s),vs=fs.filter(pick);if(!vs.length)return;L.push("",`${multi?"###":"##"} ${SN(s)} (${vs.length} madde)`);
   vs.forEach(f=>{L.push("");L.push(...block(f,ids,multi?"####":"###"))});if(!open)L.push(...hiddenTxt(fs))})});
 return L.join("\n")}
window.ftAreaPrompt=areaPrompt;window.ftAreaInfo=areaInfo;
window.ftSecPrompt=secPrompt;window.ftGrpPrompt=grpPrompt;window.ftBulkInfo=info;
const secArea=sid=>{try{return AREA(SI[sid])}catch(e){return ""}};
const bulkTxt=(k,sid)=>k==="grp"?grpPrompt(sid):k==="area"?areaPrompt(secArea(sid),false):k==="areaOpen"?areaPrompt(secArea(sid),true):secPrompt(sid);
window.ftCopyBulk=(k,sid,e)=>{if(e){e.preventDefault();e.stopPropagation()}let b=e&&e.currentTarget&&e.currentTarget.classList?e.currentTarget:document.querySelector(`.ftBulk .ftPrCopy[data-ftk="${k}"]`);copy(bulkTxt(k,sid)).then(()=>flash(b,"Kopyalandı ✓"))};
function bulkCard(sid){let I=info(sid);if(!I||!I.secN)return "";
 const item=(k,lab,sub)=>`<details class="ftPr ftBulkPr" data-ftk="${k}" data-sid="${E(sid)}"><summary><span class="ftPrH">${E(lab)}<small>${E(sub)}</small></span><button type="button" class="ftPrCopy" data-v26="view" data-ftk="${k}" onclick="ftCopyBulk('${k}','${E(sid)}',event)" title="Promptu panoya kopyala">${ICO}<span class="ftL">Kopyala</span></button></summary><p class="ftPrT"></p></details>`;
 return `<section class="gCard ftBulk" data-sid="${E(sid)}"><h3>Claude uygulama promptu — toplu</h3><p class="ftBulkD">Maddelerin tek tek promptları gibi; bu kez bölümün ya da üst başlığın bütün maddelerini tek seferde karara bağlatır. Claude'un yanıtını maddelere işleyin.</p>`
  +item("sec","Bu bölüm: "+I.sec,`${I.secN} madde`)
  +(I.grpSecs>1||I.grpN>I.secN?item("grp",(I.grpKind==="grup"?"Üst başlık: ":"Bütün menü: ")+I.grp,`${I.grpSecs} bölüm · ${I.grpN} madde`):"")
 +(()=>{let A=areaInfo(secArea(sid)),g=I.grpKind==="grup",x=g&&A.n>I.grpN?item("area","Ana menü: "+A.name,`${A.groups>1?A.groups+" grup · ":""}${A.secs} bölüm · ${A.n} madde`):"";
  if(A.open&&A.open<A.n&&(!g||A.n>I.grpN))x+=item("areaOpen","Ana menü, yalnız verilmemiş maddeler: "+A.name,`${A.open} madde karar bekliyor`);return x})()+`</section>`}
if(typeof guideHtml==="function"){const _gh=guideHtml;guideHtml=function(s){let h=_gh.apply(this,arguments);try{if(s&&s.id){let c=bulkCard(s.id);if(c){let i=h.indexOf('<div class="gBtns">'),j=i<0?-1:h.indexOf("</div></div>",i);if(j>=0)h=h.slice(0,j+12)+c+h.slice(j+12)}}}catch(e){console.error(e)}return h}}
function bulkDeco(fb){let all=document.body.classList.contains("allFields")&&!document.body.classList.contains("singleField");
 let sid=typeof active!=="undefined"?active:"";
 if(all&&sid&&!fb.querySelector(".ftBulk")){let c=bulkCard(sid);if(c){let first=fb.querySelector(".field[data-field-id]");if(first)first.insertAdjacentHTML("beforebegin",c)}}
 fb.querySelectorAll(".ftBulkPr").forEach(d=>{if(!d._ftT){d._ftT=1;d.addEventListener("toggle",()=>{if(d.open)fill(d)})}if(d.open)fill(d)})}
/* Ana menü dashboard'u (#areaDash) — sağ sütunda .ftAreaBox (dashboard fieldBox dışında; kilit dinleyicisi yok) */
window.ftCopyArea=(a,open,e)=>{if(e){e.preventDefault();e.stopPropagation()}let b=e&&e.currentTarget;copy(areaPrompt(a,!!open)).then(()=>flash(b,"Kopyalandı ✓"))};
function areaBox(a){let A=areaInfo(a);if(!A.n)return "";const q=x=>E(JSON.stringify(x));
 const btn=(o,lab)=>`<button type="button" class="ftPrCopy" onclick="ftCopyArea(${q(a)},${o?1:0},event)">${ICO}<span class="ftL">${E(lab)}</span></button>`;
 return `<div class="ovBox ftAreaBox" data-area="${E(a)}"><b class="k">CLAUDE UYGULAMA PROMPTU — ANA MENÜ</b><span>${E(A.name)}: ${A.groups>1?A.groups+" grup, ":""}${A.secs} bölüm, ${A.n} madde${A.open?` · ${A.open} karar bekliyor`:" · hepsi verildi"}. Bütün maddeleri tek seferde karara bağlatır.</span>
<div class="ftAreaBtns">${btn(0,"Bütün maddeler")}${A.open&&A.open<A.n?btn(1,"Yalnız verilmemişler"):""}</div>
<details class="ftPr ftAreaPr"><summary><span class="ftPrH">Önizle</span></summary><p class="ftPrT"></p></details></div>`}
function areaDeco(){let ad=document.getElementById("areaDash"),st=typeof adState==="function"?adState():null;if(!ad||ad.hidden||!st||!st.on)return;
 let side=ad.querySelector(".ovSide");if(!side)return;let a=st.area,old=side.querySelector(".ftAreaBox"),A=areaInfo(a),sig=a+"|"+A.n+"|"+A.open;
 if(old&&old.dataset.sig===sig)return;if(old)old.remove();let h=areaBox(a);if(!h)return;
 let first=side.querySelector(".ovBox");if(first)first.insertAdjacentHTML("beforebegin",h);else side.insertAdjacentHTML("beforeend",h);
 let n=side.querySelector(".ftAreaBox");n.dataset.sig=sig;let d=n.querySelector("details");d.addEventListener("toggle",()=>{if(d.open)d.querySelector(".ftPrT").textContent=areaPrompt(a,false)})}
window.ftAreaSync=areaDeco;
function fill(d){let t=d.querySelector(".ftPrT");if(!t)return;let x=bulkTxt(d.dataset.ftk,d.dataset.sid);if(t.textContent!==x)t.textContent=x}
window.ftTitle=T;window.ftPrompt=prompt;
function copy(txt){if(navigator.clipboard&&window.isSecureContext)return navigator.clipboard.writeText(txt).catch(()=>fb(txt));return Promise.resolve(fb(txt))}
function fb(txt){let ta=document.createElement("textarea");ta.value=txt;ta.setAttribute("readonly","");ta.style.cssText="position:fixed;left:-9999px;top:0";document.body.appendChild(ta);ta.select();try{document.execCommand("copy")}catch(e){}ta.remove()}
function flash(b,ok){if(!b)return;b.classList.add("ok");let l=b.querySelector(".ftL");if(l){l.dataset.t=l.dataset.t||l.textContent;l.textContent=ok}b.setAttribute("aria-live","polite");clearTimeout(b._ft);b._ft=setTimeout(()=>{b.classList.remove("ok");if(l)l.textContent=l.dataset.t},1600)}
window.ftCopyTitle=(id,e)=>{if(e){e.preventDefault();e.stopPropagation()}let b=e&&e.currentTarget&&e.currentTarget.classList?e.currentTarget:document.querySelector(`.ftCopy[data-ft="${CSS.escape(id)}"]`);copy(T(id)).then(()=>flash(b,"Kopyalandı"))};
window.ftCopyPrompt=(id,e)=>{if(e){e.preventDefault();e.stopPropagation()}let b=document.querySelector(`.ftPrCopy[data-ft="${CSS.escape(id)}"]`);copy(prompt(id)).then(()=>flash(b,"Kopyalandı ✓"))};
const ICO=`<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" focusable="false"><rect x="8.5" y="8.5" width="11" height="11" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 8.5V6.5a2 2 0 0 0-2-2h-7a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h2" fill="none" stroke="currentColor" stroke-width="2"/></svg>`;
const cpBtn=id=>`<button type="button" class="ftCopy" data-v26="view" data-ft="${E(id)}" onclick="ftCopyTitle('${E(id)}',event)" title="Başlığı kopyala: ${E(T(id))}" aria-label="Başlığı kopyala: ${E(T(id))}">${ICO}<span class="ftL ftSr">Kopyala</span></button>`;
const prBox=(id,open)=>`<details class="ftPr"${open?" open":""} data-ft="${E(id)}"><summary><span class="ftPrH">Claude uygulama promptu</span><button type="button" class="ftPrCopy" data-v26="view" data-ft="${E(id)}" onclick="ftCopyPrompt('${E(id)}',event)" title="Promptu panoya kopyala">${ICO}<span class="ftL">Kopyala</span></button></summary><p class="ftPrT"></p></details>`;
function deco(){let fb=document.getElementById("fieldBox");if(!fb)return;let single=document.body.classList.contains("singleField");
 try{bulkDeco(fb)}catch(e){console.error(e)}
 fb.querySelectorAll(".field[data-field-id]").forEach(el=>{let id=el.dataset.fieldId,f=FI[id];if(!f)return;let h=el.querySelector(":scope>h2");
  if(h){let b=h.querySelector(":scope>.ftCopy");if(!b){let ref=h.querySelector(":scope>.icWait,:scope>.rvChk,:scope>.wiBtn");if(ref)ref.insertAdjacentHTML("beforebegin",cpBtn(id));else h.insertAdjacentHTML("beforeend",cpBtn(id))}
   else{let tt="Başlığı kopyala: "+T(id);if(b.title!==tt){b.title=tt;b.setAttribute("aria-label",tt)}}}
  let p=el.querySelector(".ftPr");
  let as=el.querySelector(":scope>.v26Aside"),box=as||el,fa=box.querySelector(":scope>.fAgents"),ru=box.querySelector(":scope>.rule");
  if(!p){if(fa)fa.insertAdjacentHTML("afterend",prBox(id,single));else if(ru)ru.insertAdjacentHTML("beforebegin",prBox(id,single));else box.insertAdjacentHTML("beforeend",prBox(id,single));p=el.querySelector(".ftPr")}
  else if(fa&&p.parentElement===box&&p.previousElementSibling!==fa)fa.after(p);
  if(p){let t=p.querySelector(".ftPrT"),txt=prompt(id);if(t&&t.textContent!==txt)t.textContent=txt}})}
let R=0;const later=()=>{if(!R)R=requestAnimationFrame(()=>{R=0;try{deco()}catch(e){console.error(e)}})};window.ftSync=()=>deco();
["renderProgress","renderRules","renderSideNav"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();laterA();return r}});
let RA=0;const laterA=()=>{if(!RA)RA=requestAnimationFrame(()=>{RA=0;try{areaDeco()}catch(e){console.error(e)}})};
function attach(){let fb=document.getElementById("fieldBox");if(fb)new MutationObserver(later).observe(fb,{childList:true,subtree:true});later();
 let ad=document.getElementById("areaDash");if(ad)new MutationObserver(laterA).observe(ad,{childList:true});laterA()}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",attach);else attach();
})();
