/* Blog ve Sosyal Paylaşım Kayıtları — kısa ve ayrıntılı brief (2026-12-29, kullanıcı isteği; "Brief Alanı Kullanım Kılavuzu").
   Tasarım teslimi yayından 3 iş günü öncedir (kullanıcı kararı; hafta sonu ve window.pfHolidays resmî tatilleri sayılmaz): br.teslim
   boşsa bu tarih gösterilir ve kullanılır, elle girilen tarih korunur. Ayrıntılı alanlar kayıtta katlanır kutudadır; sosyal kayıtta
   formata özel alanlar br.sahne (R, V), br.slayt (C), br.ana / destek / fayda / vurgu / dipnot (T).
   Kısa brief'in br.* anahtarları: br.amac, br.fikir, br.mesaj, br.gerekce, br.teslim, br.ozelOnay, br.slogan, br.gbaslik (görsel
   üstündeki başlık; gorselBaslik görsel dosyasının title'ıdır), br.logo, br.yasak (satır satır) ve sosyalde br.kitle (blogda kayıttaki
   kitle kullanılır). Brief Biçimi “Brief kullanılmaz” iken bölüm, kural, aktarım ve hukuk taraması kapanır; değerler silinmez.
   Yeni alanlar doluluk yüzdesine girmez. Plan JSON'u: şablonun tanıdığı brief / briefOzet (bölüm, [anahtar, değer] listesi), brf,
   kitle ve onay (özel onay) alanları; yalnız br.* dolu kayıtta brief yazılır, diğer kayıtlarda şablon kendi brief'ini üretir.
   Kaynak docs/v26/v26-kayit-brief.{js,css} → docs/v26/kayit_brief_ekle.py */
(function(){
if(!window.REC)return;
const sv=id=>{let f=FI[id];return f&&shown(f)?state[id]:undefined};
const off=()=>sv("mk_brief_format")==="none";
const clean=s=>String(s||"").replace(/\s*\(önerilen\)/g,"").trim();
const lines=s=>String(s||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
const one=(s,n)=>{s=String(s||"").replace(/\s+/g," ").trim();return s.length>n?s.slice(0,n-1)+"…":s};
const real=v=>{v=String(v||"").trim();return v.includes("{{")?"":v};
const words=s=>String(s||"").trim().split(/\s+/).filter(Boolean).length;
const DRE=/^\d{4}-\d{2}-\d{2}$/;
const KEYS=["br.amac","br.fikir","br.mesaj","br.gerekce","br.teslim","br.ozelOnay","br.slogan","br.gbaslik","br.logo","br.yasak","br.kitle"];
/* ayrıntılı brief (kılavuzun 17 bölümlü yapısı) */
const ADV_KEYS=["br.sahip","br.tasarimci","br.oncelik","br.persona","br.problem","br.cozum","br.algi","br.tetik","br.kanit","br.kampanya","br.dil","br.emoji","br.sertlik","br.kacin",
 "br.altacik","br.altbaslik","br.his","br.konsept","br.komp","br.patern","br.ikon","br.foto","br.stok","br.canva","br.prompt","br.ref","br.asset","br.kaynak","br.export","br.boyut","br.rev","br.onay","br.reklam"];
const FMT_KEYS={R:["br.sahne"],V:["br.sahne"],C:["br.slayt"],T:["br.ana","br.destek","br.fayda","br.vurgu","br.dipnot"]};
const FMT_ALL=["br.sahne","br.slayt","br.ana","br.destek","br.fayda","br.vurgu","br.dipnot"];
const DKEYS=ADV_KEYS.concat(FMT_ALL);KEYS.push(...DKEYS);
const SEL={"br.oncelik":[["dusuk","Düşük"],["normal","Normal"],["yuksek","Yüksek"]],"br.sertlik":[["dusuk","Düşük"],["orta","Orta"],["yuksek","Yüksek"]],
 "br.patern":[["f","F düzeni"],["z","Z düzeni"],["diger","Diğer"]],"br.reklam":[["organik","Organik paylaşım"],["reklam","Reklama çıkacak"]]};
const selLab=(k,v)=>((SEL[k]||[]).find(o=>o[0]===v)||[])[1]||v||"";
const CONTENT=KEYS.filter(k=>k!=="br.kitle"&&k!=="br.ozelOnay"),LEGAL=["br.fikir","br.mesaj","br.slogan","br.gbaslik","br.kanit","br.altacik","br.altbaslik"];
/* kaydın formatında kullanılan formata özel alanlar (blog kaydında yoktur) */
const fmtKeys=(kind,r)=>kind==="social"?FMT_KEYS[r.f]||[]:[];
const advKeys=(kind,r)=>ADV_KEYS.concat(fmtKeys(kind,r));
const advOn=(kind,r)=>advKeys(kind,r).some(k=>has(r,k));
const ADV=new Set();
const has=(r,k)=>String(r[k]||"").trim()!=="";
const store=kind=>{if(kind==="blog")return window.BL?BL.store():{};return window.SP?SP.store():{}};
const inUse=()=>!off()&&["blog","social"].some(k=>Object.values(store(k)).some(r=>KEYS.some(p=>has(r,p))));
/* şablonun brief varsayılanları (icerik-plani-SABLON.html briefOf) */
const AMAC={F:"Erişim, kaydetme ve paylaşım; markayı konuda güvenilir kaynak olarak konumlamak.",D:"Güven kurmak; hizmet sayfasına ve profile trafik.",K:"Teklif formu ve telefon araması."};
const TON={F:"Bilgilendirici, sakin, pratik. Korku dili yok.",D:"Uzman, açıklayıcı, adım adım. Kaynak yazılı.",K:"Güven veren, net çağrı. Kanıtsız iddia yok."};
const YASAK=["Kanıtsız üstünlük iddiası","Onaysız müşteri logosu veya adı","Rızasız kişi görüntüsü","Telifli müzik veya görsel"];
const CHECK=["Metin karakter sınırı içinde","Bağlantı çalışıyor, UTM doğru","Görselde izin ve kişisel veri kontrolü yapıldı","Altyazı ve alternatif metin eklendi"];
const LOGO="Sağ alt köşe, küçük",BLOG_WHY="Arama niyetine uzun biçimli cevap; sosyal medyada özet ve bağlantı.";
const dt=s=>new Date(s+"T12:00:00Z"),iso=d=>d.toISOString().slice(0,10);
const fmtD=s=>DRE.test(s||"")?dt(s).toLocaleDateString("tr-TR",{day:"numeric",month:"long",year:"numeric",weekday:"long",timeZone:"UTC"}):"—";
function week(s){let d=dt(s);d.setUTCDate(d.getUTCDate()+3-((d.getUTCDay()+6)%7));let y=new Date(Date.UTC(d.getUTCFullYear(),0,4,12));return 1+Math.round(((d-y)/864e5-3+((y.getUTCDay()+6)%7))/7)}
const HC={};
const holidays=y=>HC[y]||(typeof window.pfHolidays==="function"?(HC[y]=new Set(window.pfHolidays([y-1,y,y+1]))):new Set());
function before(s,n){let d=dt(s),H=holidays(+s.slice(0,4));while(n>0){d.setUTCDate(d.getUTCDate()-1);if(d.getUTCDay()!==0&&d.getUTCDay()!==6&&!H.has(iso(d)))n--}return iso(d)}
/* kural: tasarım teslimi yayından 3 iş günü önce */
const LEAD=3,validD=v=>DRE.test(v||"")&&!isNaN(dt(v))&&iso(dt(v))===v;
const due=r=>validD(r.tarih)?before(r.tarih,LEAD):"";
const teslimOf=r=>has(r,"br.teslim")?String(r["br.teslim"]).trim():due(r);
const late=r=>{let v=String(r["br.teslim"]||"").trim(),d=due(r);return validD(v)&&d&&v>d?(v>r.tarih?"after":"late"):""};
/* marka bağlamı (Ortak Bilgiler): plan üreticisinden, çizim başına bir kez; kural metninde kullanılmaz */
let CTX=null,BUSY=false;
function ctx(){if(CTX)return CTX;if(BUSY||typeof mkPlanData!=="function")return {};BUSY=true;try{CTX=mkPlanData().marka||{};setTimeout(()=>CTX=null)}catch(e){console.error("Brief marka bağlamı",e);CTX={}}finally{BUSY=false}return CTX}
const genAud=()=>{let v=typeof mkAud==="function"?mkAud():"";return v||one(lines(sv("mk_audience"))[0],120)};
const linked=r=>r.konu&&window.BL?BL.store()[r.konu]:null;
const audOf=(kind,r)=>String(kind==="blog"?r.kitle||"":r["br.kitle"]||(linked(r)||{}).kitle||"").trim()||genAud();
const titleOf=(kind,r)=>String((kind==="blog"?r.baslik:r.title)||"").trim();
const why=(kind,r)=>kind==="blog"?BLOG_WHY:((MKT.formatlar||{})[r.f]||{}).gerekce||"";
function missing(kind,r){return [["Amaç",has(r,"br.amac")],["Ana mesaj",has(r,"br.mesaj")],["Hedef kitle",!!audOf(kind,r)],["CTA",has(r,"cta")],["Yayın tarihi",DRE.test(r.tarih||"")],["Teslim tarihi",validD(teslimOf(r))]].filter(x=>!x[1]).map(x=>x[0])}
const NEED=6;
/* brief numarası ve dosya adı: Brief Numarası kararı + kayıt kimliği (sıra değişse de aynı kalır) */
function briefNo(kind,id,r){let m=sv("mk_brief_no");if(m==="none")return "";
 let x=String(id).match(/^[BP]-(\d+)$/),n=x?+x[1]:500+Object.keys(store(kind)).sort().indexOf(id)+1,no=String(n).padStart(3,"0"),L=kind==="blog"?"B":"S";
 if(m==="year")return L+"-"+(DRE.test(r.tarih||"")?r.tarih:String(mkT("mk_period_start")||iso(new Date()))).slice(0,4)+no;
 return String(mkT("mk_prefix")||"MRK").toUpperCase()+"-BRF-"+L+no}
function fileName(kind,id,r){let marka=String(mkT("mk_brand_name")||state.project_name||"Marka").replace(/[\s\\\/:*?"<>|.]+/g,"")||"Marka";
 return [marka,briefNo(kind,id,r)||id,kind==="blog"?"BLOG":"FMT"+(r.f||""),DRE.test(r.tarih||"")?r.tarih.replace(/-/g,""):"YYYYAAGG","v01"].join("_")}
/* uyarılar */
const TEL=/(?<![\d])(?:444[\s.-]?\d[\s.-]?\d{3}|(?:\+\s?90|0)[\s.()-]*[2-58]\d{2}[\s.()-]*\d{3}[\s.-]*\d{2}[\s.-]*\d{2})(?![\d])/g;
const digits=s=>String(s).replace(/\D/g,"").replace(/^(90|0)(?=\d{10}$)/,"");
function fieldWarn(p,kind,r){let v=String(r[p]||"").trim();
 if(p==="br.fikir"&&v){let w=words(v),o=[];if(w<10||w>40)o.push(`${w} kelime (hedef 10–40)`);if(!/[.!?…]["”')]?$/.test(v)||/(…|\.\.\.)["”')]?$/.test(v))o.push("yarım kalmış olabilir; cümleyi tamamlayın");
  if(norm(v.replace(/[.!?…]+$/,""))===norm(titleOf(kind,r).replace(/[.!?…]+$/,"")))o.push("başlığın aynısı; içeriğin özünü yazın");return o.join(" · ")}
 if(p==="br.mesaj"&&v)return (v.replace(/[.!?…]+["”')]?$/,"").match(/[.!?…]\s/)?"Tek cümle yazın; akılda kalacak tek mesaj olmalı.":"");
 if(p==="br.slogan"&&v){let n=norm(v),pn=norm(state.project_name||"");return /(icerik|reklam|kampanya|yayin) (ve reklam )?(plani|takvimi)/.test(n)||(pn&&(n===pn+" plani"||n===pn+" kampanyasi"))?"Plan ya da kampanya adı gibi görünüyor; görsele yazılacak gerçek sloganı girin ya da boş bırakın.":""}
 if(p==="br.teslim"&&v){if(!validD(v))return "Tarih YYYY-AA-GG biçiminde olmalı.";let l=late(r);return l==="after"?"Teslim tarihi yayın tarihinden sonra.":l?`Teslim tarihi yayından ${LEAD} iş günü kuralından geç; en geç ${fmtD(due(r))}.`:""}
 if((p==="br.kaynak"||p==="br.ref")&&v){let bad=lines(v).filter(x=>!/^https?:\/\/[^\s\/]+\.[^\s]+$/i.test(x.split("|").pop().trim()));return bad.length?`Geçerli bağlantı değil (http:// ya da https:// ile başlamalı): ${one(bad[0],60)}`:""}
 if(p==="br.fayda"&&lines(v).length>3)return "En çok 3 kısa fayda mesajı yazın.";
 if(p==="br.slayt"&&v){let bad=lines(v).map((x,i)=>x.split("|").filter(y=>y.trim()).length<2?i+1:0).filter(Boolean);return bad.length?`${bad.join(", ")}. satır: “Başlık | Mesaj | Görsel yönlendirme” biçiminde yazın.`:""}
 if(p==="br.sahne"&&v)return sceneWarn(r);
 return ""}
/* sahne kartı: "SB-01 | 00:00–00:03 | konuşma | görsel | kamera | lens | ışık | renk | müzik | amaç" */
const SCENE=["Konuşma","Görsel","Kamera","Lens","Işık","Renk","Müzik","Amaç"];
const TIME=/^(\d{1,2}):([0-5]\d)\s*[–—-]\s*(\d{1,2}):([0-5]\d)$/;
function scenes(r){return lines(r["br.sahne"]).map(x=>{let c=x.split("|").map(y=>y.trim()),m=(c[1]||"").match(TIME);return {c,a:m?+m[1]*60+ +m[2]:null,b:m?+m[3]*60+ +m[4]:null}})}
function sceneWarn(r){let S=scenes(r),o=[],prev=0,bad=[];
 S.forEach((x,i)=>{if(x.a===null||x.b<=x.a){bad.push(i+1);prev=null;return}if(prev!==null&&x.a!==prev)o.push(`${i+1}. sahne ${x.a<prev?"öncekiyle çakışıyor":"ile önceki arasında boşluk var"}.`);prev=x.b});
 if(bad.length)o.unshift(`${bad.join(", ")}. satırda süre “00:00–00:03” biçiminde değil.`);
 let total=S.length&&!bad.length?S[S.length-1].b:0,sure=/^[1-9]\d{0,4}$/.test(String(r.sure||"").trim())?+r.sure:0;
 if(total&&sure&&total!==sure)o.push(`Sahnelerin toplamı ${total} sn, kayıtlı video süresi ${sure} sn.`);
 return o.join(" ")}
const LBL={"br.sahip":"İş sahibi","br.tasarimci":"Tasarım sahibi","br.persona":"Persona içgörüsü","br.problem":"Kullanıcı problemi","br.cozum":"Marka çözümü","br.algi":"Algı hedefi","br.tetik":"Karar tetikleyici","br.kanit":"Destekleyici kanıt","br.kampanya":"Kampanya ana fikri","br.dil":"Dil seviyesi","br.emoji":"Emoji","br.kacin":"Kaçınılacak dil","br.altacik":"Alt açıklama","br.altbaslik":"Alternatif başlıklar","br.his":"Görsel hissi","br.konsept":"Görsel konsept","br.komp":"Kompozisyon","br.ikon":"İkon stili","br.foto":"Fotoğraf stili","br.prompt":"Yapay zekâ promptu","br.asset":"Zorunlu assetler","br.export":"Export formatları","br.boyut":"Boyutlar","br.rev":"Revizyon notu","br.onay":"Onay süreci","br.sahne":"Sahne kartları","br.slayt":"Slaytlar","br.ana":"Ana başlık","br.destek":"Destek metni","br.fayda":"Fayda mesajları","br.vurgu":"Vurgu alanı","br.dipnot":"Dipnot","br.amac":"Amaç","br.fikir":"Ana fikir","br.mesaj":"Ana mesaj","br.gerekce":"Format gerekçesi","br.ozelOnay":"Özel onay","br.slogan":"Slogan","br.gbaslik":"Görsel başlık","br.logo":"Logo","br.yasak":"Kullanılmayacaklar","br.kitle":"Hedef kitle",title:"Başlık",baslik:"Başlık",hook:"Kanca",cta:"CTA",kitle:"Hedef kitle"};
function general(kind,r){let o=[],S=Object.keys(LBL).filter(k=>has(r,k)&&(!FMT_ALL.includes(k)||fmtKeys(kind,r).includes(k)));
 let ph=S.map(k=>[k,String(r[k]).match(/\[[^\]\n]{2,}\]/)]).filter(x=>x[1]);if(ph.length)o.push("Doldurulmamış yer tutucu: "+ph.map(x=>`${LBL[x[0]]} ${one(x[1][0],40)}`).join(", ")+".");
 let found=[];S.forEach(k=>(String(r[k]).match(TEL)||[]).forEach(t=>found.push(t.trim())));
 if(found.length){let tel=real(ctx().telefon),bad=found.filter(t=>t!==tel);if(bad.length)o.push(tel?`Brief metninde farklı telefon yazımı: ${bad[0]}. Telefonun tek kaynağı Ortak Bilgiler (${tel}).`:`Brief metninde telefon var: ${bad[0]}. Numarayı Ortak Bilgiler'e girin; telefonun tek kaynağı orasıdır.`)}
 let w=words(r.cta);if(w>6)o.push(`CTA ${w} kelime; ${kind==="blog"?"3–6":"2–6"} kelimelik kısa bir çağrı yazın.`);
 return o}
function status(kind,id,r){let m=missing(kind,r),b=kind==="social"?linked(r):null,g=general(kind,r),chip="";
 if(b&&DRE.test(b.tarih||"")&&DRE.test(r.tarih||"")&&b.tarih!==r.tarih){let early=r.tarih<b.tarih;chip=`<span class="brChip${early?" warn":""}">Bağlı yazı ${E(r.konu)}: ${E(fmtD(b.tarih))}${b.saat?" "+E(b.saat):""}${early?" — paylaşım yazıdan önce":""}</span>`}
 if(late(r))chip+=`<span class="brChip warn">${late(r)==="after"?"Teslim yayından sonra":"Teslim "+LEAD+" iş günü kuralından geç"}</span>`;
 let am=sv("mk_brief_format")==="detailed"||advOn(kind,r)?[["İş sahibi","br.sahip"],["Tasarım sahibi","br.tasarimci"],["Kaynak dosya bağlantısı","br.kaynak"]].filter(x=>!has(r,x[1])).map(x=>x[0]):[];
 return `<p class="brPct${m.length?"":" ok"}"><b>Brief tamamlık ${NEED-m.length}/${NEED}</b>${m.length?" · eksik: "+E(m.join(", ")):" · zorunlu alanlar dolu"}</p>${am.length?`<p class="brAdvMiss">Ayrıntılı brief'te boş: ${E(am.join(", "))}</p>`:""}${chip}${g.length?`<ul class="brWarn">${g.map(x=>`<li>${E(x)}</li>`).join("")}</ul>`:""}`}
function teslimHint(r){let d=due(r);if(!d)return "Teslim tarihi yayın tarihinden hesaplanır; önce yayın tarihini girin.";
 return `Yayından ${LEAD} iş günü önce (hafta sonu ve resmî tatiller sayılmaz): ${fmtD(d)}. ${has(r,"br.teslim")&&String(r["br.teslim"]).trim()!==d?"Elle girdiğiniz tarih korunur; alanı boşaltırsanız kurala döner.":"Başka bir tarih girebilirsiniz."}`}
/* salt okunur genel kararlar */
const COLORS=["brand_color_primary","brand_color_secondary","brand_color_accent","brand_color_dark","brand_color_light","brand_color_neutral"];
function dlink(fid,t){let f=FI[fid];return f&&shown(f)?`<button type="button" class="linkBtn" onclick="goToField('${f.section}','${fid}')">${E(t||f.label)} →</button>`:""}
function identity(){let c=COLORS.filter(k=>sv(k)).map(k=>`<span class="brColor"><i style="background:${/^#[0-9a-f]{3,8}$/i.test(state[k])?state[k]:"transparent"}"></i>${E(state[k])}</span>`).join(""),
 f=["brand_font_heading","brand_font_body"].filter(k=>sv(k)).map(k=>`${k==="brand_font_heading"?"Başlık":"Metin"}: ${state[k]}`).join(" · ");
 return `<div class="brRo"><span>Renk ve tipografi (Kurumsal Kimlik, salt okunur)</span><p>${c||"Renk kararı henüz verilmedi."} ${f?E(f):"Yazı tipi kararı henüz verilmedi."} ${dlink("brand_color_primary","Renkler")} ${dlink("brand_font_heading","Yazı tipi")}</p></div>`}
function banned(){let L=sv("mk_banned")&&typeof mkLabs==="function"?mkLabs("mk_banned"):[];
 return `<div class="brRo"><span>Kullanılmayacaklar (genel karar, salt okunur)</span>${L.length?`<ul>${L.map(x=>`<li>${E(x)}</li>`).join("")}</ul>`:`<p>Genel liste henüz seçilmedi.</p>`}${dlink("mk_banned")}</div>`}
/* form */
/* form parçaları */
function ui(kind,id,r){let a=kind==="blog"?"data-b":"data-s",q=`data-r='${E(JSON.stringify(id))}'`,w=p=>`<small class="prMeter bad" data-brw="${p}" aria-live="polite">${E(fieldWarn(p,kind,r))}</small>`;
 const inp=(p,label,rows,ph,val)=>{let at=`${a}="${p}" ${q} aria-label="${E(label)}" placeholder="${E(ph||"")}"`,v=val===undefined?r[p]||"":val;return `<label class="prF"><span>${E(label)}</span>${rows?`<textarea class="control" rows="${rows}" ${at}>\n${E(v)}</textarea>`:`<input class="control" type="text" ${at} value="${E(v)}" autocomplete="off">`}</label>`+(/fikir|mesaj|slogan|teslim|kaynak|ref|fayda|slayt|sahne/.test(p)?w(p):"")};
 const sel=(p,label)=>`<label class="prF"><span>${E(label)}</span><select class="control" data-native ${a}="${p}" ${q} aria-label="${E(label)}"><option value="">Seçin</option>${SEL[p].map(o=>`<option value="${o[0]}"${r[p]===o[0]?" selected":""}>${E(o[1])}</option>`).join("")}</select></label>`;
 return {inp,sel}}
/* formata özel alanlar (yalnız sosyal kayıt, ayrıntılı kutunun içinde) */
const fmtOlcu=f=>{let x=(typeof MKT!=="undefined"&&MKT.formatlar||{})[f];return x?x.olcu||"":""};
function fmtBlock(kind,id,r){if(kind!=="social")return "";let {inp}=ui(kind,id,r),H=t=>`<p class="prHint">${E(t)}</p>`,h=t=>`<h4 class="brH">${E(t)}</h4>`;
 if(r.f==="R"||r.f==="V")return h("Sahne kartları")+inp("br.sahne","Sahne kartları (her satıra bir sahne)",5,"SB-01 | 00:00–00:03 | konuşma metni | görsel | kamera | lens | ışık | renk | müzik | amaç")+H("Sütunlar: numara | süre | konuşma metni | görsel | kamera | lens | ışık | renk | müzik | amaç. Sahne planı yukarıda ayrıca durur. Önerilen sıra: Hook → Problem → Fayda → Çözüm → Kanıt → CTA.");
 if(r.f==="C")return h("Carousel slaytları")+inp("br.slayt","Slaytlar (her satıra bir slayt)",5,"Başlık | Mesaj | Görsel yönlendirme")+H(`İlk slayt kapak ve kanca, son slayt CTA, telefon ve web adresi. Her slayt ayrı PNG; dosya sonları ${fileName(kind,id,r)}_s01, _s02 …`);
 if(r.f==="T"){let m=ctx(),c=[String(m.site||"").replace(/^https?:\/\//i,"").replace(/\/$/,""),real(m.telefon)].filter(Boolean).join(" · ");
  return h("Tek görsel metinleri")+inp("br.ana","Ana başlık",0,titleOf(kind,r)||"Görseldeki başlık")+inp("br.destek","Destek metni",0,"Başlığı açıklayan tek cümle")+inp("br.fayda","Kısa fayda mesajları (en çok 3 satır)",3,"Her satıra bir kısa madde")+
   `<div class="brRo"><span>İletişim alanı (Ortak Bilgiler, salt okunur)</span><p>${c?E(c):"Site adresi ve telefon Ortak Bilgiler'de girilmemiş."}</p></div>`+inp("br.vurgu","Vurgu alanı",0,"Vurgu rengiyle öne çıkacak kelime ya da öğe")+inp("br.dipnot","Alt bilgi / dipnot",0,"Gerekli açıklama; yoksa boş bırakın")}
 if(r.f==="S")return h("Story kare planı")+`<ul class="brSteps"><li>Kare 1: ana paylaşımın dikey uyarlaması ve kanca</li><li>Kare 2: ana mesaj ve ilgili blog kapağı</li><li>Kare 3: bağlantı çıkartması</li></ul>`+H(`Kare metinlerini yukarıdaki görsel / içerik planına yazın.${fmtOlcu("S")?" Ölçü ve güvenli alan: "+fmtOlcu("S"):""}`);
 return ""}
const advCount=(kind,r)=>advKeys(kind,r).filter(k=>has(r,k)).length;
const advSum=(kind,r)=>{let n=advCount(kind,r);return n?n+" alan dolu":sv("mk_brief_format")==="detailed"?"Brief Biçimi: Ayrıntılı":"isteğe bağlı"};
function advBlock(kind,id,r){let {inp,sel}=ui(kind,id,r),key=kind+":"+id,h=t=>`<h4 class="brH">${E(t)}</h4>`,two=(x,y)=>`<div class="blGrid"><div>${x}</div><div>${y}</div></div>`,
 exp=sv("mk_export_formats")&&typeof mkLabs==="function"?mkLabs("mk_export_formats").join(", "):"",
 size=kind==="social"?fmtOlcu(r.f).split(/\.\s/)[0]:"",tone=sv("brand_tone")?clean(lab(FI.brand_tone,state.brand_tone)):"",
 ai=sv("mk_visual_source"),noAi=!(Array.isArray(ai)&&ai.includes("ai"));
 let x=h("İş sahipliği")+two(inp("br.sahip","İş sahibi / talep eden",0,"Sorumlu kişi ya da ekip"),inp("br.tasarimci","Tasarım sahibi",0,"Tasarımcı ya da ajans"))+sel("br.oncelik","Öncelik")+
  `<div data-brfmt>${fmtBlock(kind,id,r)}</div>`+
  h("Strateji")+inp("br.persona","Persona içgörüsü",2,"Kitlenin gerçek sorunu ya da yanlış varsayımı")+inp("br.problem","Kullanıcı problemi",0,"Kitlenin çözmek istediği sorun")+inp("br.cozum","Marka çözümü",0,"Markanın önerdiği çözüm")+inp("br.algi","Algı hedefi",0,"Marka nasıl algılanmalı?")+inp("br.tetik","Karar tetikleyici",0,"Neden şimdi?")+
  inp("br.kanit","Destekleyici kanıt / fayda (her satıra bir madde)",2,"Doğrulanabilir bilgi; yanına kaynağını yazın")+inp("br.kampanya","Kampanya ana fikri",0,"Kampanya ne söylüyor?")+
  h("Ton, dil ve kişilik")+(tone?`<div class="brRo"><span>Marka Ses Tonu (genel karar, salt okunur)</span><p>${E(tone)}</p>${dlink("brand_tone")}</div>`:"")+inp("br.dil","Dil seviyesi",0,"Sade Türkçe; teknik terimi ilk kullanımda açıklayın")+inp("br.emoji","Emoji kullanımı",0,"En çok 4")+sel("br.sertlik","Satış sertliği")+inp("br.kacin","Kaçınılacak dil",0,"Abartılı iddia, korku dili, kesin sonuç vaadi")+
  h("Görsel tasarım yönü")+inp("br.altacik","Alt açıklama",0,"Sloganı açıklayan tek cümle")+inp("br.altbaslik","Alternatif başlıklar (her satıra bir seçenek)",2,"2–3 seçenek")+inp("br.his","Görsel hissi",0,"2–3 sıfat: temiz, ritmik, merak uyandıran")+inp("br.konsept","Görsel konsept",2,"Sahnede ne görünecek?")+inp("br.komp","Kompozisyon",0,"Oran ve öğelerin yeri")+
  sel("br.patern","Yerleşim paterni")+inp("br.ikon","İkon stili",0,"Çizgi kalınlığı ve renk")+inp("br.foto","Fotoğraf / illüstrasyon stili",0,"Gerçek fotoğraf, illüstrasyon, ışık")+
  h("Üretim kaynakları")+inp("br.stok","Stok görsel / video arama kelimeleri (Türkçe ve İngilizce)",2,"ofis toplantısı\noffice meeting")+inp("br.canva","Canva / ikon arama kelimeleri",2,"Her satıra bir arama")+
  inp("br.prompt","Yapay zekâ görsel / video promptu",3,"Sahneyi, ışığı ve oranı tarif edin")+`<p class="prHint">Çıktıda yazı, rakam ve logo olmamalı; bunlar tasarımda eklenir.${noAi?" Görsel Kaynağı kararında yapay zekâ ile üretim seçili değil.":""} ${noAi?dlink("mk_visual_source"):""}</p>`+
  inp("br.ref","Referans görseller (her satıra bir bağlantı)",2,"https://… ya da Ad | https://…")+inp("br.asset","Zorunlu kullanılacak assetler",2,"Logo, ikon, yazı tipi ve renk dosyaları")+
  h("Teslim dosyaları")+inp("br.kaynak","Ana tasarım dosyası bağlantısı",0,"Canva, Figma, PSD ya da AI kaynak bağlantısı")+inp("br.export","Export formatları",0,exp||"Örn. PNG, MP4")+inp("br.boyut","Boyutlar",0,size||"İçerik Formatları kararındaki ölçü")+inp("br.rev","Revizyon notu",2,"v01, v02, final")+
  h("Onay ve revizyon süreci")+inp("br.onay","Aşama başına sorumlu (her satıra: Aşama | Sorumlu | Kontrol)",4,"Brief onayı | İş sahibi | Konu, amaç, CTA, ölçüler\nTasarım ilk taslak | Tasarımcı | Ana mesaj ve görsel yön\nMetin kontrolü | İçerik ekibi | Başlık, CTA, gönderi metni\nMarka kontrolü | … | Renk, yazı tipi, logo\nHukuk / teknik kontrol | … | İddialar ve çekim izinleri\nFinal export | … | Bütün ölçü ve formatlar\nYayın | … | Tarih, bağlantı, UTM")+
  `<p class="prHint" data-brhuk>${E(hukNote(kind,r))}</p>`+
  h("Reklam kapsamı")+sel("br.reklam","Reklam kapsamı")+`<p class="prHint" data-brrek>${r["br.reklam"]==="reklam"?"Reklama çıkacak içerik için ayrı reklam brief'i gerekir.":""}</p>`;
 return `<details class="brAdv" data-bradv="${E(key)}"${ADV.has(key)?" open":""}><summary><b>Ayrıntılı brief</b> <span class="brAdvN">${E(advSum(kind,r))}</span></summary><div class="brAdvBody">${x}</div></details>`}
const hukLab=k=>window.SPX&&SPX.legalLabel?SPX.legalLabel(k):k;
const hukNote=(kind,r)=>kind==="social"&&has(r,"hukuk")?`Bu kayıtta hukuk görüşü: ${hukLab(r.hukuk)}. Hukuk / teknik kontrol aşamasının sonucu bu görüşe bağlıdır.`:"";
function section(kind,id,r){if(off())return [];
 let {inp}=ui(kind,id,r);
 let fm=sv("mk_brief_format"),x=`<div class="brStat" data-brstat>${status(kind,id,r)}</div>`+
  (FI.mk_brief_format?`<p class="prHint">${fm?"Brief Biçimi: "+E(clean(lab(FI.mk_brief_format,fm))):"Brief Biçimi henüz seçilmedi"}. ${dlink("mk_brief_format","Kararı aç")}</p>`:"")+
  inp("br.amac","Amaç (ölçülebilir sonuç)",2,"Örn. 4 haftada iletişim sayfasına 50 tıklama")+inp("br.fikir","Ana fikir (1–2 tamamlanmış cümle)",2,"İçeriğin özünü anlatan 10–40 kelime")+inp("br.mesaj","Ana mesaj (tek cümle)",0,"Akılda kalması istenen cümle")+
  (kind==="social"?inp("br.kitle","Hedef kitle",0,audOf("social",Object.assign({},r,{"br.kitle":""}))||"Bu paylaşımın okuru"):`<p class="prHint">Hedef kitle: yukarıdaki Plan bölümündeki alan (boşsa genel karar).</p>`)+
  inp("br.gerekce","Format gerekçesi",0,why(kind,r)||"Bu format neden seçildi?")+
  `<div class="blGrid"><div>${inp("br.teslim","Tasarım teslim tarihi",0,due(r)||"YYYY-AA-GG",teslimOf(r))}</div><div>${inp("br.ozelOnay","Özel onay (yoksa boş)",0,"Örn. hukuk birimi")}</div></div><p class="prHint" data-brteslim>${E(teslimHint(r))}</p>`+
  `<h4 class="brH">Görsel yön</h4>`+inp("br.slogan","Slogan (görselde geçecek kısa cümle)",0,real(sv("mk_slogan"))||"Gerçek slogan; yoksa boş bırakın")+inp("br.gbaslik","Görsel başlık (görselin üstündeki ana başlık)",0,titleOf(kind,r)||"Boşsa kayıt başlığı")+inp("br.logo","Logo yeri",0,LOGO)+identity()+
  banned()+inp("br.yasak","Bu kayda özel kullanılmayacaklar (her satıra bir madde)",2,"Örn. stok fotoğraf kullanılmayacak")+
  `<h4 class="brH">Teslim</h4><p class="brFile">Dosya adı önerisi: <code data-brfile>${E(fileName(kind,id,r))}</code></p>`+
  `<div class="brRo"><span>Teslim öncesi kontrol (bilgi)</span><ul>${CHECK.map(t=>`<li>${E(t)}</li>`).join("")}</ul></div>`+advBlock(kind,id,r);
 return [["Brief",`<div class="brBox">${x}</div>`]]}
function onPut(kind,id,p,d,r){if(!d)return;let s=d.querySelector("[data-brstat]");if(!s)return;CTX=null;s.innerHTML=status(kind,id,r);
 d.querySelectorAll("[data-brw]").forEach(w=>w.textContent=fieldWarn(w.dataset.brw,kind,r));
 let f=d.querySelector("[data-brfile]");if(f)f.textContent=fileName(kind,id,r);let h=d.querySelector("[data-brteslim]");if(h)h.textContent=teslimHint(r);
 const at=k=>d.querySelector(`.brBox [data-b="${k}"],.brBox [data-s="${k}"]`),ph=(k,v)=>{let el=at(k);if(el)el.placeholder=v};
 if(p!=="br.teslim"&&!has(r,"br.teslim")){let el=at("br.teslim");if(el&&el!==document.activeElement){el.value=due(r);el.placeholder=due(r)||"YYYY-AA-GG"}}
 if(p==="f"){let x=d.querySelector("[data-brfmt]");if(x)x.innerHTML=fmtBlock(kind,id,r)}
 let n=d.querySelector(".brAdvN");if(n)n.textContent=advSum(kind,r);let hk=d.querySelector("[data-brhuk]");if(hk)hk.textContent=hukNote(kind,r);let rk=d.querySelector("[data-brrek]");if(rk)rk.textContent=r["br.reklam"]==="reklam"?"Reklama çıkacak içerik için ayrı reklam brief'i gerekir.":"";
 ph("br.gbaslik",titleOf(kind,r)||"Boşsa kayıt başlığı");ph("br.gerekce",why(kind,r)||"Bu format neden seçildi?");if(kind==="social")ph("br.kitle",audOf(kind,Object.assign({},r,{"br.kitle":""}))||"Bu paylaşımın okuru")}
/* içe aktarma, Claude talimatı, hukuk */
function imp(kind,x,r){let o=x.br&&typeof x.br==="object"?x.br:{};KEYS.forEach(k=>{let v=x[k]!=null?x[k]:o[k.slice(3)];if(Array.isArray(v))v=v.map(y=>y&&typeof y==="object"?Object.values(y).join(" | "):String(y)).join("\n");if(typeof v==="string"&&v.trim()){v=v.trim();if(SEL[k]){let m=SEL[k].find(z=>z[0]===v||norm(z[1])===norm(v));if(!m)return;v=m[0]}r[k]=v}});
 if(kind==="social"){if(!r["br.kitle"]&&typeof x.kitle==="string"&&x.kitle.trim())r["br.kitle"]=x.kitle.trim()}
 if(!r["br.ozelOnay"]&&typeof x.onay==="string"&&x.onay.trim()&&!/^(1|0|true|false|evet|hayır)$/i.test(x.onay.trim()))r["br.ozelOnay"]=x.onay.trim()}
function promptLines(kind){if(off())return "";return `\n- br (isteğe bağlı kısa brief): {"amac": "ölçülebilir sonuç", "fikir": "1–2 tam cümle", "mesaj": "tek cümle", "gerekce": "format gerekçesi", "teslim": "YYYY-AA-GG", "slogan": "yalnız gerçek slogan; bilmiyorsan yazma", "gbaslik": "görselin üstündeki başlık"${kind==="social"?', "kitle": "yalnız genel kitleden ayrılıyorsa"':""}}. Teslim tarihi yayından ${LEAD} iş günü öncedir; yalnız farklıysa yaz. Telefon numarası yazma${sv("mk_brief_format")==="detailed"?`\n- br ayrıntılı alanları (bildiklerini ekle, uydurma): sahip, tasarimci, oncelik (dusuk|normal|yuksek), persona, problem, cozum, algi, tetik, kanit, kampanya, dil, emoji, sertlik (dusuk|orta|yuksek), kacin, altacik, altbaslik, his, konsept, komp, patern (f|z|diger), ikon, foto, stok, canva, prompt, asset, export, boyut, onay (satır: "Aşama | Sorumlu | Kontrol"), reklam (organik|reklam)${kind==="social"?'; formata göre sahne (R, V: "SB-01 | 00:00–00:03 | konuşma | görsel | kamera | lens | ışık | renk | müzik | amaç"), slayt (C: "Başlık | Mesaj | Görsel yönlendirme"), ana, destek, fayda, vurgu, dipnot (T)':""}`:""}`}
function rule(kind,S,ids){if(off())return "";let X=ids.filter(i=>KEYS.some(k=>has(S[i],k)));if(!X.length)return "";
 let L=X.slice(0,8).map(i=>{let r=S[i],a=[];if(has(r,"br.amac"))a.push("amaç: "+one(r["br.amac"],80));if(has(r,"br.mesaj"))a.push("ana mesaj: "+one(r["br.mesaj"],100));if(validD(teslimOf(r)))a.push("teslim: "+teslimOf(r));a.push(`doluluk ${NEED-missing(kind,r).length}/${NEED}`);if(advOn(kind,r))a.push("ayrıntılı brief");return `${i} — ${a.join("; ")}`});
 return ` Brief: ${L.join(" | ")}${X.length>8?` | ve ${X.length-8} kayıt daha`:""}.`}
const texts=r=>off()?[]:LEGAL.concat(FMT_KEYS[r.f]||[]).map(k=>r[k]).filter(Boolean);
/* plan dosyası */
const mark=(o,id)=>{Object.defineProperty(o,"__br",{value:id,enumerable:false,configurable:true})};
function sections(kind,o,id,r,B,no,sid){let M=B.marka||{},blog=kind==="blog",F=(B.formatlar||{})[r.f]||{},title=titleOf(kind,r),d=DRE.test(r.tarih||"")?r.tarih:"",t=r.saat||"",huni=o.huni||o.h||"",
 HUNI=Object.assign({F:"Farkındalık",D:"Değerlendirme",K:"Karar"},B.huni||{}),fk=blog?"Blog yazısı":window.SP?SP.fmtAd(r.f):r.f,pl=blog?["Web sitesi blogu",...(B.mecralar||[]).map(x=>x.ad)]:(F.plat||[]),
 site=String(M.site||"").replace(/\/$/,""),abs=u=>/^https?:/i.test(u)?u:site+u,link=blog?(r.slug?site+String((B.donem||{}).blogYol||"/blog/{slug}").replace("{slug}",r.slug):"—"):(r.link?abs(r.link):"—"),
 plan=lines(blog?r.h2:r.plan),cta=String(r.cta||"").trim()||"—",tel=real(M.telefon)||"—",kitle=audOf(kind,r)||real(M.kitle)||"—",
 fikir=r["br.fikir"]||(blog?r.ozet:r.hook)||"—",mesaj=r["br.mesaj"]||(blog?r.ozet:r.hook)||"—",amac=r["br.amac"]||AMAC[huni]||"—",
 td=teslimOf(r),teslim=validD(td)?fmtD(td)+(td===due(r)?` (${LEAD} iş günü önce)`:""):"—",yayin=d?fmtD(d)+(t?" "+t:""):"—",bno=briefNo(kind,id,r)||"—",
 renk=(M.renkler||[]).filter(x=>real(x.ad)).map(x=>x.kod).join(", "),slogan=r["br.slogan"]||real(mkT("mk_slogan"))||"—",
 yasak=[...(B.yasaklar&&B.yasaklar.length?B.yasaklar:YASAK),...lines(r["br.yasak"])],name=fileName(kind,id,r),
 ozet=`${bno} · ${title||"Başlıksız"}\nFormat: ${fk} · Yayın: ${yayin}\nPlatformlar: ${pl.join(", ")||"—"}\nAmaç: ${amac}\nAna fikir: ${fikir}\nCTA: ${cta}${link!=="—"?" → "+link:""}\nTasarım teslim: ${teslim}\nPlan:${plan.length?"\n"+plan.map((x,i)=>(i+1)+". "+x).join("\n"):" —"}`;
 /* ayrıntılı alanlar: yalnız dolu satır eklenir; bölüm numaraları sırayla verilir */
 const v=k=>String(r[k]||"").trim(),list=k=>lines(r[k]).join(" · "),rows=L=>L.filter(x=>x[1]),adv=advOn(kind,r),
  tone=adv&&sv("brand_tone")?clean(lab(FI.brand_tone,state.brand_tone)):"",parts=(cells,names)=>cells.map((c,i)=>c?(names[i]?names[i]+": ":"")+c:"").filter(Boolean).join(" · ");
 let flow=[];const fk2=fmtKeys(kind,r).filter(k=>has(r,k));
 if(fk2.includes("br.sahne"))flow=scenes(r).map((x,i)=>[x.c[0]||"Sahne "+(i+1),parts([x.c[1]||"",...x.c.slice(2,10)],["",...SCENE])||"—"]);
 else if(fk2.includes("br.slayt"))flow=lines(r["br.slayt"]).map((x,i)=>["Slayt "+(i+1),parts(x.split("|").map(y=>y.trim()),["Başlık","Mesaj","Görsel"])||"—"]);
 else if(fk2.length){let c=[site.replace(/^https?:\/\//i,""),real(M.telefon)].filter(Boolean).join(" · ");flow=rows([["Ana başlık",v("br.ana")],["Destek metni",v("br.destek")],...lines(r["br.fayda"]).map((x,i)=>["Fayda "+(i+1),x]),["İletişim alanı",c],["Vurgu alanı",v("br.vurgu")],["Alt bilgi / dipnot",v("br.dipnot")]])}
 const make=(t,L)=>L.length?[[t,L]]:[],
  prod=rows([["Stok arama kelimeleri",list("br.stok")],["Canva / ikon arama",list("br.canva")],["Yapay zekâ promptu",v("br.prompt")],["Referans görseller",list("br.ref")],["Zorunlu assetler",list("br.asset")]]),
  hasDel=["br.kaynak","br.export","br.boyut","br.rev"].some(k=>has(r,k)),exp=sv("mk_export_formats")&&typeof mkLabs==="function"?mkLabs("mk_export_formats").join(", "):"",
  del=hasDel?[["Ana tasarım dosyası",v("br.kaynak")||"—"],["Export formatları",v("br.export")||exp||"—"],["Boyutlar",v("br.boyut")||F.olcu||"—"],["Revizyon notu",v("br.rev")||"—"],["Dosya adı",name]]:[],
  onay=lines(r["br.onay"]).map(x=>{let c=x.split("|").map(y=>y.trim());return [c[0]||"Aşama",c.slice(1).filter(Boolean).join(" — ")||"—"]}),
  huk=onay.length&&kind==="social"&&has(r,"hukuk")?[["Hukuk görüşü",hukLab(r.hukuk)]]:[],
  rek=has(r,"br.reklam")?[["Kapsam",r["br.reklam"]==="reklam"?"Reklama çıkacak; ayrı reklam brief'i gerekir":"Kapsam dışı: organik paylaşım"]]:[];
 let S=[
  ["Genel bilgiler",[["Hazırlanma tarihi",fmtD(iso(new Date()))],["Takvim haftası",d?"Hafta "+week(d):"—"],["Seri no / ID",no+" / "+sid],["Tasarım teslim tarihi",teslim],["Durum","Taslak"],["Özel onay",r["br.ozelOnay"]||"—"],...rows([["İş sahibi",v("br.sahip")],["Tasarım sahibi",v("br.tasarimci")],["Öncelik",has(r,"br.oncelik")?selLab("br.oncelik",r["br.oncelik"]):""]])]],
  ["Platformlar",pl.map(x=>[x,F.olcu||"Platform ölçüsüne göre"])],
  ["Strateji",[["Huni aşaması",huni?huni+" · "+(HUNI[huni]||huni):"—"],["Hedef kitle",kitle],["Ana mesaj",mesaj],["Format gerekçesi",r["br.gerekce"]||why(kind,r)||"—"],...rows([["Persona içgörüsü",v("br.persona")],["Kullanıcı problemi",v("br.problem")],["Marka çözümü",v("br.cozum")],["Algı hedefi",v("br.algi")],["Karar tetikleyici",v("br.tetik")],["Destekleyici kanıt / fayda",list("br.kanit")],["Kampanya ana fikri",v("br.kampanya")]])]],
  ["Ton",[["Ton",(blog&&r.ton)||TON[huni]||"—"],["Dil seviyesi",v("br.dil")||"Sade Türkçe; teknik terimi ilk kullanımda açıklayın"],["Emoji",v("br.emoji")||"En çok 4"],...rows([["Marka ses tonu",tone],["Satış sertliği",has(r,"br.sertlik")?selLab("br.sertlik",r["br.sertlik"]):""],["Kaçınılacak dil",v("br.kacin")]])]],
  ["Görsel yön",[["Slogan",slogan],["Görsel başlık",r["br.gbaslik"]||title||"—"],["Logo",r["br.logo"]||LOGO],["Renk ve tipografi",(real(M.yaziTipi)||"Marka kılavuzu")+" · "+(renk||"—")],...rows([["Alt açıklama",v("br.altacik")],["Alternatif başlıklar",list("br.altbaslik")],["Görsel hissi",v("br.his")],["Görsel konsept",v("br.konsept")],["Kompozisyon",v("br.komp")],["Yerleşim paterni",has(r,"br.patern")?selLab("br.patern",r["br.patern"]):""],["İkon stili",v("br.ikon")],["Fotoğraf / illüstrasyon stili",v("br.foto")]])]],
  ["İçerik planı",plan.length||flow.length?[...plan.map((x,i)=>[String(i+1),x]),...flow]:[["","—"]]],
  ["Kullanılmaması gerekenler",yasak.map((x,i)=>[String(i+1),x])],
  ["Caption",[["Metinler","Sosyal medya penceresinde (mecra başına)"]]],
  ...make("Üretim kaynakları",prod),...make("Teslim notu ve dosya çıktıları",del),...make("Onay ve revizyon süreci",onay.concat(huk)),...make("Reklam",rek),
  ["Final checklist",[...CHECK.map(x=>["☐",x]),["Dosya adı",name]]],
  ["Kısa özet",[["",ozet]]]].map(([t,L],i)=>[(i+1)+". "+t,L]);
 S.unshift(["Kapak özeti",[["Brief no",bno],["Konu",title||"—"],["Format",fk],["Yayın",yayin],["Platformlar",pl.join(", ")||"—"],["Amaç",amac],["CTA",cta],["CTA linki",link],["Telefon",tel],["Ana fikir",fikir]]]);
 return {ozet,S}}
/* aktarım listesi tamamlandıktan sonra: seri no şablonla aynı sırayla (tarih + saat) hesaplanır */
function finish(kind,L,B){if(off())return L;let use=inUse(),S=store(kind),M=B.marka||{},SB=M.seriBasamak||3,PFX=String(M.onek||"MRK").toUpperCase(),
 key=x=>String((x.d||x.tarih||"")+(x.t||x.saat||"")),order=L.slice().sort((a,b)=>key(a).localeCompare(key(b))),sid=new Map(),cnt={};
 /* sosyal kimlik şablonla aynı: kategori kodu + kategori içi sıra */
 order.forEach(x=>{let k=((B.kategoriler||{})[x.cat]||{}).kod||"GEN";cnt[k]=(cnt[k]||0)+1;sid.set(x,x.id||(kind==="blog"?"":k+"-"+String(cnt[k]).padStart(2,"0")))});
 L.forEach(o=>{let id=o.__br,r=id&&S[id];if(!r)return;if(has(r,"br.ozelOnay"))o.onay=r["br.ozelOnay"].trim();if(kind==="social"&&has(r,"br.kitle"))o.kitle=r["br.kitle"].trim();
  if(!use)return;let bno=briefNo(kind,id,r);if(bno)o.brf=bno;if(!CONTENT.some(k=>has(r,k)))return;
  let no=PFX+(kind==="blog"?"-BLG-":"-SM-")+String(order.indexOf(o)+1).padStart(SB,"0"),x=sections(kind,o,id,r,B,no,sid.get(o)||id);o.brief=x.S;o.briefOzet=x.ozet});
 return L}
/* açık kalan ayrıntılı kutu yeniden çizimde açık kalır; boşaltılan teslim alanı odaktan çıkınca kural tarihine döner */
document.addEventListener("toggle",e=>{let d=e.target;if(d instanceof HTMLDetailsElement&&d.dataset.bradv){d.open?ADV.add(d.dataset.bradv):ADV.delete(d.dataset.bradv)}},true);
document.addEventListener("focusout",e=>{let t=e.target;if(t.matches&&t.matches('.brBox [data-b="br.teslim"],.brBox [data-s="br.teslim"]')&&!t.value&&DRE.test(t.placeholder))t.value=t.placeholder},true);
window.BR={section,onPut,imp,promptLines,rule,texts,mark,finish,briefNo,fileName,missing,due,teslimOf,keys:KEYS};
})();
