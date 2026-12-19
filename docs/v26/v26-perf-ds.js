/* Performans — bölüm çizimi (2026-12-18, Tasarım Stili görevi). Üç kancanın yardımcıları; kaynak docs/v26/v26-perf-ds.js →
   docs/v26/perf_tasarim_ekle.py (--undo). Ölçüm ve gerekçe: docs/claude-notlar/arayuz.md "Performans — bölüm çizimi".
   1. ftStateSig(): v26-fieldtools'taki toplu prompt boyut önbelleğinin sürümü (STV) her renderProgress'te artıyordu; menü
      geçişinde de önbellek boşa düşüyor, rehber ve "tüm kararlar" kartı (.ftBulk) her çizimde bölüm + üst başlık + ana menü
      (Kararlar: 236 karar) promptlarını baştan üretip yalnız uzunluğunu yazıyordu (dolu projede ~80 ms). Artık STV yalnız
      state (ve yayında tembel verinin gelişi) değişince artar; prompt metni state'ten ve sabit veriden üretilir, sayılar aynı.
   2. sdBudget() / sdBudgetUse() / sdQd(): v26-sade-dil terim işaretlemesi her taramada 8 ms harcıyordu; bir çizimde alan
      kutusuna başka blokların eklemeleri (kopyala düğmesi vb.) MutationObserver'ı 3–4 kez tetikleyip ~30–40 ms'yi aynı kareye
      sığdırıyordu. Bütçe 200 ms içindeki taramalarda paylaşılır; kalan öğeler eskisi gibi boşta işaretlenir (son DOM aynı),
      aynı öğe kuyruğa bir kez girer. */
(function(){
let SIG=null;
window.ftStateSig=function(){let s;try{s=JSON.stringify(state)+"|"+(window.WPC_PEND?1:0)}catch(e){return true}if(s===SIG)return false;SIG=s;return true};
let BS=-1e9,US=0;const QD=new WeakSet();
window.sdBudget=function(){let n=performance.now();if(n-BS>200){BS=n;US=0}return Math.max(0,8-US)};
window.sdBudgetUse=function(d){US+=d};
window.sdQd=function(el){if(QD.has(el))return true;QD.add(el);return false};
})();
