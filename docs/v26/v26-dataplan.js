/* 12. Yıllık İçerik & Reklam Planı — arayüz, Faz 1 (2026-12-14; kararlar docs/veri-plan/MODUL-PLANI.md).
   - Menü alanı "dataplan" (AREA), şerit düğmesi MODS'tan (data-mod="dataplan", MT_NUM.dataplan = 13), ≤ 900 px çekmecede
     #sideDataplanBtn → goArea("dataplan") (#sideLinkedinBtn'den sonra).
   - 12.1 rehberinin başında “Bu menünün kullandığı kararlar” kartı: plan dönemi (13.1), blog / sosyal sıklık, Google / Meta aylık
     bütçe, dönüşüm olayları, rakip sayısı (9.1) — her biri karara bağlantılı (data-v26="view").
   - Uyarılar GR_EXTRA ile çelişki sayacına: dönem yok, puan / huni toplamı ≠ 100, sıra aralığı ters, “giremediğim” sınırı aralığın
     içinde, kaynak seçili ama erişim yolu yok, rakip listesi boş, bütçe kararı yok, karşılaştırmalı reklam + hukuk akışı yok.
   - Pazarlama promptuna YILLIK İÇERİK VE REKLAM PLANI eklenir.
   Faz 2: Uygulama Promptları kartı ve plan JSON içe aktarma (aşağıda). Test kancası window.VP = {warns, ctx, sum, md, stageMd, stages, issues, fname, imp}.
   Kaynak docs/v26/v26-dataplan.{js,css} → docs/veri-plan/arayuz_ekle.py */
(function(){
const SCOPE="vp_scope";
const on=id=>!!(FI[id]&&shown(FI[id]));
const arr=id=>on(id)&&Array.isArray(state[id])?state[id]:[];
const has=(id,v)=>arr(id).includes(v);
const opt=(id,v)=>(FI[id]&&FI[id].options||[]).find(o=>o.value===v);
const lab=(id,v)=>{let o=opt(id,v);return o?String(o.label).replace(/\s*\(önerilen\)/g,""):String(v)};
const num=x=>{if(x==null||x==="")return null;if(typeof x==="number")return isFinite(x)?x:null;let n=parseFloat(String(x).replace(/\./g,"").replace(",","."));return isFinite(n)?n:null};
const cell=(id,row,col)=>{let v=state[id];return v&&v[row]&&typeof v[row]==="object"?num(v[row][col]):null};
const active=()=>arr("vp_channels").length>0;
/* matris sütun toplamı: hiç değer girilmemişse null */
function sum(id,col){let f=FI[id];if(!f||!on(id))return null;let t=0,any=false;(f.rows||[]).forEach(r=>{let n=cell(id,r.id,col);if(n!=null){t+=n;any=true}});return any?t:null}
const txt=v=>String(v==null?"":v).trim();
const money=v=>{let t=txt(v);return t&&typeof curShow==="function"?curShow(t):t};
function ctx(){
 let R=[];
 const row=(l,v,id)=>R.push({l,v,id});
 row("Plan dönemi (İçerik Planlama › Plan & Dönem)",[txt(state.mk_period_start),txt(state.mk_period_label)].filter(Boolean).join(" · "),"mk_period_start");
 if(has("vp_channels","blog"))row("Blog Yayın Sıklığı",state.mk_blog_cadence?lab("mk_blog_cadence",state.mk_blog_cadence):"","mk_blog_cadence");
 if(has("vp_channels","social"))row("Sosyal Medya Yayın Sıklığı",state.mk_social_cadence?lab("mk_social_cadence",state.mk_social_cadence):"","mk_social_cadence");
 if(has("vp_channels","google_ads"))row("Google Ads Aylık Bütçe",money(state.mk_gads_budget),"mk_gads_budget");
 if(has("vp_channels","meta_ads"))row("Meta Ads Aylık Bütçe",money(state.mk_meta_budget),"mk_meta_budget");if(has("vp_channels","linkedin_ads"))row("LinkedIn Ads Aylık Bütçe",money(state.mk_li_budget),"mk_li_budget");if(has("vp_channels","tiktok_ads"))row("TikTok Ads Aylık Bütçe",money(state.mk_tt_budget),"mk_tt_budget");Object.keys(ADXL).forEach(c=>{if(has("vp_channels",c))row(ADXL[c]+" Aylık Bütçe",xBud(c),"vp_extra_budget")});if(has("vp_channels","youtube"))row("YouTube Yayın Sıklığı",on("vp_yt_freq")&&state.vp_yt_freq?lab("vp_yt_freq",state.vp_yt_freq):"","vp_yt_freq");if(has("vp_channels","email"))row("E-posta Gönderim Sıklığı",state.mk_mail_freq?lab("mk_mail_freq",state.mk_mail_freq):"","mk_mail_freq");
 if(on("vp_value_basis"))row("Değerin esası",state.vp_value_basis?lab("vp_value_basis",state.vp_value_basis):"","vp_value_basis");if(on("vp_lead_cap"))row("Lead karşılama kapasitesi",capTxt(),"vp_lead_cap");if(on("vp_infl_mode"))row("Enflasyon ayarlaması",inflOn()?inflCtx():(state.vp_infl_mode?lab("vp_infl_mode",state.vp_infl_mode):""),"vp_infl_mode");
 row("Dönüşüm Olayları",(Array.isArray(state.mk_conversions)?state.mk_conversions:[]).map(v=>lab("mk_conversions",v)).join(", "),"mk_conversions");
 let LD=load();if(LD)row("Beklenen içerik iş yükü (plan dönemi)",loadTxt(LD)+(LD.roles.some(x=>x.k)?" · kapasite "+LD.roles.filter(x=>x.k).map(x=>`${x.l} ${f1(x.k)} saat`).join(", "):""),FI.ip_lb_plan&&shown(FI.ip_lb_plan)?"ip_lb_plan":(has("vp_channels","blog")?"mk_blog_cadence":"mk_social_cadence"));
 let rv=typeof ocRivals==="function"?ocRivals().length:0;
 row("Rakip Listesi (9.1)",rv?rv+" rakip":"","oc_competitors");
 if(has("vp_channels","awareness"))row("Ana Marka Mesajı (Ortak Bilgiler)",txt(state.oc_key_message).slice(0,90),"oc_key_message");
 return R}
/* ---------- Faz 4: beklenen içerik iş yükü (2026-12-14) ----------
   Pazarlama › blog / sosyal sıklık × plan dönemi (13.1, BL.period) → beklenen yazı / paylaşım sayısı; süre ve rol 13.13 İş Gücü
   (ip_lb_plan: sure / rol, varsayılan blog 240 dk, sosyal 60 dk; rol Pazarlama › Roller'den 13.13 ile aynı tercih sırasıyla),
   kapasite 13.13 kap {rol: saat} (plan dönemi için). Aşım GR_EXTRA'ya, özet bağlam kartına ve Aşama 3 promptuna. */
const RATE={blog:{w2_3:2.5,w1:1,m2:24/52,m1:12/52},social:{w1_2:1.5,w3_4:3.5,w5:5,daily:7},email:{weekly:1,biweekly:0.5,monthly:12/52},youtube:{w1:1,m2:24/52,m1:12/52,q:4/52}};
const LBT={blog:["blog","mk_blog_cadence",240,["editor","copywriter","seo"],"blog yazısı"],social:["sosyal","mk_social_cadence",60,["social","designer","copywriter"],"sosyal paylaşım"],email:["mailing","mk_mail_freq",90,["crm","copywriter"],"e-posta"],youtube:["video","vp_yt_freq",480,["video","producer","designer"],"YouTube videosu"]};
function load(){let P=window.BL&&typeof BL.period==="function"?BL.period():null;if(!P||!DRE0.test(P[0]||"")||!DRE0.test(P[1]||""))return null;
 let days=(new Date(P[1])-new Date(P[0]))/864e5+1;if(!(days>0))return null;let wk=days/7,S=obj(state.ip_lb_plan),rv=Array.isArray(state.mk_roles)?state.mk_roles:[],rows=[];
 const add=(ch,t,dk,pref,nm,n,once)=>{if(!(n>0))return;let m=num(obj(S.sure)[t])||dk,ro=obj(S.rol)[t]||pref.find(x=>rv.includes(x))||rv[0]||"manager";rows.push({ch,nm,n,dk:m,rol:ro,saat:n*m/60,once:!!once})};
 ["blog","social","email","youtube"].forEach(ch=>{if(!has("vp_channels",ch))return;let [t,cf,dk,pref,nm]=LBT[ch],r=RATE[ch][state[cf]];if(r)add(ch,t,dk,pref,nm,Math.round(r*wk))});
 /* tek seferlik işler (2026-12-14): 13.9 / 13.10 kayıtları ve Fırsat Havuzu'ndaki açık yeni sayfa görevleri; süreler 13.13'teki anahtarlarla */
 if(has("vp_channels","google_ads")){let n=0;Object.values(obj(state.ip_gads)).forEach(k=>{n+=Object.keys(obj(k&&k.g)).length});add("google_ads","ads",45,["ads"],"Google reklam grubu (Google Ads Kampanyaları)",n,1)}
 if(has("vp_channels","meta_ads")&&!crHas("meta_ads"))add("meta_ads","meta",60,["designer","ads"],"Meta kreatifi (Meta Ads Kampanyaları)",Object.keys(obj(state.ip_meta_kr)).length,1);
 crLoad(add);
 {let I=pst().items;add("pages","urun",180,["copywriter","editor","web"],"yeni sayfa (Fırsat Havuzu)",Object.keys(I).filter(k=>I[k].page&&!I[k].page.done).length,1)}
 if(!rows.length)return null;let by={};rows.forEach(x=>by[x.rol]=(by[x.rol]||0)+x.saat);
 return {wk:Math.round(wk),rows,roles:Object.keys(by).map(r=>({rol:r,l:FI.mk_roles?lab("mk_roles",r):r,h:by[r],k:num(obj(S.kap)[r])})),on:!!(FI.ip_lb_plan&&shown(FI.ip_lb_plan))}}
const DRE0=/^\d{4}-\d{2}-\d{2}$/;
const f1=n=>(Math.round(n*10)/10).toLocaleString("tr-TR");
function loadTxt(L){return L?L.rows.map(x=>`~${x.n} ${x.nm}`).join(", ")+` · ${f1(L.roles.reduce((a,x)=>a+x.h,0))} saat (${L.wk} hafta)`:""}
function ctxBox(){
 let rows=ctx().map(r=>{let f=FI[r.id];let go=f?`<button type="button" data-v26="view" onclick="goToField('${f.section}','${r.id}')">Karara git →</button>`:"";
  return `<div class="vpCtxRow"><b>${E(r.l)}</b><span${r.v?"":' class="vpMiss"'}>${E(r.v||"Girilmedi")}</span>${go}</div>`}).join("");
 return `<div class="vpCtx"><h3>Bu menünün kullandığı kararlar</h3><p>Yıllık plan bu kararları yeniden sormaz; dönem, içerik sıklığı, reklam bütçesi, dönüşüm olayları ve rakipler buradan alınır. Eksik olanlar planın ilgili bölümünü boş bırakır.</p>${rows}</div>`}
const _gh=guideHtml;guideHtml=function(s){let h=_gh.apply(this,arguments);if(s&&s.id===SCOPE&&SI[SCOPE])h=h.replace(/^(<div class="guide">)/,"$1"+ctxBox());return h};
/* uyarılar */
function warns(){if(!active())return[];let W=[],t="Yıllık plan";
 if(!txt(state.mk_period_start))W.push({id:"vp_channels",k:"Eksik bilgi",t,m:"Plan dönemi girilmedi (İçerik Planlama › Plan & Dönem › Plan Dönemi Başlangıcı): haftalık ve aylık plan bu döneme göre kurulur."});
 let sc=sum("vp_score","w");if(sc!=null&&Math.round(sc)!==100)W.push({id:"vp_score",k:"Uyumsuzluk",t,m:`Fırsat puanı ağırlıklarının toplamı ${sc}; toplam 100 olmalı.`});
 let mx=sum("vp_mix","share");if(mx!=null&&Math.round(mx)!==100)W.push({id:"vp_mix",k:"Uyumsuzluk",t,m:`Huni dağılımının toplamı %${mx}; toplam %100 olmalı.`});
 let fr=on("vp_behind_range")?cell("vp_behind_range","range","from"):null,to=on("vp_behind_range")?cell("vp_behind_range","range","to"):null;
 if(fr!=null&&to!=null&&fr>to)W.push({id:"vp_behind_range",k:"Çelişki",t,m:`“Geride olduğum” sıra aralığı ters: en iyi sıra (${fr}) en kötü sıradan (${to}) büyük.`});
 let nr=on("vp_not_ranking")?num(state.vp_not_ranking):null;
 if(nr!=null&&to!=null&&nr<to)W.push({id:"vp_not_ranking",k:"Çelişki",t,m:`“Sıralamaya giremediğim” sınırı (${nr}) “geride” aralığının içinde kalıyor (en kötü sıra ${to}); sınır aralığın sonuna eşit ya da büyük olmalı.`});
 const ROW={gsc:"gsc",ga4:"ga4",gads:"gads",semrush:"seo_tool",ahrefs:"seo_tool",kwplanner:"kwplanner",bing_wmt:"bing",ai_vis:"ai_tool"};
 if(on("vp_access")){let a=state.vp_access||{},miss=[...new Set(arr("vp_sources").filter(s=>ROW[s]&&!a[ROW[s]]).map(s=>ROW[s]))];
  if(miss.length)W.push({id:"vp_access",k:"Eksik bilgi",t,m:"Seçilen kaynaklardan bazılarının erişim yolu belirlenmedi: "+miss.map(r=>((FI.vp_access.rows||[]).find(x=>x.id===r)||{}).label||r).join(", ")+"."})}
 let needRiv=arr("vp_gap_methods").length||arr("vp_meta_comp").length||arr("vp_g_comp").length;
 if(needRiv&&!(typeof ocRivals==="function"&&ocRivals().length))W.push({id:"vp_gap_methods",k:"Eksik bilgi",t,m:"Rakip analizi ve rakip odaklı reklamlar seçildi ama Rakipler › Rakip Listesi boş."});
 if(on("vp_budget_split")&&state.vp_budget_split){
  if(has("vp_channels","google_ads")&&!txt(state.mk_gads_budget))W.push({id:"vp_budget_split",k:"Eksik bilgi",t,m:"Google Ads aylık bütçesi girilmedi (Google › Google Ads › Aylık Bütçe): yıllık dağılım hesaplanamaz."});
  if(has("vp_channels","meta_ads")&&!txt(state.mk_meta_budget))W.push({id:"vp_budget_split",k:"Eksik bilgi",t,m:"Meta Ads aylık bütçesi girilmedi (Meta › Meta Ads › Aylık Bütçe): yıllık dağılım hesaplanamaz."})}
 if((has("vp_meta_comp","comparative")||has("vp_g_comp","guide_pages")||has("vp_g_comp","brand_search"))&&!(state.mk_legal_on===true||state.mk_flow==="legal"||state.mk_flow_legal_required===true))
  W.push({id:has("vp_meta_comp","comparative")?"vp_meta_comp":"vp_g_comp",k:"Eksik bilgi",t,m:"Karşılaştırma ya da rakip marka hedeflemesi seçildi ama hukuk onay akışı yok (Pazarlama › Hukuk ya da Onay Akışı): bu reklamlar ve sayfalar yayından önce hukuk incelemesinden geçmeli."});
 let LD=load();if(LD&&LD.on){let over=LD.roles.filter(x=>x.k&&x.h>x.k);if(over.length)W.push({id:"vp_mix",k:"Uyumsuzluk",t,m:"Yayın sıklığına göre plan döneminde beklenen içerik iş yükü kapasiteyi aşıyor: "+over.map(x=>`${x.l} ${f1(x.h)} saat (kapasite ${f1(x.k)} saat)`).join("; ")+". Pazarlama'daki sıklığı düşürün ya da İçerik Planlama › Hukuk & İş Gücü'nde kapasiteyi artırın."});
  else if(!LD.roles.some(x=>x.k))W.push({id:"vp_mix",k:"Öneri",t,m:"İçerik Planlama › Hukuk & İş Gücü'nde rol kapasitesi girilmedi; yayın sıklığına göre plan döneminde beklenen içerik iş yükü "+loadTxt(LD)+"."})}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(warns);
/* menü ve pazarlama promptu */
function nav(){if(document.getElementById("sideDataplanBtn"))return;let p=document.getElementById("sideLinkedinBtn")||document.getElementById("sideSalesBtn"),ref=p?null:(document.getElementById("sideTodoBtn")||document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn"));if(!p&&!ref)return;
 let s=document.createElement("button");s.type="button";s.id="sideDataplanBtn";s.textContent="➜  Yıllık İçerik & Reklam Planı";s.onclick=()=>goArea("dataplan");if(p)p.after(s);else ref.parentNode.insertBefore(s,ref)}
function sync(){let s=document.getElementById("sideDataplanBtn");if(!s)return;let o=!configPage.classList.contains("hidden")&&curArea()==="dataplan";s.classList.toggle("active",o);s.toggleAttribute("aria-current",o)}
const _ab=areaBtn;areaBtn=function(){let r=_ab.apply(this,arguments);sync();return r};
if(typeof mkMarketingPrompt==="function"){const _mp=mkMarketingPrompt;mkMarketingPrompt=function(){let t=_mp.apply(this,arguments);return t+(typeof vpPrompt==="function"?vpPrompt(vpRuleGroups()):"")+(typeof ipPrompt==="function"?ipPrompt(ipRuleGroups()):"")}}
nav();sync();if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",()=>{nav();sync()});
/* ---------- Faz 2: 13.x Uygulama Promptları (2026-12-14) ----------
   vp_report rehberinin başında kart: aşama başına prompt (kopyala / indir / önizle), bütün aşamalar tek dosya
   (yillik-plan-<marka>.md), eksik listesi ve plan JSON'unu içe aktarma ({bloglar, paylasimlar} → 13.3 / 13.4'ün kendi içe
   aktarıcıları; {googleAds} → state.ip_gads (+ ip_gads_neg), {metaAds} → state.ip_meta_camps / ip_meta_kr). */
const REP="vp_report";
const labs=id=>{let v=on(id)?state[id]:undefined;return v==null||v===""?[]:(Array.isArray(v)?v:[v]).map(x=>typeof x==="boolean"?(x?"Evet":"Hayır"):lab(id,x))};
const R=id=>{let f=FI[id];return f&&on(id)&&isset(f)?rule(f):""};
const RD=id=>{let f=FI[id];if(!f||!on(id))return "";if(isset(f))return rule(f);return f.default!=null?`${f.label}: ${f.default}${f.unit&&f.unit!=="adet"?" "+f.unit:""} (önerilen değer; karar verilmedi).`:""};
const brand=()=>txt(state.mk_brand_name)||txt(state.project_name);
const site=()=>txt(state.domain_name);
const lines=s=>String(s||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
const env=()=>state.vp_env==="claude_ai"?"claude_ai":"claude_code";
const DIR=()=>env()==="claude_ai"?"":"yillik-plan/";
const fname=()=>"yillik-plan-"+((typeof exSlug==="function"&&exSlug(brand()))||"proje")+".md";
const STAGES=[
 {k:"collect",t:"Veri toplama ve kalite kontrolü",d:"Seçilen kaynaklardan 16 aylık veri, CSV / API / MCP adımları ve veri kalite raporu."},
 {k:"report",t:"Fırsat ve rakip açığı raporu",d:"Eşikler ve puanla fırsat listesi, rakip içerik açığı, organik rakip önerileri; firsatlar.json."},
 {k:"content",t:"İçerik planı (haftalık ve aylık)",d:"Blog, sosyal medya, e-posta, YouTube, SMS, WhatsApp, İşletme Profili ve bağlantı / dijital PR planı; İçerik Planlama › Blog Yazıları / Sosyal Paylaşımlar / Mail Kayıtları'na aktarılacak JSON.",need:()=>["blog","social","email","youtube","sms","whatsapp","gbp","links","customers"].some(c=>has("vp_channels",c))},
 {k:"ads",t:"Reklam planı (haftalık ve aylık)",d:"Google, Meta, LinkedIn, TikTok, Microsoft, pazar yeri ve diğer reklam kanalları, ortaklık ve tavsiye programı, yeniden pazarlama, mevsimsel bütçe, bütçe kaydırma kuralları, haftalık reklam işleri; İçerik Planlama › Google Ads / Meta Ads Kampanyaları'na aktarılacak JSON.",need:()=>["google_ads","meta_ads","linkedin_ads","tiktok_ads","microsoft_ads","marketplace_ads","other_ads","affiliate","referral"].some(c=>has("vp_channels",c))},
 {k:"awareness",t:"Marka bilinirliği planı",d:"Kampanya dönemleri, aylık farkındalık takvimi, video / PR / influencer / etkinlik planı, başlangıç değerleri ve brand lift uygunluğu; Kampanya Dönemleri, bilinirlik takip tablosu ve İçerik Planlama › Sosyal Paylaşımlar / Etkinlik Kayıtları / Meta Ads Kampanyaları kayıtlarına aktarılacak JSON.",need:()=>has("vp_channels","awareness")},
 {k:"merge",t:"Birleştirme ve kontrol",d:"Tek plan JSON'u; tarih, sayı, bütçe, metin sınırı ve hukuk kontrolleri.",need:()=>["content","ads","awareness"].some(k=>{let x=STAGES.find(y=>y.k===k);return x&&x.need()})},
 {k:"summary",t:"Yönetici özeti",d:"Planı onaylayacak kişi için tek sayfalık özet (ya da sunum / e-posta): hedefler, bütçe, kampanyalar, en büyük fırsatlar ve riskler, karar bekleyenler."},
 {k:"review",t:"Aylık kontrol ve çeyreklik yeniden plan",d:"Sıra değişimi, dönüşüm, bütçe sapması; çeyrek sonunda sonraki çeyreğin planı."}];
/* Aşama numarası görünen (koşulu sağlanan) aşamalara göre verilir; seçimden (vp_stages) bağımsızdır. */
const sn=k=>{let L=STAGES.filter(x=>!x.need||x.need()),i=L.findIndex(x=>x.k===k);return i<0?"":String(i+1)};
const ttl=S=>"Aşama "+sn(S.k)+" — "+S.t;
function stages(){let sel=arr("vp_stages");return STAGES.filter(x=>(!x.need||x.need())&&(!sel.length||sel.includes(x.k)))}
const ul=a=>a.filter(Boolean).map(x=>"- "+x).join("\n");
const ol=a=>a.filter(Boolean).map((x,i)=>(i+1)+". "+x).join("\n");
function rivals(){return typeof ocRivals==="function"?ocRivals():[]}
function ctxMd(){
 let L=[],P=[txt(state.mk_period_start),txt(state.mk_period_label)].filter(Boolean).join(" · ");
 L.push("Marka: "+(brand()||"—"),"Site: "+(site()||"—"),"Plan dönemi (İçerik Planlama › Plan & Dönem): "+(P||"girilmedi — kullanıcıya sor"),"Geçmiş veri penceresi: bugünden geriye 16 ay; aynı aylar önceki yılın aynı aylarıyla karşılaştırılır.");
 let ch=labs("vp_channels");if(ch.length)L.push("Planlanan kanallar: "+ch.join(", "));
 let g=labs("vp_goals");if(g.length)L.push("İş hedefi: "+g.join(", "));
 if(arr("vp_regions").length){let oreg=state.operating_region?lab("operating_region",state.operating_region):"";L.push("Hizmet coğrafyası: "+(oreg||"—")+(regRows().length?"; plan bölgeleri: "+regTxt():""))}
 let mg=window.REC&&REC.ip_ms_goals&&FI.ip_ms_goals&&shown(FI.ip_ms_goals)&&REC.ip_ms_goals.isset()?REC.ip_ms_goals.rule():"";if(mg)L.push("İçerik Planlama › Ölçüm: "+mg+" (plan dönemi hedefleri; yıllık hedefler bunlarla tutarlı kurulur)");
 {let cs=R("vp_conv_source");if(cs)L.push(cs.replace(/\.$/,""))}
 {let pc=promoCtx();if(pc)L.push(pc)}
 if(has("vp_channels","sms"))L.push("SMS (Pazarlama › SMS): "+([labs("mk_sms_freq").length?"frekans sınırı "+labs("mk_sms_freq").join(", "):"frekans sınırı seçilmedi",labs("mk_sms_hours").length?"gönderim zamanı "+labs("mk_sms_hours").join(", "):""].filter(Boolean).join("; ")));
 if(has("vp_channels","whatsapp"))L.push("WhatsApp (Meta Servisleri): "+(labs("mt_wa_platform").length?labs("mt_wa_platform").join(", "):"platform seçilmedi"));
 {let rc=riskCtx();if(rc)L.push(rc)}
 {let ac=affCtx();if(ac)L.push(ac)}
 {let lc=lkCtx();if(lc)L.push(lc)}
 {let pc=prCtx();if(pc)L.push(pc)}
 {let cc=cuCtx();if(cc)L.push(cc)}
 {let gc=lgCtx();if(gc)L.push(gc)}
 {let kc=crCtx();if(kc)L.push(kc)}
 ownCtx().forEach(x=>L.push(x));
 let cv=(Array.isArray(state.mk_conversions)?state.mk_conversions:[]).map(v=>lab("mk_conversions",v));if(cv.length)L.push("Dönüşüm olayları: "+cv.join(", "));
 if(has("vp_channels","blog")&&state.mk_blog_cadence)L.push("Blog yayın sıklığı: "+lab("mk_blog_cadence",state.mk_blog_cadence));
 if(has("vp_channels","social")&&state.mk_social_cadence)L.push("Sosyal medya yayın sıklığı: "+lab("mk_social_cadence",state.mk_social_cadence));
 if(has("vp_channels","google_ads"))L.push("Google Ads aylık bütçe: "+(money(state.mk_gads_budget)||"girilmedi"));
 if(has("vp_channels","meta_ads"))L.push("Meta Ads aylık bütçe: "+(money(state.mk_meta_budget)||"girilmedi"));if(has("vp_channels","linkedin_ads"))L.push("LinkedIn Ads aylık bütçe: "+(money(state.mk_li_budget)||"girilmedi"));if(has("vp_channels","tiktok_ads"))L.push("TikTok Ads aylık bütçe: "+(money(state.mk_tt_budget)||"girilmedi"));if(on("vp_value_basis")&&state.vp_value_basis)L.push("Dönüşüm değerinin esası: "+lab("vp_value_basis",state.vp_value_basis));if(on("vp_lead_cap"))L.push("Lead karşılama kapasitesi: "+(capTxt()||"girilmedi"));if(on("vp_plan_versions"))L.push("Yürürlükteki plan sürümü: "+(govCur()||"onaylanmış sürüm yok"));if(inflOn())L.push("Enflasyon ayarlaması: "+inflCtx());if(prodRows().length)L.push("Ürün / hizmet öncelikleri: "+prodTxt());if(offRows().length)L.push("Geleneksel medya, etkinlik ve sponsorluk bütçesi: "+offRows().map(r=>r.l+" "+r.t).join("; "));Object.keys(ADXL).forEach(c=>{if(has("vp_channels",c))L.push(ADXL[c]+" aylık bütçe: "+(xBud(c)||"girilmedi"))});if(has("vp_channels","youtube"))L.push("YouTube yayın sıklığı: "+(on("vp_yt_freq")&&state.vp_yt_freq?lab("vp_yt_freq",state.vp_yt_freq):"seçilmedi"));if(has("vp_channels","email"))L.push("E-posta gönderim sıklığı: "+(state.mk_mail_freq?lab("mk_mail_freq",state.mk_mail_freq):"seçilmedi"));
 if(typeof mkAud==="function"){let a="";try{a=mkAud()}catch(e){}if(a)L.push("Hedef kitle: "+a)}
 let sv=lines(state.oc_services).slice(0,40),kw=lines(state.oc_keywords).slice(0,60),rv=rivals();
 if(has("vp_channels","awareness")){[["oc_key_message","Ana marka mesajı"],["oc_tagline","Kısa tanıtım"],["brand_tone","Marka ses tonu"],["brand_personality","Marka kişiliği"],["brand_address","Hitap şekli"]].forEach(([id,l])=>{let v=labs(id).join(", ");if(v)L.push(l+" (Ortak Bilgiler): "+v.slice(0,400))});
  ["mk_gads_budget","mk_meta_budget","mk_li_budget","mk_tt_budget"].forEach((id,i)=>{let v=money(state[id]);if(v&&!has("vp_channels",["google_ads","meta_ads","linkedin_ads","tiktok_ads"][i]))L.push(["Google Ads","Meta Ads","LinkedIn Ads","TikTok Ads"][i]+" aylık bütçe: "+v)})}
 let o="## Bağlam\n"+ul(L);
 if(sv.length)o+="\n\n### Ürün / hizmetler (Ürün ve Hizmetler › “Ad | sayfa adresi”)\n"+ul(sv);
 if(kw.length)o+="\n\n### Mevcut hedef sorgular (Ortak Bilgiler)\n"+ul(kw);
 o+="\n\n### Rakipler (Rakip Listesi)\n"+(rv.length?ul(rv.map(r=>r.ad+(r.url?" — "+r.url:"")+(r.tur?" ("+r.tur+")":""))):"- Liste boş: rakip analizi yapılmadan önce kullanıcıdan rakipleri iste.");
 return o+perfCtx()+poolCtx()}
function rulesMd(){let g=typeof vpRuleGroups==="function"?vpRuleGroups():[];return "## Bu menünün kuralları\n"+(g.length?mkRuleText(g):"(Karar verilmedi.)")}
function workMd(){let rv=rivals().map(r=>r.ad).filter(Boolean),u=on("vp_unit_budget")&&state.vp_unit_budget!=null&&state.vp_unit_budget!==""?String(state.vp_unit_budget):"";
 return "## Çalışma kuralları\n"+ol([VP_HEAD,
  "Her aşamanın sonunda “Aşama raporu” ver: ne yaptın, hangi dosyaları ürettin, kanıt (satır sayıları, örnekler), eksikler ve sorular. Kullanıcı “devam” demeden sonraki aşamaya geçme.",
  env()==="claude_ai"?"Kullanıcının yüklediği CSV dosyalarını oku; çıktıları indirilebilir dosya olarak ver.":"Ham veriyi "+DIR()+"veri/ klasörüne, raporları ve JSON'ları "+DIR()+" klasörüne yaz; var olan dosyanın üzerine yazmadan önce sor.",
  "MCP bağlantılarında yalnız okuma yap; hesap, kampanya ya da bütçe değiştirme. Bağlantı yoksa ya da yetki hatası alırsan dur ve kullanıcıya CSV yolunu öner.",
  u?"SEO aracı API birimi harcaması bu aşamada en çok "+u+" birim; sınıra yaklaşınca dur, harcamayı raporla ve onay iste.":"",
  "Kişisel veri işleme: analitik ve reklam verisinde kişi düzeyinde veri isteme ve rapora yazma.",privTxt(),
  rv.length?"Reklam metinlerinde, görsellerde ve açılış sayfası metinlerinde şu rakip adlarını ve markalarını kullanma: "+rv.join(", ")+".":"Reklam metinlerinde rakip adı, markası ya da logosu kullanma.",
  "Plana giren her konu bir fırsata (FR-…) ya da bir karara dayanmalı; dayanaksız konu ekleme."])}
const AROW={gsc:"gsc",ga4:"ga4",gads:"gads",semrush:"seo_tool",ahrefs:"seo_tool",kwplanner:"kwplanner",bing_wmt:"bing",ai_vis:"ai_tool"};
const ACC=s=>{let r=AROW[s],a=state.vp_access||{};return r?a[r]||"":"crawl"};
function srcStep(s){const m=ACC(s),D=DIR()+"veri/";
 const via={mcp:"MCP bağlantısıyla",csv:"CSV dışa aktarımıyla",api:"API ile",crawl:"tarayarak"}[m]||"erişim yolu seçilmedi — kullanıcıya sor";
 const T={
  gsc:{mcp:"Search Console için hazır MCP yoksa API ya da CSV yoluna geç.",
       csv:`Search Console › Performans › Arama sonuçları; tarih: son 16 ay; Sorgular ve Sayfalar tablolarını ayrı ayrı dışa aktar (${D}gsc-sorgular.csv, ${D}gsc-sayfalar.csv). Arayüz en çok 1.000 satır verir; daha fazlası gerekiyorsa API yoluna geç ve bunu raporda belirt. Aynı ayları karşılaştırmak için aylık dönemlerle ayrı dışa aktarım iste.`,
       api:"Search Analytics API (searchanalytics.query): boyutlar query, page, date; tür web; son 16 ay; istek başına en çok 25.000 satır, startRow ile sayfala; günlük satır sınırını aşma. Kimlik bilgisi yalnız ortam değişkeninde."},
  ga4:{mcp:"Google Analytics MCP ile rapor çalıştır: boyutlar landingPage, sessionDefaultChannelGroup, yearMonth; metrikler sessions, keyEvents, totalRevenue; son 16 ay.",
       csv:`GA4 › Raporlar › Etkileşim › Açılış sayfası; son 16 ay; ikincil boyut oturum varsayılan kanal grubu; ${D}ga4-acilis.csv.`,
       api:"GA4 Data API runReport: aynı boyut ve metrikler; kimlik bilgisi ortam değişkeninde."},
  gads:{mcp:"Google Ads MCP ile arama terimi raporu: search_term_view — arama terimi, kampanya, reklam grubu, tıklama, maliyet, dönüşüm, dönüşüm değeri, ay segmenti; son 16 ay.",
        csv:`Google Ads › Kampanyalar › Öngörüler ve raporlar › Arama terimleri; son 16 ay, ay segmentiyle; ${D}ads-arama-terimleri.csv (menü adları değişebilir; bulamazsan kullanıcıya sor).`,
        api:"Google Ads API GAQL: search_term_view sorgusu; geliştirici jetonu ve OAuth kimlik bilgisi yalnız ortam değişkeninde."},
  semrush:{x:`Semrush: kendi alan adının organik konumları, rakiplerle kelime açığı (Keyword Gap) ve rakiplerin en çok trafik alan sayfaları; veritabanı hedef ülke; rakip başına en çok ${num(state.vp_gap_limit)||200} sayfa. Çıktı ${D}semrush-*.csv.`},
  ahrefs:{x:`Ahrefs: Organic keywords, Content Gap ve rakiplerin Top pages raporu; ülke hedef pazar; rakip başına en çok ${num(state.vp_gap_limit)||200} sayfa. Çıktı ${D}ahrefs-*.csv.`},
  kwplanner:{x:`Anahtar Kelime Planlayıcı › Yeni anahtar kelimeler keşfedin › Web sitesiyle başlayın: her rakip adresi ve kendi siten; konum ve dil hedef pazar; aylık arama aralığı ve sayfa üstü teklif aralığı. Çıktı ${D}kwp-*.csv.`},
  bing_wmt:{mcp:"Bing Webmaster Tools için katalogda hazır MCP yoksa CSV yoluna geç.",
       csv:`Bing Webmaster Tools › Search Performance (sorgu ve sayfa) ve AI Performance raporları; raporun verdiği en uzun dönem; ${D}bing-sorgular.csv, ${D}bing-ai.csv (menü adları değişebilir; dışa aktarım yoksa kullanıcıdan ekran tablosunu iste).`,
       api:"Bing Webmaster Tools API; AI Performance verisi API'de yoksa CSV yoluna geç. API anahtarı yalnız ortam değişkeninde."},
  ai_vis:{mcp:"Yapay zekâ görünürlük aracının MCP bağlantısıyla (ör. Semrush, Ahrefs, Peec AI, Profound) markanın ve 9.1'deki rakiplerin izlenen sorulardaki anılma ve kaynak gösterilme verisini al; değerler aracın soru örneklemine dayanan tahmindir.",
       csv:`Yapay zekâ görünürlük aracının marka / rakip raporunu dışa aktar: ${D}ai-gorunurluk.csv.`,
       api:"Aracın resmî API'si; anahtar yalnız ortam değişkeninde."},
  crawl:{x:`Rakiplerin /sitemap.xml dosyalarını ve blog sayfalarını oku; robots.txt'e uy, saniyede en çok 1 istek; yalnız adres, başlık, H1, H2 ve tarih kaydet, içerik kopyalama. Çıktı ${D}rakip-konulari.csv.`}};
 let t=T[s]||{},x=t.x||t[m]||"Erişim yolu seçilmedi; kullanıcıya hangi yolla okunacağını sor.";
 return `${lab("vp_sources",s)} (${via}): ${x}`}
function stage(k){
 if(k==="collect")return ol(arr("vp_sources").map(srcStep))+(cuCollectTxt()?"\n\n"+cuCollectTxt():"")+(has("vp_kw_types","ai_answers")&&has("vp_sources","gsc")?"\n\nYapay zekâ görünürlüğü: Search Console › Generative AI performance ve Insights raporlarından AI Overviews / AI Mode sorgu gruplarını ve gösterim paylarını (yapay zekâ yanıtlarının siteye bağlantı verme oranı) da al; dışa aktarım ya da API'de yoksa kullanıcıdan ekran tablosunu iste.":"")+"\n\nVeri kalite kontrolleri: "+(R("vp_quality")||"marka / marka dışı ayrımı ve aynı ay karşılaştırması.")+`\n\nÇıktı: ${DIR()}veri-kalite-raporu.md — tablo: Kaynak | Dönem | Yol | Satır | Sınırlama / eksik. Kaynak erişilemiyorsa tahmin yapma, eksik olarak yaz.`;
 if(k==="report"){let fr=cell("vp_behind_range","range","from"),to=cell("vp_behind_range","range","to");
  return ul([R("vp_intent_rules"),R("vp_triggers"),R("vp_score"),R("vp_brand_terms"),RD("vp_min_volume"),`“Geride olunan” kelimeler: ortalama ${fr??4}–${to??20}. sıra${fr==null&&to==null?" (önerilen değer; karar verilmedi)":""}.`,RD("vp_not_ranking"),RD("vp_max_kd"),R("vp_kw_types"),R("vp_gap_methods"),RD("vp_gap_limit"),regPlanTxt(),prodReportTxt(),paidOrgReportTxt(),lkReportTxt(),prReportTxt(),lgReportTxt(),valTxt()?"Dönüşüm değerleri: "+valTxt()+". Fırsat puanındaki dönüşüm etkeni beklenen değerle ağırlıklandırılır; firsat-raporu.md'de fırsat başına tahmini aylık değer (tahmini tıklama × dönüşüm oranı × dönüşüm değeri; varsayımlar yazılır) gösterilir.":"",has("vp_kw_types","ai_answers")?"Yapay zekâ görünürlüğü fırsatları raporda ayrı bölümdür: konu / sorgu grubu, gösterim payı ya da anılma, kaynak gösterilen rakip, öneri.":"","Her fırsatın işlem türü yazılır: mevcut sayfa varsa ve sorun sıra, tıklama oranı, düşüş, kanibalizasyon ya da yapay zekâ görünürlüğüyse “guncelle”; mevcut sayfa yoksa işlem ya da ticari niyetli kelimede yeni hizmet, kategori, lokasyon ya da açılış sayfası gerekiyorsa “yeni_sayfa”, bilgi niyetinde “yeni” (blog)."])
  +`\n\nÇıktılar:\n- ${DIR()}firsat-raporu.md: 1 Özet (en yüksek puanlı 20 fırsat), 2 Geride olunan kelimeler, 3 Sıralamaya girilemeyen yüksek hacimli kelimeler, 4 Rakip içerik açığı (rakip başına), 5 Kanibalizasyon ve düşen sayfalar, 6 Organik rakip önerileri (9.1'de olmayanlar), 7 Uzun vadeli liste, 8 Veri sınırlamaları.\n- ${DIR()}firsatlar.json: {"tarih":"YYYY-AA-GG","firsatlar":[{"id":"FR-001","kelime":"…","hacim":0,"sira":null,"url":"…","bolge":null,${prodOn()?'"urun":null,':""}"niyet":"islem|ticari|bilgi|navigasyon","donusum":true,"zorluk":null,"puan":0,"tur":"yakin_sira|siralamada_yok|dusuk_ctr|kanibalizasyon|dusen|reklamda_kanitli|serp|rakip_acigi|yz_gorunurluk","rakip":"…","oneri":"…","islem":"yeni|yeni_sayfa|guncelle","kanal":"blog|reklam|ikisi","tahminiDeger":null,"tahmin":true}]} — tahmin: değer SEO aracından geliyorsa true; bolge: fırsat bir Plan Bölgesi'ne özgüyse o bölgenin adı, değilse null;${prodOn()?" urun: fırsatın bağlı olduğu ürün / hizmet (ürün / hizmet kodu — SKU"+(window.SKU?window.SKU.list():"")+"), genel fırsatta null;":""} tahminiDeger: dönüşüm değeri girilmişse fırsatın tahmini aylık değeri (sayı), yoksa null. Puan ve etken değerleri ayrı sütun olarak md raporunda da gösterilir. Havuzda var olan fırsatlarda aynı kimliği kullan, vazgeçilenleri önerme. Kullanıcı bu dosyayı Cortex › Yıllık İçerik & Reklam Planı › Fırsat Havuzu'na içe aktarır.`}
 if(k==="content"){let J=[];if(has("vp_channels","blog")&&typeof window.blPrompt==="function")J.push("Blog kayıtları biçimi (İçerik Planlama › Blog Yazıları):\n"+window.blPrompt());if(has("vp_channels","social")&&typeof window.spPrompt==="function")J.push("Sosyal paylaşım biçimi (İçerik Planlama › Sosyal Paylaşımlar):\n"+window.spPrompt());if(has("vp_channels","email")&&typeof window.mlPrompt==="function")J.push("Mailing kayıtları biçimi (İçerik Planlama › Mail Kayıtları):\n"+window.mlPrompt());
  return ul([has("vp_channels","blog")&&state.mk_blog_cadence?"Blog: "+lab("mk_blog_cadence",state.mk_blog_cadence)+" (Pazarlama kararı; aşma).":"",has("vp_channels","social")&&state.mk_social_cadence?"Sosyal medya: "+lab("mk_social_cadence",state.mk_social_cadence)+" (Pazarlama kararı; aşma).":"",prodContentTxt(),promoContentTxt(),msgContentTxt(),gbpContentTxt(),affContentTxt(),lkContentTxt(),prContentTxt(),cuContentTxt(),lgContentTxt(),riskContentTxt(),ownStageTxt("content"),R("vp_mix"),R("vp_new_vs_refresh"),R("vp_clusters"),R("vp_social_from_blog"),R("vp_seasonality"),has("vp_regions","location_pages")?"Lokasyon sayfaları: Fırsat Havuzu'ndaki hizmet × bölge fırsatları yeni sayfa görevi (tür: Lokasyon sayfası) olarak planlanır; yalnız yer adı değiştirilmiş benzer sayfa üretilmez.":"",has("vp_channels","email")?"E-posta: "+(state.mk_mail_freq?lab("mk_mail_freq",state.mk_mail_freq)+" (Pazarlama › Mailing kararı; aşma)":"gönderim sıklığı seçilmedi — kullanıcıya sor")+". "+R("vp_email"):"",has("vp_channels","youtube")?"YouTube: "+(on("vp_yt_freq")&&state.vp_yt_freq?R("vp_yt_freq"):"yayın sıklığı seçilmedi — kullanıcıya sor.")+" "+R("vp_yt_plan")+" Videolar İçerik Planlama'da kayıt türü olmadığı için plan-icerik.json'a yazılmaz; icerik-plani.md'nin haftalık planında kanal “YouTube” satırı olarak verilir (başlık, hedef kelime, bağlı yazı / sayfa, Shorts sayısı).":"",(()=>{let L=load();return L?"Plan dönemi ("+L.wk+" hafta) için yayın sıklığından beklenen: "+loadTxt(L)+(L.roles.some(x=>x.k)?"; Hukuk & İş Gücü kapasitesi: "+L.roles.filter(x=>x.k).map(x=>`${x.l} ${f1(x.k)} saat`).join(", ")+" — plan bunu aşmaz, aşıyorsa sayıyı düşür ve raporda belirt.":"; İçerik Planlama › Hukuk & İş Gücü'nde kapasite tanımlıysa plan onu aşmaz."):"İçerik Planlama › Hukuk & İş Gücü'nde kapasite tanımlıysa haftalık iş yükü onu aşmaz; aşıyorsa sayıyı düşür ve raporda belirt."})(),"Konular firsatlar.json'daki puan sırasıyla ve mevsimselliğe göre haftalara yerleşir; her içerik bir fırsat kimliği (FR-…) taşır."])
  +`\n\nÇıktılar:\n- ${DIR()}icerik-plani.md: Aylık özet (Ay | Tema | Blog | Güncelleme | Sosyal${has("vp_channels","youtube")?" | YouTube":""} | Öne çıkan fırsatlar) ve haftalık plan (ISO hafta | Tarih | Kanal | Başlık / konu | Hedef kelime | Fırsat | Huni).\n- ${DIR()}plan-icerik.json: {"bloglar":[…],"paylasimlar":[…]${has("vp_channels","email")?',"mailing":[…]':""}} — alanlar aşağıdaki biçimde. Bu dosya Cortex › Yıllık İçerik & Reklam Planı › Uygulama Promptları › “Plan JSON'unu içe aktar” ile İçerik Planlama › Blog Yazıları / Sosyal Paylaşımlar${has("vp_channels","email")?" / Mail Kayıtları":""} kayıtlarına aktarılır; haftalık ve aylık görünüm Takvim'de oluşur.`+(J.length?"\n\n"+J.join("\n\n"):"")}
 if(k==="ads"){let g=has("vp_channels","google_ads"),m=has("vp_channels","meta_ads"),li=has("vp_channels","linkedin_ads"),tt=has("vp_channels","tiktok_ads"),ms=has("vp_channels","microsoft_ads"),mp=has("vp_channels","marketplace_ads"),ot=has("vp_channels","other_ads"),objs=(FI.mk_meta_objectives&&FI.mk_meta_objectives.options||[]).map(o=>o.value+" ("+String(o.label).replace(/\s*\(önerilen\)/g,"")+")").join(", ");
  return ul([R("vp_budget_split"),g?R("mk_gads_bidding"):"",g?R("mk_gads_troas"):"",m?R("mk_meta_bidding"):"",m?R("mk_meta_roas"):"",g?R("vp_search"):"",g?R("vp_g_comp"):"",g?R("vp_pmax"):"",g?R("vp_g_refresh"):"",g?R("vp_g_refresh_rules"):"",g?paidOrgAdsTxt():"",m?R("vp_meta_comp"):"",m?R("vp_meta_cat"):"",m?R("vp_meta_refresh"):"",li?R("vp_li_plan"):"",tt?R("vp_tt_plan"):"",ms?R("vp_ms_plan"):"",mp?R("vp_mp_plan"):"",mp&&has("vp_mp_plan","acos")?acosTxt():"",(ms||mp||ot)?"Diğer reklam kanallarının aylık bütçesi: "+xBudTxt()+". Microsoft Ads, pazar yeri ve diğer kanalların kampanyaları plan-reklam.json'a yazılmaz; reklam-plani.md'de kampanya, ürün / kitle ve bütçe payı tablosu olarak verilir"+(ms&&has("vp_ms_plan","import")?"; Microsoft arama kampanyaları Google kampanyalarının içe aktarılmasıyla kurulur ve bütçesi içe aktarmadan sonra bu tutara göre düzeltilir":"")+".":"",rlAdsTxt(),liftAdsTxt(),lpAdsTxt(),ltvAdsTxt(),capAdsTxt(),cutAdsTxt(),inflAdsTxt(),prodAdsTxt(),promoAdsTxt(),affAdsTxt(),lgAdsTxt(),crAdsTxt(),riskAdsTxt(),ownStageTxt("ads"),R("vp_rt_audiences"),R("vp_rt_rules"),has("vp_regions","budget_split")?regPlanTxt():"",scenTxt(),
   valTxt()?"Bütçe kampanyalar arasında beklenen değere göre dağıtılır (dönüşüm değerleri: "+valTxt()+"); reklam panellerine dönüşüm değeri gönderilir."+(beTxt()?" "+beTxt():""):"",
   (li||tt)?"LinkedIn ve TikTok kampanyaları plan-reklam.json'a yazılmaz; reklam-plani.md'de kampanya, kitle, reklam türü ve bütçe payı tablosu olarak verilir"+(li?" (LinkedIn kampanyaları LinkedIn › Uygulama Promptu'yla kurulur)":"")+".":"",
   g&&arr("vp_rt_audiences").length?"Google yeniden pazarlama kampanyaları googleAds'te tur \"remarketing\" olarak yazılır.":"",
   (()=>{let L=load(),a=L?L.rows.filter(x=>x.once&&(x.ch==="google_ads"||x.ch==="meta_ads")):[];return a.length?"Kayıtlı reklam işleri (Hukuk & İş Gücü süreleriyle): "+a.map(x=>`~${x.n} ${x.nm} — ${f1(x.saat)} saat`).join(", ")+"; haftalık reklam takvimindeki kreatif üretimi ve kurulum işleri Hukuk & İş Gücü kapasitesini aşmaz.":""})(),
   (li||tt||has("vp_channels","awareness"))?"LinkedIn, TikTok ve bilinirlik videolarının üretim süresi İçerik Planlama › Hukuk & İş Gücü'nde tanımlı değil: reklam-plani.md'de iş başına tahmini saat ayrıca yazılır, varsayım olduğu belirtilir ve haftalık iş yüküne eklenir.":"",
   offTxt(),
   g?"Google arama reklam grupları firsatlar.json'daki işlem / ticari niyetli ve dönüşüm kanıtlı fırsatlardan kurulur; organikte sıralamaya girene kadar reklamla desteklenecek kelimeler ayrıca işaretlenir.":"",
   g&&has("vp_g_comp","url_segment")?"Rakip URL özel segmentiyle kurulacak Demand Gen / Video kampanyaları İçerik Planlama › Google Ads Kampanyaları'nda tutulmaz: yalnız raporda (kitle tanımı, kreatif ihtiyacı, bütçe payı) yazılır.":"",
   "Hukuk onayı gereken kalemler (karşılaştırma, rakip marka kelimesi, iddia içeren metin) raporda ayrı listelenir; iddialar için ispat belgesi istenir."])
  +`\n\nÇıktılar:\n- ${DIR()}reklam-plani.md: aylık bütçe tablosu (Ay | ${[g&&"Google",m&&"Meta",li&&"LinkedIn",tt&&"TikTok",ms&&"Microsoft",mp&&"Pazar yeri",ot&&"Diğer"].filter(Boolean).join(" | ")} | Toplam | Gerekçe — ${inflOn()?"aylık bütçeler enflasyon ayarıyla artar, yıllık toplam buna göre":"aylık bütçe kararlarının 12 katı korunur"}), haftalık reklam takvimi (ISO hafta | Kanal | Kampanya | İş: açılış / test / kreatif yenileme / bütçe değişimi), kampanya yapısı, hukuk onayı listesi.\n- ${DIR()}plan-reklam.json (yalnız JSON; olmayan kanalın anahtarını yazma):\n{`
  +(g?`\n  "googleAds": {"kampanyalar":[{"id":"K-01 (yalnız var olanı güncellerken)","tur":"search|pmax|remarketing","konu":"…","ad":"(boşsa Cortex önerir)","pay":"yüzde, sayı","gerekce":"…","negatifler":["…"],"gruplar":[{"ad":"…","url":"açılış sayfası","yol":"parca1/parca2 (her biri ≤ 15)","basliklar":["≤ 30 karakter, 3–15 adet"],"aciklamalar":["≤ 90 karakter; arama 2–4, PMax 2–5 ve en az biri ≤ 60"],"uzunBasliklar":["≤ 90, yalnız PMax / yeniden pazarlama, 1–5"],"anahtarlar":["[tam eşleme]","\\"sıralı eşleme\\""],"temalar":["PMax arama teması ≤ 80, en çok 50"],"negatifler":["…"]}]}],"negatifler":["hesap düzeyi negatif"]}${m?",":""}`:"")
  +(m?`\n  "metaAds": {"kampanyalar":[{"amac":"şu değerlerden biri: ${objs}","konu":"…","ad":"(boşsa Cortex önerir)","pay":"yüzde","sayfa":"açılış sayfası","gerekce":"…","setler":[{"ad":"…","kitle":"…","pay":"yüzde"}]}],"kreatifler":[{"ad":"…","kampanya":"kampanyanın ad ya da konusu","birincil":"birincil metin (ilk 125 karakter akışta görünür)","baslik":"≤ 40","aciklama":"≤ 30","buton":"Teklif Al | Daha Fazla Bilgi Al | Kaydol | Bize Ulaşın | Şimdi Ara | Mesaj Gönder | WhatsApp Mesajı Gönder | İndir | Şimdi Başvur | Rezervasyon Yap | Alışveriş Yap","gorsel":"görsel / video brief'i","olcu":"p45 | sq | v916 | carousel | v45 | collection"}]}`:"")+"\n}"+(g||m?"":(liftOn()||lpOn()?"\n(Bu planda Google ve Meta yok: plan-reklam.json'a yalnız test ve açılış sayfası anahtarlarını yaz.)":"\n(Bu planda Google ve Meta yok: plan-reklam.json yazma.)"))}
 if(k==="awareness")return awStage();
 if(k==="summary")return sumStage();
 if(k==="merge")return ol(["Önceki aşamaların JSON'larını tek dosyada birleştir: "+DIR()+"plan.json = {\"bloglar\", \"paylasimlar\", \"googleAds\", \"metaAds\""+(has("vp_channels","email")?", \"mailing\"":"")+(scenOn()?", \"senaryolar\"":"")+(has("vp_channels","awareness")?", \"donemler\", \"etkinlikler\", \"takip\"":"")+(liftOn()?", \"artisTestleri\"":"")+(lpOn()?", \"acilisSayfalari\", \"sayfaTestleri\"":"")+(on("vp_plan_versions")?", \"surum\", \"planSurumleri\"":"")+"} (olmayan anahtarı yazma; aynı tarihte aynı kanalda içerik ve marka paylaşımı çakışıyorsa birini kaydır).","Tarihler plan dönemi içinde mi, aynı gün aynı kanalda çakışma var mı?","Haftalık ve aylık içerik sayıları Pazarlama'daki sıklık kararlarını aşıyor mu?","Aylık reklam bütçeleri toplamı yıllık bütçeyi (aylık bütçe × 12) aşıyor mu, kampanya payları %100 ediyor mu?","Google başlık ≤ 30, açıklama ≤ 90, tema ≤ 80; Meta başlık ≤ 40, açıklama ≤ 30 sınırları tutuyor mu?","Reklam metinlerinde rakip adı, markası ya da logosu geçiyor mu? Geçiyorsa çıkar.","Hukuk onayı gereken kalemler işaretli mi?",has("vp_channels","awareness")?"Marka bilinirliği: kampanya dönemlerinin bütçe payları toplamı %100'ü aşıyor mu, farkındalık ve performans bütçeleri toplamı aylık bütçe kararlarını aşıyor mu, influencer paylaşımlarında “Reklam” ya da “Tanıtım” etiketi ve reklam verenin adı var mı (Yönetmelik m. 23/A), yapay zekâ karakteri etiketlendi mi (m. 18/8)?":""])+`\n\nÇıktı: ${DIR()}kontrol-raporu.md (bulunan ve düzeltilen sorunlar). Ardından kullanıcıya plan.json'u Cortex › Yıllık İçerik & Reklam Planı › Uygulama Promptları › “Plan JSON'unu içe aktar” kutusuna yüklemesini söyle.`;
 if(k==="review")return ul([R("vp_review"),"Bu ayın verisini Aşama "+sn("collect")+"'deki yollarla al (yalnız son ay ve önceki yılın aynı ayı).","firsatlar.json'daki her fırsatın sırasını güncelle: sıralamaya giren, yükselen, düşen; yayımlanan içeriklerin ilk 4 haftalık sonucu.",R("vp_targets")?"Yıllık hedeflere göre ilerleme: "+R("vp_targets"):"Yıllık hedef tanımlanmadıysa önceki yılın aynı dönemine göre ilerleme yaz.","Reklam: bütçe sapması, sonuç başına maliyet, kreatif yorgunluğu; değişiklik önerilerini gerekçesiyle yaz (uygulama kullanıcı onayıyla).","Bu ayın sonuçlarını "+DIR()+"plan-performans.json olarak ver: {"+(rlOn()?"\"butceKaydirma\":[…], ":"")+"\"performans\":[{\"ay\":\"YYYY-AA\",\"organikTiklama\":0,\"organikDonusum\":0,\"reklamHarcama\":0,\"reklamDonusum\":0,\"reklamDegeri\":0,"+perfKeys()+"\"not\":\"…\"}]} — bilinmeyen değer null; kullanıcı bunu Uygulama Promptları › “Plan JSON'unu içe aktar” kutusuyla Plan Takibi tablosuna aktarır. Kaydedilen aylarla yıllık hedefe göre ilerlemeyi"+(valTxt()?", gerçekleşen ROAS'ı ve başa baş ROAS'ı":" ve gerçekleşen ROAS'ı")+" yorumla.",R("vp_conv_source"),R("vp_attr_rules"),rlReviewTxt(),liftRevTxt(),lpRevTxt(),capRevTxt(),govRevTxt(),inflRevTxt(),promoRevTxt(),riskRevTxt(),ownRevTxt(),gRefRevTxt(),paidOrgRevTxt(),msgRevTxt(),gbpRevTxt(),affRevTxt(),lkRevTxt(),prRevTxt(),cuRevTxt(),lgRevTxt(),crRevTxt(),"Fırsat Havuzu'ndaki açık sayfa güncelleme görevlerini kontrol et; hedef tarihi geçenleri raporda ayrı listele.",has("vp_regions","region_report")?"Bölge: sonuçları Plan Bölgeleri'ne göre raporla ("+regTxt()+"); payı hedefin altında kalan bölgenin bütçesini gerekçeyle değiştirmeyi öner.":"",scenPick()?"Gerçekleşen reklam sonuçlarını uygulanan senaryoyla (“"+scenPick().name+"”"+(num2(scenPick().conv)!=null?": aylık tahmini "+f0(num2(scenPick().conv))+" dönüşüm":"")+") karşılaştır; sapma büyükse senaryonun varsayımlarını güncelle.":"",has("vp_channels","awareness")?"Bilinirlik: seçilen göstergeleri ("+(labs("vp_aw_metrics").join(", ")||"marka araması, ses payı, erişim")+") bu ay için hesapla, başlangıç değeri ve önceki yılın aynı ayıyla karşılaştır; plan-bilinirlik.json {\"takip\":[…]} biçiminde ver — yalnız gerçekleşen alanları, hedef alanlarına dokunma (kullanıcı Aylık Bilinirlik: Hedef ve Gerçekleşen tablosuna aktarır); her göstergeyi o ayın hedefiyle karşılaştır, hedefin %10'undan fazla altında kalanların nedenini yaz. Kampanya dönemi bittiyse dönem raporu yaz (erişim, sıklık, video izlenme, marka araması değişimi, brand lift sonucu).":"",
   "Çeyreğin son ayındaysan yeni fırsatlarla sonraki çeyreğin içerik, reklam"+(has("vp_channels","awareness")?" ve marka bilinirliği":"")+" planını Aşama "+[sn("content")||sn("ads")||sn("awareness"),sn("merge")].filter(Boolean).join("–")+" biçiminde yenile."])+`\n\nÇıktı: ${DIR()}aylik-kontrol-YYYY-AA.md ve güncellenmiş firsatlar.json (tarih: kontrol günü; kullanıcı Fırsat Havuzu'na içe aktarır — sıra geçmişine o ay eklenir, durumlar korunur).`;
 return ""}
const HEAD=()=>`# Yıllık içerik ve reklam planı — uygulama promptları\n\n> Cortex Configurator ile üretildi · ${new Date().toISOString().slice(0,10)}\n`;
function stageMd(k){let S=STAGES.find(x=>x.k===k);return S?[HEAD(),ctxMd(),rulesMd(),workMd(),"## "+ttl(S)+"\n"+S.d+"\n\n"+stage(k)].join("\n\n"):""}
function md(){let L=stages();return [HEAD(),"Aşamaları sırayla yürüt; her aşamanın sonunda rapor ver ve onay bekle.\n\n"+ol(L.map(x=>ttl(x))),ctxMd(),rulesMd(),workMd(),...L.map(S=>"## "+ttl(S)+"\n"+S.d+"\n\n"+stage(S.k))].join("\n\n")}
function issues(){let I=[],go=(id,t)=>{let f=FI[id];I.push(f?`${E(t)} <button type="button" class="linkBtn" data-v26="view" onclick="goToField('${f.section}','${id}')">Karara git →</button>`:E(t))};
 if(!active()){go("vp_channels","Plana girecek kanal seçilmedi.");return I}
 if(!txt(state.mk_period_start))go("mk_period_start","Plan dönemi girilmedi (İçerik Planlama › Plan & Dönem).");
 if(!arr("vp_sources").length)go("vp_sources","Veri kaynağı seçilmedi.");
 VP.warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.ovWarns)VP.ovWarns().filter(w=>/^vp_/.test(w.id)).forEach(w=>go(w.id,w.m));
 if(VP.awWarns)VP.awWarns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x6Warns)VP.x6Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x7Warns)VP.x7Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x8Warns)VP.x8Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x10Warns)VP.x10Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x11Warns)VP.x11Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x12Warns)VP.x12Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x13Warns)VP.x13Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x14Warns)VP.x14Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x15Warns)VP.x15Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x16Warns)VP.x16Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x17Warns)VP.x17Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x18Warns)VP.x18Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x21Warns)VP.x21Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x22Warns)VP.x22Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x23Warns)VP.x23Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x24Warns)VP.x24Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x25Warns)VP.x25Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x26Warns)VP.x26Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x27Warns)VP.x27Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(VP.x28Warns)VP.x28Warns().filter(w=>w.k!=="Öneri").forEach(w=>go(w.id,w.m));
 if(has("vp_channels","blog")&&!state.mk_blog_cadence)go("mk_blog_cadence","Blog yayın sıklığı seçilmedi.");
 if(has("vp_channels","social")&&!state.mk_social_cadence)go("mk_social_cadence","Sosyal medya yayın sıklığı seçilmedi.");
 if(!site())go("domain_name","Canlı site adresi girilmedi.");
 return I}
function box(){let I=issues(),L=stages();
 const row=S=>`<li class="vpStage"><div><b>${E(ttl(S))}</b><span>${E(S.d)}</span></div><div class="mkBtns"><button type="button" class="btn" data-v26="view" onclick="vpCopy(this,'${S.k}')">Kopyala</button><button type="button" class="btn" data-v26="view" onclick="vpDl('${S.k}')">İndir</button><button type="button" class="btn" data-v26="view" aria-expanded="false" onclick="vpPrev(this,'${S.k}')">Önizle</button></div><pre class="lnPrevBox vpPrev" data-k="${S.k}" hidden></pre></li>`;
 return `<section class="gCard mkExport vpExport" id="vpExport"><h3>Uygulama promptları</h3><p>Kararlarınızdan aşama başına bir prompt üretilir. Sırayla Claude'a verin; her aşamanın sonunda Claude rapor verip onayınızı bekler. Bütün aşamalar tek dosya olarak da indirilebilir: <code>${E(fname())}</code>.</p>${I.length?`<ul class="mkIssues">${I.map(x=>`<li>${x}</li>`).join("")}</ul>`:`<p class="mkOk">Eksik bilgi yok.</p>`}<ol class="vpStages">${L.map(row).join("")}</ol><h4 class="vpExecH">Yönetici özeti — kararlardan, Claude'a gerek kalmadan</h4><ul class="vpStages vpExec"><li class="vpStage"><div><b>Cortex yönetici özeti</b><span>Hedefler, bütçe, kampanyalar, riskler, sorumlular ve karar bekleyenler; seçili başlıklarla, şu anki kararlardan. Sayısal sonuçlar ve fırsatlar Claude'un “Yönetici özeti” aşamasında eklenir.</span></div><div class="mkBtns"><button type="button" class="btn" data-v26="view" onclick="vpCopy(this,'exec')">Kopyala</button><button type="button" class="btn" data-v26="view" onclick="vpDl('exec')">İndir</button><button type="button" class="btn" data-v26="view" aria-expanded="false" onclick="vpPrev(this,'exec')">Önizle</button></div><pre class="lnPrevBox vpPrev" data-k="exec" hidden></pre></li></ul><div class="mkBtns"><button type="button" class="btn dark" data-v26="view" onclick="vpCopy(this)">Bütün aşamaları kopyala</button><button type="button" class="btn" data-v26="view" onclick="vpDl()">Tek dosya indir (.md)</button></div></section>`
  +`<section class="gCard mkExport vpImport" id="vpImport"><h3>Plan JSON'unu içe aktar</h3><p>Claude'un Aşama 2–${sn("merge")||sn("report")}'da ürettiği JSON'u (<code>plan.json</code>, <code>plan-icerik.json</code>, <code>plan-reklam.json</code> ya da <code>plan-bilinirlik.json</code>) yapıştırın ya da dosyadan seçin. <b>bloglar</b> Blog Yazıları'na, <b>paylasimlar</b> Sosyal Paylaşımlar'a, <b>googleAds</b> Google Ads Kampanyaları'na, <b>metaAds</b> Meta Ads Kampanyaları'na, <b>firsatlar</b> Fırsat Havuzu'na, <b>performans</b> Plan Takibi tablosuna${scenOn()?", <b>senaryolar</b> Senaryo Sonuçları'na":""}${has("vp_channels","email")?", <b>mailing</b> Mail Kayıtları'na":""}${has("vp_channels","awareness")?`, <b>donemler</b> Kampanya Dönemleri'ne, <b>takip</b> bilinirlik takip tablosuna, <b>etkinlikler</b> Etkinlik Kayıtları'na`:""} yazılır; aynı kimlikli ya da aynı konulu kayıt güncellenir.</p><textarea id="vpImpTx" rows="6" data-v26="view" placeholder='{"bloglar":[…],"paylasimlar":[…],"googleAds":{…},"metaAds":{…}}'></textarea><div class="mkBtns"><button type="button" class="btn dark" data-v26="view" onclick="vpImpGo()">İçe aktar</button><button type="button" class="btn" data-v26="view" onclick="document.getElementById('vpImpF').click()">Dosyadan seç</button><input type="file" id="vpImpF" accept=".json,application/json" hidden onchange="vpImpFile(this)"></div><p class="vpImpMsg" id="vpImpMsg" role="status"></p></section>`}
window.vpExportBox=box;
const _gh2=guideHtml;guideHtml=function(s){let h=_gh2.apply(this,arguments);if(s&&s.id===REP&&SI[REP])h=h.replace(/^(<div class="guide">)/,"$1"+box());return h};
const gen=k=>k==="exec"?execMd():k?stageMd(k):md();
const dlName=k=>k==="exec"?fname().replace(/\.md$/,"-yonetici-ozeti.md"):k?fname().replace(/\.md$/,"-"+sn(k)+"-"+k+".md"):fname();
window.vpDl=k=>mkSave(gen(k),dlName(k),"text/markdown");
window.vpPrev=function(b,k){let p=b.closest("li").querySelector(".vpPrev");if(!p)return;let o=p.hidden;p.hidden=!o;if(o)p.textContent=gen(k);b.setAttribute("aria-expanded",o)};
window.vpCopy=async function(b,k){let t=gen(k),ok=true;try{await navigator.clipboard.writeText(t)}catch(e){ok=false}if(b){let o=b.textContent;b.textContent=ok?"Kopyalandı ✓":"Kopyalanamadı — Önizle'den seçin";setTimeout(()=>b.textContent=o,ok?1200:3500)}};
/* içe aktarma */
const clip=(v,n)=>String(v==null?"":v).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g,"").trim().slice(0,n||400);
const L2=(v,n,m)=>(Array.isArray(v)?v:lines(v)).map(x=>clip(x,m||200)).filter(Boolean).slice(0,n||60).join("\n");
const nid=(S,p,w)=>{let n=Object.keys(S).map(k=>+((k.match(new RegExp("^"+p+"-(\\d+)$"))||[])[1]||0)).reduce((a,b)=>Math.max(a,b),0);return p+"-"+String(n+1).padStart(w||2,"0")};
const same=(a,b)=>String(a||"").toLocaleLowerCase("tr").trim()===String(b||"").toLocaleLowerCase("tr").trim()&&String(a||"").trim()!=="";
const obj=v=>v&&typeof v==="object"&&!Array.isArray(v)?v:{};
function gImp(G){let S=JSON.parse(JSON.stringify(obj(state.ip_gads))),K=Array.isArray(G.kampanyalar)?G.kampanyalar.slice(0,100):[],add=0,upd=0,skip=0;
 K.forEach(c=>{c=obj(c);let tur=String(c.tur||"").toLowerCase();if(!["search","pmax","remarketing"].includes(tur)){skip++;return}
  let id=c.id&&S[c.id]?c.id:Object.keys(S).find(k=>S[k].tur===tur&&same(S[k].konu,c.konu));if(id)upd++;else{id=nid(S,"K");S[id]={};add++}
  let r=S[id];r.tur=tur;["konu","ad","gerekce"].forEach(x=>{if(c[x]!=null&&c[x]!=="")r[x]=clip(c[x])});if(c.pay!=null&&c.pay!=="")r.pay=clip(c.pay,10);
  if(c.negatifler)r.negatifler=L2(c.negatifler);if(c.not)r.not=L2(c.not,20,400);
  r.g=obj(r.g);(Array.isArray(c.gruplar)?c.gruplar.slice(0,50):[]).forEach(x=>{x=obj(x);let gid=Object.keys(r.g).find(k=>same(r.g[k].ad,x.ad));if(!gid){let n=Object.keys(r.g).map(k=>+((k.match(/-(\d+)$/)||[])[1]||0)).reduce((a,b)=>Math.max(a,b),0);gid="G-"+id.slice(2)+"-"+(n+1);r.g[gid]={}}
   let q=r.g[gid];["ad","url","cta"].forEach(y=>{if(x[y])q[y]=clip(x[y])});if(x.yol)q.yol=Array.isArray(x.yol)?x.yol.map(y=>clip(y,15)).join("/"):clip(x.yol,40);
   ["basliklar","uzunBasliklar","aciklamalar","anahtarlar","temalar","negatifler"].forEach(y=>{if(x[y])q[y]=L2(x[y],y==="anahtarlar"||y==="negatifler"?200:60)})})});
 if(add||upd)state.ip_gads=S;
 if(G.negatifler){let N=new Set(lines(state.ip_gads_neg));L2(G.negatifler,300).split("\n").forEach(x=>x&&N.add(x));state.ip_gads_neg=[...N].join("\n")}
 return `Google Ads: ${add} kampanya eklendi, ${upd} güncellendi${skip?`, ${skip} atlandı (Google Ads Kampanyaları yalnız search / pmax / remarketing tutar)`:""}.`+(FI.ip_gads_rec&&!shown(FI.ip_gads_rec)?" Not: Google Ads Kampanyaları şu an kapalı (Reklam Kanalları'nda Google yok).":"")}
function mImp(M){let C=JSON.parse(JSON.stringify(obj(state.ip_meta_camps))),KR=JSON.parse(JSON.stringify(obj(state.ip_meta_kr))),OB=(FI.mk_meta_objectives&&FI.mk_meta_objectives.options||[]).map(o=>o.value),
  BTN=["Teklif Al","Daha Fazla Bilgi Al","Kaydol","Bize Ulaşın","Şimdi Ara","Mesaj Gönder","WhatsApp Mesajı Gönder","İndir","Şimdi Başvur","Rezervasyon Yap","Alışveriş Yap"],OL=["p45","sq","v916","carousel","v45","collection"],a=0,u=0,sk=0,ka=0,ku=0;
 (Array.isArray(M.kampanyalar)?M.kampanyalar.slice(0,100):[]).forEach(c=>{c=obj(c);if(!OB.includes(c.amac)){sk++;return}
  let id=c.id&&C[c.id]?c.id:Object.keys(C).find(k=>C[k].amac===c.amac&&same(C[k].konu,c.konu));if(id)u++;else{id=nid(C,"K");C[id]={};a++}
  let r=C[id];r.amac=c.amac;["konu","ad","sayfa","gerekce"].forEach(x=>{if(c[x])r[x]=clip(c[x])});if(c.pay!=null&&c.pay!=="")r.pay=clip(c.pay,10);
  r.s=obj(r.s);(Array.isArray(c.setler)?c.setler.slice(0,50):[]).forEach(x=>{x=obj(x);let sid=Object.keys(r.s).find(k=>same(r.s[k].ad,x.ad));if(!sid){let n=Object.keys(r.s).map(k=>+((k.match(/-(\d+)$/)||[])[1]||0)).reduce((p,q)=>Math.max(p,q),0);sid="S-"+id.slice(2)+"-"+(n+1);r.s[sid]={}}
   let q=r.s[sid];if(x.ad)q.ad=clip(x.ad);if(x.kitle)q.kitle=clip(x.kitle,600);if(x.pay!=null&&x.pay!=="")q.pay=clip(x.pay,10)})});
 const camp=n=>Object.keys(C).find(k=>k===n||same(C[k].ad,n)||same(C[k].konu,n))||"";
 (Array.isArray(M.kreatifler)?M.kreatifler.slice(0,200):[]).forEach(x=>{x=obj(x);if(!x.ad&&!x.baslik)return;let id=x.id&&KR[x.id]?x.id:Object.keys(KR).find(k=>same(KR[k].ad,x.ad));if(id)ku++;else{id=nid(KR,"KR");KR[id]={};ka++}
  let r=KR[id];["ad","baslik","aciklama","aci"].forEach(y=>{if(x[y])r[y]=clip(x[y])});if(x.birincil)r.birincil=clip(x.birincil,2000);if(x.gorsel)r.gorsel=clip(x.gorsel,1000);
  if(BTN.includes(x.buton))r.buton=x.buton;if(OL.includes(x.olcu))r.olcu=x.olcu;let kc=camp(x.kampanya);if(kc)r.kampanya=kc});
 if(a||u)state.ip_meta_camps=C;if(ka||ku)state.ip_meta_kr=KR;
 return `Meta Ads: ${a} kampanya eklendi, ${u} güncellendi${sk?`, ${sk} atlandı (amaç Kampanya Amaçları'ndaki değerlerden biri olmalı)`:""}; ${ka} kreatif eklendi, ${ku} güncellendi.`+(FI.ip_meta_camps&&!shown(FI.ip_meta_camps)?" Not: Meta Ads Kampanyaları şu an kapalı (Reklam Kanalları'nda Meta yok).":"")}
function imp(t){let d;try{d=JSON.parse(String(t||"").trim())}catch(e){return "JSON okunamadı: "+e.message}d=obj(d);let out=[];
 if(Array.isArray(d.bloglar))out.push(typeof window.blImport==="function"?"Blog: "+window.blImport(JSON.stringify({bloglar:d.bloglar})):"Blog yazıları aktarılamadı: Blog Yazıları kapalı.");
 if(Array.isArray(d.paylasimlar))out.push(typeof window.spImport==="function"?"Sosyal: "+window.spImport(JSON.stringify({paylasimlar:d.paylasimlar})):"Paylaşımlar aktarılamadı: Sosyal Paylaşımlar kapalı.");
 if(d.googleAds)out.push(gImp(obj(d.googleAds)));
 if(d.metaAds)out.push(mImp(obj(d.metaAds)));
 if(Array.isArray(d.firsatlar))out.push(FI[PFID]?poolImp(d):"Fırsat Havuzu bulunamadı.");
 if(Array.isArray(d.donemler))out.push(awPeriodImp(d.donemler));
 if(Array.isArray(d.takip))out.push(awTrackImp(d.takip));
 if(Array.isArray(d.etkinlikler))out.push(evImp(d.etkinlikler));
 if(Array.isArray(d.mailing))out.push(typeof window.mlImport==="function"?"Mailing: "+window.mlImport(JSON.stringify({mailing:d.mailing})):"Mailing kayıtları aktarılamadı: Mail Kayıtları kapalı.");
 if(Array.isArray(d.performans))out.push(perfImp(d.performans));
 if(Array.isArray(d.senaryolar))out.push(scenImp(d.senaryolar));
 if(Array.isArray(d.butceKaydirma))out.push(rlImp(d.butceKaydirma));
 if(Array.isArray(d.artisTestleri))out.push(liftImp(d.artisTestleri));
 if(Array.isArray(d.acilisSayfalari))out.push(lpPageImp(d.acilisSayfalari));
 if(Array.isArray(d.sayfaTestleri))out.push(lpTestImp(d.sayfaTestleri));
 if(Array.isArray(d.planSurumleri))out.push(govImp(d.planSurumleri));
 if(Array.isArray(d.kampanyalar))out.push(promoImp(d.kampanyalar));
 if(Array.isArray(d.riskOlaylari))out.push(riskImp(d.riskOlaylari));
 if(!out.length)return "Tanınan anahtar yok: bloglar, paylasimlar, mailing, googleAds, metaAds, firsatlar, performans, senaryolar, butceKaydirma, artisTestleri, acilisSayfalari, sayfaTestleri, planSurumleri, kampanyalar, riskOlaylari, donemler, takip ya da etkinlikler bekleniyor.";
 save();renderRules();renderProgress();if(Array.isArray(d.firsatlar)&&typeof refreshField==="function"&&document.querySelector('[data-field-id="vp_pool"]'))refreshField("vp_pool");
 ["vp_aw_campaigns","vp_aw_track","vp_perf","vp_scen_table","vp_rl_log","vp_lift_plan","vp_lp_pages","vp_lp_tests","vp_plan_versions","vp_promo_list","vp_risk_log"].forEach(id=>{if(typeof refreshField==="function"&&document.querySelector('[data-field-id="'+id+'"]'))refreshField(id)});return out.join(" ")}
window.vpImport=imp;
window.vpImpGo=function(){if(!requireProject())return;let t=document.getElementById("vpImpTx"),m=document.getElementById("vpImpMsg"),r=imp(t?t.value:"");if(m)m.textContent=r};
window.vpImpFile=function(inp){if(!requireProject())return;let f=inp.files&&inp.files[0];if(!f)return;if(f.size>5e6){let m=document.getElementById("vpImpMsg");if(m)m.textContent="Dosya 5 MB'tan büyük.";return}f.text().then(t=>{let x=document.getElementById("vpImpTx");if(x)x.value=t;window.vpImpGo()});inp.value=""};
/* ---------- Faz 3: Fırsat Havuzu (2026-12-14) ----------
   Alan vp_pool (type "records", REC çekirdeği). Değer state.vp_pool = {runs:[{d, n, add, upd}], items:{FR-001:{kw, vol, pos, url,
   intent, conv, kd, score, type, rival, prop, ch, est, st, note, blog, gads, first, last, hist:{YYYY-AA: sıra}}}}. firsatlar.json
   ({tarih, firsatlar:[{id, kelime, hacim, sira, url, niyet, donusum, zorluk, puan, tur, rakip, oneri, kanal, tahmin}]}) içe aktarılır:
   eşleşme kimlik, yoksa kelime; st / note / blog / gads kullanıcınındır ve korunur; o ayın sırası hist'e yazılır; yayımlanmış fırsat
   ilk 10'a girince “Sıralamaya girdi” olur. Fırsattan 13.3 blog taslağı (window.blImport) ya da 13.9 reklam grubu (gImp). */
const PFID="vp_pool";
const PST={aday:"Aday",planlandi:"Planlandı",yayinlandi:"Yayımlandı",girdi:"Sıralamaya girdi",vazgecildi:"Vazgeçildi"};
const PTUR={yakin_sira:"Yakın sıra",siralamada_yok:"Sıralamada yok",dusuk_ctr:"Düşük tıklama oranı",kanibalizasyon:"Kanibalizasyon",dusen:"Düşen sayfa",reklamda_kanitli:"Reklamda kanıtlı",serp:"Arama sonucu özelliği",rakip_acigi:"Rakip açığı",yz_gorunurluk:"Yapay zekâ görünürlüğü"};
const PNIY={islem:"İşlem",ticari:"Ticari",bilgi:"Bilgi",navigasyon:"Navigasyon"};
const PKAN={blog:"Blog",reklam:"Reklam",ikisi:"Blog + reklam"};
const IDRE=/^[A-Za-z0-9._-]{1,24}$/,DRE=/^\d{4}-\d{2}-\d{2}$/;
const PF={st:"",type:"",q:"",lim:100},POPEN=new Set();
function pst(){let v=obj(state[PFID]);return {runs:Array.isArray(v.runs)?v.runs:[],items:obj(v.items)}}
function pput(P){if(Object.keys(P.items).length||P.runs.length)state[PFID]={runs:P.runs.slice(-24),items:P.items};else delete state[PFID]}
function pcommit(redraw){if(typeof faAuto==="function")faAuto(PFID);save();renderRules();renderProgress();if(redraw&&typeof refreshField==="function")refreshField(PFID)}
function psorted(I){return Object.keys(I).sort((a,b)=>((I[b].score??-1)-(I[a].score??-1))||a.localeCompare(b,"tr"))}
const today=()=>new Date().toISOString().slice(0,10);
function poolImp(d){d=obj(d);let L=Array.isArray(d.firsatlar)?d.firsatlar:[],date=DRE.test(String(d.tarih||""))?d.tarih:today(),ym=date.slice(0,7),P=pst(),I=P.items,add=0,upd=0,sk=0,up=0;
 L.slice(0,2000).forEach(x=>{x=obj(x);let kw=clip(x.kelime,200);if(!kw){sk++;return}
  let id=IDRE.test(String(x.id||""))&&I[x.id]?x.id:Object.keys(I).find(k=>same(I[k].kw,kw));
  if(!id){if(Object.keys(I).length>=2000){sk++;return}id=IDRE.test(String(x.id||""))&&!I[x.id]?x.id:nid(I,"FR",3);I[id]={st:"aday",first:date};add++}else upd++;
  let r=I[id],n=v=>{let k=num(v);return k==null?undefined:k};if(!r.kw||x.id===id)r.kw=kw;
  [["vol","hacim"],["pos","sira"],["kd","zorluk"],["score","puan"]].forEach(([a,b])=>{let k=n(x[b]);if(k!==undefined)r[a]=k;else if(b==="sira"&&x.sira===null)delete r.pos});
  if(x.url)r.url=clip(x.url,400);if(PNIY[x.niyet])r.intent=x.niyet;if(PTUR[x.tur])r.type=x.tur;if(PKAN[x.kanal])r.ch=x.kanal;
  if(typeof x.donusum==="boolean")r.conv=x.donusum;if(typeof x.tahmin==="boolean")r.est=x.tahmin;if(x.rakip)r.rival=clip(x.rakip,200);if(x.oneri)r.prop=clip(x.oneri,1000);if(["guncelle","yeni","yeni_sayfa"].includes(x.islem))r.act=x.islem;if(x.bolge)r.region=clip(x.bolge,80);if(x.urun)r.prod=clip(window.SKU?window.SKU.ref(x.urun):x.urun,120);{let tv=num2(x.tahminiDeger);if(tv!=null&&tv>=0)r.val=tv}
  r.last=date;if(r.pos!=null&&x.sira!=null){r.hist=obj(r.hist);r.hist[ym]=r.pos;let ks=Object.keys(r.hist).sort();while(ks.length>24)delete r.hist[ks.shift()]}
  if(r.st==="yayinlandi"&&r.pos!=null&&r.pos<=10){r.st="girdi";up++}});
 P.runs.push({d:date,n:L.length,add,upd});pput(P);
 return `Fırsat havuzu: ${add} fırsat eklendi, ${upd} güncellendi${sk?`, ${sk} atlandı (kelimesiz ya da 2.000 sınırı)`:""}${up?`; ${up} yayımlanmış fırsat ilk 10'a girdi`:""}.`}
function pRule(){let I=pst().items,ids=psorted(I),c={};ids.forEach(k=>{let s=I[k].st||"aday";c[s]=(c[s]||0)+1});
 let top=ids.filter(k=>I[k].st!=="vazgecildi").slice(0,10).map(k=>`${I[k].kw} (puan ${I[k].score??"—"}${I[k].pos!=null?", sıra "+I[k].pos:""})`);
 return `Fırsat havuzu: ${ids.length} fırsat (${Object.keys(PST).filter(s=>c[s]).map(s=>PST[s].toLocaleLowerCase("tr")+" "+c[s]).join(", ")})${top.length?`; en yüksek puanlılar: ${top.join("; ")}`:""}. ${updRuleTxt()}${pageRuleTxt()}İçerik ve reklam planı bu fırsatlara dayanır; vazgeçilen fırsatlar yeniden önerilmez, yayımlanan içeriklerin sırası her ay güncellenir.`}
function pSum(){let I=pst().items,n=Object.keys(I).length,p=Object.values(I).filter(r=>r.st==="planlandi").length,u=Object.values(I).filter(r=>r.upd&&!r.upd.done).length,pg=Object.values(I).filter(r=>r.page&&!r.page.done).length;return n?`${n} fırsat${p?` · ${p} planlandı`:""}${u?` · ${u} güncelleme görevi`:""}${pg?` · ${pg} yeni sayfa görevi`:""}`:""}
const hist=r=>Object.keys(obj(r.hist)).sort().map(k=>`${k}: ${r.hist[k]}`).join(" → ");
function pRow(id,r,camps){let st=r.st||"aday",bl=FI.ip_blogs&&shown(FI.ip_blogs)&&typeof window.blImport==="function",ga=FI.ip_gads_rec&&shown(FI.ip_gads_rec);
 const kv=(k,v)=>v===undefined||v===null||v===""?"":`<div><dt>${E(k)}</dt><dd>${v}</dd></div>`;
 let body=POPEN.has(id)?`<dl class="vpPoolDl">${kv("Adres",r.url?E(r.url):"")}${kv("Tür",PTUR[r.type]?E(PTUR[r.type]):"")}${kv("Niyet",PNIY[r.intent]?E(PNIY[r.intent]):"")}${kv("Aylık arama",r.vol!=null?E(String(r.vol))+(r.est?" (tahmin)":""):"")}${kv("Zorluk",r.kd!=null?E(String(r.kd)):"")}${kv("Dönüşüm kanıtı",r.conv===true?"Var":r.conv===false?"Yok":"")}${kv("Rakip",r.rival?E(r.rival):"")}${kv("Kanal",PKAN[r.ch]?E(PKAN[r.ch]):"")}${kv("Sıra geçmişi",hist(r)?E(hist(r)):"")}${kv("İlk / son görülme",E([r.first,r.last].filter(Boolean).join(" / ")))}${kv("Öneri",r.prop?E(r.prop):"")}${kv("Bağlı blog yazısı",r.blog?E(r.blog):"")}${kv("Bağlı reklam grubu",r.gads?E(r.gads):"")}${kv("Bölge",r.region?E(r.region):"")}${kv("Tahmini aylık değer",r.val!=null?E(Math.round(r.val).toLocaleString("tr-TR")):"")}${kv("Önerilen işlem",r.act==="guncelle"?"Mevcut sayfayı güncelle":r.act==="yeni_sayfa"?"Yeni sayfa (hizmet / kategori / açılış)":r.act==="yeni"?"Yeni içerik":"")}</dl>${updBlock(id,r)}${pageBlock(id,r)}
 <div class="vpPoolCtl"><label class="prF"><span>Durum</span><select class="control" data-native onchange="vpPoolSet('${id}','st',this.value)">${Object.keys(PST).map(s=>`<option value="${s}"${s===st?" selected":""}>${PST[s]}</option>`).join("")}</select></label><label class="prF"><span>Not</span><input class="control" type="text" maxlength="500" value="${E(r.note||"")}" onchange="vpPoolSet('${id}','note',this.value)"></label></div>
 <div class="mkBtns">${bl&&!r.blog?`<button type="button" class="btn" data-v26="view" onclick="vpPoolBlog('${id}')">Blog Yazıları'nda taslak aç</button>`:""}${ga&&!r.gads?`<select class="control vpPoolCamp" data-native id="vpPoolCamp-${id}" aria-label="Reklam grubunun ekleneceği kampanya"><option value="">Yeni kampanya: Fırsat Havuzu</option>${camps.map(c=>`<option value="${E(c[0])}">${E(c[1])}</option>`).join("")}</select><button type="button" class="btn" data-v26="view" onclick="vpPoolAds('${id}')">Google Ads Kampanyaları'na reklam grubu ekle</button>`:""}<button type="button" class="btn" data-v26="view" onclick="vpPoolDel('${id}')">Sil</button></div>`:"";
 return `<details class="prRec vpPoolRec" data-fid="${id}"${POPEN.has(id)?" open":""} ontoggle="vpPoolTg(this,'${id}')"><summary><span class="prPath">${id}</span><span class="prName">${E(r.kw)}</span>${PNIY[r.intent]?`<span class="prChip">${E(PNIY[r.intent])}</span>`:""}${r.pos!=null?`<span class="prPath">sıra ${E(String(r.pos))}</span>`:""}<span class="vpSt vpSt-${st}">${PST[st]||st}</span>${r.upd?`<span class="prChip vpUpdChip">${r.upd.done?"güncellendi":"güncelleme"}</span>`:""}${r.page?`<span class="prChip vpUpdChip">${r.page.done?"sayfa açıldı":"yeni sayfa"}</span>`:""}<span class="prPct" title="Fırsat puanı">${r.score!=null?E(String(r.score)):"—"}</span></summary><div class="prBody">${body}</div></details>`}
function pBox(f){let P=pst(),I=P.items,ids=psorted(I),c={};ids.forEach(k=>{let s=I[k].st||"aday";c[s]=(c[s]||0)+1});
 let q=typeof norm==="function"?norm(PF.q):PF.q.toLocaleLowerCase("tr"),vis=ids.filter(k=>{let r=I[k];return (!PF.st||(r.st||"aday")===PF.st)&&(!PF.type||r.type===PF.type)&&(!q||(typeof norm==="function"?norm(r.kw+" "+(r.prop||"")+" "+(r.rival||"")):(r.kw||"").toLocaleLowerCase("tr")).includes(q))});
 let camps=Object.entries(obj(state.ip_gads)).filter(([k,v])=>v.tur==="search").map(([k,v])=>[k,k+" · "+(v.ad||v.konu||"Arama")]),run=P.runs[P.runs.length-1];
 let rows=vis.slice(0,PF.lim).map(k=>pRow(k,I[k],camps)).join("");
 const sel=(id,cur,o,all)=>`<select class="control" data-native aria-label="${all}" onchange="vpPoolF('${id}',this.value)"><option value="">${all}</option>${Object.keys(o).map(k=>`<option value="${k}"${k===cur?" selected":""}>${o[k]}</option>`).join("")}</select>`;
 return `<div class="field" data-field-id="${PFID}"><h2>${E(f.label)}</h2><div class="explain">${E(f.explanation)}</div><div class="prBox vpPoolBox"><div class="prHead"><p><b>${ids.length}</b> fırsat${run?` · son içe aktarma ${E(run.d)} (${run.add} yeni, ${run.upd} güncellenen)`:""}${ids.length?" · "+Object.keys(PST).filter(s=>c[s]).map(s=>PST[s]+" "+c[s]).join(", "):""}</p></div>
 <details class="vpPoolImp"${ids.length?"":" open"}><summary>firsatlar.json içe aktar</summary><p class="prHint">Claude'un Aşama 2'de (ya da aylık kontrolde) ürettiği <code>firsatlar.json</code> dosyasını yapıştırın ya da seçin. Durum, not ve bağlantılar korunur; o ayın sırası geçmişe eklenir.</p><textarea id="vpPoolTx" class="control" rows="5" aria-label="İçe aktarılacak firsatlar.json"></textarea><div class="mkBtns"><button type="button" class="btn dark" data-v26="view" onclick="vpPoolImpGo()">İçe aktar</button><button type="button" class="btn" data-v26="view" onclick="document.getElementById('vpPoolF').click()">Dosyadan seç</button><input type="file" id="vpPoolF" accept=".json,application/json" hidden onchange="vpPoolFile(this)"></div><p class="prHint" id="vpPoolMsg" role="status"></p></details>
 ${ids.length?`<div class="vpPoolFl">${sel("st",PF.st,PST,"Bütün durumlar")}${sel("type",PF.type,PTUR,"Bütün türler")}<input class="control" type="search" value="${E(PF.q)}" placeholder="Kelime, öneri ya da rakip ara" aria-label="Fırsat ara" onchange="vpPoolF('q',this.value)"><span class="prHint">${vis.length} sonuç</span></div><div class="prList">${rows}</div>${vis.length>PF.lim?`<button type="button" class="prAdd" data-v26="view" onclick="vpPoolF('lim',${PF.lim+100})">+${Math.min(100,vis.length-PF.lim)} fırsat daha göster</button>`:""}`:`<p class="prEmpty">Henüz fırsat yok. Uygulama Promptları'ndaki Aşama 2'yi çalıştırıp çıkan firsatlar.json'u buraya içe aktarın.</p>`}</div>${rule(f)?`<div class="rule"><b>BU SEÇİMDEN OLUŞAN KURAL</b>${E(rule(f))}</div>`:""}</div>`}
window.REC=window.REC||{};
if(FI[PFID])window.REC[PFID]={isset:()=>Object.keys(pst().items).length>0,rule:pRule,sum:pSum,box:pBox};
const pmsg=t=>{let m=document.getElementById("vpPoolMsg");if(m)m.textContent=t};
window.vpPoolTg=(el,id)=>{let was=POPEN.has(id);if(el.open)POPEN.add(id);else POPEN.delete(id);if(el.open&&!was){let r=pst().items[id];if(r){let camps=Object.entries(obj(state.ip_gads)).filter(([k,v])=>v.tur==="search").map(([k,v])=>[k,k+" · "+(v.ad||v.konu||"Arama")]);let t=document.createElement("div");t.innerHTML=pRow(id,r,camps);let nb=t.querySelector(".prBody"),ob=el.querySelector(".prBody");if(nb&&ob)ob.replaceWith(nb)}}};
window.vpPoolF=(k,v)=>{if(k==="lim")PF.lim=+v||100;else{PF[k]=String(v||"");PF.lim=100}if(typeof refreshField==="function")refreshField(PFID)};
window.vpPoolSet=(id,k,v)=>{if(!requireProject())return;let P=pst(),r=P.items[id];if(!r)return;v=clip(v,500);if(k==="st"&&!PST[v])return;if(v)r[k]=v;else delete r[k];pput(P);pcommit(k==="st")};
window.vpPoolDel=id=>{if(!requireProject())return;if(!confirm("Bu fırsat silinsin mi? Sonraki raporda yeniden önerilebilir; önerilmesin istiyorsanız durumunu “Vazgeçildi” yapın."))return;let P=pst();delete P.items[id];POPEN.delete(id);pput(P);pcommit(true)};
window.vpPoolBlog=id=>{if(!requireProject())return;let P=pst(),r=P.items[id];if(!r||typeof window.blImport!=="function")return;let b0=new Set(Object.keys(obj(state.ip_blogs))),t=r.prop&&r.prop.length<=120?r.prop:r.kw;
 let m=window.blImport(JSON.stringify({bloglar:[{baslik:t,anahtar:r.kw,link:r.url||""}]})),nw=Object.keys(obj(state.ip_blogs)).find(k=>!b0.has(k));
 P=pst();r=P.items[id];if(nw){r.blog=nw;if((r.st||"aday")==="aday")r.st="planlandi";pput(P)}pcommit(true);pmsg(nw?`Blog Yazıları'nda ${nw} taslağı açıldı (tarih ve diğer alanları orada tamamlayın).`:"Blog taslağı açılamadı: "+m)};
window.vpPoolAds=id=>{if(!requireProject())return;let P=pst(),r=P.items[id];if(!r)return;let s=document.getElementById("vpPoolCamp-"+id),cid=s?s.value:"",G=obj(state.ip_gads),c=cid&&G[cid]?{id:cid,tur:G[cid].tur,konu:G[cid].konu||""}:{tur:"search",konu:"Fırsat Havuzu"};
 c.gruplar=[{ad:r.kw,url:r.url||(r.page&&r.page.path)||"",anahtarlar:["["+r.kw+"]",'"'+r.kw+'"']}];let m=gImp({kampanyalar:[c]}),S=obj(state.ip_gads),k=cid&&S[cid]?cid:Object.keys(S).find(x=>S[x].tur==="search"&&same(S[x].konu,"Fırsat Havuzu")),g=k&&Object.keys(obj(S[k].g)).find(x=>same(S[k].g[x].ad,r.kw));
 P=pst();r=P.items[id];if(k&&g){r.gads=k+" / "+g;if((r.st||"aday")==="aday")r.st="planlandi";pput(P)}pcommit(true);pmsg(k&&g?`Google Ads Kampanyaları'nda ${k} kampanyasına ${g} reklam grubu eklendi (başlık ve açıklamaları orada yazın).`:m)};
window.vpPoolImpGo=()=>{if(!requireProject())return;let t=document.getElementById("vpPoolTx"),d;try{d=JSON.parse(String(t?t.value:"").trim())}catch(e){pmsg("JSON okunamadı: "+e.message);return}
 if(Array.isArray(d))d={firsatlar:d};if(!Array.isArray(obj(d).firsatlar)){pmsg("{\"firsatlar\": […]} bekleniyor.");return}let m=poolImp(d);pcommit(true);pmsg(m)};
window.vpPoolFile=inp=>{let f=inp.files&&inp.files[0];if(!f)return;if(f.size>5e6){pmsg("Dosya 5 MB'tan büyük.");return}f.text().then(x=>{let t=document.getElementById("vpPoolTx");if(t)t.value=x;window.vpPoolImpGo()});inp.value=""};
function poolCtx(){let I=pst().items,ids=psorted(I);if(!ids.length)return "";let act=ids.filter(k=>I[k].st!=="vazgecildi"),vz=ids.filter(k=>I[k].st==="vazgecildi");
 return "\n\n### Fırsat havuzu (Cortex — durum, not ve bağlantılar kullanıcıya ait; var olan fırsatta aynı kimliği kullan)\n"+ul(act.slice(0,60).map(k=>{let r=I[k];return `${k} ${r.kw} — ${PST[r.st||"aday"]}${r.score!=null?", puan "+r.score:""}${r.pos!=null?", sıra "+r.pos:""}${r.blog?", blog "+r.blog:""}${r.gads?", reklam "+r.gads:""}${r.note?" · not: "+r.note:""}${r.act?" · işlem: "+r.act:""}${r.upd?" · güncelleme görevi: "+(r.upd.note||"—")+(r.upd.done?" (tamamlandı "+r.upd.done+")":r.upd.due?" (hedef "+r.upd.due+")":""):""}${r.page?" · yeni sayfa görevi: "+(PAGE_T[r.page.type]||"sayfa")+" "+(r.page.path||"")+(r.page.done?" (açıldı "+r.page.done+")":r.page.due?" (hedef "+r.page.due+")":""):""}`}))+(act.length>60?`\n- … ve ${act.length-60} fırsat daha`:"")+(vz.length?"\n\nVazgeçilen fırsatlar (yeniden önerme): "+vz.map(k=>I[k].kw).slice(0,80).join(", "):"")}
/* ---------- Diğer menülerle örtüşen kararlar (2026-12-14) ----------
   Kullanıcı isteği "13 maddenin içerisinde olup diğer maddelerde olan alt başlıklar var mı" → "7 kararı düzelt":
   - vp_social_from_blog ← 3. Pazarlama › İçerik Türetme Modeli, vp_clusters ← 2. Semantik SEO Uygulamaları › Konu kümeleri
     (derive, veri: docs/veri-plan/kaynak.py; kaynak karar verilmişse değer oradan gelir ve kilitlenir)
   - vp_mix satırları 3. Pazarlama › Huni Modeli'nin aşamalarıdır (FI.vp_mix.rows çalışırken değişir; satır kimlikleri sabit —
     info / brand / commercial / loyalty — model değişince girilen paylar korunur; model yoksa ticari / bilgi / marka)
   - vp_goals ← mk_goals önerisi (veri)
   - İlgili karar kutuları (.ktRel.vpRel, iki yönlü) ve uyarılar (GR_EXTRA): konu kümesi × SEO araçları, ROAS hedefi × 13.12,
     rakip marka kampanyası × 3. Google Ads; B grubu (negatifler, rakip açığı, veri kaynakları, niyet, güncelleme, P-Max, Meta, plan
     güncellemesi) yalnız bağlantı; mevsimsellik kuralına Pazarlama › Konu Kaynakları'yla uyum cümlesi.
   - Türetilen boolean kararda değer "Evet / Hayır" yazılır (ocDerivedBox sarmalanır; bütün boolean türetmeler için). */
const MIX0=FI.vp_mix?FI.vp_mix.rows:null;
const MIXR={fdk:[["info","F — Farkındalık (bilgi içerikleri)"],["brand","D — Değerlendirme (karşılaştırma ve güven)"],["commercial","K — Karar (ticari içerikler)"]],
 aida:[["info","F — Dikkat ve İlgi (bilgi içerikleri)"],["brand","D — İstek (karşılaştırma ve güven)"],["commercial","K — Eylem (ticari içerikler)"]],
 tofu:[["info","F — TOFU (bilgi içerikleri)"],["brand","D — MOFU (karşılaştırma ve güven)"],["commercial","K — BOFU (ticari içerikler)"]]};
MIXR.fdks=MIXR.fdk.concat([["loyalty","S — Sadakat (mevcut müşteri içerikleri)"]]);
const isOn=id=>!!(FI[id]&&shown(FI[id])&&isset(FI[id]));
const lst=id=>isOn(id)&&Array.isArray(state[id])?state[id]:[];
function funnel(){return isOn("mk_funnel")&&MIXR[state.mk_funnel]?state.mk_funnel:null}
function mixSync(){let f=FI.vp_mix;if(!f||!MIX0)return;let m=funnel();f.rows=m?MIXR[m].map(([id,label])=>({id,label})):MIX0}
const VREL=[["vp_cr_need","vp_meta_refresh","Meta kreatif yenileme sıklığı"],["vp_cr_need","vp_g_refresh","Google reklam metni yenileme sıklığı"],["vp_cr_need","kt_formats","Üretilecek kreatif çıktılar (Kreatif Tasarım)"],["vp_cr_need","ip_lb_plan","İş Gücü kapasitesi"],["vp_cr_makers","ip_lb_plan","İş Gücü kapasitesi"],["vp_cr_makers","mk_roles","Pazarlama › Roller"],["vp_cr_makers","vp_channel_owners","Kanal sorumluları"],["vp_cr_makers","mk_visual_source","Görsel kaynağı (Brief & Görsel Üretimi)"],["vp_cr_ai","kt_stock_ai","Stok ve yapay zekâ görselleri (Kreatif Tasarım)"],["vp_cr_ai","mk_video_ai","Yapay zekâ ile video"],["vp_cr_due","vp_promo_list","Kampanya Takvimi"],["vp_cr_due","vp_promo_lead","Standart hazırlık süresi"],["vp_cr_rules","kt_approval","Kreatif onay akışı"],["vp_cr_rules","mk_brief_format","Brief biçimi"],["vp_cr_rules","kt_ad_rules","Reklam kreatifi kuralları"],["vp_cr_archive","kt_template_rules","Şablon ve varlık kütüphanesi kuralları"],["vp_cr_archive","kt_people","İnsan görselleri ve izinler"],["vp_cr_archive","mk_file_naming","Teslim dosyası adlandırma"],["vp_cr_rights","kt_stock_ai","Stok görsel lisansı"],["vp_cr_rights","vp_aw_influencer","Influencer iş birlikleri"],["vp_lang_plan","locales","Dil Yapısı"],["vp_lang_plan","mk_languages","Diller (Ortak Bilgiler)"],["vp_lang_rules","hreflang_rules","hreflang Kuralları"],["vp_lang_rules","translation_publish_policy","Çeviri Yayın Politikası"],["vp_lang_rules","mk_gads_lang","Google Ads reklam dili"],["vp_lang_plan","vp_regions","Bölgeye göre plan"],["vp_lang_plan","vp_budget_split","Reklam bütçesinin aylara dağıtımı"],["vp_lang_rules","vp_seasonality","Mevsimsellik"],["vp_cust_programs","vp_rt_audiences","Yeniden pazarlama kitleleri (müşteriler)"],["vp_cust_programs","vp_email","E-posta planı kuralları"],["vp_cust_programs","mo_triggers","Pazarlama otomasyonu tetikleyicileri"],["vp_cust_programs","sv_actions","Anket sonrası aksiyonlar"],["vp_cust_programs","local_reviews","Müşteri yorumları yönetimi"],["vp_cust_rules","vp_msg_plan","SMS ve WhatsApp planı"],["vp_cust_rules","vp_data_privacy","Ham veride kişisel veri"],["vp_cust_goals","vp_values","Dönüşüm değeri (yılda satın alma, kalma süresi)"],["vp_cust_goals","vp_value_basis","Değerin esası"],["vp_prune_actions","canonical_rules","Kanonik adres kuralları"],["vp_prune_actions","noindex_page_types","Dizine kapatılacak sayfa türleri"],["vp_prune_rules","sitemap_policy","Site haritası standardı"],["vp_prune_actions","vp_pool","Fırsat Havuzu (sayfa güncelleme görevleri)"],["vp_prune_cycle","vp_new_vs_refresh","Yeni içerik ve güncelleme dengesi"],["vp_prune_protect","vp_seasonality","Mevsimsellik"],["vp_prune_protect","vp_link_targets","Bağlantı hedeflenen sayfalar"],["vp_prune_limits","vp_sources","Veri kaynakları"],["vp_link_tactics","vp_aw_pr","PR ve medya çalışmaları (bilinirlik)"],["vp_link_tactics","mk_pr_on","Basın Bülteni"],["vp_link_tactics","oc_b2bdirs","B2B dizin ve değerlendirme profilleri"],["vp_link_tactics","oc_proof","Referanslar"],["vp_link_tracking","mk_st_links","Backlink izleme ve temizleme (SEO Araçları)"],["vp_link_tracking","mk_listen_tools","Marka ve sektör dinleme araçları"],["vp_link_targets","vp_pool","Fırsat Havuzu"],["vp_link_goals","vp_gap_methods","Rakip açığı yöntemleri"],["vp_link_rules","vp_aff_rules","Ortak ve tavsiye kuralları"],["vp_aff_rules","vp_aw_influencer_rules","Influencer reklam etiketi kuralları"],["vp_aff_rules","cookie_manager","Çerez / onay platformu"],["vp_aff_rules","mk_gads_brand","Google Ads marka kampanyası"],["vp_aff_rules","vp_attr_rules","İlişkilendirme kuralları"],["vp_aff_models","sv_actions","Anket sonrası aksiyonlar (memnun müşteri)"],["vp_aff_models","crm_routing","CRM lead yönlendirme (iş ortağı)"],["vp_aff_terms","vp_values","Dönüşüm değeri ve marj"],["vp_aff_terms","vp_prod_list","Ürün ve Hizmet Öncelikleri (marj)"],["vp_gbp_plan","gg_gbp_settings","İşletme Profili asgari ayarları"],["vp_gbp_plan","local_reviews","Müşteri yorumları yönetimi"],["vp_gbp_plan","sp_platforms","API ile paylaşım (İşletme Profili gönderileri)"],["vp_gbp_plan","vp_promo_list","Kampanya Takvimi"],["vp_gbp_freq","gbp_timing","İşletme Profili ne zaman açılır"],["vp_msg_plan","mk_sms_freq","SMS frekans sınırı"],["vp_msg_plan","mk_sms_consent","SMS izin ve uyum (İYS)"],["vp_msg_plan","mt_wa_messaging","WhatsApp mesaj ve şablon kuralları"],["vp_msg_plan","mt_wa_site","WhatsApp Kanalı"],["vp_msg_plan","gr_sms_policy","SMS kullanımı (Proje Geneli Kurallar)"],["vp_msg_plan","vp_promo_list","Kampanya Takvimi"],["vp_summary_parts","vp_plan_approver","Planı onaylayan"],["vp_summary_parts","vp_plan_versions","Plan Sürümleri"],["vp_paid_organic","vp_lift_tests","Reklam katkısı testleri (marka durdurma, bölge deneyi)"],["vp_paid_organic","vp_search","Arama reklamları (organikte zayıf kelimeler)"],["vp_paid_organic","mk_gads_brand","Google Ads marka kampanyası"],["vp_paid_organic_rules","gg_ads_links","Google Ads ↔ Search Console bağlantısı"],["vp_g_refresh","vp_meta_refresh","Meta kreatif yenileme sıklığı"],["vp_g_refresh_rules","vp_promo_list","Kampanya takvimi (dönemsel başlıklar)"],["vp_g_refresh_rules","ip_gads_rec","İçerik Planlama › Google Ads Kampanyaları"],["vp_channel_owners","ip_lb_plan","İçerik Planlama › Hukuk & İş Gücü kapasitesi"],["vp_channel_owners","mk_roles","Pazarlama › Roller"],["vp_core_owners","vp_plan_approver","Planı onaylayan"],["vp_agency_rules","gg_access","Google hesap erişimi"],["vp_agency_rules","mt_access","Meta portföy erişimi"],["vp_agency_rules","vp_data_privacy","Ham veride kişisel veri"],["vp_owner_rules","vp_risk_plan","Risk Planı sorumluları"],["vp_risks","vp_rl_rules","Bütçe kaydırma kuralları"],["vp_risks","vp_cut_mode","Bütçe kesilirse"],["vp_risks","uptime_tool","Çalışma süresi izleme aracı"],["vp_risks","vp_pool","Fırsat Havuzu (düşen sayfalar)"],["vp_risk_plan","vp_promo_list","Kampanya takvimi (rakip fiyatına yanıt)"],["vp_risk_rules","gg_access","Google hesap erişimi"],["vp_risk_rules","mt_access","Meta portföy erişimi"],["vp_risk_log","vp_plan_versions","Plan Sürümleri"],["vp_promo_list","vp_prod_list","Ürün ve Hizmet Öncelikleri (marj)"],["vp_promo_list","vp_seasonality","Mevsimsellik"],["vp_promo_list","ip_daylist","İçerik Planlama › Özel Gün Listesi"],["vp_promo_list","vp_aw_campaigns","Bilinirlik kampanya dönemleri"],["vp_promo_rules","vp_values","Dönüşüm değeri ve marj"],["vp_promo_rules","mk_gads_troas","Google Ads hedef ROAS"],["vp_promo_rules","mk_meta_roas","Meta ROAS hedefi"],["vp_promo_rules","vp_rl_log","Bütçe Kaydırma Kaydı"],["vp_promo_lead","ip_lb_plan","İçerik Planlama › Hukuk & İş Gücü kapasitesi"],["vp_data_privacy","vp_conv_source","Dönüşüm verisinin esas kaynağı (CRM)"],["vp_data_privacy","vp_rt_rules","Müşteri listesi yükleme kuralları"],["vp_offline_budget","vp_aw_offline","Çevrim dışı bilinirlik"],["vp_offline_budget","vp_aw_campaigns","Kampanya dönemleri"],["vp_prod_list","oc_services","Ürün / Hizmet Listesi"],["vp_prod_rules","vp_values","Dönüşüm değeri ve marj"],["vp_prod_rules","vp_seasonality","Mevsimsellik"],["vp_infl_mode","vp_budget_split","Reklam bütçesinin aylara dağıtımı"],["vp_infl_mode","vp_scenarios","Bütçe senaryoları"],["vp_infl_rules","vp_values","Dönüşüm değeri (fiyat güncellemesi)"],["vp_cut_order","vp_rl_rules","Kaydırma kuralları (kanal sıfırlanmaz)"],["vp_cut_mode","vp_scenarios","Bütçe senaryoları"],["vp_plan_approver","approval_enabled","Dört göz onay akışı"],["vp_plan_change_rules","vp_review","Planın güncellenmesi"],["vp_plan_versions","vp_rl_log","Bütçe kaydırma kaydı"],["vp_value_basis","mk_gads_bidding","Google teklif stratejisi (yeni müşteri değeri)"],["vp_lead_cap","vp_targets","Yıllık sayısal hedefler"],["vp_lead_cap","si_priority","Hesap öncelik puanı"],["vp_lead_overflow","crm_scoring","CRM lead puanlaması"],["vp_lead_overflow","oc_hours","Çalışma saatleri"],["vp_lead_overflow","vp_rl_mode","Bütçe kaydırma"],["vp_lift_rules","vp_rl_mode","Bütçe kaydırma — test süresince uygulanmaz"],["vp_lift_tests","vp_aw_lift","Marka bilinirliği ölçüm testi (brand lift)"],["vp_lift_tests","vp_region_list","Plan Bölgeleri (bölge deneyi)"],["vp_lift_plan","vp_rl_targets","Kanal hedefleri (artımlı ROAS / iCPA)"],["vp_lp_rules","cwv_targets","Core Web Vitals hedefleri"],["vp_lp_rules","noindex_page_types","Dizine kapatılacak sayfa türleri"],["vp_lp_method","feature_flag_tool","Özellik bayrağı aracı"],["vp_lp_pages","vp_pool","Fırsat Havuzu — yeni sayfa görevi"],["vp_lp_rules","mk_conversions","Dönüşüm olayları"],["vp_extra_budget","mk_ads_channels","Reklam Kanalları"],["vp_ms_plan","mk_ids","Microsoft UET ve Merchant Center kimlikleri"],["vp_mp_plan","vp_values","Brüt kâr marjı → başa baş ACoS"],["vp_yt_plan","mk_platforms","Mecralar"],["vp_rl_targets","mk_gads_troas","Google Ads hedef ROAS"],["vp_rl_targets","mk_meta_roas","Meta ROAS hedefi"],["vp_rl_targets","vp_targets","Yıllık ROAS hedefi"],["vp_rl_mode","vp_review","Planın güncellenmesi"],["vp_rl_rules","vp_regions","Bölge bütçe payları"],["vp_rl_rules","vp_seasonality","Mevsimsellik"],["vp_regions","operating_region","Hizmet coğrafyası"],["vp_regions","mk_geo_detail","Hizmet bölgeleri"],["vp_regions","location_pages","Lokasyon sayfaları"],["vp_regions","mk_gads_structure","Lokasyon × hizmet kampanya yapısı"],["vp_scenarios","vp_budget_split","Reklam bütçesinin aylara dağıtımı"],["vp_scenarios","vp_targets","Hedefe ulaştıran bütçe"],["vp_values","gg_ads_conv","Satışa dönen lead'in değerinin Google Ads'e geri bildirilmesi"],["vp_values","mt_ads_links","Satış sonuçlarının Meta'ya Conversions API ile geri bildirilmesi"],["mk_gads_bidding","gg_ads_conv","Değere göre teklif için dönüşüm değerinin kaynağı"],["vp_targets","mk_gads_troas","Yıllık ROAS hedefi ve Google Ads hedef ROAS"],["vp_targets","mk_meta_roas","Yıllık ROAS hedefi ve Meta ROAS hedefi"],["vp_values","mk_gads_troas","Başa baş ROAS (dönüşüm değeri ve kâr marjı)"],["vp_values","mk_meta_roas","Başa baş ROAS (dönüşüm değeri ve kâr marjı)"],["vp_social_from_blog","mk_derive","Sosyal paylaşımların blogdan türetilmesi"],["vp_mix","mk_funnel","Huni modeli"],
 ["vp_clusters","semantic_rules","Konu kümeleri"],["vp_clusters","mk_st_kw","Konu kümeleri (SEO aracıyla araştırma)"],
 ["vp_seasonality","mk_topic_sources","Gündem ve sezon içerikleri"],["vp_targets","ip_ms_goals","Sayısal hedefler"],
 ["vp_goals","mk_goals","Pazarlama hedefleri"],["vp_g_comp","mk_gads_brand","Rakip marka arama kampanyası"],
 ["vp_brand_terms","mk_gads_brand","Marka sorguları ve marka kampanyası"],
 /* B grubu — konu ortak, amaç farklı: yalnız bağlantı (kullanıcı isteği 2026-12-14 "B grubundaki kararlara da ilgili karar bağlantısı ekle") */
 ["vp_search","mk_gads_brand","Negatif anahtar kelimeler"],["vp_search","gg_ads_settings","Hesap düzeyi negatif liste"],
 ["vp_gap_methods","mk_st_comp","Rakiplerin en iyi sayfaları ve görünürlüğü"],["vp_gap_methods","au_rival_checks","Rakip içerik ve konu boşluğu"],
 ["vp_gap_methods","mk_st_kw","Rakip kelime boşluğu"],["vp_gap_methods","mk_topic_sources","Rakip içerik boşluğu (konu kaynağı)"],
 ["vp_sources","mk_st_tools","Kullanılan SEO araçları"],["vp_sources","au_access","Denetimde erişilebilen veri ve araçlar"],
 ["vp_access","mk_st_mcp","Claude'un araç verisine erişimi (MCP / API)"],["vp_unit_budget","mk_st_mcp","MCP / API birim bütçesi"],
 ["vp_intent_rules","mk_st_kw","Arama niyetine göre gruplama"],["vp_intent_rules","semantic_rules","Sayfa başına arama niyeti"],
 ["vp_new_vs_refresh","mk_topic_sources","Eski yazıların güncellenmesi"],["vp_new_vs_refresh","semantic_rules","İçerik güncelliği gözden geçirmesi"],
 ["vp_pmax","mk_gads_types","Maksimum Performans kampanya kuralı"],
 ["vp_meta_cat","mk_meta_objectives","Katalog satışı kampanya amacı"],["vp_meta_comp","mk_meta_audience","Benzer kitle ve Advantage+ hedefleme"],
 ["vp_review","mk_plan_period","Plan dönemi ve gözden geçirme"],["vp_review","mk_report_rhythm","Rapor ritmi"],["vp_review","mk_comp_refresh","Rakip analizinin güncellenmesi"],
 /* Marka bilinirliği (2026-12-14) */
 ["vp_aw_goal","mk_goals","Pazarlama hedefleri (marka bilinirliği)"],["vp_aw_split","mk_ads_split","Kanallar arası bütçe dağılımı"],
 ["vp_aw_platforms","mk_gads_yt","YouTube video formatları"],["vp_aw_platforms","mk_meta_objectives","Meta kampanya amaçları"],
 ["vp_aw_platforms","ln_objectives","LinkedIn kampanya hedefleri"],["vp_aw_platforms","mk_tt_formats","TikTok reklam formatları"],
 ["vp_aw_creative","mk_ads_video","Video reklam standardı"],["vp_aw_targeting","mk_meta_audience","Meta kitle"],
 ["vp_aw_pr","mk_pr_types","Basın bülteni türleri"],["vp_aw_influencer_rules","mk_tt_spark","TikTok Spark Ads kaynağı"],
 ["vp_aw_offline","mk_evt_types","Etkinlik türleri"],["vp_aw_offline","kt_ooh","Açık hava kreatifleri"],
 ["vp_aw_metrics","mk_measure_scope","Ölçülecek veriler"],["vp_aw_metrics","vp_brand_terms","Marka sorgularının ayrılması"],
 ["vp_aw_pillars","mk_topic_sources","Konu kaynakları"],["vp_aw_brand_share","vp_mix","Huni dağılımı"]];
const VR={};VREL.forEach(([a,b,t])=>{(VR[a]=VR[a]||[]).push([b,t]);(VR[b]=VR[b]||[]).push([a,t])});
const where=f=>{let s=SI[f.section];return (AREA_LB[AREA(s)]||"Kararlar")+" › "+s.name};
const fnum=id=>{try{return typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){return""}};
function mixNote(){let m=funnel();return m?`<p class="vpRelNote">Satırlar Pazarlama › İçerik Stratejisi › Huni Modeli'nden gelir: <b>${E(lab("mk_funnel",m))}</b>. Model değişirse satırlar da değişir; girilen paylar korunur.</p>`
 :`<p class="vpRelNote">Pazarlama › Huni Modeli seçilmediği${state.mk_funnel==="none"?" (huni etiketi yok)":""} için satırlar ticari, bilgi ve marka / güven içerikleri. Model seçilirse satırlar onun aşamaları olur.</p>`}
function relHtml(id){let L=(VR[id]||[]).filter(([b])=>FI[b]);if(!L.length)return"";
 return `<div class="ktRel vpRel">${id==="vp_mix"?mixNote():""}<b>İlgili karar${L.length>1?"lar":""}</b><ul>${L.map(([b,t])=>{let f=FI[b],n=fnum(b),vis=shown(f);return `<li><span class="ktRelT">${E(t)}:</span> ${n?`<span class="navNum">${E(n)}</span> `:""}${E(f.label)} <small>${E(where(f))}${vis?"":" · şu an gizli (koşulu sağlanmıyor)"}</small> <button type="button" class="linkBtn" data-v26="view" onclick="goToField('${f.section}','${b}')">Karara git →</button></li>`}).join("")}</ul></div>`}
function vdeco(root){(root||document).querySelectorAll('.field[data-field-id]').forEach(el=>{let id=el.dataset.fieldId;if(!VR[id])return;el.querySelectorAll(":scope .vpRel").forEach(x=>x.remove());let h=relHtml(id);if(!h)return;
 let w=document.createElement("div");w.innerHTML=h;let n=w.firstChild,o=el.querySelector(".options"),fb=el.querySelector(".fnBox");
 if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else if(fb&&fb.parentNode)fb.parentNode.insertBefore(n,fb);else el.appendChild(n)})}
const _rf=renderFields;renderFields=function(){mixSync();let r=_rf.apply(this,arguments);try{vdeco(document)}catch(e){}return r};
const _rfd=refreshField;refreshField=function(id){mixSync();let r=_rfd.apply(this,arguments);try{let el=document.querySelector('.field[data-field-id="'+id+'"]');if(el)vdeco(el.parentNode)}catch(e){}return r};
if(typeof ocSync==="function"){const _os=ocSync;ocSync=function(){let r=_os.apply(this,arguments);mixSync();return r}}
const _rb=ruleBase;ruleBase=function(f){if(f&&f.id==="vp_mix")mixSync();let r=_rb.apply(this,arguments);
 if(f&&f.id==="vp_seasonality"&&r&&Array.isArray(state.vp_seasonality)&&state.vp_seasonality.includes("lead_time")&&lst("mk_topic_sources").includes("seasonal"))
  r+=" Pazarlama › Konu Kaynakları'ndaki “sezon içeriği yayından en az iki hafta önce plana alınır” kuralı da geçerlidir: yayın zirveden 6–8 hafta önce olduğu için sezon konuları zirveden en geç 8–10 hafta önce plana alınır.";
 return r};
if(typeof ocDv==="function"){const _dv2=ocDv;ocDv=function(f){if(f&&/^vp_/.test(f.id)&&!shown(f))return null;return _dv2.apply(this,arguments)}}
if(typeof ocDerivedBox==="function"){const _odb=ocDerivedBox;ocDerivedBox=function(f){let h=_odb.apply(this,arguments);if(f&&f.type==="boolean"){let v=ocDv(f);if(typeof v==="boolean")h=h.replace("<b>"+v+"</b>","<b>"+(v?"Evet":"Hayır")+"</b>")}return h}}
const ratio=x=>{if(x==null||x==="")return null;if(typeof x==="number")return isFinite(x)?x:null;let n=parseFloat(String(x).replace(/[^\d.,-]/g,"").replace(",","."));return isNaN(n)?null:n};
function ovWarns(){if(!active())return[];mixSync();let W=[],pair=(a,b,k,t,m)=>{W.push({id:a,flag:b,k,t,m});W.push({id:b,flag:a,k,t,m})};
 // Konu kümesi: 13 “Tekil yazılar” × 3. SEO Araçları › Konu kümeleri (Semantik SEO kaynağı türetmeyle zaten bağlı)
 if(isOn("vp_clusters")&&state.vp_clusters==="single"&&lst("mk_st_kw").includes("clusters"))
  pair("vp_clusters","mk_st_kw","Uyumsuzluk","Konu kümesi yaklaşımı uyuşmuyor","Yıllık İçerik & Reklam Planı › Konu Kümesi Yaklaşımı “Tekil yazılar”, ama SEO Araçları › Anahtar Kelime Araştırması'nda “Konu kümeleri” seçili (her küme için ana sayfa + destek içerikleri). İkisini aynı yapın.");
 // ROAS: yıllık plan hedefi × İçerik Planlama › Ölçüm hedefi (oran dönemden bağımsızdır; adet hedefleri dönem farkı yüzünden karşılaştırılmaz)
 let rv=on("vp_targets")?ratio((state.vp_targets||{}).target&&state.vp_targets.target.roas):null;
 if(rv!=null&&FI.ip_ms_goals&&shown(FI.ip_ms_goals)){let K=((state.ip_ms_goals||{}).kpi)||{},bad=Object.values(K).filter(r=>/roas/i.test(r.kpi||"")&&ratio(r.hedef)!=null&&Math.abs(ratio(r.hedef)-rv)>1e-9);
  if(bad.length)pair("vp_targets","ip_ms_goals","Uyumsuzluk","ROAS hedefi iki yerde farklı",`Yıllık İçerik & Reklam Planı › Yıllık Sayısal Hedefler'de ROAS ${String(rv).replace(".",",")}, İçerik Planlama › Ölçüm › Hedefler'de ${bad.map(r=>(r.kanal?r.kanal+": ":"")+String(r.hedef).trim()).join(", ")}. ROAS dönemden bağımsız bir orandır; iki hedefi aynı yapın ya da farkın gerekçesini not edin.`)}
 // Rakip marka arama kampanyası: Yıllık plan › Google'da Rakip Hedeflemesi × 3. Google Ads › Marka, Rakip ve Çakışma
 if(isOn("vp_g_comp")&&isOn("mk_gads_brand")){let a=state.vp_g_comp.includes("brand_search"),b=lst("mk_gads_brand").includes("competitor");
  if(a!==b)pair("vp_g_comp","mk_gads_brand","Çelişki","Rakip marka kampanyası iki kararda farklı",a?"Yıllık İçerik & Reklam Planı › Google'da Rakip Hedeflemesi'nde “Rakip marka arama kampanyası” seçili, ama Google Ads › Marka, Rakip ve Çakışma'da “Rakip kampanyası” seçili değil. Kampanya kurulacaksa Google Ads kararına da ekleyin; kurulmayacaksa Yıllık İçerik & Reklam Planı'ndaki seçeneği kaldırın."
   :"Google Ads › Marka, Rakip ve Çakışma'da “Rakip kampanyası” seçili, ama Yıllık İçerik & Reklam Planı › Google'da Rakip Hedeflemesi'nde “Rakip marka arama kampanyası” yok; yıllık reklam planı bu kampanyayı içermez. İkisini aynı yapın.")}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(ovWarns);
/* Marka bilinirliği uyarıları (2026-12-14) */
const AW_CH={youtube:"google",demand_gen:"google",meta:"meta",linkedin:"linkedin",tiktok:"tiktok"},AW_CHN={google:"Google",meta:"Meta",linkedin:"LinkedIn",tiktok:"TikTok"};
const AW_BUD={google:"mk_gads_budget",meta:"mk_meta_budget",linkedin:"mk_li_budget",tiktok:"mk_tt_budget"};
function awWarns(){if(!(Array.isArray(state.vp_channels)&&state.vp_channels.includes("awareness")))return[];let W=[],t="Yıllık plan · bilinirlik";
 let C=Array.isArray(state.vp_aw_campaigns)?state.vp_aw_campaigns:[],tot=C.reduce((a,r)=>a+(ratio(r&&r.share)||0),0);
 if(isOn("vp_aw_campaigns")&&tot>100)W.push({id:"vp_aw_campaigns",k:"Uyumsuzluk",t,m:`Kampanya dönemlerinin bütçe payları toplamı %${tot}; farkındalık bütçesinin %100'ünü aşamaz.`});
 let P=lst("vp_aw_platforms"),ch=Array.isArray(state.mk_ads_channels)?state.mk_ads_channels:[],miss=[...new Set(P.map(x=>AW_CH[x]).filter(c=>c&&!ch.includes(c)))];
 if(miss.length)W.push({id:"vp_aw_platforms",k:"Eksik bilgi",t,m:`Farkındalık reklamı ${miss.map(c=>AW_CHN[c]).join(", ")} için planlandı ama Pazarlama › Reklam Kanalları'nda seçili değil; o kanalın bütçe ve ölçüm kararları açılmaz.`});
 if(isOn("vp_aw_split")&&ratio(state.vp_aw_split)>0){let nb=[...new Set(P.map(x=>AW_CH[x]))].filter(c=>c&&ch.includes(c)&&!txt(state[AW_BUD[c]]));
  if(nb.length)W.push({id:"vp_aw_split",k:"Eksik bilgi",t,m:`Farkındalık payı reklam bütçesinden ayrılıyor ama ${nb.map(c=>AW_CHN[c]).join(", ")} aylık bütçesi girilmedi.`})}
 let inf=lst("vp_aw_influencer").filter(x=>x!=="none");
 if(inf.length&&isOn("vp_aw_influencer_rules")&&!lst("vp_aw_influencer_rules").includes("ad_label"))W.push({id:"vp_aw_influencer_rules",k:"Uyumsuzluk",t,m:"Influencer ile çalışılıyor ama “Reklam” ya da “Tanıtım” etiketi kuralı seçili değil; 1 Ağustos 2026'dan beri Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 23/A ile zorunludur."});
 if(inf.length&&!(state.mk_legal_on===true||state.mk_flow==="legal"||state.mk_flow_legal_required===true))W.push({id:"vp_aw_influencer",k:"Öneri",t,m:"Influencer iş birlikleri için hukuk onay akışı yok (Pazarlama › Hukuk ya da Onay Akışı); sözleşme ve reklam etiketi yayından önce kontrol edilmeli."});
 if(lst("vp_aw_metrics").includes("share_of_search")&&!(typeof ocRivals==="function"&&ocRivals().length))W.push({id:"vp_aw_metrics",k:"Eksik bilgi",t,m:"Ses payı seçildi ama Rakipler › Rakip Listesi boş; ses payı markanın aramalarının rakiplerle birlikte toplam marka aramalarına oranıdır."});
 if(lst("vp_aw_message").includes("key_message")&&!txt(state.oc_key_message))W.push({id:"vp_aw_message",k:"Eksik bilgi",t,m:"Mesaj Ortak Bilgiler › Ana Marka Mesajı'ndan alınacak ama o karar boş."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(awWarns);

mixSync();

/* ---------- Marka bilinirliği — Faz 2: aşama promptu ve içe aktarma (2026-12-14) ----------
   Aşama 5 “Marka bilinirliği planı” (yalnız vp_channels ∋ awareness): marka-bilinirligi-plani.md + plan-bilinirlik.json
   {donemler, paylasimlar, etkinlikler, metaAds, takip}. İçe aktarma: donemler → vp_aw_campaigns (ada göre), takip → vp_aw_track
   (aya göre), etkinlikler → 13.8 ip_events (kimlik ya da ad + tarih), paylasimlar → 13.4 (spImport), metaAds → 13.10 (mImp; yalnız
   Kampanya Amaçları'ndaki değerler — bilinirlik için “video”). YouTube, Demand Gen, LinkedIn ve TikTok kampanyaları yalnız raporda. */
const LEVK=["video_reach","brand_content","pr_influencer","offline"];
function awStage(){const R2=id=>R(id),a=has;let L=[R2("vp_aw_goal"),R2("vp_aw_levers"),R2("vp_aw_split"),offBudTxt(),R2("vp_aw_rhythm"),R2("vp_aw_message"),
  R2("vp_aw_campaigns")||(on("vp_aw_campaigns")?"Kampanya dönemi girilmedi: Aşama "+sn("collect")+" verisinden marka ve kategori aramalarının zirve aylarını bul; zirveden 4–8 hafta önce başlayan 2–4 dönem öner (tema, ana fikir, kaldıraçlar, bütçe payı, hedef).":""),
  R2("vp_aw_platforms"),R2("vp_aw_freq"),R2("vp_aw_creative"),R2("vp_aw_targeting"),R2("vp_aw_pillars"),R2("vp_aw_brand_share"),R2("vp_aw_pr"),R2("vp_aw_influencer"),R2("vp_aw_influencer_rules"),R2("vp_aw_offline"),
  R2("vp_aw_metrics"),R2("vp_aw_lift"),R2("vp_aw_targets"),R2("vp_aw_track"),
  "Başlangıç değerleri: Aşama "+sn("collect")+" verisinden son 12 ayın aylık marka araması (Search Console'da Satın Alma Niyeti ve Puanlama › Marka Sorgularını Fırsatlardan Ayır kararındaki marka sorguları), ses payı (markanın ve 9.1 rakiplerinin aylık aranma hacmi, aynı kaynakla), doğrudan trafik ve varsa marka anması; kampanya öncesi son ay başlangıç değeridir, mevsimsellik önceki yılın aynı ayıyla ayrılır.",
  on("vp_aw_split")&&state.vp_aw_split!=null&&state.vp_aw_split!==""?"Bütçe: farkındalık bütçesi = aylık reklam bütçeleri × %"+state.vp_aw_split+"; sürekli görünürlük ve kampanya dönemi payları aylara dağıtılır; farkındalık + performans toplamı aylık bütçe kararlarını aşmaz"+(sn("ads")?" ve Aşama "+sn("ads")+"'teki performans bütçesiyle çakışmaz":"")+".":"",
  lst("vp_aw_metrics").includes("brand_lift")?"Brand lift uygunluğu: her dönemin platform bütçesini asgari tutarla karşılaştır (Google Türkiye: 10 günde tek soru 5.000 $, iki soru 10.000 $, üç soru 20.000 $; Meta Türkiye: 15.000 $; LinkedIn: tek soru 60.000 $; TikTok: hesap yöneticisinden). Tutmuyorsa çalışma önerme, yerine marka araması ve ses payı kullan; hesapta Brand Lift açık değilse hesap temsilcisine sorulacağını yaz.":"",
  a("vp_channels","blog")||a("vp_channels","social")?"Marka içerikleri Aşama "+sn("content")+"'teki içerik takvimine Takvimde Marka İçeriklerinin Payı oranında yerleşir; aynı gün aynı kanalda arama fırsatı içeriğiyle çakışmaz.":"",
  "PR, influencer ve etkinlikler kampanya dönemlerine bağlanır; her influencer paylaşımında “Reklam” ya da “Tanıtım” etiketi ve reklam verenin adı yer alır (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 23/A, 1.8.2026). Influencer adı ya da hesabı uydurma; yalnız seçim ölçütlerini ve aranacak profil türünü yaz.",
  "YouTube, Demand Gen, LinkedIn ve TikTok kampanyaları İçerik Planlama'da kayıt yeri olmadığından yalnız raporda yazılır (tür, hedef, sıklık, kreatif ihtiyacı, bütçe, dönem). Meta'da yalnız video izlenme amaçlı kampanyalar metaAds'e girer; erişim ve reklam hatırlanması kampanyaları raporda kalır."];
 let ev=lst("vp_aw_offline").includes("events")&&FI.ip_events_rec,meta=lst("vp_aw_platforms").includes("meta")&&lst("mk_ads_channels").includes("meta"),soc=lst("vp_aw_levers").includes("brand_content")&&typeof window.spPrompt==="function";
 let ET=(FI.mk_evt_types&&FI.mk_evt_types.options||[]).map(o=>o.value).join(" | ");
 let J=`{\n  "donemler": [{"ad":"…","baslangic":"YYYY-AA-GG","bitis":"YYYY-AA-GG","tema":"tema / ana fikir","kaldiraclar":["${LEVK.join('","')}"],"pay":30,"hedef":"ör. marka araması +%20"}],`
  +(soc?`\n  "paylasimlar": [],`:"")
  +(ev?`\n  "etkinlikler": [{"ad":"…","tur":"${ET||"…"}","d":"YYYY-AA-GG","bas":"SS:DD","bit":"SS:DD","format":"online | yuz_yuze | hibrit","ozet":"…","hedefKitle":"…"}],`:"")
  +(meta?`\n  "metaAds": {"kampanyalar":[{"amac":"video","konu":"…","pay":"yüzde","gerekce":"…","setler":[{"ad":"…","kitle":"…","pay":"yüzde"}]}],"kreatifler":[{"ad":"…","kampanya":"…","birincil":"…","baslik":"≤ 40","aciklama":"≤ 30","gorsel":"video brief'i","olcu":"v916 | v45 | sq"}]},`:"")
  +`\n  "takip": [{"ay":"YYYY-AA","markaAramaHedef":0,"markaArama":0,"sesPayiHedef":0,"sesPayi":0,"erisimHedef":0,"erisim":0,"anmaHedef":0,"anma":0,"siklik":0,"dogrudan":0,"not":"başlangıç değeri"}]\n}\n\ntakip: plan döneminin her ayı için hedef alanları (…Hedef) yıllık bilinirlik hedeflerinden aylara dağıtılarak, mevsimsellik ve kampanya dönemleri dikkate alınarak doldurulur; gerçekleşen alanları yalnız ölçülmüş aylarda yazılır, ölçülmemişse null.`;
 return ul(L)+`\n\nÇıktılar:\n- ${DIR()}marka-bilinirligi-plani.md: hedef ve başlangıç değerleri; kampanya dönemleri (tema, ana fikir, kaldıraçlar, bütçe, hedef); aylık farkındalık takvimi (Ay | Dönem / sürekli | Video ve erişim | Marka içerikleri | PR / influencer | Etkinlik / açık hava | Bütçe); platform başına kampanya yapısı; influencer seçim ölçütleri, sözleşme ve etiket kontrol listesi; ölçüm planı ve brand lift uygunluğu.\n- ${DIR()}plan-bilinirlik.json (yalnız JSON; olmayan anahtarı yazma; tarihler plan dönemi içinde):\n${J}`
  +(soc?"\n\npaylasimlar dizisi marka içeriği paylaşımlarıdır; her öğe İçerik Planlama › Sosyal Paylaşımlar biçimindedir:\n"+window.spPrompt():"")}
const num2=x=>{if(x==null||x==="")return null;if(typeof x==="number")return isFinite(x)?x:null;let n=parseFloat(String(x).replace(/\s/g,"").replace(",","."));return isNaN(n)?null:n};
const DRE2=/^\d{4}-\d{2}-\d{2}$/;
function awPeriodImp(A){let rows=Array.isArray(state.vp_aw_campaigns)?JSON.parse(JSON.stringify(state.vp_aw_campaigns)):[],a=0,u=0,sk=0;
 A.slice(0,20).forEach(x=>{x=obj(x);let ad=clip(x.ad,120);if(!ad){sk++;return}let r=rows.find(y=>same(y&&y.name,ad));if(r)u++;else{r={name:ad};rows.push(r);a++}
  if(DRE2.test(x.baslangic||""))r.start=x.baslangic;if(DRE2.test(x.bitis||""))r.end=x.bitis;if(x.tema)r.theme=clip(x.tema,300);if(x.hedef)r.goal=clip(x.hedef,200);
  let lv=(Array.isArray(x.kaldiraclar)?x.kaldiraclar:[]).filter(v=>LEVK.includes(v));if(lv.length)r.levers=lv;let p=num2(x.pay);if(p!=null&&p>=0&&p<=100)r.share=p});
 if(a||u)state.vp_aw_campaigns=rows;return `Kampanya dönemleri: ${a} eklendi, ${u} güncellendi${sk?`, ${sk} atlandı (adsız)`:""}.`+(FI.vp_aw_campaigns&&!shown(FI.vp_aw_campaigns)?" Not: Kampanya Dönemleri bölümü şu an kapalı (Farkındalık Ritmi dönemsel değil).":"")}
function awTrackImp(A){let rows=Array.isArray(state.vp_aw_track)?JSON.parse(JSON.stringify(state.vp_aw_track)):[],a=0,u=0,sk=0;
 const M={markaArama:"brand_search",sesPayi:"sos",erisim:"reach",siklik:"freq",anma:"mentions",dogrudan:"direct",markaAramaHedef:"brand_search_t",sesPayiHedef:"sos_t",erisimHedef:"reach_t",anmaHedef:"mentions_t"};
 A.slice(0,60).forEach(x=>{x=obj(x);let ay=String(x.ay||"").trim();if(!/^\d{4}-\d{2}$/.test(ay)){sk++;return}let r=rows.find(y=>y&&y.month===ay);if(r)u++;else{r={month:ay};rows.push(r);a++}
  Object.keys(M).forEach(k=>{let n=num2(x[k]);if(n!=null&&n>=0)r[M[k]]=n});if(x.not)r.note=clip(x.not,200)});
 rows.sort((p,q)=>String(p.month||"").localeCompare(String(q.month||"")));
 if(a||u)state.vp_aw_track=rows;return `Bilinirlik takibi: ${a} ay eklendi, ${u} güncellendi${sk?`, ${sk} atlandı (ay YYYY-AA olmalı)`:""}.`}
function evImp(A){if(!FI.ip_events_rec)return "Etkinlikler aktarılamadı: Etkinlik Kayıtları bulunamadı.";let S=JSON.parse(JSON.stringify(obj(state.ip_events))),a=0,u=0,sk=0,
  TY=(FI.mk_evt_types&&FI.mk_evt_types.options||[]).map(o=>o.value),TR=/^([01]\d|2[0-3]):[0-5]\d$/;
 A.slice(0,50).forEach(x=>{x=obj(x);let ad=clip(x.ad,160),d=DRE2.test(x.d||"")?x.d:"";if(!ad){sk++;return}
  let id=x.id&&S[x.id]?x.id:Object.keys(S).find(k=>same(S[k].ad,ad)&&(!d||S[k].d===d));if(id)u++;else{let n=Object.keys(S).map(k=>+((k.match(/^E-(\d+)$/)||[])[1]||0)).reduce((p,q)=>Math.max(p,q),0);id="E-"+String(n+1).padStart(2,"0");S[id]={};a++}
  let r=S[id];r.ad=ad;if(d)r.d=d;if(TR.test(x.bas||""))r.bas=x.bas;if(TR.test(x.bit||""))r.bit=x.bit;if(TY.includes(x.tur))r.tur=x.tur;
  ["format","ozet","hedefKitle","konular","notlar"].forEach(k=>{if(x[k])r[k]=clip(x[k],k==="ozet"||k==="notlar"?1500:300)})});
 if(a||u)state.ip_events=S;return `Etkinlik Kayıtları: ${a} eklendi, ${u} güncellendi${sk?`, ${sk} atlandı (adsız)`:""}.`+(!shown(FI.ip_events_rec)?" Not: Etkinlik Kayıtları şu an kapalı (Pazarlama › Etkinlikler kapalı).":"")}

/* ---------- Marka bilinirliği — Faz 3: 12. menü dashboard'unda özet (2026-12-14) ----------
   #areaDash (alan dashboard'u) “dataplan” iken sağ sütuna (.ovSide) “MARKA BİLİNİRLİĞİ” kutusu: takip tablosundaki ilk ay
   (başlangıç) ile son ay arasında marka araması değişimi, son ses payı ve erişim, yıllık hedefler, süren / sıradaki kampanya
   dönemi; takip tablosuna ve dönemlere bağlantı. Yalnız görünüm. Test kancası window.vpAwDash(). */
const fmtN=n=>n==null?"—":Number(n).toLocaleString("tr-TR",{maximumFractionDigits:1});
function awDash(){if(!(Array.isArray(state.vp_channels)&&state.vp_channels.includes("awareness")))return "";
 let T=(Array.isArray(state.vp_aw_track)?state.vp_aw_track:[]).filter(r=>r&&/^\d{4}-\d{2}$/.test(r.month||"")).slice().sort((p,q)=>p.month.localeCompare(q.month));
 let f=T[0],l=T[T.length-1],L=[];
 if(l){let bs=f&&l!==f&&ratio(f.brand_search)>0&&ratio(l.brand_search)!=null?Math.round((ratio(l.brand_search)/ratio(f.brand_search)-1)*1000)/10:null;
  L.push(`<li><b>${E(l.month)}</b> · marka araması ${fmtN(ratio(l.brand_search))}${ratio(l.brand_search_t)!=null?` / hedef ${fmtN(ratio(l.brand_search_t))}`:""}${bs!=null?` (başlangıca göre ${bs>=0?"+":""}%${fmtN(bs)})`:""}${ratio(l.sos)!=null?` · ses payı %${fmtN(ratio(l.sos))}`:""}${ratio(l.reach)!=null?` · erişim ${fmtN(ratio(l.reach))}`:""}</li>`)}
 else L.push(`<li>Takip tablosunda ay yok: kampanya öncesi ayı başlangıç değeri olarak girin.</li>`);
 let tg=(state.vp_aw_targets||{}).target||{},tp=[["brand_search","marka araması +%"],["sos","ses payı %"],["reach","aylık erişim "],["lift","hatırlanma artışı %"]].filter(([k])=>ratio(tg[k])!=null).map(([k,t])=>t+fmtN(ratio(tg[k])));
 if(tp.length)L.push(`<li>Yıllık hedef: ${E(tp.join(", "))}</li>`);
 let td=new Date(),today=td.getFullYear()+"-"+String(td.getMonth()+1).padStart(2,"0")+"-"+String(td.getDate()).padStart(2,"0"),
  C=(Array.isArray(state.vp_aw_campaigns)?state.vp_aw_campaigns:[]).filter(r=>r&&r.name),cur=C.find(r=>r.start&&r.end&&r.start<=today&&today<=r.end),nx=C.filter(r=>r.start&&r.start>today).sort((p,q)=>p.start.localeCompare(q.start))[0];
 if(cur)L.push(`<li>Süren dönem: <b>${E(cur.name)}</b> (${E(cur.start)} – ${E(cur.end)})</li>`);else if(nx)L.push(`<li>Sıradaki dönem: <b>${E(nx.name)}</b> (${E(nx.start)})</li>`);else if(C.length)L.push(`<li>${C.length} kampanya dönemi tanımlı</li>`);
 let w=awWarns().filter(x=>x.k!=="Öneri").length;
 return `<div class="ovBox vpAwDash"><b class="k">MARKA BİLİNİRLİĞİ</b><ul class="vpAwL">${L.join("")}</ul>${w?`<span class="vpAwW">${w} uyarı</span>`:""}<button type="button" class="lk" onclick="goToField('vp_aw_measure','vp_aw_track')">Takip tablosu →</button>${C.length||isOn("vp_aw_rhythm")?`<button type="button" class="lk" onclick="goToField('vp_aw_periods','vp_aw_campaigns')">Kampanya dönemleri →</button>`:""}</div>`}
window.vpAwDash=awDash;
function awDashPut(){let ad=document.getElementById("areaDash"),st=typeof adState==="function"?adState():null;if(!ad||ad.hidden||!st||!st.on||st.area!=="dataplan")return;
 let side=ad.querySelector(".ovSide");if(!side)return;let h=planDash()+awDash(),old=side.querySelector(".vpDashWrap");if(old){if(old.dataset.sig===String(h.length)+"|"+h.slice(-60))return;old.remove()}if(!h)return;
 side.insertAdjacentHTML("afterbegin",`<div class="vpDashWrap">${h}</div>`);let n=side.querySelector(".vpDashWrap");if(n)n.dataset.sig=String(h.length)+"|"+h.slice(-60)}
let awBusy=0;const awObs=()=>{if(awBusy)return;awBusy=1;requestAnimationFrame(()=>{awBusy=0;try{awDashPut()}catch(e){}})};
function awAttach(){let el=document.getElementById("areaDash");if(el&&!el.dataset.vpAw){el.dataset.vpAw="1";new MutationObserver(awObs).observe(el,{childList:true})}awObs()}
window.vpDashPut=awDashPut;
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",awAttach);else setTimeout(awAttach,0);
/* ---------- 2026-12-14: altı madde (kullanıcı isteği) ----------
   1 Fırsat Havuzu'nda sayfa güncelleme görevi: items[id].upd = {note, due, done}; act = firsatlar.json "islem" (yeni / guncelle),
     val = "tahminiDeger"; görev Yapılacaklar'a TODO_EXT ile düşer, tamamlanınca fırsat “Yayımlandı” olur.
   2 Plan Takibi (vp_perf): aylık gerçekleşen değerler; plan JSON'undaki "performans" içe aktarılır; 12. menü dashboard'unda
     “Yıllık plan” kutusu (planDash), hedefe göre ilerleme ve ROAS.
   3 Dönüşüm Değeri (vp_values): değer = tutar × satışa dönüşme oranı; başa baş ROAS = 100 / brüt kâr marjı.
   4–6 kaynaklar, fırsat türü, e-posta / LinkedIn / TikTok kanalları ve yeniden pazarlama: veri (kaynak.py) ve aşama metinleri. */
const f0=n=>n==null||!isFinite(n)?"—":Number(n).toLocaleString("tr-TR",{maximumFractionDigits:1});
const vBasis=()=>on("vp_value_basis")&&state.vp_value_basis?state.vp_value_basis:"first";
function vals(){let f=FI.vp_values;if(!f||!on("vp_values"))return[];let V=obj(state.vp_values),B=vBasis();
 return (f.rows||[]).filter(r=>has("vp_goals",r.id)).map(r=>{let x=obj(V[r.id]),a=num2(x.amount),c=num2(x.close),m=num2(x.margin),fq=num2(x.freq),lf=num2(x.life);
  let mult=B==="ltv"?(fq||1)*(lf||1):B==="year1"?(fq||1)*Math.min(lf==null?1:lf,1):1;if(!(mult>0))mult=1;
  return {id:r.id,l:String(r.label),a,c,m,fq,lf,mult,cur:x.currency||"TL",v1:a!=null&&c!=null?a*c/100:null,v:a!=null&&c!=null?a*c/100*mult:null,be:m?100/(m*mult):null}})}
function valTxt(){let B=vBasis(),t=vals().filter(x=>x.v!=null).map(x=>`${x.l} ≈ ${f0(x.v)} ${x.cur} (${f0(x.a)} × %${f0(x.c)}${B==="first"?"":" × yılda "+f0(x.fq||1)+" satın alma"+(B==="ltv"?" × "+f0(x.lf||1)+" yıl":(x.lf!=null&&x.lf<1?" × "+f0(x.lf)+" yıl":""))})`).join("; ");
 return t&&B!=="first"?t+" — esas: "+(B==="ltv"?"yaşam boyu değer":"ilk yılın değeri"):t}
function beTxt(){let L=vals().filter(x=>x.be!=null);return L.length?(vBasis()==="first"?"Başa baş ROAS (1 / brüt kâr marjı): ":"Başa baş ROAS (reklam panellerine ilk satış değeri gönderildiği varsayımıyla, 1 ÷ (brüt kâr marjı × "+(vBasis()==="ltv"?"yaşam boyu":"ilk yıl")+" katsayısı)): ")+L.map(x=>`${x.l} ${f0(x.be)}`).join(", ")+"; bunun altındaki ROAS brüt kârı karşılamaz.":""}
const PM=[["org_clicks","organik tıklama","organikTiklama"],["org_conv","organik dönüşüm","organikDonusum"],["ad_spend","reklam harcaması","reklamHarcama"],["ad_conv","reklam dönüşümü","reklamDonusum"],["ad_value","reklam dönüşüm değeri","reklamDegeri"],["email_clicks","e-posta tıklaması","epostaTiklama","email"],["email_conv","e-posta kaynaklı dönüşüm","epostaDonusum","email"],["social_reach","sosyal medya erişimi","sosyalErisim","social"],["social_sessions","sosyal medyadan gelen oturum","sosyalOturum","social"],["li_conv","LinkedIn dönüşümü","linkedinDonusum","linkedin_ads"],["tt_conv","TikTok dönüşümü","tiktokDonusum","tiktok_ads"],["conv_total","toplam dönüşüm (tek kaynak)","toplamDonusum","*src"],["value_total","toplam dönüşüm değeri (tek kaynak)","toplamDeger","*src"]];
const pmOn=x=>!x[3]||(x[3]==="*src"?on("vp_conv_source")&&["crm","ga4"].includes(state.vp_conv_source):has("vp_channels",x[3]));
const perfKeys=()=>PM.filter(x=>x[3]&&pmOn(x)).map(x=>"\""+x[2]+"\":0,").join("");
function perfRows(){return (Array.isArray(state.vp_perf)?state.vp_perf:[]).filter(r=>r&&/^\d{4}-\d{2}$/.test(String(r.month||""))).slice().sort((p,q)=>p.month.localeCompare(q.month))}
function perfSum(){let R=perfRows();if(!R.length)return null;let T={};
 PM.forEach(([k])=>{let any=false,t=0;R.forEach(r=>{let n=num2(r[k]);if(n!=null){t+=n;any=true}});T[k]=any?t:null});
 let tg=k=>on("vp_targets")?cell("vp_targets","target",k):null,be=vals().filter(x=>x.be!=null).map(x=>x.be);
 return {R,n:R.length,T,tg,roas:T.ad_spend>0&&T.ad_value!=null?Math.round(T.ad_value/T.ad_spend*100)/100:null,be:be.length?Math.max(...be):null,first:R[0].month,last:R[R.length-1].month}}
function perfTxt(){let P=perfSum();if(!P)return "";
 let L=[["org_clicks","organik tıklama"],["org_conv","organik dönüşüm"],["ad_conv","reklam dönüşümü"]].filter(([k])=>P.T[k]!=null).map(([k,l])=>{let g=P.tg(k);return `${l} ${f0(P.T[k])}${g?` (yıllık hedef ${f0(g)}; gerçekleşme %${f0(P.T[k]/g*100)}, ${P.n} ay için doğrusal beklenti %${f0(P.n/12*100)})`:""}`});
 ["conv_total","value_total","email_conv","li_conv","tt_conv","social_sessions"].forEach(k=>{let x=PM.find(y=>y[0]===k);if(P.T[k]!=null&&(!x||pmOn(x)))L.push((PM.find(x=>x[0]===k)||[k,k])[1]+" "+f0(P.T[k]))});
 if(P.roas!=null)L.push(`gerçekleşen ROAS ${f0(P.roas)}${P.tg("roas")?` (hedef ${f0(P.tg("roas"))})`:""}${P.be!=null?`, başa baş ${f0(P.be)}`:""}`);
 return L.length?`Kaydedilen ${P.n} ay (${P.first} – ${P.last}) toplamı: ${L.join("; ")}.`:""}
function perfImp(A){let rows=Array.isArray(state.vp_perf)?JSON.parse(JSON.stringify(state.vp_perf)):[],a=0,u=0,sk=0;
 A.slice(0,60).forEach(x=>{x=obj(x);let ay=String(x.ay||"").trim();if(!/^\d{4}-\d{2}$/.test(ay)){sk++;return}let r=rows.find(y=>y&&y.month===ay);if(r)u++;else{r={month:ay};rows.push(r);a++}
  PM.forEach(([k,,j])=>{let n=num2(x[j]);if(n!=null&&n>=0)r[k]=n});if(x.not)r.note=clip(x.not,200)});
 rows.sort((p,q)=>String(p.month||"").localeCompare(String(q.month||"")));if(a||u)state.vp_perf=rows;
 return `Performans: ${a} ay eklendi, ${u} güncellendi${sk?`, ${sk} atlandı (ay YYYY-AA olmalı)`:""}.`}
function perfCtx(){let P=perfSum(),v=valTxt(),o="";
 if(v)o+="\n\n### Dönüşüm değerleri\n"+ul([v,beTxt()]);
 if(P)o+="\n\n### Gerçekleşen performans (Plan Takibi)\n"+ul(P.R.slice(-6).map(r=>r.month+": "+PM.filter(([k])=>num2(r[k])!=null).map(([k,l])=>l+" "+f0(num2(r[k]))).join(", ")).concat([perfTxt()]));
 return o}
{const _rb3=ruleBase;ruleBase=function(f){let r=_rb3.apply(this,arguments);if(!f||!r)return r;
 if(f.id==="vp_values"){let t=valTxt(),b=beTxt();if(t)r+=" Dönüşüm başına değer: "+t+".";if(b)r+=" "+b}
 if(f.id==="vp_perf"){let t=perfTxt();if(t)r+=" "+t}
 return r}}
function x6Warns(){if(!active())return[];let W=[],t="Yıllık plan";
 [["linkedin_ads","mk_li_budget","LinkedIn Ads"],["tiktok_ads","mk_tt_budget","TikTok Ads"]].forEach(([c,b,l])=>{if(has("vp_channels",c)&&!txt(state[b]))W.push({id:"vp_channels",k:"Eksik bilgi",t,m:`${l} aylık bütçesi girilmedi (Pazarlama › ${l} › Aylık Bütçe): yıllık dağılım hesaplanamaz.`})});
 if(has("vp_channels","email")&&!state.mk_mail_freq)W.push({id:"vp_channels",k:"Eksik bilgi",t,m:"E-posta bülteni plana alındı ama Pazarlama › Mailing › Gönderim Sıklığı seçilmedi."});
 let A=arr("vp_rt_audiences");
 if((A.includes("customers")||A.includes("lapsed"))&&!has("vp_rt_rules","customer_list"))W.push({id:"vp_rt_rules",k:"Uyumsuzluk",t,m:"Müşteri listesiyle yeniden pazarlama seçildi ama “Müşteri listesi yükleme kuralları” seçilmedi: liste yüklemek kişisel verinin reklam platformuna aktarılmasıdır."});
 if(A.length&&on("vp_rt_rules")&&!has("vp_rt_rules","consent"))W.push({id:"vp_rt_rules",k:"Öneri",t,m:"Yeniden pazarlamada çerez onayı ve hedefli reklam bilgilendirmesi kuralı seçilmedi (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 25/A)."});
 if(has("vp_kw_types","ai_answers")&&!["gsc","bing_wmt","ai_vis"].some(x=>has("vp_sources",x)))W.push({id:"vp_kw_types",k:"Eksik bilgi",t,m:"Yapay zekâ görünürlüğü fırsatları seçildi ama veri kaynağı yok: Search Console, Bing Webmaster Tools ya da yapay zekâ görünürlük aracı seçin."});
 let V=vals();if(V.length&&!V.some(x=>x.v!=null))W.push({id:"vp_values",k:"Öneri",t,m:"Dönüşüm değeri girilmedi: fırsatlar ve reklam bütçesi yalnız dönüşüm sayısına göre sıralanır."});
 let tr=on("vp_targets")?cell("vp_targets","target","roas"):null,be=V.filter(x=>x.be!=null).map(x=>x.be);
 if(tr!=null&&be.length&&tr<Math.max(...be))W.push({id:"vp_values",flag:"vp_targets",k:"Uyumsuzluk",t,m:`Yıllık ROAS hedefi (${f0(tr)}) en düşük kâr marjlı hedefin başa baş ROAS'ının (${f0(Math.max(...be))}) altında: hedef tutsa da reklam brüt kârı karşılamaz.`});
 let P=perfSum();if(P&&P.roas!=null&&P.be!=null&&P.roas<P.be)W.push({id:"vp_perf",k:"Uyumsuzluk",t,m:`Gerçekleşen ROAS (${f0(P.roas)}) başa baş ROAS'ın (${f0(P.be)}) altında: reklam bütçesini ve kampanyaları gözden geçirin.`});
 let I=pst().items,late=Object.keys(I).filter(k=>I[k].upd&&!I[k].upd.done&&I[k].upd.due&&I[k].upd.due<today());
 if(late.length)W.push({id:"vp_pool",k:"Öneri",t,m:`${late.length} sayfa güncelleme görevinin hedef tarihi geçti (Fırsat Havuzu).`});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x6Warns);
/* 1) sayfa güncelleme görevi */
const UPD_T=["yakin_sira","dusen","dusuk_ctr","kanibalizasyon","serp","yz_gorunurluk"];
const UPD_D={yakin_sira:"Başlık, giriş ve içeriği arama niyetine göre güçlendir; iç bağlantı ekle.",dusen:"İçeriği güncelle (tarih, veri, eksik bölümler); düşüşün nedenini kontrol et.",dusuk_ctr:"Başlık ve meta açıklamayı yenile.",kanibalizasyon:"Sayfaları birleştir ya da odaklarını ayır; gerekiyorsa 301 yönlendirme.",serp:"Arama sonucu özelliğine uygun kısa yanıt, liste ya da tablo ekle.",yz_gorunurluk:"Soruya ilk paragrafta net yanıt, kaynak ve güncel veri ekle."};
function updBlock(id,r){let u=r.upd;
 if(!u)return r.url?`<div class="vpUpd"><button type="button" class="btn${r.act==="guncelle"||UPD_T.includes(r.type)?" dark":""}" data-v26="view" onclick="vpUpdNew('${id}')">Sayfa güncelleme görevi aç</button><span class="prHint">${r.act==="guncelle"?"Claude bu fırsat için mevcut sayfanın güncellenmesini önerdi.":"Mevcut sayfa güncellenecekse görev açın; görev Yapılacaklar'a düşer."}</span></div>`:"";
 return `<div class="vpUpd on"><b>Sayfa güncelleme görevi</b>${r.url?`<span class="vpUpdUrl">${E(r.url)}</span>`:""}<label class="prF"><span>Yapılacak değişiklik</span><textarea class="control" rows="2" maxlength="1000" onchange="vpUpdSet('${id}','note',this.value)">${E(u.note||"")}</textarea></label><div class="vpPoolCtl"><label class="prF"><span>Hedef tarih</span><input class="control" type="date" value="${E(u.due||"")}" onchange="vpUpdSet('${id}','due',this.value)"></label><label class="vpUpdDone"><input type="checkbox"${u.done?" checked":""} onchange="vpUpdSet('${id}','done',this.checked)"><span>Tamamlandı${u.done?` (${E(u.done)})`:""}</span></label></div><div class="mkBtns"><button type="button" class="btn" data-v26="view" onclick="vpUpdDel('${id}')">Görevi kaldır</button></div></div>`}
function updSet(id,k,v){let P=pst(),r=P.items[id];if(!r||!r.upd)return false;let u=r.upd;
 if(k==="note"){v=clip(v,1000);if(v)u.note=v;else delete u.note}
 else if(k==="due"){if(DRE.test(String(v||"")))u.due=v;else delete u.due}
 else if(k==="done"){if(v){u.done=today();if(["aday","planlandi"].includes(r.st||"aday"))r.st="yayinlandi"}else{delete u.done;if(r.st==="yayinlandi")r.st="planlandi"}}
 pput(P);return true}
function updRuleTxt(){let I=pst().items,U=Object.keys(I).filter(k=>I[k].upd);if(!U.length)return "";let op=U.filter(k=>!I[k].upd.done);
 return `Sayfa güncelleme görevleri: ${op.length} açık, ${U.length-op.length} tamamlandı${op.length?` (${op.slice(0,10).map(k=>`${k} ${I[k].kw}${I[k].upd.due?" — hedef "+I[k].upd.due:""}`).join("; ")})`:""}. `}
window.vpUpdNew=id=>{if(!requireProject())return;let P=pst(),r=P.items[id];if(!r)return;let d=new Date();d.setDate(d.getDate()+30);
 r.upd={due:d.toISOString().slice(0,10)};let n=clip(r.prop||UPD_D[r.type]||"",1000);if(n)r.upd.note=n;if((r.st||"aday")==="aday")r.st="planlandi";pput(P);pcommit(true)};
window.vpUpdSet=(id,k,v)=>{if(!requireProject())return;if(updSet(id,k,v))pcommit(k==="done")};
window.vpUpdDel=id=>{if(!requireProject())return;if(!confirm("Sayfa güncelleme görevi kaldırılsın mı?"))return;let P=pst(),r=P.items[id];if(!r)return;delete r.upd;pput(P);pcommit(true)};
(window.TODO_EXT=window.TODO_EXT||[]).push(function(){if(!FI[PFID]||!shown(FI[PFID]))return null;let s=SI.vp_pool,I=pst().items,L=Object.keys(I).filter(k=>I[k].upd);if(!s||!L.length)return null;
 return {a:AREA(s),s,items:L.map(k=>{let r=I[k],u=r.upd;return {k:"vpu|"+k,t:`${k} ${r.kw} — sayfa güncellemesi`,sum:[r.url||"",u.due&&!u.done?"hedef "+u.due:""].filter(Boolean).join(" · "),r:u.note||"",ag:(FI[PFID].agents||[]).slice(0,2),done:!!u.done,dd:u.done||"",due:u.done?"":(u.due||""),
  set(on){updSet(k,"done",on)},go(){goToField("vp_pool","vp_pool");setTimeout(()=>{POPEN.add(k);if(typeof refreshField==="function")refreshField(PFID);let el=document.querySelector(`.vpPoolRec[data-fid="${k}"]`);if(el)el.scrollIntoView({block:"center"})},60)}}})}});
/* 2) dashboard: yıllık plan kutusu */
function planDash(){if(!active())return "";let P=perfSum(),I=pst().items,ids=Object.keys(I),U=ids.filter(k=>I[k].upd),op=U.filter(k=>!I[k].upd.done),late=op.filter(k=>I[k].upd.due&&I[k].upd.due<today()),gir=ids.filter(k=>I[k].st==="girdi").length,L=[];
 if(P){[["org_clicks","Organik tıklama"],["org_conv","Organik dönüşüm"],["ad_conv","Reklam dönüşümü"]].forEach(([k,l])=>{if(P.T[k]==null)return;let g=P.tg(k);L.push(`<li>${l}: <b>${f0(P.T[k])}</b>${g?` / ${f0(g)} (%${f0(P.T[k]/g*100)}; beklenti %${f0(P.n/12*100)})`:""}</li>`)});
  if(P.roas!=null)L.push(`<li>ROAS: <b>${f0(P.roas)}</b>${P.tg("roas")?` · hedef ${f0(P.tg("roas"))}`:""}${P.be!=null?` · başa baş ${f0(P.be)}`:""}</li>`)}
 else L.push(`<li>Performans tablosunda ay yok: aylık kontrolün performans JSON'unu içe aktarın ya da elle girin.</li>`);
 {let sp=scenPick();if(sp&&num2(sp.conv)!=null){let ac=P&&P.T.ad_conv!=null?P.T.ad_conv/P.n:null;L.push(`<li>Senaryo “${E(sp.name)}”: aylık tahmini ${f0(num2(sp.conv))} dönüşüm${ac!=null?` · gerçekleşen ortalama ${f0(ac)}`:""}</li>`)}}
 {let ro=riskLogRows().filter(r=>r.status!=="closed");if(ro.length)L.push(`<li>Açık risk olayı: <b>${ro.length}</b> · ${E(ro.slice(0,3).map(r=>riskLab(r.risk)).join(", "))}</li>`)}
 {let nx=promoNext();if(nx)L.push(`<li>Sıradaki kampanya: <b>${E(txt(nx.name))}</b> · ${E(pdt(nx.start))}${nx.end&&nx.end!==nx.start?"–"+E(pdt(nx.end)):""}${num2(nx.discount)?` · %${f0(num2(nx.discount))}`:""} · ${E(PRST[nx.status||"planned"])}</li>`)}
 if(ids.length)L.push(`<li>Fırsat Havuzu: ${ids.length} fırsat${gir?` · ${gir} sıralamaya girdi`:""}${U.length?` · ${op.length} açık güncelleme görevi${late.length?` (${late.length} gecikti)`:""}`:""}${(()=>{let n=ids.filter(k=>I[k].page&&!I[k].page.done).length;return n?` · ${n} açık yeni sayfa görevi`:""})()}</li>`);
 let w=warns().concat(x6Warns()).filter(x=>x.k!=="Öneri").length;
 return `<div class="ovBox vpAwDash vpPlanDash"><b class="k">YILLIK PLAN</b>${P?`<span class="vpAwL0">${E(P.first)} – ${E(P.last)} · ${P.n} ay kayıtlı</span>`:""}<ul class="vpAwL">${L.join("")}</ul>${w?`<span class="vpAwW">${w} uyarı</span>`:""}<button type="button" class="lk" onclick="goToField('vp_results','vp_perf')">Performans tablosu →</button>${ids.length?`<button type="button" class="lk" onclick="goToField('vp_pool','vp_pool')">Fırsat Havuzu →</button>`:""}</div>`}
/* ---------- Hedef ROAS (2026-12-14): Google › Google Ads › Teklif Stratejisi (Dönüşüm değerini en üst düzeye çıkar, Hedef ROAS)
   + Hedef ROAS (mk_gads_troas, %), Meta Ads › Teklif Stratejisi (mk_meta_bidding) + ROAS Hedefi (mk_meta_roas, oran).
   12.1 yıllık ROAS hedefi (vp_targets.target.roas, oran) kararın altında ipucu ve “hedefe eşitle”; başa baş ROAS (vp_values) altı uyarı. */
const roasT=()=>FI.vp_targets&&on("vp_targets")?cell("vp_targets","target","roas"):null;
const roasBE=()=>{let b=vals().filter(x=>x.be!=null).map(x=>x.be);return b.length?Math.max(...b):null};
const ROASF={mk_gads_troas:{k:100,fmt:n=>"%"+f0(n*100),p:"Google Ads"},mk_meta_roas:{k:1,fmt:n=>f0(n),p:"Meta"}};
function roasHint(id){let c=ROASF[id],t=roasT(),be=roasBE();if(!c||(t==null&&be==null))return "";let cur=num2(state[id]),L=[];
 if(t!=null)L.push(`Yıllık İçerik &amp; Reklam Planı'ndaki yıllık ROAS hedefi ${f0(t)} → ${c.p} için <b>${c.fmt(t)}</b>`);if(be!=null)L.push(`başa baş ROAS ${c.fmt(be)}`);
 return `<div class="vpRoasHint"><p>${L.join(" · ")}.</p>${t!=null&&(cur==null||Math.abs(cur-t*c.k)>1e-6)?`<button type="button" class="linkBtn" data-v26="view" onclick="vpRoasUse('${id}')">Yıllık hedefe eşitle →</button>`:""}</div>`}
function roasDeco(root){(root||document).querySelectorAll('.field[data-field-id="mk_gads_troas"],.field[data-field-id="mk_meta_roas"]').forEach(el=>{el.querySelectorAll(":scope .vpRoasHint").forEach(x=>x.remove());let h=roasHint(el.dataset.fieldId);if(!h)return;
 let w=document.createElement("div");w.innerHTML=h;let n=w.firstChild,r=el.querySelector(".vpRel")||el.querySelector(".fnBox");if(r&&r.parentNode)r.parentNode.insertBefore(n,r);else el.appendChild(n)})}
{const _rf2=renderFields;renderFields=function(){let r=_rf2.apply(this,arguments);try{roasDeco(document)}catch(e){}return r};
 const _rfd2=refreshField;refreshField=function(id){let r=_rfd2.apply(this,arguments);try{let el=document.querySelector('.field[data-field-id="'+id+'"]');if(el)roasDeco(el.parentNode)}catch(e){}return r}}
window.vpRoasUse=id=>{if(!requireProject())return;let c=ROASF[id],t=roasT();if(!c||t==null)return;state[id]=Math.round(t*c.k*100)/100;if(typeof faAuto==="function")faAuto(id);save();renderRules();renderProgress();if(typeof refreshField==="function")refreshField(id)};
function roasWarns(){let W=[],t="Hedef ROAS",gv=on("mk_gads_bidding")&&["max_value","troas"].includes(state.mk_gads_bidding),mv=on("mk_meta_bidding")&&["highest_value","roas_goal"].includes(state.mk_meta_bidding);
 if(gv&&!(Array.isArray(state.mk_conversions)&&state.mk_conversions.includes("purchase"))&&!vals().some(x=>x.v!=null))W.push({id:"mk_gads_bidding",k:"Öneri",t,m:"Değere göre teklif seçildi ama dönüşümlere değer gönderildiği görünmüyor: Dönüşüm Olayları'nda satın alma yok ve Yıllık İçerik & Reklam Planı'nda Dönüşüm Değeri girilmedi. Lead dönüşümlerine lead başına değer verin."});
 if(mv&&on("mk_meta_objectives")&&!(Array.isArray(state.mk_meta_objectives)&&(state.mk_meta_objectives.includes("website")||state.mk_meta_objectives.includes("catalog"))))W.push({id:"mk_meta_bidding",flag:"mk_meta_objectives",k:"Uyumsuzluk",t,m:"Meta'da değer optimizasyonlu teklif (En yüksek değer / ROAS hedefi) satın alma değerine göre optimize eden satış kampanyası ister; Kampanya Amaçları'nda web sitesi dönüşümü ya da katalog yok."});
 let be=roasBE(),tr=on("mk_gads_troas")?num2(state.mk_gads_troas):null,mr=on("mk_meta_roas")?num2(state.mk_meta_roas):null,ty=roasT();
 if(be!=null&&tr!=null&&tr/100<be)W.push({id:"mk_gads_troas",flag:"vp_values",k:"Uyumsuzluk",t,m:`Google Ads hedef ROAS'ı (%${f0(tr)}) başa baş ROAS'ın (%${f0(be*100)}) altında: hedef tutsa da reklam brüt kârı karşılamaz.`});
 if(be!=null&&mr!=null&&mr<be)W.push({id:"mk_meta_roas",flag:"vp_values",k:"Uyumsuzluk",t,m:`Meta ROAS hedefi (${f0(mr)}) başa baş ROAS'ın (${f0(be)}) altında: hedef tutsa da reklam brüt kârı karşılamaz.`});
 if(ty!=null&&tr!=null&&Math.abs(tr/100-ty)>1e-6)W.push({id:"mk_gads_troas",flag:"vp_targets",k:"Öneri",t,m:`Google Ads hedef ROAS'ı (%${f0(tr)}) Yıllık İçerik & Reklam Planı'ndaki yıllık ROAS hedefinden (%${f0(ty*100)}) farklı.`});
 if(ty!=null&&mr!=null&&Math.abs(mr-ty)>1e-6)W.push({id:"mk_meta_roas",flag:"vp_targets",k:"Öneri",t,m:`Meta ROAS hedefi (${f0(mr)}) Yıllık İçerik & Reklam Planı'ndaki yıllık ROAS hedefinden (${f0(ty)}) farklı.`});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(roasWarns);
/* ---------- 2026-12-14: yeni sayfa görevi ve satışa dönen lead'in geri bildirimi ----------
   Fırsat Havuzu: mevcut sayfası olmayan (ya da firsatlar.json islem "yeni_sayfa") fırsattan yeni hizmet / kategori / açılış / lokasyon /
   rehber sayfası görevi: items[id].page = {type, path, note, due, done, setUrl}; Yapılacaklar'a TODO_EXT ile; tamamlanınca fırsat
   “Yayımlandı”, adres yoksa sayfa yolu fırsatın adresi olur (13.9 reklam grubu bu adresi kullanır). İş yükü hesabı açık görevleri
   13.13'teki “Ürün / hizmet sayfası” süresiyle sayar. Lead hedefli ve değere göre teklifli planda Google Ads çevrimdışı / CRM dönüşümü
   (gg_ads_conv offline) ve Meta Conversions API satış sonucu (mt_ads_links offline) yoksa öneri uyarısı. */
const PAGE_T={service:"Hizmet / ürün sayfası",category:"Kategori sayfası",landing:"Reklam açılış sayfası",location:"Lokasyon sayfası",guide:"Karşılaştırma / karar rehberi sayfası"};
function pageBlock(id,r){let g=r.page;
 if(!g){if(r.url&&r.act!=="yeni_sayfa")return "";let hot=r.act==="yeni_sayfa"||(["islem","ticari"].includes(r.intent)&&r.type==="siralamada_yok");
  return `<div class="vpUpd vpPage"><button type="button" class="btn${hot?" dark":""}" data-v26="view" onclick="vpPageNew('${id}')">Yeni sayfa görevi aç</button><span class="prHint">${r.act==="yeni_sayfa"?"Claude bu fırsat için yeni bir hizmet, kategori ya da açılış sayfası önerdi.":"Ticari bir kelime için blog yerine yeni sayfa gerekiyorsa görev açın; görev Yapılacaklar'a düşer."}</span></div>`}
 return `<div class="vpUpd vpPage on"><b>Yeni sayfa görevi</b><div class="vpPoolCtl"><label class="prF"><span>Sayfa türü</span><select class="control" data-native onchange="vpPageSet('${id}','type',this.value)">${Object.keys(PAGE_T).map(k=>`<option value="${k}"${k===g.type?" selected":""}>${PAGE_T[k]}</option>`).join("")}</select></label><label class="prF"><span>Sayfa adresi</span><input class="control" type="text" maxlength="300" value="${E(g.path||"")}" placeholder="/hizmet-adi/" onchange="vpPageSet('${id}','path',this.value)"></label></div><label class="prF"><span>Sayfada olacaklar</span><textarea class="control" rows="2" maxlength="1000" onchange="vpPageSet('${id}','note',this.value)">${E(g.note||"")}</textarea></label><div class="vpPoolCtl"><label class="prF"><span>Hedef tarih</span><input class="control" type="date" value="${E(g.due||"")}" onchange="vpPageSet('${id}','due',this.value)"></label><label class="vpUpdDone"><input type="checkbox"${g.done?" checked":""} onchange="vpPageSet('${id}','done',this.checked)"><span>Sayfa yayımlandı${g.done?` (${E(g.done)})`:""}</span></label></div><div class="mkBtns"><button type="button" class="btn" data-v26="view" onclick="vpPageDel('${id}')">Görevi kaldır</button></div></div>`}
function pageSet(id,k,v){let P=pst(),r=P.items[id];if(!r||!r.page)return false;let g=r.page;
 if(k==="type"){if(PAGE_T[v])g.type=v}
 else if(k==="path"){v=clip(v,300);if(v&&!/^(\/|https?:\/\/)/i.test(v))v="/"+v;if(v)g.path=v;else delete g.path}
 else if(k==="note"){v=clip(v,1000);if(v)g.note=v;else delete g.note}
 else if(k==="due"){if(DRE.test(String(v||"")))g.due=v;else delete g.due}
 else if(k==="done"){if(v){g.done=today();if(!r.url&&g.path){r.url=g.path;g.setUrl=1}if(["aday","planlandi"].includes(r.st||"aday"))r.st="yayinlandi"}
  else{delete g.done;if(g.setUrl){if(r.url===g.path)delete r.url;delete g.setUrl}if(r.st==="yayinlandi")r.st="planlandi"}}
 pput(P);return true}
function pageRuleTxt(){let I=pst().items,L=Object.keys(I).filter(k=>I[k].page);if(!L.length)return "";let op=L.filter(k=>!I[k].page.done);
 return `Yeni sayfa görevleri: ${op.length} açık, ${L.length-op.length} yayımlandı${op.length?` (${op.slice(0,10).map(k=>`${k} ${I[k].kw} — ${(PAGE_T[I[k].page.type]||"sayfa").toLocaleLowerCase("tr")} ${I[k].page.path||""}${I[k].page.due?", hedef "+I[k].page.due:""}`).join("; ")})`:""}. `}
window.vpPageNew=id=>{if(!requireProject())return;let P=pst(),r=P.items[id];if(!r)return;let d=new Date();d.setDate(d.getDate()+45),sl=typeof exSlug==="function"?exSlug(r.kw):String(r.kw||"").toLowerCase().replace(/[^a-z0-9]+/g,"-");
 r.page={type:["islem","ticari"].includes(r.intent)?"service":"guide",due:d.toISOString().slice(0,10)};if(sl)r.page.path="/"+sl+"/";let n=clip(r.prop||"",1000);if(n)r.page.note=n;if((r.st||"aday")==="aday")r.st="planlandi";pput(P);pcommit(true)};
window.vpPageSet=(id,k,v)=>{if(!requireProject())return;if(pageSet(id,k,v))pcommit(k==="done"||k==="type")};
window.vpPageDel=id=>{if(!requireProject())return;if(!confirm("Yeni sayfa görevi kaldırılsın mı?"))return;let P=pst(),r=P.items[id];if(!r||!r.page)return;if(r.page.setUrl&&r.url===r.page.path)delete r.url;delete r.page;pput(P);pcommit(true)};
(window.TODO_EXT=window.TODO_EXT||[]).push(function(){if(!FI[PFID]||!shown(FI[PFID]))return null;let s=SI.vp_pool,I=pst().items,L=Object.keys(I).filter(k=>I[k].page);if(!s||!L.length)return null;
 return {a:AREA(s),s,items:L.map(k=>{let r=I[k],g=r.page;return {k:"vpp|"+k,t:`${k} ${r.kw} — yeni sayfa`,sum:[PAGE_T[g.type]||"",g.path||"",g.due&&!g.done?"hedef "+g.due:""].filter(Boolean).join(" · "),r:g.note||"",ag:(FI[PFID].agents||[]).slice(0,2),done:!!g.done,dd:g.done||"",due:g.done?"":(g.due||""),
  set(on){pageSet(k,"done",on)},go(){goToField("vp_pool","vp_pool");setTimeout(()=>{POPEN.add(k);if(typeof refreshField==="function")refreshField(PFID);let el=document.querySelector(`.vpPoolRec[data-fid="${k}"]`);if(el)el.scrollIntoView({block:"center"})},60)}}})}});
/* satışa dönen lead'in reklam platformuna geri bildirimi */
const leadGoal=()=>["lead","quote","booking"].some(v=>has("vp_goals",v));
const valueBid=()=>(on("mk_gads_bidding")&&["max_value","troas"].includes(state.mk_gads_bidding))||vals().some(x=>x.v!=null);
const metaValue=()=>(on("mk_meta_bidding")&&["highest_value","roas_goal"].includes(state.mk_meta_bidding))||vals().some(x=>x.v!=null);
const gOff=()=>on("gg_ads_conv")&&state.gg_ads_conv==="offline";
const mOff=()=>on("mt_ads_links")&&Array.isArray(state.mt_ads_links)&&state.mt_ads_links.includes("offline");
function offTxt(){if(!leadGoal())return "";let L=[];
 if(has("vp_channels","google_ads")&&valueBid())L.push(gOff()?"Satışa dönen lead'ler CRM'den Google Ads'e çevrimdışı dönüşüm olarak (Data Manager) satış değeriyle geri bildirilir; değere göre teklif bu değerle çalışır.":"Satışa dönen lead'lerin Google Ads'e geri bildirimi kurulmadı: kurulana kadar değere göre teklif lead başına sabit değerle (Dönüşüm Değeri) çalışır; raporda bu sınırlama belirtilir.");
 if(has("vp_channels","meta_ads")&&metaValue())L.push(mOff()?"Satış sonuçları Meta'ya Conversions API ile geri bildirilir.":"Satış sonuçlarının Meta'ya Conversions API ile geri bildirimi kurulmadı; Meta lead'in satışa dönüp dönmediğini öğrenemez.");
 return L.join(" ")}
const fpath=id=>{let f=FI[id];return f?where(f)+" › "+f.label:id};
function x7Warns(){let W=[],t="Lead değeri geri bildirimi";
 if(active()&&leadGoal()){
  if(has("vp_channels","google_ads")&&valueBid()&&!gOff())W.push({id:FI.gg_ads_conv&&on("gg_ads_conv")?"gg_ads_conv":"mk_gads_bidding",flag:"vp_values",k:"Öneri",t,m:"Lead hedefli planda değere göre teklif ya da dönüşüm değeri var, ama satışa dönen lead'ler Google Ads'e geri bildirilmiyor: "+fpath("gg_ads_conv")+" kararında “Çevrimdışı / CRM dönüşümleri (Data Manager)” seçilmedi"+(on("gg_ads_conv")?"":" (karar şu an kapalı: Google Servisleri'nde Google Ads seçili değil)")+". Google, lead'in gerçek satış değerini öğrenemez."});
  if(has("vp_channels","meta_ads")&&metaValue()&&!mOff())W.push({id:FI.mt_ads_links&&on("mt_ads_links")?"mt_ads_links":"vp_values",flag:"vp_values",k:"Öneri",t,m:"Lead hedefli planda değere göre optimizasyon var, ama satış sonuçları Meta'ya Conversions API ile geri bildirilmiyor: "+fpath("mt_ads_links")+" kararında “Satış sonuçları Conversions API ile” seçilmedi"+(on("mt_ads_links")?"":" (karar şu an kapalı: Meta Servisleri'nde reklam hesabı seçili değil)")+"."})}
 let I=pst().items,late=Object.keys(I).filter(k=>I[k].page&&!I[k].page.done&&I[k].page.due&&I[k].page.due<today());
 if(late.length)W.push({id:"vp_pool",k:"Öneri",t:"Yıllık plan",m:`${late.length} yeni sayfa görevinin hedef tarihi geçti (Fırsat Havuzu).`});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x7Warns);
/* ---------- 2026-12-14: bölgeye göre plan ve bütçe senaryoları ----------
   vp_regions + vp_region_list (bölge, öncelik, bütçe payı, not; “Hizmet Bölgesi Ayrıntısı'ndan doldur”), vp_scenarios +
   vp_scenario_step + vp_forecast_basis + vp_scen_table (plan JSON'undaki "senaryolar" içe aktarılır; uygulanacak senaryo işaretlenir,
   Plan Takibi ve dashboard gerçekleşenle karşılaştırır). */
const regRows=()=>(Array.isArray(state.vp_region_list)?state.vp_region_list:[]).filter(r=>r&&txt(r.name));
const regTxt=()=>regRows().map(r=>`${r.name}${r.priority?" ("+r.priority+")":""}${num2(r.share)!=null?" %"+f0(num2(r.share)):""}`).join(", ");
const scenOn=()=>on("vp_scenarios")&&["three","three_goal"].includes(state.vp_scenarios);
const scenRows=()=>(Array.isArray(state.vp_scen_table)?state.vp_scen_table:[]).filter(r=>r&&txt(r.name));
const scenPick=()=>scenRows().find(r=>r.pick===true)||null;
function scenTxt(){if(!scenOn())return "";
 return [R("vp_scenarios"),RD("vp_scenario_step"),R("vp_forecast_basis"),
  "reklam-plani.md'de “Bütçe senaryoları” tablosu: Senaryo | Aylık bütçe | Tahmini tıklama | Tahmini dönüşüm | Tahmini dönüşüm değeri | ROAS | Varsayımlar; her tahmin alt–üst aralık olarak yazılır. plan-reklam.json'a \"senaryolar\":[{\"ad\":\"Mevcut bütçe\",\"aylikButce\":0,\"tiklama\":0,\"donusum\":0,\"deger\":null,\"roas\":null,\"not\":\"aralık ve varsayımlar\"}] eklenir (sayılar aralığın orta değeri; kullanıcı Senaryo Sonuçları tablosuna aktarır ve uygulanacak senaryoyu seçer)."].filter(Boolean).join(" ")}
function regPlanTxt(){if(!arr("vp_regions").length)return "";let L=regRows();
 return R("vp_regions")+(L.length?" Plan bölgeleri: "+regTxt()+".":" Plan Bölgeleri tablosu boş: bölgeleri kullanıcıya sor.")+(has("vp_regions","budget_split")?" reklam-plani.md'de bölge bütçe tablosu (Bölge | Pay | kanal bazında aylık bütçe) verilir; Google'da bölge başına ayrı kampanya, Meta'da ayrı reklam seti kurulur.":"")}
function scenImp(A){let rows=Array.isArray(state.vp_scen_table)?JSON.parse(JSON.stringify(state.vp_scen_table)):[],a=0,u=0,sk=0;
 const M=[["aylikButce","budget"],["tiklama","clicks"],["donusum","conv"],["deger","value"],["roas","roas"]];
 A.slice(0,12).forEach(x=>{x=obj(x);let nm=clip(x.ad,80);if(!nm){sk++;return}let r=rows.find(y=>y&&same(y.name,nm));if(r)u++;else{r={name:nm};rows.push(r);a++}
  M.forEach(([j,k])=>{let n=num2(x[j]);if(n!=null&&n>=0)r[k]=n;else if(x[j]===null)delete r[k]});if(x.not)r.note=clip(x.not,300)});
 if(a||u)state.vp_scen_table=rows;return `Senaryolar: ${a} eklendi, ${u} güncellendi${sk?`, ${sk} atlandı (ad yok)`:""}.`}
{const _rb4=ruleBase;ruleBase=function(f){let r=_rb4.apply(this,arguments);if(!f||!r)return r;
 if(f.id==="vp_region_list"&&has("vp_regions","budget_split")){let t=0,any=false;regRows().forEach(x=>{let n=num2(x.share);if(n!=null){t+=n;any=true}});if(any)r+=` Bölge bütçe paylarının toplamı %${f0(t)}.`}
 if(f.id==="vp_scen_table"){let p=scenPick();if(p)r+=` Uygulanacak senaryo: ${p.name}${num2(p.budget)!=null?" (aylık "+f0(num2(p.budget))+")":""}; Plan Takibi gerçekleşen sonuçları bu senaryoyla karşılaştırır.`}
 return r}}
window.FT_TOOLS=window.FT_TOOLS||{};
window.FT_TOOLS.vp_region_list=function(f){let src=txt(state.mk_geo_detail);if(!src)return `<p class="prHint">Ortak Bilgiler › Hizmet Bölgesi Ayrıntısı boş; bölgeleri buraya elle girin.</p>`;
 return `<div class="mkBtns"><button type="button" class="btn" data-v26="view" onclick="vpRegFill()">Hizmet Bölgesi Ayrıntısı'ndan doldur</button><span class="prHint">${E(src.slice(0,120))}</span></div>`};
window.vpRegFill=function(){if(!requireProject())return;let names=txt(state.mk_geo_detail).split(/[,;\n]+/).map(x=>x.trim()).filter(Boolean).slice(0,40),rows=Array.isArray(state.vp_region_list)?state.vp_region_list.slice():[],n=0;
 names.forEach(nm=>{if(!rows.some(r=>r&&same(r.name,nm))){rows.push({name:clip(nm,80)});n++}});if(n){state.vp_region_list=rows;if(typeof faAuto==="function")faAuto("vp_region_list");save();renderRules();renderProgress();if(typeof refreshField==="function")refreshField("vp_region_list")}};
function x8Warns(){if(!active())return[];let W=[],t="Bölge ve senaryo";
 if(arr("vp_regions").length&&on("vp_region_list")&&!regRows().length)W.push({id:"vp_region_list",k:"Eksik bilgi",t,m:"Bölgeye göre plan seçildi ama Plan Bölgeleri tablosu boş."});
 if(has("vp_regions","budget_split")){let L=regRows(),any=false,s=0;L.forEach(x=>{let n=num2(x.share);if(n!=null){s+=n;any=true}});if(any&&Math.round(s)!==100)W.push({id:"vp_region_list",k:"Uyumsuzluk",t,m:`Bölge bütçe paylarının toplamı %${f0(s)}; toplam %100 olmalı.`});else if(L.length&&!any)W.push({id:"vp_region_list",k:"Eksik bilgi",t,m:"Reklam bütçesi bölgelere bölünecek ama bölge payları girilmedi."})}
 if(scenOn()){let P=scenRows().filter(r=>r.pick===true);if(P.length>1)W.push({id:"vp_scen_table",k:"Uyumsuzluk",t,m:`${P.length} senaryo “uygulanacak” işaretli; yalnız biri seçilmeli.`});
  if(state.vp_scenarios==="three_goal"&&!(on("vp_targets")&&(cell("vp_targets","target","ad_conv")!=null||cell("vp_targets","target","roas")!=null)))W.push({id:"vp_scenarios",flag:"vp_targets",k:"Eksik bilgi",t,m:"“Hedefe ulaştıran bütçe” senaryosu seçildi ama Kapsam, Hedefler ve Döngü › Yıllık Sayısal Hedefler'de reklam dönüşümü ya da ROAS hedefi girilmedi."})}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x8Warns);
/* ---------- 2026-12-14: dönüşümün tek doğru kaynağı ve Aylık Bilinirlik: Hedef ve Gerçekleşen ----------
   vp_conv_source / vp_attr_rules (Plan Takibi bölümü); vp_perf kanal sütunları sütun showIf'iyle (v26-field-types colsOf).
   vp_aw_track: her göstergede hedef (…_t) ve gerçekleşen; “Yıllık hedeflerden aylık hedefleri doldur” başlangıç ayından (ilk gerçekleşen
   marka araması) itibaren Yıllık Bilinirlik Hedefleri'ni aylara doğrusal dağıtır, plan dönemindeki eksik ayları ekler, yalnız boş hedef
   hücrelerini doldurur. */
const AWT=[["brand_search","marka araması",""],["sos","ses payı","%"],["reach","tekil erişim",""],["mentions","marka anması",""]];
const awRows=()=>(Array.isArray(state.vp_aw_track)?state.vp_aw_track:[]).filter(r=>r&&/^\d{4}-\d{2}$/.test(String(r.month||""))).slice().sort((p,q)=>p.month.localeCompare(q.month));
function awTrackTxt(){let R=awRows().filter(r=>AWT.some(([k])=>num2(r[k])!=null&&num2(r[k+"_t"])!=null));if(!R.length)return "";let l=R[R.length-1];
 let L=AWT.filter(([k])=>num2(l[k])!=null&&num2(l[k+"_t"])!=null).map(([k,n,u])=>`${n} ${u}${f0(num2(l[k]))} / hedef ${u}${f0(num2(l[k+"_t"]))} (%${f0(num2(l[k])/num2(l[k+"_t"])*100)})`);
 return `Son ölçülen ay (${l.month}): ${L.join("; ")}.`}
function awPlanMonths(){let P=window.BL&&typeof BL.period==="function"?BL.period():null;if(!P||!/^\d{4}-\d{2}/.test(P[0]||"")||!/^\d{4}-\d{2}/.test(P[1]||""))return [];
 let [y,m]=P[0].slice(0,7).split("-").map(Number),end=P[1].slice(0,7),L=[];for(let i=0;i<36;i++){let k=`${y}-${String(m).padStart(2,"0")}`;if(k>end)break;L.push(k);m++;if(m>12){m=1;y++}}return L}
const mDiff=(a,b)=>{let [y1,m1]=a.split("-").map(Number),[y2,m2]=b.split("-").map(Number);return (y2-y1)*12+(m2-m1)};
function awFillTargets(){let tg=obj(obj(state.vp_aw_targets).target),tBS=num2(tg.brand_search),tSOS=num2(tg.sos),tR=num2(tg.reach);
 let rows=Array.isArray(state.vp_aw_track)?JSON.parse(JSON.stringify(state.vp_aw_track)):[],sorted=rows.filter(r=>r&&/^\d{4}-\d{2}$/.test(String(r.month||""))).sort((p,q)=>p.month.localeCompare(q.month));
 let base=sorted.find(r=>num2(r.brand_search)!=null)||sorted[0]||null,months=awPlanMonths(),added=0,filled=0;
 if(!base&&!months.length)return "Başlangıç ayı yok: önce kampanya öncesi ayı (başlangıç değeri) girin ya da İçerik Planlama › Plan & Dönem'de plan dönemini belirleyin.";
 let bm=base?base.month:months[0];if(!months.some(mo=>mo>bm)){months=[];let [y,m]=bm.split("-").map(Number);for(let i=1;i<=12;i++){m++;if(m>12){m=1;y++}months.push(`${y}-${String(m).padStart(2,"0")}`)}}months.filter(mo=>mo>bm).forEach(mo=>{if(!rows.some(r=>r&&r.month===mo)){rows.push({month:mo});added++}});
 let bBS=base?num2(base.brand_search):null,bSOS=base?num2(base.sos):null;
 rows.forEach(r=>{if(!r||!/^\d{4}-\d{2}$/.test(String(r.month||""))||r.month<=bm)return;let k=Math.min(12,mDiff(bm,r.month));
  const put=(c,v)=>{if(v!=null&&isFinite(v)&&num2(r[c])==null){r[c]=v;filled++}};
  put("brand_search_t",tBS!=null&&bBS!=null?Math.round(bBS*(1+tBS/100*k/12)):null);
  put("sos_t",tSOS!=null&&bSOS!=null?Math.round((bSOS+(tSOS-bSOS)*k/12)*10)/10:null);
  put("reach_t",tR!=null?tR:null)});
 rows.sort((p,q)=>String(p.month||"").localeCompare(String(q.month||"")));state.vp_aw_track=rows;
 return `${added} ay eklendi, ${filled} hedef hücresi dolduruldu.`+(tBS==null&&tSOS==null&&tR==null?" Yıllık Bilinirlik Hedefleri boş: hedef doldurulamadı.":"")+(bBS==null&&tBS!=null?" Marka araması hedefi için başlangıç ayının gerçekleşen marka araması gerekli.":"")}
window.FT_TOOLS=window.FT_TOOLS||{};
window.FT_TOOLS.vp_aw_track=function(f){return `<div class="mkBtns"><button type="button" class="btn" data-v26="view" onclick="vpAwFill()">Yıllık hedeflerden aylık hedefleri doldur</button><span class="prHint" id="vpAwFillMsg" role="status">Başlangıç ayından itibaren (plan dönemi boyunca; dönem bilinmiyor ya da başlangıç ayından sonra ay içermiyorsa 12 ay) Yıllık Bilinirlik Hedefleri aylara doğrusal dağıtılır; yalnız boş hedef hücreleri doldurulur.</span></div>`};
window.vpAwFill=function(){if(!requireProject())return;let m=awFillTargets();if(typeof faAuto==="function")faAuto("vp_aw_track");save();renderRules();renderProgress();if(typeof refreshField==="function")refreshField("vp_aw_track");let el=document.getElementById("vpAwFillMsg");if(el)el.textContent=m};
{const _rb5=ruleBase;ruleBase=function(f){let r=_rb5.apply(this,arguments);if(f&&f.id==="vp_aw_track"&&r){let t=awTrackTxt();if(t)r+=" "+t}return r}}
function x9Warns(){if(!active())return[];let W=[];
 let adCh=["google_ads","meta_ads","linkedin_ads","tiktok_ads"].filter(c=>has("vp_channels",c)).length;
 if(on("vp_conv_source")&&state.vp_conv_source==="platform"&&adCh>1)W.push({id:"vp_conv_source",k:"Öneri",t:"Dönüşüm kaynağı",m:`${adCh} reklam kanalı var ve dönüşüm kaynağı platform raporları: aynı dönüşüm birden çok platformda sayılabilir; Plan Takibi'ndeki reklam dönüşümü toplamı gerçek sayıdan fazla çıkar. CRM ya da GA4 seçin.`});
 if(on("vp_conv_source")&&state.vp_conv_source==="crm"&&on("vp_attr_rules")&&!has("vp_attr_rules","click_ids")&&!has("vp_attr_rules","utm"))W.push({id:"vp_attr_rules",k:"Öneri",t:"Dönüşüm kaynağı",m:"Dönüşüm kaynağı CRM ama kanal bilgisinin CRM'e yazılması (UTM ya da tıklama kimlikleri) seçilmedi: CRM lead'in hangi kanaldan geldiğini bilemez."});
 if(has("vp_channels","awareness")){let R=awRows().filter(r=>num2(r.brand_search)!=null&&num2(r.brand_search_t)!=null),l=R[R.length-1];
  if(l&&num2(l.brand_search)<num2(l.brand_search_t)*0.9)W.push({id:"vp_aw_track",k:"Öneri",t:"Bilinirlik",m:`${l.month} ayında marka araması (${f0(num2(l.brand_search))}) hedefin (${f0(num2(l.brand_search_t))}) %10'dan fazla altında.`})}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x9Warns);
/* 2026-12-14: eksik kanallar (Microsoft Ads, pazar yeri, diğer reklam, YouTube) ve bütçe yeniden dağıtma kuralları */
const ADXL={microsoft_ads:"Microsoft Ads",marketplace_ads:"Pazar yeri reklamları",other_ads:"Diğer reklam kanalları"};
const ADXCH={microsoft_ads:["microsoft"],marketplace_ads:["amazon","etsy","trendyol","hepsiburada","n11","ciceksepeti","pazarama","pttavm","idefix","classifieds","dolap","armut"],other_ads:["x","pinterest","programmatic"]};
const RLC={google_ads:"Google Ads",meta_ads:"Meta Ads",linkedin_ads:"LinkedIn Ads",tiktok_ads:"TikTok Ads",microsoft_ads:"Microsoft Ads",marketplace_ads:"Pazar yeri reklamları",other_ads:"Diğer reklam kanalları"};
const RLS={proposed:"Önerildi",approved:"Onaylandı",applied:"Uygulandı",rejected:"Reddedildi"};
function xBud(c){if(!on("vp_extra_budget"))return "";let v=obj(obj(state.vp_extra_budget)[c]),n=num2(v.budget);return n==null?"":f0(n)+" "+(v.currency||"TL")}
function xBudTxt(){return Object.keys(ADXL).filter(c=>has("vp_channels",c)).map(c=>ADXL[c]+" "+(xBud(c)||"girilmedi")).join("; ")}
function acosM(){if(!on("vp_values"))return null;let v=obj(state.vp_values),s=num2(obj(v.sale).margin);if(s!=null)return s;for(let k in v){let m=num2(obj(v[k]).margin);if(m!=null)return m}return null}
function acosTxt(){let m=acosM();return m==null?"":`Başa baş reklam maliyeti oranı (ACoS) brüt kâr marjına eşittir: %${f0(m)}; ürün başına ACoS bunu aşmaz, kâr için sınır bunun altında tutulur.`}
const rlOn=()=>on("vp_rl_mode")&&state.vp_rl_mode==="rules";
function glbRoas(){return on("vp_targets")?cell("vp_targets","target","roas"):null}
function rlTarget(c){let t=obj(on("vp_rl_targets")?obj(state.vp_rl_targets)[c]:null),r=num2(t.roas),p=num2(t.cpa),src=r!=null?"":null;
 if(r==null&&c==="google_ads"&&isOn("mk_gads_bidding")&&state.mk_gads_bidding==="troas"){let g=num2(state.mk_gads_troas);if(g!=null){r=g/100;src="Google Ads hedef ROAS kararından"}}
 if(r==null&&c==="meta_ads"&&isOn("mk_meta_bidding")&&state.mk_meta_bidding==="roas_goal"){let g=num2(state.mk_meta_roas);if(g!=null){r=g;src="Meta ROAS hedefi kararından"}}
 return {roas:r,cpa:p,src}}
function rlTgtTxt(){let G=glbRoas();return Object.keys(RLC).filter(c=>has("vp_channels",c)).map(c=>{let x=rlTarget(c),a=[];
  if(x.roas!=null)a.push("ROAS "+f0(x.roas)+(x.src?" ("+x.src+")":""));else if(G!=null)a.push("ROAS "+f0(G)+" (Yıllık Sayısal Hedefler'den)");
  if(x.cpa!=null)a.push("dönüşüm başı maliyet "+f0(x.cpa));return RLC[c]+": "+(a.join(", ")||"hedef yok")}).join("; ")}
function rlLog(){return on("vp_rl_log")&&Array.isArray(state.vp_rl_log)?state.vp_rl_log.filter(r=>r&&typeof r==="object"):[]}
function rlLogTxt(){return rlLog().slice(-6).map(r=>`${txt(r.month)||"?"}: ${txt(r.from)||"?"} → ${txt(r.to)||"?"}${num2(r.amount)!=null?" "+f0(num2(r.amount)):""} (${RLS[r.status]||"durum yok"}${txt(r.result)?"; sonuç: "+txt(r.result):""})`).join("; ")}
function rlRulesTxt(){return [R("vp_rl_metric"),rlTgtTxt()?"Kanal hedefleri: "+rlTgtTxt()+".":"",R("vp_rl_drop"),R("vp_rl_months"),R("vp_rl_max"),R("vp_rl_rules"),R("vp_rl_approval")].filter(Boolean).join(" ")}
function rlAdsTxt(){if(!on("vp_rl_mode")||!state.vp_rl_mode)return "";if(state.vp_rl_mode!=="rules")return R("vp_rl_mode")+(R("vp_rl_approval")?" "+R("vp_rl_approval"):"");
 return "Bütçe yeniden dağıtma: reklam-plani.md'de “Bütçe kaydırma kuralları” başlığıyla yazılır — "+R("vp_rl_mode")+" "+rlRulesTxt()}
function rlReviewTxt(){if(!on("vp_rl_mode")||!state.vp_rl_mode)return "";if(state.vp_rl_mode==="quarterly")return "Bütçe kaydırma yalnız çeyreklik yeniden planda önerilir; ay içinde kaydırma önerme. "+R("vp_rl_approval");if(state.vp_rl_mode!=="rules")return "";
 let L=rlLogTxt();return "Bütçe kaydırma: "+rlRulesTxt()+" Kanal ve kampanya sonuçlarını bu eşik ve kurallarla değerlendir; koşulu sağlayan her kaydırmayı kaynak, hedef, aylık tutar ve gerekçeyle öner (uygulama kullanıcı onayıyla). "
  +(L?"Önceki kaydırmaların sonucunu da değerlendir (Bütçe Kaydırma Kaydı: "+L+"). ":"")
  +"Önerileri plan-performans.json'a \"butceKaydirma\":[{\"ay\":\"YYYY-AA\",\"kaynak\":\"kanal — kampanya\",\"hedef\":\"kanal — kampanya\",\"tutar\":0,\"gerekce\":\"…\"}] olarak ekle; koşulu sağlayan kaydırma yoksa boş dizi ver."}
function rlImp(A){let rows=Array.isArray(state.vp_rl_log)?JSON.parse(JSON.stringify(state.vp_rl_log)):[],a=0,u=0,sk=0;
 A.slice(0,60).forEach(x=>{x=obj(x);let mo=clip(x.ay,7),fr=clip(x.kaynak,160),to=clip(x.hedef,160);if(!/^\d{4}-\d{2}$/.test(mo)||!fr||!to){sk++;return}
  let r=rows.find(y=>y&&y.month===mo&&same(y.from,fr)&&same(y.to,to));if(r){if(r.status&&r.status!=="proposed"){sk++;return}u++}else{if(rows.length>=200){sk++;return}r={month:mo,from:fr,to,status:"proposed"};rows.push(r);a++}
  let n=num2(x.tutar);if(n!=null&&n>=0)r.amount=n;let g=clip(x.gerekce,300);if(g)r.reason=g});
 if(a||u)state.vp_rl_log=rows;return `Bütçe kaydırma: ${a} yeni öneri, ${u} güncellendi${sk?", "+sk+" atlandı (ay YYYY-AA, kaynak ve hedef zorunlu; onaylanmış / uygulanmış kayıt değiştirilmez)":""}.`}
{const _rb4=ruleBase;ruleBase=function(f){let r=_rb4.apply(this,arguments);if(!f||!r)return r;
 if(f.id==="vp_mp_plan"&&has("vp_mp_plan","acos")){let t=acosTxt();if(t)r+=" "+t}
 if(f.id==="vp_rl_targets"){let t=rlTgtTxt();if(t)r+=" Kullanılan hedefler: "+t+"."}
 return r}}
function x10Warns(){if(!active())return[];let W=[],t="Yıllık plan · kanallar",ch=lst("mk_ads_channels");
 Object.keys(ADXCH).forEach(c=>{if(!has("vp_channels",c))return;
  if(isOn("mk_ads_channels")&&!ADXCH[c].some(v=>ch.includes(v)))W.push({id:"vp_channels",k:"Uyumsuzluk",t,m:`${ADXL[c]} plana alındı ama Pazarlama › Reklam Kanalları'nda karşılığı seçilmedi.`});
  if(on("vp_extra_budget")&&!xBud(c))W.push({id:"vp_extra_budget",k:"Eksik bilgi",t,m:`${ADXL[c]} aylık bütçesi girilmedi: yıllık bütçe tablosu ve senaryolar bu kanalı eksik hesaplar.`})});
 if(has("vp_channels","youtube")){if(isOn("mk_platforms")&&!lst("mk_platforms").includes("youtube"))W.push({id:"vp_channels",k:"Uyumsuzluk",t,m:"YouTube plana alındı ama Pazarlama › Mecralar'da seçilmedi."});
  if(on("vp_yt_freq")&&!state.vp_yt_freq)W.push({id:"vp_yt_freq",k:"Eksik bilgi",t,m:"YouTube plana alındı ama yayın sıklığı seçilmedi: iş yükü ve içerik planı videoları sayamaz."})}
 if(has("vp_ms_plan","uet")&&!txt(obj(state.mk_ids).ms_uet))W.push({id:"vp_ms_plan",k:"Eksik bilgi",t,m:"Microsoft UET etiket kimliği girilmedi (Ortak Bilgiler › Hesap ve Etiket Kimlikleri)."});
 if(has("vp_mp_plan","acos")&&acosM()==null)W.push({id:"vp_mp_plan",k:"Öneri",t,m:"ACoS sınırı brüt kâr marjından türetilir ama Kapsam, Hedefler ve Döngü › Dönüşüm Değeri'nde brüt kâr marjı girilmedi."});
 if(rlOn()){let tr="Bütçe kaydırma",met=on("vp_rl_metric")&&state.vp_rl_metric?state.vp_rl_metric:"auto",G=glbRoas();
  let miss=Object.keys(RLC).filter(c=>has("vp_channels",c)).filter(c=>{let x=rlTarget(c);return met==="cpa"?x.cpa==null:met==="roas"?(x.roas==null&&G==null):(x.roas==null&&x.cpa==null&&G==null)});
  if(miss.length)W.push({id:"vp_rl_targets",k:"Eksik bilgi",t:tr,m:`Hedefi belli olmayan kanal: ${miss.map(c=>RLC[c]).join(", ")} — bu kanallarda kaydırma önerisi değerlendirilemez.`});
  let mx=num2(state.vp_rl_max);if(on("vp_rl_max")&&mx!=null&&mx>50)W.push({id:"vp_rl_max",k:"Öneri",t:tr,m:`Bir seferde %${f0(mx)} kaydırma büyük bir değişiklik: Meta'da önemli düzenleme sayılıp öğrenme aşamasını yeniden başlatabilir; kademeli kaydırma önerilir.`});
  if(on("vp_rl_rules")&&arr("vp_rl_rules").length){
   if(!has("vp_rl_rules","learning"))W.push({id:"vp_rl_rules",k:"Öneri",t:tr,m:"“Öğrenme aşamasındakilere dokunma” seçilmedi: yeni ya da yapısı değişen kampanyalar henüz değerlendirilemezken bütçesi kesilebilir."});
   if(!has("vp_rl_rules","window"))W.push({id:"vp_rl_rules",k:"Öneri",t:tr,m:"“Yeterli değerlendirme süresi” seçilmedi: dönüşüm gecikmesi kapanmamış veriyle kaydırma önerilebilir."});
   if(has("vp_channels","awareness")&&!has("vp_rl_rules","awareness"))W.push({id:"vp_rl_rules",k:"Öneri",t:tr,m:"Marka bilinirliği plana alındı: “Bilinirlik bütçesi dönüşümle kesilmez” seçilmezse farkındalık kampanyaları ROAS'la değerlendirilip kesilebilir."})}}
 {let n=rlLog().filter(r=>r.status==="applied"&&!txt(r.approver)).length;if(n)W.push({id:"vp_rl_log",k:"Eksik bilgi",t:"Bütçe kaydırma",m:`${n} uygulanmış kaydırmada onaylayan yazılmamış.`})}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x10Warns);
/* 2026-12-14: reklam katkısı (artış) testleri ve açılış sayfası test planı */
const liftOn=()=>arr("vp_lift_tests").length>0;
const lpOn=()=>on("vp_lp_rules")||on("vp_lp_method");
const recs=id=>on(id)&&Array.isArray(state[id])?state[id].filter(r=>r&&typeof r==="object"):[];
const LTY={google_lift:"Google Conversion Lift",meta_lift:"Meta Conversion Lift / holdout",geo:"Bölge deneyi",brand_pause:"Marka kampanyası durdurma",rt_holdout:"Yeniden pazarlama kontrol grubu",ab_platform:"Platform içi A/B deneyi"};
const LDEC={planned:"Planlandı",running:"Sürüyor",scale:"Bütçe artırılır",keep:"Bütçe korunur",cut:"Bütçe azaltılır",inconclusive:"Sonuçsuz",win:"Kazandı",lose:"Kaybetti"};
function liftPlanTxt(){return recs("vp_lift_plan").slice(0,20).map(r=>[txt(r.name)||"?",LTY[r.type]||"",txt(r.scope),txt(r.month),num2(r.weeks)!=null?f0(num2(r.weeks))+" hafta":"",LDEC[r.decision]||"",txt(r.result)].filter(Boolean).join(" · ")).join("; ")}
function lpPagesTxt(){return recs("vp_lp_pages").slice(0,30).map(r=>[txt(r.url)||"?",txt(r.campaign),num2(r.cr)!=null?"dönüşüm %"+f0(num2(r.cr)):"",num2(r.cr_t)!=null?"hedef %"+f0(num2(r.cr_t)):"",{ok:"uygun",update:"güncellenecek",new:"yeni sayfa gerekli"}[r.status]||""].filter(Boolean).join(" · ")).join("; ")}
function lpTestsTxt(){return recs("vp_lp_tests").slice(0,20).map(r=>[txt(r.page)||"?",txt(r.change),txt(r.month),LDEC[r.decision]||"",txt(r.result)].filter(Boolean).join(" · ")).join("; ")}
function liftAdsTxt(){if(!liftOn())return "";let P=liftPlanTxt();
 return "Artış testleri: "+[R("vp_lift_tests"),R("vp_lift_rules")].filter(Boolean).join(" ")+" reklam-plani.md'de “Artış testleri” bölümü yazılır: test takvimi (aynı kanalda aynı anda tek test), her test için fizibilite (gereken dönüşüm, süre, bütçe), ana ölçüt ve karar eşiği; şartları sağlanmayan test önerilmez ve nedeni yazılır."
  +(P?" Mevcut test planı: "+P+".":"")
  +" plan-reklam.json'a \"artisTestleri\":[{\"ad\":\"…\",\"tur\":\"google_lift|meta_lift|geo|brand_pause|rt_holdout|ab_platform\",\"kapsam\":\"kanal — kampanya\",\"hipotez\":\"…\",\"olcut\":\"conv|value|icpa|iroas\",\"ay\":\"YYYY-AA\",\"hafta\":4,\"kontrol\":10,\"butce\":0}] eklenir."}
function lpAdsTxt(){if(!lpOn())return "";let P=lpPagesTxt(),T=lpTestsTxt();
 return "Açılış sayfaları: "+[R("vp_lp_rules"),R("vp_lp_method"),R("vp_lp_test_rules")].filter(Boolean).join(" ")+" reklam-plani.md'de kampanya / reklam grubu → açılış sayfası eşlemesi, sayfa başına mevcut ve hedef dönüşüm oranı ve yıllık açılış sayfası test planı (varyant başına gereken ziyaret dahil) yazılır; uygun sayfası olmayan kampanya için yeni sayfa önerilir."
  +(P?" Mevcut açılış sayfaları: "+P+".":"")+(T?" Mevcut testler: "+T+".":"")
  +" plan-reklam.json'a \"acilisSayfalari\":[{\"url\":\"/yol/\",\"kampanya\":\"…\",\"donusum\":0,\"hedef\":0,\"formAlani\":0,\"durum\":\"ok|update|new\",\"not\":\"…\"}] ve \"sayfaTestleri\":[{\"sayfa\":\"/yol/\",\"hipotez\":\"…\",\"degisiklik\":\"…\",\"olcut\":\"…\",\"ay\":\"YYYY-AA\",\"hafta\":2,\"orneklem\":0}] eklenir (dönüşüm oranları yüzde)."}
function liftRevTxt(){if(!liftOn())return "";let A=recs("vp_lift_plan").filter(r=>r.decision==="running"||r.decision==="planned");
 return "Artış testleri: "+(A.length?"süren ve planlanan testler — "+A.map(r=>txt(r.name)+(txt(r.month)?" ("+txt(r.month)+")":"")).join(", ")+". ":"")+"Biten testin sonucunu yalnız planlanan süre ve güç dolduysa yorumla; sonucu ve kararı plan-performans.json'a \"artisTestleri\":[{\"ad\":\"…\",\"sonuc\":\"…\",\"karar\":\"scale|keep|cut|inconclusive\"}] olarak yaz"+(has("vp_lift_rules","apply")?"; anlamlı sonucun artımlı ROAS / iCPA'sını kanal hedefleri ve bütçe kaydırma önerisinde kullan":"")+"."}
function lpRevTxt(){if(!lpOn())return "";return "Açılış sayfaları: reklam trafiği alan sayfaların bu ayki dönüşüm oranını ve süren sayfa testlerinin durumunu raporla; plan-performans.json'a \"acilisSayfalari\":[{\"url\":\"/yol/\",\"donusum\":0}] ve biten testler için \"sayfaTestleri\":[{\"sayfa\":\"/yol/\",\"degisiklik\":\"…\",\"sonuc\":\"…\",\"karar\":\"win|lose|inconclusive\"}] ekle; test, hesaplanan örnekleme ya da süreye ulaşmadan sonuçlandırılmaz."}
function recImp(id,A,key,M,max,lbl){let rows=Array.isArray(state[id])?JSON.parse(JSON.stringify(state[id])):[],a=0,u=0,sk=0;
 A.slice(0,max).forEach(x=>{x=obj(x);let o={};M.forEach(([j,k,t,ok])=>{let v=x[j];if(v==null||v==="")return;if(t==="n"){let n=num2(v);if(n!=null&&n>=0)o[k]=n}else if(t==="e"){if(ok.includes(v))o[k]=v}else{let c=clip(v,t||200);if(c)o[k]=c}});
  let kv=key(o);if(!kv){sk++;return}let r=rows.find(y=>y&&key(y)===kv);if(r){Object.assign(r,o);u++}else{if(rows.length>=200){sk++;return}rows.push(o);a++}});
 if(a||u)state[id]=rows;return `${lbl}: ${a} yeni, ${u} güncellendi${sk?", "+sk+" atlandı":""}.`}
const LTV=Object.keys(LTY);
function liftImp(A){return recImp("vp_lift_plan",A,r=>txt(r.name).toLocaleLowerCase("tr"),[["ad","name",120],["tur","type","e",LTV],["kapsam","scope",160],["hipotez","hypothesis",300],["olcut","metric","e",["conv","value","icpa","iroas"]],["ay","month",7],["hafta","weeks","n"],["kontrol","holdout","n"],["butce","budget","n"],["sonuc","result",300],["karar","decision","e",["planned","running","scale","keep","cut","inconclusive"]]],40,"Artış testleri")}
function lpPageImp(A){return recImp("vp_lp_pages",A,r=>txt(r.url).toLocaleLowerCase("tr"),[["url","url",300],["kampanya","campaign",160],["donusum","cr","n"],["hedef","cr_t","n"],["formAlani","fields","n"],["durum","status","e",["ok","update","new"]],["not","note",300]],60,"Açılış sayfaları")}
function lpTestImp(A){return recImp("vp_lp_tests",A,r=>(txt(r.page)+"|"+txt(r.change)).toLocaleLowerCase("tr"),[["sayfa","page",300],["hipotez","hypothesis",300],["degisiklik","change",200],["olcut","metric",120],["ay","month",7],["hafta","weeks","n"],["orneklem","sample","n"],["sonuc","result",300],["karar","decision","e",["planned","running","win","lose","inconclusive"]]],40,"Açılış sayfası testleri")}
function x11Warns(){if(!active())return[];let W=[],t="Yıllık plan · artış testleri",tl="Yıllık plan · açılış sayfaları";
 if(liftOn()){
  if(has("vp_lift_tests","google_lift")&&!has("vp_channels","google_ads"))W.push({id:"vp_lift_tests",k:"Uyumsuzluk",t,m:"Google Conversion Lift seçildi ama Google Ads plana alınmadı."});
  if(has("vp_lift_tests","meta_lift")&&!has("vp_channels","meta_ads"))W.push({id:"vp_lift_tests",k:"Uyumsuzluk",t,m:"Meta Conversion Lift seçildi ama Meta Ads plana alınmadı."});
  if(has("vp_lift_tests","google_lift")){let y=on("vp_targets")?cell("vp_targets","target","ad_conv"):null;if(y!=null&&y/12<1000)W.push({id:"vp_lift_tests",k:"Öneri",t,m:`Yıllık reklam dönüşümü hedefi ayda ~${f0(Math.round(y/12))}: Google Conversion Lift ayda en az 1.000 gözlenen dönüşüm ve en az 5.000 ABD doları bütçe ister; şart sağlanmıyorsa bölge deneyi ya da platform içi deney seçin.`})}
  if(has("vp_lift_tests","meta_lift")&&isOn("mt_px_method")&&(state.mt_px_method==="pixel_only"||!state.mt_px_method))W.push({id:"vp_lift_tests",k:"Eksik bilgi",t,m:"Meta Conversion Lift web olaylarında Conversions API ister; Meta › Kurulum Yöntemi'nde sunucu taraflı gönderim seçilmedi."});
  if(has("vp_lift_tests","geo")&&recs("vp_region_list").length<2&&!["region","national","national_intl"].includes(state.operating_region))W.push({id:"vp_lift_tests",k:"Öneri",t,m:"Bölge deneyi için en az birkaç benzer bölge gerekir; Plan Bölgeleri'nde bölge yok ve hizmet coğrafyası dar."});
  if(rlOn()&&on("vp_lift_rules")&&arr("vp_lift_rules").length&&!has("vp_lift_rules","freeze"))W.push({id:"vp_lift_rules",k:"Öneri",t,m:"Bütçe kaydırma kuralları açık: “Test süresince yapı ve bütçe değişmez” seçilmezse test kampanyasında kaydırma testi bozar."});
  let L=recs("vp_lift_plan"),seen={};L.forEach(r=>{let k=txt(r.scope).toLocaleLowerCase("tr")+"|"+txt(r.month);if(txt(r.scope)&&txt(r.month)){if(seen[k]&&has("vp_lift_rules","one_at_time"))W.push({id:"vp_lift_plan",k:"Uyumsuzluk",t,m:`${txt(r.scope)} için ${txt(r.month)} ayında birden çok test var; aynı kampanyada aynı anda tek test kuralı seçili.`});seen[k]=1}});
  let nm=L.filter(r=>!r.metric).length;if(nm&&has("vp_lift_rules","metric"))W.push({id:"vp_lift_plan",k:"Eksik bilgi",t,m:`${nm} testte ana ölçüt seçilmedi.`})}
 if(lpOn()){
  if(has("vp_lp_rules","speed")&&FI.cwv_targets&&isOn("cwv_targets")&&!isset(FI.cwv_targets))W.push({id:"vp_lp_rules",k:"Öneri",t:tl,m:"Hız kuralı seçildi ama Kararlar › Core Web Vitals hedefleri girilmedi."});
  if(on("vp_lp_method")&&state.vp_lp_method==="site_tool"&&FI.feature_flag_tool&&isOn("feature_flag_tool")&&!state.feature_flag_tool)W.push({id:"vp_lp_method",k:"Öneri",t:tl,m:"Sitede A/B test yöntemi seçildi ama Kararlar › Özellik Bayrağı Aracı seçilmedi."});
  if(has("vp_lp_rules","noindex")&&isOn("noindex_page_types")&&isset(FI.noindex_page_types)&&!lst("noindex_page_types").includes("campaign"))W.push({id:"vp_lp_rules",k:"Uyumsuzluk",t:tl,m:"Reklam sayfaları dizine kapatılacak ama Kararlar › Dizine Kapatılacak Sayfa Türleri'nde reklam açılış ve kampanya sayfaları seçilmedi."});
  recs("vp_lp_pages").forEach(r=>{let a=num2(r.cr),b=num2(r.cr_t);if(a!=null&&b!=null&&b<=a)W.push({id:"vp_lp_pages",k:"Öneri",t:tl,m:`${txt(r.url)||"Bir sayfa"}: hedef dönüşüm oranı (%${f0(b)}) mevcut oranın (%${f0(a)}) altında ya da eşit.`})});
  if(has("vp_lp_test_rules","sample")){let n=recs("vp_lp_tests").filter(r=>num2(r.sample)==null&&r.decision!=="inconclusive").length;if(n)W.push({id:"vp_lp_tests",k:"Eksik bilgi",t:tl,m:`${n} sayfa testinde varyant başına gereken ziyaret yazılmadı (örneklem önceden hesaplanır kuralı).`})}}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x11Warns);
/* 2026-12-14: müşteri yaşam boyu değeri ve lead karşılama kapasitesi */
function capRows(){let f=FI.vp_lead_cap;if(!f||!on("vp_lead_cap"))return[];let V=obj(state.vp_lead_cap);return (f.rows||[]).filter(r=>has("vp_goals",r.id)).map(r=>{let x=obj(V[r.id]);return {id:r.id,l:String(r.label),cap:num2(x.cap),sla:num2(x.sla)}})}
function capTot(){let R=capRows().filter(x=>x.cap!=null);return R.length?R.reduce((a,x)=>a+x.cap,0):null}
function capTxt(){return capRows().filter(x=>x.cap!=null||x.sla!=null).map(x=>x.l+(x.cap!=null?" ayda "+f0(x.cap):"")+(x.sla!=null?" (ilk dönüş "+f0(x.sla)+" saat)":"")).join("; ")}
function capExp(){if(!on("vp_targets"))return null;let a=cell("vp_targets","target","ad_conv"),o=cell("vp_targets","target","org_conv");if(a==null&&o==null)return null;return ((a||0)+(o||0))/12}
function ltvAdsTxt(){let B=vBasis();if(B==="first"||!vals().some(x=>x.v!=null))return "";
 return "Değerin esası "+(B==="ltv"?"yaşam boyu değer":"ilk yılın değeri")+": kanal hedefleri ve başa baş ROAS bu değere göre hesaplanır, reklam panellerine ilk satış değeri gönderilir; uzun geri dönüş süresi raporda nakit akışı notuyla yazılır."
  +(has("vp_channels","google_ads")?" Google'da satın alma hedefli değere göre teklif kampanyalarında müşteri yaşam döngüsü hedefi (yeni müşteri değeri) kullanılır: eklenen değer + tipik ilk satış ≈ yeni müşterinin yaşam boyu getirisi; lead hedefli kampanyada yalnız yeni müşteri modu değerlendirilir.":"")}
function capAdsTxt(){let T=capTot();if(T==null)return "";let e=capExp();
 return "Lead karşılama kapasitesi: "+capTxt()+" (toplam ayda "+f0(T)+"). Reklam planı her ay için kanal bazında beklenen lead sayısını yazar; bütün kanalların toplamı (organik dahil) kapasiteyi aşmaz"+(e!=null?" — yıllık hedeflerden beklenen ayda ~"+f0(Math.round(e)):"")+". "+(R("vp_lead_overflow")||"")}
function capRevTxt(){if(capTot()==null)return "";return "Lead kapasitesi: bu ayki lead sayısını (bütün kanallar, esas dönüşüm kaynağından) kapasiteyle (ayda "+f0(capTot())+") ve CRM'deki ilk dönüş süresini hedefle karşılaştır; aşım ya da gecikme varsa nedenini ve “Kapasite Aşılırsa” kurallarına göre öneriyi yaz"+(labs("vp_lead_overflow").length?" ("+labs("vp_lead_overflow").join(", ")+")":"")+"."}
function x12Warns(){if(!active())return[];let W=[],t="Yıllık plan · değer ve kapasite",B=vBasis();
 if(B!=="first")vals().forEach(x=>{if(x.a==null)return;if(x.fq==null)W.push({id:"vp_values",k:"Eksik bilgi",t,m:`${x.l}: değerin esası ${B==="ltv"?"yaşam boyu":"ilk yıl"} ama yılda satın alma sayısı girilmedi; değer ilk satışla hesaplanıyor.`});
  if(B==="ltv"&&x.lf==null)W.push({id:"vp_values",k:"Eksik bilgi",t,m:`${x.l}: yaşam boyu değer için müşteri olarak kalma süresi girilmedi.`});
  if(B==="ltv"&&x.lf!=null&&x.lf>5)W.push({id:"vp_values",k:"Öneri",t,m:`${x.l}: müşteri olarak kalma süresi ${f0(x.lf)} yıl — uzun varsayım reklam hedefini fazla gevşetir; elde tutma verisi güncel değilse ilk yılın değerini kullanın.`})});
 let T=capTot(),e=capExp();
 if(on("vp_lead_cap")&&T==null)W.push({id:"vp_lead_cap",k:"Öneri",t,m:"Lead hedefi var ama satış ekibinin aylık karşılama kapasitesi girilmedi: plan karşılanamayacak kadar lead hedefleyebilir."});
 if(T!=null){
  if(e!=null&&e>T)W.push({id:"vp_lead_cap",flag:"vp_targets",k:"Uyumsuzluk",t,m:`Yıllık dönüşüm hedeflerinden beklenen ayda ~${f0(Math.round(e))} lead, karşılama kapasitesi ayda ${f0(T)}: ya hedef düşürülür ya da kapasite artırılır.`});
  let P=scenPick(),pc=P?num2(P.conv):null;if(pc!=null&&pc>T)W.push({id:"vp_lead_cap",flag:"vp_scen_table",k:"Uyumsuzluk",t,m:`Uygulanacak senaryonun aylık tahmini dönüşümü (${f0(pc)}) karşılama kapasitesini (${f0(T)}) aşıyor.`});
  let pr=(Array.isArray(state.vp_perf)?state.vp_perf:[]).filter(r=>r&&/^\d{4}-\d{2}$/.test(txt(r.month))).sort((a,b)=>txt(a.month)<txt(b.month)?-1:1),lr=pr[pr.length-1];
  if(lr){let n=(num2(lr.conv_total)!=null?num2(lr.conv_total):(num2(lr.ad_conv)||0)+(num2(lr.org_conv)||0));if(n>T)W.push({id:"vp_lead_cap",flag:"vp_perf",k:"Öneri",t,m:`${txt(lr.month)} ayında ${f0(n)} dönüşüm, karşılama kapasitesi ${f0(T)}: “Kapasite Aşılırsa” kurallarını uygulayın.`})}}
 if(has("vp_lead_overflow","schedule")&&FI.oc_hours&&!isset(FI.oc_hours))W.push({id:"vp_lead_overflow",k:"Eksik bilgi",t,m:"Reklamlar çalışma saatlerine göre zamanlanacak ama Ortak Bilgiler › Çalışma Saatleri girilmedi."});
 if(has("vp_lead_overflow","prioritize")&&!isOn("si_priority")&&!isOn("crm_scoring"))W.push({id:"vp_lead_overflow",k:"Öneri",t,m:"Lead'ler önceliğe göre sıralanacak ama Satış › Öncelik Puanı Kuralı ya da CRM lead puanlaması seçilmedi."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x12Warns);
/* 2026-12-14: bütçe kesintisi önceliği ve plan onayı / değişiklik kaydı */
const CUTL={brand:"Marka araması (koruma)",search_top:"En kârlı arama kampanyaları",retarget:"Yeniden pazarlama",perf_other:"Diğer lead / satış kampanyaları",prospecting:"Yeni kitleye sosyal reklam",marketplace:"Pazar yeri reklamları",other_ch:"Microsoft ve diğer reklam kanalları",awareness:"Marka bilinirliği",tests:"Artış testleri ve yeni denemeler"};
function cutDefault(){let g=has("vp_channels","google_ads")||has("vp_channels","microsoft_ads"),soc=["meta_ads","linkedin_ads","tiktok_ads"].some(c=>has("vp_channels",c)),L=[];
 if(g)L.push(["brand","Marka kelimesinde rakip reklamı varsa en son kesilir"],["search_top","Hedef ROAS'ın üstündeki arama kampanyaları"]);
 if(arr("vp_rt_audiences").length)L.push(["retarget","Artış testi zayıf çıkarsa alt sıraya iner"]);
 L.push(["perf_other",""]);if(soc)L.push(["prospecting",""]);if(has("vp_channels","marketplace_ads"))L.push(["marketplace","Stoklu çok satan ürünler korunur"]);
 if(has("vp_channels","microsoft_ads")||has("vp_channels","other_ads"))L.push(["other_ch",""]);if(has("vp_channels","awareness"))L.push(["awareness","Uzun vadeli etki; kesinti marka araması takibiyle izlenir"]);
 if(liftOn())L.push(["tests","Süren test kesintiden etkilenecekse test ertelenir"]);return L.map((x,i)=>({rank:i+1,item:x[0],note:x[1]||undefined}))}
window.vpCutFill=function(){if(typeof requireProject==="function"&&!requireProject())return;let cur=Array.isArray(state.vp_cut_order)?state.vp_cut_order.filter(r=>r&&r.item):[],have=new Set(cur.map(r=>r.item)),add=cutDefault().filter(r=>!have.has(r.item));
 const msg=t=>{let e=document.getElementById("vpCutMsg");if(e)e.textContent=t};if(!add.length){msg("Önerilen kalemlerin hepsi listede.");return}let base=cur.reduce((a,r)=>Math.max(a,num2(r.rank)||0),0);add.forEach((r,i)=>{r.rank=base+i+1;Object.keys(r).forEach(k=>r[k]===undefined&&delete r[k])});
 state.vp_cut_order=cur.concat(add);save();if(typeof refreshField==="function")refreshField("vp_cut_order");renderRules();renderProgress()};
window.FT_TOOLS=window.FT_TOOLS||{};FT_TOOLS.vp_cut_order=()=>`<div class="mkBtns"><button type="button" class="btn" data-v26="view" onclick="vpCutFill()">Önerilen sırayı doldur</button><span class="prHint" id="vpCutMsg" role="status">Plandaki kanallara göre başlangıç sırası; var olan kalemlere dokunmaz.</span></div>`;
function totBud(){let t=0,any=false;[["google_ads","mk_gads_budget"],["meta_ads","mk_meta_budget"],["linkedin_ads","mk_li_budget"],["tiktok_ads","mk_tt_budget"]].forEach(([c,id])=>{if(!has("vp_channels",c))return;let n=num(state[id]);if(n!=null){t+=n;any=true}});
 Object.keys(ADXL).forEach(c=>{if(!has("vp_channels",c))return;let n=num2(obj(obj(state.vp_extra_budget)[c]).budget);if(n!=null){t+=n;any=true}});return any?t:null}
function cutAdsTxt(){if(!on("vp_cut_mode")||!state.vp_cut_mode)return "";return "Bütçe kesilirse: "+[R("vp_cut_mode"),R("vp_cut_order"),R("vp_cut_floor")].filter(Boolean).join(" ")+" reklam-plani.md'de “Bütçe kesilirse” bölümü yazılır: %20 ve %40 kesintide hangi kalemlerin azaltılacağı ya da duracağı ve aylık bütçenin yeni dağılımı (tablo)."}
const GVK={initial:"İlk yıllık plan",quarterly:"Çeyreklik revizyon",adjust:"Ara düzeltme",urgent:"Acil değişiklik"};
function govRows(){return recs("vp_plan_versions")}
function govCur(){let A=govRows().filter(r=>r.status==="approved");if(!A.length)return "";let r=A[A.length-1];return [txt(r.version),txt(r.date),txt(r.approver)?"onaylayan: "+txt(r.approver):""].filter(Boolean).join(" · ")}
function govRevTxt(){if(!on("vp_plan_versions"))return "";let c=govCur();
 return "Plan sürümü: yürürlükteki sürüm "+(c||"yok (önce ilk yıllık planı sürüm olarak kaydet)")+". "+[R("vp_plan_approver"),R("vp_plan_change_rules"),R("vp_plan_threshold")].filter(Boolean).join(" ")
  +" Önerdiğin değişiklik yeni sürüm gerektiriyorsa (çeyreklik revizyon ya da eşiği aşan değişiklik) plan-performans.json'a \"planSurumleri\":[{\"surum\":\"v1.1\",\"tarih\":\"YYYY-AA-GG\",\"tur\":\"quarterly|adjust|urgent\",\"ozet\":\"ne değişti\",\"gerekce\":\"…\",\"butceEtkisi\":\"…\"}] ekle; sürüm kullanıcı onaylayana kadar taslaktır ve uygulanmaz."}
function govImp(A){const key=v=>txt(v).toLocaleLowerCase("tr"),lock=new Set((Array.isArray(state.vp_plan_versions)?state.vp_plan_versions:[]).filter(r=>r&&(r.status==="approved"||r.status==="rejected")).map(r=>key(r.version)));
 let B=A.filter(x=>!lock.has(key(obj(x).surum))),sk=A.length-B.length;
 let r=recImp("vp_plan_versions",B,x=>key(x.version),[["surum","version",20],["tarih","date",10],["tur","kind","e",["initial","quarterly","adjust","urgent"]],["ozet","summary",300],["gerekce","reason",300],["butceEtkisi","budget",160]],24,"Plan sürümleri");
 (Array.isArray(state.vp_plan_versions)?state.vp_plan_versions:[]).forEach(x=>{if(x&&!x.status)x.status="draft"});
 return sk?r.replace(/\.$/,"")+`, ${sk} onaylanmış ya da reddedilmiş sürüm değiştirilmedi.`:r}
function x13Warns(){if(!active())return[];let W=[],t="Yıllık plan · bütçe kesintisi",tg="Yıllık plan · plan onayı";
 if(on("vp_cut_mode")&&state.vp_cut_mode==="priority"){let C=recs("vp_cut_order");
  if(!C.length)W.push({id:"vp_cut_order",k:"Eksik bilgi",t,m:"Öncelik sırasına göre kesinti seçildi ama Kesinti Öncelik Sırası boş: “Önerilen sırayı doldur” ile başlayın."});
  let seen={};C.forEach(r=>{let k=num2(r.rank);if(k==null)return;if(seen[k])W.push({id:"vp_cut_order",k:"Uyumsuzluk",t,m:`${f0(k)}. sırada birden çok kalem var: sıra numaraları tekil olmalı.`});seen[k]=1});
  let it={};C.forEach(r=>{if(r.item){if(it[r.item])W.push({id:"vp_cut_order",k:"Uyumsuzluk",t,m:`“${CUTL[r.item]||r.item}” listede birden çok kez var.`});it[r.item]=1}})}
 {let fl=on("vp_cut_floor")?num2(state.vp_cut_floor):null,tb=totBud();if(fl!=null&&tb!=null&&fl>tb)W.push({id:"vp_cut_floor",k:"Uyumsuzluk",t,m:`En düşük çalışma bütçesi (${f0(fl)}) şu anki toplam aylık reklam bütçesinden (${f0(tb)}) büyük.`})}
 if(on("vp_plan_approver")&&state.vp_plan_approver==="workflow"&&state.approval_enabled!==true)W.push({id:"vp_plan_approver",flag:"approval_enabled",k:"Uyumsuzluk",t:tg,m:"Plan onay akışıyla onaylanacak ama Kararlar › İş Akışları ve Onay Mekanizmaları'nda dört göz onay akışı etkin değil."});
 if(on("vp_plan_versions")){let V=govRows();
  let na=V.filter(r=>r.status==="approved"&&!txt(r.approver)).length;if(na)W.push({id:"vp_plan_versions",k:"Eksik bilgi",t:tg,m:`${na} onaylanmış sürümde onaylayan yazılmamış.`});
  let vs={};V.forEach(r=>{let k=txt(r.version).toLocaleLowerCase("tr");if(!k)return;if(vs[k])W.push({id:"vp_plan_versions",k:"Uyumsuzluk",t:tg,m:`${txt(r.version)} sürüm numarası birden çok kayıtta var.`});vs[k]=1});
  if(V.length&&!V.some(r=>r.status==="approved"))W.push({id:"vp_plan_versions",k:"Öneri",t:tg,m:"Plan sürümlerinin hiçbiri onaylanmadı: yürürlükteki plan belli değil."})}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x13Warns);
/* 2026-12-14: ürün / hizmet öncelikleri ve enflasyon / kur ayarlaması */
const inflOn=()=>on("vp_infl_mode")&&["planned","quarterly","fx"].includes(state.vp_infl_mode);
function inflK(){let r=on("vp_infl_rate")?num2(state.vp_infl_rate):null;if(r==null)return null;let g=1+r/100,a=0;for(let i=0;i<12;i++)a+=Math.pow(g,i/12);return {r,yr:a,dec:Math.pow(g,11/12)}}
function inflCtx(){let m=state.vp_infl_mode;if(m==="planned"){let k=inflK();return k?`beklenen yıllık %${f0(k.r)}; aylık bütçe ay ay artar (12. ay ilk ayın ${f0(Math.round(k.dec*100)/100)} katı, yıllık toplam ilk ayın ${f0(Math.round(k.yr*10)/10)} katı)`:"beklenen orana göre artış (oran girilmedi)"}
 if(m==="quarterly")return "her çeyrek başında son çeyreğin gerçekleşen TÜFE'siyle güncellenir";if(m==="fx"){let x=on("vp_fx_rate")?num2(state.vp_fx_rate):null;return "bütçe döviz cinsinden planlanır"+(x!=null?" (planlama kuru "+f0(x)+" TL)":" (planlama kuru girilmedi)")}return ""}
function inflAdsTxt(){if(!inflOn())return "";return "Enflasyon ve kur: "+inflCtx()+". "+[R("vp_infl_mode"),R("vp_infl_rate"),R("vp_fx_rate"),R("vp_infl_rules")].filter(Boolean).join(" ")+" Aylık bütçe tablosu bu ayarla yazılır; senaryolar ve dönüşüm tahminleri tıklama başı maliyetin aynı oranda arttığı varsayımıyla hesaplanır (geçmiş 16 aydan ölçülen artış farklıysa o kullanılır)."}
function inflRevTxt(){if(!inflOn())return "";return "Enflasyon ve kur: plan varsayımını ("+inflCtx()+") son TÜFE (TÜİK, her ayın 3'ünde) ve kur gerçekleşmesiyle karşılaştır"+(has("vp_infl_rules","real_targets")?"; değer hedeflerini nominal ve reel olarak raporla":"")+"; sapma büyükse bütçe ya da hedef güncellemesini (Plan Sürümleri kuralıyla) öner."}
{const _rb5=ruleBase;ruleBase=function(f){let r=_rb5.apply(this,arguments);if(!f||!r)return r;
 if(f.id==="vp_prod_rules"&&has("vp_prod_rules","margin")){let t=prodBE();if(t)r+=" "+t}
 return r}}
if(typeof rule==="function"){const _rl6=rule;rule=function(f){let r=_rl6.apply(this,arguments);if(f&&f.id==="vp_budget_split"&&r&&inflOn()){r=r.replace("yıllık toplam Aylık Bütçe kararlarının 12 katını geçmez","yıllık toplam enflasyon ayarlı aylık bütçelerin toplamını geçmez");r+=" Enflasyon ayarlaması seçili olduğu için aylık bütçeler ay ay artar; yıllık toplam aylık bütçe kararlarının 12 katı değil, enflasyon ayarlı aylık bütçelerin toplamıdır."}return r}}
const PRL={A:"A",B:"B",C:"C"},CAPL={open:"kapasite açık",limited:"kapasite sınırlı",full:"kapasite dolu"};
function prodRows(){return recs("vp_prod_list").filter(r=>txt(r.name))}
const prodOn=()=>prodRows().length>0;
function prodTxt(){return prodRows().slice(0,30).map(r=>[txt(r.name)+(window.SKU?window.SKU.tag(r.name):""),r.priority?"öncelik "+r.priority:"",num2(r.margin)!=null?"marj %"+f0(num2(r.margin)):"",CAPL[r.capacity]||"",txt(r.season)?"sezon "+txt(r.season):""].filter(Boolean).join(" · ")).join("; ")}
function prodBE(){let L=prodRows().filter(r=>num2(r.margin)>0);return L.length?"Ürün bazında başa baş ROAS: "+L.map(r=>txt(r.name)+" "+f0(Math.round(100/num2(r.margin)*100)/100)).join(", ")+".":""}
function prodReportTxt(){if(!prodOn())return "";return "Ürün / hizmet öncelikleri: "+prodTxt()+". "+(R("vp_prod_rules")||"")+" firsat-raporu.md'de fırsatlar ürüne göre de gruplanır."}
function prodContentTxt(){if(!prodOn()||!(has("vp_prod_rules","content")||has("vp_prod_rules","season")))return "";return "İçerik takvimi ürün önceliğine göre: "+prodRows().filter(r=>r.priority==="A").map(r=>txt(r.name)).join(", ")+(prodRows().some(r=>r.priority==="A")?" önce ve daha sık":"A öncelikli ürün yok")+"; sezonu yazılı ürünlerin içeriği sezondan 6–8 hafta önce yayına alınır."}
function prodAdsTxt(){if(!prodOn())return "";let full=prodRows().filter(r=>r.capacity==="full").map(r=>txt(r.name));
 return "Ürün / hizmet öncelikleri: "+prodTxt()+". "+(R("vp_prod_rules")||"")+(has("vp_prod_rules","budget")?" reklam-plani.md'de ürün bazında aylık bütçe dağılımı tablosu (Ürün | Öncelik | Kanal | Pay | Gerekçe) yazılır.":"")+(full.length&&has("vp_prod_rules","capacity")?" Kapasitesi dolu, reklamı durdurulacak: "+full.join(", ")+".":"")}
window.vpProdFill=function(){if(typeof requireProject==="function"&&!requireProject())return;let L=lines(state.oc_services).map(x=>x.split("|")[0].trim()).filter(Boolean),cur=Array.isArray(state.vp_prod_list)?state.vp_prod_list.filter(r=>r&&typeof r==="object"):[],have=new Set(cur.map(r=>txt(r.name).toLocaleLowerCase("tr"))),add=L.filter(n=>!have.has(n.toLocaleLowerCase("tr"))).slice(0,60).map(n=>({name:n}));
 const msg=t=>{let e=document.getElementById("vpProdMsg");if(e)e.textContent=t};if(!L.length){msg("Ürün ve Hizmetler › Ürün / Hizmet Listesi boş.");return}if(!add.length){msg("Listedeki kalemlerin hepsi tabloda.");return}
 state.vp_prod_list=cur.concat(add);save();if(typeof refreshField==="function")refreshField("vp_prod_list");renderRules();renderProgress()};
FT_TOOLS.vp_prod_list=()=>`<div class="mkBtns"><button type="button" class="btn" data-v26="view" onclick="vpProdFill()">Ürün / Hizmet Listesi'nden doldur</button><span class="prHint" id="vpProdMsg" role="status">Ortak Bilgiler'deki kalemleri satır olarak ekler; öncelik ve marjı siz girersiniz.</span></div>`;
function x14Warns(){if(!active())return[];let W=[],t="Yıllık plan · enflasyon ve kur",tp="Yıllık plan · ürün öncelikleri";
 if(on("vp_infl_mode")&&state.vp_infl_mode==="planned"&&!inflK())W.push({id:"vp_infl_rate",k:"Eksik bilgi",t,m:"Beklenen orana göre artış seçildi ama beklenen yıllık maliyet artışı girilmedi."});
 {let k=inflK();if(k&&k.r>100)W.push({id:"vp_infl_rate",k:"Öneri",t,m:`Beklenen yıllık artış %${f0(k.r)}: çok yüksek varsayım bütçeyi yıl sonunda ilk ayın ${f0(Math.round(k.dec*10)/10)} katına çıkarır; TCMB beklenti anketiyle karşılaştırın.`})}
 if(on("vp_infl_mode")&&state.vp_infl_mode==="fx"&&!(on("vp_fx_rate")&&num2(state.vp_fx_rate)>0))W.push({id:"vp_fx_rate",k:"Eksik bilgi",t,m:"Döviz cinsinden planlama seçildi ama planlama kuru girilmedi."});
 if(on("vp_prod_rules")&&arr("vp_prod_rules").length&&!prodOn())W.push({id:"vp_prod_list",k:"Eksik bilgi",t:tp,m:"Önceliğin plana yansıması seçildi ama Ürün / Hizmet Öncelikleri tablosu boş: “Ürün / Hizmet Listesi'nden doldur” ile başlayın."});
 if(prodOn()){let R0=prodRows();
  if(!R0.some(r=>r.priority==="A"))W.push({id:"vp_prod_list",k:"Öneri",t:tp,m:"Hiçbir ürün / hizmet A öncelikli değil: plan neyi öne çıkaracağını bilemez."});
  R0.filter(r=>r.priority==="A"&&r.capacity==="full").forEach(r=>W.push({id:"vp_prod_list",k:"Öneri",t:tp,m:`“${txt(r.name)}” A öncelikli ama kapasitesi dolu: reklamı durdurulur; önceliği ya da kapasiteyi gözden geçirin.`}));
  if(has("vp_prod_rules","margin")){let n=R0.filter(r=>num2(r.margin)==null).length;if(n)W.push({id:"vp_prod_list",k:"Eksik bilgi",t:tp,m:`${n} ürün / hizmette brüt kâr marjı girilmedi; ürün bazında başa baş ROAS hesaplanamaz.`})}
  let sn={};R0.forEach(r=>{let k=txt(r.name).toLocaleLowerCase("tr");if(sn[k])W.push({id:"vp_prod_list",k:"Uyumsuzluk",t:tp,m:`“${txt(r.name)}” tabloda birden çok kez var.`});sn[k]=1})
  /* ana listede olmayan satır (2026-12-15, kullanıcı isteği): kalem Ortak Bilgiler'de yeniden adlandırılmış ya da silinmiş olabilir */
  {let SV=new Set(lines(state.oc_services).map(x=>x.split("|")[0].trim().toLocaleLowerCase("tr")).filter(Boolean));if(SV.size)R0.filter(r=>!SV.has(txt(r.name).toLocaleLowerCase("tr"))).forEach(r=>W.push({id:"vp_prod_list",k:"Uyumsuzluk",t:tp,m:`“${txt(r.name)}” Ürün ve Hizmetler › Ürün / Hizmet Listesi'nde yok: kalem yeniden adlandırılmış ya da silinmiş olabilir. Tablonun altındaki “Ana listede olmayanlar” kutusundan ana listeye ekleyin ya da bir kaleme bağlayın.`}))}}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x14Warns);
/* 2026-12-14: ham veride kişisel veri ve geleneksel medya bütçesi */
function privTxt(){let r=R("vp_data_privacy");if(!r)return "";return r+(has("vp_data_privacy","local_only")&&env()!=="claude_ai"?" İlk aşamada "+DIR()+"veri/ klasörünü .gitignore'a ekle.":"")+(env()==="claude_ai"?" claude.ai'ye yalnız toplu ya da maskelenmiş dosya yüklenir.":"")}
const OFFL={events:"Etkinlik ve fuar",sponsorship:"Sponsorluk",ooh:"Açık hava",print_broadcast:"Basılı yayın, radyo, TV",local:"Yerel tanıtım ve basılı materyal"};
function offRows(){let f=FI.vp_offline_budget;if(!f||!on("vp_offline_budget"))return[];let V=obj(state.vp_offline_budget);return (f.rows||[]).map(r=>{let x=obj(V[r.id]),b=num2(x.budget);return b==null?null:{id:r.id,l:String(r.label),b,cur:x.currency||"TL",m:txt(x.months),t:f0(b)+" "+(x.currency||"TL")+(txt(x.months)?" ("+txt(x.months)+")":"")}}).filter(Boolean)}
function offBudTxt(){let L=offRows();if(!L.length)return "";return "Geleneksel medya, etkinlik ve sponsorluk bütçesi (yıllık): "+L.map(r=>r.l+" "+r.t).join("; ")+". Yıllık pazarlama bütçesi tablosunda reklam kanallarından ayrı sütun olarak aylara (yazılı aylara, yoksa kampanya dönemlerine) dağıtılır; her kalem için kampanya dönemine özel kod, kısa bağlantı ya da QR ile UTM önerilir ve bilinirlik göstergeleriyle değerlendirilir."}
function x15Warns(){if(!active())return[];let W=[],t="Yıllık plan · ham veride kişisel veri",to="Yıllık plan · geleneksel medya";
 let pii=(on("vp_conv_source")&&state.vp_conv_source==="crm")||has("vp_rt_audiences","customers")||has("vp_rt_audiences","lapsed");
 if(pii&&on("vp_data_privacy")&&!has("vp_data_privacy","aggregate")&&!has("vp_data_privacy","mask"))W.push({id:"vp_data_privacy",k:"Öneri",t,m:"Plan CRM ya da müşteri listesi verisi kullanıyor ama ham veride “yalnız toplu veri” ya da “kimlikler maskelenir” kuralı seçilmedi: indirilen dosyalarda ad, telefon ve e-posta kalabilir."});
 if(on("vp_env")&&state.vp_env==="claude_ai"&&pii&&!has("vp_data_privacy","aggregate"))W.push({id:"vp_data_privacy",flag:"vp_env",k:"Öneri",t,m:"Çalışma ortamı claude.ai: kişi düzeyindeki CRM ya da müşteri listesi dosyaları sohbete yüklenmemeli; yalnız toplu veri kuralını seçin."});
 if(has("vp_data_privacy","mask")&&!has("vp_data_privacy","minimize"))W.push({id:"vp_data_privacy",k:"Öneri",t,m:"Kimlikler maskelense de gereksiz sütunlar (not, adres, doğum tarihi) kişiyi tanımlayabilir: “Yalnız gereken sütunlar” kuralını da seçin."});
 if(on("vp_offline_budget")){let have=new Set(offRows().map(r=>r.id)),M={events:"events",fairs:"events",sponsorship:"sponsorship",ooh:"ooh",local:"local"},miss=[...new Set(arr("vp_aw_offline").map(v=>M[v]).filter(Boolean))].filter(id=>!have.has(id));
  if(miss.length)W.push({id:"vp_offline_budget",flag:"vp_aw_offline",k:"Eksik bilgi",t:to,m:`Çevrim dışı bilinirlikte seçili ama bütçesi girilmemiş: ${miss.map(id=>OFFL[id]).join(", ")}.`});
  let nm=offRows().filter(r=>!r.m).length;if(nm)W.push({id:"vp_offline_budget",k:"Öneri",t:to,m:`${nm} kalemde ay yazılmadı: bütçe yıllık tabloda kampanya dönemlerine göre dağıtılır.`})}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x15Warns);
/* 2026-12-14: kampanya, indirim ve lansman takvimi — vp_promo_list (kayıt tablosu), vp_promo_lead, vp_promo_rules.
   İndirimli marj = (marj − indirim) ÷ (1 − indirim); başa baş ROAS = 1 ÷ indirimli marj (ürün adı Ürün ve Hizmet Öncelikleri'yle eşleşirse).
   Google dönemlik ayarlama 1–7 gün ideal, 14 günü geçen dönemde geçici hedef (support.google.com/google-ads/answer/10369906).
   İndirim reklamında önceki fiyat = son 10 günün en düşük fiyatı (Ticaret Bakanlığı, yönetmelik değişikliği 1.8.2026). */
const PTY={discount:"İndirim",conditional:"Şartlı kampanya",gift:"Ücretsiz kargo / hediye",launch:"Lansman",season:"Sezon / özel gün",price_up:"Fiyat artışı",price_down:"Kalıcı fiyat düşüşü"},PCH={blog:"Blog",social:"Sosyal medya",email:"E-posta",google_ads:"Google Ads",meta_ads:"Meta Ads",other:"Diğer"},PRST={planned:"Planlandı",ready:"Hazır",live:"Yayında",done:"Bitti",cancelled:"İptal"};
const PRE=/^\d{4}-\d{2}-\d{2}$/,pdt=d=>PRE.test(d||"")?d.split("-").reverse().join("."):"—";
function promoRows(){return recs("vp_promo_list").filter(r=>txt(r.name)&&r.status!=="cancelled")}
const promoOn=()=>promoRows().length>0;
function promoLead(r){let n=num2(r.lead);if(n!=null)return n;let d=on("vp_promo_lead")?num2(state.vp_promo_lead):null;return d!=null?d:21}
function dMinus(d,n){let t=new Date(d+"T00:00:00Z");t.setUTCDate(t.getUTCDate()-Math.round(n));return t.toISOString().slice(0,10)}
function promoDays(r){return PRE.test(r.start||"")&&PRE.test(r.end||"")?Math.round((Date.parse(r.end)-Date.parse(r.start))/864e5)+1:null}
const ALLP=new Set(["tümü","tumu","hepsi","tüm ürünler","tüm hizmetler","all"]);
function promoProd(r){let p=txt(r.product).toLocaleLowerCase("tr");if(!p||ALLP.has(p))return null;return prodRows().find(x=>txt(x.name).toLocaleLowerCase("tr")===p)||null}
function promoCalc(r){let d=num2(r.discount),P=promoProd(r),m=P?num2(P.margin):null;if(!d||m==null||!(m>0)||!["discount","conditional","season"].includes(r.type||"discount"))return null;
 let dm=(m-d)/(1-Math.min(d,99.9)/100);return {m,d,dm,be:Math.round(100/m*100)/100,pbe:dm>0?Math.round(100/dm*100)/100:null}}
function promoLine(r){let d=num2(r.discount),c=promoCalc(r),ch=(Array.isArray(r.channels)?r.channels:[]).map(v=>PCH[v]||v);
 return [txt(r.name),PTY[r.type]||"",txt(r.product),pdt(r.start)+(r.end&&r.end!==r.start?"–"+pdt(r.end):""),d?"%"+f0(d)+" indirim":"",ch.length?ch.join(", "):"",c?(c.pbe!=null?`indirimli marj %${f0(Math.round(c.dm*10)/10)}, başa baş ROAS ${f0(c.be)} → ${f0(c.pbe)}`:`zararına satış (indirim %${f0(c.d)} ≥ marj %${f0(c.m)})`):""].filter(Boolean).join(" · ")}
function promoTxt(){return promoRows().slice().sort((a,b)=>String(a.start||"9").localeCompare(String(b.start||"9"))).slice(0,40).map(promoLine).join("; ")}
function promoCtx(){return promoOn()?"Kampanya takvimi ("+promoRows().length+"): "+promoTxt():""}
function promoMarginTxt(){let L=promoRows().map(r=>[r,promoCalc(r)]).filter(x=>x[1]);if(!L.length)return "";return "İndirimli dönem hesabı: "+L.map(([r,c])=>txt(r.name)+(c.pbe!=null?` — marj %${f0(c.m)} → %${f0(Math.round(c.dm*10)/10)}, başa baş ROAS ${f0(c.be)} → ${f0(c.pbe)}`:` — zararına satış (indirim %${f0(c.d)} ≥ marj %${f0(c.m)})`)).join("; ")+"."}
function promoPrep(){return promoRows().filter(r=>PRE.test(r.start||"")).sort((a,b)=>a.start.localeCompare(b.start)).map(r=>`${txt(r.name)}: hazırlık ${pdt(dMinus(r.start,promoLead(r)))} (${f0(promoLead(r))} gün önce), yayın ${pdt(r.start)}${r.end?"–"+pdt(r.end):""}`).join("; ")}
function promoContentTxt(){if(!promoOn())return "";let p=promoPrep();return "Kampanya takvimi: "+promoTxt()+"."+(p?" Hazırlık başlangıçları: "+p+".":"")+" icerik-plani.md'de her kampanya için duyuru, hatırlatma ve son gün içerikleri ile hazırlık işleri (brief, kreatif, açılış sayfası, e-posta) ayrı satır olarak, kampanyanın kanallarında planlanır; kampanya içerikleri aynı haftadaki diğer içeriklerle çakışırsa kampanya önceliklidir ama Pazarlama'daki sıklık kararı aşılmaz."}
function promoAdsTxt(){if(!promoOn())return "";let L=promoRows().filter(r=>(Array.isArray(r.channels)?r.channels:[]).some(v=>v==="google_ads"||v==="meta_ads")||!Array.isArray(r.channels)||!r.channels.length);if(!L.length)return "";
 return "Kampanya takvimi (reklam): "+L.map(promoLine).join("; ")+". reklam-plani.md'de kampanya tablosu yazılır: Kampanya | Tarih | Gün | Ürün | İndirim | İndirimli marj | Başa baş ROAS | Dönem hedefi | Ayar (1–7 gün: Google dönemlik ayarlama; 8–14 gün: dönemlik ayarlama ya da geçici hedef, gerekçesiyle; 14 günden uzun: geçici hedef ROAS / EBM) | Ek bütçe | Reklam kurulum tarihi. Kampanya ek bütçesi aylık bütçe tablosunda ilgili aya yazılır; haftalık reklam takviminde kurulum, başlangıç, bütçe artışı ve bitişte eski hedefe dönüş ayrı iş olarak yer alır."+(has("vp_promo_rules","price_law")?" Reklam metinlerinde indirim oranı ve önceki fiyat, son 10 günün en düşük fiyatına göre yazılır; tarih ve stok sınırı metinde ya da açılış sayfasında açıkça görünür.":"")}
function promoRevTxt(){if(!promoOn())return "";return "Kampanya takvimi: bu ay biten kampanyaları değerlendir"+(has("vp_promo_rules","post_review")?" (satış, ortalama sepet, gerçekleşen marj, ROAS, sonraki 2 haftadaki düşüş)":"")+"; önümüzdeki "+f0(Math.max(...promoRows().map(promoLead)))+" gün içinde hazırlığı başlayacak kampanyaları listele. Kampanya durum ve sonuçlarını plan-performans.json'a \"kampanyalar\":[{\"ad\":\"…\",\"baslangic\":\"YYYY-AA-GG\",\"durum\":\"planned|ready|live|done|cancelled\",\"not\":\"sonuç özeti\"}] olarak ekle (ad ve başlangıç Cortex'teki kampanyayla aynı)."}
function promoCal(){let o=[];promoRows().forEach(r=>{if(!PRE.test(r.start||""))return;let d=num2(r.discount),ch=[PTY[r.type]||"",d?"%"+f0(d):""].filter(Boolean).join(" · ")||"Kampanya",end=PRE.test(r.end||"")&&r.end>r.start?r.end:"",id=(r.start+"-"+txt(r.name)).toLocaleLowerCase("tr").replace(/[^a-z0-9ğüşıöç]+/g,"-").slice(0,60);
 o.push({k:"promo",d:r.start,t:"",de:end,id,title:txt(r.name)+(end?" ("+pdt(r.start)+"–"+pdt(end)+")":""),chip:ch});
 if(end)o.push({k:"promo",d:end,t:"",id:id+"-son",title:"Son gün: "+txt(r.name),chip:ch,noics:1});
 let ps=dMinus(r.start,promoLead(r));if(ps<r.start)o.push({k:"prep",d:ps,t:"",id:id+"-hazirlik",title:"Hazırlık başlar: "+txt(r.name),chip:f0(promoLead(r))+" gün önce"})});return o}
function promoNext(){let td=today();return promoRows().filter(r=>PRE.test(r.start||"")&&(r.end||r.start)>=td).sort((a,b)=>a.start.localeCompare(b.start))[0]||null}
const PTYV=Object.keys(PTY);
function promoImp(A){return recImp("vp_promo_list",A,r=>txt(r.name)?(txt(r.name)+"|"+txt(r.start)).toLocaleLowerCase("tr"):"",[["ad","name",120],["tur","type","e",PTYV],["urun","product",120],["baslangic","start",10],["bitis","end",10],["indirim","discount","n"],["hazirlik","lead","n"],["durum","status","e",Object.keys(PRST)],["not","note",300]],60,"Kampanyalar")}
{const _rb6=ruleBase;ruleBase=function(f){let r=_rb6.apply(this,arguments);if(!f||!r)return r;
 if(f.id==="vp_promo_rules"&&has("vp_promo_rules","margin")){let t=promoMarginTxt();if(t)r+=" "+t}
 if(f.id==="vp_promo_lead"&&promoOn()){let t=promoPrep();if(t)r+=" Hazırlık başlangıçları: "+t+"."}
 return r}}
function x16Warns(){if(!active())return[];let W=[],t="Yıllık plan · kampanya takvimi",R0=promoRows(),td=today(),P=window.BL&&typeof BL.period==="function"?BL.period():null;
 if(on("vp_promo_rules")&&arr("vp_promo_rules").length&&!R0.length)W.push({id:"vp_promo_list",flag:"vp_promo_rules",k:"Eksik bilgi",t,m:"Kampanyaların plana yansıması seçildi ama Kampanya Takvimi boş."});
 R0.forEach(r=>{let n=txt(r.name),ok=PRE.test(r.start||"")&&PRE.test(r.end||"");
  if(!ok)W.push({id:"vp_promo_list",k:"Eksik bilgi",t,m:`“${n}” kampanyasının başlangıç ya da bitiş tarihi yok.`});
  else if(r.end<r.start)W.push({id:"vp_promo_list",k:"Uyumsuzluk",t,m:`“${n}”: bitiş tarihi başlangıçtan önce.`});
  if((r.type==="discount"||r.type==="conditional")&&!num2(r.discount))W.push({id:"vp_promo_list",k:"Eksik bilgi",t,m:`“${n}” indirim kampanyası ama indirim oranı girilmedi; marj ve ROAS hesabı yapılamaz.`});
  let c=promoCalc(r);if(c&&c.pbe==null)W.push({id:"vp_promo_list",k:"Uyumsuzluk",t,m:`“${n}”: indirim %${f0(c.d)}, ürünün brüt kâr marjı %${f0(c.m)} — zararına satış. Bilinçli bir kararsa (stok eritme, müşteri kazanımı) gerekçesini nota yazıp riski kabul edin.`});
  if(txt(r.product)&&!ALLP.has(txt(r.product).toLocaleLowerCase("tr"))&&prodOn()&&!promoProd(r))W.push({id:"vp_promo_list",k:"Öneri",t,m:`“${n}” kampanyasının ürünü (“${txt(r.product)}”) Ürün ve Hizmet Öncelikleri'nde yok: adı aynı yazın ki marj hesaplansın.`});
  if(ok&&(r.status||"planned")==="planned"&&r.start>=td){let ps=dMinus(r.start,promoLead(r));if(ps<td)W.push({id:"vp_promo_list",k:"Öneri",t,m:`“${n}” ${pdt(r.start)}'de başlıyor; ${f0(promoLead(r))} günlük hazırlık ${pdt(ps)}'de başlamalıydı ve durum hâlâ “Planlandı”.`})}
  let miss=(Array.isArray(r.channels)?r.channels:[]).filter(v=>v!=="other"&&!has("vp_channels",v));if(miss.length)W.push({id:"vp_promo_list",flag:"vp_channels",k:"Öneri",t,m:`“${n}” kampanyasının kanalları planda yok: ${miss.map(v=>PCH[v]).join(", ")} (Plana Girecek Kanallar).`});
  if(ok&&P&&PRE.test(P[0]||"")&&PRE.test(P[1]||"")&&(r.end<P[0]||r.start>P[1]))W.push({id:"vp_promo_list",k:"Öneri",t,m:`“${n}” plan döneminin (${pdt(P[0])}–${pdt(P[1])}) dışında.`})});
 if(has("vp_promo_rules","no_overlap")){let L=R0.filter(r=>txt(r.product)&&PRE.test(r.start||"")&&PRE.test(r.end||""));for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){let a=L[i],b=L[j];if(txt(a.product).toLocaleLowerCase("tr")===txt(b.product).toLocaleLowerCase("tr")&&a.start<=b.end&&b.start<=a.end)W.push({id:"vp_promo_list",flag:"vp_promo_rules",k:"Uyumsuzluk",t,m:`“${txt(a.name)}” ve “${txt(b.name)}” aynı üründe (${txt(a.product)}) çakışıyor.`})}}
 if(R0.some(r=>r.type==="discount"||r.type==="conditional")&&on("vp_promo_rules")&&!has("vp_promo_rules","price_law"))W.push({id:"vp_promo_rules",k:"Öneri",t,m:"İndirim kampanyası var ama “İndirim reklamı mevzuata uygun” kuralı seçilmedi: 1 Ağustos 2026'dan beri indirimden önceki fiyat son 10 günün en düşük fiyatıdır."});
 if(has("vp_promo_rules","target_adjust")&&!(has("vp_channels","google_ads")||has("vp_channels","meta_ads")))W.push({id:"vp_promo_rules",flag:"vp_channels",k:"Öneri",t,m:"Reklam hedefi ayarı seçildi ama Google ya da Meta Ads plana alınmadı."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x16Warns);
/* 2026-12-14: riskler ve B planı — vp_risks (seçenekte trig / first / planb), vp_risk_limits (eşik matrisi, boş hücre = önerilen),
   vp_risk_plan (sorumlu, kontrol sıklığı, son kontrol; “Önerilen risk planını doldur”), vp_risk_rules, vp_risk_log (olay kaydı;
   aylık kontrol JSON'undaki riskOlaylari içe aktarılır). */
const RLIM={org_drop:[25,"organik tıklama düşüşü %","%"],conv_drop:[30,"dönüşüm düşüşü %","%"],cpc_up:[30,"TBM artışı %","%"],zero_h:[24,"dönüşümsüz süre","saat"],down_min:[15,"kesinti süresi","dk"]};
const RCHK={organic_drop:"weekly",ad_suspension:"daily",tracking_break:"daily",stock_out:"weekly",competitor_price:"weekly",cpc_spike:"weekly",site_down:"daily",social_reach:"monthly",reputation:"daily",payment:"weekly"},RCHL={daily:"Günlük",weekly:"Haftalık",monthly:"Aylık"},RCHD={daily:2,weekly:10,monthly:40};
const riskOpts=()=>(FI.vp_risks&&FI.vp_risks.options)||[],riskOpt=v=>riskOpts().find(o=>o.value===v),riskLab=v=>v==="other"?"Diğer":(riskOpt(v)?String(riskOpt(v).label):v);
const riskOn=()=>on("vp_risks")&&arr("vp_risks").length>0;
function riskLim(k){let v=on("vp_risk_limits")?cell("vp_risk_limits","limit",k):null;return v!=null&&v!==""?num2(v):RLIM[k][0]}
function riskLimTxt(){return Object.keys(RLIM).map(k=>RLIM[k][1].replace(" %","")+" "+(RLIM[k][2]==="%"?"%"+f0(riskLim(k)):f0(riskLim(k))+" "+RLIM[k][2])).join(", ")}
function riskRows(){return recs("vp_risk_plan").filter(r=>r.risk)}
function riskLogRows(){return recs("vp_risk_log").filter(r=>r.risk||txt(r.what))}
function riskCtx(){if(!riskOn())return "";return "İzlenen riskler: "+arr("vp_risks").map(riskLab).join(", ")+" (eşikler: "+riskLimTxt()+")"+(riskLogRows().some(r=>r.status!=="closed")?"; açık olay: "+riskLogRows().filter(r=>r.status!=="closed").map(r=>riskLab(r.risk)+(r.date?" ("+pdt(r.date)+")":"")).join(", "):"")}
function riskPlanTxt(keys){let L=arr("vp_risks").filter(v=>!keys||keys.includes(v));if(!L.length)return "";return L.map(v=>{let o=riskOpt(v)||{},r=riskRows().find(x=>x.risk===v)||{};return `${riskLab(v)} — tetik: ${txt(r.trigger)||o.trig||"—"}; B planı: ${txt(r.planb)||o.planb||"—"}${txt(r.owner)?"; sorumlu: "+txt(r.owner):""}`}).join(" · ")}
function riskContentTxt(){if(!riskOn())return "";let t=riskPlanTxt(["organic_drop","social_reach","reputation"]);return t?"Risk B planları (içerik): "+t+". İçerik takviminde kriz ya da kesinti anında ertelenecek içerikler ayrı işaretlenir.":""}
function riskAdsTxt(){if(!riskOn())return "";let t=riskPlanTxt(["ad_suspension","tracking_break","cpc_spike","competitor_price","stock_out","payment","site_down"]);return t?"Risk B planları (reklam): "+t+". reklam-plani.md'de “Riskler ve B planı” bölümü: Risk | Tetik | İlk 48 saat | B planı | Bütçe nereye kayar | Sorumlu."+(has("vp_risk_rules","freeze")?" Olay sürerken bütçe ve hedef dondurulur.":""):""}
function riskRevTxt(){if(!riskOn())return "";return "Riskler: her izlenen riskin tetiğini bu ayın verisiyle kontrol et (eşikler: "+riskLimTxt()+"; organik düşüş önceki yılın aynı haftasına, dönüşüm düşüşü ve TBM artışı önceki dört haftanın ortalamasına göre). Tetiklenen risk için Risk Planı'ndaki ilk 48 saat ve B planı adımlarını öner, açık olayların durumunu güncelle ve plan-performans.json'a \"riskOlaylari\":[{\"tarih\":\"YYYY-AA-GG\",\"risk\":\""+arr("vp_risks").join("|")+"|other\",\"olay\":\"…\",\"etki\":\"…\",\"yapilan\":\"…\",\"durum\":\"open|closed\",\"ders\":\"…\"}] olarak ekle (aynı tarih, risk ve olay metniyle güncellenir)."}
const RKV=()=>riskOpts().map(o=>o.value).concat(["other"]);
function riskImp(A){return recImp("vp_risk_log",A,r=>r.risk||txt(r.what)?(txt(r.date)+"|"+txt(r.risk)+"|"+txt(r.what)).toLocaleLowerCase("tr"):"",[["tarih","date",10],["risk","risk","e",RKV()],["olay","what",200],["etki","impact",200],["yapilan","actions",300],["durum","status","e",["open","closed"]],["ders","lesson",300]],40,"Risk olayları")}
window.vpRiskFill=function(){if(typeof requireProject==="function"&&!requireProject())return;const msg=t=>{let e=document.getElementById("vpRiskMsg");if(e)e.textContent=t};
 let sel=arr("vp_risks");if(!sel.length){msg("Önce İzlenecek Riskler'den risk seçin.");return}
 let cur=Array.isArray(state.vp_risk_plan)?state.vp_risk_plan.filter(r=>r&&typeof r==="object"):[],have=new Set(cur.map(r=>r.risk)),add=sel.filter(v=>!have.has(v)).map(v=>{let o=riskOpt(v)||{};return {risk:v,trigger:o.trig||"",first48:o.first||"",planb:o.planb||"",check:RCHK[v]||"monthly"}});
 if(!add.length){msg("Seçili risklerin hepsi tabloda.");return}state.vp_risk_plan=cur.concat(add);save();if(typeof refreshField==="function")refreshField("vp_risk_plan");renderRules();renderProgress();msg(add.length+" risk eklendi; sorumluları yazın.")};
FT_TOOLS.vp_risk_plan=()=>`<div class="mkBtns"><button type="button" class="btn" data-v26="view" onclick="vpRiskFill()">Önerilen risk planını doldur</button><span class="prHint" id="vpRiskMsg" role="status">Seçili risklerin eksik satırlarını hazır tetik, ilk 48 saat ve B planı metinleriyle ekler; sorumluyu siz yazarsınız.</span></div>`;
{const _rb7=ruleBase;ruleBase=function(f){let r=_rb7.apply(this,arguments);if(!f||!r)return r;
 if(f.id==="vp_risk_limits"&&riskOn())r+=" Uygulanan eşikler (boş hücrede önerilen değer): "+riskLimTxt()+".";
 return r}}
function x17Warns(){if(!active()||!riskOn())return[];let W=[],t="Yıllık plan · riskler ve B planı",td=today(),RR=riskRows();
 let miss=arr("vp_risks").filter(v=>!RR.some(r=>r.risk===v));if(on("vp_risk_plan")&&miss.length)W.push({id:"vp_risk_plan",flag:"vp_risks",k:"Eksik bilgi",t,m:`Seçili riskin Risk Planı satırı yok: ${miss.map(riskLab).join(", ")} — “Önerilen risk planını doldur” ile ekleyin.`});
 let no=RR.filter(r=>!txt(r.owner));if(no.length)W.push({id:"vp_risk_plan",k:"Eksik bilgi",t,m:`${no.length} riskin sorumlusu yazılmadı: ${no.map(r=>riskLab(r.risk)).join(", ")}.`});
 RR.forEach(r=>{let d=RCHD[r.check];if(!d)return;if(!PRE.test(r.last||""))return;let g=Math.round((Date.parse(td)-Date.parse(r.last))/864e5);if(g>d)W.push({id:"vp_risk_plan",k:"Öneri",t,m:`“${riskLab(r.risk)}” ${RCHL[r.check].toLocaleLowerCase("tr")} kontrol edilmeli; son kontrol ${g} gün önce (${pdt(r.last)}).`})});
 riskLogRows().filter(r=>r.status!=="closed"&&PRE.test(r.date||"")&&(Date.parse(td)-Date.parse(r.date))/864e5>14).forEach(r=>W.push({id:"vp_risk_log",k:"Öneri",t,m:`${pdt(r.date)} tarihli “${riskLab(r.risk)}” olayı 14 günden uzun süredir açık.`}));
 let vb=(on("mk_gads_bidding")&&["troas","max_value","tcpa","max_conv"].includes(state.mk_gads_bidding))||(on("mk_meta_bidding")&&state.mk_meta_bidding&&state.mk_meta_bidding!=="highest_volume");
 if(vb&&!has("vp_risks","tracking_break"))W.push({id:"vp_risks",k:"Öneri",t,m:"Reklamlar dönüşüme ya da değere göre teklif veriyor ama “Ölçüm kopması” riski izlenmiyor: ölçüm koparsa akıllı teklif yanlış veriyle öğrenir."});
 if(has("vp_risks","ad_suspension")&&on("vp_risk_rules")&&!has("vp_risk_rules","one_appeal"))W.push({id:"vp_risk_rules",flag:"vp_risks",k:"Öneri",t,m:"Reklam hesabının askıya alınması izleniyor ama “Askıya almada tek itiraz, yeni hesap yok” kuralı seçilmedi: Google askıya alma kaldırılmadan açılan yeni hesapları da askıya alabilir."});
 if((has("vp_risks","ad_suspension")||has("vp_risks","payment"))&&on("vp_risk_rules")&&!has("vp_risk_rules","access"))W.push({id:"vp_risk_rules",flag:"vp_risks",k:"Öneri",t,m:"Reklam hesaplarında en az iki yönetici ve yedek ödeme yöntemi kuralı seçilmedi."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x17Warns);
/* 2026-12-14: kanal sorumluları ve dış kaynak — vp_channel_owners (matris, satırlar Plana Girecek Kanallar), vp_core_owners (ortak işler),
   vp_owner_rules, vp_outsource, vp_agency_rules. Promptlarda içerik / reklam takviminde Sorumlu sütunu, aylık kontrolde sorumlu başına liste. */
const EXL={internal:"İç ekip",agency:"Ajans",freelancer:"Serbest çalışan",claude:"Claude ile üretim + iç onay"},PAIDCH=["google_ads","meta_ads","linkedin_ads","tiktok_ads","microsoft_ads","marketplace_ads","other_ads","awareness"];
function ownRows(id){let f=FI[id];if(!f||!on(id))return[];let V=obj(state[id]),R0=f.rowsFrom?(f.rows||[]).filter(r=>arr(f.rowsFrom).includes(r.id)):(f.rows||[]);return R0.map(r=>{let x=obj(V[r.id]);return {id:r.id,l:String(r.label),exec:x.exec||"",who:txt(x.who),ap:txt(x.approver),inf:txt(x.informed),dep:txt(x.deputy)}})}
const ownFill=r=>r.exec||r.who||r.ap;
function ownLine(r){return r.l+" — "+[EXL[r.exec]||"",r.who,r.ap?"onay: "+r.ap:"",r.inf?"haber: "+r.inf:"",r.dep?"yedek: "+r.dep:""].filter(Boolean).join(", ")}
function ownCtx(){let a=ownRows("vp_channel_owners").filter(ownFill),b=ownRows("vp_core_owners").filter(ownFill),L=[];if(a.length)L.push("Kanal sorumluları: "+a.map(ownLine).join("; "));if(b.length)L.push("Ortak işlerin sorumluları: "+b.map(ownLine).join("; "));
 if(on("vp_outsource")&&state.vp_outsource&&state.vp_outsource!=="none")L.push("Dış kaynak: "+lab("vp_outsource",state.vp_outsource));return L}
const ownOn=()=>ownRows("vp_channel_owners").some(ownFill);
function ownStageTxt(k){if(!ownOn())return "";return k==="content"?"icerik-plani.md'nin haftalık planında her satıra “Sorumlu” sütunu eklenir (Kanal Sorumluları'ndaki yürüten); onay gereken işler onaylayanın adıyla işaretlenir; Claude ile üretilecek işler “taslak: Claude, onay: …” olarak yazılır.":"Haftalık reklam takviminde her işe “Sorumlu” ve “Onaylayan” sütunları eklenir (Kanal Sorumluları'ndan); ajansın yürüttüğü kanallarda bütçe ve hedef değişikliği onaylayanın yazılı onayıyla yapılır."}
function ownRevTxt(){if(!ownOn())return "";return "Raporun sonunda her kanal sorumlusu için ayrı “Bu ay yapılacaklar” listesi yaz (Kanal Sorumluları'ndaki yürüten adıyla; ortak işler için Ortak İşlerin Sorumluları)"+(on("vp_outsource")&&["agency","freelancer","mixed"].includes(state.vp_outsource)?"; dış kaynağın raporunu kendi verinle karşılaştır, fark varsa yaz":"")+"."}
function x18Warns(){if(!active())return[];let W=[],t="Yıllık plan · kanal sorumluları",A=ownRows("vp_channel_owners"),B=ownRows("vp_core_owners"),all=A.concat(B);
 if(on("vp_channel_owners")){let miss=A.filter(r=>!r.exec||!r.who);if(miss.length)W.push({id:"vp_channel_owners",k:"Eksik bilgi",t,m:`Yürüten yazılmamış kanal: ${miss.map(r=>r.l).join(", ")}.`});
  let na=A.filter(r=>PAIDCH.includes(r.id)&&r.who&&!r.ap);if(na.length)W.push({id:"vp_channel_owners",k:"Eksik bilgi",t,m:`Ücretli kanalda onaylayan yazılmadı: ${na.map(r=>r.l).join(", ")}.`});
  A.filter(r=>PAIDCH.includes(r.id)&&r.who&&r.ap&&r.who.toLocaleLowerCase("tr")===r.ap.toLocaleLowerCase("tr")).forEach(r=>W.push({id:"vp_channel_owners",k:has("vp_owner_rules","four_eyes")?"Uyumsuzluk":"Öneri",t,m:`${r.l}: yürüten ve onaylayan aynı kişi (${r.who}); bütçe ve kampanya değişikliği ikinci göz ister.`}))}
 let ext=all.filter(r=>r.exec==="agency"||r.exec==="freelancer"),os=on("vp_outsource")?state.vp_outsource:"";
 if(ext.length&&(!os||os==="none"))W.push({id:"vp_outsource",flag:"vp_channel_owners",k:"Uyumsuzluk",t,m:`${ext.map(r=>r.l).join(", ")} dış kaynakla yürütülüyor ama Dış Kaynak Kullanımı'nda ajans ya da serbest çalışan seçilmedi; sözleşme ve erişim kuralları açılmaz.`});
 if((os==="agency"||os==="mixed")&&all.length&&!all.some(r=>r.exec==="agency"))W.push({id:"vp_channel_owners",flag:"vp_outsource",k:"Öneri",t,m:"Dış kaynakta ajans seçildi ama hiçbir kanal ya da ortak işte yürüten “Ajans” değil."});
 if(["agency","freelancer","mixed"].includes(os)&&on("vp_agency_rules")){
  if(!has("vp_agency_rules","ownership"))W.push({id:"vp_agency_rules",k:"Öneri",t,m:"Dış kaynak kullanılıyor ama “Hesaplar işletmenin” kuralı seçilmedi: ayrılıkta reklam geçmişi ve erişim kaybedilebilir."});
  let pii=(on("vp_conv_source")&&state.vp_conv_source==="crm")||has("vp_rt_audiences","customers")||has("vp_rt_audiences","lapsed")||B.some(r=>r.id==="data"&&(r.exec==="agency"||r.exec==="freelancer"));
  if(pii&&!has("vp_agency_rules","kvkk"))W.push({id:"vp_agency_rules",k:"Öneri",t,m:"Dış kaynak CRM ya da müşteri listesi verisine erişebilir ama “Kişisel veri işleme sözleşmesi” kuralı seçilmedi (KVKK m. 12/2)."})}
 {let c={};all.filter(r=>r.who&&r.exec!=="agency"&&r.exec!=="freelancer").forEach(r=>{let k=r.who.toLocaleLowerCase("tr");(c[k]=c[k]||[]).push(r.l)});Object.keys(c).forEach(k=>{if(c[k].length>=5)W.push({id:"vp_channel_owners",k:"Öneri",t,m:`“${all.find(r=>r.who.toLocaleLowerCase("tr")===k).who}” ${c[k].length} kanal ve işin yürüteni (${c[k].join(", ")}); iş yükünü İçerik Planlama › Hukuk & İş Gücü'ndeki kapasiteyle karşılaştırın.`})})}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x18Warns);
{const _rb8=ruleBase;ruleBase=function(f){let r=_rb8.apply(this,arguments);if(!f||!r)return r;
 if(f.id==="vp_channel_owners"||f.id==="vp_core_owners"){let L=ownRows(f.id).filter(ownFill);if(L.length)r=(f.id==="vp_channel_owners"?"Kanal sorumluları (yürüten, onaylayan, haber verilen, yedek): ":"Ortak işlerin sorumluları (yürüten, onaylayan, haber verilen, yedek): ")+L.map(ownLine).join("; ")+"."}
 return r}}
/* 2026-12-14: Google reklam metinlerinin yenilenmesi — vp_g_refresh (sıklık), vp_g_refresh_rules. Google öğe raporunda “Performans etiketi”
   sütunu kalktı (support.google.com/google-ads/answer/9564897): değerlendirme reklam / öğe grubu / kampanya düzeyinde. */
function gRefRevTxt(){if(!has("vp_channels","google_ads")||!on("vp_g_refresh")||!state.vp_g_refresh)return "";let m=state.vp_g_refresh;
 return "Google reklam metinleri ("+lab("vp_g_refresh",m)+"): "+(m==="on_change"?"bu ay fiyat, teklif, ürün ya da açılış sayfası değiştiyse etkilenen başlık ve açıklamaları listele.":(m==="quarterly"?"bu ay çeyreğin son ayıysa ":"")+"reklam ve kampanya düzeyindeki dönüşüm ve değere göre en zayıf reklamları belirle; her biri için en çok 2–3 yeni başlık / açıklama öner (15 başlık, 4 açıklama sınırı; başlık ≤ 30, açıklama ≤ 90 karakter), önce eksik öğeleri tamamla.")+(has("vp_g_refresh_rules","seasonal")&&promoOn()?" Önümüzdeki ay başlayan ya da biten kampanyalar için dönemsel başlıkları ekleme / kaldırma tarihleriyle yaz.":"")}
function x19Warns(){if(!active()||!has("vp_channels","google_ads"))return[];let W=[],t="Yıllık plan · Google reklam metinleri";
 if(on("vp_g_refresh_rules")&&arr("vp_g_refresh_rules").length&&promoOn()&&!has("vp_g_refresh_rules","seasonal"))W.push({id:"vp_g_refresh_rules",flag:"vp_promo_list",k:"Öneri",t,m:"Kampanya Takvimi'nde kampanya var ama “Dönemsel başlıklar kampanya takvimine göre” kuralı seçilmedi: kampanya başlıkları eklenip bitince kaldırılmazsa eski indirim reklamda kalabilir."});
 if(on("vp_g_refresh")&&state.vp_g_refresh==="monthly"&&on("vp_g_refresh_rules")&&!has("vp_g_refresh_rules","few_at_once"))W.push({id:"vp_g_refresh_rules",flag:"vp_g_refresh",k:"Öneri",t,m:"Aylık yenilemede bir seferde çok öğe değiştirilirse etkisi ölçülemez: “Bir seferde en çok 2–3 öğe” kuralını seçin."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x19Warns);
/* 2026-12-14: organikte üst sıradaki kelimelerde reklam — vp_paid_organic, vp_paid_org_rank (varsayılan 3), vp_paid_organic_rules.
   Ücretli ve organik arama raporu Search Console'un Google Ads'e bağlanmasını ister (support.google.com/google-ads/answer/3097241). */
const poOn=()=>has("vp_channels","google_ads")&&on("vp_paid_organic")&&!!state.vp_paid_organic;
function poRank(){let n=on("vp_paid_org_rank")?num2(state.vp_paid_org_rank):null;return n!=null&&n>0?n:3}
function paidOrgAdsTxt(){if(!poOn())return "";return [R("vp_paid_organic"),state.vp_paid_organic!=="keep_all"?R("vp_paid_org_rank")||"Organik ortalama sırası 3 ve daha iyi olan kelimeler üst sırada sayılır (önerilen değer; karar verilmedi).":"",R("vp_paid_organic_rules"),"reklam-plani.md'de “Ücretli ve organik çakışma” tablosu: Kelime | Organik ortalama sıra (mobil / masaüstü) | Son 3 ay reklam harcaması ve dönüşümü | Rakip reklamı var mı | Öneri (sür / kademeli azalt / test) | Gerekçe."].filter(Boolean).join(" ")}
function paidOrgReportTxt(){if(!poOn())return "";return "Ücretli ve organik çakışma: organik ortalama sırası "+f0(poRank())+" ve daha iyi olan, son 16 ayda reklam harcaması da olan kelimeleri firsat-raporu.md'de ayrı bölüm olarak listele (kelime, organik sıra, reklam tıklaması / maliyeti / dönüşümü, organik tıklama); bunlar yeni fırsat değil, bütçe kararı içindir."}
function paidOrgRevTxt(){if(!poOn())return "";return "Ücretli ve organik: üst sıra eşiğini ("+f0(poRank())+") bu ay geçen ya da eşiğin dışına düşen kelimeleri listele; azaltma uygulanan kelimelerde reklam + organik toplam tıklama ve dönüşümü önceki dönemle karşılaştır ve “sür / bir adım daha azalt / geri dön” öner"+(state.vp_paid_organic==="test"?"; süren katkı testinin durumunu yaz":"")+"."}
function x20Warns(){if(!active()||!poOn())return[];let W=[],t="Yıllık plan · ücretli ve organik",v=state.vp_paid_organic;
 if(v==="test"&&on("vp_lift_tests")&&!has("vp_lift_tests","brand_pause")&&!has("vp_lift_tests","geo"))W.push({id:"vp_paid_organic",flag:"vp_lift_tests",k:"Öneri",t,m:"Teste göre karar seçildi ama Reklam Katkısı Testleri'nde “marka kampanyasını durdurma” ya da “bölge deneyi” seçilmedi."});
 if(v==="keep_all"&&has("vp_search","organic_gap"))W.push({id:"vp_paid_organic",flag:"vp_search",k:"Uyumsuzluk",t,m:"Arama Reklamları'nda “organik sıra 3'ün içine girince bütçe azaltılır” kuralı var, burada ise reklamın her durumda süreceği seçildi."});
 if(v==="brand_keep"&&on("mk_gads_brand")&&arr("mk_gads_brand").length&&!has("mk_gads_brand","brand"))W.push({id:"vp_paid_organic",flag:"mk_gads_brand",k:"Uyumsuzluk",t,m:"Marka kelimelerinde reklamın süreceği seçildi ama Google › Google Ads'te ayrı marka kampanyası yok."});
 if(has("vp_paid_organic_rules","report")){if(on("vp_sources")&&!has("vp_sources","gsc"))W.push({id:"vp_paid_organic_rules",flag:"vp_sources",k:"Öneri",t,m:"Ücretli ve organik arama raporu seçildi ama Veri Kaynakları'nda Search Console yok."});
  if(FI.gg_ads_links&&shown(FI.gg_ads_links)&&!has("gg_ads_links","gsc"))W.push({id:"vp_paid_organic_rules",flag:"gg_ads_links",k:"Öneri",t,m:"Ücretli ve organik arama raporu için Search Console Google Ads'e bağlanmalı: Google Servisleri › Google Ads bağlantılarında Search Console seçilmedi."})}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x20Warns);
/* 2026-12-15: yönetici özeti — vp_summary_parts (başlıklar; boşsa önerilenler), vp_summary_format (tek sayfa / sunum / e-posta).
   execMd(): kararlardan hemen üretilen Cortex özeti (Uygulama Promptları kartında indir / kopyala / önizle); sumStage(): “Yönetici özeti”
   aşaması (Birleştirme'den sonra) — Claude plan dosyalarından sayılarla tamamlar. */
const SUMDEF=["goals","budget","campaigns","risks","decisions"],sumParts=()=>{let a=arr("vp_summary_parts");return a.length?a:SUMDEF};
const SUMF={one_page:"yonetici-ozeti.md",slides:"yonetici-sunumu.md",email:"yonetici-epostasi.md"},sumFmt=()=>on("vp_summary_format")&&SUMF[state.vp_summary_format]?state.vp_summary_format:"one_page";
const plainH=h=>String(h).replace(/<button[\s\S]*?<\/button>/g,"").replace(/<[^>]+>/g,"").replace(/&amp;/g,"&").replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&quot;/g,'"').replace(/&#39;/g,"'").replace(/\s+/g," ").trim();
function execMd(){let P=sumParts(),L=[`# Yönetici özeti — ${brand()||"Proje"} yıllık içerik ve reklam planı`,`> Cortex Configurator ile üretildi · ${today()} · Kararlardan hazırlanan özet; fırsat, tahmin ve sonuç sayıları Claude'un plan dosyalarından sonra eklenir.`];
 let per=[txt(state.mk_period_start),txt(state.mk_period_label)].filter(Boolean).join(" · ");
 L.push("## Plan\n"+ul(["Plan dönemi: "+(per||"girilmedi"),labs("vp_channels").length?"Kanallar: "+labs("vp_channels").join(", "):"Kanal seçilmedi",labs("vp_goals").length?"İş hedefi: "+labs("vp_goals").join(", "):"",govCur()?"Yürürlükteki sürüm: "+govCur():"",labs("vp_plan_approver").length?"Planı onaylayan: "+labs("vp_plan_approver").join(", "):""]));
 const sec=(k,t,b)=>{if(P.includes(k)&&b)L.push("## "+t+"\n"+b)};
 sec("goals","Hedefler",R("vp_targets")?"- "+R("vp_targets"):"- Yıllık sayısal hedef girilmedi; Claude geçmiş veriden öneri yapacak.");
 {let tb=totBud(),B=[],cs=new Set();[["google_ads","mk_gads_budget"],["meta_ads","mk_meta_budget"],["linkedin_ads","mk_li_budget"],["tiktok_ads","mk_tt_budget"]].forEach(([c,id])=>{let m=has("vp_channels",c)?money(state[id]):"";if(m)cs.add((/(TL|USD|EUR)\s*$/.exec(m)||[,"TL"])[1])});Object.keys(ADXL).forEach(c=>{if(has("vp_channels",c)&&num2(obj(obj(state.vp_extra_budget)[c]).budget)!=null)cs.add(obj(obj(state.vp_extra_budget)[c]).currency||"TL")});
  let cu=cs.size===1?" "+[...cs][0]:"";
  if(tb!=null&&cs.size>1)B.push("Aylık reklam bütçesi: kanalların para birimleri farklı ("+[...cs].join(", ")+"); toplam verilmez, kanal tutarları aşağıda.");else if(tb!=null)B.push("Aylık reklam bütçesi (kanal kararlarının toplamı): "+f0(tb)+cu+(inflOn()&&inflK()?"; yıllık toplam enflasyon ayarıyla ilk ayın "+f0(Math.round(inflK().yr*10)/10)+" katı (~"+f0(Math.round(tb*inflK().yr))+(cs.size===1?cu:"")+")":"; yıllık ~"+f0(tb*12)+(cs.size===1?cu:"")));
  [["google_ads","Google Ads","mk_gads_budget"],["meta_ads","Meta Ads","mk_meta_budget"],["linkedin_ads","LinkedIn Ads","mk_li_budget"],["tiktok_ads","TikTok Ads","mk_tt_budget"]].forEach(([c,l,id])=>{if(has("vp_channels",c))B.push(l+" aylık: "+(money(state[id])||"girilmedi"))});
  if(["microsoft_ads","marketplace_ads","other_ads"].some(c=>has("vp_channels",c)))B.push("Diğer reklam kanalları aylık: "+xBudTxt());
  {let lb=has("vp_channels","links")?lkBud():"";if(lb)B.push("Bağlantı ve dijital PR (yıllık): "+lb)}
  {let ab=affOn()?affBud():null;if(ab&&ab.txt)B.push("Ortaklık ve tavsiye programı: "+ab.txt+" (satış başına ödenir, reklam bütçesine dahil değil)")}
  let ob=offRows();if(ob.length)B.push("Geleneksel medya, etkinlik ve sponsorluk (yıllık): "+ob.map(r=>r.l+" "+r.t).join("; "));
  if(R("vp_budget_split"))B.push(R("vp_budget_split"));sec("budget","Bütçe",B.length?ul(B):"- Bütçe kararı girilmedi.")}
 sec("channels","Kanalların rolü",labs("vp_channels").length?ul(labs("vp_channels").map(c=>c+": rolü ve beklenen katkısı Claude'un özetinde yazılır")):"");
 sec("products","Öne çıkan ürün ve hizmetler",prodOn()?ul(prodRows().filter(r=>r.priority==="A").map(r=>txt(r.name)+(num2(r.margin)!=null?" (marj %"+f0(num2(r.margin))+")":"")))||"- A öncelikli ürün yok.":"");
 sec("campaigns","Önemli kampanya ve lansmanlar",promoOn()?ul(promoRows().slice().sort((a,b)=>String(a.start||"9").localeCompare(String(b.start||"9"))).slice(0,8).map(promoLine)):"- Kampanya takvimi boş.");
 sec("risks","En büyük riskler ve B planı",riskOn()?ul(arr("vp_risks").slice(0,3).map(v=>riskPlanTxt([v]))):"- İzlenecek risk seçilmedi.");
 {let a=ownRows("vp_channel_owners").filter(ownFill),b=ownRows("vp_core_owners").filter(ownFill);sec("owners","Sorumlular",a.length||b.length?ul(a.concat(b).map(ownLine)):"- Sorumlu girilmedi.")}
 sec("scenarios","Bütçe senaryoları",scenOn()?(R("vp_scen_table")?"- "+R("vp_scen_table"):"- Senaryo tablosu Claude'un reklam planıyla dolacak."):"");
 sec("kpis","Aylık takip göstergeleri",R("vp_targets")?"- Yıllık hedeflerdeki göstergeler aylık olarak Plan Takibi tablosunda izlenir.":"- Göstergeler Claude'un özetinde önerilir.");
 sec("decisions","Karar bekleyenler",(()=>{let I=issues().map(plainH).filter(Boolean);return I.length?ul(I.slice(0,10))+(I.length>10?"\n- … ve "+(I.length-10)+" madde daha (Cortex › Uygulama Promptları).":""):"- Cortex'te eksik bilgi ya da çelişki yok."})());
 return L.join("\n\n")+"\n"}
function sumStage(){let F=sumFmt(),P=sumParts(),opts=(FI.vp_summary_parts&&FI.vp_summary_parts.options)||[];
 return ul(["Okunacak dosyalar: "+DIR()+"plan.json, firsat-raporu.md, reklam-plani.md, icerik-plani.md, kontrol-raporu.md ve (varsa) marka-bilinirligi-plani.md.",R("vp_summary_format")||"Biçim: tek sayfalık doküman (400–600 kelime).","Başlıklar (bu sırayla): "+opts.filter(o=>P.includes(o.value)).map(o=>String(o.label).replace(/\s*\(önerilen\)/g,"")).join(", ")+".","Okuyucu planı onaylayacak kişidir: teknik terim kullanma, her sayının yanına kaynağını (dosya adı ya da karar) parantezle yaz; tahminleri aralık ve varsayımla ver, kesin sonuç gibi yazma.","Karar bekleyenler bölümünde her madde için kimin karar vereceğini ve önerilen son tarihi yaz.","Aşağıdaki Cortex özetini başlangıç olarak kullan; eksik sayıları dosyalardan tamamla, dosyalarla çelişen bir şey görürsen belirt."])
  +`\n\nÇıktı: ${DIR()}${SUMF[F]}\n\nCortex özeti (kararlardan):\n\n`+execMd().replace(/^# .*\n\n> .*\n\n/,"")}
/* 2026-12-15: SMS ve WhatsApp duyuruları — vp_channels sms / whatsapp, vp_msg_plan (İçerik Planı Kuralları). Sıklık, saat, uzunluk ve izin
   Pazarlama › SMS (mk_sms_*), şablon ve 24 saat penceresi Meta Servisleri › WhatsApp (mt_wa_*) kararlarından; burada tekrar sorulmaz. */
function msgContentTxt(){let S=has("vp_channels","sms"),Wa=has("vp_channels","whatsapp");if(!S&&!Wa)return "";let L=[];
 if(S)L.push("SMS: "+[labs("mk_sms_freq").length?"frekans sınırı "+labs("mk_sms_freq").join(", "):"frekans sınırı seçilmedi (Pazarlama › SMS)",labs("mk_sms_hours").length?"gönderim zamanı "+labs("mk_sms_hours").join(", "):"",labs("mk_sms_length").length?"uzunluk "+labs("mk_sms_length").join(", "):""].filter(Boolean).join(", "));
 if(Wa)L.push("WhatsApp: "+[labs("mt_wa_platform").length?labs("mt_wa_platform").join(", "):"platform seçilmedi (Meta Servisleri › WhatsApp)",has("mt_wa_site","channel")?"WhatsApp Kanalı var":""].filter(Boolean).join(", "));
 return L.join("; ")+". "+(R("vp_msg_plan")?R("vp_msg_plan")+" ":"")+"icerik-plani.md'ye ayrı “SMS / WhatsApp” tablosu yazılır: Tarih | Saat | Kanal | Segment | Amaç (kampanya / özel gün / hatırlatma / duyuru) | Metin taslağı | Bağlantı (UTM) | Kampanya; bu satırlar plan-icerik.json'a yazılmaz (İçerik Planlama'da SMS / WhatsApp kaydı yok)."}
function msgRevTxt(){if(!has("vp_channels","sms")&&!has("vp_channels","whatsapp"))return "";return "SMS / WhatsApp: bu ay gönderilen mesajları kanal ve segmente göre raporla (gönderim, tıklama, dönüşüm, ret); ret oranı yükselen segmentte sıklığı düşürmeyi, sonuç vermeyen mesaj türünü bırakmayı öner."}
function x21Warns(){if(!active())return[];let W=[],t="Yıllık plan · SMS ve WhatsApp",S=has("vp_channels","sms"),Wa=has("vp_channels","whatsapp");
 if(S&&state.gr_sms_policy==="banned")W.push({id:"vp_channels",flag:"gr_sms_policy",k:"Çelişki",t,m:"Proje Geneli Kurallar'da SMS kullanımı yasak; yıllık planda SMS duyuruları seçili."});
 if(S&&state.mk_sms_on!==true)W.push({id:"vp_channels",flag:"mk_sms_on",k:"Eksik bilgi",t,m:"SMS duyuruları seçildi ama Pazarlama › SMS Pazarlaması açılmadı: frekans sınırı, gönderim zamanı ve izin kuralları yok."});
 if(S&&state.mk_sms_on===true&&!has("mk_sms_consent","iys"))W.push({id:"mk_sms_consent",flag:"vp_channels",k:"Öneri",t,m:"Yıllık planda SMS var ama SMS › İzin ve Uyum'da İYS kuralı seçilmedi: ticari SMS yalnız İYS'de onayı olan alıcılara gönderilir."});
 if(Wa&&!has("mt_services","whatsapp"))W.push({id:"vp_channels",flag:"mt_services",k:"Eksik bilgi",t,m:"WhatsApp duyuruları seçildi ama Meta Servisleri'nde WhatsApp kurulmuyor: şablon, 24 saat penceresi ve ret kuralları yok."});
 if(Wa&&has("mt_services","whatsapp")&&on("mt_wa_messaging")&&!has("mt_wa_messaging","optout"))W.push({id:"mt_wa_messaging",flag:"vp_channels",k:"Öneri",t,m:"WhatsApp pazarlama mesajları planlanıyor ama Mesaj ve Şablon Kuralları'nda ret (abonelikten çıkma) kuralı seçilmedi."});
 if(Wa&&has("vp_msg_plan","channel")&&on("mt_wa_site")&&!has("mt_wa_site","channel"))W.push({id:"vp_msg_plan",flag:"mt_wa_site",k:"Öneri",t,m:"WhatsApp Kanalı duyuruları seçildi ama Meta Servisleri › Sitede ve Reklamda WhatsApp'ta Kanal seçilmedi."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x21Warns);
/* 2026-12-15: Google İşletme Profili gönderileri — vp_channels gbp, vp_gbp_freq, vp_gbp_plan (İçerik Planı Kuralları). Duyuru türleri Güncelleme /
   Teklif / Etkinlik; tarih aralığı olmayanlar 6 ay sonra arşivlenir (support.google.com/business/answer/7342169); doğrulanmamış iletişim bilgisi
   içeren duyuru kaldırılabilir, oteller teklif açamaz (7213077). */
function gbpContentTxt(){if(!has("vp_channels","gbp"))return "";return "Google İşletme Profili: "+(R("vp_gbp_freq")||"gönderi sıklığı seçilmedi")+" "+(R("vp_gbp_plan")||"")+" icerik-plani.md'ye ayrı “İşletme Profili” tablosu yazılır: Tarih | Tür (Güncelleme / Teklif / Etkinlik) | Konum | Başlık | Kısa metin | Görsel | Düğme ve UTM'li bağlantı | Bitiş tarihi (teklif / etkinlikte); bu satırlar plan-icerik.json'a yazılmaz."+(promoOn()&&has("vp_gbp_plan","offers")?" Kampanya Takvimi'ndeki indirimler aynı tarihlerle Teklif satırı olur.":"")}
function gbpRevTxt(){if(!has("vp_channels","gbp"))return "";return "İşletme Profili: bu ay yayınlanan duyuruları ve profil performansını (web sitesi tıklaması, arama, yol tarifi; duyuru düğmelerinin UTM tıklamaları) raporla; son 6 ayda güncel duyuru yoksa ya da teklif / etkinlik süresi dolduysa yenisini öner."}
function x22Warns(){if(!active()||!has("vp_channels","gbp"))return[];let W=[],t="Yıllık plan · İşletme Profili";
 if(state.gbp!==true&&!has("gg_services","gbp"))W.push({id:"vp_channels",flag:"gbp",k:"Eksik bilgi",t,m:"İşletme Profili gönderileri seçildi ama Yerel SEO'da Google Business Profile ya da Google Servisleri'nde İşletme Profili seçilmedi: profil yoksa duyuru yayınlanamaz."});
 if(state.gbp===true&&on("gbp_timing")&&state.gbp_timing==="after_company_setup")W.push({id:"vp_gbp_freq",flag:"gbp_timing",k:"Öneri",t,m:"İşletme Profili şirket kuruluşundan sonra açılacak: duyurular profil doğrulanana kadar başlamaz, takvimde bunu hesaba katın."});
 if(on("vp_gbp_plan")&&arr("vp_gbp_plan").length&&!has("vp_gbp_plan","cta"))W.push({id:"vp_gbp_plan",k:"Öneri",t,m:"“Düğme UTM'li, iletişim bilgisi metinde yok” kuralı seçilmedi: metne yazılan doğrulanmamış telefon, e-posta ya da sosyal kullanıcı adı duyurunun kaldırılmasına yol açabilir."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x22Warns);
/* 2026-12-15: ortaklık (affiliate) ve müşteri tavsiye programı — vp_channels affiliate / referral, vp_partners bölümü (vp_aff_models,
   vp_aff_terms, vp_aff_budget, vp_aff_rules). Komisyonlu paylaşımlarda m. 23/A “Reklam” etiketi; ödeme ve vergi mali müşavirle. */
const AFFTR={sale:"satış anında",after_return:"iade süresi bitince",qualified_lead:"nitelikli lead",first_purchase:"ilk satın almada",contract:"sözleşme imzalanınca"};
const affOn=()=>(has("vp_channels","affiliate")||has("vp_channels","referral"))&&on("vp_aff_models")&&arr("vp_aff_models").length>0;
function affRows(){return arr("vp_aff_models").map(v=>{let t=obj(obj(state.vp_aff_terms)[v]);return{v,l:lab("vp_aff_models",v),reward:txt(t.reward),trigger:t.trigger||"",window:num2(t.window),note:txt(t.note)}})}
function affLine(r){return r.l+": "+(r.reward||"komisyon / ödül girilmedi")+(r.trigger?" · ödeme "+(AFFTR[r.trigger]||r.trigger):"")+(r.window!=null?" · takip "+f0(r.window)+" gün":"")+(r.note?" · "+r.note:"")}
function affBud(){let b=obj(obj(state.vp_aff_budget).program),cu=b.currency||"TL",y=num2(b.year),m=num2(b.month_cap);return{y,m,cu,txt:y==null&&m==null?"":[y!=null?"yıllık "+f0(y)+" "+cu:"",m!=null?"aylık ödeme tavanı "+f0(m)+" "+cu:""].filter(Boolean).join(", ")}}
function affCtx(){if(!affOn())return "";let b=affBud();return "Ortaklık ve tavsiye programı: "+affRows().map(affLine).join("; ")+(b.txt?" · bütçe "+b.txt:" · bütçe girilmedi")+"."}
function affAdsTxt(){if(!affOn())return "";let b=affBud();return "Ortaklık ve tavsiye programı: "+affRows().map(affLine).join("; ")+". "+(b.txt?"Program bütçesi "+b.txt+"; bu tutar reklam kanallarının aylık bütçesine eklenmez, satış başına ödendiği için ayrı izlenir. ":"Program bütçesi girilmedi — kullanıcıya sor. ")+(R("vp_aff_rules")||"")+" reklam-plani.md'ye “Ortaklık ve tavsiye” tablosu yazılır: Program | Komisyon / ödül | Ödeme ne zaman | Takip süresi | Beklenen aylık satış / lead (aralık, varsayımla) | Aylık maliyet | Kupon / bağlantı kuralı. Komisyon ve ödül brüt kâr marjını aşmaz"+(valTxt()?" (Dönüşüm Değeri ve Ürün ve Hizmet Öncelikleri'ndeki marjla karşılaştır)":"")+"; bu satışlar plan-reklam.json'a yazılmaz."}
function affContentTxt(){if(!affOn()||!["creators","customer","own"].some(v=>has("vp_aff_models",v)))return "";return "Ortaklık ve tavsiye: içerik üretici ve ortak paylaşımları icerik-plani.md'de ayrı “Ortak içerikleri” satırı olarak (tarih, ortak, kanal, onaylı metin / görsel seti, kupon kodu"+(has("vp_aff_rules","ad_label")?", “Reklam” etiketi":"")+") yazılır; tavsiye daveti zamanları"+(has("vp_aff_rules","ask_promoters")?" (yalnız olumlu geri bildirimden sonra)":"")+" e-posta / mesaj takvimine eklenir. Bu satırlar plan-icerik.json'a yazılmaz."}
function affRevTxt(){if(!affOn())return "";return "Ortaklık ve tavsiye: ortak / kod / bağlantı bazında satış, lead, iade ve ödenecek komisyonu raporla; komisyonu marjı aşan ya da iade oranı yüksek ortakları, kupon sitesine sızan kodları"+(has("vp_aff_rules","fraud")?" ve kendi kendine yönlendirme şüphesini":"")+" ayrı listele"+(affBud().m!=null?"; aylık ödeme tavanını ("+f0(affBud().m)+" "+affBud().cu+") aşma riskini yaz":"")+"."}
function x23Warns(){if(!active()||!affOn())return[];let W=[],t="Yıllık plan · Ortaklık ve tavsiye",rs=affRows(),b=affBud();
 if(on("vp_aff_terms")&&rs.some(r=>!r.reward))W.push({id:"vp_aff_terms",k:"Eksik bilgi",t,m:"Komisyon ya da ödülü girilmemiş program türü var: "+rs.filter(r=>!r.reward).map(r=>r.l).join(", ")+"."});
 if(on("vp_aff_budget")&&b.y==null&&b.m==null)W.push({id:"vp_aff_budget",k:"Eksik bilgi",t,m:"Program bütçesi girilmedi: komisyonlar satış başına ödense de yıllık bütçe ve aylık ödeme tavanı belirlenmeli."});
 if(has("vp_aff_models","creators")&&!has("vp_aff_rules","ad_label"))W.push({id:"vp_aff_rules",k:"Uyumsuzluk",t,m:"Komisyonlu içerik üretici var ama “Reklam” etiketi kuralı seçilmedi: komisyon ya da ödül karşılığı her paylaşımda “Reklam” ya da “Tanıtım” ifadesi zorunlu (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 23/A)."});
 if((has("vp_channels","google_ads")||has("vp_channels","microsoft_ads"))&&["own","network","creators","coupon_sites"].some(v=>has("vp_aff_models",v))&&!has("vp_aff_rules","brand_bid"))W.push({id:"vp_aff_rules",k:"Öneri",t,m:"Arama reklamı varken ortakların marka adıyla arama reklamı vermesi yasaklanmadı: kendi marka trafiğinize hem tıklama hem komisyon ödenebilir."});
 if(["google_ads","meta_ads","linkedin_ads","tiktok_ads","microsoft_ads"].some(c=>has("vp_channels",c))&&!has("vp_aff_rules","dedupe"))W.push({id:"vp_aff_rules",k:"Öneri",t,m:"“Satış tek kanala yazılır” kuralı seçilmedi: aynı satış hem reklam panelinde hem ortak raporunda sayılabilir."});
 if(on("cookie_manager")&&state.cookie_manager==="None")W.push({id:"vp_aff_rules",flag:"cookie_manager",k:"Uyumsuzluk",t,m:"Çerez / onay platformu “Yok”: ortak ve tavsiye takip çerezleri onay alınmadan kullanılamaz."});
 if(has("vp_aff_models","customer")&&!has("vp_aff_rules","consent"))W.push({id:"vp_aff_rules",k:"Öneri",t,m:"Müşteri tavsiyesi var ama “Takip ve davet izinli” kuralı seçilmedi: tavsiye edilen kişiye işletme adına davet ancak ticari ileti izniyle gönderilir."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x23Warns);
/* 2026-12-15: bağlantı (backlink) ve dijital PR planı — vp_channels links, vp_links bölümü (vp_link_targets, vp_link_tactics, vp_link_goals,
   vp_link_rules, vp_link_tracking, vp_link_budget). Google bağlantı spam'i kuralları; ücretli içerik “Reklam” (6502 m. 61/4). */
const lkOn=()=>has("vp_channels","links")&&on("vp_link_tactics");
const LKG=[["ref_domains","yeni referans alan adı"],["editorial","editoryal haber / yayın"],["unlinked","bağlantıya çevrilen anılma"],["assets","bağlantı içeriği"]];
function lkGoals(){let G=obj(state.vp_link_goals);return LKG.map(([k,l])=>{let r=obj(G[k]);return{k,l,m:num2(r.month),y:num2(r.year)}}).filter(x=>x.m!=null||x.y!=null)}
function lkGoalTxt(){let g=lkGoals();return g.length?g.map(x=>x.l+" "+[x.m!=null?"ayda "+f0(x.m):"",x.y!=null?"yılda "+f0(x.y):""].filter(Boolean).join(", ")).join("; "):""}
function lkBud(){let b=obj(obj(state.vp_link_budget).program),y=num2(b.year);return y==null?"":f0(y)+" "+(b.currency||"TL")+(txt(b.note)?" ("+txt(b.note)+")":"")}
function lkCtx(){if(!has("vp_channels","links"))return "";return "Bağlantı ve dijital PR: "+(labs("vp_link_tactics").join(", ")||"taktik seçilmedi")+(lkGoalTxt()?" · hedefler: "+lkGoalTxt():" · hedef girilmedi")+(lkBud()?" · bütçe yıllık "+lkBud():"")+"."}
function lkReportTxt(){if(!has("vp_channels","links"))return "";let tool=has("vp_sources","semrush")||has("vp_sources","ahrefs");return "Bağlantı açığı: "+(tool?"SEO aracından sitenin ve Rakipler › Rakip Listesi'ndeki rakiplerin referans veren alan adlarını karşılaştır; rakiplere bağlantı veren ama bize vermeyen, konuyla ilgili ve editoryal denetimi olan siteleri (bağlantı ağları ve bağlantı satan siteler hariç) firsat-raporu.md'de “Bağlantı açığı” bölümüne yaz; rakiplerin son 12 ayda kazandığı yeni referans alan adı sayısını hedeflere başlangıç ölçüsü olarak ver.":"SEO aracı seçilmediği için rakip bağlantı karşılaştırması yapılamaz; yalnız Search Console Bağlantılar raporundan en çok bağlantı alan sayfaları ve bağlantı veren siteleri özetle.")+" Bağlantı alma potansiyeli yüksek içerik fikirlerini (veri çalışması, rehber, araç) fırsat türü “bağlantı içeriği” olarak öner."}
function lkContentTxt(){if(!lkOn())return "";return "Bağlantı ve dijital PR: "+[R("vp_link_targets"),R("vp_link_tactics"),lkGoalTxt()?"Hedefler: "+lkGoalTxt()+".":"Bağlantı hedefi girilmedi — rakiplerin son 12 aydaki yeni referans alan adı sayısından gerçekçi hedef öner.",R("vp_link_rules")].filter(Boolean).join(" ")+" icerik-plani.md'ye ayrı “Bağlantı ve dijital PR” tablosu yazılır: Ay | Taktik | Bağlantı içeriği (veri çalışması, rehber, bülten konusu) | Hedef sayfa | Hedef yayınlar / kişi türü | Hazırlık ve dağıtım tarihleri | Sorumlu | Beklenen sonuç; bu satırlar plan-icerik.json'a yazılmaz. Bağlantı içerikleri (veri çalışması, rehber) blog takviminde de yer alır ve ilgili ticari sayfalara iç bağlantı verir."+(lkBud()?" Bütçe: yıllık "+lkBud()+"; bağlantı satın almaya harcanmaz.":"")}
function lkRevTxt(){if(!has("vp_channels","links"))return "";return "Bağlantı ve dijital PR: "+(R("vp_link_tracking")||"bu ayın yeni ve kayıp referans veren alan adlarını Search Console Bağlantılar raporundan çıkar.")+" Sonuçları hedeflerle karşılaştır"+(lkGoalTxt()?" ("+lkGoalTxt()+")":"")+"; her bağlantı ve haberi onu getiren çalışmaya bağla, kaybedilen değerli bağlantıları ve şüpheli (spam) bağlantı artışını ayrı listele."}
function x24Warns(){if(!active()||!has("vp_channels","links"))return[];let W=[],t="Yıllık plan · Bağlantı ve dijital PR";
 if(on("vp_link_tactics")&&!arr("vp_link_tactics").length)W.push({id:"vp_link_tactics",k:"Eksik bilgi",t,m:"Bağlantı kazanımı kanal olarak seçildi ama taktik seçilmedi."});
 if(on("vp_link_goals")&&arr("vp_link_tactics").length&&!lkGoals().length)W.push({id:"vp_link_goals",k:"Öneri",t,m:"Bağlantı hedefi girilmedi: Claude rakiplerin yeni referans alan adı sayısından öneri yapacak, ama ölçülebilir hedef yazmanız önerilir."});
 if(["sponsored","events","guest"].some(v=>has("vp_link_tactics",v))&&!has("vp_link_rules","sponsored"))W.push({id:"vp_link_rules",k:"Uyumsuzluk",t,m:"Ücretli, sponsorluk ya da konuk yazı taktiği var ama “Ücretli ve hediyeli bağlantılar rel=\"sponsored\"” kuralı seçilmedi: işaretlenmemiş ücretli bağlantı Google'ın bağlantı spam'i kapsamındadır."});
 if(has("vp_link_tactics","sponsored")&&!has("vp_link_rules","disclosure"))W.push({id:"vp_link_rules",k:"Uyumsuzluk",t,m:"Ücretli sponsorlu içerik taktiği var ama “Ücretli içerik ‘Reklam’ olarak belirtilir” kuralı seçilmedi: reklam olduğu belirtilmeyen tanıtım örtülü reklamdır (6502 m. 61/4)."});
 if(["press","guest"].some(v=>has("vp_link_tactics",v))&&!has("vp_link_rules","anchor"))W.push({id:"vp_link_rules",k:"Öneri",t,m:"Basın bülteni ya da konuk yazı var ama optimize bağlantı metni yasağı seçilmedi: anahtar kelimeli bağlantı metni Google'ın bağlantı spam'i örnekleri arasında."});
 if(on("vp_link_rules")&&arr("vp_link_rules").length&&!has("vp_link_rules","no_buy"))W.push({id:"vp_link_rules",k:"Öneri",t,m:"“Sıralama için bağlantı satın alma ve takas yok” kuralı seçilmedi."});
 if(has("vp_link_tactics","press")&&on("mk_pr_on")&&state.mk_pr_on===false)W.push({id:"vp_link_tactics",flag:"mk_pr_on",k:"Uyumsuzluk",t,m:"Basın bülteni taktiği seçildi ama Pazarlama › Basın Bülteni kararı “Hayır”."});
 if(has("vp_link_tracking","gsc")&&!has("vp_sources","gsc"))W.push({id:"vp_link_tracking",k:"Öneri",t,m:"Search Console Bağlantılar raporu seçildi ama Veri Kaynakları'nda Search Console yok."});
 if(has("vp_link_tracking","tool")&&!has("vp_sources","semrush")&&!has("vp_sources","ahrefs"))W.push({id:"vp_link_tracking",k:"Öneri",t,m:"SEO aracıyla takip seçildi ama Veri Kaynakları'nda Semrush ya da Ahrefs yok."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x24Warns);
/* 2026-12-15: içerik budama ve birleştirme — vp_prune bölümü (vp_prune_cycle, vp_prune_limits, vp_prune_actions, vp_prune_protect,
   vp_prune_rules). Eşik altı sayfa yalnız incelemeye alınır; karar listesi onaydan geçer. */
const prOn=()=>has("vp_channels","blog")&&on("vp_prune_cycle")&&!!state.vp_prune_cycle;
const PRLIM=[["clicks","organik tıklama ≤",10],["impressions","gösterim ≤",100],["conversions","dönüşüm ≤",0],["ref_domains","referans alan adı ≤",0],["age","yaş ≥ (ay)",12]];
function prLim(){let L=obj(state.vp_prune_limits);return PRLIM.map(([k,l,d])=>{let v=num2(obj(L[k]).limit);return{k,l,v:v==null?d:v,set:v!=null}})}
function prLimTxt(){return prLim().map(x=>x.l+" "+f0(x.v)+(x.set?"":" (önerilen)")).join(", ")}
function prCtx(){if(!prOn())return "";return "İçerik budama: "+lab("vp_prune_cycle",state.vp_prune_cycle)+" denetim; eşikler (son 12 ay) "+prLimTxt()+(labs("vp_prune_protect").length?"; korunan: "+labs("vp_prune_protect").join(", "):"")+"."}
function prReportTxt(){if(!prOn())return "";return "İçerik budama: son 12 ayın Search Console (sayfa bazında tıklama ve gösterim)"+(has("vp_sources","ga4")?", GA4 (sayfa bazında dönüşüm)":"")+((has("vp_sources","semrush")||has("vp_sources","ahrefs"))?" ve SEO aracı (sayfa başına referans veren alan adı)":"")+" verisiyle bütün içerik sayfalarını tara; şu eşiklerin hepsinin altında kalanları incelemeye al: "+prLimTxt()+". "+(R("vp_prune_protect")||"")+" "+(R("vp_prune_actions")||"Her sayfa için güncelle, birleştir, yönlendir, noindex ya da kaldır kararlarından birini öner.")+" Aynı arama niyetine yanıt veren sayfaları grupla (birleştirme adayı). "+DIR()+"budama-listesi.md olarak ver: Adres | Tıklama | Gösterim | Dönüşüm | Referans alan adı | Son güncelleme | Önerilen karar | Hedef adres (birleştirme / yönlendirmede) | Gerekçe; sonunda karar sayıları ve önce uygulanacak ilk grup. Bu liste onaylanmadan hiçbir sayfa değiştirilmez."}
function prContentTxt(){if(!prOn())return "";return "Budama: onaylanan budama-listesi.md'deki “güncelle” ve “birleştir” kararları içerik takvimine ayrı satır olarak eklenir (tür: Güncelleme / Birleştirme, hedef adres, yönlendirilecek eski adresler); bu işler yeni içerik kapasitesinden düşülür. "+(R("vp_prune_rules")||"")}
function prRevTxt(){if(!prOn())return "";return "Budama: uygulanan kararların etkisini"+(has("vp_prune_rules","measure")?" 3 ay sonra":"")+" ölç — birleştirilen ve güncellenen sayfaların, sitenin organik tıklama ve dönüşümünü önceki dönemle karşılaştır; yönlendirmelerin tek adımda son adrese gittiğini, kaldırılan sayfaların 404 / 410 döndüğünü ve site haritasından çıktığını kontrol et; olumsuz etki varsa geri alınacak kararı yaz. Bir sonraki denetim: "+lab("vp_prune_cycle",state.vp_prune_cycle)+"."}
function x25Warns(){if(!active()||!prOn())return[];let W=[],t="Yıllık plan · İçerik budama",A=arr("vp_prune_actions"),Ru=arr("vp_prune_rules");
 if(!has("vp_sources","gsc"))W.push({id:"vp_prune_cycle",k:"Eksik bilgi",t,m:"İçerik denetimi Search Console'un sayfa bazında tıklama ve gösterim verisine dayanır, ama Veri Kaynakları'nda Search Console seçilmedi."});
 if(on("vp_prune_actions")&&!A.length)W.push({id:"vp_prune_actions",k:"Eksik bilgi",t,m:"İçerik denetimi açık ama hangi kararların kullanılacağı seçilmedi."});
 if(A.includes("remove")&&!has("vp_prune_protect","linked"))W.push({id:"vp_prune_protect",k:"Öneri",t,m:"Kaldırma kararı var ama dış bağlantı alan sayfalar korunmuyor: bağlantı alan sayfa kaldırılırsa o bağlantıların değeri kaybolur; birleştirme ya da 301 önerilir."});
 if(A.includes("remove")&&!has("vp_prune_protect","seasonal"))W.push({id:"vp_prune_protect",k:"Öneri",t,m:"Kaldırma kararı var ama mevsimsel sayfalar korunmuyor: dönem dışında düşük trafik yanıltıcı olabilir."});
 if((A.includes("merge")||A.includes("redirect"))&&Ru.length&&!Ru.includes("no_chain"))W.push({id:"vp_prune_rules",k:"Öneri",t,m:"Birleştirme / yönlendirme var ama “yönlendirme zinciri yok, iç bağlantılar güncellenir” kuralı seçilmedi."});
 if(A.includes("remove")&&Ru.length&&!Ru.includes("no_home"))W.push({id:"vp_prune_rules",k:"Öneri",t,m:"Kaldırma kararı var ama “ilgisiz sayfaya ya da ana sayfaya toplu yönlendirme yok” kuralı seçilmedi."});
 if(on("vp_prune_rules")&&!Ru.includes("approval"))W.push({id:"vp_prune_rules",k:"Uyumsuzluk",t,m:"“Karar listesi onaydan geçer” kuralı seçilmedi: Claude'un önerdiği silme ve yönlendirmeler doğrudan uygulanabilir."});
 return W.filter(w=>w.m)}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x25Warns);
/* 2026-12-15: mevcut müşteri ve sadakat planı — vp_channels customers, vp_customers bölümü (vp_cust_goals, vp_cust_segments,
   vp_cust_programs, vp_cust_rules). Tanıtım içeren ileti yalnız izinli; bilgilendirmede tanıtım yok (Yönetmelik m. 6/2); ret 3 iş günü (m. 10). */
const cuOn=()=>has("vp_channels","customers")&&on("vp_cust_programs");
const CUG=[["retention","yıllık elde tutma","%"],["repeat","tekrar satın alma","%"],["freq","yılda satın alma",""],["churn","aylık kayıp","%"],["nps","NPS",""]];
const CUPROMO=["repurchase","cross_sell","winback","loyalty","content"];
function cuGoals(){let G=obj(state.vp_cust_goals);return CUG.map(([k,l,u])=>{let r=obj(G[k]);return{k,l,u,b:num2(r.base),t:num2(r.target)}}).filter(x=>x.b!=null||x.t!=null)}
function cuGoalTxt(){let g=cuGoals();return g.length?g.map(x=>{let f=v=>v==null?"?":(x.u==="%"?"%"+f0(v):f0(v));return x.l+" "+f(x.b)+" → "+f(x.t)}).join("; "):""}
function cuCtx(){if(!has("vp_channels","customers"))return "";return "Mevcut müşteri ve sadakat: "+(labs("vp_cust_programs").join(", ")||"program seçilmedi")+(cuGoalTxt()?" · hedefler: "+cuGoalTxt():" · hedef girilmedi")+(labs("vp_cust_segments").length?" · segmentler: "+labs("vp_cust_segments").join(", "):"")+"."}
function cuCollectTxt(){if(!has("vp_channels","customers"))return "";return "Mevcut müşteri verisi: son 12–24 ayın satış / sipariş / abonelik kayıtlarını CRM, e-ticaret ya da muhasebe sisteminden "+(has("vp_data_privacy","aggregate")||has("vp_data_privacy","mask")?"Ham Veride Kişisel Veri kurallarına göre (toplu ya da maskeli müşteri kimliğiyle) ":"toplu ya da maskeli müşteri kimliğiyle ")+"al; müşteri başına ilk / son alım tarihi, alım sayısı, toplam tutar, aldığı ürünler ve ticari ileti izni durumu yeterlidir. Ad, telefon, e-posta indirilmez. Bu veriden elde tutma, tekrar satın alma, yılda satın alma ve (abonelikte) aylık kayıp oranını hesapla; musteri-analizi.md'ye yaz."}
function cuContentTxt(){if(!cuOn())return "";return "Mevcut müşteri: "+[R("vp_cust_programs"),R("vp_cust_segments"),cuGoalTxt()?"Hedefler: "+cuGoalTxt()+".":"Hedef girilmedi — musteri-analizi.md'deki başlangıç değerlerinden gerçekçi hedef öner.",R("vp_cust_rules")].filter(Boolean).join(" ")+" icerik-plani.md'ye ayrı “Mevcut müşteri takvimi” tablosu yazılır: Ay / tetik | Program | Segment | Kanal | İleti türü (tanıtım / kullanım / bilgilendirme) | İzin gereği | Teklif | Ölçüt. Tanıtım içeren satırlar yalnız izinli müşterilere gider; bilgilendirme satırlarında tanıtım olmaz. Bu satırlar plan-icerik.json'a yazılmaz; otomasyon gerekiyorsa İş Modülleri › Pazarlama Otomasyonu kararlarına göre kurulum adımı olarak verilir."}
function cuRevTxt(){if(!has("vp_channels","customers"))return "";return "Mevcut müşteri: bu ayın elde tutma, tekrar satın alma ve (abonelikte) kayıp oranını toplu müşteri verisinden hesapla, başlangıç ve yıl sonu hedefiyle karşılaştır"+(cuGoalTxt()?" ("+cuGoalTxt()+")":"")+"; programların (hoş geldin, yeniden satın alma, çapraz satış, geri kazanma) gönderim, tıklama, satış ve ret sayılarını raporla; ret oranı yükselen programın sıklığını düşürmeyi öner."}
function x26Warns(){if(!active()||!has("vp_channels","customers"))return[];let W=[],t="Yıllık plan · Mevcut müşteri",P=arr("vp_cust_programs"),Ru=arr("vp_cust_rules");
 if(on("vp_cust_programs")&&!P.length)W.push({id:"vp_cust_programs",k:"Eksik bilgi",t,m:"Mevcut müşteri kanal olarak seçildi ama program seçilmedi."});
 if(P.some(v=>CUPROMO.includes(v))&&!Ru.includes("promo_consent"))W.push({id:"vp_cust_rules",k:"Uyumsuzluk",t,m:"Tanıtım içeren program (çapraz satış, geri kazanma, teklifli hatırlatma, sadakat, bülten) var ama “tanıtım içeren ileti yalnız ticari ileti izniyle” kuralı seçilmedi."});
 if(P.includes("renewal")&&!Ru.includes("info_no_promo"))W.push({id:"vp_cust_rules",k:"Öneri",t,m:"Yenileme hatırlatması var ama “bilgilendirme iletilerinde tanıtım yok” kuralı seçilmedi: abonelik / sözleşme bilgilendirmesine teklif eklenirse izin gerekir."});
 if(P.some(v=>CUPROMO.includes(v))&&!Ru.includes("optout"))W.push({id:"vp_cust_rules",k:"Öneri",t,m:"“Ret 3 iş günü içinde uygulanır” kuralı seçilmedi (Yönetmelik m. 10)."});
 if(P.includes("loyalty")&&!Ru.includes("loyalty_terms"))W.push({id:"vp_cust_rules",k:"Öneri",t,m:"Sadakat programı var ama koşulların yazılı yayımlanması kuralı seçilmedi."});
 if(on("vp_cust_goals")&&P.length&&!cuGoals().length)W.push({id:"vp_cust_goals",k:"Öneri",t,m:"Mevcut müşteri hedefi girilmedi: Claude başlangıç değerlerini toplu müşteri verisinden hesaplayıp hedef önerecek."});
 if(!["email","sms","whatsapp"].some(c=>has("vp_channels",c))&&P.length)W.push({id:"vp_cust_programs",k:"Öneri",t,m:"Plana Girecek Kanallar'da e-posta, SMS ya da WhatsApp yok: mevcut müşteri programlarının hangi kanaldan yürüyeceğini seçin."});
 if(P.includes("feedback")&&on("local_reviews")&&arr("local_reviews").length&&!has("local_reviews","no_incentive"))W.push({id:"vp_cust_programs",flag:"local_reviews",k:"Öneri",t,m:"Yorum isteniyor ama Müşteri Yorumları Yönetimi'nde “teşvik verilmez” seçilmedi."});
 if(on("vp_value_basis")&&state.vp_value_basis==="ltv"){let r=cuGoals().find(x=>x.k==="retention");if(!r)W.push({id:"vp_cust_goals",flag:"vp_value_basis",k:"Öneri",t,m:"Değerin esası yaşam boyu değer ama elde tutma hedefi girilmedi: müşteri olarak kalma süresi varsayımı izlenemez."})}
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x26Warns);
/* 2026-12-15: çok dilli ve uluslararası plan — vp_i18n bölümü (vp_lang_plan, vp_lang_rules, vp_lang_delay); yalnız Dil Yapısı
   çok dilli / dile hazır iken. Metinlerde sabit menü numarası yok (bölüm adları). */
const lgOn=()=>active()&&on("vp_lang_plan");
const LGAP={translate:"çeviri",localize:"yerelleştirme",original:"pazara özgü içerik"};
function lgRows(){let M=obj(state.vp_lang_plan);return arr("mk_languages").map(v=>{let r=obj(M[v]);return{v,l:lab("mk_languages",v),market:txt(r.market),c:num2(r.content),a:num2(r.ads),ap:r.approach||"",pr:r.priority||""}})}
function lgLine(r){return r.l+(r.market?" ("+r.market+")":"")+": içerik "+(r.c!=null?"%"+f0(r.c):"?")+", reklam "+(r.a!=null?"%"+f0(r.a):"?")+(r.ap?", "+(LGAP[r.ap]||r.ap):"")+(r.pr?", öncelik "+r.pr:"")}
function lgCtx(){if(!lgOn())return "";let R0=lgRows();return R0.length?"Dil ve pazar dağılımı: "+R0.map(lgLine).join("; ")+".":"Çok dilli site, ama Ortak Bilgiler › Diller seçilmedi."}
function lgReportTxt(){if(!lgOn())return "";let R0=lgRows().filter(r=>r.v!=="tr");return R0.length?"Dil sürümleri: fırsat raporunu her dil için ayrı bölümde ver ("+R0.map(r=>r.l+(r.market?" / "+r.market:"")).join(", ")+"); kelimeler o dilde ve o ülkenin verisiyle (Search Console ülke ve sayfa öneki süzgeci, SEO aracının ilgili ülke veritabanı) araştırılır, Türkçe kelimelerin çevirisi hedef kelime sayılmaz; firsatlar.json'a her fırsat için \"dil\" ve \"ulke\" alanı ekle.":""}
function lgContentTxt(){if(!lgOn())return "";return "Dil sürümleri: "+[lgCtx(),R("vp_lang_rules"),R("vp_lang_delay")].filter(Boolean).join(" ")+" icerik-plani.md'de her içerik satırına “Dil” sütunu eklenir; ana dildeki içeriğin her dil sürümü ayrı satırda (yayın tarihi, sorumlu, yaklaşım: çeviri / yerelleştirme / pazara özgü) planlanır; içerik payları Dil ve Pazar Dağılımı'na göre tutulur."}
function lgAdsTxt(){if(!lgOn())return "";let R0=lgRows().filter(r=>r.a!=null);return "Dil ve ülke: "+(R0.length?"reklam bütçesi dil / pazar paylarına göre dağıtılır ("+R0.map(r=>r.l+(r.market?" / "+r.market:"")+" %"+f0(r.a)).join(", ")+"); ":"reklam bütçesi payları girilmedi — dil / pazar başına pay öner; ")+"kampanyalar dil ve hedef ülke başına ayrı kurulur, reklam metni ve açılış sayfası hedeflenen dilde olur; bütçe tablosuna “Dil / pazar” sütunu eklenir."}
function lgRevTxt(){if(!lgOn())return "";return "Dil sürümleri: organik ve reklam sonuçlarını dil sürümüne ve ülkeye göre ayrı raporla; payı hedefin altında kalan dil / pazar için içerik ya da bütçe değişikliğini gerekçesiyle öner; hreflang bağlantısı eksik ya da karşılıksız sürümleri listele."}
function x27Warns(){if(!lgOn())return[];let W=[],t="Yıllık plan · Çok dilli plan",R0=lgRows();
 if(!R0.length){W.push({id:"vp_lang_plan",flag:"mk_languages",k:"Eksik bilgi",t,m:"Dil Yapısı çok dilli ama Ortak Bilgiler › Diller'de dil seçilmedi."});return W}
 if(R0.length<2)W.push({id:"vp_lang_plan",flag:"mk_languages",k:"Öneri",t,m:"Dil Yapısı çok dilli ama Ortak Bilgiler › Diller'de yalnız bir dil var."});
 let sc=R0.filter(r=>r.c!=null),sa=R0.filter(r=>r.a!=null),tc=sc.reduce((a,r)=>a+r.c,0),ta=sa.reduce((a,r)=>a+r.a,0);
 if(sc.length&&Math.abs(tc-100)>0.5)W.push({id:"vp_lang_plan",k:"Uyumsuzluk",t,m:"İçerik payları toplamı %"+f0(tc)+"; %100 olmalı."});
 if(sa.length&&Math.abs(ta-100)>0.5)W.push({id:"vp_lang_plan",k:"Uyumsuzluk",t,m:"Reklam bütçesi payları toplamı %"+f0(ta)+"; %100 olmalı."});
 if(on("vp_lang_rules")&&arr("vp_lang_rules").length&&!has("vp_lang_rules","kw_per_lang"))W.push({id:"vp_lang_rules",k:"Öneri",t,m:"“Her dil için ayrı anahtar kelime araştırması” seçilmedi: çevrilmiş kelimeler o dilde aranan kelimeler olmayabilir."});
 if(R0.some(r=>r.ap==="translate")&&on("vp_lang_rules")&&!has("vp_lang_rules","no_scaled"))W.push({id:"vp_lang_rules",k:"Öneri",t,m:"Çeviri yaklaşımı var ama “değer katmayan toplu çeviri sayfası üretilmez” kuralı seçilmedi."});
 if(has("vp_lang_rules","ads_per_lang")&&on("mk_gads_lang")&&state.mk_gads_lang==="tr")W.push({id:"vp_lang_rules",flag:"mk_gads_lang",k:"Uyumsuzluk",t,m:"Reklamlar dil başına ayrı kurulacak ama Google Ads › Reklam Dili yalnız Türkçe."});
 if(has("vp_lang_rules","release_together")&&on("hreflang_rules")&&arr("hreflang_rules").length===0)W.push({id:"vp_lang_rules",flag:"hreflang_rules",k:"Öneri",t,m:"Dil sürümleri planlanıyor ama hreflang Kuralları kararı verilmedi."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x27Warns);
/* 2026-12-15: kreatif üretim planı — vp_creative (vp_cr_need, vp_cr_makers, vp_cr_ai, vp_cr_due, vp_cr_rules, vp_cr_archive, vp_cr_alert,
   vp_cr_rights). Yıllık adet = eş zamanlı set × set başına kreatif × dönemdeki set sayısı (ilk set + yenilemeler; plan dönemi BL.period,
   yoksa 52 hafta). Boş / “kanal kararına göre” yenileme: Meta → vp_meta_refresh, Google → vp_g_refresh (ayda bir, üç ayda bir; yalnız
   değişince = yenilenmez), diğer kanallar üç ayda bir. İç ekip ve yapay zekâ destekli üretim load()'a (İş Gücü) eklenir; Meta satırı
   doluysa Meta kreatif kayıtları (ip_meta_kr) iş yüküne ayrıca sayılmaz. Bölüme hiç veri girilmemişse prompt, iş yükü ve uyarılar
   değişmez (crUsed). Metinlerde sabit menü numarası yok. */
const CRF=["video","image","carousel","copy"],CRL={video:"video",image:"tek görsel",carousel:"carousel",copy:"metin varyasyonu"};
const CRWK={"2w":2,"4w":4,"8w":8,monthly:52/12,quarterly:13},CRRL={"2w":"2 haftada bir","4w":"4 haftada bir","8w":"8 haftada bir",monthly:"ayda bir",quarterly:"üç ayda bir",none:"yenilenmez"};
const CRDEF={video:[240,["video","producer","designer"]],image:[45,["designer"]],carousel:[90,["designer"]],copy:[10,["copywriter","ads"]]};
const CREX={internal:"iç ekip",agency:"ajans",freelancer:"serbest çalışan",ai:"yapay zekâ destekli + iç onay"};
const CRKD={stock:"Stok görsel / video",music:"Müzik / ses",person:"Kişi izni",creator:"İçerik üreticisi kullanım hakkı",ai_tool:"Yapay zekâ aracı lisansı",font:"Yazı tipi lisansı",other:"Diğer"};
const CRAD=new Set(["google_ads","meta_ads","linkedin_ads","tiktok_ads","microsoft_ads","marketplace_ads","other_ads","awareness"]);
function crUsed(){if(!active())return false;const ne=v=>Array.isArray(v)?v.length>0:v&&typeof v==="object"?Object.values(v).some(r=>r&&typeof r==="object"&&Object.values(r).some(x=>x!==""&&x!=null)):false;
 return ["vp_cr_need","vp_cr_makers","vp_cr_ai","vp_cr_rules","vp_cr_archive","vp_cr_rights"].some(id=>on(id)&&ne(state[id]))}
const crOn=()=>crUsed()&&on("vp_cr_need");
function crWeeks(){let P=window.BL&&typeof BL.period==="function"?BL.period():null;if(P&&DRE0.test(P[0]||"")&&DRE0.test(P[1]||"")){let d=(new Date(P[1])-new Date(P[0]))/864e5+1;if(d>0)return d/7}return 52}
function crRef(ch,v){if(v&&v!=="channel")return{per:v==="none"?0:CRWK[v]||13,l:CRRL[v]||v};
 if(ch==="meta_ads"){let m=on("vp_meta_refresh")?state.vp_meta_refresh:"";return CRWK[m]?{per:CRWK[m],l:CRRL[m]+" (Meta kararı)"}:{per:4,l:"4 haftada bir (Meta kararı verilmedi)",miss:"vp_meta_refresh"}}
 if(ch==="google_ads"){let g=on("vp_g_refresh")?state.vp_g_refresh:"";return g==="on_change"?{per:0,l:"yalnız teklif / sayfa değişince (Google kararı)"}:CRWK[g]?{per:CRWK[g],l:CRRL[g]+" (Google kararı)"}:{per:13,l:"üç ayda bir (Google kararı verilmedi)",miss:"vp_g_refresh"}}
 return v==="channel"?{per:13,l:"üç ayda bir (bu kanalda kanal kararı yok)",miss:"self"}:{per:13,l:"üç ayda bir (varsayılan)"}}
function crRows(){let f=FI.vp_cr_need;if(!f||!on("vp_cr_need"))return[];let M=obj(state.vp_cr_need),wk=crWeeks();
 return (f.rows||[]).filter(x=>has("vp_channels",x.id)).map(x=>{let r=obj(M[x.id]),sets=num2(r.sets),n={},u={},ref=crRef(x.id,r.refresh||""),cyc=ref.per>0?Math.max(1,Math.ceil(wk/ref.per-0.1)):1;
  CRF.forEach(k=>{n[k]=num2(r[k])||0;u[k]=sets>0?Math.round(sets*n[k]*cyc):0});
  return{id:x.id,l:x.label,sets,n,u,ref,cyc,any:CRF.some(k=>n[k]>0),filled:sets>0&&CRF.some(k=>n[k]>0),touched:Object.values(r).some(v=>v!==""&&v!=null)}})}
const crHas=ch=>crOn()&&crRows().some(x=>x.id===ch&&x.filled);
function crTot(){let T={video:0,image:0,carousel:0,copy:0};crRows().filter(x=>x.filled).forEach(x=>CRF.forEach(k=>T[k]+=x.u[k]));return T}
function crMaker(k){let r=obj(obj(state.vp_cr_makers)[k]);let on_=on("vp_cr_makers");return{ex:on_?r.exec||"":"",who:on_?txt(r.who):"",min:(on_?num2(r.min):null)||CRDEF[k][0],days:on_?num2(r.days):null}}
function crInternal(k){let e=crMaker(k).ex;return !e||e==="internal"||e==="ai"}
function crLoad(add){if(!crOn())return;let T=crTot();CRF.forEach(k=>{if(!(T[k]>0)||!crInternal(k))return;let m=crMaker(k);add("creative","kr_"+k,m.min,CRDEF[k][1],"reklam "+CRL[k]+" (Kreatif Üretim Planı)",T[k])})}
function crLine(x){let p=CRF.filter(k=>x.n[k]>0).map(k=>x.n[k]+" "+CRL[k]).join(", ");return x.l+": "+(x.sets>0?f0(x.sets)+" set":"set sayısı yok")+(p?" × ("+p+")":"")+", "+x.ref.l+(x.filled?" → ~"+CRF.filter(k=>x.u[k]>0).map(k=>f0(x.u[k])+" "+CRL[k]).join(", "):"")}
function crExtTxt(){let T=crTot(),L=CRF.filter(k=>T[k]>0&&!crInternal(k)).map(k=>"~"+f0(T[k])+" "+CRL[k]+" ("+CREX[crMaker(k).ex]+")");return L.length?"Dış kaynak üretimi (İş Gücü kapasitesine sayılmaz): "+L.join(", ")+".":""}
function crCtx(){if(!crOn())return "";let R0=crRows().filter(x=>x.touched);if(!R0.length)return "";return "Kreatif ihtiyacı (plan dönemi, ~"+f0(Math.round(crWeeks()))+" hafta): "+R0.map(crLine).join("; ")+"."}
function crDueDays(){let d=on("vp_cr_due")?num2(state.vp_cr_due):null;return d!=null?d:7}
function crPromos(){if(typeof promoRows!=="function")return[];return promoRows().filter(r=>PRE.test(r.start||"")&&(!Array.isArray(r.channels)||!r.channels.length||r.channels.some(v=>v==="google_ads"||v==="meta_ads"||v==="other")))}
function crDue(){let dd=crDueDays();return crPromos().sort((a,b)=>a.start.localeCompare(b.start)).map(r=>{let ld=promoLead(r);return{r,n:txt(r.name),ps:dMinus(r.start,ld),due:dMinus(r.start,dd),win:ld-dd,ld}})}
function crDueTxt(){let L=crDue();return L.length?"Kampanya kreatifleri: "+L.map(x=>`${x.n} — üretim ${pdt(x.ps)}–${pdt(x.due)}, teslim ${pdt(x.due)}, yayın ${pdt(x.r.start)}`).join("; ")+".":""}
function crAiUsed(){return CRF.some(k=>crMaker(k).ex==="ai")||has("mk_visual_source","ai")||(on("mk_video_ai")&&["broll","full"].includes(state.mk_video_ai))}
function crRights(){return recs("vp_cr_rights").filter(r=>txt(r.name)&&r.status!=="retired")}
function crAlertDays(){let d=has("vp_cr_archive","expiry_alert")&&on("vp_cr_alert")?num2(state.vp_cr_alert):null;return d!=null?d:30}
function crSoon(){let td=today(),lim=dMinus(td,-crAlertDays());return crRights().filter(r=>PRE.test(r.end||"")&&r.end>=td&&r.end<=lim)}
function crAdsTxt(){if(!crOn())return "";let L=[crCtx(),crExtTxt(),R("vp_cr_makers"),R("vp_cr_ai"),R("vp_cr_due"),crDueTxt(),R("vp_cr_rules"),R("vp_cr_archive")].filter(Boolean);
 return "Kreatif üretim planı: "+L.join(" ")+" reklam-plani.md'ye “Kreatif üretim takvimi” tablosu ekle: Hafta | Kanal | Kampanya / reklam seti | Kreatif türü | Adet | Üreten | Brief tarihi | Teslim tarihi | Yayın / yenileme tarihi | Kreatif kimliği. Yenilemeleri kanalın yenileme sıklığına göre plan dönemine yay; kampanya kreatiflerini kampanyanın teslim tarihine göre yaz; ilk setin teslim tarihi kampanyanın ya da reklamın açılışından önce olur."+(crAiUsed()?" Yapay zekâ destekli kreatifler tabloda “YZ” işaretiyle yazılır ve etiket kuralı uygulanır.":"")}
function crRevTxt(){if(!crOn())return "";let s=crSoon();return "Kreatif üretimi: bu ay yenilenen ve önümüzdeki ay yenilenecek kreatifleri, üretim ve teslim tarihleriyle listele; kreatif sonuçlarını kampanya / öğe grubu düzeyinde değerlendir, sıklık artarken tıklama ya da dönüşüm oranı düşen kreatifleri yorgun olarak işaretle ve yerine konacak kreatifi öner"+(s.length?"; önümüzdeki "+f0(crAlertDays())+" gün içinde biten haklar: "+s.map(r=>txt(r.name)+" ("+pdt(r.end)+")").join(", ")+" — uzatılmayacaksa yerine kreatif üretimini takvime al":"")+"."}
function crCal(){if(!crUsed())return[];let o=[];const ID=(d,n)=>(d+"-"+n).toLocaleLowerCase("tr").replace(/[^a-z0-9ğüşıöç]+/g,"-").slice(0,60);
 if(on("vp_cr_due"))crDue().forEach(x=>{if(x.due<x.r.start)o.push({k:"prep",d:x.due,t:"",id:ID(x.r.start,x.n)+"-kreatif",title:"Kreatif teslim: "+x.n,chip:f0(crDueDays())+" gün önce"})});
 crRights().forEach(r=>{if(PRE.test(r.end||""))o.push({k:"prep",d:r.end,t:"",id:ID(r.end,txt(r.name))+"-hak",title:"Hak bitişi: "+txt(r.name),chip:CRKD[r.kind]||"Kreatif hakkı",noics:1})});return o}
{const _pc=promoCal;promoCal=function(){return _pc.apply(this,arguments).concat(crCal())}}
{const _rb7=ruleBase;ruleBase=function(f){let r=_rb7.apply(this,arguments);if(!f||!r||!crOn())return r;
 if(f.id==="vp_cr_need"){let T=crTot(),L=CRF.filter(k=>T[k]>0).map(k=>"~"+f0(T[k])+" "+CRL[k]);if(L.length)r+=" Plan döneminde toplam: "+L.join(", ")+"."}
 if(f.id==="vp_cr_due"){let t=crDueTxt();if(t)r+=" "+t}
 return r}}
function x28Warns(){if(!crOn())return[];let W=[],t="Yıllık plan · Kreatif üretim",R0=crRows(),td=today(),T=crTot();
 R0.forEach(x=>{if(!x.touched)W.push({id:"vp_cr_need",k:"Eksik bilgi",t,m:`${x.l}: kreatif ihtiyacı girilmedi (set sayısı ve set başına kreatif).`});
  else if(!(x.sets>0))W.push({id:"vp_cr_need",k:"Eksik bilgi",t,m:`${x.l}: eş zamanlı reklam seti / grubu sayısı girilmedi.`});
  else if(!x.any)W.push({id:"vp_cr_need",k:"Eksik bilgi",t,m:`${x.l}: set başına kreatif sayısı girilmedi.`});
  if(x.filled&&x.ref.miss)W.push(x.ref.miss==="self"?{id:"vp_cr_need",k:"Eksik bilgi",t,m:`${x.l}: yenileme “kanal kararına göre” seçildi ama bu kanalda yenileme kararı yok; üç ayda bir kabul edildi.`}:{id:"vp_cr_need",flag:x.ref.miss,k:"Eksik bilgi",t,m:`${x.l}: yenileme kanal kararına bağlı ama ${x.ref.miss==="vp_meta_refresh"?"Meta › Kreatif Yenileme Sıklığı":"Google › Reklam Metni Yenileme Sıklığı"} verilmedi; ${x.ref.per} haftada bir kabul edildi.`})});
 CRF.forEach(k=>{if(T[k]>0&&on("vp_cr_makers")&&!crMaker(k).ex)W.push({id:"vp_cr_makers",k:"Eksik bilgi",t,m:`Reklam ${CRL[k]} üretimini kimin yapacağı seçilmedi; iç ekip kabul edildi.`})});
 if(crAiUsed()&&on("vp_cr_ai")){if(!arr("vp_cr_ai").length)W.push({id:"vp_cr_ai",k:"Eksik bilgi",t,m:"Yapay zekâ destekli kreatif üretimi var ama Yapay Zekâ Destekli Kreatif Kuralları seçilmedi."});
  else if(!has("vp_cr_ai","label"))W.push({id:"vp_cr_ai",k:"Uyumsuzluk",t,m:"Yapay zekâ destekli kreatif üretimi var ama etiket kuralı seçilmedi (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 18/8)."})}
 if(has("vp_cr_ai","label")&&on("kt_stock_ai")&&!has("kt_stock_ai","ai_label"))W.push({id:"vp_cr_ai",flag:"kt_stock_ai",k:"Öneri",t,m:"Reklamlarda yapay zekâ etiketi kuralı var ama Kreatif Tasarım › Stok ve Yapay Zekâ Görselleri'nde “Gerçekçi yapay zekâ görseli etiketlenir” seçilmedi."});
 let dd=crDueDays(),mx=Math.max(0,...CRF.filter(k=>T[k]>0).map(k=>crMaker(k).days||0)),mk=CRF.find(k=>T[k]>0&&(crMaker(k).days||0)===mx);
 crDue().forEach(x=>{if(x.win<=0)W.push({id:"vp_cr_due",flag:"vp_promo_list",k:"Uyumsuzluk",t,m:`“${x.n}”: kreatif teslim süresi (${f0(dd)} gün) hazırlık süresinden (${f0(x.ld)} gün) kısa değil; üretim penceresi yok.`});
  else if(mx>x.win)W.push({id:"vp_cr_due",flag:"vp_cr_makers",k:"Uyumsuzluk",t,m:`“${x.n}”: üretim penceresi ${f0(x.win)} gün, ${CRL[mk]} teslim süresi ${f0(mx)} gün; hazırlığı öne alın ya da üreticiyi değiştirin.`});
  if((x.r.status||"planned")==="planned"&&x.r.start>=td&&x.due<td)W.push({id:"vp_cr_due",flag:"vp_promo_list",k:"Öneri",t,m:`“${x.n}” kampanyasının kreatif teslim tarihi (${pdt(x.due)}) geçti ve durum hâlâ “Planlandı”.`})});
 crRights().forEach(r=>{let n=txt(r.name);
  if(!PRE.test(r.end||"")&&["person","creator","music"].includes(r.kind))W.push({id:"vp_cr_rights",k:"Eksik bilgi",t,m:`“${n}” (${CRKD[r.kind]}) için bitiş tarihi girilmedi; süresiz değilse ekleyin.`});
  else if(PRE.test(r.end||"")&&r.end<td&&(r.status||"active")==="active")W.push({id:"vp_cr_rights",k:"Uyumsuzluk",t,m:`“${n}” hakkının süresi ${pdt(r.end)}'de doldu ama durum “Kullanımda”: kreatifi bütün kanallardan kaldırın ya da hakkı uzatın.`})});
 crSoon().forEach(r=>W.push({id:"vp_cr_rights",k:"Öneri",t,m:`“${txt(r.name)}” hakkı ${pdt(r.end)}'de bitiyor (${f0(crAlertDays())} günlük uyarı süresi içinde).`}));
 if(has("vp_cr_rules","approval")&&FI.kt_approval&&!state.kt_approval)W.push({id:"vp_cr_rules",flag:"kt_approval",k:"Öneri",t,m:"Kreatifler onay akışına göre onaylanacak ama Kreatif Tasarım › Kreatif Onay Akışı seçilmedi."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(x28Warns);
window.VP={warns,ctx,sum,md,stageMd,stages,issues,fname,imp,poolImp,pst,pRule,load,ovWarns,awWarns,mixSync,awStage,awPeriodImp,awTrackImp,evImp,awDash,x6Warns,vals,valTxt,beTxt,perfImp,perfSum,perfTxt,planDash,updSet,roasWarns,roasHint,x7Warns,pageSet,offTxt,x8Warns,scenImp,regTxt,scenPick,x9Warns,awFillTargets,awTrackTxt,x10Warns,xBudTxt,acosTxt,rlTgtTxt,rlImp,rlReviewTxt,x11Warns,liftImp,lpPageImp,lpTestImp,liftAdsTxt,lpAdsTxt,x12Warns,capTot,capTxt,ltvAdsTxt,capAdsTxt,vBasis,x13Warns,cutDefault,totBud,cutAdsTxt,govCur,govImp,govRevTxt,x14Warns,inflK,inflCtx,prodTxt,prodBE,x15Warns,privTxt,offRows,offBudTxt,x16Warns,promoRows,promoCalc,promoTxt,promoMarginTxt,promoImp,promoNext,promoCal,x17Warns,x18Warns,x19Warns,gRefRevTxt,x20Warns,paidOrgAdsTxt,poRank,execMd,sumStage,sumParts,x21Warns,msgContentTxt,x22Warns,gbpContentTxt,x23Warns,x24Warns,x25Warns,x26Warns,x27Warns,x28Warns,crRows,crCtx,crAdsTxt,crRevTxt,crDueTxt,crCal,lgRows,lgCtx,lgReportTxt,cuGoals,cuGoalTxt,cuCtx,cuCollectTxt,prLim,prLimTxt,prCtx,prReportTxt,lkGoals,lkGoalTxt,lkCtx,lkContentTxt,affRows,affLine,affBud,affCtx,affAdsTxt,ownRows,ownCtx,riskLim,riskLimTxt,riskCtx,riskImp,riskPlanTxt,rel:id=>(VR[id]||[]).map(x=>x[0])};
})();
