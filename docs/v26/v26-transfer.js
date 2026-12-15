/* Yurt dışı aktarım sözleşmeleri rehberi (2026-12-01, kullanıcı isteği: "Yurt dışına veri aktarımı sözleşmeleri ile ilgili yönlendirmeler olmalı,
   örneğin Meta, Microsoft gibi şirketler ile sözleşme imzalanması gerektiği"). Kaynak docs/v26/v26-transfer.js → docs/v26/kimlik_ekle.py.
   Kararlardan (reklam kanalları, Google / Meta servisleri, analitik aracı, yayın platformu, CDN, DNS) ve Hizmet Kaydı'ndan projede kullanılan yurt
   dışı sağlayıcıları bulur; her biri için sağlayıcının kendi belgesinde Türkiye (KVKK) hükmü olup olmadığını, ne yapılacağını ve kaynağını gösterir:
   Gizlilik / Veri Koruma (privacy_regime) ve Hizmet Kaydı (svc_registry) kararlarında kutu (.trBox), Gizlilik / Veri Koruma kuralının sonunda cümle;
   Hizmet Kaydı'nda kişisel veri yurt dışında olup sözleşmesi imzalanmamış ya da bildirilmemiş sağlayıcı için sayaçta "Uyumsuzluk".
   Doğrulanan (2026-12-01, resmî kaynaklar — ayrıntı CLAUDE.md'de): 6698 m. 9/5 (beş iş günü), Yönetmelik m. 14 (RG 10.07.2024; metin değiştirilmez,
   bildirimi taraflar belirlemediyse veri aktaran yapar), Kurul kararı 2024/959 (dört standart sözleşme), 05.02.2025 duyurusu (ıslak / geçerli imza, imza
   tarihi, Türkçe metin, yetki belgesi, apostil / noter onaylı çeviri), Standart Sözleşme Bildirim Modülü (2024/1793), m. 18/1-d cezası 2026: 90.308 –
   1.806.177 TL, yeterlilik kararı yok (kvkk.gov.tr/Icerik/2053). Sağlayıcı belgeleri: Google Cloud DPA "Turkey" (isteğe bağlı ek koşullar, bildirim
   müşteride), Meta Küresel Veri Aktarma Eki "Türkiye" (İşletme Araçları Koşulları'yla otomatik), WhatsApp DTA "Türkiye"; Türkiye hükmü olmayanlar:
   Google Ads / Analytics veri işleme koşulları, Microsoft DPA, AWS DPA, Cloudflare DPA, TikTok, LinkedIn, Hotjar, HubSpot, Mailchimp, Salesforce.
   X, Pinterest, Zoom belgeleri açılamadı (doğrulanamadı). Meta / WhatsApp'ın tıklamayla kabul edilen atıf modelinin KVKK'nın imza şartlarını
   karşılayıp karşılamadığı doğrulanamadı — hukuk teyidi notu yazılır. */
(function(){
const E2=s=>E(String(s==null?"":s));
const sv=k=>{let f=FI[k];return f&&shown(f)?state[k]:undefined};
const has=(k,v)=>{let x=sv(k);return Array.isArray(x)?x.includes(v):x===v};
const txt=k=>{let x=sv(k);return Array.isArray(x)?x.join(" "):String(x==null?"":x)};
const KV="https://www.kvkk.gov.tr/SharedFolderServer/CMSFiles/";
const SCC=[["Veri sorumlusundan veri sorumlusuna","edfed565-f2bf-4826-ab0e-ec46e745da2d.pdf"],["Veri sorumlusundan veri işleyene","b531d656-9cea-4cdb-84ce-1ab92198c9b1.pdf"],
 ["Veri işleyenden veri işleyene","f2840ffa-4fcb-404f-ae01-573afb37ae85.pdf"],["Veri işleyenden veri sorumlusuna","014912d2-ee35-437e-95a9-dbb6f256e3e1.pdf"]];
const NO="Sağlayıcının veri işleme koşullarında Türkiye (KVKK) hükmü yok: KVKK standart sözleşmesinin uygun türü (çoğunlukla “veri sorumlusundan veri işleyene”) sağlayıcıyla ayrıca imzalanır ve şirketçe bildirilir.";
const V=[
 {k:"google_cloud",ad:"Google Cloud / Workspace",re:/google\s*(cloud|workspace)|firebase|bigquery|gcp/i,on:()=>has("gg_services","cloud")||/google/i.test(txt("deploy_platform")),tr:"var",
  act:"Cloud Veri İşleme Eki'ndeki “Turkey” bölümü (Türkiye standart sözleşmeleri) fatura adresi Türkiye'deyse isteğe bağlı ek koşul olarak ayrıca kabul edilir; KVKK'ya bildirim müşteride (beş iş günü).",url:"https://cloud.google.com/terms/data-processing-addendum"},
 {k:"google_ads",ad:"Google Ads / Google Analytics / Tag Manager",re:/google\s*(ads|analytics|tag)|ga4|gtm|adwords/i,on:()=>has("mk_ads_channels","google")||has("gg_services","ads")||has("gg_services","ga4")||has("analytics_tool","GA4"),tr:"yok",
  act:NO+" Google'ın reklam veri işleme / veri sorumlusu koşulları yalnız AB, BK, İsviçre, ABD eyaletleri, Brezilya ve Japonya eklerini içeriyor.",url:"https://business.safety.google/adsprocessorterms/"},
 {k:"meta",ad:"Meta (Pixel, Conversions API, reklam, Sayfa)",re:/meta|facebook|instagram|pixel/i,on:()=>has("mk_ads_channels","meta")||["pixel","ads","catalog","page","instagram","portfolio"].some(v=>has("mt_services",v)),tr:"var",
  act:"Meta Küresel Veri Aktarma Eki'nin “Türkiye” bölümü Türkiye standart sözleşmelerini atıfla dahil eder ve İşletme Araçları Koşulları kabul edilince imzalanmış sayılır; KVKK'ya bildirimi veri aktaran şirket yapar. Bu tıklamayla kabul modelinin KVKK'nın imza şartlarını (Türkçe metin, imza tarihi, yetki belgesi) karşılayıp karşılamadığı hukuk birimiyle teyit edilir.",url:"https://www.facebook.com/legal/terms/Privacy/GDTA"},
 {k:"whatsapp",ad:"WhatsApp Business",re:/whatsapp/i,on:()=>has("mt_services","whatsapp"),tr:"var",
  act:"WhatsApp Business Küresel Veri Aktarımı Ek Sözleşmesi'nin “Türkiye” bölümü (veri sorumlusundan veri işleyene) Business Koşulları'yla kabul edilir; bildirim şirkette; imza şartları hukuk birimiyle teyit edilir.",url:"https://www.whatsapp.com/legal/DTA"},
 {k:"microsoft",ad:"Microsoft (Clarity, Microsoft Advertising, Azure, 365)",re:/microsoft|clarity|azure|bing|office\s*365|m365/i,on:()=>has("mk_ads_channels","microsoft")||has("analytics_tool","Microsoft Clarity")||/azure/i.test(txt("deploy_platform")+" "+txt("cdn_provider")),tr:"yok",
  act:NO+" Microsoft Ürün ve Hizmetleri Veri Koruma Eki yalnız AB / BK / İsviçre maddelerini içeriyor.",url:"https://www.microsoft.com/licensing/docs/view/Microsoft-Products-and-Services-Data-Protection-Addendum-DPA"},
 {k:"aws",ad:"Amazon Web Services",re:/amazon\s*web|aws|cloudfront|amazon\s*ses|\bs3\b/i,on:()=>/aws|amazon|cloudfront/i.test(txt("deploy_platform")+" "+txt("cdn_provider")),tr:"yok",
  act:NO+" AWS veri işleme ekindeki standart maddeler yalnız GDPR verisi için geçerli.",url:"https://d1.awsstatic.com/legal/aws-dpa/aws-dpa.pdf"},
 {k:"cloudflare",ad:"Cloudflare",re:/cloudflare|turnstile/i,on:()=>/cloudflare/i.test(txt("deploy_platform")+" "+txt("cdn_provider")+" "+txt("dns_provider")+" "+txt("runtime")),tr:"yok",
  act:NO+" Cloudflare veri işleme eki yalnız AB / BK / İsviçre maddelerini içeriyor.",url:"https://www.cloudflare.com/cloudflare-customer-dpa/"},
 {k:"tiktok",ad:"TikTok for Business",re:/tiktok/i,on:()=>has("mk_ads_channels","tiktok"),tr:"yok",
  act:NO+" TikTok'un bölgeye özel koşulları ABD, AEA / İsviçre / BK, Brezilya ve Japonya'yı kapsıyor.",url:"https://ads.tiktok.com/i18n/official/policy/jurisdiction-specific-terms"},
 {k:"linkedin",ad:"LinkedIn (Insight Tag, reklam)",re:/linkedin/i,on:()=>has("mk_ads_channels","linkedin"),tr:"yok",act:NO,url:"https://www.linkedin.com/legal/l/dpa"},
 {k:"hotjar",ad:"Hotjar",re:/hotjar/i,on:()=>has("analytics_tool","Hotjar"),tr:"yok",act:NO,url:""},
 {k:"yandex_metrica",ad:"Yandex Metrica",re:/yandex|metri[ck]a/i,on:()=>has("analytics_tool","Yandex Metrica"),tr:"yok",act:NO+" Türkiye'deki müşteriler için sözleşen taraf Yandex'in İstanbul'daki şirketidir; Metrica koşullarında ve veri işleme sözleşmesinde verinin saklandığı ülke yazmaz, Yandex'in Türkiye gizlilik politikası Rusya dahil üçüncü ülkelere aktarımdan söz eder.",url:"https://yandex.com/legal/metrica_agreement/en/"},
 {k:"x",ad:"X (Twitter) Ads",re:/\bx\s*ads|twitter/i,on:()=>has("mk_ads_channels","x"),tr:"bilinmiyor",act:"Sağlayıcının veri işleme belgesi doğrulanamadı: Türkiye hükmü olup olmadığı sağlayıcıdan sorulur; yoksa KVKK standart sözleşmesi imzalanır ve bildirilir.",url:""},
 {k:"pinterest",ad:"Pinterest",re:/pinterest/i,on:()=>has("mk_ads_channels","pinterest"),tr:"bilinmiyor",act:"Sağlayıcının veri işleme belgesi doğrulanamadı: Türkiye hükmü olup olmadığı sağlayıcıdan sorulur; yoksa KVKK standart sözleşmesi imzalanır ve bildirilir.",url:""},
 {k:"other",ad:"",re:/^$/,on:()=>false,tr:"bilinmiyor",act:"",url:""}
];
const TRL={var:"Var",yok:"Yok",bilinmiyor:"Doğrulanamadı"};
function regRows(){let r=sv("svc_registry");return Array.isArray(r)?r.filter(x=>x&&String(x.name||"").trim()&&x.status!=="removed"):[]}
function used(){let R=regRows(),out=[];V.forEach(v=>{if(v.k==="other")return;let rows=R.filter(x=>v.re.test(String(x.name)));if(v.on()||rows.length)out.push({v,rows})});
 /* Hizmet Kaydı'nda yurt dışında kişisel veri işleyen ama tabloda olmayan sağlayıcılar */
 R.forEach(x=>{if(out.some(u=>u.rows.includes(x)))return;if(x.personal_data===true&&["eu","us","global","unknown"].includes(x.data_region))out.push({v:{k:"reg:"+x.name,ad:x.name,tr:"bilinmiyor",act:"Sağlayıcının veri işleme belgesinde Türkiye (KVKK) hükmü olup olmadığı kontrol edilir; yoksa KVKK standart sözleşmesinin uygun türü imzalanır ve şirketçe bildirilir.",url:""},rows:[x]})});
 return out}
const DPA={not_required:"Gerekmiyor",pending:"Bekliyor",signed:"İmzalandı",notified:"Bildirildi"};
function regSt(u){if(!u.rows.length)return "Hizmet Kaydı'nda yok";return u.rows.map(x=>DPA[x.dpa_status]||"Durum yazılmadı").join(", ")}
function box(){let U=used();if(!U.length)return "";let q=s=>E2(JSON.stringify(s));
 return `<details class="trBox" open><summary>Yurt dışı aktarım sözleşmeleri (KVKK m. 9) <small>${U.length} sağlayıcı</small></summary>
 <p>Kurul'un yeterlilik kararı yok; bu sağlayıcılara kişisel veri aktarımı için <b>standart sözleşme</b> gerekir. Sözleşme Kurul'un Türkçe metni değiştirilmeden (yalnız seçimlik maddeler) imzalanır, imza tarihleri yazılır, yetki belgeleri eklenir (yabancı belgede apostil, yabancı dildekinde noter onaylı çeviri) ve imzadan sonra <b>beş iş günü içinde</b> KVKK'nın Standart Sözleşme Bildirim Modülü'nden bildirilir — taraflar başka türlü belirlemediyse bildirimi <b>veri aktaran şirket</b> yapar. Bildirmemenin idari para cezası 2026'da 90.308 – 1.806.177 TL. Analitik ve reklam gibi sürekli aktarımlar arızi aktarım istisnalarına dayanamaz.</p>
 <div class="trTbl" role="table" aria-label="Sağlayıcılar"><div class="trRow trH" role="row"><span role="columnheader">Sağlayıcı</span><span role="columnheader">Türkiye hükmü</span><span role="columnheader">Yapılacak</span><span role="columnheader">Hizmet Kaydı</span></div>
 ${U.map(u=>`<div class="trRow" role="row"><span role="cell"><b>${E2(u.v.ad)}</b>${u.v.url?` <a href="${E2(u.v.url)}" target="_blank" rel="noopener noreferrer">belge ↗</a>`:""}</span><span role="cell" class="trTr tr-${u.v.tr}">${TRL[u.v.tr]}</span><span role="cell">${E2(u.v.act)}</span><span role="cell">${E2(regSt(u))}</span></div>`).join("")}</div>
 <p class="trLinks"><b>KVKK standart sözleşme metinleri:</b> ${SCC.map(([l,f])=>`<a href="${KV+f}" target="_blank" rel="noopener noreferrer">${E2(l)}</a>`).join(" · ")} · <a href="https://www.kvkk.gov.tr/Icerik/8170/Yurt-Disina-Kisisel-Veri-Aktariminda-Kullanilacak-Standart-Sozlesmelerde-Dikkat-Edilmesi-Gereken-Hususlara-Iliskin-Kamuoyu-Duyurusu" target="_blank" rel="noopener noreferrer">İmza ve bildirim şartları (05.02.2025)</a></p>
 <p class="trNote">Sözleşme durumunu Hizmet Kaydı'ndaki “Sözleşme (DPA) durumu” sütununda tutun (İmzalandı → Bildirildi). Bilgiler 1 Aralık 2026'da sağlayıcıların ve KVKK'nın resmî sayfalarından doğrulandı; hukuki değerlendirme yerine geçmez. ${sv("svc_registry")===undefined?"":`<button type="button" class="linkBtn" onclick="goToField('service_registry','svc_registry')">Hizmet Kaydı'na git →</button>`}</p></details>`}
function mount(){["privacy_regime","svc_registry"].forEach(id=>{let el=document.querySelector('.field[data-field-id="'+id+'"]');if(!el)return;let o=el.querySelector(":scope>.trBox"),h=box();if(!h){if(o)o.remove();return}
 let t=document.createElement("div");t.innerHTML=h;let n=t.firstElementChild;if(o){n.open=o.open;o.replaceWith(n)}else{let at=el.querySelector(":scope>.fnBox")||el.querySelector(":scope>.g8Box")||el.querySelector(":scope>.rule");if(at)at.before(n);else el.append(n)}})}
window.trMount=mount;window.trUsed=used;
const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{mount()}catch(e){}return r};
const _rfd=refreshField;refreshField=function(){let r=_rfd.apply(this,arguments);try{mount()}catch(e){}return r};
/* kural: Gizlilik / Veri Koruma kararına (verilmemişse Hizmet Kaydı'na) */
function sentence(){let U=used();if(!U.length)return "";return "Yurt dışı aktarım sözleşmeleri (KVKK m. 9; yeterlilik kararı yok): "+U.map(u=>u.v.ad+" — "+(u.v.tr==="var"?"sağlayıcının Türkiye hükmü kullanılır":u.v.tr==="yok"?"KVKK standart sözleşmesi ayrıca imzalanır":"Türkiye hükmü sağlayıcıdan sorulur")).join("; ")+". Standart sözleşme Kurul'un Türkçe metni değiştirilmeden imzalanır ve imzadan sonra beş iş günü içinde KVKK Standart Sözleşme Bildirim Modülü'nden şirketçe bildirilir; analitik ve reklam aktarımları arızi aktarım istisnasına dayanamaz; durum Hizmet Kaydı'nda tutulur."}
let trBusy=0;const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);if(!r||!f||trBusy)return r;let tgt=isset(FI.privacy_regime)&&shown(FI.privacy_regime)?"privacy_regime":"svc_registry";if(f.id!==tgt)return r;
 trBusy=1;try{let s=sentence();return s?r.replace(/\s*$/,"")+" "+s:r}finally{trBusy=0}};
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[];used().forEach(u=>u.rows.forEach(x=>{if(x.transfer_basis!=="kvkk_scc")return;if(x.personal_data===true&&["eu","us","global","unknown"].includes(x.data_region)&&!["signed","notified","not_required"].includes(x.dpa_status))
 W.push({id:"svc_registry",k:"Uyumsuzluk",t:"Aktarım sözleşmesi",m:x.name+" kişisel veriyi yurt dışında işliyor ama sözleşme durumu “İmzalandı” ya da “Bildirildi” değil: KVKK standart sözleşmesi imzalanıp beş iş günü içinde bildirilmeli."})
 else if(x.personal_data===true&&x.dpa_status==="signed")W.push({id:"svc_registry",k:"Eksik bilgi",t:"KVKK bildirimi",m:x.name+" sözleşmesi imzalandı ama KVKK'ya bildirildiği işaretlenmedi (imzadan sonra beş iş günü)."})}));return W});
})();
