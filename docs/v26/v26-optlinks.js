/* Seçenek kartlarında ve platform kutularında web sitesi bağlantıları (2026-12-10, kullanıcı istekleri: "web sayfa linklerini de ekle
   tıkladığımda yeni sekmede açsın" ve "mecra başlığına tıkladığımda ilgili web sayfasını yeni sekmede açsın").
   1) Seçenek kartı: veride seçenekte isteğe bağlı links:[{name, url}] — metaBox sarmalanır, senaryo / örnek kutusunun altına "name ↗".
   2) Platform kutusu (accounts alanı): satır başlığı (Crunchbase, Instagram …) bağlantı olur. Adres önceliği: satırda url → ACC_URL
      düzeltme tablosu ("alan:satır") → https://<hosts[0]>/; hosts'u olmayan satır (kimlikler, adres, ikon ölçüleri) bağlantısız kalır.
   Yalnız https adresleri çizilir; target=_blank + rel="noopener noreferrer"; data-v26="link" sayesinde V26'nın yakalama dinleyicisi
   tıklamayı karta / kilide iletmez (seçim yapmaz, kilitliyken de açılır). Yalnız görünüm: kural, prompt, kayıt değişmez.
   Kaynak docs/v26/v26-optlinks.{js,css} → docs/v26/secenek_baglanti_ekle.py */
(function(){
const OK=/^https:\/\/[^\s"'<>]+$/i;
const ACC_URL={"mk_accounts:google":"https://www.google.com/business/","oc_eduplatforms:linkedinlearning":"https://www.linkedin.com/learning/",
 "oc_eduplatforms:teachable":"https://teachable.com/","oc_eduplatforms:thinkific":"https://www.thinkific.com/","oc_eduplatforms:kajabi":"https://kajabi.com/","oc_eduplatforms:podia":"https://www.podia.com/"};
const a1=(url,n,cls,txt)=>`<a${cls?` class="${cls}"`:""} href="${E(url)}" target="_blank" rel="noopener noreferrer" data-v26="link" title="${E(n)} — yeni sekmede açılır" aria-label="${E(n)} (yeni sekmede açılır)">${E(txt==null?n:txt)}<span aria-hidden="true">↗</span></a>`;
window.optLinks=function(o){let L=(o&&Array.isArray(o.links)?o.links:[]).filter(l=>l&&l.url&&OK.test(l.url));if(!L.length)return "";
 return `<div class="optLinks">${L.map(l=>a1(l.url,l.name||l.url.replace(/^https:\/\/(www\.)?/i,"").replace(/\/.*$/,""))).join("")}</div>`};
window.accSite=function(f,a){if(!f||!a||a.money)return "";let u=a.url||ACC_URL[f.id+":"+a.k]||(Array.isArray(a.hosts)&&a.hosts[0]?"https://"+a.hosts[0]+"/":"");return OK.test(u)?u:""};
if(typeof metaBox==="function"){const _mb=metaBox;metaBox=function(c,o){let h=_mb(c,o);return c==="optMeta"?h+optLinks(o):h}}
if(typeof accCell==="function"){const _ac=accCell;accCell=function(f,a){let h=_ac.apply(this,arguments),u=accSite(f,a),s=`<span>${E(a&&a.label)}</span>`;
 return u&&h.indexOf(s)>-1?h.replace(s,`<span class="accSiteL">${a1(u,a.label,"accSite",a.label)}</span>`):h}}
})();
