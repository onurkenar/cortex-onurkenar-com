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
      Ardından bağlam: madde açıklaması, proje özeti, bağlı kararlar ve ortak bilgiler (menü numarası + şu anki değer), seçenek
      listesi (≤ 24 seçenekte açıklamalı), Cortex'in kararlara göre önerisi, şu anki değer. Tek karar görünümünde açık, diğerlerinde
      kapalı başlar; "Kopyala" kutu kapalıyken de çalışır.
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
/* Seçenek listesi: kısa listede açıklamalı, uzun listede yalnız ad */
function optLines(f){let O=optsOf(f);if(!O.length)return [];let long=O.length>24;
 return O.map(o=>{let d=long?"":cut(String(oDesc(o)||o.scenario||"").replace(/\s+/g," ").trim(),110);
  return `- ${clean(o.label)}${/\(önerilen\)/.test(o.label||"")?" [önerilen]":""}${o.exclusive?" [tek başına seçilir]":""}${d?` — ${d}`:""}`})}
function how(f){let t=f.type,n=optsOf(f).length;
 if(t==="select")return {act:"aşağıdaki seçeneklerden bu projeye en uygun olanı seç",out:"Seçim: <tek seçenek adı>"};
 if(t==="multiselect")return {act:"aşağıdaki seçeneklerden bu projeye uygun olanları seç (gerekmeyenleri bilerek dışarıda bırak)",out:"Seçim: <seçenek adları, virgülle>"};
 if(t==="boolean")return {act:"bu maddenin bu projede Evet mi Hayır mı olması gerektiğine karar ver",out:"Seçim: Evet / Hayır"};
 if(t==="number")return {act:`bu madde için bu projeye uygun sayıyı belirle${f.unit?` (birim: ${f.unit})`:""}${f.min!=null||f.max!=null?` — izin verilen aralık ${f.min!=null?f.min:"…"}–${f.max!=null?f.max:"…"}`:""}${f.default!=null?`, Cortex'in önerisi ${f.default}`:""}`,out:"Değer: <sayı>"};
 if(t==="matrix")return {act:f.cols?"tablonun her satırı için sütunlardaki değerleri belirle":"tablonun her satırı için en uygun seçeneği belirle",out:"Tablo: <satır: değer> satır satır"};
 if(t==="records"||t==="accounts"||t==="hours"||t==="palette"||t==="panels")return {act:"bu maddeye girilecek içeriği bu proje için hazırla (bilmediğin gerçek veriyi uydurma, yerine <doldurulacak> yaz)",out:"İçerik: <satır satır, Cortex'e girileceği biçimde>"};
 if(t==="color")return {act:"bu madde için marka ve kullanıma uygun rengi öner",out:"Değer: <#RRGGBB>"};
 if(t==="font")return {act:"bu madde için uygun yazı tipini öner (Türkçe karakter desteği şart)",out:"Değer: <yazı tipi adı>"};
 if(t==="url")return {act:"bu maddeye girilecek adresi belirle (bilmiyorsan uydurma, nasıl bulunacağını yaz)",out:"Değer: <adres>"};
 return {act:`bu maddeye yazılacak metni bu proje için hazırla${f.words?` (yaklaşık ${f.words} kelime)`:""}`,out:"Metin: <alana yapıştırılacak metin>"}}
function ctxLine(id){let g=FI[id];if(!g)return "";let v=valTxt(g);return `- ${T(id)}: ${v||(vis(g)?"henüz karar verilmedi":"şu an görünmüyor (koşulu kapalı)")}`}
function prompt(id){let f=FI[id];if(!f)return "";let t=`“${T(id)}”`,h=how(f),v=valTxt(f),D=deps(f),R=refs(f).slice(0,6),rec=recVals(f),out=[];
 let s=sec(f),where=[(typeof AREA_LB!=="undefined"&&AREA_LB[area(f)])||"",s&&s.name].filter(Boolean).join(" › ");
 out.push(`Cortex'teki ${t} maddesi${where?` (${where})`:""} için ${h.act}; her seçimin ya da yazdığın her ifadenin nedenini, aşağıdaki proje bilgilerine ve bağlı kararlara dayanarak açıkla.`+
  ` Bağlı kararlardan henüz verilmemiş olan varsa onun için de gerekçeli bir öneri yap; ${v?"mevcut kararı değerlendir, değişmesi gerekiyorsa nedeniyle söyle, ":""}emin olamadığın noktayı bana soru olarak sor.`+
  ` Yanıtı şu başlıklarla ver: ${h.out} · Gerekçe (her seçim için bir cümle) · Ek açıklama (Cortex'teki “Ek açıklama” kutusuna yapıştırılacak 1–3 cümle) · Oluşacak kural (Claude Code'un uygulayacağı tek cümlelik kural).`);
 let P=["project_name","project_type","business_model","sector","operating_region","project_summary"].filter(k=>FI[k]&&k!==id&&has(FI[k]));
 let L=[];if(f.explanation)L.push(`Madde açıklaması: ${cut(String(f.explanation).replace(/\s+/g," "),280)}`);
 if(P.length)L.push("Proje:\n"+P.map(k=>`- ${FI[k].label}: ${valTxt(FI[k])}`).join("\n"));
 if(D.length)L.push("Bağlı kararlar:\n"+D.slice(0,8).map(ctxLine).join("\n")+(D.length>8?`\n- (ve ${D.length-8} bağlı karar daha)`:""));
 if(R.length)L.push("Bölümün kullandığı ortak bilgiler:\n"+R.map(ctxLine).join("\n"));
 let O=optLines(f);if(O.length)L.push(`Seçenekler (${O.length}):\n`+O.join("\n"));
 if(f.type==="matrix"){if(f.rows)L.push("Satırlar: "+f.rows.map(r=>r.label).join(", "));if(f.cols)L.push("Sütunlar: "+f.cols.map(c=>c.label+(c.unit?` (${c.unit})`:"")).join(", "))}
 if(Array.isArray(f.columns))L.push("Sütunlar: "+f.columns.map(c=>c.label).join(", "));
 if(Array.isArray(f.accounts))L.push("Kutular: "+f.accounts.map(a=>a.label).join(", "));
 if(f.placeholder&&!O.length)L.push(`Örnek biçim: ${cut(String(f.placeholder).replace(/\s+/g," "),200)}`);
 if(rec.length)L.push(`Cortex'in kararlarınıza göre önerisi: ${rec.join(", ")}`);
 L.push(`Şu anki değer: ${v||"henüz karar verilmedi"}`);
 return out.join("")+"\n\n"+L.join("\n\n")}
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
 fb.querySelectorAll(".field[data-field-id]").forEach(el=>{let id=el.dataset.fieldId,f=FI[id];if(!f)return;let h=el.querySelector(":scope>h2");
  if(h){let b=h.querySelector(":scope>.ftCopy");if(!b){let ref=h.querySelector(":scope>.icWait,:scope>.rvChk,:scope>.wiBtn");if(ref)ref.insertAdjacentHTML("beforebegin",cpBtn(id));else h.insertAdjacentHTML("beforeend",cpBtn(id))}
   else{let tt="Başlığı kopyala: "+T(id);if(b.title!==tt){b.title=tt;b.setAttribute("aria-label",tt)}}}
  let p=el.querySelector(".ftPr");
  if(!p){let as=el.querySelector(":scope>.v26Aside");if(as)as.insertAdjacentHTML("beforeend",prBox(id,single));
   else{let ref=el.querySelector(":scope>.rule")||el.querySelector(":scope>.fAgents");if(ref)ref.insertAdjacentHTML("afterend",prBox(id,single));else el.insertAdjacentHTML("beforeend",prBox(id,single))}
   p=el.querySelector(".ftPr")}
  if(p){let t=p.querySelector(".ftPrT"),txt=prompt(id);if(t&&t.textContent!==txt)t.textContent=txt}})}
let R=0;const later=()=>{if(!R)R=requestAnimationFrame(()=>{R=0;try{deco()}catch(e){console.error(e)}})};window.ftSync=()=>deco();
["renderProgress","renderRules","renderSideNav"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});
function attach(){let fb=document.getElementById("fieldBox");if(fb)new MutationObserver(later).observe(fb,{childList:true,subtree:true});later()}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",attach);else attach();
})();
