/* 11. LinkedIn › İlgili kararlar (2026-12-15, kullanıcı isteği: "linkedin ile ilgili tüm maddeleri 11. Linkedin menüsü altında topla").
   v26-meta-related.js / v26-google-related.js'in eşi. LinkedIn'e ait bütün bölümler zaten 11. LinkedIn'de; LinkedIn ile ilgili
   ama başka bölümün içinde verilen kararlar (Mecralar, reklam kanalı ve
   dönüşümler, LinkedIn ile giriş / panelden paylaşım / CRM lead kaynağı, Sales Navigator ve LinkedIn erişimi, Dijital Hesaplar,
   rakip takibi, yıllık plan) taşınmaz; 11. LinkedIn'de kartla gösterilir.
   LinkedIn'e özgü dört karar (ürün / hizmet listeleme, ürün ve hizmet sayfası, çalışan paylaşımları) 2026-12-15'te 11. LinkedIn ›
   LinkedIn Sayfası bölümüne taşındı (linkedin_sayfa_ekle.py); kartta yalnız onları açan Mecralar kalır.
   - LinkedIn bölümlerinde (rehber ve "Tüm kararlar"): ocRefBox sarmalanır, bölüme göre ilgili gruplar (SEC_REL).
   - LinkedIn dashboard'unda (#areaDash, alan "linkedin"): sağ sütunun sonuna bütün gruplar.
   Satır: menü numarası, karar adı, yeri, değeri (ocVal), "Karara git →". Yalnız görünüm: kurallar, prompt, dışa aktarım ve kayıt değişmez.
   Görünüm sınıfları v26-seo-related.css'ten (seoRel, srGrp, srWhy, srNum).
   Kaynak docs/v26/v26-linkedin-related.js → docs/v26/linkedin_ilgili_ekle.py */
(function(){
if(window.LINKEDIN_REL_ON)return;window.LINKEDIN_REL_ON=1;
const REL=[
 {k:"page",t:"Pazarlama › Sosyal Medya › Mecralar",why:"Mecralar'da LinkedIn seçilince 11. LinkedIn › LinkedIn Sayfası kararları açılır; mecra seçimi bütün sosyal medya kararlarıyla birlikte Pazarlama'da.",ids:()=>["mk_platforms"]},
 {k:"ads",t:"Pazarlama › Reklam ve Ölçüm",why:"Reklam kanalları (LinkedIn Ads seçimi 11. LinkedIn'in bütün kararlarını açar), dönüşüm olayları (Insight Tag dönüşümleri bunlardan kurulur) ve ölçülecek veriler; Pazarlama'da.",ids:()=>["mk_ads_channels","mk_conversions","mk_measure_scope"]},
 {k:"site",t:"Kararlar › LinkedIn ile giriş, panelden paylaşım ve CRM",why:"LinkedIn ile üye girişi, sitenin panelinden LinkedIn sayfasına / profiline API ile paylaşım ve CRM'de lead kaynakları (Lead Gen Form kayıtları buraya akar); sitenin iş modülleri olduğu için Kararlar'da.",ids:()=>["member_social","sp_platforms","crm_lead_sources"]},
 {k:"sales",t:"Satış İstihbaratı › Sales Navigator ve LinkedIn erişimi",why:"Sales Navigator uyarıları ve LinkedIn sayfası gibi sinyal kaynakları, aday bulma araçları, LinkedIn'de kazıma / otomasyon kuralı, erişim kanalı olarak LinkedIn ve reklam formlarıyla izin toplama; Satış İstihbaratı'nda.",ids:()=>["si_signal_sources","mk_prospect_tools","mk_prospect_rules","si_channels","si_b2c_capture"]},
 {k:"ids",t:"Ortak Bilgiler › Dijital Hesaplar",why:"LinkedIn şirket sayfası adresi ile LinkedIn kimlikleri (reklam hesabı, Insight Tag partner kimliği); bütün menüler buradan okur.",ids:()=>["mk_accounts","mk_ids"]},
 {k:"rivals",t:"Rakipler › Rakip Reklam ve Sosyal Medya Takibi",why:"Rakiplerin LinkedIn sayfaları ve reklamları; rakip listesine bağlı olduğu için Rakipler'de.",ids:()=>["mk_social_rival_li"]},
 {k:"plan",t:"Yıllık İçerik & Reklam Planı › LinkedIn reklamları",why:"Yıllık LinkedIn reklam planı, farkındalık reklam platformları ve LinkedIn Brand Lift; plan dosyasına aktarıldıkları için planlama menüsünde.",ids:()=>["vp_li_plan","vp_aw_platforms","vp_aw_lift"]}];
const SEC_REL={ln_page:["page","ids","rivals"],ln_account:["ids"],ln_campaign:["ads","plan"],ln_targeting:["sales","site"],mk_li:["rivals","plan"],ln_leadgen:["site","sales"],ln_measure:["ads","ids"],ln_optimize:["rivals","plan"],ln_report:["page","ads","site","sales","ids","rivals","plan"]};
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function num(id){try{return typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){return ""}}
function vis(f){try{return shown(f)}catch(e){return true}}
function row(f){let s=SI[f.section]||{},n=num(f.id),on=vis(f),v="";try{v=on?ocVal(f):'<span class="ocEmpty">Koşulu kapalı</span>'}catch(e){v=""}
 return `<div class="ocRow"><dt>${n?`<span class="srNum">${esc(n)}</span> `:""}${esc(f.label)}<small>${esc((AREA_LB[AREA(s)]||"Kararlar")+" › "+(s.name||""))}</small></dt><dd>${v}</dd><button type="button" class="linkBtn" onclick="goToField('${esc(f.section)}','${esc(f.id)}')">Karara git →</button></div>`}
function group(g){let L=g.ids().map(id=>FI[id]).filter(Boolean);if(!L.length)return "";
 return `<div class="srGrp"><h4>${esc(g.t)}</h4><p class="srWhy">${esc(g.why)}</p><dl class="ocList">${L.map(row).join("")}</dl></div>`}
function card(keys,dash){let G=REL.filter(g=>keys.includes(g.k)).map(group).filter(Boolean);if(!G.length)return "";
 return `<section class="gCard ocRef seoRel linkedinRel${dash?" seoRelDash":""}"><h3>İlgili kararlar</h3><p><span lang="en">LinkedIn</span>'i ilgilendiren ama kendi menüsünde verilen kararlar. Burada yalnız gösterilir; değiştirmek için “Karara git” bağlantısını kullanın.</p>${G.join("")}</section>`}
window.linkedinRelCard=s=>{let k=s&&SEC_REL[s.id];return k?card(k,false):""};
window.linkedinRelDash=()=>card(REL.map(g=>g.k),true);
if(typeof ocRefBox==="function"){const _orb=ocRefBox;ocRefBox=function(s){let h=_orb.apply(this,arguments);try{if(s&&AREA(s)==="linkedin")h+=window.linkedinRelCard(s)}catch(e){}return h}}
/* dashboard: #areaDash yeniden çizildikçe sağ sütuna ekle */
function put(){let ad=document.getElementById("areaDash"),st=typeof adState==="function"?adState():null;if(!ad||ad.hidden||!st||!st.on||st.area!=="linkedin")return;
 let side=ad.querySelector(".ovSide");if(!side)return;let h=window.linkedinRelDash(),old=side.querySelector(".linkedinRelWrap"),sig=String(h.length)+"|"+h.slice(-80);
 if(old){if(old.dataset.sig===sig)return;old.remove()}if(!h)return;side.insertAdjacentHTML("beforeend",`<div class="seoRelWrap linkedinRelWrap">${h}</div>`);let n=side.querySelector(".linkedinRelWrap");if(n)n.dataset.sig=sig}
let busy=0;const obs=()=>{if(busy)return;busy=1;requestAnimationFrame(()=>{busy=0;try{put()}catch(e){}})};
function attach(){let el=document.getElementById("areaDash");if(el&&!el.dataset.linkedinRel){el.dataset.linkedinRel="1";new MutationObserver(obs).observe(el,{childList:true})}obs()}
window.linkedinRelPut=put;
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",attach);else setTimeout(attach,0);
})();
