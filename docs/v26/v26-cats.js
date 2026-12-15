/* İçerik Kategorileri satır düzenleyicisi (2026-12-15, kullanıcı isteği: "3.2.1.5 içerik kategorilerini bölümlere ayır").
   KC_F'deki metin kararı (mk_categories) textarea yerine satır satır çizilir: kategori adı, kod (3 büyük Latin harfi; boşsa
   addan önerilen kod yer tutucuda görünür — plan dosyası da boş kodda aynı kodu üretir), tür (Standart / Seri içerik /
   Satış mesajı yok / Seri + satış mesajı yok) + sil; altta "+ Kategori ekle". Değer yine metindir, her kategori bir satır:
   "Ad | KOD | seri" (boş sondaki parçalar yazılmaz, girilen "|" → "/") — kural, prompt, JSON, plan dosyası (mkCols) ve 8.3 / 8.4
   kategori seçenekleri (v26-blog.js cats()) değişmeden çalışır. Okurken 3. ve sonraki parçalar türü verir; tanınmayan metin
   kullanıcı türü değiştirmedikçe olduğu gibi yazılır (kayıp yok). Adı boş satır kayda girmez, oturum boyunca KC_DRAFT'ta durur.
   Uyarılar (yumuşak, değer yine kaydedilir): kod 3 büyük Latin harfi değil, kod ya da ad başka satırla aynı.
   Kaynak docs/v26/v26-cats.js → docs/v26/kategori_satir_ekle.py */
const KC_F={mk_categories:1},KC_DRAFT={},
 KC_T=[["","Standart"],["seri","Seri içerik"],["satışsız","Satış mesajı yok"],["seri satışsız","Seri + satış mesajı yok"]];
(f=>{if(!f)return;f.placeholder="";
 f.explanation="İçeriklerin gruplanacağı kategoriler; her kategori ayrı satırda: adı, 3 harfli kodu ve türü. Kod içerik kimliğinin öneki olur (ör. HZM-03); süzgeçler ve raporlar kategoriye göre çalışır. Tür “Seri içerik” kategoriyi seri olarak işaretler, “Satış mesajı yok” o kategoride satış mesajı kullanılmayacağını söyler.";
 f.example="Bir diş kliniği üç satır girer: “Tedaviler” (TED), “Çocuk Diş Sağlığı” (COC) ve türü “Satış mesajı yok” olan “Hasta Hikâyeleri” (HHK); Tedaviler kategorisindeki üçüncü paylaşımın kimliği TED-03 olur."})(FI.mk_categories);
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
 return `<div class="kcRow" role="group" aria-label="Kategori ${n}">`+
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
function kcSave(id,b){let L=kcRead(id,b),v=kcSer(L);KC_DRAFT[id]=L;if(v)state[id]=v;else delete state[id];faAuto(id);save();renderRules();renderProgress();kcWarnAll(b,L);kcRule(FI[id]);if(typeof kcSync==="function")kcSync()}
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
   kategoriler" kutusu (.kcDlBox): her kategori bir çip (aria-pressed), çipte 8.3 Blog / 8.4 Sosyal Paylaşımlar'da 📥 işaretli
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
  m=!S.length?"İndirilebilir içeriğin hangi kategorilerde sunulacağını seçin (isteğe bağlı). Çipteki sayı 8.3 Blog ve 8.4 Sosyal Paylaşımlar'da 📥 işaretli kayıtlardır.":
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
   satır, kararda seçili her tür bir çip (aria-pressed, odak korunur); çipte 8.3 Blog'da o kategori ve türdeki yazı sayısı. Kayıt
   state.mk_cat_types = {norm(kategori adı): [tür değerleri]} (alan dışı mk_ anahtarı → Pazarlama Kararları JSON'u). Eşleme varsa
   kurala "Kategorilere göre yazı türleri: Ad — Tür, Tür; …". Kategori düzenleyicisinde .kcStat.kcBtStat. Öneri (GR_EXTRA, başlık
   "Yazı türü"): eşleme başlamış ama türü atanmamış kategori; seçili ama hiçbir kategoriye atanmamış tür; 8.3'te eşlemede olmayan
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
 let note=!kcBtUsed()?"Her kategoride hangi yazı türlerinin üretileceğini seçin (isteğe bağlı). Çipteki sayı 8.3 Blog'daki yazılardır."
  :[g.noT.length?`Türü atanmamış kategori: ${E(g.noT.join(", "))}.`:"",g.unused.length?`Hiçbir kategoriye atanmamış tür: ${E(g.unused.join(", "))}.`:"",g.off.length?`8.3'te eşlemede olmayan yazılar: ${E(g.off.join("; "))}.`:"",g.sale.length?`“Satış mesajı yok” kategorisinde satış odaklı tür: ${E(g.sale.join("; "))}.`:""].filter(Boolean).join(" ")||"Bütün kategorilere tür atandı.";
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
  g.off.length?`8.3 Blog'da eşlemede olmayan kategori ve tür bileşiminde yazılar var: ${g.off.join("; ")}.`:"",
  g.sale.length?`“Satış mesajı yok” türündeki kategoriye satış odaklı yazı türü atanmış: ${g.sale.join("; ")}.`:""].filter(Boolean).join(" ");
 return m?[{id:"mk_blog_types",flag:"mk_categories",k:"Öneri",t,m},{id:"mk_categories",flag:"mk_blog_types",k:"Öneri",t,m}]:[]});
