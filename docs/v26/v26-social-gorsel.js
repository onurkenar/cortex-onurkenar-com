/* Sosyal Paylaşım Kayıtları görsel / medya alanları (2026-12-29, kullanıcı isteği): paylaşım başına öne çıkan görsel
   (gorselUrl, gorselDosya, gorselAlt, gorselBaslik, gorselAltyazi, gorselAciklama — blogdaki alanlar; denetim, dosya adı önerisi,
   sayaç ve önizleme window.BL.img ile blogla ORTAK) ve "Dosyalar" listesi (dosyalar: satır başına "bağlantı" ya da "Ad | bağlantı").
   Form v26-social.js'tedir; bu blok window.SPG kancalarını sağlar. Plan dosyası: paylasimlar[].gorsel {yol, alt, baslik, altyazi,
   aciklama, dosyalar[{yol, ad}]} (KILAVUZ 18.9). Şablon görsel penceresi kapak olmadan bozuk resim gösterdiği için görsel bağlantısı
   yoksa dosyalar paylaşımın notuna yazılır. Dosya adının şablonda alanı yok; yalnız proje dosyasında kalır.
   Kaynak docs/v26/v26-social-gorsel.{js,css} → docs/v26/sosyal_gorsel_ekle.py */
(function(){
const FID="ip_posts";
if(!FI[FID]||!window.BL||!window.BL.img)return;
const IMG=window.BL.img;
const KEYS=["gorselUrl","gorselDosya","gorselAlt","gorselBaslik","gorselAltyazi","gorselAciklama"];
const TXT=["gorselAlt","gorselBaslik","gorselAltyazi","gorselAciklama"];
const SHORT=[["gorselUrl","yol"],["gorselAlt","alt"],["gorselBaslik","baslik"],["gorselAltyazi","altyazi"],["gorselAciklama","aciklama"]];
const VIDEO=["R","S","V","L"];
const q=k=>`data-r='${E(JSON.stringify(k))}'`;
const val=(r,p)=>String((r||{})[p]||"");
const trim=(r,p)=>val(r,p).trim();
const cut=(t,n)=>{t=String(t||"").replace(/\s+/g," ").trim();return t.length>n?t.slice(0,n-1)+"…":t};
const okUrl=v=>IMG.URL_IMG.test(v)||/^http:\/\/[^\s\/?#]+\.[^\s\/?#]+(?:[\/?#]\S*)?$/i.test(v);
function nameOf(u){let s=String(u).split(/[?#]/)[0].replace(/^https?:\/\/[^\/]*/i,"").replace(/\/+$/,"").split("/").pop()||"";try{s=decodeURIComponent(s)}catch(e){}return s}
/* satır: "bağlantı" ya da "Ad | bağlantı" */
function files(r){return val(r,"dosyalar").split(/\r?\n/).map((s,i)=>({n:i+1,s:s.trim()})).filter(x=>x.s).map(x=>{let k=x.s.lastIndexOf("|"),url=(k<0?x.s:x.s.slice(k+1)).trim(),ad=k<0?"":x.s.slice(0,k).trim();
 return {n:x.n,url,ad:ad||nameOf(url)||url,ok:okUrl(url)}})}
const has=r=>KEYS.concat("dosyalar").some(k=>trim(r,k));
function fileRows(id,r){let L=files(r);if(!L.length)return "";
 return `<ul class="sgList">${L.map(f=>`<li>${f.ok?`<a class="linkBtn" href="${E(f.url)}" target="_blank" rel="noopener noreferrer">${E(f.ad)}</a> <button type="button" class="prAdd sgCopy" data-sgcopy="${E(f.url)}">Bağlantıyı kopyala</button>`:`<span class="prMeter bad">${f.n}. satır: bağlantı http(s):// ya da / ile başlamalı, boşluk içermemeli.</span>`}</li>`).join("")}</ul>`}
function dl(r){let u=trim(r,"gorselUrl");return /^https:/i.test(u)&&IMG.URL_IMG.test(u)?`<a class="linkBtn" href="${E(u)}" download target="_blank" rel="noopener noreferrer">Görseli indir</a>`:""}
const vHint=r=>VIDEO.includes(r.f)?"Video dosyasının bağlantısını buraya girin.":"Video, belge ya da ek dosyaların bağlantısı; her satıra bir tane.";
function inp(id,r,p,label,ph,extra){return `<label class="prF"><span>${E(label)}</span><input class="control" type="text" data-s="${p}" ${q(id)} aria-label="${E(label)}" value="${E(val(r,p))}" placeholder="${E(ph||"")}" autocomplete="off"></label>${extra||""}`}
const wn=(p,r)=>`<small class="prMeter bad" data-sgw="${p}" aria-live="polite">${E(IMG.warn(p,r,true))}</small>`;
function section(id,r){return inp(id,r,"gorselUrl","Görsel bağlantısı","https://ornek.com/gorseller/ornek-gorsel.webp",wn("gorselUrl",r))+
 `<div class="blPrev">${IMG.preview(r)}</div><div class="sgDl">${dl(r)}</div>`+
 inp(id,r,"gorselDosya","Dosya adı","ornek-gorsel.webp",wn("gorselDosya",r))+
 inp(id,r,"gorselAlt","Alternatif metin","Görselde ne olduğunu anlatan kısa cümle",IMG.meter("gorselAlt",val(r,"gorselAlt")))+
 `<div class="blGrid">${inp(id,r,"gorselBaslik","Görsel başlığı (title)")}${inp(id,r,"gorselAltyazi","Görsel altyazısı")}</div>`+
 `<label class="prF"><span>Açıklama metni</span><textarea class="control" rows="3" data-s="gorselAciklama" ${q(id)} aria-label="Açıklama metni">\n${E(val(r,"gorselAciklama"))}</textarea></label>${wn("gorselEksik",r)}`+
 `<label class="prF"><span>Dosyalar (her satıra bir bağlantı; isterseniz “Ad | bağlantı”)</span><textarea class="control" rows="3" data-s="dosyalar" ${q(id)} aria-label="Dosyalar" placeholder="https://ornek.com/videolar/ornek-video.mp4&#10;Sunum dosyası | /belgeler/ornek-sunum.pdf" spellcheck="false">\n${E(val(r,"dosyalar"))}</textarea></label><p class="prHint sgVH">${E(vHint(r))}</p><div class="sgFiles">${fileRows(id,r)}</div>`}
function onPut(id,p,d,r){if(!d)return;
 if(p==="gorselUrl"){let w=d.querySelector(".sgDl");if(w)w.innerHTML=dl(r)}
 if(p==="dosyalar"){let w=d.querySelector(".sgFiles");if(w)w.innerHTML=fileRows(id,r)}
 if(p==="f"){let w=d.querySelector(".sgVH");if(w)w.textContent=vHint(r)}
 if(p==="gorselAlt"){let m=d.querySelector('[data-s="gorselAlt"]'),x=m&&m.closest(".prF").nextElementSibling;if(x&&x.matches(".prMeter")){let t=document.createElement("div");t.innerHTML=IMG.meter("gorselAlt",val(r,"gorselAlt"));x.replaceWith(t.firstChild)}}
 d.querySelectorAll("[data-sgw]").forEach(w=>w.textContent=IMG.warn(w.dataset.sgw,r,true))}
/* önizleme ve dosya adı önerisi bağlantı yazımı bitince (change) */
document.addEventListener("change",e=>{let t=e.target;if(!t.matches||!t.matches('.spBox input[data-s="gorselUrl"]'))return;let box=t.closest(".prRec");if(!box)return;
 let id=JSON.parse(t.dataset.r),r=(window.SP?SP.store():{})[id]||{},x=box.querySelector('[data-s="gorselDosya"]');
 if(x&&!r.gorselDosya&&IMG.URL_IMG.test(t.value.trim())){let n=IMG.fileFrom(t.value);if(n){x.value=n;x.dispatchEvent(new Event("input",{bubbles:true}))}}
 let pv=box.querySelector(".blPrev");if(pv)pv.innerHTML=IMG.preview((window.SP?SP.store():{})[id]||{})},true);
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".spBox [data-sgcopy]");if(!b)return;let u=b.dataset.sgcopy,done=()=>{b.textContent="Kopyalandı"},fail=()=>{window.prompt("Bağlantıyı kopyalayın:",u)};
 (navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(done,fail)},true);
/* içe aktarma: düz anahtarlar, plan biçimi gorsel{} ve dosyalar dizisi */
function imp(x,r){KEYS.forEach(k=>{if(typeof x[k]==="string"&&x[k].trim())r[k]=x[k].trim()});
 let g=x.gorsel&&typeof x.gorsel==="object"&&!Array.isArray(x.gorsel)?x.gorsel:null;
 if(g)SHORT.concat([["gorselDosya","dosya"],["gorselUrl","url"]]).forEach(([k,a])=>{if(!r[k]&&typeof g[a]==="string"&&g[a].trim())r[k]=g[a].trim()});
 let F=x.dosyalar||(g&&g.dosyalar);if(typeof F==="string")F=[F];
 if(Array.isArray(F)){let L=F.map(f=>{if(typeof f==="string")return f.trim();if(f&&typeof f.yol==="string"){let u=f.yol.trim(),ad=String(f.ad||"").replace(/[|\r\n]/g," ").trim();return ad&&ad!==nameOf(u)?ad+" | "+u:u}return ""}).filter(Boolean);if(L.length)r.dosyalar=L.join("\n")}}
function promptLines(){return `\n- gorselDosya (küçük harf, tireli, uzantılı), gorselAlt (125 karakterin altında), gorselBaslik, gorselAltyazi, gorselAciklama (isteğe bağlı); gorselUrl ve dosyalar yazma (gerçek adres bilinmeden uydurulmaz)`}
/* kural: kayıt başına dosya adı + alternatif metin; ayrıntı yazılmaz */
function rule(S){let ids=window.SP?SP.sorted():Object.keys(S),pre=String(mkT("mk_prefix")||"ÖNEK").toUpperCase(),L=[];
 ids.forEach((id,i)=>{let r=S[id];if(!r||!has(r))return;let a=[],F=files(r).filter(f=>f.ok).length;
  if(trim(r,"gorselDosya")||trim(r,"gorselUrl"))a.push(cut(trim(r,"gorselDosya")||"görsel bağlantısı girildi",80));if(trim(r,"gorselAlt"))a.push(`alt “${cut(r.gorselAlt,125)}”`);if(F)a.push(F+" dosya");
  if(a.length)L.push(`${pre}-SM-${String(i+1).padStart(3,"0")}: ${a.join(", ")}`)});
 return L.length?` Görsel / medya: ${L.slice(0,8).join("; ")}${L.length>8?` ve ${L.length-8} paylaşım daha`:""}.`:""}
/* plan dosyası */
function put(o,r,B){let site=String((B.marka||{}).site||"").replace(/\/$/,""),abs=u=>u[0]==="/"&&site&&!site.includes("{{")?site+u:u,
  url=trim(r,"gorselUrl"),F=files(r).filter(f=>f.ok).map(f=>({yol:abs(f.url),ad:f.ad}));
 if(url&&IMG.URL_IMG.test(url)){let g={yol:abs(url)};SHORT.slice(1).forEach(([k,a])=>{let v=trim(r,k);if(v)g[a]=v});if(F.length)g.dosyalar=F;o.gorsel=g;return}
 let n=[o.note];if(F.length)n.push("Dosyalar: "+F.map(f=>f.ad+" — "+f.yol).join("; "));let T=SHORT.slice(1).map(([k,a])=>trim(r,k)?({alt:"alt metin",baslik:"başlık",altyazi:"altyazı",aciklama:"açıklama"}[a])+": "+trim(r,k):"").filter(Boolean);if(T.length)n.push("Görsel — "+T.join("; "));
 n=n.filter(Boolean).join("\n");if(n)o.note=n}
const bad=r=>{let u=trim(r,"gorselUrl");return (u&&!IMG.URL_IMG.test(u))||files(r).some(f=>!f.ok)};
if(typeof mkIssues==="function"){const _mi=mkIssues;mkIssues=function(){let L=_mi.apply(this,arguments);try{if(!window.SP||!shown(FI[FID]))return L;let S=SP.store(),n=Object.keys(S).filter(i=>bad(S[i])).length;
  if(n)L.push(`${n} paylaşımda görsel ya da dosya bağlantısı hatalı biçimde; hatalı bağlantı plan dosyasına aktarılmaz — <button type="button" class="linkBtn" onclick="goToField('ip_social','${FID}')">İçerik Planlama › Sosyal Paylaşımlar</button>.`)}catch(e){console.error("Paylaşım görsel denetimi",e)}return L}}
window.SPG={section,onPut,imp,promptLines,rule,put,texts:r=>TXT.map(k=>val(r,k)).filter(Boolean),files};
})();
