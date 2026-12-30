/* İçerik Kategorileri satır düzenleyicisi (2026-12-15, kullanıcı isteği: "3.2.1.5 içerik kategorilerini bölümlere ayır").
   KC_F'deki metin kararı (mk_categories) textarea yerine satır satır çizilir: kategori adı, kod (3 büyük Latin harfi; boşsa
   addan önerilen kod yer tutucuda görünür — plan dosyası da boş kodda aynı kodu üretir), tür (Standart / Seri içerik /
   Satış mesajı yok / Seri + satış mesajı yok) + sil; altta "+ Kategori ekle". Değer yine metindir, her kategori bir satır:
   "Ad | KOD | seri" (boş sondaki parçalar yazılmaz, girilen "|" → "/") — kural, prompt, JSON, plan dosyası (mkCols) ve 13.3 / 13.4
   kategori seçenekleri (v26-blog.js cats()) değişmeden çalışır. Okurken 3. ve sonraki parçalar türü verir; tanınmayan metin
   kullanıcı türü değiştirmedikçe olduğu gibi yazılır (kayıp yok). Adı boş satır kayda girmez, oturum boyunca KC_DRAFT'ta durur.
   Uyarılar (yumuşak, değer yine kaydedilir): kod 3 büyük Latin harfi değil, kod ya da ad başka satırla aynı.
   Kaynak docs/v26/v26-cats.js → docs/v26/kategori_satir_ekle.py */
const KC_F={mk_categories:1},KC_DRAFT={},
 KC_T=[["","Standart"],["seri","Seri içerik"],["satışsız","Satış mesajı yok"],["seri satışsız","Seri + satış mesajı yok"]];
(f=>{if(!f)return;f.placeholder="";
 f.explanation="İçeriklerin gruplanacağı kategoriler; her kategori ayrı satırda: adı, 3 harfli kodu ve türü. Kod içerik kimliğinin öneki olur (ör. HZM-03); süzgeçler ve raporlar kategoriye göre çalışır. Tür “Seri içerik” kategoriyi seri olarak işaretler, “Satış mesajı yok” o kategoride satış mesajı kullanılmayacağını söyler.";
 f.example="Bir işletme üç satır girer: “Hizmetler” (HIZ), “Nasıl Yapılır” (NAS) ve türü “Satış mesajı yok” olan “Müşteri Hikâyeleri” (MHK); Hizmetler kategorisindeki üçüncü paylaşımın kimliği HIZ-03 olur."})(FI.mk_categories);
function kcClean(s){return String(s??"").replace(/[\r\n]+/g," ").replace(/\|/g,"/").trim()}
function kcFlag(t){let n=norm(t||"");return (n.includes("seri")?"seri":"")+(n.includes("satis")?(n.includes("seri")?" ":"")+"satışsız":"")}
function kcParse(v){return String(v??"").split(/\r?\n/).map(x=>x.trim()).filter(Boolean).map(x=>{let p=x.split("|").map(s=>s.trim()),raw=p.slice(2).filter(Boolean).join(" | ");return {name:p[0]||"",code:p[1]||"",flag:kcFlag(raw),raw}})}
function kcLine(w){let name=kcClean(w.name),code=kcClean(w.code),t=w.raw&&kcFlag(w.raw)===w.flag?w.raw:(w.flag||"");if(!name)return "";
 return t?name+" | "+code+" | "+t:code?name+" | "+code:name}
function kcSer(L){return L.map(kcLine).filter(Boolean).join("\n")}
function kcRows(f){let L=kcParse(state[f.id]),d=KC_DRAFT[f.id];if(d&&kcSer(d)===kcSer(L))L=d;return L.length?L:[{name:"",code:"",flag:"",raw:""}]}
function kcSug(name){return norm(name||"").replace(/[^a-z0-9]/g,"").toUpperCase().slice(0,3)}
function kcWarn(L,i){let w=L[i],c=String(w.code||"").trim(),o=[];if(!kcClean(w.name)&&!c)return "";
 if(c&&!/^[A-Z]{3}$/.test(c))o.push("Kod 3 büyük Latin harfi olmalı (Türkçe karakter ve rakam yok; örnek HZM).");
 let code=c||kcSug(w.name);if(code&&L.some((x,j)=>j!==i&&kcClean(x.name)&&(String(x.code||"").trim()||kcSug(x.name))===code))o.push("Bu kod başka bir kategoride de var; kodlar benzersiz olmalı.");
 let n=norm(kcClean(w.name));if(n&&L.some((x,j)=>j!==i&&norm(kcClean(x.name))===n))o.push("Bu ad başka bir satırda da var.");
 if(!c&&kcClean(w.name)&&kcSug(w.name))o.push("Kod boş: dışa aktarımda "+kcSug(w.name)+" kullanılır.");return o.join(" ")}
function kcRowHtml(f,w,i,L){let n=i+1,q=E(JSON.stringify(f.id)),wr=kcWarn(L,i),bad=!!w.code&&!/^[A-Z]{3}$/.test(String(w.code).trim()),
 sel=KC_T.map(([v,l])=>`<option value="${E(v)}"${v===w.flag?" selected":""}>${E(l)}</option>`).join("");
 return `<div class="kcRow" role="group" aria-label="Kategori ${n}" data-ok="${E(norm(kcClean(w.name)))}">`+
  `<label class="kcCell kcCN"><span class="kcL" aria-hidden="true">Kategori adı</span><input class="control kcName" type="text" autocomplete="off" aria-label="Kategori ${n}: ad" placeholder="${E(i?"Kategori adı":"Örn. Hizmetler")}" value="${E(w.name)}" oninput="kcIn(${q},this)"></label>`+
  `<label class="kcCell kcCC"><span class="kcL" aria-hidden="true">Kod</span><input class="control kcCode" type="text" autocomplete="off" spellcheck="false" maxlength="5" aria-label="Kategori ${n}: kod" placeholder="${E(kcSug(w.name)||(i?"KOD":"HZM"))}" value="${E(w.code)}" aria-invalid="${bad}" oninput="kcIn(${q},this)"></label>`+
  `<label class="kcCell kcCT"><span class="kcL" aria-hidden="true">Tür</span><select class="control kcType" data-native aria-label="Kategori ${n}: tür" onchange="kcIn(${q},this)">${sel}</select></label>`+
  `<button type="button" class="kcDel" aria-label="Kategori ${n} satırını sil" title="Satırı sil" onclick="kcDel(${q},this)">×</button>`+
  `<small class="kcWarn" aria-live="polite"${wr?"":" hidden"}>${E(wr)}</small></div>`}
function kcInput(f){let q=E(JSON.stringify(f.id)),L=kcRows(f);
 return `<div class="kcBox"><div class="kcHead" aria-hidden="true"><span>Kategori adı</span><span>Kod</span><span>Tür</span><span></span></div><div class="kcList">${L.map((w,i)=>kcRowHtml(f,w,i,L)).join("")}</div><button type="button" class="kcAdd" onclick="kcAdd(${q})">+ Kategori ekle</button></div>`}
function kcBox(id){return document.querySelector('.field[data-field-id="'+id+'"] .kcBox')}
function kcRead(id,b){let old=KC_DRAFT[id]||kcParse(state[id]);return [...b.querySelectorAll(".kcRow")].map((r,i)=>({name:r.querySelector(".kcName").value,code:r.querySelector(".kcCode").value,flag:r.querySelector(".kcType").value,raw:(old[i]&&old[i].raw)||""}))}
function kcWarnAll(b,L){[...b.querySelectorAll(".kcRow")].forEach((r,i)=>{let w=r.querySelector(".kcWarn"),t=kcWarn(L,i),c=r.querySelector(".kcCode"),v=c.value.trim();
 if(w){w.textContent=t;w.hidden=!t}c.setAttribute("aria-invalid",String(!!v&&!/^[A-Z]{3}$/.test(v)));c.placeholder=kcSug(r.querySelector(".kcName").value)||(i?"KOD":"HZM")})}
function kcRule(f){let el=document.querySelector('.field[data-field-id="'+f.id+'"]');if(!el)return;let rb=el.querySelector(".rule"),r=rule(f);
 if(rb&&r)rb.innerHTML="<b>BU SEÇİMDEN OLUŞAN KURAL</b>"+(typeof ruleAgText==="function"?ruleAgText(f,r):E(r));else if(typeof refreshRule==="function")refreshRule(f)}
function kcSave(id,b){if(typeof kcRenameScan==="function")kcRenameScan(b);let L=kcRead(id,b),v=kcSer(L);KC_DRAFT[id]=L;if(v)state[id]=v;else delete state[id];faAuto(id);save();renderRules();renderProgress();kcWarnAll(b,L);kcRule(FI[id]);if(typeof kcSync==="function")kcSync()}
function kcIn(id,el){if(!requireProject()){refreshField(id);return}
 if(el.classList.contains("kcCode")){let u=el.value.toUpperCase();if(u!==el.value){let p=el.selectionStart;el.value=u;try{el.setSelectionRange(p,p)}catch(e){}}}
 kcSave(id,el.closest(".kcBox"))}
function kcAdd(id){if(!requireProject())return;let b=kcBox(id);if(!b)return;let l=b.querySelector(".kcList"),n=l.children.length,t=document.createElement("template"),w={name:"",code:"",flag:"",raw:""};
 t.innerHTML=kcRowHtml(FI[id],w,n,kcRead(id,b).concat([w]));l.appendChild(t.content.firstElementChild);KC_DRAFT[id]=kcRead(id,b);l.lastElementChild.querySelector(".kcName").focus()}
function kcDel(id,btn){if(!requireProject())return;let b=btn.closest(".kcBox"),r=btn.closest(".kcRow"),rows=[...b.querySelectorAll(".kcRow")],i=rows.indexOf(r),L=kcRead(id,b);
 L.splice(i,1);if(!L.length)L.push({name:"",code:"",flag:"",raw:""});KC_DRAFT[id]=L;let v=kcSer(L);if(v)state[id]=v;else delete state[id];faAuto(id);save();renderRules();renderProgress();refreshField(id);if(typeof kcSync==="function")kcSync();
 let nb=kcBox(id);if(nb){let R=nb.querySelectorAll(".kcRow"),t=R[Math.min(i,R.length-1)];(t?t.querySelector(".kcName"):nb.querySelector(".kcAdd")).focus()}}
/* Seri İçerik ↔ İçerik Kategorileri bağlantısı (2026-12-15, kullanıcı isteği: "Seri içerik kararını içerik kategorileriyle bağla").
   Seri İçerik (mk_series, boolean) kararının altında seri türlü kategoriler (.kcRel; Evet ama seri kategori yoksa kategori başına
   "Seri yap"), kategori düzenleyicisinin üstünde karar durumu (.kcStat; seri kategori var ama karar Hayır / verilmemişse "Evet olarak
   işaretle"). Seri İçerik Evet iken kurala "Seri kategoriler (İçerik Kategorileri): Ad (KOD), …" eklenir. Uyumsuzluk (GR_EXTRA, iki
   karara): Evet ama kategoriler girilmiş ve hiçbiri seri değil; Hayır ama seri türlü kategori var. Değer değiştirilmez. */
function kcCats(){return kcParse(state.mk_categories).filter(x=>kcClean(x.name))}
function kcIsSer(x){return String(x.flag||"").includes("seri")}
function kcSerCats(){return kcCats().filter(kcIsSer)}
function kcCodeOf(x){return String(x.code||"").trim()||kcSug(x.name)}
function kcSerNames(L){return L.map(x=>kcClean(x.name)+(kcCodeOf(x)?" ("+kcCodeOf(x)+")":"")).join(", ")}
function kcLinkOn(){let a=FI.mk_series,b=FI.mk_categories;return !!(a&&b&&shown(a)&&shown(b))}
function kcGap(){if(!kcLinkOn())return "";let v=state.mk_series,C=kcCats(),S=C.filter(kcIsSer);
 if(v===true&&C.length&&!S.length)return "noSer";if(v===false&&S.length)return "noDec";if(v!==true&&v!==false&&S.length)return "undec";if(v===true&&!C.length)return "noCat";return ""}
function kcGo(id,t){let f=FI[id];return f?`<button type="button" class="linkBtn" data-v26="view" onclick="goToField('${f.section}','${id}')">${E(t)}</button>`:""}
function kcStatHtml(){if(!kcLinkOn())return "";let v=state.mk_series,S=kcSerCats(),g=kcGap(),go=kcGo("mk_series","Seri İçerik kararına git →"),
  use=`<button type="button" class="kcUse" data-v26="view" onclick="kcSeriesYes()">Seri İçerik’i “Evet” olarak işaretle</button>`,
  d=v===true?"Evet":v===false?"Hayır":"karar verilmedi",
  m=g==="noSer"?"hiçbir kategorinin türü “Seri içerik” değil — seri olacak kategorinin türünü seçin."
   :g==="noDec"?`ama ${E(kcSerNames(S))} seri türünde — kararı Evet yapın ya da türünü değiştirin.`
   :g==="undec"?`seri türlü kategori: ${E(kcSerNames(S))}.`
   :S.length?`seri kategoriler: ${E(kcSerNames(S))}.`:v===true?"seri olacak kategoriyi aşağıda ekleyin, türünü “Seri içerik” seçin.":"seri türlü kategori yok.";
 return `<div class="kcStat kcStat-${g&&g!=="noCat"&&g!=="undec"?"warn":S.length&&v===true?"ok":"none"}" aria-live="polite"><span>Seri İçerik: <b>${d}</b> · ${m}</span>${g==="noDec"||g==="undec"?use:""}${go}</div>`}
function kcRelHtml(){if(!kcLinkOn())return "";let v=state.mk_series,C=kcCats(),S=C.filter(kcIsSer),g=kcGap(),go=kcGo("mk_categories","İçerik Kategorileri’ne git →");
 let m=S.length?`İçerik Kategorileri'nde seri türlü kategoriler: <b>${E(kcSerNames(S))}</b>.`:C.length?"İçerik Kategorileri'nde seri türlü kategori yok.":"İçerik Kategorileri henüz girilmedi.";
 if(g==="noDec")m+=" Karar “Hayır” olduğu için bu kategorilerin türünü değiştirin ya da kararı Evet yapın.";
 let btn=v===true&&C.length&&!S.length?`<span class="kcSerPick">Seri yapılacak kategori: ${C.map(x=>`<button type="button" class="kcUse" data-v26="view" onclick="kcMakeSer(${E(JSON.stringify(kcClean(x.name)))})">${E(kcClean(x.name))}</button>`).join("")}</span>`:"";
 return `<div class="kcRel${g==="noSer"||g==="noDec"?" kcRel-warn":""}"><b>İçerik kategorileri</b> <span>${m}</span>${btn}${go}</div>`}
function kcDeco(root){(root||document).querySelectorAll('.field[data-field-id="mk_series"]').forEach(el=>{el.querySelectorAll(".kcRel").forEach(x=>x.remove());let h=kcRelHtml();if(!h)return;
  let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild,o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)});
 document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcStat").forEach(x=>x.remove());let h=kcStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;b.insertBefore(w.firstElementChild,b.firstChild)})}
function kcSeriesYes(){if(!requireProject()||state.mk_series===true)return;setv("mk_series",true)}
function kcMakeSer(name){if(!requireProject())return;let L=kcParse(state.mk_categories),x=L.find(r=>kcClean(r.name)===name);if(!x)return;
 x.flag=x.flag?(kcIsSer(x)?x.flag:"seri "+x.flag):"seri";let v=kcSer(L);delete KC_DRAFT.mk_categories;state.mk_categories=v;faAuto("mk_categories");save();renderRules();renderProgress();
 if(document.querySelector('.field[data-field-id="mk_categories"]'))refreshField("mk_categories");kcSync()}
function kcSync(){try{kcDeco(document);["mk_series","mk_categories"].forEach(id=>{if(document.querySelector('.field[data-field-id="'+id+'"] .rule'))kcRule(FI[id])})}catch(e){}}
{const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);try{kcDeco(document)}catch(e){}return r};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_series"||id==="mk_categories")kcDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){let r=_sv.apply(this,arguments);if(id==="mk_series")kcSync();return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(f&&f.id==="mk_series"&&r&&state.mk_series===true&&kcLinkOn()){let S=kcSerCats();if(S.length)r+=" Seri kategoriler (İçerik Kategorileri): "+kcSerNames(S)+"."}return r}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let g=kcGap();if(g!=="noSer"&&g!=="noDec")return[];let t="Seri içerik",
 m=g==="noSer"?"Seri İçerik “Evet” ama İçerik Kategorileri'nde hiçbir kategorinin türü “Seri içerik” değil: seri olacak kategoriyi işaretleyin ya da kararı Hayır yapın."
  :"Seri İçerik “Hayır” ama İçerik Kategorileri'nde seri türlü kategori var ("+kcSerNames(kcSerCats())+"): kararı Evet yapın ya da kategorinin türünü değiştirin.";
 return [{id:"mk_series",flag:"mk_categories",k:"Uyumsuzluk",t,m},{id:"mk_categories",flag:"mk_series",k:"Uyumsuzluk",t,m}]});
/* Özel Gün Takvimi ↔ İçerik Kategorileri bağlantısı (2026-12-15, kullanıcı isteği: "Özel gün kararını içerik kategorileriyle bağla").
   Plan dosyası (mkPlanData) özel gün içeriklerini kategori listesindeki İLK "satış mesajı yok" kategorisine yazar; yoksa anahtarı
   "ozel" olan kategoriye; o da yoksa listeye kendiliğinden "Özel gün (OZG)" ekler. Adı "Özel gün" olan ama türü satışsız olmayan
   kategoride (anahtarı "ozel-gun") ikinci bir "Özel gün" kategorisi oluşuyordu — bağlantı bunu görünür kılar. Özel Gün Takvimi
   (mk_days_on) kararının altında .kcRel.kcDayRel (özel gün içeriklerinin gideceği kategori; yoksa "Özel gün kategorisini listeye
   ekle", adı Özel gün olup satışsız değilse "Türünü Satış mesajı yok yap"), kategori düzenleyicisinin üstünde .kcStat.kcDayStat.
   Evet iken kurala "Özel gün içerikleri İçerik Kategorileri'ndeki X (KOD) kategorisine yazılır." Uyarılar (GR_EXTRA, başlık
   "Özel gün kategorisi"): adı Özel gün olan kategori satışsız değil (Uyumsuzluk); satışsız kategori yok, plan dosyası kendisi
   ekleyecek (Öneri); karar Hayır ama Özel gün adlı kategori var (Öneri). Kategori girilmemişse hiçbiri yok. */
function kcIsNoSale(x){return String(x.flag||"").includes("satış")}
function kcIsDayName(x){return /^ozel gun/.test(norm(kcClean(x.name)))}
function kcDayLinkOn(){let a=FI.mk_days_on,b=FI.mk_categories;return !!(a&&b&&shown(a)&&shown(b))}
function kcDayCat(){let C=kcCats(),S=C.filter(kcIsNoSale);if(S.length)return {x:S[0],many:S.length>1,C};let k=C.find(x=>mkSlug(x.name)==="ozel");return k?{x:k,C}:{auto:true,C}}
function kcDayGap(){if(!kcDayLinkOn())return "";let C=kcCats();if(!C.length)return "";let v=state.mk_days_on,d=kcDayCat(),nm=C.find(x=>kcIsDayName(x)&&!kcIsNoSale(x));
 if(v===true){if(d.auto&&nm)return "named";if(d.auto)return "auto";if(nm&&d.x!==nm)return "named";return ""}
 if(v===false&&C.some(kcIsDayName))return "off";return ""}
function kcDayTxt(d){return d.x?`${kcClean(d.x.name)}${kcCodeOf(d.x)?" ("+kcCodeOf(d.x)+")":""}`:""}
function kcDayNew(){let C=kcCats(),used=new Set(C.map(kcCodeOf));return ["OZG","OZL","OZE","GUN"].find(c=>!used.has(c))||"OZG"}
function kcDayRelHtml(){if(!kcDayLinkOn())return "";let C=kcCats(),v=state.mk_days_on,g=kcDayGap(),go=kcGo("mk_categories","İçerik Kategorileri’ne git →");
 if(!C.length)return `<div class="kcRel kcDayRel"><b>İçerik kategorileri</b> <span>İçerik Kategorileri girilmedi; plan dosyası şablonun “Özel gün (OZG)” kategorisini kullanır.</span>${go}</div>`;
 let d=kcDayCat(),nm=C.find(x=>kcIsDayName(x)&&!kcIsNoSale(x)),m="",btn="";
 if(v===false)m=C.some(kcIsDayName)?"Özel Gün Takvimi “Hayır” ama listede Özel gün adlı bir kategori var; kullanılmayacaksa kaldırın.":"Özel Gün Takvimi kullanılmıyor.";
 else{m=d.auto?`İçerik Kategorileri'nde “Satış mesajı yok” türünde kategori yok; plan dosyası listeye kendiliğinden “Özel gün (OZG)” ekler.`:`Özel gün içerikleri <b>${E(kcDayTxt(d))}</b> kategorisine yazılır (türü “Satış mesajı yok” olan ilk kategori).`;
  if(d.many)m+=" Birden çok “Satış mesajı yok” kategorisi var; plan dosyası ilkini kullanır.";
  if(nm&&d.x!==nm){m=(d.auto?"":m+" ")+`“${E(kcClean(nm.name))}” kategorisinin türü “Satış mesajı yok” değil; plan dosyası ayrıca bir “Özel gün” kategorisi oluşturur.`;btn=`<button type="button" class="kcUse" data-v26="view" onclick="kcDayFix(${E(JSON.stringify(kcClean(nm.name)))})">“${E(kcClean(nm.name))}” türünü “Satış mesajı yok” yap</button>`}
  else if(d.auto&&v===true)btn=`<button type="button" class="kcUse" data-v26="view" onclick="kcDayAdd()">“Özel gün” kategorisini listeye ekle</button>`}
 return `<div class="kcRel kcDayRel${g==="named"||g==="auto"?" kcRel-warn":""}"><b>İçerik kategorileri</b> <span>${m}</span>${btn}${go}</div>`}
function kcDayStatHtml(){if(!kcDayLinkOn())return "";let v=state.mk_days_on,C=kcCats(),g=kcDayGap(),go=kcGo("mk_days_on","Özel Gün Takvimi kararına git →");
 if(v!==true&&!(v===false&&C.some(kcIsDayName)))return "";
 let d=kcDayCat(),m=v===false?"listede Özel gün adlı kategori var ama karar “Hayır”.":!C.length?"kategori girilince özel gün içeriklerinin gideceği kategori burada görünür.":d.auto?"türü “Satış mesajı yok” olan kategori yok — plan dosyası “Özel gün (OZG)” ekler; aşağıya ekleyin ya da bir kategorinin türünü seçin.":`özel gün içerikleri <b>${E(kcDayTxt(d))}</b> kategorisine yazılır.`;
 if(g==="named"){let nm=C.find(x=>kcIsDayName(x)&&!kcIsNoSale(x));m+=` “${E(kcClean(nm.name))}” satışsız değil — plan dosyası ayrıca bir “Özel gün” kategorisi oluşturur.`}
 return `<div class="kcStat kcDayStat kcStat-${g==="named"||g==="auto"?"warn":g==="off"?"none":"ok"}" aria-live="polite"><span>Özel Gün Takvimi: <b>${v===true?"Evet":"Hayır"}</b> · ${m}</span>${go}</div>`}
function kcDayAdd(){if(!requireProject())return;let L=kcParse(state.mk_categories).filter(x=>kcClean(x.name));L.push({name:"Özel gün",code:kcDayNew(),flag:"satışsız",raw:""});
 delete KC_DRAFT.mk_categories;state.mk_categories=kcSer(L);faAuto("mk_categories");save();renderRules();renderProgress();if(document.querySelector('.field[data-field-id="mk_categories"]'))refreshField("mk_categories");kcSync()}
function kcDayFix(name){if(!requireProject())return;let L=kcParse(state.mk_categories),x=L.find(r=>kcClean(r.name)===name);if(!x)return;x.flag=kcIsSer(x)?"seri satışsız":"satışsız";
 delete KC_DRAFT.mk_categories;state.mk_categories=kcSer(L);faAuto("mk_categories");save();renderRules();renderProgress();if(document.querySelector('.field[data-field-id="mk_categories"]'))refreshField("mk_categories");kcSync()}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);
  (root||document).querySelectorAll('.field[data-field-id="mk_days_on"]').forEach(el=>{el.querySelectorAll(".kcDayRel").forEach(x=>x.remove());let h=kcDayRelHtml();if(!h)return;
   let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild,o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)});
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcDayStat").forEach(x=>x.remove());let h=kcDayStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;
   let s=b.querySelector(":scope>.kcStat");b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})};
 const _ks=kcSync;kcSync=function(){_ks.apply(this,arguments);try{let f=FI.mk_days_on;if(f&&document.querySelector('.field[data-field-id="mk_days_on"] .rule'))kcRule(f)}catch(e){}};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_days_on")kcDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){let r=_sv.apply(this,arguments);if(id==="mk_days_on")kcSync();return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(f&&f.id==="mk_days_on"&&r&&state.mk_days_on===true&&kcDayLinkOn()&&kcCats().length){let d=kcDayCat();
  r+=d.auto?" İçerik Kategorileri'nde satış mesajı olmayan kategori yok; özel gün içerikleri plan dosyasında “Özel gün (OZG)” kategorisine yazılır.":" Özel gün içerikleri İçerik Kategorileri'ndeki "+kcDayTxt(d)+" kategorisine yazılır."}return r}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let g=kcDayGap();if(!g)return[];let t="Özel gün kategorisi",C=kcCats(),nm=C.find(x=>kcIsDayName(x)&&!kcIsNoSale(x)),m,k="Öneri";
 if(g==="named"){k="Uyumsuzluk";m=`İçerik Kategorileri'ndeki “${kcClean(nm.name)}” kategorisinin türü “Satış mesajı yok” değil; plan dosyası özel gün içerikleri için ayrıca bir “Özel gün” kategorisi oluşturur. Türünü “Satış mesajı yok” yapın.`}
 else if(g==="auto")m="Özel Gün Takvimi “Evet” ama İçerik Kategorileri'nde “Satış mesajı yok” türünde kategori yok; plan dosyası listeye kendiliğinden “Özel gün (OZG)” ekler. Kategoriyi listeye ekleyin.";
 else m="Özel Gün Takvimi “Hayır” ama İçerik Kategorileri'nde Özel gün adlı bir kategori var; kullanılmayacaksa kaldırın.";
 return [{id:"mk_days_on",flag:"mk_categories",k,t,m},{id:"mk_categories",flag:"mk_days_on",k,t,m}]});
/* Konu Kaynakları ↔ İçerik Kategorileri bağlantısı (2026-12-15, kullanıcı isteği: "Konu kaynakları kararını içerik kategorileriyle bağla").
   Konu Kaynakları (mk_topic_sources, multiselect) kararının altında "Kategorilere göre konu kaynakları" tablosu (.kcSrcBox): her
   içerik kategorisi bir satır, kararda seçili her kaynak bir çip (aria-pressed); satırda "Hepsi" / "Temizle". Kayıt
   state.mk_cat_sources = {normalize kategori adı: [kaynak değerleri]} (alan dışı mk_ anahtarı → Pazarlama Kararları JSON'u; boşalınca
   silinir). Yalnız listede bulunan kategoriler ve kararda seçili kaynaklar okunur; kategori adı değişirse eşlemesi kullanılmaz
   (kayıt silinmez). Eşleme varsa Konu Kaynakları kuralına "Kategorilere göre konu kaynakları: Ad — Kaynak, Kaynak; …" eklenir;
   kategori düzenleyicisinde .kcStat.kcSrcStat şeridi. Öneri (GR_EXTRA, başlık "Konu kaynağı"): eşleme başlamış ama kaynağı atanmamış
   kategori var; kararda seçili ama hiçbir kategoriye atanmamış kaynak var. Eşleme yapılmamışsa uyarı ve kural eki yok. */
const KC_SRCK="mk_cat_sources";
function kcSrcLinkOn(){let a=FI.mk_topic_sources,b=FI.mk_categories;return !!(a&&b&&shown(a)&&shown(b))}
function kcSrcSel(){let v=state.mk_topic_sources;if(!Array.isArray(v))return [];let O=typeof opts==="function"?opts(FI.mk_topic_sources):FI.mk_topic_sources.options||[];return O.filter(o=>v.includes(o.value)).map(o=>[o.value,String(o.label).replace(/\s*\(önerilen\)\s*/i,"").trim()])}
function kcSrcKey(x){return norm(kcClean(x.name))}
function kcSrcMap(){let m=state[KC_SRCK];return m&&typeof m==="object"&&!Array.isArray(m)?m:{}}
function kcSrcOf(x){let S=kcSrcSel().map(s=>s[0]),a=kcSrcMap()[kcSrcKey(x)];return Array.isArray(a)?a.filter(v=>S.includes(v)):[]}
function kcSrcUsed(){let C=kcCats();return C.some(x=>kcSrcOf(x).length)}
function kcSrcLab(v){let o=kcSrcSel().find(s=>s[0]===v);return o?o[1]:v}
function kcSrcText(){let C=kcCats(),L=C.map(x=>{let a=kcSrcOf(x);return a.length?kcClean(x.name)+" — "+a.map(kcSrcLab).join(", "):""}).filter(Boolean);return L.join("; ")}
function kcSrcGaps(){if(!kcSrcLinkOn()||!kcSrcUsed())return {noSrc:[],unused:[]};let C=kcCats(),S=kcSrcSel(),used=new Set(C.flatMap(kcSrcOf));
 return {noSrc:C.filter(x=>!kcSrcOf(x).length).map(x=>kcClean(x.name)),unused:S.filter(s=>!used.has(s[0])).map(s=>s[1])}}
function kcSrcBoxHtml(){if(!kcSrcLinkOn())return "";let C=kcCats(),S=kcSrcSel(),go=kcGo("mk_categories","İçerik Kategorileri’ne git →");
 if(!C.length||!S.length)return `<div class="kcRel kcSrcBox"><b>Kategorilere göre konu kaynakları</b> <span>${!C.length?"İçerik Kategorileri girilince her kategoriye hangi kaynaklardan konu bulunacağını burada seçebilirsiniz.":"Yukarıdan en az bir konu kaynağı seçin; sonra kaynakları kategorilere atayın."}</span>${!C.length?go:""}</div>`;
 let g=kcSrcGaps(),warn=g.noSrc.length||g.unused.length,
  rows=C.map(x=>{let a=kcSrcOf(x),k=E(JSON.stringify(kcSrcKey(x))),nm=kcClean(x.name);
   return `<div class="kcSrcRow" role="group" aria-label="${E(nm)} konu kaynakları"><span class="kcSrcName">${E(nm)}${kcCodeOf(x)?` <small>${E(kcCodeOf(x))}</small>`:""}</span><span class="kcSrcChips">`+
    S.map(([v,l])=>`<button type="button" class="kcSrcChip${a.includes(v)?" on":""}" data-fk="${E(kcSrcKey(x)+"|"+v)}" aria-pressed="${a.includes(v)}" data-v26="view" onclick="kcSrcToggle(${k},${E(JSON.stringify(v))})">${E(l)}</button>`).join("")+
    `</span><span class="kcSrcAct"><button type="button" class="linkBtn" data-v26="view" onclick="kcSrcAll(${k},true)">Hepsi</button>${a.length?`<button type="button" class="linkBtn" data-v26="view" onclick="kcSrcAll(${k},false)">Temizle</button>`:""}</span></div>`}).join("");
 let note=!kcSrcUsed()?"Her kategorinin konularının hangi kaynaklardan bulunacağını seçin (isteğe bağlı)."
  :[g.noSrc.length?`Kaynağı atanmamış kategori: ${E(g.noSrc.join(", "))}.`:"",g.unused.length?`Hiçbir kategoriye atanmamış kaynak: ${E(g.unused.join(", "))}.`:""].filter(Boolean).join(" ")||"Bütün kategorilere kaynak atandı.";
 return `<div class="kcRel kcSrcBox${warn?" kcRel-warn":""}"><b>Kategorilere göre konu kaynakları</b> <span>${note}</span>${go}<div class="kcSrcList">${rows}</div></div>`}
function kcSrcStatHtml(){if(!kcSrcLinkOn()||!kcCats().length)return "";let S=kcSrcSel(),go=kcGo("mk_topic_sources","Konu Kaynakları kararına git →");if(!S.length&&!kcSrcUsed())return "";
 let C=kcCats(),n=C.filter(x=>kcSrcOf(x).length).length,g=kcSrcGaps();
 let m=!S.length?"Konu Kaynakları kararında kaynak seçilmedi.":!kcSrcUsed()?`${S.length} kaynak seçili; kategorilere henüz atanmadı (isteğe bağlı).`:`kaynak atanan kategori: ${n} / ${C.length}.`+(g.noSrc.length?` Kaynağı olmayan: ${E(g.noSrc.join(", "))}.`:"");
 return `<div class="kcStat kcSrcStat kcStat-${kcSrcUsed()&&(g.noSrc.length||g.unused.length)?"warn":kcSrcUsed()?"ok":"none"}" aria-live="polite"><span>Konu kaynakları: ${m}</span>${go}</div>`}
function kcSrcSet(k,a){let ae=document.activeElement,fk=ae&&ae.dataset?ae.dataset.fk:null,ft=ae&&ae.closest&&ae.closest(".kcSrcRow")&&ae.classList.contains("linkBtn")?k:null;
 let m=Object.assign({},kcSrcMap());if(a.length)m[k]=a;else delete m[k];if(Object.keys(m).length)state[KC_SRCK]=m;else delete state[KC_SRCK];save();renderRules();renderProgress();kcSync();
 try{let t=fk?[...document.querySelectorAll(".kcSrcChip")].find(x=>x.dataset.fk===fk):ft!=null?[...document.querySelectorAll(".kcSrcChip")].find(x=>x.dataset.fk.startsWith(ft+"|")):null;if(t)t.focus()}catch(e){}}
function kcSrcToggle(k,v){if(!requireProject())return;let a=(kcSrcMap()[k]||[]).slice(),i=a.indexOf(v);if(i<0)a.push(v);else a.splice(i,1);let S=kcSrcSel().map(s=>s[0]);kcSrcSet(k,S.filter(x=>a.includes(x)).concat(a.filter(x=>!S.includes(x))))}
function kcSrcAll(k,on){if(!requireProject())return;let S=kcSrcSel().map(s=>s[0]),keep=(kcSrcMap()[k]||[]).filter(x=>!S.includes(x));kcSrcSet(k,on?S.concat(keep):keep)}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);
  (root||document).querySelectorAll('.field[data-field-id="mk_topic_sources"]').forEach(el=>{let old=el.querySelector(".kcSrcBox"),h=kcSrcBoxHtml();if(!h){if(old)old.remove();return}
   let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild;if(old){old.replaceWith(n);return}let o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)});
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcSrcStat").forEach(x=>x.remove());let h=kcSrcStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;
   let s=[...b.querySelectorAll(":scope>.kcStat")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})};
 const _ks=kcSync;kcSync=function(){_ks.apply(this,arguments);try{let f=FI.mk_topic_sources;if(f&&document.querySelector('.field[data-field-id="mk_topic_sources"] .rule'))kcRule(f)}catch(e){}};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_topic_sources")kcDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){let r=_sv.apply(this,arguments);if(id==="mk_topic_sources")kcSync();return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(f&&f.id==="mk_topic_sources"&&r&&kcSrcLinkOn()){let t=kcSrcText();if(t)r+=" Kategorilere göre konu kaynakları: "+t+"."}return r}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let g=kcSrcGaps();if(!g.noSrc.length&&!g.unused.length)return[];let t="Konu kaynağı",
 m=[g.noSrc.length?`Kategorilere göre konu kaynakları eşlemesinde kaynağı atanmamış kategori var: ${g.noSrc.join(", ")}.`:"",g.unused.length?`Konu Kaynakları'nda seçili ama hiçbir kategoriye atanmamış kaynak var: ${g.unused.join(", ")}.`:""].filter(Boolean).join(" ");
 return [{id:"mk_topic_sources",flag:"mk_categories",k:"Öneri",t,m},{id:"mk_categories",flag:"mk_topic_sources",k:"Öneri",t,m}]});
/* İndirilebilir İçerik ↔ İçerik Kategorileri bağlantısı (2026-12-15, kullanıcı isteği: "İndirilebilir içerik kararını içerik
   kategorileriyle bağla"). İndirilebilir İçerik (mk_lead_magnet, boolean) Evet iken kararın altında "İndirilebilir içerik sunulacak
   kategoriler" kutusu (.kcDlBox): her kategori bir çip (aria-pressed), çipte 13.3 Blog / 13.4 Sosyal Paylaşımlar'da 📥 işaretli
   kayıt sayısı (kayıtların kategori anahtarı BL.cats() ile eşlenir). Kayıt state.mk_cat_dl = [norm(kategori adı)] (alan dışı mk_
   anahtarı → Pazarlama Kararları JSON'u; boşalınca silinir). Seçim varsa kurala "İndirilebilir içerik sunulacak kategoriler: A, B."
   Kategori düzenleyicisinde .kcStat.kcDlStat şeridi. Öneri (GR_EXTRA, başlık "İndirilebilir içerik"): seçim yapılmış ama 📥 işaretli
   kaydı olan bir kategori seçilmemiş; "Satış mesajı yok" türündeki kategori seçilmiş; karar Hayır ama seçili kategoriler var. Seçim
   yapılmamışsa kural eki ve uyarı yok. Plan dosyası değişmez (kayıtların dl işareti zaten aktarılıyor). */
const KC_DLK="mk_cat_dl";
function kcDlLinkOn(){let a=FI.mk_lead_magnet,b=FI.mk_categories;return !!(a&&b&&shown(a)&&shown(b))}
function kcDlSet0(){let v=state[KC_DLK];return Array.isArray(v)?v:[]}
function kcDlOn(x){return kcDlSet0().includes(kcSrcKey(x))}
function kcDlSel(){return kcCats().filter(kcDlOn)}
function kcDlCounts(x){let K=window.BL&&typeof window.BL.cats==="function"?window.BL.cats():[],nm=norm(kcClean(x.name)),k=(K.find(c=>norm(c[1])===nm)||[])[0];if(!k)return {b:0,p:0};
 let cnt=id=>{let v=state[id];return v&&typeof v==="object"&&!Array.isArray(v)?Object.values(v).filter(r=>r&&r.dl&&r.kategori===k).length:0};return {b:cnt("ip_blogs"),p:cnt("ip_posts")}}
function kcDlCntTxt(c){return [c.b?c.b+" yazı":"",c.p?c.p+" paylaşım":""].filter(Boolean).join(", ")}
function kcDlGaps(){if(!kcDlLinkOn()||!kcCats().length)return {miss:[],nosale:[],off:[]};let v=state.mk_lead_magnet,C=kcCats(),S=C.filter(kcDlOn);
 if(v===false)return {miss:[],nosale:[],off:S.map(x=>kcClean(x.name))};if(v!==true||!S.length)return {miss:[],nosale:[],off:[]};
 return {miss:C.filter(x=>!kcDlOn(x)&&(c=>c.b+c.p)(kcDlCounts(x))).map(x=>kcClean(x.name)),nosale:S.filter(kcIsNoSale).map(x=>kcClean(x.name)),off:[]}}
function kcDlBoxHtml(){if(!kcDlLinkOn())return "";let v=state.mk_lead_magnet,C=kcCats(),go=kcGo("mk_categories","İçerik Kategorileri’ne git →");
 if(v!==true){let S=C.filter(kcDlOn);return v===false&&S.length?`<div class="kcRel kcDlBox kcRel-warn"><b>İçerik kategorileri</b> <span>Karar “Hayır” ama indirilebilir içerik için işaretli kategoriler var: ${E(S.map(x=>kcClean(x.name)).join(", "))}. <button type="button" class="linkBtn" data-v26="view" onclick="kcDlClear()">İşaretleri kaldır</button></span>${go}</div>`:""}
 if(!C.length)return `<div class="kcRel kcDlBox"><b>İndirilebilir içerik sunulacak kategoriler</b> <span>İçerik Kategorileri girilince indirilebilir içeriğin hangi kategorilerde sunulacağını burada seçebilirsiniz.</span>${go}</div>`;
 let g=kcDlGaps(),S=C.filter(kcDlOn),
  chips=C.map(x=>{let on=kcDlOn(x),c=kcDlCounts(x),t=kcDlCntTxt(c),k=kcSrcKey(x);return `<button type="button" class="kcSrcChip${on?" on":""}" data-fk="${E("dl|"+k)}" aria-pressed="${on}" data-v26="view" onclick="kcDlToggle(${E(JSON.stringify(k))})">${on?"📥 ":""}${E(kcClean(x.name))}${t?` <small>· ${E(t)}</small>`:""}</button>`}).join(""),
  m=!S.length?"İndirilebilir içeriğin hangi kategorilerde sunulacağını seçin (isteğe bağlı). Çipteki sayı İçerik Planlama › Blog Yazıları ve Sosyal Paylaşımlar'da 📥 işaretli kayıtlardır.":
   [`Seçili: ${E(S.map(x=>kcClean(x.name)).join(", "))}.`,g.miss.length?`📥 işaretli kaydı olduğu hâlde seçilmeyen: ${E(g.miss.join(", "))}.`:"",g.nosale.length?`“Satış mesajı yok” türündeki kategoride form karşılığı içerik: ${E(g.nosale.join(", "))} — o kategorinin tonuyla uyumunu kontrol edin.`:""].filter(Boolean).join(" ");
 return `<div class="kcRel kcDlBox${g.miss.length||g.nosale.length?" kcRel-warn":""}"><b>İndirilebilir içerik sunulacak kategoriler</b> <span>${m}</span>${go}<div class="kcSrcChips kcDlChips">${chips}</div></div>`}
function kcDlStatHtml(){if(!kcDlLinkOn()||!kcCats().length)return "";let v=state.mk_lead_magnet,S=kcDlSel(),g=kcDlGaps(),go=kcGo("mk_lead_magnet","İndirilebilir İçerik kararına git →");
 if(v!==true&&!(v===false&&S.length))return "";
 let m=v===false?`karar “Hayır” ama ${E(S.map(x=>kcClean(x.name)).join(", "))} işaretli.`:S.length?`${E(S.map(x=>kcClean(x.name)).join(", "))} kategorilerinde sunulur.`:"hangi kategorilerde sunulacağı seçilmedi (isteğe bağlı).";
 return `<div class="kcStat kcDlStat kcStat-${g.miss.length||g.nosale.length||g.off.length?"warn":S.length?"ok":"none"}" aria-live="polite"><span>İndirilebilir içerik: ${m}</span>${go}</div>`}
function kcDlWrite(a){if(a.length)state[KC_DLK]=a;else delete state[KC_DLK];save();renderRules();renderProgress();kcSync()}
function kcDlToggle(k){if(!requireProject())return;let ae=document.activeElement,fk=ae&&ae.dataset?ae.dataset.fk:null,a=kcDlSet0().slice(),i=a.indexOf(k);if(i<0)a.push(k);else a.splice(i,1);
 let order=kcCats().map(kcSrcKey);kcDlWrite(order.filter(x=>a.includes(x)).concat(a.filter(x=>!order.includes(x))));
 try{let t=fk&&[...document.querySelectorAll(".kcDlChips .kcSrcChip")].find(x=>x.dataset.fk===fk);if(t)t.focus()}catch(e){}}
function kcDlClear(){if(!requireProject())return;let C=kcCats().map(kcSrcKey);kcDlWrite(kcDlSet0().filter(x=>!C.includes(x)))}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);
  (root||document).querySelectorAll('.field[data-field-id="mk_lead_magnet"]').forEach(el=>{let old=el.querySelector(".kcDlBox"),h=kcDlBoxHtml();if(!h){if(old)old.remove();return}
   let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild;if(old){old.replaceWith(n);return}let o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)});
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcDlStat").forEach(x=>x.remove());let h=kcDlStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;
   let s=[...b.querySelectorAll(":scope>.kcStat")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})};
 const _ks=kcSync;kcSync=function(){_ks.apply(this,arguments);try{let f=FI.mk_lead_magnet;if(f&&document.querySelector('.field[data-field-id="mk_lead_magnet"] .rule'))kcRule(f)}catch(e){}};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_lead_magnet")kcDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){let r=_sv.apply(this,arguments);if(id==="mk_lead_magnet")kcSync();return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(f&&f.id==="mk_lead_magnet"&&r&&state.mk_lead_magnet===true&&kcDlLinkOn()){let S=kcDlSel();if(S.length)r+=" İndirilebilir içerik sunulacak kategoriler (İçerik Kategorileri): "+S.map(x=>kcClean(x.name)+(kcCodeOf(x)?" ("+kcCodeOf(x)+")":"")).join(", ")+"."}return r}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let g=kcDlGaps(),t="İndirilebilir içerik",m=[g.miss.length?`İndirilebilir içerik için kategori seçimi yapılmış ama 📥 işaretli kaydı olan kategori seçilmemiş: ${g.miss.join(", ")}.`:"",
  g.nosale.length?`“Satış mesajı yok” türündeki kategoride form karşılığı indirilebilir içerik sunulacak: ${g.nosale.join(", ")} — tonla uyumunu kontrol edin.`:"",
  g.off.length?`İndirilebilir İçerik “Hayır” ama şu kategoriler indirilebilir içerik için işaretli: ${g.off.join(", ")}.`:""].filter(Boolean).join(" ");
 return m?[{id:"mk_lead_magnet",flag:"mk_categories",k:"Öneri",t,m},{id:"mk_categories",flag:"mk_lead_magnet",k:"Öneri",t,m}]:[]});
/* Yazı Türleri ↔ İçerik Kategorileri bağlantısı (2026-12-15, kullanıcı isteği: "Yazı türleri kararını içerik kategorileriyle bağla").
   Yazı Türleri (mk_blog_types, multiselect) kararının altında "Kategorilere göre yazı türleri" tablosu (.kcBtBox): her kategori bir
   satır, kararda seçili her tür bir çip (aria-pressed, odak korunur); çipte 13.3 Blog'da o kategori ve türdeki yazı sayısı. Kayıt
   state.mk_cat_types = {norm(kategori adı): [tür değerleri]} (alan dışı mk_ anahtarı → Pazarlama Kararları JSON'u). Eşleme varsa
   kurala "Kategorilere göre yazı türleri: Ad — Tür, Tür; …". Kategori düzenleyicisinde .kcStat.kcBtStat. Öneri (GR_EXTRA, başlık
   "Yazı türü"): eşleme başlamış ama türü atanmamış kategori; seçili ama hiçbir kategoriye atanmamış tür; 13.3'te eşlemede olmayan
   kategori + tür bileşimindeki yazılar; "Satış mesajı yok" kategorisinde hizmet tanıtımı ya da kampanya / lead türü. Eşleme yoksa
   kural eki ve uyarı yok. */
const KC_BTK="mk_cat_types",KC_BT_SALE=["service","lead"];
function kcBtLinkOn(){let a=FI.mk_blog_types,b=FI.mk_categories;return !!(a&&b&&shown(a)&&shown(b))}
function kcBtSel(){let v=state.mk_blog_types;if(!Array.isArray(v))return [];let O=typeof opts==="function"?opts(FI.mk_blog_types):FI.mk_blog_types.options||[];return O.filter(o=>v.includes(o.value)).map(o=>[o.value,String(o.label).replace(/\s*\(önerilen\)\s*/i,"").trim()])}
function kcBtMap(){let m=state[KC_BTK];return m&&typeof m==="object"&&!Array.isArray(m)?m:{}}
function kcBtOf(x){let S=kcBtSel().map(s=>s[0]),a=kcBtMap()[kcSrcKey(x)];return Array.isArray(a)?a.filter(v=>S.includes(v)):[]}
function kcBtUsed(){return kcCats().some(x=>kcBtOf(x).length)}
function kcBtLab(v){let o=kcBtSel().find(s=>s[0]===v);return o?o[1]:v}
function kcBtKey(x){let K=window.BL&&typeof window.BL.cats==="function"?window.BL.cats():[],nm=norm(kcClean(x.name));return (K.find(c=>norm(c[1])===nm)||[])[0]||null}
function kcBtCount(x,t){let k=kcBtKey(x),v=state.ip_blogs;if(!k||!v||typeof v!=="object"||Array.isArray(v))return 0;return Object.values(v).filter(r=>r&&r.kategori===k&&r.tur===t).length}
function kcBtText(){return kcCats().map(x=>{let a=kcBtOf(x);return a.length?kcClean(x.name)+" — "+a.map(kcBtLab).join(", "):""}).filter(Boolean).join("; ")}
function kcBtGaps(){let z={noT:[],unused:[],off:[],sale:[]};if(!kcBtLinkOn()||!kcBtUsed())return z;let C=kcCats(),S=kcBtSel(),used=new Set(C.flatMap(kcBtOf));
 z.noT=C.filter(x=>!kcBtOf(x).length).map(x=>kcClean(x.name));z.unused=S.filter(s=>!used.has(s[0])).map(s=>s[1]);
 C.forEach(x=>{let a=kcBtOf(x);S.forEach(([v,l])=>{let n=kcBtCount(x,v);if(n&&!a.includes(v))z.off.push(`${kcClean(x.name)} › ${l} (${n})`)});if(kcIsNoSale(x))a.filter(v=>KC_BT_SALE.includes(v)).forEach(v=>z.sale.push(`${kcClean(x.name)} › ${kcBtLab(v)}`))});return z}
function kcBtBoxHtml(){if(!kcBtLinkOn())return "";let C=kcCats(),S=kcBtSel(),go=kcGo("mk_categories","İçerik Kategorileri’ne git →");
 if(!C.length||!S.length)return `<div class="kcRel kcBtBox"><b>Kategorilere göre yazı türleri</b> <span>${!C.length?"İçerik Kategorileri girilince her kategoride hangi yazı türlerinin üretileceğini burada seçebilirsiniz.":"Yukarıdan en az bir yazı türü seçin; sonra türleri kategorilere atayın."}</span>${!C.length?go:""}</div>`;
 let g=kcBtGaps(),warn=g.noT.length||g.unused.length||g.off.length||g.sale.length,
  rows=C.map(x=>{let a=kcBtOf(x),k=kcSrcKey(x),kq=E(JSON.stringify(k)),nm=kcClean(x.name);
   return `<div class="kcSrcRow" role="group" aria-label="${E(nm)} yazı türleri"><span class="kcSrcName">${E(nm)}${kcCodeOf(x)?` <small>${E(kcCodeOf(x))}</small>`:""}</span><span class="kcSrcChips">`+
    S.map(([v,l])=>{let n=kcBtCount(x,v);return `<button type="button" class="kcSrcChip${a.includes(v)?" on":""}" data-fk="${E("bt|"+k+"|"+v)}" aria-pressed="${a.includes(v)}" data-v26="view" onclick="kcBtToggle(${kq},${E(JSON.stringify(v))})">${E(l)}${n?` <small>· ${n}</small>`:""}</button>`}).join("")+
    `</span><span class="kcSrcAct"><button type="button" class="linkBtn" data-fk="${E("bt|"+k+"|*")}" data-v26="view" onclick="kcBtAll(${kq},true)">Hepsi</button>${a.length?`<button type="button" class="linkBtn" data-fk="${E("bt|"+k+"|-")}" data-v26="view" onclick="kcBtAll(${kq},false)">Temizle</button>`:""}</span></div>`}).join("");
 let note=!kcBtUsed()?"Her kategoride hangi yazı türlerinin üretileceğini seçin (isteğe bağlı). Çipteki sayı İçerik Planlama › Blog Yazıları'ndaki yazılardır."
  :[g.noT.length?`Türü atanmamış kategori: ${E(g.noT.join(", "))}.`:"",g.unused.length?`Hiçbir kategoriye atanmamış tür: ${E(g.unused.join(", "))}.`:"",g.off.length?`Blog Yazıları'nda eşlemede olmayan yazılar: ${E(g.off.join("; "))}.`:"",g.sale.length?`“Satış mesajı yok” kategorisinde satış odaklı tür: ${E(g.sale.join("; "))}.`:""].filter(Boolean).join(" ")||"Bütün kategorilere tür atandı.";
 return `<div class="kcRel kcBtBox${warn?" kcRel-warn":""}"><b>Kategorilere göre yazı türleri</b> <span>${note}</span>${go}<div class="kcSrcList">${rows}</div></div>`}
function kcBtStatHtml(){if(!kcBtLinkOn()||!kcCats().length)return "";let S=kcBtSel();if(!S.length&&!kcBtUsed())return "";let C=kcCats(),n=C.filter(x=>kcBtOf(x).length).length,g=kcBtGaps(),go=kcGo("mk_blog_types","Yazı Türleri kararına git →");
 let m=!S.length?"Yazı Türleri kararında tür seçilmedi.":!kcBtUsed()?`${S.length} yazı türü seçili; kategorilere henüz atanmadı (isteğe bağlı).`:`yazı türü atanan kategori: ${n} / ${C.length}.`+(g.noT.length?` Türü olmayan: ${E(g.noT.join(", "))}.`:"");
 let w=g.noT.length||g.unused.length||g.off.length||g.sale.length;return `<div class="kcStat kcBtStat kcStat-${kcBtUsed()&&w?"warn":kcBtUsed()?"ok":"none"}" aria-live="polite"><span>Yazı türleri: ${m}</span>${go}</div>`}
function kcBtWrite(k,a){let ae=document.activeElement,fk=ae&&ae.dataset?ae.dataset.fk:null;let m=Object.assign({},kcBtMap());if(a.length)m[k]=a;else delete m[k];if(Object.keys(m).length)state[KC_BTK]=m;else delete state[KC_BTK];save();renderRules();renderProgress();kcSync();
 try{if(!fk)return;let L=[...document.querySelectorAll(".kcBtBox [data-fk]")],t=L.find(x=>x.dataset.fk===fk)||L.find(x=>x.dataset.fk.startsWith(fk.split("|").slice(0,2).join("|")+"|"));if(t)t.focus()}catch(e){}}
function kcBtToggle(k,v){if(!requireProject())return;let a=(kcBtMap()[k]||[]).slice(),i=a.indexOf(v);if(i<0)a.push(v);else a.splice(i,1);let S=kcBtSel().map(s=>s[0]);kcBtWrite(k,S.filter(x=>a.includes(x)).concat(a.filter(x=>!S.includes(x))))}
function kcBtAll(k,on){if(!requireProject())return;let S=kcBtSel().map(s=>s[0]),keep=(kcBtMap()[k]||[]).filter(x=>!S.includes(x));kcBtWrite(k,on?S.concat(keep):keep)}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);
  (root||document).querySelectorAll('.field[data-field-id="mk_blog_types"]').forEach(el=>{let old=el.querySelector(".kcBtBox"),h=kcBtBoxHtml();if(!h){if(old)old.remove();return}
   let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild;if(old){old.replaceWith(n);return}let o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)});
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcBtStat").forEach(x=>x.remove());let h=kcBtStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;
   let s=[...b.querySelectorAll(":scope>.kcStat")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})};
 const _ks=kcSync;kcSync=function(){_ks.apply(this,arguments);try{let f=FI.mk_blog_types;if(f&&document.querySelector('.field[data-field-id="mk_blog_types"] .rule'))kcRule(f)}catch(e){}};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_blog_types")kcDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){let r=_sv.apply(this,arguments);if(id==="mk_blog_types")kcSync();return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(f&&f.id==="mk_blog_types"&&r&&kcBtLinkOn()){let t=kcBtText();if(t)r+=" Kategorilere göre yazı türleri: "+t+"."}return r}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let g=kcBtGaps(),t="Yazı türü",m=[g.noT.length?`Kategorilere göre yazı türleri eşlemesinde türü atanmamış kategori var: ${g.noT.join(", ")}.`:"",
  g.unused.length?`Yazı Türleri'nde seçili ama hiçbir kategoriye atanmamış tür var: ${g.unused.join(", ")}.`:"",
  g.off.length?`Blog Yazıları'nda eşlemede olmayan kategori ve tür bileşiminde yazılar var: ${g.off.join("; ")}.`:"",
  g.sale.length?`“Satış mesajı yok” türündeki kategoriye satış odaklı yazı türü atanmış: ${g.sale.join("; ")}.`:""].filter(Boolean).join(" ");
 return m?[{id:"mk_blog_types",flag:"mk_categories",k:"Öneri",t,m},{id:"mk_categories",flag:"mk_blog_types",k:"Öneri",t,m}]:[]});
/* Hizmet Odaklı Yazı Modülleri ↔ İçerik Kategorileri bağlantısı (2026-12-15, kullanıcı isteği: "Hizmet odaklı yazı modülleri kararını
   içerik kategorileriyle bağla"). Hizmet Odaklı Yazı Modülleri (mk_blog_service_modules, multiselect; yalnız Yazı Türleri ∋ service)
   kararının altında "Kategorilere göre hizmet yazısı modülleri" tablosu (.kcMdBox, aynı çip sınıfları): satırlar — Kategorilere göre
   yazı türleri eşlemesi (mk_cat_types) kullanılıyorsa yalnız "Hizmet tanıtım odaklı yazı" atanmış kategoriler, kullanılmıyorsa bütün
   kategoriler; sütunlar kararda seçili modüller. Kayıt state.mk_cat_modules = {norm(kategori adı): [modül değerleri]} (Pazarlama
   Kararları JSON'u). Eşleme varsa kurala "Kategorilere göre hizmet yazısı modülleri: Ad — Modül, Modül; …". Kategori düzenleyicisinde
   .kcStat.kcMdStat. Öneri (GR_EXTRA, başlık "Hizmet yazısı modülü"): eşleme başlamış ama modülü atanmamış (hizmet yazısı olan)
   kategori; seçili ama hiçbir kategoriye atanmamış modül; modül atanmış ama yazı türleri eşlemesinde hizmet türü olmayan kategori;
   "Referanslar ve başarı hikâyeleri" modülü atanmış ama Ortak Bilgiler › Referanslar boş. Eşleme yoksa kural eki ve uyarı yok. */
const KC_MDK="mk_cat_modules";
function kcMdLinkOn(){let a=FI.mk_blog_service_modules,b=FI.mk_categories;return !!(a&&b&&shown(a)&&shown(b))}
function kcMdSel(){let v=state.mk_blog_service_modules;if(!Array.isArray(v))return [];let O=typeof opts==="function"?opts(FI.mk_blog_service_modules):FI.mk_blog_service_modules.options||[];return O.filter(o=>v.includes(o.value)).map(o=>[o.value,String(o.label).replace(/\s*\(önerilen\)\s*/i,"").trim()])}
function kcMdMap(){let m=state[KC_MDK];return m&&typeof m==="object"&&!Array.isArray(m)?m:{}}
function kcMdOf(x){let S=kcMdSel().map(s=>s[0]),a=kcMdMap()[kcSrcKey(x)];return Array.isArray(a)?a.filter(v=>S.includes(v)):[]}
function kcMdLab(v){let o=kcMdSel().find(s=>s[0]===v);return o?o[1]:v}
function kcMdTypeOn(){return typeof kcBtUsed==="function"&&kcBtLinkOn()&&kcBtUsed()}
function kcMdIsSvc(x){return kcMdTypeOn()?kcBtOf(x).includes("service"):true}
function kcMdRows(){return kcCats().filter(kcMdIsSvc)}
function kcMdUsed(){return kcCats().some(x=>kcMdOf(x).length)}
function kcMdText(){return kcCats().map(x=>{let a=kcMdOf(x);return a.length?kcClean(x.name)+" — "+a.map(kcMdLab).join(", "):""}).filter(Boolean).join("; ")}
function kcMdProofEmpty(){let f=FI.oc_proof,v=state.oc_proof;return !!f&&!(typeof v==="string"&&v.trim())&&!(typeof noneOn==="function"&&noneOn(f))}
function kcMdGaps(){let z={noM:[],unused:[],stray:[],proof:[]};if(!kcMdLinkOn()||!kcMdUsed())return z;let R=kcMdRows(),S=kcMdSel(),C=kcCats(),used=new Set(C.flatMap(kcMdOf));
 z.noM=R.filter(x=>!kcMdOf(x).length).map(x=>kcClean(x.name));z.unused=S.filter(s=>!used.has(s[0])).map(s=>s[1]);
 if(kcMdTypeOn())z.stray=C.filter(x=>kcMdOf(x).length&&!kcMdIsSvc(x)).map(x=>kcClean(x.name));
 if(kcMdProofEmpty())z.proof=C.filter(x=>kcMdOf(x).includes("cases")).map(x=>kcClean(x.name));return z}
function kcMdBoxHtml(){if(!kcMdLinkOn())return "";let C=kcCats(),R=kcMdRows(),S=kcMdSel(),go=kcGo("mk_categories","İçerik Kategorileri’ne git →");
 if(!C.length||!S.length||!R.length)return `<div class="kcRel kcMdBox"><b>Kategorilere göre hizmet yazısı modülleri</b> <span>${!C.length?"İçerik Kategorileri girilince her kategorinin hizmet yazılarında hangi modüllerin kullanılacağını burada seçebilirsiniz.":!S.length?"Yukarıdan en az bir modül seçin; sonra modülleri kategorilere atayın.":"Yazı Türleri'ndeki kategori eşlemesinde hiçbir kategoriye “Hizmet tanıtım odaklı yazı” atanmamış."}</span>${!C.length?go:kcGo("mk_blog_types","Yazı Türleri kararına git →")}</div>`;
 let g=kcMdGaps(),warn=g.noM.length||g.unused.length||g.stray.length||g.proof.length,
  rows=R.map(x=>{let a=kcMdOf(x),k=kcSrcKey(x),kq=E(JSON.stringify(k)),nm=kcClean(x.name);
   return `<div class="kcSrcRow" role="group" aria-label="${E(nm)} hizmet yazısı modülleri"><span class="kcSrcName">${E(nm)}${kcCodeOf(x)?` <small>${E(kcCodeOf(x))}</small>`:""}</span><span class="kcSrcChips">`+
    S.map(([v,l])=>`<button type="button" class="kcSrcChip${a.includes(v)?" on":""}" data-fk="${E("md|"+k+"|"+v)}" aria-pressed="${a.includes(v)}" data-v26="view" onclick="kcMdToggle(${kq},${E(JSON.stringify(v))})">${E(l)}</button>`).join("")+
    `</span><span class="kcSrcAct"><button type="button" class="linkBtn" data-fk="${E("md|"+k+"|*")}" data-v26="view" onclick="kcMdAll(${kq},true)">Hepsi</button>${a.length?`<button type="button" class="linkBtn" data-fk="${E("md|"+k+"|-")}" data-v26="view" onclick="kcMdAll(${kq},false)">Temizle</button>`:""}</span></div>`}).join("");
 let lead=kcMdTypeOn()?"Satırlar, Yazı Türleri'nde “Hizmet tanıtım odaklı yazı” atanan kategorilerdir. ":"",
  note=!kcMdUsed()?lead+"Her kategorinin hizmet yazılarında hangi modüllerin kullanılacağını seçin (isteğe bağlı)."
  :lead+([g.noM.length?`Modülü atanmamış kategori: ${E(g.noM.join(", "))}.`:"",g.unused.length?`Hiçbir kategoriye atanmamış modül: ${E(g.unused.join(", "))}.`:"",g.stray.length?`Hizmet yazısı türü olmadığı hâlde modül atanmış: ${E(g.stray.join(", "))}.`:"",g.proof.length?`Referans modülü seçili ama Ortak Bilgiler › Referanslar boş.`:""].filter(Boolean).join(" ")||"Bütün kategorilere modül atandı.");
 return `<div class="kcRel kcMdBox${warn?" kcRel-warn":""}"><b>Kategorilere göre hizmet yazısı modülleri</b> <span>${note}</span>${go}<div class="kcSrcList">${rows}</div></div>`}
function kcMdStatHtml(){if(!kcMdLinkOn()||!kcCats().length)return "";let S=kcMdSel();if(!S.length&&!kcMdUsed())return "";let R=kcMdRows(),n=R.filter(x=>kcMdOf(x).length).length,g=kcMdGaps(),go=kcGo("mk_blog_service_modules","Hizmet Odaklı Yazı Modülleri kararına git →");
 let m=!S.length?"Hizmet Odaklı Yazı Modülleri'nde modül seçilmedi.":!kcMdUsed()?`${S.length} modül seçili; kategorilere henüz atanmadı (isteğe bağlı).`:`modül atanan kategori: ${n} / ${R.length}.`+(g.noM.length?` Modülü olmayan: ${E(g.noM.join(", "))}.`:"");
 let w=g.noM.length||g.unused.length||g.stray.length||g.proof.length;return `<div class="kcStat kcMdStat kcStat-${kcMdUsed()&&w?"warn":kcMdUsed()?"ok":"none"}" aria-live="polite"><span>Hizmet yazısı modülleri: ${m}</span>${go}</div>`}
function kcMdWrite(k,a){let ae=document.activeElement,fk=ae&&ae.dataset?ae.dataset.fk:null;let m=Object.assign({},kcMdMap());if(a.length)m[k]=a;else delete m[k];if(Object.keys(m).length)state[KC_MDK]=m;else delete state[KC_MDK];save();renderRules();renderProgress();kcSync();
 try{if(!fk)return;let L=[...document.querySelectorAll(".kcMdBox [data-fk]")],t=L.find(x=>x.dataset.fk===fk)||L.find(x=>x.dataset.fk.startsWith(fk.split("|").slice(0,2).join("|")+"|"));if(t)t.focus()}catch(e){}}
function kcMdToggle(k,v){if(!requireProject())return;let a=(kcMdMap()[k]||[]).slice(),i=a.indexOf(v);if(i<0)a.push(v);else a.splice(i,1);let S=kcMdSel().map(s=>s[0]);kcMdWrite(k,S.filter(x=>a.includes(x)).concat(a.filter(x=>!S.includes(x))))}
function kcMdAll(k,on){if(!requireProject())return;let S=kcMdSel().map(s=>s[0]),keep=(kcMdMap()[k]||[]).filter(x=>!S.includes(x));kcMdWrite(k,on?S.concat(keep):keep)}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);
  (root||document).querySelectorAll('.field[data-field-id="mk_blog_service_modules"]').forEach(el=>{let old=el.querySelector(".kcMdBox"),h=kcMdBoxHtml();if(!h){if(old)old.remove();return}
   let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild;if(old){old.replaceWith(n);return}let o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)});
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcMdStat").forEach(x=>x.remove());let h=kcMdStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;
   let s=[...b.querySelectorAll(":scope>.kcStat")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})};
 const _ks=kcSync;kcSync=function(){_ks.apply(this,arguments);try{let f=FI.mk_blog_service_modules;if(f&&document.querySelector('.field[data-field-id="mk_blog_service_modules"] .rule'))kcRule(f)}catch(e){}};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_blog_service_modules")kcDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){let r=_sv.apply(this,arguments);if(id==="mk_blog_service_modules")kcSync();return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(f&&f.id==="mk_blog_service_modules"&&r&&kcMdLinkOn()){let t=kcMdText();if(t)r+=" Kategorilere göre hizmet yazısı modülleri: "+t+"."}return r}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let g=kcMdGaps(),t="Hizmet yazısı modülü",m=[g.noM.length?`Kategorilere göre hizmet yazısı modülleri eşlemesinde modülü atanmamış kategori var: ${g.noM.join(", ")}.`:"",
  g.unused.length?`Hizmet Odaklı Yazı Modülleri'nde seçili ama hiçbir kategoriye atanmamış modül var: ${g.unused.join(", ")}.`:"",
  g.stray.length?`Yazı Türleri eşlemesinde “Hizmet tanıtım odaklı yazı” atanmamış kategoriye modül atanmış: ${g.stray.join(", ")}.`:"",
  g.proof.length?`“Referanslar ve başarı hikâyeleri” modülü ${g.proof.join(", ")} kategorisine atanmış ama Ortak Bilgiler › Referanslar boş.`:""].filter(Boolean).join(" ");
 return m?[{id:"mk_blog_service_modules",flag:"mk_categories",k:"Öneri",t,m},{id:"mk_categories",flag:"mk_blog_service_modules",k:"Öneri",t,m}]:[]});
/* Huni Modeli ↔ İçerik Kategorileri bağlantısı (2026-12-15, kullanıcı isteği: "Huni modeli kararını içerik kategorileriyle bağla").
   Huni Modeli (mk_funnel, select; "Huni etiketi yok" dışında) kararının altında "Kategorilere göre huni aşamaları" tablosu (.kcFnBox,
   aynı çip sınıfları): satırlar kategoriler, sütunlar modelin aşamaları (BL.hunis(): F / D / K, sadakatli modelde S; AIDA ve TOFU da
   F / D / K anahtarlarıyla); çipte 13.3 Blog + 13.4 Sosyal Paylaşımlar'da o kategori ve aşamadaki kayıt sayısı. Kayıt
   state.mk_cat_funnel = {norm(kategori adı): [aşama anahtarları]} (Pazarlama Kararları JSON'u; model değişince yalnız modelin aşamaları
   okunur, kayıt silinmez). Eşleme varsa kurala "Kategorilere göre huni aşamaları: Ad — Farkındalık, Değerlendirme; …"; kategori
   düzenleyicisinde .kcStat.kcFnStat. Öneri (GR_EXTRA, başlık "Huni aşaması"): eşleme başlamış ama aşaması atanmamış kategori; hiçbir
   kategoriye atanmamış aşama (o aşamada içerik üretilmez); 13.3 / 13.4'te eşlemede olmayan kategori + aşama bileşimindeki kayıtlar;
   "Satış mesajı yok" kategorisinde Karar (K) aşaması. Eşleme yoksa kural eki ve uyarı yok. */
const KC_FNK="mk_cat_funnel";
function kcFnStages(){let v=state.mk_funnel;if(!v||v==="none"||!window.BL||typeof window.BL.hunis!=="function")return [];let h=window.BL.hunis()||[];return h.map(([k,l])=>[k,String(l).replace(/^[A-Z]\s*—\s*/,"").trim()])}
function kcFnLinkOn(){let a=FI.mk_funnel,b=FI.mk_categories;return !!(a&&b&&shown(a)&&shown(b)&&kcFnStages().length)}
function kcFnMap(){let m=state[KC_FNK];return m&&typeof m==="object"&&!Array.isArray(m)?m:{}}
function kcFnOf(x){let S=kcFnStages().map(s=>s[0]),a=kcFnMap()[kcSrcKey(x)];return Array.isArray(a)?a.filter(v=>S.includes(v)):[]}
function kcFnLab(v){let o=kcFnStages().find(s=>s[0]===v);return o?o[1]:v}
function kcFnUsed(){return kcCats().some(x=>kcFnOf(x).length)}
function kcFnCount(x,st){let k=kcBtKey(x);if(!k)return 0;let c=id=>{let v=state[id];return v&&typeof v==="object"&&!Array.isArray(v)?Object.values(v).filter(r=>r&&r.kategori===k&&r.huni===st).length:0};return c("ip_blogs")+c("ip_posts")}
function kcFnText(){return kcCats().map(x=>{let a=kcFnOf(x);return a.length?kcClean(x.name)+" — "+a.map(kcFnLab).join(", "):""}).filter(Boolean).join("; ")}
function kcFnGaps(){let z={noS:[],unused:[],off:[],sale:[]};if(!kcFnLinkOn()||!kcFnUsed())return z;let C=kcCats(),S=kcFnStages(),used=new Set(C.flatMap(kcFnOf));
 z.noS=C.filter(x=>!kcFnOf(x).length).map(x=>kcClean(x.name));z.unused=S.filter(s=>!used.has(s[0])).map(s=>s[1]);
 C.forEach(x=>{let a=kcFnOf(x);S.forEach(([v,l])=>{let n=kcFnCount(x,v);if(n&&!a.includes(v))z.off.push(`${kcClean(x.name)} › ${l} (${n})`)});if(kcIsNoSale(x)&&a.includes("K"))z.sale.push(kcClean(x.name))});return z}
function kcFnBoxHtml(){if(!kcFnLinkOn())return "";let C=kcCats(),S=kcFnStages(),go=kcGo("mk_categories","İçerik Kategorileri’ne git →");
 if(!C.length)return `<div class="kcRel kcFnBox"><b>Kategorilere göre huni aşamaları</b> <span>İçerik Kategorileri girilince her kategorinin hangi huni aşamalarına hizmet ettiğini burada seçebilirsiniz.</span>${go}</div>`;
 let g=kcFnGaps(),warn=g.noS.length||g.unused.length||g.off.length||g.sale.length,
  rows=C.map(x=>{let a=kcFnOf(x),k=kcSrcKey(x),kq=E(JSON.stringify(k)),nm=kcClean(x.name);
   return `<div class="kcSrcRow" role="group" aria-label="${E(nm)} huni aşamaları"><span class="kcSrcName">${E(nm)}${kcCodeOf(x)?` <small>${E(kcCodeOf(x))}</small>`:""}</span><span class="kcSrcChips">`+
    S.map(([v,l])=>{let n=kcFnCount(x,v);return `<button type="button" class="kcSrcChip${a.includes(v)?" on":""}" data-fk="${E("fn|"+k+"|"+v)}" aria-pressed="${a.includes(v)}" data-v26="view" onclick="kcFnToggle(${kq},${E(JSON.stringify(v))})">${E(l)}${n?` <small>· ${n}</small>`:""}</button>`}).join("")+
    `</span><span class="kcSrcAct"><button type="button" class="linkBtn" data-fk="${E("fn|"+k+"|*")}" data-v26="view" onclick="kcFnAll(${kq},true)">Hepsi</button>${a.length?`<button type="button" class="linkBtn" data-fk="${E("fn|"+k+"|-")}" data-v26="view" onclick="kcFnAll(${kq},false)">Temizle</button>`:""}</span></div>`}).join("");
 let note=!kcFnUsed()?"Her kategorinin hangi huni aşamalarına hizmet ettiğini seçin (isteğe bağlı). Çipteki sayı İçerik Planlama › Blog Yazıları ve Sosyal Paylaşımlar'daki kayıtlardır."
  :[g.noS.length?`Aşaması atanmamış kategori: ${E(g.noS.join(", "))}.`:"",g.unused.length?`Hiçbir kategoriye atanmamış aşama: ${E(g.unused.join(", "))} — bu aşamada içerik üretilmeyecek.`:"",g.off.length?`Blog Yazıları / Sosyal Paylaşımlar'da eşlemede olmayan kayıtlar: ${E(g.off.join("; "))}.`:"",g.sale.length?`“Satış mesajı yok” kategorisinde Karar aşaması: ${E(g.sale.join(", "))}.`:""].filter(Boolean).join(" ")||"Bütün kategorilere aşama atandı; her aşamada en az bir kategori var.";
 return `<div class="kcRel kcFnBox${warn?" kcRel-warn":""}"><b>Kategorilere göre huni aşamaları</b> <span>${note}</span>${go}<div class="kcSrcList">${rows}</div></div>`}
function kcFnStatHtml(){if(!kcFnLinkOn()||!kcCats().length)return "";let C=kcCats(),n=C.filter(x=>kcFnOf(x).length).length,g=kcFnGaps(),go=kcGo("mk_funnel","Huni Modeli kararına git →");
 let m=!kcFnUsed()?"kategorilere henüz huni aşaması atanmadı (isteğe bağlı).":`huni aşaması atanan kategori: ${n} / ${C.length}.`+(g.unused.length?` Kategorisi olmayan aşama: ${E(g.unused.join(", "))}.`:"");
 let w=g.noS.length||g.unused.length||g.off.length||g.sale.length;return `<div class="kcStat kcFnStat kcStat-${kcFnUsed()&&w?"warn":kcFnUsed()?"ok":"none"}" aria-live="polite"><span>Huni: ${m}</span>${go}</div>`}
function kcFnWrite(k,a){let ae=document.activeElement,fk=ae&&ae.dataset?ae.dataset.fk:null;let m=Object.assign({},kcFnMap());if(a.length)m[k]=a;else delete m[k];if(Object.keys(m).length)state[KC_FNK]=m;else delete state[KC_FNK];save();renderRules();renderProgress();kcSync();
 try{if(!fk)return;let L=[...document.querySelectorAll(".kcFnBox [data-fk]")],t=L.find(x=>x.dataset.fk===fk)||L.find(x=>x.dataset.fk.startsWith(fk.split("|").slice(0,2).join("|")+"|"));if(t)t.focus()}catch(e){}}
function kcFnToggle(k,v){if(!requireProject())return;let a=(kcFnMap()[k]||[]).slice(),i=a.indexOf(v);if(i<0)a.push(v);else a.splice(i,1);let S=kcFnStages().map(s=>s[0]);kcFnWrite(k,S.filter(x=>a.includes(x)).concat(a.filter(x=>!S.includes(x))))}
function kcFnAll(k,on){if(!requireProject())return;let S=kcFnStages().map(s=>s[0]),keep=(kcFnMap()[k]||[]).filter(x=>!S.includes(x));kcFnWrite(k,on?S.concat(keep):keep)}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);
  (root||document).querySelectorAll('.field[data-field-id="mk_funnel"]').forEach(el=>{let old=el.querySelector(".kcFnBox"),h=kcFnBoxHtml();if(!h){if(old)old.remove();return}
   let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild;if(old){old.replaceWith(n);return}let o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)});
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcFnStat").forEach(x=>x.remove());let h=kcFnStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;
   let s=[...b.querySelectorAll(":scope>.kcStat")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})};
 const _ks=kcSync;kcSync=function(){_ks.apply(this,arguments);try{let f=FI.mk_funnel;if(f&&document.querySelector('.field[data-field-id="mk_funnel"] .rule'))kcRule(f)}catch(e){}};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_funnel")kcDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){let r=_sv.apply(this,arguments);if(id==="mk_funnel")kcSync();return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(f&&f.id==="mk_funnel"&&r&&kcFnLinkOn()){let t=kcFnText();if(t)r+=" Kategorilere göre huni aşamaları: "+t+"."}return r}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let g=kcFnGaps(),t="Huni aşaması",m=[g.noS.length?`Kategorilere göre huni aşamaları eşlemesinde aşaması atanmamış kategori var: ${g.noS.join(", ")}.`:"",
  g.unused.length?`Huni modelindeki şu aşamalara hiçbir kategori atanmamış; bu aşamada içerik üretilmeyecek: ${g.unused.join(", ")}.`:"",
  g.off.length?`Blog Yazıları / Sosyal Paylaşımlar'da eşlemede olmayan kategori ve aşama bileşiminde kayıtlar var: ${g.off.join("; ")}.`:"",
  g.sale.length?`“Satış mesajı yok” türündeki kategoriye Karar aşaması atanmış: ${g.sale.join(", ")} — Karar aşaması genellikle teklif ve CTA içerir.`:""].filter(Boolean).join(" ");
 return m?[{id:"mk_funnel",flag:"mk_categories",k:"Öneri",t,m},{id:"mk_categories",flag:"mk_funnel",k:"Öneri",t,m}]:[]});
/* Yayın Sıklığı ↔ İçerik Kategorileri bağlantısı (2026-12-15, kullanıcı isteği: "Yayın sıklığı kararını içerik kategorileriyle bağla").
   Blog Yayın Sıklığı (mk_blog_cadence; "Blog yok" dışında) ve Sosyal Medya Yayın Sıklığı (mk_social_cadence) kararlarının altında
   "Kategorilere göre blog / paylaşım payı" tablosu (.kcShBox): her kategori bir satır, yüzde kutusu (0–100), plan döneminde beklenen
   içerik sayısı (haftalık sayı × dönem haftası × pay; haftalık sayılar 12. menünün iş yükü hesabıyla aynı — KC_WK), 13.3 Blog / 13.4
   Sosyal Paylaşımlar'da o kategoride girilmiş kayıt sayısı; altta toplam ve "Eşit dağıt". Yazarken kutu yeniden çizilmez (odak
   kalır), satır hesapları ve toplam yerinde güncellenir. Kayıt state.mk_cat_share = {norm(kategori adı): {b: %, s: %}} (Pazarlama
   Kararları JSON'u; boşalınca silinir). Pay girilmişse kurala "Kategorilere göre blog payı: Ad %40 (dönemde ≈ 10 yazı), …".
   Kategori düzenleyicisinde .kcStat.kcShStat. Öneri (GR_EXTRA, başlık "Yayın payı"): pay girilmiş ve toplam %100 değil. */
const KC_SHK="mk_cat_share",KC_WK={b:{w2_3:2.5,w1:1,m2:24/52,m1:12/52},s:{w1_2:1.5,w3_4:3.5,w5:5,daily:7}},
 KC_CH={b:{f:"mk_blog_cadence",ad:"blog",bir:"yazı",rec:"ip_blogs",men:"Blog Yazıları'nda"},s:{f:"mk_social_cadence",ad:"paylaşım",bir:"paylaşım",rec:"ip_posts",men:"Sosyal Paylaşımlar'da"}};
function kcShOn(c){let k=KC_CH[c],a=FI[k.f],b=FI.mk_categories;return !!(a&&b&&shown(a)&&shown(b)&&KC_WK[c][state[k.f]])}
function kcShMap(){let m=state[KC_SHK];return m&&typeof m==="object"&&!Array.isArray(m)?m:{}}
function kcShOf(x,c){let o=kcShMap()[kcSrcKey(x)],v=o&&o[c];return typeof v==="number"&&isFinite(v)?v:null}
function kcShUsed(c){return kcShOn(c)&&kcCats().some(x=>kcShOf(x,c)!=null)}
function kcShSum(c){return kcCats().reduce((a,x)=>a+(kcShOf(x,c)||0),0)}
function kcShWeeks(){let P=window.BL&&typeof window.BL.period==="function"?window.BL.period():null;if(!P)return null;let d=(new Date(P[1])-new Date(P[0]))/864e5+1;return d>0?d/7:null}
function kcShExp(x,c){let w=kcShWeeks(),p=kcShOf(x,c);if(w==null||p==null)return null;return Math.round(KC_WK[c][state[KC_CH[c].f]]*w*p/100)}
function kcShRec(x,c){let k=kcBtKey(x),v=state[KC_CH[c].rec];if(!k||!v||typeof v!=="object"||Array.isArray(v))return 0;return Object.values(v).filter(r=>r&&r.kategori===k).length}
function kcShFmt(n){return String(Math.round(n*10)/10).replace(".",",")}
function kcShText(c){let L=kcCats().filter(x=>kcShOf(x,c)!=null);if(!L.length)return "";let k=KC_CH[c];return L.map(x=>{let e=kcShExp(x,c);return kcClean(x.name)+" %"+kcShFmt(kcShOf(x,c))+(e!=null?` (dönemde ≈ ${e} ${k.bir})`:"")}).join(", ")}
function kcShCells(x,c){let e=kcShExp(x,c),n=kcShRec(x,c),k=KC_CH[c];return (e!=null?`dönemde ≈ <b>${e}</b> ${k.bir}`:kcShOf(x,c)!=null?`<span class="kcShMuted">dönem girilmedi</span>`:"")+(n?` · ${k.men} ${n}`:"")}
function kcShFoot(c){let s=kcShSum(c),u=kcShUsed(c);return u?`Toplam <b>%${kcShFmt(s)}</b>${Math.abs(s-100)>0.05?` — %100 olmalı (${s<100?"%"+kcShFmt(100-s)+" eksik":"%"+kcShFmt(s-100)+" fazla"})`:" ✓"}`:"Pay girilmedi (isteğe bağlı)."}
function kcShBoxHtml(c){if(!kcShOn(c))return "";let C=kcCats(),k=KC_CH[c],go=kcGo("mk_categories","İçerik Kategorileri’ne git →");
 if(!C.length)return `<div class="kcRel kcShBox" data-ch="${c}"><b>Kategorilere göre ${k.ad} payı</b> <span>İçerik Kategorileri girilince her kategorinin ${k.ad} içindeki payını burada yazabilirsiniz.</span>${go}</div>`;
 let w=kcShWeeks(),wk=KC_WK[c][state[k.f]],s=kcShSum(c),bad=kcShUsed(c)&&Math.abs(s-100)>0.05,
  rows=C.map(x=>{let kk=kcSrcKey(x),p=kcShOf(x,c),nm=kcClean(x.name);return `<div class="kcShRow" data-k="${E(kk)}"><span class="kcSrcName">${E(nm)}${kcCodeOf(x)?` <small>${E(kcCodeOf(x))}</small>`:""}</span><label class="kcShIn"><input class="control" type="number" inputmode="decimal" min="0" max="100" step="5" value="${p==null?"":p}" aria-label="${E(nm)} ${k.ad} payı (%)" data-v26="view" oninput="kcShInput('${c}',this)"><span aria-hidden="true">%</span></label><span class="kcShCalc" aria-live="polite">${kcShCells(x,c)}</span></div>`}).join("");
 return `<div class="kcRel kcShBox${bad?" kcRel-warn":""}" data-ch="${c}"><b>Kategorilere göre ${k.ad} payı</b> <span>Her kategorinin ${k.ad} içindeki yüzde payı (isteğe bağlı). ${w!=null?`Plan dönemi ${kcShFmt(w)} hafta; bu sıklıkta haftada ≈ ${kcShFmt(wk)} ${k.bir}.`:"İçerik Planlama › Plan & Dönem'de başlangıç tarihi girilince beklenen sayılar hesaplanır."}</span>${go}<div class="kcSrcList">${rows}</div><div class="kcShFoot"><span class="kcShTot">${kcShFoot(c)}</span><button type="button" class="linkBtn" data-v26="view" onclick="kcShEven('${c}')">Eşit dağıt</button>${kcShUsed(c)?`<button type="button" class="linkBtn" data-v26="view" onclick="kcShClear('${c}')">Payları temizle</button>`:""}</div></div>`}
function kcShStatHtml(){if(!kcCats().length)return "";let P=["b","s"].filter(c=>kcShOn(c));if(!P.length||!P.some(kcShUsed))return "";
 let parts=P.map(c=>kcShUsed(c)?`${KC_CH[c].ad} %${kcShFmt(kcShSum(c))}`:`${KC_CH[c].ad} payı girilmedi`),bad=P.some(c=>kcShUsed(c)&&Math.abs(kcShSum(c)-100)>0.05);
 return `<div class="kcStat kcShStat kcStat-${bad?"warn":"ok"}" aria-live="polite"><span>Yayın payı: ${parts.join(" · ")}${bad?" — toplam %100 olmalı":""}.</span>${kcGo(P[0]==="b"?"mk_blog_cadence":"mk_social_cadence","Yayın Sıklığı kararına git →")}</div>`}
function kcShStore(k,c,v){let m=Object.assign({},kcShMap()),o=Object.assign({},m[k]||{});if(v==null)delete o[c];else o[c]=v;if(Object.keys(o).length)m[k]=o;else delete m[k];if(Object.keys(m).length)state[KC_SHK]=m;else delete state[KC_SHK]}
function kcShAfter(c){save();renderRules();renderProgress();try{let f=FI[KC_CH[c].f];if(f&&document.querySelector('.field[data-field-id="'+f.id+'"] .rule'))kcRule(f);
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcShStat").forEach(x=>x.remove());let h=kcShStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;let s=[...b.querySelectorAll(":scope>.kcStat")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})}catch(e){}}
function kcShInput(c,el){if(!requireProject()){refreshField(KC_CH[c].f);return}let row=el.closest(".kcShRow"),k=row.dataset.k,raw=String(el.value).replace(",",".").trim(),v=raw===""?null:Number(raw);
 if(v!=null&&!(isFinite(v)&&v>=0&&v<=100)){el.setAttribute("aria-invalid","true");return}el.removeAttribute("aria-invalid");kcShStore(k,c,v);
 let box=el.closest(".kcShBox"),x=kcCats().find(y=>kcSrcKey(y)===k);if(x)row.querySelector(".kcShCalc").innerHTML=kcShCells(x,c);
 let s=kcShSum(c),bad=kcShUsed(c)&&Math.abs(s-100)>0.05;box.querySelector(".kcShTot").innerHTML=kcShFoot(c);box.classList.toggle("kcRel-warn",bad);kcShAfter(c)}
function kcShEven(c){if(!requireProject())return;let C=kcCats();if(!C.length)return;let base=Math.floor(1000/C.length)/10,rest=Math.round((100-base*C.length)*10)/10;
 C.forEach((x,i)=>kcShStore(kcSrcKey(x),c,i===0?Math.round((base+rest)*10)/10:base));kcShAfter(c);kcSync()}
function kcShClear(c){if(!requireProject())return;kcCats().forEach(x=>kcShStore(kcSrcKey(x),c,null));kcShAfter(c);kcSync()}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);
  ["b","s"].forEach(c=>(root||document).querySelectorAll('.field[data-field-id="'+KC_CH[c].f+'"]').forEach(el=>{let old=el.querySelector(".kcShBox"),h=kcShBoxHtml(c);if(!h){if(old)old.remove();return}
   if(old&&old.contains(document.activeElement))return;let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild;if(old){old.replaceWith(n);return}let o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)}));
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcShStat").forEach(x=>x.remove());let h=kcShStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;
   let s=[...b.querySelectorAll(":scope>.kcStat")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})};
 const _ks=kcSync;kcSync=function(){_ks.apply(this,arguments);try{["mk_blog_cadence","mk_social_cadence"].forEach(id=>{let f=FI[id];if(f&&document.querySelector('.field[data-field-id="'+id+'"] .rule'))kcRule(f)})}catch(e){}};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_blog_cadence"||id==="mk_social_cadence")kcDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){let r=_sv.apply(this,arguments);if(id==="mk_blog_cadence"||id==="mk_social_cadence")kcSync();return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);let c=f&&f.id==="mk_blog_cadence"?"b":f&&f.id==="mk_social_cadence"?"s":null;if(c&&r&&kcShOn(c)){let t=kcShText(c);if(t)r+=` Kategorilere göre ${KC_CH[c].ad} payı: ${t}.`}return r}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let o=[];["b","s"].forEach(c=>{if(!kcShUsed(c))return;let s=kcShSum(c);if(Math.abs(s-100)<=0.05)return;let k=KC_CH[c],t="Yayın payı",
  m=`Kategorilere göre ${k.ad} paylarının toplamı %${kcShFmt(s)}; %100 olmalı (${s<100?"%"+kcShFmt(100-s)+" eksik":"%"+kcShFmt(s-100)+" fazla"}).`;
  o.push({id:k.f,flag:"mk_categories",k:"Öneri",t,m},{id:"mk_categories",flag:k.f,k:"Öneri",t,m})});return o});
/* İçerik Formatları ↔ İçerik Kategorileri bağlantısı (2026-12-15, kullanıcı isteği: "İçerik formatları kararını içerik kategorileriyle
   bağla"). İçerik Formatları (mk_formats, multiselect; Sosyal Medya) kararının altında "Kategorilere göre içerik formatları" tablosu
   (.kcFmBox, aynı çip sınıfları): satırlar kategoriler, sütunlar kararda seçili formatlar; çipte 13.4 Sosyal Paylaşımlar'da o kategori
   ve formattaki paylaşım sayısı (r.kategori + r.f). Kayıt state.mk_cat_formats = {norm(kategori adı): [format kodları]} (Pazarlama
   Kararları JSON'u). Eşleme varsa kurala "Kategorilere göre içerik formatları: Ad — Format, Format; …"; kategori düzenleyicisinde
   .kcStat.kcFmStat. Öneri (GR_EXTRA, başlık "İçerik formatı"): formatı atanmamış kategori, hiçbir kategoriye atanmamış format,
   13.4'te eşlemede olmayan kategori + format bileşimindeki paylaşımlar. Eşleme yoksa kural eki ve uyarı yok. */
const KC_FMK="mk_cat_formats";
function kcFmLinkOn(){let a=FI.mk_formats,b=FI.mk_categories;return !!(a&&b&&shown(a)&&shown(b))}
function kcFmSel(){let v=state.mk_formats;if(!Array.isArray(v))return [];let O=typeof opts==="function"?opts(FI.mk_formats):FI.mk_formats.options||[];return O.filter(o=>v.includes(o.value)).map(o=>[o.value,String(o.label).replace(/\s*\(önerilen\)\s*/i,"").trim()])}
function kcFmMap(){let m=state[KC_FMK];return m&&typeof m==="object"&&!Array.isArray(m)?m:{}}
function kcFmOf(x){let S=kcFmSel().map(s=>s[0]),a=kcFmMap()[kcSrcKey(x)];return Array.isArray(a)?a.filter(v=>S.includes(v)):[]}
function kcFmLab(v){let o=kcFmSel().find(s=>s[0]===v);return o?o[1]:v}
function kcFmUsed(){return kcCats().some(x=>kcFmOf(x).length)}
function kcFmCount(x,f){let k=kcBtKey(x),v=state.ip_posts;if(!k||!v||typeof v!=="object"||Array.isArray(v))return 0;return Object.values(v).filter(r=>r&&r.kategori===k&&r.f===f).length}
function kcFmText(){return kcCats().map(x=>{let a=kcFmOf(x);return a.length?kcClean(x.name)+" — "+a.map(kcFmLab).join(", "):""}).filter(Boolean).join("; ")}
function kcFmGaps(){let z={noF:[],unused:[],off:[]};if(!kcFmLinkOn()||!kcFmUsed())return z;let C=kcCats(),S=kcFmSel(),used=new Set(C.flatMap(kcFmOf));
 z.noF=C.filter(x=>!kcFmOf(x).length).map(x=>kcClean(x.name));z.unused=S.filter(s=>!used.has(s[0])).map(s=>s[1]);
 C.forEach(x=>{let a=kcFmOf(x);S.forEach(([v,l])=>{let n=kcFmCount(x,v);if(n&&!a.includes(v))z.off.push(`${kcClean(x.name)} › ${l} (${n})`)})});return z}
function kcFmBoxHtml(){if(!kcFmLinkOn())return "";let C=kcCats(),S=kcFmSel(),go=kcGo("mk_categories","İçerik Kategorileri’ne git →");
 if(!C.length||!S.length)return `<div class="kcRel kcFmBox"><b>Kategorilere göre içerik formatları</b> <span>${!C.length?"İçerik Kategorileri girilince her kategoride hangi formatların kullanılacağını burada seçebilirsiniz.":"Yukarıdan en az bir format seçin; sonra formatları kategorilere atayın."}</span>${!C.length?go:""}</div>`;
 let g=kcFmGaps(),warn=g.noF.length||g.unused.length||g.off.length,
  rows=C.map(x=>{let a=kcFmOf(x),k=kcSrcKey(x),kq=E(JSON.stringify(k)),nm=kcClean(x.name);
   return `<div class="kcSrcRow" role="group" aria-label="${E(nm)} içerik formatları"><span class="kcSrcName">${E(nm)}${kcCodeOf(x)?` <small>${E(kcCodeOf(x))}</small>`:""}</span><span class="kcSrcChips">`+
    S.map(([v,l])=>{let n=kcFmCount(x,v);return `<button type="button" class="kcSrcChip${a.includes(v)?" on":""}" data-fk="${E("fm|"+k+"|"+v)}" aria-pressed="${a.includes(v)}" data-v26="view" onclick="kcFmToggle(${kq},${E(JSON.stringify(v))})">${E(l)}${n?` <small>· ${n}</small>`:""}</button>`}).join("")+
    `</span><span class="kcSrcAct"><button type="button" class="linkBtn" data-fk="${E("fm|"+k+"|*")}" data-v26="view" onclick="kcFmAll(${kq},true)">Hepsi</button>${a.length?`<button type="button" class="linkBtn" data-fk="${E("fm|"+k+"|-")}" data-v26="view" onclick="kcFmAll(${kq},false)">Temizle</button>`:""}</span></div>`}).join("");
 let note=!kcFmUsed()?"Her kategoride hangi formatların kullanılacağını seçin (isteğe bağlı). Çipteki sayı İçerik Planlama › Sosyal Paylaşımlar'daki kayıtlardır."
  :[g.noF.length?`Formatı atanmamış kategori: ${E(g.noF.join(", "))}.`:"",g.unused.length?`Hiçbir kategoriye atanmamış format: ${E(g.unused.join(", "))}.`:"",g.off.length?`Sosyal Paylaşımlar'da eşlemede olmayan paylaşımlar: ${E(g.off.join("; "))}.`:""].filter(Boolean).join(" ")||"Bütün kategorilere format atandı.";
 return `<div class="kcRel kcFmBox${warn?" kcRel-warn":""}"><b>Kategorilere göre içerik formatları</b> <span>${note}</span>${go}<div class="kcSrcList">${rows}</div></div>`}
function kcFmStatHtml(){if(!kcFmLinkOn()||!kcCats().length)return "";let S=kcFmSel();if(!S.length&&!kcFmUsed())return "";let C=kcCats(),n=C.filter(x=>kcFmOf(x).length).length,g=kcFmGaps(),go=kcGo("mk_formats","İçerik Formatları kararına git →");
 let m=!S.length?"İçerik Formatları kararında format seçilmedi.":!kcFmUsed()?`${S.length} format seçili; kategorilere henüz atanmadı (isteğe bağlı).`:`format atanan kategori: ${n} / ${C.length}.`+(g.noF.length?` Formatı olmayan: ${E(g.noF.join(", "))}.`:"");
 let w=g.noF.length||g.unused.length||g.off.length;return `<div class="kcStat kcFmStat kcStat-${kcFmUsed()&&w?"warn":kcFmUsed()?"ok":"none"}" aria-live="polite"><span>İçerik formatları: ${m}</span>${go}</div>`}
function kcFmWrite(k,a){let ae=document.activeElement,fk=ae&&ae.dataset?ae.dataset.fk:null;let m=Object.assign({},kcFmMap());if(a.length)m[k]=a;else delete m[k];if(Object.keys(m).length)state[KC_FMK]=m;else delete state[KC_FMK];save();renderRules();renderProgress();kcSync();
 try{if(!fk)return;let L=[...document.querySelectorAll(".kcFmBox [data-fk]")],t=L.find(x=>x.dataset.fk===fk)||L.find(x=>x.dataset.fk.startsWith(fk.split("|").slice(0,2).join("|")+"|"));if(t)t.focus()}catch(e){}}
function kcFmToggle(k,v){if(!requireProject())return;let a=(kcFmMap()[k]||[]).slice(),i=a.indexOf(v);if(i<0)a.push(v);else a.splice(i,1);let S=kcFmSel().map(s=>s[0]);kcFmWrite(k,S.filter(x=>a.includes(x)).concat(a.filter(x=>!S.includes(x))))}
function kcFmAll(k,on){if(!requireProject())return;let S=kcFmSel().map(s=>s[0]),keep=(kcFmMap()[k]||[]).filter(x=>!S.includes(x));kcFmWrite(k,on?S.concat(keep):keep)}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);
  (root||document).querySelectorAll('.field[data-field-id="mk_formats"]').forEach(el=>{let old=el.querySelector(".kcFmBox"),h=kcFmBoxHtml();if(!h){if(old)old.remove();return}
   let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild;if(old){old.replaceWith(n);return}let o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)});
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcFmStat").forEach(x=>x.remove());let h=kcFmStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;
   let s=[...b.querySelectorAll(":scope>.kcStat")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})};
 const _ks=kcSync;kcSync=function(){_ks.apply(this,arguments);try{let f=FI.mk_formats;if(f&&document.querySelector('.field[data-field-id="mk_formats"] .rule'))kcRule(f)}catch(e){}};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_formats")kcDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){let r=_sv.apply(this,arguments);if(id==="mk_formats")kcSync();return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(f&&f.id==="mk_formats"&&r&&kcFmLinkOn()){let t=kcFmText();if(t)r+=" Kategorilere göre içerik formatları: "+t+"."}return r}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let g=kcFmGaps(),t="İçerik formatı",m=[g.noF.length?`Kategorilere göre içerik formatları eşlemesinde formatı atanmamış kategori var: ${g.noF.join(", ")}.`:"",
  g.unused.length?`İçerik Formatları'nda seçili ama hiçbir kategoriye atanmamış format var: ${g.unused.join(", ")}.`:"",
  g.off.length?`Sosyal Paylaşımlar'da eşlemede olmayan kategori ve format bileşiminde paylaşımlar var: ${g.off.join("; ")}.`:""].filter(Boolean).join(" ");
 return m?[{id:"mk_formats",flag:"mk_categories",k:"Öneri",t,m},{id:"mk_categories",flag:"mk_formats",k:"Öneri",t,m}]:[]});
/* Mecralar ↔ İçerik Kategorileri bağlantısı (2026-12-15, kullanıcı isteği: "Mecralar kararını içerik kategorileriyle bağla").
   Mecralar (mk_platforms, multiselect; Sosyal Medya) kararının altında "Kategorilere göre mecralar" tablosu (.kcPlBox, aynı çip
   sınıfları): satırlar kategoriler, sütunlar kararda seçili mecralar. 13.4 paylaşım kayıtları mecra tutmadığı için çipte sayı yok.
   Kayıt state.mk_cat_platforms = {norm(kategori adı): [mecra değerleri]} (Pazarlama Kararları JSON'u; karardan çıkan mecra okunmaz,
   kayıt silinmez). Eşleme varsa kurala "Kategorilere göre mecralar: Ad — Mecra, Mecra; …"; kategori düzenleyicisinde
   .kcStat.kcPlStat. Öneri (GR_EXTRA, başlık "Mecra"): mecrası atanmamış kategori, hiçbir kategoriye atanmamış mecra. Eşleme yoksa
   kural eki ve uyarı yok. */
const KC_PLK="mk_cat_platforms";
function kcPlLinkOn(){let a=FI.mk_platforms,b=FI.mk_categories;return !!(a&&b&&shown(a)&&shown(b))}
function kcPlSel(){let v=state.mk_platforms;if(!Array.isArray(v))return [];let O=typeof opts==="function"?opts(FI.mk_platforms):FI.mk_platforms.options||[];return O.filter(o=>v.includes(o.value)).map(o=>[o.value,String(o.label).replace(/\s*\(önerilen\)\s*/i,"").trim()])}
function kcPlMap(){let m=state[KC_PLK];return m&&typeof m==="object"&&!Array.isArray(m)?m:{}}
function kcPlOf(x){let S=kcPlSel().map(s=>s[0]),a=kcPlMap()[kcSrcKey(x)];return Array.isArray(a)?a.filter(v=>S.includes(v)):[]}
function kcPlLab(v){let o=kcPlSel().find(s=>s[0]===v);return o?o[1]:v}
function kcPlUsed(){return kcCats().some(x=>kcPlOf(x).length)}
function kcPlText(){return kcCats().map(x=>{let a=kcPlOf(x);return a.length?kcClean(x.name)+" — "+a.map(kcPlLab).join(", "):""}).filter(Boolean).join("; ")}
function kcPlGaps(){let z={noP:[],unused:[]};if(!kcPlLinkOn()||!kcPlUsed())return z;let C=kcCats(),S=kcPlSel(),used=new Set(C.flatMap(kcPlOf));
 z.noP=C.filter(x=>!kcPlOf(x).length).map(x=>kcClean(x.name));z.unused=S.filter(s=>!used.has(s[0])).map(s=>s[1]);return z}
function kcPlBoxHtml(){if(!kcPlLinkOn())return "";let C=kcCats(),S=kcPlSel(),go=kcGo("mk_categories","İçerik Kategorileri’ne git →");
 if(!C.length||!S.length)return `<div class="kcRel kcPlBox"><b>Kategorilere göre mecralar</b> <span>${!C.length?"İçerik Kategorileri girilince her kategorinin hangi mecralarda paylaşılacağını burada seçebilirsiniz.":"Yukarıdan en az bir mecra seçin; sonra mecraları kategorilere atayın."}</span>${!C.length?go:""}</div>`;
 let g=kcPlGaps(),warn=g.noP.length||g.unused.length,
  rows=C.map(x=>{let a=kcPlOf(x),k=kcSrcKey(x),kq=E(JSON.stringify(k)),nm=kcClean(x.name);
   return `<div class="kcSrcRow" role="group" aria-label="${E(nm)} mecraları"><span class="kcSrcName">${E(nm)}${kcCodeOf(x)?` <small>${E(kcCodeOf(x))}</small>`:""}</span><span class="kcSrcChips">`+
    S.map(([v,l])=>`<button type="button" class="kcSrcChip${a.includes(v)?" on":""}" data-fk="${E("pl|"+k+"|"+v)}" aria-pressed="${a.includes(v)}" data-v26="view" onclick="kcPlToggle(${kq},${E(JSON.stringify(v))})">${E(l)}</button>`).join("")+
    `</span><span class="kcSrcAct"><button type="button" class="linkBtn" data-fk="${E("pl|"+k+"|*")}" data-v26="view" onclick="kcPlAll(${kq},true)">Hepsi</button>${a.length?`<button type="button" class="linkBtn" data-fk="${E("pl|"+k+"|-")}" data-v26="view" onclick="kcPlAll(${kq},false)">Temizle</button>`:""}</span></div>`}).join("");
 let note=!kcPlUsed()?"Her kategorinin hangi mecralarda paylaşılacağını seçin (isteğe bağlı)."
  :[g.noP.length?`Mecrası atanmamış kategori: ${E(g.noP.join(", "))}.`:"",g.unused.length?`Hiçbir kategoriye atanmamış mecra: ${E(g.unused.join(", "))}.`:""].filter(Boolean).join(" ")||"Bütün kategorilere mecra atandı; her mecrada en az bir kategori var.";
 return `<div class="kcRel kcPlBox${warn?" kcRel-warn":""}"><b>Kategorilere göre mecralar</b> <span>${note}</span>${go}<div class="kcSrcList">${rows}</div></div>`}
function kcPlStatHtml(){if(!kcPlLinkOn()||!kcCats().length)return "";let S=kcPlSel();if(!S.length&&!kcPlUsed())return "";let C=kcCats(),n=C.filter(x=>kcPlOf(x).length).length,g=kcPlGaps(),go=kcGo("mk_platforms","Mecralar kararına git →");
 let m=!S.length?"Mecralar kararında mecra seçilmedi.":!kcPlUsed()?`${S.length} mecra seçili; kategorilere henüz atanmadı (isteğe bağlı).`:`mecra atanan kategori: ${n} / ${C.length}.`+(g.noP.length?` Mecrası olmayan: ${E(g.noP.join(", "))}.`:"");
 let w=g.noP.length||g.unused.length;return `<div class="kcStat kcPlStat kcStat-${kcPlUsed()&&w?"warn":kcPlUsed()?"ok":"none"}" aria-live="polite"><span>Mecralar: ${m}</span>${go}</div>`}
function kcPlWrite(k,a){let ae=document.activeElement,fk=ae&&ae.dataset?ae.dataset.fk:null;let m=Object.assign({},kcPlMap());if(a.length)m[k]=a;else delete m[k];if(Object.keys(m).length)state[KC_PLK]=m;else delete state[KC_PLK];save();renderRules();renderProgress();kcSync();
 try{if(!fk)return;let L=[...document.querySelectorAll(".kcPlBox [data-fk]")],t=L.find(x=>x.dataset.fk===fk)||L.find(x=>x.dataset.fk.startsWith(fk.split("|").slice(0,2).join("|")+"|"));if(t)t.focus()}catch(e){}}
function kcPlToggle(k,v){if(!requireProject())return;let a=(kcPlMap()[k]||[]).slice(),i=a.indexOf(v);if(i<0)a.push(v);else a.splice(i,1);let S=kcPlSel().map(s=>s[0]);kcPlWrite(k,S.filter(x=>a.includes(x)).concat(a.filter(x=>!S.includes(x))))}
function kcPlAll(k,on){if(!requireProject())return;let S=kcPlSel().map(s=>s[0]),keep=(kcPlMap()[k]||[]).filter(x=>!S.includes(x));kcPlWrite(k,on?S.concat(keep):keep)}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);
  (root||document).querySelectorAll('.field[data-field-id="mk_platforms"]').forEach(el=>{let old=el.querySelector(".kcPlBox"),h=kcPlBoxHtml();if(!h){if(old)old.remove();return}
   let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild;if(old){old.replaceWith(n);return}let o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)});
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcPlStat").forEach(x=>x.remove());let h=kcPlStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;
   let s=[...b.querySelectorAll(":scope>.kcStat")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})};
 const _ks=kcSync;kcSync=function(){_ks.apply(this,arguments);try{let f=FI.mk_platforms;if(f&&document.querySelector('.field[data-field-id="mk_platforms"] .rule'))kcRule(f)}catch(e){}};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_platforms")kcDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){let r=_sv.apply(this,arguments);if(id==="mk_platforms")kcSync();return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(f&&f.id==="mk_platforms"&&r&&kcPlLinkOn()){let t=kcPlText();if(t)r+=" Kategorilere göre mecralar: "+t+"."}return r}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let g=kcPlGaps(),t="Mecra",m=[g.noP.length?`Kategorilere göre mecralar eşlemesinde mecrası atanmamış kategori var: ${g.noP.join(", ")}.`:"",
  g.unused.length?`Mecralar'da seçili ama hiçbir kategoriye atanmamış mecra var: ${g.unused.join(", ")}.`:""].filter(Boolean).join(" ");
 return m?[{id:"mk_platforms",flag:"mk_categories",k:"Öneri",t,m},{id:"mk_categories",flag:"mk_platforms",k:"Öneri",t,m}]:[]});
/* Etiket Politikası ↔ İçerik Kategorileri bağlantısı (2026-12-15, kullanıcı isteği: "Etiket politikası kararını içerik kategorileriyle
   bağla"). Etiket Politikası (mk_hashtags, select; "Etiket kullanılmaz" dışında) kararının altında "Kategori etiketleri" tablosu
   (.kcHtBox): kategori başına bir etiket kutusu (#Etiket; yazarken kutu yeniden çizilmez), satırda 13.4 Sosyal Paylaşımlar'da o
   kategorideki paylaşım sayısı ve etiketi taşımayanların sayısı, satır altında biçim uyarısı. Kayıt state.mk_cat_hashtags =
   {norm(kategori adı): "#Etiket"} (Pazarlama Kararları JSON'u). Etiket girilmişse kurala "Kategori etiketleri: Ad #Etiket; …";
   kategori düzenleyicisinde .kcStat.kcHtStat. Öneri (GR_EXTRA, başlık "Kategori etiketi"): biçimi hatalı etiket (# ile başlamalı,
   boşluk ve noktalama yok), iki kategoride aynı etiket, marka etiketiyle aynı, politika "Yalnız marka etiketi" iken kategori etiketi,
   seri kategoride etiket yok (etiket girilmeye başlanmışsa), Özel gün kategorisinde etiket (anma ve yas paylaşımlarına etiket
   eklenmez), 13.4'te etiketi taşımayan paylaşımlar. Etiket girilmemişse kural eki ve uyarı yok. */
const KC_HTK="mk_cat_hashtags",KC_HT_RE=/^#[\p{L}\p{N}_]+$/u;
function kcHtLinkOn(){let a=FI.mk_hashtags,b=FI.mk_categories;return !!(a&&b&&shown(a)&&shown(b)&&state.mk_hashtags&&state.mk_hashtags!=="none")}
function kcHtMap(){let m=state[KC_HTK];return m&&typeof m==="object"&&!Array.isArray(m)?m:{}}
function kcHtOf(x){let v=kcHtMap()[kcSrcKey(x)];return typeof v==="string"&&v.trim()?v.trim():""}
function kcHtUsed(){return kcHtLinkOn()&&kcCats().some(x=>kcHtOf(x))}
function kcHtPosts(x){let k=kcBtKey(x),v=state.ip_posts;if(!k||!v||typeof v!=="object"||Array.isArray(v))return [];return Object.values(v).filter(r=>r&&r.kategori===k)}
function kcHtMiss(x){let t=kcHtOf(x);if(!t)return 0;let lt=t.toLocaleLowerCase("tr");return kcHtPosts(x).filter(r=>!String(r.tags||"").toLocaleLowerCase("tr").split(/\s+/).includes(lt)).length}
function kcHtBad(t){return !!t&&!KC_HT_RE.test(t)}
function kcHtRowWarn(x){let t=kcHtOf(x);if(!t)return "";let o=[];if(kcHtBad(t))o.push("Etiket # ile başlamalı; boşluk ve noktalama içermemeli (örnek #HaftanınİpucuMarka).");
 let lt=t.toLocaleLowerCase("tr");if(kcCats().some(y=>kcSrcKey(y)!==kcSrcKey(x)&&kcHtOf(y).toLocaleLowerCase("tr")===lt))o.push("Bu etiket başka bir kategoride de var.");
 let b=String(state.mk_brand_hashtag||"").trim().toLocaleLowerCase("tr");if(b&&b===lt)o.push("Marka etiketiyle aynı; kategoriye ayrı bir etiket verin.");
 if(kcIsDayName(x))o.push("Anma ve yas paylaşımlarına etiket eklenmez; bu etiketi yalnız kutlama ve ticari özel günlerde kullanın.");return o.join(" ")}
function kcHtText(){return kcCats().map(x=>kcHtOf(x)?kcClean(x.name)+" "+kcHtOf(x):"").filter(Boolean).join("; ")}
function kcHtGaps(){let z={bad:[],dup:[],brand:[],only:[],ser:[],day:[],miss:[]};if(!kcHtUsed())return z;let C=kcCats(),seen={},b=String(state.mk_brand_hashtag||"").trim().toLocaleLowerCase("tr");
 C.forEach(x=>{let t=kcHtOf(x),nm=kcClean(x.name);if(!t){if(kcIsSer(x))z.ser.push(nm);return}let lt=t.toLocaleLowerCase("tr");if(kcHtBad(t))z.bad.push(`${nm} (${t})`);
  (seen[lt]=seen[lt]||[]).push(nm);if(b&&lt===b)z.brand.push(nm);if(kcIsDayName(x))z.day.push(nm);let n=kcHtMiss(x);if(n)z.miss.push(`${nm} (${n})`)});
 Object.values(seen).forEach(L=>{if(L.length>1)z.dup.push(L.join(" / "))});if(state.mk_hashtags==="brand")z.only=C.filter(x=>kcHtOf(x)).map(x=>kcClean(x.name));return z}
function kcHtRowCalc(x){let P=kcHtPosts(x),n=kcHtMiss(x);return P.length?`Sosyal Paylaşımlar'da ${P.length} paylaşım${n?` · <b>${n}</b> paylaşımda etiket yok`:kcHtOf(x)?" · hepsinde var":""}`:""}
function kcHtFoot(){let g=kcHtGaps(),o=[g.bad.length?`Biçimi hatalı: ${E(g.bad.join(", "))}.`:"",g.dup.length?`Aynı etiket: ${E(g.dup.join("; "))}.`:"",g.brand.length?`Marka etiketiyle aynı: ${E(g.brand.join(", "))}.`:"",
  g.only.length?"Politika “Yalnız marka etiketi”; kategori etiketleri kullanılacaksa politikayı “Marka etiketi + 3–5 konu etiketi” yapın.":"",g.ser.length?`Etiketi olmayan seri kategori: ${E(g.ser.join(", "))}.`:"",g.miss.length?`Sosyal Paylaşımlar'da etiketi taşımayan paylaşımlar: ${E(g.miss.join(", "))}.`:""].filter(Boolean);
 return !kcHtUsed()?"Etiket girilmedi (isteğe bağlı). Seri kategoriler için ayrı bir etiket takipçinin seriyi bulmasını kolaylaştırır.":o.join(" ")||"Kategori etiketleri tutarlı."}
function kcHtWarnOn(){let g=kcHtGaps();return !!(g.bad.length||g.dup.length||g.brand.length||g.only.length||g.ser.length||g.miss.length)}
function kcHtBoxHtml(){if(!kcHtLinkOn())return "";let C=kcCats(),go=kcGo("mk_categories","İçerik Kategorileri’ne git →");
 if(!C.length)return `<div class="kcRel kcHtBox"><b>Kategori etiketleri</b> <span>İçerik Kategorileri girilince her kategoriye ayrı bir etiket yazabilirsiniz.</span>${go}</div>`;
 let rows=C.map(x=>{let k=kcSrcKey(x),t=kcHtOf(x),nm=kcClean(x.name),w=kcHtRowWarn(x);return `<div class="kcShRow kcHtRow" data-k="${E(k)}"><span class="kcSrcName">${E(nm)}${kcCodeOf(x)?` <small>${E(kcCodeOf(x))}</small>`:""}${kcIsSer(x)?` <small>· seri</small>`:""}</span><label class="kcShIn kcHtIn"><input class="control" type="text" autocomplete="off" spellcheck="false" maxlength="60" placeholder="#Etiket" value="${E(t)}" aria-label="${E(nm)} kategori etiketi" aria-invalid="${kcHtBad(t)}" data-v26="view" oninput="kcHtInput(this)"></label><span class="kcShCalc" aria-live="polite">${kcHtRowCalc(x)}</span><small class="kcHtWarn"${w?"":" hidden"}>${E(w)}</small></div>`}).join("");
 return `<div class="kcRel kcHtBox${kcHtWarnOn()?" kcRel-warn":""}"><b>Kategori etiketleri</b> <span class="kcHtNote">${kcHtFoot()}</span>${go}<div class="kcSrcList">${rows}</div></div>`}
function kcHtStatHtml(){if(!kcHtLinkOn()||!kcCats().length||!kcHtUsed())return "";let C=kcCats(),n=C.filter(x=>kcHtOf(x)).length;
 return `<div class="kcStat kcHtStat kcStat-${kcHtWarnOn()?"warn":"ok"}" aria-live="polite"><span>Kategori etiketleri: etiketi olan kategori ${n} / ${C.length}.</span>${kcGo("mk_hashtags","Etiket Politikası kararına git →")}</div>`}
function kcHtInput(el){if(!requireProject()){refreshField("mk_hashtags");return}let row=el.closest(".kcHtRow"),k=row.dataset.k,v=String(el.value).trim(),m=Object.assign({},kcHtMap());
 if(v)m[k]=v;else delete m[k];if(Object.keys(m).length)state[KC_HTK]=m;else delete state[KC_HTK];
 el.setAttribute("aria-invalid",String(kcHtBad(v)));let box=el.closest(".kcHtBox");box.querySelectorAll(".kcHtRow").forEach(r=>{let x=kcCats().find(y=>kcSrcKey(y)===r.dataset.k);if(!x)return;let w=kcHtRowWarn(x),s=r.querySelector(".kcHtWarn");s.textContent=w;s.hidden=!w;r.querySelector(".kcShCalc").innerHTML=kcHtRowCalc(x)});
 box.querySelector(".kcHtNote").innerHTML=kcHtFoot();box.classList.toggle("kcRel-warn",kcHtWarnOn());save();renderRules();renderProgress();
 try{let f=FI.mk_hashtags;if(f&&document.querySelector('.field[data-field-id="mk_hashtags"] .rule'))kcRule(f);
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcHtStat").forEach(x=>x.remove());let h=kcHtStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;let s=[...b.querySelectorAll(":scope>.kcStat")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})}catch(e){}}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);
  (root||document).querySelectorAll('.field[data-field-id="mk_hashtags"]').forEach(el=>{let old=el.querySelector(".kcHtBox"),h=kcHtBoxHtml();if(!h){if(old)old.remove();return}
   if(old&&old.contains(document.activeElement))return;let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild;if(old){old.replaceWith(n);return}let o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)});
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcHtStat").forEach(x=>x.remove());let h=kcHtStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;
   let s=[...b.querySelectorAll(":scope>.kcStat")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})};
 const _ks=kcSync;kcSync=function(){_ks.apply(this,arguments);try{let f=FI.mk_hashtags;if(f&&document.querySelector('.field[data-field-id="mk_hashtags"] .rule'))kcRule(f)}catch(e){}};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_hashtags"||id==="mk_brand_hashtag")kcDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){let r=_sv.apply(this,arguments);if(id==="mk_hashtags")kcSync();return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(f&&f.id==="mk_hashtags"&&r&&kcHtLinkOn()){let t=kcHtText();if(t)r+=" Kategori etiketleri: "+t+"."}return r}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let g=kcHtGaps(),t="Kategori etiketi",m=[g.bad.length?`Biçimi hatalı kategori etiketi (# ile başlamalı; boşluk ve noktalama yok): ${g.bad.join(", ")}.`:"",
  g.dup.length?`Birden çok kategoride aynı etiket: ${g.dup.join("; ")}.`:"",g.brand.length?`Kategori etiketi marka etiketiyle aynı: ${g.brand.join(", ")}.`:"",
  g.only.length?`Etiket Politikası “Yalnız marka etiketi” ama kategori etiketi girilmiş: ${g.only.join(", ")}.`:"",g.ser.length?`Etiketi olmayan seri kategori: ${g.ser.join(", ")}.`:"",
  g.day.length?`Özel gün kategorisinde etiket var (${g.day.join(", ")}); anma ve yas paylaşımlarına etiket eklenmez.`:"",g.miss.length?`Sosyal Paylaşımlar'da kategori etiketini taşımayan paylaşımlar: ${g.miss.join(", ")}.`:""].filter(Boolean).join(" ");
 return m?[{id:"mk_hashtags",flag:"mk_categories",k:"Öneri",t,m},{id:"mk_categories",flag:"mk_hashtags",k:"Öneri",t,m}]:[]});
/* Kategori adı değişince eşlemelerin korunması (2026-12-15, kullanıcı isteği: "Kategori adı değişince eşlemeleri koru").
   Eşlemeler (mk_cat_sources, mk_cat_types, mk_cat_modules, mk_cat_funnel, mk_cat_share, mk_cat_formats, mk_cat_platforms,
   mk_cat_hashtags, mk_cat_dl) norm(kategori adı) anahtarıyla, 13.3 Blog / 13.4 Sosyal Paylaşımlar / 13.7 Mailing kayıtları
   (ip_blogs, ip_posts, ip_mails › kategori) mkSlug(kategori adı) anahtarıyla tutulur; ad değişince ikisi de kopuyordu. Her kategori
   satırı çizildiği anki anahtarı data-ok'ta taşır; kcSave her yazımda (kcRenameScan) satırın yeni adını eski anahtarla karşılaştırır
   ve farklıysa eşlemeleri ve kayıtların kategori anahtarını yeni ada taşır (kcRenameKeys). Ad geçici olarak boşaltılırsa (silip
   yeniden yazma) eski anahtar satırda bekler. Yeni ad başka bir satırın adıyla aynıysa taşınmaz (birleştirme yapılmaz). Silinen
   kategorilerin eşlemeleri kalır; kategori düzenleyicisinde .kcStat.kcOrStat "Listede olmayan N kategorinin eşlemesi duruyor ·
   Temizle" (kcOrphClear; kayıtlara dokunmaz). */
const KC_MAPK=["mk_cat_sources","mk_cat_types","mk_cat_modules","mk_cat_funnel","mk_cat_share","mk_cat_formats","mk_cat_platforms","mk_cat_hashtags"],KC_RECK=["ip_blogs","ip_posts","ip_mails"];
function kcSlugOf(k){return String(k||"").replace(/ /g,"-")}
function kcRenameKeys(o,n){if(!o||!n||o===n)return;
 KC_MAPK.forEach(K=>{let m=state[K];if(!m||typeof m!=="object"||Array.isArray(m)||!(o in m)||(n in m))return;let c=Object.assign({},m);c[n]=c[o];delete c[o];state[K]=c});
 let dl=state.mk_cat_dl;if(Array.isArray(dl)&&dl.includes(o)&&!dl.includes(n))state.mk_cat_dl=dl.map(x=>x===o?n:x);
 let os=kcSlugOf(o),ns=kcSlugOf(n);if(os===ns)return;
 KC_RECK.forEach(K=>{let v=state[K];if(!v||typeof v!=="object"||Array.isArray(v))return;let ch=false,c={};Object.keys(v).forEach(id=>{let r=v[id];if(r&&typeof r==="object"&&r.kategori===os){c[id]=Object.assign({},r,{kategori:ns});ch=true}else c[id]=r});if(ch)state[K]=c})}
function kcRenameScan(b){if(!b)return false;let R=[...b.querySelectorAll(".kcRow")],keys=R.map(r=>norm(kcClean(r.querySelector(".kcName").value))),moved=false;
 R.forEach((r,i)=>{let ok=r.dataset.ok||"",nk=keys[i];if(!nk||nk===ok)return;if(!ok){r.dataset.ok=nk;return}
  if(keys.some((k,j)=>j!==i&&k===nk))return;let olds=R.some((x,j)=>j!==i&&(x.dataset.ok||"")===nk);if(olds)return;
  kcRenameKeys(ok,nk);r.dataset.ok=nk;moved=true});return moved}
function kcOrphans(){let live=new Set(kcCats().map(kcSrcKey)),o=new Set();document.querySelectorAll(".kcBox .kcRow").forEach(r=>{if(r.dataset.ok)live.add(r.dataset.ok)});KC_MAPK.forEach(K=>{let m=state[K];if(m&&typeof m==="object"&&!Array.isArray(m))Object.keys(m).forEach(k=>{if(!live.has(k))o.add(k)})});
 (Array.isArray(state.mk_cat_dl)?state.mk_cat_dl:[]).forEach(k=>{if(!live.has(k))o.add(k)});return [...o]}
function kcOrStatHtml(){let o=kcOrphans();if(!o.length||!kcCats().length)return "";return `<div class="kcStat kcOrStat kcStat-none" aria-live="polite"><span>Listede olmayan ${o.length} kategorinin eşlemesi duruyor (silinmiş ya da adı başka yerde değişmiş): ${E(o.join(", "))}.</span><button type="button" class="linkBtn" data-v26="view" onclick="kcOrphClear()">Bu eşlemeleri temizle</button></div>`}
function kcOrphClear(){if(!requireProject())return;let live=new Set(kcCats().map(kcSrcKey));KC_MAPK.forEach(K=>{let m=state[K];if(!m||typeof m!=="object"||Array.isArray(m))return;let c={};Object.keys(m).forEach(k=>{if(live.has(k))c[k]=m[k]});if(Object.keys(c).length)state[K]=c;else delete state[K]});
 if(Array.isArray(state.mk_cat_dl)){let a=state.mk_cat_dl.filter(k=>live.has(k));if(a.length)state.mk_cat_dl=a;else delete state.mk_cat_dl}save();renderRules();renderProgress();kcSync()}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcOrStat").forEach(x=>x.remove());let h=kcOrStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;
  let s=[...b.querySelectorAll(":scope>.kcStat")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})}}
/* Kategori özet kartı (2026-12-15, kullanıcı isteği: "Kategori özet kartını ekle"). İçerik Kategorileri düzenleyicisinin altında
   açılır <details class="kcSum"> "Kategori özeti": kategori başına bir kart (ad, kod, seri / satış mesajı yok etiketleri) ve o
   kategorinin bütün eşlemeleri — yayın payı (blog / paylaşım), huni aşamaları, yazı türleri, hizmet yazısı modülleri, konu kaynakları,
   içerik formatları, mecralar, kategori etiketi, indirilebilir içerik, özel gün içeriklerinin gittiği kategori — ve 13.3 / 13.4 / 13.7
   kayıt sayıları. Yalnız ilgili karar görünür ve en az bir kategoride değeri olan satırlar çizilir; satır başlığı ilgili karara gider.
   "Özeti kopyala" Markdown tablo üretir. Açık / kapalı durumu oturumluk (KC_SUM_OPEN; eşleme varsa ilk çizimde açık). Yalnız görünüm:
   kural, prompt, kayıt değişmez. */
let KC_SUM_OPEN=null;
function kcSumDims(){let L=[];const add=(lab,fid,on,val)=>{if(on)L.push({lab,fid,val})};
 add("Blog payı","mk_blog_cadence",kcShOn("b"),x=>{let p=kcShOf(x,"b"),e=kcShExp(x,"b");return p==null?"":"%"+kcShFmt(p)+(e!=null?` (≈ ${e} yazı)`:"")});
 add("Paylaşım payı","mk_social_cadence",kcShOn("s"),x=>{let p=kcShOf(x,"s"),e=kcShExp(x,"s");return p==null?"":"%"+kcShFmt(p)+(e!=null?` (≈ ${e} paylaşım)`:"")});
 add("Huni","mk_funnel",kcFnLinkOn(),x=>kcFnOf(x).map(kcFnLab).join(", "));
 add("Yazı türleri","mk_blog_types",kcBtLinkOn(),x=>kcBtOf(x).map(kcBtLab).join(", "));
 add("Hizmet yazısı modülleri","mk_blog_service_modules",kcMdLinkOn(),x=>kcMdOf(x).map(kcMdLab).join(", "));
 add("Konu kaynakları","mk_topic_sources",kcSrcLinkOn(),x=>kcSrcOf(x).map(kcSrcLab).join(", "));
 add("İçerik formatları","mk_formats",kcFmLinkOn(),x=>kcFmOf(x).map(kcFmLab).join(", "));
 add("Mecralar","mk_platforms",kcPlLinkOn(),x=>kcPlOf(x).map(kcPlLab).join(", "));
 add("Kategori etiketi","mk_hashtags",kcHtLinkOn(),x=>kcHtOf(x));
 add("İndirilebilir içerik","mk_lead_magnet",kcDlLinkOn()&&state.mk_lead_magnet===true,x=>kcDlOn(x)?"Sunulur":"");
 add("Özel gün içerikleri","mk_days_on",kcDayLinkOn()&&state.mk_days_on===true,x=>{let d=kcDayCat();return d.x&&kcSrcKey(d.x)===kcSrcKey(x)?"Bu kategoriye yazılır":""});
 return L}
function kcSumRecs(x){let k=kcBtKey(x),c=id=>{let v=state[id];return k&&v&&typeof v==="object"&&!Array.isArray(v)?Object.values(v).filter(r=>r&&r.kategori===k).length:0};
 return [["13.3","yazı",c("ip_blogs")],["13.4","paylaşım",c("ip_posts")],["13.7","mail",c("ip_mails")]].filter(a=>a[2]).map(a=>`${a[1]} ${a[2]}`).join(" · ")}
function kcSumTags(x){return [kcIsSer(x)?"seri":"",kcIsNoSale(x)?"satış mesajı yok":""].filter(Boolean)}
function kcSumHtml(){let C=kcCats();if(!C.length)return "";let D=kcSumDims().filter(d=>C.some(x=>d.val(x))),any=D.length||C.some(x=>kcSumRecs(x));
 let open=KC_SUM_OPEN==null?!!D.length:KC_SUM_OPEN;
 let cards=C.map(x=>{let t=kcSumTags(x),r=kcSumRecs(x),rows=D.map(d=>{let v=d.val(x),f=FI[d.fid];return `<div class="kcSumLine"><button type="button" class="linkBtn kcSumLab" data-v26="view" onclick="goToField('${f?f.section:""}','${d.fid}')">${E(d.lab)}</button><span class="${v?"":"kcSumNone"}">${v?E(v):"—"}</span></div>`}).join("");
  return `<div class="kcSumCard"><div class="kcSumHead"><b>${E(kcClean(x.name))}</b>${kcCodeOf(x)?` <small>${E(kcCodeOf(x))}</small>`:""}${t.map(z=>` <span class="kcSumTag">${E(z)}</span>`).join("")}</div>${r?`<div class="kcSumRec">İçerik Planlama: ${E(r)}</div>`:""}${rows||`<div class="kcSumNone">Henüz eşleme yok.</div>`}</div>`}).join("");
 return `<details class="kcSum"${open?" open":""} ontoggle="KC_SUM_OPEN=this.open"><summary data-v26="view">Kategori özeti <small>${C.length} kategori${D.length?` · ${D.length} bağlantı`:""}</small></summary>${any?`<div class="kcSumBar"><button type="button" class="linkBtn" data-v26="view" onclick="kcSumCopy(this)">Özeti kopyala (Markdown tablo)</button></div>`:""}<div class="kcSumGrid">${cards}</div>${!D.length?`<p class="kcSumNote">Konu kaynakları, yazı türleri, huni, yayın payı, formatlar, mecralar ve etiket kararlarının altındaki kategori tablolarında seçim yapıldıkça burada görünür.</p>`:""}</details>`}
function kcSumMd(){let C=kcCats(),D=kcSumDims().filter(d=>C.some(x=>d.val(x))),cell=v=>String(v||"—").replace(/\|/g,"/");
 let h=["Kategori","Kod","Tür"].concat(D.map(d=>d.lab)).concat(["İçerik Planlama kayıtları"]);
 return ["| "+h.join(" | ")+" |","| "+h.map(()=>"---").join(" | ")+" |"].concat(C.map(x=>"| "+[kcClean(x.name),kcCodeOf(x),kcSumTags(x).join(", ")].concat(D.map(d=>d.val(x))).concat([kcSumRecs(x)]).map(cell).join(" | ")+" |")).join("\n")}
function kcSumCopy(btn){let t=kcSumMd(),done=()=>{let o=btn.textContent;btn.textContent="Kopyalandı ✓";setTimeout(()=>{btn.textContent=o},2000)};
 try{navigator.clipboard.writeText(t).then(done,()=>{kcSumFallback(t);done()})}catch(e){kcSumFallback(t);done()}}
function kcSumFallback(t){let a=document.createElement("textarea");a.value=t;a.style.position="fixed";a.style.opacity="0";document.body.appendChild(a);a.select();try{document.execCommand("copy")}catch(e){}a.remove()}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);document.querySelectorAll(".kcBox").forEach(b=>{let old=b.querySelector(":scope>.kcSum"),h=kcSumHtml();if(!h){if(old)old.remove();return}
  let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild;if(old){if(old.contains(document.activeElement)&&document.activeElement.tagName!=="SUMMARY")return;old.replaceWith(n);return}b.appendChild(n)})}}
/* Mailing ↔ İçerik Kategorileri bağlantısı (2026-12-30, kullanıcı isteği: "Mailing kararını içerik kategorileriyle bağla").
   Pazarlama › Mailing › Mail Türleri (mk_mail_types, multiselect; E-posta Pazarlaması açıkken görünür) kararının altında
   "Kategorilere göre mail türleri" tablosu (.kcMlBox, aynı çip sınıfları): satırlar kategoriler, sütunlar kararda seçili mail türleri;
   çipte İçerik Planlama › Mail Kayıtları'nda o kategori ve türdeki mail sayısı (r.kategori + r.tur). Kayıt state.mk_cat_mail =
   {norm(kategori adı): [tür değerleri]} (alan dışı mk_ anahtarı → Pazarlama Kararları JSON'u; ad değişince KC_MAPK ile taşınır).
   Eşleme varsa Mail Türleri kuralına "Kategorilere göre mail türleri: Ad — Tür, Tür; …"; abonelik kategorileri seçiliyse
   (ml_subscription › categories, E-posta Aboneliği bölümü) o kurala "Abonelik kategorileri İçerik Kategorileri'yle aynı adı taşır:
   …" (mail türü atanan kategoriler). Kategori düzenleyicisinde .kcStat.kcMlStat, özet kartında "Mail türleri" satırı. Öneri
   (GR_EXTRA, başlık "Mail türü"): türü atanmamış kategori, hiçbir kategoriye atanmamış tür, Mail Kayıtları'nda eşlemede olmayan
   kategori + tür bileşimindeki mailler, "Satış mesajı yok" kategorisinde satış odaklı mail türü (ürün / hizmet tanıtımı,
   kampanya duyurusu, yeniden pazarlama). Eşleme yoksa kural eki ve uyarı yok. */
const KC_MLK="mk_cat_mail",KC_ML_SALE=["product","campaign","retargeting"];
KC_MAPK.push(KC_MLK);
function kcMlLinkOn(){let a=FI.mk_mail_types,b=FI.mk_categories;return !!(a&&b&&shown(a)&&shown(b))}
function kcMlSel(){let v=state.mk_mail_types;if(!Array.isArray(v))return [];let O=typeof opts==="function"?opts(FI.mk_mail_types):FI.mk_mail_types.options||[];return O.filter(o=>v.includes(o.value)).map(o=>[o.value,String(o.label).replace(/\s*\(önerilen\)\s*/i,"").trim()])}
function kcMlMap(){let m=state[KC_MLK];return m&&typeof m==="object"&&!Array.isArray(m)?m:{}}
function kcMlOf(x){let S=kcMlSel().map(s=>s[0]),a=kcMlMap()[kcSrcKey(x)];return Array.isArray(a)?a.filter(v=>S.includes(v)):[]}
function kcMlLab(v){let o=kcMlSel().find(s=>s[0]===v);return o?o[1]:v}
function kcMlUsed(){return kcCats().some(x=>kcMlOf(x).length)}
function kcMlCount(x,t){let k=kcBtKey(x),v=state.ip_mails;if(!k||!v||typeof v!=="object"||Array.isArray(v))return 0;return Object.values(v).filter(r=>r&&r.kategori===k&&r.tur===t).length}
function kcMlText(){return kcCats().map(x=>{let a=kcMlOf(x);return a.length?kcClean(x.name)+" — "+a.map(kcMlLab).join(", "):""}).filter(Boolean).join("; ")}
function kcMlSubOn(){let f=FI.ml_subscription,v=state.ml_subscription;return !!(f&&shown(f)&&Array.isArray(v)&&v.includes("categories"))}
function kcMlSubNames(){return kcCats().filter(x=>kcMlOf(x).length).map(x=>kcClean(x.name))}
function kcMlGaps(){let z={noT:[],unused:[],off:[],sale:[]};if(!kcMlLinkOn()||!kcMlUsed())return z;let C=kcCats(),S=kcMlSel(),used=new Set(C.flatMap(kcMlOf));
 z.noT=C.filter(x=>!kcMlOf(x).length).map(x=>kcClean(x.name));z.unused=S.filter(s=>!used.has(s[0])).map(s=>s[1]);
 C.forEach(x=>{let a=kcMlOf(x);S.forEach(([v,l])=>{let n=kcMlCount(x,v);if(n&&!a.includes(v))z.off.push(`${kcClean(x.name)} › ${l} (${n})`)});if(kcIsNoSale(x))a.filter(v=>KC_ML_SALE.includes(v)).forEach(v=>z.sale.push(`${kcClean(x.name)} › ${kcMlLab(v)}`))});return z}
function kcMlBoxHtml(){if(!kcMlLinkOn())return "";let C=kcCats(),S=kcMlSel(),go=kcGo("mk_categories","İçerik Kategorileri’ne git →");
 if(!C.length||!S.length)return `<div class="kcRel kcMlBox"><b>Kategorilere göre mail türleri</b> <span>${!C.length?"İçerik Kategorileri girilince her kategoride hangi mail türlerinin gönderileceğini burada seçebilirsiniz.":"Yukarıdan en az bir mail türü seçin; sonra türleri kategorilere atayın."}</span>${!C.length?go:""}</div>`;
 let g=kcMlGaps(),warn=g.noT.length||g.unused.length||g.off.length||g.sale.length,
  rows=C.map(x=>{let a=kcMlOf(x),k=kcSrcKey(x),kq=E(JSON.stringify(k)),nm=kcClean(x.name);
   return `<div class="kcSrcRow" role="group" aria-label="${E(nm)} mail türleri"><span class="kcSrcName">${E(nm)}${kcCodeOf(x)?` <small>${E(kcCodeOf(x))}</small>`:""}</span><span class="kcSrcChips">`+
    S.map(([v,l])=>{let n=kcMlCount(x,v);return `<button type="button" class="kcSrcChip${a.includes(v)?" on":""}" data-fk="${E("ml|"+k+"|"+v)}" aria-pressed="${a.includes(v)}" data-v26="view" onclick="kcMlToggle(${kq},${E(JSON.stringify(v))})">${E(l)}${n?` <small>· ${n}</small>`:""}</button>`}).join("")+
    `</span><span class="kcSrcAct"><button type="button" class="linkBtn" data-fk="${E("ml|"+k+"|*")}" data-v26="view" onclick="kcMlAll(${kq},true)">Hepsi</button>${a.length?`<button type="button" class="linkBtn" data-fk="${E("ml|"+k+"|-")}" data-v26="view" onclick="kcMlAll(${kq},false)">Temizle</button>`:""}</span></div>`}).join("");
 let note=!kcMlUsed()?"Her kategoride hangi mail türlerinin gönderileceğini seçin (isteğe bağlı). Çipteki sayı İçerik Planlama › Mail Kayıtları'ndaki maillerdir."
  :[g.noT.length?`Mail türü atanmamış kategori: ${E(g.noT.join(", "))}.`:"",g.unused.length?`Hiçbir kategoriye atanmamış tür: ${E(g.unused.join(", "))}.`:"",g.off.length?`Mail Kayıtları'nda eşlemede olmayan mailler: ${E(g.off.join("; "))}.`:"",g.sale.length?`“Satış mesajı yok” kategorisinde satış odaklı mail türü: ${E(g.sale.join("; "))}.`:""].filter(Boolean).join(" ")||"Bütün kategorilere mail türü atandı.";
 let sub=kcMlSubOn()&&kcMlUsed()?` <span class="kcMlSub">Abonelik kategorileri açık: abonelere mail türü atanan kategoriler sunulur (${E(kcMlSubNames().join(", "))}).</span>`:"";
 return `<div class="kcRel kcMlBox${warn?" kcRel-warn":""}"><b>Kategorilere göre mail türleri</b> <span>${note}</span>${sub}${go}<div class="kcSrcList">${rows}</div></div>`}
function kcMlStatHtml(){if(!kcMlLinkOn()||!kcCats().length)return "";let S=kcMlSel();if(!S.length&&!kcMlUsed())return "";let C=kcCats(),n=C.filter(x=>kcMlOf(x).length).length,g=kcMlGaps(),go=kcGo("mk_mail_types","Mail Türleri kararına git →");
 let m=!S.length?"Mail Türleri kararında tür seçilmedi.":!kcMlUsed()?`${S.length} mail türü seçili; kategorilere henüz atanmadı (isteğe bağlı).`:`mail türü atanan kategori: ${n} / ${C.length}.`+(g.noT.length?` Türü olmayan: ${E(g.noT.join(", "))}.`:"");
 let w=g.noT.length||g.unused.length||g.off.length||g.sale.length;return `<div class="kcStat kcMlStat kcStat-${kcMlUsed()&&w?"warn":kcMlUsed()?"ok":"none"}" aria-live="polite"><span>Mailing: ${m}</span>${go}</div>`}
function kcMlWrite(k,a){let ae=document.activeElement,fk=ae&&ae.dataset?ae.dataset.fk:null;let m=Object.assign({},kcMlMap());if(a.length)m[k]=a;else delete m[k];if(Object.keys(m).length)state[KC_MLK]=m;else delete state[KC_MLK];save();renderRules();renderProgress();kcSync();
 try{if(!fk)return;let L=[...document.querySelectorAll(".kcMlBox [data-fk]")],t=L.find(x=>x.dataset.fk===fk)||L.find(x=>x.dataset.fk.startsWith(fk.split("|").slice(0,2).join("|")+"|"));if(t)t.focus()}catch(e){}}
function kcMlToggle(k,v){if(!requireProject())return;let a=(kcMlMap()[k]||[]).slice(),i=a.indexOf(v);if(i<0)a.push(v);else a.splice(i,1);let S=kcMlSel().map(s=>s[0]);kcMlWrite(k,S.filter(x=>a.includes(x)).concat(a.filter(x=>!S.includes(x))))}
function kcMlAll(k,on){if(!requireProject())return;let S=kcMlSel().map(s=>s[0]),keep=(kcMlMap()[k]||[]).filter(x=>!S.includes(x));kcMlWrite(k,on?S.concat(keep):keep)}
{const _kd=kcDeco;kcDeco=function(root){_kd.apply(this,arguments);
  (root||document).querySelectorAll('.field[data-field-id="mk_mail_types"]').forEach(el=>{let old=el.querySelector(".kcMlBox"),h=kcMlBoxHtml();if(!h){if(old)old.remove();return}
   let w=document.createElement("div");w.innerHTML=h;let n=w.firstElementChild;if(old){old.replaceWith(n);return}let o=el.querySelector(".options");if(o&&o.parentNode)o.parentNode.insertBefore(n,o.nextSibling);else el.appendChild(n)});
  document.querySelectorAll(".kcBox").forEach(b=>{b.querySelectorAll(":scope>.kcMlStat").forEach(x=>x.remove());let h=kcMlStatHtml();if(!h)return;let w=document.createElement("div");w.innerHTML=h;
   let s=[...b.querySelectorAll(":scope>.kcStat:not(.kcOrStat)")].pop();b.insertBefore(w.firstElementChild,s?s.nextSibling:b.firstChild)})};
 const _ks=kcSync;kcSync=function(){_ks.apply(this,arguments);try{["mk_mail_types","ml_subscription"].forEach(id=>{let f=FI[id];if(f&&document.querySelector('.field[data-field-id="'+id+'"] .rule'))kcRule(f)})}catch(e){}};
 const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);try{if(id==="mk_mail_types"||id==="ml_subscription")kcDeco(document)}catch(e){}return r};
 const _sv=setv;setv=function(id){let r=_sv.apply(this,arguments);if(id==="mk_mail_types"||id==="ml_subscription"||id==="mk_mail_on")kcSync();return r};
 const _rb=ruleBase;ruleBase=function(f){let r=_rb.apply(this,arguments);if(!f||!r||!kcMlLinkOn())return r;
  if(f.id==="mk_mail_types"){let t=kcMlText();if(t)r+=" Kategorilere göre mail türleri: "+t+"."}
  else if(f.id==="ml_subscription"&&kcMlSubOn()){let L=kcMlSubNames();if(L.length)r+=" Abonelik kategorileri İçerik Kategorileri'yle aynı adı taşır: "+L.join(", ")+"."}return r};
 const _sd=kcSumDims;kcSumDims=function(){let L=_sd.apply(this,arguments);if(kcMlLinkOn()){let i=L.findIndex(d=>d.fid==="mk_platforms");L.splice(i<0?L.length:i+1,0,{lab:"Mail türleri",fid:"mk_mail_types",val:x=>kcMlOf(x).map(kcMlLab).join(", ")})}return L}}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(()=>{let g=kcMlGaps(),t="Mail türü",m=[g.noT.length?`Kategorilere göre mail türleri eşlemesinde türü atanmamış kategori var: ${g.noT.join(", ")}.`:"",
  g.unused.length?`Mail Türleri'nde seçili ama hiçbir kategoriye atanmamış tür var: ${g.unused.join(", ")}.`:"",
  g.off.length?`Mail Kayıtları'nda eşlemede olmayan kategori ve tür bileşiminde mailler var: ${g.off.join("; ")}.`:"",
  g.sale.length?`“Satış mesajı yok” türündeki kategoriye satış odaklı mail türü atanmış: ${g.sale.join("; ")}.`:""].filter(Boolean).join(" ");
 return m?[{id:"mk_mail_types",flag:"mk_categories",k:"Öneri",t,m},{id:"mk_categories",flag:"mk_mail_types",k:"Öneri",t,m}]:[]});
