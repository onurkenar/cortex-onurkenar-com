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
function kcSave(id,b){let L=kcRead(id,b),v=kcSer(L);KC_DRAFT[id]=L;if(v)state[id]=v;else delete state[id];faAuto(id);save();renderRules();renderProgress();kcWarnAll(b,L);kcRule(FI[id])}
function kcIn(id,el){if(!requireProject()){refreshField(id);return}
 if(el.classList.contains("kcCode")){let u=el.value.toUpperCase();if(u!==el.value){let p=el.selectionStart;el.value=u;try{el.setSelectionRange(p,p)}catch(e){}}}
 kcSave(id,el.closest(".kcBox"))}
function kcAdd(id){if(!requireProject())return;let b=kcBox(id);if(!b)return;let l=b.querySelector(".kcList"),n=l.children.length,t=document.createElement("template"),w={name:"",code:"",flag:"",raw:""};
 t.innerHTML=kcRowHtml(FI[id],w,n,kcRead(id,b).concat([w]));l.appendChild(t.content.firstElementChild);KC_DRAFT[id]=kcRead(id,b);l.lastElementChild.querySelector(".kcName").focus()}
function kcDel(id,btn){if(!requireProject())return;let b=btn.closest(".kcBox"),r=btn.closest(".kcRow"),rows=[...b.querySelectorAll(".kcRow")],i=rows.indexOf(r),L=kcRead(id,b);
 L.splice(i,1);if(!L.length)L.push({name:"",code:"",flag:"",raw:""});KC_DRAFT[id]=L;let v=kcSer(L);if(v)state[id]=v;else delete state[id];faAuto(id);save();renderRules();renderProgress();refreshField(id);
 let nb=kcBox(id);if(nb){let R=nb.querySelectorAll(".kcRow"),t=R[Math.min(i,R.length-1)];(t?t.querySelector(".kcName"):nb.querySelector(".kcAdd")).focus()}}
