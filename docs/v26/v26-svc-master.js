/* Ana ürün / hizmet listesi (2026-12-21, kullanıcı kararı): ürün adlarının tek kaynağı Ürün ve Hizmetler › Ürün / Hizmet Listesi (oc_services).
   - Yıllık plan › Ürün / Hizmet Öncelikleri (vp_prod_list): ad sütunu serbest metin yerine ana listeden seçim; saklanan değer yine ad
     metnidir, kural ve plan çıktıları değişmez. Listede olmayan ad seçimde kalır ve tablonun altındaki "Ana listede olmayanlar"
     kutusunda çıkar: "Ana listeye ekle" ya da "Şu kaleme bağla".
   - Eski kayıt bir kez taşınır (ocSync sarmalı, state.svcMig = {at, filled?, fixed?, seen?}): ana liste boş ve tablo doluysa adlar ana
     listeye yazılır (ekranda not); yalnız büyük / küçük harf, boşluk ya da Türkçe harf farkı olan ad tek eşleşmede ana listedeki yazıma
     çevrilir. Satır silinmez, birleştirilmez. İçe aktarılan dosya bu iki alandan birini taşıyorsa taşıma yeniden çalışır.
   - Ana listede bir kalemin adı değişince (kutudan çıkınca) aynı adı taşıyan plan satırları, kampanya takvimi, ürün kimliği eşlemesi, ürün
     kaydı (ip_products anahtarı) ve ona bağlı içerik kayıtları (urun) da güncellenir; dolu kaydın üstüne yazılmaz.
   Test kancası window.SVCM. Kaynak docs/v26/v26-svc-master.{js,css} → docs/v26/urun_ana_liste_ekle.py */
(function(){
const ID="vp_prod_list",MID="oc_services",f=FI[ID];if(!f||!FI[MID])return;
const txt=v=>String(v??"").trim(),low=s=>txt(s).toLocaleLowerCase("tr"),near=s=>norm(txt(s)).replace(/\s+/g," ").trim();
const obj=v=>v&&typeof v==="object"&&!Array.isArray(v);
const rows=id=>(Array.isArray(state[id||ID])?state[id||ID]:[]).filter(obj);
let NC=null,NV=[];
function names(){let v=txt(state[MID]);if(v!==NC){NC=v;NV=svcParse(v).map(w=>w.name).filter(Boolean)}return NV}
function unlisted(){let S=new Set(names().map(low)),out=[];rows().forEach(r=>{let n=txt(r.name);if(n&&!S.has(low(n))&&!out.includes(n))out.push(n)});return out}
/* ad sütunu: ana listeden seçim */
const col=f.columns.find(c=>c.id==="name");col.type="select";
Object.defineProperty(col,"options",{configurable:true,enumerable:false,get:()=>{let S=new Set(),out=[];names().concat(rows().map(r=>txt(r.name))).forEach(n=>{if(n&&!S.has(n)){S.add(n);out.push({value:n,label:n})}});return out}});
/* aynı adı taşıyan plan satırları, kampanyalar ve ürün kimlikleri */
const LINKS=[[ID,"name","yıllık plan"],["vp_promo_list","product","kampanya takvimi"],["rp_prod_map","name","ürün kimliği eşlemesi"]];
function rename(o,n,only){let hit=[];LINKS.forEach(([id,k,t])=>{if(only&&!only.includes(id))return;let c=0;rows(id).forEach(r=>{if(r[k]!==n&&low(r[k])===low(o)){r[k]=n;c++}});if(c)hit.push(t)});return hit}
/* eski kaydın taşınması */
function mig(){if(state.svcMig)return 0;let R=rows().filter(r=>txt(r.name));if(!R.length)return 0;let I={at:new Date().toISOString().slice(0,10)};
 if(!names().length&&!(typeof noneOn==="function"&&noneOn(FI[MID]))){let S=new Set(),L=[];R.forEach(r=>{let n=svcClean(r.name);if(n!==r.name)rename(r.name,n);r.name=n;let k=near(n)||n;if(!S.has(k)){S.add(k);L.push(n)}});state[MID]=L.join("\n");I.filled=L.length}
 let N=new Set(names()),M={};names().forEach(n=>(M[near(n)]=M[near(n)]||[]).push(n));let fx=0;
 R.forEach(r=>{let o=r.name,c=M[near(o)];if(N.has(o)||!c||c.length!==1)return;rename(o,c[0],[ID,"vp_promo_list"]);r.name=c[0];fx++});
 if(fx)I.fixed=fx;state.svcMig=I;return 1}
if(typeof ocSync==="function"){const _os=ocSync;ocSync=function(){let r=_os.apply(this,arguments);try{mig()}catch(e){console.error("Ürün listesi taşıması",e)}return r}}
if(typeof exImport==="function"){const _ei=exImport;exImport=function(d){let r=_ei.apply(this,arguments);
 if(r&&d&&obj(d.state)&&(ID in d.state||MID in d.state)){delete state.svcMig;if(mig()){save();renderConfig();renderRules()}}return r}}
/* ana listeye ekleme */
function add(name,url){let n=svcClean(name);if(!n)return "";let h=names().find(x=>low(x)===low(n));if(h)return h;
 state[MID]=(txt(state[MID])?txt(state[MID])+"\n":"")+svcLine({name:n,url:url||""});if(typeof faAuto==="function")faAuto(MID);return n}
function done(msg){save();renderRules();renderProgress();refreshField(ID);let m=document.getElementById("vpProdMsg");if(m&&msg)m.textContent=msg}
window.svcMList=function(n){if(!requireProject())return;let a=add(n);if(!a)return;if(a!==n)rename(n,a);done(`“${a}” ana listeye eklendi.`)};
window.svcMBind=function(n,to){if(!to||!requireProject())return;rename(n,to);done(`“${n}” satırı “${to}” kalemine bağlandı.`)};
window.svcMNew=function(){if(!requireProject())return;let el=document.getElementById("svcMNewIn"),v=svcClean(el&&el.value);if(!v){if(el)el.focus();return}
 let n=add(v),h=rows().some(r=>low(r.name)===low(n));if(!h)state[ID]=rows().concat([{name:n}]);if(typeof faAuto==="function")faAuto(ID);done(h?`“${n}” zaten tabloda.`:`“${n}” ana listeye ve tabloya eklendi.`);let e2=document.getElementById("svcMNewIn");if(e2)e2.focus()};
window.svcMSeen=function(id){if(!requireProject())return;if(obj(state.svcMig)){state.svcMig.seen=1;save()}refreshField(id)};
/* bir kez yapılan taşımanın notu: iki alanda da, "Tamam" denene kadar */
function note(id){let m=state.svcMig;if(!obj(m)||m.seen||!(m.filled||m.fixed))return "";
 let t=[m.filled?`Ana liste boştu: Yıllık plan'daki ${m.filled} ürün / hizmet adı Ürün ve Hizmetler › Ürün / Hizmet Listesi'ne yazıldı.`:"",m.fixed?`${m.fixed} satırın yazımı ana listedekiyle aynı yapıldı.`:""].filter(Boolean).join(" ");
 return `<div class="svcMNote" role="note"><p>${E(t)} Öncelik, marj ve öteki bilgiler değişmedi.</p><button type="button" class="btn" onclick="svcMSeen('${id}')">Tamam</button></div>`}
function panel(){let N=names(),U=unlisted(),used=new Set(rows().map(r=>low(r.name))),free=N.filter(n=>!used.has(low(n)));
 return `<div class="svcM" id="svcM">${note(ID)}<div class="mkBtns">${N.length?`<button type="button" class="btn" data-v26="view" onclick="vpProdFill()">Ürün / Hizmet Listesi'nden doldur</button>`:""}<button type="button" class="btn" data-v26="view" onclick="goToField('${FI[MID].section}','${MID}')">Ana listeyi aç</button><span class="prHint" id="vpProdMsg" role="status">${N.length?"Adlar Ürün ve Hizmetler › Ürün / Hizmet Listesi'nden seçilir; öncelik ve marjı siz girersiniz.":"Ürün ve Hizmetler › Ürün / Hizmet Listesi boş. İlk ürünü aşağıdan ekleyin; ana listeye de yazılır."}</span></div>
 <div class="svcMAdd"><label for="svcMNewIn">Listede olmayan ürün / hizmet</label><input class="control" id="svcMNewIn" type="text" autocomplete="off" placeholder="ör. Hizmet A" onkeydown="if(event.key==='Enter'){event.preventDefault();svcMNew()}"><button type="button" class="btn" onclick="svcMNew()">Ana listeye ve tabloya ekle</button></div>${U.length?`<div class="svcMOut"><h3>Ana listede olmayanlar (${U.length})</h3><p>Bu adlar Ürün ve Hizmetler › Ürün / Hizmet Listesi'nde yok. Satırlar ve bilgileri duruyor; ana listeye ekleyin ya da var olan bir kaleme bağlayın.</p>${U.map(n=>`<div class="svcMR"><b>${E(n)}</b><button type="button" class="btn" data-n="${E(n)}" onclick="svcMList(this.dataset.n)">Ana listeye ekle</button>${free.length?`<select class="control" data-native data-n="${E(n)}" aria-label="${E(n)} satırını ana listedeki kaleme bağla" onchange="svcMBind(this.dataset.n,this.value)"><option value="">Şu kaleme bağla…</option>${free.map(x=>`<option value="${E(x)}">${E(x)}</option>`).join("")}</select>`:""}</div>`).join("")}</div>`:""}</div>`}
window.FT_TOOLS=window.FT_TOOLS||{};window.FT_TOOLS[ID]=panel;
/* satırda ad değişince alttaki kutu güncellenir */
const _rx=window.ftRx;window.ftRx=function(id,i,c){let r=_rx.apply(this,arguments);if(id===ID&&c==="name"){let el=document.getElementById("svcM");if(el)el.outerHTML=panel()}return r};
if(typeof svcInput==="function"){const _si=svcInput;svcInput=function(x){let h=_si.apply(this,arguments);return x&&x.id===MID?note(MID)+h+`<p class="svcMMsg" id="svcMMsg" role="status"></p>`:h}}
/* ana listede yeniden adlandırma: kutudan çıkınca bağlı kayıtlar */
const items=v=>{let k=state[MID];try{state[MID]=v;return window.prItems()}finally{state[MID]=k}};
const full=r=>obj(r)&&Object.entries(r).some(([k,v])=>k==="kw"?Array.isArray(v)&&v.length:txt(v)!=="");
function reKey(v0,v1){if(typeof window.prItems!=="function")return 0;let A=items(v0),B=items(v1);if(A.length!==B.length)return 0;let M={};A.forEach((x,i)=>{if(x.k!==B[i].k)M[x.k]=B[i].k});if(!Object.keys(M).length)return 0;
 let c=0,S=obj(state.ip_products)?state.ip_products:null;
 if(S){let mv=Object.keys(M).filter(k=>S[k]!==undefined).map(k=>{let r=S[k];delete S[k];return [M[k],r]});
  mv.forEach(([k,r])=>{if(full(S[k])){let z=k+"-eski",n=2;while(S[z])z=k+"-eski-"+n++;S[z]=S[k]}S[k]=r;c++})}
 const walk=o=>{if(Array.isArray(o))return o.forEach(walk);if(!obj(o))return;Object.keys(o).forEach(k=>{if(k==="urun"&&typeof o[k]==="string"){if(Object.prototype.hasOwnProperty.call(M,o[k])){o[k]=M[o[k]];c++}}else walk(o[k])})};
 Object.keys(state).filter(k=>/^ip_/.test(k)&&k!=="ip_products").forEach(k=>walk(state[k]));return c}
function renamed(o,n,v0){let hit=rename(o,n),c=reKey(v0,state[MID]);if(c)hit.push("içerik planı kayıtları");return hit}
let SNAP=null;
const box=t=>t&&t.classList&&t.classList.contains("svcName")&&t.closest('.field[data-field-id="'+MID+'"]')?t.closest(".svcBox"):null;
document.addEventListener("focusin",e=>{let b=box(e.target);if(b)SNAP={el:e.target,o:svcClean(e.target.value),v:txt(state[MID])}});
document.addEventListener("change",e=>{let b=box(e.target);if(!b||!SNAP||SNAP.el!==e.target)return;let o=SNAP.o,v0=SNAP.v,n=svcClean(e.target.value);SNAP={el:e.target,o:n,v:txt(state[MID])};
 if(!o||!n||o===n||!names().includes(n)||names().some(x=>low(x)===low(o)&&x!==n))return;
 let hit=renamed(o,n,v0);if(!hit.length)return;save();renderRules();renderProgress();let m=document.getElementById("svcMMsg");if(m)m.textContent=`“${o}” → “${n}”: ${hit.join(", ")} da güncellendi.`});
window.SVCM={mig,names,unlisted,add,renamed,near};
})();
