/* 10. Satış İstihbaratı — ikinci tur arayüzü (2026-12-10). Veri docs/satis-istihbarati/ (kaynak.py + kaynak_kitle.py → satis.json → satis_ekle.py).
   - Hedef hesaplar (si_accounts): öncelik (A / B / C) Önceliklendirme Yöntemi'ne (si_priority) göre hesaplanır — kartların altında özet ve
     A hesapları, satın alma komitesi kapsamı; kurala "Öncelik dağılımı" ve CRM açıksa CRM aktarım cümlesi eklenir.
   - Hesap araştırma promptu (Claude) + JSON içe aktarma → si_accounts / si_contacts (firma adına göre güncellenir, yeni firma eklenir).
   - 10.12 Satış Oyun Kitabı (si_playbook): rehberin başında oyun kitabı kutusu — satis-oyun-kitabi-<marka>.md (kopyala / indir / önizle),
     rakip kartları (Rakipler › Rakip Listesi + Rakip Aksiyonları), kişiselleştirme promptu.
   - Uyarılar (GR_EXTRA): telefonla satışta izin kontrolü, site ziyaretçisi sinyali ve çerez onayı, aday bulma aracı ve yurt dışı aktarım,
     sahibi olmayan Tier 1 hesap, listede olmayan hesaba bağlı kişi, CRM'de toplu içe aktarma kaynağı.
   Yalnız görünüm ve kural eki; değer değiştirilmez. Test kancası window.SAL = {prio, counts, playbookMd, researchPrompt, personalPrompt, importJson, warns}.
   Kaynak docs/v26/v26-sales.{js,css} → docs/satis-istihbarati/arayuz_ekle.py */
(function(){
const ACC="si_accounts",CON="si_contacts",PB="si_playbook";
const nz=s=>(typeof norm==="function"?norm(String(s??"")):String(s??"").toLowerCase()).trim();
const on=id=>!!(FI[id]&&shown(FI[id]));
const arr=id=>Array.isArray(state[id])?state[id]:[];
const has=(id,v)=>on(id)&&Array.isArray(state[id])&&state[id].includes(v);
const rows=id=>FI[id]&&window.FT?FT.rxRows(FI[id]):[];
const lab=(id,v)=>{let o=(FI[id]&&FI[id].options||[]).find(o=>o.value===v);return o?o.label:String(v)};
const col=(id,c,v)=>{let C=(FI[id].columns||[]).find(x=>x.id===c);let o=C&&(C.options||[]).find(o=>o.value===v);return o?o.label:String(v??"")};
const firm=r=>String(r&&r.firma||"").trim();

/* öncelik */
function prio(r){let m=on("si_priority")?state.si_priority:"";if(!m||r.durum==="disq")return "";
 if(m==="tier")return {T1:"A",T2:"B",T3:"C"}[r.tier]||"?";
 if(m==="fit_only")return {high:"A",mid:"B",low:"C"}[r.uyum]||"?";
 if(!r.uyum)return "?";if(r.uyum==="low")return "C";if(r.uyum==="high")return r.sinyal==="yes"?"A":r.sinyal==="no"?"B":"?";return r.sinyal==="yes"?"B":r.sinyal==="no"?"C":"?"}
function counts(){let c={A:0,B:0,C:0,"?":0};rows(ACC).forEach(r=>{let p=prio(r);if(p)c[p]++});return c}
const PRN={fit_signal:"uyum ve sinyale göre (yüksek uyum + sinyal = A)",fit_only:"yalnız ICP uyumuna göre",tier:"hesap katmanına göre (T1 = A)"};

/* kural eki */
const _rule=rule;rule=function(f){let t=_rule.apply(this,arguments);if(!t||!f)return t;
 if(f.id===ACC){let R=rows(ACC);if(R.length&&on("si_priority")&&state.si_priority){let c=counts();t+=" Öncelik dağılımı ("+(PRN[state.si_priority]||"")+"): A "+c.A+", B "+c.B+", C "+c.C+(c["?"]?", hesaplanamayan "+c["?"]+" (uyum ya da sinyal eksik)":"")+". Satış ekibi önce A hesaplarına ulaşır; hedef dışı (disq) hesaplara ulaşılmaz."}
  if(R.length&&has("modules_extra","crm"))t+=" Hedef hesaplar ve bağlı kişiler CRM'e firma ve kişi kaydı olarak aktarılır; her kayıtta kaynak ve tarih tutulur, CRM'deki kayıt esas alınır ve bu liste ondan güncellenir."}
 return t};

/* hesap araştırma promptu + içe aktarma */
const B2C_SIG=["si_b2c_signals","si_b2c_signal_sources","si_b2c_signal_sla"];
function secRules(sid,ex){return (FI&&Object.values(FI)||[]).filter(f=>f.section===sid&&!(ex&&ex.includes(f.id))&&shown(f)&&typeof navF==="function"&&navF(f)!==false&&isset(f)).map(f=>rule(f)).filter(Boolean)}
const brand=()=>String(state.mk_brand_name||state.project_name||"").trim();
function researchPrompt(){let R=rows(ACC),L=R.map(r=>"- "+firm(r)+(r.alan?" ("+r.alan+")":"")).join("\n")||"- (liste boş: ICP ölçütlerine uyan firmaları sen öner, en çok 20)";
 return ["ROL: B2B satış araştırmacısı. "+(brand()?brand()+" için ":"")+"hedef hesapları araştır.","",
 "İDEAL MÜŞTERİ PROFİLİ VE KURALLAR",...secRules("si_icp").map(x=>"- "+x),"",
 secRules("si_signals",B2C_SIG).length?"SATIN ALMA SİNYALLERİ\n"+secRules("si_signals",B2C_SIG).map(x=>"- "+x).join("\n")+"\n":"",
 "ARAŞTIRILACAK HESAPLAR",L,"",
 "ÇALIŞMA KURALLARI",
 "- Yalnız herkese açık ve ticari kaynakları kullan (firmanın sitesi, ticaret sicili, haberler, KAP, şirket veri tabanları). Her bilgi için kaynak adresi ve tarih yaz.",
 "- Kişi bilgisi olarak yalnız ad, unvan ve rol yaz; kişisel e-posta, kişisel telefon, adres, özel hayat bilgisi yazma. İş iletişim bilgisini yalnız firmanın kendi yayınladığı kaynaktan al.",
 "- Bilmediğin alanı boş bırak; tahmin etme. Uyum ve sinyal değerlendirmesini kısa gerekçesiyle 'not' alanına yaz.",
 "- LinkedIn'i otomatik araçla tarama; yalnız kendi elle bulduğun herkese açık bilgiyi kullan.","",
 "ÇIKTI: yalnız aşağıdaki biçimde tek bir JSON.",
 '{"hesaplar":[{"firma":"","alan":"ornek.com","sektor":"","calisan":"1-10 | 11-50 | 51-200 | 201-1000 | 1000+","tier":"T1 | T2 | T3","uyum":"high | mid | low","sinyal":"yes | no","kaynak":"https://… (tarih)","not":""}],',
 ' "kisiler":[{"hesap":"(firma adı, hesaplardakiyle aynı)","ad":"","unvan":"","rol":"economic | champion | technical | user | procurement","kaynak":"https://… (tarih)"}]}'].filter(x=>x!==null).join("\n").replace(/\n{3,}/g,"\n\n")}
function pick(c,v){if(v==null||v==="")return undefined;if(c.type==="boolean"){let s=nz(v);return typeof v==="boolean"?v:/^(evet|yes|true|1)$/.test(s)?true:/^(hayir|no|false|0)$/.test(s)?false:undefined}
 if(c.type==="select"){let s=nz(v),o=(c.options||[]).find(o=>nz(o.value)===s||nz(o.label)===s);return o?o.value:undefined}
 if(c.type==="date"){let s=String(v).trim();return /^\d{4}-\d{2}-\d{2}$/.test(s)?s:undefined}
 let s=String(v).trim().slice(0,500);return s||undefined}
function merge(id,list,key){let f=FI[id];if(!f||!Array.isArray(list))return [0,0];let cur=rows(id).map(x=>({...x})),n=0,u=0;
 list.forEach(o=>{if(!o||typeof o!=="object")return;let r={};f.columns.forEach(c=>{let v=pick(c,o[c.id]!==undefined?o[c.id]:o[c.label]);if(v!==undefined)r[c.id]=v});
  let k=key(r);if(!k)return;let i=cur.findIndex(x=>key(x)===k);if(i>=0){let k0=f.columns[0].id;cur[i]={...cur[i],...r,[k0]:cur[i][k0]||r[k0]};u++}else{cur.push(r);n++}});
 if(cur.length)state[id]=cur;return [n,u]}
function importJson(txt){let d;try{d=JSON.parse(String(txt||"").replace(/^\s*```(json)?|```\s*$/g,""))}catch(e){return "JSON okunamadı: "+e.message}
 if(Array.isArray(d))d={hesaplar:d};let H=d.hesaplar||d.accounts||[],K=d.kisiler||d.contacts||[];if(!H.length&&!K.length)return 'Beklenen biçim: {"hesaplar":[…], "kisiler":[…]}';
 let a=merge(ACC,H,r=>nz(r.firma)),b=on(CON)?merge(CON,K,r=>r.ad&&r.hesap?nz(r.hesap)+"|"+nz(r.ad):""):[0,0];
 if(typeof faAuto==="function"){faAuto(ACC);if(b[0]+b[1])faAuto(CON)}save();renderRules();renderProgress();refreshField(ACC);if(on(CON))refreshField(CON);
 return "Hesaplar: "+a[0]+" yeni, "+a[1]+" güncellendi."+(on(CON)?" Kişiler: "+b[0]+" yeni, "+b[1]+" güncellendi.":K.length?" Kişiler alınmadı (Satın Alma Komitesi Kişileri kararı görünmüyor).":"")}
window.salImport=function(){let t=document.getElementById("salImpTx"),m=document.getElementById("salImpMsg");if(!t||!m)return;if(!requireProject())return;m.textContent=importJson(t.value)};
window.salCopy=function(k,b){let t=k==="research"?researchPrompt():k==="personal"?personalPrompt():playbookMd();navigator.clipboard.writeText(t).then(()=>{if(b){let o=b.textContent;b.textContent="Kopyalandı ✓";setTimeout(()=>b.textContent=o,2000)}})};

window.FT_TOOLS=window.FT_TOOLS||{};
window.FT_TOOLS[ACC]=function(f){let R=rows(ACC),m=on("si_priority")?state.si_priority:"",c=counts();
 let pr=!R.length?"":!m?`<p class="salNote">Öncelik hesaplanması için <button type="button" class="linkBtn" onclick="goToField('si_icp','si_priority')">Önceliklendirme Yöntemi</button> kararını verin.</p>`:
  `<div class="salPrio"><b>Öncelik</b> <span class="salP A">A ${c.A}</span><span class="salP B">B ${c.B}</span><span class="salP C">C ${c.C}</span>${c["?"]?`<span class="salP Q" title="Uyum ya da sinyal girilmemiş">? ${c["?"]}</span>`:""}<small>${E(PRN[m]||"")}</small></div>`+
  (R.filter(r=>prio(r)==="A").length?`<table class="salTbl"><thead><tr><th>A hesabı</th><th>Katman</th><th>Durum</th><th>Sahip</th>${on(CON)?"<th>Komite kapsamı</th>":""}</tr></thead><tbody>${R.filter(r=>prio(r)==="A").map(r=>{let roles=on(CON)?[...new Set(rows(CON).filter(x=>nz(x.hesap)===nz(firm(r))).map(x=>x.rol).filter(Boolean))]:[];
   return `<tr><td>${E(firm(r))}</td><td>${E(r.tier||"—")}</td><td>${E(r.durum?col(ACC,"durum",r.durum):"—")}</td><td>${r.sahip?E(r.sahip):'<span class="salWarn">sahip yok</span>'}</td>${on(CON)?`<td>${roles.length?roles.map(x=>E(col(CON,"rol",x))).join(", "):'<span class="salWarn">kişi yok</span>'}</td>`:""}</tr>`}).join("")}</tbody></table>`:"");
 return `<div class="salTools">${pr}<details class="salImp"><summary>Hesap araştırması (Claude) ve içe aktarma</summary><p>Talimatı Claude'a verin; dönen JSON'u aşağıya yapıştırıp içe aktarın. Aynı adlı firma güncellenir, yeni firma eklenir${on(CON)?"; kişiler Satın Alma Komitesi Kişileri'ne yazılır":""}.</p><div class="blAct"><button type="button" class="btn" onclick="salCopy('research',this)">Araştırma talimatını kopyala</button></div><textarea class="control" rows="6" id="salImpTx" aria-label="Claude'dan dönen JSON"></textarea><div class="blAct"><button type="button" class="btn dark" onclick="salImport()">İçe aktar</button></div><p class="prHint" id="salImpMsg" aria-live="polite"></p></details></div>`};

/* oyun kitabı */
const PARTS=["audiences","segments","signals","tools_rules","sequences","battlecards","accounts","metrics"];
const AUD_SEC={b2c:"si_b2c",b2g:"si_b2g",channel:"si_channel",nonprofit:"si_donors"};
function rivalCards(){let L=typeof ocRivals==="function"?ocRivals():[];if(!L.length)return [];let A=state.ip_rv_actions&&typeof state.ip_rv_actions==="object"?Object.values(state.ip_rv_actions):[],
 sl=x=>nz(x).replace(/[^a-z0-9]+/g,"-").replace(/^-+|-+$/g,"");
 return L.map(r=>{let k=sl(r.ad||r.url),acts=A.filter(a=>a&&a.rakip&&(a.rakip===k||a.rakip.replace(/-\d+$/,"")===k));
  return ["### "+(r.ad||r.url),[r.url?"- Site: "+r.url:"",r.tur?"- Tür: "+r.tur:""].filter(Boolean).join("\n"),
   acts.length?acts.map(a=>["- Hamle: "+(a.hamle||"—"),a.strateji?"  - Karşı strateji: "+a.strateji:"",a.avantaj?"  - Bizim avantajımız: "+a.avantaj:""].filter(Boolean).join("\n")).join("\n"):"- Karşı aksiyon girilmedi (Rakipler › Rakip Aksiyonları)."].filter(Boolean).join("\n")})}
function playbookMd(){let sel=on("si_playbook_parts")&&Array.isArray(state.si_playbook_parts)&&state.si_playbook_parts.length?state.si_playbook_parts:PARTS,
 out=["# Satış oyun kitabı"+(brand()?" — "+brand():""),"",`> Cortex Configurator ile üretildi · ${new Date().toLocaleDateString("tr-TR")}. Kaynak: Satış kararları.`,""],
 blk=(t,L)=>{L=L.filter(Boolean);if(L.length)out.push("## "+t,"",...L.map(x=>/^(#|-|\|)/.test(x)?x:"- "+x),"")};
 PARTS.filter(p=>sel.includes(p)).forEach(p=>{
  if(p==="audiences"){blk("Hedef kitleler",[on("si_audiences")&&arr("si_audiences").length?"Satış hedef kitleleri: "+arr("si_audiences").map(v=>lab("si_audiences",v)).join(", ")+".":""]);
   arr("si_audiences").forEach(a=>{let s=AUD_SEC[a];if(s&&SI[s])blk(SI[s].name,secRules(s))})}
  if(p==="segments")blk("İdeal müşteri profili ve segmentler",[...secRules("si_icp"),...secRules("si_b2c_icp")]);
  if(p==="signals")blk("Satın alma sinyalleri",secRules("si_signals"));
  if(p==="tools_rules")blk("Araçlar, veri ve erişim kuralları",[...secRules("mk_prospect"),...secRules("si_enrich")]);
  if(p==="sequences")blk("Erişim dizileri",secRules("si_outreach").filter(x=>!/^(Ölçüm|Ölçülecek)/.test(x)));
  if(p==="battlecards"){let C=rivalCards();if(C.length)out.push("## Rakip kartları","",...C,"")}
  if(p==="accounts"){let R=rows(ACC).filter(r=>prio(r)==="A"||(!on("si_priority")&&r.tier==="T1"));if(R.length)out.push("## Öncelikli hesaplar","","| Hesap | Katman | Durum | Sahip |","|---|---|---|---|",...R.map(r=>`| ${firm(r).replace(/\|/g,"/")} | ${r.tier||"—"} | ${r.durum?col(ACC,"durum",r.durum):"—"} | ${String(r.sahip||"—").replace(/\|/g,"/")} |`),"")}
  if(p==="metrics")blk("Ölçüm ve hedefler",["si_metrics","si_target_meetings"].filter(on).filter(id=>isset(FI[id])).map(id=>rule(FI[id])))});
 out.push("## Kullanım","","- Bu dosya satış ekibinin ve satış ajanının ortak başvuru kaynağıdır; kararlar değişince yeniden indirin.","- Kişisel veri, ticari ileti ve yurt dışı aktarım kuralları her erişimde geçerlidir; şüphede KVKK sorumlusuna sorun.");
 return out.join("\n").replace(/\n{3,}/g,"\n\n")+"\n"}
function personalPrompt(){let R=rows(ACC).filter(r=>prio(r)==="A"||(!on("si_priority")&&r.tier==="T1")),K=on(CON)?rows(CON):[];
 return ["ROL: B2B satış metin yazarı. "+(brand()?brand()+" adına ":"")+"öncelikli hesaplar için ilk temas taslakları yaz.","",
 "ERİŞİM KURALLARI",...[...secRules("si_outreach"),...secRules("mk_prospect")].map(x=>"- "+x),"",
 "HESAPLAR VE KİŞİLER",...(R.length?R.map(r=>"- "+firm(r)+(r.sektor?" · "+r.sektor:"")+(r.not?" · "+r.not:"")+(K.filter(x=>nz(x.hesap)===nz(firm(r))).map(x=>"\n  - "+[x.ad,x.unvan,x.rol?col(CON,"rol",x.rol):""].filter(Boolean).join(", ")).join(""))):["- (Öncelikli hesap yok: önce Hedef Hesap Listesi'ni doldurun.)"]),"",
 "YAZIM KURALLARI","- Her hesap için kişi başına tek taslak; konu satırı ≤ 60 karakter, gövde ≤ 120 kelime, tek net soru ya da çağrı.",
 "- Kişiselleştirme yalnız listede ve kaynaklarda olan bilgiye dayanır; bilgi uydurma, rakibi kötüleme, kanıtsız iddia yazma.",
 "- Her taslağın sonunda ret yolu (\"bu konuda yazmamamı isterseniz yanıtlamanız yeterli\") ve gönderenin kimliği bulunur.",
 "- Çıktı: hesap → kişi → konu → gövde. Taslaklar gönderilmez; satış temsilcisi kontrol edip gönderir."].join("\n")}
const fname=()=>"satis-oyun-kitabi-"+(typeof exSlug==="function"?exSlug(brand()||"proje")||"proje":"proje")+".md";
window.salDl=function(){let b=new Blob([playbookMd()],{type:"text/markdown;charset=utf-8"}),a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=fname();document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},500)};
window.salPrev=function(b){let p=document.getElementById("salPrev");if(!p)return;let o=p.hidden;p.hidden=!o;if(o)p.textContent=playbookMd();b.setAttribute("aria-expanded",o)};
function box(){let A=arr("si_audiences"),R=rows(ACC),C=typeof ocRivals==="function"?ocRivals().length:0,c=counts();
 return `<div class="salBox"><h3>Satış oyun kitabı</h3><p>Seçili bölümlerden <code>${E(fname())}</code> üretilir: satış ekibine, ajansa ya da satış işini yürüten Claude oturumuna verilecek tek dosya.</p>
 <div class="salChips"><span>${A.length?A.map(v=>E(lab("si_audiences",v))).join(" · "):"Hedef kitle seçilmedi"}</span><span>${R.length} hedef hesap${on("si_priority")&&state.si_priority?` · A ${c.A}`:""}</span><span>${C} rakip</span></div>
 ${A.length?"":`<p class="salNote">Önce <button type="button" class="linkBtn" onclick="goToField('si_scope','si_audiences')">Satış Hedef Kitleleri</button> kararını verin.</p>`}
 <div class="blAct"><button type="button" class="btn dark" onclick="salDl()">İndir (.md)</button><button type="button" class="btn" onclick="salCopy('book',this)">Kopyala</button><button type="button" class="btn" aria-expanded="false" onclick="salPrev(this)">Önizle</button><button type="button" class="btn" onclick="salCopy('personal',this)">Kişiselleştirme promptunu kopyala</button></div>
 <pre class="salPrevBox" id="salPrev" hidden></pre></div>`}
window.salExportBox=box;
const _gh=guideHtml;guideHtml=function(s){let h=_gh.apply(this,arguments);if(s&&s.id===PB&&SI[PB])h=h.replace(/^(<div class="guide">)/,"$1"+box());return h};

/* uyarılar */
function warns(){let W=[],t="Satış";
 if(state.si_b2c_phone===true&&on("si_telesales")&&!has("si_telesales","consent_check"))W.push({id:"si_telesales",k:"Eksik bilgi",t,m:"Telefonla satış yapılacak ama arama öncesi İYS / izin kontrolü seçilmedi: izni olmayan numaraya pazarlama araması yapılamaz."});
 if(has("si_signals","web_visit")&&(!state.cookie_manager||state.cookie_manager==="None"))W.push({id:"si_signals",k:"Eksik bilgi",t,m:"Site ziyaretçisi firma tanıma sinyali seçildi ama çerez / onay platformu yok: ziyaretçi tanıma aracı yalnız onaydan sonra çalışmalı."});
 let tools=on("mk_prospect_tools")?arr("mk_prospect_tools").filter(x=>x!=="none"):[];
 if(tools.length&&on("mk_prospect_rules")&&!has("mk_prospect_rules","transfer"))W.push({id:"mk_prospect_rules",k:"Eksik bilgi",t,m:"Aday bulma aracı seçildi ("+tools.map(v=>lab("mk_prospect_tools",v)).join(", ")+") ama yurt dışı aktarım kuralı seçilmedi: bu araçların çoğu veriyi yurt dışında işler (KVKK m. 9)."});
 if(on(ACC)){let T=rows(ACC).filter(r=>r.tier==="T1"&&!String(r.sahip||"").trim()&&r.durum!=="disq");if(T.length)W.push({id:ACC,k:"Eksik bilgi",t,m:"Sahibi yazılmamış Tier 1 hesap: "+T.slice(0,5).map(firm).join(", ")+(T.length>5?" …":"")+"."})}
 if(on(CON)&&on(ACC)){let F=new Set(rows(ACC).map(r=>nz(firm(r)))),X=[...new Set(rows(CON).filter(x=>x.hesap&&!F.has(nz(x.hesap))).map(x=>x.hesap))];if(X.length)W.push({id:CON,k:"Uyumsuzluk",t,m:"Hedef Hesap Listesi'nde olmayan hesaba bağlı kişi: "+X.slice(0,5).join(", ")+(X.length>5?" …":"")+"."})}
 if(tools.length&&has("modules_extra","crm")&&on("crm_lead_sources")&&!has("crm_lead_sources","import"))W.push({id:"crm_lead_sources",k:"Öneri",t,m:"Aday bulma aracı kullanılıyor ama CRM lead kaynaklarında toplu içe aktarma yok: araçtan gelen kayıtlar kaynak etiketiyle içe aktarılmalı."});
 return W}
(window.GR_EXTRA=window.GR_EXTRA||[]).push(warns);
/* 10.1.1 Satış Hedef Kitleleri ← 1.3.1 İş Modeli (+ Ek Modüller › pazar yeri): otomatik işaretleme.
   Kitle hiç seçilmemişse ya da son otomatik seçimle aynıysa İş Modeli'ne göre yazılır (state.si_audAuto = son otomatik değer);
   kullanıcı kitle ekler / çıkarırsa (boşaltmak dahil) si_audAuto=false olur: seçimi korunur, artık güncellenmez. */
const AUD="si_audiences";
const same=(x,y)=>Array.isArray(x)&&Array.isArray(y)&&x.length===y.length&&x.every(v=>y.includes(v));
function audAuto(){let f=FI[AUD],bf=FI.business_model;if(!f||!bf||!shown(bf)||!state.business_model)return null;let v=[];
 [].concat(f.recommend||[]).forEach(rc=>{let g=FI[rc.field];if(!g||!shown(g))return;let src=state[rc.field];[].concat(src==null?[]:src).forEach(x=>(rc.map[x]||[]).forEach(y=>v.includes(y)||v.push(y)))});
 let ord=(f.options||[]).map(o=>o.value);return v.sort((a,b)=>ord.indexOf(a)-ord.indexOf(b))}
function audSync(){let a=audAuto();if(!a||!a.length)return false;let cur=state[AUD],m=state.si_audAuto,empty=cur==null||(Array.isArray(cur)&&!cur.length);
 if((empty&&m===undefined)||(m!==undefined&&same(cur,m))){let ch=!same(cur,a);if(ch)state[AUD]=a.slice();if(!same(m,a))state.si_audAuto=a.slice();if(ch&&typeof faAuto==="function")try{faAuto(AUD)}catch(e){}return ch}
 if(Array.isArray(m)&&!same(cur,m))state.si_audAuto=false;return false}
const audOn=()=>Array.isArray(state.si_audAuto)&&same(state[AUD],state.si_audAuto);
if(typeof ocSync==="function"){const _os=ocSync;ocSync=function(){let r=_os.apply(this,arguments);try{audSync()}catch(e){console.error("Satış hedef kitlesi",e)}return r}}
const _one=one;one=function(f){let h=_one.apply(this,arguments);if(!f||f.id!==AUD||!audOn())return h;let bf=FI.business_model,num=typeof window.fieldNum==="function"?window.fieldNum("business_model"):"",
 bl=bf?lab("business_model",state.business_model):"",mp=has("modules_extra","marketplace")?" ve Ek Modüller'deki pazar yeri seçimi":"";
 let note=`<p class="salAuto">✓ ${E((num?num+" ":"")+(bf?bf.label:"İş Modeli"))} kararından (${E(bl)})${E(mp)} otomatik işaretlendi. İş Modeli değişirse bu seçim de güncellenir; burada kitle ekler ya da çıkarırsanız seçiminiz korunur. <button type="button" class="linkBtn" data-v26="view" onclick="goToField('${bf?bf.section:""}','business_model')">İş Modeli'ne git →</button></p>`;
 let i=h.indexOf('<div class="options"');return i<0?h:h.slice(0,i)+note+h.slice(i)};
window.SAL={audAuto,audSync,prio,counts,playbookMd,researchPrompt,personalPrompt,importJson,warns,fname};
})();
