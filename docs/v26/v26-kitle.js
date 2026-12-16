/* 10. Satış — kitleye göre görünürlük ve tüketici notları (2026-12-16, kullanıcı kararları). Veri: docs/v26/kitle_ekle.py;
   kaynak docs/v26/v26-kitle.js → docs/v26/kitle_kod.py (<script id="v26-kitle">, v26-area-dash betiğinden önce).
   - audHide (alan ya da seçenek): Satış Hedef Kitleleri (si_audiences) boş değilse ve yalnız listedeki değerlerden oluşuyorsa gizli.
     ip_leads ["b2c","nonprofit"]; si_channels.linkedin, si_metrics.meetings, si_playbook_parts.accounts ["b2c"]. Boş projede davranış
     aynı. Kayıtlı değer silinmez (§34); gizli seçenek kurala, prompta ve dışa aktarıma girmez (_oc / ocSwap ile aynı yol).
   - Yalnız tüketici (B2C) seçiliyken: Soğuk Erişim Dizileri bölümünün başında İYS notu, Erişim Kanalları'nda izinsiz kanal uyarısı
     ve kurala İYS cümlesi.
   - Satın Alma Sinyalleri bölümünde B2B ve B2C kararları birlikte görünürken iki alt başlık.
   Test kancaları: window.kitAudOnly(set), window.kitNotes(). */
(function(){
if(typeof FI==="undefined"||!FI.si_audiences)return;
const AUD="si_audiences";
const audOnly=set=>{let v=state[AUD];return Array.isArray(v)&&v.length>0&&v.every(x=>set.includes(x))};
window.kitAudOnly=audOnly;
const b2cOnly=()=>audOnly(["b2c"]);
const ahF=f=>!!(f&&Array.isArray(f.audHide)&&audOnly(f.audHide));
const ahO=o=>!!(o&&Array.isArray(o.audHide)&&audOnly(o.audHide));
/* alan */
{const _sh=shown;shown=function(f){if(ahF(f))return false;return _sh.apply(this,arguments)}}
/* seçenek: opts süzülür; _oc işaretli alanlarda isset / ruleBase gizli seçeneği yok sayar (çekirdekteki ocSwap) */
F.forEach(f=>{if((f.options||[]).some(o=>Array.isArray(o.audHide))){f._ah=1;f._oc=1}});
{const _op=opts;opts=function(f){let L=_op.apply(this,arguments);return f&&f._ah&&Array.isArray(L)?L.filter(o=>!ahO(o)):L}}
/* kural: yalnız B2C'de Erişim Kanalları'na İYS cümlesi */
const IYS="Tüketicilere ticari ileti yalnız önceden izin vermiş kişilere gönderilir (İYS); izni olmayan tüketiciye e-posta, SMS ya da pazarlama araması yapılmaz.";
{const _r=rule;rule=function(f){let r=_r.apply(this,arguments);try{if(r&&f&&f.id==="si_channels"&&b2cOnly()&&shown(f))r=String(r).replace(/\s*$/,"")+" "+IYS}catch(e){}return r}}
/* notlar */
const num=id=>{try{return typeof window.fieldNum==="function"?(window.fieldNum(id)||""):""}catch(e){return""}};
const go=(fid,t)=>{let f=FI[fid];return f?`${num(fid)?`<span class="navNum">${E(num(fid))}</span> `:""}<button type="button" class="linkBtn" data-v26="view" onclick="goToField('${f.section}','${fid}')">${E(t)} →</button>`:""};
function outreachNote(){return `<div class="ktRel ovRel ovInfo kitNote" role="note"><b>Tüketicilere erişim</b>Tüketicilere ticari ileti yalnız önceden izin vermiş kişilere gönderilir (İYS). Satış Hedef Kitleleri'nde yalnız tüketiciler seçili olduğu için toplantı hedefi ve LinkedIn bu bölümde gösterilmez; izin toplama noktaları ${go("si_b2c_capture","İzin Toplama Noktaları")}</div>`}
const RISKY={email:"E-posta",phone:"Telefon",video:"Kişisel video"};
function channelNote(){let v=Array.isArray(state.si_channels)?state.si_channels.filter(x=>RISKY[x]):[];
 return `<div class="ktRel ovRel kitNote${v.length?" kitWarn":" ovInfo"}" role="note"><b>${v.length?"Uyarı — izinsiz tüketici kanalı":"Bilgi"}</b>${v.length?E(v.map(x=>RISKY[x]).join(", "))+" seçili. ":""}Yalnız tüketicilere satış seçili: e-posta, SMS ve telefonla ticari ileti yalnız İYS'de önceden izni olan kişilere gönderilir; satın alınmış ya da izinsiz listeye soğuk e-posta ve pazarlama araması yapılmaz. ${go("si_b2c_capture","İzin Toplama Noktaları")}</div>`}
const B2B_SIG=["si_signals","si_signal_sources","si_signal_sla"],B2C_SIG=["si_b2c_signals","si_b2c_signal_sources","si_b2c_signal_sla"];
function deco(){try{
 let box=document.getElementById("fieldBox");if(!box)return;
 box.querySelectorAll(".kitNote,.kitSub").forEach(x=>x.remove());
 let sid=typeof active!=="undefined"?active:null;
 if(sid==="si_outreach"&&b2cOnly())box.insertAdjacentHTML("afterbegin",outreachNote());
 let ch=box.querySelector('.field[data-field-id="si_channels"]');
 if(ch&&b2cOnly()){let o=ch.querySelector(".options,.optGrid,.v26OptBar");if(o&&o.parentNode===ch)o.insertAdjacentHTML("beforebegin",channelNote());else ch.insertAdjacentHTML("beforeend",channelNote())}
 /* "Seçenek açıklamasını bu projeye göre düzenle" kutusunda gizli seçeneğin satırı da gösterilmez */
 box.querySelectorAll(".field[data-field-id]").forEach(el=>{let f=FI[el.dataset.fieldId];if(!f||!f._ah)return;
  (f.options||[]).filter(ahO).forEach(o=>{let k=JSON.stringify(f.id)+","+JSON.stringify(o.value);el.querySelectorAll(".oxRow textarea").forEach(t=>{if((t.getAttribute("oninput")||"").includes(k)){let r=t.closest(".oxRow");if(r)r.remove()}})})});
 if(sid==="si_signals"){let fb=B2B_SIG.map(id=>box.querySelector(`.field[data-field-id="${id}"]`)).filter(Boolean),fc=B2C_SIG.map(id=>box.querySelector(`.field[data-field-id="${id}"]`)).filter(Boolean);
  if(fb.length&&fc.length){fb[0].insertAdjacentHTML("beforebegin",'<h3 class="kitSub">Kurumsal müşteriler (B2B)</h3>');fc[0].insertAdjacentHTML("beforebegin",'<h3 class="kitSub">Tüketiciler (B2C)</h3>')}}
}catch(e){console.error("v26-kitle",e)}}
{const _rf=renderFields;renderFields=function(){let r=_rf.apply(this,arguments);deco();return r}}
if(typeof refreshField==="function"){const _rfd=refreshField;refreshField=function(id){let r=_rfd.apply(this,arguments);if(id==="si_channels"||id===AUD)deco();return r}}
window.kitNotes=()=>[...document.querySelectorAll(".kitNote b,.kitSub")].map(x=>x.textContent);
})();
