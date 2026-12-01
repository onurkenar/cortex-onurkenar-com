/* Üçüncü Taraf Hizmet ve Veri İşleyen Kaydı — G3 (2026-12-01, Cortex Geliştirme Talimatı). Alan svc_registry (genel tablo, kart
   düzeni; v26-field-types.js). Bu blok tablodan yedi çıktı üretir ve ilgili kararın kuralına ekler (karar verilmemişse ya da gizliyse
   aynı metin Hizmet Kaydı'nın kuralında yazılır — iki yerde birden çıkmaz):
     privacy_regime → yurt dışı aktarım listesi · privacy_inventory → veri işleyen / sözleşme listesi · security_controls → CSP izin
     listesi (sayfa türüne göre ayrı) · cdn_third_party → izinli betik kaynakları (onay kategorisine göre) · consent_mode → çerez
     kategori eşlemesi · deploy_platform → planlar ve bütçe · dependency_policy → onaylı servis kaydı.
   Çelişkiler window.GR_EXTRA ile üst şeritteki sayaca gider: yurt dışında kişisel veri + aktarım dayanağı yok / "yurt içi";
   kişisel veri işleyip rolü "kişisel veri yok". Durumu "Önerildi" olan hizmet promptta "onay bekliyor" diye çıkar.
   "İçe aktar (JSON)": dizi ya da {hizmetler|services:[…]}; seçenekler değer ya da Türkçe adıyla; aynı adlı kayıt güncellenir.
   Kaynak docs/v26/v26-service-registry.{js,css} → docs/v26/hizmet_kaydi_ekle.py */
(function(){
if(window.SR_CORE)return;window.SR_CORE=1;
const ID="svc_registry",fld=()=>FI[ID];
const on=()=>!!fld()&&shown(fld());
const col=k=>fld().columns.find(c=>c.id===k);
const L=(k,v)=>FT.cellShow(col(k),v);
const rows=()=>on()?FT.rxRows(fld()):[];
const act=()=>rows().filter(r=>r.status!=="removed");
const nm=r=>String(r.name||"").trim()||"(adsız hizmet)";
const abroad=r=>r.personal_data===true&&!!r.data_region&&r.data_region!=="tr";
const doms=r=>String(r.domains||"").split(/[,\s]+/).map(x=>x.trim()).filter(Boolean);
const dirs=r=>Array.isArray(r.csp)?r.csp:[];
const scopes=r=>Array.isArray(r.csp_scope)&&r.csp_scope.length?r.csp_scope:["public"];
const CATS=["necessary","functional","analytics","marketing","none"];
const DIRS=["script-src","connect-src","frame-src","img-src","style-src","font-src","form-action"];
function byCat(a,fmt){let g={};a.forEach(r=>{let k=r.consent_category||"_";(g[k]=g[k]||[]).push(fmt(r))});
 return CATS.concat("_").filter(k=>g[k]).map(k=>(k==="_"?"kategorisi belirtilmemiş":L("consent_category",k))+": "+g[k].join(", ")).join("; ")}

const OUT={
 privacy_regime(){let a=act().filter(abroad);
  return a.length?"Hizmet kaydına göre yurt dışına kişisel veri aktaran hizmetler (KVKK m. 9): "+a.map(r=>nm(r)+" — "+L("data_region",r.data_region)+", dayanak: "+(r.transfer_basis&&r.transfer_basis!=="none"?L("transfer_basis",r.transfer_basis):"seçilmedi")+(r.dpa_status?", sözleşme: "+L("dpa_status",r.dpa_status):"")).join("; ")+". Standart sözleşmeyle yapılan aktarımda sözleşme imzadan sonra beş iş günü içinde Kurul'a bildirilir."
   :"Hizmet kaydına göre yurt dışına kişisel veri aktaran hizmet yoktur."},
 privacy_inventory(){let a=act().filter(r=>r.personal_data===true);if(!a.length)return "Hizmet kaydında kişisel veri işleyen üçüncü taraf hizmet yoktur.";
  let p=a.filter(r=>r.role==="processor"),c=a.filter(r=>r.role==="controller"),o=a.filter(r=>r.role!=="processor"&&r.role!=="controller"),t=[];
  if(p.length)t.push("veri işleyenler: "+p.map(r=>nm(r)+" (sözleşme: "+(r.dpa_status?L("dpa_status",r.dpa_status):"belirtilmedi")+")").join(", "));
  if(c.length)t.push("ayrı veri sorumluları: "+c.map(nm).join(", "));if(o.length)t.push("rolü belirtilmeyenler: "+o.map(nm).join(", "));
  let pend=p.filter(r=>!r.dpa_status||r.dpa_status==="pending").map(nm);
  return "Hizmet kaydından üretilen veri işleyen listesi — "+t.join("; ")+"."+(pend.length?" Sözleşmesi tamamlanmamış: "+pend.join(", ")+"; sözleşme imzalanmadan bu hizmetlere kişisel veri gönderilmez.":"")},
 security_controls(){let M={},miss=[];
  act().forEach(r=>{let d=doms(r),x=dirs(r);if(!x.length)return;if(!d.length){miss.push(nm(r));return}
   scopes(r).forEach(s=>x.forEach(k=>{M[s]=M[s]||{};M[s][k]=M[s][k]||new Set();d.forEach(h=>M[s][k].add(h))}))});
  let parts=["public","panels","checkout","maps"].filter(s=>M[s]).map(s=>L("csp_scope",[s])+": "+DIRS.filter(k=>M[s][k]).map(k=>k+" 'self' "+[...M[s][k]].join(" ")).join("; "));
  if(!parts.length&&!miss.length)return"";
  return "İçerik Güvenliği Politikası (CSP) izin listesi hizmet kaydından üretilir ve sayfa türüne göre ayrıdır"+(parts.length?" — "+parts.join(" · "):"")+"."+(miss.length?" Alan adı girilmediği için CSP'ye eklenemeyenler: "+miss.join(", ")+".":"")+" Kayıtta olmayan alan adı CSP'ye eklenmez."},
 cdn_third_party(){let a=act().filter(r=>dirs(r).includes("script-src"));if(!a.length)return"";
  return "Tarayıcıda yüklenen üçüncü taraf betik kaynakları yalnız hizmet kaydındakilerdir — "+byCat(a,r=>nm(r)+(doms(r).length?" ("+doms(r).join(", ")+")":""))+". Analitik ve pazarlama kaynakları kullanıcı onayından sonra yüklenir."},
 consent_mode(){let a=act().filter(r=>r.consent_category&&r.consent_category!=="none");if(!a.length)return"";
  return "Hizmet kaydına göre çerez / onay kategori eşlemesi — "+byCat(a,nm)+". Analitik ve pazarlama kategorisindeki hizmetler kullanıcı onay vermeden yüklenmez; onay geri alınınca durdurulur."},
 deploy_platform(){let a=act().filter(r=>r.plan||r.cost_model);if(!a.length)return"";
  return "Planlar ve bütçe (hizmet kaydından): "+a.map(r=>nm(r)+" — "+[r.plan,r.cost_model&&L("cost_model",r.cost_model)].filter(Boolean).join(", ")).join("; ")+"."},
 dependency_policy(){let R=rows();if(!R.length)return"";
  let ok=R.filter(r=>r.status==="approved"||r.status==="in_use"),pr=R.filter(r=>!r.status||r.status==="proposed"),rm=R.filter(r=>r.status==="removed"),t=[];
  if(ok.length)t.push("onaylı: "+ok.map(r=>nm(r)+" ("+L("status",r.status)+(r.approved_at?", "+FT.dShow(r.approved_at):"")+")").join(", "));
  if(pr.length)t.push("onay bekliyor: "+pr.map(nm).join(", "));if(rm.length)t.push("kaldırıldı: "+rm.map(nm).join(", "));
  return "Onaylı servis kaydı — "+t.join("; ")+". Onay bekleyen hizmet onaylanmadan entegre edilmez, kaldırılan hizmet kullanılmaz; kayıtta olmayan üçüncü taraf hizmet eklenmeden önce kayda “önerildi” olarak girilir."}
};
const TITLE={privacy_regime:"Yurt dışı aktarım listesi",privacy_inventory:"Veri işleyen ve sözleşme listesi",security_controls:"CSP izin listesi",cdn_third_party:"İzinli betik kaynakları",consent_mode:"Çerez kategori eşlemesi",deploy_platform:"Planlar ve bütçe",dependency_policy:"Onaylı servis kaydı"};
/* çıktı hedef kararın kuralına mı gidiyor? (karar görünür ve kuralı boş değil) */
let inT=0;
function tgtOn(k){let f=FI[k];if(!f||!shown(f))return false;inT++;try{return !!rule(f)}finally{inT--}}

const _rule=rule;rule=function(f){let r=_rule.apply(this,arguments);
 if(!r||!f||!OUT[f.id]||!on()||!rows().length)return r;let x=OUT[f.id]();return x?r.replace(/\s*$/,"")+" "+x:r};

window.FT_RULE=window.FT_RULE||{};
window.FT_RULE[ID]=function(f){let R=FT.rxRows(f);
 let list=R.map(r=>{let a=[r.purpose,r.category&&L("category",r.category),r.plan].filter(Boolean);return nm(r)+(a.length?" ("+a.join(", ")+")":"")+" — "+(!r.status||r.status==="proposed"?"onay bekliyor":L("status",r.status))});
 let t="Üçüncü taraf hizmet ve veri işleyen kaydı ("+R.length+" hizmet): "+list.join("; ")+". Kayıtta olmayan üçüncü taraf hizmet projeye eklenmez; yeni hizmet önce bu kayda “önerildi” olarak girilir ve onaylanınca kullanılır.";
 if(inT)return t;let rest=Object.keys(OUT).filter(k=>!tgtOn(k)).map(k=>OUT[k]()).filter(Boolean);return rest.length?t+" "+rest.join(" "):t};

/* çelişkiler → üst şeritteki sayaç */
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[],t="Hizmet kaydında uyumsuzluk",k="Hizmet kaydı";
 act().forEach(r=>{
  if(abroad(r)&&(!r.transfer_basis||r.transfer_basis==="none"))W.push({id:ID,k,t,m:nm(r)+": kişisel veri işliyor, verinin tutulduğu bölge “"+L("data_region",r.data_region)+"”; yurt dışı aktarım dayanağı (yeterlilik kararı ya da KVKK m. 9 standart sözleşme) seçilmeli."});
  else if(abroad(r)&&r.transfer_basis==="domestic")W.push({id:ID,k,t,m:nm(r)+": aktarım dayanağı “Yurt içi” ama verinin tutulduğu bölge “"+L("data_region",r.data_region)+"”."});
  if(r.personal_data===true&&r.role==="none")W.push({id:ID,k,t,m:nm(r)+": kişisel veri işliyor işaretli ama KVKK rolü “Kişisel veri yok”."})});
 return W});

/* araç kutusu: üretilen çıktılar + içe aktarma */
const go=k=>{let f=FI[k];return f?`goToField('${f.section}','${f.id}')`:""};
window.FT_TOOLS=window.FT_TOOLS||{};
window.FT_TOOLS[ID]=function(f){let has=FT.rxRows(f).length;
 let li=Object.keys(OUT).map(k=>{let g=FI[k],x=has?OUT[k]():"",w=!x?"kayıtta bu çıktı için veri yok":tgtOn(k)?"bu kararın kuralına eklendi":"karar verilmediği için Hizmet Kaydı'nın kuralında";
  return `<li><b>${E(TITLE[k])}</b> → ${g?`<button type="button" class="linkBtn" onclick="${go(k)}">${E(g.label)}</button>`:E(k)} <span class="srSt${x?"":" off"}">${E(w)}</span></li>`}).join("");
 return `<div class="rxTools"><button type="button" class="rxAdd" onclick="srImport()">İçe aktar (JSON)</button><input type="file" id="srFile" accept=".json,application/json" hidden onchange="srFile(this)"></div><details class="srOut"><summary>Bu kayıttan üretilen yedi çıktı</summary><ul>${li}</ul></details>`};

const nz=s=>(typeof norm==="function"?norm(String(s??"")):String(s??"").toLowerCase()).trim();
function pick(c,v){if(v==null||v==="")return undefined;
 if(c.type==="boolean"){if(typeof v==="boolean")return v;let s=nz(v);return /^(evet|yes|true|1|var)$/.test(s)?true:/^(hayir|no|false|0|yok)$/.test(s)?false:undefined}
 if(c.type==="select"){let s=nz(v),o=(c.options||[]).find(o=>nz(o.value)===s||nz(o.label)===s);return o?o.value:undefined}
 if(c.type==="multiselect"){let a=(Array.isArray(v)?v:String(v).split(/[,;]/)).map(x=>pick({type:"select",options:c.options},x)).filter(Boolean);return a.length?[...new Set(a)]:undefined}
 if(c.type==="date"){let s=String(v).trim(),m=s.match(/^(\d{1,2})[.\/](\d{1,2})[.\/](\d{4})$/);return m?`${m[3]}-${m[2].padStart(2,"0")}-${m[1].padStart(2,"0")}`:/^\d{4}-\d{2}-\d{2}$/.test(s)?s:undefined}
 if(c.type==="number"){let n=FT.numParse(v,c.decimals);return n==null||isNaN(n)?undefined:n}
 let s=Array.isArray(v)?v.join(", "):String(v).trim();return s||undefined}
function srApply(d){let a=Array.isArray(d)?d:d&&(d.hizmetler||d.services||d.svc_registry);if(!Array.isArray(a))throw new Error("Beklenen biçim: hizmet nesneleri dizisi ya da {\"hizmetler\": […]}.");
 let f=fld(),cur=FT.rxRows(f).map(x=>({...x})),n=0,u=0,skip=0,bad=[];
 a.forEach(o=>{if(!o||typeof o!=="object"){skip++;return}let row={};f.columns.forEach(c=>{let raw=o[c.id]!==undefined?o[c.id]:o[c.label];if(raw===undefined)return;let v=pick(c,raw);if(v===undefined){if(raw!==""&&raw!=null)bad.push((o.name||"?")+" › "+c.label);return}row[c.id]=v});
  if(!row.name){skip++;return}let i=cur.findIndex(x=>nz(x.name)===nz(row.name));if(i>=0){cur[i]={...cur[i],...row};u++}else{cur.push(row);n++}});
 if(cur.length)state[ID]=cur;else delete state[ID];faAuto(ID);save();renderRules();renderProgress();refreshField(ID);
 return {n,u,skip,bad}}
window.srApply=srApply;
window.srImport=function(){if(!requireProject())return;let i=document.getElementById("srFile");if(i)i.click()};
window.srFile=async function(inp){let fl=inp.files&&inp.files[0];inp.value="";if(!fl)return;
 try{let r=srApply(JSON.parse(await fl.text()));alert(`${r.n} hizmet eklendi, ${r.u} hizmet güncellendi`+(r.skip?`, ${r.skip} kayıt atlandı (ad yok)`:"")+(r.bad.length?`.\nOkunamayan değerler: ${r.bad.slice(0,8).join("; ")}${r.bad.length>8?"…":""}`:"."))}
 catch(e){alert("İçe aktarılamadı: "+e.message)}};
window.SR={OUT,tgtOn,rows};
})();
