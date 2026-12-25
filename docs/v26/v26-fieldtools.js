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
 L.push(...projText(new Set([id]),220,["project_summary","project_goals"]));
 if(D.length)L.push("Bağlı: "+D.slice(0,6).map(k=>`${T(k)} = ${sv(FI[k])}`).join("; ")+(D.length>6?` (+${D.length-6})`:""));
 if(R.length)L.push("Ortak bilgi: "+R.map(k=>`${T(k)} = ${sv(FI[k],60)}`).join("; "));
 let O=optsOf(f);if(O.length)L.push("Seçenekler: "+O.map(o=>clean(o.label)+(/\(önerilen\)/.test(o.label||"")?"*":"")).join(", ")+(O.some(o=>/\(önerilen\)/.test(o.label||""))?" (* önerilen)":""));
 if(f.type==="matrix"&&f.rows)L.push("Satırlar: "+f.rows.map(r=>r.label).join(", ")+(f.cols?" · Sütunlar: "+f.cols.map(c=>c.label).join(", "):""));
 if(Array.isArray(f.columns))L.push("Sütunlar: "+f.columns.map(c=>c.label).join(", "));
 if(Array.isArray(f.accounts))L.push("Kutular: "+f.accounts.map(a=>a.label).join(", "));
 if(rec.length)L.push("Cortex önerisi: "+rec.join(", "));
 L.push("Şu an: "+(v||"karar verilmedi"));
 let n=noteTxt(id);if(n)L.push("Mevcut ek açıklama: "+n);
 L.push(`Cortex'e içe aktarma: yanıtın sonuna tek bir \`\`\`json bloğu ekle — {"cortex":"kararlar","kararlar":[{"id":"${f.id}","secim":${JSON_HINT[f.type]||"\"metin\""},"gerekce":"1 cümle","ek_aciklama":"1–2 cümle"}]} (Claude Code'daysan yanıtı cortex-yanit-YYYY-AA-GG-SS-DD.md olarak da kaydet)`);
 return L.join("\n")}
const JSON_HINT={select:'"seçeneğin adı"',multiselect:'["seçenek adı", …]',boolean:"true / false",number:"sayı",matrix:'{"satır adı":"seçenek adı"} ya da {"satır adı":{"sütun adı":değer}}',records:'[{"sütun adı":değer}] (yalnız emin olduğun gerçek bilgi)',accounts:'{"kutu adı":"değer"} (yalnız emin olduğun gerçek bilgi)',color:'"#RRGGBB"'};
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
const SFC=new Map();const secFields=s=>{let r=SFC.get(s.id);if(!r){r=F.filter(f=>f.section===s.id&&nav(f));SFC.set(s.id,r)}return r};
function grpOf(s){let a="";try{a=AREA(s)}catch(e){}let n=snum(s.id),parts=n.split(".").filter(Boolean),M=(window.MT_NUM||{})[a],AL=a==="project"?"Kararlar":((typeof AREA_LB!=="undefined"&&AREA_LB[a])||a);
 let secs=/* 2026-12-17: menü sırası */(typeof NAVS==="function"?NAVS():DATA.sections).filter(x=>{try{return AREA(x)===a&&snum(x.id)&&secFields(x).length}catch(e){return false}});
 if(parts.length>=3){let g=secs.filter(x=>GRP(x)===GRP(s));return {kind:"grup",num:parts.slice(0,2).join(".")+".",name:GRP(s)||AL,area:(M?M+". ":"")+AL,secs:g}}
 return {kind:"menü",num:M?M+".":"",name:AL,area:"",secs}}
function condTxt(f){let c=(f.showIf||[]).map(x=>{let g=FI[x.field];if(!g)return "";let vs=(x.in||[]).map(v=>g.type==="boolean"?(v===true?"Evet":v===false?"Hayır":String(v)):(()=>{let o=optsOf(g).find(o=>o.value===v);return o?clean(o.label):String(v)})());return `${T(x.field)} = ${vs.join(" / ")}`}).filter(Boolean);
 if(Array.isArray(f.showIfAny)&&f.showIfAny.length)c.push("ya da başka bir koşul");return c.join(" ve ")||"başka bir karara bağlı"}
/* (3) Kapı maddeleri (2026-12-15): showIf / showIfAny ile bu karara bağlı maddeler — "Kapı: bu karar şunları açar / kapatır" */
let KIDS=null;function kids(id){if(!KIDS){KIDS={};const add=(src,f)=>{if(!src||src===f.id)return;(KIDS[src]=KIDS[src]||[]).includes(f.id)||KIDS[src].push(f.id)};
 F.forEach(f=>{(f.showIf||[]).forEach(c=>add(c&&c.field,f));(Array.isArray(f.showIfAny)?f.showIfAny:[]).forEach(g=>(Array.isArray(g)?g:[g]).forEach(c=>add(c&&c.field,f)))})}return (KIDS[id]||[]).filter(k=>FI[k]&&nav(FI[k]))}
function gateTxt(f){let K=kids(f.id);if(!K.length)return "";let on=K.filter(k=>vis(FI[k])),off=K.filter(k=>!vis(FI[k])),nm=a=>a.slice(0,5).map(k=>FI[k].label).join(", ")+(a.length>5?` (+${a.length-5})`:"");
 return "Kapı: bu karar başka maddeleri açar / kapatır — "+[on.length?`şu an açık: ${nm(on)}`:"",off.length?`şu an kapalı: ${nm(off)}`:""].filter(Boolean).join("; ")+". Önce bunu ver."}
function block(f,set,head){let L=[],h=TYP[f.type]||"metin",v=valTxt(f);L.push(`${head} ${T(f.id)} — ${h} · id: ${f.id}`);
 let dsrc=f.derive&&FI[f.derive.from];if(dsrc&&has(dsrc)){L.push(`Türetilir: ${T(dsrc.id)} kararından gelir (şu an: ${v||"—"}); seçim yapma, yalnız tutarlılığını doğrula.`);return L}
 let gt=gateTxt(f);if(gt)L.push(gt);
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
 `Yanıt biçimi — ${multiSec?"bölüm başlıklarını koruyarak ":""}her madde için: “numara ve başlık” · Seçim · Gerekçe · Ek açıklama (1–2 cümle) · Kural (1 cümle). En sonda: maddeler arası tutarlılık notu, açılan / kapanan koşullu maddeler ve öneri bekleyen bağlı kararlar.`,
 `Cortex'e içe aktarma: yanıtın en sonuna tek bir \`\`\`json bloğu ekle — {"cortex":"kararlar","kararlar":[{"id":"<maddenin id'si>","secim":<değer>,"gerekce":"<1 cümle>","ek_aciklama":"<1–2 cümle>"}]}. secim: tek seçimde seçeneğin adı (listedeki gibi), çoklu seçimde adlar dizisi, Evet / Hayır'da true / false, sayıda sayı, tabloda {"satır adı":"seçenek adı"} ya da {"satır adı":{"sütun adı":değer}}, metin ve adreste metin. İçerik alanlarında yalnız emin olduğun gerçek bilgiyi ver: tabloda satırlar [{"sütun adı":değer}], kutularda {"kutu adı":"değer"} (bilmediğini uydurma, koyma). Tek / çoklu seçimde isteğe bağlı "secenek_aciklamasi":{"seçenek adı":"bu projeye göre 1 cümle"} ekleyebilirsin. Türetilen ve emin olmadığın maddeleri JSON'a koyma. Claude Code'da çalışıyorsan yanıtın tamamını çalıştığın klasöre cortex-yanit-YYYY-AA-GG-SS-DD.md adıyla da kaydet.`]}
/* (1) Projenin kendi tanımı (2026-12-15): Proje Tanımı, Nedeni, Çözülecek Problemler, Hedefler, Başarı Ölçütleri — doluysa prompta */
const PROJ_TXT=[["project_summary","Proje tanımı"],["project_purpose","Projenin nedeni"],["project_problems","Çözülecek problemler"],["project_goals","Hedefler"],["project_success","Başarı ölçütleri"]];
function projText(ids,n,only){return PROJ_TXT.filter(([k])=>(!only||only.includes(k))&&FI[k]&&!ids.has(k)&&has(FI[k])).map(([k,l])=>`${l}: ${cut(String(state[k]).replace(/\s+/g," ").trim(),n)}`)}
function ctx(secs,ids){let L=[];let P=["project_name","project_type","business_model","sector","operating_region"].filter(k=>FI[k]&&!ids.has(k)&&has(FI[k])).map(k=>cut(valTxt(FI[k]),60));
 if(P.length)L.push("Proje: "+P.join(" · "));
 L.push(...projText(ids,400));
 let R=[];secs.forEach(s=>{try{if(AREA(s)==="common")return}catch(e){}(s.refs||[]).forEach(id=>{if(FI[id]&&!ids.has(id)&&!R.includes(id))R.push(id)})});
 if(R.length)L.push("Ortak bilgi: "+R.slice(0,8).map(k=>`${T(k)} = ${sv(FI[k],60)}`).join("; ")+(R.length>8?` (+${R.length-8})`:""));return L}
function hiddenTxt(fs){let H=fs.filter(f=>!vis(f));return H.length?["","Koşulu kapalı maddeler (kararlarına göre açılırsa bunları da ver): "+H.map(f=>`${f.label} (açılma koşulu: ${condTxt(f)})`).join("; ")]:[]}
/* ---------- Toplu promptlar: ortak motor (2026-12-15) ----------
   build(bölümler, kapsam, yalnızAçık, parça) — tek bölüm: ## madde; çok bölüm: ## bölüm › ### madde; birden çok grup (gruplu menü):
   ## grup › ### bölüm › #### madde. yalnızAçık: yalnız karar verilmemiş maddeler (verilmiş bağlı kararlar "Bağlı" satırlarında
   değerleriyle görünür). Parçalara bölme (aynı gün, kullanıcı isteği: önerilerin hepsi): bölümler sırayla en çok PART_MAX maddelik
   parçalara toplanır (bölüm bölünmez); her parça kendi başına bir prompttur ve diğer parçaların maddelerine karar vermemesi söylenir. */
let BULK_OPEN=false;const PART_MAX=50;
const OPEN_TXT="Verilmiş kararlar bu promptta yok; “Bağlı” satırlarında değerleriyle görünür — onları değiştirmeden yeni kararları onlarla tutarlı ver.";
const pickF=open=>f=>vis(f)&&(!open||!has(f));
const grouped=s=>snum(s.id).split(".").filter(Boolean).length>=3;
const grpNum=s=>snum(s.id).split(".").filter(Boolean).slice(0,2).join(".")+".";
function groupsOf(secs){let gs=[];secs.forEach(s=>{let g=gs.find(x=>x.g===GRP(s));if(!g)gs.push(g={g:GRP(s),secs:[]});g.secs.push(s)});return gs}
const cntOf=(secs,open)=>secs.reduce((n,s)=>n+secFields(s).filter(pickF(open)).length,0);
function build(secs,scope,open,part,only){let all=[];secs.forEach(s=>all.push(...secFields(s).filter(f=>!only||only.has(f.id))));let ids=new Set(all.map(f=>f.id)),pk=pickF(open),pick=f=>pk(f)&&(!only||only.has(f.id)),P=all.filter(pick);if(!P.length)return "";
 let gs=groupsOf(secs),G=gs.length>1&&grouped(secs[0]),M=secs.length>1;
 let sc=scope+(part?` — parça ${part.k} / ${part.of}: ${snum(secs[0].id)} – ${snum(secs[secs.length-1].id)} —`:"")+(open?" henüz karar verilmemiş":"");
 let L=[...intro(sc,P.length,M),...(part?[`Bu, ${part.of} parçalık bir dizinin ${part.k}. parçası: yalnız bu parçadaki maddeleri yanıtla, diğer parçaların maddelerine karar verme.`]:[]),...(open?[OPEN_TXT]:[]),"",...ctx(secs,ids)];
 gs.forEach(g=>{let gfs=[];g.secs.forEach(s=>gfs.push(...secFields(s).filter(pick)));if(!gfs.length)return;
  if(G)L.push("",`## ${grpNum(g.secs[0])} ${g.g} (${gfs.length} madde)`);
  g.secs.forEach(s=>{let fs=secFields(s).filter(f=>!only||only.has(f.id)),vs=fs.filter(pick);if(!vs.length)return;
   if(M){L.push("",`${G?"###":"##"} ${SN(s)} (${vs.length} madde)`);if(!G&&s.desc)L.push(cut(String(s.desc),200))}
   vs.forEach(f=>{L.push("");L.push(...block(f,ids,M?(G?"####":"###"):"##"))});
   if(M&&!open)L.push(...hiddenTxt(fs))})});
 if(!M&&!open)L.push(...hiddenTxt(all));
 return L.join("\n")}
/* (5) Prompt boyutu (2026-12-15): yaklaşık karakter ve token (Türkçe için ~3,5 karakter / token, tahmin); STV her durum değişikliğinde artar */
let STV=0;const SZ=new Map();
function sizeOf(kind,key,open,k){let id=[kind,key,open?1:0,k==null?"":k,STV].join("|");if(SZ.has(id))return SZ.get(id);if(SZ.size>200)SZ.clear();let t=promptOf(kind,key,!!open,k);let n=t.length;SZ.set(id,n);return n}
const sizeTxt=n=>{if(!n)return "";const r=x=>x>=10000?Math.round(x/1000)+" bin":x>=1000?(Math.round(x/100)/10).toLocaleString("tr-TR")+" bin":String(x);return `≈ ${r(n)} karakter · ~${r(Math.round(n/3.5))} token`};
window.ftSize=sizeOf;
function partsOf(secs,open){let P=[],cur=[],n=0;secs.forEach(s=>{let c=cntOf([s],open);if(!c)return;if(cur.length&&n+c>PART_MAX){P.push({secs:cur,n});cur=[];n=0}cur.push(s);n+=c});if(cur.length)P.push({secs:cur,n});return P}
/* kapsamlar */
function scopeOf(kind,key){if(kind==="area"){let I=areaInfo(key);return {secs:areaSecs(key),scope:`“${I.name}” ana menüsündeki (${I.groups>1?I.groups+" grup, ":""}${I.secs} bölüm)`}}
 let s=SI[key];if(!s)return {secs:[],scope:""};let g=grpOf(s);
 if(kind==="grp")return {secs:g.secs,scope:`“${g.num} ${g.name}” ${g.kind==="grup"?`grubundaki${g.area?" ("+g.area+")":""}`:"menüsündeki"} ${g.secs.length} bölümde yer alan`};
 return {secs:[s],scope:`“${SN(s)}” bölümündeki (${[g.area,g.num+" "+g.name].filter(x=>x.trim()).join(" › ")})`}}
function promptOf(kind,key,open,k){let S=scopeOf(kind,key);if(!S.secs.length)return "";if(k==null)return build(S.secs,S.scope,open);
 let P=partsOf(S.secs,open);if(!P[k])return "";return build(P[k].secs,S.scope,open,{k:k+1,of:P.length})}
function secPrompt(sid,open){return promptOf("sec",sid,!!open)}
function grpPrompt(sid,open,k){return promptOf("grp",sid,!!open,k)}
function info(sid){let s=SI[sid];if(!s)return null;let g=grpOf(s),c=(x,o)=>cntOf(x,o);return {sec:SN(s),secN:c([s]),secOpen:c([s],true),grp:(g.num+" "+g.name).trim(),grpKind:g.kind,grpSecs:g.secs.length,grpN:c(g.secs),grpOpen:c(g.secs,true)}}
function areaLab(a){return a==="project"?"Kararlar":((typeof AREA_LB!=="undefined"&&AREA_LB[a])||a)}
function areaSecs(a){return /* 2026-12-17: menü sırası */(typeof NAVS==="function"?NAVS():DATA.sections).filter(x=>{try{return AREA(x)===a&&snum(x.id)&&secFields(x).length}catch(e){return false}})}
function areaInfo(a){let secs=areaSecs(a),M=(window.MT_NUM||{})[a],g=[];secs.forEach(s=>{if(!g.includes(GRP(s)))g.push(GRP(s))});
 return {area:a,name:(M?M+". ":"")+areaLab(a),secs:secs.length,groups:secs[0]&&grouped(secs[0])?g.length:1,n:cntOf(secs,false),open:cntOf(secs,true)}}
function areaPrompt(a,open,k){return promptOf("area",a,!!open,k)}
function areaParts(a,open){return partsOf(areaSecs(a),!!open).map((p,i)=>({k:i,n:p.n,from:snum(p.secs[0].id),to:snum(p.secs[p.secs.length-1].id)}))}
window.ftAreaPrompt=areaPrompt;window.ftAreaInfo=areaInfo;window.ftAreaParts=areaParts;
window.ftSecPrompt=secPrompt;window.ftGrpPrompt=grpPrompt;window.ftBulkInfo=info;window.ftPartMax=PART_MAX;
const secArea=sid=>{try{return AREA(SI[sid])}catch(e){return ""}};
/* k: "sec" | "grp" | "area" | "grpP:2" | "areaP:0"; BULK_OPEN kartın "Yalnız karar verilmemişler" anahtarı */
function bulkTxt(k,sid){let [kind,p]=String(k).split(":"),pk=p==null?null:+p;
 if(kind==="grp"||kind==="grpP")return grpPrompt(sid,BULK_OPEN,pk);if(kind==="area"||kind==="areaP")return areaPrompt(secArea(sid),BULK_OPEN,pk);return secPrompt(sid,BULK_OPEN)}
window.ftCopyBulk=(k,sid,e)=>{if(e){e.preventDefault();e.stopPropagation()}let b=e&&e.currentTarget&&e.currentTarget.classList?e.currentTarget:document.querySelector(`.ftBulk .ftPrCopy[data-ftk="${k}"]`);copy(bulkTxt(k,sid)).then(()=>flash(b,"Kopyalandı ✓"))};
window.ftBulkOpen=(sid,e)=>{if(e){e.preventDefault();e.stopPropagation()}BULK_OPEN=!BULK_OPEN;document.querySelectorAll(".ftBulk").forEach(c=>{let h=bulkCard(c.dataset.sid);if(h)c.outerHTML=h});document.querySelectorAll(".ftAreaBox").forEach(x=>x.dataset.sig="");try{areaDeco()}catch(er){}let s=document.querySelector(".ftBulk .ftOpenSw");if(s)s.focus()};
const swBtn=(on,click,lab)=>`<button type="button" class="ftOpenSw" role="switch" aria-checked="${on}" data-v26="view" onclick="${click}"><span class="ftSw" aria-hidden="true"></span>${E(lab)}</button>`;
function partList(kind,key,sid,open){let S=scopeOf(kind,key),P=partsOf(S.secs,open);if(P.length<2)return "";let tot=P.reduce((n,p)=>n+p.n,0);
 return `<details class="ftParts"><summary>Parçalara böl — ${P.length} parça, parça başına en çok ${PART_MAX} madde${tot>PART_MAX*2?" (önerilir)":""}</summary><ol>${P.map((p,i)=>`<li><span>${E(snum(p.secs[0].id))} – ${E(snum(p.secs[p.secs.length-1].id))} · ${p.n} madde<small>${E(sizeTxt(sizeOf(kind,key,open,i)))}</small></span><button type="button" class="ftPrCopy" data-v26="view" data-ftk="${kind}P:${i}" onclick="ftCopyBulk('${kind}P:${i}','${E(sid)}',event)">${ICO}<span class="ftL">Parça ${i+1} / ${P.length}</span></button></li>`).join("")}</ol><p>Parçaları sırayla Claude'a verin; yanıtları tek tek ya da birlikte içe aktarabilirsiniz.</p></details>`}
function stvSync(){if(typeof window.ftStateSig==="function"&&window.ftStateSig())STV++}
function bulkCard(sid){stvSync();let I=info(sid);if(!I||!I.secN)return "";let O=BULK_OPEN,A=areaInfo(secArea(sid)),g=I.grpKind==="grup";
 const sub=(n,o)=>O?(o?`${o} madde karar bekliyor`:"karar bekleyen madde yok"):`${n} madde`;
 const SK={sec:["sec",sid],grp:["grp",sid],area:["area",A.area]},szOf=k=>{let x=SK[k];return x?sizeTxt(sizeOf(x[0],x[1],O)):""};
 const item=(k,lab,sb,on)=>`<details class="ftPr ftBulkPr${on?"":" off"}" data-ftk="${k}" data-sid="${E(sid)}"><summary><span class="ftPrH">${E(lab)}<small>${E(sb)}${on&&szOf(k)?" · "+E(szOf(k)):""}</small></span>${on?`<button type="button" class="ftPrCopy" data-v26="view" data-ftk="${k}" onclick="ftCopyBulk('${k}','${E(sid)}',event)" title="Promptu panoya kopyala">${ICO}<span class="ftL">Kopyala</span></button>`:""}</summary><p class="ftPrT"></p></details>`;
 let h=`<section class="gCard ftBulk" data-sid="${E(sid)}"><h3>Claude uygulama promptu — toplu</h3><p class="ftBulkD">Maddelerin tek tek promptları gibi; bu kez bölümün, üst başlığın ya da ana menünün bütün maddelerini tek seferde karara bağlatır. Yanıtı aşağıdan Cortex'e içe aktarabilirsiniz.</p>`
  +`<div class="ftBulkTop">${swBtn(O,`ftBulkOpen('${E(sid)}',event)`,"Yalnız karar verilmemiş maddeler")}</div>`
  +item("sec","Bu bölüm: "+I.sec,sub(I.secN,I.secOpen),O?I.secOpen>0:true);
 if(I.grpSecs>1||I.grpN>I.secN){h+=item("grp",(g?"Üst başlık: ":"Bütün menü: ")+I.grp,`${I.grpSecs} bölüm · ${sub(I.grpN,I.grpOpen)}`,O?I.grpOpen>0:true);if(!g)h+=partList("grp",sid,sid,O)}
 if(g&&A.n>I.grpN){h+=item("area","Ana menü: "+A.name,`${A.groups>1?A.groups+" grup · ":""}${A.secs} bölüm · ${sub(A.n,A.open)}`,O?A.open>0:true);h+=partList("area",A.area,sid,O)}
 return h+`<div class="ftImpRow"><button type="button" class="btn" data-v26="view" onclick="ftImpOpen(event)">Claude yanıtını içe aktar</button><span>Toplu promptun yanıtını yapıştırın; önizleyip seçtiklerinizi uygulayın.</span></div></section>`}
if(typeof guideHtml==="function"){const _gh=guideHtml;guideHtml=function(s){let h=_gh.apply(this,arguments);try{if(s&&s.id){let c=bulkCard(s.id);if(c){let i=h.indexOf('<div class="gBtns">'),j=i<0?-1:h.indexOf("</div></div>",i);if(j>=0)h=h.slice(0,j+12)+c+h.slice(j+12)}}}catch(e){console.error(e)}return h}}
function bulkDeco(fb){let all=document.body.classList.contains("allFields")&&!document.body.classList.contains("singleField");
 let sid=typeof active!=="undefined"?active:"";
 if(all&&sid&&!fb.querySelector(".ftBulk")){let c=bulkCard(sid);if(c){let first=fb.querySelector(".field[data-field-id]");if(first)first.insertAdjacentHTML("beforebegin",c)}}
 fb.querySelectorAll(".ftBulkPr").forEach(d=>{if(!d._ftT){d._ftT=1;d.addEventListener("toggle",()=>{if(d.open)fill(d)})}if(d.open)fill(d)})}
/* ---------- Claude yanıtını içe aktarma (2026-12-15) ----------
   Toplu ve tek madde promptları madde başlığına "· id: …" yazar ve yanıtın sonunda tek bir ```json bloğu ister —
   {"cortex":"kararlar","kararlar":[{"id","secim","ek_aciklama"}]}. Yanıtta birden çok json bloğu varsa (parçaların yanıtları birlikte
   yapıştırılınca) hepsi birleşir. Önizleme madde başına şu an / yeni / durum; "Seçilenleri uygula" değeri yazar, ek açıklamayı seçime
   göre onay bekleyen not ([[?]]), not ya da hiç eklemez. İçerik alanları (genel tablo: kart / satır; kutular) yalnız eklenir — tabloda
   yeni satırlar sona eklenir, kutularda yalnız boş kutular doldurulur — varsayılan işaretsizdir ve her zaman onay bekleyen bir notla
   işaretlenir ("Claude'dan … eklendi — kontrol edin"). 8. menü kayıt alanları (REC), çalışma saatleri, renk paleti, panel envanteri ve
   kaynağı verilmiş türetilen maddeler atlanır. Uygulamadan sonra yeni doğan çelişki / proje kuralı uyarıları listelenir (grAllConflicts
   farkı). Her uygulama state.importLog'a yazılır (en yeni başta, en çok 20; tarih, değişen maddelerin önceki / yeni değeri, eklenen not
   metni) — Proje Kararları JSON'unda saklanır; pencerenin "İçe aktarma geçmişi" bölümünden madde madde ya da toplu geri alınır (madde
   sonradan değiştiyse geri alınmaz). Son değeri hâlâ içe aktarılan değer olan maddenin başlığında "Claude'dan" çipi. "Geri al" (oturumluk)
   son uygulamayı ajan / skill kayıtlarıyla birlikte tamamen geri alır. Test kancaları: window.ftImpParse, ftImpPlan, ftImpApply,
   ftImpUndo, ftImpLogUndo(girişSırası, maddeKimliği?). */
const IMP_SKIP=["hours","palette","panels"];
const isRec=f=>f.type==="records"&&!!(window.REC&&window.REC[f.id]);
const isContent=f=>(f.type==="records"&&Array.isArray(f.columns)&&!isRec(f))||f.type==="accounts";
/* (1) Gerçek yanıtlara dayanıklılık (2026-12-15): JSON önce olduğu gibi, olmazsa onarılarak okunur — // yorumları ve sondaki virgüller
   atılır, tırnaklar düzeltilir, kesik yanıtta son tam maddeye kadar okunur (IMP_CUT). Anahtarlar Türkçe karakterli de olabilir
   (seçim, gerekçe, ek_açıklama, seçenek_açıklaması …); seçenek adındaki "*" (promptta önerilen işareti) ve kimlikteki ters tırnak atılır. */
let IMP_CUT=0;
function jparse(t){try{return JSON.parse(t)}catch(e){}let u=String(t).replace(/^\s*\/\/.*$/gm,"").replace(/,\s*([}\]])/g,"$1");try{return JSON.parse(u)}catch(e){}
 let v=u.replace(/[“”„]/g,'"').replace(/[‘’]/g,"'");try{return JSON.parse(v)}catch(e){}
 for(let w of [u,v]){let k=w.indexOf('"kararlar"');if(k<0)continue;let a=w.indexOf("[",k);if(a<0)continue;let e2=w.length;
  for(let i=0;i<400;i++){e2=w.lastIndexOf("}",e2-1);if(e2<=a)break;let cand=w.slice(0,e2+1).replace(/,\s*$/,"")+"]}";let st=w.lastIndexOf("{",k);if(st<0)break;try{let o=JSON.parse(cand.slice(st));if(o&&Array.isArray(o.kararlar)){IMP_CUT=1;return o}}catch(er){}}}
 return null}
function impBlocks(txt){txt=String(txt||"");IMP_CUT=0;let C=[],re=/(?:```|~~~)\s*(?:jsonc?|JSON)?\s*\n?([\s\S]*?)(?:```|~~~|$)/g,m,out=[];while((m=re.exec(txt))){if(m[1].trim())C.push(m[1]);if(m.index===re.lastIndex)re.lastIndex++}
 C.forEach(c=>{let o=jparse(c);if(o&&(Array.isArray(o.kararlar)||Array.isArray(o)))out.push(o)});if(out.length)return out;
 {let o=jparse(txt.trim());if(o&&(Array.isArray(o.kararlar)||Array.isArray(o)))return [o]}
 let k=txt.lastIndexOf('"kararlar"');if(k>=0){let st=txt.lastIndexOf("{",k);while(st>=0){let d=0,j=st;for(;j<txt.length;j++){let c=txt[j];if(c==="{")d++;else if(c==="}"){d--;if(!d)break}}
  try{let o=JSON.parse(txt.slice(st,j+1));if(o&&Array.isArray(o.kararlar))return [o]}catch(e){}st=txt.lastIndexOf("{",st-1)}}
 return []}
const KMAP={secim:"secim",secimler:"secim",deger:"secim",value:"secim",karar:"secim",gerekce:"gerekce",neden:"gerekce",ek_aciklama:"ek_aciklama",ekaciklama:"ek_aciklama",aciklama:"ek_aciklama",not:"ek_aciklama",secenek_aciklamasi:"secenek_aciklamasi",secenek_aciklamalari:"secenek_aciklamasi",kimlik:"id",madde:"madde",baslik:"madde",numara:"numara"};
const kfold=k=>String(k).toLocaleLowerCase("tr").replace(/[çğıöşü]/g,c=>({ç:"c",ğ:"g",ı:"i",ö:"o",ş:"s",ü:"u"}[c])).replace(/[\s-]+/g,"_");
function nkeys(r){let o={};Object.entries(r).forEach(([k,v])=>{let f=kfold(k),m=KMAP[f]||KMAP[f.replace(/_/g,"")]||f;if(!(m in o))o[m]=v});if(typeof o.id==="string")o.id=o.id.replace(/[`'"]/g,"").trim();return o}
function impParse(txt){let B=impBlocks(txt);if(!B.length)return null;let L=[];B.forEach(o=>{let a=Array.isArray(o)?o:(o.kararlar||o["Kararlar"]);if(Array.isArray(a))L.push(...a.filter(x=>x&&typeof x==="object").map(nkeys))});return L.length?L:null}
const nn=x=>{try{return norm(clean(String(x==null?"":x)))}catch(e){return String(x).toLowerCase().trim()}};
function impField(r){let id=String(r.id||r.kimlik||"").trim();if(id&&FI[id])return FI[id];if(id&&!r.madde)r=Object.assign({},r,{madde:id});
 let num=String(r.numara||r.no||"").trim()||((String(r.madde||r.baslik||"").match(/^\s*(\d+(?:\.\d+)+)/)||[])[1]||"");
 if(num){let N=(window.NAV_NUM&&window.NAV_NUM.fld)||{};let k=Object.keys(N).find(k=>N[k]===num||N[k].replace(/\.$/,"")===num.replace(/\.$/,""));if(k&&FI[k])return FI[k]}
 let lb=nn(String(r.madde||r.baslik||r.label||"").replace(/^\s*\d+(?:\.\d+)*\.?\s*/,""));if(lb){let c=F.filter(f=>nn(f.label)===lb);if(c.length===1)return c[0]}return null}
function impOpt(f,x){let O=optsOf(f);if(x==null)return null;let s=String(x).trim().replace(/^\*+\s*|\s*\*+$/g,""),k=nn(s),k2=nn(s.replace(/\s*\([^)]*\)\s*$/,""));
 return O.find(o=>o.value===s)||O.find(o=>nn(o.value)===k)||O.find(o=>nn(o.label)===k)||O.find(o=>nn(String(o.label).replace(/\s*\([^)]*\)\s*$/,""))===k2)||null}
const bool=x=>{if(typeof x==="boolean")return x;let k=nn(x);return ["evet","true","yes","1","acik"].includes(k)?true:["hayir","false","no","0","kapali"].includes(k)?false:null};
function impRow(f,k){let R=f.rows||[],n=nn(k);return R.find(r=>r.id===k)||R.find(r=>nn(r.id)===n)||R.find(r=>nn(r.label)===n)||null}
function impCol(C,k){C=C||[];let n=nn(k);return C.find(c=>c.id===k)||C.find(c=>nn(c.id)===n)||C.find(c=>nn(c.label)===n)||null}
function cellVal(c,cv){if(cv==null||cv==="")return undefined;if(c.type==="number"){let n=parseFloat(String(cv).replace(",","."));return isNaN(n)?undefined:n}
 if(c.type==="boolean"){let b=bool(cv);return b===null?undefined:b}
 let O=Array.isArray(c.options)?c.options:null,one=y=>{let q=O.find(p=>p.value===y||nn(p.label)===nn(y)||nn(p.value)===nn(y));return q?q.value:undefined};
 if(c.type==="select"&&O)return one(cv);
 if(c.type==="multiselect"&&O){let a=(Array.isArray(cv)?cv:String(cv).split(/\s*[,;]\s*/)).map(one).filter(x=>x!==undefined);return a.length?a:undefined}
 return typeof cv==="object"?undefined:String(cv).trim()||undefined}
function impVal(f,x){let t=f.type,bad=m=>({err:m});
 if(f.derive&&FI[f.derive.from]&&has(FI[f.derive.from]))return bad("türetilen madde — kaynağından gelir");
 if(isRec(f))return bad("İçerik Planlama kaydı — kendi ekranından girin");
 if(IMP_SKIP.includes(t)||(t==="records"&&!Array.isArray(f.columns)))return bad("içe aktarılamayan içerik alanı — elle girin");
 let H=[];try{H=typeof window.grHidden==="function"?window.grHidden(f.id)||[]:[]}catch(e){}
 if(t==="records"){let a=Array.isArray(x)?x:(x&&Array.isArray(x.satirlar)?x.satirlar:null);if(!a)return bad("tablo satırları dizi olmalı: [{\"sütun adı\":değer}]");
  let miss=new Set(),rows=[];a.forEach(r=>{if(!r||typeof r!=="object"||Array.isArray(r))return;let o={};Object.entries(r).forEach(([ck,cv])=>{let c=impCol(f.columns,ck);if(!c){miss.add(ck);return}let v=cellVal(c,cv);if(v!==undefined)o[c.id]=v});if(Object.keys(o).length)rows.push(o)});
  let cur=Array.isArray(state[f.id])?state[f.id]:[],S=new Set(cur.map(r=>JSON.stringify(r))),add=rows.filter(r=>!S.has(JSON.stringify(r)));
  if(!rows.length)return bad("eşleşen satır yok");return {v:cur.concat(add),add:add.length,unit:"satır",warn:[miss.size?"eşleşmeyen sütun: "+[...miss].join(", "):"",add.length<rows.length?`${rows.length-add.length} satır zaten var`:""].filter(Boolean).join(" · ")}}
 if(t==="accounts"){if(!x||typeof x!=="object"||Array.isArray(x))return bad("kutu değerleri nesne olmalı: {\"kutu adı\":\"değer\"}");
  let cur={};try{cur=typeof accVal==="function"?Object.assign({},accVal(f)):Object.assign({},state[f.id]||{})}catch(e){}let v=Object.assign({},cur),miss=[],full=[],n=0;
  Object.entries(x).forEach(([k,y])=>{let s=String(y==null?"":y).trim();if(!s)return;let a=(f.accounts||[]).find(a=>a.k===k)||(f.accounts||[]).find(a=>nn(a.k)===nn(k)||nn(a.label)===nn(k)||nn(String(a.label).split(" — ")[0])===nn(k));
   let key=a?a.k:(nn(k)==="diger"||nn(k)==="diger hesaplar"?"diger":null);if(!key){miss.push(k);return}if(String(cur[key]||"").trim()){if(String(cur[key]).trim()!==s)full.push(a?a.label:"Diğer");return}v[key]=s;n++});
  if(!n)return bad([full.length?"dolu kutulara yazılmaz: "+full.join(", "):"",miss.length?"tanınmayan kutu: "+miss.join(", "):""].filter(Boolean).join(" · ")||"boş");
  return {v,add:n,unit:"kutu",warn:[full.length?"dolu kutular korunur: "+full.join(", "):"",miss.length?"tanınmayan kutu: "+miss.join(", "):""].filter(Boolean).join(" · ")}}
 if(t==="select"){if(Array.isArray(x))x=x[0];let o=impOpt(f,x);if(!o)return bad(`seçenek bulunamadı: “${x}”`);if(H.includes(o.value))return bad(`proje kuralı bu seçeneği yasaklıyor: ${clean(o.label)}`);return {v:o.value}}
 if(t==="multiselect"){let a=Array.isArray(x)?x:String(x==null?"":x).split(/\s*[,;]\s*/).filter(Boolean),v=[],miss=[],hid=[];
  a.forEach(y=>{let o=impOpt(f,y);if(!o)miss.push(y);else if(H.includes(o.value))hid.push(clean(o.label));else if(!v.includes(o.value))v.push(o.value)});
  let ex=v.filter(y=>(optsOf(f).find(o=>o.value===y)||{}).exclusive);if(ex.length&&v.length>1)return bad("tek başına seçilmesi gereken seçenek başkalarıyla birlikte: "+ex.map(y=>clean(lab(f,y))).join(", "));
  if(!v.length)return bad(miss.length?`seçenek bulunamadı: ${miss.join(", ")}`:"seçim yok");
  return {v,warn:[miss.length?`tanınmayan: ${miss.join(", ")}`:"",hid.length?`kuralın yasakladığı atlandı: ${hid.join(", ")}`:""].filter(Boolean).join(" · ")}}
 if(t==="boolean"){let b=bool(x);return b===null?bad(`Evet / Hayır değil: “${x}”`):{v:b}}
 if(t==="number"){let n=null;try{n=window.FT&&window.FT.numParse?window.FT.numParse(x,f.decimals):Number(x)}catch(e){}if(n==null||isNaN(n))n=typeof x==="number"?x:parseFloat(String(x).replace(",","."));
  if(n==null||isNaN(n))return bad(`sayı değil: “${x}”`);let w=(f.min!=null&&n<f.min)||(f.max!=null&&n>f.max)?`aralık dışında (${f.min!=null?f.min:"…"}–${f.max!=null?f.max:"…"})`:"";return {v:n,warn:w}}
 if(t==="matrix"){if(!x||typeof x!=="object"||Array.isArray(x))return bad("tablo değeri nesne olmalı");let out={},miss=[];
  Object.entries(x).forEach(([rk,rv])=>{let r=impRow(f,rk);if(!r){miss.push(rk);return}
   if(f.cols){if(!rv||typeof rv!=="object"){miss.push(rk);return}let o={};Object.entries(rv).forEach(([ck,cv])=>{let c=impCol(f.cols,ck);if(!c){miss.push(rk+"/"+ck);return}let v=cellVal(c,cv);if(v===undefined)miss.push(rk+"/"+ck);else o[c.id]=v});if(Object.keys(o).length)out[r.id]=o}
   else{let o=impOpt(f,rv);if(o)out[r.id]=o.value;else miss.push(rk)}});
  if(!Object.keys(out).length)return bad("tabloda eşleşen satır yok");let cur=state[f.id]&&typeof state[f.id]==="object"?state[f.id]:{};
  let v=Object.assign({},cur);Object.entries(out).forEach(([k,y])=>{v[k]=f.cols?Object.assign({},cur[k]||{},y):y});return {v,warn:miss.length?"eşleşmeyen: "+miss.join(", "):""}}
 if(t==="color"){let s=String(x||"").trim();return /^#?[0-9a-f]{6}$/i.test(s)?{v:"#"+s.replace("#","").toUpperCase()}:bad(`renk değil: “${s}”`)}
 if(x==null||(typeof x==="object"))return bad("metin bekleniyor");let s=String(x).trim();if(!s)return bad("boş");
 if(t==="url"&&typeof URL_RE!=="undefined"&&!URL_RE.test(s))return {v:s,warn:"adres biçimi geçersiz görünüyor"};return {v:s}}
const prim=a=>a.every(x=>x==null||typeof x!=="object");
const same=(a,b)=>Array.isArray(a)&&Array.isArray(b)&&prim(a)&&prim(b)?(a.length===b.length&&a.every(x=>b.includes(x))):JSON.stringify(a)===JSON.stringify(b);
function showV(f,v){if(v==null||v===""||(Array.isArray(v)&&!v.length))return "—";if(f.type==="boolean")return v?"Evet":"Hayır";
 if(f.type==="select")return clean(lab(f,v));if(f.type==="multiselect")return Array.isArray(v)?v.map(x=>clean(lab(f,x))).join(", "):String(v);
 if(f.type==="records"&&Array.isArray(v))return v.length+" satır";
 if(f.type==="accounts"&&typeof v==="object")return Object.entries(v).filter(([k,y])=>String(y||"").trim()).map(([k,y])=>{let a=(f.accounts||[]).find(a=>a.k===k);return (a?String(a.label).split(" — ")[0]:k)+": "+y}).join("; ");
 if(f.type==="matrix"&&typeof v==="object")return Object.entries(v).map(([k,y])=>{let r=(f.rows||[]).find(r=>r.id===k);return (r?r.label:k)+": "+(f.cols?Object.entries(y||{}).map(([c,z])=>{let C=(f.cols||[]).find(q=>q.id===c);return (C?C.label:c)+" "+z}).join(", "):clean(lab(f,y)))}).join("; ");
 return typeof v==="object"?JSON.stringify(v):String(v)}
function impPlan(txt){let L=impParse(txt);if(!L)return null;let seen=new Set();return L.map((r,i)=>{let f=impField(r),it={i,raw:r,note:String(r.ek_aciklama||r.ekAciklama||r.aciklama||"").trim(),why:String(r.gerekce||"").trim()};
 if(!f)return Object.assign(it,{st:"skip",msg:`madde bulunamadı: ${r.id||r.madde||"?"}`});it.f=f;
 if(seen.has(f.id))return Object.assign(it,{st:"skip",msg:"aynı madde ikinci kez"});seen.add(f.id);
 let sx=r.secim!==undefined?r.secim:(r.deger!==undefined?r.deger:r.value);if(sx===undefined)return Object.assign(it,{st:it.note?"note":"skip",msg:it.note?"yalnız ek açıklama":"seçim yok"});
 let x=impVal(f,sx);if(x.err)return Object.assign(it,{st:"skip",msg:x.err});it.v=x.v;it.warn=x.warn||"";it.add=x.add;it.unit=x.unit;
 if((f.type==="select"||f.type==="multiselect")&&r.secenek_aciklamasi&&typeof r.secenek_aciklamasi==="object"){let sel=[].concat(x.v),ox={};Object.entries(r.secenek_aciklamasi).forEach(([k,t])=>{let o=impOpt(f,k),tx=String(t==null?"":t).trim();if(o&&tx&&sel.includes(o.value))ox[o.value]=cut(tx,400)});if(Object.keys(ox).length)it.ox=ox}
 let cur=state[f.id];it.cur=cur;if(isContent(f))it.st=x.add?"content":"same";else if(has(f)&&same(cur,x.v))it.st="same";else it.st=vis(f)?"change":"hidden";return it})}
const NS="\n\n⸻\n\n";
const cKey=c=>(c&&(c.id||""))+"|"+(c&&(c.m||c.msg||c.t||""));
function confl(){try{return typeof window.grAllConflicts==="function"?(window.grAllConflicts()||[]):[]}catch(e){return []}}
function addNote(id,txt){let cur=typeof fnGet==="function"?fnGet(id):"";if(cur.split(NS).some(x=>x.replace(/^\[\[\?\]\]\s*/,"").trim()===txt.replace(/^\[\[\?\]\]\s*/,"").trim()))return "";
 let N=state.fieldNotes&&typeof state.fieldNotes==="object"&&!Array.isArray(state.fieldNotes)?state.fieldNotes:(state.fieldNotes={});N[id]=cur?cur+NS+txt:txt;return txt}
const stamp=()=>{let d=new Date(),p=x=>String(x).padStart(2,"0");return `${d.getFullYear()}-${p(d.getMonth()+1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}`};
const LOG_MAX=20;const logs=()=>Array.isArray(state.importLog)?state.importLog:[];
let IMP_UNDO=null;
function redraw(){try{save()}catch(e){}try{renderConfig()}catch(e){}try{renderRules()}catch(e){}try{renderProgress()}catch(e){}}
const visIds=()=>new Set(F.filter(f=>nav(f)&&vis(f)).map(f=>f.id));
let IMP_OPENED=[];
/* (2) İçe aktarmadan sonra açılan maddeler için devam promptu: önceden gizli, şimdi görünür ve karar verilmemiş maddeler */
function openedPrompt(ids){ids=(ids||IMP_OPENED).filter(k=>FI[k]&&vis(FI[k])&&!has(FI[k]));if(!ids.length)return "";let only=new Set(ids),secs=[];
 ids.forEach(k=>{let s=SI[FI[k].section];if(s&&!secs.includes(s))secs.push(s)});secs.sort((a,b)=>DATA.sections.indexOf(a)-DATA.sections.indexOf(b));
 return build(secs,"son içe aktarmayla açılan (önceki kararlarınız sonucunda görünür olan)",false,null,only)}
window.ftOpenedPrompt=openedPrompt;
window.ftCopyOpened=e=>{if(e){e.preventDefault();e.stopPropagation()}copy(openedPrompt()).then(()=>flash(e&&e.currentTarget,"Kopyalandı ✓"))};
function impApply(plan,noteMode,pick){if(!plan||!requireProject())return null;let v0=visIds();const snap=k=>state[k]===undefined?undefined:JSON.parse(JSON.stringify(state[k]));
 let U={vals:{},keep:{},n0:Object.keys(state)},n=0,nt=0,c0=new Set(confl().map(cKey)),E1={t:stamp(),ch:[]};["fieldNotes","agents","skills","fieldAgents","importLog","optExplain"].forEach(k=>U.keep[k]=snap(k));let oxOn=!(document.getElementById("ftImpX")&&!document.getElementById("ftImpX").checked),nx=0;
 if(pick==null)pick=plan.map((it,k)=>it.st==="change"||it.st==="note"||(it.st==="same"&&(it.note||it.ox))?k:-1).filter(k=>k>=0);
 plan.forEach((it,k)=>{if(!pick.includes(k))return;let f=it.f;if(!f)return;let ch={id:f.id},w=false;if(it.why)ch.why=cut(it.why,300);
  if(it.st==="change"||it.st==="hidden"||it.st==="content"){U.vals[f.id]=state[f.id]===undefined?{u:1}:{v:JSON.parse(JSON.stringify(state[f.id]))};
   ch.p=state[f.id]===undefined?null:JSON.parse(JSON.stringify(state[f.id]));ch.u=state[f.id]===undefined?1:0;ch.v=JSON.parse(JSON.stringify(it.v));state[f.id]=it.v;n++;w=true;try{faAuto(f.id)}catch(e){}}
  let txt="";if(it.st==="content"){txt="[[?]] "+(it.note?it.note+" ":"")+`(Claude'dan ${it.add} ${it.unit} eklendi — kontrol edin.)`}
  else if(it.note&&noteMode!=="none"&&(w||it.st==="same"||it.st==="note"))txt=(noteMode==="pending"?"[[?]] ":"")+it.note;
  if(txt){let a=addNote(f.id,txt);if(a){ch.na=a;nt++;w=true}}
  if(it.ox&&oxOn&&(w||it.st==="same")){let O=state.optExplain&&typeof state.optExplain==="object"&&!Array.isArray(state.optExplain)?state.optExplain:{},m=Object.assign({},O[f.id]||{}),done={};
   Object.entries(it.ox).forEach(([v,t])=>{if(!String(m[v]||"").trim()){m[v]=t;done[v]=t;nx++}});if(Object.keys(done).length){O[f.id]=m;state.optExplain=O;ch.ox=done;w=true}}
  if(w)E1.ch.push(ch)});
 if(E1.ch.length){E1.n=n;E1.nt=nt;if(nx)E1.nx=nx;state.importLog=[E1].concat(logs()).slice(0,LOG_MAX)}
 IMP_UNDO=U;redraw();let after=confl(),nw=after.filter(c=>!c0.has(cKey(c))),gone=[...c0].filter(k=>!after.some(c=>cKey(c)===k)).length;
 IMP_OPENED=[...visIds()].filter(k=>!v0.has(k)&&!has(FI[k]));
 return {n,nt,nx,newC:nw,gone,opened:IMP_OPENED.slice()}}
function impUndo(){let U=IMP_UNDO;if(!U||!requireProject())return false;Object.entries(U.vals).forEach(([id,o])=>{if(o.u)delete state[id];else state[id]=o.v});
 Object.entries(U.keep).forEach(([k,v])=>{if(v===undefined)delete state[k];else state[k]=v});Object.keys(state).forEach(k=>{if(!U.n0.includes(k)&&!(k in U.vals))delete state[k]});IMP_UNDO=null;redraw();return true}
/* kalıcı geçmişten geri alma: değer hâlâ içe aktarılan değerse eskisine döner; eklenen not metni nottan çıkarılır */
function logUndo(ei,id){if(!requireProject())return null;let L=logs(),e=L[ei];if(!e)return null;let done=0,skip=0;
 e.ch.forEach(ch=>{if(id&&ch.id!==id||ch.x)return;let ok=true;if("v" in ch){if(JSON.stringify(state[ch.id])===JSON.stringify(ch.v)){if(ch.u)delete state[ch.id];else state[ch.id]=ch.p}else ok=false}
  if(ok&&ch.na){let cur=typeof fnGet==="function"?fnGet(ch.id):"",parts=cur.split(NS).filter(x=>x.trim()!==ch.na.trim());let N=state.fieldNotes;if(N&&typeof N==="object"){if(parts.length)N[ch.id]=parts.join(NS);else delete N[ch.id];if(!Object.keys(N).length)delete state.fieldNotes}}
  if(ok&&ch.ox){let O=state.optExplain;if(O&&O[ch.id]){Object.entries(ch.ox).forEach(([v,t])=>{if(O[ch.id][v]===t)delete O[ch.id][v]});if(!Object.keys(O[ch.id]).length)delete O[ch.id];if(!Object.keys(O).length)delete state.optExplain}}
  if(ok){ch.x=1;done++}else skip++});
 if(e.ch.every(c=>c.x))L.splice(ei,1);if(L.length)state.importLog=L;else delete state.importLog;redraw();return {done,skip}}
window.ftImpParse=impParse;window.ftImpPlan=impPlan;window.ftImpApply=impApply;window.ftImpUndo=impUndo;window.ftImpLogUndo=logUndo;
/* (3) Önizlemede kural farkı: uygulanınca oluşacak kural metni (state geçici değiştirilip rule() çağrılır, hemen geri konur) */
function ruleNow(f){try{return has(f)?String(rule(f)||"").replace(/\s+/g," ").trim():""}catch(e){return ""}}
function ruleAfter(f,v){let had=Object.prototype.hasOwnProperty.call(state,f.id),old=state[f.id];try{state[f.id]=v;return String(rule(f)||"").replace(/\s+/g," ").trim()}catch(e){return ""}finally{if(had)state[f.id]=old;else delete state[f.id]}}
window.ftRuleAfter=(id,v)=>FI[id]?ruleAfter(FI[id],v):"";
const ST={change:["Değişecek","ok"],hidden:["Koşulu kapalı — kaydedilir","warn"],content:["İçerik — taslak olarak eklenir","warn"],same:["Aynı","same"],note:["Yalnız ek açıklama","same"],skip:["Atlandı","bad"]};
let IMP_PLAN=null;
function logHtml(){let L=logs();if(!L.length)return "";
 return `<details class="ftImpLog"><summary>İçe aktarma geçmişi (${L.length})</summary>${L.map((e,ei)=>{let live=e.ch.filter(c=>!c.x);if(!live.length)return "";
  return `<div class="ftLogE"><div class="ftLogH"><b>${E(e.t)}</b><span>${e.n||0} karar${e.nt?`, ${e.nt} not`:""}${e.nx?`, ${e.nx} seçenek açıklaması`:""}</span><button type="button" class="btn" onclick="ftLogUndo(${ei})">Bu içe aktarmayı geri al</button></div><ul>${live.map(c=>{let f=FI[c.id];if(!f)return "";
   let still=!("v" in c)||JSON.stringify(state[c.id])===JSON.stringify(c.v);
   return `<li><span><b>${E(T(c.id))}</b>${"v" in c?`<small>${E(cut(showV(f,c.u?undefined:c.p),90))} → ${E(cut(showV(f,c.v),90))}</small>`:""}${c.why?`<small>Gerekçe: ${E(cut(c.why,160))}</small>`:""}${c.ox?`<small>Seçenek açıklaması: ${E(cut(Object.entries(c.ox).map(([v,t])=>clean(lab(f,v))+" — "+t).join(" · "),160))}</small>`:""}${c.na?`<small>Not: ${E(cut(c.na.replace(/^\[\[\?\]\]\s*/,""),120))}</small>`:""}${still?"":`<small class="warn">Sonradan değişti — geri alınmaz</small>`}</span>${still?`<button type="button" class="ftLnk" onclick="ftLogUndo(${ei},'${E(c.id)}')">Geri al</button>`:""}<button type="button" class="ftLnk" onclick="ftImpGoField('${E(c.id)}')">Karara git</button></li>`}).join("")}</ul></div>`}).join("")}</details>`}
function impDlg(){let d=document.getElementById("ftImp");if(d)return d;document.body.insertAdjacentHTML("beforeend",`<dialog id="ftImp" class="ftImp" aria-labelledby="ftImpH"><div class="ftImpHead"><h2 id="ftImpH">Claude yanıtını içe aktar</h2><button type="button" class="ftImpX" aria-label="Kapat" onclick="ftImpClose()">✕</button></div>
<p class="ftImpD">Claude'un yanıtını aşağıya yapıştırın (bütün yanıt ya da yalnız sondaki JSON; parçalara bölünmüş promptların yanıtlarını birlikte de yapıştırabilirsiniz). Önizlemede ne değişeceğini görür, seçtiklerinizi uygularsınız; uyguladıktan sonra geri alabilirsiniz.</p>
<textarea id="ftImpT" class="control" rows="7" spellcheck="false" placeholder='… Claude yanıtı …\n\`\`\`json\n{"cortex":"kararlar","kararlar":[{"id":"…","secim":"…","ek_aciklama":"…"}]}\n\`\`\`'></textarea>
<div class="ftImpBar"><button type="button" class="btn dark" onclick="ftImpPreview()">Önizle</button><button type="button" class="btn" onclick="ftImpDir(false)">Klasördeki son yanıtı al</button><label class="btn ftImpFile">Dosyadan yükle<input type="file" id="ftImpF" accept=".md,.markdown,.json,.txt,text/plain,application/json" onchange="ftImpFile(this)"></label><label>Ek açıklamalar <select id="ftImpN" data-native><option value="pending">onay bekleyen not olarak ekle</option><option value="note">not olarak ekle</option><option value="none">ekleme</option></select></label><label class="ftImpChk"><input type="checkbox" id="ftImpX" checked> Seçenek açıklamalarını projeye özel olarak yaz (boşsa)</label></div><div id="ftImpDirR"></div>
<div id="ftImpR" aria-live="polite"></div><div id="ftImpLog"></div></dialog>`);d=document.getElementById("ftImp");d.addEventListener("click",e=>{if(e.target===d)ftImpClose()});return d}
/* (6) Yanıtı dosyadan yükleme (.md / .json / .txt, en çok 5 MB): metin kutusuna yazılır ve önizleme açılır */
window.ftImpFile=inp=>{let f=inp.files&&inp.files[0];if(!f)return;let r=document.getElementById("ftImpR");if(f.size>5*1024*1024){r.innerHTML=`<p class="ftImpErr">Dosya 5 MB'tan büyük.</p>`;inp.value="";return}
 return f.text().then(t=>{document.getElementById("ftImpT").value=t;inp.value="";ftImpPreview()}).catch(()=>{r.innerHTML=`<p class="ftImpErr">Dosya okunamadı.</p>`})};
/* (2) Yanıtı klasörden alma: Claude Code yanıtı cortex-yanit-*.md (.json / .txt) olarak kaydeder; Dashboard › Proje kartındaki klasör
   (window.PD.dir), yoksa seçilen klasör (oturumluk IMP_DIR) taranır; en yenisi yüklenir, birden çoksa liste gösterilir. */
let IMP_DIR=null,IMP_DL=[];
async function dirOk(d,mode){try{let q=await d.queryPermission({mode});if(q!=="granted")q=await d.requestPermission({mode});return q==="granted"}catch(e){return false}}
window.ftImpDir=async other=>{let x=document.getElementById("ftImpDirR"),say=h=>{if(x)x.innerHTML=h};
 if(typeof window.showDirectoryPicker!=="function"){say(`<p class="ftImpErr">Bu tarayıcı klasör okumayı desteklemiyor (Chrome ya da Edge gerekir). “Dosyadan yükle”yi kullanın.</p>`);return}
 let d=other?null:(IMP_DIR||(window.PD&&window.PD.dir)||null);
 if(!d){try{d=await showDirectoryPicker({id:"wpc-yanit",mode:"read"})}catch(e){return}}
 if(!(await dirOk(d,"read"))){say(`<p class="ftImpErr">Klasörü okuma izni verilmedi.</p>`);return}IMP_DIR=d;
 let L=[];try{for await(const [n,h] of d.entries()){if(h&&h.kind==="file"&&/^cortex-yanit.*\.(md|markdown|json|txt)$/i.test(n)){try{let f=await h.getFile();L.push({n,f})}catch(e){}}}}catch(e){say(`<p class="ftImpErr">Klasör okunamadı.</p>`);return}
 L.sort((a,b)=>b.f.lastModified-a.f.lastModified);IMP_DL=L;
 if(!L.length){say(`<p class="ftImpErr">“${E(d.name)}” klasöründe cortex-yanit…md dosyası bulunamadı. Claude Code'dan yanıtı bu adla kaydetmesini isteyin ya da <button type="button" class="ftLnk" onclick="ftImpDir(true)">başka klasör seçin</button>.</p>`);return}
 let t=x=>{try{return new Date(x).toLocaleString("tr-TR",{day:"2-digit",month:"2-digit",year:"numeric",hour:"2-digit",minute:"2-digit"})}catch(e){return ""}};
 say(`<div class="ftImpDirL"><b>“${E(d.name)}” klasöründeki yanıtlar</b> <button type="button" class="ftLnk" onclick="ftImpDir(true)">Başka klasör</button><ul>${L.slice(0,10).map((o,i)=>`<li><span>${E(o.n)}<small>${E(t(o.f.lastModified))}${i===0?" · en yeni":""}</small></span><button type="button" class="ftLnk" onclick="ftImpDirPick(${i})">Yükle</button></li>`).join("")}</ul></div>`);
 if(L.length===1)return ftImpDirPick(0)};
window.ftImpDirPick=i=>{let o=IMP_DL[i];if(!o)return;return o.f.text().then(t=>{document.getElementById("ftImpT").value=t;let x=document.getElementById("ftImpDirR");if(x)x.innerHTML=`<p class="ftImpHint">Yüklendi: ${E(o.n)}</p>`;ftImpPreview()})};
const logDraw=()=>{let x=document.getElementById("ftImpLog");if(x)x.innerHTML=logHtml()};
window.ftImpOpen=e=>{if(e){e.preventDefault();e.stopPropagation()}let d=impDlg();let r=document.getElementById("ftImpR");/* 2026-12-25: son içe aktarmanın sonucu da sonraki açılışta görünmez (geri alma İçe aktarma geçmişinde durur) */r.innerHTML="";logDraw();if(!d.open)d.showModal();setTimeout(()=>document.getElementById("ftImpT").focus(),0)};
window.ftImpClose=()=>{let d=document.getElementById("ftImp");if(d&&d.open)d.close()};
window.ftImpGoField=id=>{let f=FI[id];if(!f)return;ftImpClose();try{goToField(f.section,id)}catch(e){}};
window.ftLogUndo=(ei,id)=>{let r=logUndo(ei,id);logDraw();let x=document.getElementById("ftImpR");if(r&&x)x.innerHTML=`<p class="ftImpDone" role="status">${r.done} madde geri alındı${r.skip?`; ${r.skip} madde sonradan değiştiği için geri alınmadı`:""}.</p>`};
window.ftImpPreview=()=>{let r=document.getElementById("ftImpR"),P=impPlan(document.getElementById("ftImpT").value);IMP_PLAN=P;
 if(!P){r.innerHTML=`<p class="ftImpErr">Yanıtta içe aktarılabilecek JSON bulunamadı. Yanıtın sonundaki <code>\`\`\`json</code> bloğunu da kopyaladığınızdan emin olun; blok yoksa Claude'dan “Cortex'e içe aktarma JSON'unu da yaz” isteyin.</p>`;return}
 let c=k=>P.filter(x=>x.st===k).length;
 r.innerHTML=`${IMP_CUT?`<p class="ftImpErr">Yanıt kesik görünüyor: JSON'un son kısmı eksik, tam okunabilen maddeler listelendi. Eksik maddeler için Claude'dan “JSON'un devamını yaz” isteyin.</p>`:""}<p class="ftImpSum">${P.length} madde: <b>${c("change")}</b> değişecek${c("content")?`, ${c("content")} içerik (taslak)`:""}${c("hidden")?`, ${c("hidden")} koşulu kapalı`:""}${c("same")?`, ${c("same")} aynı`:""}${c("note")?`, ${c("note")} yalnız ek açıklama`:""}${c("skip")?`, <span class="bad">${c("skip")} atlandı</span>`:""}.</p>
<div class="ftImpTW"><table class="ftImpTb"><thead><tr><th scope="col"><span class="ftSr">Seç</span></th><th scope="col">Madde</th><th scope="col">Şu an</th><th scope="col">Yeni</th><th scope="col">Durum</th></tr></thead><tbody>${P.map((it,k)=>{let f=it.f,s=ST[it.st];
  let ok=it.st!=="skip"&&!(it.st==="same"&&!it.note&&!it.ox);
  return `<tr class="st-${it.st}"><td>${ok?`<input type="checkbox" data-k="${k}" ${it.st==="change"||it.st==="note"||(it.st==="same"&&(it.note||it.ox))?"checked":""} aria-label="${E(f?T(f.id):"madde")} uygula">`:""}</td><td><b>${E(f?T(f.id):String(it.raw.id||it.raw.madde||"?"))}</b>${it.why?`<small>Gerekçe: ${E(cut(it.why,160))}</small>`:""}${it.ox?`<small>Seçenek açıklaması: ${E(cut(Object.entries(it.ox).map(([v,t])=>clean(lab(f,v))+" — "+t).join(" · "),200))}</small>`:""}${it.note?`<small>Ek açıklama: ${E(cut(it.note,160))}</small>`:""}</td><td>${f?E(cut(showV(f,it.cur),140)):""}</td><td>${f&&it.v!==undefined?E(cut(it.st==="content"?`+${it.add} ${it.unit} (toplam ${showV(f,it.v)})`:showV(f,it.v),140)):"—"}</td><td><span class="ftImpS ${s[1]}">${s[0]}</span>${it.msg?`<small>${E(it.msg)}</small>`:""}${it.warn?`<small class="warn">${E(it.warn)}</small>`:""}</td></tr>${f&&it.v!==undefined&&(it.st==="change"||it.st==="hidden"||it.st==="content")?(()=>{let a=ruleNow(f),b=ruleAfter(f,it.v);return b&&a!==b?`<tr class="ftRuleR"><td></td><td colspan="4"><details class="ftRuleD"><summary>Oluşacak kural</summary>${a?`<p><b>Şimdi:</b> ${E(cut(a,600))}</p>`:""}<p><b>Sonra:</b> ${E(cut(b,600))}</p></details></td></tr>`:""})():""}`}).join("")}</tbody></table></div>
<div class="ftImpBar"><button type="button" class="btn dark" onclick="ftImpGo()">Seçilenleri uygula</button><span class="ftImpHint">Koşulu kapalı ve içerik satırları önceden işaretli gelmez. İçerik her zaman onay bekleyen bir notla eklenir.</span></div>`};
window.ftImpGo=()=>{if(!IMP_PLAN)return;let pick=[...document.querySelectorAll("#ftImpR input[data-k]:checked")].map(x=>+x.dataset.k);if(!pick.length)return;
 let r=impApply(IMP_PLAN,document.getElementById("ftImpN").value,pick);if(!r)return;IMP_PLAN=null;
 /* 2026-12-23: uygulanan yanıt metin kutusunda kalmasın (pencere tek ve ortaktır; sonraki açılışta boş gelir). Uygulanmamış yapıştırma ve hata durumunda metin korunur. */
 {let t=document.getElementById("ftImpT"),x=document.getElementById("ftImpDirR");if(t)t.value="";if(x&&x.querySelector(".ftImpHint"))x.innerHTML=""}
 let nc=r.newC.slice(0,10).map(c=>{let f=FI[c.id];return `<li><span><b>${E(f?T(c.id):c.id||"")}</b><small>${E(cut(String(c.m||c.msg||""),200))}</small></span>${f?`<button type="button" class="ftLnk" onclick="ftImpGoField('${E(c.id)}')">Karara git</button>`:""}</li>`}).join("");
 document.getElementById("ftImpR").innerHTML=`<p class="ftImpDone" role="status">✓ ${r.n} karar güncellendi${r.nt?`, ${r.nt} not eklendi`:""}${r.nx?`, ${r.nx} seçenek açıklaması yazıldı`:""}${r.gone?`; ${r.gone} uyarı giderildi`:""}.</p>${r.newC.length?`<div class="ftImpNew"><b>Bu içe aktarma ${r.newC.length} yeni uyarı doğurdu</b><ul>${nc}</ul>${r.newC.length>10?`<small>ve ${r.newC.length-10} uyarı daha — üst şeritteki Çelişkiler listesine bakın.</small>`:""}</div>`:`<p class="ftImpHint">Yeni çelişki ya da proje kuralı uyarısı doğmadı.</p>`}${r.opened&&r.opened.length?`<div class="ftImpOpened"><b>Bu içe aktarma ${r.opened.length} yeni madde açtı</b><span>${E(cut(r.opened.map(k=>T(k)).join(", "),300))}</span><div class="ftImpBar"><button type="button" class="ftPrCopy" onclick="ftCopyOpened(event)">${ICO}<span class="ftL">Devam promptunu kopyala</span></button><small>Yalnız açılan maddeleri içerir; yanıtını yine buraya içe aktarın.</small></div></div>`:""}<div class="ftImpBar"><button type="button" class="btn" onclick="ftImpUndoBtn()">Geri al</button><button type="button" class="btn dark" onclick="ftImpClose()">Kapat</button></div>`;logDraw()};
window.ftImpUndoBtn=()=>{let ok=impUndo();document.getElementById("ftImpR").innerHTML=ok?`<p class="ftImpDone" role="status">Son içe aktarma geri alındı.</p>`:"";logDraw()};
/* "Claude'dan" çipi: son değeri hâlâ içe aktarılan değer olan madde */
function aiMap(){let m={};logs().forEach(e=>e.ch.forEach(c=>{if(!c.x&&"v" in c&&!m[c.id])m[c.id]={t:e.t,v:c.v,why:c.why||""}}));return m}
/* ---------- Ana menü dashboard'u (#areaDash) — sağ sütunda .ftAreaBox (fieldBox dışında; kilit dinleyicisi yok) ---------- */
window.ftCopyArea=(a,k,e)=>{if(e){e.preventDefault();e.stopPropagation()}let b=e&&e.currentTarget;copy(areaPrompt(a,BULK_OPEN,k==null?null:k)).then(()=>flash(b,"Kopyalandı ✓"))};
window.ftAreaOpenSw=e=>{if(e){e.preventDefault();e.stopPropagation()}BULK_OPEN=!BULK_OPEN;document.querySelectorAll(".ftAreaBox").forEach(x=>x.dataset.sig="");areaDeco();document.querySelectorAll(".ftBulk").forEach(c=>{let h=bulkCard(c.dataset.sid);if(h)c.outerHTML=h});let s=document.querySelector(".ftAreaBox .ftOpenSw");if(s)s.focus()};
function areaBox(a){let A=areaInfo(a);if(!A.n)return "";const q=x=>E(JSON.stringify(x));let O=BULK_OPEN,cnt=O?A.open:A.n,P=areaParts(a,O);
 const btn=(k,lab)=>`<button type="button" class="ftPrCopy" onclick="ftCopyArea(${q(a)},${k==null?"null":k},event)">${ICO}<span class="ftL">${E(lab)}</span></button>`;
 return `<div class="ovBox ftAreaBox" data-area="${E(a)}"><b class="k">CLAUDE UYGULAMA PROMPTU — ANA MENÜ</b><span>${E(A.name)}: ${A.groups>1?A.groups+" grup, ":""}${A.secs} bölüm, ${A.n} madde${A.open?` · ${A.open} karar bekliyor`:" · hepsi verildi"}. Bütün maddeleri tek seferde karara bağlatır.</span>
${A.open&&A.open<A.n||O?swBtn(O,"ftAreaOpenSw(event)","Yalnız karar verilmemişler"):""}
${cnt?`<small class="ftSz">Tümü: ${E(sizeTxt(sizeOf("area",a,O)))}</small>`:""}
<div class="ftAreaBtns">${cnt?btn(null,(O?"Verilmemişleri":"Tümünü")+` kopyala (${cnt})`):"<small>Karar bekleyen madde yok.</small>"}<button type="button" class="btn ftImpBtn" onclick="ftImpOpen(event)">Yanıtı içe aktar</button></div>
${P.length>1?`<details class="ftParts"><summary>Parçalara böl — ${P.length} parça${cnt>PART_MAX*2?" (önerilir)":""}</summary><ol>${P.map(p=>`<li><span>${E(p.from)} – ${E(p.to)} · ${p.n} madde<small>${E(sizeTxt(sizeOf("area",a,O,p.k)))}</small></span>${btn(p.k,`Parça ${p.k+1} / ${P.length}`)}</li>`).join("")}</ol></details>`:""}
<details class="ftPr ftAreaPr"><summary><span class="ftPrH">Önizle</span></summary><p class="ftPrT"></p></details></div>`}
function areaDeco(){let ad=document.getElementById("areaDash"),st=typeof adState==="function"?adState():null;if(!ad||ad.hidden||!st||!st.on)return;
 let side=ad.querySelector(".ovSide");if(!side)return;stvSync();let a=st.area,old=side.querySelector(".ftAreaBox"),A=areaInfo(a),sig=a+"|"+A.n+"|"+A.open+"|"+BULK_OPEN+"|"+(typeof window.ftStateSig==="function"?STV:Math.floor(STV/20));
 if(old&&old.dataset.sig===sig)return;if(old)old.remove();let h=areaBox(a);if(!h)return;
 let first=side.querySelector(".ovBox");if(first)first.insertAdjacentHTML("beforebegin",h);else side.insertAdjacentHTML("beforeend",h);
 let n=side.querySelector(".ftAreaBox");n.dataset.sig=sig;let d=n.querySelector(".ftAreaPr");d.addEventListener("toggle",()=>{if(d.open)d.querySelector(".ftPrT").textContent=areaPrompt(a,BULK_OPEN)})}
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
const prBox=(id,open)=>`<details class="ftPr"${open?" open":""} data-ft="${E(id)}"><summary><span class="ftPrH">Claude uygulama promptu</span><button type="button" class="ftPrCopy" data-v26="view" data-ft="${E(id)}" onclick="ftCopyPrompt('${E(id)}',event)" title="Promptu panoya kopyala">${ICO}<span class="ftL">Kopyala</span></button><button type="button" class="ftPrCopy ftPrImp" data-v26="view" onclick="ftImpOpen(event)" title="Claude'un yanıtını içe aktar">Yanıtı içe aktar</button></summary><p class="ftPrT"></p></details>`;
function deco(){let fb=document.getElementById("fieldBox");if(!fb)return;let single=document.body.classList.contains("singleField"),AI=aiMap();
 try{bulkDeco(fb)}catch(e){console.error(e)}
 fb.querySelectorAll(".field[data-field-id]").forEach(el=>{let id=el.dataset.fieldId,f=FI[id];if(!f)return;let h=el.querySelector(":scope>h2");
  if(h){let b=h.querySelector(":scope>.ftCopy");if(!b){let ref=h.querySelector(":scope>.icWait,:scope>.rvChk,:scope>.wiBtn");if(ref)ref.insertAdjacentHTML("beforebegin",cpBtn(id));else h.insertAdjacentHTML("beforeend",cpBtn(id))}
   else{let tt="Başlığı kopyala: "+T(id);if(b.title!==tt){b.title=tt;b.setAttribute("aria-label",tt)}}}
  let p=el.querySelector(".ftPr");
  let as=el.querySelector(":scope>.v26Aside"),box=as||el,fa=box.querySelector(":scope>.fAgents"),ru=box.querySelector(":scope>.rule");
  if(!p){if(fa)fa.insertAdjacentHTML("afterend",prBox(id,single));else if(ru)ru.insertAdjacentHTML("beforebegin",prBox(id,single));else box.insertAdjacentHTML("beforeend",prBox(id,single));p=el.querySelector(".ftPr")}
  else if(fa&&p.parentElement===box&&p.previousElementSibling!==fa)fa.after(p);
  if(p){let t=p.querySelector(".ftPrT"),txt=prompt(id);if(t&&t.textContent!==txt)t.textContent=txt}
  if(h){let m=AI[id],live=m&&JSON.stringify(state[id])===JSON.stringify(m.v),c=h.querySelector(":scope>.ftFromAi");if(live&&!c){let b=h.querySelector(":scope>.ftCopy");let x='<span class="ftFromAi" title="Bu karar '+E(m.t)+' tarihinde Claude yanıtından içe aktarıldı'+(m.why?'. Gerekçe: '+E(cut(m.why,200)):'')+'. İçe aktarma geçmişinden geri alınabilir.">Claude\'dan</span>';if(b)b.insertAdjacentHTML("afterend",x);else h.insertAdjacentHTML("beforeend",x)}else if(!live&&c)c.remove()}})}
let R=0;const later=()=>{if(!R)R=requestAnimationFrame(()=>{R=0;try{deco()}catch(e){console.error(e)}})};window.ftSync=()=>deco();
["renderProgress","renderRules","renderSideNav"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){if(n==="renderProgress"&&(typeof window.ftStateSig!=="function"||window.ftStateSig()))STV++;let r=o.apply(this,arguments);later();laterA();return r}});
let RA=0;const laterA=()=>{if(!RA)RA=requestAnimationFrame(()=>{RA=0;try{areaDeco()}catch(e){console.error(e)}})};
function attach(){let fb=document.getElementById("fieldBox");if(fb)new MutationObserver(later).observe(fb,{childList:true,subtree:true});later();
 let ad=document.getElementById("areaDash");if(ad)new MutationObserver(laterA).observe(ad,{childList:true});laterA()}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",attach);else attach();
})();
