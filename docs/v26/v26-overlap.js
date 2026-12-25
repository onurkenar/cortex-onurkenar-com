/* Tekrarlayan kararlar — bağlantı ve çelişki uyarıları (2026-12-03, kullanıcı isteği: "cortex in tüm maddelerini incele …
   tekrarlayan maddeler var mı" → "a ve b maddelerinin hepsini uygula"). Aynı soruyu iki yerde soran karar çiftleri silinmez
   (kullanıcı kararı 2026-12-03: örtüşen kararlar silinmeden bağlanır): OV_REL her iki kararda "İlgili karar" kutusu (.ktRel.ovRel,
   yalnız görünüm, numara + menü yolu + "Karara git →"); conflicts() iki karar birbirini tutmuyorsa window.GR_EXTRA ile iki karara da
   uyarı ve üst şeritteki çelişki sayacı (değer değiştirilmez; G10 "Riski kabul et" geçerli). Parola uzunluğu çiftinin uyarısı
   v26-ids.js'tedir, burada yalnız bağlantı vardır. Test kancaları window.ovRel(id), window.ovConflicts().
   Proje geneli çakışma taraması (2026-12-15, kullanıcı isteği; Tablo 1 / 7, 9, 10): Yüzey / Derinlik Efekti ↔ Kart ve Panel Yüzey
   Karakteri (çelişki uyarısı v26-consistency.js'te: efekt yok + Glass vb.), Onay Bildirim Kanalları ↔ Bildirim Merkezi › Bildirim
   Kanalları (Bildirim Merkezi kanalları seçiliyken karşılığı olmayan her onay kanalı için iki karara Uyumsuzluk; Bildirim Merkezi
   modülü seçili değilse onay kanalları kararında yalnız bilgi notu .ovInfo — sayaca girmez), Lighthouse Kalite Kapısı ↔ Yayın Öncesi
   SEO Kalite Kapısı (yalnız bağlantı). Karar adları ve açıklamalar docs/v26/ad_cakisma_ekle.py ile (DATA, --undo).
   2026-12-15 (proje geneli çakışma taraması, Tablo 1 › 1, 4, 5): Onay Modu (consent_mode ↔ gg_cm_mode), dönüşüm olayları
   (mk_conversions kaynak ↔ gg_ga4_events; tek “Eksik bilgi” uyarısı) ve Google İşletme Profili (gbp ↔ gg_services / gg_gbp_settings) —
   docs/v26/google_cakisma_ekle.py.
   Kaynak docs/v26/v26-overlap.js → docs/v26/duzen_ekle.py */
(function(){
const OV_REL=[
 ["whatsapp_api","mt_wa_platform","WhatsApp erişim yolu"],
 ["mk_mail_tool","ml_esp","Pazarlama e-postasının gönderim servisi"],
 ["ai_data_policy","yz_as_rules","Sitedeki yapay zekâ asistanının veri kuralları"],
 ["mk_listing_law","il_rules","Emlak ve taşıt ilanı kuralları"],["mk_listing_law","sector_regulations","Gayrimenkul düzenlemesi"],["mk_listing_law","il_categories","Sitedeki ilan kategorileri"],
 ["mk_tt_shop","mk_tt_listing","TikTok Shop"],
 ["mk_ads_variants","ln_variants","Reklam kreatifi varyasyon sayısı (LinkedIn'de LinkedIn kararı geçerlidir)"],
 ["mk_ig_shop_setup","mt_cat_settings","Instagram ürün etiketleri ve katalog"],["mk_fb_shop_setup","mt_cat_settings","Facebook mağazası ve katalog"],
 ["mk_ig_listing","mt_services","Meta kataloğu"],["mk_fb_listing","mt_services","Meta kataloğu"],
 ["member_password_min","password_min_length","Parolanın en kısa uzunluğu"],
 ["cwv","cwv_targets","Core Web Vitals hedefleri"],["slo_targets","slo_numbers","Hizmet seviyesi hedefleri"],
 ["design_system","css_system","Tasarım sistemi ve CSS yaklaşımı"],["design_system","component_library","Tasarım sistemi ve bileşen kütüphanesi"],
 ["commit_standard","commit_scopes","Commit mesaj biçimi"],
 ["consent_mode","gg_cm_mode","Onay Modu (Consent Mode)"],["mk_conversions","gg_ga4_events","Dönüşüm olayları ve GA4 olayları"],["gbp","gg_gbp_settings","Google İşletme Profili"],
 ["si_b2c_criteria","mk_audience","Kitle notları ve persona açıklaması"],["si_b2c_criteria","mk_personas","Persona sayısı (segment adları persona adlarıyla aynı)"],["si_b2c_criteria","mk_income","Gelir / fiyat segmenti"],
 ["si_committee","mk_b2b_roles","Karar verici rolleri"],["si_committee","mk_b2b_process","Satın alma süreci"],["si_b2c_scoring","si_b2c_signals","Tüketici satın alma sinyalleri ve ilgi puanı"],
 ["si_eco_sources","si_signal_sources","Fuar katılımcı listeleri (aday kaynağı burada, fuar takvimi sinyali orada)"],["si_eco_sources","si_seller_sources","Satıcı adayı kaynakları (pazar yeri; dernek, oda ve fuar)"],
 ["si_reg_sources","si_signal_sources","Ticaret Sicili Gazetesi ve oda yeni kayıt duyuruları (genel sinyal kaynağı)"],["si_reg_filter","si_icp_fit","Uygun müşteri ölçütleri (ICP eşleşmesi)"],
 ["si_reg_flow","si_icp_exclude","Hedef dışı firmalar (ayıklama)"],["si_reg_flow","si_accounts","Hedef hesap listesine ekleme"],["si_reg_flow","si_steps","Karşılama / tanışma dizisinin adımları"],
 ["mk_listen_report","vp_aw_metrics","Marka anmaları ve ses payı"],["mk_listen_tools","si_signal_sources","Sosyal dinleme"],["mk_listen_tools","mk_st_links","Bağlantısız marka anmaları"],
 ["seo_bing","yz_microsoft","Bing (Webmaster kurulumu ve IndexNow SEO'da; AI Performance raporu, Bing Places ve Microsoft Merchant Center Yapay Zekâ'da)"],
 ["mk_listen_sources","mk_measure_scope","Basın yansımaları"],["mk_listen_sources","local_reviews","Müşteri yorumları"],["mk_listen_topics","mk_comp_data","Rakip bilgileri"],["mk_listen_alerts","mk_pr_spokes","Onaylı sözcüler"],
 ["kt_type_rules","brand_type_rules","Site tipografi kuralı — kreatifte bilerek daha sıkı (en çok üç ağırlık; sitede en fazla dört)"],
 ["design_surface","design_surface_treatment","Yüzey efekti ve kart / panel yüzeyi"],
 ["approval_channels","nt_channels","Onay bildirimlerinin gönderildiği kanallar"],
 ["lighthouse","seo_gate","Yayın öncesi kalite kapısı"],/*kararlar-menu+*/
 ["brand_values_source", "panel_inventory", "Marka değerlerinin yönetildiği panel"],["brand_admin_location", "panel_inventory", "Marka yönetiminin bulunduğu panel"],["brand_admin_controls", "panel_authz", "Marka değişikliğini yapma ve onaylama yetkisi"],["tenant_branding_scope", "panel_tenancy", "Kurum (kiracı) bazında marka özelleştirmesi"],["tenant_branding_scope", "custom_domain", "Kurumların kendi alan adı"],["analytics_tool", "gg_services", "Kurulacak Google ölçüm servisleri (GA4, Tag Manager, Search Console)"],["analytics_primary", "gg_ga4_structure", "GA4 mülk ve veri akışı yapısı"],["tenant_analytics", "gg_ga4_settings", "Kurumlara GA4 erişimi ve GA4 rol / erişim düzeni"],["slo_targets", "monitoring_stack", "SLO'ları ölçen izleme kapsamı (uptime, APM, hata oranı)"],["slo_numbers", "uptime_tool", "Çalışma süresi hedefinin ölçüldüğü araç"],["environment", "env_rules", "Ortamlar ve ortam başına yapılandırma"],["environment", "preview_deploy", "Önizleme (test) ortamı"],["page_types", "cms_content_rules", "Sayfa türleri ve içerik modeli"],["gr_national_id", "privacy_inventory", "T.C. kimlik numarası ve kişisel veri envanteri"],["gr_national_id", "db_encrypt_data", "Kimlik numarasının şifrelenmesi"],["gr_consent_marketing", "ml_subscription", "Ticari ileti izni, çift onay ve İYS"],["gr_consent_marketing", "legal_texts", "Ticari elektronik ileti izni metni"],["gr_otp_channel", "otp_limits", "Tek kullanımlık kod kanalları ve gönderim sınırları"],["gr_tenant_isolation", "panel_tenancy", "Kiracı (kurum) modeli"],["gr_tenant_isolation", "panel_data_isolation", "Kiracılar arası veri yalıtımı yöntemi"],["gr_isolation_layers", "db_table_groups", "Kurum / kiracı tabloları ve veritabanında yalıtım"],["crm_scoring", "si_b2c_scoring", "Aday / tüketici ilgi puanı"],["crm_scoring", "si_priority", "Hedef hesap öncelik puanı"],["crm_lead_sources", "ip_leads", "Satış menüsündeki aday listesi (CRM'e aday kaynağı)"],["import_rules", "mk_prospect_rules", "Aday verisinin içe aktarımı, izin ve kaynak etiketi"],["crm_pipeline", "si_metrics", "Soğuk erişimin toplantı ve fırsat oranları (satış hunisi)"],["ml_esp", "mail_provider", "Pazarlama ve işlemsel e-posta servisi"],["ml_deliverability", "dmarc_rollout", "SPF, DKIM ve DMARC"],["ml_deliverability", "mk_mail_consent", "Teslim edilebilirlik, bounce ve kademeli ısıtma"],["ml_subscription", "mk_mail_consent", "İYS ve çift onay"],["ml_unsub", "mk_mail_consent", "Abonelikten çıkma bağlantısı"],["sp_platforms", "mk_platforms", "Paylaşım yapılan sosyal medya mecraları"],["sp_publishing", "mk_post_times", "Paylaşım takvimi ve saatleri"],["mo_engine", "mk_mail_tool", "Otomasyon ve e-posta gönderim aracı (Brevo, HubSpot, Klaviyo ikisini de yapar)"],["mo_triggers", "mk_mail_types", "Otomatik e-posta akışları (hoş geldin, hatırlatma)"]/*kararlar-menu-*/,/*sunum-rapor+*/["rp_docs","mk_deck_types","Düzenli üretilen sunum türleri ve slayt standardı"]/*sunum-rapor-*/,/*sunum-kreatif+*/["mk_deck_outputs", "mk_export_formats", "Sunum dosyalarının teslimi (sunumda Sunum Teslim Çıktıları geçerlidir)"],["mk_deck_outputs", "mk_source_file", "Sunumun düzenlenebilir kaynak dosyası (sunumda Sunum Teslim Çıktıları geçerlidir)"],["mk_deck_ratio", "mk_sizes", "Slayt ölçüsü (sosyal medya ve reklam görsellerinin ölçüleri Platform Ölçü Tablosu'nda)"],["mk_deck_layout", "brand_deliverables", "Sunum ana şablonu (PPTX master) ve içindeki slayt düzenleri"],["mk_deck_brand", "mk_logo_use", "Logonun yeri (sunumda Sunumda Marka Kullanımı geçerlidir)"]/*sunum-kreatif-*/,/*sunum-tur-fark+*/["mk_deck_by_type", "mk_deck_layout", "Sunumun slayt düzenleri (ortak ayar varsayılandır; Türe Göre Fark'ta seçilen türde o türün ayarı geçerlidir)"],["mk_deck_by_type", "mk_deck_brand", "Sunumda marka kullanımı (ortak ayar varsayılandır; Türe Göre Fark'ta seçilen türde o türün ayarı geçerlidir)"]/*sunum-tur-fark-*/];
const REL={};OV_REL.forEach(([a,b,t])=>{(REL[a]=REL[a]||[]).push([b,t]);(REL[b]=REL[b]||[]).push([a,t])});
const st=k=>state[k],on=k=>!!FI[k]&&shown(FI[k])&&isset(FI[k]),arr=k=>{let x=st(k);return Array.isArray(x)?x:(x==null?[]:[x])},has=(k,v)=>arr(k).includes(v);
const where=f=>{let s=SI[f.section];return (AREA_LB[AREA(s)]||"Kararlar")+" › "+s.name};
const num=id=>{try{return typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){return""}};
const lb=(k,v)=>String(lab(FI[k],v)).replace(/\s*\(önerilen\)/g,"");
function relHtml(id){let L=(REL[id]||[]).filter(([b])=>FI[b]);if(!L.length)return"";
 return `<div class="ktRel ovRel"><b>İlgili karar${L.length>1?"lar":""}</b><ul>${L.map(([b,t])=>{let f=FI[b],n=num(b),vis=shown(f);return `<li><span class="ktRelT">${E(t)}:</span> ${n?`<span class="navNum">${E(n)}</span> `:""}${E(f.label)} <small>${E(where(f))}${vis?"":" · şu an gizli (koşulu sağlanmıyor)"}</small> <button type="button" class="linkBtn" data-v26="view" onclick="goToField('${f.section}','${b}')">Karara git →</button></li>`}).join("")}</ul></div>`}
function infoHtml(id){if(id!=="approval_channels"||!on("approval_channels")||!FI.nt_channels||shown(FI.nt_channels)||!FI.modules_extra)return"";let m=FI.modules_extra;
 return `<div class="ktRel ovRel ovInfo" role="note"><b>Bilgi</b>Onay bildirimleri için Bildirim Merkezi modülü önerilir: kanallar, şablonlar ve gönderim kayıtları tek yerden yönetilir. ${num("modules_extra")?`<span class="navNum">${E(num("modules_extra"))}</span> `:""}${E(m.label)} <small>${E(where(m))}</small> <button type="button" class="linkBtn" data-v26="view" onclick="goToField('${m.section}','modules_extra')">Karara git →</button></div>`}
function deco(root){(root||document).querySelectorAll('.field[data-field-id]').forEach(el=>{let id=el.dataset.fieldId;if(!REL[id])return;el.querySelectorAll(".ovRel").forEach(x=>x.remove());let h=relHtml(id)+infoHtml(id);if(!h)return;let o=el.querySelector(".options")||el.querySelector(".fnBox");let w=document.createElement("div");w.innerHTML=h;[...w.children].reverse().forEach(n=>{if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)})})}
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
  if(d.length)pair("ai_data_policy","yz_as_rules",U,"Yapay zekâ asistanı kuralları uyumsuz","Teknoloji Yığını › Yapay Zekâ Veri Kuralları ile Yapay Zekâ › Şeffaflık, Veri ve Güvenlik Kuralları aynı asistanı anlatıyor, ama şu maddede farklı: "+d.join(", ")+". İki kararda aynı seçimi yapın.")}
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
  if(on("mk_ig_listing")&&has("mk_ig_listing","shop_tags"))pair("mk_ig_listing","mt_services",U,"Meta kataloğu kurulmuyor","Instagram'da ürün etiketi ve mağaza seçili, ama Meta › Kurulacak Meta Servisleri'nde Katalog yok; ürün etiketleri katalogsuz çalışmaz.");
  if(on("mk_fb_listing")&&has("mk_fb_listing","shop"))pair("mk_fb_listing","mt_services",U,"Meta kataloğu kurulmuyor","Facebook mağazası seçili, ama Meta › Kurulacak Meta Servisleri'nde Katalog yok; mağaza katalogsuz açılmaz.")}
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
 // 10. Onay Modu: KVKK › Onay Modu (üst karar) ↔ Google › Onay Modu Türü (ayrıntı). Temel / gelişmiş seçilince üst karar
 //  zaten türetmeyle (derive) v2 olur; türetme haritasında “none” yok, üst karar eski v2 değerinde kalabilir — o durum uyarılır.
 if(on("consent_mode")&&on("gg_cm_mode")&&st("consent_mode")==="Google Consent Mode v2"&&st("gg_cm_mode")==="none")
  pair("consent_mode","gg_cm_mode",C,"Onay Modu kararı çelişiyor","KVKK, Çerez ve Açık Rıza Yönetimi › Onay Modu “Google Consent Mode v2”, ama Google › Onay Modu Türü “Google etiketi kullanılmayacak”. Google etiketi yoksa üst kararı “Yok” ya da “Projeye özel çözüm” yapın; varsa temel ya da gelişmiş modu seçin.");
 // 11. Dönüşüm olayları (kaynak Pazarlama › Dönüşüm Olayları) ↔ GA4 olayları — tek uyarı, sayacı bir artırır
 if(on("mk_conversions")&&on("gg_ga4_events")){const M={form:["lead"],phone:["call"],whatsapp:["whatsapp"],email:["email"],download:["download"],purchase:["ecommerce"],event_register:["event_register","signup"]};
  let miss=arr("mk_conversions").filter(v=>M[v]&&!M[v].some(x=>has("gg_ga4_events",x)));
  if(miss.length)W.push({id:"gg_ga4_events",flag:"mk_conversions",k:"Eksik bilgi",t:"GA4'te karşılığı olmayan dönüşüm olayı",m:"Pazarlama › Dönüşüm Olayları'nda seçili "+miss.map(v=>"“"+lb("mk_conversions",v)+"”").join(", ")+" Google › GA4 › Ölçülecek Olaylar ve Anahtar Etkinlikler'de yok; bu dönüşümler GA4'te ölçülmez. “Öneriyi uygula” eksikleri ekler."})}
 // 12. Google İşletme Profili: SEO › Yerel SEO ↔ Google › Kurulacak Google Servisleri
 if(FI.gbp&&shown(FI.gbp)&&st("gbp")===false&&on("gg_services")&&has("gg_services","gbp"))pair("gbp","gg_services",C,"İşletme Profili kararı çelişiyor","Yerel SEO › Google Business Profile “Hayır”, ama Google › Kurulacak Google Servisleri'nde Google İşletme Profili seçili (İşletme Profili Asgari Ayarları da bu yüzden açık). Profil açılacaksa Yerel SEO kararını “Evet” yapın; açılmayacaksa Google servislerinden çıkarın.");
 // Onay bildirim kanalları ↔ Bildirim Merkezi kanalları (karşılığı olmayan her onay kanalı için bir uyarı)
 if(on("approval_channels")&&on("nt_channels")){const MAP={in_app:["in_app"],email:["email"],push:["mobile_push","web_push"],chat:["team_chat"],sms:["sms"]};
  arr("approval_channels").forEach(c=>{let w=MAP[c];if(w&&!w.some(x=>has("nt_channels",x)))pair("approval_channels","nt_channels",U,"Onay kanalı Bildirim Merkezi'nde yok","Onay Bildirim Kanalları'nda “"+lb("approval_channels",c)+"” seçili, ama Bildirim Merkezi › Bildirim Kanalları'nda karşılığı ("+w.map(x=>"“"+lb("nt_channels",x)+"”").join(" ya da ")+") yok. Onay bildirimleri Bildirim Merkezi üzerinden gönderilir; kanalı Bildirim Merkezi'ne ekleyin ya da onay kanallarından çıkarın.")})}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(conflicts);
window.ovConflicts=conflicts;
})();
