/* Pazarlama › Satış Dokümanları › İlgili kararlar (2026-12-21, kullanıcı onayı: Sunum bölümü Rapor'da görünür).
   v26-linkedin-related.js'in eşi. Sunum (mk_deck) bölümü menüde Rapor › Kapsam & Standartlar'dadır (sunum_rapor_ekle.py: nav);
   Satış Dokümanları grubunda kalan bölümlerde sunum kararları kartla gösterilir. Yalnız görünüm: kurallar, prompt, dışa aktarım ve kayıt değişmez.
   Görünüm sınıfları v26-seo-related.css'ten (seoRel, srGrp, srWhy, srNum). */
(function(){
if(window.DECK_REL_ON)return;window.DECK_REL_ON=1;
const IDS=["mk_deck_on","mk_deck_types","mk_deck_ratio","mk_deck_outputs"];
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function row(id){let f=FI[id];if(!f)return"";let s=SI[f.section]||{},n="",v="";try{n=typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){}
 try{v=shown(f)?ocVal(f):'<span class="ocEmpty">Koşulu kapalı</span>'}catch(e){}
 return `<div class="ocRow"><dt>${n?`<span class="srNum">${esc(n)}</span> `:""}${esc(f.label)}<small>${esc((AREA_LB[AREA(s)]||"Kararlar")+" › "+(s.name||""))}</small></dt><dd>${v}</dd><button type="button" class="linkBtn" onclick="goToField('${esc(f.section)}','${esc(id)}')">Karara git →</button></div>`}
window.deckRelCard=s=>s&&(AREA(s)==="marketing"&&GRP(s)==="Satış Dokümanları"||s.id==="mk_prod")&&SI.mk_deck?`<section class="gCard ocRef seoRel deckRel"><h3>İlgili kararlar</h3><p>Satış dokümanlarını ilgilendiren ama Rapor menüsünde verilen kararlar. Burada yalnız gösterilir; değiştirmek için “Karara git” bağlantısını kullanın.</p><div class="srGrp"><h4>${esc((AREA_LB[AREA(SI.mk_deck)]||"")+" › "+SI.mk_deck.name)}</h4><p class="srWhy">Slayt standardı ve sunum türleri, sunumları üreten Rapor menüsünde bir arada.</p><dl class="ocList">${IDS.map(row).join("")}</dl></div></section>`:"";
if(typeof ocRefBox==="function"){const _orb=ocRefBox;ocRefBox=function(s){let h=_orb.apply(this,arguments);try{h+=window.deckRelCard(s)}catch(e){}return h}}
})();
