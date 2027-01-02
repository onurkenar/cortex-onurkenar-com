/* 5. Google › İlgili kararlar (2026-12-15, kullanıcı isteği: "google ile ilgili tüm maddeleri "5. Google" başlığı altında topla,
   ADS, Analytic, Tag Manager vb. başlıklar şeklinde kategorize et"). v26-meta-related.js'in eşi.
   Google ile ilgili ama kendi menüsünde kalan kararlar (Analitik, Onay Modu, Google ile giriş / reCAPTCHA / Google Cloud seçimleri,
   Yerel SEO ve SEO araçları, reklam kanalları ve dönüşümler, YouTube, Gemini, kimlikler, rakip takibi, plan kayıtları,
   İçerik Planlama › Ölçüm kayıtları — 2026-12-15 eki)
   taşınmaz; 5. Google'da kartla gösterilir.
   - Google bölümlerinde (rehber ve "Tüm kararlar"): ocRefBox sarmalanır, bölüme göre ilgili gruplar (SEC_REL).
   - Google dashboard'unda (#areaDash, alan "google"): sağ sütunun sonuna bütün gruplar.
   Yalnız görünüm: kurallar, prompt, dışa aktarım ve kayıt değişmez. Görünüm sınıfları v26-seo-related.css'ten.
   Kaynak docs/v26/v26-google-related.{js,css} → docs/v26/google_ilgili_ekle.py */
(function(){
if(window.GOOGLE_REL_ON)return;window.GOOGLE_REL_ON=1;
const REL=[
 {k:"olcum",t:"Kararlar › Analitik",why:"Sitenin analitik aracı (GA4, Tag Manager, Search Console …), ana ölçüm aracı, panellerde ve mobil uygulamada ölçüm; teknik mimari kararı olduğu için Kararlar'da.",ids:()=>["analytics_tool","analytics_primary","analytics_panel_policy","tenant_analytics","mobile_analytics"]},
 {k:"consent",t:"Kararlar › Gizlilik › Çerez ve Onay Modu",why:"Çerez yönetim platformu, Google Consent Mode v2 ve onay modlarıyla eşitleme; KVKK / GDPR kararlarıyla birlikte Gizlilik bölümünde.",ids:()=>["cookie_manager","consent_mode","consent_categories","cookie_behavior"]},
 {k:"perf",t:"Kararlar › Performans › Core Web Vitals",why:"AdSense reklamlarının sayfa hızına ve düzen kaymasına etkisi; Core Web Vitals hedefleri ve sayısal performans hedefleri Kararlar › Performans & Test'te.",ids:()=>["cwv","cwv_targets"]},
 {k:"cloud",t:"Kararlar › Google ile giriş, reCAPTCHA ve Google Cloud seçimleri",why:"Google ile giriş, reCAPTCHA, Google Cloud barındırma / DNS / CDN / KMS, Vertex AI ve Google Takvim / Meet izinleri; Google Cloud projesinin API ve OAuth kararları bunlara göre verilir.",ids:()=>["member_login_methods","member_social","turnstile_security","deploy_platform","dns_provider","cdn_provider","kms_provider","ai_provider","cs_video","meeting_oauth_scopes"]},
 {k:"seo",t:"SEO › Hedef Arama Motorları, Yapısal Veri ve Yerel SEO",why:"Hedef arama motoru olarak Google, yapısal verinin Search Console ile izlenmesi, Google İşletme Profili ve yerel kayıtlar; SEO menüsünde (Arama Motorları ve Kurulum).",ids:()=>["seo_engines","schema_ops","gbp","gbp_timing","local_listings"]},
 {k:"seotools",t:"SEO › SEO Araçları",why:"SEO araçlarının Search Console / GA4 / Looker Studio bağlantıları, site doğrulaması, raporlamada esas alınan araç, Search Console sorgularıyla kelime araştırması ve tarama bulgularının karşılaştırılması.",ids:()=>["mk_st_verify","mk_st_integrations","mk_st_primary","mk_st_kw_source","mk_st_kw","mk_st_audit_flow","mk_st_report_set"]},
 {k:"audit",t:"SEO › Denetim",why:"Denetimde hedef arama motoru, Search Console / GA4 / İşletme Profili erişimi ve bunlara dayanan kontroller (dizine ekleme ve tarama istatistikleri, geliştirme raporları ve Discover, İşletme Profili, Search Console verisi ve dönemi).",ids:()=>["au_engines","au_access","au_crawl_checks","au_serp_checks","au_intl_checks","au_data_checks","au_period"]},
 {k:"ads",t:"Pazarlama › Reklam ve Ölçüm",why:"Reklam kanalları (Google Ads seçimi Ads kararlarını açar), dönüşüm olayları (GA4 ve Ads dönüşümleri bunlardan kurulur) ve ölçülecek veriler; Pazarlama'da.",ids:()=>["mk_ads_channels","mk_conversions","mk_measure_scope"]},
 {k:"yt",t:"Pazarlama › Sosyal Medya › YouTube ve İşletme Profili gönderileri",why:"YouTube'da ürün listeleme ve YouTube Alışveriş (Merchant Center'a bağlanır), mecra seçimleri ve panelden YouTube / İşletme Profili paylaşımı.",ids:()=>["mk_platforms","mk_yt_listing","mk_yt_shop_setup","sp_platforms"]},
 {k:"ai",t:"Yapay Zekâ › Google AI Mode / Gemini",why:"Ele alınacak yapay zekâ başlıklarında Google AI Mode / Gemini, Google-Extended ve görünürlük, Merchant Center üzerinden yapay zekâ alışveriş kanalları ve denetimde Google AI özelliklerine uygunluk; Yapay Zekâ ve SEO menülerinde.",ids:()=>["yz_services","yz_google","yz_shop_channels","au_geo_checks"]},
 {k:"ids",t:"Ortak Bilgiler › Dijital Hesaplar",why:"YouTube ve İşletme Profili adresleri ile Google kimlikleri (Tag Manager, GA4, Search Console, Ads müşteri ve dönüşüm kimliği, Merchant Center); bütün menüler buradan okur.",ids:()=>["mk_accounts","mk_ids"]},
 {k:"rivals",t:"Rakipler › Rakip Analizi ve Reklam Takibi",why:"Rakiplerin Google Ads reklamları (Google Reklam Şeffaflık Merkezi), kontrol sıklığı, açık artırma metrikleri ve İşletme Profili şube bilgisi; rakip listesine bağlı olduğu için Rakipler'de.",ids:()=>["mk_comp_data","mk_comp_ads_log","mk_gads_rival","mk_gads_rival_freq"]},
 {k:"creative",t:"Kreatif Tasarım › YouTube ve Google görüntülü reklamları",why:"YouTube videosu ve küçük resmi, Google görüntülü reklam bannerları; Google Ads öğeleri bu kreatiflerden hazırlanır, üretim kuralları Kreatif Tasarım'da.",ids:()=>["kt_formats","kt_cover"]},
 {k:"plan",t:"Yıllık plan ve İçerik Planlama › Google reklamları",why:"Plana girecek Google kanalları, yıllık Google reklam planı (arama, rakip hedeflemesi, Performance Max, ücretli-organik dengesi), Performans Planlayıcı tahmini, YouTube ve Demand Gen erişim reklamları, Conversion Lift ve Brand Lift, İşletme Profili ve YouTube yayın planı ile Google Ads kampanya kayıtları; plan dosyasına aktarıldıkları için planlama menülerinde.",ids:()=>["vp_channels"].concat(secIds("vp_google"),["vp_forecast_basis","vp_aw_platforms","vp_lift_tests","vp_aw_lift","vp_gbp_freq","vp_gbp_plan","vp_yt_freq","vp_yt_plan"],secIds("ip_gads"))},
 {k:"vpdata",t:"Yıllık plan › Google verisi ve ölçüm",why:"Planın dayandığı Search Console, GA4 ve Google Ads verisi, veri kalite kontrolleri, Search Console bağlantı takibi ve dönüşümün tek doğru kaynağı (GA4 anahtar etkinlikleri); Yıllık İçerik & Reklam Planı'nda.",ids:()=>["vp_sources","vp_quality","vp_link_tracking","vp_conv_source"]},
 {k:"olcplan",t:"İçerik Planlama › Ölçüm kayıtları",why:"Dönüşüm olaylarının GA4, Tag Manager ve Google Ads'teki adları, kampanya bağlantılarının UTM etiketleri ve rapor takvimi (Looker Studio / GA4 raporları); dönemin ölçüm kayıtları plan dosyasına aktarıldığı için İçerik Planlama › Ölçüm'de.",ids:()=>["ip_ms_events","ip_ms_utm","ip_ms_reports"]}];
const SEC_REL={gg_scope:["ids","olcum"],gg_cloud:["cloud"],gg_consent:["consent"],gg_gtm:["olcum","consent","olcplan"],gg_ga4:["olcum","ads","olcplan","vpdata"],gg_looker:["olcum","seotools","olcplan","vpdata"],gg_gsc:["seo","seotools","audit","vpdata"],gg_gbp:["seo","yt"],gg_ads:["ads","rivals","plan","olcplan"],mk_gads:["ads","rivals","creative","plan","yt"],gg_mc:["yt","ai"],gg_adsense_acc:["ids","ads"],gg_adsense_units:["perf","olcum"],gg_adsense_cons:["consent","olcum"]};
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function secIds(sid){return (typeof F!=="undefined"?F:DATA.fields).filter(f=>f.section===sid).map(f=>f.id)}
function num(id){try{return typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){return ""}}
function vis(f){try{return shown(f)}catch(e){return true}}
function row(f){let s=SI[f.section]||{},n=num(f.id),on=vis(f),v="";try{v=on?ocVal(f):'<span class="ocEmpty">Koşulu kapalı</span>'}catch(e){v=""}
 return `<div class="ocRow"><dt>${n?`<span class="srNum">${esc(n)}</span> `:""}${esc(f.label)}<small>${esc((AREA_LB[AREA(s)]||"Kararlar")+" › "+(s.name||""))}</small></dt><dd>${v}</dd><button type="button" class="linkBtn" onclick="goToField('${esc(f.section)}','${esc(f.id)}')">Karara git →</button></div>`}
function group(g){let L=g.ids().map(id=>FI[id]).filter(Boolean);if(!L.length)return "";
 return `<div class="srGrp"><h4>${esc(g.t)}</h4><p class="srWhy">${esc(g.why)}</p><dl class="ocList">${L.map(row).join("")}</dl></div>`}
function card(keys,dash){let G=REL.filter(g=>keys.includes(g.k)).map(group).filter(Boolean);if(!G.length)return "";
 return `<section class="gCard ocRef seoRel googleRel${dash?" seoRelDash":""}"><h3>İlgili kararlar</h3><p>Google'ı ilgilendiren ama kendi menüsünde verilen kararlar. Burada yalnız gösterilir; değiştirmek için “Karara git” bağlantısını kullanın.</p>${G.join("")}</section>`}
window.googleRelCard=s=>{let k=s&&SEC_REL[s.id];return k?card(k,false):""};
window.googleRelDash=()=>card(REL.map(g=>g.k),true);
if(typeof ocRefBox==="function"){const _orb=ocRefBox;ocRefBox=function(s){let h=_orb.apply(this,arguments);try{if(s&&AREA(s)==="google")h+=window.googleRelCard(s)}catch(e){}return h}}
/* dashboard: #areaDash yeniden çizildikçe sağ sütuna ekle */
function put(){let ad=document.getElementById("areaDash"),st=typeof adState==="function"?adState():null;if(!ad||ad.hidden||!st||!st.on||st.area!=="google")return;
 let side=ad.querySelector(".ovSide");if(!side)return;let h=window.googleRelDash(),old=side.querySelector(".googleRelWrap"),sig=String(h.length)+"|"+h.slice(-80);
 if(old){if(old.dataset.sig===sig)return;old.remove()}if(!h)return;side.insertAdjacentHTML("beforeend",`<div class="seoRelWrap googleRelWrap">${h}</div>`);let n=side.querySelector(".googleRelWrap");if(n)n.dataset.sig=sig}
let busy=0;const obs=()=>{if(busy)return;busy=1;requestAnimationFrame(()=>{busy=0;try{put()}catch(e){}})};
function attach(){let el=document.getElementById("areaDash");if(el&&!el.dataset.googleRel){el.dataset.googleRel="1";new MutationObserver(obs).observe(el,{childList:true})}obs()}
window.googleRelPut=put;
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",attach);else setTimeout(attach,0);
})();
