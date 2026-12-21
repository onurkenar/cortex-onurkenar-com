/* Üst şerit tek satırda kalır (2026-12-21). Durum düğmeleri (Yarım kalan, MCP önerileri, Ajan seçilmemiş, Çelişkiler) her birleşimde
   görünüp gizlenebildiği için şerit ölçülür; sığmazsa sığana kadar sırayla daraltılır: uygulama adı 160 px → "MCP önerileri" simge →
   "Ajan seçilmemiş" simge → sürüm satırı görsel olarak gizli → "Çelişkiler" simge ve sayı → düğme araları dar. Sığan şeride dokunmaz; yalnız > 900 px.
   Yeniden ölçüm yalnız şeridin genişliği ya da düğme metinleri değişince. Yalnız görünüm. Kurulum: docs/v26/ust_tarih_ekle.py */
(function(){
 const T=document.querySelector("header .top"),H=document.querySelector("header .head"),A=T&&T.querySelector(".actions"),V=document.getElementById("verInfo");
 if(!T||!H||!A||typeof ResizeObserver==="undefined")return;
 const LV=["utAd","utMcp","utAjan","utSurum","utCel","utAra"],mq=matchMedia("(min-width:901px)");let key="",w=0;
 function fits(){let t=T.getBoundingClientRect(),a=A.getBoundingClientRect();
  if(a.right>t.right+1||a.left<t.left-1||A.scrollWidth>A.clientWidth+1)return false;
  let v=null;
  for(const e of T.children){if(e===A||e.classList.contains("progress")||getComputedStyle(e).position==="absolute")continue;if(e===V)v=V;
   let q=e.getBoundingClientRect();if(q.height&&(q.bottom<=a.top+1||q.top>=a.bottom-1))return false}
  return !v||v.clientWidth>=v.querySelector("b").offsetWidth}
 function run(){let on=mq.matches,k=on+"|"+w+"|"+[...A.children].map(e=>e.hidden?"":e.textContent).join("|");if(k===key)return;key=k;
  T.classList.remove(...LV);if(!on)return;for(const c of LV){if(fits())return;T.classList.add(c)}}
 new ResizeObserver(es=>{w=Math.round(es[es.length-1].contentRect.width);run()}).observe(H);
 new MutationObserver(run).observe(A,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:["hidden"]});
 if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{key="";run()});
})();
