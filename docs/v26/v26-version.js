/* Sürüm ve son güncelleme (2026-12-01, kullanıcı isteği: üst şeritte "versiyon numarası, son güncelleme tarih saat dakikasını yaz").
   Sürüm <title>'daki "vNN"den. Son güncelleme: yayın kopyasında <meta name="cortex-build"> (yayinla.sh kaynak dosyanın
   değişme zamanını yazar, saniye cinsinden epoch), yoksa document.lastModified (yerelde file:// — dosyanın değişme zamanı).
   Türkiye saatiyle gösterilir. Yalnız görünüm; state, kurallar, prompt ve dışa aktarma değişmez. */
(function(){
 var top=document.querySelector("header .top");if(!top||document.getElementById("verInfo"))return;
 /* Sürüm vXX.YY (2026-12-01, kullanıcı isteği): küçük sürüm iki haneye tamamlanır; başlıkta yoksa .00. */
 var V=(function(m){if(!m)return "";var p=m[1].split(".");return p[0]+"."+String(+(p[1]||0)).padStart(2,"0")})(document.title.match(/v(\d+(?:\.\d+)?)/i));
 function when(){
  var m=document.querySelector('meta[name="cortex-build"]'),c=m&&String(m.content||"").trim(),d=null;
  if(c)d=new Date(/^\d+$/.test(c)?+c*1000:c);
  if(!d||isNaN(d)){var l=document.lastModified;d=l?new Date(l):null}
  return d&&!isNaN(d)?d:null;
 }
 function fmt(d,o){try{return d.toLocaleString("tr-TR",Object.assign({timeZone:"Europe/Istanbul",day:"2-digit",month:"2-digit",year:"numeric",hour:"2-digit",minute:"2-digit"},o||{}))}catch(e){return d.toLocaleString("tr-TR")}}
 var d=when(),el=document.createElement("div");
 el.className="verInfo";el.id="verInfo";
 el.innerHTML='<b>Sürüm '+(V?"v"+V:"—")+'</b><span><i>Son güncelleme: </i>'+(d?fmt(d):"bilinmiyor")+'</span>';
 el.title=(V?"Sürüm v"+V:"Sürüm bilinmiyor")+(d?" · Son güncelleme: "+fmt(d,{second:"2-digit"})+" (Türkiye saati)":"");
 var a=top.querySelector(".actions");top.insertBefore(el,a||null);
 var lg=document.querySelector("#modRail .mrLogo");if(lg)lg.title=el.title;
 /* ⋯ menüsü (2026-12-01, kullanıcı isteği: "mobilde ⋯ menüsüne de sürüm bilgisi ekle"): menü her açılışta yeniden
    yazıldığı için altına sürüm satırı gözlemciyle eklenir; tıklanmaz, menünün genişliğini değiştirmez. */
 var mm=document.getElementById("moreMenu");
 function mmVer(){if(!mm||mm.hidden||mm.querySelector(".mmVer"))return;var f=document.createElement("div");f.className="mmVer";f.setAttribute("role","none");f.title=el.title;f.innerHTML=el.innerHTML;mm.appendChild(f)}
 if(mm)new MutationObserver(mmVer).observe(mm,{childList:true,attributes:true,attributeFilter:["hidden"]});
 window.cortexVersion=function(){return {version:V?"v"+V:"",updated:d?d.toISOString():null,text:el.textContent}};
})();
/* Güncel olmayan sürüm uyarısı (2026-12-11, kullanıcı isteği: "kullanıcı cortex.onurkenar.com'da güncel olmayan bir versiyonu
   kullanıyorsa sayfayı Ctrl+Shift+R ile (Mac'te ⌘+Shift+R) yenilemesi uyarısını çıkart").
   yayinla.sh her yayında /cortex-surum.json yazar ({v:"26.39", build:<epoch sn>}; _headers: no-store). Sayfa kendi sürümünü
   <title>'dan, yayın zamanını <meta name="cortex-build">'den bilir; canlıdaki daha yeniyse üstte uyarı çıkar.
   Yalnız yayın kopyasında (meta dolu, http/https) çalışır; yerelde (file://, boş meta) hiçbir istek atılmaz.
   Denetim: açılıştan 3 sn sonra, sekmeye dönülünce (en sık 5 dk'da bir) ve 15 dk'da bir. "Sonra" o sürüm için oturum boyunca gizler.
   "Şimdi yenile" bekleyen proje dosyası yazımını bitirip sayfayı yeniler. Yalnız görünüm; state, kurallar, prompt değişmez. */
(function(){
 var m=document.querySelector('meta[name="cortex-build"]'),own=m&&/^\d+$/.test(String(m.content||"").trim())?+m.content:0;
 if(!own||!/^https?:$/.test(location.protocol))return;
 var tm=document.title.match(/v(\d+(?:\.\d+)?)/i),ownV=tm?tm[1]:"";
 function nv(s){var p=String(s||"").split(".");return [+p[0]||0,+p[1]||0]}
 function cmp(a,b){a=nv(a);b=nv(b);return a[0]-b[0]||a[1]-b[1]}
 function fv(s){var p=nv(s);return "v"+p[0]+"."+String(p[1]).padStart(2,"0")}
 var KEY="cortex-update-dismissed",last=0,box=null,busy=false;
 var mac=/mac|iphone|ipad/i.test((navigator.userAgentData&&navigator.userAgentData.platform)||navigator.platform||navigator.userAgent||"");
 function E(s){return String(s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]})}
 function dismissed(id){try{return sessionStorage.getItem(KEY)===id}catch(e){return false}}
 /* 2026-12-11 (kullanıcı isteği: "uyarıyı pop-up şeklinde çıkart"): ortada açılır pencere, arka plan karartılır.
    Odak "Şimdi yenile"de başlar, Tab iki düğme arasında döner, Escape ve arka plana tıklama "Sonra" sayılır. */
 var prevFocus=null;
 function close(id){if(id){try{sessionStorage.setItem(KEY,id)}catch(e){}}if(box){box.remove();box=null}document.removeEventListener("keydown",onKey,true);if(prevFocus&&prevFocus.focus)try{prevFocus.focus()}catch(e){}prevFocus=null}
 function onKey(e){
  if(!box)return;
  if(e.key==="Escape"){e.preventDefault();e.stopPropagation();box.querySelector(".updLater").click();return}
  if(e.key==="Tab"){var bs=[].slice.call(box.querySelectorAll("button:not([disabled])"));if(!bs.length)return;var i=bs.indexOf(document.activeElement);e.preventDefault();bs[(i+(e.shiftKey?-1:1)+bs.length)%bs.length].focus()}
 }
 /* Yenilikler (2026-12-14, kullanıcı isteği: "güncelleme ile birlikte gelen yenilikleri de bu ekranda göster"):
    cortex-surum.json'daki "yenilikler" (yayinla.sh, yayin/yenilikler.json'dan son 30 sürüm) — açık sürümden yeni,
    canlıdan eski ya da eşit sürümler, en yenisi üstte. Açık sürüm bilinmiyorsa yalnız canlı sürüm. */
 function news(r){
  var L=Array.isArray(r.yenilikler)?r.yenilikler.filter(function(e){
   return e&&e.v&&Array.isArray(e.notlar)&&e.notlar.length&&(!r.v||cmp(e.v,r.v)<=0)&&(ownV?cmp(e.v,ownV)>0:cmp(e.v,r.v||e.v)===0);
  }).sort(function(a,b){return cmp(b.v,a.v)}):[];
  if(!L.length)return "";
  var older=ownV&&r.yenilikler.length&&cmp(r.yenilikler[r.yenilikler.length-1].v,ownV)>0&&!r.yenilikler.some(function(e){return cmp(e.v,ownV)===0});
  function td(t){var m=/^(\d{4})-(\d{2})-(\d{2})$/.exec(t||"");return m?m[3]+"."+m[2]+"."+m[1]:""}
  return '<div class="updNews" tabindex="0" aria-label="Bu güncellemeyle gelen yenilikler"><h3>Yenilikler</h3>'+
   L.map(function(e){
    return '<div class="updVer">'+(L.length>1||td(e.tarih)?'<div class="updVh"><b>'+E(fv(e.v))+'</b>'+(td(e.tarih)?'<span>'+E(td(e.tarih))+'</span>':'')+'</div>':'')+
     '<ul>'+e.notlar.slice(0,12).map(function(n){return '<li>'+E(n)+'</li>'}).join("")+'</ul></div>';
   }).join("")+(older?'<p class="updOlder">Daha eski güncellemeler de var.</p>':'')+'</div>';
 }
 function show(r,id){
  if(dismissed(id)||box)return;
  prevFocus=document.activeElement;
  box=document.createElement("div");box.id="updBox";box.className="updOv";
  var keys=mac?['<kbd>⌘</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd> (Mac)','<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd> (Windows / Linux)']:['<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd> (Windows / Linux)','<kbd>⌘</kbd>+<kbd>Shift</kbd>+<kbd>R</kbd> (Mac)'];
  box.innerHTML='<div class="updDlg" role="alertdialog" aria-modal="true" aria-labelledby="updT" aria-describedby="updD">'+
   '<div class="updIco" aria-hidden="true">↻</div>'+
   '<h2 id="updT">Cortex\'in yeni sürümü yayında'+(r.v?" ("+E(fv(r.v))+")":"")+'</h2>'+
   '<p id="updD">Şu an eski bir sürüm'+(ownV?" ("+E(fv(ownV))+")":"")+' açık. Güncel sürüme geçmek için sayfayı yenileyin. Seçimleriniz kaybolmaz.</p>'+
   news(r)+
   '<div class="updKeys"><div>'+keys[0]+'</div><div>'+keys[1]+'</div></div>'+
   '<div class="updActs"><button type="button" class="updLater" data-v26="view">Sonra</button><button type="button" class="updNow" data-v26="view">Şimdi yenile</button></div></div>';
  document.body.appendChild(box);
  box.querySelector(".updNow").onclick=reloadNow;
  box.querySelector(".updLater").onclick=function(){close(id)};
  box.addEventListener("click",function(e){if(e.target===box)close(id)});
  document.addEventListener("keydown",onKey,true);
  box.querySelector(".updNow").focus();
 }
 async function reloadNow(){
  var b=box&&box.querySelector(".updNow");if(b){b.disabled=true;b.textContent="Yenileniyor…"}
  try{ /* Bekleyen proje dosyası yazımı (500 ms gecikmeli) yarıda kalmasın. */
   if(typeof pfTimer!=="undefined"&&pfTimer&&typeof pfWrite==="function"){clearTimeout(pfTimer);await pfWrite()}
   for(var i=0;i<30&&typeof pfBusy!=="undefined"&&pfBusy;i++)await new Promise(function(r){setTimeout(r,100)});
  }catch(e){}
  location.reload();
 }
 async function check(force){
  var now=Date.now();if(busy||(!force&&now-last<3e5))return;busy=true;last=now;
  try{
   var res=await fetch("/cortex-surum.json?t="+now,{cache:"no-store",credentials:"omit"});
   if(!res.ok)return;var r=await res.json(),b=+r.build||0;
   if(b>own||(r.v&&ownV&&cmp(r.v,ownV)>0))show(r,(r.v||"")+"@"+b);
  }catch(e){}finally{busy=false}
 }
 window.cortexUpdateCheck=function(){return check(true)};
 setTimeout(function(){check(true)},3000);
 setInterval(function(){check(true)},9e5);
 document.addEventListener("visibilitychange",function(){if(document.visibilityState==="visible")check(false)});
})();
