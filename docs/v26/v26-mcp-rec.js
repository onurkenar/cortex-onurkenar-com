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
 ["analytics_tool",["GA4"],["google-analytics"]],["analytics_tool",["Cloudflare Analytics"],["cloudflare"]],["analytics_tool",["Microsoft Clarity"],["microsoft-clarity"]],
 ["gg_services",["ga4"],["google-analytics"]],["gg_services",["ads"],["google-ads"]],
 ["gg_gc_uses",["bigquery"],["bigquery"]],["gg_ga4_links",["bigquery"],["bigquery"]],["gg_ds_sources",["bigquery"],["bigquery"]],
 ["mk_ads_channels",["google"],["google-ads"]],["mk_ads_channels",["tiktok"],["tiktok-for-business"]],["mk_amz_sell",["yes"],["amazon-selling-partner"]],
 ["mk_st_tools",["ahrefs","awt"],["ahrefs"]],["mk_st_tools",["semrush"],["semrush"]],["mk_st_tools",["similarweb"],["similarweb"]],["mk_st_tools",["ubersuggest"],["ubersuggest-by-neil-patel"]],
 ["mk_st_mcp",["ahrefs_mcp"],["ahrefs"]],["mk_st_mcp",["semrush_mcp"],["semrush"]],["mk_st_mcp",["similarweb_mcp"],["similarweb"]],
 ["au_access",["ga4"],["google-analytics"]],
 ["crm_sync",["hubspot"],["hubspot"]],["crm_sync",["salesforce"],["salesforce"]],["crm_sync",["pipedrive"],["pipedrive-mcp"]],["crm_sync",["zoho"],["zoho-crm"]],
 ["sub_provider",["stripe"],["stripe"]],
 ["cs_video",["meet"],["google-calendar"]],["cs_video",["zoom"],["zoom-for-claude"]],["cs_video",["teams"],["microsoft-365"]],
 ["ml_esp",["brevo"],["brevo"]],["ml_esp",["mailchimp"],["intuit-mailchimp"]],
 ["mk_mail_tool",["mailchimp"],["intuit-mailchimp"]],["mk_mail_tool",["brevo"],["brevo"]],["mk_mail_tool",["hubspot"],["hubspot"]],["mk_mail_tool",["klaviyo"],["klaviyo"]],
 ["mo_engine",["hubspot"],["hubspot"]],["mo_engine",["brevo"],["brevo"]],["mo_engine",["klaviyo"],["klaviyo"]],["mo_engine",["customerio"],["customer-io"]],["mo_engine",["n8n"],["n8n"]],
 ["nt_channels",["team_chat"],["slack"]],["approval_channels",["chat"],["slack"]],
 ["yz_cg_verify",["shopify"],["shopify"]],["yz_shop_channels",["shopify"],["shopify"]],
 ["yz_services",["monitoring"],["peec-ai","profound","ahrefs"]],["yz_monitor_set",["prompt_tests","quarterly"],["peec-ai","profound","ahrefs"]]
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
function fieldHits(f){let R=BY_F[f.id];if(!R||!live(f))return [];let V=vals(f),m=new Map();
 R.forEach(r=>{let M=V.filter(v=>r[1]==="*"||r[1].includes(v));if(!M.length)return;
  r[2].forEach(id=>{if(!has(id))return;let a=m.get(id)||[];M.forEach(v=>{let l=v===true?"Evet":cl(lab(f,v));if(!a.includes(l))a.push(l)});m.set(id,a)})});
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
/* 7.9 Yapay Zekâ kurulum talimatı (2026-12-01, kullanıcı isteği: "yapay zekâ kurulum talimatını da MCP önerisine ekle" — karar: ikisi de):
   Yapay Zekâ kararlarının (yz_) önerdiği MCP'ler ve projede seçili olanlar talimata "## Önerilen MCP bağlantıları" olarak yazılır
   ("## Bağlam"dan önce). Gizlenen öneri yazılmaz. Öneri yoksa talimat değişmez. */
if(typeof window.yzSetupMd==="function"){const _yz=window.yzSetupMd;window.yzSetupMd=function(){let md=_yz.apply(this,arguments);try{
 let L=mrList().filter(o=>!o.hidden&&o.fids.some(f=>/^yz_/.test(f)));if(!L.length)return md;
 let ln=L.map(o=>{let x=o.x,c=(x.conn||{}).type,cfg=typeof mcCfg==="function"&&mcCfg(x);
  return "- **"+x.name+"** — "+(x.desc||"")+" Öneren karar: "+o.src.filter(t=>/^\d|›/.test(t)).join("; ")+". Durum: "+(x.on?(cfg?"projede seçili; proje kökündeki `.mcp.json`'da `"+x.id+"`":"projede seçili; Claude hesabına bağlayıcı olarak eklenir"):"önerildi, projeye eklenmedi — kullanıcı onaylarsa MCP Bağlantıları'ndan eklenir")+"."}).join("\n");
 let b="## Önerilen MCP bağlantıları\nYapay zekâ görünürlüğünü ölçmek için kararlarınıza uygun bağlantılar. Yalnız okuma ve rapor için kullanılır; hesap bağlama, ücretli plan ve veri paylaşımı kullanıcı onayıyla yapılır. Projeye eklenmemiş bağlantıyı kendiliğinden kurma, önce kullanıcıya sor.\n\n"+ln+"\n";
 let k=md.indexOf("\n## Bağlam");if(k<0)k=md.indexOf("\n## ");return k<0?md.replace(/\s*$/,"")+"\n\n"+b:md.slice(0,k)+"\n"+b+md.slice(k)}catch(e){return md}}}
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
const _rm=renderMcp;renderMcp=function(){let r=_rm.apply(this,arguments);try{if(AG.kind==="mcp"&&!AG.mcp){let b=document.getElementById("agentsBox")||window.agentsBox,p=b&&b.querySelector(".agLead"),h=stripHtml();if(p&&h)p.insertAdjacentHTML("afterend",h)}}catch(e){console.error(e)}return r};
})();
