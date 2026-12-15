/* Dijital kimlikler (2026-12-01, kullanıcı istekleri: "Google Ads dönüşüm etiketleri ayrı alanlara yazılmalı, N adet alan açılabilmeli"
   ve "sosyal medya dijital kimlik (kod) bilgileri eksiksiz girilmeli"). Kaynak docs/v26/v26-ids.js → docs/v26/kimlik_ekle.py.
   1) Çok satırlı kimlik kutuları (ID_MULTI): Ortak Bilgiler › Hesap ve Etiket Kimlikleri'nde dönüşüm etiketleri gibi birden çok değer
      alan satırlar tek metin kutusu yerine "ad | değer" satırları olarak çizilir; "+ ekle" ile sınırsız satır. Değer yine metindir
      ("Ad: değer; Ad: değer") — plan dosyası, Google / Meta talimatları, kural ve JSON değişmeden okur. Boş satır kayda girmez (ID_DRAFT).
   2) Eksik kimlik denetimi (idMissing): seçilen platform, reklam kanalı ve servislerin kimlikleri ile sosyal hesap adresleri girilmemişse
      kartın başında liste ve üst şeritteki sayaçta "Eksik bilgi" uyarısı (window.GR_EXTRA). Satırın görünme koşuluna (when) ek koşullar
      ID_WHEN tablosundadır (ör. Facebook Sayfası kimliği Mecralar'da Facebook seçiliyse de istenir). */
(function(){
const E2=s=>E(String(s==null?"":s));
/* --- 1) çok satırlı kimlikler --- */
const ID_MULTI={
 gads_conv_labels:{name:"Dönüşüm adı",val:"Dönüşüm etiketi",phN:"Form gönderimi",phV:"AW-123456789/AbC-D_efG",add:"+ Dönüşüm etiketi ekle",
  re:/^(?:AW-\d{6,15}\/)?[A-Za-z0-9_-]{6,40}$/,bad:/^AW-\d+$/,
  hint:"Her dönüşüm işlemi ayrı satıra: işlemin adı ve Google Ads › Hedefler › Dönüşümler › Etiket ayarlarındaki etiket (send_to değerinin “/”dan sonraki kısmı ya da tamamı). Yalnız AW- kimliği etiket değildir."},
 linkedin_conv:{name:"Dönüşüm adı",val:"Dönüşüm kimliği",phN:"Form gönderimi",phV:"12345678",add:"+ Dönüşüm kimliği ekle",re:/^\d{4,15}$/,
  hint:"Her dönüşüm kuralı ayrı satıra: kuralın adı ve Campaign Manager › Ölçüm › Dönüşüm takibi'ndeki sayısal kimlik."},
 x_events:{name:"Olay adı",val:"Olay kimliği",phN:"Form gönderimi",phV:"tw-abc12-def34",add:"+ Olay kimliği ekle",re:/^[A-Za-z0-9_-]{3,40}$/,
  hint:"Her dönüşüm olayı ayrı satıra: olayın adı ve X Ads › Olay yöneticisi'ndeki olay kimliği."}
};
const ID_DRAFT={};
function idParse(s){return String(s||"").split(";").map(x=>x.trim()).filter(Boolean).map(x=>{let i=x.lastIndexOf(":");
 /* "AW-1/xyz" içinde ":" yok; ad içinde ":" olabilir — son ":"den böl */
 return i>0?{n:x.slice(0,i).trim(),v:x.slice(i+1).trim()}:{n:"",v:x}})}
function idJoin(L){return L.filter(r=>String(r.v||"").trim()).map(r=>{let n=String(r.n||"").replace(/[;:]/g," ").replace(/\s+/g," ").trim(),v=String(r.v).replace(/[;\s]/g,"");return n?n+": "+v:v}).join("; ")}
function idRowBad(M,v){v=String(v||"").trim();return !!v&&((M.bad&&M.bad.test(v))||!M.re.test(v))}
function idRows(f,k){let cur=String(accVal(f)[k]||""),d=ID_DRAFT[k];if(d&&idJoin(d)===idJoin(idParse(cur)))return d;let L=idParse(cur);ID_DRAFT[k]=L.length?L:[{n:"",v:""}];return ID_DRAFT[k]}
function idCell(f,a){let M=ID_MULTI[a.k],L=idRows(f,a.k),id="acc-"+f.id+"-"+a.k,q=E2(JSON.stringify(a.k));
 return `<div class="accRow idMulti" role="group" aria-labelledby="${id}-l" data-idm="${E2(a.k)}"><span id="${id}-l">${E2(a.label)}</span>
 <div class="idmHead" aria-hidden="true"><span>${E2(M.name)}</span><span>${E2(M.val)}</span><span></span></div>
 <div class="idmRows">${L.map((r,j)=>`<div class="idmRow" data-j="${j}"><input class="control" type="text" autocomplete="off" aria-label="${E2(M.name)} ${j+1}" placeholder="${E2(M.phN)}" value="${E2(r.n)}" oninput="idmIn(${q},${j},'n',this)"><input class="control" type="text" autocomplete="off" spellcheck="false" aria-label="${E2(M.val)} ${j+1}" placeholder="${E2(M.phV)}" value="${E2(r.v)}" aria-invalid="${idRowBad(M,r.v)}" oninput="idmIn(${q},${j},'v',this)"><button type="button" class="idmX" aria-label="${j+1}. satırı sil" title="Satırı sil" onclick="idmDel(${q},${j})">×</button></div>`).join("")}</div>
 <div class="idmFoot"><button type="button" class="linkBtn" onclick="idmAdd(${q})">${E2(M.add)}</button><small class="fontInfo" id="${id}-h" aria-live="polite">${idHint(M,L)}</small></div></div>`}
function idHint(M,L){let bad=L.filter(r=>idRowBad(M,r.v)).length;return (bad?`<span class="fiWarn">${bad} satırın biçimi beklenene uymuyor.</span> Örnek: ${E2(M.phV)}. `:"")+E2(M.hint)}
function idSave(k){let f=FI.mk_ids;if(!f)return;let v=Object.assign({},accVal(f)),t=idJoin(ID_DRAFT[k]||[]);if(t)v[k]=t;else delete v[k];if(Object.keys(v).length)state[f.id]=v;else delete state[f.id];save();renderRules();renderProgress();refreshRule(f);idBoxSync()}
window.idmIn=function(k,j,p,el){if(!requireProject()){el.value=(ID_DRAFT[k][j]||{})[p]||"";return}let L=ID_DRAFT[k]||(ID_DRAFT[k]=[]);L[j]=L[j]||{n:"",v:""};L[j][p]=el.value;if(p==="v")el.setAttribute("aria-invalid",String(idRowBad(ID_MULTI[k],el.value)));let box=el.closest(".idMulti"),h=box&&box.querySelector("small.fontInfo");if(h)h.innerHTML=idHint(ID_MULTI[k],L);idSave(k)};
window.idmAdd=function(k){if(!requireProject())return;let L=ID_DRAFT[k]||(ID_DRAFT[k]=[]);L.push({n:"",v:""});refreshField("mk_ids");setTimeout(()=>{let r=document.querySelectorAll('[data-idm="'+k+'"] .idmRow');let x=r[r.length-1];if(x)x.querySelector("input").focus()},0)};
window.idmDel=function(k,j){if(!requireProject())return;let L=ID_DRAFT[k]||[];L.splice(j,1);if(!L.length)L.push({n:"",v:""});idSave(k);refreshField("mk_ids")};
const _accCell=accCell;accCell=function(f,a){return f&&f.id==="mk_ids"&&a&&ID_MULTI[a.k]?idCell(f,a):_accCell.apply(this,arguments)};
/* --- 2) ek görünme koşulları --- */
const ID_WHEN={meta_page:[{field:"mk_platforms",in:["facebook"]}],meta_ig:[{field:"mk_platforms",in:["instagram"]}],
 meta_business:[{field:"mk_platforms",in:["facebook","instagram"]}]};
const _accWhen=accWhen;accWhen=function(a){if(_accWhen.apply(this,arguments))return true;let X=a&&ID_WHEN[a.k];return !!X&&X.some(c=>{let v=state[c.field];return shown(FI[c.field])&&(Array.isArray(v)?v.some(x=>c.in.includes(x)):c.in.includes(v))})};
/* --- 3) eksik kimlik ve hesap denetimi --- */
const SOC={instagram:"Instagram",facebook:"Facebook",linkedin:"LinkedIn",x:"X",youtube:"YouTube",tiktok:"TikTok",threads:"Threads",pinterest:"Pinterest"};
function idMissing(){let out=[],f=FI.mk_ids;if(f&&shown(f)){let v=accVal(f);f.accounts.forEach(a=>{if(!accWhen(a)||a.opt||String(v[a.k]||"").trim())return;
  if(a.k==="gads_conv_labels"&&typeof ggSkip==="function"&&ggSkip(a.k,v))return;out.push({f:"mk_ids",k:a.k,l:a.label})})}
 let fa=FI.mk_accounts,pl=state.mk_platforms;if(fa&&shown(fa)&&Array.isArray(pl)){let v=accVal(fa);pl.forEach(p=>{if(!SOC[p])return;let a=fa.accounts.find(x=>x.k===p);if(a&&!String(v[p]||"").trim())out.push({f:"mk_accounts",k:p,l:(a.label||SOC[p])+" adresi"})})}
 return out}
window.idMissing=idMissing;
function idBoxHtml(){let L=idMissing();if(!L.length)return "";let g=k=>L.filter(x=>x.f===k).map(x=>E2(String(x.l).split(" — ").join(" › "))).join(", ");
 let a=g("mk_ids"),b=g("mk_accounts");return `<div class="idMiss" role="status"><b>Eksik kimlik ve hesap bilgileri (${L.length})</b><p>Seçtiğiniz platform, reklam kanalı ve servisler için şunlar girilmedi:</p>${a?`<p><span>Kimlikler:</span> ${a}</p>`:""}${b?`<p><span>Sosyal hesap adresleri:</span> ${b} <button type="button" class="linkBtn" onclick="goToField('oc_accounts','mk_accounts')">Hesaplara git →</button></p>`:""}<p class="idMissN">Bu bilgiler olmadan etiket kurulumu ve yazılımcıya gidecek e-posta eksik kalır.</p></div>`}
function idBoxSync(){["mk_ids","mk_accounts"].forEach(id=>{let el=document.querySelector('.field[data-field-id="'+id+'"]');if(!el)return;let o=el.querySelector(":scope>.idMiss");let h=idBoxHtml();if(!h){if(o)o.remove();return}
  let t=document.createElement("div");t.innerHTML=h;let n=t.firstElementChild;if(o)o.replaceWith(n);else{let at=el.querySelector(":scope>.accField")||el.querySelector(":scope>.options");if(at)at.before(n);else el.append(n)}})}
window.idBoxSync=idBoxSync;
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{idBoxSync()}catch(e){}return r};
const _rfd=refreshField;refreshField=function(){let r=_rfd.apply(this,arguments);try{idBoxSync()}catch(e){}return r};
const _sa=setAcc;setAcc=function(id){let r=_sa.apply(this,arguments);if(id==="mk_ids"||id==="mk_accounts")try{idBoxSync()}catch(e){}return r};
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let L=idMissing();if(!L.length)return[];let W=[],a=L.filter(x=>x.f==="mk_ids"),b=L.filter(x=>x.f==="mk_accounts");
 if(a.length)W.push({id:"mk_ids",k:"Eksik bilgi",t:"Eksik kimlik",m:"Seçilen platform ve servislerin "+a.length+" kimliği girilmedi: "+a.map(x=>String(x.l).split(" — ")[0]+(String(x.l).includes(" — ")?" › "+String(x.l).split(" — ")[1]:"")).join(", ")+"."});
 if(b.length)W.push({id:"mk_accounts",k:"Eksik bilgi",t:"Eksik hesap",m:"Mecralar'da seçilen "+b.length+" sosyal hesabın adresi girilmedi: "+b.map(x=>x.l.replace(/ adresi$/,"")).join(", ")+"."});
 return W});
/* --- 4) DMARC kaydı (2026-12-01, "DMARC kaydı ile ilgili maddeler yazılmalı (subdomainler dahil)"): DMARC Geçişi kuralına yayımlanacak
   kaydın metni eklenir. Etiketler RFC 9989'a göre (np, t; pct / rf / ri yok). Alan adı Ortak Bilgiler › Alan Adı'ndan. --- */
const sv=k=>{let f=FI[k];return f&&shown(f)?state[k]:undefined};
function dmDom(x){return String(x||"").trim().toLowerCase().replace(/^[a-z]+:\/\//,"").replace(/^www\./,"").split(/[\/?#:]/)[0]}
function dmarcRecord(){let ro=sv("dmarc_rollout");if(!ro)return null;let d=dmDom(state.domain_name)||"ornek.com",p=ro==="reject_now"?"reject":"none",t=["v=DMARC1","p="+p];
 let sp=sv("dmarc_sp");if(sp&&sp!=="inherit")t.push("sp="+sp);if(sv("dmarc_np")==="reject")t.push("np=reject");
 let al=sv("dmarc_align");if(al==="strict_dkim")t.push("adkim=s");if(al==="strict")t.push("adkim=s","aspf=s");
 let ru=String(sv("dmarc_rua")||"").trim().replace(/^mailto:/i,"");if(ru)t.push("rua=mailto:"+ru);
 let subs=[],ms=sv("mail_streams"),own=(sv("dmarc_subdomains")||[]).includes("sending_own");
 if(own&&Array.isArray(ms))ms.forEach(r=>{let x=dmDom(r&&r.subdomain);if(x&&x!==d&&!subs.includes(x))subs.push(x)});
 return {d,txt:t.join("; "),subs,sub:["v=DMARC1","p=none"].concat(ru?["rua=mailto:"+ru]:[]).join("; "),ro}}
window.dmarcRecord=dmarcRecord;
const _ruleD=rule;rule=function(f){let r=_ruleD.apply(this,arguments);if(!r||!f||f.id!=="dmarc_rollout")return r;let x=dmarcRecord();if(!x)return r;
 let s=" Yayımlanacak "+(x.ro==="none_to_quarantine_to_reject"?"başlangıç ":"")+"kaydı: _dmarc."+x.d+" TXT \""+x.txt+"\""+(x.ro==="none_to_quarantine_to_reject"?" — sonraki adımlarda p=quarantine ve p=reject yapılır, her geçişte önce t=y ile denenir":"")+".";
 if(x.subs.length)s+=" Gönderim yapan alt alan adlarının başlangıç kayıtları: "+x.subs.map(z=>"_dmarc."+z+" TXT \""+x.sub+"\"").join(", ")+".";
 if(!String(sv("dmarc_rua")||"").trim())s+=" Rapor adresi (rua) belirlenmeden politika sıkılaştırılmaz.";
 return r.replace(/\s*$/,"")+s};
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],ro=sv("dmarc_rollout"),ml=sv("ml_deliverability")||[],sp=sv("dmarc_sp"),subs=sv("dmarc_subdomains")||[],ms=sv("mail_streams");
 if(ro==="reject_now"&&ml.includes("dmarc"))W.push({id:"dmarc_rollout",id2:"ml_deliverability",k:"Çelişki",t:"DMARC politikası",m:"DMARC Geçişi “Hemen reject” iken Alan Adı Kimlik Doğrulama ve Teslim Edilebilirlik kararı DMARC'ın p=none ile başlayacağını söylüyor; iki karardan birini değiştirin."});
 if(sp==="reject"&&Array.isArray(ms)&&ms.some(r=>r&&String(r.subdomain||"").trim())&&!subs.includes("sending_own"))W.push({id:"dmarc_sp",k:"Uyumsuzluk",t:"Alt alan adı politikası",m:"sp=reject seçildi ve gönderim akışları alt alan adlarından gidiyor, ama “Gönderim yapan her alt alan adında SPF, DKIM ve kendi DMARC kaydı” seçilmedi — bu alt alan adlarının e-postaları reddedilebilir."});
 if(ro&&ro!=="none_only"&&!String(sv("dmarc_rua")||"").trim()&&sv("dmarc_rua")!==undefined)W.push({id:"dmarc_rua",k:"Eksik bilgi",t:"DMARC rapor adresi",m:"DMARC sıkılaştırılacak ama rapor adresi (rua) girilmedi; raporlar olmadan yetkisiz göndericiler görülemez."});
 return W});
/* --- 5) Yazılımcı e-postası (2026-12-01, kullanıcı isteği: "Google ve sosyal medya etiketlerinin eklenmesi ile ilgili yazılımcıya gönderilecek
   mail içeriği otomatik hazırlanmalı, mail içeriğinde kod / prompt gibi yazılımcının ihtiyacı olabilecek tüm detaylar yer almalı").
   devMail() seçimlerden konu + düz metin gövde üretir: kimlikler (ve eksikler), resmî kurulum kodu (GTM tek parça ya da Google etiketi —
   support.google.com/tagmanager/answer/14847097, developers.google.com/tag-platform/gtagjs, 2026-12-01), Onay Modu varsayılan komutu
   (developers.google.com/tag-platform/security/guides/consent), Google Ads dönüşüm kodu (…/devguides/conversions), olaylar, sosyal medya
   etiketlerinin GTM şablonları (Google'ın desteklenen etiketler listesi, Meta / TikTok'un resmî GitHub şablonları, LinkedIn yardım a65628,
   Pinterest node/1261; X web şablonu doğrulanamadı), tekilleştirme (Meta / TikTok event_id, 48 saat), bağlayıcı proje kuralları, doğrulama
   adımları ve Claude Code promptu. Pencere: alıcı (state.devMail {to,name}), bölüm seçimi (oturumluk), önizleme, Kopyala, .eml indir
   (taslak olarak açılır; Google / Meta / Yapay Zekâ kurulum talimatları ek; düğme 1.6.2, 5.11, 6.9, 7.9 ve Dışa Aktar sayfasında), e-posta uygulamasında aç (gövde uzunsa panoya kopyalanır).
   Kodlardaki betik etiketleri parçalanarak yazılır (DATA / betik bloğunda kapanış etiketi bulunmamalı). --- */
const SC="<"+"script",SCE="<"+"/script>",CMT=t=>"<"+"!-- "+t+" -->";
const DM_PARTS=[["ids","Kimlikler"],["code","Kurulum kodu"],["consent","Onay modu"],["events","Olaylar ve dönüşümler"],["social","Sosyal medya etiketleri"],["domains","Alan adları"],["mcp","MCP bağlantıları"],["rules","Proje kuralları"],["test","Doğrulama adımları"],["prompt","Claude Code promptu"]];
const DM_SEL={};DM_PARTS.forEach(([k])=>DM_SEL[k]=true);
const lbl=(k,v)=>{let f=FI[k],o=f&&(f.options||[]).find(x=>x.value===v);return o?String(o.label).replace(/\s*\(önerilen\)/,""):String(v)};
function dmIds(){let f=FI.mk_ids;if(!f||!shown(f))return{has:[],miss:[]};let v=accVal(f),has=[],miss=[];f.accounts.forEach(a=>{let x=String(v[a.k]||"").trim();if(x)has.push([a.label,x,a.k]);else if(accWhen(a)&&!a.opt&&!(a.k==="gads_conv_labels"&&typeof ggSkip==="function"&&ggSkip(a.k,v)))miss.push(a.label)});return{has,miss}}
function dmSite(){return String(state.domain_name||"").trim()}
function dmBrand(){return String(state.mk_brand_name||state.project_name||"Proje").trim()}
function dmUse(){let ch=sv("mk_ads_channels")||[],an=sv("analytics_tool")||[],gs=sv("gg_services")||[],ms=sv("mt_services")||[];let id=k=>mkId(k);
 return{gtm:!!id("gtm")||an.includes("GTM")||gs.includes("gtm"),ga4:!!id("ga4")||an.includes("GA4")||gs.includes("ga4"),ads:ch.includes("google")||gs.includes("ads")||!!id("gads_conversion"),
  meta:ch.includes("meta")||ms.includes("pixel")||!!id("meta_pixel"),tiktok:ch.includes("tiktok")||!!id("tiktok_pixel"),linkedin:ch.includes("linkedin")||!!id("linkedin_partner"),
  ms:ch.includes("microsoft")||!!id("ms_uet"),x:ch.includes("x")||!!id("x_pixel"),pin:ch.includes("pinterest")||!!id("pinterest_tag"),clarity:an.includes("Microsoft Clarity")||!!id("clarity"),hotjar:an.includes("Hotjar")||!!id("hotjar"),ym:an.includes("Yandex Metrica")||!!id("yandex_metrica")}}
function dmGtmCode(id){return [CMT("Google Tag Manager"),SC+' async src="https://www.googletagmanager.com/gtm.js?id='+id+'">'+SCE,SC+">","window.dataLayer = window.dataLayer || [];function gtag(){dataLayer.push(arguments);}gtag('js', new Date());",SCE,CMT("End Google Tag Manager")].join("\n")}
function dmTagCode(id){return [CMT("Google tag"),SC+' async src="https://www.googletagmanager.com/gtm.js?id='+id+'">'+SCE,SC+">","  window.dataLayer = window.dataLayer || [];","  function gtag(){dataLayer.push(arguments);}","  gtag('js', new Date());",SCE].join("\n")}
function dmConsentCode(){return [SC+">","window.dataLayer = window.dataLayer || [];","function gtag(){dataLayer.push(arguments);}","gtag('consent', 'default', {","  'ad_storage': 'denied',","  'ad_user_data': 'denied',","  'ad_personalization': 'denied',","  'analytics_storage': 'denied',","  'wait_for_update': 500","});",SCE].join("\n")}
/* Alan adı doğrulama meta etiketleri (2026-12-01): yalnız girilmiş değerler. */
const DM_VER=[["gsc_verify","google-site-verification"],["bing_verify","msvalidate.01"],["yandex_verify","yandex-verification"],["seznam_verify","seznam-wmt"],["pinterest_verify","p:domain_verify"],["meta_domain_verify","facebook-domain-verification"]];
function dmVerify(){return DM_VER.map(([k,n])=>{let v=mkId(k);return v?'<meta name="'+n+'" content="'+v.replace(/["<>&]/g,"")+'">':""}).filter(Boolean)}
function dmRule(k){let f=FI[k];return f&&shown(f)&&isset(f)?rule(f):""}
function devMail(){let U=dmUse(),I=dmIds(),site=dmSite(),br=dmBrand(),dm=state.devMail||{},S=[],n=0,id=k=>mkId(k),H=t=>{n++;S.push("\n"+n+". "+t.toLocaleUpperCase("tr")+"\n")};
 let subj=br+" — Google ve sosyal medya etiketlerinin kurulumu";
 S.push("Merhaba"+(dm.name?" "+dm.name:"")+",\n\n"+(site?site+" sitesinde":"Sitemizde")+" ölçüm ve reklam etiketlerinin kurulmasını rica ediyoruz. Kurulumda kullanılacak kimlikler, resmî kodlar, olaylar ve uyulacak kurallar aşağıda. Kurulum bitince her etiketi aşağıdaki doğrulama adımlarıyla test edip sonucu bize iletmenizi rica ederiz."+(state.staging_url?"\n\nÖnce test ortamında kurun: "+String(state.staging_url).trim():""));
 if(DM_SEL.ids){H("Kimlikler");S.push(I.has.length?I.has.map(([l,x])=>"- "+l+": "+x).join("\n"):"- Henüz kimlik girilmedi.");if(I.miss.length)S.push("\nHenüz bizde olmayan, ayrıca ileteceğimiz kimlikler: "+I.miss.join("; ")+".");
  S.push("\nKimlikler koda sabit yazılmaz; Tag Manager değişkeninde ya da ortam değişkeninde tutulur. Gizli anahtarlar (Conversions API erişim jetonu, API anahtarları) e-postayla gönderilmez, ayrıca güvenli kanaldan paylaşılır.")}
 if(DM_SEL.code){H("Kurulum kodu");let g=id("gtm"),t=id("ga4")||id("gads_conversion");
  if(U.gtm||g){S.push("Google Tag Manager kullanılıyor. Aşağıdaki kod her sayfada <head> içinde olabildiğince yukarıya, tek parça olarak eklenir (Google'ın güncel kurulum kodu; eski kodun <body> içindeki <noscript> parçası yeni kurulumda yok):\n\n"+dmGtmCode(g||"GTM-XXXXXXX")+"\n\nKaynak: https://support.google.com/tagmanager/answer/14847097"+(g?"":"\n(Kapsayıcı kimliği henüz yok; GTM-XXXXXXX yerine yazılacak.)"));
   S.push("\nGA4, Google Ads ve sosyal medya etiketleri koda ayrı ayrı eklenmez; Tag Manager içinde etiket olarak kurulur.")}
  else if(t)S.push("Google etiketi (gtag.js) her sayfada <head> içine eklenir:\n\n"+dmTagCode(t)+"\n\nKaynak: https://developers.google.com/tag-platform/gtagjs (gtag('config') komutu yeni kurulum kodunda yok.)");
  else S.push("Google etiketi kullanılmıyor.");
  let m=dmRule("gg_gtm_method");if(m)S.push("\nKurulum yöntemi kuralı: "+m);
  let sg=id("sgtm_url");if(sg)S.push("\nSunucu taraflı Tag Manager etiketleme sunucusu: "+sg+" — Tag Manager web kapsayıcısındaki Google etiketinin sunucu adresi (server_container_url) bu adres olur.");
  let vt=dmVerify();if(vt.length)S.push("\nAlan adı doğrulama etiketleri (her sayfada <head> içine, değer aynen):\n\n"+vt.join("\n"));
  let ix=id("indexnow_key");if(ix)S.push("\nIndexNow: sitenin kökünde "+ix+".txt dosyası olur, içinde yalnız "+ix+" yazar (UTF-8). Yeni ya da değişen sayfa adresleri https://api.indexnow.org/indexnow adresine bu anahtarla bildirilir. Kaynak: https://www.indexnow.org/documentation");
  let ym=id("yandex_metrica");if(ym)S.push("\nYandex Metrica sayacı "+ym+": resmî sayaç kodu Metrica panelinden alınır, çerez izni verilmeden çalışmaz (Tag Manager kullanılıyorsa özel HTML etiketi, izin tetikleyicisiyle).")}
 if(DM_SEL.consent){H("Onay (çerez izni) modu");let cm=sv("gg_cm_mode"),cmp=sv("cookie_manager");
  S.push("Çerez izni alınmadan analitik ve reklam çerezi yazılmaz, piksel çalışmaz. "+(cmp&&cmp!=="None"?"Çerez yönetimi: "+lbl("cookie_manager",cmp)+". ":"")+(cm&&cm!=="none"?"Google Onay Modu: "+lbl("gg_cm_mode",cm)+".":""));
  if(U.gtm||U.ga4||U.ads)S.push("\nVarsayılan izin komutu Tag Manager / Google etiketi kodundan ÖNCE çalışır; kullanıcı izin verince çerez aracı gtag('consent','update', …) gönderir:\n\n"+dmConsentCode()+"\n\nKaynak: https://developers.google.com/tag-platform/security/guides/consent");
  ["gg_cm_mode","gg_cm_defaults","cookie_behavior","consent_mode"].map(dmRule).filter(Boolean).forEach(r=>S.push("- "+r))}
 if(DM_SEL.events){H("Olaylar ve dönüşümler");let ev=sv("gg_ga4_events")||[],key=state.gg_ga4_key||[],cv=sv("mk_conversions")||[];
  if(cv.length)S.push("Ölçülecek dönüşümler: "+cv.map(v=>lbl("mk_conversions",v)).join(", ")+".");
  if(ev.length)S.push("GA4 olayları: "+ev.map(v=>lbl("gg_ga4_events",v)+(Array.isArray(key)&&key.includes(v)?" (anahtar etkinlik)":"")).join(", ")+".");
  S.push("\nSite tarafında her olay dataLayer'a gönderilir; Tag Manager bu olaylardan etiketleri tetikler. Örnek (form başarıyla gönderildikten sonra):\n\nwindow.dataLayer = window.dataLayer || [];\nwindow.dataLayer.push({\n  event: 'generate_lead',\n  form_name: 'iletisim',\n  event_id: 'benzersiz-kimlik-123'   // aynı değer sunucu tarafı (Conversions API / Events API) gönderiminde de kullanılır\n});\n\nKişisel veri (ad, e-posta, telefon) dataLayer'a ve adres satırına açık metin olarak yazılmaz.");
  let lab=idParse(id("gads_conv_labels")),aw=id("gads_conversion");
  if(U.ads){S.push("\nGoogle Ads dönüşümleri"+(aw?" (dönüşüm kimliği "+aw+")":"")+":"+(lab.length?"\n"+lab.map(r=>"- "+(r.n||"Dönüşüm")+": "+(/^AW-/.test(r.v)?r.v:(aw||"AW-XXXXXXXXX")+"/"+r.v)).join("\n"):" etiketler henüz girilmedi."));
   let ex=lab[0]?(/^AW-/.test(lab[0].v)?lab[0].v:(aw||"AW-XXXXXXXXX")+"/"+lab[0].v):(aw||"AW-XXXXXXXXX")+"/ETIKET";
   S.push("\nTag Manager'da her biri “Google Ads Dönüşüm İzleme” etiketi olarak kurulur (Dönüşüm Kimliği + Dönüşüm Etiketi). Google etiketiyle doğrudan kurulursa kod biçimi:\n\n"+SC+">\n gtag('event', 'conversion', {\n   'send_to': '"+ex+"',\n   'value': 1.0,\n   'currency': 'TRY'\n });\n"+SCE+"\n\nKaynak: https://developers.google.com/tag-platform/devguides/conversions");
   ["gg_ads_conv","gg_ads_enhanced"].map(dmRule).filter(Boolean).forEach(r=>S.push("- "+r))}}
 if(DM_SEL.social){let L=[];
  if(U.meta)L.push("Meta Pikseli"+(id("meta_pixel")?" ("+id("meta_pixel")+")":"")+": Tag Manager'da Meta'nın resmî “Facebook Pixel” şablonu (Community Template Gallery; https://github.com/meta/GoogleTagManager-WebTemplate-For-FacebookPixel). Conversions API de kullanılıyorsa tarayıcı ve sunucu olayları aynı olay adı ve aynı event_id ile gönderilir; Meta 48 saat içinde tekilleştirir (https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events)."+((sv("mt_px_events")||[]).length?" Olaylar: "+(sv("mt_px_events")||[]).map(v=>lbl("mt_px_events",v)).join(", ")+".":""));
  if(U.tiktok)L.push("TikTok Pikseli"+(id("tiktok_pixel")?" ("+id("tiktok_pixel")+")":"")+": TikTok'un resmî Tag Manager şablonu (https://github.com/tiktok/gtm-template-pixel); önce temel kod kurulur. Events API ile birlikteyse aynı olay adı ve event_id (48 saat tekilleştirme)."+((sv("mk_tt_events")||[]).length?" Olaylar: "+(sv("mk_tt_events")||[]).map(v=>lbl("mk_tt_events",v)).join(", ")+".":""));
  if(U.linkedin)L.push("LinkedIn Insight Tag"+(id("linkedin_partner")?" (iş ortağı kimliği "+id("linkedin_partner")+")":"")+": Tag Manager'da “LinkedIn InsightTag 2.0” şablonu, Partner ID girilir (https://www.linkedin.com/help/lms/answer/65628)."+(id("linkedin_conv")?" Dönüşüm kimlikleri: "+id("linkedin_conv")+".":"")+((sv("mk_li_events")||[]).length?" Dönüşüm türleri: "+(sv("mk_li_events")||[]).map(v=>lbl("mk_li_events",v)).join(", ")+".":""));
  if(U.ms)L.push("Microsoft Advertising UET"+(id("ms_uet")?" ("+id("ms_uet")+")":"")+": Tag Manager'ın yerleşik “Microsoft Bing Ads” etiketi (https://support.google.com/tagmanager/answer/6106924).");
  if(U.pin)L.push("Pinterest Etiketi"+(id("pinterest_tag")?" ("+id("pinterest_tag")+")":"")+": Tag Manager'ın yerleşik “Pinterest Tag” şablonu; olay etiketlerinden önce temel kod tetiklenir (Tag Sequencing) (https://help.pinterest.com/en/node/1261).");
  if(U.x)L.push("X Pikseli"+(id("x_pixel")?" ("+id("x_pixel")+")":"")+": temel kod X Ads › Olay yöneticisi'nden alınır"+(id("x_events")?"; olay kimlikleri: "+id("x_events"):"")+". Sunucu tarafı Tag Manager kullanılıyorsa “X Ads Conversion API (Official)” şablonu (https://docs.x.com/x-ads-api/measurement/gtm-server-side); tekilleştirme anahtarı conversion_id.");
  if(U.clarity)L.push("Microsoft Clarity"+(id("clarity")?" ("+id("clarity")+")":"")+": yalnız analitik izni verilince yüklenir.");
  if(U.hotjar)L.push("Hotjar"+(id("hotjar")?" ("+id("hotjar")+")":"")+": yalnız analitik izni verilince yüklenir.");
  if(U.ym)L.push("Yandex Metrica"+(id("yandex_metrica")?" (sayaç "+id("yandex_metrica")+")":"")+": yalnız analitik izni verilince yüklenir; Webvisor (oturum kaydı) açıksa kişisel veri girilen alanlara ym-disable-keys, kişisel veri gösteren öğelere ym-hide-content sınıfı verilir (https://yandex.com/support/metrica/en/webvisor/settings).");
  if(L.length){H("Sosyal medya ve reklam etiketleri");S.push(L.map(x=>"- "+x).join("\n")+"\n\nBütün etiketler yalnız ilgili izin (pazarlama / analitik) verildikten sonra tetiklenir.")}}
 /* Alan adları (2026-12-02): ana adres + ek alan adları ve rolleri (v26-domains.js window.domList) */
 if(DM_SEL.domains&&typeof domList==="function"){let L=domList();if(L.length){H("Alan adları");let RL=Object.fromEntries((window.DOM&&DOM.ROLES)||[]),m=site||"";
  S.push("Esas adres: "+(m||"—")+"\n"+L.map(o=>"- "+o.d+": "+(RL[o.r]||o.r)+(o.r==="redirect"?" → "+(o.t||m||"esas adres")+" (301, yol ve sorgu korunur)":o.r==="locale"&&o.t?" — hreflang "+o.t:"")+(o.n?" ("+o.n+")":"")).join("\n")+"\n\nHer alan adı için DNS, sertifika ve HSTS ayrı kontrol edilir; yönlendirmeler tek adımda (zincirsiz) yapılır; e-posta göndermeyen alan adlarına SPF -all, Null MX ve DMARC p=reject kaydı eklenir; Search Console'da her alan adı ayrı mülk olarak doğrulanır.")}}
 /* MCP bağlantıları (2026-12-01): projede seçili MCP'ler + .mcp.json, kararlardan gelen ama eklenmemiş öneriler */
 if(DM_SEL.mcp&&typeof mcOn==="function"){let O=mcOn(),R=typeof mrList==="function"?mrList().filter(r=>!r.hidden&&!r.x.on):[];if(O.length||R.length){H("MCP bağlantıları");
  if(O.length){let F=O.filter(x=>typeof mcCfg==="function"&&mcCfg(x)),C=O.filter(x=>!(typeof mcCfg==="function"&&mcCfg(x)));
   S.push("Projede seçili bağlantılar: "+O.map(x=>x.name).join(", ")+"."+(F.length?" Claude Code için proje köküne aşağıdaki `.mcp.json` dosyası konur; ${…} ile gösterilen gizli değerler ortam değişkeninden okunur, e-postayla gönderilmez:\n\n"+mcJson():"")+(C.length?"\n\nClaude hesabına bağlayıcı olarak eklenecekler: "+C.map(x=>x.name).join(", ")+".":""))}
  if(R.length)S.push((O.length?"\n":"")+"Kararlara göre önerilen ama henüz projeye eklenmemiş bağlantılar (kullanıcı karar verecek): "+R.map(r=>r.x.name).join(", ")+".")}}
 if(DM_SEL.rules){let R=["gg_ga4_settings","mt_px_method","mt_px_settings","security_controls"].map(dmRule).filter(Boolean);if(R.length){H("Uyulacak proje kuralları");S.push(R.map(r=>"- "+r).join("\n")+"\nİçerik Güvenliği Politikası (CSP) kullanılıyorsa etiketlerin alan adları izin listesine eklenir.")}}
 /* Yapısal veri (2026-12-03, kullanıcı isteği: yeni schema türleri e-postada da çıksın) */
 if(DM_SEL.rules){let R=["schema_format","schema_types","schema_page_map"].map(dmRule).filter(Boolean);if(R.length){H("Yapısal veri (schema.org) kuralları");S.push(R.map(r=>"- "+r).join("\n"))}}
 if(DM_SEL.test){H("Doğrulama adımları");S.push(["Tag Assistant (tagassistant.google.com) ile GTM / Google etiketinin her sayfada bir kez yüklendiği ve onay durumunun doğru geçtiği kontrol edilir.",U.ga4?"GA4 › Yönetici › DebugView'da olayların ve parametrelerin geldiği görülür.":"",U.ads?"Google Ads › Dönüşümler'de her dönüşümün durumu “Kaydediliyor” olur; test dönüşümü yapılır.":"",U.meta?"Meta Olay Yöneticisi › Test Olayları'nda tarayıcı ve sunucu olaylarının tekilleştirildiği görülür.":"",U.tiktok?"TikTok Olay Yöneticisi'nde test olayları görülür.":"",U.linkedin?"LinkedIn Campaign Manager › Insight Tag durumu “Etkin” olur.":"","İzin verilmeden önce ağ sekmesinde reklam / analitik isteği gitmediği, izinden sonra gittiği kontrol edilir.","Sonuçlar ekran görüntüleriyle bize iletilir."].filter(Boolean).map((x,i)=>(i+1)+") "+x).join("\n"))}
 if(DM_SEL.prompt){H("Claude Code ile yapılacaksa hazır prompt");S.push("Aşağıdaki metni Claude Code'a verebilirsiniz:\n\n---\nBu projede ölçüm ve reklam etiketlerini kur. Önce kod tabanını incele: mevcut etiketleri, çerez izni aracını ve <head> şablonunu bul; değişiklik planını göster ve onay al. Sonra: (1) "+(U.gtm?"Google Tag Manager kodunu (yukarıdaki tek parça kod) bütün sayfalarda <head>'in en üstüne ekle":"Google etiketini <head>'e ekle")+"; (2) Onay Modu varsayılan komutunu bu koddan önce çalıştır, çerez aracının izin güncellemesini bağla; (3) olayları dataLayer.push ile gönder, her olaya benzersiz event_id ekle ve kişisel veriyi açık metin gönderme; (4) kimlikleri koda sabit yazma, yapılandırmadan oku; (5) CSP varsa gerekli alan adlarını ekle; (6) test ortamında Tag Assistant ve platformların test araçlarıyla doğrula, sonuçları rapor et. Kimlikler ve olaylar bu e-postadadır.\n---")}
 S.push("\nTeşekkürler,\n"+br);
 return{subj,body:S.join("\n").replace(/\n{3,}/g,"\n\n").trim()+"\n",miss:I.miss,to:String(dm.to||"").trim()}}
window.devMail=devMail;
function dmEml(m){let enc=s=>"=?UTF-8?B?"+btoa(unescape(encodeURIComponent(s)))+"?=",b64=s=>btoa(unescape(encodeURIComponent(s))).replace(/.{76}/g,"$&\r\n"),bd="----=_cortex_"+Date.now(),att=[];
 if(DM_SEL.rules){try{if(typeof ggSetupMd==="function"&&(sv("gg_services")||[]).length)att.push(["google-kurulum.md",ggSetupMd()])}catch(e){}try{if(typeof mtSetupMd==="function"&&(sv("mt_services")||[]).length)att.push(["meta-kurulum.md",mtSetupMd()])}catch(e){}try{if(typeof yzSetupMd==="function"&&(sv("yz_services")||[]).length)att.push(["yapay-zeka-kurulum.md",yzSetupMd()])}catch(e){}}
 let h=["X-Unsent: 1",m.to?"To: "+m.to:"","Subject: "+enc(m.subj),"MIME-Version: 1.0","Content-Type: multipart/mixed; boundary=\""+bd+"\"",""].filter((x,i)=>x||i===5).join("\r\n");
 let p=["--"+bd,"Content-Type: text/plain; charset=UTF-8","Content-Transfer-Encoding: base64","",b64(m.body)].concat(...att.map(([n,t])=>["--"+bd,"Content-Type: text/markdown; charset=UTF-8; name=\""+n+"\"","Content-Disposition: attachment; filename=\""+n+"\"","Content-Transfer-Encoding: base64","",b64(t)]),["--"+bd+"--",""]);
 return h+"\r\n"+p.join("\r\n")}
window.dmEml=dmEml;
function dmDraw(){let d=document.getElementById("dmDlg");if(!d)return;let m=devMail();d.querySelector(".dmPre").textContent="Konu: "+m.subj+"\n\n"+m.body;let w=d.querySelector(".dmWarn");w.hidden=!m.miss.length;w.textContent=m.miss.length?"Eksik kimlikler e-postada “ayrıca ileteceğimiz” diye listelenir: "+m.miss.join("; ")+".":"";d.querySelector(".dmSt").textContent=m.body.length.toLocaleString("tr")+" karakter"}
window.devMailOpen=function(){let old=document.getElementById("dmDlg");if(old)old.remove();let dm=state.devMail||{},d=document.createElement("dialog");d.id="dmDlg";d.className="dmDlg";d.setAttribute("aria-labelledby","dmT");
 d.innerHTML=`<form method="dialog"><div class="dmHd"><h2 id="dmT">Yazılımcıya e-posta: etiket kurulumu</h2><button class="btn" value="x" aria-label="Kapat">✕</button></div><div class="dmBody">
 <div class="dmGrid"><label>Alıcı e-posta<input class="control" type="email" id="dmTo" autocomplete="off" value="${E2(dm.to||"")}" placeholder="yazilimci@ornek.com"></label><label>Alıcının adı<input class="control" type="text" id="dmName" autocomplete="off" value="${E2(dm.name||"")}" placeholder="İsteğe bağlı"></label></div>
 <fieldset class="dmParts"><legend class="dmLeg">E-postaya girecek bölümler</legend>${DM_PARTS.map(([k,l])=>`<label><input type="checkbox" data-dmp="${k}"${DM_SEL[k]?" checked":""}> ${E2(l)}</label>`).join("")}</fieldset>
 <div class="dmWarn" role="status" hidden></div><pre class="dmPre" tabindex="0" aria-label="E-posta önizlemesi"></pre></div>
 <div class="dmFt"><span class="dmSt"></span><button type="button" class="btn" data-dm="copy">Kopyala</button><button type="button" class="btn" data-dm="eml">.eml indir</button><button type="button" class="btn primary" data-dm="mail">E-posta uygulamasında aç</button></div></form>`;
 document.body.appendChild(d);d.addEventListener("close",()=>d.remove());
 d.addEventListener("input",e=>{let t=e.target;if(t.dataset.dmp!==undefined){DM_SEL[t.dataset.dmp]=t.checked}else if(t.id==="dmTo"||t.id==="dmName"){if(projectReady()){let o={to:d.querySelector("#dmTo").value.trim(),name:d.querySelector("#dmName").value.trim()};if(o.to||o.name)state.devMail=o;else delete state.devMail;save()}}dmDraw()});
 d.addEventListener("click",async e=>{let b=e.target.closest("[data-dm]");if(!b)return;e.preventDefault();let m=devMail(),all="Konu: "+m.subj+"\n\n"+m.body,st=d.querySelector(".dmSt");
  if(b.dataset.dm==="copy"){try{await navigator.clipboard.writeText(all);st.textContent="Kopyalandı ✓"}catch(x){st.textContent="Kopyalanamadı — önizlemeden seçip kopyalayın"}}
  else if(b.dataset.dm==="eml"){mkSave(dmEml(m),(typeof exSlug==="function"?exSlug(dmBrand()):"proje")+"-etiket-kurulumu.eml","message/rfc822");st.textContent=".eml indirildi — e-posta uygulamasında taslak olarak açılır"}
  else{let long=m.body.length>1800;if(long){try{await navigator.clipboard.writeText(m.body)}catch(x){}}location.href="mailto:"+encodeURIComponent(m.to)+"?subject="+encodeURIComponent(m.subj)+"&body="+encodeURIComponent(long?"(E-posta metni panoya kopyalandı; buraya yapıştırın.)":m.body);st.textContent=long?"Metin uzun: panoya kopyalandı, e-postaya yapıştırın":"E-posta uygulaması açıldı"}});
 d.showModal();dmDraw()};
const DM_BTN=`<div class="dmBtnRow"><button type="button" class="btn primary" onclick="devMailOpen()">✉ Yazılımcıya e-posta hazırla</button><small>Kimlikler, kurulum kodu, olaylar, sosyal medya etiketleri ve Claude promptu tek e-postada.</small></div>`;
function dmMount(){let el=document.querySelector('.field[data-field-id="mk_ids"]');if(el&&!el.querySelector(":scope>.dmBtnRow")){let at=el.querySelector(":scope>.accField");if(at)at.insertAdjacentHTML("afterend",DM_BTN)}}
const _rf2=renderFields;renderFields=function(){let r=_rf2.apply(this,arguments);try{dmMount()}catch(e){}return r};
const _rfd2=refreshField;refreshField=function(){let r=_rfd2.apply(this,arguments);try{dmMount()}catch(e){}return r};
/* Dışa Aktar sayfasında da (2026-12-01, kullanıcı isteği): başlıktaki "Tümünü zip olarak indir"in yanına. */
function dmDlx(){let pg=document.getElementById("dlxPage");if(!pg)return;let put=()=>{let all=pg.querySelector('.dlxHead [data-a="all"]');if(!all||pg.querySelector(".dlxMail"))return;
 let w=document.createElement("div");w.className="dlxHeadActs";all.before(w);w.insertAdjacentHTML("beforeend",`<button type="button" class="btn dlxMail" onclick="devMailOpen()" title="Kimlikler, kurulum kodu, olaylar, sosyal medya etiketleri ve Claude promptu tek e-postada">✉ Yazılımcıya e-posta hazırla</button>`);w.append(all)};
 new MutationObserver(put).observe(pg,{childList:true});put()}
dmDlx();
["ggExportBox","mtExportBox","yzExportBox"].forEach(n=>{let o=window[n];if(typeof o==="function")window[n]=function(){let h=o.apply(this,arguments);return h?h+DM_BTN:h}});
/* --- 6) Çelişki denetimi (2026-12-01, kullanıcı isteği "Çelişkili kuralları kontrol et"): benzer kararların taramasında bulunan, aynı konuyu
   iki kararda farklı değerle yazabilen çiftler. Değer değiştirilmez; üst şeritteki sayaca ve iki karara uyarı gider. --- */
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],C="Çelişki",num=v=>{let n=parseFloat(String(v==null?"":v).replace(",","."));return isFinite(n)?n:null},cell=(k,c)=>{let v=sv(k);return v&&v.target?num(v.target[c]):null};
 let pm=sv("member_password_min"),pl=num(sv("password_min_length"));if(pm&&pl!==null&&+pm!==pl)W.push({id:"password_min_length",id2:"member_password_min",k:C,t:"Parola uzunluğu",m:"Parola Uzunluğu "+pm+" karakter, En Kısa Parola Uzunluğu "+pl+" karakter: kurallarda iki farklı alt sınır yazılıyor; ikisini aynı değere getirin (tek faktörlü girişte NIST SP 800-63B-4 en az 15 ister)."});
 let dr=sv("dr_targets"),bf=sv("backup_frequency");if(dr&&bf){if(dr==="rto4"&&["daily","weekly_full"].includes(bf))W.push({id:"dr_targets",id2:"backup_frequency",k:C,t:"RPO ve yedek sıklığı",m:"Felaket kurtarma hedefi RPO 1 saat, ama veritabanı yedeği "+(bf==="daily"?"günlük":"haftalık tam + günlük artımlı")+": en çok 1 saatlik veri kaybı için saatlik yedek ya da sürekli değişiklik günlüğü arşivi (PITR) gerekir."});
  if(["rto1","rto_min"].includes(dr)&&bf!=="continuous")W.push({id:"dr_targets",id2:"backup_frequency",k:C,t:"RPO ve yedek sıklığı",m:"Felaket kurtarma hedefi RPO "+(dr==="rto1"?"15 dakika":"sıfıra yakın")+", ama yedek sıklığı “sürekli değişiklik günlüğü arşivi” değil."})}
 let st=sv("slo_targets"),up=cell("slo_numbers","uptime_pct"),T={basic:99.5,standard:99.9,high:99.95};if(T[st]&&up!==null&&up!==T[st])W.push({id:"slo_numbers",id2:"slo_targets",k:C,t:"Erişilebilirlik hedefi",m:"Hizmet Seviyesi Hedefleri çalışma süresi ≥ %"+String(T[st]).replace(".",",")+" diyor, SLO Sayıları'nda erişilebilirlik %"+String(up).replace(".",",")+": iki kural farklı hedef yazıyor."});
 let rp=sv("backup_retention_plan");if(rp==="standard"){let d=cell("backup_gfs","daily"),w=cell("backup_gfs","weekly"),mo=cell("backup_gfs","monthly");if([[d,7],[w,4],[mo,12]].some(([x,y])=>x!==null&&x!==y))W.push({id:"backup_gfs",id2:"backup_retention_plan",k:C,t:"Yedek katmanları",m:"Yedek Saklama Planı “Katmanlı: 7 günlük, 4 haftalık, 12 aylık” iken Yedek Katmanları "+[d,w,mo].map(x=>x===null?"—":x).join(" / ")+": planı “Özel” yapın ya da sayıları plana eşitleyin."})}
 return W});
window.ID_MULTI=ID_MULTI;window.idParse=idParse;window.idJoin=idJoin;
})();
