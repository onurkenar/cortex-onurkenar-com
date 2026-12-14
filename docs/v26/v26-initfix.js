/* Açılışta görünürlüğü yeniden çiz (2026-12-14, kullanıcı isteği: "menü hatasını incele ve düzelt").
   Menü, ilerleme sayaçları ve Dashboard ilk kez ana betikte ve V26 betiğinde çiziliyor; shown()'u saran sonraki betikler
   (v26-field-types: showIfAny ve seçenek koşulları, v26-records: kayıt alanlarının hide'ı …) o anda henüz yüklenmemiş oluyor.
   Bu yüzden koşulu kapalı kararlar (ör. 2.4.8 görüşme kararları) ilk çizimde menüde numaralı görünüyor, sayaçlar fazla sayıyordu;
   ilk yeniden çizimde (bir bölüme tıklayınca) düzeliyordu. Bütün betikler yüklendikten sonra bir kez yeniden çizilir:
   yerel dosyada DOMContentLoaded'da, yayın kopyasında (betikler wpc-boot ile sonradan eklenir) setTimeout(0) ile.
   Yalnız görünüm — state, kurallar ve kayıt değişmez. */
(function(){
const go=()=>{try{
 let ov=document.getElementById("overviewPage"),onOv=!!(ov&&ov.classList.contains("active"));
 if(!onOv&&typeof configPage!=="undefined"&&!configPage.classList.contains("hidden")&&typeof renderConfig==="function")renderConfig();
 else if(typeof renderSideNav==="function")renderSideNav();
 if(typeof renderProgress==="function")renderProgress();
 if(onOv&&typeof showPage==="function")showPage("overview");
}catch(e){console.error("v26-initfix",e)}};
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go,{once:true});else setTimeout(go,0);
})();
