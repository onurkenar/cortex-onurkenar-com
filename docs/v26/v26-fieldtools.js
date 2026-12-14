/* Karar başlığı araçları ve Claude uygulama promptu (2026-12-14, kullanıcı isteği: "sonra kontrol et'i sağa yasla, başlığı kopyalayacak
   ikon ekle — başlığı “1.2.9 Harita Bağlantısı” şeklinde kopyalamalı; ek olarak her madde için 2–3 cümleden oluşan Claude uygulama
   promptu hazırla (kolay kopyalanabilir), ör. “2.4.4.3 Lead Kaynakları maddesindeki seçenekleri projenin xyz maddesindeki kararlara
   bağlı olarak hazırla”").
   1) Başlık: etiketin hemen arkasına "Başlığı kopyala" düğmesi (.ftCopy) — panoya "<menü numarası> <etiket>" yazar; "Sonra kontrol et"
      (.rvChk) ve "Bu nedir?" başlığın sağına yaslanır (CSS).
   2) Her kararda katlanır "Claude uygulama promptu" kutusu (.ftPr): kararın verisinden üretilen 2–3 cümle — kararın kendisi (verilmişse
      değeriyle uygula, verilmemişse seçenekleri değerlendir / içeriği hazırla), bağlı olduğu kararlar (görünme koşulu, öneri kaynağı,
      türetme, seçenek / satır kaynağı) ve bölümün Ortak Bilgiler bağlantıları menü numaralarıyla, sonda teslim / rapor cümlesi.
      Tek karar görünümünde açık, diğerlerinde kapalı başlar; "Kopyala" kutu kapalıyken de çalışır.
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
const TXT={text:1,textarea:1,url:1,font:1,color:1,number:1,accounts:1,hours:1,records:1,palette:1,panels:1};
function prompt(id){let f=FI[id];if(!f)return "";let t=`“${T(id)}”`,a=area(f),done=has(f),v=valTxt(f),text=!!TXT[f.type],out=[];
 if(f.derive&&!done){out.push(`${t} maddesi başka bir karardan türetiliyor; önce kaynak kararı netleştir, sonra bu maddenin değerini projeye uygula.`)}
 else if(a==="audit")out.push(done?`${t} maddesinde seçilen denetim kapsamını${v?` (${v})`:""} canlı sitede uygula ve bulguları kanıtıyla listele.`:`${t} maddesinin seçeneklerini sitenin durumuna göre değerlendir ve denetimde hangilerinin yapılması gerektiğini gerekçesiyle öner.`);
 else if(done)out.push(`${t} maddesinde verilen kararı${v?` (${v})`:""} projede uygula.`);
 else out.push(text?`${t} maddesinin içeriğini bu proje için hazırla ve doldurulacak değeri öner.`:`${t} maddesindeki seçenekleri değerlendir ve bu projeye en uygun olanı gerekçesiyle öner.`);
 let D=deps(f).map(T),R=refs(f).slice(0,4).map(T);
 if(D.length){let more=D.length>4?` (ve ${D.length-4} bağlı karar daha)`:"";out.push(`Bunu yaparken projenin ${list(D.slice(0,4))}${more} ${D.length>1?"maddelerindeki":"maddesindeki"} kararlara bağlı kal${R.length?`; ayrıca ${list(R)} bilgilerini kullan`:""}.`)}
 else if(R.length)out.push(`Bunu yaparken ${list(R)} bilgilerini kullan ve projedeki diğer kararlarla çelişme.`);
 else out.push(`Bunu yaparken CLAUDE-TALIMATLARI.md'deki ilgili kurala uy ve projedeki diğer kararlarla çelişme.`);
 out.push(done&&a!=="audit"?`Bitince değişen dosyaları ve nasıl doğruladığını kısaca raporla.`:`Henüz kod yazma; önerini kısa gerekçesiyle ve gerekirse bana sorulacak soruyla birlikte ver.`);
 return out.join(" ")}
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
