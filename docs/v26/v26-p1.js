/* P1 maddelerinin koşulları ve uyarıları (2026-12-01, Cortex Geliştirme Talimatı §3). Alanlar veride (docs/v3-moduller/parca_z_p1a.py …);
   burada yalnız davranış: uyarılar window.GR_EXTRA ile üst şeritteki çelişki sayacına gider, cümleler kural sarmalayıcısıyla eklenir.
   B12  KMS "yalnız Cloudflare gizli değerleri" + anahtar imhası / KMS yöntemi → uyarı; seçilen KMS / yapay zekâ / sosyal giriş
        sağlayıcısı Hizmet Kaydı'nda yoksa → "Hizmet Kaydı'na ekleyin" uyarısı.
   B38  Better Auth telefon eklentisi + SMS yasak → kod kanalı cümlesi; Kimlik Doğrulama "Diğer" + notta "Better Auth" → öneri kutusu
        (otomatik değiştirmez); Cloudflare Access → Yönetim Panellerinde Zero Trust zorunlu (v26-global-rules.js FORCE).
   B45  GitHub planı Free iken özel depoda dal koruması / kural seti yok → PR incelemesi ve commit imzalama uyarısı; Free / Pro iken
        özel depoda gizli anahtar taraması yok → uyarı; H11 (2026-12-04): Gizli Anahtar Tarama Aracı GitHub dışı bir araçsa ya da karar
        verilmemişken ilgili notlarda gitleaks / TruffleHog / detect-secrets / ggshield geçiyorsa → "Bilgi" satırı.
   B41  Gizlilik rejimi, hukuki metinler ya da canlıya çıkışta güvenlik kapısı seçiliyken Ortak Bilgiler'de veri sorumlusu bilgileri
        (unvan, MERSİS, adres, KEP) eksikse → eksik bilgi uyarısı.
   2. parti (B24, B26, B27, B40, B10, B5, B6) dosyanın sonundaki ikinci bloktadır.
   Kaynak docs/v26/v26-p1.js → docs/v26/p1_ekle.py */
(function(){
if(window.P1_CORE)return;window.P1_CORE=1;
const st=id=>state[id],arr=id=>Array.isArray(state[id])?state[id]:[],has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v};
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)};
const nz=s=>(typeof norm==="function"?norm(String(s||"")):String(s||"").toLowerCase());
const lb=(id,v)=>String(lab(FI[id],v)).replace(/\s*\(önerilen\)/g,"");
/* Hizmet Kaydı eşleşmesi: sağlayıcı adı kayıttaki hizmet adında geçiyor mu */
const SRV={kms_provider:{aws_kms:["aws","amazon"],gcp_kms:["google cloud","gcp","cloud kms"],azure_key_vault:["azure","key vault"],hashicorp_vault:["vault","hashicorp"],cf_secrets_only:["cloudflare"]},
 ai_provider:{workers_ai:["workers ai","cloudflare"],openai:["openai"],anthropic:["anthropic","claude"],azure_openai_eu:["azure openai","azure"],mistral:["mistral"],google_vertex_eu:["vertex","gemini"]},
 brand_font_source:{GoogleCDN:["google fonts"],AdobeKit:["adobe fonts","adobe"]},
 cf_products:{Containers:["containers"],"Workers AI":["workers ai"],"for SaaS":["for saas"]},
 member_social:{Google:["google"],Apple:["apple"],Facebook:["facebook","meta"],LinkedIn:["linkedin"],Microsoft:["microsoft","entra"],GitHub:["github"]},
 /* etiketsiz B 2. parti (B37, B47) */
 feature_flag_tool:{launchdarkly:["launchdarkly"],growthbook:["growthbook"],unleash:["unleash"]},
 error_tracking_tool:{sentry:["sentry"],crashlytics:["crashlytics","firebase"],datadog:["datadog"]},
 uptime_tool:{better_stack:["better stack","betterstack","better uptime"],uptimerobot:["uptimerobot","uptime robot"],datadog_synthetics:["datadog"]}};
function regNames(){let f=FI.svc_registry;if(!f||!shown(f)||!window.FT)return[];return FT.rxRows(f).filter(r=>r.status!=="removed").map(r=>nz(r.name))}
function missingSvc(id){let M=SRV[id],N=regNames();if(!M||!on(id))return[];return arr(id).concat(Array.isArray(st(id))?[]:[st(id)]).filter(v=>M[v]&&!M[v].some(k=>N.some(n=>n.includes(nz(k)))))}
/* H11: notta aranan gizli anahtar tarama araçları [küçük harfli arama metni, gösterilen ad] */
const SECRET_TOOLS=[["gitleaks","gitleaks"],["trufflehog","TruffleHog"],["detect-secrets","detect-secrets"],["ggshield","ggshield"]];
const missCtl=()=>{let L=[];if(!on("oc_legal_name"))L.push("Ticari Unvan");let t=st("oc_tax_ids")||{};if(!String(t.mersis||"").trim())L.push("MERSİS no");if(!String(t.kep||"").trim())L.push("KEP adresi");if(!FI.oc_address||!isset(FI.oc_address))L.push("Adres");return L};

(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[];
 /* B12 */
 if(on("kms_provider")&&st("kms_provider")==="cf_secrets_only"&&((on("db_key_practices")&&has("db_key_practices","crypto_shred"))||(on("db_key_mgmt")&&st("db_key_mgmt")==="kms")))
  W.push({id:"kms_provider",flag:"kms_provider",k:"Uyumsuzluk",t:"Seçimlerle uyumsuz",m:"“Yalnız Cloudflare gizli değerleri” zarf şifreleme ve kayıt bazında anahtar imhası (crypto-shredding) için yetersiz olabilir; Şifreleme Anahtarı Yönetimi ya da Anahtar ve Erişim Uygulamaları bunu gerektiriyor — bir KMS seçin."});
 ["kms_provider","ai_provider","member_social","brand_font_source","cf_products","feature_flag_tool","error_tracking_tool","uptime_tool"].forEach(id=>{let m=missingSvc(id);if(m.length)W.push({id,flag:"svc_registry",k:"Hizmet kaydı",t:"Hizmet Kaydı'nda yok",m:m.map(v=>lb(id,v)).join(", ")+" Hizmet ve Veri İşleyen Kaydı'nda yok; bölge, kişisel veri, aktarım dayanağı ve CSP bilgileriyle eklenmeli."})});
 /* B45 */
 if(on("scm_plan")){let p=st("scm_plan");
  if(p==="free"&&on("pr_policy")&&st("pr_policy")==="Required Review")W.push({id:"pr_policy",flag:"scm_plan",k:"Plan gerektirir",t:"GitHub planı yetmiyor",m:"GitHub Free'de dal koruması ve kural setleri yalnız herkese açık depoda var; depo özelse zorunlu PR incelemesi GitHub Pro, Team ya da Enterprise gerektirir."});
  if(p==="free"&&on("commit_signing")&&st("commit_signing")!=="none")W.push({id:"commit_signing",flag:"scm_plan",k:"Plan gerektirir",t:"GitHub planı yetmiyor",m:"İmzasız commit'i ana dalda engellemek kural seti / dal koruması ister; GitHub Free'de bu yalnız herkese açık depoda var."});
  /* H11 (2026-12-04): gizli anahtar taraması ayrı araçla yapılıyorsa "Plan gerektirir" yerine bilgi satırı. Önce Gizli Anahtar Tarama
     Aracı kararı (secrets_tool); verilmemişse Otomatik Güvenlik Taramaları, GitHub Planı ve Uygulama Güvenlik Kontrolleri notlarında araç adı */
  if((p==="free"||p==="pro")&&on("pentest_tools")&&has("pentest_tools","secrets")){
   let tool=on("secrets_tool")?st("secrets_tool"):"",name="";
   if(tool&&tool!=="github_secret_protection")name=tool==="other"?"":lb("secrets_tool",tool);
   else if(!tool){let N=["pentest_tools","scm_plan","security_controls"].map(id=>String(typeof fnGet==="function"?fnGet(id):"").toLowerCase()).join("\n");
    name=(SECRET_TOOLS.find(t=>N.includes(t[0]))||[])[1]||""}
   if(tool&&tool!=="github_secret_protection"||name)W.push({id:"pentest_tools",flag:tool?"secrets_tool":"scm_plan",k:"Bilgi",t:"Gizli anahtar taraması ayrı araçla",m:"GitHub Secret Protection bu planda gizli depoda yok; gizli anahtar taraması "+(name?name+" ile":"ayrı bir araçla")+" yapılıyor."});
   else W.push({id:"pentest_tools",flag:"scm_plan",k:"Plan gerektirir",t:"GitHub planı yetmiyor",m:"GitHub'ın gizli anahtar taraması (push protection dahil) özel depoda GitHub Team ya da Enterprise Cloud ve GitHub Secret Protection ister; "+lb("scm_plan",p)+" planında özel depo için ayrı bir tarama aracı kullanılmalı."})}}
 /* B41 */
 let mc=missCtl();if(mc.length){let t="Eksik bilgi",m="Veri sorumlusu bilgileri Ortak Bilgiler'de eksik: "+mc.join(", ")+". Aydınlatma metni, gizlilik politikası ve künyede bu bilgiler gerekir.";
  if(on("privacy_regime"))W.push({id:"privacy_regime",flag:"oc_legal_name",k:t,t,m});
  if(on("legal_texts"))W.push({id:"legal_texts",flag:"oc_legal_name",k:t,t,m});
  if(on("golive_gate")&&has("golive_gate","Security"))W.push({id:"golive_gate",flag:"oc_legal_name",k:t,t,m})}
 return W});

/* B38 — kural cümlesi */
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);
 if(r&&f&&f.id==="auth_plugins"&&has("auth_plugins","phone_number")&&st("gr_sms_policy")==="banned"){let ch=FI.gr_otp_channel&&isset(FI.gr_otp_channel)?arr("gr_otp_channel").filter(v=>v!=="sms").map(v=>lb("gr_otp_channel",v)).join(", "):"";
  r=r.replace(/\s*$/,"")+" Telefon numarası eklentisinde tek kullanımlık kod SMS ile gönderilmez; "+(ch?"kod "+ch+" kanalından gider.":"kodun kanalı Proje Geneli Kurallar › Tek Kullanımlık Kod Kanalı kararında seçilir.")}
 return r};

/* B38 — "Diğer" + notta Better Auth → öneri (otomatik değiştirmez) */
function deco(){let el=document.querySelector('.field[data-field-id="auth_provider"]');if(!el)return;el.querySelectorAll(".p1Sug").forEach(x=>x.remove());
 let n=((state.fieldNotes||{}).auth_provider||"")+" "+(st("auth_provider_other")||"");
 if(st("auth_provider")!=="Other"||!/better[\s-]?auth/i.test(n))return;
 let b=`<div class="cfWarn p1Sug" role="note"><b>💡 Öneri</b> Notunuzda “Better Auth” geçiyor; Better Auth artık bu kararda ayrı bir seçenek. <button type="button" class="linkBtn" onclick="setv('auth_provider','Better Auth')">Better Auth'u seç →</button></div>`;
 let ex=el.querySelector(":scope>.explain");if(ex)ex.insertAdjacentHTML("afterend",b);else el.insertAdjacentHTML("afterbegin",b)}
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);deco();return r};
if(typeof refreshField==="function"){const _rfi=refreshField;refreshField=function(){let r=_rfi.apply(this,arguments);deco();return r}}
window.P1={missingSvc,missCtl};
})();
/* ---- 2. parti: B24, B26, B27, B40, B10, B5, B6 (2026-12-01) ----
   B24  optionsFrom (Ana Ölçüm Aracı ← Analitik Aracı'nda seçilenler; opts sarmalanır); GA4 olaylarında anahtar etkinlik yıldızı
        (state.gg_ga4_key {olay: true/false}; varsayılan: etiketinde "(anahtar)" yazanlar); kendi CMP + Consent Mode v2 cümlesi;
        panellerde yalnız birinci taraf + Hizmet Kaydı'nda panellerde yüklenen analitik / pazarlama hizmeti → uyarı; Onay
        Kategorileri'nde olmayan kategori Hizmet Kaydı'nda kullanılıyorsa → uyarı; Yasaklı Teknolojiler'de Hotjar yazıyorken Hotjar → uyarı.
   B26  CSS / UI Sistemi'ndeki eski "shadcn/ui" → CSS Yaklaşımı Tailwind CSS + Bileşen Kütüphanesi shadcn/ui; "MUI" → Bileşen
        Kütüphanesi MUI (bir kez, okununca; not silinmez).
   B27  Rol Tablosu'nda personel varken paneller ayrı kimlik değilse ve kimlik alanları ayrı değilse → uyarı; sızma testinde test
        hesapları seçiliyse rol listesi kurala eklenir.
   B40  Onay Matrisi'nde hazırlayan ve onaylayan aynı rol → uyarı.
   B10  Ayrılmış Adlar'a panel adresleri, Panel & Portal'ın sistem yolları / alt alan adları ve e-posta gönderim alt alan adı
        kendiliğinden eklenir (kuralda ve araç kutusunda); paneller varsa aynı liste Panel Adres Yaklaşımı kuralına da yazılır.
   B5   Renk paletinde rol izinleri (state.palette_roles {renk alanı: [rol]}): metin, büyük metin, zemin, vurgu / CTA, kenarlık / ikon,
        bağlantı, devre dışı; kural rol izinlerinden üretilir; WCAG seviyesine göre (AAA'da 7:1 / 4,5:1) rolü izin verilmeyen
        oranda renk → uyarı; Sabit skala + nötr "Saf" değilse uyarı ve ton önerisi gizlenir; Durum Renkleri "Kılavuz" iken boş renk → uyarı.
   B6   Marka onayı seçili ama onay akışı modülü kapalı → uyarı (Onaya Tabi İşlemler'de sistem ayarı zorunluluğu v26-global-rules FORCE). */
(function(){
if(window.P1B_CORE)return;window.P1B_CORE=1;
const st=id=>state[id],arr=id=>Array.isArray(state[id])?state[id]:[],has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v};
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)};
const lb=(id,v)=>String(lab(FI[id],v)).replace(/\s*\(önerilen\)/g,"");
const go=k=>{let f=FI[k];return f?`goToField('${f.section}','${f.id}')`:""};
const nz=s=>(typeof norm==="function"?norm(String(s||"")):String(s||"").toLowerCase()).trim();
/* --- B24 optionsFrom --- */
const _opts=opts;opts=function(f){let L=_opts.apply(this,arguments);if(f&&f.optionsFrom){let a=arr(f.optionsFrom);L=L.filter(o=>a.includes(o.value))}return L};
/* --- B26 göç --- */
function mig(){let v=state.css_system;if(v==="shadcn/ui"){state.css_system="Tailwind CSS";if(!state.component_library)state.component_library="shadcn/ui"}
 else if(v==="MUI"){delete state.css_system;if(!state.component_library)state.component_library="MUI"}}
const _sh=shown;shown=function(){mig();return _sh.apply(this,arguments)};
/* --- B24 anahtar etkinlik --- */
const keyDef=v=>{let o=(FI.gg_ga4_events&&opts(FI.gg_ga4_events)||[]).find(x=>x.value===v);return !!o&&/\(anahtar\)/.test(o.label)};
const isKey=v=>{let k=state.gg_ga4_key||{};return v in k?!!k[v]:keyDef(v)};
window.p1Key=function(v){if(!requireProject())return;let k={...(state.gg_ga4_key||{})},n=!isKey(v);if(n===keyDef(v))delete k[v];else k[v]=n;
 if(Object.keys(k).length)state.gg_ga4_key=k;else delete state.gg_ga4_key;save();renderRules();refreshField("gg_ga4_events")};
/* --- B5 renk rolleri --- */
const ROLES=[["text","Metin"],["large_text","Büyük metin"],["bg","Zemin"],["cta","Vurgu / CTA"],["border_icon","Kenarlık / ikon"],["link","Bağlantı"],["disabled","Devre dışı"]];
const PR=()=>state.palette_roles||{};
const bgHex=()=>(typeof palHex==="function"&&palHex("brand_color_light"))||"#FFFFFF";
const aaa=()=>st("wcag")==="2.2 AAA";
const need=r=>({text:aaa()?7:4.5,link:aaa()?7:4.5,large_text:aaa()?4.5:3,border_icon:3}[r]||0);
function roleIssues(){let L=[];if(typeof palHex!=="function"||!FI.oc_palette||!shown(FI.oc_palette))return L;let bg=bgHex();
 Object.entries(PR()).forEach(([id,rs])=>{let h=palHex(id);if(!h||!FI[id]||!shown(FI[id]))return;(rs||[]).forEach(r=>{let n=need(r);if(!n||id==="brand_color_light")return;let q=palRatio(h,bg);
  if(q<n)L.push(FI[id].label+" “"+ROLES.find(x=>x[0]===r)[1]+"” rolünde: zeminle oranı "+(Math.floor(q*100)/100).toLocaleString("tr-TR")+":1, en az "+n.toLocaleString("tr-TR")+":1 gerekir")})});return L}
window.p1Role=function(id,r,b){if(!requireProject()){b.checked=!b.checked;return}let p={...PR()},a=(p[id]||[]).filter(x=>x!==r);if(b.checked)a.push(r);a=ROLES.map(x=>x[0]).filter(x=>a.includes(x));
 if(a.length)p[id]=a;else delete p[id];if(Object.keys(p).length)state.palette_roles=p;else delete state.palette_roles;save();renderRules();if(typeof refreshRule==="function")refreshRule(FI.oc_palette)};
/* --- B10 ayrılmış adlar --- */
function autoNames(){let L=[],pa=state.panelArch,K=DATA.panelKit&&DATA.panelKit.reserved||{};
 (pa&&Array.isArray(pa.panels)?pa.panels:[]).forEach(x=>{let u=x.url||{};if(!u.slug||u.mode==="separate_domain")return;L.push({name:String(u.slug).replace(/^\/+|\/+$/g,""),scope:u.mode==="subdomain"?"subdomain":"root_path",reason:"panel",src:"Panel envanteri › "+(x.name||"")})});
 let sd=String(st("sender_domain")||"").trim().toLowerCase(),dm=String(st("domain_name")||"").replace(/^https?:\/\//,"").replace(/^www\./,"").replace(/\/.*$/,"").toLowerCase();
 if(sd&&dm&&sd.endsWith("."+dm)){let sub=sd.slice(0,-dm.length-1);if(sub)L.push({name:sub,scope:"subdomain",reason:"email",src:"E-posta › Gönderen Alan Adı"})}
 /* P2 2. parti: e-posta gönderim akışlarının alt alan adları ve tanıtım sayfası slug'ları */
 if(FI.mail_streams&&isset(FI.mail_streams))FT.rxRows(FI.mail_streams).forEach(r=>{let h=String(r.subdomain||"").trim().toLowerCase().replace(/^https?:\/\//,"");if(!h)return;let sub=dm&&h.endsWith("."+dm)?h.slice(0,-dm.length-1):(h.includes(".")?"":h);if(sub)L.push({name:sub,scope:"subdomain",reason:"email",src:"E-posta Gönderim Akışları"})});
 if(FI.status_page&&shown(FI.status_page)&&st("status_page")==="own_subdomain")L.push({name:"status",scope:"subdomain",reason:"system_path",src:"Gözlemlenebilirlik › Durum Sayfası"});
 if(FI.landing_pages&&isset(FI.landing_pages))FT.rxRows(FI.landing_pages).forEach(r=>["slug","slug_en","slug_ru","slug_ar"].forEach(k=>{let v=String(r[k]||"").trim().replace(/^\/+|\/+$/g,"");if(v)L.push({name:v,scope:"root_path",reason:"landing",src:"Tanıtım Sayfaları"})}));
 let seen=new Set();L=L.filter(x=>{let k=x.scope+"|"+x.name;if(seen.has(k))return false;seen.add(k);return true});
 return {mine:L,paths:K.paths||[],subs:K.subdomains||[]}}
function autoText(){let A=autoNames(),t=[];if(A.mine.length)t.push("Kendiliğinden eklenen: "+A.mine.map(x=>x.name+" ("+(x.scope==="subdomain"?"alt alan adı":"kök yol")+", "+x.src+")").join("; "));
 if(A.paths.length)t.push("Sistem yolları: "+A.paths.join(", "));if(A.subs.length)t.push("Sistem alt alan adları: "+A.subs.join(", "));return t.join(". ")}
window.FT_RULE=window.FT_RULE||{};
window.FT_RULE.reserved_names=function(f){let C=f.columns,rows=FT.rxRows(f).map(r=>r.name+" ("+[r.scope&&FT.cellShow(C[1],r.scope),r.locale&&r.locale!=="all"&&r.locale,r.reason&&FT.cellShow(C[3],r.reason)].filter(Boolean).join(", ")+")");
 let t=autoText();return "Ayrılmış adlar (ilan, sayfa, kullanıcı adresi ve alt alan adı olarak verilmez): "+rows.join("; ")+"."+(t?" "+t+".":"")};
window.FT_TOOLS=window.FT_TOOLS||{};
window.FT_TOOLS.reserved_names=function(){let A=autoNames();return `<details class="srOut"><summary>Kendiliğinden eklenen ayrılmış adlar (${A.mine.length+A.paths.length+A.subs.length})</summary><ul>${A.mine.map(x=>`<li><b>${E(x.name)}</b> — ${x.scope==="subdomain"?"alt alan adı":"kök yol"} · ${E(x.src)}</li>`).join("")}<li><b>Sistem yolları:</b> ${E(A.paths.join(", "))}</li><li><b>Sistem alt alan adları:</b> ${E(A.subs.join(", "))}</li></ul></details>`};

/* --- kurallar --- */
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);if(!r||!f)return r;let add=[];
 if(f.id==="gg_ga4_events"){let k=arr("gg_ga4_events").filter(isKey);if(k.length)add.push("Anahtar etkinlik (★) olarak işaretlenecek olaylar: "+k.map(v=>lb("gg_ga4_events",v).split(" — ").pop().replace(/\s*\(anahtar\)/,"")).join(", ")+"; diğerleri yalnız olay olarak ölçülür.")}
 if(f.id==="consent_mode"&&st("consent_mode")==="Google Consent Mode v2"&&st("cookie_manager")==="Custom")add.push("Kendi onay yönetimimiz (CMP) Google Consent Mode v2 sinyallerini üretir: varsayılan durum “denied”, kullanıcı seçimi sonrası update komutu gönderilir.");
 if(f.id==="pentest_rules"&&has("pentest_rules","accounts")&&FI.roles&&isset(FI.roles)){let R=FT.rxRows(FI.roles).map(x=>x.name).filter(Boolean);if(R.length)add.push("Test hesapları Rol Tablosu'ndaki her rol için ayrı açılır: "+R.join(", ")+".")}
 if(f.id==="oc_palette"){let p=Object.entries(PR()).filter(([id,a])=>palHex(id)&&FI[id]&&shown(FI[id]));if(p.length){let all=ROLES.map(x=>x[0]);
  add.push("Renk rolleri: "+p.map(([id,a])=>FI[id].label+" ("+palHex(id)+") yalnız "+a.map(r=>ROLES.find(x=>x[0]===r)[1].toLocaleLowerCase("tr")).join(", ")+" rolünde kullanılır"+(a.length<all.length&&!a.includes("text")?"; metin rengi olarak kullanılmaz":"")).join("; ")+". Kontrast "+(aaa()?"WCAG AAA (metin 7:1, büyük metin 4,5:1)":"WCAG AA (metin 4,5:1, büyük metin ve kenarlık / ikon 3:1)")+" ölçütüyle zemine (" +bgHex()+") göre denetlenir.")}}
 if(f.id==="panel_url_strategy"&&typeof pzActive==="function"&&pzActive()&&!(FI.reserved_names&&isset(FI.reserved_names))){let t=autoText();if(t)add.push("Ayrılmış adlar (ilan, sayfa ve kullanıcı adresi olarak verilmez) — "+t+".")}
 return add.length?r.replace(/\s*$/,"")+" "+add.join(" "):r};

/* --- uyarılar --- */
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],U="Uyumsuzluk";
 /* B24 */
 if(on("analytics_panel_policy")&&st("analytics_panel_policy")==="first_party_only"&&FI.svc_registry&&window.FT){let a=FT.rxRows(FI.svc_registry).filter(r=>r.status!=="removed"&&/^(analytics|marketing)$/.test(r.consent_category||"")&&Array.isArray(r.csp_scope)&&r.csp_scope.includes("panels"));
  if(a.length)W.push({id:"analytics_panel_policy",flag:"svc_registry",k:U,t:"Hizmet Kaydı'yla uyumsuz",m:"Panellerde yalnız birinci taraf ölçüm seçili, ama Hizmet Kaydı'nda panellerde yüklenen analitik / pazarlama hizmeti var: "+a.map(r=>r.name).join(", ")+"."})}
 if(on("consent_categories")&&FI.svc_registry&&window.FT){let c=[...new Set(FT.rxRows(FI.svc_registry).filter(r=>r.status!=="removed").map(r=>r.consent_category).filter(x=>x&&x!=="none"&&!has("consent_categories",x)))];
  if(c.length)W.push({id:"consent_categories",flag:"svc_registry",k:U,t:"Hizmet Kaydı'yla uyumsuz",m:"Hizmet Kaydı'nda şu kategorilerde hizmet var ama onay penceresinde yok: "+c.map(x=>lb("consent_categories",x)).join(", ")+"."})}
 if(has("analytics_tool","Hotjar")&&on("analytics_tool")&&/hotjar/i.test(String(st("forbidden_tech")||"")))W.push({id:"analytics_tool",flag:"forbidden_tech",k:"Proje kuralı",t:"Proje kuralıyla çelişiyor",m:"Hotjar seçili ama Yasaklı Teknolojiler'de Hotjar yazıyor."});
 /* B27 */
 if(FI.roles&&isset(FI.roles)&&FT.rxRows(FI.roles).some(r=>r.area==="staff")&&st("auth_realms")!=="members_and_staff"&&st("panel_identity")!=="separate")
  W.push({id:"roles",flag:"auth_realms",k:U,t:"Kimlik ayrımı eksik",m:"Rol Tablosu'nda personel rolü var; personel girişi üyelerden ayrılmalı (Kimlik Alanları “Üye ve personel ayrı” ya da Paneller Arası Kimlik Doğrulama “Panel başına ayrı kimlik”)."});
 /* B40 */
 if(FI.approval_matrix&&isset(FI.approval_matrix)){let v=state.approval_matrix||{},same=FI.approval_matrix.rows.filter(r=>v[r.id]&&v[r.id].maker&&v[r.id].checker&&nz(v[r.id].maker)===nz(v[r.id].checker)&&arr("approval_scope").includes(r.id));
  if(same.length)W.push({id:"approval_matrix",flag:"approval_matrix",k:U,t:"Görevler ayrılığı",m:"Hazırlayan ve onaylayan aynı rol: "+same.map(r=>r.label).join(", ")+". Kendi işlemini onaylama yasağı aynı rolün iki farklı kişisiyle uygulanır; tek kişilik dönemde Tek Kişilik Dönemde Yerine Geçen Kontroller geçerlidir."})}
 /* B5 */
 roleIssues().forEach(m=>W.push({id:"oc_palette",flag:"wcag",k:"Kontrast",t:"Kontrast yetersiz",m}));
 if(on("brand_palette_scale")&&st("brand_palette_scale")==="Fixed"&&on("brand_neutral")&&st("brand_neutral")!=="Pure")W.push({id:"brand_neutral",flag:"brand_palette_scale",k:U,t:"Seçimlerle uyumsuz",m:"Renk Ton Skalası “Sabit”: ton türetilmez; nötr renkler “"+lb("brand_neutral",st("brand_neutral"))+"” yerine paletteki sabit değerlerden alınmalı (ya da “Saf”)."});
 if(on("brand_status_colors")&&st("brand_status_colors")==="Guide"){let e=["brand_color_success","brand_color_warning","brand_color_error","brand_color_info"].filter(id=>!(typeof palHex==="function"&&palHex(id)));
  if(e.length)W.push({id:"oc_palette",flag:"brand_status_colors",k:"Eksik bilgi",t:"Eksik bilgi",m:"Durum renkleri kılavuzdan alınacak; şu renkler girilmemiş: "+e.map(id=>FI[id].label).join(", ")+"."})}
 /* B6 */
 if(on("brand_admin_controls")&&has("brand_admin_controls","approval")&&st("approval_enabled")!==true)W.push({id:"brand_admin_controls",flag:"approval_enabled",k:U,t:"Onay modülü kapalı",m:"Marka değişikliği onaya tabi seçildi ama İş Akışları ve Onay Mekanizmaları modülü kapalı."});
 return W});

/* --- arayüz --- */
function deco(){
 /* GA4 anahtar etkinlik yıldızı */
 let g=document.querySelector('.field[data-field-id="gg_ga4_events"]');if(g){g.querySelectorAll(".p1Star").forEach(x=>x.remove());let O=opts(FI.gg_ga4_events),cs=g.querySelectorAll(":scope>.options>.option");
  O.forEach((o,i)=>{let c=cs[i];if(!c||!has("gg_ga4_events",o.value))return;let k=isKey(o.value);c.insertAdjacentHTML("beforeend",`<button type="button" class="p1Star${k?" on":""}" data-v26 aria-pressed="${k}" onclick="event.stopPropagation();p1Key(${E(JSON.stringify(o.value))})">${k?"★ Anahtar etkinlik":"☆ Anahtar etkinlik yap"}</button>`)})}
 /* palet rol çipleri */
 let p=document.querySelector('.field[data-field-id="oc_palette"]');if(p){p.classList.toggle("p1Fixed",st("brand_palette_scale")==="Fixed");
  p.querySelectorAll(".palRow[data-pal-id]").forEach(row=>{row.querySelectorAll(".p1Roles").forEach(x=>x.remove());let id=row.dataset.palId,a=PR()[id]||[];
   row.insertAdjacentHTML("beforeend",`<div class="p1Roles" data-v26 role="group" aria-label="${E(FI[id].label)} — kullanılabileceği roller"><span>Kullanılabileceği roller:</span>${ROLES.map(([r,l])=>`<label class="rxChk"><input type="checkbox" data-v26${a.includes(r)?" checked":""} onchange="p1Role('${id}','${r}',this)"><span>${E(l)}</span></label>`).join("")}</div>`)})}}
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);deco();return r};
if(typeof refreshField==="function"){const _rfi=refreshField;refreshField=function(){let r=_rfi.apply(this,arguments);deco();return r}}
window.P1B={isKey,roleIssues,autoNames,mig};
})();
/* ---- P2 1. parti (2026-12-01): B13 ilan kaldırma politikası tek kaynak — "Hemen kaldır" seçiliyken robots.txt, SEO Standardı ya da
   Site Haritası kuralında / notunda kaldırılan ilanın noindex tutulacağını söyleyen cümle varsa uyarı. B1 / B3 / B4 / B7 / B9 davranışı
   genel alan tiplerindedir (showIfAny, rowsFrom, lockCells, çoklu seçimden türetme). */
(function(){
if(window.P2A_CORE)return;window.P2A_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)};
const RE=/((satıl|kiralan|kaldırıl|pasif|süresi dol)[^.]{0,80}noindex|noindex[^.]{0,80}(satıl|kiralan|kaldırıl|pasif)[^.]{0,40}ilan)/i;
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[];
 if(!(on("listing_removal_policy")&&state.listing_removal_policy==="immediate_remove"))return W;
 ["robots_policy","seo_level","sitemap_policy","robots_meta_rules","noindex_page_types"].forEach(id=>{if(!on(id))return;let t=rule(FI[id])||"";if(RE.test(t))W.push({id,flag:"listing_removal_policy",k:"Uyumsuzluk",t:"İlan kaldırma politikasıyla çelişiyor",
  m:"Satılan / Kiralanan İlanın Yayından Kalkışı “Hemen kaldır”; bu kararda kaldırılan ilanın noindex tutulacağı yazıyor. İlan kaldırma kuralı tek kaynaktan (İlan Portalı) alınır."})});
 return W});
})();
/* ---- P2 2. parti (2026-12-01): B14 alan kiralama → Rezervasyon modülü; B15 Gönderen Alan Adı boşsa ilk gönderim akışından;
   B21 sonsuz kaydırma + WCAG AAA uyarısı, "Daha fazla göster" → robots kuralına sayfa parametresi istisnası; B22 emlakta Product uyarısı.
   B14'te hizmet modelinde Listeleme ücreti v26-global-rules HIDE; ayrılmış adlara akış ve tanıtım sayfaları yukarıdaki autoNames'te. */
(function(){
if(window.P2B_CORE)return;window.P2B_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v};
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],U="Uyumsuzluk";
 if(on("mp_service_categories")&&has("mp_service_categories","space_rental")&&!has("modules_extra","booking"))W.push({id:"mp_service_categories",flag:"modules_extra",k:U,t:"Modül eksik",m:"Alan kiralama rezervasyonla yapılır; Ek Modüller'de Rezervasyon / Randevu seçilmeli."});
 if(on("pagination_mode")&&state.pagination_mode==="infinite_scroll"&&state.wcag==="2.2 AAA")W.push({id:"pagination_mode",flag:"wcag",k:"Erişilebilirlik",t:"Erişilebilirlikle uyumsuz",m:"Sonsuz kaydırma WCAG AAA hedefinde alt bilgiye klavyeyle ulaşmayı zorlaştırır; “Daha fazla göster + bağlantı” önerilir."});
 if(on("schema_types")&&has("schema_types","Product")&&has("sector_regulations","realestate"))W.push({id:"schema_types",flag:"sector_regulations",k:U,t:"Sektörle uyumsuz",m:"Gayrimenkul ilan sayfasında Product kullanılmaz (RealEstateListing + Accommodation); Product yalnız pazar yerinde satılan ürünlerde."});
 return W});
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);
 if(r&&f&&f.id==="robots_policy"&&on("pagination_mode")&&state.pagination_mode==="load_more_with_links")r=r.replace(/\s*$/,"")+" Sayfalama adresleri (?sayfa=N) robots.txt'de engellenmez; parametre engeli bu parametreyi istisna tutar.";
 return r};
const _os=ocSync;ocSync=function(){let r=_os.apply(this,arguments);
 if(FI.mail_streams&&!String(state.sender_domain||"").trim()&&Array.isArray(state.mail_streams)){let x=state.mail_streams.find(z=>z&&String(z.subdomain||"").trim());if(x)state.sender_domain=String(x.subdomain).trim().replace(/^https?:\/\//,"")}
 return r};
})();
/* ---- P2 3. parti (2026-12-01): B30 tablo listesi (yalıtım varken şirket / kullanıcı sahipli tabloda RLS yoksa çelişki; kişisel veri kolonu
   varken Kişisel Veri Envanteri kararı yoksa uyarı; "Projeye Özel Tablolar'dan aktar" düğmesi), B32 WAF + Free plan uyarısı,
   B34 SVG / tarama motoru uyarıları, B44 SLO %99,9 + RTO 24 saat uyarısı ve CWV / Lighthouse kurallarında performans bütçesine başvuru. */
(function(){
if(window.P2C_CORE)return;window.P2C_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v};
const rows=id=>FI[id]&&isset(FI[id])&&window.FT?FT.rxRows(FI[id]):[];
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],U="Uyumsuzluk";
 let iso=on("gr_tenant_isolation")&&/^(standard|strict)$/.test(state.gr_tenant_isolation),T=rows("db_tables");
 let nr=T.filter(r=>(r.owner==="company_id"||r.owner==="owner_user_id")&&r.rls!==true);
 if(iso&&nr.length)W.push({id:"db_tables",flag:"gr_tenant_isolation",k:"Proje kuralı",t:"Proje kuralıyla çelişiyor",m:"Kiracı yalıtımı açık ama şu şirket / kullanıcı sahipli tablolarda satır düzeyi güvenlik (RLS) yok: "+nr.map(r=>r.name).join(", ")+"."});
 let pi=T.filter(r=>String(r.pii||"").trim());if(pi.length&&!on("privacy_inventory"))W.push({id:"db_tables",flag:"privacy_inventory",k:"Eksik bilgi",t:"Eksik bilgi",m:"Kişisel veri kolonu olan tablolar var ("+pi.map(r=>r.name).join(", ")+"); Kişisel Veri Envanteri ve Uyum Kayıtları kararı verilmeli."});
 if(state.cf_waf===true&&on("cf_zone_plan")&&state.cf_zone_plan==="free"&&!(on("cf_products")&&(has("cf_products","WAF")||has("cf_products","Bot Management"))))W.push({id:"cf_waf",flag:"cf_zone_plan",k:"Plan gerektirir",t:"Cloudflare planı yetmiyor",m:"Free planda WAF'ta yalnız Free Managed Ruleset var; Cloudflare Managed Ruleset ve OWASP Core Ruleset Pro ve üstü planda."});
 if(on("upload_types")&&has("upload_types","svg")&&state.user_svg_upload===false)W.push({id:"upload_types",flag:"user_svg_upload",k:U,t:"Seçimlerle uyumsuz",m:"SVG izin verilen türlerde ama “Kullanıcılar SVG Yükleyebilir” Hayır."});
 if(on("av_scan_engine")&&state.av_scan_engine==="clamav_containers"&&!has("cf_products","Containers"))W.push({id:"av_scan_engine",flag:"cf_products",k:U,t:"Ürün eksik",m:"ClamAV Cloudflare Containers'ta çalışacak; Kullanılan Cloudflare Ürünleri'nde Containers seçilmeli."});
 let sl=state.slo_numbers&&state.slo_numbers.target&&state.slo_numbers.target.uptime_pct;
 if(typeof sl==="number"&&sl>=99.9&&on("dr_targets")&&state.dr_targets==="rto24")W.push({id:"slo_numbers",flag:"dr_targets",k:U,t:"Hedefler hizalı değil",m:"Erişilebilirlik hedefi %"+String(sl).replace(".",",")+" (ayda ~43 dakikadan az kesinti) ama felaket kurtarma süresi 24 saat; RTO en çok 4 saat olmalı ya da SLO düşürülmeli."});
 return W});
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);
 if(r&&f&&(f.id==="cwv"||f.id==="lighthouse")&&FI.perf_budget&&isset(FI.perf_budget))r=r.replace(/\s*$/,"")+" Sayfa ağırlığı sınırları Performans Bütçesi kararındaki değerlerdir; burada ayrıca yazılmaz.";
 return r};
window.FT_TOOLS=window.FT_TOOLS||{};
window.FT_TOOLS.db_tables=function(){let t=String(state.db_tables_custom||"").trim();return t?`<div class="rxTools"><button type="button" class="rxAdd" onclick="p2cImport()">Projeye Özel Tablolar'dan aktar</button></div>`:""};
window.p2cImport=function(){if(!requireProject())return;let L=String(state.db_tables_custom||"").split(/\n+/).map(x=>x.split("|").map(y=>y.trim())).filter(x=>x[0]);
 if(!L.length)return;let cur=Array.isArray(state.db_tables)?state.db_tables.map(x=>({...x})):[],n=0;
 L.forEach(([name,data,cols])=>{if(cur.some(x=>String(x.name||"").toLowerCase()===name.toLowerCase()))return;let r={name};if(data)r.module=data;cur.push(r);n++});
 if(!n){alert("Projeye Özel Tablolar'daki tabloların hepsi listede zaten var.");return}
 if(!confirm(n+" tablo Tablo Listesi'ne eklenecek (ad ve modül). Sahiplik, RLS ve kolon bilgilerini sonra kartlarda tamamlayın. Projeye Özel Tablolar metni silinmez. Devam edilsin mi?"))return;
 state.db_tables=cur;faAuto("db_tables");save();renderRules();renderProgress();refreshField("db_tables")};
})();
/* ---- Etiketsiz B maddeleri, 1. parti (2026-12-01): B8 koyu mod "Şimdi" + tema yalnız açık → uyarı; B16 kategori matrisinde güvenlik
   kapatılabilir / pazarlama kapatılamaz / Bildirim Kanalları'nda olmayan kanal → uyarı; B19 belge indirme ↔ Dışa Aktarma İstisnaları'nda
   "kendi belgesi" birlikte; B25 İşletme Profili şirket kuruluşundan sonra açılacaksa sosyal paylaşım kuralına not.
   B17 webhook yükü (dışa aktarma yasağında "Tam kayıt" gizli, API kuralına cümle) v26-global-rules'ta. */
(function(){
if(window.Q1_CORE)return;window.Q1_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v};
const lab1=(id,v)=>{let f=FI[id];return f?String(lab(f,v)).replace(/\s*\(önerilen\)/g,""):v};
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],U="Uyumsuzluk";
 if(on("dark_mode_phase")&&state.dark_mode_phase==="now"&&state.color_theme==="Light")W.push({id:"dark_mode_phase",flag:"color_theme",k:U,t:"Tema ile uyumsuz",m:"Koyu mod “Şimdi” ama Renk / Yüzey Teması “Light Mode”; tema “Light + Dark Mode” ya da “System Preference” olmalı."});
 let mx=on("nt_category_rules")&&state.nt_category_rules&&typeof state.nt_category_rules==="object"?state.nt_category_rules:null;
 if(mx){let sel=Array.isArray(state.nt_categories)?state.nt_categories:[],ch=Array.isArray(state.nt_channels)?state.nt_channels:[];
  let r=k=>sel.includes(k)?mx[k]||{}:{};
  if(r("security").optout&&r("security").optout!=="locked")W.push({id:"nt_category_rules",flag:"nt_categories",k:U,t:"Güvenlik bildirimi kapatılabilir",m:"Güvenlik ve hesap bildirimleri (giriş kodu, yeni cihazdan giriş) kullanıcı tarafından kapatılamamalı; satırda “Kapatılamaz” seçin."});
  if(r("marketing").optout==="locked")W.push({id:"nt_category_rules",flag:"nt_categories",k:"Proje kuralı",t:"Pazarlama iletisi kapatılamıyor",m:"Pazarlama iletisinde alıcı her zaman reddedebilmeli (ret hakkı); “Kapatılamaz” seçilemez."});
  let miss=[];sel.forEach(k=>{(Array.isArray((mx[k]||{}).channels)?mx[k].channels:[]).forEach(c=>{if(!ch.includes(c)&&!miss.includes(c))miss.push(c)})});
  if(miss.length)W.push({id:"nt_category_rules",flag:"nt_channels",k:"Eksik bilgi",t:"Kanal seçili değil",m:"Kategori tablosunda Bildirim Kanalları'nda seçilmemiş kanal var: "+miss.map(c=>lab1("nt_channels",c)).join(", ")+"."})}
 let dl=(on("cert_display")&&has("cert_display","download"))||(on("regulated_docs_display")&&state.regulated_docs_display==="show_and_download");
 let ex=on("gr_data_export")?state.gr_data_export:"",exc=on("gr_export_exceptions")&&has("gr_export_exceptions","own_certificate");
 if(dl&&ex==="banned")W.push({id:on("cert_display")&&has("cert_display","download")?"cert_display":"regulated_docs_display",flag:"gr_data_export",k:"Proje kuralı",t:"Proje kuralıyla çelişiyor",m:"Belge dosyası indirilebilir ama Veri Dışa Aktarma “Yasak”. Belgeyi yalnız sayfada gösterin ya da Veri Dışa Aktarma'yı “İstisnalarla yasak” yapıp istisnalara kendi belgesini ekleyin."});
 if(dl&&ex==="banned_with_exceptions"&&!exc)W.push({id:on("cert_display")&&has("cert_display","download")?"cert_display":"regulated_docs_display",flag:"gr_export_exceptions",k:"Eksik bilgi",t:"İstisna eksik",m:"Belge dosyası indirilebilir; Dışa Aktarma İstisnaları'nda kendi belgesini indirme seçili değil."});
 if(exc&&FI.cert_display&&shown(FI.cert_display)&&!dl)W.push({id:"gr_export_exceptions",flag:"cert_display",k:U,t:"Karşılığı yok",m:"Dışa Aktarma İstisnaları'nda belge indirme seçili ama Kurum Sertifikaları'nda belge indirme yok."});
 return W});
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);
 if(r&&f&&f.id==="sp_platforms"&&has("sp_platforms","gbp")&&on("gbp_timing")&&state.gbp_timing==="after_company_setup")r=r.replace(/\s*$/,"")+" Google İşletme Profili gönderileri profil açılınca (şirket kuruluşu tamamlanınca) başlar.";
 return r};
})();
/* ---- Etiketsiz B maddeleri, 2. parti (2026-12-01): B39 parola < 15 karakter uyarısı (NIST SP 800-63B-4), "Verilerimi indir" istisnası ↔
   iki adımlı doğrulama, eski parola sayısı ve önbellek isabet hedefi kural metnine; B33 kiracı yalıtımında RLS'yi atlayamayan uygulama rolü;
   B46 canlıya çıkışta durum sayfası kontrolü ↔ Durum Sayfası kararı. B37 / B47 araçlarının Hizmet Kaydı eşleşmesi ve "status" ayrılmış adı
   yukarıdaki P1 bloklarında (SRV, autoNames). */
(function(){
if(window.Q2_CORE)return;window.Q2_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v};
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],U="Uyumsuzluk";
 let pl=state.password_min_length;if(on("password_min_length")&&typeof pl==="number"&&pl<15)W.push({id:"password_min_length",flag:"member_2fa",k:"Uyarı",t:"Kısa parola",m:"NIST SP 800-63B-4'e göre parola tek başına kullanılıyorsa en az 15 karakter olmalı; "+pl+" karakter yalnız parola her girişte ikinci adımla birlikte kullanılıyorsa (çok faktörlü) yeterlidir."});
 if(on("dsr_download_rules")&&!has("dsr_download_rules","2fa_required")&&on("gr_export_exceptions")&&has("gr_export_exceptions","self_dsr_2fa"))W.push({id:"dsr_download_rules",flag:"gr_export_exceptions",k:"Proje kuralı",t:"Proje kuralıyla çelişiyor",m:"Dışa Aktarma İstisnaları “Verilerimi indir” için iki adımlı doğrulama şart koşuyor; “İki adımlı doğrulama zorunlu” seçilmeli."});
 if(on("gr_tenant_isolation")&&/^(standard|strict)$/.test(state.gr_tenant_isolation)&&on("db_access")&&!has("db_access","no_bypassrls_app_role"))W.push({id:"db_access",flag:"gr_tenant_isolation",k:"Eksik bilgi",t:"Yalıtım eksik",m:"Kiracı yalıtımı açık; uygulama rolünün satır düzeyi güvenliği atlayamaması (BYPASSRLS yok) seçilmeli."});
 if(on("golive_gate")&&has("golive_gate","Status Page")&&FI.status_page&&shown(FI.status_page)&&state.status_page==="none")W.push({id:"golive_gate",flag:"status_page",k:U,t:"Seçimlerle uyumsuz",m:"Canlıya çıkışta durum sayfası kontrolü seçili ama Durum Sayfası “yok”."});
 return W});
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);if(!r||!f)return r;
 if(f.id==="cdn_monitoring"&&on("cdn_hit_ratio_target"))r=r.replace(/hedef %90 ve üzeri/,"hedef %"+String(state.cdn_hit_ratio_target).replace(".",",")+" ve üzeri");
 if(f.id==="member_password_rules"&&on("password_history"))r=r.replace(/Son 5 parolanın/,"Son "+state.password_history+" parolanın");
 return r};
})();
/* ---- P3 — B35 (2026-12-01): HSTS ön yükleme şartları (hstspreload.org: includeSubDomains ve en az 1 yıl max-age), OWASP Core
   Ruleset Free planda yok, HSTS süresinin saniye karşılığı kural metnine. */
(function(){
if(window.Q3_CORE)return;window.Q3_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)};
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],U="Uyumsuzluk";
 let pre=on("hsts_preload")&&state.hsts_preload!=="never";
 if(pre&&state.hsts_subdomains===false)W.push({id:"hsts_preload",flag:"hsts_subdomains",k:U,t:"Ön yükleme şartı eksik",m:"HSTS ön yükleme listesi includeSubDomains ister; “HSTS Alt Alan Adlarını Kapsar” Hayır."});
 let ma=state.hsts_max_age;if(pre&&on("hsts_max_age")&&typeof ma==="number"&&ma<365)W.push({id:"hsts_preload",flag:"hsts_max_age",k:U,t:"Ön yükleme şartı eksik",m:"HSTS ön yükleme listesi en az 1 yıl (31536000 sn) max-age ister; HSTS Süresi "+ma+" gün."});
 if(on("waf_owasp_level")&&on("cf_zone_plan")&&state.cf_zone_plan==="free")W.push({id:"waf_owasp_level",flag:"cf_zone_plan",k:"Plan gerektirir",t:"Cloudflare planı yetmiyor",m:"OWASP Core Ruleset Pro ve üstü planlarda var; Free planda yalnız Free Managed Ruleset çalışır."});
 return W});
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);
 if(r&&f&&f.id==="hsts_max_age"&&on("hsts_max_age")&&typeof state.hsts_max_age==="number")r=r.replace(/\s*$/,"")+" Başlıkta max-age="+Math.round(state.hsts_max_age*86400)+".";
 return r};
})();
/* ---- G4 + G12 (2026-12-01): seçenek × sayfa türü kapsamı ve sayfa türüne göre istisna değer; tasarım referansları.
   Sayfa türleri: Proje › Sayfa Türleri (page_types; boşsa tasarım kütüphanesinin varsayılan 10 sayfa türü). Kapsam ve istisna alan dışı
   anahtarlarda: state.optScope {alan:{seçenek:[sayfa türü adı]}}, state.pageExc {alan:{sayfa türü adı: değer}} — boşalınca silinir.
   Kapsam yalnız sayfa türü listesinde olan adlarla kurala yazılır; listeden çıkan ad kutuda "listede yok" olarak gösterilir ve kaldırılabilir.
   G12: Tasarım Referansları'nda "Yönetim paneli şablonu" satırı CMS Yaklaşımı (Özel CMS / Admin Panel) kuralına (B11), ücretli şablon
   varsa kopyalama yasağı referans kuralına eklenir. */
(function(){
if(window.G4_CORE)return;window.G4_CORE=1;
const G4_MS=["secondary_layout_approaches","secondary_design_styles","motion_techniques","interactive_graphics","brand_imagery","image_format"];
const G4_EX=["design_density","design_rhythm","color_theme"];
const cl=s=>String(s??"").replace(/\s*\(önerilen\)/g,"");
const OPEN=new Set();
function pageTypes(){let f=FI.page_types,L=[];if(f&&window.FT&&shown(f)&&isset(f))L=FT.rxRows(f).map(r=>String(r.name||"").trim()).filter(Boolean);
 if(!L.length)L=((DATA.designStyleKit||{}).pages||[]).map(p=>p[1]);return [...new Set(L)]}
const selOf=f=>(Array.isArray(state[f.id])?state[f.id]:[]).filter(v=>opts(f).some(o=>o.value===v));
const raw=(fid,v)=>{let a=((state.optScope||{})[fid]||{})[v];return Array.isArray(a)?a:[]};
const scopeOf=(fid,v)=>{let P=pageTypes();return raw(fid,v).filter(n=>P.includes(n))};
const excOf=fid=>(state.pageExc||{})[fid]||{};
window.G4={pageTypes,scopeOf,excOf};
function msBox(f){let S=selOf(f);if(!S.length)return"";let P=pageTypes(),n=S.filter(v=>scopeOf(f.id,v).length).length,op=OPEN.has(f.id)||n>0;
 return `<details class="g4Box" data-v26 data-g4box="${f.id}"${op?" open":""}><summary>Sayfa türüne göre kapsam <small>${n?n+" seçenek yalnız bazı sayfalarda":"hepsi bütün sayfalarda"}</small></summary>
 <p class="g4Hint">İşaretlemediğiniz seçenek bütün sayfalarda kullanılır. Sayfa türleri Proje › Sayfa Türleri'nden${FI.page_types&&isset(FI.page_types)?"":" (liste boş — varsayılan sayfa türleri)"} gelir.</p>
 ${S.map(v=>{let R=raw(f.id,v),stale=R.filter(x=>!P.includes(x));return `<div class="g4Row"><b>${E(cl(lab(f,v)))}</b><div class="g4Chips" role="group" aria-label="${E(cl(lab(f,v)))} kapsamı">${P.map(p=>`<label class="g4Chip"><input type="checkbox" data-v26 data-g4="s" data-f="${f.id}" data-v="${E(v)}" data-n="${E(p)}"${R.includes(p)?" checked":""}><span>${E(p)}</span></label>`).join("")}${stale.map(p=>`<label class="g4Chip stale" title="Sayfa türü listesinde yok"><input type="checkbox" data-v26 data-g4="s" data-f="${f.id}" data-v="${E(v)}" data-n="${E(p)}" checked><span>${E(p)} · listede yok</span></label>`).join("")}</div></div>`}).join("")}</details>`}
function exBox(f){let cur=state[f.id];if(cur==null||cur==="")return"";let P=pageTypes(),m=excOf(f.id),n=P.filter(p=>m[p]&&m[p]!==cur).length,op=OPEN.has(f.id)||n>0;
 return `<details class="g4Box" data-v26 data-g4box="${f.id}"${op?" open":""}><summary>Sayfa türüne göre istisna <small>${n?n+" sayfa türünde farklı":"bütün sayfalarda "+E(cl(lab(f,cur)))}</small></summary>
 <p class="g4Hint">Genel değer: <b>${E(cl(lab(f,cur)))}</b>. Farklı olması gereken sayfa türü için değer seçin; “Genel değer” bırakılan satır kurala yazılmaz.</p>
 <div class="g4Ex">${P.map(p=>`<label class="g4ExR"><span>${E(p)}</span><select class="control" data-native data-v26 data-g4="e" data-f="${f.id}" data-n="${E(p)}"><option value="">Genel değer</option>${opts(f).filter(o=>o.value!==cur).map(o=>`<option value="${E(o.value)}"${m[p]===o.value?" selected":""}>${E(cl(o.label))}</option>`).join("")}</select></label>`).join("")}</div></details>`}
function deco(root){(root||document).querySelectorAll('.field[data-field-id]').forEach(el=>{let id=el.dataset.fieldId,f=FI[id];if(!f)return;
 let ms=G4_MS.includes(id),ex=G4_EX.includes(id);if(!ms&&!ex)return;el.querySelectorAll('.g4Box').forEach(x=>x.remove());let h=ms?msBox(f):exBox(f);if(!h)return;
 let o=el.querySelector('.options');if(o)o.insertAdjacentHTML("afterend",h);else{let r=el.querySelector('.rule');if(r)r.insertAdjacentHTML("beforebegin",h);else el.insertAdjacentHTML("beforeend",h)}})}
window.g4Deco=deco;
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{deco(document)}catch(e){}return r};
const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{let el=document.querySelector('.field[data-field-id="'+id+'"]');if(el)deco(el.parentNode)}catch(e){}return r};
function put(key,fid,sub,val){let o=JSON.parse(JSON.stringify(state[key]||{}));o[fid]=o[fid]||{};if(val==null||(Array.isArray(val)&&!val.length))delete o[fid][sub];else o[fid][sub]=val;
 if(!Object.keys(o[fid]).length)delete o[fid];if(Object.keys(o).length)state[key]=o;else delete state[key]}
document.addEventListener("change",e=>{let t=e.target;if(!t||!t.dataset||!t.dataset.g4)return;let fid=t.dataset.f;
 if(!requireProject()){refreshField(fid);return}OPEN.add(fid);
 if(t.dataset.g4==="s"){let v=t.dataset.v,n=t.dataset.n,a=raw(fid,v).slice();a=t.checked?(a.includes(n)?a:a.concat(n)):a.filter(x=>x!==n);put("optScope",fid,v,a)}
 else put("pageExc",fid,t.dataset.n,t.value||null);
 save();renderRules();refreshField(fid)},true);
document.addEventListener("toggle",e=>{let d=e.target;if(d&&d.dataset&&d.dataset.g4box){if(d.open)OPEN.add(d.dataset.g4box);else OPEN.delete(d.dataset.g4box)}},true);
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);if(!r||!f)return r;
 if(G4_MS.includes(f.id)){let t=selOf(f).map(v=>{let a=scopeOf(f.id,v);return a.length?cl(lab(f,v))+" — yalnız "+a.join(", "):""}).filter(Boolean);
  if(t.length)r=r.replace(/\s*$/,"")+" Sayfa türüne göre kapsam: "+t.join("; ")+". Kapsamı yazılmayanlar bütün sayfa türlerinde geçerlidir."}
 if(G4_EX.includes(f.id)&&state[f.id]!=null&&state[f.id]!==""){let m=excOf(f.id),t=pageTypes().filter(p=>m[p]&&m[p]!==state[f.id]&&opts(f).some(o=>o.value===m[p])).map(p=>p+": "+cl(lab(f,m[p])));
  if(t.length)r=r.replace(/\s*$/,"")+" Sayfa türüne göre istisna: "+t.join("; ")+"."}
 if(f.id==="cms_mode"&&state.cms_mode==="Custom Admin"&&FI.design_references&&window.FT&&isset(FI.design_references)){let a=FT.rxRows(FI.design_references).filter(x=>x.use==="admin_template");
  if(a.length)r=r.replace(/\s*$/,"")+" Yönetim paneli şablonu: "+a.map(x=>x.name+(x.url?" ("+x.url+")":"")).join(", ")+" (Tasarım Referansları)."}
 if(f.id==="design_references"&&window.FT){let p=FT.rxRows(f).filter(x=>x.license==="paid"||x.license==="inspiration");
  if(p.length)r=r.replace(/\s*$/,"")+" "+p.map(x=>x.name).join(", ")+": kodu, logosu, görselleri ve metinleri kopyalanmaz; yalnız görsel dil kendi kodumuzla kurulur."}
 return r};
})();
/* ---- G8 + G9 (2026-12-01): aşama etiketi ve uygulama durumu; G10'un öneri kısmı (uyarı kabulü v26-global-rules.js'te).
   Verilmiş her kararın altında katlanır "Aşama ve uygulama durumu" kutusu: aşama (MVP varsayılan, Faz 2, Faz 3, Değerlendirilecek; çoklu
   seçimde seçenek başına da), durum (Karar / Uygulanıyor / Uygulandı / Doğrulandı), tarih ve kanıt bağlantısı.
   Kayıt alan dışı anahtarlarda: state.phase {alan | "alan|seçenek": f2|f3|eval}, state.implStatus {alan:{s,d,u}} — boşalınca silinir.
   Çıktı: MVP dışı aşama ve "Uygulanıyor / Uygulandı / Doğrulandı" durumu kuralın sonuna; Claude promptunda Panel & Portal'dan sonra
   "AŞAMA PLANI" (window.pzPrompt sarmalanır — yalnız ana prompt onu çağırır). Notunda "sonraki aşama" geçen ve aşaması verilmemiş
   kararda öneri kutusu (otomatik işaretlemez; "Faz 2 yap" ya da gizle). Dashboard'da "Uygulama durumu" kartı (uygulandı ama
   doğrulanmadı, notunda sonraki aşama geçenler). Öneri notları (recNote) "Öneriyi gizle" ile kabul edilmiş listeye düşer. */
(function(){
if(window.G8_CORE)return;window.G8_CORE=1;
const PH={f2:"Faz 2",f3:"Faz 3",eval:"Değerlendirilecek"},PH_ORDER=["f2","f3","eval"];
const ST={decided:"Karar",in_progress:"Uygulanıyor",done:"Uygulandı",verified:"Doğrulandı"};
const cl=s=>String(s??"").replace(/\s*\(önerilen\)/g,"");
const LATER=/(sonraki|ikinci|ileriki) (aşama|faz)|faz ?2\b|sonra(dan)? eklenecek|ilerleyen (aşama|dönem)/i;
const ok=f=>f&&shown(f)&&navF(f)&&isset(f)&&f.id!=="project_name";
const phM=()=>state.phase||{},stM=()=>state.implStatus||{};
const selOf=f=>f.type==="multiselect"?(Array.isArray(state[f.id])?state[f.id]:[]).filter(v=>opts(f).some(o=>o.value===v)):[];
const noteLater=f=>{let n=(state.fieldNotes||{})[f.id]||"";return LATER.test(n)};
const ack=k=>!!(state.ackWarn||{})[k];
function hash(t){let h=2166136261;for(let i=0;i<t.length;i++){h^=t.charCodeAt(i);h=Math.imul(h,16777619)}return (h>>>0).toString(36)}
const OPEN=new Set();
function phSel(k,cur,lbl,dflt){return `<select class="control" data-native data-v26 data-g8="p" data-k="${E(k)}" aria-label="${E(lbl)}"><option value="">${E(dflt)}</option>${PH_ORDER.map(p=>`<option value="${p}"${cur===p?" selected":""}>${PH[p]}</option>`).join("")}</select>`}
function box(f){let P=phM(),S=stM()[f.id]||{},fp=P[f.id]||"",sel=selOf(f),op=sel.filter(v=>P[f.id+"|"+v]),later=noteLater(f)&&!fp&&!op.length&&!ack("g8|"+f.id);
 let sum=[fp?PH[fp]:"MVP"].concat(op.length?[op.length+" seçenek farklı aşamada"]:[]).concat(S.s?[ST[S.s]]:[]).join(" · ");
 let sug=later?`<div class="g8Sug" data-v26>Notunuzda “sonraki aşama” geçiyor. Bu kararın aşaması Faz 2 olsun mu? <button type="button" class="linkBtn" data-g8="later" data-f="${f.id}">Faz 2 yap</button> <button type="button" class="linkBtn" data-g8="dismiss" data-f="${f.id}">Gösterme</button></div>`:"";
 return `${sug}<details class="g8Box" data-v26 data-g8box="${f.id}"${OPEN.has(f.id)?" open":""}><summary>Aşama ve uygulama durumu <small>${E(sum)}</small></summary><div class="g8In">
 <label class="g8F"><span>Aşama</span>${phSel(f.id,fp,f.label+" aşaması","MVP (ilk sürüm)")}</label>
 ${sel.length?`<div class="g8Opts"><span class="g8L">Seçeneklerin aşaması</span>${sel.map(v=>`<label class="g8O"><span>${E(cl(lab(f,v)))}</span>${phSel(f.id+"|"+v,P[f.id+"|"+v]||"",cl(lab(f,v))+" aşaması","Kararın aşaması")}</label>`).join("")}</div>`:""}
 <div class="g8Row"><label class="g8F"><span>Uygulama durumu</span><select class="control" data-native data-v26 data-g8="s" data-f="${f.id}"><option value="">—</option>${Object.keys(ST).map(k=>`<option value="${k}"${S.s===k?" selected":""}>${ST[k]}</option>`).join("")}</select></label>
 <label class="g8F"><span>Tarih</span><input type="date" class="control" data-v26 data-g8="d" data-f="${f.id}" value="${E(S.d||"")}"></label>
 <label class="g8F g8U"><span>Kanıt bağlantısı</span><input type="url" class="control" data-v26 data-g8="u" data-f="${f.id}" value="${E(S.u||"")}" placeholder="https://… (PR, commit, ekran görüntüsü)"></label></div>
 <p class="g8Hint">MVP dışındaki aşamalar kurala “şimdi kodlanmaz” notuyla ve Claude promptunda “Aşama planı” olarak yazılır.</p></div></details>`}
function deco(root){(root||document).querySelectorAll('.field[data-field-id]').forEach(el=>{let f=FI[el.dataset.fieldId];el.querySelectorAll(':scope>.g8Box,:scope>.g8Sug').forEach(x=>x.remove());if(!ok(f))return;
 let h=box(f),fn=el.querySelector(':scope>.fnBox');if(fn)fn.insertAdjacentHTML("beforebegin",h);else{let r=el.querySelector(':scope>.rule');if(r)r.insertAdjacentHTML("beforebegin",h);else el.insertAdjacentHTML("beforeend",h)}})}
window.g8Deco=deco;
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{deco(document)}catch(e){}return r};
const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{let el=document.querySelector('.field[data-field-id="'+id+'"]');if(el)deco(el.parentNode)}catch(e){}return r};
function put(key,k,v){let o={...(state[key]||{})};if(v==null||v==="")delete o[k];else o[k]=v;if(Object.keys(o).length)state[key]=o;else delete state[key]}
function setSt(fid,part,v){let o={...(stM()[fid]||{})};if(v)o[part]=v;else delete o[part];put("implStatus",fid,Object.keys(o).length?o:null)}
function after(fid){save();renderRules();renderProgress();refreshField(fid)}
document.addEventListener("change",e=>{let t=e.target;if(!t||!t.dataset||!t.dataset.g8)return;let g=t.dataset.g8,fid=t.dataset.f||String(t.dataset.k).split("|")[0];
 if(!requireProject()){refreshField(fid);return}OPEN.add(fid);
 if(g==="p")put("phase",t.dataset.k,t.value||null);else if(g==="s")setSt(fid,"s",t.value);else if(g==="d")setSt(fid,"d",t.value);else if(g==="u")setSt(fid,"u",t.value.trim());else return;
 after(fid)},true);
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest('button[data-g8]');if(!b)return;e.stopPropagation();let fid=b.dataset.f;if(!requireProject())return;
 if(b.dataset.g8==="later")put("phase",fid,"f2");else if(b.dataset.g8==="dismiss"){let M={...(state.ackWarn||{})};M["g8|"+fid]={d:new Date().toISOString().slice(0,10),m:"Notta “sonraki aşama” geçiyor — aşama önerisi gösterilmeyecek",id:fid};state.ackWarn=M}
 after(fid)},true);
document.addEventListener("toggle",e=>{let d=e.target;if(d&&d.dataset&&d.dataset.g8box){if(d.open)OPEN.add(d.dataset.g8box);else OPEN.delete(d.dataset.g8box)}},true);
const dShow=d=>/^\d{4}-\d{2}-\d{2}$/.test(d||"")?d.slice(8)+"."+d.slice(5,7)+"."+d.slice(0,4):"";
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);if(!r||!f||!ok(f))return r;let P=phM(),fp=P[f.id];
 if(fp&&PH[fp])r=r.replace(/\s*$/,"")+" Aşama: "+PH[fp]+" — şimdi kodlanmaz; mimari ve veri modeli sonradan eklenmesini engellemeyecek biçimde kurulur.";
 let g={};selOf(f).forEach(v=>{let p=P[f.id+"|"+v];if(p&&PH[p]&&p!==fp)(g[p]=g[p]||[]).push(cl(lab(f,v)))});
 let gk=PH_ORDER.filter(p=>g[p]);if(gk.length)r=r.replace(/\s*$/,"")+" Aşamaya göre: "+gk.map(p=>PH[p]+": "+g[p].join(", ")).join("; ")+" (bunlar şimdi kodlanmaz).";
 let S=stM()[f.id];if(S&&S.s&&S.s!=="decided")r=r.replace(/\s*$/,"")+" Uygulama durumu: "+ST[S.s]+(S.d||S.u?" ("+[dShow(S.d),S.u?"kanıt: "+S.u:""].filter(Boolean).join("; ")+")":"")+".";
 return r};
function plan(){let P=phM(),G={};F.forEach(f=>{if(!ok(f))return;let path=((window.NAV_NUM&&NAV_NUM.fld&&NAV_NUM.fld[f.id])?NAV_NUM.fld[f.id]+" ":"")+f.label,fp=P[f.id];
 if(fp&&PH[fp])(G[fp]=G[fp]||[]).push(path);selOf(f).forEach(v=>{let p=P[f.id+"|"+v];if(p&&PH[p]&&p!==fp)(G[p]=G[p]||[]).push(path+": "+cl(lab(f,v)))})});return G}
function phasePrompt(){let G=plan(),K=PH_ORDER.filter(p=>G[p]);if(!K.length)return"";
 return "\n\nAŞAMA PLANI\nFaz 2, Faz 3 ve “Değerlendirilecek” olarak işaretlenen kararlar şimdi kodlanmaz; yalnız mimari, veri modeli ve adres yapısı bunların sonradan eklenmesini engellemeyecek biçimde kurulur. İşaretlenmeyen kararlar ilk sürümdedir (MVP).\n"+K.map(p=>"\n"+PH[p]+"\n"+G[p].map(x=>"- "+x).join("\n")).join("\n")}
window.G8={plan,phasePrompt};
const _pz=window.pzPrompt;window.pzPrompt=function(){return (typeof _pz==="function"?_pz.apply(this,arguments):"")+phasePrompt()};
/* G10 — öneri notunu gizleme */
const _rn=recNote;recNote=function(f){let h=_rn.apply(this,arguments);if(!h||!f)return h;let tx=String(h).replace(/<[^>]+>/g," ").replace(/\s+/g," ").trim(),k="rec|"+f.id+"|"+hash(tx);
 if(ack(k))return"";return h+`<div class="g10Rec"><button type="button" class="linkBtn grAckB" data-ack="${E(k)}" data-id="${E(f.id)}" data-m="${E("Öneri gizlendi: "+tx.slice(0,140))}" onclick="event.stopPropagation();grAck(this)">Öneriyi gizle (bir daha gösterme)</button></div>`};
/* Dashboard kartı */
function card(){let L=F.filter(ok),done=L.filter(f=>(stM()[f.id]||{}).s==="done"),cnt={};L.forEach(f=>{let s=(stM()[f.id]||{}).s;if(s)cnt[s]=(cnt[s]||0)+1});
 let later=L.filter(f=>noteLater(f)&&!phM()[f.id]&&!ack("g8|"+f.id)),G=plan(),pk=PH_ORDER.filter(p=>G[p]);
 if(!Object.keys(cnt).length&&!later.length&&!pk.length)return `<div id="g9Card" hidden></div>`;
 const item=f=>`<li><button type="button" class="linkBtn" onclick="goToField('${f.section}','${f.id}')">${E(((window.NAV_NUM&&NAV_NUM.fld&&NAV_NUM.fld[f.id])||"")+" "+f.label)}</button></li>`;
 return `<section id="g9Card" class="g9Card"><h2>Uygulama durumu ve aşamalar</h2>
 ${Object.keys(cnt).length?`<p class="g9Cnt">${Object.keys(ST).filter(k=>cnt[k]).map(k=>`<span>${ST[k]}: <b>${cnt[k]}</b></span>`).join("")}</p>`:""}
 ${done.length?`<h3>Uygulandı ama doğrulanmadı (${done.length})</h3><ul>${done.map(item).join("")}</ul>`:""}
 ${pk.length?`<h3>Aşama planı</h3><p class="g9Cnt">${pk.map(p=>`<span>${PH[p]}: <b>${G[p].length}</b></span>`).join("")}</p>`:""}
 ${later.length?`<h3>Notunda “sonraki aşama” geçen, aşaması verilmemiş kararlar (${later.length})</h3><ul>${later.map(item).join("")}</ul>`:""}</section>`}
function cardPut(){let ov=document.getElementById("overviewPage");if(!ov||!ov.classList.contains("active"))return;let o=document.getElementById("g9Card");if(o)o.remove();ov.insertAdjacentHTML("beforeend",card())}
window.g9Card=cardPut;
const _sp=showPage;showPage=function(p){let r=_sp.apply(this,arguments);if(p==="overview")try{cardPut()}catch(e){}return r};
let ovp=document.getElementById("overviewPage");if(ovp)new MutationObserver(()=>{if(ovp.classList.contains("active")&&!document.getElementById("g9Card"))cardPut()}).observe(ovp,{childList:true,attributes:true,attributeFilter:["class"]});
})();
/* ---- Cloudflare ürünleri (2026-12-02, kullanıcı isteği: cf_products'a eksik ürünler — Turnstile, Web Analytics, Analytics Engine,
   AI Gateway, WAF, Bot Management, Observability; seçenekler veride docs/v3-moduller/parca_z_p2c.py, cf_waf türetmesi ve Bot Koruması önerisi
   aynı parçanın field_set'inde). Burada: uyarılar (Free plan + WAF / Bot, Turnstile ↔ Bot Koruması, AI Gateway + sağlayıcı yok,
   Hizmet Kaydı'nda Cloudflare satırı ve kişisel veri), Panellerde Ölçüm kuralına Analytics Engine cümlesi, Hizmet Kaydı'nda Cloudflare
   satırının alt ürünleri, karar notundaki "Listede olmayan, ayrıca kullanılanlar" paragrafından öneri (otomatik seçmez, notu değiştirmez). */
(function(){
if(window.CF_CORE)return;window.CF_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v};
const ID="cf_products",PD=["Turnstile","Web Analytics","Logpush"];
const lb=v=>String(lab(FI[ID],v)).replace(/\s*\(önerilen\)/g,"");
const sel=()=>on(ID)?state[ID].slice():[];
const regRows=()=>{let f=FI.svc_registry;return f&&shown(f)&&window.FT?FT.rxRows(f).filter(r=>r.status!=="removed"):[]};
const cfRow=()=>regRows().find(r=>/cloudflare/i.test(String(r.name||"")));
/* uyarılar */
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[];if(!on(ID))return W;let S=sel();
 let waf=S.includes("WAF"),bot=S.includes("Bot Management");
 if((waf||bot)&&on("cf_zone_plan")&&state.cf_zone_plan==="free")W.push({id:ID,flag:"cf_zone_plan",k:"Plan gerektirir",t:"Cloudflare planı yetmiyor",
  m:"Managed Ruleset / Super Bot Fight Mode Pro plan gerektirir. Free planda WAF'ta yalnız Free Managed Ruleset, bot korumasında yalnız Bot Fight Mode (istisna tanımlanamaz) var; puan tabanlı Bot Management Enterprise ekidir."});
 let ts=FI.turnstile_security&&shown(FI.turnstile_security)?state.turnstile_security:undefined;
 if(!S.includes("Turnstile")&&ts==="Cloudflare Turnstile")W.push({id:"turnstile_security",flag:ID,k:"Ürün eksik",t:"Ürün listesinde yok",m:"Bot Koruması'nda Cloudflare Turnstile seçili ama Kullanılan Cloudflare Ürünleri'nde Turnstile yok; ürün listesine eklenmeli."});
 if(S.includes("Turnstile")&&ts&&ts!=="Cloudflare Turnstile")W.push({id:ID,flag:"turnstile_security",k:"Uyumsuzluk",t:"Bot Koruması'yla uyumsuz",m:"Kullanılan Cloudflare Ürünleri'nde Turnstile seçili ama Bot Koruması “"+lab(FI.turnstile_security,ts)+"”; ikisinden biri düzeltilmeli."});
 if(S.includes("AI Gateway")){let ap=FI.ai_provider,vis=ap&&shown(ap),v=vis?state.ai_provider:"";
  if(!vis||!isset(ap)||v==="later")W.push({id:ID,flag:vis?"ai_provider":"modules_extra",k:"Eksik bilgi",t:"Yapay zekâ sağlayıcısı seçilmedi",
   m:"AI Gateway seçili ama yapay zekâ sağlayıcısı seçilmedi"+(vis?(v==="later"?" (Yapay Zekâ Sağlayıcısı “Sonra karar verilecek”).":"."):" (Ek Modüller'de “Canlı destek ve AI sohbet” seçili değil).")+" AI Gateway hangi sağlayıcının önüne konacağı bilinmeden yapılandırılamaz."})}
 let R=regRows();if(R.length){let c=cfRow(),p=S.filter(v=>PD.includes(v));
  if(!c)W.push({id:"svc_registry",flag:ID,k:"Hizmet kaydı",t:"Hizmet Kaydı'nda yok",m:"Cloudflare ürünleri kullanılıyor ama Hizmet ve Veri İşleyen Kaydı'nda Cloudflare satırı yok; bölge, kişisel veri, aktarım dayanağı ve CSP bilgileriyle eklenmeli."});
  else if(p.length&&c.personal_data!==true)W.push({id:"svc_registry",flag:ID,k:"Hizmet kaydı",t:"Kişisel veri işaretlenmeli",m:"Cloudflare satırında “Kişisel veri işler mi?” Evet değil; "+p.map(lb).join(", ")+" kişisel veri işler (IP adresi, tarayıcı ve istek bilgileri)."})}
 return W});
/* kurallar */
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);if(!r||!f)return r;
 if(f.id==="analytics_panel_policy"&&state.analytics_panel_policy==="first_party_only"&&on(ID)&&has(ID,"Analytics Engine"))r=r.replace(/\s*$/,"")+" Panel ölçümü Workers Analytics Engine ile yapılır.";
 return r};
window.FT_RULE=window.FT_RULE||{};
const _fr=window.FT_RULE.svc_registry;
if(_fr)window.FT_RULE.svc_registry=function(f){let t=_fr.apply(this,arguments),S=sel();if(!S.length||!cfRow())return t;let p=S.filter(v=>PD.includes(v));
 return t.replace(/\s*$/,"")+" Cloudflare satırının alt ürünleri (Kullanılan Cloudflare Ürünleri): "+S.map(lb).join(", ")+"."+(p.length?" Bunlardan kişisel veri işleyenler: "+p.map(lb).join(", ")+".":"")};
/* Hizmet Kaydı kartında Cloudflare satırının alt ürünleri */
function subs(){let S=sel();document.querySelectorAll('.rxBox[data-rx="svc_registry"] .rxCard').forEach(c=>{c.querySelectorAll(".cfSubs").forEach(x=>x.remove());
 let t=c.querySelector(".rxCT");if(!S.length||!t||!/cloudflare/i.test(t.textContent))return;
 let h=`<div class="cfSubs"><span class="rxL">Alt ürünler (Kullanılan Cloudflare Ürünleri)</span><div>${S.map(v=>`<span class="cfSub${PD.includes(v)?" pd":""}">${E(lb(v))}${PD.includes(v)?" · kişisel veri":""}</span>`).join("")}</div><button type="button" class="linkBtn" onclick="goToField('${FI[ID].section}','${ID}')">Ürünleri düzenle →</button></div>`;
 let d=c.querySelector(".rxDel");if(d)d.insertAdjacentHTML("beforebegin",h);else c.insertAdjacentHTML("beforeend",h)})}
/* karar notundaki "Listede olmayan, ayrıca kullanılanlar" → öneri */
const AL={"Turnstile":["turnstile"],"Web Analytics":["web analytics","rum"],"Analytics Engine":["analytics engine"],"AI Gateway":["ai gateway"],"WAF":["waf"],"Bot Management":["bot management","bot fight"],"Observability":["observability","workers logs"]};
const HIDE=new Set(),nm=x=>(typeof norm==="function"?norm(x):x.toLocaleLowerCase("tr"));
function noteCands(){let n=String((state.fieldNotes||{})[ID]||"");if(!n)return[];let L=n.split("\n"),txt=[],inP=false;
 L.forEach(l=>{let c=l.replace(/[*_`]/g,"");if(/listede olmayan|ayrica kullanilan/.test(nm(c))){inP=true;txt.push(c);return}
  if(inP){if(!c.trim()||/^\s*⸻/.test(c)||/^\s*[A-ZÇĞİÖŞÜ ]{6,}:/.test(c)){inP=false;return}txt.push(c)}});
 let T=" "+nm(txt.join(" ")).replace(/\[\[[^\]]*\]\]/g," ")+" ",S=Array.isArray(state[ID])?state[ID]:[];
 return (FI[ID].options||[]).map(o=>o.value).filter(v=>!S.includes(v)&&!HIDE.has(v)&&(AL[v]||[String(v).toLowerCase()]).some(a=>new RegExp("(^|[^a-z0-9])"+a.replace(/[.*+?^${}()|[\]\\\/]/g,"\\$&")+"([^a-z0-9]|$)").test(T)))}
function sug(){let el=document.querySelector('.field[data-field-id="'+ID+'"]');if(!el)return;el.querySelectorAll(".cfNoteSug").forEach(x=>x.remove());
 if(!FI[ID]||!shown(FI[ID]))return;let C=noteCands();if(!C.length)return;
 let b=`<div class="cfWarn p1Sug cfNoteSug" role="note"><b>💡 Öneri</b> Notunuzdaki “Listede olmayan, ayrıca kullanılanlar” bölümünde geçen ürünler artık bu listede: ${C.map(v=>`<button type="button" class="linkBtn" onclick="cfSugPick(['${v}'])">${E(lb(v))} seç</button>`).join(" · ")}. ${C.length>1?`<button type="button" class="linkBtn" onclick="cfSugPick(${E(JSON.stringify(C))})">Hepsini seç →</button> `:""}<button type="button" class="linkBtn" onclick="cfSugHide()">Bu öneriyi şimdilik gizle</button> <small>Not değişmez; seçim yalnız sizin tıklamanızla yapılır.</small></div>`;
 let o=el.querySelector(".options");if(o)o.insertAdjacentHTML("beforebegin",b);else{let ex=el.querySelector(":scope>.explain");if(ex)ex.insertAdjacentHTML("afterend",b);else el.insertAdjacentHTML("afterbegin",b)}}
window.cfSugPick=function(V){recAdd(ID,V)};
window.cfSugHide=function(){noteCands().forEach(v=>HIDE.add(v));sug()};
function deco(){try{sug();subs()}catch(e){}}
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);deco();return r};
if(typeof refreshField==="function"){const _rfi=refreshField;refreshField=function(){let r=_rfi.apply(this,arguments);deco();return r}}
/* WAF / Bot seçimi cf_waf'ı türetir; koşullu WAF kararları (OWASP düzeyi, kademeli açılış) menüde hemen görünsün */
const _sv=setv;setv=function(id){let b=state.cf_waf,r=_sv.apply(this,arguments);if(id===ID&&state.cf_waf!==b)renderConfig();return r};
window.CF={noteCands,sel};
})();
/* ---- H10 (2026-12-02, Cortex Geliştirme Talimatı): PostgreSQL Eklentileri'ne unaccent ve pgvector (veri: docs/v3-moduller/parca_z_q2.py).
   K57 öneri: pg_trgm var, unaccent yok, Diller'de Türkçe → "unaccent önerilir". K58 uyarı: pgvector var, yapay zekâ sağlayıcısı boş / gizli /
   "Sonra karar verilecek". K59 hatırlatma: sağlayıcı seçildi (Sonra değil), pgvector yok → "pgvector kurulumu bekliyor"; çelişki sayacında ve
   "Onay bekleyenler" menüsünde (v26-cortex-h.js, k === "Hatırlatma") görünür, G10 "Riski kabul et" / "Kapat" ile kapanana kadar kalır.
   Göç: db_extensions notunda "(seçenek listesinde yok, eklendi — Cortex geliştirme talimatı H10)" ifadesi varsa bir kez: ifade notdan
   silinir (notun geri kalanı aynı), not unaccent'ten söz ediyorsa unaccent seçime eklenir. pgvector otomatik seçilmez. */
(function(){
if(window.H10_CORE)return;window.H10_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)&&x.includes(v)};
const ID="db_extensions";
const aiOk=()=>{let f=FI.ai_provider;return !!f&&shown(f)&&isset(f)&&state.ai_provider!=="later"};
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[];if(!on(ID))return W;
 if(has(ID,"pg_trgm")&&!has(ID,"unaccent")&&on("mk_languages")&&has("mk_languages","tr"))
  W.push({id:ID,flag:"mk_languages",k:"Öneri",t:"unaccent önerilir",m:"Türkçe karaktersiz aramalar için unaccent önerilir: pg_trgm tek başına “sisli” aramasıyla “Şişli”yi eşleştirmez."});
 if(has(ID,"pgvector")&&!aiOk()){let f=FI.ai_provider,vis=f&&shown(f);
  W.push({id:ID,flag:vis?"ai_provider":"modules_extra",k:"Eksik bilgi",t:"Yapay zekâ sağlayıcısı seçilmedi",m:"Vektör boyutu yapay zekâ sağlayıcısı seçilmeden belirlenemez"+(vis?(state.ai_provider==="later"?" (Yapay Zekâ Sağlayıcısı “Sonra karar verilecek”).":"."):" (Ek Modüller'de “Canlı destek ve AI sohbet” seçili değil).")})}
 if(aiOk()&&!has(ID,"pgvector"))W.push({id:ID,flag:"ai_provider",k:"Hatırlatma",t:"pgvector bekliyor",m:"Anlamsal arama için pgvector kurulumu bekliyor: yapay zekâ sağlayıcısı seçildi ("+String(lab(FI.ai_provider,state.ai_provider))+"), PostgreSQL Eklentileri'nde pgvector yok. Gerekmiyorsa bu hatırlatmayı kapatın."});
 return W});
const MARK=/\s*\(seçenek listesinde yok, eklendi — Cortex geliştirme talimatı H10\)/;
function mig(){let N=state.fieldNotes,n=N&&N[ID];if(typeof n!=="string"||!MARK.test(n))return false;
 state.fieldNotes={...N,[ID]:n.replace(MARK,"")};
 if(/unaccent/i.test(n)){let a=Array.isArray(state[ID])?state[ID].slice():[];if(!a.includes("unaccent")){a.push("unaccent");state[ID]=a}}
 return true}
const _os=ocSync;ocSync=function(){try{mig()}catch(e){}return _os.apply(this,arguments)};
window.H10={mig};
})();

/* ---- robots.txt Standardı (2026-12-02; veri: docs/v3-moduller/parca_z_q11.py). Çelişkiler: parametre engeli × Filtre Parametreleri
   "noindex, follow" / "yalnız canonical" ya da Dizine Kapatılacak Sayfa Türleri'nde filtre sayfaları; eğitim botlarını engelle × 7. Yapay
   Zekâ › Model Eğitimi Botları "İzin ver". Uyumsuzluk: Yapay Zekâ'da eğitim botları engelli ya da arama botlarına izin verilmiş ama
   robots.txt'de karşılığı yok. Kural: "özel alanları kapat" seçiliyken noindex seçilen sayfa türleri Disallow listesinin dışında yazılır. */
(function(){
if(window.R11_CORE)return;window.R11_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v};
const ID="robots_policy",lb=(id,v)=>{let o=((FI[id]||{}).options||[]).find(x=>x.value===v);return o?o.label:v};
const PRIV=["internal_search","cart_checkout","account","auth","thank_you"];
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],U="Uyumsuzluk",C="Çelişki";if(!on(ID))return W;
 if(has(ID,"BlockParams")&&on("facet_param_policy")&&["noindex_follow","canonical_only"].includes(state.facet_param_policy))
  W.push({id:ID,flag:"facet_param_policy",k:C,t:"Parametre engeli çelişiyor",m:"Filtre Parametreleri “"+lb("facet_param_policy",state.facet_param_policy)+"” ama robots.txt parametreli adresleri engelliyor: engellenen adresteki "+(state.facet_param_policy==="noindex_follow"?"noindex":"canonical")+" okunamaz. Ya robots.txt'deki parametre engelini kaldırın ya da Filtre Parametreleri'ni “robots.txt ile engellenir” yapın."});
 if(has(ID,"BlockParams")&&on("noindex_page_types")&&has("noindex_page_types","filters"))
  W.push({id:ID,flag:"noindex_page_types",k:C,t:"Parametre engeli çelişiyor",m:"Dizine Kapatılacak Sayfa Türleri'nde filtre ve sıralama sonuçları noindex, robots.txt ise aynı adresleri engelliyor: engellenen sayfadaki noindex okunamaz. İkisinden biri seçilmeli."});
 if(has(ID,"AiTrainBlock")&&on("yz_bots_train")&&state.yz_bots_train==="allow")
  W.push({id:ID,flag:"yz_bots_train",k:C,t:"Yapay zekâ botu kararı çelişiyor",m:"robots.txt model eğitimi botlarını engelliyor, 7. Yapay Zekâ › Model Eğitimi Botları “İzin ver”."});
 if(!has(ID,"AiTrainBlock")&&on("yz_bots_train")&&state.yz_bots_train==="block")
  W.push({id:ID,flag:"yz_bots_train",k:U,t:"Eğitim botu engeli eksik",m:"7. Yapay Zekâ › Model Eğitimi Botları “Engelle” ama robots.txt Standardı'nda “Yapay zekâ eğitim tarayıcılarını engelle” seçilmemiş."});
 if(!has(ID,"AiSearchAllow")&&on("yz_bots_search"))
  W.push({id:ID,flag:"yz_bots_search",k:U,t:"Arama botu izni eksik",m:"7. Yapay Zekâ › Arama / Yanıt Botlarına İzin kararında botlar seçili ama robots.txt Standardı'nda “Yapay zekâ arama tarayıcılarına izin ver” seçilmemiş."});
 return W});
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);
 if(r&&f&&f.id===ID&&has(ID,"BlockPrivate")&&on("noindex_page_types")){let L=PRIV.filter(v=>has("noindex_page_types",v));
  if(L.length)r=r.replace(/\s*$/,"")+" Dizine Kapatılacak Sayfa Türleri'nde noindex seçildiği için şu sayfalar Disallow listesine yazılmaz, noindex ile dizin dışı tutulur: "+L.map(v=>lb("noindex_page_types",v)).join(", ")+"."}
 return r};
window.R11={PRIV};
})();
/* ---- llms.txt (2026-12-03; veri: docs/v3-moduller/parca_z_q12.py): 7. Yapay Zekâ › Teknik Uygulama'da "llms.txt (proje kararıyla)"
   seçili ama proje kararı llms.txt "Kullanma" ise çelişki; "Projeye göre değerlendir" ise karar bekliyor uyarısı. */
(function(){
if(window.L12_CORE)return;window.L12_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v};
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[];
 if(on("yz_bots_tech")&&has("yz_bots_tech","llms")&&on("llms_txt")){
  if(state.llms_txt==="No")W.push({id:"yz_bots_tech",flag:"llms_txt",k:"Çelişki",t:"llms.txt kararı çelişiyor",m:"Teknik Uygulama'da “llms.txt (proje kararıyla)” seçili ama Kararlar › AI Arama (GEO / AIO) › llms.txt “Kullanma”. Ya seçeneği kaldırın ya da llms.txt kararını değiştirin."});
  else if(state.llms_txt==="Evaluate")W.push({id:"yz_bots_tech",flag:"llms_txt",k:"Uyumsuzluk",t:"llms.txt kararı bekliyor",m:"Teknik Uygulama'da “llms.txt (proje kararıyla)” seçili ama llms.txt kararı “Projeye göre değerlendir”; karar verilene kadar dosya yayımlanmaz."})}
 return W});
})();
/* ---- hreflang Kodları (2026-12-03; veri: docs/v3-moduller/parca_z_r13.py). Tablodaki kodlar denetlenir: biçim (ISO 639-1 dil +
   isteğe bağlı ISO 15924 yazı sistemi + ISO 3166-1 Alpha 2 bölge), ayrılmış / desteklenmeyen bölge (UK, EU, UN, sayısal es-419),
   tekrar eden kod, birden çok x-default, Diller'de olup tabloda olmayan dil, Dil sütunuyla uyuşmayan kod, Ek Alan Adları'ndaki
   ülke / dil sitesi kodunun tabloda olmaması. Değer değiştirilmez; uyarılar çelişki sayacına gider. */
(function(){
if(window.H13_CORE)return;window.H13_CORE=1;
const ID="hreflang_codes",on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)};
const RE=/^([a-z]{2,3})(?:-([A-Z][a-z]{3}))?(?:-([A-Z]{2}))?$/,BAD={UK:"GB",EU:"",UN:""};
function rows(){return (Array.isArray(state[ID])?state[ID]:[]).filter(r=>r&&String(r.code||"").trim())}
function check(c){c=String(c||"").trim();if(c.toLowerCase()==="x-default")return "x-default tabloya kod olarak yazılmaz; sürümü “x-default hedefi” ile işaretleyin.";
 let m=RE.exec(c);if(m){if(m[3]&&m[3] in BAD)return "“"+c+"”: "+m[3]+" ayrılmış koddur"+(BAD[m[3]]?" — Birleşik Krallık için "+m[1]+"-"+BAD[m[3]]+" yazın.":"; ülke kodu kullanın.");return ""}
 if(/^[a-z]{2,3}-\d{3}$/i.test(c))return "“"+c+"”: sayısal bölge kodları (ör. es-419) hreflang'de desteklenmez; ülke kodu (es-MX) ya da yalnız dil kodu (es) kullanın.";
 if(/^[A-Za-z]{2}$/.test(c)&&c===c.toUpperCase())return "“"+c+"”: hreflang dil koduyla başlar (küçük harf); yalnız bölge kodu kullanılmaz.";
 if(/^[a-z]{2,3}[_-][a-z]{2}$/i.test(c))return "“"+c+"”: biçim dil-BÖLGE olmalı (küçük dil, tire, büyük bölge), ör. "+c.slice(0,2).toLowerCase()+"-"+c.slice(-2).toUpperCase()+".";
 return "“"+c+"”: geçerli bir hreflang kodu değil (ör. tr, en-GB, zh-Hant)."}
function doms(){let t=String(state.oc_domains||"");return t.split(/\n/).map(l=>l.split("|").map(x=>x.trim())).filter(p=>p[1]==="locale"&&p[2])}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],U="Uyumsuzluk";if(!on(ID))return W;let R=rows(),seen={};
 R.forEach(r=>{let c=String(r.code).trim(),e=check(c);if(e)W.push({id:ID,k:"Geçersiz kod",t:"hreflang kodu hatalı",m:e});
  let k=c.toLowerCase();if(seen[k])W.push({id:ID,k:U,t:"Tekrar eden kod",m:"“"+c+"” tabloda birden çok kez var; her dil sürümünün kodu tektir."});seen[k]=1;
  let m=RE.exec(c);if(m&&r.lang&&r.lang!=="other"&&m[1]!==r.lang)W.push({id:ID,k:U,t:"Dil ile kod uyuşmuyor",m:"Dil sütunu “"+r.lang+"” ama kod “"+c+"” ile başlıyor."})});
 let x=R.filter(r=>r.xdef===true||r.xdef==="true").length;if(x>1)W.push({id:ID,k:U,t:"Birden çok x-default",m:x+" satır x-default hedefi işaretli; aynı grupta tek x-default bulunur."});
 let L=(Array.isArray(state.mk_languages)?state.mk_languages:[]).filter(v=>v!=="other"),have=R.map(r=>(RE.exec(String(r.code).trim())||[])[1]).filter(Boolean);
 let miss=L.filter(v=>!have.includes(v));if(R.length&&miss.length)W.push({id:ID,flag:"mk_languages",k:"Eksik bilgi",t:"Dil tabloda yok",m:"Ortak Bilgiler › Diller'de seçili ama hreflang Kodları tablosunda olmayan dil: "+miss.map(v=>{let o=((FI.mk_languages||{}).options||[]).find(z=>z.value===v);return o?o.label:v}).join(", ")+"."});
 let codes=R.map(r=>String(r.code).trim().toLowerCase());doms().forEach(p=>{if(!codes.includes(p[2].toLowerCase()))W.push({id:ID,flag:"oc_domains",k:U,t:"Ek alan adı kodu tabloda yok",m:"Ek Alan Adları'nda "+p[0]+" ülke / dil sitesi olarak “"+p[2]+"” koduyla tanımlı ama bu kod hreflang Kodları tablosunda yok."})});
 return W});
window.H13={check,rows};
})();
/* ---- Yapısal veri (2026-12-03; veri: docs/v3-moduller/parca_z_r14.py ve docs/schema/kaynak.py). Çelişki: Yapısal Veri Formatı "Yok"
   ama Schema Türleri'nde tür seçili. Uyumsuzluk: Sayfa Türü — Schema Eşlemesi'nde Schema Türleri'nde seçilmemiş tür ya da Sayfa
   Türleri listesinde olmayan sayfa türü. Eksik bilgi: Organization / yerel işletme türleri seçili ama Ortak Bilgiler'de şemaya
   yazılacak bilgi boş. Eşleme tablosunun sayfa kutularına Sayfa Türleri listesinden öneri (datalist). Değer değiştirilmez.
   Ek (2026-12-03, kullanıcı isteği: schema.org tür listesini genişlet, 2.5.2.4'e tutarlılık uyarıları): eşlemede en az bir satır
   varken Schema Türleri'nde seçili ama hiçbir sayfa türüne atanmamış tür (Uyumsuzluk), aynı satırda hem Product hem Service
   (Uyumsuzluk), kurum düğümü (Organization, LocalBusiness ve kurum alt türleri) birden çok sayfa türünde (Öneri: tek @id); datalist'e
   yaygın sayfa türleri (S14_COMMON) eklenir. */
(function(){
if(window.S14_CORE)return;window.S14_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},filled=id=>{let f=FI[id];return !!f&&isset(f)};
const sel=()=>on("schema_types")&&Array.isArray(state.schema_types)?state.schema_types:[];
const lbl=id=>(FI[id]||{}).label||id;
const S14_ORG=["Organization","LocalBusiness","ProfessionalService","LegalService","EducationalOrganization","MedicalOrganization","NGO","GovernmentOrganization"];
const S14_COMMON=["Ana sayfa","Hakkımızda","İletişim","Hizmet detayı","Paket detayı (online satın alınan)","Paket detayı (teklifli)","Blog yazısı","Haber","Rehber","Etkinlik detayı","Kişi profili","Liste / hub sayfası","Arama sonuçları","Yasal sayfa"];
const tys=r=>Array.isArray(r.types)?r.types:[],pg=r=>String(r.page||"").trim()||"(adsız satır)";
function mapRows(){let f=FI.schema_page_map;if(!f||!shown(f)||!window.FT)return [];return FT.rxRows(f)}
function pages(){return window.G4?G4.pageTypes():[]}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],U="Uyumsuzluk",T=sel();
 if(on("schema_format")&&state.schema_format==="None"&&T.length)W.push({id:"schema_format",flag:"schema_types",k:"Çelişki",t:"Format “Yok” ama tür seçili",m:"Yapısal Veri Formatı “Yok”, Schema Türleri'nde ise "+T.length+" tür seçili. Ya formatı JSON-LD yapın ya da tür seçimini kaldırın."});
 let R=mapRows();if(R.length){let out=[...new Set(R.flatMap(r=>Array.isArray(r.types)?r.types:[]).filter(v=>!T.includes(v)))];
  if(out.length)W.push({id:"schema_page_map",flag:"schema_types",k:U,t:"Eşlemede seçilmemiş tür",m:"Sayfa Türü — Schema Eşlemesi'nde kullanılan ama Schema Türleri'nde seçilmemiş tür: "+out.join(", ")+"."});
  let P=pages(),usr=filled("page_types");if(usr){let bad=[...new Set(R.map(r=>String(r.page||"").trim()).filter(p=>p&&!P.includes(p)))];
   if(bad.length)W.push({id:"schema_page_map",flag:"page_types",k:U,t:"Sayfa türü listede yok",m:"Eşlemedeki şu sayfa türleri Proje › Sayfa Türleri listesinde yok: "+bad.join(", ")+". Adı listedekiyle aynı yazın ya da listeye ekleyin."})}
  let used=new Set(R.flatMap(tys)),idle=T.filter(v=>!used.has(v));
  if(idle.length)W.push({id:"schema_types",flag:"schema_page_map",k:U,t:"Seçili tür hiçbir sayfada kullanılmıyor",m:"Schema Türleri'nde seçili ama Sayfa Türü — Schema Eşlemesi'nde hiçbir sayfa türüne atanmamış: "+idle.join(", ")+". Kullanılacağı sayfa türüne ekleyin ya da seçimi kaldırın."});
  let ps=R.filter(r=>tys(r).includes("Product")&&tys(r).includes("Service")).map(pg);
  if(ps.length)W.push({id:"schema_page_map",flag:"schema_types",k:U,t:"Aynı kayıtta Product ve Service",m:"Şu sayfa türlerinde hem Product hem Service seçili: "+ps.join(", ")+". Aynı varlık için ikisinden biri seçilir: fiyatı ve satın alma yolu olan ürün ya da paket → Product; teklifli ya da fiyatsız hizmet → Service."});
  let multi=S14_ORG.map(v=>[v,R.filter(r=>tys(r).includes(v)).map(pg)]).filter(x=>x[1].length>1);
  if(multi.length)W.push({id:"schema_page_map",flag:"schema_types",k:"Öneri",t:"Kurum düğümü birden çok sayfa türünde",m:multi.map(x=>x[0]+" ("+x[1].join(", ")+")").join("; ")+" birden çok sayfa türünde seçili. Kurum düğümü site genelinde tek basılır (tek @id, ör. https://alanadi/#organization); diğer sayfalar ona @id ile bağlanır (publisher, provider, mainEntity). Şube sayfaları varsa her şube kendi @id'siyle ayrı LocalBusiness düğümüdür."})}
 if(T.includes("Organization")){let m=["mk_brand_name","oc_legal_name","oc_logo","domain_name","mk_accounts"].filter(x=>!filled(x));
  if(m.length)W.push({id:"schema_types",flag:m[0],k:"Eksik bilgi",t:"Organization bilgisi eksik",m:"Organization yapısal verisi Ortak Bilgiler'den üretilir; boş olanlar: "+m.map(lbl).join(", ")+"."})}
 let lb=["LocalBusiness","ShoppingCenter","RealEstateAgent"].filter(v=>T.includes(v));
 if(lb.length){let m=["oc_address","oc_phone","oc_hours","oc_geo"].filter(x=>!filled(x));
  if(m.length)W.push({id:"schema_types",flag:m[0],k:"Eksik bilgi",t:"Yerel işletme bilgisi eksik",m:lb.join(", ")+" yapısal verisi Ortak Bilgiler'den üretilir (adres, telefon, çalışma saatleri, koordinat); boş olanlar: "+m.map(lbl).join(", ")+"."})}
 return W});
function deco(){try{let el=document.querySelector('.field[data-field-id="schema_page_map"]');if(!el)return;
 let dl=document.getElementById("s14Pages");if(!dl){dl=document.createElement("datalist");dl.id="s14Pages";document.body.appendChild(dl)}
 let P=pages();dl.innerHTML=P.map(p=>`<option value="${E(p)}"></option>`).join("")+S14_COMMON.filter(p=>!P.includes(p)).map(p=>`<option value="${E(p)}" label="Yaygın sayfa türü"></option>`).join("");
 el.querySelectorAll('input.control').forEach(i=>{if(/Sayfa türü/i.test(i.getAttribute("aria-label")||"")||i.placeholder==="ör. İlan detayı")i.setAttribute("list","s14Pages")})}catch(e){}}
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);deco();return r};
if(typeof refreshField==="function"){const _rfi=refreshField;refreshField=function(){let r=_rfi.apply(this,arguments);deco();return r}}
window.S14={pages,mapRows,ORG:S14_ORG,COMMON:S14_COMMON};
})();
/* ---- Paylaşım önizlemesi (2026-12-03; veri: docs/v3-moduller/parca_z_r15.py). Eksik bilgi: varsayılan paylaşım görseli seçili ama
   Ortak Bilgiler › Varsayılan Paylaşım Görseli boş. Uyumsuzluk: Kimlik Teslim Dosyaları'nda sosyal paylaşım görselleri ya da Kreatif
   Tasarım'da paylaşım görseli şablonu var ama paylaşım önizlemesi kuralı yok / "uygulanmayacak"; Cloudflare bot koruması (WAF / Bot
   Management) seçili ama önizleme botlarına erişim seçeneği yok. */
(function(){
if(window.O15_CORE)return;window.O15_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v};
const ID="og_rules";
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],U="Uyumsuzluk",act=on(ID)&&!has(ID,"none");
 if(act&&has(ID,"default_image")&&!(FI.oc_share_image&&isset(FI.oc_share_image)))W.push({id:ID,flag:"oc_share_image",k:"Eksik bilgi",t:"Varsayılan paylaşım görseli yok",m:"“Varsayılan paylaşım görseli” seçili ama Ortak Bilgiler › Varsayılan Paylaşım Görseli boş (1200×630, JPG ya da PNG)."});
 let src=[];if(on("brand_deliverables")&&has("brand_deliverables","Social"))src.push(["brand_deliverables","Kimlik Teslim Dosyaları › Sosyal paylaşım (Open Graph) görselleri"]);
 if(on("kt_web_visual")&&has("kt_web_visual","og"))src.push(["kt_web_visual","Kreatif Tasarım › Sayfa türü başına paylaşım görseli şablonu"]);
 if(src.length&&!act)W.push({id:src[0][0],flag:ID,k:U,t:"Paylaşım kuralı yok",m:src.map(x=>x[1]).join(" ve ")+" seçili ama SEO / Semantik › Paylaşım Önizlemesi kararı "+(has(ID,"none")?"“uygulanmayacak”":"verilmemiş")+"; görsellerin sayfalara hangi etiketlerle ekleneceği tanımlı değil."});
 if(act&&!has(ID,"bots")&&on("cf_products")&&(has("cf_products","Bot Management")||has("cf_products","WAF")))W.push({id:ID,flag:"cf_products",k:U,t:"Önizleme botları engellenebilir",m:"Cloudflare WAF / bot koruması seçili; paylaşım önizlemesi botları (Facebook, LinkedIn, X, WhatsApp) engellenirse önizleme boş çıkar. Paylaşım Önizlemesi'nde “Önizleme botlarına erişim” seçeneğini ekleyin."});
 return W});
})();
/* ---- Semantik SEO, Yerel SEO ve Erişilebilirlik (2026-12-03; veri: docs/v3-moduller/parca_z_r17.py). Eksik bilgi: NAP "tek kaynak"
   seçili ama Ortak Bilgiler'de adres / telefon boş; sameAs "resmî sosyal hesaplar" seçili ama Sosyal Hesap Adresleri boş. Uyumsuzluk:
   sitede kendi yorumları gösteriliyor ve Schema Türleri'nde LocalBusiness / Organization ile AggregateRating / Review var (Google
   self-serving yorumlara zengin sonuç göstermez); erişilebilirlik beyanı yayımlanıyor ama test yöntemi seçilmemiş. */
(function(){
if(window.Y17_CORE)return;window.Y17_CORE=1;
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v},
 filled=id=>!!FI[id]&&isset(FI[id]);
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],U="Uyumsuzluk",K="Eksik bilgi";
 if(on("local_nap")&&has("local_nap","single_source")){let miss=[];if(!filled("oc_address"))miss.push("adres");if(!filled("oc_phone"))miss.push("ana telefon");
  if(miss.length)W.push({id:"local_nap",flag:!filled("oc_address")?"oc_address":"oc_phone",k:K,t:"NAP kaynağı boş",m:"Ad, adres ve telefon Ortak Bilgiler'den okunacak ama "+miss.join(" ve ")+" girilmemiş (Ortak Bilgiler › İletişim & Adres)."})}
 if(on("entity_profiles")&&has("entity_profiles","social")&&!filled("mk_accounts"))W.push({id:"entity_profiles",flag:"mk_accounts",k:K,t:"sameAs hesapları yok",m:"“Resmî sosyal hesaplar” sameAs'e yazılacak ama Ortak Bilgiler › Sosyal Hesap Adresleri boş."});
 if(on("local_reviews")&&has("local_reviews","site_display")&&on("schema_types")&&(has("schema_types","AggregateRating")||has("schema_types","Review"))&&(has("schema_types","LocalBusiness")||has("schema_types","Organization")))
  W.push({id:"local_reviews",flag:"schema_types",k:U,t:"Kendi yorumlarına yıldız",m:"Sitede kendi hakkınızdaki yorumlar gösteriliyor ve Schema Türleri'nde AggregateRating / Review ile LocalBusiness / Organization seçili. Google, işletmenin kendi sitesindeki kendi hakkındaki (self-serving) yorumlara zengin sonuç göstermez; bu yorumlar LocalBusiness / Organization üzerinde yıldız işaretlemesiyle verilmemeli."});
 if(on("a11y_statement")&&has("a11y_statement","publish")&&!on("a11y_testing"))W.push({id:"a11y_statement",flag:"a11y_testing",k:U,t:"Beyanın test dayanağı yok",m:"Erişilebilirlik beyanı yayımlanacak ama Erişilebilirlik Testi kararı verilmemiş; beyandaki uyum durumu ve değerlendirme yöntemi bir teste dayanmalı."});
 return W});
})();
/* ---- ETBİS kaydı ve bildirimleri (2026-12-03; veri: docs/v3-moduller/parca_z_r16.py, Ortak Bilgiler satırları
   docs/pazarlama/kilavuz-alanlari.json). Eksik bilgi: satış yapan modül seçili ama ETBİS kararı verilmemiş; kayıt seçili ama Ortak
   Bilgiler › Firma Bilgileri › ETBİS kayıt tarihi boş; bildirim seçili ama KEP adresi boş; Bakanlığın doğrulama işaretinin gösterimi
   seçili ama bağlantı boş. Çelişki: "ETBİS kaydı gerekmiyor" seçili ama projede sitede satış, pazar yeri ya da Pazar Yeri ›
   Aracı Hizmet Sağlayıcı Yükümlülükleri'nde ETBİS kaydı var. */
(function(){
if(window.E16_CORE)return;window.E16_CORE=1;
const ID="etbis_policy",FB="Ortak Bilgiler › Firma Bilgileri",
 on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v},
 tax=k=>{let v=state.oc_tax_ids;return v&&typeof v==="object"?String(v[k]||"").trim():""};
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],f=FI[ID],E="Eksik bilgi";if(!f||!shown(f))return W;
 if(!isset(f)){W.push({id:ID,k:E,t:"ETBİS kararı verilmedi",m:"Ek Modüller'de satış yapan bir modül seçili (e-ticaret, pazar yeri, rezervasyon, eğitim, abonelik ya da danışmanlık); sitede sipariş alınacaksa ETBİS kaydı faaliyete başlamadan önce yapılır. ETBİS Kaydı ve Bildirimleri kararını verin."});return W}
 if(has(ID,"none")){let why=[];
  if(has("modules_extra","marketplace"))why.push("Ek Modüller'de pazar yeri seçili (aracı hizmet sağlayıcılar ETBİS'e kaydolur)");
  if(on("module_ecommerce")&&has("module_ecommerce","store"))why.push("E-Ticaret Modülü'nde sitede satış seçili");
  if(on("mp_compliance")&&has("mp_compliance","etbis"))why.push("Aracı Hizmet Sağlayıcı Yükümlülükleri'nde “ETBİS kaydı” seçili");
  if(why.length)W.push({id:ID,flag:on("mp_compliance")&&has("mp_compliance","etbis")?"mp_compliance":"modules_extra",k:"Çelişki",t:"ETBİS kaydı gerekmiyor denmiş",m:"ETBİS Kaydı ve Bildirimleri'nde “ETBİS kaydı gerekmiyor” seçili ama "+why.join("; ")+". Sitede ya da uygulamada sipariş alınıyorsa kayıt zorunludur."});
  return W}
 if(has(ID,"register")&&!tax("etbis_date"))W.push({id:ID,flag:"oc_tax_ids",k:E,t:"ETBİS kayıt tarihi yok",m:"“Canlıya çıkmadan önce ETBİS kaydı” seçili ama "+FB+" › ETBİS kayıt tarihi boş. Kayıt yapılınca tarihi yazın; canlıya çıkış bu bilgi olmadan tamamlanmaz."});
 if(has(ID,"notify_30d")&&!tax("kep"))W.push({id:ID,flag:"oc_tax_ids",k:E,t:"KEP adresi yok",m:"ETBİS bildiriminde tebligata elverişli KEP adresi istenir ve KEP adresi sitede de bulunur; "+FB+" › KEP adresi boş."});
 if(has(ID,"display")&&has(ID,"register")&&tax("etbis_date")&&!tax("etbis_url"))W.push({id:ID,flag:"oc_tax_ids",k:E,t:"ETBİS doğrulama bağlantısı yok",m:"Sitede ETBİS kaydının gösterimi seçili ve kayıt tarihi girilmiş ama "+FB+" › ETBİS kayıt / doğrulama bağlantısı boş. Bakanlık kayıt sonunda bir doğrulama bağlantısı vermediyse bu seçeneği kaldırın."});
 return W});
})();
/* ---- Meta açıklama kuralları (2026-12-03; veri: docs/v3-moduller/parca_z_r18.py). Uyumsuzluk: SEO Standardı her sayfada meta
   açıklama istiyor ama Meta Açıklama Kuralları "uygulanmayacak". Öneri: şablonla üretilen çok sayfalı modül ya da proje türü var ama
   programatik üretim seçilmemiş; çok dilli ama dil sürümü seçeneği yok; Blog › Yapay Zekâ Kullanımı destekli / serbest ama yapay zekâ
   metninin gözden geçirilmesi seçilmemiş. */
(function(){
if(window.M18_CORE)return;window.M18_CORE=1;
const ID="meta_desc_rules",on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v},
 TPL_PT={"E-commerce":"E-ticaret","Marketplace":"Pazar yeri","Classifieds":"İlan","Directory":"Rehber","Booking":"Rezervasyon","Event":"Etkinlik","LMS":"Eğitim platformu"},
 TPL_MX={ecommerce:"e-ticaret",marketplace:"pazar yeri",listings:"ilan",booking:"rezervasyon",events:"etkinlik",lms:"eğitim",career:"kariyer"};
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],f=FI[ID];if(!f||!shown(f)||!isset(f))return W;
 const lv=on("seo_level")?state.seo_level:"";
 if(has(ID,"none")){if(lv&&lv!=="Disabled")W.push({id:ID,flag:"seo_level",k:"Uyumsuzluk",t:"Meta açıklama kuralı yok",m:"SEO Standardı ("+((FI.seo_level.options.find(o=>o.value===lv)||{}).label||lv)+") her herkese açık sayfada benzersiz meta açıklama istiyor ama Meta Açıklama Kuralları'nda “uygulanmayacak” seçili."});return W}
 let why=[];if(on("project_type")&&TPL_PT[state.project_type])why.push("Proje Türü: "+TPL_PT[state.project_type]);
 let mx=Array.isArray(state.modules_extra)&&on("modules_extra")?state.modules_extra.filter(v=>TPL_MX[v]).map(v=>TPL_MX[v]):[];if(mx.length)why.push("Ek Modüller: "+mx.join(", "));
 if(why.length&&!has(ID,"template"))W.push({id:ID,flag:why[0].startsWith("Proje")?"project_type":"modules_extra",k:"Öneri",t:"Şablonla üretim kuralı yok",m:"Projede veritabanından üretilen çok sayıda sayfa var ("+why.join("; ")+"); bu sayfaların açıklaması elle yazılamaz. “Şablonlu sayfalarda programatik üretim” seçilmezse açıklamasız ya da birbirinin aynı açıklamalı sayfalar çıkar."});
 if(on("locales")&&["Multi Language","Locale Ready"].includes(state.locales)&&!has(ID,"i18n"))W.push({id:ID,flag:"locales",k:"Öneri",t:"Dil sürümü kuralı yok",m:"Site çok dilli ya da dile hazır; her dil sürümünün açıklamasının o dilde yazılması için “Dil sürümleri” seçeneğini ekleyin."});
 if(on("mk_ai_content")&&["assisted","free"].includes(state.mk_ai_content)&&!has(ID,"ai_review"))W.push({id:ID,flag:"mk_ai_content",k:"Öneri",t:"Yapay zekâ metni denetlenmiyor",m:"Pazarlama › Blog Yazı Standardı › Yapay Zekâ Kullanımı'nda yapay zekâ kullanımı açık; yapay zekâyla yazılan açıklamaların yayından önce editörce okunması için “Yapay zekâ metni gözden geçirilir” seçeneğini ekleyin."});
 return W});
})();
