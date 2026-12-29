/* Etkinlik Kayıtları ek alanları (2026-12-29, kullanıcı isteği): katılım / oturum kaydı bağlantısı ve üç çıkarım (plan
   metinlerindeki [KATILIM BAĞLANTISI], [KAYIT BAĞLANTISI], [3 ÇIKARIM] yer tutucularını doldurur), aktivite başına Yapıldı / Süre /
   Hukuk durumu (akt kaydında ok, sure, hukuk, hnot), aktivite süzgeci, "Tarihi geçti" ve metin–tarih uyarısı, kalan gün durumu.
   Form v26-events.js'tedir; bu blok window.ETX kancalarını sağlar. Plan dosyası: süre isGucu.kayitlar'a, hukuk durumu (modül
   açıkken) hukuk.kayitlar'a aktivite koduyla yazılır (KILAVUZ 18.11 / 18.12); modül kapalıysa aktivitenin notuna.
   Kaynak docs/v26/v26-events-plus.{js,css} → docs/v26/etkinlik_alan_ekle.py */
(function(){
const FID="ip_events_rec";
if(!FI[FID])return;
const F={};/* etkinlik başına süzgeç (kaydedilmez) */
const DRE=/^\d{4}-\d{2}-\d{2}$/,URLRE=/^(https?:\/\/\S+|\/(?!\/)\S*)$/i;
const FAZ={hazirlik:"Hazırlık",duyuru:"Duyuru ve kayıt",hatirlatma:"Hatırlatma",gun:"Etkinlik günü",sonrasi:"Etkinlik sonrası"};
const KAN={ic:"İç iş",eposta:"E-posta",linkedin:"LinkedIn",instagram:"Instagram",facebook:"Facebook",x:"X",whatsapp:"WhatsApp Kanalı",meta:"Meta Ads",google:"Google Ads"};
const HUK={yok:"Gerekli değil",bek:"Beklemede",inc:"İncelemede",uygun:"Uygun",sartli:"Şartlı uygun",duzelt:"Düzeltme gerekli",red:"Uygun değil"};
/* aktivite sırasına göre (0 tabanlı) öneri: A01, A02, A04, A10, A11, A24 */
const HINT={0:"form ve ticari ileti izin kutusu",1:"konuşmacı fotoğrafı onayı",3:"ticari elektronik ileti",9:"reklam metni ve hedefleme",10:"reklam metni",23:"katılımcı verisinin CRM'e aktarımı"};
/* sabit zaman ifadesi: [ifade, etkinlikten kaç gün önce] — A13, A15, A16, A17, A18, A19, A20 */
const SAY={12:["bir hafta",7],14:["son 2 gün",2],15:["yarın",1],16:["yarın",1],17:["yarın",1],18:["bugün",0],19:["30 dakika sonra",0]};
const q=k=>`data-r='${E(JSON.stringify(k))}'`;
const val=(r,p)=>String((r||{})[p]||"");
const lines=s=>String(s||"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
const store=()=>window.ET?ET.store():{};
const akt=(r,aid)=>((r&&r.akt)||{})[aid]||{};
const legalOn=()=>state.mk_legal_on===true||state.mk_flow==="legal";
function today(){if(window.__etToday)return window.__etToday;let n=new Date(),p=x=>String(x).padStart(2,"0");return n.getFullYear()+"-"+p(n.getMonth()+1)+"-"+p(n.getDate())}
const days=(a,b)=>Math.round((Date.parse(b+"T00:00:00Z")-Date.parse(a+"T00:00:00Z"))/864e5);
function mins(v){v=String(v||"").trim();let m,n=0;if(/^\d{1,4}$/.test(v))n=+v;else if((m=v.match(/^(\d{1,2}):([0-5]\d)$/)))n=+m[1]*60+ +m[2];return n>=1&&n<=1440?n:0}
const sureTxt=n=>n>=60?`${Math.floor(n/60)} sa${n%60?" "+n%60+" dk":""}`:`${n} dk`;
const live=(id,r)=>window.ET?ET.acts(id,r).filter(a=>!a.x):[];
const done=(r,a)=>!!akt(r,a.aid).ok;
/* ---- bağlantılar ve çıkarımlar ---- */
function linkWarn(r,p){let v=val(r,p).trim();return v&&!URLRE.test(v)?"Adres http(s):// ya da / ile başlamalı; hatalıyken plan metnindeki yer tutucu olduğu gibi kalır.":""}
function links(id,r){const inp=(p,label,ph)=>`<div><label class="prF"><span>${label}</span><input class="control" type="text" inputmode="url" data-m="${p}" ${q(id)} aria-label="${label}" value="${E(val(r,p))}" placeholder="${ph}" autocomplete="off"></label><small class="prMeter bad etLW" data-w="${p}" aria-live="polite">${E(linkWarn(r,p))}</small></div>`;
 return `<div class="blGrid">${inp("katilim","Katılım bağlantısı","https://…")}${inp("kayit","Oturum kaydı bağlantısı (etkinlikten sonra)","https://… ya da /yol/")}</div><label class="prF"><span>Üç ana çıkarım (her satıra bir çıkarım)</span><textarea class="control" rows="3" data-m="cikarim" ${q(id)} aria-label="Üç ana çıkarım" placeholder="Birinci çıkarım\nİkinci çıkarım\nÜçüncü çıkarım">${E(val(r,"cikarim"))}</textarea></label><p class="prHint">Dolu olan alan, plan dosyasındaki aktivite metinlerinde [KATILIM BAĞLANTISI], [KAYIT BAĞLANTISI] ve [3 ÇIKARIM] yerine yazılır; boş olan yer tutucu olarak kalır.</p>`}
/* ---- aktivite satırı ---- */
function flags(r,a){let o=akt(r,a.aid),out=[];
 if(!o.ok&&a.d<today())out.push(`<span class="etBadge late">Tarihi geçti</span>`);
 let s=SAY[a.i];if(s&&DRE.test(a.d)&&DRE.test(r.d||"")){let n=days(a.d,r.d);if(n!==s[1])out.push(`<span class="etBadge warn">Metin “${s[0]}” diyor ama tarih ${n===0?"etkinlik günü":"etkinlikten "+Math.abs(n)+" gün "+(n>0?"önce":"sonra")}</span>`)}
 if(HINT[a.i]&&!o.hukuk)out.push(`<span class="etBadge hint">Hukuk incelemesi önerilir: ${HINT[a.i]}</span>`);
 return `<span class="etFlags">${out.join("")}</span>`}
function prog(id,r,a){let o=akt(r,a.aid),k=q([id,a.aid]),sv=String(o.sure||"");
 return `<div class="etPr"><label class="blChk"><input type="checkbox" data-a="ok" ${k}${o.ok?" checked":""} aria-label="${E(a.baslik+" — yapıldı")}"> Yapıldı</label>`+
  `<input class="control etSure" type="text" data-a="sure" ${k} value="${E(sv)}" aria-label="${E(a.baslik+" — süre (dakika ya da sa:dk)")}" placeholder="Süre: 45 / 1:30" title="Dakika (45) ya da sa:dk (1:30), en çok 1440 dakika" autocomplete="off">`+
  `<select class="control" data-native data-a="hukuk" ${k} aria-label="${E(a.baslik+" — hukuk durumu")}"><option value="">Hukuk: seçin</option>${Object.entries(HUK).map(([v,t])=>`<option value="${v}"${o.hukuk===v?" selected":""}>${t}</option>`).join("")}</select>`+
  `<input class="control etHn" type="text" data-a="hnot" ${k} value="${E(o.hnot||"")}" aria-label="${E(a.baslik+" — hukuk notu")}" placeholder="Hukuk notu" autocomplete="off"></div>`}
function valid(t,v){if(t.dataset.a!=="sure")return true;let ok=!v||!!mins(v);t.setAttribute("aria-invalid",ok?"false":"true");return ok}
/* ---- süzgeç ---- */
const flt=id=>F[id]||(F[id]={faz:"",kanal:"",dur:"",q:""});
function match(id,r,a){let f=flt(id),o=akt(r,a.aid);if(f.faz&&a.faz!==f.faz)return false;if(f.kanal&&a.kanal!==f.kanal)return false;if(f.dur==="bek"&&o.ok)return false;if(f.dur==="ok"&&!o.ok)return false;
 let s=norm(f.q||"").trim();return !s||norm([a.aid,a.baslik,a.tur,a.sorumlu,KAN[a.kanal]||a.kanal].join(" ")).includes(s)}
function total(r,A){let n=0,c=0;A.forEach(a=>{let m=mins(akt(r,a.aid).sure);if(m){n+=m;c++}});return n?`Toplam süre: ${sureTxt(n)} (${c} aktivite)`:""}
const shownTxt=(id,r,A)=>{let n=A.filter(a=>match(id,r,a)).length;return n===A.length?"":`${n} / ${A.length} aktivite gösteriliyor`};
function bar(id,r,A){let f=flt(id),sel=(k,label,opts)=>`<select class="control" data-native data-etf="${k}" ${q(id)} aria-label="${label}"><option value="">${label}: tümü</option>${opts.map(([v,t])=>`<option value="${v}"${f[k]===v?" selected":""}>${E(t)}</option>`).join("")}</select>`,
  faz=Object.entries(FAZ).filter(([v])=>A.some(a=>a.faz===v)),kan=Object.entries(KAN).filter(([v])=>A.some(a=>a.kanal===v));
 return `<div class="etFilt">${sel("faz","Aşama",faz)}${sel("kanal","Kanal",kan)}${sel("dur","Durum",[["bek","Bekleyen"],["ok","Yapılan"]])}<input class="control" type="search" data-etf="q" ${q(id)} value="${E(f.q)}" placeholder="Aktivite ara" aria-label="Aktivite ara"></div><p class="prHint"><span class="etTot">${E(total(r,A))}</span> <span class="etShown" aria-live="polite">${E(shownTxt(id,r,A))}</span></p>`}
function apply(box,id){let r=store()[id];if(!r)return;let A=live(id,r),M=new Map(A.map(a=>[a.aid,a]));
 box.querySelectorAll(".etAL>li.etA[data-aid]").forEach(li=>{let a=M.get(li.dataset.aid);if(a)li.hidden=!match(id,r,a)});
 let s=box.querySelector(".etShown");if(s)s.textContent=shownTxt(id,r,A)}
["input","change"].forEach(ev=>document.addEventListener(ev,e=>{let t=e.target;if(!t.closest||!t.dataset.etf||!t.closest(".etBox"))return;let id=JSON.parse(t.dataset.r);flt(id)[t.dataset.etf]=t.value;let box=t.closest(".prBody");if(box)apply(box,id)},true));
/* ---- başlık ve yerinde güncelleme ---- */
function head(id,r){if(!DRE.test(r.d||""))return "";let n=days(today(),r.d),A=live(id,r),y=A.filter(a=>done(r,a)).length;
 return `<span class="etBadge ${n>0?"plan":n===0?"late":"past"}">${n>0?"Planlandı · "+n+" gün":n===0?"Bugün":"Tamamlandı"}</span>${A.length?`<span class="etBadge ${y===A.length?"ok":"plan"}">${y}/${A.length} yapıldı</span>`:""}`}
function onAct(id,aid){let r=store()[id],li=document.querySelector(`.etA[data-aid="${CSS.escape(aid)}"]`);if(!r||!li)return;let A=live(id,r),a=A.find(x=>x.aid===aid);if(!a)return;
 let fl=li.querySelector(".etFlags");if(fl)fl.outerHTML=flags(r,a);
 let box=li.closest(".prBody"),t=box&&box.querySelector(".etTot");if(t)t.textContent=total(r,A);
 let d=li.closest(".prRec"),h=d&&d.querySelector(":scope>summary"),H=document.createElement("div");H.innerHTML=head(id,r);
 if(h){let old=[...h.querySelectorAll(".etBadge")],nw=[...H.children];if(old.length===nw.length)old.forEach((x,i)=>{x.className=nw[i].className;x.textContent=nw[i].textContent})}}
function onPut(id,p,d){let r=store()[id]||{};if(p==="katilim"||p==="kayit"){let w=d.querySelector(`.etLW[data-w="${p}"]`);if(w)w.textContent=linkWarn(r,p)}}
/* ---- kural ---- */
function rule(S,ids){let n=0,y=0,m=0,h={},links=0;ids.forEach(id=>{let r=S[id];live(id,r).forEach(a=>{let o=akt(r,a.aid);n++;if(o.ok)y++;m+=mins(o.sure);if(HUK[o.hukuk])h[o.hukuk]=(h[o.hukuk]||0)+1});if(["katilim","kayit","cikarim"].some(k=>val(r,k).trim()))links++});
 let out=[];if(y)out.push(`${y}/${n} aktivite yapıldı`);if(m)out.push(`kaydedilen iş süresi ${sureTxt(m)}`);let H=Object.entries(HUK).filter(([k])=>h[k]).map(([k,t])=>t.toLocaleLowerCase("tr")+" "+h[k]);if(H.length)out.push(`aktivite hukuk durumu: ${H.join(", ")}`);if(links)out.push(`${links} etkinlikte katılım / kayıt bağlantısı ya da çıkarım girildi`);
 return out.length?" "+out.join("; ").replace(/^./,c=>c.toLocaleUpperCase("tr"))+".":""}
/* ---- plan dosyası ---- */
function reps(r,site){let o=[],url=p=>{let v=val(r,p).trim();if(!v||!URLRE.test(v))return "";return v[0]==="/"?(site?site+v:""):v},C=lines(r.cikarim);
 let k=url("katilim"),o2=url("kayit");if(k)o.push(["[KATILIM BAĞLANTISI]",k]);if(o2)o.push(["[KAYIT BAĞLANTISI]",o2]);if(C.length)o.push(["[3 ÇIKARIM]",C.length>1?"\n"+C.map((x,i)=>`${i+1}) ${x}`).join("\n"):C[0]]);return o}
function sub(v,R){if(typeof v==="string"){R.forEach(([a,b])=>v=v.split(a).join(b));return v}if(Array.isArray(v))return v.map(x=>sub(x,R));return v}
/* başka kanalın aktivitesindeki WhatsApp metni (A20): şablon {link}'i aktivitenin kanalıyla (linkedin) kurar; bağlantı burada
   şablonun etUrl biçimiyle, WhatsApp kaynağıyla yazılır (2026-12-29, kullanıcı isteği). Şablon planı değişmez. */
function waLink(B,e,a){if(a.kanal==="whatsapp"||!a.alanlar)return;let c=(((B.etkinlikler||{}).kanallar)||[]).find(x=>x.k==="whatsapp")||{kaynak:"whatsapp",ortam:"social"},u=String((B.marka||{}).site||"").replace(/\/$/,"")+e.yol;
 u+=(u.includes("?")?"&":"?")+"utm_source="+c.kaynak+"&utm_medium="+c.ortam+"&utm_campaign="+(e.utm||("etkinlik-"+e.id.toLowerCase()))+"&utm_content="+String(a.id).toLowerCase();
 a.alanlar=a.alanlar.map(x=>/^WhatsApp/.test(x[0])?[x[0],String(x[1]).split("{link}").join(u)].concat(x.slice(2)):x)}
function plan(B,L){let S=store(),site=String((B.marka||{}).site||"").replace(/\/$/,""),ig=[];if(site.includes("{{"))site="";
 L.forEach(e=>{let r=S[e.id];if(!r)return;let R=reps(r,site);
  (e.aktiviteler||[]).forEach(a=>{let o=akt(r,a.id),note=[];waLink(B,e,a);
   if(R.length){["alanlar","maddeler"].forEach(k=>{if(a[k])a[k]=sub(a[k],R)});if(a.not&&R.some(x=>a.not.includes(x[0])))delete a.not}
   if(a.not)note.push(a.not);
   if(o.ok)note.push("Yapıldı olarak işaretlendi.");
   let m=mins(o.sure);if(m){if(B.isGucu)ig.push({id:"ig-"+a.id.toLowerCase(),tur:"etkinlik",ref:a.id,d:a.d,dk:m,kisi:a.sorumlu||"",not:"Etkinlik aktivite planından"});else note.push(`Süre: ${sureTxt(m)}.`)}
   if(!legalOn()&&HUK[o.hukuk])note.push(`Hukuk durumu: ${HUK[o.hukuk].toLocaleLowerCase("tr")}${o.hnot?" — "+o.hnot:""}.`);
   if(note.length)a.not=note.join("\n")})});
 if(ig.length)B.isGucu.kayitlar=(Array.isArray(B.isGucu.kayitlar)?B.isGucu.kayitlar:[]).concat(ig)}
/* ---- hukuk inceleme listesi: durumu girilen aktiviteler ---- */
function legalItems(){let S=store(),out=[];Object.keys(S).forEach(id=>{let r=S[id];live(id,r).forEach(a=>{let o=akt(r,a.aid);if(!o.hukuk||o.hukuk==="yok"||!HUK[o.hukuk])return;
  let ek=a.ek||{},tx=[r.ad,a.baslik].concat((ek.alanlar||[]).map(x=>x[1]),ek.maddeler||[]).filter(Boolean).join("\n").split("{ad}").join(r.ad||"").split("{kisaAd}").join(r.kisaAd||r.ad||"").split("{ucret}").join(r.ucret||"").split("{format}").join(r.format||"");
  out.push({tur:"etkinlik",ref:a.aid,d:a.d,ad:`${r.ad||id} · ${a.baslik}`,tx,hk:o.hukuk,hkl:HUK[o.hukuk],hkn:o.hnot||""})})});return out}
window.ETX={links,flags,prog,valid,match,bar,head,onAct,onPut,rule,plan,legalItems,mins,label:k=>HUK[k]||k};
})();
