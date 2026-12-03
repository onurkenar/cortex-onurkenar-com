/* 9. Kreatif Tasarım menü alanı — arayüz bağlantıları (2026-12-03). Menü alanı "creative" (AREA), şerit düğmesi MODS'tan
   (data-mod="creative", numara MT_NUM.creative = 9), ≤ 900 px çekmecede #sideCreativeBtn → goArea("creative") (#sidePlanBtn'den
   sonra). Pazarlama promptuna KREATİF TASARIM KURALLARI eklenir (içerik üreten oturum marka çizgisine uysun).
   Kaynak docs/v26/v26-creative.{js,css} → docs/kreatif-tasarim/arayuz_ekle.py */
(function(){
function nav(){if(document.getElementById("sideCreativeBtn"))return;let p=document.getElementById("sidePlanBtn"),ref=p?p.nextElementSibling:(document.getElementById("sideTodoBtn")||document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn"));if(!ref&&!p)return;
 let s=document.createElement("button");s.type="button";s.id="sideCreativeBtn";s.textContent="✎  Kreatif Tasarım";s.onclick=()=>goArea("creative");if(p)p.after(s);else ref.parentNode.insertBefore(s,ref)}
function sync(){let s=document.getElementById("sideCreativeBtn");if(!s)return;let on=!configPage.classList.contains("hidden")&&curArea()==="creative";s.classList.toggle("active",on);s.toggleAttribute("aria-current",on)}
const _ab=areaBtn;areaBtn=function(){let r=_ab.apply(this,arguments);sync();return r};
if(typeof mkMarketingPrompt==="function"){const _mp=mkMarketingPrompt;mkMarketingPrompt=function(){let t=_mp.apply(this,arguments);return t+(typeof ktPrompt==="function"?ktPrompt(ktRuleGroups()):"")}}
nav();sync();if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",()=>{nav();sync()});
})();
/* Örtüşen kararlar (2026-12-03, kullanıcı isteği: "örtüşen kararları silmeden aralarına 'Çelişki' uyarısı ve karşılıklı bağlantı ekle"):
   KT_REL ilgili karar çiftleri → her iki kararda "İlgili karar" bağlantısı (.ktRel, yalnız görünüm); KT_CF somut çelişkiler →
   window.GR_EXTRA ile iki karara da uyarı (kendi kutusunda "Kuralı düzenle →" diğer karara gider) ve üst şeritteki çelişki sayacı.
   Değerler değiştirilmez. Test kancaları window.ktRel(id), window.ktConflicts(). */
(function(){
const KT_REL=[
 ["mk_ads_video","kt_subtitles","Videolarda altyazı"],["mk_ads_video","kt_video_flow","Videonun ilk saniyeleri"],["mk_ads_video","kt_ad_rules","Reklam kreatifi kuralları"],["mk_ads_video","kt_cover","Kapak ve küçük resim"],
 ["mk_ads_variants","kt_ad_rules","Reklam kreatifi kuralları"],
 ["mk_meta_creative","mk_sizes","Platform ölçüleri"],["mk_meta_creative","kt_safezone","Güvenli alanlar"],
 ["mk_gads_yt","kt_cover","YouTube küçük resmi"],["mk_gads_yt","kt_video_flow","Video akışı"],
 ["mk_blog_cover","kt_web_visual","Blog kapağı ve paylaşım görseli"],
 ["mk_mail_width","kt_email_visual","E-posta görselleri"],
 ["mk_flyer_sizes","kt_brochure","Broşür / föy düzeni"],["mk_flyer_print","kt_brochure","Basılı ya da dijital föy"],["mk_flyer_print","kt_print_tech","Baskı teknik standardı"],
 ["design_tools","kt_tool","Tasarım ve şablon aracı"],
 ["reading_pattern","mk_fz","F / Z okuma deseni"]];
const REL={};KT_REL.forEach(([a,b,t])=>{(REL[a]=REL[a]||[]).push([b,t]);(REL[b]=REL[b]||[]).push([a,t])});
const st=k=>state[k],on=k=>!!FI[k]&&shown(FI[k])&&isset(FI[k]),has=(k,v)=>{let x=st(k);return Array.isArray(x)?x.includes(v):x===v};
const where=f=>{let s=SI[f.section];return (AREA_LB[AREA(s)]||"Kararlar")+" › "+s.name};
const num=id=>{try{return typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){return""}};
function relHtml(id){let L=(REL[id]||[]).filter(([b])=>FI[b]);if(!L.length)return"";
 return `<div class="ktRel"><b>İlgili karar${L.length>1?"lar":""}</b><ul>${L.map(([b,t])=>{let f=FI[b],n=num(b),vis=shown(f);return `<li><span class="ktRelT">${E(t)}:</span> ${n?`<span class="navNum">${E(n)}</span> `:""}${E(f.label)} <small>${E(where(f))}${vis?"":" · şu an gizli (koşulu sağlanmıyor)"}</small> <button type="button" class="linkBtn" data-v26="view" onclick="goToField('${f.section}','${b}')">Karara git →</button></li>`}).join("")}</ul><p>Bu iki karar birbirini tamamlar; biri değişince diğerini de kontrol edin. Çelişen seçimlerde iki kararın üstünde de uyarı çıkar.</p></div>`}
function deco(root){(root||document).querySelectorAll('.field[data-field-id]').forEach(el=>{let id=el.dataset.fieldId;if(!REL[id])return;let old=el.querySelector(":scope > .ktRel, .ktRel");if(old)old.remove();let h=relHtml(id);if(!h)return;let o=el.querySelector(".options")||el.querySelector(".fnBox");let w=document.createElement("div");w.innerHTML=h;let n=w.firstChild;if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)})}
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{deco(document)}catch(e){}return r};
const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{let el=document.querySelector('.field[data-field-id="'+id+'"]');if(el)deco(el.parentNode)}catch(e){}return r};
window.ktRel=id=>(REL[id]||[]).map(x=>x[0]);
const lb=(k,v)=>String(lab(FI[k],v)).replace(/\s*\(önerilen\)/g,"");
function conflicts(){let W=[],C="Çelişki",U="Uyumsuzluk",pair=(a,b,k,t,m)=>{W.push({id:a,flag:b,k,t,m});W.push({id:b,flag:a,k,t,m})};
 if(on("mk_ads_video")&&on("kt_subtitles")&&has("kt_subtitles","always")&&!has("mk_ads_video","subtitles"))
  pair("mk_ads_video","kt_subtitles",U,"Kreatif Tasarım ile uyumsuz","Kreatif Tasarım › Ekran Yazısı ve Altyazı Stili her videoda altyazı istiyor, ama Pazarlama › Video Reklam Standardı'nda altyazı seçili değil; reklam videoları için iki kural farklı.");
 if(on("mk_ads_video")&&on("kt_ad_rules")&&has("mk_ads_video","brand5")&&has("kt_ad_rules","first_frame"))
  pair("mk_ads_video","kt_ad_rules",C,"Kreatif Tasarım ile çelişiyor","Reklam videosunda marka / ürünün görünme süresi iki kararda farklı: Video Reklam Standardı “ilk 5 saniyede”, Reklam Kreatifi Kuralları “ilk 3 saniyede” diyor. Birini seçin ya da birini kaldırın.");
 if(on("mk_ads_video")&&on("kt_cover")&&!has("mk_ads_video","cover")&&(st("kt_formats")||[]).includes("social_ads"))
  pair("mk_ads_video","kt_cover",U,"Kreatif Tasarım ile uyumsuz","Kreatif Tasarım'da kapak ve küçük resim kuralları var, ama Video Reklam Standardı'nda kapak / küçük resim seçili değil; reklam videolarının kapağı tanımsız kalıyor.");
 if(on("kt_brochure")&&FI.mk_flyer_print&&shown(FI.mk_flyer_print)&&isset(FI.mk_flyer_print)){let pr=st("mk_flyer_print")===true,dg=st("kt_brochure")==="digital";
  if(dg&&pr)pair("kt_brochure","mk_flyer_print",C,"Föy kararıyla çelişiyor","Broşür ve Föy Düzeni “Yalnız dijital PDF”, ama Hizmet Tanıtım Föyü › Basılı Föy “Evet”.");
  if(!dg&&!pr)pair("kt_brochure","mk_flyer_print",C,"Föy kararıyla çelişiyor","Broşür ve Föy Düzeni basılı bir düzen (“"+lb("kt_brochure",st("kt_brochure"))+"”), ama Hizmet Tanıtım Föyü › Basılı Föy “Hayır”.")}
 if(on("kt_brochure")&&on("mk_flyer_sizes")&&st("kt_brochure")!=="digital"&&!st("mk_flyer_sizes").some(v=>v==="a4p"||v==="a4l"))
  pair("kt_brochure","mk_flyer_sizes",C,"Föy ölçüleriyle çelişiyor","Broşür ve Föy Düzeni basılı bir düzen, ama Föy Sayfa Ölçüleri'nde yalnız dijital ölçüler seçili (A4 yok).");
 if(on("kt_tool")&&on("design_tools")&&["figma","mixed"].includes(st("kt_tool"))&&!has("design_tools","figma"))
  pair("kt_tool","design_tools",U,"Tasarım araçlarıyla uyumsuz","Kreatif şablonların ana kaynağı Figma (Şablon Aracı), ama Teknoloji Yığını › Tasarım Araçları'nda Figma seçili değil.");
 if(on("reading_pattern")&&on("mk_fz")&&st("reading_pattern")!==st("mk_fz"))
  pair("reading_pattern","mk_fz",C,"F / Z kararı çelişiyor","F / Z okuma deseni web tasarımında (Tema, Hareket & Tasarım) “"+(st("reading_pattern")?"Evet":"Hayır")+"”, kreatiflerde (Tasarım Teslim Standardı) “"+(st("mk_fz")?"Evet":"Hayır")+"”. Bilerek farklıysa riski kabul edin.");
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(conflicts);
window.ktConflicts=conflicts;
})();
