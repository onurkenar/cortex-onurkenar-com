/* Sosyal Paylaşım Kayıtları ek alanları (2026-12-29, kullanıcı isteği): platform başına gönderi metni ve etiketler
   (cap_<mecra>, tags_<mecra>; boşsa ortak metin / ortak etiketler), platform hesap adresi (mk_accounts, salt okunur), Onaylı (onay),
   Yayınlandı (yayinlandi), Süre (sure, sn), Hukuk görüşü (hukuk, hukukNot) ve türetilen "Format ve yerleşim" satırı.
   Form v26-social.js'tedir; bu blok window.SPX kancalarını sağlar. Karakter sınırları yalnız platformun resmî belgesinden
   doğrulananlardır (2026-12-29); diğerlerinde plan şablonundaki mecra ölçüsü "plan sınırı" olarak gösterilir.
   Kaynak docs/v26/v26-social-plat.{js,css} → docs/v26/sosyal_alan_ekle.py */
(function(){
const FID="ip_posts";
if(!FI[FID]||!window.BL)return;
const TAB={};
const sv=id=>{let f=FI[id];return f&&shown(f)?state[id]:undefined};
const q=k=>`data-r='${E(JSON.stringify(k))}'`;
const val=(r,p)=>String((r||{})[p]||"");
const has=(r,p)=>val(r,p).trim()!=="";
const nf=n=>n.toLocaleString("tr-TR");
/* resmî sınırlar: Instagram Graph API (2200 karakter, 30 etiket), LinkedIn yardım a528176 (3000), X geliştirici belgesi (280 ağırlıklı,
   bağlantı 23, emoji ve CJK 2), Threads geliştirici belgesi (500, emoji UTF-8 baytı, tek konu etiketi), YouTube Data API (açıklama 5000;
   60'tan çok etikette hepsi yok sayılır), TikTok Content Posting API (2200 UTF-16 birimi) */
const HARD={instagram:2200,linkedin:3000,x:280,threads:500,youtube:5000,tiktok:2200};
const HTAG={instagram:30,youtube:60};
const HUK={yok:"Gerekli değil",bekliyor:"Bekliyor",uygun:"Uygun",degisiklik:"Değişiklik gerekli"};
const DUR_F=["R","S","V","L"];
const legalLabel=k=>HUK[k]||k;
const legalOn=()=>state.mk_legal_on===true||state.mk_flow==="legal";
function mecra(o){return (MKT.mecralar||[]).find(m=>m.k===o.value)||o.mecra||{}}
function plats(){let f=FI.mk_platforms,v=sv("mk_platforms");if(!f||!Array.isArray(v))return [];
 return opts(f).filter(o=>v.includes(o.value)).map(o=>{let m=mecra(o);return {k:o.value,ad:m.ad||o.label,max:m.max,linksiz:!!m.linksiz||sv("mk_links")==="profile"}})}
function allName(k){let f=FI.mk_platforms,o=f&&opts(f).find(x=>x.value===k);return o?(mecra(o).ad||o.label):k}
/* sayaç */
let SEG=null;
const graph=t=>{if(typeof Intl!=="undefined"&&Intl.Segmenter){SEG=SEG||new Intl.Segmenter("tr",{granularity:"grapheme"});return Array.from(SEG.segment(t),x=>x.segment)}return Array.from(t)};
const EMO=/\p{Extended_Pictographic}|\p{Regional_Indicator}|\u20E3/u;
const X1=c=>c<=4351||(c>=8192&&c<=8205)||(c>=8208&&c<=8223)||(c>=8242&&c<=8247);
function xlen(t){let n=0;t=String(t).normalize("NFC").replace(/https?:\/\/\S+/g,()=>{n+=23;return ""});
 for(let g of graph(t)){if(EMO.test(g)){n+=2;continue}for(let ch of g)n+=X1(ch.codePointAt(0))?1:2}return n}
function count(k,t){t=String(t);if(k==="x")return xlen(t);if(k==="tiktok")return t.length;
 if(k==="threads"){let n=0,enc=new TextEncoder();for(let g of graph(t))n+=EMO.test(g)?enc.encode(g).length:Array.from(g).length;return n}
 return Array.from(t).length}
const tagsIn=t=>String(t).match(/(^|\s)#[^\s#]+/g)||[];
/* kategori satıcısız mı (13.3'ün kategori anahtarlarıyla aynı üretim) */
function catSat(key){if(!key)return false;let v=sv("mk_categories"),L=v&&typeof mkCols==="function"?mkCols(v):[],used={},o={},n=0;
 L.forEach(c=>{if(!c[0])return;let k=mkSlug(c[0])||"kategori",x=k,i=2;while(used[x])x=k+"-"+i++;used[x]=1;n++;o[x]=norm(c[2]||"").includes("satis")});
 if(!n){let K=(MKT.bos&&MKT.bos.kategoriler)||{};return !!(K[key]||{}).saticisiz}
 return key==="ozel"&&!(key in o)?sv("mk_days_on")===true:!!o[key]}
function brandTag(){if(sv("mk_hashtags")==="none")return "";let t=String(mkT("mk_brand_hashtag")||"").trim();return t&&t[0]!=="#"?"#"+t.replace(/\s+/g,""):t}
/* bağlantı: plan şablonunun utm() işleviyle aynı; tam adresin başına site eklenmez */
function utm(link,src,content,site,camp){if(!link)return "";let m=String(link).match(/^([^#]*)(#.*)?$/);if(!m)return String(link);
 return (/^https?:\/\//i.test(link)?"":site)+m[1]+(m[1].includes("?")?"&":"?")+"utm_source="+src+"&utm_medium=social&utm_campaign="+camp+"&utm_content="+content+(m[2]||"")}
function formCtx(id){let site=String(state.domain_name||"").trim();if(site&&!/^https?:\/\//i.test(site))site="https://"+site.replace(/^\/+/,"");
 let ids=window.SP?SP.sorted():[],pre=String(mkT("mk_prefix")||"ÖNEK").toUpperCase(),et=mkT("mk_period_label");
 return {site:site.replace(/\/$/,""),camp:mkT("mk_utm_campaign")||(et?mkSlug(et):"sosyal"),no:(pre+"-SM-"+String(ids.indexOf(id)+1).padStart(3,"0")).toLowerCase(),tag:brandTag(),sat:catSat}}
/* bir mecrada yayınlanacak tam metin: kendi metni, yoksa ortak metin (X'te plan şablonu gibi kanca + CTA + bağlantı), etiketlerle */
function compose(r,p,c){let k=p.k,own=has(r,"cap_"+k),ownT=has(r,"tags_"+k),sat=c.sat(r.kategori),
  link=r.link?(p.linksiz?"Link profilde 👆":utm(r.link,k,c.no,c.site,c.camp)):"",
  tagTxt=(ownT?val(r,"tags_"+k):sat?"":val(r,"tags")).trim(),brand=sat?"":c.tag;
 const add=(body,list)=>{let seen=new Set(tagsIn(body).map(x=>x.trim().toLocaleLowerCase("tr")));
  return list.join(" ").split(/\s+/).filter(Boolean).filter(t=>{let l=t.toLocaleLowerCase("tr");if(seen.has(l))return false;seen.add(l);return true})};
 if(k==="x"&&!own){let body=[val(r,"hook")||val(r,"title"),r.cta&&r.cta!=="—"&&!sat?"👉 "+r.cta:""].filter(Boolean).join("\n\n"),
   T=add(body,[brand,tagTxt]);if(!ownT)T=T.slice(0,2);
  let tail=(r.link&&!p.linksiz?"\n\n🔗 "+link:"")+(T.length?"\n"+T.join(" "):""),a=Array.from(body);
  if(xlen(body+tail)>280){const size=n=>xlen(a.slice(0,n).join("").trimEnd()+"…"+tail);let lo=Math.min(20,a.length),hi=a.length;/* en uzun sığan önek: ikili aramayla 320 sınırına inilir, oradan 280 e geri gelinir. Ölçülen, çıktıya giden kırpılmış metindir. Sayım her zaman artmaz (adressiz "https://" sondaki "…" ile bağlantı sayılır, tuş emojisi parçaları birleşir); 40 lık pay bunu karşılar */while(lo<hi){const m=(lo+hi+1)>>1;if(size(m)<=320)lo=m;else hi=m-1}while(lo>20&&size(lo)>280){do lo--;while(lo>20&&/\s/.test(a[lo-1]))}a.length=lo;body=a.join("").trimEnd()+"…"}
  return (body+tail).trim()}
 let body=(own?val(r,"cap_"+k):val(r,"cap")||val(r,"hook")||val(r,"title")).split("{link}").join(link),
  T=add(body,[brand,tagTxt]);
 return (body+(T.length?"\n\n"+T.join(" "):"")).trim()}
/* formda gösterilen sayaç ve notlar */
function meter(r,p,c){let k=p.k,own=has(r,"cap_"+k),text=compose(r,p,c),n=count(k,text),hard=HARD[k],bad=false,out=[],notes=[];
 let src=own?"platform metni":k==="x"?"kanca ve CTA'dan üretilen metin":has(r,"cap")?"ortak metin":"metin girilmedi";
 if(hard){out.push(`${nf(n)} / ${nf(hard)} karakter (platform sınırı)`);bad=n>hard}else out.push(`${nf(n)} karakter`);
 if(p.max&&p.max!==hard){out.push(`plan sınırı ${nf(p.max)}${hard?"":" (resmî sınır doğrulanmadı)"}`);if(n>p.max)bad=true}
 let tc=tagsIn(text).length,m=HTAG[k];out.push(`${tc} etiket${m?` (en çok ${m})`:""}`);
 if(m&&tc>m){bad=true;notes.push(k==="youtube"?"YouTube 60'tan çok etikette hepsini yok sayar.":`${p.ad} en çok ${m} etiket kabul eder.`)}
 if(k==="threads"&&tc>1){bad=true;notes.push("Threads bir gönderide tek konu etiketi kabul eder.")}
 let pol=sv("mk_hashtags");if(pol==="none"&&tc)notes.push("Etiket Politikası: etiket kullanılmaz.");
 if(pol==="per_platform"){let o=opts(FI.mk_hashtags).find(x=>x.value===pol),re=((o&&o.label)||"").match(new RegExp(p.ad.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+" (\\d+–\\d+)"));if(re)notes.push(`Etiket Politikası: ${p.ad} ${re[1]} etiket.`)}
 return {bad,text:`${src}: ${out.join(" · ")}${bad?" — ölçü dışı":""}${notes.length?" · "+notes.join(" "):""}`}}
/* hesap adresi (Ortak Bilgiler › Sosyal Hesap Adresleri; salt okunur) */
function account(id,p){let f=FI.mk_accounts,raw=f&&shown(f)?String(accVal(f)[p.k]||"").trim():"",url=mkUrl(raw),
  go=`<button type="button" class="linkBtn" onclick="goToField('oc_accounts','mk_accounts')">Kararı aç</button>`;
 if(!raw)return `<p class="prHint spAcc">Hesap: adres girilmemiş ${go}</p>`;
 return `<p class="prHint spAcc">Hesap: ${url?`<a href="${E(url)}" target="_blank" rel="noopener noreferrer">${E(raw)}</a>`:`<span>${E(raw)}</span>`} ${go} <button type="button" class="prAdd spAccAdd" data-spacc="${E(p.k)}" ${q(id)}>Adresi metne ekle</button> <span class="spAccMsg" aria-live="polite"></span></p>`}
function hidden(r){let on=new Set(plats().map(p=>p.k)),K=[...new Set(Object.keys(r).map(k=>(k.match(/^(?:cap|tags)_(.+)$/)||[])[1]).filter(k=>k&&!on.has(k)&&(has(r,"cap_"+k)||has(r,"tags_"+k))))];
 return K.length?`<p class="prHint">Seçili olmayan platformların girdileri saklanıyor: ${E(K.map(allName).join(", "))}. Mecralar'da yeniden seçilince görünür.</p>`:""}
const ownMark=(r,k)=>has(r,"cap_"+k)||has(r,"tags_"+k);
function platBox(id,r){let P=plats();
 if(!P.length)return `<p class="prHint">Platform seçilmemiş. <button type="button" class="linkBtn" onclick="goToField('mk_social','mk_platforms')">Pazarlama › Sosyal Medya › Mecralar</button> kararında seçilen platformlar burada sekme olur.</p>`+hidden(r);
 let cur=P.some(p=>p.k===TAB[id])?TAB[id]:P[0].k,c=formCtx(id),sid=E(id);
 let tabs=`<div class="spTabs" role="tablist" aria-label="Platform">${P.map(p=>`<button type="button" role="tab" class="spTab${p.k===cur?" on":""}" id="spt-${sid}-${p.k}" aria-controls="spp-${sid}-${p.k}" aria-selected="${p.k===cur}" tabindex="${p.k===cur?0:-1}" data-sptab="${p.k}" ${q(id)}>${E(p.ad)}<span class="spDot"${ownMark(r,p.k)?"":" hidden"} title="Bu platforma özel metin ya da etiket var"> ●</span></button>`).join("")}</div>`;
 let panels=P.map(p=>{let m=meter(r,p,c),a=s=>`data-s="${s}" ${q(id)} aria-label="${E(p.ad)} ${s.startsWith("cap")?"gönderi metni":"etiketleri"}"`,
   ph=p.k==="x"?"Boş bırakılırsa plan sayfasında kanca, CTA ve bağlantıdan üretilir (ortak metin X'te kullanılmaz)":"Boş bırakılırsa ortak metin kullanılır; {link} yazılan yere bağlantı gelir";
  return `<div class="spPanel" role="tabpanel" id="spp-${sid}-${p.k}" aria-labelledby="spt-${sid}-${p.k}" data-sppanel="${p.k}"${p.k===cur?"":" hidden"}>${account(id,p)}${p.linksiz?`<p class="prHint">Bu mecrada tıklanabilir bağlantı yok; {link} yerine “Link profilde 👆” yazılır.</p>`:""}<label class="prF"><span>${E(p.ad)} gönderi metni</span><textarea class="control" rows="5" ${a("cap_"+p.k)} placeholder="${E(ph)}">${E(val(r,"cap_"+p.k))}</textarea></label><label class="prF"><span>${E(p.ad)} etiketleri</span><input class="control" type="text" ${a("tags_"+p.k)} value="${E(val(r,"tags_"+p.k))}" placeholder="Boş bırakılırsa ortak etiketler kullanılır" autocomplete="off"></label><small class="prMeter spMeter${m.bad?" bad":""}" data-spm="${p.k}">${E(m.text)}</small></div>`}).join("");
 return tabs+panels+hidden(r)}
/* format ve yerleşim: İçerik Formatları'ndaki formatın, seçili platformlardaki yerleşimleri */
function placeText(r){let x=(MKT.formatlar||{})[r.f],P=plats();if(!x||!Array.isArray(x.plat)||!P.length)return "";
 let wa=P.some(p=>p.k.startsWith("whatsapp")),L=x.plat.filter(t=>P.some(p=>t===p.ad||t.startsWith(p.ad+" "))||(wa&&t.startsWith("WhatsApp Durum")));
 return L.length?`Format ve yerleşim · ${x.ad||(window.SP?SP.fmtAd(r.f):r.f)}: ${L.join(", ")}`:""}
const sureOk=v=>/^[1-9]\d{0,4}$/.test(String(v).trim());
const sureMsg=r=>has(r,"sure")&&!sureOk(r.sure)?"Süre tam sayı (saniye) olmalı.":"";
function formatExtra(id,r){let t=placeText(r);
 return `<p class="prHint spPlace"${t?"":" hidden"}>${E(t)}</p><div class="spSure"${DUR_F.includes(r.f)?"":" hidden"}><label class="prF"><span>Süre (saniye)</span><input class="control" type="text" inputmode="numeric" data-s="sure" ${q(id)} aria-label="Süre (saniye)" value="${E(val(r,"sure"))}" placeholder="ör. 30" autocomplete="off"></label><small class="prMeter bad spSureW" aria-live="polite">${E(sureMsg(r))}</small></div>`}
/* hukuk görüşü ve yayın durumu */
function flagged(id){if(!window.LG||!legalOn())return "";let c=formCtx(id).no.toUpperCase(),x=LG.items().find(i=>i.tur==="sosyal"&&i.ref.toUpperCase()===c);if(!x)return "";
 return x.why.filter(w=>w[0]!=="kayit"&&w[0]!=="kapsam"&&w[2].length).map(w=>w[1]).join("; ")}
function legalWarn(id,r){if(r.hukuk!=="yok")return "";let w=flagged(id);return w?`Metinde işaretlenen ifadeler var (${w}); “Gerekli değil” seçimi bu paylaşımı hukuk bekleyenlerden düşürür.`:""}
function statusBox(id,r){let chk=(p,t)=>`<label class="blChk"><input type="checkbox" data-s="${p}" ${q(id)}${r[p]?" checked":""}> ${t}</label>`,
  go=legalOn()?`<button type="button" class="linkBtn" onclick="goToField('ip_legal','ip_lg_review')">Hukuk İnceleme Listesi</button>`:`<span>Hukuk Değerlendirmesi kararı kapalı.</span> <button type="button" class="linkBtn" onclick="goToField('mk_legal','mk_legal_on')">Kararı aç</button>`;
 return `<div class="blAct">${chk("onay","Onaylı")}${chk("yayinlandi","Yayınlandı")}</div><div class="blGrid"><label class="prF"><span>Hukuk görüşü</span><select class="control" data-native data-s="hukuk" ${q(id)} aria-label="Hukuk görüşü"><option value="">Seçin</option>${Object.entries(HUK).map(([v,t])=>`<option value="${v}"${v===r.hukuk?" selected":""}>${t}</option>`).join("")}</select></label><label class="prF"><span>Hukuk notu</span><input class="control" type="text" data-s="hukukNot" ${q(id)} aria-label="Hukuk notu" value="${E(val(r,"hukukNot"))}" placeholder="Kısa not" autocomplete="off"></label></div><small class="prMeter bad spHW" aria-live="polite">${E(legalWarn(id,r))}</small><p class="prHint">${go}</p>`}
function sections(id,r){return [["Platforma göre metin",platBox(id,r)],["Yayın durumu",statusBox(id,r)]]}
function badges(r){return `<span class="spBadges">${r.yayinlandi?`<span class="spBadge pub">Yayınlandı</span>`:""}${r.onay?`<span class="spBadge ok">Onaylı</span>`:""}${r.hukuk==="bekliyor"?`<span class="spBadge warn">Hukuk bekliyor</span>`:r.hukuk==="degisiklik"?`<span class="spBadge warn">Hukuk: değişiklik</span>`:""}</span>`}
/* kayıt değişince formu yerinde güncelle */
function onPut(id,p,d,r){if(!d)return;
 if(p==="onay"||p==="yayinlandi"||p==="hukuk"){let b=d.querySelector(":scope>summary .spBadges");if(b)b.outerHTML=badges(r)}
 if(p==="hukuk"||p==="cap"||p==="title"||p==="hook"||p==="cta"||/^gorsel(Alt|Baslik|Altyazi|Aciklama)$/.test(p)||/^br\.(fikir|mesaj|slogan|gbaslik|kanit|altacik|altbaslik|ana|destek|fayda|vurgu|dipnot|slayt|sahne)$/.test(p)){let w=d.querySelector(".spHW");if(w)w.textContent=legalWarn(id,r)}
 if(p==="f"){let t=placeText(r),a=d.querySelector(".spPlace");if(a){a.textContent=t;a.hidden=!t}let s=d.querySelector(".spSure");if(s)s.hidden=!DUR_F.includes(r.f)}
 if(p==="sure"){let w=d.querySelector(".spSureW");if(w)w.textContent=sureMsg(r)}
 let c=null;d.querySelectorAll(".spMeter").forEach(m=>{let x=plats().find(z=>z.k===m.dataset.spm);if(!x)return;c=c||formCtx(id);let v=meter(r,x,c);m.textContent=v.text;m.classList.toggle("bad",v.bad)});
 d.querySelectorAll("[data-sptab]").forEach(t=>{let s=t.querySelector(".spDot");if(s)s.hidden=!ownMark(r,t.dataset.sptab)})}
function show(btn){let box=btn.closest(".prBody"),id=JSON.parse(btn.dataset.r),k=btn.dataset.sptab;if(!box)return;TAB[id]=k;
 box.querySelectorAll("[data-sptab]").forEach(t=>{let on=t.dataset.sptab===k;t.classList.toggle("on",on);t.setAttribute("aria-selected",on);t.tabIndex=on?0:-1});
 box.querySelectorAll("[data-sppanel]").forEach(x=>x.hidden=x.dataset.sppanel!==k)}
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".spBox [data-sptab],.spBox [data-spacc]");if(!b)return;
 if(b.hasAttribute("data-sptab")){show(b);return}
 if(!requireProject())return;
 let id=JSON.parse(b.dataset.r),k=b.dataset.spacc,r=(window.SP?SP.store():{})[id];if(!r)return;
 let url=mkUrl(String(accVal(FI.mk_accounts)[k]||"").trim())||String(accVal(FI.mk_accounts)[k]||"").trim(),
  ta=b.closest(".spPanel").querySelector(`textarea[data-s="cap_${k}"]`),msg=b.parentElement.querySelector(".spAccMsg");if(!url||!ta)return;
 let base=ta.value.trim()||(k==="x"?[r.hook||r.title,r.cta&&r.cta!=="—"?"👉 "+r.cta:"",r.link?"🔗 {link}":""].filter(Boolean).join("\n\n"):String(r.cap||"").trim());
 if(base.includes(url)){if(msg)msg.textContent="Adres metinde zaten var.";return}
 ta.value=base?base+"\n\n"+url:url;ta.dispatchEvent(new Event("input",{bubbles:true}));if(msg)msg.textContent="Adres eklendi."},true);
document.addEventListener("keydown",e=>{let t=e.target;if(!t.matches||!t.matches(".spBox [data-sptab]")||!["ArrowLeft","ArrowRight","Home","End"].includes(e.key))return;
 let L=[...t.parentElement.querySelectorAll("[data-sptab]")],i=L.indexOf(t),n=e.key==="Home"?0:e.key==="End"?L.length-1:(i+(e.key==="ArrowRight"?1:-1)+L.length)%L.length;e.preventDefault();show(L[n]);L[n].focus()});
/* içe aktarma, kural */
function imp(x,r){const map=(o,pre)=>{if(o&&typeof o==="object"&&!Array.isArray(o))Object.entries(o).forEach(([k,v])=>{if(/^[a-z_]{1,30}$/.test(k)&&FI.mk_platforms.options.some(z=>z.value===k)){let t=Array.isArray(v)?v.join(pre==="tags_"?" ":"\n"):String(v==null?"":v).trim();if(t)r[pre+k]=t}})};
 map(x.sosyal,"cap_");map(x.etiketler,"tags_");["sure","hukukNot"].forEach(k=>{if(x[k]!=null&&String(x[k]).trim())r[k]=String(x[k]).trim()})}
function promptLines(){let P=plats();return (P.length?`\n- sosyal (isteğe bağlı): {"mecra": "o mecraya özel gönderi metni"}; etiketler (isteğe bağlı): {"mecra": "#Etiket"}; mecra anahtarları: ${P.map(p=>p.k+" ("+p.ad+(HARD[p.k]?", en çok "+HARD[p.k]+" karakter":p.max?", plan sınırı "+p.max:"")+")").join(", ")}. Yazılmayan mecrada cap ve tags kullanılır`:"")+"\n- sure (isteğe bağlı): Reels / video / Story süresi, saniye. Onay, yayınlandı ve hukuk görüşü yazma; bunlar elle işaretlenir"}
function rule(S){let R=Object.values(S),own=R.filter(r=>Object.keys(r).some(k=>/^(cap|tags)_/.test(k)&&has(r,k))).length,ap=R.filter(r=>r.onay).length,pub=R.filter(r=>r.yayinlandi).length,
  h=Object.entries(HUK).map(([k,t])=>[t.toLocaleLowerCase("tr"),R.filter(r=>r.hukuk===k).length]).filter(x=>x[1]),out=[];
 if(own)out.push(`${own} paylaşımda platforma özel metin ya da etiket var (boş mecralarda ortak metin ve etiketler kullanılır; X'te metin kanca ve CTA'dan üretilir)`);
 if(ap)out.push(`${ap} paylaşım onaylı`);if(pub)out.push(`${pub} paylaşım yayınlandı`);if(h.length)out.push(`hukuk görüşü: ${h.map(x=>x[0]+" "+x[1]).join(", ")}`);
 return out.length?" "+out.join("; ").replace(/^./,c=>c.toLocaleUpperCase("tr"))+".":""}
/* plan dosyası: paylasimlar[] üzerine sosyal{mecra}, yayinlandi; onay, süre ve (hukuk modülü kapalıysa) hukuk görüşü note'a */
function mark(o,id){Object.defineProperty(o,"__sp",{value:id,enumerable:false})}
function exp(L,B){let S=window.SP?SP.store():{},M=B.marka||{},SB=M.seriBasamak||3,PFX=String(M.onek||"MRK").toUpperCase(),
  key=x=>String((x.d||x.tarih||"")+""+(x.t||x.saat||"")),order=L.slice().sort((a,b)=>key(a).localeCompare(key(b))),
  site=String(M.site||"").replace(/\/$/,""),tag=String(M.etiket||"");if(tag.includes("{{"))tag="";
 let mec=(B.mecralar||[]),sel=plats(),K=B.kategoriler||{},anyPub=false;
 L.forEach(o=>{let r=S[o.__sp];if(!r)return;let c={site,camp:(B.donem||{}).utm||"sosyal",no:(PFX+"-SM-"+String(order.indexOf(o)+1).padStart(SB,"0")).toLowerCase(),tag,sat:k=>!!(K[k]||{}).saticisiz},out={};
  sel.forEach(p=>{if(!ownMark(r,p.k))return;let m=mec.find(x=>x.k===p.k);if(!m||(m.format&&!m.format.includes(r.f)))return;let t=compose(r,{k:p.k,linksiz:!!m.linksiz},c);if(t)out[p.k]=t});
  if(Object.keys(out).length)o.sosyal=out;
  if(r.yayinlandi){o.yayinlandi=true;anyPub=true}
  let n=[o.note,r.onay?"Onay: onaylı olarak işaretlendi.":"",DUR_F.includes(r.f)&&sureOk(val(r,"sure"))?`Süre: ${val(r,"sure").trim()} sn.`:"",
   !legalOn()&&HUK[r.hukuk]?`Hukuk görüşü: ${HUK[r.hukuk].toLocaleLowerCase("tr")}${has(r,"hukukNot")?" — "+val(r,"hukukNot").trim():""}.`:""].filter(Boolean).join("\n");
  if(n)o.note=n});
 if(anyPub&&sv("mk_flow_published")!==false)B.yayinlandiKutusu=true;
 return L}
/* eksikler */
if(typeof mkIssues==="function"){const _mi=mkIssues;mkIssues=function(){let L=_mi.apply(this,arguments);try{if(!window.SP||!shown(FI[FID]))return L;let S=SP.store(),ids=Object.keys(S),go=`<button type="button" class="linkBtn" onclick="goToField('ip_social','${FID}')">İçerik Planlama › Sosyal Paylaşımlar</button>`,P=plats(),
   over=ids.filter(i=>P.some(p=>ownMark(S[i],p.k)&&meter(S[i],p,formCtx(i)).bad)).length,pub=ids.filter(i=>S[i].yayinlandi).length;
  if(over)L.push(`${over} paylaşımda platforma özel metin ya da etiket ölçü dışı — ${go}.`);
  if(pub&&sv("mk_flow_published")===false)L.push(`${pub} paylaşım “Yayınlandı” işaretli ama Onay Akışı'nda yayınlandı işareti kapalı; plan sayfası kutuyu göstermez — ${go}.`)}catch(e){console.error("Paylaşım platform denetimi",e)}return L}}
window.SPX={sections,formatExtra,badges,onPut,allCap:r=>{let P=plats();return P.length>0&&P.every(p=>has(r,"cap_"+p.k))},texts:r=>Object.keys(r).filter(k=>/^cap_/.test(k)).map(k=>r[k]),legalLabel,imp,promptLines,rule,mark,exp,compose,count};
})();
