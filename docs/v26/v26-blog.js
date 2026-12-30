/* 13.3 Blog Yazıları — kayıt düzenleyicisi (2026-11-15). Kullanıcı kararları: kayıt derinliği plan + SEO alanları; kayıtlar elle
   eklenir ya da Claude'un ürettiği içerik planı (JSON) içe aktarılır (aynı kimlik güncellenir); ek alanlar yazı türü, ilgili ürün /
   hizmet, özel gün, yardımcı kelimeler / etiketler / 📥; alt menü Pazarlama › Blog Yayın Sıklığı "Blog yok" değilse görünür.
   Değer: state.ip_blogs = {id: {tarih, saat, kategori, grup, huni, baslik, anahtar, h2, link, slug, metaTitle, metaDesc, ozet, cta,
   tur, urun (13.2 kalem anahtarı), ozelGun (OG-…), yardimci, etiketler, dl}} — listeler satır satır metin. Kimlik B-001, B-002 …
   (kalıcı); seri no plan sayfasında tarih sırasından üretilir. Seçenekler Pazarlama kararlarından: kategori ← İçerik Kategorileri
   (mkPlanData ile aynı anahtarlar), huni ← Huni Modeli (AIDA / TOFU etiketleri F / D / K olarak saklanır; F / D / K / S'de S
   şablona huni.S olarak gider), yazı türü ← Yazı Türleri, ölçüler ← Meta Alan ve Başlık Ölçüleri, 📥 ← İndirilebilir İçerik,
   özel gün ← Özel Gün Takvimi (plan dönemindeki günler). Aktarım bloglar[] (KILAVUZ 18.4). Kaynak docs/v26/v26-blog.js →
   docs/v26/blog_ekle.py. Blog kaydında "Paylaşım taslakları oluştur" (İçerik Türetme Modeli her blogdan türeyen / karma iken; window.spDerive,
   v26-social.js); seçenek yardımcıları window.BL ile 13.4'e açılır.
   2026-12-29 (kullanıcı isteği): kayda kitle, ton (boşsa genel karar: Kitle Notları / Marka Ses Tonu), yayinAdres (yayındaki tam adres;
   link = CTA hedefi ayrı kalır), html (olduğu gibi saklanır; kurala ve prompta yalnız dolu / boş + karakter sayısı), toc ve öne çıkan
   görsel (gorselUrl, gorselDosya, gorselAlt, gorselBaslik, gorselAltyazi, gorselAciklama) eklendi. Ölçü ve zorunlu bilgiler için ikinci
   karar açılmaz: Kapak Görseli ve Görsel Bilgileri kararları gösterilir. Yeni alanlar doluluk yüzdesine girmez (plan + SEO ölçüsü).
   Plan JSON'una yalnız şablonun tanıdığı kitle ve gorsel{} gider (gorsel.url ek anahtardır); html plan JSON'una yazılmaz. */
(function(){
const FID="ip_blogs";
if(!FI[FID]||!window.REC)return;
const OPEN=new Set();let IMP=false;
const sv=id=>{let f=FI[id];return f&&shown(f)?state[id]:undefined};
const clean=s=>String(s||"").replace(/\s*\(önerilen\)/g,"").trim();
const lines=s=>String(s||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
const words=s=>String(s||"").trim().split(/\s+/).filter(Boolean).length;
const DRE=/^\d{4}-\d{2}-\d{2}$/,TRE=/^([01]\d|2[0-3]):[0-5]\d$/;
function store(){let v=state[FID];return v&&typeof v==="object"&&!Array.isArray(v)?v:{}}
function filled(r){return !!r&&Object.entries(r).some(([k,v])=>k==="kw"?kwOf(r).some(x=>x&&String(x.k||"").trim()):String(v||"").trim()!=="")}
/* Anahtar kelime tablosu (2026-12-31, kullanıcı isteği: "hizmet sayfalarındaki gibi anahtar kelime ekleyebilmeliyim"): ürün kayıtlarının
   tablosuyla aynı hücreler ve pr* sınıfları; değer r.kw = [{k, tur, niyet, oncelik, durum, hacim, zorluk, cpc, guven}]. Eski "yardimci"
   metni bir kez “Yardımcı” satırlarına taşınır; yardimci artık tablodaki Yardımcı satırlarından türer. Kaynak: docs/v26/blog_kelime_ekle.py */
const KW={tur:["Odak","Yardımcı","Uzun kuyruk","Marka","Etiket","Negatif"],niyet:["Bilgi","Ticari","İşlem","Marka"],oncelik:["P1","P2","P3"],durum:["Hedefleniyor","Planlı","Önerilen","Bırakıldı"],guven:["Kesin","Olası","Tahmin"]};
const KWL={k:"Kelime",tur:"Tür",niyet:"Niyet",oncelik:"Öncelik",durum:"Durum",hacim:"Hacim",zorluk:"KD",cpc:"TBM",guven:"Güven"},KWF=Object.keys(KWL);
function kwOf(r){return Array.isArray(r&&r.kw)?r.kw:[]}
function kwSync(r){if(!r||!Array.isArray(r.kw))return;let y=r.kw.filter(x=>x&&x.tur==="Yardımcı"&&x.durum!=="Bırakıldı"&&String(x.k||"").trim()).map(x=>String(x.k).trim());if(y.length)r.yardimci=y.join("\n");else delete r.yardimci;if(!r.kw.length)delete r.kw}
function kwMig(r){if(!r||!String(r.yardimci||"").trim())return false;let L=kwOf(r).slice(),have=new Set(L.map(x=>norm(String(x&&x.k||"").trim()))),ch=false;
 String(r.yardimci).split(/\r?\n/).map(x=>x.trim()).filter(Boolean).forEach(k=>{let n=norm(k);if(!have.has(n)){have.add(n);L.push({k,tur:"Yardımcı"});ch=true}});if(ch)r.kw=L;return ch}
function kwMigAll(){let S=store(),ch=0;Object.values(S).forEach(r=>{if(!r||typeof r!=="object")return;let a=r.yardimci,m=kwMig(r);kwSync(r);if(m||r.yardimci!==a)ch++});
 if(ch){state[FID]=S;if(typeof projectReady!=="function"||projectReady())try{save()}catch(e){console.error("Blog anahtar kelimeleri taşınamadı",e)}}}
function kwIn(L){let o=[],have=new Set();(Array.isArray(L)?L:[]).forEach(x=>{if(typeof x==="string")x={k:x};if(!x||typeof x!=="object")return;let k=String(x.k||x.kelime||"").trim(),n=norm(k);if(!k||have.has(n))return;have.add(n);
 let y={k};["tur","niyet","oncelik","durum","guven"].forEach(f=>{let v=norm(String(x[f]||"").trim()),m=v&&KW[f].find(z=>norm(z)===v);if(m)y[f]=m});["hacim","zorluk","cpc"].forEach(f=>{if(x[f]!=null&&String(x[f]).trim())y[f]=String(x[f]).trim()});o.push(y)});return o}
function kwOut(r){return kwOf(r).filter(x=>x&&String(x.k||"").trim()).map(x=>{let y={k:String(x.k).trim()};["tur","niyet","oncelik","durum","guven"].forEach(z=>{if(x[z])y[z]=x[z]});
 ["hacim","zorluk","cpc"].forEach(z=>{let v=String(x[z]||"").replace(/\./g,"").replace(",",".").trim();if(v&&Number.isFinite(+v))y[z]=+v});return y})}
function kwTable(id,r){let L=kwOf(r),a=`data-r='${E(JSON.stringify(id))}'`,c=(f,h)=>`<label class="prKwC"><span class="prKwL" aria-hidden="true">${KWL[f]}</span>${h}</label>`,
 s=(n,f,v)=>c(f,`<select class="control" data-native data-bkw="${n}" data-f="${f}" ${a} aria-label="Kelime ${n+1}: ${KWL[f]}"><option value="">—</option>${KW[f].map(x=>`<option${x===v?" selected":""}>${E(x)}</option>`).join("")}</select>`),
 t=(n,f,v,ph)=>c(f,`<input class="control" type="text" data-bkw="${n}" data-f="${f}" ${a} value="${E(v||"")}" placeholder="${E(ph)}" aria-label="Kelime ${n+1}: ${KWL[f]}" autocomplete="off">`);
 return `${L.length?"":`<p class="prHint">Henüz kelime yok. Her kelimeyi “+ Kelime ekle” ile ayrı satıra girin ya da aşağıdaki “Toplu ekle” kutusuna yapıştırın.</p>`}<div class="prKw" role="table" aria-label="Anahtar kelimeler"><div class="prKwH" role="row">${KWF.map(f=>`<span>${KWL[f]}</span>`).join("")}<span></span></div>${L.map((x,n)=>`<div class="prKwR" role="row">${t(n,"k",x.k,"Kelime")}${s(n,"tur",x.tur)}${s(n,"niyet",x.niyet)}${s(n,"oncelik",x.oncelik)}${s(n,"durum",x.durum)}${t(n,"hacim",x.hacim,"—")}${t(n,"zorluk",x.zorluk,"0–100")}${t(n,"cpc",x.cpc,"—")}${s(n,"guven",x.guven)}<button type="button" class="prDel" data-bkwdel="${n}" ${a} aria-label="Kelime ${n+1} satırını sil" title="Sil">×</button></div>`).join("")}</div>`+
 `<button type="button" class="prAdd" data-bkwadd ${a}>+ Kelime ekle</button><details class="prKwBulk"><summary>Toplu ekle (her satıra bir kelime)</summary><textarea class="control" rows="4" data-bkwbulk aria-label="Toplu kelime ekle: her satıra bir kelime" placeholder="ana konu nedir&#10;ana konu nasıl yapılır"></textarea><button type="button" class="prAdd" data-bkwbulkadd ${a}>Satır olarak ekle</button><p class="prHint">Her satır “Yardımcı” türünde ayrı bir kelime satırı olur; tabloda zaten olan kelime yeniden eklenmez. Tür, niyet ve diğer hücreleri sonra tabloda seçin.</p></details><p class="prHint">Hacim, KD ve TBM yalnız araçtan (Anahtar Kelime Planlayıcı, Semrush, Ahrefs) alınır; tahmin yazılmaz, kaynağı Güven sütununda belirtilir.</p>`}
function kwEdit(id,fn){let S=store(),r=S[id]=S[id]||{},snap=JSON.stringify(r);fn(r);kwSync(r);state[FID]=S;
 if(!commit(id)){let o=store();o[id]=JSON.parse(snap);state[FID]=o;commit(null);refreshField(FID);console.error("Blog anahtar kelimesi saklanamadı: tarayıcı deposu dolu")}}
document.addEventListener("input",e=>{let t=e.target;if(!t.closest||!t.closest(".blBox")||t.dataset.bkw===undefined)return;if(!requireProject()){refreshField(FID);return}
 let id=JSON.parse(t.dataset.r),n=+t.dataset.bkw,f=t.dataset.f;if(!KWF.includes(f))return;kwEdit(id,r=>{let L=r.kw=kwOf(r);L[n]=L[n]||{};if(String(t.value).trim()==="")delete L[n][f];else L[n][f]=t.value})},true);
document.addEventListener("change",e=>{let t=e.target;if(t.matches&&t.matches(".blBox select[data-bkw]"))t.dispatchEvent(new Event("input",{bubbles:true}))},true);
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".blBox button");if(!b||!(b.hasAttribute("data-bkwadd")||b.hasAttribute("data-bkwbulkadd")||b.dataset.bkwdel!==undefined))return;if(!requireProject())return;let id=JSON.parse(b.dataset.r);
 if(b.hasAttribute("data-bkwadd")){kwEdit(id,r=>{r.kw=kwOf(r).concat([{}])});OPEN.add(id);refreshField(FID);let rr=document.querySelectorAll(`.prRec[data-bid="${CSS.escape(id)}"] .prKwR`);if(rr.length)rr[rr.length-1].querySelector("input").focus()}
 else if(b.hasAttribute("data-bkwbulkadd")){let ta=b.parentElement.querySelector("textarea[data-bkwbulk]"),add=String(ta&&ta.value||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean);if(!add.length){if(ta)ta.focus();return}
  kwEdit(id,r=>{let L=r.kw=kwOf(r),have=new Set(L.map(x=>norm(String(x&&x.k||"").trim())));add.forEach(w=>{let n=norm(w);if(!have.has(n)){have.add(n);L.push({k:w,tur:"Yardımcı"})}})});OPEN.add(id);refreshField(FID)}
 else{kwEdit(id,r=>{kwOf(r).splice(+b.dataset.bkwdel,1)});OPEN.add(id);refreshField(FID)}},true);
/* ölçüler — Pazarlama › Meta Alan ve Başlık Ölçüleri */
const LIM={template:{baslik:{c:[35,65]},slug:{c:[20,60],w:[2,6]},metaTitle:{c:[45,60]},metaDesc:{c:[140,160]},ozet:{w:[40,70],c:[250,450]},cta:{w:[3,6],c:[15,35]},anahtar:{w:[2,5]}},
 chars:{baslik:{max:64},slug:{max:75},metaTitle:{c:[35,60]},metaDesc:{c:[120,160]},ozet:{w:[40,60]},cta:{w:[3,6],c:[15,35]},anahtar:{w:[1,3]}},
 brief:{baslik:{c:[35,65]},slug:{max:75},metaTitle:{max:55},metaDesc:{c:[150,155]},ozet:{w:[40,60]},cta:{w:[3,6],c:[15,35]},anahtar:{w:[2,5]}}};
LIM.chars_px=LIM.chars;
const lim=()=>LIM[sv("mk_blog_limits")]||LIM.template;
function meter(v,o){if(!o)return "";let c=String(v||"").length,w=words(v),bad=(o.c&&c&&(c<o.c[0]||c>o.c[1]))||(o.w&&w&&(w<o.w[0]||w>o.w[1]))||(o.max&&c>o.max);
 let t=[o.c?`${c} karakter (hedef ${o.c[0]}–${o.c[1]})`:"",o.max?`${c} / en çok ${o.max} karakter`:"",o.w?`${w} kelime (hedef ${o.w[0]}–${o.w[1]})`:""].filter(Boolean).join(" · ");return `<small class="prMeter${bad?" bad":""}" aria-live="polite">${t}${bad?" — ölçü dışı":""}</small>`}
/* yeni kayıt alanlarının sayaçları ve uyarıları */
const num=n=>n.toLocaleString("tr-TR"),cut=(t,n)=>{t=String(t||"").replace(/\s+/g," ").trim();return t.length>n?t.slice(0,n-1)+"…":t};
function fm(p,v){let c=String(v||"").length;
 if(p==="html")return `<small class="prMeter" aria-live="polite">${num(c)} karakter</small>`;
 if(p==="gorselAlt")return `<small class="prMeter${c>125?" bad":""}" aria-live="polite">${num(c)} karakter (öneri: 125'in altında)${c>125?" — uzun":""}</small>`;
 return meter(v,lim()[p])}
const URL_PUB=/^https?:\/\/[^\s\/?#]+\.[^\s\/?#]+(?:[\/?#]\S*)?$/i,URL_IMG=/^(?:https:\/\/[^\s\/?#]+\.[^\s\/?#]+(?:[\/?#]\S*)?|\/(?!\/)\S*)$/i,FILE_RE=/^[a-z0-9]+(?:-[a-z0-9]+)*\.(?:webp|avif|jpe?g|png|gif|svg)$/;
function fileFrom(u){let s=String(u||"").trim().split(/[?#]/)[0].replace(/^https?:\/\/[^\/]*/i,"").split("/").pop()||"";try{s=decodeURIComponent(s)}catch(e){}
 let m=s.match(/^(.+)\.(webp|avif|jpe?g|png|gif|svg)$/i);if(!m)return "";let t=norm(m[1]).replace(/[^a-z0-9]+/g,"-").replace(/^-+|-+$/g,"");return t?t+"."+m[2].toLowerCase():""}
const IMG_INFO=[["filename","gorselDosya","dosya adı"],["alt","gorselAlt","alternatif metin"],["title","gorselBaslik","başlık"],["caption","gorselAltyazi","altyazı"],["description","gorselAciklama","açıklama metni"]];
function warn(p,r,noCover){let v=String(r[p]||"").trim();
 if(p==="yayinAdres")return v&&!URL_PUB.test(v)?"https:// ile başlayan tam adres girin (örn. https://ornek.com/blog/yazi-adi).":"";
 if(p==="gorselUrl")return v&&!URL_IMG.test(v)?"Bağlantı https:// ile ya da / ile başlamalı, boşluk içermemeli.":"";
 if(p==="gorselDosya"){if(!v)return "";if(!FILE_RE.test(v))return "Dosya adı küçük harf, tireli ve uzantılı olmalı (örn. ornek-gorsel.webp).";
  return !noCover&&String(sv("mk_blog_cover")?lab(FI.mk_blog_cover,state.mk_blog_cover):"").includes("WebP")&&!/\.(webp|avif)$/.test(v)?"Kapak Görseli kararı WebP; bu dosya başka biçimde.":""}
 if(p==="html")return /data:image\//i.test(r.html||"")?"İçerikte gömülü (base64) görsel var; tarayıcı deposunu hızla doldurur. Görseli dosya olarak yükleyip bağlantısını verin.":(r.html||"").length>100000?"İçerik çok büyük; tarayıcı deposu (yaklaşık 5 MB) dolabilir.":"";
 if(p==="gorselEksik"){let M=sv("mk_visual_meta");if(!Array.isArray(M)||!(r.gorselUrl||r.gorselDosya))return "";let e=IMG_INFO.filter(([k,f])=>M.includes(k)&&!String(r[f]||"").trim()).map(x=>x[2]);return e.length?"Görsel Bilgileri kararına göre eksik: "+e.join(", ")+".":""}
 return ""}
const wn=(p,r)=>`<small class="prMeter bad" data-w="${p}" aria-live="polite">${E(warn(p,r))}</small>`;
function preview(r){let u=String(r.gorselUrl||"").trim();return /^https:/i.test(u)&&URL_IMG.test(u)?`<img src="${E(u)}" alt="${E(r.gorselAlt||"")}" loading="lazy" decoding="async" referrerpolicy="no-referrer">`:""}
/* genel kararlar — ikinci giriş açılmaz, yer tutucu ve bağlantı olarak gösterilir */
function genKitle(){let v=String(sv("mk_audience")||""),n=[...v.matchAll(/^\s*Persona:\s*([^|\n]+)/gm)].map(m=>m[1].trim());return cut(n.length?n.join(", "):lines(v)[0]||"",90)}
function genTon(){let v=sv("brand_tone");return v?clean(lab(FI.brand_tone,v)):""}
function dlink(fid,t){let f=FI[fid];return f&&shown(f)?`<button type="button" class="linkBtn" onclick="goToField('${f.section}','${fid}')">${E(t||f.label)} →</button>`:""}
function genHint(fid,val){let l=dlink(fid);return l?`<small class="prHint">${val?"Boşsa genel karar geçerli":"Genel karar henüz verilmedi"}; yalnız bu yazıya özelse doldurun. ${l}</small>`:""}
function imgHint(){let o=[],c=sv("mk_blog_cover"),M=sv("mk_visual_meta");
 if(dlink("mk_blog_cover"))o.push("Oran ve ölçü: "+(c?E(clean(lab(FI.mk_blog_cover,c)))+" · ":"")+dlink("mk_blog_cover"));
 if(dlink("mk_visual_meta"))o.push((Array.isArray(M)&&M.length?"Her görselde: "+E(M.map(x=>clean(lab(FI.mk_visual_meta,x))).join(", "))+" · ":"Zorunlu bilgiler: ")+dlink("mk_visual_meta"));
 return o.map(x=>`<small class="prHint">${x}</small>`).join("")}
/* seçenekler */
function cats(){let L=typeof mkCols==="function"&&sv("mk_categories")?mkCols(sv("mk_categories")):[],o=[],used={};
 L.forEach(c=>{if(!c[0])return;let k=mkSlug(c[0])||"kategori",x=k,i=2;while(used[x])x=k+"-"+i++;used[x]=1;o.push([x,c[0],norm(c[2]||"").includes("satis")])});
 if(!o.length){let K=(MKT.bos&&MKT.bos.kategoriler)||{};Object.keys(K).forEach(k=>o.push([k,K[k].ad,!!K[k].saticisiz]))}
 else if(sv("mk_days_on")===true&&!o.some(x=>x[2])&&!o.some(x=>x[0]==="ozel"))o.push(["ozel","Özel gün",true]);return o.map(x=>[x[0],x[1]])}
function hunis(){let m=sv("mk_funnel");if(m==="none")return null;
 return {aida:[["F","F — Dikkat ve İlgi"],["D","D — İstek"],["K","K — Eylem"]],tofu:[["F","F — TOFU"],["D","D — MOFU"],["K","K — BOFU"]],fdks:[["F","F — Farkındalık"],["D","D — Değerlendirme"],["K","K — Karar"],["S","S — Sadakat"]]}[m]||[["F","F — Farkındalık"],["D","D — Değerlendirme"],["K","K — Karar"]]}
function types(){let v=sv("mk_blog_types");return Array.isArray(v)?v.map(x=>[x,clean(lab(FI.mk_blog_types,x))]):[]}
function prods(){return typeof window.prItems==="function"&&sv("mk_prod_on")===true?window.prItems().map(x=>[x.k,x.ad]):[]}
const pad=n=>String(n).padStart(2,"0"),iso=(y,m,d)=>y+"-"+pad(m)+"-"+pad(d);
function period(){let s=typeof mkDate==="function"?mkDate(mkT("mk_period_start")):null,e=s&&mkEnd(s);return s&&e?[s.toISOString().slice(0,10),e.toISOString().slice(0,10)]:null}
function ogDate(g,y){if(g.yillik&&g.ay&&g.gun)return iso(y,g.ay,g.gun);if(g.kural){let k=g.kural,d=new Date(Date.UTC(y,k.ay-1,1)),off=(k.gun-d.getUTCDay()+7)%7;return iso(y,k.ay,1+off+(k.hafta-1)*7)}if(g.hareketli&&g.tarihler)return g.tarihler[y]||null;return null}
function days(){if(sv("mk_days_on")!==true||!MKT.ozelGunler)return [];if(window.OG&&typeof window.OG.options==="function")return window.OG.options();let P=period(),L=MKT.ozelGunler.liste||[];
 if(!P)return L.map(g=>[g.id,g.ad]);let y0=+P[0].slice(0,4),y1=+P[1].slice(0,4),o=[];L.forEach(g=>{for(let y=y0;y<=y1;y++){let d=ogDate(g,y);if(d&&d>=P[0]&&d<=P[1])o.push([g.id,`${d} · ${g.ad}`,d])}});return o.sort((a,b)=>a[2]<b[2]?-1:1).map(x=>[x[0],x[1]])}
/* biçim */
const q=k=>`data-r='${E(JSON.stringify(k))}'`;
function inp(id,p,label,kind,val,o,ph){let a=`data-b="${E(p)}" ${q(id)} aria-label="${E(label)}"`,ctl=kind==="text"?`<input class="control" type="text" ${a} value="${E(val||"")}" placeholder="${E(ph||"")}" autocomplete="off">`:`<textarea class="control${kind==="html"?" blHtml":""}" rows="${kind==="area"?3:kind==="html"?10:4}" ${a}${kind==="html"?' spellcheck="false"':""} placeholder="${E(ph||"")}">\n${E(val||"")}</textarea>`;
 return `<label class="prF"><span>${E(label)}</span>${ctl}${p==="html"||p==="gorselAlt"?fm(p,val):meter(val,o)}</label>`}
function sel(id,p,label,opts,val,empty){return `<label class="prF"><span>${E(label)}</span><select class="control" data-native data-b="${E(p)}" ${q(id)} aria-label="${E(label)}"><option value="">${E(empty||"Seçin")}</option>${opts.map(([v,t])=>`<option value="${E(v)}"${v===val?" selected":""}>${E(t)}</option>`).join("")}</select></label>`}
function dateWarn(r){let w=[],P=period();if(r.tarih&&!DRE.test(r.tarih))w.push("Tarih GG.AA.YYYY biçiminde olmalı.");else if(r.tarih&&P&&(r.tarih<P[0]||r.tarih>P[1]))w.push(`Tarih plan döneminin (${TRD.fmt(P[0])} – ${TRD.fmt(P[1])}) dışında.`);if(r.saat&&!TRE.test(r.saat))w.push("Saat SS:DD biçiminde olmalı.");return w}
function form(id,r){let L=lim(),g=p=>r[p]||"",h=hunis(),T=types(),Pr=prods(),Dy=days(),secs=[];
 secs.push(["Plan",`<div class="blGrid">${inp(id,"tarih","Yayın tarihi","text",TRD.fmt(g("tarih")),null,"GG.AA.YYYY")}${inp(id,"saat","Saat","text",g("saat"),null,"SS:DD")}</div><small class="prMeter bad blDW" aria-live="polite">${E(dateWarn(r).join(" "))}</small>`+
  `<div class="blGrid">${sel(id,"kategori","Kategori",cats(),g("kategori"))}${h?sel(id,"huni","Huni",h,g("huni")):""}</div>`+
  inp(id,"grup","Başlık grubu (aynı konunun yazıları)","text",g("grup"),null,"Örn. Süreç Otomasyonu")+inp(id,"baslik","Başlık","text",g("baslik"),L.baslik)+
  inp(id,"h2","H2 planı (her satıra bir ara başlık; son madde SSS + CTA)","lines",g("h2"))+
  inp(id,"kitle","Hedef kitle","text",g("kitle"),null,genKitle()||"Bu yazının okuru")+genHint("mk_audience",genKitle())+
  inp(id,"ton","Ton","text",g("ton"),null,genTon()||"Örn. sade ve öğretici")+genHint("brand_tone",genTon())+inp(id,"link","Hedef sayfa (CTA'nın gideceği adres)","text",g("link"),null,"/iletisim")]);
 secs.push(["Anahtar kelimeler",inp(id,"anahtar","Odak anahtar kelime","text",g("anahtar"),L.anahtar)+kwTable(id,r)]);
 secs.push(["SEO alanları",inp(id,"slug","Adres (slug)","text",g("slug"),L.slug,"kucuk-harf-tireli")+inp(id,"yayinAdres","Yayındaki adres (yazı yayımlanınca tam URL)","text",g("yayinAdres"),null,"https://ornek.com/blog/yazi-adi")+wn("yayinAdres",r)+inp(id,"metaTitle","Meta title","text",g("metaTitle"),L.metaTitle)+inp(id,"metaDesc","Meta description","area",g("metaDesc"),L.metaDesc)+inp(id,"ozet","Sayfa özeti","area",g("ozet"),L.ozet)+inp(id,"cta","CTA önerisi","text",g("cta"),L.cta)]);
 secs.push(["İçerik",inp(id,"html","İçerik (HTML)","html",g("html"),null,"<h2>Ara başlık</h2>\n<p>Paragraf…</p>")+wn("html",r)+
  inp(id,"toc","İçindekiler (her satıra bir başlık)","lines",g("toc"))+`<div class="blAct"><button type="button" class="prAdd" data-toc ${q(id)}>H2 planından oluştur</button><small class="prHint blTocMsg" aria-live="polite"></small></div>`]);
 secs.push(["Öne çıkan görsel",imgHint()+inp(id,"gorselUrl","Görsel bağlantısı","text",g("gorselUrl"),null,"https://ornek.com/gorseller/ornek-gorsel.webp")+wn("gorselUrl",r)+`<div class="blPrev">${preview(r)}</div>`+
  inp(id,"gorselDosya","Dosya adı","text",g("gorselDosya"),null,"ornek-gorsel.webp")+wn("gorselDosya",r)+inp(id,"gorselAlt","Alternatif metin","text",g("gorselAlt"),null,"Görselde ne olduğunu anlatan kısa cümle")+
  inp(id,"gorselBaslik","Görsel başlığı (title)","text",g("gorselBaslik"))+inp(id,"gorselAltyazi","Görsel altyazısı","text",g("gorselAltyazi"))+inp(id,"gorselAciklama","Açıklama metni","area",g("gorselAciklama"))+wn("gorselEksik",r)]);
 let ex=(T.length?sel(id,"tur","Yazı türü",T,g("tur")):"")+(Pr.length?sel(id,"urun","İlgili ürün / hizmet",Pr,g("urun"),"İlişki yok"):"")+(Dy.length?sel(id,"ozelGun","Özel gün",Dy,g("ozelGun"),"Bağlı değil"):"")+
  inp(id,"etiketler","Etiketler (her satıra bir etiket)","lines",g("etiketler"))+
  (sv("mk_lead_magnet")===true?`<label class="blChk"><input type="checkbox" data-b="dl" ${q(id)}${g("dl")?" checked":""}> 📥 İndirilebilir içerik (e-posta karşılığı)</label>`:"");
 if(window.BR)secs.push(...BR.section("blog",id,r));secs.push(["Bağlantılar ve etiketler",ex]);
 return secs.map(([t,x])=>`<fieldset class="prSec"><legend>${E(t)}</legend>${x}</fieldset>`).join("")+`<div class="blAct">${typeof window.spDerive==="function"&&["hub","mixed"].includes(sv("mk_derive"))?`<button type="button" class="prAdd" data-derive ${q(id)}>Paylaşım taslakları oluştur</button><small class="prHint blDerMsg" aria-live="polite"></small>`:""}${typeof window.mlDerive==="function"&&sv("mk_mail_on")===true?`<button type="button" class="prAdd" data-mlderive ${q(id)}>Mailing taslakları oluştur</button><small class="prHint blMlMsg" aria-live="polite"></small>`:""}<button type="button" class="prAdd blDelRec" data-del ${q(id)}>Yazıyı sil</button></div>`}
function sorted(){let S=store();return Object.keys(S).sort((a,b)=>{let x=(S[a].tarih||"9999")+(S[a].saat||""),y=(S[b].tarih||"9999")+(S[b].saat||"");return x<y?-1:x>y?1:a<b?-1:1})}
function fillPct(r){let P=["tarih","kategori","baslik","anahtar","h2","slug","metaTitle","metaDesc","ozet","cta"];if(hunis())P.push("huni");return Math.round(P.filter(p=>String(r[p]||"").trim()).length/P.length*100)}
function box(f){kwMigAll();let S=store(),ids=sorted(),pre=String(mkT("mk_prefix")||"ÖNEK").toUpperCase(),hl=Object.fromEntries((hunis()||[]).map(x=>[x[0],x[0]]));
 let rows=ids.map((id,n)=>{let r=S[id],pc=fillPct(r);return `<details class="prRec" data-bid="${E(id)}"${OPEN.has(id)?" open":""}><summary><span class="prPath">${E(pre)}-BLG-${String(n+1).padStart(3,"0")}</span><span class="prPath">${E(TRD.fmt(r.tarih)||"tarih yok")}${r.saat?" "+E(r.saat):""}</span>${r.huni&&hl[r.huni]?`<span class="prChip">${E(r.huni)}</span>`:""}<span class="prName">${E(r.baslik||"Başlıksız yazı")}</span><span class="prPct${pc===100?" ok":""}" title="Plan ve SEO alanlarının doluluğu">%${pc}</span></summary><div class="prBody">${OPEN.has(id)?form(id,r):""}</div></details>`}).join("");
 let imp=IMP?`<div class="blImp"><label class="prF"><span>Claude'un ürettiği blog planını yapıştırın (JSON dizi ya da {"bloglar": […]})</span><textarea class="control" rows="8" id="blImpTx" aria-label="İçe aktarılacak JSON"></textarea></label><div class="blAct"><button type="button" class="btn dark" data-impgo>İçe aktar</button><button type="button" class="btn" data-impcopy>Claude için talimatı kopyala</button><button type="button" class="btn" data-impx>Vazgeç</button></div><p class="prHint" id="blImpMsg" aria-live="polite"></p></div>`:"";
 return `<div class="field" data-field-id="${FID}"><h2>${E(f.label)}</h2><div class="explain">${E(f.explanation)}</div><div class="prBox blBox"><div class="prHead"><p><b>${ids.length}</b> yazı · seri numaraları tarih sırasından üretilir (önek Plan & Dönem'den).</p><div class="blAct"><button type="button" class="prAdd" data-add>+ Yazı ekle</button><button type="button" class="prAdd" data-imp>İçe aktar (JSON)</button></div></div>${imp}${ids.length?`<div class="prList">${rows}</div>`:`<p class="prEmpty">Henüz yazı yok. “+ Yazı ekle” ile tek tek ekleyin ya da Claude'un ürettiği planı içe aktarın.</p>`}</div>${rule(f)?`<div class="rule"><b>BU SEÇİMDEN OLUŞAN KURAL</b>${E(rule(f))}</div>`:""}</div>`}
/* kayıt işlemleri */
function nextId(){let S=store(),n=Object.keys(S).map(k=>+((k.match(/^B-(\d+)$/)||[])[1]||0)).reduce((a,b)=>Math.max(a,b),0);return "B-"+String(n+1).padStart(3,"0")}
const FULL="Tarayıcı deposu dolu: ";
function commit(id,redraw){let S=store();if(id&&S[id]&&!filled(S[id]))delete S[id];if(Object.keys(S).length)state[FID]=S;else delete state[FID];faAuto(FID);let ok=true;try{save()}catch(e){ok=false;console.error("Blog kaydı saklanamadı",e)}renderRules();renderProgress();if(redraw)refreshField(FID);return ok}
function setv(id,p,v){let S=store();S[id]=S[id]||{};let old=S[id][p];if(v===""||v===false)delete S[id][p];else S[id][p]=v;state[FID]=S;let k=S[id],ok=commit(null);
 if(!ok){if(old===undefined)delete k[p];else k[p]=old;commit(null)}
 let d=document.querySelector(`.prRec[data-bid="${CSS.escape(id)}"]`);if(!d)return;let pc=d.querySelector(".prPct");if(pc){let x=fillPct(k);pc.textContent="%"+x;pc.classList.toggle("ok",x===100)}
 if(p==="baslik"){let n=d.querySelector(".prName");if(n)n.textContent=v||"Başlıksız yazı"}if(p==="tarih"||p==="saat"){let w=d.querySelector(".blDW");if(w)w.textContent=dateWarn(k).join(" ")}
 d.querySelectorAll("[data-w]").forEach(w=>w.textContent=warn(w.dataset.w,k));if(window.BR)BR.onPut("blog",id,p,d,k);
 if(!ok){let w=d.querySelector(`[data-b="${p}"]`);w=w&&w.closest(".prF");if(w){let m=w.nextElementSibling;if(!m||!m.matches(".blFull")){w.insertAdjacentHTML("afterend",'<small class="prMeter bad blFull" role="alert"></small>');m=w.nextElementSibling}m.textContent=FULL+"bu değişiklik kaydedilmedi. Metni kısaltın ya da eski yazıların HTML içeriğini boşaltın."}}
 else d.querySelectorAll(".blFull").forEach(x=>x.remove())}
function shotSync(id){let d=document.querySelector(`.prRec[data-bid="${CSS.escape(id)}"] .blPrev`);if(d)d.innerHTML=preview(store()[id]||{})}
document.addEventListener("error",e=>{let t=e.target;if(t instanceof HTMLImageElement&&t.parentElement&&t.parentElement.matches(".blPrev"))t.parentElement.innerHTML='<small class="prHint">Görsel yüklenemedi; bağlantıyı kontrol edin.</small>'},true);
document.addEventListener("toggle",e=>{let d=e.target;if(!(d instanceof HTMLDetailsElement)||!d.dataset.bid)return;let id=d.dataset.bid;if(d.open){OPEN.add(id);let b=d.querySelector(".prBody");if(b&&!b.children.length)b.innerHTML=form(id,store()[id]||{})}else OPEN.delete(id)},true);
document.addEventListener("input",e=>{let t=e.target;if(!t.closest||!t.closest(".blBox")||!t.dataset.b)return;if(!requireProject()){refreshField(FID);return}let id=JSON.parse(t.dataset.r),v=t.type==="checkbox"?(t.checked?"1":""):t.value;setv(id,t.dataset.b,v);
 let m=t.parentElement.querySelector(".prMeter"),h=m&&fm(t.dataset.b,t.value);if(h){let w=document.createElement("div");w.innerHTML=h;m.replaceWith(w.firstChild)}},true);
document.addEventListener("change",e=>{let t=e.target;if(!t.closest||!t.closest(".blBox"))return;if(t.matches("select[data-b],input[type=checkbox][data-b]"))t.dispatchEvent(new Event("input",{bubbles:true}));
 else if(t.dataset.b==="gorselUrl"){let id=JSON.parse(t.dataset.r),r=store()[id];if(r&&!r.gorselDosya&&URL_IMG.test(t.value.trim())){let n=fileFrom(t.value),x=t.closest(".prRec").querySelector('[data-b="gorselDosya"]');if(n&&x){x.value=n;setv(id,"gorselDosya",n)}}shotSync(id)}},true);
/* içe aktarma */
const AL=["tarih","saat","kategori","grup","huni","baslik","anahtar","link","slug","metaTitle","metaDesc","ozet","cta","tur","ozelGun","kitle","ton","yayinAdres","gorselUrl","gorselDosya","gorselAlt","gorselBaslik","gorselAltyazi","gorselAciklama"];
const IMG_KEY=[["dosya","gorselDosya"],["alt","gorselAlt"],["baslik","gorselBaslik"],["altyazi","gorselAltyazi"],["aciklama","gorselAciklama"],["url","gorselUrl"]];
function imp(txt){let d;try{d=JSON.parse(txt)}catch(e){return "JSON okunamadı: "+e.message}let L=Array.isArray(d)?d:d&&Array.isArray(d.bloglar)?d.bloglar:null;if(!L)return "Bir dizi ya da {\"bloglar\": […]} bekleniyor.";
 let snap=JSON.stringify(state[FID]||null),S=store(),add=0,upd=0,skip=0,pm={},pi=typeof window.prIdMap==="function"?window.prIdMap():{};Object.entries(pi).forEach(([k,v])=>pm[v]=k);
 L.forEach(x=>{if(!x||typeof x!=="object"){skip++;return}let id=String(x.id||"").trim();if(!/^[A-Za-z0-9_-]{1,40}$/.test(id))id="";
  if(!(x.baslik||x.title)&&!(id&&S[id])){skip++;return}
  let r={};AL.forEach(k=>{if(x[k]!=null&&String(x[k]).trim())r[k]=String(x[k]).trim()});if(!r.baslik&&x.title)r.baslik=String(x.title);
  ["h2","yardimci","etiketler","toc"].forEach(k=>{if(Array.isArray(x[k]))r[k]=x[k].map(String).join("\n");else if(x[k])r[k]=String(x[k])});if(Array.isArray(x.kelimeler)){let K=kwIn(x.kelimeler);if(K.length)r.kw=K}
  let H=[x.html,x.govdeHtml].find(v=>typeof v==="string"&&v.trim());if(H)r.html=H;
  if(x.gorsel&&typeof x.gorsel==="object")IMG_KEY.forEach(([a,k])=>{let v=x.gorsel[a];if(!r[k]&&typeof v==="string"&&v.trim())r[k]=v.trim()});
  if(!r.tur&&x.alanlar&&x.alanlar.tip)r.tur=String(x.alanlar.tip);if(r.tur){let t=types().find(([v,l])=>v===r.tur||norm(l)===norm(r.tur));if(t)r.tur=t[0];else delete r.tur}
  if(x.urun){let k=pm[x.urun]||(window.SKU?window.SKU.ref(x.urun):x.urun);if(prods().some(p=>p[0]===k))r.urun=k}if(x.dl===true||x.dl==="1")r.dl="1";if(window.BR)BR.imp("blog",x,r);
  if(r.tarih&&!DRE.test(r.tarih)){skip++;return}if(id&&S[id]){Object.assign(S[id],r);upd++}else{let n=id&&!S[id]?id:nextId();S[n]=r;state[FID]=S;add++}});
 Object.values(S).forEach(r=>{if(r&&typeof r==="object"){kwMig(r);kwSync(r)}});
 if(!commit(null)){let o=JSON.parse(snap);if(o)state[FID]=o;else delete state[FID];commit(null);return FULL+"hiçbir kayıt içe aktarılmadı. Planı parçalara bölün ya da HTML içeriklerini çıkarın."}
 refreshField(FID);return `${add} yazı eklendi, ${upd} yazı güncellendi${skip?`, ${skip} kayıt atlandı (başlık ya da geçerli tarih yok)`:""}.`}
function impPrompt(){let c=cats().map(x=>x[0]+" ("+x[1]+")").join(", "),h=(hunis()||[]).map(x=>x[1]).join(", "),t=types().map(x=>x[0]+" ("+x[1]+")").join(", "),p=typeof window.prIdMap==="function"?Object.entries(window.prIdMap()).map(([k,v])=>v+" ("+((window.prItems().find(i=>i.k===k)||{}).ad||k)+")").join(", "):"",P=period(),L=lim();
 return `Blog içerik planını yalnız JSON olarak ver (açıklama yazma): {"bloglar": [ … ]}. Her yazı bir nesne:
- id: kalıcı kimlik (B-001, B-002 …; mevcut yazıyı güncelliyorsan onun kimliği)
- tarih: YYYY-AA-GG${P?` (${P[0]} – ${P[1]} arasında)`:""}, saat: SS:DD
- kategori: şu anahtarlardan biri: ${c||"—"}
${h?`- huni: F, D ya da K${h.includes("S —")?" ya da S":""} (${h}); aynı başlık grubunun yazıları F → D → K sırasıyla yayımlanır\n`:""}- grup: başlık grubu (aynı konunun yazıları için ortak ad)
- baslik (${L.baslik.c?L.baslik.c.join("–")+" karakter":"en çok "+L.baslik.max+" karakter"}), anahtar (odak anahtar kelime), h2 (ara başlık dizisi; son madde "Sık Sorulan Sorular + CTA"), link (CTA'nın gideceği sayfa)
- slug (küçük harf, tireli, Türkçe karaktersiz), metaTitle, metaDesc, ozet, cta (3–6 kelime, fiille biter)
${t?`- tur: ${t}\n`:""}${p?`- urun: ilgili ürün / hizmet kimliği: ${p}\n`:""}- yardimci (dizi), kelimeler (isteğe bağlı dizi: {k, tur, niyet, oncelik, durum}; tur: Odak / Yardımcı / Uzun kuyruk / Marka / Etiket / Negatif; hacim, zorluk ve cpc yazma — yalnız araçtan girilir), etiketler (dizi)${sv("mk_lead_magnet")===true?", dl (indirilebilir içerikse true)":""}
- kitle, ton: yalnız yazı genel hedef kitle ve ses tonundan ayrılıyorsa${genKitle()?` (genel kitle: ${genKitle()})`:""}${genTon()?` (genel ton: ${genTon()})`:""}
- toc (içindekiler dizisi), gorselDosya (küçük harf, tireli, uzantılı), gorselAlt (125 karakterin altında), gorselBaslik, gorselAltyazi, gorselAciklama${window.BR?BR.promptLines("blog"):""}
- yayinAdres ve gorselUrl alanlarını yazma (gerçek adres bilinmeden uydurulmaz)
Rakam, fiyat ve müşteri adı uydurma; kaynak gerektiren iddiayı yazma.`}
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".blBox button");if(!b)return;
 if(b.hasAttribute("data-add")){if(!requireProject())return;let id=nextId(),S=store(),P=period();S[id]={tarih:P?P[0]:""};if(!S[id].tarih)delete S[id].tarih;S[id].baslik="";state[FID]=S;OPEN.add(id);commit(null);refreshField(FID);let d=document.querySelector(`.prRec[data-bid="${CSS.escape(id)}"] [data-b="baslik"]`);if(d)d.focus()}
 else if(b.hasAttribute("data-del")){if(!requireProject())return;let id=JSON.parse(b.dataset.r);if(!confirm("Bu yazı kaydı silinsin mi?"))return;let S=store();delete S[id];OPEN.delete(id);state[FID]=S;commit(null,true)}
 else if(b.hasAttribute("data-toc")){if(!requireProject())return;let id=JSON.parse(b.dataset.r),r=store()[id]||{},h=lines(r.h2),m=b.parentElement.querySelector(".blTocMsg"),x=b.closest(".prRec").querySelector('[data-b="toc"]');
  if(String(r.toc||"").trim()||x.value.trim()){if(m)m.textContent="İçindekiler dolu; üzerine yazılmadı."}else if(!h.length){if(m)m.textContent="Önce H2 planını girin."}else{x.value=h.join("\n");setv(id,"toc",x.value);if(m)m.textContent=h.length+" başlık yazıldı."}}
 else if(b.hasAttribute("data-derive")){if(!requireProject())return;let id=JSON.parse(b.dataset.r),m=window.spDerive(id),x=b.parentElement.querySelector(".blDerMsg");if(x)x.textContent=m}
 else if(b.hasAttribute("data-mlderive")){if(!requireProject())return;let id=JSON.parse(b.dataset.r),m=window.mlDerive(id),x=b.parentElement.querySelector(".blMlMsg");if(x)x.textContent=m}
 else if(b.hasAttribute("data-imp")){IMP=true;refreshField(FID);let t=document.getElementById("blImpTx");if(t)t.focus()}
 else if(b.hasAttribute("data-impx")){IMP=false;refreshField(FID)}
 else if(b.hasAttribute("data-impgo")){if(!requireProject())return;let t=document.getElementById("blImpTx"),msg=imp(t?t.value:"");IMP=!/eklendi/.test(msg);if(!IMP)refreshField(FID);let m=document.getElementById("blImpMsg");if(m)m.textContent=msg;else{let x=document.querySelector(".blBox .prHead p");if(x)x.insertAdjacentText("beforeend"," — "+msg)}}
 else if(b.hasAttribute("data-impcopy")){let x=impPrompt();(navigator.clipboard?navigator.clipboard.writeText(x):Promise.reject()).then(()=>{let m=document.getElementById("blImpMsg");if(m)m.textContent="Talimat kopyalandı; Claude'a yapıştırın, gelen JSON'u buraya yapıştırın."},()=>{let t=document.getElementById("blImpTx");if(t){t.value=x;t.select()}})}},true);
/* kural, özet, kayıt */
function recSum(){let n=Object.keys(store()).length;return n?n+" yazı":""}
const EXTRA=["kitle","ton","yayinAdres","html","toc","gorselUrl","gorselDosya","gorselAlt","gorselBaslik","gorselAltyazi","gorselAciklama"];
function recExtra(S,ids){let X=ids.filter(i=>EXTRA.some(k=>S[i][k]));if(!X.length)return "";
 let L=X.slice(0,12).map(i=>{let r=S[i],a=[r.html?`içerik dolu (${num(r.html.length)} karakter)`:"içerik boş"],g=[];
  if(r.kitle)a.push("hedef kitle: "+cut(r.kitle,80));if(r.ton)a.push("ton: "+cut(r.ton,60));if(r.toc)a.push(`içindekiler: ${lines(r.toc).length} başlık`);if(r.yayinAdres)a.push("yayındaki adres: "+cut(r.yayinAdres,120));
  if(r.gorselDosya||r.gorselUrl)g.push(r.gorselDosya?cut(r.gorselDosya,80):"bağlantı girildi");if(r.gorselAlt)g.push(`alt “${cut(r.gorselAlt,125)}”`);if(r.gorselBaslik)g.push(`başlık “${cut(r.gorselBaslik,80)}”`);if(r.gorselAltyazi)g.push("altyazı var");if(r.gorselAciklama)g.push("açıklama var");
  if(g.length)a.push("görsel: "+g.join(", "));return `${i} — ${a.join("; ")}`});
 return ` Yazı ayrıntıları: ${L.join(" | ")}${X.length>12?` | ve ${X.length-12} yazı daha`:""}.${X.some(i=>S[i].html)?" İçeriği dolu yazıların gövdesi hazırdır, yeniden üretilmez; HTML bu metne eklenmez, proje dosyasındadır.":""}`}
function recRule(){let S=store(),ids=sorted(),d=ids.map(i=>S[i].tarih).filter(Boolean),T=ids.map(i=>S[i].baslik).filter(Boolean);
 return `Blog yazısı kayıtları: ${ids.length} yazı${d.length?` (${d[0]} – ${d[d.length-1]})`:""}${T.length?`; başlıklar: ${T.slice(0,12).join("; ")}${T.length>12?` ve ${T.length-12} yazı daha`:""}`:""}. Her kaydın tarihi, kategorisi, hunisi, odak anahtar kelimesi, H2 planı ve SEO alanları plan dosyasının Konular › Blog yazıları bölümüne aktarılır; yazının gövdesi bu H2 planına ve SEO alanlarına uyularak üretilir, iç bağlantı yalnız yayımlanmış yazılara verilir.`+recExtra(S,ids)+(window.BR?BR.rule("blog",S,ids):"")}
window.REC[FID]={isset:()=>Object.keys(store()).some(k=>filled(store()[k])),rule:recRule,sum:recSum,box,hide:()=>state.mk_blog_cadence==="none",
 closed:`<section class="gCard"><h3>Bu alt menü şu an kapalı</h3><p>Blog Yazıları, Pazarlama › İçerik Stratejisi › Blog Yayın Sıklığı “Blog yok” seçiliyken kullanılmaz.</p><p><button type="button" class="btn dark" onclick="goToField('mk_content','mk_blog_cadence')">Kararı aç →</button></p></section>`};
/* plan dosyasına aktarım */
function exportList(B){let S=store(),pm=typeof window.prIdMap==="function"?window.prIdMap():{},K=Object.keys(B.kategoriler||{}),og=B.ozelGunler?new Set((B.ozelGunler.liste||[]).map(x=>x.id)):null,usedS=false;
 let L=sorted().map(id=>{let r=S[id],o={id};["tarih","saat"].forEach(k=>{if(r[k])o[k]=r[k]});if(r.kategori&&K.includes(r.kategori))o.kategori=r.kategori;if(r.grup)o.grup=r.grup;
  if(r.huni&&hunis()){o.huni=r.huni;if(r.huni==="S")usedS=true}if(r.dl)o.dl=true;["baslik","slug","anahtar","metaTitle","metaDesc","ozet","cta","link"].forEach(k=>{if(r[k])o[k]=r[k]});
  ["yardimci","etiketler","h2"].forEach(k=>{if(r[k])o[k]=lines(r[k])});{let kw=kwOut(r);if(kw.length)o.kelimeler=kw}if(r.tur){let t=types().find(x=>x[0]===r.tur);if(t)o.alanlar={tip:t[1]}}
  if(r.kitle)o.kitle=r.kitle;let G={};IMG_KEY.forEach(([a,k])=>{if(r[k])G[a]=r[k]});if(Object.keys(G).length)o.gorsel=G;
  if(r.urun&&B.urunler&&pm[r.urun])o.urun=pm[r.urun];if(r.ozelGun&&og&&og.has(r.ozelGun))o.ozelGun=r.ozelGun;if(window.BR)BR.mark(o,id);return o});
 if(usedS)B.huni=Object.assign({},B.huni,{S:"Sadakat"});return L}
if(typeof mkPlanData==="function"){const _pd=mkPlanData;mkPlanData=function(){let B=_pd.apply(this,arguments);try{if(shown(FI[FID])){let L=exportList(B);if(L.length)B.bloglar=window.BR?BR.finish("blog",L,B):L}}catch(e){console.error("Blog kayıtları aktarımı",e)}return B}}
if(typeof mkIssues==="function"){const _mi=mkIssues;mkIssues=function(){let L=_mi.apply(this,arguments);if(!shown(FI[FID]))return L;let S=store(),ids=Object.keys(S),c=`<button type="button" class="linkBtn" onclick="goToField('ip_blog','${FID}')">İçerik Planlama › Blog Yazıları</button>`;
 let nt=ids.filter(i=>!S[i].baslik),nd=ids.filter(i=>!S[i].tarih||!DRE.test(S[i].tarih)),P=period(),out=P?ids.filter(i=>S[i].tarih&&DRE.test(S[i].tarih)&&(S[i].tarih<P[0]||S[i].tarih>P[1])):[];
 if(nt.length)L.push(`${nt.length} blog yazısının başlığı yok — ${c}.`);if(nd.length)L.push(`${nd.length} blog yazısının tarihi yok ya da GG.AA.YYYY biçiminde değil; plan sayfasında tarihsiz görünür — ${c}.`);if(out.length)L.push(`${out.length} blog yazısının tarihi plan döneminin dışında; dönem süzgecinde hiçbir döneme düşmez — ${c}.`);return L}}
window.blExport=()=>exportList(mkPlanData());window.blImport=imp;window.blPrompt=impPrompt;
/* 13.4 Sosyal Paylaşımlar ortak seçenekleri buradan kullanır */
window.BL={cats,hunis,days,period,prods,meter,store,sorted,types,open:id=>OPEN.add(id),img:{URL_IMG,fileFrom,preview,warn,meter:fm}};
})();
