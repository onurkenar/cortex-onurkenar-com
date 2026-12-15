/* 4. SEO › İlgili kararlar (2026-12-15, kullanıcı isteği: "ilgili kararlar kartı da ekle").
   SEO ile ilişkili ama kendi menüsünde kalan kararlar (Analitik, Çok Dillilik › hreflang, Google › Search Console,
   Rakipler › SEO'da Rakip Karşılaştırması) taşınmaz; SEO menüsünde kartla gösterilir — karar tek yerde kalır.
   - Kurulum bölümlerinde (rehber ve "Tüm kararlar"): ocRefBox sarmalanır, bölüme göre ilgili gruplar (SEC_REL).
   - SEO dashboard'unda (#areaDash, alan "audit"): sağ sütunun sonuna dört grubun tamamı.
   Satır: menü numarası, karar adı, yeri, değeri (ocVal), "Karara git →" (goToField; koşulu kapalı karar bölüm görünümüne düşer).
   Yalnız görünüm: kurallar, prompt, dışa aktarım ve kayıt değişmez.
   Kaynak docs/v26/v26-seo-related.{js,css} → docs/v26/seo_ilgili_ekle.py */
(function(){
if(window.SEO_REL_ON)return;window.SEO_REL_ON=1;
const REL=[
 {k:"hreflang",t:"Çok Dillilik › hreflang",why:"Dil ve bölge sürümlerinin arama motorlarına bildirilmesi; sitenin dil yapısına bağlı olduğu için Çok Dillilik bölümünde.",ids:()=>["hreflang_method","hreflang_rules","hreflang_codes"]},
 {k:"gsc",t:"Google › Search Console",why:"Site doğrulama, site haritası gönderimi, dizine ekleme ve arama performansı; Google hesaplarıyla birlikte kurulur.",ids:()=>secIds("gg_gsc")},
 {k:"microsoft",t:"Yapay Zekâ › Microsoft Copilot ve Bing",why:"Copilot görünürlüğü, AI Performance raporu, Bing Places ve Microsoft Merchant Center; Yapay Zekâ menüsünde. Bing Webmaster doğrulaması, site haritası ve IndexNow'un tek kaynağı SEO › Arama Motorları › Bing (Microsoft) bölümüdür; Yapay Zekâ'da yalnız AI Performance raporu izlenir.",ids:()=>["yz_microsoft"]},
 {k:"cms",t:"Kararlar › CMS Yönetim Paneli",why:"Adres (URL) yapısı ve SEO alanlarının panelden nasıl yönetileceği; kanonik adres, site haritası ve robots kurallarının uygulandığı yer.",ids:()=>["cms_content_rules","cms_seo_plugin"]},
 {k:"domain",t:"Kararlar › Alan Adı & DNS",why:"Sitenin tek esas adresi (www'li ya da www'siz); kanonik adreslerin ve 301 yönlendirmelerinin temeli.",ids:()=>["domain_www"]},
 {k:"perf",t:"Kararlar › Performans & Hizmet Seviyesi",why:"Core Web Vitals hedefi ve Lighthouse kalite kapısı; sayfa deneyimi yayın öncesi SEO kalite kapısıyla birlikte denetlenir.",ids:()=>["cwv","lighthouse","lighthouse_thresholds"]},
 {k:"analytics",t:"Kararlar › Analitik",why:"Organik trafiğin ve dönüşümlerin ölçümü; sitenin genel ölçüm kararı.",ids:()=>secIds("analytics")},
 {k:"rivals",t:"Rakipler › SEO'da Rakip Karşılaştırması",why:"SEO'da karşılaştırılacak rakipler ve ölçütler; rakip listesine bağlı.",ids:()=>secIds("rv_seo")},
 {k:"geoai",t:"Yapay Zekâ › AI Arama (GEO / AIO)",why:"GEO / AIO standardı, llms.txt ve llms.txt içeriği; yapay zekâ görünürlüğünün diğer kararlarıyla birlikte olsun diye 2026-12-15'ten beri Yapay Zekâ menüsünde. robots.txt Standardı SEO'da kalır.",ids:()=>secIds("geo")},
 {k:"aibots",t:"Yapay Zekâ › Yapay Zekâ Tarayıcıları & İçerik İzinleri",why:"Yapay zekâ arama ve eğitim botlarına izinler ve teknik uygulaması; AI Arama (GEO / AIO) kararlarının robots.txt ve sunucu tarafı.",ids:()=>secIds("yz_crawlers")},
 {k:"blog",t:"Pazarlama › Blog Yazı Standardı",why:"Blog yazılarında meta alan ve başlık ölçüleri, blog adresi ve yazı blokları; içerik SEO kurallarının blogda uygulandığı yer.",ids:()=>["mk_blog_limits","mk_blog_path","mk_blog_blocks"]},
 {k:"plan",t:"Yıllık İçerik & Reklam Planı › SEO içerik planı",why:"Kelime fırsatları, rakip içerik açığı, içerik budama ve bağlantı planı; yıllık içerik planının ayarları olduğu için o menüde.",ids:()=>["vp_kw","vp_gap","vp_prune","vp_links"].flatMap(secIds)},
 /* Arama Motorları bölümlerine özel gruplar (sec:1 — yalnız bölümde; dashboard'da tekrar etmez) */
 {k:"engrec",sec:1,t:"Hedef motorlara göre öneri alan kararlar",why:"Hedef Arama Motorları seçimi bu kararlara öneri verir: robots.txt'te motor tarayıcıları, site haritası gönderimi ve IndexNow, harita ve yerel dizin kayıtları, SEO Denetimi kapsamı.",ids:()=>["robots_policy","sitemap_policy","local_listings","au_engines"]},
 {k:"bingx",sec:1,t:"Bing ve Microsoft'a bağlı diğer seçimler",why:"Microsoft Clarity (Analitik), Bing Places (Yerel SEO), Microsoft Ads (Reklam Kanalları), Bing doğrulama değeri ve IndexNow anahtarı (Hesap ve Etiket Kimlikleri); kendi kararlarında kalır.",ids:()=>["analytics_tool","local_listings","mk_ads_channels","mk_ids"]},
 {k:"yandexx",sec:1,t:"Yandex'e bağlı diğer seçimler",why:"Yandex Metrica (Analitik), Yandex İşletme (Yerel SEO), Yandex doğrulama değeri ve IndexNow anahtarı (Hesap ve Etiket Kimlikleri); kendi kararlarında kalır.",ids:()=>["analytics_tool","local_listings","mk_ids"]},
 {k:"otherx",sec:1,t:"Naver, Baidu ve Seznam'a bağlı diğer seçimler",why:"Motor tarayıcılarına robots.txt erişimi, Seznam doğrulama değeri ve IndexNow anahtarı (Hesap ve Etiket Kimlikleri).",ids:()=>["robots_policy","mk_ids"]}];
const SEC_REL={seo:["hreflang","gsc","cms","domain","perf","geoai","aibots"],se_scope:["engrec"],se_bing:["microsoft","bingx"],se_yandex:["yandexx"],se_other:["otherx"],seo_content:["blog","geoai"],au_geo:["geoai","aibots"],schema:["gsc"],local:["gsc"],mk_st_scope:["rivals"],mk_st_setup:["gsc","analytics"],mk_st_rank:["rivals"],mk_st_research:["rivals"],mk_st_report:["gsc","analytics"]};
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function secIds(sid){return (typeof F!=="undefined"?F:DATA.fields).filter(f=>f.section===sid).map(f=>f.id)}
function num(id){try{return typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){return ""}}
function vis(f){try{return shown(f)}catch(e){return true}}
function row(f){let s=SI[f.section]||{},n=num(f.id),on=vis(f),v="";try{v=on?ocVal(f):'<span class="ocEmpty">Koşulu kapalı</span>'}catch(e){v=""}
 return `<div class="ocRow"><dt>${n?`<span class="srNum">${esc(n)}</span> `:""}${esc(f.label)}<small>${esc((AREA_LB[AREA(s)]||"Kararlar")+" › "+(s.name||""))}</small></dt><dd>${v}</dd><button type="button" class="linkBtn" onclick="goToField('${esc(f.section)}','${esc(f.id)}')">Karara git →</button></div>`}
function group(g){let L=g.ids().map(id=>FI[id]).filter(Boolean);if(!L.length)return "";
 return `<div class="srGrp"><h4>${esc(g.t)}</h4><p class="srWhy">${esc(g.why)}</p><dl class="ocList">${L.map(row).join("")}</dl></div>`}
function card(keys,dash){let G=REL.filter(g=>keys.includes(g.k)).map(group).filter(Boolean);if(!G.length)return "";
 return `<section class="gCard ocRef seoRel${dash?" seoRelDash":""}"><h3>İlgili kararlar</h3><p>SEO'yu etkileyen ama kendi menüsünde verilen kararlar. Burada yalnız gösterilir; değiştirmek için “Karara git” bağlantısını kullanın.</p>${G.join("")}</section>`}
window.seoRelCard=s=>{let k=s&&SEC_REL[s.id];return k?card(k,false):""};
window.seoRelDash=()=>card(REL.filter(g=>!g.sec).map(g=>g.k),true);
if(typeof ocRefBox==="function"){const _orb=ocRefBox;ocRefBox=function(s){let h=_orb.apply(this,arguments);try{if(s&&AREA(s)==="audit")h+=window.seoRelCard(s)}catch(e){}return h}}
/* dashboard: #areaDash yeniden çizildikçe sağ sütuna ekle */
function put(){let ad=document.getElementById("areaDash"),st=typeof adState==="function"?adState():null;if(!ad||ad.hidden||!st||!st.on||st.area!=="audit")return;
 let side=ad.querySelector(".ovSide");if(!side)return;let h=window.seoRelDash(),old=side.querySelector(".seoRelWrap"),sig=String(h.length)+"|"+h.slice(-80);
 if(old){if(old.dataset.sig===sig)return;old.remove()}if(!h)return;side.insertAdjacentHTML("beforeend",`<div class="seoRelWrap">${h}</div>`);let n=side.querySelector(".seoRelWrap");if(n)n.dataset.sig=sig}
let busy=0;const obs=()=>{if(busy)return;busy=1;requestAnimationFrame(()=>{busy=0;try{put()}catch(e){}})};
function attach(){let el=document.getElementById("areaDash");if(el&&!el.dataset.seoRel){el.dataset.seoRel="1";new MutationObserver(obs).observe(el,{childList:true})}obs()}
window.seoRelPut=put;
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",attach);else setTimeout(attach,0);
})();
