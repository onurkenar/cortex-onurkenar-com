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
