/* Satır tablosu formları (2026-12-23, kullanıcı onayı — Tasarım Tipografi Tablosu'ndaki seçimli formun devamı): Tasarım Teslim
   Standardı › Özel Ölçü Tablosu (mk_sizes_custom, "Platform | ölçü | güvenli alan") ve Özel Adlandırma Şablonu
   (mk_file_naming_custom, "İçerik türü | kalıp") satır satır seçimli formla düzenlenir.
   - Değer yine düz metindir (alan tipi textarea, state biçimi aynı). Form metni okur (parse), her satırı ve hücreyi özgün metniyle
     tutar; yalnız değiştirilen satır yeniden yazılır. Dokunulmayan kayıt bayt bayt aynı kalır: kural ({value}), Claude promptu,
     JSON / proje dosyası ve Rapor çıktıları değişmez, veri taşıma yoktur.
   - Satır: alan başına sütun sayısı kadar hücre (sütun sayısı tutmayan satır, " | " içermeyen satır "Tanınmayan satırlar"
     kutusunda yerinde korunur); isteğe bağlı sütun başlığı satırı ("Platform | Ölçü | Güvenli alan") korunur.
   - Hücre: hazır listeden seçim + "Özel …" serbest değer; listede olmayan özgün metin seçili ek seçenek olarak görünür.
     Ölçü tablosunda platform değişince ölçü ve güvenli alan, eski platformun varsayılanıyla aynıysa (ya da boşsa) yeni
     platformun varsayılanına geçer (elle girilen değer korunur).
   - ↑ ↓ ile sıralama (odak taşınan satırda, halka görünür), × ile silme, "+ Satır ekle".
   - Önerilen yapılar yalnız EKLER, mevcut satırı değiştirmez; ilk hücresi (platform / içerik türü) aynı olan satır atlanır ve
     bildirilir. Kaynaklar kararların hazır seçenekleri: Platform Ölçü Tablosu (Sosyal medya kılavuzu, Tek tip brief, Kurumsal
     kimlik tablosu) ve Teslim Dosyası Adlandırma (konu bazlı, brief numaralı, içerik türüne göre, kampanya, video sahne,
     podcast). Değerler o seçeneklerin metinlerinden alınır, markadan bağımsızdır.
   - Hücre seçiminde form yeniden çizilmez (odaktaki liste yerinde kalır); yapısal değişiklikte çizilir. Seçim kutuları sabit
     data-v="rt:<satır>:<sütun>" taşır: v26-tik-sabit tıklanan öğeyi data-v ya da aria-label ile bulur; aria-label satır adı
     değişince güncellendiği ve aynı adlı iki satır olabildiği için yanlış satırı tutup sayfayı kaydırıyordu.
   - "Tabloyu metin olarak düzenle / yapıştır" açılır kutusunda kararın özgün metin kutusu durur (yapıştırma, mikrofon).
   Kurulum docs/v26/satir_tablo_ekle.py (--undo); v26-area-dash'ten önce. DATA'ya dokunmaz. Test kancası window.RT. */
(function(){
if(typeof one!=="function")return;
const esc=s=>typeof E==="function"?E(s):String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const fold=s=>String(s??"").toLocaleLowerCase("tr").replace(/ı/g,"i").replace(/ş/g,"s").replace(/ğ/g,"g").replace(/ü/g,"u").replace(/ö/g,"o").replace(/ç/g,"c").replace(/[×x]/g,"x").replace(/\s+/g," ").trim();
const uniq=a=>[...new Set(a.filter(x=>x!=null&&x!==""))];
/* ---- ölçü tablosu kataloğu (Platform Ölçü Tablosu seçeneklerinin metinlerinden) ---- */
const V9="üst ve alt %10–15 boş",VT="üst ve alt %10–15 boş; alt açıklama ve sağ simge alanı boş",K60="kenarlardan en az 60 px",K80="kenarlardan en az 80 px",NO="—";
const PL=[["Instagram gönderisi (4:5)","1080×1350",K80],["Instagram kare","1080×1080",K80],["Instagram Story / Reels (9:16)","1080×1920","üst ve alt arayüz alanı boş, CTA alt güvenli alanda"],
 ["Facebook gönderisi","1200×1200",K60],["Facebook bağlantı görseli","1200×628",NO],["LinkedIn gönderisi","1200×1200",K60],["LinkedIn etkinlik kapağı","1280×720",NO],["LinkedIn makale kapağı","1920×1080",NO],
 ["LinkedIn video","1080×1920",V9],["X gönderisi","1600×900",K60],["Threads","1080×1350",NO],["TikTok","1080×1920",VT],["YouTube Shorts","1080×1920",V9],["YouTube video","1920×1080",NO],
 ["YouTube kapak","1280×720","metin merkez güvenli alanda"],["YouTube topluluk gönderisi","1080×1080",NO],["Pinterest (2:3)","1000×1500",NO],["Google İşletme Profili","1200×900",K60],
 ["WhatsApp Kanal","1080×1350",NO],["Blog öne çıkan görsel (16:9)","1920×1080","liste kırpmasına karşı merkez güvenli alan"],["Mailing banner","600–800 px genişlik",NO],["SlideShare / sunum (16:9)","1920×1080",NO]];
const PLD=Object.fromEntries(PL.map(x=>[fold(x[0]),x]));
const SIZES=uniq(PL.map(x=>x[1]).concat(["1080×1080","1080×1350","1080×1920","1200×627","1200×628","1200×675","1200×1500","1280×720","1600×900","1920×1080","720×720","1000×1500"])).sort((a,b)=>(parseInt(a)||9e9)-(parseInt(b)||9e9)||a.localeCompare(b));
const SAFE=uniq([NO,"kenarlardan en az 40 px",K60,K80,"kenarlardan en az 100 px","merkez güvenli alan","metin merkez güvenli alanda",V9,VT,"üst ve alt arayüz alanı boş, CTA alt güvenli alanda","liste kırpmasına karşı merkez güvenli alan"]);
const r3=(p,s,a)=>[p,s,a==null?(PLD[fold(p)]||[0,0,NO])[2]:a];
const SZPRE=[
 {id:"social",lab:"Sosyal medya kılavuzu tablosu",rows:[r3("Instagram gönderisi (4:5)","1080×1350",NO),r3("Instagram kare","1080×1080",NO),r3("Facebook bağlantı görseli","1200×628"),r3("Instagram Story / Reels (9:16)","1080×1920",V9),r3("TikTok","1080×1920"),r3("YouTube Shorts","1080×1920"),
  r3("YouTube video","1920×1080"),r3("YouTube kapak","1280×720","en az 640 px genişlik"),r3("LinkedIn gönderisi","1200×627",NO),r3("LinkedIn etkinlik kapağı","1280×720"),r3("LinkedIn makale kapağı","1920×1080"),r3("Pinterest (2:3)","1000×1500"),
  r3("Google İşletme Profili","720×720","en az 250×250"),r3("X gönderisi","1200×675",NO),r3("Threads","1080×1350"),r3("SlideShare / sunum (16:9)","1920×1080")]},
 {id:"brief",lab:"Tek tip brief tablosu",rows:[r3("LinkedIn gönderisi","1080×1350",NO),r3("LinkedIn etkinlik kapağı","1200×627"),r3("LinkedIn video","1080×1920",NO),r3("Instagram gönderisi (4:5)","1080×1350",NO),r3("Instagram Story / Reels (9:16)","1080×1920",NO),
  r3("Facebook gönderisi","1080×1350",NO),r3("X gönderisi","1200×675",NO),r3("Google İşletme Profili","1200×900",NO),r3("WhatsApp Kanal","1080×1350"),r3("YouTube Shorts","1080×1920",NO),r3("YouTube topluluk gönderisi","1080×1080"),
  r3("YouTube video","1920×1080"),r3("Threads","1080×1350"),r3("TikTok","1080×1920",NO),r3("Blog öne çıkan görsel (16:9)","1920×1080"),r3("Mailing banner","600–800 px genişlik")]},
 {id:"brand_kit",lab:"Kurumsal kimlik tablosu (güvenli alanlı)",rows:[r3("Instagram gönderisi (4:5)","1080×1350",K80),r3("Instagram Story / Reels (9:16)","1080×1920"),r3("LinkedIn gönderisi","1200×1200",K60),r3("Facebook gönderisi","1200×1200",K60),
  r3("X gönderisi","1600×900",K60),r3("YouTube kapak","1280×720"),r3("Google İşletme Profili","1200×900",K60)]}];
/* ---- adlandırma kataloğu (Teslim Dosyası Adlandırma seçeneklerinin metinlerinden) ---- */
const GEN="Diğer bütün dosyalar",TP="MARKA_Konu_Platform_Format_YYYYAAGG_v01",PC="MARKA_PODCAST_EPNO_KONU_YYYYAAGG";
const NMPRE=[
 {id:"topic",lab:"Konu bazlı",rows:[[GEN,TP]]},
 {id:"brief_no",lab:"Brief numaralı",rows:[[GEN,"MARKA_BRIEFNO_FORMAT_PLATFORM_YAYINTARIHI_v01"]]},
 {id:"type_based",lab:"İçerik türüne göre",rows:[["Logo","marka_logo_versiyon_tarih"],["Sosyal medya görseli","marka_platform_konu_format_tarih"],["Video","marka_platform_konu_sure_tarih"],["Sunum","marka_konu_sunum_tarih"],
  ["PDF / föy","marka_hizmet_foy_tarih"],["Reklam görseli","marka_platform_reklam_konu_tarih"],["Uzun video final dosyası","marka_konu_platform_sure_v01"],["Altyazı","marka_konu_tr_srt_v01"]]},
 {id:"campaign",lab:"Kampanya bazlı",rows:[["Reklam görseli","MARKA_KAMPANYA_FORMAT_PLATFORM_BOYUT_v01"],["SMS metni","MARKA_KAMPANYA_SMSTURU_TARIH_v01"]]},
 {id:"video_scene",lab:"Video sahne numaralı",rows:[["Video sahnesi","VideoX_BolumY_PartZ_SahneW_V1"],["Video final dosyası","VideoX_Final_DIL_ORAN_V1"],["Altyazı","marka_konu_dil_srt_v01"],[GEN,TP]]},
 {id:"podcast_episode",lab:"Podcast bölüm numaralı",rows:[["Podcast ham kayıt",PC+"_MASTER"],["Podcast yayın dosyası",PC+"_PUBLISH"],["Podcast transkript",PC+"_TRANSCRIPT"],["Podcast altyazı",PC+"_SUBTITLE"],
  ["Podcast kapak",PC+"_COVER_3000x3000"],["Podcast sosyal kesit",PC+"_PLATFORM_CUT01"],[GEN,TP]]}];
const TYPES=uniq(["Sosyal medya görseli","Reklam görseli","Video","Video sahnesi","Video final dosyası","Uzun video final dosyası","Altyazı","Sunum","PDF / föy","Logo","Blog görseli","E-posta görseli","Baskı / afiş","SMS metni",
 "Podcast ham kayıt","Podcast yayın dosyası","Podcast transkript","Podcast altyazı","Podcast kapak","Podcast sosyal kesit",GEN]);
const PATS=uniq([].concat(...NMPRE.map(p=>p.rows.map(r=>r[1]))).concat(["MARKA-PLATFORM-KONU-YYYYAAGG-v01","MARKA-KONU-SUNUM-YYYYAAGG-v01"]));
/* ---- alan yapılandırması ---- */
const CFG={
 mk_sizes_custom:{one:"Satır",cls:"rtSz",hint:"Her satırda platform / format, ölçü ve güvenli alanı seçin. Kayıt yine “Platform | ölçü | güvenli alan” satırlarıdır.",
  head:/^(platform|kanal|format)$/,cols:[{c:"p",lab:"Platform / format",opts:()=>PL.map(x=>x[0]),own:"Özel platform…"},{c:"s",lab:"Ölçü",opts:()=>SIZES,own:"Özel ölçü…",ph:"1080×1350"},{c:"a",lab:"Güvenli alan",opts:()=>SAFE,own:"Özel güvenli alan…"}],
  pre:SZPRE,preT:"Platform Ölçü Tablosu'nun hazır tabloları",def:have=>{let p=PL.find(x=>!have.has(fold(x[0])))||PL[0];return p.slice()}},
 mk_file_naming_custom:{one:"Satır",cls:"rtNm",hint:"Her satırda içerik türünü ve dosya adı kalıbını seçin. Kayıt yine “İçerik türü | kalıp” satırlarıdır.",
  head:/^(icerik turu|tur|icerik)$/,cols:[{c:"t",lab:"İçerik türü",opts:()=>TYPES,own:"Özel içerik türü…"},{c:"k",lab:"Kalıp",opts:()=>PATS,own:"Özel kalıp…",ph:TP}],
  pre:NMPRE,preT:"Teslim Dosyası Adlandırma'nın hazır kalıpları",def:have=>{let t=TYPES.find(x=>!have.has(fold(x)))||GEN;return [t,TP]}}};
const MM={},MSG={};let SEQ=0;
function cls(k,line){let cf=CFG[k],n=cf.cols.length,t=line.trim();if(!t)return {k:"blank",raw:line};
 if(t.includes("|")){let c=t.split("|").map(x=>x.trim());if(c.length===n&&cf.head.test(fold(c[0]).replace(/^orn\. /,"")))return {k:"cols",raw:line};
  if(c.length===n&&c[0])return {k:"row",raw:line,c,id:++SEQ}}
 return {k:"raw",raw:line}}
function parse(k,v){v=String(v??"");return v===""?[]:v.split("\n").map(l=>cls(k,l))}
function build(it){return it.raw!=null?it.raw:it.c.join(" | ")}
function ser(L){if(!L.some(it=>it.k==="row"||it.k==="raw"))return "";return L.map(build).join("\n")}
const rowsOf=k=>MM[k].map((it,i)=>it.k==="row"?i:-1).filter(i=>i>=0);
/* ---- çizim ---- */
function cellHtml(k,it,j,lab){let col=CFG[k].cols[j],raw=it.c[j],L=col.opts(),hit=L.find(x=>x===raw)||L.find(x=>fold(x)===fold(raw)),tk=it.id+":"+col.c;
 let o=(hit?"":`<option value="__raw" selected>${esc(raw||"(boş)")}</option>`)+L.map(x=>`<option value="${esc(x)}"${x===hit?" selected":""}>${esc(x)}</option>`).join("")+`<option value="__own">${esc(col.own)}</option>`;
 return `<select class="rtS rt-${col.c}" data-tk="${tk}" data-v="rt:${tk}" data-k="${k}" data-r="${it.id}" data-j="${j}" aria-label="${esc(lab+" — "+col.lab.toLocaleLowerCase("tr"))}" onchange="RT.ch(this)">${o}</select>`}
function rowHtml(k,it,n,cnt){let name=it.c[0]||"Satır",lab=`${name} satırı`;
 return `<div class="rtRow ${CFG[k].cls}" role="group" aria-label="${esc(lab)}" data-r="${it.id}">`+CFG[k].cols.map((c,j)=>cellHtml(k,it,j,lab)).join("")+
  `<span class="rtAct"><button type="button" class="rtIco" data-tk="${it.id}:up" aria-label="${esc(name)} satırını yukarı taşı" title="Yukarı taşı" onclick="RT.mv('${k}',${it.id},-1)"${n?"":" disabled"}>↑</button>`+
  `<button type="button" class="rtIco" data-tk="${it.id}:dn" aria-label="${esc(name)} satırını aşağı taşı" title="Aşağı taşı" onclick="RT.mv('${k}',${it.id},1)"${n<cnt-1?"":" disabled"}>↓</button>`+
  `<button type="button" class="rtIco rtDel" data-tk="${it.id}:del" aria-label="${esc(name)} satırını sil" title="Satırı sil" onclick="RT.del('${k}',${it.id})">×</button></span></div>`}
function formHtml(k){let cf=CFG[k],M=MM[k],R=rowsOf(k),raw=M.filter(it=>it.k==="raw").map(it=>it.raw);
 return `<div class="rtPre"><span class="rtPreT">Önerilen yapılar <small>(${esc(cf.preT)}; yalnız eksik satırları ekler, mevcut satırları değiştirmez)</small></span><div class="rtPreB">`+
  cf.pre.map(p=>`<button type="button" class="btn rtPb" data-tk="p:${p.id}" onclick="RT.pre('${k}','${p.id}')">${esc(p.lab)}</button>`).join("")+`</div></div>`+
  (R.length?`<div class="rtCols ${cf.cls}" aria-hidden="true">${cf.cols.map(c=>`<span>${esc(c.lab)}</span>`).join("")}<span></span></div>`+R.map((i,n)=>rowHtml(k,M[i],n,R.length)).join(""):`<p class="rtEmpty">Henüz satır yok. Önerilen yapılardan birini ekleyin ya da satır ekleyin.</p>`)+
  `<div class="rtGrpAct"><button type="button" class="rtAdd" data-tk="add" onclick="RT.add('${k}')">+ Satır ekle</button></div>`+
  (raw.length?`<div class="rtRawW"><label class="rtRawL" for="rtRaw-${k}">Tanınmayan satırlar <small>(biçime uymayan metin; olduğu gibi korunur, kurala girer)</small></label><textarea class="control rtRaw" id="rtRaw-${k}" data-tk="raw" rows="${Math.min(8,raw.length+1)}" oninput="RT.raw('${k}',this,0)" onchange="RT.raw('${k}',this,1)">${esc(raw.join("\n"))}</textarea></div>`:"")+
  `<p class="rtMsg" role="status" aria-live="polite">${esc(MSG[k]||"")}</p>`}
function boxHtml(k,ta){MM[k]=parse(k,state[k]);MSG[k]="";ta=ta.replace('<textarea class="control"','<textarea class="control rtText" data-k="'+k+'" rows="6" aria-label="'+esc((FI[k]||{}).label||"")+' — metin"');
 return `<div class="rtBox" data-k="${k}"><p class="rtHint">${esc(CFG[k].hint)}</p><div class="rtForm">${formHtml(k)}</div>`+
  `<details class="rtTxt"><summary>Tabloyu metin olarak düzenle / yapıştır</summary>${ta}<small class="rtHint">Kılavuzdan kopyaladığınız tabloyu buraya yapıştırabilirsiniz; satırlar forma aktarılır.</small></details></div>`}
/* ---- yazma ---- */
const box=k=>document.querySelector('.rtBox[data-k="'+k+'"]');
function sync(k){let v=String(state[k]??"");if(!MM[k]||ser(MM[k])!==v)MM[k]=parse(k,v)}
function draw(k){let b=box(k);if(!b)return;let f=b.querySelector(".rtForm"),a=document.activeElement,tk=a&&b.contains(a)&&a.dataset?a.dataset.tk:null;
 f.innerHTML=formHtml(k);if(tk){let x=f.querySelector('[data-tk="'+CSS.escape(tk)+'"]');if(x&&!x.disabled)x.focus({preventScroll:true})}}
function ruleUp(k){let f=FI[k],el=f&&document.querySelector('.field[data-field-id="'+k+'"]');if(!el)return;let rb=el.querySelector(".rule"),r=rule(f);
 if(rb&&r)rb.innerHTML="<b>BU SEÇİMDEN OLUŞAN KURAL</b>"+(typeof ruleAgText==="function"?ruleAgText(f,r):esc(r));else if(typeof refreshRule==="function")refreshRule(f)}
function commit(k,redraw){let v=ser(MM[k]);if(v)state[k]=v;else delete state[k];if(FI[k]&&typeof faAuto==="function")faAuto(k);save();renderRules();renderProgress();ruleUp(k);
 let b=box(k),t=b&&b.querySelector(".rtText");if(t&&document.activeElement!==t)t.value=v;if(redraw!==false)draw(k)}
function guard(k){if(typeof requireProject==="function"&&!requireProject()){sync(k);draw(k);return false}sync(k);return true}
const ix=(k,id)=>MM[k].findIndex(it=>it.id===id);
function setCell(k,it,j,v){let o=it.c[j];it.c[j]=v;it.raw=null;
 if(k==="mk_sizes_custom"&&j===0){let a=PLD[fold(o)],b=PLD[fold(v)];if(b){for(let q of [1,2])if(!it.c[q]||(a&&it.c[q]===a[q])||it.c[q]===NO&&q===2)it.c[q]=b[q]}}}
function relabel(k,row,it){let name=it.c[0]||"Satır",lab=name+" satırı";row.setAttribute("aria-label",lab);
 row.querySelectorAll("select[data-j]").forEach(x=>x.setAttribute("aria-label",lab+" — "+CFG[k].cols[+x.dataset.j].lab.toLocaleLowerCase("tr")));
 row.querySelectorAll(".rtIco").forEach(x=>x.setAttribute("aria-label",name+" satırını "+(x.classList.contains("rtDel")?"sil":x.dataset.tk.endsWith(":up")?"yukarı taşı":"aşağı taşı")))}
/* hücre seçiminde satır yerinde güncellenir: değişen hücre dışındaki seçimler (otomatik doldurulan ölçü / güvenli alan) yeniden çizilir */
function patch(k,it,el,j){let row=el.closest(".rtRow");if(!row){draw(k);return}let lab=(it.c[0]||"Satır")+" satırı";
 CFG[k].cols.forEach((c,q)=>{if(q===j)return;let s=row.querySelector('select[data-j="'+q+'"]');if(!s)return;let t=document.createElement("template");t.innerHTML=cellHtml(k,it,q,lab);let n=t.content.firstElementChild;if(s.value!==n.value||s.querySelector('option[value="__raw"]'))s.replaceWith(n)});
 let r=el.querySelector('option[value="__raw"]');if(r&&el.value!=="__raw")r.remove();if(j===0)relabel(k,row,it);let m=box(k)&&box(k).querySelector(".rtMsg");if(m)m.textContent=""}
function ch(el){let k=el.dataset.k;if(!guard(k))return;let id=+el.dataset.r,j=+el.dataset.j,i=ix(k,id);if(i<0){draw(k);return}let it=MM[k][i],v=el.value,col=CFG[k].cols[j];
 if(v==="__raw"){draw(k);return}
 if(v==="__own"){let inp=document.createElement("input");inp.type="text";inp.className="rtIn rt-"+col.c;inp.setAttribute("data-nomic","");inp.dataset.tk=id+":"+col.c+"own";inp.dataset.v="rt:"+inp.dataset.tk;
  inp.setAttribute("aria-label",el.getAttribute("aria-label"));inp.placeholder=col.ph||col.lab;inp.value=it.c[j]||"";
  inp.onkeydown=e=>{if(e.key==="Enter"){e.preventDefault();inp.blur()}else if(e.key==="Escape"){inp.dataset.x="1";draw(k)}};
  inp.onblur=()=>{if(inp.dataset.x||!inp.isConnected)return;own(k,id,j,inp.value)};el.replaceWith(inp);inp.focus();inp.select();return}
 setCell(k,it,j,v);MSG[k]="";commit(k,false);patch(k,it,el,j)}
function own(k,id,j,val){if(!guard(k))return;let i=ix(k,id);if(i<0){draw(k);return}val=String(val).replace(/\|/g,"/").replace(/\s+/g," ").trim();if(val)setCell(k,MM[k][i],j,val);MSG[k]="";commit(k)}
function mv(k,id,d){if(!guard(k))return;let R=rowsOf(k),i=ix(k,id),p=R.indexOf(i),q=R[p+d];if(p<0||q==null)return;let M=MM[k];[M[i],M[q]]=[M[q],M[i]];MSG[k]="";commit(k);
 let b=box(k),x=b&&b.querySelector('[data-tk="'+id+(d<0?":up":":dn")+'"]');if(x&&x.disabled)x=b.querySelector('[data-tk="'+id+(d<0?":dn":":up")+'"]');
 if(x){if(document.activeElement!==x)x.focus({preventScroll:true});x.classList.add("rtFoc");x.addEventListener("blur",()=>x.classList.remove("rtFoc"),{once:true})}}
function del(k,id){if(!guard(k))return;let i=ix(k,id);if(i<0)return;let n=rowsOf(k).indexOf(i),name=MM[k][i].c[0];MM[k].splice(i,1);MSG[k]=`${name} satırı silindi.`;commit(k);
 let b=box(k);if(!b)return;let L=[...b.querySelectorAll(".rtDel")],x=L[Math.min(n,L.length-1)]||b.querySelector(".rtAdd");if(x)x.focus({preventScroll:true})}
function add(k){if(!guard(k))return;let M=MM[k],R=rowsOf(k),have=new Set(R.map(i=>fold(M[i].c[0]))),r={k:"row",raw:null,id:++SEQ,c:CFG[k].def(have)};
 M.splice(R.length?R[R.length-1]+1:M.length,0,r);MSG[k]=`${r.c[0]} satırı eklendi.`;commit(k);let x=box(k)&&box(k).querySelector('[data-tk="'+r.id+':'+CFG[k].cols[0].c+'"]');if(x)x.focus({preventScroll:true})}
function pre(k,pid){if(!guard(k))return;let P=CFG[k].pre.find(p=>p.id===pid);if(!P)return;let M=MM[k],R=rowsOf(k),have=new Set(R.map(i=>fold(M[i].c[0])));
 let A=P.rows.filter(r=>!have.has(fold(r[0]))).map(r=>({k:"row",raw:null,id:++SEQ,c:r.slice()})),skip=P.rows.length-A.length;
 MSG[k]=A.length?`${P.lab}: ${A.length} satır eklendi${skip?`; ${skip} satır zaten vardı, değiştirilmedi`:""}.`:`${P.lab}: bütün satırlar zaten var (${skip}); hiçbir satır değiştirilmedi.`;
 if(!A.length){draw(k);return}M.splice(R.length?R[R.length-1]+1:M.length,0,...A);commit(k)}
function raw(k,el,fin){if(!guard(k))return;let M=MM[k],L=el.value===""?[]:el.value.split("\n"),P=[];M.forEach((it,i)=>{if(it.k==="raw")P.push(i)});
 let n=Math.min(L.length,P.length);for(let q=0;q<n;q++)M[P[q]]={k:"raw",raw:L[q]};
 if(L.length>P.length){let at=P.length?P[P.length-1]+1:M.length;M.splice(at,0,...L.slice(n).map(x=>({k:"raw",raw:x})))}else for(let q=P.length-1;q>=n;q--)M.splice(P[q],1);
 commit(k,false);if(fin){MM[k]=parse(k,state[k]);draw(k)}}
let tT=0;document.addEventListener("input",e=>{let t=e.target;if(!t||!t.classList||!t.classList.contains("rtText"))return;let k=t.dataset.k;clearTimeout(tT);tT=setTimeout(()=>{MM[k]=parse(k,state[k]);draw(k)},250)},false);
const _one=one;one=function(f){let h=_one.apply(this,arguments);if(!f||!CFG[f.id]||f.type!=="textarea"||typeof h!=="string")return h;
 let p='<textarea class="control" placeholder="'+esc(f.placeholder||"")+'"',i=h.indexOf(p),j=i<0?-1:h.indexOf("</textarea>",i);if(i<0||j<0)return h;
 return h.slice(0,i)+boxHtml(f.id,h.slice(i,j+11))+h.slice(j+11)};
window.RT={ch,mv,del,add,pre,raw,parse:(k,v)=>parse(k,v).map(x=>Object.assign({},x)),ser:(k,v)=>ser(parse(k,v)),get MM(){return MM},draw,CFG};
})();
