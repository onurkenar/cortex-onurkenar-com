/* 11. LinkedIn menü alanı — arayüz (2026-12-10, kullanıcı isteği: "linkedin reklam türleri ve reklam oluşturma ile ilgili
   talimatların olduğu bir bölüm … reklam yayınlama / uygulama için seçimlere göre otomatik bir prompt da oluşmalı"; kararlar: ayrı ana
   menü, prompt hem Campaign Manager kurulumu + reklam metinleri hem site kodu, kayıt ekranı sonraya).
   - Menü alanı "linkedin" (AREA), şerit düğmesi MODS'tan (data-mod="linkedin", MT_NUM.linkedin = 12), ≤ 900 px çekmecede
     #sideLinkedinBtn → goArea("linkedin") (#sideSalesBtn'den sonra).
   - Son bölüm (ln_report, Uygulama Promptu) rehberinin başında prompt kartı: linkedin-reklam-<marka>.md — Görev (Uygulama Promptu'ndaki
     parçalar), bağlam, kimlikler, çalışma kuralları, kampanya planı (hedef başına kampanya grubu; formatlar hedefe uygun olanlarla
     sınırlı), Campaign Manager kurulum adımları, reklam metni üretim görevi (seçilen formatların ölçü / karakter kuralları seçeneklerin
     ruleDetail'inden), sitedeki Insight Tag / Conversions API işleri, bölüm kuralları, teslim ve rapor.
   - Pazarlama promptuna LINKEDIN REKLAMLARI eklenir; uyarılar GR_EXTRA ile çelişki sayacına gider.
   Yalnız görünüm ve prompt; değer değiştirilmez. Test kancası window.LN = {md, issues, plan, warns, fname}.
   Kaynak docs/v26/v26-linkedin.{js,css} → docs/linkedin/arayuz_ekle.py */
(function(){
const REP="ln_report";
const on=id=>!!(FI[id]&&shown(FI[id]));
const arr=id=>on(id)&&Array.isArray(state[id])?state[id]:[];
const has=(id,v)=>arr(id).includes(v);
const val=id=>on(id)?state[id]:undefined;
const txt=id=>String((on(id)&&state[id])||"").trim();
const opt=(id,v)=>(FI[id]&&FI[id].options||[]).find(o=>o.value===v);
const lab=(id,v)=>{let o=opt(id,v);return o?String(o.label).replace(/\s*\(önerilen\)/g,""):String(v)};
const labs=id=>{let v=val(id);return v==null?[]:(Array.isArray(v)?v:[v]).map(x=>typeof x==="boolean"?(x?"Evet":"Hayır"):lab(id,x))};
const rd=(id,v)=>{let o=opt(id,v);return o&&o.ruleDetail?o.ruleDetail:""};
const brand=()=>String(state.mk_brand_name||state.project_name||"").trim();
const site=()=>String(state.domain_name||"").trim();
const acc=k=>FI.mk_accounts?String(accVal(FI.mk_accounts)[k]||"").trim():"";
const ids=()=>{let f=FI.mk_ids;if(!f)return[];let v=accVal(f);return f.accounts.filter(a=>/^linkedin/.test(a.k)).map(a=>[a.label,String(v[a.k]||"").trim()])};
const gated=()=>Array.isArray(state.mk_ads_channels)&&state.mk_ads_channels.includes("linkedin")&&FI.mk_ads_channels&&shown(FI.mk_ads_channels);
/* Hedef → kullanılabilir reklam türleri (mk_li_formats değerleri). Kaynak: LinkedIn Campaign Manager hedef / format tablosu
   (docs/linkedin/kaynak.py › OBJ_FMT; arayüz kurucusu buraya yazar). */
const OBJ_FMT=/*LN_OBJ_FMT*/{};
const PARTS=()=>arr("ln_prompt_parts");
const want=p=>{let P=PARTS();return !P.length||P.includes(p)};
const nl=a=>a.map((x,i)=>`${i+1}. ${x}`).join("\n"),li=a=>a.map(x=>"- "+x).join("\n");
const RULES=[
 "Campaign Manager'a erişimin yoksa kurulumu kullanıcıya menü yoluyla (ör. Campaign Manager › reklam hesabı › Kampanya oluştur) adım adım kontrol listesi olarak ver; yapılan ayarın ekran görüntüsünü ya da değerini kanıt olarak iste.",
 "Şifre, iki adımlı doğrulama kodu, erişim jetonu (access token) ya da istemci gizli anahtarı isteme ve hiçbir dosyaya yazma. Conversions API jetonu yalnız sunucuda ortam değişkeninde ya da gizli anahtar deposunda durur; tarayıcıya, depoya ve loglara girmez.",
 "Kampanyalar kullanıcının açık onayı olmadan yayına alınmaz: önce taslak olarak kurulur, bütçe, kitle ve reklamlar kullanıcıya özet olarak gösterilir, onaydan sonra başlatılır. Claude reklam hesabına doğrudan bağlanamaz; Campaign Manager işleri Campaign Manager'a Erişim Yolu kararına göre yapılır.",
 "Reklam metinlerinde doğrulanamayan iddia, kaynaksız rakam, rakip adı ya da üstünlük iddiası kullanılmaz; rakamın kaynağı açılış sayfasında yer alır. LinkedIn reklam politikalarına aykırı içerik (yanıltıcı iddia, kişisel özelliklere hitap eden ifade) yazılmaz.",
 "Kişisel veri (ad, e-posta, telefon) reklam metnine, adres parametrelerine ya da dönüşüm olayı adlarına düz metin olarak yazılmaz; Conversions API'ye giden kullanıcı bilgisi yalnız LinkedIn'in belgelediği biçimde ve ilgili rıza varken gönderilir.",
 "LinkedIn Insight Tag ve sunucu taraflı dönüşümler pazarlama çerezlerine onay verilmeden çalışmaz; onay geri çekilince gönderim aynı oturumda durur.",
 "Kimlikleri (reklam hesabı, Insight Tag iş ortağı kimliği, dönüşüm kimlikleri, şirket sayfası kimliği) koda gömmek yerine yapılandırma dosyasından ya da ortam değişkeninden oku.",
 "Ölçüleri ve karakter sınırlarını bu talimattaki değerlerle denetle; Campaign Manager farklı bir sınır gösterirse panelde görüneni esas al ve farkı raporda yaz.",
 "Her adımın sonunda durumu yaz: yapıldı (kanıt) / kullanıcıya bırakıldı (kontrol listesi) / engel (neden). Doğrulanmamış adımı yapıldı sayma."];
function fname(){return "linkedin-reklam-"+((typeof exSlug==="function"?exSlug(brand()||"proje"):"")||"proje")+".md"}
function issues(){let I=[],L=(id,t)=>FI[id]?auLink(id,t):E(t||id);
 if(!gated()){I.push(`Pazarlama › Reklam Kanalları'nda LinkedIn seçilmedi — ${L("mk_ads_channels","Reklam Kanalları")}. Bu menünün reklam kararları LinkedIn seçilince açılır (LinkedIn Sayfası kararları Pazarlama › Sosyal Medya › Mecralar'da LinkedIn seçilince açılır).`);return I}
 if(!arr("ln_objectives").length)I.push(`Kampanya hedefi seçilmedi — ${L("ln_objectives")}.`);
 if(!arr("mk_li_formats").length)I.push(`Reklam türü seçilmedi — ${L("mk_li_formats")}.`);
 if(!site())I.push(`Canlı site adresi yok — ${L("domain_name","Ortak Bilgiler › Canlı Site Adresi")}. Açılış sayfaları ve Insight Tag bu adresle kurulur.`);
 if(!acc("linkedin"))I.push(`LinkedIn şirket sayfası adresi yok — ${L("mk_accounts","Ortak Bilgiler › Sosyal Hesap Adresleri")}. Reklamlar bir LinkedIn sayfası adına yayınlanır.`);
 if(!txt("mk_li_budget"))I.push(`Aylık bütçe yazılmadı — ${L("mk_li_budget")}.`);
 if(val("mk_li_insight")===true){let v=FI.mk_ids?accVal(FI.mk_ids):{};if(!String(v.linkedin_partner||"").trim())I.push(`Insight Tag kurulacak ama iş ortağı kimliği girilmedi — ${L("mk_ids","Ortak Bilgiler › Hesap ve Etiket Kimlikleri")}; talimatta “kurulumdan sonra girilecek” olarak geçer.`)}
 let O=arr("ln_objectives"),Fm=arr("mk_li_formats");O.forEach(o=>{let ok=(OBJ_FMT[o]||[]);if(ok.length&&Fm.length&&!Fm.some(f=>ok.includes(f)))I.push(`“${E(lab("ln_objectives",o))}” hedefinde kullanılabilecek bir reklam türü seçilmedi (uygun olanlar: ${E(ok.map(f=>lab("mk_li_formats",f)).join(", "))}).`)});
 return I}
function plan(){let O=arr("ln_objectives"),Fm=arr("mk_li_formats"),bud=txt("mk_li_budget"),n=O.length||1;
 return O.map(o=>{let ok=OBJ_FMT[o]||[],fm=Fm.filter(f=>!ok.length||ok.includes(f));return {o,ol:lab("ln_objectives",o),fm,fml:fm.map(f=>lab("mk_li_formats",f)),share:Math.round(100/n)}})}
function ctx(){let C=[["Marka",brand()],["Ticari unvan",String(state.oc_legal_name||"").trim()],["Canlı site",site()||"girilmedi"],["LinkedIn sayfası",acc("linkedin")],["Kısa tanıtım",String(state.oc_tagline||"").trim()],["Ana mesaj",String(state.oc_key_message||"").trim()],["Ana CTA",String(state.oc_cta_primary||"").trim()],["İş modeli",labsAny("business_model")],["Hizmet coğrafyası",labsAny("operating_region")],["Diller",labsAny("mk_languages")],["Hedef kitle",typeof mkAud==="function"?mkAud():""],["Uygun müşteri profili (Satış İstihbaratı)",labsAny("si_icp_fit")],["Satın alma komitesi",labsAny("si_committee")],["Dönüşüm olayları",labsAny("mk_conversions")],["Aylık LinkedIn bütçesi",txt("mk_li_budget")]];
 let sv=String(state.oc_services||"").split(/\r?\n/).map(x=>x.split("|")[0].trim()).filter(Boolean);if(sv.length)C.push(["Ürün / hizmetler",sv.join(", ")]);
 return C.filter(x=>x[1])}
function labsAny(id){let f=FI[id];if(!f||!shown(f))return"";let v=state[id];if(v==null||v==="")return"";return (Array.isArray(v)?v:[v]).map(x=>lab(id,x)).join(", ")}
function md(){if(typeof renderRules==="function")try{renderRules()}catch(e){}
 let G=typeof lnRuleGroups==="function"?lnRuleGroups():[],nm=brand()||"Proje",n=G.reduce((a,g)=>a+g.rs.length,0),day=new Date().toLocaleDateString("sv-SE"),P=plan(),Fm=arr("mk_li_formats"),V=val("ln_variants")==="4"?"4–5":String(val("ln_variants")||"3");
 let task=[];
 if(want("campaign_setup"))task.push("Campaign Manager'da kampanyaları, reklam setlerini ve reklamları aşağıdaki kampanya planına ve kararlara göre taslak olarak kur (Campaign Manager'a Erişim Yolu kararına göre).");
 if(want("ad_copy"))task.push("Seçilen her reklam türü için reklam metinlerini ve kreatif brief'ini aşağıdaki ölçü ve karakter kurallarıyla yaz.");
 if(want("site_code"))task.push("Sitede Insight Tag'i, dönüşüm olaylarını ve (seçildiyse) Conversions API'yi kur; kod değişikliklerini test edip raporla.");
 if(want("crm"))task.push("Lead Gen Form verisinin CRM'e aktarımını kararlara göre kur ya da kurulum adımlarını yaz.");
 if(want("reporting"))task.push("Raporlama ve optimizasyon ritmini kur; ilk raporun şablonunu hazırla.");
 let m=`# ${nm} — LinkedIn reklam kurulum ve uygulama talimatı\n\n> Cortex Configurator ile üretildi · ${day} · ${P.length} kampanya hedefi · ${Fm.length} reklam türü · ${n} kural.\n> ${LN_HEAD}\n\n## Görev\n${nl(task.length?task:["Kararlara göre LinkedIn reklamlarını kur."])}`;
 let C=ctx();m+=`\n\n## Bağlam\n${li(C.map(([k,v])=>`${k}: ${v}`))}`;
 let I=ids();m+=`\n\n## Kimlikler\n${I.length?li(I.map(([k,v])=>`${k}: ${v||"kurulumdan sonra girilecek"}`)):"- Kimlik girilmedi; Ortak Bilgiler › Hesap ve Etiket Kimlikleri'ne yazılacak."}`;
 m+=`\n\n## Çalışma kuralları\n${nl(RULES)}`;
 if(P.length){m+=`\n\n## Kampanya planı\n| Kampanya (hedef) | Reklam türleri | Bütçe payı (başlangıç) |\n|---|---|---|\n`+P.map(p=>`| ${p.ol} | ${p.fml.join(", ")||"— (bu hedefe uygun tür seçilmedi)"} | %${p.share} |`).join("\n");
  m+=`\n\nKitle, teklif, bütçe ve zamanlama aşağıdaki "Kampanya Hedefleri, Yapısı ve Bütçe" ile "Hedefleme ve Kitleler" kurallarına göre kurulur. Bütçe payları başlangıç önerisidir; ilk iki haftanın verisiyle Test ve Optimizasyon kurallarına göre yeniden dağıtılır.`}
 if(want("campaign_setup"))m+=`\n\n## Campaign Manager kurulum sırası\n${nl(["Reklam hesabını ve şirket sayfası bağlantısını, kullanıcı rollerini ve faturalandırmayı Hesap, Sayfa ve Erişim kurallarına göre doğrula.","Insight Tag'i ve dönüşüm kurallarını kur, test et (site tarafı işler bitmeden dönüşüm hedefli kampanya açma).","Eşleşen kitleleri (site yeniden hedefleme, firma / kişi listeleri) oluştur; listelerin eşleşme oranını not et.","Kampanya planındaki her hedef için kampanya aç (LinkedIn'in yeni adlandırmasıyla: reklam hesabı › kampanya › reklam seti › reklam; eski adları kampanya grubu ve kampanya); adlandırma kuralını uygula.","Her reklam setinde hedefi, konum ve profil dilini (ikisi zorunlu), kitleyi, reklam türünü, teklif stratejisini, bütçeyi, takvimi ve dönüşüm takibini kurallara göre ayarla; hedef ve reklam türü yayından sonra değiştirilemez.","Reklamları aşağıdaki reklam metinleriyle oluştur; Lead Gen Form kullanılıyorsa formu kurallara göre kur.","Her şeyi taslak olarak bırak, kullanıcıya özet ver; onaydan sonra yayına al. LinkedIn incelemesi genelde 24 saat sürer; reklam setini başlangıçtan en az 48 saat önce kur."])}`;
 if(want("ad_copy")&&Fm.length){m+=`\n\n## Reklam metni ve kreatif üretimi\nHer reklam seti × reklam türü için ${V} varyasyon yaz. Çıktı tablosu: Kampanya | Reklam seti | Reklam türü | Giriş metni | Başlık | Açıklama | CTA | Görsel / video brief'i | Açılış sayfası (UTM'li).\n`;
  m+=Fm.map(f=>`\n### ${lab("mk_li_formats",f)}\n${rd("mk_li_formats",f)||"Campaign Manager'daki güncel ölçüleri kullan."}`).join("\n")}
 if(want("site_code")&&(val("mk_li_insight")===true||on("ln_capi")))m+=`\n\n## Sitede yapılacaklar (Claude Code)\n${nl(["Insight Tag'i yalnız pazarlama çerezlerine onay verilince yükle; onay geri çekilince durdur.","Takip edilecek dönüşümleri (LinkedIn Dönüşümleri kararı) işlem tamamlanınca tetikle; sayfa görüntülemeyle tamamlanmış işlemi karıştırma.",on("ln_capi")&&state.ln_capi&&state.ln_capi!=="none"?"Conversions API'yi seçilen yöntemle kur; tarayıcı ve sunucu olayında aynı olay kimliğini (eventId) kullan, jetonu yalnız sunucuda tut.":"Conversions API seçilmedi; yalnız Insight Tag kurulur.","Test: Campaign Manager'da dönüşümün durumunu ve tarayıcı ağ isteklerini kontrol et; sonucu raporda kanıtla."].filter(Boolean))}`;
 m+=G.map(g=>`\n\n## ${g.s.code} — ${g.s.name}\n${nl(g.rs)}`).join("");
 m+=`\n\n## Teslim ve rapor\nHer bölümün sonunda şu tabloyu doldur: Ayar | Durum (yapıldı / kullanıcıya bırakıldı / engel) | Kanıt ya da not. En sonda kurulan kampanya gruplarını, kampanyaları, reklamları, açık kalan adımları, girilecek kimlikleri ve ilk optimizasyon tarihini yaz.`;
 return m}
window.lnDl=function(){mkSave(md(),fname(),"text/markdown")};
window.lnPrev=function(b){let p=document.getElementById("lnPrev");if(!p)return;let o=p.hidden;p.hidden=!o;if(o)p.textContent=md();b.setAttribute("aria-expanded",o)};
window.lnCopy=async function(b){let t=md(),ok=true;try{await navigator.clipboard.writeText(t)}catch(e){ok=false}if(!ok){let p=document.getElementById("lnPrev");if(p){p.hidden=false;p.textContent=t}}if(b){let o=b.textContent;b.textContent=ok?"Kopyalandı ✓":"Kopyalanamadı — önizlemeden seçin";setTimeout(()=>b.textContent=o,ok?1200:3500)}};
function box(){let I=issues(),P=plan(),ch=[P.length+" hedef",arr("mk_li_formats").length+" reklam türü"];if(txt("mk_li_budget"))ch.push(txt("mk_li_budget"));if(site())ch.unshift(site());
 return `<section class="gCard mkExport lnExport" id="lnExport"><h3>LinkedIn reklam promptu</h3><p>LinkedIn kararlarınızdan <code>${E(fname())}</code> üretilir: Campaign Manager kurulum sırası, kampanya planı, seçilen reklam türlerinin ölçü ve karakter kurallarıyla reklam metni üretim görevi ve sitedeki Insight Tag / Conversions API işleri. Claude Code'a (site kodu ve kurulum) ya da claude.ai'a (reklam metinleri) verin.</p><ul class="mkMods" aria-label="Özet">${ch.map(x=>`<li>${E(x)}</li>`).join("")}</ul>${I.length?`<ul class="mkIssues">${I.map(x=>`<li>${x}</li>`).join("")}</ul>`:`<p class="mkOk">Eksik bilgi yok.</p>`}<div class="mkBtns"><button type="button" class="btn dark" data-v26="view" onclick="lnCopy(this)">Promptu kopyala</button><button type="button" class="btn" data-v26="view" onclick="lnDl()">İndir (.md)</button><button type="button" class="btn" data-v26="view" aria-expanded="false" onclick="lnPrev(this)">Önizle</button></div><pre class="lnPrevBox" id="lnPrev" hidden></pre></section>`}
window.lnExportBox=box;
const _gh=guideHtml;guideHtml=function(s){let h=_gh.apply(this,arguments);if(s&&s.id===REP&&SI[REP])h=h.replace(/^(<div class="guide">)/,"$1"+box());return h};
/* uyarılar */
function warns(){if(!gated())return[];let W=[],t="LinkedIn";
 if(val("mk_li_insight")===true&&(!state.cookie_manager||state.cookie_manager==="None"))W.push({id:"mk_li_insight",k:"Eksik bilgi",t,m:"LinkedIn Insight Tag kurulacak ama çerez / onay platformu yok: etiket ancak pazarlama çerezlerine onay verilince çalışabilir."});
 if(has("ln_objectives","website_conversions")&&val("mk_li_insight")!==true)W.push({id:"ln_objectives",k:"Çelişki",t,m:"Web sitesi dönüşümleri hedefi seçildi ama Insight Tag kurulmayacak: dönüşüm ölçülemeyince bu hedefle kampanya optimize edilemez."});
 if(has("ln_objectives","lead_generation")&&!has("mk_li_formats","lead_form"))W.push({id:"mk_li_formats",k:"Uyumsuzluk",t,m:"Lead üretimi hedefi seçildi ama reklam türlerinde Lead Gen Form yok."});
 if(on("ln_capi")&&state.ln_capi&&state.ln_capi!=="none"&&val("mk_li_insight")!==true)W.push({id:"ln_capi",k:"Öneri",t,m:"Conversions API seçildi ama Insight Tag kurulmayacak: tarayıcı ve sunucu olaylarının birlikte gönderilmesi önerilir; yalnız sunucu kullanılacaksa bunu bilerek seçin."});
 if(has("mk_li_formats","lead_form")&&has("modules_extra","crm")&&on("crm_lead_sources")&&!has("crm_lead_sources","ad_forms"))W.push({id:"crm_lead_sources",k:"Öneri",t,m:"LinkedIn Lead Gen Form kullanılıyor ama CRM lead kaynaklarında reklam formu yok."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(warns);
/* menü ve pazarlama promptu */
function nav(){if(document.getElementById("sideLinkedinBtn"))return;let p=document.getElementById("sideSalesBtn")||document.getElementById("sideRivalsBtn"),ref=p?null:(document.getElementById("sideTodoBtn")||document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn"));if(!p&&!ref)return;
 let s=document.createElement("button");s.type="button";s.id="sideLinkedinBtn";s.textContent="➜  LinkedIn";s.onclick=()=>goArea("linkedin");if(p)p.after(s);else ref.parentNode.insertBefore(s,ref)}
function sync(){let s=document.getElementById("sideLinkedinBtn");if(!s)return;let o=!configPage.classList.contains("hidden")&&curArea()==="linkedin";s.classList.toggle("active",o);s.toggleAttribute("aria-current",o)}
const _ab=areaBtn;areaBtn=function(){let r=_ab.apply(this,arguments);sync();return r};
if(typeof mkMarketingPrompt==="function"){const _mp=mkMarketingPrompt;mkMarketingPrompt=function(){let t=_mp.apply(this,arguments);return t+(typeof lnPrompt==="function"?lnPrompt(lnRuleGroups()):"")}}
nav();sync();if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",()=>{nav();sync()});
/* Türkçe büyük harf: lang="tr" + text-transform:uppercase "LinkedIn"i "LİNKEDIN" yapar; büyük harfle gösterilen öğede lang="en" */
const UP_ROOTS=["sideNav","configPage","modRail","overviewPage","todoPage","dlxPage","rulesPage"];
function upFix(){UP_ROOTS.forEach(id=>{let r=document.getElementById(id);if(!r)return;let X=document.evaluate(".//text()[contains(.,'LinkedIn')]",r,null,XPathResult.ORDERED_NODE_SNAPSHOT_TYPE,null);
 for(let k=0;k<X.snapshotLength;k++){let p=X.snapshotItem(k).parentElement;if(p&&p.lang!=="en"&&getComputedStyle(p).textTransform==="uppercase")p.lang="en"}})}
let upT=0;const upQ=()=>{if(upT)return;upT=requestAnimationFrame(()=>{upT=0;try{upFix()}catch(e){}})};
new MutationObserver(upQ).observe(document.body,{childList:true,subtree:true});upQ();
window.LN={md,issues,plan,warns,fname,ctx,upFix};
})();
