/* Ürün ve Hizmet Kayıtları ↔ Hedef Kitle (2026-12-30, kullanıcı isteği). Kayıttaki "Hedef kitle (her satıra bir grup)" metni
   aynen kalır; altında Hedef Kitle'nin persona kartlarından (mk_audience) çoklu seçim. Seçim kayıtta kimlikle durur
   (state.ip_products[kalem].kitle = ["K1", …]). Persona kartları metin olarak saklandığı için kimlikler ayrı bir listede tutulur:
   state.mk_persona_ids = [{id, ad, sig, pos}] — yalnız bir kalemde seçim varken oluşur, son seçim kalkınca silinir. Kart adı
   değişince kimlik kalır (kart üzerinden, dışarıdan gelen metinde ad / içerik eşlemesiyle); silinen persona "Bulunamadı" olarak
   görünür, çıktılara girmez. Çıktılar (kural / Claude promptu, plan dosyası): metin satırları + seçilen persona adları, aynı
   satır bir kez. v26-products'taki dört kanca window.PKT üzerinden çağırır. Kaynak docs/v26/v26-prod-kitle.{js,css} →
   docs/v26/urun_kitle_ekle.py */
(function(){
if(!FI.ip_products||!FI.mk_audience||typeof perParse!=="function")return;
const FID="ip_products",REG="mk_persona_ids";
const nm=s=>norm(String(s||"")).replace(/\s+/g," ").trim(),lines=s=>String(s||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
const auto=a=>/^persona \d+$/.test(nm(a));
const sigOf=r=>{let v=PER_K.filter(k=>k[0]!=="ad").map(k=>nm(perClean(r[k[0]])));return v.some(Boolean)?v.join("|"):""};
const hasText=r=>PER_K.some(k=>perClean(r[k[0]]));
/* Hedef Kitle'deki personalar, kayıtlı metindeki sırayla */
function cur(){return perParse(state.mk_audience).L.filter(hasText).map((r,i)=>({ad:perClean(r.ad)||"Persona "+(i+1),sig:sigOf(r),tanim:perClean(r.tanim)}))}
const reg=()=>Array.isArray(state[REG])?state[REG]:null;
const newId=R=>"K"+(R.reduce((m,e)=>Math.max(m,+String(e.id).slice(1)||0),0)+1);
const prods=()=>state[FID]&&typeof state[FID]==="object"&&!Array.isArray(state[FID])?state[FID]:{};
const used=()=>new Set(Object.values(prods()).flatMap(r=>r&&Array.isArray(r.kitle)?r.kitle:[]));
/* kimlik listesini güncel metinle eşler: ad+içerik, ad, içerik (ad değişti), yerinde tek ad değişikliği; kalanlar yeni */
function sync(){let R=reg();if(!R)return null;let C=cur(),map=C.map(()=>null),taken=new Set(),live=R.filter(e=>e.pos>=0).length;
 const match=test=>C.forEach((c,i)=>{if(map[i])return;let L=R.filter(e=>!taken.has(e)&&test(e,c,i)),e=L.find(x=>x.pos===i)||L.find(x=>x.pos>=0)||L[0];if(e){map[i]=e;taken.add(e)}});
 match((e,c)=>nm(e.ad)===nm(c.ad)&&e.sig===c.sig);
 match((e,c)=>!auto(c.ad)&&nm(e.ad)===nm(c.ad));
 match((e,c)=>!!c.sig&&e.pos>=0&&e.sig===c.sig);
 match((e,c,i)=>auto(c.ad)&&e.pos===i&&nm(e.ad)===nm(c.ad));
 let uc=map.map((e,i)=>e?-1:i).filter(i=>i>=0),ur=R.filter(e=>!taken.has(e)&&e.pos>=0);
 if(uc.length===1&&ur.length===1&&ur[0].pos===uc[0]&&live===C.length){map[uc[0]]=ur[0];taken.add(ur[0])}
 C.forEach((c,i)=>{if(!map[i]){let e={id:newId(R)};R.push(e);map[i]=e;taken.add(e)}});
 R.forEach(e=>{if(!taken.has(e))e.pos=-1});
 map.forEach((e,i)=>{e.ad=C[i].ad;e.sig=C[i].sig;e.pos=i});
 return R}
function pick(r){let ids=r&&Array.isArray(r.kitle)?r.kitle:[],R=ids.length?sync():null,live=[],gone=[];
 ids.forEach(id=>{let e=R&&R.find(x=>x.id===id);if(e&&e.pos>=0)live.push(e);else gone.push({id,ad:e?e.ad:id})});
 live.sort((a,b)=>a.pos-b.pos);return {live,gone}}
const live=r=>pick(r).live.map(e=>e.ad);
/* metin satırları + seçilen adlar; aynı satır bir kez */
function merge(r){let out=lines(r&&r.hedefKitle),have=new Set(out.map(nm));live(r).forEach(a=>{if(!have.has(nm(a))){have.add(nm(a));out.push(a)}});return out}
function items(){return typeof window.prItems==="function"?window.prItems():[]}
function sentence(){let S=prods(),L=items().filter(x=>S[x.k]&&live(S[x.k]).length).map(x=>`${x.ad} → ${merge(S[x.k]).join(", ")}`);
 return L.length?` Kalemlerin hedef kitleleri (Hedef Kitle personalarıyla eşleştirilmiş): ${L.join("; ")}.`:""}
/* kayıt formundaki seçici */
function html(k,r){let C=cur(),R=reg()?sync():null,{gone}=pick(r),ids=new Set(r&&Array.isArray(r.kitle)?r.kitle:[]),n=typeof window.fieldNum==="function"?window.fieldNum("mk_audience")||"":"";
 let go=`<button type="button" class="linkBtn" data-pkgo onclick="goToField('mk_target','mk_audience')">Persona kartlarına git →</button>`;
 let chips=C.map((c,i)=>{let e=R&&R.find(x=>x.pos===i),on=!!e&&ids.has(e.id);return `<label class="pkC"${c.tanim?` title="${E(c.tanim)}"`:""}><input type="checkbox" data-pk="${i}"${on?" checked":""}><span>${E(c.ad)}</span></label>`}).join("")
  +gone.map(g=>`<label class="pkC pkGone" title="Bu persona artık Hedef Kitle'de yok; kutuyu kaldırınca seçim silinir."><input type="checkbox" data-pkgone="${E(g.id)}" checked><span>Bulunamadı: ${E(g.ad)}</span></label>`).join("");
 return `<div class="pkBox" role="group" aria-label="Hedef Kitle kayıtlarından seç" data-r='${E(JSON.stringify(k))}'><span class="pkT">Hedef Kitle kayıtlarından seç</span>${chips?`<div class="pkList">${chips}</div>`:""}`+
  (C.length?`<p class="prHint">Seçilen persona adları yukarıdaki satırlarla birlikte çıktılara girer. ${go}</p>`:`<p class="prHint">Önce ${n?E(n)+" ":""}Hedef Kitle › Kitle Notları ve Persona Açıklaması'nda persona ekleyin. ${go}</p>`)+
  (gone.length?`<p class="prHint pkWarn" role="status">${gone.length} seçim artık bulunamıyor ve çıktılara girmiyor; personayı geri ekleyin ya da işaretini kaldırın.</p>`:"")+`</div>`}
function toggle(t){let box=t.closest(".pkBox"),k=JSON.parse(box.dataset.r),S=prods(),r=S[k]||(S[k]={}),ids=new Set(Array.isArray(r.kitle)?r.kitle:[]),id=t.dataset.pkgone,at=t.dataset.pk;
 if(at!==undefined){if(!reg())state[REG]=[];let R=sync(),e=R.find(x=>x.pos===+at);if(!e)return;id=e.id}
 if(t.checked)ids.add(id);else ids.delete(id);
 if(ids.size)r.kitle=[...ids];else delete r.kitle;
 if(!Object.keys(r).length)delete S[k];
 if(Object.keys(S).length)state[FID]=S;else delete state[FID];
 let u=used();if(!u.size)delete state[REG];else if(reg())state[REG]=reg().filter(e=>e.pos>=0||u.has(e.id));
 faAuto(FID);save();renderRules();renderProgress();
 let f=FI[FID],rl=rule(f),el=document.querySelector(`.field[data-field-id="${FID}"] .rule`);
 if(el&&rl)el.innerHTML="<b>BU SEÇİMDEN OLUŞAN KURAL</b>"+E(rl);else if(el)el.remove();else if(typeof refreshRule==="function")refreshRule(f);
 let p=box.closest(".prRec"),pc=p&&p.querySelector(".prPct");if(pc&&window.prFill){let v=window.prFill(prods()[k]||{});pc.textContent="%"+v;pc.classList.toggle("ok",v===100)}
 let w=document.createElement("div");w.innerHTML=html(k,prods()[k]||{});let nb=w.firstElementChild;box.replaceWith(nb);
 let c=at!==undefined?nb.querySelector(`[data-pk="${at}"]`):nb.querySelector("input,button");if(c)c.focus({preventScroll:true})}
document.addEventListener("change",e=>{let t=e.target;if(!t.matches||!t.matches(".pkBox input[data-pk],.pkBox input[data-pkgone]"))return;
 if(!requireProject()){refreshField(FID);return}toggle(t)},true);
/* persona kartları: her karta kimliği yazılır; ad değişikliği ve silme kart üzerinden izlenir */
const pid=c=>c.dataset.pid||"";
const read=c=>{let r=perEmpty();c.querySelectorAll(".perIn").forEach(x=>r[x.dataset.k]=x.value);return r};
function tag(){let R=sync();if(!R)return;let L=R.filter(e=>e.pos>=0).sort((a,b)=>a.pos-b.pos);
 document.querySelectorAll(".perBox").forEach(b=>{let n=0;b.querySelectorAll(".perCard").forEach(c=>{if(hasText(read(c))){if(L[n])c.dataset.pid=L[n].id;n++}else delete c.dataset.pid})})}
function domSync(b){let R=reg();if(!R)return;let cards=[...b.querySelectorAll(".perCard")],claimed=new Set(cards.map(pid).filter(Boolean)),seen=new Set(),n=0;
 cards.forEach(c=>{let r=read(c);if(!hasText(r))return;let ad=perClean(r.ad)||"Persona "+(n+1),sig=sigOf(r),e=R.find(x=>x.id===pid(c)&&!seen.has(x.id));
  if(!e){e=R.find(x=>!seen.has(x.id)&&!claimed.has(x.id)&&((!auto(ad)&&nm(x.ad)===nm(ad))||(sig&&x.sig===sig)));if(!e){e={id:newId(R)};R.push(e)}}
  e.ad=ad;e.sig=sig;e.pos=n++;c.dataset.pid=e.id;seen.add(e.id)});
 R.forEach(e=>{if(!seen.has(e.id))e.pos=-1})}
if(typeof perSave==="function"){const _ps=perSave;perSave=function(id,b){if(id==="mk_audience"&&reg())domSync(b);return _ps.apply(this,arguments)}}
const safe=()=>{try{tag()}catch(e){console.error("Persona kimlikleri",e)}};
{const _rf=renderFields;renderFields=function(){let x=_rf.apply(this,arguments);safe();return x};
 const _rfd=refreshField;refreshField=function(id){let x=_rfd.apply(this,arguments);if(id==="mk_audience")safe();return x}}
if(typeof mkIssues==="function"){const _mi=mkIssues;mkIssues=function(){let L=_mi.apply(this,arguments),f=FI[FID];if(f&&shown(f)){let S=prods(),B=items().map(x=>{let g=pick(S[x.k]).gone;return g.length?`${x.ad} (${g.map(y=>y.ad).join(", ")})`:""}).filter(Boolean);
  if(B.length)L.push(`Ürün / hizmet kaydında artık bulunamayan persona seçimi var: ${E(B.join("; "))} — <button type="button" class="linkBtn" onclick="goToField('ip_products','ip_products')">Ürün ve Hizmet Kayıtları</button>.`)}return L}}
window.PKT={html,merge,live,sentence};
})();
