/* Mikrofonla yazma — sesten metne (2026-12-15, kullanıcı isteği: "text metin yazılacak alanlara mikrofon ile dinleme (sesten metne
   çevirme) seçeneği ekle"; kullanıcı kararı: uygulamadaki bütün metin alanlarında). Tarayıcının konuşma tanıma arayüzü
   (Web Speech API: SpeechRecognition / webkitSpeechRecognition), dil tr-TR; dış kütüphane ve bağlantı yok.
   - Tek yüzer düğme (#micBtn, body'de): fare bir metin kutusunun (textarea, metin input'u) üzerine gelince ya da kutu odak alınca
     kutunun sağ üst köşesinde görünür. Salt okunur / devre dışı kutular, arama kutuları (id / sınıf / yer tutucu "ara" /
     "search", role=combobox, aria-autocomplete), üst şerit, sol menü, modül şeridi ve başlatma ekranı hariç; data-nomic ile
     tek tek kapatılabilir. DOM'daki kutulara dokunulmaz (sarmalama yok).
   - Tıklama ya da Alt+M (odak kutudayken) dinlemeyi başlatır / durdurur; Esc durdurur. Ara sonuç balonda (#micTip) soluk görünür;
     kesinleşen metin imlecin bulunduğu yere (odak kutuda değilse sona) eklenir — cümle başında büyük harf (tr), gerekirse boşluk —
     ve kutuya "input" olayı gönderilir (uygulamanın kendi kaydetme yolu çalışır); dinleme bitince bir kez "change" gönderilir.
     Kutu yeniden çizilirse aynı karar içindeki aynı kutu (id ya da sıra) yeniden bulunur; bulunamazsa dinleme durur.
   - Chrome sürekli dinlemeyi sessizlikte kendiliğinden bitirir: kullanıcı durdurmadıkça yeniden başlatılır (en çok 30 kez;
     60 sn hiç ses gelmezse durur). Sayfa gizlenince durur.
   - Proje kilidi: requireProject() — proje başlatılmadan dinleme başlamaz.
   - İlk kullanımda bir kez gizlilik notu (localStorage "web-project-configurator-mic-info"): Chrome / Edge sesi tanıma için
     Google / Microsoft sunucularına gönderir; yalnız düğmeye basınca dinlenir.
   - Desteklemeyen tarayıcıda (Firefox) düğme soluk görünür, tıklayınca açıklama verir.
   - Canlı sitede yayin/public/_headers ve yayin/src/index.js'teki Permissions-Policy microphone=(self) olmalı.
   Yalnız giriş kolaylığı: veri, kural, prompt, kayıt biçimi değişmez. Test kancası window.MIC.
   Kaynak docs/proje-ozu/v26-mic.{js,css} → docs/proje-ozu/ozu_kod.py */
(function(){
if(window.MIC)return;
let SRC=window.SpeechRecognition||window.webkitSpeechRecognition||null;
const INFO="web-project-configurator-mic-info",LANG="tr-TR",IDLE=60000,MAXR=30;
const OK='textarea,input[type="text"],input:not([type])';
const NO='[data-nomic],[readonly],[disabled],[role="combobox"],[aria-autocomplete],.v26OptBar input';
const OUT='header,#sideNavShell,#modRail,.ssWrap,#micTip,#micBtn';
const SRCH=/(^|[^a-z])(search|ara|arama)([^a-z]|$)|search/i;
function ok(el){if(!el||el.nodeType!==1||!el.matches||!el.matches(OK)||el.matches(NO)||el.closest(OUT)||!el.isConnected||el.offsetParent===null)return false;
 if(SRCH.test((el.id||"")+" "+(typeof el.className==="string"?el.className:""))||/^\s*(ara|search)/i.test(el.placeholder||""))return false;return true}
const ICO='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3Z"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M8.5 21h7"/></svg>';
const btn=document.createElement("button");btn.type="button";btn.id="micBtn";btn.hidden=true;btn.dataset.v26="view";btn.innerHTML=ICO;
const tip=document.createElement("div");tip.id="micTip";tip.hidden=true;tip.setAttribute("role","status");tip.setAttribute("aria-live","polite");
document.body.append(btn,tip);
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
let cur=null,tgt=null,key=null,rec=null,want=false,restarts=0,finals=0,heard=0,hideT=0,tipT=0,raf=0,note="";
function label(){let on=!!tgt;btn.classList.toggle("rec",on);btn.classList.toggle("off",!SRC);btn.setAttribute("aria-pressed",on?"true":"false");
 let t=on?"Dinlemeyi durdur (Alt+M ya da Esc)":SRC?"Mikrofonla yaz (Alt+M)":"Mikrofonla yaz — bu tarayıcıda desteklenmiyor";btn.setAttribute("aria-label",t);btn.title=t}
function place(){let el=tgt||cur;if(!el||!el.isConnected||el.offsetParent===null){if(!tgt){btn.hidden=true;tip.hidden=true;cur=null}return}
 let r=el.getBoundingClientRect(),sx=window.scrollX,sy=window.scrollY,s=30;
 btn.style.top=Math.round(r.top+sy-11)+"px";btn.style.left=Math.round(Math.max(sx+4,r.right+sx-s+4))+"px";
 if(!tip.hidden){let w=tip.offsetWidth,vw=document.documentElement.clientWidth;tip.style.top=Math.round(r.bottom+sy+6)+"px";tip.style.left=Math.round(Math.max(sx+12,Math.min(r.right+sx-w,sx+vw-w-12)))+"px"}}
const sched=()=>{if(btn.hidden&&tip.hidden)return;cancelAnimationFrame(raf);raf=requestAnimationFrame(place)};
function show(el){if(!ok(el))return;clearTimeout(hideT);if(tgt&&el!==tgt)return;cur=el;btn.hidden=false;label();place()}
function hide(now){clearTimeout(hideT);const go=()=>{if(tgt)return;if(cur&&cur.isConnected&&document.activeElement===cur)return;if(btn.matches(":hover")||btn===document.activeElement)return;btn.hidden=true;if(!note)tip.hidden=true;cur=null};if(now)go();else hideT=setTimeout(go,300)}
function say(html,sticky){clearTimeout(tipT);tip.innerHTML=html+(sticky?`<button type="button" class="micX" data-v26="view">Kapat</button>`:"");tip.hidden=false;note=sticky?html:"";
 let x=tip.querySelector(".micX");if(x)x.onclick=()=>{note="";tip.hidden=true;if(!tgt)hide(true)};place();if(sticky)tipT=setTimeout(()=>{note="";if(!tgt)tip.hidden=true},12000)}
function infoOnce(){try{if(localStorage.getItem(INFO))return "";localStorage.setItem(INFO,"1")}catch(e){}
 return `<br><span class="micI">Konuşma tanıma tarayıcının hizmetiyle yapılır: Chrome ve Edge sesi tanımak için Google / Microsoft sunucularına gönderir. Yalnız bu düğmeye bastığınızda dinlenir. T.C. kimlik numarası, sağlık bilgisi gibi kişisel verileri sesle girmeyin.</span>`}
let INF="";
function listen(tmp){say(`● Dinleniyor… ${tmp?`<span class="micI">${esc(tmp)}</span>`:"konuşmaya başlayın"}${INF}`,false)}
function keyOf(el){let box=el.closest("[data-field-id]"),L=box?[...box.querySelectorAll(OK)]:[];return {id:el.id||"",fid:box?box.dataset.fieldId:"",i:L.indexOf(el)}}
function alive(){if(tgt&&tgt.isConnected)return tgt;if(!key)return null;let el=key.id?document.getElementById(key.id):null;
 if(!el&&key.fid&&key.i>=0){let box=document.querySelector(`[data-field-id="${CSS.escape(key.fid)}"]`);el=box?[...box.querySelectorAll(OK)][key.i]:null}
 if(el&&ok(el)){tgt=cur=el;return el}return null}
function put(t){let el=alive();if(!el){stop();return}t=String(t||"").trim().replace(/\s+/g," ");if(!t)return;heard=Date.now();
 let v=el.value,s=el.selectionStart,e=el.selectionEnd;if(typeof s!=="number"||document.activeElement!==el)s=e=v.length;
 let a=v.slice(0,s),b=v.slice(e);if(!a.trim()||/[.!?…:]\s*$/.test(a)||/\n\s*$/.test(a))t=t.charAt(0).toLocaleUpperCase("tr")+t.slice(1);
 let pre=a&&!/\s$/.test(a)?" ":"",post=b&&!/^\s/.test(b)?" ":"",ins=pre+t+post;
 if(el.maxLength>0){let room=el.maxLength-(v.length-(e-s));if(ins.length>room)ins=ins.slice(0,Math.max(0,room))}if(!ins)return;
 el.value=a+ins+b;let c=a.length+Math.min(ins.length,pre.length+t.length);try{el.setSelectionRange(c,c)}catch(x){}
 finals++;el.dispatchEvent(new Event("input",{bubbles:true}))}
const ERR={"not-allowed":"Mikrofon izni verilmedi. Adres çubuğundaki kilit ya da mikrofon simgesinden bu siteye mikrofon izni verip yeniden deneyin.",
 "service-not-allowed":"Tarayıcı konuşma tanıma hizmetini bu sayfada kullandırmıyor (ör. dosyadan açılan sayfa ya da kapalı hizmet). Uygulamayı https adresinden açıp yeniden deneyin.",
 "audio-capture":"Mikrofon bulunamadı ya da başka bir uygulama kullanıyor.",
 "network":"Konuşma tanıma hizmetine ulaşılamadı; internet bağlantısını kontrol edin.",
 "language-not-supported":"Türkçe konuşma tanıma bu tarayıcıda desteklenmiyor."};
function start(el){if(tgt)return;if(!ok(el))return;if(typeof requireProject==="function"&&!requireProject())return;
 cur=el;btn.hidden=false;label();
 if(!SRC){say("Bu tarayıcı sesten yazıya çevirmeyi desteklemiyor. Chrome, Edge ya da Safari'nin güncel sürümünü kullanın (Firefox'ta yok).",true);return}
 let r;try{r=new SRC()}catch(x){say("Konuşma tanıma başlatılamadı.",true);return}
 tgt=el;key=keyOf(el);rec=r;want=true;restarts=0;finals=0;heard=Date.now();INF=infoOnce();note="";
 r.lang=LANG;r.continuous=true;r.interimResults=true;r.maxAlternatives=1;
 r.onresult=ev=>{if(rec!==r)return;let fin="",tmp="";for(let i=ev.resultIndex;i<ev.results.length;i++){let x=ev.results[i],t=x[0]&&x[0].transcript||"";if(x.isFinal)fin+=t;else tmp+=t}
  if(fin.trim())put(fin);if(tgt)listen(tmp)};
 r.onerror=ev=>{if(rec!==r)return;let k=ev&&ev.error;if(k==="no-speech"||k==="aborted")return;want=false;say(esc(ERR[k]||("Konuşma tanıma durdu ("+(k||"bilinmeyen hata")+").")),true)};
 r.onend=()=>{if(rec!==r)return;if(want&&restarts<MAXR&&alive()&&Date.now()-heard<IDLE){restarts++;try{r.start();return}catch(x){}}
  if(want&&Date.now()-heard>=IDLE)say("Bir dakika ses gelmediği için dinleme durdu.",true);finish()};
 try{r.start()}catch(x){rec=null;tgt=null;want=false;label();say("Mikrofon başlatılamadı.",true);return}
 label();listen("");place()}
function finish(){let el=alive();if(el&&finals)el.dispatchEvent(new Event("change",{bubbles:true}));rec=null;tgt=null;key=null;want=false;INF="";label();
 if(!note)tip.hidden=true;hide()}
function stop(){want=false;let r=rec;if(r){try{r.stop();return}catch(e){}}finish()}
btn.addEventListener("mousedown",e=>e.preventDefault());
btn.addEventListener("click",()=>{if(tgt)stop();else start(cur)});
btn.addEventListener("mouseleave",()=>hide());
document.addEventListener("mouseover",e=>{let t=e.target,el=t&&t.closest?t.closest(OK):null;if(el&&ok(el))show(el)},true);
document.addEventListener("mouseout",e=>{if(cur&&e.target===cur&&e.relatedTarget!==btn)hide()},true);
document.addEventListener("focusin",e=>{if(ok(e.target))show(e.target)},true);
document.addEventListener("focusout",e=>{if(e.target===cur)hide()},true);
document.addEventListener("keydown",e=>{if(e.altKey&&!e.ctrlKey&&!e.metaKey&&e.code==="KeyM"){let a=document.activeElement;if(tgt){e.preventDefault();stop()}else if(ok(a)){e.preventDefault();show(a);start(a)}}
 else if(e.key==="Escape"&&tgt){stop()}},true);
window.addEventListener("scroll",sched,{capture:true,passive:true});window.addEventListener("resize",sched);
document.addEventListener("visibilitychange",()=>{if(document.hidden&&tgt)stop()});
label();
window.MIC={start,stop,put,ok,isOn:()=>!!tgt,target:()=>tgt,supported:()=>!!SRC,_sr:C=>{SRC=C;label()}};
})();
