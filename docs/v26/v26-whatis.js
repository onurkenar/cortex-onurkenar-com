/* "Bu nedir?" açıklama paneli (2026-12-10, kullanıcı isteği: "Her maddeye, o maddenin ne anlama geldiğini ve seçimlere bağlı neler
   olacağını anlatan bir buton ekleyelim … o maddede seçimler neye göre yapılmalı, doldurulması gereken metin alanları neye göre
   yazılmalı, maddenin genel amacı nedir vb. açıklama ekranı olmalı (tüm maddeler)").
   Her kararın başlığında ve tek karar görünümünün konum satırında "Bu nedir?" düğmesi → sağdan açılan panel (<dialog id="wiDlg">).
   Panel elle yazılmış metin istemez; kararın kendi verisinden üretilir: açıklama, senaryo / örnek (boolean'da Evet / Hayır
   metinleri), bölüm rehberinin amacı, alan tipine göre "nasıl seçilir / doldurulur" (seçenekler ve açıklamaları, önerilen ve
   kararlarınıza uygun olanlar, yer tutucu, kelime önerisi, birim ve aralık, tablo sütunları, kutular), seçime bağlı olanlar
   (kural kalıbı ve şu anki kural, seçeneklerin kurala eklediği ayrıntı, açtığı / önerdiği / türettiği kararlar, kuralın gittiği
   çıktılar), bu kararın bağlı olduğu kararlar, sorumlu ajanlar, şu anki değer, çelişkiler, bölüm rehberinin ölçütleri, dikkat
   edilecekleri ve kaynakları. İsteğe bağlı elle yazılmış ek: alanda whatis {purpose, how, effect} (şimdilik hiçbir alanda yok).
   Yalnız görünüm: kural, prompt, kayıt ve dışa aktarma değişmez. Düğme data-v26="view" taşır: kilitliyken de açılır, seçim yapmaz.
   Kaynak docs/v26/v26-whatis.{js,css} → docs/v26/bu_nedir_ekle.py. Test kancaları: window.wiOpen(id), window.wiHtml(id). */
(function(){
if(window.WI_CORE)return;window.WI_CORE=1;
const TYPE={select:"Tek seçim",multiselect:"Çoklu seçim",boolean:"Evet / Hayır",text:"Kısa metin",textarea:"Uzun metin",url:"Adres (URL)",
 color:"Renk",font:"Yazı tipi",number:"Sayı",matrix:"Tablo (matris)",records:"Kayıt tablosu",accounts:"Kutular",hours:"Çalışma saatleri",
 palette:"Renk paleti",panels:"Panel envanteri"};
const OUT={project:"Proje Kuralları, Claude promptu, Claude talimat dosyası (CLAUDE-TALIMATLARI.md) ve Proje Kararları JSON'u",
 common:"Ortak Bilgiler kuralı, Claude promptu ve bu bilgiyi kullanan bütün bölümler",
 marketing:"Pazarlama kuralları, Claude promptu, pazarlama promptu ve Pazarlama Kararları JSON'u",
 audit:"SEO denetim promptu ve SEO Denetimi JSON'u (denetim seçimi proje kuralı değildir)",
 google:"Google kurulum talimatı, Claude promptu ve Pazarlama Kararları JSON'u",
 meta:"Meta kurulum talimatı, Claude promptu ve Pazarlama Kararları JSON'u",
 ai:"Yapay zekâ talimatı, Claude promptu ve Pazarlama Kararları JSON'u",
 plan:"İçerik planı ayarları, içerik planı dosyası ve pazarlama promptu",
 creative:"Kreatif tasarım kuralları, marka kreatif kılavuzu ve pazarlama promptu",
 rivals:"Rakip analizi kuralları, Claude promptu ve pazarlama promptu",
 sales:"Satış istihbaratı kuralları, satış oyun kitabı, Claude promptu ve pazarlama promptu",
 linkedin:"LinkedIn kuralları (şirket sayfası ve reklamlar), LinkedIn reklam promptu, Claude promptu ve pazarlama promptu",
 dataplan:"Yıllık içerik ve reklam planı kuralları, Claude promptu ve pazarlama promptu",
 report:"Rapor ve sunum kuralları, belge promptları, Claude promptu ve pazarlama promptu"};
const OKU=/^https:\/\/[^\s"'<>]+$/i;
const sec=f=>(typeof SI!=="undefined"&&f)?SI[f.section]:null;
const areaOf=s=>{try{return s?AREA(s):""}catch(e){return ""}};
const kindOf=s=>{try{return s?(typeof KIND==="function"?KIND(s):AREA(s)):""}catch(e){return ""}};
const num=id=>{try{return typeof window.fieldNum==="function"?window.fieldNum(id)||"":""}catch(e){return ""}};
const vis=f=>{try{return shown(f)}catch(e){return true}};
const has=f=>{try{return isset(f)}catch(e){return false}};
const vlab=(f,v)=>f&&f.type==="boolean"?(v===true?"Evet":v===false?"Hayır":String(v)):String(lab(f,v)).replace(/\s*\(önerilen\)/g,"");
const clean=t=>String(t||"").replace(/\s*\(önerilen\)/g,"");
const oDesc=o=>{let d=(DATA.descs||{});return o.explanation||d[o.label]||d[o.value]||""};
const fLink=(g,txt)=>{let s=sec(g);if(!s)return E(txt||g.label);let n=num(g.id);
 return `<button type="button" class="wiLink" onclick="wiGo('${E(s.id)}','${E(g.id)}')">${n?`<span class="wiN">${E(n)}</span>`:""}${E(txt||g.label)}</button>`};
const path=g=>{let s=sec(g),a=areaOf(s),al=(typeof AREA_LB!=="undefined"&&AREA_LB[a])||"";return [al,s&&s.name].filter(Boolean).join(" › ")};
const P=t=>t?`<p>${E(t)}</p>`:"";
const box=(h,b,cls)=>b?`<section class="wiSec${cls?" "+cls:""}"><h3>${E(h)}</h3>${b}</section>`:"";
const ul=a=>a.length?`<ul>${a.map(x=>`<li>${x}</li>`).join("")}</ul>`:"";
function condTxt(c){let g=FI[c.field];if(!g)return "";let vals=(c.in||[]).map(v=>vlab(g,v));return `${fLink(g)} kararında <b>${E(vals.join(" / "))}</b>`}
function recVals(f){let out=[],why=[];[].concat(f.recommend||[]).forEach(m=>{let src=FI[m.field];if(!src||!vis(src))return;let sv=state[m.field];
 (Array.isArray(sv)?sv:[sv]).forEach(k=>{(m.map[k]||[]).forEach(x=>{if(opts(f).some(o=>o.value===x)&&out.indexOf(x)<0){out.push(x)}});
  if((m.map[k]||[]).length&&!why.includes(m.field))why.push(m.field)})});return {vals:out,why}}
/* ---- 1) Seçim / doldurma rehberi (tipe göre) ---- */
function optList(f,cur,rec){let O=opts(f);if(!O.length)return "";let multi=f.type==="multiselect";
 let items=O.map(o=>{let off=o.showIf&&!o.showIf.every(c=>{let v=state[c.field];return Array.isArray(v)?v.some(x=>c.in.includes(x)):c.in.includes(v)});
  let sel=multi?cur.includes(o.value):cur===o.value,b=[];if(sel)b.push('<span class="wiB sel">Seçili</span>');
  if(/\(önerilen\)/.test(o.label||""))b.push('<span class="wiB pr">Önerilen</span>');if(rec.includes(o.value))b.push('<span class="wiB rc">Kararlarınıza uygun</span>');
  if(o.exclusive)b.push('<span class="wiB">Tek başına seçilir</span>');if(off)b.push('<span class="wiB off">Şu an gizli</span>');
  let d=oDesc(o),inner=[d?`<p>${E(d)}</p>`:"",o.scenario?`<p><span>Ne zaman</span>${E(o.scenario)}</p>`:"",o.example?`<p><span>Örnek</span>${E(o.example)}</p>`:"",
   o.ruleDetail?`<p><span>Seçilirse kurala eklenen</span>${E(o.ruleDetail)}</p>`:"",
   o.showIf?`<p><span>Görünme koşulu</span>${o.showIf.map(condTxt).join(" ve ")}</p>`:"",
   Array.isArray(o.children)&&o.children.length?`<p><span>Alt menüler</span>${E(o.children.map(c=>c.label).join(", "))}</p>`:""].join("");
  return `<details class="wiOpt${sel?" sel":""}"><summary><b>${E(clean(o.label))}</b>${b.join("")}</summary>${inner||"<p>Ek açıklama yok.</p>"}</details>`});
 return `<div class="wiOpts">${items.join("")}</div>`}
function howHtml(f){let t=f.type,v=state[f.id],a=[],rc=recVals(f);
 if(f.derive)a.push(`<p class="wiNote">Bu karar ${FI[f.derive.from]?fLink(FI[f.derive.from]):"başka bir karar"} kararından kendiliğinden türetilir; o karar verilmişken burada seçim yapılmaz, kaynak karar değiştirilir.</p>`);
 if(t==="select"||t==="multiselect"){let cur=t==="multiselect"?(Array.isArray(v)?v:[]):v,n=opts(f).length;
  a.push(`<p>${t==="multiselect"?"Birden çok seçenek işaretlenebilir; projede gerçekten uygulanacak olanları seçin.":"Tek bir seçenek seçilir; projenin bugünkü ihtiyacına en yakın olanı seçin."} ${n} seçenek var.${opts(f).some(o=>o.exclusive)?" “Tek başına seçilir” işaretli seçenek seçilince diğerleri kalkar.":""}</p>`);
  if(rc.vals.length)a.push(`<p class="wiRec"><b>Kararlarınıza göre önerilen:</b> ${E(rc.vals.map(x=>vlab(f,x)).join(", "))} <small>(${rc.why.map(id=>FI[id]?fLink(FI[id]):"").join(", ")} kararından)</small></p>`);
  a.push('<p class="wiHint">Seçeneğin adına tıklayınca ne zaman doğru seçim olduğu, sitede nasıl görüneceği ve kurala ne ekleyeceği açılır.</p>');
  a.push(optList(f,cur,rc.vals))}
 else if(t==="boolean"){let row=(k,o)=>o?`<div class="wiYN"><b>${k}</b>${o.scenario?`<p><span>Ne zaman</span>${E(o.scenario)}</p>`:""}${o.example?`<p><span>Örnek</span>${E(o.example)}</p>`:""}</div>`:"";
  a.push('<p>Evet ya da Hayır seçilir. İki seçenek de karar sayılır; “Hayır” da kurala yazılır.</p>');
  if(rc.vals.length)a.push(`<p class="wiRec"><b>Kararlarınıza göre önerilen:</b> ${E(rc.vals.map(x=>vlab(f,x)).join(", "))}</p>`);
  a.push(row("Evet seçerseniz",f.yes)+row("Hayır seçerseniz",f.no))}
 else if(t==="text"||t==="textarea"){a.push(`<p>${t==="textarea"?"Serbest metin yazılır; birden çok satır olabilir. Kısa, somut ve doğrulanabilir cümleler kullanın; Claude bu metni olduğu gibi kurala alır.":"Kısa bir metin yazılır (ad, kimlik, kod gibi tek bir bilgi)."}</p>`);
  if(f.placeholder)a.push(`<p><span class="wiK">Yazım biçimi</span>${E(f.placeholder)}</p>`);
  if(f.words)a.push(`<p><span class="wiK">Önerilen uzunluk</span>ortalama ${E(f.words)} kelime (üst sınır yok)</p>`);
  if(f.example)a.push(`<p><span class="wiK">Örnek</span>${E(f.example)}</p>`)}
 else if(t==="url"){a.push('<p>Tam adres yazılır: https:// ile başlar. Adres geçersizse kutunun altında uyarı çıkar; değer yine kaydedilir.</p>');if(f.placeholder)a.push(`<p><span class="wiK">Biçim</span>${E(f.placeholder)}</p>`)}
 else if(t==="color")a.push('<p>Renk seçiciyle ya da #RRGGBB biçiminde HEX kodla girilir. Renkler kontrast denetiminde birlikte değerlendirilir.</p>');
 else if(t==="font")a.push('<p>Google Fonts / Adobe Fonts listesinden seçilir ya da adı elle yazılır. Kurala yazı tipinin kaynağı ve Türkçe karakter desteği eklenir.</p>');
 else if(t==="number"){a.push('<p>Bir sayı girilir. Binlik ayırıcı nokta, ondalık virgüldür; okunamayan değer uyarı alır ama kaydedilir.</p>');
  let r=[];if(f.unit)r.push(`Birim: ${f.unit}`);if(f.min!=null||f.max!=null)r.push(`Aralık: ${f.min!=null?f.min:"…"} – ${f.max!=null?f.max:"…"}`);if(f.default!=null)r.push(`Önerilen değer: ${f.default}${f.unit?" "+f.unit:""} (“Önerileni kullan” ile yazılır)`);
  if(r.length)a.push(ul(r.map(E)))}
 else if(t==="matrix"){let rows=(f.rows||[]).map(r=>r.label);
  a.push(`<p>Tablodaki her satır için ${f.cols?"sütunlar doldurulur":"bir seviye seçilir"}. ${f.rowsFrom&&FI[f.rowsFrom]?`Satırlar ${fLink(FI[f.rowsFrom])} kararında seçilenlerden gelir.`:""}</p>`);
  if(rows.length)a.push(`<p><span class="wiK">Satırlar</span>${E(rows.join(", "))}</p>`);
  if(f.cols)a.push(`<p><span class="wiK">Sütunlar</span>${E(f.cols.map(c=>c.label+(c.unit?" ("+c.unit+")":"")).join(", "))}</p>`);
  if(!f.cols&&(f.options||[]).length)a.push(optList(f,"",[]))}
 else if(t==="records"){if(Array.isArray(f.columns)&&f.columns.length){a.push('<p>Her satır bir kayıttır; “+ Satır ekle” ile yeni kayıt açılır. Boş satır kayda girmez.</p>');
   a.push(ul(f.columns.map(c=>`<b>${E(c.label)}</b>${c.type&&c.type!=="text"?` <small>(${E(TYPE[c.type]||c.type)})</small>`:""}${Array.isArray(c.options)&&c.options.length?`: ${E(c.options.map(o=>clean(o.label||o)).join(", "))}`:""}`)))}
  else a.push('<p>Bu alan kayıt listesidir: kayıtlar kartlar hâlinde eklenir, düzenlenir ve silinir; içerik planı ve dışa aktarım bu kayıtlardan üretilir. Kartın içindeki her kutunun altındaki ipucu ve sayaçlar ne yazılacağını gösterir.</p>');
  if(f.placeholder)a.push(`<p><span class="wiK">Yazım biçimi</span>${E(f.placeholder)}</p>`)}
 else if(t==="accounts"){let rows=f.accounts||[];a.push('<p>Her kutuya ilgili bilgi yazılır; yalnız işletmede gerçekten olanları doldurun. Boş bırakılan kutu kurala girmez, biçim hatası uyarı olarak gösterilir.</p>');
  if(rows.length)a.push(`<p><span class="wiK">Kutular</span>${E(rows.slice(0,40).map(r=>r.label).join(", "))}${rows.length>40?` … (+${rows.length-40})`:""}</p>`)}
 else if(t==="hours")a.push('<p>Her gün için Açık / Kapalı anahtarı ve açılış–kapanış saatleri girilir; “Hafta içi 09:00–18:00” gibi hazır düğmeler kullanılabilir.</p>');
 else if(t==="palette")a.push('<p>Ana, yardımcı ve durum renkleri tek kartta seçilir; her renk çifti WCAG kontrast oranına göre denetlenir ve yetersiz olanlara uygun ton önerilir.</p>');
 else if(t==="panels")a.push('<p>Projedeki paneller ve portallar şablonlardan eklenir ya da özel panel olarak tanımlanır; her panelin adresi, rolleri ve modülleri ayrıntı sekmelerinde girilir.</p>');
 if(f.whatis&&f.whatis.how)a.unshift(P(f.whatis.how));
 return a.join("")}
/* ---- 2) Seçime bağlı olanlar ---- */
function effectHtml(f){let a=[],s=sec(f),ar=areaOf(s),r="";try{r=has(f)?rule(f):""}catch(e){}
 if(f.whatis&&f.whatis.effect)a.push(P(f.whatis.effect));
 if(r)a.push(`<div class="wiRule"><b>Şu anki kural</b><p>${E(r)}</p></div>`);
 else if(f.rule&&!AU(s))a.push(`<div class="wiRule"><b>Karar verilince yazılacak kural kalıbı</b><p>${E(String(f.rule).replace(/\{[a-z]+\}/gi,"[seçiminiz]"))}</p></div>`);
 if(OUT[kindOf(s)])a.push(`<p><span class="wiK">Kuralın gittiği yerler</span>${E(OUT[kindOf(s)])}</p>`);
 if(kindOf(s)==="common"){let u=S.filter(x=>(x.refs||[]).includes(f.id));if(u.length)a.push(`<p><span class="wiK">Bu bilgiyi kullanan bölümler (${u.length})</span>${E(u.slice(0,14).map(x=>x.name).join(", "))}${u.length>14?" …":""}</p>`)}
 let opens=[],optOpens=[];F.forEach(g=>{if(g===f)return;[...(g.showIf||[]).map(c=>[c]),...(g.showIfAny||[])].forEach(grp=>{(Array.isArray(grp)?grp:[grp]).forEach(c=>{if(c&&c.field===f.id)opens.push([g,c])})});
  (g.options||[]).forEach(o=>{(o.showIf||[]).forEach(c=>{if(c.field===f.id)optOpens.push([g,o,c])})})});
 if(opens.length){let seen=new Set();a.push(`<p><span class="wiK">Bu karara göre açılan kararlar (${new Set(opens.map(x=>x[0].id)).size})</span></p>`+ul(opens.filter(([g])=>!seen.has(g.id)&&seen.add(g.id)).slice(0,30).map(([g,c])=>`<b>${E((c.in||[]).map(v=>vlab(f,v)).join(" / "))}</b> seçilirse → ${fLink(g)}`)))}
 if(optOpens.length)a.push(`<p><span class="wiK">Başka kararlarda açtığı seçenekler</span></p>`+ul(optOpens.slice(0,20).map(([g,o,c])=>`<b>${E((c.in||[]).map(v=>vlab(f,v)).join(" / "))}</b> seçilirse → ${fLink(g)} › ${E(clean(o.label))}`)));
 let recs=F.filter(g=>g!==f&&[].concat(g.recommend||[]).some(m=>m.field===f.id));
 if(recs.length)a.push(`<p><span class="wiK">Öneri ürettiği kararlar (${recs.length})</span>Seçiminize göre şu kararlarda “Öneri” notu çıkar (yalnız “Öneriyi uygula” ile uygulanır):</p>`+ul(recs.slice(0,30).map(g=>fLink(g))));
 let der=F.filter(g=>g.derive&&g.derive.from===f.id);if(der.length)a.push(`<p><span class="wiK">Bu karardan türetilenler</span></p>`+ul(der.map(g=>fLink(g))));
 if(!AU(s)){let ag=[];try{ag=faGet(f).map(id=>agGet(id))}catch(e){}
  if(ag.length)a.push(`<p><span class="wiK">Sorumlu ajan</span>${ag.map(x=>`${E(x.name)}${x.on?"":" <small>(projede değil)</small>"}`).join(", ")} — kuralın sonuna “(Sorumlu ajan: …)” olarak yazılır ve uygulamayı bu ajan üstlenir.</p>`)}
 return a.join("")}
/* ---- 3) Bu karar neye bağlı ---- */
function depHtml(f){let a=[];
 if(f.showIf&&f.showIf.length)a.push(`<p><span class="wiK">Görünme koşulu</span>${f.showIf.map(condTxt).join(" ve ")} seçiliyken görünür.${vis(f)?"":" <b>Şu an koşul sağlanmıyor; karar gizli ve kurala girmiyor.</b>"}</p>`);
 if(Array.isArray(f.showIfAny)&&f.showIfAny.length)a.push(`<p><span class="wiK">Ya da</span>${f.showIfAny.map(g=>(Array.isArray(g)?g:[g]).map(condTxt).join(" ve ")).join(" <i>veya</i> ")}</p>`);
 let src=[...new Set([].concat(f.recommend||[]).map(m=>m.field))].filter(id=>FI[id]);
 if(src.length)a.push(`<p><span class="wiK">Önerinin kaynağı</span>${src.map(id=>fLink(FI[id])).join(", ")} kararlarındaki seçime göre bu kararda öneri çıkar.</p>`);
 if(f.derive&&FI[f.derive.from])a.push(`<p><span class="wiK">Türetildiği karar</span>${fLink(FI[f.derive.from])}</p>`);
 if(f.dependsOn&&FI[f.dependsOn])a.push(`<p><span class="wiK">Seçenekleri değiştiren karar</span>${fLink(FI[f.dependsOn])} — o karar değişince bu kararın seçenekleri de değişir.</p>`);
 if(f.rowsFrom&&FI[f.rowsFrom])a.push(`<p><span class="wiK">Satırların kaynağı</span>${fLink(FI[f.rowsFrom])}</p>`);
 if(f.optionsFrom&&FI[f.optionsFrom])a.push(`<p><span class="wiK">Seçeneklerin kaynağı</span>${fLink(FI[f.optionsFrom])}</p>`);
 return a.join("")}
/* ---- 4) Şu anki durum ---- */
function nowHtml(f){let a=[],vv="";try{vv=typeof ocVal==="function"?ocVal(f):""}catch(e){}
 a.push(`<div class="wiVal">${has(f)?vv||'<span class="ocEmpty">Verildi</span>':'<span class="ocEmpty">Henüz karar verilmedi</span>'}</div>`);
 let C=[];try{C=(typeof window.grAllConflicts==="function"?window.grAllConflicts():[]).filter(c=>c.id===f.id||c.id2===f.id)}catch(e){}
 if(C.length)a.push(`<div class="wiWarn"><b>⚠ Bu kararla ilgili uyarı (${C.length})</b>`+ul(C.slice(0,8).map(c=>`${c.k?`<small>${E(c.k)}</small> `:""}${E(c.m||c.t||"")}`))+"</div>");
 let n="";try{n=(state.fieldNotes||{})[f.id]||""}catch(e){}if(n)a.push('<p class="wiHint">Bu karara ek açıklama yazılmış; kuralın sonuna “Ek açıklama” olarak eklenir.</p>');
 return a.join("")}
/* ---- 5) Bölüm rehberi ---- */
function guideHtml2(f){let s=sec(f),g=s?(DATA.sectionGuides||{})[s.id]||{}:{},a=[];
 if((g.criteria||[]).length)a.push(`<details class="wiG"><summary>Bölümün seçim ölçütleri (${g.criteria.length})</summary>${ul(g.criteria.map(E))}</details>`);
 if((g.pitfalls||[]).length)a.push(`<details class="wiG"><summary>Dikkat edilecekler (${g.pitfalls.length})</summary>${ul(g.pitfalls.map(E))}</details>`);
 let R=(g.resources||[]).filter(r=>r&&OKU.test(r.url||""));
 if(R.length)a.push(`<details class="wiG"><summary>Kaynaklar (${R.length})</summary>${ul(R.map(r=>`<a href="${E(r.url)}" target="_blank" rel="noopener noreferrer">${E(r.title||r.url)}<span aria-hidden="true"> ↗</span></a>${r.note?` <small>${E(r.note)}</small>`:""}`))}</details>`);
 return a.join("")}
function wiHtml(id){let f=FI[id];if(!f)return "";let s=sec(f),g=s?(DATA.sectionGuides||{})[s.id]||{}:{},n=num(f.id),ar=areaOf(s);
 let st=!vis(f)?'<span class="wiB off">Koşulu kapalı</span>':has(f)?'<span class="wiB sel">Karar verildi</span>':'<span class="wiB">Karar bekliyor</span>';
 let purpose=[f.whatis&&f.whatis.purpose?P(f.whatis.purpose):"",P(f.explanation),
  (f.scenario||f.example)&&f.type!=="text"&&f.type!=="textarea"?`<div class="wiMeta">${f.scenario?`<p><span>Ne zaman önemli</span>${E(f.scenario)}</p>`:""}${f.example?`<p><span>Sitede / çıktıda nasıl görünür</span>${E(f.example)}</p>`:""}</div>`:
  (f.scenario?`<div class="wiMeta"><p><span>Ne zaman önemli</span>${E(f.scenario)}</p></div>`:""),
  g.purpose?`<p class="wiSecP"><span class="wiK">Bölümün amacı (${E(s.name)})</span>${E(g.purpose)}</p>`:""].join("");
 return `<div class="wiHead"><div class="wiPath">${E(path(f))}</div><h2>${n?`<span class="wiN">${E(n)}</span>`:""}${E(f.label)}</h2>
  <div class="wiChips"><span class="wiB ty">${E(TYPE[f.type]||f.type)}</span>${st}${f.required?'<span class="wiB req">Zorunlu</span>':""}${AU(s)?'<span class="wiB">Denetim seçimi</span>':""}</div></div>
  <div class="wiBody">${box("Bu karar ne için?",purpose)}${box(f.type==="select"||f.type==="multiselect"||f.type==="boolean"?"Nasıl seçilmeli?":"Nasıl doldurulmalı?",howHtml(f))}
  ${box("Seçiminize bağlı olarak neler olur?",effectHtml(f))}${box("Bu karar neye bağlı?",depHtml(f))}${box("Şu anki durum",nowHtml(f))}${box("Bölüm rehberinden",guideHtml2(f),"wiGuide")}</div>`}
/* ---- Panel ---- */
let DLG=null,LASTF=null,CUR="";
function dlg(){if(DLG&&document.body.contains(DLG))return DLG;DLG=document.createElement("dialog");DLG.id="wiDlg";DLG.setAttribute("aria-labelledby","wiTitle");
 DLG.innerHTML='<div class="wiTop"><b id="wiTitle">Bu nedir?</b><span class="wiTopA"><button type="button" class="wiGoBtn" id="wiGoBtn">Karara git</button><button type="button" class="wiX" aria-label="Kapat" onclick="wiClose()">✕</button></span></div><div class="wiScroll" id="wiScroll"></div>';
 DLG.addEventListener("click",e=>{if(e.target===DLG)wiClose()});DLG.addEventListener("close",()=>{document.documentElement.classList.remove("wiOn");if(LASTF&&document.body.contains(LASTF))try{LASTF.focus()}catch(e){}});
 document.body.appendChild(DLG);return DLG}
window.wiHtml=wiHtml;
window.wiOpen=function(id,ev){let f=FI[id];if(!f)return;if(ev&&ev.stopPropagation)ev.stopPropagation();LASTF=document.activeElement;CUR=id;let d=dlg();
 d.querySelector("#wiScroll").innerHTML=wiHtml(id);d.querySelector("#wiScroll").scrollTop=0;
 let gb=d.querySelector("#wiGoBtn"),s=sec(f),here=typeof activeFieldId!=="undefined"&&activeFieldId===id;gb.hidden=here||!vis(f)||!s;gb.onclick=()=>{wiClose();goToField(s.id,f.id)};
 if(!d.open){try{d.showModal()}catch(e){d.setAttribute("open","")}}document.documentElement.classList.add("wiOn");setTimeout(()=>{let x=d.querySelector(".wiX");x&&x.focus()},0)};
window.wiClose=function(){if(DLG&&DLG.open){try{DLG.close()}catch(e){DLG.removeAttribute("open")}}};
window.wiGo=function(sid,fid){let f=FI[fid];if(!f)return;if(!vis(f)){wiOpen(fid);return}wiClose();goToField(sid,fid)};
/* ---- Düğmeler ---- */
const btn=(id,cls)=>`<button type="button" class="wiBtn${cls?" "+cls:""}" data-v26="view" data-wi="${E(id)}" onclick="wiOpen('${E(id)}',event)" title="Bu karar ne için, nasıl seçilir, seçime bağlı ne olur" aria-label="Bu nedir? — ${E((FI[id]||{}).label||"")} açıklaması"><span aria-hidden="true">ⓘ</span> Bu nedir?</button>`;
function deco(){let fb=document.getElementById("fieldBox");if(fb)fb.querySelectorAll(".field[data-field-id]>h2").forEach(h=>{if(h.querySelector(":scope>.wiBtn"))return;let id=h.parentElement.dataset.fieldId;if(!FI[id])return;h.insertAdjacentHTML("beforeend",btn(id))});
 let cr=document.getElementById("fieldCrumb");if(cr&&typeof activeFieldId!=="undefined"&&activeFieldId&&FI[activeFieldId]){let b=cr.querySelector(".wiBtn");if(b&&b.dataset.wi!==activeFieldId){b.remove();b=null}if(!b)cr.insertAdjacentHTML("beforeend",btn(activeFieldId,"wiCrumb"))}}
let RAF=0;const later=()=>{if(RAF)return;RAF=requestAnimationFrame(()=>{RAF=0;deco()})};
function attach(){let fb=document.getElementById("fieldBox"),cr=document.getElementById("fieldCrumb");if(!fb)return;
 new MutationObserver(later).observe(fb,{childList:true,subtree:true});if(cr)new MutationObserver(later).observe(cr,{childList:true});deco()}
if(document.readyState!=="loading")attach();else document.addEventListener("DOMContentLoaded",attach);
document.addEventListener("keydown",e=>{if(e.key==="Escape"&&DLG&&DLG.open){e.preventDefault();wiClose()}});
})();
