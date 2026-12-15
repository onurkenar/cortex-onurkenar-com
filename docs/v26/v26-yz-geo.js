/* 7. Yapay Zekâ — GEO / AIO taşıması ve yapay zekâ çakışmaları (2026-12-15, kullanıcı kararı). Veri: docs/v26/yz_geo_ekle.py.
   1) robots.txt Standardı'ndan kaldırılan AiSearchAllow / AiTrainBlock seçeneklerinin kayıttaki değerleri SİLİNMEZ (§34);
      robots_policy seçenek koşullu alan gibi işaretlenir (_oc): isset / ruleBase listede olmayan değerleri geçici olarak süzer.
   2) Bir kerelik taşıma (state.yzBotMig; yalnız bu değerlerden biri seçili kayıtta yazılır): AiSearchAllow ya da AiTrainBlock
      → yz_services'e "crawlers"; AiSearchAllow + yz_bots_search boş → altı arama botunun hepsi; AiTrainBlock + yz_bots_train boş
      → "block" (Engelle). Dolu kararlara dokunulmaz. ocSync (kayıt ve kurallar) başında ve yüklenince çalışır.
   4) Bing / IndexNow (Faz 3): Yapay Zekâ › Microsoft Copilot ve Bing'den kalkan indexnow / indexnow_key değerleri SİLİNMEZ
      (yz_microsoft _oc). Bir kerelik taşıma (state.yzBingMig): bu değerlerden biri seçiliyse ve SEO › Bing Webmaster Kurulumu
      görünürse ona "indexnow" eklenir; görünmüyorsa beklenir (Hedef Arama Motorları'nda Bing önerisi çıkar, Bing seçilince taşınır).
   3) Çelişki (GR_EXTRA): SEO Araçları › Yapay Zekâ Aramasında Görünürlük Takibi "izlenmeyecek" iken Yapay Zekâ'da
      "Ölçüm ve takip" ya da İzleme kararı verilmiş.
   Kaynak docs/v26/v26-yz-geo.js → docs/v26/yz_geo_kod.py */
(function(){
if(window.YZ_GEO_ON)return;window.YZ_GEO_ON=1;
const OLD=["AiSearchAllow","AiTrainBlock"],BOTS=["oai_search","claude_search","perplexity","applebot","meta_index","bing"];
const arr=v=>Array.isArray(v)?v:[];
/* 1) eski değerler kurallara ve "karar verildi" sayımına girmez */
if(typeof FI!=="undefined"&&FI.robots_policy)FI.robots_policy._oc=1;
if(typeof FI!=="undefined"&&FI.yz_microsoft)FI.yz_microsoft._oc=1;
/* 2) bir kerelik taşıma */
function mig(){if(typeof state!=="object"||!state||state.yzBotMig)return false;
 let r=arr(state.robots_policy),a=r.includes(OLD[0]),b=r.includes(OLD[1]);if(!a&&!b)return false;
 let sv=arr(state.yz_services).slice();if(!sv.includes("crawlers")){sv.push("crawlers");state.yz_services=sv}
 if(a&&!arr(state.yz_bots_search).length)state.yz_bots_search=BOTS.slice();
 if(b&&(state.yz_bots_train==null||String(state.yz_bots_train).trim()===""))state.yz_bots_train="block";
 state.yzBotMig=1;return true}
const OLDX=["indexnow","indexnow_key"];
function migBing(){if(typeof state!=="object"||!state||state.yzBingMig)return false;
 if(!arr(state.yz_microsoft).some(x=>OLDX.includes(x)))return false;
 let f=typeof FI!=="undefined"&&FI.seo_bing;if(!f||!shown(f))return false;
 let b=arr(state.seo_bing).slice();if(!b.includes("indexnow")){b.push("indexnow");state.seo_bing=b}
 state.yzBingMig=1;return true}
if(typeof ocSync==="function"){const _os=ocSync;ocSync=function(){try{mig()}catch(e){}try{migBing()}catch(e){}return _os.apply(this,arguments)}}
try{mig()}catch(e){}try{migBing()}catch(e){}
/* 3) görünürlük ölçümü çelişkisi */
const on=id=>{let f=FI[id];return !!f&&shown(f)&&isset(f)},has=(id,v)=>{let x=state[id];return Array.isArray(x)?x.includes(v):x===v};
(window.GR_EXTRA=window.GR_EXTRA||[]).push(function(){let W=[];if(!on("mk_st_ai_vis")||!has("mk_st_ai_vis","none"))return W;
 let mon=on("yz_services")&&has("yz_services","monitoring"),set=on("yz_monitor_set");if(!mon&&!set)return W;
 W.push({id:"mk_st_ai_vis",flag:set?"yz_monitor_set":"yz_services",k:"Çelişki",t:"Yapay zekâ görünürlüğü ölçümü çelişiyor",
  m:"SEO Araçları › Yapay Zekâ Aramasında Görünürlük Takibi “Yapay zekâ görünürlüğü izlenmeyecek” ama Yapay Zekâ'da "+(set?"Ölçüm & Takip › İzleme kararı verilmiş":"Ele Alınacak Başlıklar'da “Ölçüm ve takip” seçili")+". Ya bir görünürlük aracı seçilmeli ya da Yapay Zekâ'daki ölçüm kaldırılmalı."});
 return W});
window.YZ_GEO={mig,OLD,BOTS,migBing,OLDX};
})();
