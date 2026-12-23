/* Kurumsal Kimlik ↔ Kreatif Tipografi › İlgili kararlar (2026-12-23, kullanıcı onayı). Kaynak docs/v26/tipografi_baglanti_ekle.py.
   Ayrı kart açmaz: v26-deck-creative.js'in "İlgili kararlar" kartına (window.deckCreativeCard) Kurumsal Kimlik'te ve Kreatif Tipografi &
   Renk Kullanımı'nda bir tipografi grubu ekler; kart yoksa aynı görünümde kendi kartını çizer. Hangi kararın neyi belirlediği ve
   öncelik grubun nedenindedir (srWhy). kt_type_rules ↔ brand_type_rules alan kutusu v26-overlap.js'te zaten vardır, burada eklenmez.
   Yalnız görünüm: kurallar, prompt, dışa aktarım ve kayıt değişmez. Görünüm sınıfları v26-seo-related.css'ten (seoRel, srGrp, srWhy, srNum). */
(function(){
if(window.TYPE_REL_ON||typeof window.deckCreativeCard!=="function")return;window.TYPE_REL_ON=1;
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function row(id){let f=FI[id];if(!f)return"";let s=SI[f.section]||{},n="",v="";try{n=typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){}
 try{v=shown(f)?ocVal(f):'<span class="ocEmpty">Koşulu kapalı</span>'}catch(e){}
 return `<div class="ocRow"><dt>${n?`<span class="srNum">${esc(n)}</span> `:""}${esc(f.label)}<small>${esc((AREA_LB[AREA(s)]||"Kararlar")+" › "+(s.name||""))}</small></dt><dd>${v}</dd><button type="button" class="linkBtn" onclick="goToField('${esc(f.section)}','${esc(id)}')">Karara git →</button></div>`}
const W="Ağırlık sınırı Kimlik'te en fazla 4, kreatifte bilerek en çok 3; bugün çelişki yok, ileride sınırlardan biri değişirse Kimlik'teki üst sınır geçerlidir. Kreatiflerde yazı boyutu Tasarım Tipografi Tablosu'ndan gelir; Kreatif Tipografi Kuralları'ndaki telefon ölçüleri (1080 px'te başlık en az 56, gövde 28, dipnot 24 px) en küçük sınırdır, tablo bunun altına inerse sınır geçerlidir.";
const TY={
 brand:["kt_typecolor","","Web sitesinin ve kurumun genel yazı kuralları bu bölümde belirlenir; Kreatif Tipografi Kuralları yalnız kreatiflerde (görsel, video, baskı) geçerlidir ve Kimlik'in sınırını aşamaz, yalnız daraltabilir. "+W+" Kreatiflerde Renk Oranı marka renklerinin kreatif yüzeyindeki payını belirler; renk değerleri Ortak Bilgiler'den gelir.",["kt_type_rules","kt_color_ratio"]],
 kt_typecolor:["brand"," · Tipografi","Web sitesinin yazı kuralları, gövde metni boyutu ve başlık ölçeği Kurumsal Kimlik'te belirlenir; bu bölümdeki Kreatif Tipografi Kuralları yalnız kreatiflerde (görsel, video, baskı) geçerlidir ve Kimlik'in sınırını aşamaz, yalnız daraltabilir. "+W,["brand_type_rules","brand_body_text","brand_type_scale","brand_type_table"]]};
const grp=k=>{let ids=k[3].filter(id=>FI[id]),s=SI[k[0]];if(!ids.length||!s)return"";
 return `<div class="srGrp typeRel"><h4>${esc((AREA_LB[AREA(s)]||"Kararlar")+" › "+s.name+k[1])}</h4><p class="srWhy">${esc(k[2])}</p><dl class="ocList">${ids.map(row).join("")}</dl></div>`};
const P0="<p>Bu bölümü ilgilendiren sunum kararları.",P1="<p>Bu bölümü ilgilendiren, başka bölümlerde verilen kararlar.";
const _dc=window.deckCreativeCard;
window.deckCreativeCard=s=>{let h="";try{h=_dc(s)||""}catch(e){}let k=s&&TY[s.id],g=k?grp(k):"";if(!g)return h;
 let i=h.indexOf("</h3>"),j=i<0?-1:h.indexOf("</p>",i);
 if(j<0)return h+`<section class="gCard ocRef seoRel typeRelCard"><h3>İlgili kararlar</h3>${P1} Burada yalnız gösterilir; değiştirmek için “Karara git” bağlantısını kullanın.</p>${g}</section>`;
 h=h.slice(0,j+4)+g+h.slice(j+4);return h.split(P0).length===2?h.replace(P0,P1):h};
})();
