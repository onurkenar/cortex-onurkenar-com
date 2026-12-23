/* 7. Yapay Zekâ › İlgili kararlar (2026-12-15, kullanıcı isteği: "7. Yapay Zekâ maddesinin dışında kalan yapay zeka ile ilgili
   madde var mı?" → önerilen yol: taşımadan "İlgili kararlar" kartı). v26-google-related.js'in eşi.
   Yapay zekâ ile ilgili ama kendi menüsünde kalan kararlar (GEO / AIO, llms.txt, robots.txt, yapay zekâ sağlayıcısı ve veri kuralları,
   AI sohbet modülleri, yapay zekâ içerik / görsel / video kuralları, denetim ve görünürlük takibi, plan kayıtları) taşınmaz;
   7. Yapay Zekâ'da kartla gösterilir.
   - Yapay Zekâ bölümlerinde (rehber ve "Tüm kararlar"): ocRefBox sarmalanır, bölüme göre ilgili gruplar (SEC_REL).
   - Yapay Zekâ dashboard'unda (#areaDash, alan "ai"): sağ sütunun sonuna bütün gruplar.
   Yalnız görünüm: kurallar, prompt, dışa aktarım ve kayıt değişmez. Görünüm sınıfları v26-seo-related.css'ten.
   Kaynak docs/v26/v26-ai-related.js → docs/v26/ai_ilgili_ekle.py */
(function(){
if(window.AI_REL_ON)return;window.AI_REL_ON=1;
const REL=[
 {k:"robots",t:"SEO › Teknik SEO › robots.txt Standardı",why:"robots.txt dosyasının genel kuralları (özel alanlar, parametreler, site haritası, test ortamı); sitenin teknik SEO kararı olduğu için SEO menüsünde. Yapay zekâ botlarına ilişkin satırlar bu menüdeki Yapay Zekâ Tarayıcıları & İçerik İzinleri kararından alınır.",ids:()=>["robots_policy"]},
 {k:"seotext",t:"SEO › İçerik & Semantik SEO",why:"Yapay zekâ ile üretilen meta açıklamaların ve içeriğin insan tarafından gözden geçirilmesi; SEO içerik kurallarının parçası.",ids:()=>["meta_desc_rules","semantic_rules"]},
 {k:"audit",t:"SEO › Denetim ve SEO Araçları",why:"Denetimde yapay zekâ aramaları ve AI görünürlük kontrolleri, test sorguları, yapay zekâ aramasında görünürlük takibi ve Claude'un SEO aracı verisine erişimi; SEO menüsünde.",ids:()=>["au_engines","au_geo_checks","au_geo_queries","mk_st_ai_vis","mk_st_mcp"]},
 {k:"tech",t:"Kararlar › Yapay zekâ sağlayıcısı, veri kuralları ve kodlama",why:"Sitedeki yapay zekâ özelliklerinin sağlayıcısı (OpenAI, Anthropic, Workers AI …), yapay zekâya gönderilecek veri kuralları, Cloudflare Workers AI / AI Gateway ve Claude ile kod yazma kuralları; teknik mimari kararı olduğu için Kararlar'da.",ids:()=>["ai_provider","ai_data_policy","cf_products","ai_coding_rules"]},
 {k:"modules",t:"Kararlar › AI sohbet ve sohbet botu modülleri",why:"Sitede AI sohbet modülü, yönetim panelindeki karşılığı, sohbet botundan gelen talep ve satış fırsatları ile panelden yapay zekâ taslağıyla paylaşım; sitedeki yapay zekâ asistanı bunlara göre kurulur.",ids:()=>["modules_extra","cms_modules","crm_lead_sources","tk_channels","sp_publishing"]},
 {k:"design",t:"Kreatif Tasarım › Tasarım stili",why:"Ana sayfa / site tasarım stili ve destekleyici tasarım yaklaşımlarındaki AI-Native / Generative (Yapay Zekâ Yerlisi) seçeneği: arayüzün yapay zekâ ürünü gibi görünmesi (sohbet / komut alanı, üretken öğeler). Sitedeki yapay zekâ asistanının görünümü buna göre kurulur; tasarım kararı olduğu için Kreatif Tasarım › Web Sitesi Tasarımı'nda.",ids:()=>["page_design_style","secondary_design_styles"]},
 {k:"content",t:"Pazarlama ve Satış › Yapay zekâ ile metin ve dinleme",why:"Blog yazılarında yapay zekâ kullanımı, marka dinlemede yapay zekâ yanıtları, ilan metninin yapay zekâ özetine uygunluğu ve soğuk erişimde yapay zekâ destekli taslak; ilgili menülerde.",ids:()=>["mk_ai_content","mk_listen_sources","mk_hepsiemlak","si_personalization"]},
 {k:"creative",t:"Kreatif Tasarım › Yapay zekâ ile görsel, video ve ses",why:"Yapay zekâ ile üretilen görsel, video ve seslendirmenin kullanımı ve etiketlenmesi, stok / yapay zekâ görsel kuralı ve stil promptu; marka çizgisine bağlı olduğu için Kreatif Tasarım'da (kurumsal görsel dili Kararlar'da).",ids:()=>["brand_imagery","mk_visual_source","mk_visual_meta","mk_video_voice","mk_video_ai","kt_stock_ai","kt_outputs"]},
 {k:"plan",t:"Yıllık İçerik & Reklam Planı › Yapay zekâ kayıtları",why:"Plan verisinde Bing AI Performance ve yapay zekâ görünürlük aracı, yapay zekâ yanıtlarında görünürlük fırsatları ve yapay zekâ destekli kreatif / karakter etiketleme kuralları; plan dosyasına aktarıldıkları için planlama menüsünde.",ids:()=>["vp_sources","vp_kw_types","vp_cr_ai","vp_aw_creative"]}];
const SEC_REL={yz_scope:["robots","tech","modules"],yz_chatgpt:["audit"],yz_ads:["creative","plan"],yz_shop:["modules"],yz_platforms:["audit"],geo:["robots","seotext","audit"],yz_crawlers:["robots","audit"],yz_assistant:["modules","tech","design"],yz_monitor:["audit","content","plan"],yz_report:["robots","tech","modules","design","creative"]};
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function num(id){try{return typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){return ""}}
function vis(f){try{return shown(f)}catch(e){return true}}
function row(f){let s=SI[f.section]||{},n=num(f.id),on=vis(f),v="";try{v=on?ocVal(f):'<span class="ocEmpty">Koşulu kapalı</span>'}catch(e){v=""}
 return `<div class="ocRow"><dt>${n?`<span class="srNum">${esc(n)}</span> `:""}${esc(f.label)}<small>${esc((AREA_LB[AREA(s)]||"Kararlar")+" › "+(s.name||""))}</small></dt><dd>${v}</dd><button type="button" class="linkBtn" onclick="goToField('${esc(f.section)}','${esc(f.id)}')">Karara git →</button></div>`}
function group(g){let L=g.ids().map(id=>FI[id]).filter(Boolean);if(!L.length)return "";
 return `<div class="srGrp"><h4>${esc(g.t)}</h4><p class="srWhy">${esc(g.why)}</p><dl class="ocList">${L.map(row).join("")}</dl></div>`}
function card(keys,dash){let G=REL.filter(g=>keys.includes(g.k)).map(group).filter(Boolean);if(!G.length)return "";
 return `<section class="gCard ocRef seoRel aiRel${dash?" seoRelDash":""}"><h3>İlgili kararlar</h3><p>Yapay zekâyı ilgilendiren ama kendi menüsünde verilen kararlar. Burada yalnız gösterilir; değiştirmek için “Karara git” bağlantısını kullanın.</p>${G.join("")}</section>`}
window.aiRelCard=s=>{let k=s&&SEC_REL[s.id];return k?card(k,false):""};
window.aiRelDash=()=>card(REL.map(g=>g.k),true);
if(typeof ocRefBox==="function"){const _orb=ocRefBox;ocRefBox=function(s){let h=_orb.apply(this,arguments);try{if(s&&AREA(s)==="ai")h+=window.aiRelCard(s)}catch(e){}return h}}
/* dashboard: #areaDash yeniden çizildikçe sağ sütuna ekle */
function put(){let ad=document.getElementById("areaDash"),st=typeof adState==="function"?adState():null;if(!ad||ad.hidden||!st||!st.on||st.area!=="ai")return;
 let side=ad.querySelector(".ovSide");if(!side)return;let h=window.aiRelDash(),old=side.querySelector(".aiRelWrap"),sig=String(h.length)+"|"+h.slice(-80);
 if(old){if(old.dataset.sig===sig)return;old.remove()}if(!h)return;side.insertAdjacentHTML("beforeend",`<div class="seoRelWrap aiRelWrap">${h}</div>`);let n=side.querySelector(".aiRelWrap");if(n)n.dataset.sig=sig}
let busy=0;const obs=()=>{if(busy)return;busy=1;requestAnimationFrame(()=>{busy=0;try{put()}catch(e){}})};
function attach(){let el=document.getElementById("areaDash");if(el&&!el.dataset.aiRel){el.dataset.aiRel="1";new MutationObserver(obs).observe(el,{childList:true})}obs()}
window.aiRelPut=put;
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",attach);else setTimeout(attach,0);
})();
