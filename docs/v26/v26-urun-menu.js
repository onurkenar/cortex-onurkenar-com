/* 2. Ürün ve Hizmetler ana menüsü (2026-12-30, kullanıcı isteği). Menü alanı "products" (bölümlerin nav'ı; kural / prompt anlamı
   KIND değişmez): pr_list (common) → mk_prod (marketing) → ip_products (plan). Bu blok yalnız ≤ 900 px çekmece düğmesini ve
   bölümlerin eski yerinde kalan yönlendirme kartlarını ekler; diğer yamalar docs/v26/urun_menu_ekle.py'de. */
(function(){
if(!SI.pr_list)return;
function button(){
 if(document.getElementById("sideProductsBtn"))return;
 const ref=document.getElementById("sideCommonBtn");if(!ref)return;
 const b=document.createElement("button");b.type="button";b.id="sideProductsBtn";b.textContent="▤  Ürün ve Hizmetler";
 b.onclick=()=>goArea("products");
 ref.parentNode.insertBefore(b,ref.nextSibling)}
function sync(){
 const b=document.getElementById("sideProductsBtn");if(!b)return;
 const on=!configPage.classList.contains("hidden")&&curArea()==="products";
 b.classList.toggle("active",on);b.toggleAttribute("aria-current",on)}
const _ab=areaBtn;areaBtn=function(){const r=_ab.apply(this,arguments);sync();return r};
/* taşınan içerik: eski yerinde "artık burada" kartı */
const card=(t,d,sid,go)=>`<section class="gCard ocRef prMoved"><h3>${E(t)}</h3><p>${E(d)}</p><p><button type="button" class="btn" onclick="goStep('${sid}')">${E(go)}</button></p></section>`;
const MOVED={
 oc_market:()=>card("Ürün / Hizmet Listesi taşındı","Satılan ürün ve hizmetler artık Ürün ve Hizmetler menüsünde tutuluyor. Girilmiş kalemler aynen duruyor.","pr_list","Listeyi aç →"),
 ip_plan:()=>card("Ürün ve hizmet kayıtları ayrı menüde","Kayıtlar artık Ürün ve Hizmetler menüsünde; plan dosyasına eskisi gibi aktarılır.","ip_products","Kayıtları aç →")};
const _gh=guideHtml;guideHtml=function(s){const h=_gh.apply(this,arguments);return s&&MOVED[s.id]?h+MOVED[s.id]():h};
button();
})();
