/* Performans — kural ve prompt üretimini erteleme (2026-12-16, Faz 2). Temel renderRules her seçimde ~850 KB Claude promptu
   (master.value) ve ~800 KB Proje Kuralları HTML'i (#globalRules, #ruleGroups) üretiyordu (dolu projede ~70 ms). Bu blok
   temel renderRules'u, bütün renderRules kancalarından önce sarar: çelişki / tutarlılık işaretleri, sayaçlar ve sayfalar
   eskisi gibi her çağrıda anında çalışır; yalnız metin üretimi "kirli" işaretiyle ertelenir.
   - Kurallar sayfası açıksa üretim hemen yapılır; kapalıysa çağrıda üretimin state'e yazan yan etkileri yine anında çalışır:
     ocSync() ve üretimin çağırdığı "ilk erişimde oluştur" başlatıcıları (agSt, skSt, krSt, kmSt, cgSt → state.agents,
     skills, boards, committees, workingGroups = {}; sıra üretimdekiyle aynı, JSON anahtar sırası buna bağlı) ve NAV_NUM okuması (üretim numaraları okurken fresh() görünürlük değiştiyse sol
     menüyü yeniden çizer; dashboard sayaçları bayat kalmasın). Üretime yeni bir state başlatıcısı eklenirse INIT listesine de eklenmeli.
   - Ertelenen üretim (rulesFlush) Kurallar sayfası açılınca (showPage("rules")) ve master.value her okunduğunda yapılır:
     kopyalama, indirme, Dışa Aktar, JSON İndir, proje dosyası (hepsi renderRules() sonra master.value okur).
   Türetilmiş alanların kaynağı türetilmiş değil: ocSync bir geçişte durağan olur, ertelenen üretimdeki fazladan ocSync
   state'i değiştirmez. Kaynak docs/v26/v26-rules-lazy.js → docs/v26/perf_kural_ekle.py (--undo) */
(function(){
if(window.RULES_LAZY)return;window.RULES_LAZY=1;
const _rr=renderRules;let dirty=false;
const vis=()=>rulesPage.classList.contains("active");
function flush(){if(!dirty)return;dirty=false;_rr()}
window.rulesFlush=flush;
const INIT=["agSt","skSt","krSt","kmSt","cgSt"];
renderRules=function(){dirty=true;if(vis()){flush();return}ocSync();INIT.forEach(f=>{if(typeof window[f]==="function")window[f]()});if(window.NAV_NUM)void NAV_NUM.fld};
const V=Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,"value");
Object.defineProperty(master,"value",{configurable:true,get(){flush();return V.get.call(this)},set(v){V.set.call(this,v)}});
const _sp=showPage;showPage=function(p){let r=_sp.apply(this,arguments);if(p==="rules")flush();return r};
})();
