/* Ek alan adları (2026-12-02, kullanıcı isteği: "bir şirketin birden fazla domain'i olabilir … bir markaya birden fazla domain
   eklenebilmeli"; kararlar: satır satır, rol seçmeli; bağlantılar yönlendirme ve SEO, DMARC, DNS / SSL / HSTS, doğrulama ve yazılımcı e-postası).
   Ana alan adı yine 1.1 Kimlik & Kurum › Canlı Site Adresi (domain_name). Yeni karar oc_domains "Ek Alan Adları" (textarea, hemen altında)
   satır düzenleyicisiyle çizilir; değer yine metin: her satır "alanadi.net | rol | hedef | not" (rol: redirect, site, locale, campaign,
   mail, parked; hedef: yönlendirmede adres / yol, ülke-dil sitesinde hreflang kodu).
   Çıktılar: ilgili karar verilmişse kuralının sonuna, verilmemişse Ek Alan Adları kuralına yazılır (iki yerde birden çıkmaz):
   yönlendirme → domain_www, site haritası / canonical → sitemap_policy, hreflang → locales, Search Console → gg_gsc_property,
   DMARC → dmarc_rollout, DNS → dns_provider, sertifika → ssl_mode, HSTS → hsts_preload (yoksa hsts_max_age), Meta alan adı doğrulaması →
   mt_px_settings. Yazılımcı e-postasına alan adı tablosu (v26-ids.js, DM_PARTS "Alan adları"). Test kancası window.DOM. */
(function(){
const FID="oc_domains";
const ROLES=[["redirect","Ana adrese yönlendirilir (301)"],["site","Aynı markanın ayrı sitesi"],["locale","Ülke / dil sitesi"],["campaign","Kampanya / ürün sitesi"],["mail","Yalnız e-posta gönderimi"],["parked","Savunma amaçlı, kullanılmıyor"]];
const RL=Object.fromEntries(ROLES);
const HOST=/^(?=.{3,253}$)([a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$/;
const clean=s=>String(s??"").replace(/[\r\n]+/g," ").replace(/\|/g,"/").trim();
function host(u){let h=String(u||"").trim().toLowerCase().replace(/^[a-z]+:\/\//,"").replace(/[\/?#].*$/,"").replace(/:\d+$/,"").replace(/\.$/,"").replace(/^www\./,"");return h}
function mainUrl(){let d=String(state.domain_name||"").trim();if(!d)return "";return /^https?:\/\//i.test(d)?d.replace(/\/+$/,""):"https://"+d.replace(/\/+$/,"")}
const mainHost=()=>host(state.domain_name).replace(/^www\./,"");
function parse(v){return String(v??"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean).map(x=>{let p=x.split("|").map(s=>s.trim());let r=RL[p[1]]?p[1]:(ROLES.find(z=>z[1]===p[1])||[])[0]||"redirect";return {d:host(p[0]),r,t:p[2]||"",n:p.slice(3).join(" / ")}}).filter(o=>o.d)}
function line(o){let d=host(o.d);if(!d)return "";let a=[d,o.r||"redirect",clean(o.t),clean(o.n)];while(a.length>2&&!a[a.length-1])a.pop();return a.join(" | ")}
const ser=L=>L.map(line).filter(Boolean).join("\n");
let DRAFT=null;
function rows(){let L=parse(state[FID]);if(DRAFT&&ser(DRAFT)===ser(L))return DRAFT;DRAFT=L.length?L:[{d:"",r:"redirect",t:"",n:""}];return DRAFT}
function list(){let f=FI[FID];if(!f)return [];try{if(!shown(f))return []}catch(e){return []}return parse(state[FID])}
window.domList=list;
function bad(o){let d=host(o.d);if(!d)return "";if(!HOST.test(d))return "Alan adı gibi görünmüyor. Örnek: ornekfirma.net";let m=mainHost();if(m&&(d===m||d==="www."+m))return "Bu, Canlı Site Adresi'nin kendisi; ek alan adı olarak yazmayın.";
 if(o.r==="locale"&&o.t&&!/^[a-z]{2,3}(-[A-Za-z]{2}|-\d{3})?$/.test(o.t))return "Dil / ülke kodu biçimi: de, de-DE, en-GB, ar-SA.";return ""}
function tLabel(r){return r==="redirect"?"Yönlendirme hedefi":r==="locale"?"Dil / ülke kodu (hreflang)":""}
function tPh(r){return r==="redirect"?(mainUrl()||"https://www.ornekfirma.com")+"  (boşsa ana adres)":r==="locale"?"de-DE":""}
function rowH(o,i){let n=i+1,b=bad(o),tl=tLabel(o.r);
 return `<div class="domRow" role="group" aria-label="Alan adı ${n}" data-j="${i}">
<label class="domC domD"><span class="domL">Alan adı</span><input class="control" type="text" inputmode="url" autocomplete="off" spellcheck="false" aria-label="Alan adı ${n}" placeholder="${E(i?"ornekfirma.net":"Örn. ornekfirma.net")}" value="${E(o.d)}" aria-invalid="${!!b}" oninput="domIn(${i},'d',this)"></label>
<label class="domC domR"><span class="domL">Rol</span><select class="control" data-native aria-label="Alan adı ${n} rolü" onchange="domIn(${i},'r',this)">${ROLES.map(([v,l])=>`<option value="${v}"${o.r===v?" selected":""}>${E(l)}</option>`).join("")}</select></label>
<label class="domC domT"${tl?"":" hidden"}><span class="domL">${E(tl||"Hedef")}</span><input class="control" type="text" autocomplete="off" spellcheck="false" aria-label="Alan adı ${n}: ${E(tl||"hedef")}" placeholder="${E(tPh(o.r))}" value="${E(o.t)}" oninput="domIn(${i},'t',this)"></label>
<label class="domC domN"><span class="domL">Not (isteğe bağlı)</span><input class="control" type="text" autocomplete="off" aria-label="Alan adı ${n}: not" placeholder="Örn. eski marka adı, kayıt yenileme Mart" value="${E(o.n)}" oninput="domIn(${i},'n',this)"></label>
<button type="button" class="domDel" aria-label="Alan adı ${n} satırını sil" title="Satırı sil" onclick="domDel(${i})">×</button>
<small class="domWarn" aria-live="polite"${b?"":" hidden"}>${E(b)}</small></div>`}
function editor(){let m=mainUrl();return `<div class="domEd"><p class="domMain">Ana alan adı: <b>${m?E(m):"henüz girilmedi"}</b> <span>(Canlı Site Adresi)</span></p><div class="domList">${rows().map(rowH).join("")}</div><button type="button" class="btn domAdd" onclick="domAdd()">+ Alan adı ekle</button></div>`}
function mount(root){let el=(root||document).querySelector('.field[data-field-id="'+FID+'"]');if(!el)return;let ta=[...el.querySelectorAll("textarea.control")].find(t=>!t.closest(".fnBox,.g8Box,.domEd"));
 let old=el.querySelector(".domEd"),h=document.createElement("div");h.innerHTML=editor();let ed=h.firstElementChild;
 if(old)old.replaceWith(ed);else if(ta){ta.hidden=true;ta.setAttribute("aria-hidden","true");let w=ta.closest(".wordHint")||ta;w.after(ed)}}
function store(){if(!requireProject())return false;let t=ser(DRAFT||[]);if(t)state[FID]=t;else delete state[FID];if(typeof faAuto==="function")faAuto(FID);save();renderRules();renderProgress();let f=FI[FID];if(f&&typeof refreshRule==="function")refreshRule(f);return true}
window.domIn=function(j,p,el){let L=rows();if(!L[j])return;let old=L[j][p];L[j][p]=el.value;if(p==="d")L[j].d=el.value;if(!store()){L[j][p]=old;el.value=old||"";return}
 let row=el.closest(".domRow");if(p==="r"){mount();return}if(row){let b=bad(L[j]),w=row.querySelector(".domWarn");if(w){w.textContent=b;w.hidden=!b}let di=row.querySelector(".domD input");if(di)di.setAttribute("aria-invalid",String(!!b))}};
window.domAdd=function(){if(!requireProject())return;rows().push({d:"",r:"redirect",t:"",n:""});mount();let r=document.querySelectorAll('.field[data-field-id="'+FID+'"] .domRow');let x=r[r.length-1];if(x)x.querySelector("input").focus()};
window.domDel=function(j){let L=rows();if(!L[j])return;let o=L.splice(j,1)[0];if(!L.length)L.push({d:"",r:"redirect",t:"",n:""});if(!store()){L.splice(j,0,o);return}mount()};
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{mount()}catch(e){}return r};
const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);if(id===FID||id==="domain_name")try{mount()}catch(e){}return r};
/* Çıktılar */
const by=r=>list().filter(o=>o.r===r);
const names=L=>L.map(o=>o.d).join(", ");
const live=id=>{let f=FI[id];try{return !!f&&shown(f)&&isset(f)}catch(e){return false}};
function outs(){let L=list();if(!L.length)return [];let m=mainUrl()||"esas adres",O=[];
 let R=by("redirect");if(R.length)O.push({to:["domain_www"],t:"Ek alan adları esas adrese tek adımda (zincirsiz) kalıcı 301 ile yönlendirilir; http / https ve www / www'suz bütün varyantlar, yol ve sorgu korunarak: "+R.map(o=>o.d+" → "+(o.t?(/^\//.test(o.t)?m+o.t:o.t):m)).join("; ")+"."});
 let W=L.filter(o=>["site","locale","campaign"].includes(o.r));
 O.push({to:["sitemap_policy"],t:"Site haritası ve canonical yalnız esas alan adının adreslerini gösterir"+(R.length?"; yönlendirilen alan adlarının ("+names(R)+") site haritası ve dizine eklenen sayfası olmaz":"")+(W.length?"; "+names(W)+" kendi site haritasını ve kendi canonical'ını kullanır, içerik iki alan adında birebir tekrarlanmaz":"")+"."});
 let Lc=by("locale");if(Lc.length)O.push({to:["locales"],t:"Ülke / dil alan adları hreflang ile ana siteye ve birbirine karşılıklı bağlanır (her sayfa kendini de listeler, x-default ana site): "+Lc.map(o=>o.d+(o.t?" ("+o.t+")":"")).join(", ")+"."});
 O.push({to:["gg_gsc_property"],t:"Search Console'da her ek alan adı için ayrı alan adı mülkü (sc-domain:) doğrulanır: "+names(L)+(R.length?"; yönlendirilenlerde dizin ve yönlendirme durumu izlenir"+(R.length?" (taşınan eski bir alan adıysa Adres Değişikliği aracı kullanılır)":""):"")+"."});
 let S=L.filter(o=>["site","locale","campaign","mail"].includes(o.r)),N=L.filter(o=>["redirect","parked"].includes(o.r));
 O.push({to:["dmarc_rollout"],t:(N.length?"Gönderim yapmayan ek alan adları kilitlenir — her biri için v=spf1 -all, Null MX (MX 0 .), boş DKIM ve _dmarc p=reject; sp=reject: "+names(N)+". ":"")+(S.length?"Gönderim yapan ek alan adları kendi SPF, DKIM ve _dmarc kaydını alır, ana alan adıyla aynı politika ve rapor adresiyle: "+names(S)+".":"")});
 O.push({to:["dns_provider"],t:"Ek alan adları da aynı DNS sağlayıcısında yönetilir ve kayıt süreleri otomatik yenilenir (kayıt kilidi açık, yenileme tarihleri takip edilir): "+names(L)+"."});
 let Web=L.filter(o=>o.r!=="mail"&&o.r!=="parked");if(Web.length)O.push({to:["ssl_mode"],t:"Web'de yanıt veren her ek alan adı için (yönlendirilenler ve www varyantları dahil) geçerli sertifika kullanılır; https://ek-alan → 301 sertifika hatası vermeden çalışır: "+names(Web)+"."});
 if(Web.length)O.push({to:["hsts_preload","hsts_max_age"],t:"HSTS başlığı her alan adında ayrı gönderilir (yönlendiren alan adı da); ön yükleme listesine başvurulacaksa her alan adı için ayrı başvurulur ve önce yönlendirme ile sertifika doğrulanır: "+names(Web)+"."});
 if(W.length)O.push({to:["mt_px_settings"],t:"Meta İşletme Yöneticisi'nde piksel ve reklam yayınlanan her ek alan adı ayrıca doğrulanır (DNS TXT ya da meta etiketi): "+names(W)+"; yönlendirilen alan adları doğrulanmaz."});
 return O}
function place(o){let t=o.to.find(live);return t||null}
/* Ek Alan Adları'nın kendi kuralı ruleBase'te (Ek açıklama gibi rule() eklemeleri korunur); hedef kararlara rule() sonunda eklenir */
const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(!f||f.id!==FID||!r)return r;try{let L=list();if(!L.length)return r;let O=outs(),own=O.filter(o=>!place(o)).map(o=>o.t),m=mainUrl();
  let base="Markanın ek alan adları"+(m?" (esas adres "+m+")":"")+": "+L.map(o=>o.d+" — "+RL[o.r]+(o.r==="redirect"?" → "+(o.t||m||"esas adres"):o.r==="locale"&&o.t?" ("+o.t+")":"")+(o.n?" ("+o.n+")":"")).join("; ")+".";
  return [base].concat(own).join(" ")}catch(e){return r}};
const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);if(!f||!r||f.id===FID)return r;try{let add=outs().filter(o=>place(o)===f.id).map(o=>o.t);return add.length?r+" "+add.join(" "):r}catch(e){return r}};
window.DOM={parse,ser,list,outs,ROLES};
})();
