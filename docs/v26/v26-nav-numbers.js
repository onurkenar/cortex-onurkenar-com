/* Menü numaralandırması (2026-11-11, kullanıcı istekleri: "her bir maddeyi 1. / 1.1 / 1.1.1 şeklinde numaralandır" ve aynı gün
   "numaralandırma ana kategoriden başlamalı: 3. Pazarlama › 3.1. Strateji › 3.1.1 Pazarlama Planı ve Hedefler › 3.1.1.1 Plan
   Dönemi; numaralandırılacak menüler: Ortak Bilgiler, Kararlar, Pazarlama, SEO Denetimi, Google, Meta").
   Ana menü numarası modül şeridi sırasıdır (MT_NUM; şeritte Kararlar'ın kimliği "config"): 1 Ortak Bilgiler, 2 Kararlar, 3 Pazarlama, 4 SEO Denetimi, 5 Google,
   6 Meta, 7 Yapay Zekâ (2026-11-12), 8 Kreatif Tasarım, 9 Rakipler, 10 Satış, 11 LinkedIn, 12 Yıllık İçerik & Reklam Planı,
   13 İçerik Planlama (2026-12-15'ten beri; önce 8. menüydü). Gruplu alanda (Kararlar, Pazarlama) ana menü › grup › bölüm › karar = "3." › "3.1." › "3.1.1" › "3.1.1.1";
   tek gruplu alanda (grup başlığı gizli) ana menü › bölüm › karar = "6." › "6.1." › "6.1.1". İlk iki seviye noktayla biter
   (kullanıcının örneği). Numara: modül şeridi etiketi, sol menünün başlık şeridi (.areaBand; Kararlar'da şerit yoktu, eklenir),
   grup başlığı (.ngT), bölüm (.menuTitle), karar (.subText), sayfadaki bölüm ve karar başlıkları (titleNumber) ve ≤ 900 px çekmecedeki alt menü düğmeleri. Yalnız görünen öğeler
   sayılır (koşullu karar açılınca sonrakiler kayar). Yalnız görünüm: kurallar, prompt ve bölüm kodları (00–120) değişmez.
   renderSideNav sarmalanır (V26 sarmalayıcısından sonra). Kaynak docs/v26/v26-nav-numbers.js → docs/v26/menu_numara_ekle.py */
(function(){
const MT_NUM={brief:"00",common:1,products:2,project:3,marketing:4,audit:5,google:6,meta:7,ai:8,creative:9,rivals:10,sales:11,linkedin:12,dataplan:13,plan:14,report:15};
window.MT_NUM=MT_NUM;
const fmt=p=>p.join(".")+(p.length<=2?".":""),NUM={sec:{},fld:{}};
function setNum(el,n){if(!el)return;let x=el.querySelector(":scope>.navNum");if(!n){if(x)x.remove();return}if(!x){x=document.createElement("span");x.className="navNum";el.prepend(x)}if(x.textContent!==n)x.textContent=n}
function navNumber(){if(typeof sideNav==="undefined"||!sideNav)return;NUM.sec={};NUM.fld={};
 // başlık şeridi: Kararlar'da yoksa ekle, hepsinde ana menü numarası
 let ca=typeof curArea==="function"?curArea():"project";
 if(ca==="project"&&!sideNav.querySelector(":scope>.areaBand")){let d=document.createElement("div"),b=document.createElement("b");d.className="areaBand nnBand";b.textContent="Kararlar";d.appendChild(b);sideNav.prepend(d)}
 let band=sideNav.querySelector(":scope>.areaBand b");if(band&&MT_NUM[ca])setNum(band,MT_NUM[ca]+".");
 const by={};sideNav.querySelectorAll(".navGroup").forEach(g=>{const a=g.dataset.area||"";(by[a]=by[a]||[]).push(g)});
 Object.entries(by).forEach(([a,gs])=>{const A=MT_NUM[a];if(!A)return;const three=gs.length>1,
   /* 2026-12-15: tek bölümlü 00. Proje — kararlar 00.1 … 00.10, bölüm satırı numarasız */ flat=a==="brief"&&gs.reduce((k,g)=>k+[...g.children].filter(x=>x.classList.contains("menuSection")).length,0)===1;
  gs.forEach((g,gi)=>{const gp=three?[A,gi+1]:[A];if(three)setNum(g.querySelector(".ngHead .ngT"),fmt(gp));
   [...g.children].filter(x=>x.classList.contains("menuSection")).forEach((sec,si)=>{const sp=flat?gp:gp.concat(si+1);
    setNum(sec.querySelector(".menuParent .menuTitle"),flat?"":fmt(sp));if(sec.dataset.section)NUM.sec[sec.dataset.section]=fmt(sp);
    sec.querySelectorAll(".submenu>.subItem").forEach((b,di)=>{const n=flat?A+"."+(di+1):fmt(sp.concat(di+1));setNum(b.querySelector(".subText")||b,n);if(b.dataset.fid)NUM.fld[b.dataset.fid]=n})})})});titleNumber()}
/* Başlıklar (2026-11-11, kullanıcı isteği: "numaralandırmayı başlıkta da gösterelim fakat json dosyada mükerrerlik olmasın"):
   bölüm başlığı h1#title ve karar başlıkları .field[data-field-id]>h2 menüdeki numarayı ayrı bir span.navNum olarak alır;
   veri, etiket ve kayıt değişmez — JSON / kurallar / prompt numara içermez. Menüde olmayan alan (ör. Proje Adı) numarasız. */
function titleNumber(){if(typeof title!=="undefined"&&title&&typeof active!=="undefined")setNum(title,NUM.sec[active]);
 if(typeof fieldBox!=="undefined"&&fieldBox)fieldBox.querySelectorAll(".field[data-field-id]>h2").forEach(h=>setNum(h,NUM.fld[h.parentElement.dataset.fieldId]))}
/* Ana menü sırası (2026-12-15, kullanıcı kararı: İçerik Planlama Yıllık İçerik & Reklam Planı'ndan sonra 13. menü;
   Dışa Aktar ondan sonra). Şerit ve ≤ 900 px çekmece düğmelerini MT_NUM sırasına dizer; düğmeleri ekleyen betikler
   farklı zamanlarda çalıştığı için her ilerleme güncellemesinde denetlenir, sıra doğruysa DOM'a dokunulmaz. */
const AO_RAIL=["creative","rivals","sales","linkedin","dataplan","plan","report","dlx"],AO_SIDE=["sideCreativeBtn","sideRivalsBtn","sideSalesBtn","sideLinkedinBtn","sideDataplanBtn","sidePlanBtn","sideReportBtn","sideDlBtn"];
function aoSort(els){els=els.filter(Boolean);if(els.length<2)return;const p=els[0].parentNode;if(!p||els.some(e=>e.parentNode!==p))return;
 const cur=[...p.children].filter(e=>els.includes(e));if(cur.every((e,i)=>e===els[i]))return;
 const mk=document.createComment("ao");p.insertBefore(mk,cur[0]);els.forEach(e=>p.insertBefore(e,mk));mk.remove()}
function areaOrder(){const r=document.getElementById("modRail");if(r)aoSort(AO_RAIL.map(m=>r.querySelector(':scope>[data-mod="'+m+'"]')));aoSort(AO_SIDE.map(id=>document.getElementById(id)))}
window.areaOrder=areaOrder;
function railNumber(){areaOrder();document.querySelectorAll("#modRail .mrBtn[data-mod]").forEach(b=>{let n=MT_NUM[b.dataset.mod==="config"?"project":b.dataset.mod],l=b.querySelector(":scope>span");if(n&&l)setNum(l,n+".")});
 [["sideBriefBtn","brief"],["sideCommonBtn","common"],["sideProductsBtn","products"],["sideMkPlanBtn","marketing"],["sideAuditBtn","audit"],["sideGoogleBtn","google"],["sideMetaBtn","meta"],["sideAiBtn","ai"],["sidePlanBtn","plan"],["sideCreativeBtn","creative"],["sideRivalsBtn","rivals"],["sideSalesBtn","sales"],["sideLinkedinBtn","linkedin"],["sideDataplanBtn","dataplan"],["sideReportBtn","report"]].forEach(([id,a])=>{let b=document.getElementById(id);if(!b||b.querySelector(".navNum"))return;let t=b.firstChild,m=t&&t.nodeType===3&&t.nodeValue.match(/^([^A-Za-zÇĞİÖŞÜçğıöşü]+)(.*)$/s),x=document.createElement("span");x.className="navNum";x.textContent=MT_NUM[a]+".";if(m){t.nodeValue=m[2];b.insertBefore(document.createTextNode(m[1]),t);b.insertBefore(x,t)}else b.prepend(x)})}
/* Modül şeridinde ilerleme (2026-11-12, kullanıcı isteği: "her bir ana kategoride kaç maddenin kaçı yapıldı yaz, örnek
   1/27 - %4"): numaralı her ana menünün etiketinin altında verilen / toplam karar ve yüzde. Hesap üst şeritteki ilerlemeyle
   aynı (renderProgress gibi: görünen ve menüde yer alan kararlar — shown + navF + AREA, Math.round); bütün kararlar verilince yeşil. renderProgress her
   değişiklikte çalıştığı için onun sarmalayıcısında güncellenir. Yalnız görünüm. */
const railF=a=>F.filter(f=>shown(f)&&navF(f)&&AREA(SI[f.section])===a);
function railProgress(){areaOrder();if(typeof navF!=="function")return;document.querySelectorAll("#modRail .mrBtn[data-mod]").forEach(b=>{const a=b.dataset.mod==="config"?"project":b.dataset.mod;if(!MT_NUM[a])return;
 const V=railF(a),n=V.filter(isset).length,N=V.length,p=N?Math.round(n/N*100):0,t=`${n}/${N} - %${p}`;
 let x=b.querySelector(":scope>.mrProg");if(!x){x=document.createElement("span");x.className="mrProg";b.appendChild(x)}
 if(x.textContent!==t)x.textContent=t;x.classList.toggle("done",N>0&&n===N);b.title=b.querySelector(":scope>span").textContent.replace(/^\d+\.\s*/,"")+" — "+n+"/"+N+" karar verildi (%"+p+")"})}
window.navNumber=navNumber;window.NAV_NUM=NUM;
const _rsn=renderSideNav;renderSideNav=function(){const r=_rsn.apply(this,arguments);navNumber();return r};
const _rf=renderFields;renderFields=function(){const r=_rf.apply(this,arguments);titleNumber();return r};
if(typeof refreshField==="function"){const _rfx=refreshField;refreshField=function(){const r=_rfx.apply(this,arguments);titleNumber();return r}}
if(typeof renderProgress==="function"){const _rp=renderProgress;renderProgress=function(){const r=_rp.apply(this,arguments);try{railProgress()}catch(e){console.error("railProgress",e)}return r}}
/* Numarayla arama (2026-11-13, kullanıcı isteği: "madde numarası ile arama yapılabilsin"): menü aramasına "2.11.3.1" yazılınca
   o karar, "2.11.3" ya da "2.11" yazılınca o bölüm / grubun bütün kararları listelenir (numara ya da ondan başlayan alt numara;
   sondaki nokta önemsiz). Numara ile kelime birlikte yazılabilir ("2.11 yedek"). Noktasız tek sayı ("4") hem numara hem metin
   olarak aranır (ör. "Google Analytics 4"). Numaralar menüde görünen numaralardır (span.navNum). Enter tam eşleşen kararı ya da
   bölümü açar. Kelime araması eskisiyle aynı (norm + hit); sideSearchInput.oninput bu işlevle değiştirilir. */
const NQ=/^\d+(\.\d+)*\.?$/,nS=x=>String(x||"").replace(/\.$/,""),
 numOf=el=>{let x=el&&el.querySelector(":scope>.navNum");return x?nS(x.textContent):""},
 nHit=(n,t)=>{n=nS(n);t=nS(t);return !!n&&(n===t||n.startsWith(t+"."))},
 tokOk=(t,h,n)=>NQ.test(t)?(nHit(n,t)||(!/\./.test(t)&&hit(h,norm(t)))):hit(h,norm(t));
function sideSearch(){
 let raw=sideSearchInput.value.trim(),toks=raw.split(/\s+/).filter(t=>norm(t)||NQ.test(t)),q=toks.length;
 sideNav.querySelectorAll(".menuSection").forEach(sec=>{
  let parent=sec.querySelector(".menuParent"),subs=[...sec.querySelectorAll(".subItem")];
  if(!q){sec.style.display="";sec.classList.toggle("open",sec.dataset.section===openSection);subs.forEach(x=>x.style.display="");return}
  let sn=numOf(parent&&parent.querySelector(".menuTitle")),ok=(h,n)=>toks.every(t=>tokOk(t,h,n)),
   pm=ok(parent?.dataset.search||"",sn),sm=x=>ok(x.dataset.search||"",numOf(x.querySelector(".subText"))),m=subs.filter(sm);
  sec.style.display=(pm||m.length)?"":"none";sec.classList.toggle("open",!!(pm||m.length));
  subs.forEach(x=>x.style.display=(pm||m.includes(x))?"flex":"none")});
 let ca=curArea();sideNav.classList.toggle("searching",!!q);sideNav.querySelectorAll(".navGroup").forEach(g=>{g.hidden=!q&&g.dataset.area!==ca;g.style.display=[...g.querySelectorAll(".menuSection")].some(x=>x.style.display!=="none")?"":"none"})}
if(typeof sideSearchInput!=="undefined"&&sideSearchInput){sideSearchInput.oninput=sideSearch;
 sideSearchInput.placeholder="Menüde ara ya da numara yaz… (⌘K)";
 sideSearchInput.addEventListener("keydown",e=>{if(e.key!=="Enter")return;let t=sideSearchInput.value.trim();if(!NQ.test(t))return;t=nS(t);
  let it=[...sideNav.querySelectorAll(".subItem")].find(x=>numOf(x.querySelector(".subText"))===t);
  if(it){e.preventDefault();it.click();return}
  let sec=[...sideNav.querySelectorAll(".menuParent")].find(x=>numOf(x.querySelector(".menuTitle"))===t);if(sec){e.preventDefault();sec.click()}})}
window.navNumSearch=sideSearch;
railNumber();navNumber();railProgress();
{const ao=()=>setTimeout(()=>{areaOrder();railNumber()},0);if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",ao);else ao();window.addEventListener("load",ao)}
})();
