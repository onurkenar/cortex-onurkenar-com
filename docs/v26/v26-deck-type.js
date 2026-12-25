/* Sunum › Türe Göre Fark (mk_deck_by_type, 2026-12-25, kullanıcı kararı seçenek C). Kaynak docs/v26/sunum_tur_fark_ekle.py.
   Karar genel matrix tipiyle çizilir: satırlar Sunum Türleri'nde seçilenler (rowsFrom), sütunlar Slayt düzenleri (çoklu seçim) ve
   Marka kullanımı (seçim). Bu blok yalnız iki şey ekler:
   1) Matris seçim sütununda `empty` özelliği varsa boş seçeneğin adı "—" yerine o metin olur ("Ortak ayarı kullan"); değer yine boştur.
   2) `typeRec` önerisi: seçili türler için önerilen fark, ortak ayardan farklıysa not olarak gösterilir; yalnız "Öneriyi uygula" ile
      uygulanır. Boş düzen hücresine ortak düzen + önerilen düzenler, dolu hücreye yalnız eksik önerilenler eklenir (mevcut seçim
      silinmez); marka kullanımı yalnız boşsa doldurulur. Kural, prompt ve dışa aktarım genel matrix kuralından gelir. */
(function(){
if(window.DECK_TYPE_ON)return;window.DECK_TYPE_ON=1;
const ID="mk_deck_by_type";
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const obj=x=>x&&typeof x==="object"&&!Array.isArray(x)?x:{};
const rowsOf=f=>{let v=state[f.rowsFrom];return Array.isArray(v)?f.rows.filter(r=>v.includes(r.id)):[]};
const col=(f,c)=>(f.cols||[]).find(x=>x.id===c)||{options:[]};
const lb=(c,x)=>((c.options||[]).find(o=>o.value===x)||{}).label||x;
const ordered=(c,S)=>(c.options||[]).map(o=>o.value).filter(v=>S.has(v));
function plan(f){let R=f.typeRec;if(!R||!R.map)return[];let v=obj(state[f.id]),base=Array.isArray(state.mk_deck_layout)?state.mk_deck_layout:[],bb=state.mk_deck_brand;
 return rowsOf(f).map(r=>{let m=R.map[r.id];if(!m)return null;let cur=obj(v[r.id]),L=Array.isArray(cur.layout)?cur.layout:null,
  add=(m.layout||[]).filter(x=>!(L||base).includes(x)),brand=!cur.brand&&m.brand&&m.brand!==bb?m.brand:null;
  return add.length||brand?{r,L,add,brand}:null}).filter(Boolean)}
let DONE=null;/* uygulandı onayı: not aynı yerde kalır (sayfa kısalıp kaymasın); karar başka yoldan değişince kalkar */
function recHtml(f){let P=plan(f);if(!P.length){if(DONE&&DONE.v===JSON.stringify(state[f.id]))return `<div class="recNote" role="status"${DONE.h?` style="min-height:${DONE.h}px;box-sizing:border-box"`:""}><span><b>Öneri uygulandı:</b> ${esc(DONE.t)}. Değiştirmek için tablodaki hücreleri kullanın.</span></div>`;DONE=null;return""}let LC=col(f,"layout"),BC=col(f,"brand");
 let t=P.map(p=>`${p.r.label}: `+[p.add.length?`slayt düzenlerine ${p.add.map(x=>lb(LC,x)).join(", ")}${p.L?"":" (ortak düzenle birlikte)"}`:"",p.brand?`marka kullanımı ${lb(BC,p.brand)}`:""].filter(Boolean).join(", ")).join("; ");
 return `<div class="recNote" role="note"><span><b>Öneri:</b> Sunum Türleri'ne göre önerilen fark: ${esc(t)}.</span><button type="button" class="btn" onclick="deckTypeRec()">Öneriyi uygula</button></div>`}
window.deckTypeRec=function(){if(typeof requireProject==="function"&&!requireProject())return;let f=FI[ID];if(!f)return;let P=plan(f);if(!P.length)return;
 let o=JSON.parse(JSON.stringify(obj(state[ID]))),base=Array.isArray(state.mk_deck_layout)?state.mk_deck_layout:[],LC=col(f,"layout");
 P.forEach(p=>{let x=o[p.r.id]=obj(o[p.r.id]);if(p.add.length)x.layout=ordered(LC,new Set((p.L||base).concat(p.add)));if(p.brand)x.brand=p.brand});
 let nb=document.querySelector(`.field[data-field-id="${ID}"] .recNote`);state[ID]=o;DONE={v:JSON.stringify(o),t:P.map(p=>p.r.label).join(", "),h:nb?Math.round(nb.getBoundingClientRect().height):0};try{faAuto(ID)}catch(e){}save();
 if(typeof GATES!=="undefined"&&GATES.has(ID))renderConfig();else{renderFields();renderProgress()}renderRules();
 setTimeout(()=>{let e=document.querySelector(`.mxBox[data-mx="${ID}"] select, .mxBox[data-mx="${ID}"] input`);if(e)e.focus({preventScroll:true})},0)};
function emptyLabels(f,h){let C=(f.cols||[]).filter(c=>c.type==="select"&&c.empty);if(!C.length)return h;
 let a=h.indexOf(`<div class="mxBox cols" data-mx="${f.id}">`),b=a<0?-1:h.indexOf("</table>",a);if(a<0||b<0)return h;
 let mid=h.slice(a,b);C.forEach(c=>{let re=new RegExp(`(aria-label="[^"]* · ${esc(c.label).replace(/[.*+?^${}()|[\]\\]/g,"\\$&")}"[^>]*>)<option value="">—</option>`,"g");mid=mid.replace(re,`$1<option value="">${esc(c.empty)}</option>`)});
 return h.slice(0,a)+mid+h.slice(b)}
if(typeof one==="function"){const _one=one;one=function(f){let h=_one.apply(this,arguments);if(!f||f.type!=="matrix"||typeof h!=="string")return h;
 try{h=emptyLabels(f,h);if(f.id===ID){let r=recHtml(f);if(r){let k=h.indexOf(`<div class="mxBox cols" data-mx="${ID}">`),n=k<0?-1:h.indexOf("</table></div>",k);
  if(n>=0){let e=h.indexOf("</div>",n+"</table></div>".length);if(e>=0)h=h.slice(0,e+6)+r+h.slice(e+6)}}}}catch(e){}return h}}
})();
