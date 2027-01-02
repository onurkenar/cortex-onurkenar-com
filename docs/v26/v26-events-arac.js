/* Etkinlik Kayıtları — kopyalama ve aktivite CSV'si (2026-12-29, kullanıcı isteği; etkinlik kılavuzu bölüm 3 ve 4.1). Açık kaydın
   üstünde iki düğme. "Etkinliği kopyala": sıradaki E-kodu, ad + " (kopya)"; tarih, son kayıt, UTM adı, bağlantılar, çıkarımlar ve
   aktivite değişiklikleri (akt) kopyalanmaz. "Aktiviteleri CSV indir": plana dahil aktiviteler; UTF-8 BOM, ";" ayraç, CRLF,
   formül enjeksiyonu korumalı. Yeni alan ya da ayar yok; plan JSON'u değişmez.
   Kaynak docs/v26/v26-events-arac.{js,css} → docs/v26/etkinlik_arac_ekle.py */
(function(){
if(!FI.ip_events_rec||!window.ETX||!window.ETM)return;
const DRE=/^\d{4}-\d{2}-\d{2}$/;
const COPY=["kisaAd","tur","yol","bas","bit","format","ucret","konusmacilar","program","konular","hedefKitle","sunulanlar","notlar","olcum","urun","blog","ozet"];
const HEAD=["Aktivite kodu","Gün farkı","Tarih","Saat","Aşama","Kanal","Tür","Başlık","Sorumlu","Yapıldı","Süre (dk)","Hukuk durumu","UTM'li bağlantı","WhatsApp bağlantısı","Karakter sınırı aşıldı mı","Etkinlik anahtar kelimeleri"];
/* anahtar kelimeler (etkinlik_csv_kelime_ekle.py) */
const kwText=L=>(Array.isArray(L)?L:[]).filter(x=>x&&String(x.k||"").trim()).map(x=>{let s=f=>String(x[f]==null?"":x[f]).trim(),a=[x.tur,x.niyet,x.oncelik,x.durum].filter(Boolean).concat([["hacim","Hacim"],["zorluk","KD"],["cpc","TBM"]].filter(([f])=>s(f)).map(([f,l])=>l+" "+s(f)));if(x.guven)a.push("Güven: "+x.guven);return s("k")+(a.length?" — "+a.join(" · "):"")}).join("\n");
let NOTE=null;
const live=(id,r)=>window.ET?ET.acts(id,r).filter(a=>!a.x):[];
const why=(id,r)=>!DRE.test(r.d||"")?"CSV için etkinlik tarihini girin.":live(id,r).length?"":"Plana dahil aktivite yok.";
function bar(id,r){let w=why(id,r),n=String(r.ad||"").trim()||"Adsız",note=NOTE&&NOTE.r===r?NOTE.t:"";
 return `<div class="etTool"><button type="button" class="prAdd" data-eta="kopya" data-id="${E(id)}" aria-label="${E(n+" etkinliğini kopyala")}">Etkinliği kopyala</button>`+
  `<button type="button" class="prAdd" data-eta="csv" data-id="${E(id)}" aria-label="${E(n+" aktivitelerini CSV olarak indir")}"${w?` disabled title="${E(w)}" aria-describedby="etaW-${E(id)}"`:""}>Aktiviteleri CSV indir</button>`+
  `${w?`<span class="prHint" id="etaW-${E(id)}">${E(w)}</span>`:""}<p class="etToolN">${E(note)}</p></div>`}
/* ---- CSV ---- */
const cell=v=>{v=String(v==null?"":v);if(/^[=+\-@\t\r\n]/.test(v))v="'"+v;return '"'+v.split('"').join('""')+'"'};
const days=(a,b)=>Math.round((Date.parse(b+"T00:00:00Z")-Date.parse(a+"T00:00:00Z"))/864e5);
const tLab=g=>g===0?"T":g<0?"T"+g:"T+"+g;
function csv(id){let r=ET.store()[id];if(!r||why(id,r))return null;
 let K=kwText(r.kw),rows=live(id,r).map(a=>{let o=(r.akt||{})[a.aid]||{},D=ETM.data(id,a.aid),link=i=>{let x=D&&D.links[i]?D.links[i][1]:"";return x==="{link}"?"":x},
  L=D?D.fields.filter(x=>x[2]):[],over=L.map(x=>[x,ETM.clen(x[0],x[1])]).filter(([x,n])=>n>x[2]);
  return [a.aid,tLab(days(r.d,a.d)),a.d,a.t,ET.FAZ[a.faz]||a.faz,ET.KAN[a.kanal]||a.kanal,a.tur,a.baslik,a.sorumlu,o.ok?"Evet":"Hayır",ETX.mins(o.sure)||"",o.hukuk?ETX.label(o.hukuk):"",link(0),link(1),
   over.length?"Evet: "+over.map(([x,n])=>`${x[0]} ${n}/${x[2]}`).join(", "):L.length?"Hayır":"",K]});
 return {name:`${id}-aktiviteler-${r.d.replace(/-/g,"")}.csv`,text:"\uFEFF"+[HEAD,...rows].map(x=>x.map(cell).join(";")).join("\r\n")+"\r\n"}}
function save(f){let u=URL.createObjectURL(new Blob([f.text],{type:"text/csv;charset=utf-8"})),a=document.createElement("a");a.href=u;a.download=f.name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),1000)}
/* ---- kopyalama ---- */
function copy(id){let S=ET.store(),r=S[id];if(!r)return null;let n=ET.nextId(),c={ad:(String(r.ad||"").trim()||"Adsız")+" (kopya)"};
 COPY.forEach(k=>{if(r[k]!==undefined&&r[k]!=="")c[k]=r[k]});S[n]=c;state.ip_events=S;NOTE={r:c,t:`Kopyalandı: ${n}. Tarihi, etkinlik sayfasını ve kayıt bağlantılarını kontrol edin.`};ET.open(n);ET.commit(true);return n}
let SR=null;
function say(t){if(!SR){SR=document.createElement("div");SR.className="etSr";SR.setAttribute("role","status");SR.setAttribute("aria-live","polite");document.body.appendChild(SR)}SR.textContent="";setTimeout(()=>SR.textContent=t,50)}
/* v26-events'in düğme dinleyicisinden önce */
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".etBox [data-eta]");if(!b)return;e.stopImmediatePropagation();e.preventDefault();
 let id=b.dataset.id;
 if(b.dataset.eta==="csv"){let f=csv(id);if(!f)return;save(f);let p=b.parentElement.querySelector(".etToolN");if(p)p.textContent="CSV indirildi: "+f.name;say("CSV indirildi: "+f.name);return}
 if(!requireProject())return;let n=copy(id);if(!n)return;say(NOTE.t);
 let d=document.querySelector(`.prRec[data-eid="${CSS.escape(n)}"]`),x=d&&d.querySelector('[data-m="d"]');if(d)d.scrollIntoView({block:"start"});if(x)x.focus({preventScroll:true})},true);
/* tarih ya da ad değişince düğme durumu */
const _put=ETX.onPut;
ETX.onPut=function(id,p,d){_put.apply(this,arguments);if(p!=="d"&&p!=="ad")return;let t=d.querySelector(".etTool"),r=ET.store()[id];if(t&&r)t.outerHTML=bar(id,r)};
window.ETA={bar,csv,copy};
})();
