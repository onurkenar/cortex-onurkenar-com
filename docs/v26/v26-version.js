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
 el.innerHTML='<b>Sürüm '+(V?"v"+V:"—")+'</b><span>Son güncelleme: '+(d?fmt(d):"bilinmiyor")+'</span>';
 el.title=(V?"Sürüm v"+V:"Sürüm bilinmiyor")+(d?" · Son güncelleme: "+fmt(d,{second:"2-digit"})+" (Türkiye saati)":"");
 var a=top.querySelector(".actions");top.insertBefore(el,a||null);
 /* ⋯ menüsü (2026-12-01, kullanıcı isteği: "mobilde ⋯ menüsüne de sürüm bilgisi ekle"): menü her açılışta yeniden
    yazıldığı için altına sürüm satırı gözlemciyle eklenir; tıklanmaz, menünün genişliğini değiştirmez. */
 var mm=document.getElementById("moreMenu");
 function mmVer(){if(!mm||mm.hidden||mm.querySelector(".mmVer"))return;var f=document.createElement("div");f.className="mmVer";f.setAttribute("role","none");f.title=el.title;f.innerHTML=el.innerHTML;mm.appendChild(f)}
 if(mm)new MutationObserver(mmVer).observe(mm,{childList:true,attributes:true,attributeFilter:["hidden"]});
 window.cortexVersion=function(){return {version:V?"v"+V:"",updated:d?d.toISOString():null,text:el.textContent}};
})();
