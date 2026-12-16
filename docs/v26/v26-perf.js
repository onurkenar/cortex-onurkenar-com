/* Performans — menü çizimi (2026-12-16, Faz 1). Sol menünün her çiziminde (renderSideNav ve altındaki bütün sarmalayıcılar:
   grup sayaçları, numaralar, görünürlük imzası, boş bölüm temizliği) shown() aynı alan için binlerce kez yeniden hesaplanıyordu.
   Bu blok tek bir eşzamanlı çizim çağrısı (renderSideNav, renderFields, renderProgress, renderConfig; iç içe çağrılar aynı
   önbelleği paylaşır) süresince shown() sonuçlarını önbelleğe alır (window.SH_C: alan nesnesi → sonuç); önbellek en dıştaki
   çağrı bitince silinir, böylece state değişikliklerini izlemek gerekmez. Kural üretimi (renderRules) kapsam dışı: başında
   ocSync() state'e yazar ve süresi shown()'dan değil metin üretiminden gelir. ocSwap state'i geçici değiştirirken
   önbelleği kapatır (v26-field-types). Önbellek en dış shown sarmalayıcısıdır: bu blok son shown sarmalayıcısından (v26-kitle)
   sonra, v26-area-dash'ten önce durmalı; sonradan shown sarmalayan blok eklenirse bu bloğun önüne konmalı.
   Kaynak docs/v26/v26-perf.js → docs/v26/perf_nav_ekle.py (--undo) */
(function(){
if(window.PERF_NAV)return;window.PERF_NAV=1;
window.SH_C=null;
const _sh=shown;
shown=function(f){let C=window.SH_C;if(C&&f&&typeof f==="object"&&arguments.length===1){let r=C.get(f);if(r===undefined){r=_sh.call(this,f);C.set(f,r)}return r}return _sh.apply(this,arguments)};
const scope=o=>function(){if(window.SH_C)return o.apply(this,arguments);window.SH_C=new Map();try{return o.apply(this,arguments)}finally{window.SH_C=null}};
renderSideNav=scope(renderSideNav);renderFields=scope(renderFields);renderProgress=scope(renderProgress);renderConfig=scope(renderConfig);
})();
