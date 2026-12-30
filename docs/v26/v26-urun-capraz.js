/* Ürün / Hizmet Listesi'nde çapraz ürün ilişkisi (2026-12-30, kullanıcı isteği: "2.1.1 ürün hizmet listesinde çapraz ürün ilişkisi ekle").
   Her kalemin satırında, o kalemle birlikte önerilecek diğer kalemler seçilir. İlişki iki yönlüdür (kullanıcı isteği, aynı gün):
   bir satırda eklenen karşı satırda da görünür, kaldırılan ikisinden de kalkar; tek yönlü girilmiş eski kayıtlar da iki yönlü
   okunur. Veri state.oc_cross = {SKU: [SKU, …]}; liste satırlarının biçimi (oc_services) değişmez. İlişkiler
   listenin kuralının sonuna eklenir (Proje Kuralları, Claude promptu, pazarlama ve denetim promptu). Kod değişince ilişkinin taşınması
   ve kullanılan kodun yeniden verilmemesi v26-sku'dadır (urun_capraz_ekle.py yaması). Kaynak docs/v26/v26-urun-capraz.{js,css} →
   docs/v26/urun_capraz_ekle.py */
(function(){
const MID="oc_services",KEY="oc_cross";
if(!FI[MID])return;
const txt=v=>String(v??"").trim(),low=s=>txt(s).toLocaleLowerCase("tr"),obj=v=>v&&typeof v==="object"&&!Array.isArray(v);
const list=()=>svcParse(state[MID]).filter(w=>w.name);
const map=()=>obj(state[KEY])?state[KEY]:{};
const same=(a,b)=>low(a)===low(b);
const own=(X,k)=>Array.isArray(X[k])?X[k]:[];
/* kalemin ilişkileri: kendi satırında seçilenler ve onu seçen kalemler */
function rel(k){const X=map(),out=[],add=c=>{if(!same(c,k)&&!out.some(x=>same(x,c)))out.push(c)};
 own(X,k).forEach(add);Object.keys(X).forEach(o=>{if(own(X,o).some(c=>same(c,k)))add(o)});return out}
/* kurala yazılan satırlar: yalnız listede duran kalemler; her ilişki bir kez */
function pairs(){const L=list().filter(w=>w.sku),tag=w=>w.sku+" "+w.name;
 return L.map((w,i)=>{const r=rel(w.sku),T=L.slice(i+1).filter(x=>r.some(c=>same(c,x.sku)));return T.length?tag(w)+" ↔ "+T.map(tag).join(", "):""}).filter(Boolean)}
function inner(w,n,L){const by=new Map(L.map(x=>[low(x.sku),x])),sel=rel(w.sku);
 const chips=sel.map(c=>{const t=by.get(low(c));return `<span class="xsChip${t?"":" miss"}"><span>${t?E(t.name)+" <small>"+E(t.sku)+"</small>":E(c)+" <small>listede yok</small>"}</span><button type="button" data-xs="del" data-c="${E(c)}" aria-label="${E(t?t.name:c)} ilişkisini kaldır">×</button></span>`}).join("");
 const opts=L.filter(x=>x.sku&&x!==w&&!sel.some(c=>same(c,x.sku))).map(x=>`<option value="${E(x.sku)}">${E(x.name)} (${E(x.sku)})</option>`).join("");
 return `<span class="xsL">Çapraz ürünler</span>${chips}${opts?`<select data-xs="add" aria-label="Kalem ${n}: birlikte önerilecek kalem ekle"><option value="">+ Birlikte önerilecek ekle</option>${opts}</select>`:""}`}
function decorate(){const box=document.querySelector('.field[data-field-id="'+MID+'"] .svcBox');if(!box)return;
 const L=list(),rows=[...box.querySelectorAll(".svcRow")],named=rows.filter(r=>{const n=r.querySelector(".svcName");return n&&n.value.trim()});
 rows.forEach((r,ri)=>{const i=named.indexOf(r),w=i<0?null:L[i];let b=r.querySelector(":scope>.xsBox");
  if(L.length<2||!w||!w.sku){if(b)b.remove();return}
  const h=inner(w,ri+1,L);
  if(!b){b=document.createElement("div");b.className="xsBox";r.insertBefore(b,r.querySelector(":scope>.prIn"))}
  b.dataset.k=w.sku;if(b.dataset.sig!==h){b.innerHTML=h;b.dataset.sig=h}});
 let note=box.querySelector(":scope>.xsNote");
 if(L.length<2){if(!note){note=document.createElement("p");note.className="xsNote";note.textContent="Çapraz ürün ilişkisi kurmak için listede en az iki kalem olmalı.";box.appendChild(note)}}
 else if(note)note.remove()}
/* iki kalemin ilişkisini iki yönde birden yazar ya da siler */
function set(k,o,on){if(!requireProject())return;const X=Object.assign({},map());
 [[k,o],[o,k]].forEach(([a,b])=>{const v=own(X,a).filter(c=>!same(c,b));if(on)v.push(b);if(v.length)X[a]=v;else delete X[a]});
 if(Object.keys(X).length)state[KEY]=X;else delete state[KEY];
 save();renderRules();renderProgress();svcRule(FI[MID]);decorate();
 const b=[...document.querySelectorAll(".xsBox")].find(x=>x.dataset.k===k),t=b&&(b.querySelector("select")||b.querySelector("button"));if(t)t.focus({preventScroll:true})}
document.addEventListener("change",e=>{const t=e.target;if(!t.matches||!t.matches('.xsBox select[data-xs="add"]')||!t.value)return;
 const k=t.closest(".xsBox").dataset.k;set(k,t.value,true);t.value=""});
document.addEventListener("click",e=>{const t=e.target.closest&&e.target.closest('.xsBox button[data-xs="del"]');if(!t)return;
 set(t.closest(".xsBox").dataset.k,t.dataset.c,false)});
let Q=0;const later=()=>{if(Q)return;Q=setTimeout(()=>{Q=0;decorate()},0)};
const _rc=renderConfig;renderConfig=function(){const r=_rc.apply(this,arguments);decorate();return r};
const _rf=renderFields;renderFields=function(){const r=_rf.apply(this,arguments);decorate();return r};
const _rfd=refreshField;refreshField=function(){const r=_rfd.apply(this,arguments);decorate();return r};
/* save sabittir; her kayıttan sonra çağrılan ilerleme çizimine bağlanır */
const _rp=renderProgress;renderProgress=function(){const r=_rp.apply(this,arguments);if(document.querySelector('.field[data-field-id="'+MID+'"]'))later();return r};
if(typeof rule==="function"){const _r=rule;rule=function(f){const r=_r.apply(this,arguments);if(!r||!f||f.id!==MID)return r;const P=pairs();
 return P.length?r.replace(/\s*$/,"")+" Çapraz ürün ilişkileri (iki yönlü; bağlı kalemler birbirinin yanında önerilir): "+P.join("; ")+". Öneri alanları, sayfa içi bağlantılar, sepet / teklif önerileri ve çapraz satış içerikleri bu ilişkilere göre kurulur.":r}}
window.XS={decorate,pairs};
decorate();
if(state[KEY]){renderRules();if(document.querySelector('.field[data-field-id="'+MID+'"]'))svcRule(FI[MID])}
})();
