/* Kararlara göre MCP önerisi (2026-12-01, kullanıcı isteği: "kararlarda seçim yaptığımda MCP'ler otomatik mi işaretlenecek?" →
   "öneri yolunu yap"). Kararlar MCP'yi KENDİLİĞİNDEN İŞARETLEMEZ; yalnız önerir, ekleme her zaman kullanıcının tıklamasıyla (mcSet).
   - MR: [karar kimliği, eşleşen değerler ("*" = herhangi bir değer), [MCP katalog kimlikleri]]. Görünür (shown + navF) ve verilmiş
     (isset) kararlar sayılır. Katalogda olmayan kimlik atlanır (window.mrMissing() listeler).
   - Ayrıca Hizmet Kaydı (svc_registry) satırları: "Kaldırıldı" olmayan hizmetin adı bir MCP'nin adıyla başlıyorsa (ör. "Google Analytics 4"
     → Google Analytics) — yalnız Türkçe rehberli MCP'ler ve MR'deki MCP'ler (gürültü olmasın diye).
   - Kararın altında (sorumlu ajan satırından sonra) "Bu seçim için önerilen MCP" notu; MCP Bağlantıları sekmesinin başında
     "Kararlarınıza uygun MCP'ler" şeridi (neden, Projeye ekle, Gizle, hepsini ekle, gizlenenleri geri getir).
   - Gizlenen öneriler state.mcpRecOff {mcp kimliği: 1} (yalnız gizleme varken; JSON'da Proje Kararları parçası). Başka bir state yazılmaz:
     kurallar, Claude promptu, talimat dosyası ve .mcp.json yalnız kullanıcı "Projeye ekle" deyince (mcSet) değişir. */
(function(){
if(window.MR_CORE)return;window.MR_CORE=1;
const MR=[
 ["dns_provider",["Cloudflare"],["cloudflare"]],
 ["deploy_platform",["Cloudflare"],["cloudflare"]],["deploy_platform",["Vercel"],["vercel"]],["deploy_platform",["AWS"],["aws-knowledge"]],
 ["runtime",["Cloudflare Workers"],["cloudflare"]],
 ["cdn_provider",["Cloudflare"],["cloudflare"]],["cdn_provider",["Vercel"],["vercel"]],["cdn_provider",["Netlify"],["netlify"]],
 ["cf_r2",["R2"],["cloudflare"]],["cf_products","*",["cloudflare"]],
 ["custom_domain_provider",["cloudflare_for_saas"],["cloudflare"]],["custom_domain_provider",["vercel_domains"],["vercel"]],
 ["staff_gateway",["cloudflare_access"],["cloudflare"]],["turnstile_security",["Cloudflare Turnstile"],["cloudflare"]],
 ["auth_provider",["Cloudflare Access"],["cloudflare"]],["auth_provider",["Firebase Auth"],["firebase"]],["auth_provider",["Supabase Auth"],["supabase"]],
 ["db_engine",["Cloudflare D1"],["cloudflare"]],["db_engine",["MongoDB"],["mongodb"]],["db_engine",["Firestore"],["firebase"]],
 ["ai_provider",["workers_ai"],["cloudflare"]],["kms_provider",["cf_secrets_only"],["cloudflare"]],
 ["scm_provider",["GitHub"],["github"]],["scm_provider",["GitLab"],["gitlab"]],
 ["ci_provider",["GitHub Actions"],["github"]],["ci_provider",["GitLab CI"],["gitlab"]],["ci_provider",["Cloudflare Native"],["cloudflare"]],["ci_provider",["Vercel Native"],["vercel"]],
 ["tests",["E2E","Visual Regression","Accessibility"],["playwright"]],["lighthouse",[true],["chrome-devtools"]],["api_features",["OpenAPI"],["postman"]],
 ["error_tracking_tool",["sentry"],["sentry"]],["error_tracking_tool",["datadog"],["datadog"]],["error_tracking_tool",["crashlytics"],["firebase"]],["error_tracking_tool",["workers_observability"],["cloudflare"]],
 ["uptime_tool",["better_stack"],["betterstack"]],["uptime_tool",["cloudflare_health_checks"],["cloudflare"]],["uptime_tool",["datadog_synthetics"],["datadog"]],
 ["feature_flag_tool",["growthbook"],["growthbook"]],["mail_provider",["Resend"],["resend"]],["cms_mode",["WordPress"],["wordpress"]],
 ["design_tools",["figma"],["figma"]],["design_tools",["v0"],["v0"]],["brand_deliverables",["Figma"],["figma"]],
 ["mk_source_file",["figma"],["figma"]],["mk_source_file",["canva"],["canva"]],["mk_source_file",["adobe"],["adobe-creativity"]],
 ["mk_flyer_source",["figma"],["figma"]],["mk_flyer_source",["canva"],["canva"]],
 ["kt_tool",["figma","mixed"],["figma"]],["kt_tool",["canva","mixed"],["canva"]],["kt_tool",["adobe"],["adobe-creativity"]],
 ["analytics_tool",["GA4"],["google-analytics"]],["analytics_tool",["Cloudflare Analytics"],["cloudflare"]],["analytics_tool",["Microsoft Clarity"],["microsoft-clarity"]],
 ["gg_services",["ga4"],["google-analytics"]],["gg_services",["ads"],["google-ads"]],
 ["gg_gc_uses",["bigquery"],["bigquery"]],["gg_ga4_links",["bigquery"],["bigquery"]],["gg_ds_sources",["bigquery"],["bigquery"]],
 ["mk_ads_channels",["google"],["google-ads"]],["mk_ads_channels",["tiktok"],["tiktok-for-business"]],["si_mp_active",["amazon"],["amazon-selling-partner"]],
 ["mk_st_tools",["ahrefs","awt"],["ahrefs"]],["mk_st_tools",["semrush"],["semrush"]],["mk_st_tools",["similarweb"],["similarweb"]],["mk_st_tools",["ubersuggest"],["ubersuggest-by-neil-patel"]],
["vp_sources",["ga4"],["google-analytics"]],
["vp_sources",["gads","kwplanner"],["google-ads"]],
["vp_sources",["semrush"],["semrush"]],
["vp_sources",["ahrefs"],["ahrefs"]],
["vp_aw_platforms",["youtube","demand_gen"],["google-ads"]],
["vp_aw_platforms",["tiktok"],["tiktok-for-business"]],
["vp_aw_metrics",["brand_search","direct"],["google-analytics"]],
["vp_aw_metrics",["share_of_search"],["semrush","similarweb"]],
["vp_aw_metrics",["mentions"],["pending-brand24","meltwater"]],
["mk_listen_tools",["brand24"],["pending-brand24"]],
["mk_listen_tools",["meltwater"],["meltwater"]],
["vp_aw_pr",["releases","expert","data_story"],["meltwater"]],
["vp_aw_creative","*",["canva"]],
["vp_sources",["ai_vis"],["peec-ai","profound"]],
["vp_tt_plan","*",["tiktok-for-business"]],
 ["mk_st_mcp",["ahrefs_mcp"],["ahrefs"]],["mk_st_mcp",["semrush_mcp"],["semrush"]],["mk_st_mcp",["similarweb_mcp"],["similarweb"]],
 ["au_access",["ga4"],["google-analytics"]],
 ["mk_prospect_tools",["apollo"],["apollo"]],["mk_prospect_tools",["zoominfo"],["zoominfo"]],["mk_prospect_tools",["lusha"],["lusha"]],["mk_prospect_tools",["crunchbase"],["crunchbase-mcp"]],
 ["si_signal_sources",["crunchbase"],["crunchbase-mcp"]],["si_signal_sources",["traffic"],["similarweb"]],
 ["crm_sync",["hubspot"],["hubspot"]],["crm_sync",["salesforce"],["salesforce"]],["crm_sync",["pipedrive"],["pipedrive-mcp"]],["crm_sync",["zoho"],["zoho-crm"]],
 ["sub_provider",["stripe"],["stripe"]],
 ["cs_video",["meet"],["google-calendar"]],["cs_video",["zoom"],["zoom-for-claude"]],["cs_video",["teams"],["microsoft-365"]],
 ["ml_esp",["brevo"],["brevo"]],["ml_esp",["mailchimp"],["intuit-mailchimp"]],
 ["mk_mail_tool",["mailchimp"],["intuit-mailchimp"]],["mk_mail_tool",["brevo"],["brevo"]],["mk_mail_tool",["hubspot"],["hubspot"]],["mk_mail_tool",["klaviyo"],["klaviyo"]],
 ["mo_engine",["hubspot"],["hubspot"]],["mo_engine",["brevo"],["brevo"]],["mo_engine",["klaviyo"],["klaviyo"]],["mo_engine",["customerio"],["customer-io"]],["mo_engine",["n8n"],["n8n"]],
 ["nt_channels",["team_chat"],["slack"]],["approval_channels",["chat"],["slack"]],
 ["yz_cg_verify",["shopify"],["shopify"]],["yz_shop_channels",["shopify"],["shopify"]],
 ["yz_services",["monitoring"],["peec-ai","profound","ahrefs"]],["yz_monitor_set",["prompt_tests","quarterly"],["peec-ai","profound","ahrefs"]],
 ["gg_ds_sources",["ga4"],["google-analytics"]],["gg_ds_sources",["ads"],["google-ads"]],["gg_verify",["tag_assistant","ga4_realtime","cross_browser"],["chrome-devtools"]],["mt_verify",["consent_test","test_events","pixel_helper","devices"],["chrome-devtools"]],
 ["mk_st_primary",["ahrefs"],["ahrefs"]],["mk_st_primary",["semrush"],["semrush"]],["mk_st_integrations",["ga4"],["google-analytics"]],["mk_st_ai_vis",["brandradar"],["ahrefs"]],["mk_st_ai_vis",["semrushai"],["semrush"]],
 ["mk_comp_method",["tool"],["semrush","similarweb"]],["mk_measure_scope",["gads"],["google-ads"]],
 ["auth_provider",["Clerk"],["clerk"]],["auth_provider",["WorkOS"],["workos"]],["pooling",["Cloudflare Hyperdrive"],["cloudflare"]],["cf_next_adapter",["vinext","opennext"],["cloudflare"]],["av_scan_engine",["clamav_containers"],["cloudflare"]],
 ["au_perf_checks",["cwv_field","lab","weight","third","a11y"],["chrome-devtools"]],["au_crawl_checks",["js"],["chrome-devtools"]],["au_off_checks",["backlinks","link_risk","lost"],["ahrefs","semrush"]],["au_rival_checks",["competitors","gap"],["ahrefs","semrush"]],["au_data_checks",["analytics","conversions"],["google-analytics"]],
 ["ip_gads_rec","*",["google-ads"]],["ip_meta_kr","*",["canva"]],["ip_posts","*",["canva"]],["ip_events_rec","*",["google-calendar"]],
 ["ip_ms_goals","*",["google-analytics"]],["ip_ms_events","*",["google-analytics"]],["ip_ms_reports","*",["google-analytics"]]
];
const BY_F={};MR.forEach(r=>(BY_F[r[0]]=BY_F[r[0]]||[]).push(r));
const has=id=>typeof MC_BY==="object"&&!!MC_BY[id];
window.MR_RULES=MR;
window.mrMissing=()=>[...new Set(MR.flatMap(r=>r[2]))].filter(id=>!has(id));
const cl=s=>String(s??"").replace(/\s*\(önerilen\)/g,"");
const off=()=>{let o=state.mcpRecOff;return o&&typeof o==="object"&&!Array.isArray(o)?o:{}};
function vals(f){let v=state[f.id];if(f.type==="boolean")return v===true?[true]:[];return Array.isArray(v)?v:(v==null||v===""?[]:[v])}
function live(f){if(!f||(typeof navF==="function"&&!navF(f)))return false;try{return shown(f)&&isset(f)}catch(e){return false}}
function num(f){return (window.NAV_NUM&&NAV_NUM.fld&&NAV_NUM.fld[f.id])||""}
function path(f){let s=SI[f.section],n=num(f);return (n?n+" ":"")+(s?s.name+" › ":"")+f.label}
/* Bir kararın önerdiği MCP'ler: [{id, labs:[seçim etiketleri]}] */
/* Kayıt alanları (13. İçerik Planlama, 2026-12-02): değerleri başka state anahtarında tutulabildiği için "*" kuralı, alan verilmişse (isset) eşleşir; etiketi "kayıt girildi". */
const RECV={};
function fieldHits(f){let R=BY_F[f.id];if(!R||!live(f))return [];let V=f.type==="records"?[RECV]:vals(f),m=new Map();
 R.forEach(r=>{let M=V.filter(v=>r[1]==="*"||(v!==RECV&&r[1].includes(v)));if(!M.length)return;
  r[2].forEach(id=>{if(!has(id))return;let a=m.get(id)||[];M.forEach(v=>{let l=v===RECV?"kayıt girildi":v===true?"Evet":cl(lab(f,v));if(!a.includes(l))a.push(l)});m.set(id,a)})});
 return [...m].map(([id,labs])=>({id,labs}))}
/* Hizmet Kaydı: ad bir MCP adıyla başlıyorsa */
let NM=null;function names(){if(NM)return NM;let T=new Set(MR.flatMap(r=>r[2]));NM=(typeof MCI==="object"?MCI:[]).filter(x=>x.guide||T.has(x.id)).map(x=>[x.id,norm(String(x.name).replace(/\(.*?\)/g,"").trim())]).filter(x=>x[1].length>=4);return NM}
function svcHits(){let f=FI.svc_registry,out=[];if(!f||!live(f)||!window.FT||typeof FT.rxRows!=="function")return out;let rows=[];try{rows=FT.rxRows(f)}catch(e){return out}
 rows.forEach(r=>{if(!r||r.status==="removed")return;let n=norm(String(r.name||"").trim());if(!n)return;
  names().forEach(([id,m])=>{if(n===m||n.startsWith(m+" ")||n.startsWith(m+"-")||n.startsWith(m+".")||n.startsWith(m+"("))out.push({id,src:path(f)+" › "+String(r.name).trim()})})});
 return out}
/* Bütün öneriler: [{x (mcGet), src:[metin], fids:[karar kimliği], hidden}] */
function mrList(){let m=new Map(),add=(id,src,fid)=>{let o=m.get(id)||{id,src:[],fids:[]};if(!o.src.includes(src))o.src.push(src);if(fid&&!o.fids.includes(fid))o.fids.push(fid);m.set(id,o)};
 Object.keys(BY_F).forEach(fid=>{let f=FI[fid];if(!f)return;fieldHits(f).forEach(h=>add(h.id,path(f)+": "+h.labs.join(", "),fid))});
 svcHits().forEach(h=>add(h.id,h.src,"svc_registry"));
 let O=off();return [...m.values()].map(o=>Object.assign(o,{x:mcGet(o.id),hidden:!!O[o.id]})).filter(o=>o.x)}
window.mrList=mrList;
/* Kurulum talimatlarında MCP önerisi: 7.9 Yapay Zekâ (2026-12-01, kullanıcı isteği: "yapay zekâ kurulum talimatını da MCP önerisine ekle")
   ve 5.11 Google, 6.9 Meta (aynı gün: "google ve meta talimatlarında mcp önerisi ekle"). "## Bağlam"dan önce "## Önerilen MCP bağlantıları":
   o menünün kararlarından (yz_ / gg_ / mt_) gelen ya da o servise ait (Google: google-analytics, google-ads, bigquery) gizlenmemiş öneriler —
   açıklama, öneren karar, durum (projede seçili / önerildi); kural: yalnız okuma ve rapor, projede olmayan bağlantı sorulmadan kurulmaz.
   Katalogda karşılığı olmayan servisler için not (Google: Tag Manager, Search Console, Merchant Center, İşletme Profili; Meta: hiçbiri).
   Öneri ve not yoksa talimat değişmez. */
const TM={yzSetupMd:{re:/^yz_/,ids:[],intro:"Yapay zekâ görünürlüğünü ölçmek için kararlarınıza uygun bağlantılar."},
 ggSetupMd:{re:/^gg_/,ids:["google-analytics","google-ads","bigquery"],intro:"Google servislerinin verisini okumak ve etiket kurulumunu doğrulamak için kararlarınıza uygun bağlantılar.",
  none:()=>{let sv=state.gg_services||[],N={gtm:"Tag Manager",gsc:"Search Console",merchant:"Merchant Center",gbp:"İşletme Profili"},L=Object.keys(N).filter(k=>sv.includes(k)).map(k=>N[k]);return L.length?"Cortex'in MCP kataloğunda (Anthropic bağlayıcı dizini) "+L.join(", ")+" için bağlantı yok; bu servislerin ayarları panelden yapılır ve doğrulama adımlarıyla kontrol edilir.":""}},
 mtSetupMd:{re:/^mt_/,ids:[],intro:"Meta kurulumunu doğrulamak için kararlarınıza uygun bağlantılar.",
  none:()=>(state.mt_services||[]).length?"Cortex'in MCP kataloğunda (Anthropic bağlayıcı dizini) Meta servisleri (Facebook Sayfası, Instagram, WhatsApp, Meta Pikseli, reklam hesabı, katalog) için bağlantı yok; bu ayarlar Meta panellerinden yapılır.":""}};
Object.entries(TM).forEach(([fn,C])=>{let o=window[fn];if(typeof o!=="function")return;window[fn]=function(){let md=o.apply(this,arguments);try{
 let L=mrList().filter(r=>!r.hidden&&(r.fids.some(f=>C.re.test(f))||C.ids.includes(r.id)));let nn=C.none?C.none():"";if(!L.length&&!nn)return md;
 let ln=L.map(r=>{let x=r.x,cfg=typeof mcCfg==="function"&&mcCfg(x);
  return "- **"+x.name+"** — "+(x.desc||"")+" Öneren karar: "+r.src.join("; ")+". Durum: "+(x.on?(cfg?"projede seçili; proje kökündeki `.mcp.json`'da `"+x.id+"`":"projede seçili; Claude hesabına bağlayıcı olarak eklenir"):"önerildi, projeye eklenmedi — kullanıcı onaylarsa MCP Bağlantıları'ndan eklenir")+"."}).join("\n");
 let b="## Önerilen MCP bağlantıları\n"+(L.length?C.intro+" Yalnız okuma ve rapor için kullanılır; hesap bağlama, ücretli plan ve veri paylaşımı kullanıcı onayıyla yapılır. Projeye eklenmemiş bağlantıyı kendiliğinden kurma, önce kullanıcıya sor.\n\n"+ln+"\n":"")+(nn?(L.length?"\n":"")+nn+"\n":"");
 let k=md.indexOf("\n## Bağlam");if(k<0)k=md.indexOf("\n## ");return k<0?md.replace(/\s*$/,"")+"\n\n"+b:md.slice(0,k)+"\n"+b+md.slice(k)}catch(e){return md}}});
const q=v=>E(JSON.stringify(v));
const tyName=x=>{try{return mcType(x.conn.type)[1]}catch(e){return ""}};
const risk=x=>x.guide&&x.guide.risk?`<span class="mcRisk ${E(x.guide.risk)}">Risk: ${E(MC_RISK[x.guide.risk]||x.guide.risk)}</span>`:"";
window.mrGo=function(id){if(typeof showPage==="function")showPage("agents");mcOpen(id)};
function after(){if(typeof renderRules==="function")renderRules();deco(document)}
window.mrAdd=function(ids){if(!requireProject())return;let L=ids.filter(id=>has(id)&&!(mcGet(id)||{}).on);if(!L.length)return;mcSet(L,true);after()};
window.mrHide=function(id){if(!requireProject())return;let o=Object.assign({},off());o[id]=1;state.mcpRecOff=o;save();renderAgents();after()};
window.mrUnhide=function(){if(!requireProject())return;delete state.mcpRecOff;save();renderAgents();after()};
/* Karar notu */
function noteHtml(f){let O=off(),H=fieldHits(f).filter(h=>!O[h.id]);if(!H.length)return "";
 return `<div class="mrNote" data-mrnote="${E(f.id)}"><span class="mrIco" aria-hidden="true">⇄</span><div class="mrBody"><b>Bu seçim için önerilen MCP</b> <span class="mrSub">kendiliğinden eklenmez</span><ul class="mrChips">${H.map(h=>{let x=mcGet(h.id);return `<li><button type="button" class="linkBtn mrName" onclick="mrGo(${q(x.id)})" title="MCP ayrıntısı">${E(x.name)}</button><span class="mrTy">${E(tyName(x))}</span>${x.on?`<span class="mrOn">✓ Projede</span>`:`<button type="button" class="mrAddBtn" onclick="mrAdd(${q([x.id])})">Projeye ekle</button>`}</li>`}).join("")}</ul></div></div>`}
function deco(root){(root||document).querySelectorAll('.field[data-field-id]').forEach(el=>{let id=el.dataset.fieldId;if(!BY_F[id])return;let f=FI[id];
 el.querySelectorAll('.mrNote').forEach(n=>n.remove());if(!f)return;let h=noteHtml(f);if(!h)return;
 let a=el.querySelector('.fAgents');if(a){a.insertAdjacentHTML("afterend",h);return}let o=el.querySelector('.options');if(o){o.insertAdjacentHTML("afterend",h);return}
 let r=el.querySelector('.rule');if(r)r.insertAdjacentHTML("beforebegin",h);else el.insertAdjacentHTML("beforeend",h)})}
window.mrDeco=deco;
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{deco(document)}catch(e){console.error(e)}return r};
if(typeof refreshField==="function"){const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{let el=document.querySelector('.field[data-field-id="'+id+'"]');if(el)deco(el.parentNode)}catch(e){console.error(e)}return r}}
/* MCP Bağlantıları sekmesindeki şerit */
function stripHtml(){let L=mrList(),S=L.filter(o=>!o.hidden),H=L.length-S.length;if(!S.length&&!H)return "";
 S.sort((a,b)=>(a.x.on-b.x.on)||b.src.length-a.src.length||a.x.name.localeCompare(b.x.name,"tr"));
 let todo=S.filter(o=>!o.x.on).map(o=>o.id);
 return `<section class="mrBox" aria-labelledby="mrH"><div class="mrHead"><h3 id="mrH">Kararlarınıza uygun MCP'ler <span>${S.length}</span></h3>
<p>Bu liste verdiğiniz kararlardan ve Hizmet Kaydı'ndan türetilir; hiçbir MCP kendiliğinden projeye eklenmez. Eklediğiniz MCP'ler Proje Kuralları'na, Claude promptuna, ajan dosyalarına ve <code>.mcp.json</code>'a girer. Eklemeden önce ayrıntıdaki risk ve bağlantı notlarını okuyun.</p></div>
${S.length?`<ul class="mrList">${S.map(o=>{let x=o.x,more=o.src.length-3;return `<li class="mrItem${x.on?" on":""}"><div class="mrMain"><button type="button" class="mcName" onclick="mcOpen(${q(x.id)})">${E(x.name)}</button><span class="mrVend">${E(x.vendor||"")}${tyName(x)?" · "+E(tyName(x)):""}</span>${risk(x)}</div>
<p class="mrWhy"><b>Neden:</b> ${o.src.slice(0,3).map(E).join("; ")}${more>0?` <span class="mrMore">+${more} karar daha</span>`:""}</p>
<div class="mrActs">${x.on?`<span class="mrOn">✓ Projede</span>`:`<button type="button" class="btn mrAddBtn" onclick="mrAdd(${q([x.id])})">Projeye ekle</button>`}${o.fids[0]&&FI[o.fids[0]]?` <button type="button" class="linkBtn" onclick="goToField(${q(FI[o.fids[0]].section)},${q(o.fids[0])})">Karara git →</button>`:""}${x.on?"":` <button type="button" class="linkBtn mrHideBtn" onclick="mrHide(${q(x.id)})">Gizle</button>`}</div></li>`}).join("")}</ul>`:""}
<div class="mrFoot">${todo.length>1?`<button type="button" class="btn" onclick="mrAdd(${q(todo)})">Önerilenlerin hepsini projeye ekle (${todo.length})</button>`:""}${H?`<span class="mrHid">Gizlenen öneriler: ${H} <button type="button" class="linkBtn" onclick="mrUnhide()">Geri getir</button></span>`:""}</div></section>`}
window.mrStripHtml=stripHtml;
/* SEO Denetimi ve pazarlama promptlarında MCP (2026-12-01, kullanıcı isteği: MCP'nin geçmediği çıktılara eklenmesi — "ikisini de yap"):
   auPrompt'ta "BAŞLAMADAN ÖNCE"den, mkMarketingPrompt'ta "TALİMAT"tan önce "MCP BAĞLANTILARI": o alanın kararlarından gelen gizlenmemiş
   öneriler (SEO Denetimi: denetim kararları + SEO Araçları (mk_st_) + SEO araçlarının MCP'leri; pazarlama: pazarlama + içerik planlama),
   durum (projede seçili / önerildi) ve kural: yalnız okuma ve rapor; projede olmayan bağlantı kullanıcıya sorulmadan kurulmaz. Öneri yoksa prompt değişmez. */
const PR_SEO_IDS=["ahrefs","semrush","similarweb","ubersuggest-by-neil-patel","google-analytics","chrome-devtools"];
function prSec(L,intro){if(!L.length)return "";return "MCP BAĞLANTILARI\n"+intro+" Yalnız okuma ve rapor için kullanılır; hesap bağlama, ücretli plan ve veri paylaşımı kullanıcı onayıyla yapılır. Projeye eklenmemiş bağlantıyı kendiliğinden kurma, önce kullanıcıya sor; bağlantı yoksa veriyi kullanıcıdan iste.\n"+
 L.map(r=>{let x=r.x;return "- "+x.name+" — "+(x.desc||"")+" Öneren karar: "+r.src.slice(0,3).join("; ")+". Durum: "+(x.on?"projede seçili":"önerildi, projeye eklenmedi")+"."}).join("\n")+"\n\n"}
function areaOf(fid){let f=FI[fid],s=f&&SI[f.section];return s?KIND(s):""}
[["auPrompt","\nBAŞLAMADAN ÖNCE",r=>r.fids.some(f=>areaOf(f)==="audit"||/^(mk_st_|au_)/.test(f))||PR_SEO_IDS.includes(r.id),"Denetimde veriyi doğrudan okumak için kararlarınıza uygun bağlantılar."],
 ["mkMarketingPrompt","\nTALİMAT",r=>r.fids.some(f=>{let a=areaOf(f);return a==="marketing"||a==="plan"||a==="creative"||a==="rivals"||a==="sales"||a==="linkedin"||a==="dataplan"||a==="report"}),"Pazarlama ve içerik işlerinde kullanılabilecek, kararlarınıza uygun bağlantılar."]].forEach(([fn,anchor,flt,intro])=>{
 let o=window[fn];if(typeof o!=="function")return;window[fn]=function(){let t=o.apply(this,arguments);try{let b=prSec(mrList().filter(r=>!r.hidden&&flt(r)),intro);if(!b)return t;let k=t.indexOf(anchor);return k<0?t.replace(/\s*$/,"")+"\n\n"+b.replace(/\n+$/,""):t.slice(0,k)+"\n"+b.replace(/\n+$/,"")+t.slice(k)}catch(e){return t}}});
/* Dışa Aktar sayfası (2026-12-01, kullanıcı isteği: "dışa aktar sayfasına da MCP önerisi ekle"): seçili paketin kartında
   "Bu paket için önerilen MCP bağlantıları" — paketin kapsamındaki kararlardan gelen öneriler (Claude Code ve Promptlar: hepsi,
   Pazarlama: pazarlama + içerik planlama, SEO Denetimi, Google (+ google-analytics / google-ads / bigquery), Meta, Yapay Zekâ kendi alanı,
   Claude Design: Tasarım & Arayüz bölümleri; Tam yedekte yok). Projeye ekle / Gizle / Karara git; gizlenenler yazılmaz.
   Ajan tablosundan (.dlxAg) sonra durur. Yalnız görünüm; ekleme kullanıcının tıklamasıyla (mrAdd). */
const DX={claude:a=>a!=="audit",prompts:()=>true,marketing:a=>a==="marketing"||a==="plan"||a==="creative"||a==="rivals"||a==="sales"||a==="linkedin"||a==="dataplan"||a==="report",audit:a=>a==="audit",google:a=>a==="google",meta:a=>a==="meta",ai:a=>a==="ai"};
const DX_IDS={google:["google-analytics","google-ads","bigquery"]};
function dxList(k){let ok=DX[k],ds=k==="design";if(!ok&&!ds)return null;
 return mrList().filter(o=>!o.hidden&&(o.fids.some(fid=>{let f=FI[fid],s=f&&SI[f.section];if(!s)return false;return ds?((KIND(s)==="project"&&s.group==="Tasarım & Arayüz")||KIND(s)==="creative"):ok(KIND(s))})||(DX_IDS[k]||[]).includes(o.id)))}
function dxHtml(k){let L=dxList(k);if(!L||!L.length)return "";let todo=L.filter(o=>!o.x.on).map(o=>o.id);
 return `<details class="dlxMr mrBox" open data-k="${E(k)}"><summary>Bu paket için önerilen MCP bağlantıları <span class="dlxMrN">${L.length}</span>${todo.length?` <span class="dlxMrT">${todo.length} projeye eklenmedi</span>`:""}</summary>
<p class="dlxMrP">Kararlarınıza göre önerilir; kendiliğinden eklenmez. Projeye eklenenler Claude Code paketindeki <code>.mcp.json</code>'a, kurallara ve talimat dosyasına yazılır.</p>
<ul class="mrList">${L.map(o=>{let x=o.x,f0=o.fids[0]&&FI[o.fids[0]];return `<li class="mrItem${x.on?" on":""}"><div class="mrMain"><button type="button" class="mcName" onclick="mrGo(${q(x.id)})">${E(x.name)}</button><span class="mrVend">${E(x.vendor||"")}${tyName(x)?" · "+E(tyName(x)):""}</span></div>
<p class="mrWhy"><b>Neden:</b> ${o.src.slice(0,2).map(E).join("; ")}${o.src.length>2?` <span class="mrMore">+${o.src.length-2}</span>`:""}</p>
<div class="mrActs">${x.on?`<span class="mrOn">✓ Projede</span>`:`<button type="button" class="btn mrAddBtn" onclick="mrAdd(${q([x.id])});mrDlx(1)">Projeye ekle</button>`}${f0?` <button type="button" class="linkBtn" onclick="goToField(${q(f0.section)},${q(f0.id)})">Karara git →</button>`:""}${x.on?"":` <button type="button" class="linkBtn mrHideBtn" onclick="mrHide(${q(x.id)});mrDlx(1)">Gizle</button>`}</div></li>`}).join("")}</ul>
${todo.length>1?`<div class="mrFoot"><button type="button" class="btn" onclick="mrAdd(${q(todo)});mrDlx(1)">Hepsini projeye ekle (${todo.length})</button></div>`:""}</details>`}
window.mrDlx=function(force){let pg=document.getElementById("dlxPage");if(!pg)return;let c=pg.querySelector(".dlxCard"),sel=pg.querySelector(".dlxPk.on");if(!c||!sel)return;let k=sel.dataset.p,old=c.querySelector(".dlxMr");
 if(old&&old.dataset.k===k&&!force)return;if(old)old.remove();let h=dxHtml(k);if(!h)return;let at=c.querySelector(".dlxAg")||c.querySelector(".dlxPkMiss")||c.querySelector(".dlxCardH");if(at)at.insertAdjacentHTML("afterend",h)};
(function(){let pg=document.getElementById("dlxPage");if(!pg)return;new MutationObserver(()=>{let c=pg.querySelector(".dlxCard"),m=c&&c.querySelector(".dlxMr"),ag=c&&c.querySelector(".dlxAg");
 if(m&&ag&&ag.compareDocumentPosition(m)&Node.DOCUMENT_POSITION_PRECEDING)ag.after(m);window.mrDlx()}).observe(pg,{childList:true,subtree:true})})();
const _rm=renderMcp;renderMcp=function(){let r=_rm.apply(this,arguments);try{if(AG.kind==="mcp"&&!AG.mcp){let b=document.getElementById("agentsBox")||window.agentsBox,p=b&&b.querySelector(".agLead"),h=stripHtml();if(p&&h)p.insertAdjacentHTML("afterend",h)}}catch(e){console.error(e)}return r};
})();

/* Üst şeritte "MCP önerileri" (2026-12-01, kullanıcı isteği: ekran görüntüsündeki işaretli alan — üst şerit, Çelişkiler'in solu —
   "MCP önerileri alanı ekleyelim"). #mrBtn "⇄ MCP önerileri N" (N = projeye eklenmemiş, gizlenmemiş öneri; hepsi projedeyse yeşil ✓;
   öneri yoksa ya da proje hazır değilken gizli) → #mrMenu (Çelişkiler menüsünün grCf* sınıfları): öneri listesi (durum, ad → ayrıntı,
   firma · bağlantı türü, risk, neden, Projeye ekle / Karara git / Gizle), "Önerilenlerin hepsini projeye ekle", gizlenenleri geri getir,
   "Bütün MCP bağlantılarını gör". Kendiliğinden ekleme yok; ekleme mrAdd → mcSet. Yalnız görünüm (gizleme state.mcpRecOff'a yazar). */
(function(){
if(window.MR_HB)return;window.MR_HB=1;
const ok=()=>typeof projectReady!=="function"||projectReady();
const q=v=>E(JSON.stringify(v));
const tyName=x=>{try{return mcType(x.conn.type)[1]}catch(e){return ""}};
function data(){let L=ok()?mrList():[],S=L.filter(o=>!o.hidden);S.sort((a,b)=>(a.x.on-b.x.on)||b.src.length-a.src.length||a.x.name.localeCompare(b.x.name,"tr"));
 return {S,H:L.length-S.length,todo:S.filter(o=>!o.x.on).map(o=>o.id)}}
function btn(){let bt=document.getElementById("mrBtn"),acts=document.querySelector("header .actions");if(!acts)return null;
 if(!bt){acts.insertAdjacentHTML("afterbegin",`<button class="btn mrHBtn" id="mrBtn" type="button" hidden aria-haspopup="dialog" aria-expanded="false" aria-controls="mrMenu" onclick="mrToggle()"></button>`);bt=document.getElementById("mrBtn")}
 let nx=document.getElementById("naBtn")||document.getElementById("grCfBtn");if(nx&&nx.parentNode===acts&&bt.nextElementSibling!==nx)acts.insertBefore(bt,nx);return bt}
function menuHtml(D){let {S,H,todo}=D;
 let h=`<div class="grCfHead"><b>MCP önerileri (${S.length})</b><button type="button" class="grCfX" aria-label="Kapat" onclick="mrClose()">✕</button></div>
<p class="mrMIntro">Verdiğiniz kararlardan ve Hizmet Kaydı'ndan türetilir; hiçbir MCP kendiliğinden projeye eklenmez. Eklediğiniz MCP'ler Proje Kuralları'na, Claude promptuna ve <code>.mcp.json</code>'a girer. Eklemeden önce ayrıntıdaki risk ve bağlantı notlarını okuyun.${todo.length>1?` <button type="button" class="linkBtn" onclick="mrAdd(${q(todo)})">Önerilenlerin hepsini projeye ekle (${todo.length})</button>`:""}</p>`;
 if(S.length)h+=`<ol class="grCfList mrMList">${S.map(o=>{let x=o.x,f0=o.fids[0]&&FI[o.fids[0]],r=x.guide&&x.guide.risk;
  return `<li><span class="grCfK mrK${x.on?" on":""}">${x.on?"✓ Projede":"Önerildi"}</span><b><button type="button" class="linkBtn mrMName" onclick="mrClose();mrGo(${q(x.id)})">${E(x.name)}</button> <span class="mrMVend">${E(x.vendor||"")}${tyName(x)?" · "+E(tyName(x)):""}${r?` · Risk: ${E(MC_RISK[r]||r)}`:""}</span></b>
<p>Neden: ${o.src.slice(0,2).map(E).join("; ")}${o.src.length>2?` <span class="mrMore">+${o.src.length-2} karar daha</span>`:""}</p>${x.on?"":`<button type="button" class="linkBtn" onclick="mrAdd(${q([x.id])})">Projeye ekle</button> `}${f0?`<button type="button" class="linkBtn" onclick="mrClose();goToField(${q(f0.section)},${q(f0.id)})">Karara git →</button> `:""}${x.on?"":`<button type="button" class="linkBtn mrMHide" onclick="mrHide(${q(x.id)})">Gizle</button>`}</li>`}).join("")}</ol>`;
 h+=`<div class="mrMFoot">${H?`<span>Gizlenen öneriler: ${H} <button type="button" class="linkBtn" onclick="mrUnhide()">Geri getir</button></span>`:""}<button type="button" class="linkBtn" onclick="mrClose();mrAll()">Bütün MCP bağlantılarını gör →</button></div>`;
 return h}
let T=0;function sync(){T=0;let bt=btn();if(!bt)return;let D=data(),n=D.todo.length,all=D.S.length;bt.hidden=!all&&!D.H;bt.classList.toggle("done",!n&&all>0);
 bt.innerHTML=`⇄ <span class="mrHTxt">MCP önerileri</span> ${n?`<span class="mrHN">${n}</span>`:all?`<span class="mrHOk">✓</span>`:""}`;
 bt.setAttribute("aria-label","MCP önerileri"+(n?" "+n:all?", hepsi projede":""));bt.title=n?n+" MCP önerisi projeye eklenmedi (toplam "+all+" öneri)":all?"Önerilen "+all+" MCP'nin hepsi projede":"Gizlenen MCP önerileri: "+D.H;
 let m=document.getElementById("mrMenu");if(m&&!m.hidden){if(bt.hidden)mrClose();else m.innerHTML=menuHtml(D)}}
const later=()=>{if(!T)T=requestAnimationFrame(sync)};window.mrSync=sync;
window.mrAll=function(){if(typeof showPage==="function")showPage("agents");AG.kind="mcp";AG.mcp="";AG.edit=null;AG.dept="";renderAgents();window.scrollTo(0,0)};
window.mrToggle=function(){let m=document.getElementById("mrMenu");if(m&&!m.hidden)return mrClose();
 if(!m){document.body.insertAdjacentHTML("beforeend",`<div id="mrMenu" class="grCfMenu mrMenu" role="dialog" aria-label="MCP önerileri" hidden></div>`);m=document.getElementById("mrMenu")}
 m.innerHTML=menuHtml(data());m.hidden=false;let bt=document.getElementById("mrBtn"),r=bt.getBoundingClientRect();m.style.top=(r.bottom+8)+"px";m.style.right=Math.max(8,innerWidth-r.right)+"px";bt.setAttribute("aria-expanded","true");m.querySelector("button")?.focus()};
window.mrClose=function(){let m=document.getElementById("mrMenu");if(m)m.hidden=true;let bt=document.getElementById("mrBtn");if(bt)bt.setAttribute("aria-expanded","false")};
document.addEventListener("keydown",e=>{if(e.key==="Escape"){let m=document.getElementById("mrMenu");if(m&&!m.hidden){mrClose();document.getElementById("mrBtn")?.focus()}}});
document.addEventListener("click",e=>{let m=document.getElementById("mrMenu");if(m&&!m.hidden&&!m.contains(e.target)&&!e.target.closest("#mrBtn"))mrClose()});
["renderProgress","renderRules","renderAgents"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let r=o.apply(this,arguments);later();return r}});
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",later);else later();
})();

/* Dashboard'larda MCP önerisi (2026-12-02, kullanıcı isteği: "dashboard'a MCP önerisi ekle"): ana Dashboard (#overviewPage) ve
   ana menü dashboard'ları (#areaDash) sağ sütununa (.ovSide) "MCP ÖNERİLERİ" kutusu. Ana Dashboard'da bütün öneriler, menü dashboard'unda
   yalnız o menünün kararlarından gelenler (Google'da ayrıca Google'ın MCP'leri). İlk 4 öneri: ad, neden, Projeye ekle / projede;
   "Tümünü gör" üst şeritteki listeyi açar. Öneri yoksa kutu yok. Yalnız görünüm; ekleme kullanıcının tıklamasıyla (mrAdd). */
(function(){if(window.MR_DASH)return;window.MR_DASH=1;
const E2=x=>typeof E==="function"?E(x):String(x==null?"":x);
const q=v=>E2(JSON.stringify(v));
const G_IDS=["google-analytics","google-ads","bigquery"];
function areaOf(fid){let f=FI[fid],s=f&&SI[f.section];return s?(AREA(s)==="products"?KIND(s):AREA(s)):""}
function list(a){if(typeof mrList!=="function")return [];let L=mrList().filter(o=>!o.hidden);if(!a)return L;return L.filter(o=>o.fids.some(f=>areaOf(f)===a)||(a==="google"&&G_IDS.includes(o.id)))}
function box(a){let L=list(a);if(!L.length)return "";let on=L.filter(o=>o.x.on).length,todo=L.filter(o=>!o.x.on),T=(todo.length?todo:L).slice(0,4);
 return `<div class="ovBox mrDash"><b class="k">MCP ÖNERİLERİ</b><span>${L.length} öneri${on?` · ${on} projede`:""}${todo.length?` · ${todo.length} eklenmedi`:""}. Kararlarınıza göre; kendiliğinden eklenmez.</span>
<ul class="mrDashL">${T.map(o=>`<li><button type="button" class="lk mrDashN" onclick="mrGo(${q(o.id)})">${E2(o.x.name)}</button><small>${E2(String(o.src[0]||"").replace(/:.*$/,""))}</small>${o.x.on?`<span class="mrOn">✓ Projede</span>`:`<button type="button" class="mrAddBtn" onclick="mrAdd(${q([o.id])});mrDashSync()">Projeye ekle</button>`}</li>`).join("")}</ul>
${L.length>T.length||todo.length>T.length?`<span class="mrDashMore">+${L.length-T.length} öneri daha</span>`:""}<button type="button" class="lk" onclick="${typeof mrToggle==="function"?"event.stopPropagation();mrToggle()":"mrAll()"}">Bütün MCP önerilerini gör →</button></div>`}
function put(root,a){if(!root)return;let side=root.querySelector(".ovSide");if(!side)return;let old=side.querySelector(".mrDash"),h=box(a);
 if(old){if(old.dataset.sig===h.length+"|"+(a||""))return;old.remove()}if(!h)return;side.insertAdjacentHTML("beforeend",h);let n=side.querySelector(".mrDash");if(n)n.dataset.sig=h.length+"|"+(a||"")}
window.mrDashSync=function(){let ov=document.getElementById("overviewPage");if(ov&&!ov.classList.contains("hidden")&&ov.offsetParent!==null)put(ov,"");
 let ad=document.getElementById("areaDash"),st=typeof adState==="function"?adState():null;if(ad&&!ad.hidden&&st&&st.on)put(ad,st.area)};
let busy=0;const obs=()=>{if(busy)return;busy=1;requestAnimationFrame(()=>{busy=0;try{mrDashSync()}catch(e){}})};
/* #areaDash bu betikten sonra (v26-area-dash, en son betik) oluşur: izleyiciler sayfa yüklenince bağlanır */
const W=new Set();function attach(){["overviewPage","areaDash"].forEach(id=>{let el=document.getElementById(id);if(el&&!W.has(id)){W.add(id);new MutationObserver(obs).observe(el,{childList:true})}});obs()}
attach();if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",attach);else setTimeout(attach,0);
})();
