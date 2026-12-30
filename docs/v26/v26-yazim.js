/* Sayfa metinlerinde yazım kuralları ve ölçü uyarıları (2026-12-30, kullanıcı isteği: "H1, meta title, meta description, CTA, özet …
   alanlarında SEO, AIO, GEO yazım kuralları uygulansın; karakter, kelime ve piksel uzunluğu altında kalırsa turuncu, istenen aralıkta
   yeşil, fazla ise kırmızı"). Ürün / hizmet, blog, e-posta, sosyal paylaşım ve etkinlik kayıtlarının sayaçlarının yerine geçer; kayıt biçimi ve değerler değişmez.
   Sınırlar Pazarlama › Meta Alan ve Başlık Ölçüleri kararından (mk_blog_limits) gelir; karar yoksa içerik planı şablonu. Piksel
   yalnız meta title / description'da (arama sonucunda kesilen alanlar); karar "Yalnız karakter" ise ölçülmez. Aynı kurallar
   Claude istemlerine de yazılır. Kaynak docs/v26/v26-yazim.{js,css} → docs/v26/yazim_olcu_ekle.py */
(function(){
const PX={metaTitle:{r:[285,580],font:"20px Arial"},metaDesc:{r:[680,920],font:"14px Arial"}};
const LIM={template:{h1:{c:[35,65],w:[4,10]},metaTitle:{c:[45,60],w:[4,10]},metaDesc:{c:[140,160],w:[15,25]},ozet:{c:[250,450],w:[40,70]},slug:{c:[20,60],w:[2,6]},anahtar:{w:[2,5]}},
 chars:{h1:{max:64,w:[4,10]},metaTitle:{c:[35,60],w:[4,10]},metaDesc:{c:[120,160],w:[15,25]},ozet:{w:[40,60]},slug:{max:75},anahtar:{w:[1,3]}},
 brief:{h1:{c:[35,65],w:[4,10]},metaTitle:{max:55,w:[4,10]},metaDesc:{c:[150,155],w:[15,25]},ozet:{w:[40,60]},slug:{max:75},anahtar:{w:[2,5]}}};
LIM.chars_px=LIM.chars;
const SAME={cta:{c:[15,35],w:[3,6]},slogan:{c:[20,70]},konu:{max:60},onizleme:{max:110},gorselAlt:{max:125},kisaCta:{w:[2,6]},etAd:{max:100},etKisa:{max:40}};
/* e-posta, sosyal paylaşım ve etkinlik kayıtlarının alanları (kutu sınıfı → yol → tür); sınırları formlardaki sınırlarla aynı */
const OTHER={ml:{subject:"konu",subjectB:"konu",preheader:"onizleme",preheaderB:"onizleme",ctaM:"kisaCta",ikinciM:"kisaCta"},sp:{cta:"kisaCta"},et:{ad:"etAd",kisaAd:"etKisa",ozet:"ozet"}};
/* kayıt yolu → alan türü */
const KIND={"sayfa.h1":"h1",baslik:"h1","sayfa.metaTitle":"metaTitle",metaTitle:"metaTitle","sayfa.metaDesc":"metaDesc",metaDesc:"metaDesc",
 ozet:"ozet","cta.m":"cta",cta:"cta",slug:"slug",anahtar:"anahtar",gorselAlt:"gorselAlt",slogan:"slogan","mail.konu":"konu","mail.onizleme":"onizleme"};
const RULE={h1:"Tek konu; odak anahtar kelime bir kez ve doğal biçimde.",
 metaTitle:"Odak anahtar kelimeyle başlar, tekrar etmez; sayfayı tek başına anlatır.",
 metaDesc:"Ne sunulduğunu ve kime olduğunu söyleyen tam cümle; odak kelime bir kez, anahtar kelime dizisi yok.",
 ozet:"İlk cümle soruyu doğrudan yanıtlar (ne, kime; en çok 25 kelime) ve tek başına alıntılanabilir: “Bu / Biz” ile başlamaz.",
 cta:"Eylem fiiliyle biter; “tıklayın”, “devamı” gibi boş ifade yok.",
 kisaCta:"Eylem fiiliyle biter; “tıklayın”, “devamı” gibi boş ifade yok.",
 konu:"İçeriği doğru söyler; kanıtsız iddia, tamamı büyük harf ve art arda ünlem yok.",
 onizleme:"Konu satırını tekrar etmez; e-postanın ne verdiğini tamamlar.",
 slug:"Küçük harf ve tire; Türkçe karakter, boşluk ve alt çizgi yok."};
const set=()=>{const f=FI.mk_blog_limits;return f&&shown(f)&&LIM[state.mk_blog_limits]?state.mk_blog_limits:"template"};
const limOf=k=>SAME[k]||LIM[set()][k]||{};
const pxOf=k=>set()!=="chars"&&PX[k]||null;
const txt=s=>String(s??"").trim();
const words=s=>txt(s).split(/\s+/).filter(Boolean).length;
const fold=s=>norm(String(s??"")).replace(/\s+/g," ").trim();
let CV;const width=(s,font)=>{CV=CV||document.createElement("canvas").getContext("2d");CV.font=font;return Math.round(CV.measureText(s).width)};
const occur=(s,k)=>k?fold(s).split(fold(k)).length-1:0;
/* ölçüler: [ad, değer, alt, üst] */
function metrics(k,v){const L=limOf(k),P=pxOf(k),M=[],n=v.length;
 if(L.c)M.push(["karakter",n,L.c[0],L.c[1]]);else if(L.max)M.push(["karakter",n,null,L.max]);
 if(L.w)M.push(["kelime",words(v),L.w[0],L.w[1]]);
 if(P)M.push(["px",v?width(v,P.font):0,P.r[0],P.r[1]]);
 return M}
const level=(x,lo,hi)=>lo!=null&&x<lo?"low":hi!=null&&x>hi?"high":"ok";
/* yazım denetimleri: [düzey, metin, uygun mu] — low: eksik, high: fazla ya da yasak */
function checks(k,v,ctx){const C=[],add=(ok,bad,good,lv)=>C.push(ok?["ok",good]:[lv||"low",bad]),f=fold(v),kw=ctx.kw;
 if(!v)return C;
 if(["h1","metaTitle","metaDesc","ozet"].includes(k)){
  if(!kw){if(k!=="ozet")C.push(["low","Odak anahtar kelime tanımlı değil"])}
  else{const n=occur(v,kw),max=k==="ozet"?2:1;
   if(k!=="ozet")add(n>0,"Odak kelime yok","Odak kelime var");
   if(n>max)C.push(["high","Kelime yığma: "+n+" kez"]);
   if(k==="metaTitle"&&n)add(f.indexOf(fold(kw))<=f.length/3,"Odak kelime sonda; başa alın","Odak kelime başta")}}
 if(k==="metaDesc"){add(/[.!?…]$/.test(v),"Cümle noktayla bitmiyor","Tam cümle");if((v.match(/,/g)||[]).length>=5)C.push(["high","Kelime dizisi gibi (çok virgül)"])}
 if(k==="ozet"){const s=v.split(/(?<=[.!?…])\s+/)[0]||"",fs=fold(s);
  add(!!(kw&&fs.includes(fold(kw)))||!!(ctx.ad&&fs.includes(fold(ctx.ad))),"İlk cümlede ad / odak kelime yok","İlk cümle konuyu söylüyor");
  add(words(s)<=25,"İlk cümle uzun: "+words(s)+" kelime","İlk cümle kısa","high");
  if(/^(bu|bunlar|biz|bizim|şu|burada)(\s|,)/i.test(v))C.push(["low","“Bu / Biz” ile başlıyor; tek başına anlaşılmıyor"])}
 if((k==="cta"||k==="kisaCta")&&/(^|\s)(tikla\S*|buraya|devami\S*|daha fazla\S*)($|\s|[.!])/.test(f))C.push(["high","Boş ifade (tıklayın, devamı …)"]);
 if(k==="slug")add(/^[a-z0-9]+(-[a-z0-9]+)*$/.test(v),"Adres biçimi geçersiz","Adres biçimi uygun","high");
 if(k!=="slug"&&k!=="anahtar"){
  if(/(^|[^a-z0-9])(en (iyi|ucuz|kaliteli|buyuk|guvenilir|hizli)|lider|1 numara|bir numara|rakipsiz)($|[^a-z0-9])/.test(f))C.push(["high","Kanıtsız üstünlük ifadesi"]);
  if(words(v)>1&&/\p{Lu}{4}/u.test(v)&&v===v.toLocaleUpperCase("tr"))C.push(["high","Tamamı büyük harf"]);
  if(/!{2,}/.test(v))C.push(["high","Art arda ünlem"])}
 return C}
const NAME={low:"Kısa",ok:"Uygun",high:"Uzun"};
const num=n=>n.toLocaleString("tr-TR");
function view(k,v,ctx){const M=metrics(k,v),C=checks(k,v,ctx);
 const m=M.map(([u,x,lo,hi])=>{const lv=v?level(x,lo,hi):"none",r=lo==null?"en çok "+num(hi):num(lo)+"–"+num(hi);
  return `<span class="ywM ${lv}">${num(x)} ${u} <i>${r}</i>${v?" · "+NAME[lv]:""}</span>`}).join("");
 const c=C.map(([lv,t])=>`<span class="ywC ${lv}">${lv==="ok"?"✓":lv==="low"?"!":"✕"} ${E(t)}</span>`).join("");
 const all=v?M.map(([,x,lo,hi])=>level(x,lo,hi)).concat(C.map(x=>x[0])):[];
 return {html:m+c+(RULE[k]?`<span class="ywH">${E(RULE[k])}</span>`:""),state:all.includes("high")?"high":all.includes("low")?"low":all.length?"ok":""}}
/* kaydın adı ve odak anahtar kelimesi */
function ctxOf(el){let key="";try{key=JSON.parse(el.dataset.r)}catch(e){}
 if(el.closest(".etBox")){const r=(state.ip_events||{})[key]||{};return {ad:txt(r.ad),kw:""}}
 if(el.closest(".mlBox,.spBox"))return {ad:"",kw:""};
 if(el.dataset.b!==undefined){const r=(state.ip_blogs||{})[key]||{};return {ad:"",kw:txt(r.anahtar)}}
 const r=(state.ip_products||{})[key]||{},it=typeof window.prItems==="function"?window.prItems().find(x=>x.k===key):null;
 const o=(Array.isArray(r.kw)?r.kw:[]).find(x=>x&&x.tur==="Odak"&&txt(x.k)),row=el.closest(".svcRow"),inp=row&&row.querySelector(".svcKwIn");
 return {ad:it?it.ad:"",kw:o?txt(o.k):txt(inp&&inp.value.split(/[,;\n]/)[0])}}
const SEL=".prF [data-k],.prF [data-b],.mlBox .prF [data-m],.etBox .prF [data-m],.spBox .prF [data-s]";
function kindOf(el){const d=el.dataset;if(d.k!==undefined)return KIND[d.k];if(d.b!==undefined)return KIND[d.b];
 if(el.closest(".mlBox"))return OTHER.ml[d.m];if(el.closest(".etBox"))return OTHER.et[d.m];return OTHER.sp[d.s]}
function paint(el){const k=kindOf(el);if(!k)return;
 const box=el.closest(".prF");if(!box)return;const R=view(k,txt(el.value),ctxOf(el));
 let y=box.querySelector(":scope>.ywBox");
 if(!y){y=document.createElement("small");y.className="ywBox";box.appendChild(y);box.classList.add("yw")}
 if(y._h!==R.html){y.innerHTML=R.html;y._h=R.html}
 if(box.dataset.yw!==R.state)box.dataset.yw=R.state}
let Q=0;const all=()=>{Q=0;document.querySelectorAll(SEL).forEach(paint)};
const later=()=>{if(!Q)Q=setTimeout(all,60)};
new MutationObserver(M=>{for(const m of M){if(m.target.closest&&m.target.closest(".ywBox"))continue;later();return}}).observe(document.body,{childList:true,subtree:true});
document.addEventListener("input",e=>{if(e.target.closest&&e.target.closest(".prBox,.svcBox"))later()},true);
/* istemlere giren kural metni — sayaçlarla aynı tablo */
function promptText(id){if(id!=="ip_products"&&id!=="ip_blogs")return "";
 const rng=(k,ad)=>{const L=limOf(k),P=pxOf(k),p=[];if(L.c)p.push(L.c.join("–")+" karakter");else if(L.max)p.push("en çok "+L.max+" karakter");if(L.w)p.push(L.w.join("–")+" kelime");if(P)p.push(P.r.join("–")+" px");return ad+" "+p.join(", ")};
 return "Yazım kuralları (SEO · AIO · GEO): H1 tek konu anlatır; odak anahtar kelime H1, meta title ve meta description'da birer kez, doğal biçimde geçer ve meta title onunla başlar; meta description tam cümleyle biter, anahtar kelime dizisi olmaz; özetin ilk cümlesi (en çok 25 kelime) ne sunulduğunu ve kime olduğunu doğrudan söyler, tek başına alıntılanabilir (“Bu / Biz” ile başlamaz); CTA eylem fiiliyle biter, “tıklayın / devamı” yok; kanıtsız “en iyi, en ucuz, lider, 1 numara”, tamamı büyük harf ve art arda ünlem yok. Ölçüler: "+[rng("h1","H1"),rng("metaTitle","meta title"),rng("metaDesc","meta description"),rng("ozet","özet"),rng("cta","CTA")].join("; ")+"."}
if(typeof rule==="function"){const _r=rule;rule=function(f){const r=_r.apply(this,arguments);if(!r||!f)return r;const p=promptText(f.id);return p?r.replace(/\s*$/,"")+" "+p:r}}
window.YW={prompt:promptText,view,paint:all};
later();
})();
