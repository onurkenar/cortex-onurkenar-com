/* Tekrarlayan kararlar — bağlantı ve çelişki uyarıları (2026-12-03, kullanıcı isteği: "cortex in tüm maddelerini incele …
   tekrarlayan maddeler var mı" → "a ve b maddelerinin hepsini uygula"). Aynı soruyu iki yerde soran karar çiftleri silinmez
   (kullanıcı kararı 2026-12-03: örtüşen kararlar silinmeden bağlanır): OV_REL her iki kararda "İlgili karar" kutusu (.ktRel.ovRel,
   yalnız görünüm, numara + menü yolu + "Karara git →"); conflicts() iki karar birbirini tutmuyorsa window.GR_EXTRA ile iki karara da
   uyarı ve üst şeritteki çelişki sayacı (değer değiştirilmez; G10 "Riski kabul et" geçerli). Parola uzunluğu çiftinin uyarısı
   v26-ids.js'tedir, burada yalnız bağlantı vardır. Test kancaları window.ovRel(id), window.ovConflicts().
   Kaynak docs/v26/v26-overlap.js → docs/v26/duzen_ekle.py */
(function(){
const OV_REL=[
 ["whatsapp_api","mt_wa_platform","WhatsApp erişim yolu"],
 ["mk_mail_tool","ml_esp","Pazarlama e-postasının gönderim servisi"],
 ["ai_data_policy","yz_as_rules","Sitedeki yapay zekâ asistanının veri kuralları"],
 ["mk_listing_law","il_rules","Emlak ve taşıt ilanı kuralları"],["mk_listing_law","sector_regulations","Gayrimenkul düzenlemesi"],["mk_listing_law","il_categories","Sitedeki ilan kategorileri"],
 ["mk_tt_shop","mk_tt_listing","TikTok Shop"],
 ["mk_ig_shop_setup","mt_cat_settings","Instagram ürün etiketleri ve katalog"],["mk_fb_shop_setup","mt_cat_settings","Facebook mağazası ve katalog"],
 ["mk_ig_listing","mt_services","Meta kataloğu"],["mk_fb_listing","mt_services","Meta kataloğu"],
 ["member_password_min","password_min_length","Parolanın en kısa uzunluğu"],
 ["cwv","cwv_targets","Core Web Vitals hedefleri"],["slo_targets","slo_numbers","Hizmet seviyesi hedefleri"],
 ["design_system","css_system","Tasarım sistemi ve CSS yaklaşımı"],["design_system","component_library","Tasarım sistemi ve bileşen kütüphanesi"],
 ["commit_standard","commit_scopes","Commit mesaj biçimi"],
 ["mk_listen_report","vp_aw_metrics","Marka anmaları ve ses payı"],["mk_listen_tools","si_signal_sources","Sosyal dinleme"],["mk_listen_tools","mk_st_links","Bağlantısız marka anmaları"],
 ["mk_listen_sources","mk_measure_scope","Basın yansımaları"],["mk_listen_sources","local_reviews","Müşteri yorumları"],["mk_listen_topics","mk_comp_data","Rakip bilgileri"],["mk_listen_alerts","mk_pr_spokes","Onaylı sözcüler"]];
const REL={};OV_REL.forEach(([a,b,t])=>{(REL[a]=REL[a]||[]).push([b,t]);(REL[b]=REL[b]||[]).push([a,t])});
const st=k=>state[k],on=k=>!!FI[k]&&shown(FI[k])&&isset(FI[k]),arr=k=>{let x=st(k);return Array.isArray(x)?x:(x==null?[]:[x])},has=(k,v)=>arr(k).includes(v);
const where=f=>{let s=SI[f.section];return (AREA_LB[AREA(s)]||"Kararlar")+" › "+s.name};
const num=id=>{try{return typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){return""}};
const lb=(k,v)=>String(lab(FI[k],v)).replace(/\s*\(önerilen\)/g,"");
function relHtml(id){let L=(REL[id]||[]).filter(([b])=>FI[b]);if(!L.length)return"";
 return `<div class="ktRel ovRel"><b>İlgili karar${L.length>1?"lar":""}</b><ul>${L.map(([b,t])=>{let f=FI[b],n=num(b),vis=shown(f);return `<li><span class="ktRelT">${E(t)}:</span> ${n?`<span class="navNum">${E(n)}</span> `:""}${E(f.label)} <small>${E(where(f))}${vis?"":" · şu an gizli (koşulu sağlanmıyor)"}</small> <button type="button" class="linkBtn" data-v26="view" onclick="goToField('${f.section}','${b}')">Karara git →</button></li>`}).join("")}</ul></div>`}
function deco(root){(root||document).querySelectorAll('.field[data-field-id]').forEach(el=>{let id=el.dataset.fieldId;if(!REL[id])return;el.querySelectorAll(".ovRel").forEach(x=>x.remove());let h=relHtml(id);if(!h)return;let o=el.querySelector(".options")||el.querySelector(".fnBox");let w=document.createElement("div");w.innerHTML=h;let n=w.firstChild;if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)})}
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{deco(document)}catch(e){}return r};
const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{let el=document.querySelector('.field[data-field-id="'+id+'"]');if(el)deco(el.parentNode)}catch(e){}return r};
window.ovRel=id=>(REL[id]||[]).map(x=>x[0]);
const fnum=v=>{let n=parseFloat(String(v==null?"":v).replace(",","."));return isNaN(n)?null:n};
function conflicts(){let W=[],C="Çelişki",U="Uyumsuzluk",pair=(a,b,k,t,m)=>{W.push({id:a,flag:b,k,t,m});W.push({id:b,flag:a,k,t,m})};
 // 1. WhatsApp: Bildirim Merkezi ↔ Meta Servisleri
 if(on("whatsapp_api")&&on("mt_wa_platform")){const OK={cloud_api:["cloud_direct","coexistence"],bsp:["cloud_bsp","coexistence"],business_app_manual:["app","coexistence"]};
  if(!(OK[st("whatsapp_api")]||[]).includes(st("mt_wa_platform")))pair("whatsapp_api","mt_wa_platform",C,"WhatsApp erişim yolu çelişiyor","Bildirim Merkezi'nde WhatsApp “"+lb("whatsapp_api",st("whatsapp_api"))+"”, Meta Servisleri › WhatsApp Platformu'nda “"+lb("mt_wa_platform",st("mt_wa_platform"))+"”. Aynı numara için tek erişim yolu seçin; bildirimler başka bir numaradan gidiyorsa riski kabul edin.")}
 // 2. Pazarlama e-postası gönderim servisi
 if(on("mk_mail_tool")&&on("ml_esp")){const M={mailchimp:"mailchimp",brevo:"brevo",euromsg:"euromsg",hubspot:"platform",klaviyo:"platform",own:"own"},w=M[st("mk_mail_tool")];
  if(w&&w!==st("ml_esp"))pair("mk_mail_tool","ml_esp",C,"Gönderim servisi çelişiyor","Pazarlama › Mailing › Gönderim Aracı “"+lb("mk_mail_tool",st("mk_mail_tool"))+"”, E-posta Aboneliği modülündeki E-posta Servis Sağlayıcısı “"+lb("ml_esp",st("ml_esp"))+"”. Pazarlama mailleri tek servisten gönderilir; ikisini aynı yapın.")}
 // 3. Sitedeki yapay zekâ asistanı veri kuralları
 if(on("ai_data_policy")&&on("yz_as_rules")){let d=[];
  if(has("ai_data_policy","human_handoff")!==has("yz_as_rules","handoff"))d.push("insana devir / insan temsilciye geçiş");
  if(has("ai_data_policy","no_pii_in_prompt")!==has("yz_as_rules","no_sensitive"))d.push("kişisel / hassas veri istenmemesi");
  if(d.length)pair("ai_data_policy","yz_as_rules",U,"Yapay zekâ asistanı kuralları uyumsuz","Teknoloji Yığını › Yapay Zekâ Veri Kuralları ile 7. Yapay Zekâ › Şeffaflık, Veri ve Güvenlik Kuralları aynı asistanı anlatıyor, ama şu maddede farklı: "+d.join(", ")+". İki kararda aynı seçimi yapın.")}
 // 4. Emlak ve taşıt ilanı mevzuatı
 if(on("mk_listing_law")){let none=has("mk_listing_law","none"),re=has("mk_listing_law","realestate"),ve=has("mk_listing_law","vehicle");
  if(on("il_categories")){let cr=has("il_categories","realestate"),cv=has("il_categories","vehicle");
   if(none&&(cr||cv))pair("mk_listing_law","il_categories",C,"İlan kararıyla çelişiyor","Emlak ve Taşıt İlanı Mevzuatı “ilan verilmiyor”, ama İlan Portalı › İlan Kategorileri'nde "+(cr?"emlak":"taşıt")+" ilanı seçili. Sitede ilan yayınlanıyorsa mevzuat kararında da seçin.");
   else if(!none&&((cr&&!re)||(cv&&!ve)))pair("mk_listing_law","il_categories",U,"İlan kategorileriyle uyumsuz","İlan Portalı'nda "+(cr&&!re?"emlak":"taşıt")+" ilanı var, ama Emlak ve Taşıt İlanı Mevzuatı'nda seçili değil; mevzuat kuralları portal ilanlarına uygulanmıyor.")}
  if(on("sector_regulations")){let sr=has("sector_regulations","realestate"),sn=has("sector_regulations","None");
   if(none&&sr)pair("mk_listing_law","sector_regulations",C,"Sektör kararıyla çelişiyor","Sektöre Özel Düzenlemeler'de Gayrimenkul seçili, ama Emlak ve Taşıt İlanı Mevzuatı “ilan verilmiyor”.");
   else if(re&&sn)pair("mk_listing_law","sector_regulations",C,"Sektör kararıyla çelişiyor","Emlak ilanı veriliyor (Emlak ve Taşıt İlanı Mevzuatı), ama Sektöre Özel Düzenlemeler “özel düzenleme yok” diyor; Taşınmaz Ticareti Hakkında Yönetmelik uygulanır.")}}
 // 5. TikTok Shop
 if(on("mk_tt_listing")&&on("mk_tt_shop")){
  if(has("mk_tt_listing","shop")&&st("mk_tt_shop")!=="abroad")pair("mk_tt_listing","mk_tt_shop",C,"TikTok Shop kararı çelişiyor","TikTok'ta Listeleme'de TikTok Shop seçili, ama TikTok Ads › TikTok Shop “"+lb("mk_tt_shop",st("mk_tt_shop"))+"”. TikTok Shop yalnız desteklenen pazarlarda açılır; iki kararı aynı yapın.");
  else if(st("mk_tt_shop")==="abroad"&&!has("mk_tt_listing","shop"))pair("mk_tt_listing","mk_tt_shop",U,"TikTok Shop kararıyla uyumsuz","TikTok Shop bir yurt dışı pazarında kullanılacak, ama TikTok'ta Listeleme'de TikTok Shop ve Showcase seçili değil.")}
 // 6. Instagram / Facebook mağazası ↔ Meta kataloğu
 if(on("mt_services")&&!has("mt_services","catalog")){
  if(on("mk_ig_listing")&&has("mk_ig_listing","shop_tags"))pair("mk_ig_listing","mt_services",U,"Meta kataloğu kurulmuyor","Instagram'da ürün etiketi ve mağaza seçili, ama 6. Meta › Kurulacak Meta Servisleri'nde Katalog yok; ürün etiketleri katalogsuz çalışmaz.");
  if(on("mk_fb_listing")&&has("mk_fb_listing","shop"))pair("mk_fb_listing","mt_services",U,"Meta kataloğu kurulmuyor","Facebook mağazası seçili, ama 6. Meta › Kurulacak Meta Servisleri'nde Katalog yok; mağaza katalogsuz açılmaz.")}
 if(on("mt_cat_settings")&&has("mt_cat_settings","ig_tags")&&on("mk_ig_listing")&&!has("mk_ig_listing","shop_tags"))
  pair("mt_cat_settings","mk_ig_listing",U,"Instagram ürün etiketi kararıyla uyumsuz","Meta kataloğu Instagram ürün etiketlerinde kullanılacak, ama Sosyal Medya › Instagram'da Listeleme'de ürün etiketi ve mağaza seçili değil.");
 // 7. Core Web Vitals
 if(on("cwv")&&["Strict","Standard"].includes(st("cwv"))&&FI.cwv_targets&&shown(FI.cwv_targets)){let t=(st("cwv_targets")||{}).target||{},d=[],l=fnum(t.lcp_s),n=fnum(t.inp_ms),c=fnum(t.cls);
  if(l!==null&&l>2.5)d.push("LCP "+l+" sn (> 2,5)");if(n!==null&&n>200)d.push("INP "+n+" ms (> 200)");if(c!==null&&c>0.1)d.push("CLS "+c+" (> 0,1)");
  if(d.length)pair("cwv","cwv_targets",C,"Sayısal hedeflerle çelişiyor","Core Web Vitals Hedefi “"+lb("cwv",st("cwv"))+"”, ama Web Performansı Hedefleri'nde daha gevşek değerler var: "+d.join(", ")+".")}
 // 8. Tasarım sistemi ↔ CSS yaklaşımı / bileşen kütüphanesi
 if(on("design_system")){let ds=st("design_system");
  if(ds==="Tailwind Tokens"&&on("css_system")&&st("css_system")!=="Tailwind CSS")pair("design_system","css_system",U,"CSS yaklaşımıyla uyumsuz","Tasarım Sistemi “Tailwind Tokens”, ama Teknoloji Yığını › CSS Yaklaşımı “"+lb("css_system",st("css_system"))+"”.");
  if(ds==="Material Design"&&on("component_library")&&st("component_library")!=="MUI")pair("design_system","component_library",U,"Bileşen kütüphanesiyle uyumsuz","Tasarım Sistemi “Material Design”, ama Teknoloji Yığını › Bileşen Kütüphanesi “"+lb("component_library",st("component_library"))+"”; Material Design'ın React karşılığı MUI'dir.");
  if(ds==="Bootstrap"){if(on("css_system")&&st("css_system")==="Tailwind CSS")pair("design_system","css_system",C,"CSS yaklaşımıyla çelişiyor","Tasarım Sistemi “Bootstrap”, ama CSS Yaklaşımı “Tailwind CSS”; iki CSS çatısı birlikte kullanılmaz.");
   if(on("component_library")&&["shadcn/ui","MUI","Mantine","Chakra"].includes(st("component_library")))pair("design_system","component_library",U,"Bileşen kütüphanesiyle uyumsuz","Tasarım Sistemi “Bootstrap”, ama Bileşen Kütüphanesi “"+lb("component_library",st("component_library"))+"”; bileşenler iki ayrı sistemden gelir.")}}
 // 9. Commit mesaj biçimi
 if(on("commit_scopes")&&on("commit_standard")&&st("commit_standard")!=="Conventional Commits")
  pair("commit_scopes","commit_standard",U,"Commit standardıyla uyumsuz","Commit Kapsamları yazılmış (“feat(ilan): …” biçimi), ama Commit Standardı “"+lb("commit_standard",st("commit_standard"))+"”; kapsamlar Conventional Commits biçiminde kullanılır.");
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(conflicts);
window.ovConflicts=conflicts;
})();
