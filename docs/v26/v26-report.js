/* 14. Rapor — arayüz (2026-12-16, kullanıcı isteği: "tüm bu süreci sistematik bir şekilde (doğru sıralama ile) cortexte yeni
   "Rapor" modülü açarak oluşturalım"; tasarım docs/rapor-sunum/README.md, içerik haritası ICERIK-HARITASI.md).
   - Menü alanı "report" (AREA), şerit düğmesi MODS'tan (data-mod="report", MT_NUM.report = 14), ≤ 900 px çekmecede #sideReportBtn.
   - RP_MAP = docs/rapor-sunum/rapor-haritasi.min.json (harita_uret.py üretir; arayuz_ekle.py yerleştirir — elle yazılmaz):
     kimlik paketi, renk rolleri, 14 belgenin slayt iskeleti (başlık, amaç, kararlar, atıf bölümleri, veri kaynağı, tekrar).
   - Rehber kartları: rp_scope'ta çalışma sırası; rp_d_* bölümlerinde belge kartı (okuyucu, sıklık, gizlilik, hazırlık, prompt);
     rp_output'ta "Belge promptları" (belge başına Kopyala / İndir / Önizle, hepsi tek dosya).
   - Prompt blokları: ROL VE GÖREV, BAĞLAM, KURUMSAL KİMLİK, DÖNEM, VERİ, BELGE AYARLARI, İSKELET, BİÇİM, KONTROL, ADIMLAR
     (+ Aylık Faaliyet Raporu'nda GEÇEN AYIN SÖZLERİ, Rapor Kaydı'ndan).
   - Uyarılar GR_EXTRA ile; FT_TOOLS.rp_prod_map ana ürün listesinden doldurur; pazarlama promptuna RAPOR VE SUNUM eklenir.
   - Deneme sonrası düzeltmeler (2026-12-21, gerçek projede uçtan uca Aylık Faaliyet Raporu denemesi): hesap kimlikleri ve rakip
     adları VERİ'de; dönem kapsanmıyorsa ne yapılacağı; tek teslim günü ve tek klasör; kaynaklar ve pazar yeri slaytları kararlara
     göre süzülür (SRC, scopeOut); verisi olmayan slaytlar tek tabloda; grafik renkleri açık HEX sırası (chartSeq); uzun kurallar
     kısa biçimde ve bir kez (brief, once). "Tam" ayrıntı düzeyinde kurallar kısaltılmaz.
   Test kancası window.RP = {md, all, ready, idMissing, period, warns, docs, now, out, seq}.
   Kaynak docs/v26/v26-report.{js,css} → docs/rapor-sunum/arayuz_ekle.py */
(function(){
const MAP=/*RP_MAP*/{}/*RP_MAP_END*/;
const DOCS=MAP.belgeler||[];
const on=id=>!!(FI[id]&&shown(FI[id]));
const arr=id=>on(id)&&Array.isArray(state[id])?state[id]:[];
const txt=v=>String(v==null?"":v).trim();
const R=id=>{let f=FI[id];return f&&on(id)&&isset(f)?rule(f):""};
const brand=()=>txt(state.mk_brand_name)||txt(state.project_name);
const site=()=>txt(state.domain_name);
const lines=s=>String(s||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
const ul=a=>a.filter(Boolean).map(x=>"- "+x).join("\n");
const same=(a,b)=>txt(a).toLocaleLowerCase("tr")===txt(b).toLocaleLowerCase("tr")&&txt(a)!=="";
const doc=id=>DOCS.find(d=>d.id===id);
const sel=()=>arr("rp_docs").map(doc).filter(Boolean);
const secName=id=>SI[id]?SI[id].name:id;
const RP={now:null};
const lbl=(id,v)=>String(lab(FI[id],v)).replace(/\s*\([^)]*\)\s*$/,"").trim();
const uniq=a=>[...new Set(a.filter(Boolean))];
/* ---------- kısa kural, tekrar etmeyen kural ---------- */
const isFull=d=>depth(d)==="full";
const first=t=>{let m=/^[\s\S]*?[^\d\s][.!?](?=\s+["“(]?[A-ZÇĞİÖŞÜ])/.exec(t);return m?m[0]:t};
/* ilk cümle (seçilen değerler) + kullanıcının Ek açıklaması; standart uygulama ayrıntısı düşer */
const brief=id=>{let f=FI[id];return f&&on(id)&&isset(f)?fnAdd(f,first(ruleBase(f)||rule(f))):""};
let SEEN=null;
/* reg=false: metin kısa yazıldı ve belgede tam hâli ayrıca geçecek; yer olarak kaydedilmez */
const once=(id,where,t,reg)=>{if(!t||!SEEN||reg===false)return t;if(SEEN.has(id))return `${FI[id].label}: bkz. ${SEEN.get(id)}.`;SEEN.set(id,where);return t};
const today=()=>RP.now?new Date(RP.now):new Date();
/* ---------- kurumsal kimlik ---------- */
const ID_REQ=["brand_color_primary","brand_color_dark","brand_color_light","brand_font_heading","brand_font_body","oc_logo"];
function idMissing(){return ID_REQ.filter(id=>FI[id]&&!isset(FI[id]))}
/* belge için kimlik zorunlu mu: outward (varsayılan) → haritada "zorunlu" olanlar; all → hepsi; warn → hiçbiri */
function idHard(d){let l=on("rp_id_level")&&state.rp_id_level?state.rp_id_level:"outward";return l==="all"?true:l==="warn"?false:d.km==="zorunlu"}
/* yalnız web arayüzünü ilgilendiren kimlik kararları; sunum ve raporda işe yaramaz */
const WEB_ID=["brand_font_source","brand_type_scale","brand_spacing","brand_shadow","brand_border_width","font_cyrillic","font_arabic"],WEB_DOC=["web","kreatif"],ID_BRIEF=["Biçim öğeleri","Kreatif kurallar"];
/* grafik serisi renkleri: tekrar eden renk bir kez; eksikler ana ve ikincil rengin tonları */
const hx=v=>{let m=/^#?([0-9a-f]{6})$/i.exec(txt(v));return m?"#"+m[1].toUpperCase():""};
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mix=(h,p)=>"#"+rgb(h).map(c=>Math.round(p<0?c*(1+p):c+(255-c)*p).toString(16).padStart(2,"0")).join("").toUpperCase();
const far=(a,b)=>rgb(a).reduce((t,c,i)=>t+Math.abs(c-rgb(b)[i]),0)>=60;
function chartSeq(){let c=id=>on(id)?hx(state[id]):"",p=c("brand_color_primary"),m=on("rp_id_chart")&&state.rp_id_chart||"brand_seq";if(!p)return null;
 let S=[],rep=[],add=(h,n)=>{if(h&&S.length<6&&S.every(x=>far(x[0],h)))S.push([h,n])};
 let base=[["ana renk",p],["ikincil renk",c("brand_color_secondary")],["vurgu rengi",c("brand_color_accent")]];
 if(m==="focus"){let n=c("brand_color_neutral")||"#8A8F98",v=base[2][1]||p;add(v,"yalnız öne çıkan seri");add(n,"nötr");add(mix(n,.35),"nötrün açık tonu");add(mix(n,-.35),"nötrün koyu tonu");add(mix(n,.65),"nötrün en açık tonu")}
 else{if(m==="mono")base.length=1;base.forEach(([n,h])=>{if(!h)return;let o=S.find(x=>!far(x[0],h));if(o)rep.push(`${n} (${h}) ${o[1]} ile aynı ya da çok yakın`);else S.push([h,n])});
  [["ana rengin açık tonu",p,.45],["ana rengin koyu tonu",p,-.35],["ikincil rengin açık tonu",m==="mono"?"":base[1][1],.45],["ana rengin en açık tonu",p,.7],["ana rengin en koyu tonu",p,-.6]].forEach(([n,h,k])=>h&&add(mix(h,k),n))}
 return {seq:S,rep}}
function chartBlock(){let q=chartSeq();if(!q||q.seq.length<2)return "";
 return "\nGrafik serisi sırası: "+q.seq.map(([h,n],i)=>`${i+1}. ${h} (${n})`).join("; ")+". Bir grafikte aynı rengi iki seri için kullanma."+(q.rep.length?" "+q.rep.map(x=>x.charAt(0).toLocaleUpperCase("tr")+x.slice(1)).join("; ")+"; bu yüzden sırada bir kez yer alır.":"")+" Açık tonlu seriye doğrudan etiket ekle; altıdan çok seri varsa grafiği böl."}
function idBlock(d){let out=[],miss=idMissing(),web=WEB_DOC.includes(d.id),full=isFull(d);
 (MAP.kimlik||[]).forEach(([g,ids])=>{let sh=!web&&!full&&ID_BRIEF.includes(g),L=ids.filter(id=>FI[id]&&on(id)&&isset(FI[id])&&(web||!WEB_ID.includes(id))).map(id=>once(id,"KURUMSAL KİMLİK",sh?brief(id):rule(FI[id]),!sh||MONTHLY.includes(d.id)));if(L.length)out.push(g+":\n"+ul(L))});
 let ch=chartBlock(),roles=(MAP.roller||[]).map(([k,v])=>k+": "+(ch&&k==="Grafik serileri"?"aşağıdaki “Grafik serisi sırası”; aynı metrik bütün belgelerde aynı renk":v));
 let h=idHard(d),ms=miss.map(id=>`[KİMLİK EKSİK: ${FI[id].label}]`);
 return "KURUMSAL KİMLİK\nRenk kodlarını, fontları ve logoyu yalnız aşağıdaki kararlardan al; bunların dışında renk ya da font kullanma. Değer yoksa tahmin etme.\n"
  +(out.length?out.join("\n"):"(Kurumsal kimlik kararı girilmedi.)")
  +"\n\nRenk rolleri:\n"+ul(roles)
  +(R("rp_id_contrast")?"\n"+R("rp_id_contrast"):"")+(R("rp_id_chart")?"\n"+R("rp_id_chart"):"")+ch
  +(ms.length?"\n\nEksik kimlik bilgileri: "+ms.join(", ")+"\n"+(h?"Bu belge kurumsal kimlik zorunlu belgelerdendir: eksikler tamamlanmadan belgeyi üretme; eksikleri listele ve kullanıcıdan iste.":"Eksik değerler için nötr yedek kullan (koyu gri metin, beyaz zemin, sistem fontu) ve kapakta “Kurumsal kimlik eksik” notu göster."):"")}
/* ---------- dönem ---------- */
const ym=d=>d.getFullYear()+"-"+String(d.getMonth()+1).padStart(2,"0");
const mname=d=>d.toLocaleDateString("tr-TR",{month:"long",year:"numeric"});
function period(){let t=today(),p=new Date(t.getFullYear(),t.getMonth()-1,1),pp=new Date(t.getFullYear(),t.getMonth()-2,1),y=new Date(t.getFullYear()-1,t.getMonth()-1,1),last=new Date(t.getFullYear(),t.getMonth(),0).getDate();
 return {key:ym(p),name:mname(p),days:last,prev:ym(pp),prevName:mname(pp),yoy:ym(y),yoyName:mname(y),ytd:p.getFullYear()+"-01 – "+ym(p)}}
const MONTHLY=["aylik","urunperf"];
function periodBlock(d){let P=period(),L=[];
 if(MONTHLY.includes(d.id)){L.push(`Raporlanan dönem: ${P.name} (${P.key}-01 – ${P.key}-${String(P.days).padStart(2,"0")}). Rapor her ay bir önceki takvim ayını kapsar.`);
  let C=arr("rp_compare"),cmp={prev:"önceki ay "+P.prevName+" ("+P.prev+")",yoy:"geçen yılın aynı ayı "+P.yoyName+" ("+P.yoy+")",ytd:"yılbaşından bugüne ("+P.ytd+")",target:"hedef (Yıllık plan hedeflerinin aylık payı)",trend12:"son 12 ay eğilimi"};
  L.push("Karşılaştırma: "+(C.length?C.map(c=>cmp[c]).filter(Boolean).join("; "):cmp.prev+"; "+cmp.yoy)+".")}
 else if(d.id==="aktivite")L.push(R("rp_horizons")||"Vadeler: kısa 0–90 gün, orta 3–12 ay, uzun 1–3 yıl.");
 else L.push("Belge tarihi: "+today().toLocaleDateString("tr-TR")+". Sayısal veri kullanılan slaytlarda dönemi ve kaynağı yaz.");
 ["rp_cutoff","rp_delivery","rp_money",MONTHLY.includes(d.id)?"rp_schedule":""].forEach(id=>{let r=id&&R(id);if(r)L.push(r)});
 let fq=R("rp_"+d.id+"_freq");if(fq)L.push(fq);
 if(MONTHLY.includes(d.id))L.push("Veri kesim ve teslim günü yalnız bu bloktakidir. Başka bir karar farklı bir hazırlık günü söylüyorsa bu blok geçerlidir.");
 return "DÖNEM\n"+ul(L)}
/* ---------- veri ---------- */
const TOOLS=["analytics_tool","analytics_primary","gg_services","gg_ds_sources","mk_st_tools","mk_st_primary","mk_st_mcp","mk_st_ai_vis","mk_listen_tools","mk_mail_tool","ml_esp","mo_engine","crm_sync","mk_ads_channels","mk_platforms","vp_sources","vp_conv_source"];
/* veri kaynağı adları Cortex kararlarına göre: karar verilmemişse haritadaki ad kalır; kararla dışlanan kaynak düşer ("") */
const has=(id,v)=>arr(id).includes(v);
const val=id=>on(id)&&state[id]!=null&&state[id]!==""?state[id]:null;
const MPS=["amazon","etsy","trendyol","hepsiburada","n11","ciceksepeti","pazarama","pttavm","idefix","dolap","classifieds","armut"];
/* pazar yeri: true = karar var, false = sorulmuş ve yok, null = hiç karar verilmemiş */
function mpUse(){if(val("si_mp_use")==="yes"||has("modules_extra","marketplace")||arr("mk_ads_channels").some(v=>MPS.includes(v))||has("vp_channels","marketplace_ads"))return true;
 return val("si_mp_use")==="no"||arr("modules_extra").length||arr("mk_ads_channels").length||arr("vp_channels").length?false:null}
const ecom=()=>has("modules_extra","ecommerce")||has("modules_extra","marketplace")||mpUse()?true:arr("modules_extra").length?false:null;
const adOn=(v,s)=>!arr("mk_ads_channels").length||has("mk_ads_channels",v)?s:"";
const anl=(re,gg,vp)=>{let A=arr("analytics_tool"),G=arr("gg_services"),V=arr("vp_sources");return A.some(x=>re.test(x))||re.test(val("analytics_primary")||"")||G.includes(gg)||V.includes(vp)?true:A.length||G.length?false:null};
const pick=(ids,skip)=>{let a=0,L=[];ids.forEach(id=>{let v=val(id);if(v==null||Array.isArray(v)&&!v.length)return;a=1;(Array.isArray(v)?v:[v]).forEach(x=>{if(!(skip||[]).includes(x))L.push(lbl(id,x))})});return a?uniq(L):null};
const agg=()=>{let v=val("rp_aggregator");return v&&v!=="none"?lbl("rp_aggregator",v):""};
const gsc=n=>{let p=val("rp_gsc_path");return "Search Console"+(n?` (${n})`:"")+(p==="aggregator"?" — "+(agg()||"toplayıcı MCP")+" ile":p==="csv"?" — aylık dışa aktarım dosyası":p==="bigquery"?" — BigQuery toplu aktarım":"")};
const engine=(v,wm,ai,s)=>{let E=arr("seo_engines");return !E.length||E.includes(v)||has("vp_sources",wm)||has("yz_monitor_set",ai)?s:""};
const seoT=()=>pick(["mk_st_tools"],["none","screamingfrog","awt"]);
const SRC=[
 [/^GA4 e-ticaret olayları/,s=>anl(/GA4/,"ga4","ga4")===false?"":ecom()===false?"GA4 anahtar etkinlikleri (form, telefon, WhatsApp; ürün ya da hizmet sayfasıyla)":s],
 [/^GA4/,s=>{if(anl(/GA4/,"ga4","ga4")!==false)return s;let L=(pick(["analytics_tool"],["GTM","Search Console","Microsoft Clarity","Hotjar","Other"])||[]).join(", ");return L}],
 [/^Search Console \+ Merchant/,s=>arr("gg_services").length&&!has("gg_services","merchant")||ecom()===false?gsc():s],
 [/^Search Console(?: \(BigQuery[^)]*\))?$/,()=>gsc()],[/^Search Console \((.+)\)$/,(s,m)=>gsc(m[1])],
 [/^Microsoft Clarity/,s=>{let A=arr("analytics_tool");if(!A.length)return s;return uniq([A.includes("Microsoft Clarity")||accOf("clarity")?"Microsoft Clarity":"",A.includes("Hotjar")||accOf("hotjar")?"Hotjar":""]).join(", ")}],
 [/esas araç/,s=>{let p=val("mk_st_primary");if(p==="gsc")return gsc("esas")+((seoT()||[]).length?", seçili SEO araçları (yardımcı, tahmin etiketiyle)":"");if(p&&p!=="other")return lbl("mk_st_primary",p)+" (esas araç)";let L=seoT();return L?L.join(", "):s}],
 [/^Ahrefs Brand Radar/,s=>{let v=arr("mk_st_ai_vis");if(v.length)return uniq([v.includes("brandradar")?"Ahrefs Brand Radar":"",v.includes("semrushai")?"Semrush AI Visibility":"",v.includes("aio")?"AI Overviews (SERP özelliği)":""]).join(", ");let L=seoT();return L?uniq([has("mk_st_tools","ahrefs")?"Ahrefs Brand Radar":"",has("mk_st_tools","semrush")?"Semrush AI Visibility":""]).join(", "):s}],
 [/^Ahrefs \/ Semrush/,s=>{let L=seoT();return L?L.length?L.join(", ")+(/tahmin/.test(s)?" (tahmin etiketiyle)":""):"":s}],
 [/^Bing /,s=>engine("bing","bing_wmt","bing_ai",s)],[/^Yandex /,s=>engine("yandex","yandex_wmt","yandex",s)],
 [/^Google İşletme Profili \(/,s=>arr("gg_services").length&&!has("gg_services","gbp")&&!accOf("gbp_place")?"":s],
 [/^Google Ads (MCP|ürün)/,s=>adOn("google",s)],
 [/^Meta \(/,()=>adOn("meta",agg()?`Meta Ads (${agg()})`:val("rp_aggregator")==="none"?"Meta Ads (dışa aktarım dosyası)":"Meta Ads (Windsor.ai / Supermetrics)")],
 [/^Meta katalog/,s=>adOn("meta",s)],[/^LinkedIn$/,()=>adOn("linkedin","LinkedIn Ads")],[/^TikTok$/,()=>adOn("tiktok","TikTok Ads")],
 [/^ilgili reklam platformu/,s=>arr("mk_ads_channels").length?pick(["mk_ads_channels"],MPS.concat("google","meta","linkedin","tiktok","none")).join(", "):s],
 [/^pazar yeri/,s=>mpUse()===false?"":s],
 [/^Metricool$/,s=>agg()?`organik sosyal medya hesapları (${agg()})`:s],
 [/^Mailchimp/,s=>{let L=pick(["mk_mail_tool","ml_esp","mo_engine"],["other","builtin"]);return L?L.length?L.join(", "):"sistemin kendi gönderim kayıtları":FI.mk_mail_on&&state.mk_mail_on===false?"":s}],
 [/^(Brand24|dinleme aracı)/,s=>{if(state.mk_listen_on===false)return "";let L=pick(["mk_listen_tools"],["manual"]);return L?L.length?L.join(", "):"elle dinleme kayıtları":s}],
 [/sipariş sistemi/,s=>{let v=val("rp_sales_source");return v==="crm"?"CRM'de kazanılan fırsatlar":v==="erp"?"muhasebe / ERP":ecom()===false&&!v?"satış ve ciro kaydı (CRM ya da muhasebe)":s}],
 [/^yeni karar: (.+)/,(s,m)=>"kullanıcıdan istenecek bilgi: "+m[1]]];
function accOf(k){let f=FI.mk_ids,v=f&&on("mk_ids")&&state.mk_ids;return v&&typeof v==="object"?txt(v[k]):""}
function srcs(L){return uniq((L||[]).map(s=>{for(let [re,fn] of SRC){let m=re.exec(s);if(m)return fn(s,m)}return s}))}
/* kararla kapsam dışı kalan slaytlar; kullanıcı bölümü kendisi seçtiyse kalır */
const MP_WHY="Cortex'te pazar yeri satışı ya da reklamı kararı yok";
const OUT={"Pazar yeri satışları ve reklamları":()=>mpUse()===false&&MP_WHY,"Pazar yeri mağazaları":()=>mpUse()===false&&MP_WHY,
 "Pazar yeri ve ilan portalı reklamları":()=>val("si_mp_use")==="no"&&MP_WHY,
 "Pazar Yeri (Çok Satıcılı) Modülü":()=>arr("modules_extra").length&&!has("modules_extra","marketplace")&&"Ek Modüller'de çok satıcılı pazar yeri seçilmedi",
 "Marka dinleme":()=>state.mk_listen_on===false&&"Marka ve Sektör Dinleme kapalı"};
function scopeOut(d){let P=partsOf(d);return P?[]:slides(d).filter(s=>OUT[s[0]]).map(s=>[s[0],OUT[s[0]]()]).filter(x=>x[1])}
/* rapor verisinin çekileceği hesaplar */
const ACC=["ga4","ga4_property","search_console","gads_customer","merchant","gbp_place","meta_ad_account","meta_page","meta_ig","youtube_channel","linkedin_page","linkedin_ad_account","tiktok_ad_account","ms_ads_account","x_ad_account","pinterest_ad_account","clarity","hotjar","plausible","yandex_metrica","amazon_seller","amazon_ads_profile","trendyol_seller","hepsiburada_merchant"];
function accBlock(){let L=((FI.mk_ids||{}).accounts||[]).filter(a=>ACC.includes(a.k)&&accOf(a.k)).map(a=>a.label+": "+accOf(a.k));
 let G=[["analytics_tool","GA4","ga4_property","Google Analytics 4 mülkü"],["mk_ads_channels","google","gads_customer","Google Ads"],["mk_ads_channels","meta","meta_ad_account","Meta Ads"],["mk_ads_channels","linkedin","linkedin_ad_account","LinkedIn Ads"],["mk_ads_channels","tiktok","tiktok_ad_account","TikTok Ads"],["mk_ads_channels","microsoft","ms_ads_account","Microsoft Ads"]].filter(x=>has(x[0],x[1])&&!accOf(x[2])).map(x=>x[3]);
 return L.length?"\n\nVerinin çekileceği hesaplar (yalnız bunlar; bağlantıda başka hesap ya da mülk görünürse kullanma, kullanıcıya sor):\n"+ul(L)+(G.length?`\nKimliği Cortex'te girilmemiş: ${G.join(", ")}. Veri çekmeden önce kullanıcıdan iste.`:"")
  :"\n\nHesap kimlikleri Cortex'te girilmedi (Ortak Bilgiler › Dijital Hesaplar). Veri çekmeden önce doğru hesap ve mülkü kullanıcıya onaylat."}
const rivalDoc=d=>picked(d).some(s=>/rakip|rakib|rekabet/i.test(s[0])||(s[3]||[]).some(x=>/^(rv_|mk_comp$|oc_rivals$)/.test(x)));
function rivalBlock(d){if(!rivalDoc(d)||typeof ocRivals!=="function")return "";let L=ocRivals();
 return L.length?"\n\nRakipler (Ortak Bilgiler; yalnız bu liste):\n"+ul(L.map(x=>[x.ad||x.name,x.url,x.tur||x.type].filter(Boolean).join(" | "))):"\n\nRakip listesi Cortex'te boş; rakip slaytlarını yazmadan önce rakip adlarını kullanıcıdan iste."}
const DATA_R=["rp_access","rp_aggregator","rp_gsc_path","rp_ads_path","rp_sales_source","rp_cost","rp_raw_store"];
function slides(d){return (d.sl||[]).filter(s=>s[0]!=="§")}
function needs(d){return uniq(picked(d).flatMap(s=>srcs(s[4])))}
function dataBlock(d){let N=needs(d),full=isFull(d),mon=MONTHLY.includes(d.id),ft=full||["web","kurulum"].includes(d.id),T=TOOLS.map(id=>once(id,"VERİ",ft?R(id):brief(id),ft||mon)).filter(Boolean),A=DATA_R.map(R).filter(Boolean);
 return "VERİ\nVeriye yalnız okuma izniyle eriş. Anahtar, şifre ya da erişim jetonu isteme ve belgeye yazma. Veri yoksa sayı uydurma; ilgili yere [VERİ YOK: neden] yaz. Tahmin ve modellenmiş veriyi “tahmin” etiketiyle göster. Kişisel veri yalnız toplu sayı olarak girer."
  +(N.length?"\n\nBu belgenin olası veri kaynakları (yalnız erişilebilenleri kullan; erişilemeyeni [VERİ YOK] olarak not et):\n"+ul(N):"")
  +(N.length?accBlock():"")+rivalBlock(d)
  +(mon?"\n\nDönem kapsamı — veri çekildikten hemen sonra, her kaynak için denetle:\n"+ul(["Çekilen ilk ve son günü yaz; raporlanan ayın bütün günleri ve karşılaştırma dönemleri var mı bak.",
   "Eksikse sırayla öteki erişim yollarını dene: platformun kendi MCP'si, toplayıcı, arayüzden dışa aktarılan dosya. Her birinin geçmişe erişim sınırını not et.",
   "Yine eksikse taslağa geçmeden kullanıcıya söyle: hangi kaynak, hangi günler, hangi dosya gerekli.",
   "Kullanıcı eksik veriyle devam derse belge adını “Aylık” diye yazma; kapağa ve her sayıya kapsanan tarih aralığını yaz. Kapsanmayan karşılaştırma [VERİ YOK: dönem kapsanmıyor] kalır; farklı uzunluktaki dönemler kıyaslanmaz, eksik günler tahminle tamamlanmaz."]):"")
  +(T.length?"\n\nCortex'te seçilmiş araçlar ve kaynaklar:\n"+ul(T):"\n\nCortex'te araç kararı yok; kullanıcıdan hangi kaynakların erişilebilir olduğunu sor.")
  +(A.length?"\n\nErişim ve saklama kuralları:\n"+ul(A):"")}
/* ---------- iskelet ---------- */
function partsOf(d){let f=FI["rp_"+d.id+"_parts"],v=arr("rp_"+d.id+"_parts");if(!f||!v.length)return null;
 return new Set((f.options||[]).filter(o=>v.includes(o.value)).map(o=>String(o.label).replace(/\s*\(önerilen\)/g,"")))}
function depth(d){return on("rp_"+d.id+"_depth")&&state["rp_"+d.id+"_depth"]||"standard"}
function picked(d){let P=partsOf(d),X=new Set(scopeOut(d).map(x=>x[0]));return slides(d).filter(s=>P?s[0]==="Kapak"||P.has(s[0]):!X.has(s[0]))}
function decStat(d){let set=0,tot=0;picked(d).forEach(s=>(s[2]||[]).forEach(id=>{let f=FI[id];if(!f||!shown(f))return;tot++;if(isset(f))set++}));return {set,tot}}
function skel(d){let P=partsOf(d),dp=depth(d),out=[],pend=null,n=0,X=scopeOut(d),XN=new Set(X.map(x=>x[0])),mon=MONTHLY.includes(d.id),sh=mon&&dp!=="full",hasAtf=false;
 (d.sl||[]).forEach(s=>{if(s[0]==="§"){pend=s[1];return}
  if(P&&s[0]!=="Kapak"&&!P.has(s[0])||XN.has(s[0]))return;
  if(pend){out.push("\n### "+pend);pend=null}
  n++;let [t,a,fids,atf,veri,rep]=s,L=[],miss=[];
  (fids||[]).forEach(id=>{let f=FI[id];if(!f||!shown(f))return;if(isset(f)){let t=once(id,n+". slayt",sh?brief(id):rule(f));L.push(mon&&/iş günü/.test(t)?t.replace(/\s+$/,"")+" (Gün için DÖNEM bloğu geçerlidir.)":t)}else miss.push(f.label)});
  let row=`${n}. ${t}${a?" — "+a:""}`;
  if(rep)row+=`\n   Tekrar: ${rep}.`;
  if(L.length)row+="\n"+L.map(x=>"   - "+x).join("\n");
  if(miss.length&&dp!=="summary")row+=dp==="full"?"\n"+miss.map(x=>`   - [KARAR YOK: ${x}]`).join("\n"):`\n   - [KARAR YOK: ${miss.join(", ")}]`;
  veri=srcs(veri);if(atf&&atf.length)hasAtf=true;
  if(atf&&atf.length)row+=`\n   İlgili Cortex bölümleri: ${atf.map(secName).join(", ")}.`;
  if(veri&&veri.length)row+=`\n   Veri: ${veri.join(", ")}.`;
  out.push(row)});
 let dt={summary:"Özet: slayt başına en çok 3 madde, yalnız ana sayılar.",standard:"Standart: slayt başına 3–6 madde, gerekli yerde bir grafik ya da tablo.",full:"Tam: her slaytta ayrıntı, kaynak notu ve konuşmacı notu; gerekirse ek slayt."}[dp];
 let last=picked(d).some(s=>s[0]==="Eksik veri ve notlar")?"“Eksik veri ve notlar” slaydındaki":"son slayttaki";
 return "İSKELET\nSlaytları bu sırayla üret. [KARAR YOK: …] olan yerde varsayım yazma; slayta “Karar bekleniyor” notu koy ve sonunda listele. Derinlik — "+dt
  +(mon?`\nHiç verisi olmayan slaydı ayrı sayfa yapma: başlığını, nedenini ve gereken veriyi ${last} tek tabloda topla. Verisinin bir bölümü olan slayt yerinde kalır ve eksiği üzerinde yazar. Kapak ve yönetici özeti her durumda üretilir.`:"")
  +(sh?"\nKararlar kısa biçimde yazıldı (seçilen değerler ve ek açıklamalar). Tam metin gerekirse kullanıcıdan Cortex'teki Proje Kuralları'nı iste.":"")
  +(hasAtf?"\n“İlgili Cortex bölümleri” bu slaytla ilgili ayrıntının Cortex'teki yeridir; içeriği bu promptta olmayabilir. Gerekirse kullanıcıdan o bölümün kararlarını iste; gelmezse [VERİ YOK: Cortex bölümü paylaşılmadı] yaz, tahmin etme.":"")
  +(X.length?"\nKapsam dışı (slayt üretme, kontrol listesinde bir satırla belirt): "+X.map(([t,w])=>`${t} — ${w}`).join("; ")+".":"")
  +"\n"+out.join("\n")}
/* ---------- belge ayarları, biçim, kontrol, adımlar ---------- */
function docRules(d){return F.filter(f=>f.section==="rp_d_"+d.id&&f.id!=="rp_"+d.id+"_parts"&&isset(f)&&shown(f)).map(rule)}
function formBlock(d){let L=["rp_language","rp_filename","rp_id_cover","rp_id_template","rp_privacy","rp_approval","rp_owner"].map(R).filter(Boolean);
 L.unshift(`Gizlilik sınıfı: ${d.gz}.`);
 return "BİÇİM VE TESLİM\n"+ul(L)}
function checkBlock(d){return "KONTROL — teslimden önce\n"+ul([
 "Her sayının kaynağı ve dönemi yazılı; araçlar arasında fark varsa ikisi de ve fark nedeni not edildi.",
 "Renkler ve fontlar yalnız KURUMSAL KİMLİK bloğundan; metin / zemin kontrastı seçilen düzeyde.",
 "Uydurulmuş sayı, müşteri adı, alıntı ya da logo yok; [VERİ YOK] ve [KARAR YOK] notları sonda listelendi.",
 MONTHLY.includes(d.id)?"Her kaynağın kapsadığı tarih aralığı yazılı ve raporlanan ayla aynı; aynı değilse belge adı ve kapak bunu söylüyor.":"",
 "Gizlilik kararları uygulandı; "+d.gz+" belgesine girmemesi gereken bilgi çıkarıldı.",
 MONTHLY.includes(d.id)?"Önceki raporun “gelecek ay” maddelerinin durumu yazıldı ve yeni taahhütler Rapor Kaydı'na eklenecek biçimde listelendi.":"",
 "Dosya adı ve sürüm seçilen kurala uygun; onay akışı tamamlanmadan belge gönderilmedi."])}
const STEP={collect:"Veriyi topla ve doğrula: VERİ bloğundaki kaynaklardan dönemin verisini çek, ham veriyi seçilen yere kaydet, dönem kapsamını denetle, kaynaklar arası farkları ve eksikleri listele; onayımı bekle.",
 draft:"Taslağı oluştur: İSKELET sırasıyla slaytları yaz, KURUMSAL KİMLİK'i uygula, her sayıya kaynak notu ekle.",
 exec_summary:"Yönetici özeti: tek sayfada en önemli 3–5 sonuç, risk ve karar bekleyen konular.",
 notes:"Konuşmacı notları: her slayt için 2–4 cümle; slaytta yazmayanı anlat, sayıların bağlamını ver.",
 critique:"Eleştirel okuma: belgeyi okuyucu gözüyle sına — eksik kanıt, çelişki, gereksiz slayt, yanlış yorumlanabilecek grafik; düzeltmeleri uygula.",
 email:"Gönderim e-postası: okuyucuya kısa e-posta taslağı — amaç, üç ana sonuç, istenen karar ya da onay, ek."};
/* tek klasör düzeni: raporlar/<dönem>/ — ham veri "Ham Veri Kaydı" kararına göre */
function folder(d){let k=MONTHLY.includes(d.id)?period().key:ym(today()),st=val("rp_raw_store"),b=`raporlar/${k}/`;
 return `Belgeyi proje klasöründe ${b}${d.id}/ altına, ham veriyi ${st==="drive"?`Google Drive'da ${b}veri/ klasörüne`:st==="bigquery"?"BigQuery tablosuna (dönem sütunuyla)":`${b}veri/ altına`} yaz; başka klasör açma.`}
function stepBlock(d){let S=arr("rp_steps");if(!S.length)S=["collect","draft","exec_summary","critique"];
 let env=on("rp_exec")&&state.rp_exec||"claude_code",E2={claude_code:"Claude Code'da çalış. "+folder(d),claude_ai:"claude.ai'da çalış: verileri bağlı bağlayıcılarla oku; dosyaları sohbete ek olarak üret.",prompt_only:"Yalnız metin üret: slayt metinlerini ve grafik tariflerini Markdown olarak ver."}[env];
 return "ADIMLAR\n"+E2+" Her adımın sonunda kısa rapor ver ve onayımı bekle.\n"+S.map((k,i)=>(i+1)+". "+(STEP[k]||k)).join("\n")}
function promises(){let P=period(),L=(Array.isArray(state.rp_log)?state.rp_log:[]).filter(r=>r&&r.doc==="aylik"&&txt(r.promises)&&txt(r.period)<P.key).sort((a,b)=>txt(b.period).localeCompare(txt(a.period)));
 if(!L.length)return "GEÇEN AYIN SÖZLERİ\nRapor Kaydı'nda önceki aya ait taahhüt yok; slayta “İlk rapor — önceki taahhüt yok” yaz.";
 return `GEÇEN AYIN SÖZLERİ (Rapor Kaydı, ${L[0].period})\nHer madde için yapıldı / kısmen / yapılmadı ve nedenini yaz:\n`+ul(lines(L[0].promises))}
function ctxBlock(){let L=[brand()?"Marka: "+brand():"",site()?"Site: "+site():"",R("project_summary"),R("sector"),R("business_model"),R("operating_region")];
 return "BAĞLAM\n"+ul(L)}
const reader=s=>{let i=s.replace(/\([^)]*\)/g,m=>"_".repeat(m.length)).lastIndexOf(", ");return i<0?s:s.slice(0,i)+" ve "+s.slice(i+2)};
function md(id){let d=doc(id);if(!d)return "";SEEN=new Map();try{return mdText(d)}finally{SEEN=null}}
function mdText(d){
 let A=[`# ${d.ad}${brand()?" — "+brand():""}`,
  `ROL VE GÖREV\n${reader(d.ok)} için “${d.ad}” belgesini hazırlayan kıdemli bir pazarlama ve raporlama uzmanısın. Belge Cortex kararlarından üretilir; kararlarla çelişen ya da kararda olmayan bilgi ekleme. Sıklık: ${d.sk}.`,
  ctxBlock(),idBlock(d),periodBlock(d),dataBlock(d)];
 let BR=docRules(d);if(BR.length)A.push("BELGE AYARLARI\n"+ul(BR));
 if(d.id==="aylik")A.push(promises());
 A.push(skel(d),formBlock(d),checkBlock(d),stepBlock(d));
 return A.join("\n\n")+"\n"}
function all(){let L=sel();return L.length?L.map(d=>md(d.id)).join("\n\n---\n\n"):""}
const fname=id=>{let b=(typeof exSlug==="function"&&exSlug(brand()))||"proje";return id?`${b}-${id}-prompt.md`:`${b}-rapor-promptlari.md`};
/* ---------- hazırlık ---------- */
function ready(id){let d=doc(id),s=decStat(d),m=idMissing(),h=idHard(d);
 let st=m.length&&h?"block":(s.tot&&s.set/s.tot<.5)||m.length?"warn":"ok";
 return {slides:picked(d).length,set:s.set,tot:s.tot,miss:m.length,hard:h,st}}
const ST_T={ok:"Hazır",warn:"Eksikler var",block:"Kimlik eksik"};
function readyTxt(id){let r=ready(id);return `${r.slides} slayt · ${r.set}/${r.tot} karar${r.miss?` · ${r.miss} kimlik eksiği`:""}`}
/* ---------- kartlar ---------- */
const btns=id=>`<div class="mkBtns"><button type="button" class="btn" data-v26="view" onclick="rpCopy(this,'${id}')">Kopyala</button><button type="button" class="btn" data-v26="view" onclick="rpDl('${id}')">İndir</button><button type="button" class="btn" data-v26="view" aria-expanded="false" onclick="rpPrev(this,'${id}')">Önizle</button></div><pre class="lnPrevBox rpPrev" hidden></pre>`;
function idWarn(){let m=idMissing();return m.length?`<p class="rpWarn">Kurumsal kimlikte eksik: ${m.map(id=>`<button type="button" data-v26="view" onclick="goToField('${FI[id].section}','${id}')">${E(FI[id].label)}</button>`).join(", ")}.</p>`:""}
function outBox(){let L=sel();
 if(!L.length)return `<section class="gCard mkExport rpOut" id="rpOut"><h3>Belge promptları</h3><p>Henüz belge seçilmedi. <button type="button" class="btn" data-v26="view" onclick="goToField('rp_scope','rp_docs')">Üretilecek belgeleri seç</button></p></section>`;
 const row=d=>{let r=ready(d.id);return `<li class="vpStage rpDoc"><div><b>${E(d.ad)} <span class="rpSt rpSt-${r.st}">${ST_T[r.st]}</span></b><span>${E(d.ok)} · ${E(d.sk)} · ${E(readyTxt(d.id))}</span></div>${btns(d.id)}</li>`};
 return `<section class="gCard mkExport rpOut" id="rpOut"><h3>Belge promptları</h3><p>Seçtiğiniz her belge için kararlarınızdan bir prompt üretilir: kurumsal kimlik, dönem, veri kaynakları ve slayt iskeleti içinde. Claude'a verin; adım adım ilerler ve her adımda onayınızı bekler. Hepsi tek dosya: <code>${E(fname())}</code>.</p>${idWarn()}<ol class="vpStages rpDocs">${L.map(row).join("")}</ol><div class="mkBtns"><button type="button" class="btn dark" data-v26="view" onclick="rpCopy(this)">Bütün belgeleri kopyala</button><button type="button" class="btn" data-v26="view" onclick="rpDl()">Tek dosya indir (.md)</button></div></section>`}
const ORDER=[["rp_scope","rp_docs","Belgeleri seçin","Hangi sunum, rapor ve planların üretileceği; okuyucu, onay ve gizlilik."],
 ["oc_brand","brand_color_primary","Kurumsal kimliği tamamlayın","Ortak Bilgiler › Marka Görünümü: renk kodları, fontlar, logo. Sunumlar yalnız bu değerlerle biçimlenir."],
 ["rp_identity","rp_id_level","Kimlik uygulamasını belirleyin","Hangi belgelerde zorunlu, kontrast, grafik renkleri, kapak."],
 ["rp_data","rp_access","Veri erişimini belirleyin","Cortex'te seçili araçlardan (GA4, Search Console, Ads, SEO araçları, CRM) verinin nasıl okunacağı."],
 ["rp_period","rp_cutoff","Dönem ve karşılaştırma","Aylık raporun kesim ve teslim günü, karşılaştırma dönemleri, para birimi."],
 ["pr_list","oc_services","Ürün listesi ve kimlikler","Ürün adları Ürün ve Hizmetler › Ürün / Hizmet Listesi'nden gelir; ürün raporu için ardından Rapor › Ürün Kimliği Eşlemesi."],
 ["rp_output","rp_exec","Promptları alın","Belge başına ayarlar (Sunumlar, Raporlar & Planlar) ve ardından belge promptları."]];
function scopeBox(){const st=(s,f)=>{let x=FI[f];return x&&isset(x)};
 return `<section class="gCard rpOrder"><h3>Çalışma sırası</h3><p>Rapor modülü öteki menülerdeki kararları okur; yeni bilgi yalnız rapor ayarları için istenir. Bu sırayla ilerleyin:</p><ol>${ORDER.map(([s,f,t,d])=>`<li class="${st(s,f)?"rpDone":""}"><button type="button" data-v26="view" onclick="goToField('${s}','${f}')"><b>${E(t)}</b></button><span>${E(d)}</span></li>`).join("")}</ol></section>`}
function docBox(id){let d=doc(id),S=sel().some(x=>x.id===id);
 if(!S)return `<section class="gCard rpDocCard"><h3>${E(d.ad)}</h3><p>Bu belge Rapor kapsamında seçilmedi; ayarları seçilince açılır.</p><div class="mkBtns"><button type="button" class="btn" data-v26="view" onclick="goToField('rp_scope','rp_docs')">Belgeler'e git</button></div></section>`;
 let r=ready(id);
 return `<section class="gCard mkExport rpDocCard"><h3>${E(d.ad)} <span class="rpSt rpSt-${r.st}">${ST_T[r.st]}</span></h3><dl class="rpFacts"><dt>Okuyucu</dt><dd>${E(d.ok)}</dd><dt>Sıklık</dt><dd>${E(d.sk)}</dd><dt>Gizlilik</dt><dd>${E(d.gz)}</dd><dt>Kurumsal kimlik</dt><dd>${r.hard?"Zorunlu":"Uygulanır (eksikse nötr yedek)"}</dd><dt>Hazırlık</dt><dd>${E(readyTxt(id))}</dd></dl>${idWarn()}${btns(id)}</section>`}
window.rpOutBox=outBox;
const _gh=guideHtml;guideHtml=function(s){let h=_gh.apply(this,arguments);if(!s||!SI[s.id])return h;
 let add=s.id==="rp_scope"?scopeBox():s.id==="rp_output"?outBox():/^rp_d_/.test(s.id)&&doc(s.id.slice(5))?docBox(s.id.slice(5)):"";
 return add?h.replace(/^(<div class="guide">)/,"$1"+add):h};
window.rpDl=id=>mkSave(id?md(id):all(),fname(id),"text/markdown");
window.rpPrev=function(b,id){let p=b.closest(".mkBtns").nextElementSibling;if(!p)return;let o=p.hidden;p.hidden=!o;if(o)p.textContent=id?md(id):all();b.setAttribute("aria-expanded",o)};
window.rpCopy=async function(b,id){let t=id?md(id):all(),ok=true;try{await navigator.clipboard.writeText(t)}catch(e){ok=false}if(b){let o=b.textContent;b.textContent=ok?"Kopyalandı ✓":"Kopyalanamadı — Önizle'den seçin";setTimeout(()=>b.textContent=o,ok?1200:3500)}};
/* ---------- ürün kimliği eşlemesi: ana listeden doldur ---------- */
function master(){return lines(state.oc_services).map(x=>x.split("|")[0].trim()).filter(Boolean)}
window.FT_TOOLS=window.FT_TOOLS||{};
window.FT_TOOLS.rp_prod_map=function(){let L=master();if(!L.length)return `<p class="prHint">Ana ürün listesi boş; ürünleri buraya elle girin ya da önce ana listeyi doldurun.</p>`;
 return `<div class="mkBtns"><button type="button" class="btn" data-v26="view" onclick="rpProdFill()">Ana listeden doldur (${L.length})</button></div>`};
window.rpProdFill=function(){if(!requireProject())return;let rows=Array.isArray(state.rp_prod_map)?state.rp_prod_map.slice():[],n=0;
 master().slice(0,200).forEach(nm=>{if(!rows.some(r=>r&&same(r.name,nm))){rows.push({name:nm.slice(0,120)});n++}});
 if(n){state.rp_prod_map=rows;if(typeof faAuto==="function")faAuto("rp_prod_map");save();renderRules();renderProgress();if(typeof refreshField==="function")refreshField("rp_prod_map")}};
/* ---------- uyarılar ---------- */
function warns(){let L=sel();if(!L.length)return[];let W=[],t="Rapor",m=idMissing();
 let hard=L.filter(idHard);
 if(m.length&&hard.length)W.push({id:m[0],k:"Eksik bilgi",t,m:`Kurumsal kimlik zorunlu belgeler (${hard.map(d=>d.ad).join(", ")}) seçildi ama ${m.map(id=>FI[id].label).join(", ")} girilmedi.`});
 if(L.some(d=>MONTHLY.includes(d.id))&&!TOOLS.some(id=>FI[id]&&on(id)&&isset(FI[id])))W.push({id:"rp_access",k:"Öneri",t,m:"Aylık rapor seçildi ama Cortex'te analitik, reklam ya da SEO aracı kararı yok; rapor verisinin kaynağı belirsiz."});
 if(L.some(d=>d.id==="urunperf")&&on("rp_prod_map")&&!(Array.isArray(state.rp_prod_map)&&state.rp_prod_map.some(r=>r&&txt(r.name))))W.push({id:"rp_prod_map",k:"Eksik bilgi",t,m:"Ürün Performans Raporu seçildi ama Ürün Kimliği Eşlemesi boş; ürün bazında görüntüleme → satış → ciro akışı kurulamaz."});
 if(L.some(d=>d.id==="aylik")&&!R("rp_owner"))W.push({id:"rp_owner",k:"Eksik bilgi",t,m:"Aylık rapor seçildi ama rapor sorumlusu girilmedi."});
 if(FI.mk_deck_on&&state.mk_deck_on!==true)W.push({id:"mk_deck_on",k:"Öneri",t,m:"Üretilecek belge seçildi ama Sunum Standardı "+(state.mk_deck_on===false?"“Hayır”":"henüz seçilmedi")+"; slayt oranı, çıktı ve konuşmacı notu belgelere yazılmaz."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(warns);
/* ---------- menü ve pazarlama promptu ---------- */
function nav(){if(document.getElementById("sideReportBtn"))return;let p=document.getElementById("sidePlanBtn")||document.getElementById("sideDataplanBtn"),ref=p?null:(document.getElementById("sideTodoBtn")||document.getElementById("sideLibBtn")||document.getElementById("sideDocsBtn"));if(!p&&!ref)return;
 let s=document.createElement("button");s.type="button";s.id="sideReportBtn";s.textContent="➜  Rapor";s.onclick=()=>goArea("report");if(p)p.after(s);else ref.parentNode.insertBefore(s,ref)}
function sync(){let s=document.getElementById("sideReportBtn");if(!s)return;let o=!configPage.classList.contains("hidden")&&curArea()==="report";s.classList.toggle("active",o);s.toggleAttribute("aria-current",o)}
const _ab=areaBtn;areaBtn=function(){let r=_ab.apply(this,arguments);sync();return r};
if(typeof mkMarketingPrompt==="function"){const _mp=mkMarketingPrompt;mkMarketingPrompt=function(){let t=_mp.apply(this,arguments);return t+(typeof rpPrompt==="function"?rpPrompt(rpRuleGroups()):"")}}
nav();sync();if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",()=>{nav();sync()});
Object.assign(RP,{md,all,ready,idMissing,period,warns,docs:sel,map:MAP,out:id=>scopeOut(doc(id)),seq:chartSeq});
window.RP=RP;
})();
