/* Sunum ↔ Kreatif Tasarım › İlgili kararlar (2026-12-23, kullanıcı onayı). v26-deck-related.js'in eşi; kaynak docs/v26/sunum_kreatif_ekle.py.
   Sunum (mk_deck) rehberinde şablon, renk / tipografi / grafik, teslim ve Rapor › Kurumsal Kimlik Uygulaması kararları; Kreatif Tasarım'ın
   altı bölümünde ilgili Sunum kararları. Çakışan kararlarda hangisinin geçerli olduğu kartın nedeninde (srWhy) yazar.
   Yalnız görünüm: kurallar, prompt, dışa aktarım ve kayıt değişmez. Görünüm sınıfları v26-seo-related.css'ten (seoRel, srGrp, srWhy, srNum). */
(function(){
if(window.DECK_CR_ON)return;window.DECK_CR_ON=1;
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const area=id=>{let f=FI[id],s=f&&SI[f.section];return s?(AREA_LB[AREA(s)]||"Kararlar"):""};
function row(id){let f=FI[id];if(!f)return"";let s=SI[f.section]||{},n="",v="";try{n=typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){}
 try{v=shown(f)?ocVal(f):'<span class="ocEmpty">Koşulu kapalı</span>'}catch(e){}
 return `<div class="ocRow"><dt>${n?`<span class="srNum">${esc(n)}</span> `:""}${esc(f.label)}<small>${esc((AREA_LB[AREA(s)]||"Kararlar")+" › "+(s.name||""))}</small></dt><dd>${v}</dd><button type="button" class="linkBtn" onclick="goToField('${esc(f.section)}','${esc(id)}')">Karara git →</button></div>`}
const grp=(h,why,ids)=>{ids=ids.filter(id=>FI[id]);return ids.length?`<div class="srGrp"><h4>${esc(h)}</h4><p class="srWhy">${esc(why)}</p><dl class="ocList">${ids.map(row).join("")}</dl></div>`:""};
const PT="Punto için sunumda Slayt Oranı'ndaki ölçüler geçerlidir (dipnot ve kaynak dışındaki hiçbir sunum metni 16 pt'nin altına inmez); Kreatif Tipografi Kuralları'ndaki 1080 px genişlik ölçüleri sosyal medya kreatifleri içindir.";
const TS="Sunum dosyalarının (PPTX, PDF, Google Slides, Keynote, MP4) teslimi Sunum Teslim Çıktıları'nda belirlenir; Teslim Dosya Formatları ve Düzenlenebilir Kaynak Dosya öteki kreatifler içindir, sunumda ikisi çelişirse Sunum kararı geçerlidir. Slayt ölçüsü Slayt Oranı'ndan gelir; Platform Ölçü Tablosu sosyal medya ve reklam görselleri içindir.";
const DECK=[
 ["Kimlik dosyaları ve şablon sistemi","Sunum ana şablonu (PPTX master) Kurumsal Kimlik teslim dosyalarından gelir; şablonun tutulduğu araç ve kilitli alanlar Şablon Sistemi'ndedir. Sunum Şablonu Düzeni'ndeki slayt düzenleri bu şablonun içindeki yerleşimlerdir.",["brand_deliverables","kt_tool","kt_template_rules"]],
 ["Renk, tipografi ve grafik dili","Kreatif renk oranı, tipografi ve veri görselleştirme kuralları sunumda da geçerlidir. "+PT,["kt_color_ratio","kt_type_rules","kt_dataviz"]],
 ["Tasarım teslim standardı",TS+" İletişim alanındaki sayfa numarası sunumda Sunumda Marka Kullanımı'na göre yerleşir.",["mk_export_formats","mk_source_file","mk_contact_block","mk_sizes"]],
 [null,"Kapak içeriği, grafik renk sırası ve sunum şablonu dosyası bütün belgeler için burada belirlenir; Sunumda Marka Kullanımı bunları tekrarlamaz, yalnız logonun, altbilginin ve slayt numarasının slayttaki yerini seçer.",["rp_id_cover","rp_id_chart","rp_id_template"]]];
const KT={
 brand:["Kimlik teslim dosyalarındaki Sunum ana şablonu (PPTX master) Sunum bölümündeki kararlarla kurulur: hangi slayt düzenlerinin bulunacağı ve markanın slaytta nasıl kullanılacağı orada seçilir. Renk, font ve logo değerleri yine Kurumsal Kimlik ile Ortak Bilgiler'den gelir.",["mk_deck_layout","mk_deck_brand"]],
 kt_scope:["Üretilecek Kreatif Çıktılar'da “Sunum ve rapor görselleri” seçiliyse slayt standardı ve sunum türleri Sunum bölümünde belirlenir.",["mk_deck_on","mk_deck_types"]],
 kt_typecolor:["Kreatif renk oranı ve tipografi kuralları sunumda da geçerlidir; logonun ve marka renginin slayttaki yeri Sunumda Marka Kullanımı'nda seçilir. "+PT,["mk_deck_brand","mk_deck_ratio"]],
 kt_graphic:["Grafik ve tablo slaytları Sunum Şablonu Düzeni'nde seçilir; infografik ve veri görselleştirme kuralları bu slaytlarda da uygulanır.",["mk_deck_layout","mk_deck_brand"]],
 mk_production:[TS,["mk_deck_outputs","mk_deck_ratio","mk_deck_social"]],
 kt_gov:["Sunum şablonu da bu bölümdeki şablon aracı ve kilitli alan kurallarıyla yönetilir; şablondaki slayt düzenleri ve markanın slaytta kullanımı Sunum bölümünde seçilir.",["mk_deck_layout","mk_deck_brand"]]};
/*sunum-tur-fark+*/Object.values(KT).forEach(k=>{if(k[1].some(id=>id==="mk_deck_layout"||id==="mk_deck_brand")){k[1].push("mk_deck_by_type");k[0]+=" Belirli sunum türlerinde farklı slayt düzeni ya da marka kullanımı Türe Göre Fark'ta seçilir; seçilmeyen tür ortak ayarı kullanır."}});/*sunum-tur-fark-*/
const card=(p,body)=>body?`<section class="gCard ocRef seoRel deckRel deckCr"><h3>İlgili kararlar</h3><p>${p} Burada yalnız gösterilir; değiştirmek için “Karara git” bağlantısını kullanın.</p>${body}</section>`:"";
window.deckCreativeCard=s=>{if(!s||!SI.mk_deck)return"";
 if(s.id==="mk_deck")return card("Sunum şablonunu ve slaytların görünümünü ilgilendiren, başka bölümlerde verilen kararlar.",DECK.map(([h,w,ids])=>grp(h?area(ids[0])+" › "+h:area(ids[0])+" › "+((SI.rp_identity||{}).name||""),w,ids)).join(""));
 let k=KT[s.id];return k?card("Bu bölümü ilgilendiren sunum kararları.",grp((AREA_LB[AREA(SI.mk_deck)]||"")+" › "+SI.mk_deck.name,k[0],k[1])):""};
if(typeof ocRefBox==="function"){const _orb=ocRefBox;ocRefBox=function(s){let h=_orb.apply(this,arguments);try{h+=window.deckCreativeCard(s)}catch(e){}return h}}
})();
