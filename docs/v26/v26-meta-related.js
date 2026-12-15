/* 6. Meta › İlgili kararlar (2026-12-15, kullanıcı isteği: "meta ile ilgili maddeleri 6. Meta başlığı altında topla,
   SEO başlığında yaptığımız gibi kategorize etmeye çalışalım"). v26-seo-related.js'in eşi.
   Meta ile ilgili ama kendi menüsünde kalan kararlar (Sosyal Medya'daki Instagram / Facebook / Threads kararları, WhatsApp,
   Dijital Hesaplar, Sosyal Medya Paylaşım Modülü, rakip takibi, plan kayıtları) taşınmaz; 6. Meta'da kartla gösterilir.
   2026-12-15 genişletme (kullanıcı isteği: "genişlet"): kapı kararları (Reklam Kanalları, Mecralar), ölçüm / rıza / giriş
   (Çerez İzin Davranışı, Dönüşüm Olayları, Ölçülecek Veriler, Sosyal Hesap Sağlayıcıları), SMS ve WhatsApp Planı, Lift testleri.
   - Meta bölümlerinde (rehber ve "Tüm kararlar"): ocRefBox sarmalanır, bölüme göre ilgili gruplar (SEC_REL).
   - Meta dashboard'unda (#areaDash, alan "meta"): sağ sütunun sonuna bütün gruplar.
   Satır: menü numarası, karar adı, yeri, değeri (ocVal), "Karara git →". Yalnız görünüm: kurallar, prompt, dışa aktarım ve kayıt değişmez.
   Görünüm sınıfları v26-seo-related.css'ten (seoRel, srGrp, srWhy, srNum).
   Kaynak docs/v26/v26-meta-related.{js,css} → docs/v26/meta_ilgili_ekle.py */
(function(){
if(window.META_REL_ON)return;window.META_REL_ON=1;
const REL=[
 {k:"gates",t:"Kapı kararları — Meta kararlarını açan seçimler",why:"Meta Ads kararları Pazarlama › Reklam Kanalları'nda “Meta Ads”, Instagram / Facebook / Threads kararları Pazarlama › Mecralar'da ilgili platform seçilince açılır. Bir Meta kararı gizliyse önce buraya bakın.",ids:()=>["mk_ads_channels","mk_platforms"]},
 {k:"ig",t:"Pazarlama › Sosyal Medya › Instagram ve Threads",why:"Instagram'da ürün ve hizmet listeleme, Instagram mağazası, Threads hesabı ve Threads'te tanıtım; mecra kararlarıyla birlikte Sosyal Medya bölümünde.",ids:()=>["mk_ig_listing","mk_ig_shop_setup","mk_th_account","mk_th_listing"]},
 {k:"fb",t:"Pazarlama › Sosyal Medya › Facebook",why:"Facebook'ta ürün ve hizmet listeleme ve Facebook mağazası; Sosyal Medya bölümünde.",ids:()=>["mk_fb_listing","mk_fb_shop_setup"]},
 {k:"social",t:"Kararlar › Sosyal Medya Paylaşım Modülü",why:"Sitenin panelinden Facebook, Instagram ve Threads'e API ile paylaşım; sitenin iş modülü olduğu için Kararlar'da.",ids:()=>["sp_platforms"]},
 {k:"wa",t:"WhatsApp — iletişim, bildirim, plan ve yapay zekâ",why:"Sitedeki WhatsApp hattı, bildirim kanalı olarak WhatsApp, yıllık plandaki SMS ve WhatsApp duyuruları ve Meta Business Agent; her biri kendi menüsünde.",ids:()=>["oc_whatsapp","whatsapp_api","whatsapp_template_types","vp_msg_plan","yz_meta_ai"]},
 {k:"measure",t:"Ölçüm, rıza ve giriş",why:"Meta onay modunun çerez izniyle eşitlenmesi, Meta Lead gibi dönüşüm olayları, raporlanacak Meta Ads verileri ve Facebook ile giriş; genel ölçüm, KVKK ve üyelik kararları oldukları için kendi menülerinde.",ids:()=>["cookie_behavior","mk_conversions","mk_measure_scope","member_social"]},
 {k:"ids",t:"Ortak Bilgiler › Dijital Hesaplar",why:"Facebook, Instagram, Threads ve WhatsApp adresleri ile Meta kimlikleri (İşletme Portföyü, Piksel, reklam hesabı, katalog, WhatsApp); bütün menüler buradan okur.",ids:()=>["mk_accounts","mk_ids"]},
 {k:"rivals",t:"Rakipler › Rakip Reklam ve Sosyal Medya Takibi",why:"Rakiplerin Meta reklamları ve Threads profilleri; rakip listesine bağlı olduğu için Rakipler'de.",ids:()=>["mk_meta_rival","mk_meta_rival_freq","ip_meta_rival","mk_th_rival"]},
 {k:"plan",t:"Yıllık plan ve İçerik Planlama › Meta reklamları",why:"Yıllık Meta reklam planı, farkındalık platformları, Meta Brand Lift ve Conversion Lift testleri ile kampanya ve kreatif kayıtları; plan dosyasına aktarıldıkları için planlama menülerinde.",ids:()=>secIds("vp_meta").concat(["vp_aw_platforms","vp_aw_lift","vp_lift_tests"],secIds("ip_meta"))}];
const SEC_REL={mt_scope:["gates","ids"],mt_consent:["measure"],mt_pixel:["ids","measure"],mt_page:["gates","fb","social"],mt_ig:["gates","ig","social"],mt_wa:["wa"],mt_ads:["gates","rivals","plan"],mk_meta:["gates","measure","rivals","plan"],mt_catalog:["ig","fb"]};
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function secIds(sid){return (typeof F!=="undefined"?F:DATA.fields).filter(f=>f.section===sid).map(f=>f.id)}
function num(id){try{return typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){return ""}}
function vis(f){try{return shown(f)}catch(e){return true}}
function row(f){let s=SI[f.section]||{},n=num(f.id),on=vis(f),v="";try{v=on?ocVal(f):'<span class="ocEmpty">Koşulu kapalı</span>'}catch(e){v=""}
 return `<div class="ocRow"><dt>${n?`<span class="srNum">${esc(n)}</span> `:""}${esc(f.label)}<small>${esc((AREA_LB[AREA(s)]||"Kararlar")+" › "+(s.name||""))}</small></dt><dd>${v}</dd><button type="button" class="linkBtn" onclick="goToField('${esc(f.section)}','${esc(f.id)}')">Karara git →</button></div>`}
function group(g){let L=g.ids().map(id=>FI[id]).filter(Boolean);if(!L.length)return "";
 return `<div class="srGrp"><h4>${esc(g.t)}</h4><p class="srWhy">${esc(g.why)}</p><dl class="ocList">${L.map(row).join("")}</dl></div>`}
function card(keys,dash){let G=REL.filter(g=>keys.includes(g.k)).map(group).filter(Boolean);if(!G.length)return "";
 return `<section class="gCard ocRef seoRel metaRel${dash?" seoRelDash":""}"><h3>İlgili kararlar</h3><p>Meta'yı ilgilendiren ama kendi menüsünde verilen kararlar. Burada yalnız gösterilir; değiştirmek için “Karara git” bağlantısını kullanın.</p>${G.join("")}</section>`}
window.metaRelCard=s=>{let k=s&&SEC_REL[s.id];return k?card(k,false):""};
window.metaRelDash=()=>card(REL.map(g=>g.k),true);
if(typeof ocRefBox==="function"){const _orb=ocRefBox;ocRefBox=function(s){let h=_orb.apply(this,arguments);try{if(s&&AREA(s)==="meta")h+=window.metaRelCard(s)}catch(e){}return h}}
/* dashboard: #areaDash yeniden çizildikçe sağ sütuna ekle */
function put(){let ad=document.getElementById("areaDash"),st=typeof adState==="function"?adState():null;if(!ad||ad.hidden||!st||!st.on||st.area!=="meta")return;
 let side=ad.querySelector(".ovSide");if(!side)return;let h=window.metaRelDash(),old=side.querySelector(".metaRelWrap"),sig=String(h.length)+"|"+h.slice(-80);
 if(old){if(old.dataset.sig===sig)return;old.remove()}if(!h)return;side.insertAdjacentHTML("beforeend",`<div class="seoRelWrap metaRelWrap">${h}</div>`);let n=side.querySelector(".metaRelWrap");if(n)n.dataset.sig=sig}
let busy=0;const obs=()=>{if(busy)return;busy=1;requestAnimationFrame(()=>{busy=0;try{put()}catch(e){}})};
function attach(){let el=document.getElementById("areaDash");if(el&&!el.dataset.metaRel){el.dataset.metaRel="1";new MutationObserver(obs).observe(el,{childList:true})}obs()}
window.metaRelPut=put;
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",attach);else setTimeout(attach,0);
})();
