/* Ürün / hizmet listesi ile ürün kayıtları tek ekranda (2026-12-30, kullanıcı isteği: "iki maddeyi tek ekranda birleştir").
   Yalnız görünüm: veri (state.oc_services, state.ip_products), kurallar, prompt ve dışa aktarma aynıdır. ip_products her yerde normal
   karar olarak kalır (numara, sayım, Yapılacaklar, "Sonra kontrol et", onay, not, talimat paketleri, karar bağlantıları); yalnız menü
   satırı görünmez (CSS; menüde arama yapınca görünür) ve adım geçişinde atlanır. navF ile GİZLENMEZ: onu listeler ve indirmeler de
   okur. Her kalemin formu listede kendi satırının altında "Sayfa içeriği" olarak
   açılır, kaydın ek açıklaması, kuralı ve Claude promptu listenin altındaki katlanır bölümdedir. ip_products'a giden bağlantılar
   listeye yönlenir. Formun kendisi v26-products.js'ten gelir. Kaynak docs/v26/v26-urun-birlesik.{js,css} →
   docs/v26/urun_birlesik_ekle.py */
(function(){
const MID="oc_services",PID="ip_products";
if(!FI[MID]||!FI[PID]||!window.REC||!window.REC[PID]||typeof window.prItems!=="function")return;
const PSEC=FI[PID].section,LSEC=FI[MID].section;
FI[PID].explanation="Her kalemin tanıtım sayfası metinleri, listede satırın altındaki “Sayfa içeriği” bölümünde doldurulur: tanıtım sayfası alanları (Ürün ve Hizmetler › Tanıtım Sayfası Alanları'nda seçilenler), sayfa başlığı ve meta alanları, CTA, anahtar kelimeler, brief, sosyal medya metinleri ve tanıtım maili. Plan dosyasının Ürün ve Hizmetler bölümüne aktarılır.";
let EXTRA=false,Q=0;
const field=()=>document.querySelector('.field[data-field-id="'+MID+'"]');
const el=h=>{const t=document.createElement("template");t.innerHTML=h.trim();return t.content.firstElementChild};
/* kayıt kutusundan bir kalemin formu (satırda ad, kod ve adres zaten var; özet satırında yinelenmez) */
function panel(src,k){const d=src.querySelector('details.prRec[data-key="'+CSS.escape(k)+'"]');if(!d)return null;
 const s=d.querySelector("summary");s.querySelectorAll(".prPath,.prWarn").forEach(x=>x.remove());
 const n=s.querySelector(".prName");if(n)n.textContent="Sayfa içeriği";
 const w=el('<div class="prBox prIn"></div>');w.dataset.key=k;w.appendChild(d);return w}
function source(){const t=document.createElement("template");t.innerHTML=window.REC[PID].box(FI[PID]);return t.content}
function orphans(src){const o=src.querySelector(".prOrph");return o?o.outerHTML:""}
/* force: formlar yeniden çizilir (kelime ekleme, içe aktarma, listeden silme); değilse yalnız kalemi değişen satırlar */
function decorate(force){const f=field();if(!f)return;const box=f.querySelector(".svcBox");if(!box)return;
 let more=f.parentElement.querySelector(":scope>.prMore");
 const rows=[...box.querySelectorAll(".svcRow")],named=rows.filter(r=>{const n=r.querySelector(".svcName");return n&&n.value.trim()});
 if(!shown(FI[PID])){box.querySelectorAll(".prIn").forEach(x=>x.remove());if(more)more.remove();
  if(!box.querySelector(".prOff"))box.appendChild(el('<p class="prOff">Her kalemin tanıtım sayfası içeriğini satırının altında doldurmak için <b>Ürün / Hizmet Tanıtımı</b> kararını “Evet” yapın. <button type="button" class="linkBtn" data-v26="view" onclick="goToField(\'mk_prod\',\'mk_prod_on\')">Kararı aç →</button></p>'));return}
 const off=box.querySelector(".prOff");if(off)off.remove();
 const items=window.prItems(),S=source();
 rows.forEach(r=>{const i=named.indexOf(r),it=i<0?null:items[i],cur=r.querySelector(":scope>.prIn");
  if(!it){if(cur)cur.remove();return}
  if(cur&&cur.dataset.key===it.k&&!force)return;
  if(cur&&!force&&cur.contains(document.activeElement))return;
  const w=panel(S,it.k);if(!w){if(cur)cur.remove();return}
  const open=cur&&cur.querySelector("details.prRec").open;
  if(cur)cur.replaceWith(w);else r.appendChild(w);
  if(open)w.querySelector("details.prRec").open=true});
 const orph=orphans(S);
 if(!more){more=el('<div class="prMore"><div class="prBox prOrphWrap"></div><details class="prExtra"><summary>Sayfa içerikleri: ek açıklama, kural ve Claude promptu</summary></details></div>');
  f.after(more);const d=more.querySelector(".prExtra");d.open=EXTRA;d.addEventListener("toggle",()=>{EXTRA=d.open});force=true}
 const ow=more.querySelector(".prOrphWrap");if(force||(ow.dataset.sig!==orph&&!ow.contains(document.activeElement))){ow.innerHTML=orph;ow.dataset.sig=orph;ow.hidden=!orph}
 const ex=more.querySelector(".prExtra"),old=ex.querySelector(":scope>.field");
 if(force||!old){const x=el(one(FI[PID])),pb=x.querySelector(".prBox");if(pb)pb.remove();if(old)old.replaceWith(x);else ex.appendChild(x)}}
const later=()=>{if(Q)return;Q=setTimeout(()=>{Q=0;decorate(false)},0)};
/* adım geçişi: liste yalnız ekranda kısaltılır (NAVS talimat ve rapor çıktılarında da kullanılır) */
const _sn=renderStepNav;renderStepNav=function(){const N=NAVS;NAVS=function(){return N().filter(s=>s.id!==PSEC)};try{return _sn.apply(this,arguments)}finally{NAVS=N}};
/* bölüme ya da karara giden bütün yollar listeye */
const _rc=renderConfig;renderConfig=function(){let came=false;if(active===PSEC){came=true;EXTRA=true;active=openSection=LSEC;activeFieldId=MID;showAll=false}
 const r=_rc.apply(this,arguments);decorate(true);
 /* kayda giden bağlantı: içerik bölümü açık gelir ve ilk kalemin formuna kaydırılır (goToField sayfa başına attıktan sonra) */
 if(came)setTimeout(()=>{const d=document.querySelector(".prMore>.prExtra");if(d)d.open=true;const x=document.querySelector(".svcRow>.prIn");if(x)x.scrollIntoView({block:"center"})},0);
 return r};
const _rf=renderFields;renderFields=function(){const r=_rf.apply(this,arguments);decorate(true);return r};
const _rfd=refreshField;refreshField=function(id){if(id===PID&&field()){decorate(true);return}
 const r=_rfd.apply(this,arguments);if(id===MID||(FI[id]&&id==="mk_prod_on"))decorate(true);return r};
/* save sabittir; her kayıttan sonra çağrılan ilerleme çizimine bağlanır */
const _rp=renderProgress;renderProgress=function(){const r=_rp.apply(this,arguments);if(field())later();return r};
document.addEventListener("focusout",e=>{if(e.target.closest&&e.target.closest('.field[data-field-id="'+MID+'"] .svcRow'))setTimeout(later,0)});
window.UB={decorate};
if(active===PSEC)renderConfig();else decorate(true);
})();
