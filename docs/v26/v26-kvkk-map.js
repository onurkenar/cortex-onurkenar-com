/* KVKK, çerez ve açık rıza haritası (2026-12-10, kullanıcı isteği: "KVKK ve çerez politikaları hangi alanlarda var" → "KVKK, Çerez ve
   Açık Rıza Yönetimi başlığında toplayalım mı" → öneri: merkez bölüm + harita, kararlar yerinde kalır → "evet getir").
   2.8.5 KVKK, Çerez ve Açık Rıza Yönetimi (bölüm privacy) rehberinin başında kart: diğer menülerdeki KVKK, çerez, açık rıza ve
   kişisel veri kararları ana menü / grup sırasıyla, menü numarasıyla (window.fieldNum; koşulu kapalı kararda bölüm numarası),
   konu etiketiyle ve durumuyla (verildi / bekliyor / koşulu kapalı); "Karara git" goToField. Konu süzgeci ve "koşulu kapalı olanları
   göster" oturumluktur. Yalnız görünüm: veri, kural, prompt, kayıt değişmez. Kararların listesi aşağıdaki IT tablosundadır
   (kimlik → konu); veride olmayan kimlik atlanır, kurulum betiği eksik kimlikte durur.
   Test kancası window.KVM = {items, html}. Kaynak docs/v26/v26-kvkk-map.{js,css} → docs/v26/kvkk_harita_ekle.py */
(function(){
const SID="privacy";
/* c çerez ve onay · r açık rıza ve ileti izni · a aydınlatma ve hukuki metin · k kişisel verinin korunması ve aktarımı */
const IT={gr_consent_marketing:"r",gr_export_exceptions:"k",
 popup_rules:"c",form_standard:"a",
 mp_compliance:"k",mp_disputes:"k",il_privacy:"a",sv_privacy:"k",sub_legal:"r",meeting_recording:"r",meeting_invitee_email:"r",cs_session:"r",
 ei_integrator:"k",ei_ops:"k",nt_categories:"r",ml_subscription:"r",mo_guardrails:"r",
 schema_listing:"k",
 ai_data_policy:"k",panel_session:"c",approval_scope:"k",mobile_release:"a",mobile_analytics:"c",db_table_groups:"r",db_table_rules:"k",db_encrypt_data:"k",
 cdn_privacy:"k",
 member_consents:"a",explicit_consent_purposes:"r",pentest_rules:"k",
 dr_measures:"k",backup_location:"k",
 mk_prod_form:"a",mk_mail_consent:"r",mk_sms_consent:"r",mk_evt_privacy:"a",mk_meta_prereq:"a",mk_meta_audience:"r",mk_meta_form:"r",mk_li_form:"r",mk_legal_scope:"k",mk_legal_basis:"k",
 au_data_checks:"c",
 gg_gc_maps:"c",gg_cm_mode:"c",gg_cm_defaults:"c",gg_cm_checks:"c",gg_gtm_settings:"c",gg_ga4_settings:"k",
 mt_cm_mode:"c",mt_privacy:"k",mt_msg_consent:"r",mt_px_settings:"k",mt_verify:"c",
 yz_as_rules:"a",
 kt_people:"r",mk_visual_meta:"r",mk_banned:"r",
 mk_prospect_rules:"a",si_b2c_capture:"r",si_telesales:"r",si_donor_rules:"r",si_playbook_parts:"k"};
const TOP={c:"Çerez ve onay",r:"Açık rıza ve ileti izni",a:"Aydınlatma ve hukuki metin",k:"Kişisel veri koruma ve aktarım"};
const ST={t:"",closed:false};
const MAIN={project:"Kararlar"};
function areaLb(s){let a=AREA(s);return (window.MT_NUM&&MT_NUM[a]?MT_NUM[a]+". ":"")+(MAIN[a]||AREA_LB[a]||a)}
function vis(f){try{return shown(f)&&(typeof navF!=="function"||navF(f)!==false)}catch(e){return false}}
function num(f){let n="";try{n=typeof window.fieldNum==="function"?window.fieldNum(f.id)||"":""}catch(e){}
 if(n)return n;let s="";try{s=typeof window.secNum==="function"?window.secNum(f.section)||"":""}catch(e){}return String(s).replace(/\.$/,"")}
function items(){let so=new Map(S.map((s,i)=>[s.id,i])),fo=new Map(F.map((f,i)=>[f.id,i]));
 return Object.keys(IT).filter(id=>FI[id]&&SI[FI[id].section]&&FI[id].section!==SID).map(id=>{let f=FI[id],s=SI[f.section],v=vis(f),d=false;try{d=v&&!!isset(f)}catch(e){}
  let a=AREA(s);return {id,f,s,t:IT[id],v,d,st:!v?"closed":d?"done":"open",n:num(f),grp:areaLb(s)+(a==="project"||a==="marketing"?" › "+((a==="project"&&typeof GRP==="function"?GRP(s):s.group)||""):""),mo:(window.MT_NUM&&MT_NUM[a])||99,so:so.get(s.id),fo:fo.get(id)}})
  .sort((x,y)=>x.mo-y.mo||x.so-y.so||x.fo-y.fo)}
function html(){let A=items(),c={done:0,open:0,closed:0};A.forEach(x=>c[x.st]++);
 let L=A.filter(x=>(!ST.t||x.t===ST.t)&&(ST.closed||x.st!=="closed")),G=[];
 L.forEach(x=>{let g=G[G.length-1];if(!g||g.k!==x.grp)G.push(g={k:x.grp,L:[]});g.L.push(x)});
 let cnt=t=>A.filter(x=>x.t===t&&(ST.closed||x.st!=="closed")).length;
 let chip=(t,lb,n)=>`<button type="button" class="kvmChip${ST.t===t?" on":""}" aria-pressed="${ST.t===t}" onclick="KVM.topic('${t}')">${E(lb)} <small>${n}</small></button>`;
 let row=x=>`<li class="kvmIt ${x.st}"><span class="kvmNo">${E(x.n||"—")}</span><span class="kvmLb"><b>${E(x.f.label)}</b><small>${E(x.s.name)}</small></span><span class="kvmTp t${x.t}">${E(TOP[x.t])}</span><span class="kvmSt">${x.st==="done"?"✓ Verildi":x.st==="open"?"Bekliyor":"Koşulu kapalı"}</span><button type="button" class="linkBtn" onclick="goToField('${x.s.id}','${x.id}')">${x.v?"Karara git →":"Bölüme git →"}</button></li>`;
 return `<section class="gCard kvmBox" id="kvmBox"><h3>KVKK ve rıza haritası</h3>
<p>Bu bölüm KVKK, çerez ve açık rızanın politika kararlarını tutar. Aynı konudaki uygulama kararları ilgili menülerde, uygulandıkları yerde durur; aşağıda hepsi bir arada. Değişiklik kararın kendi yerinde yapılır.</p>
<p class="kvmSum">Diğer menülerde ${A.length} ilgili karar: <b class="done">${c.done} verildi</b> · <b class="open">${c.open} bekliyor</b> · <b class="closed">${c.closed} koşulu kapalı</b> (ilgili modül ya da servis seçilince açılır)</p>
<div class="kvmBar">${chip("","Tümü",A.filter(x=>ST.closed||x.st!=="closed").length)}${Object.keys(TOP).map(t=>chip(t,TOP[t],cnt(t))).join("")}
<label class="kvmCl"><input type="checkbox" ${ST.closed?"checked":""} onchange="KVM.closed(this.checked)"> Koşulu kapalı ${c.closed} kararı da göster</label></div>
${G.length?G.map(g=>`<div class="kvmG"><h4>${E(g.k)}</h4><ul>${g.L.map(row).join("")}</ul></div>`).join(""):`<p class="kvmEmpty">Bu süzgeçte gösterilecek karar yok.${c.closed&&!ST.closed?" Koşulu kapalı kararları göstermeyi deneyin.":""}</p>`}
</section>`}
function redraw(){let b=document.getElementById("kvmBox");if(b)b.outerHTML=html()}
window.KVM={items,html,topic(t){ST.t=ST.t===t?"":t;redraw()},closed(v){ST.closed=!!v;redraw()},IT};
if(typeof guideHtml==="function"){const _gh=guideHtml;guideHtml=function(s){let h=_gh.apply(this,arguments);if(s&&s.id===SID&&SI[SID])h=h.replace(/^(<div class="guide">)/,"$1"+html());return h}}
})();
