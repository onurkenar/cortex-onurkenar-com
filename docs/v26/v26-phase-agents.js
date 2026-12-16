/* Fazlarda ajan / skill / MCP tablosu, alt ajanlara MCP araçları, sorumlusu belirsiz kararlar (2026-12-01, kullanıcı isteği:
   "üçünü de yap" — talimat dosyasında her fazın başına çalışacak ajanlar tablosu; MCP gerektiren ajanların araç listesine MCP araçları;
   ajanı olmayan kararlar için "sorumlusu belirsiz" uyarısı).
   1) window.prMd sarmalanır: CLAUDE-TALIMATLARI.md'de her "## Faz N"in **Kapsam:** satırından sonra "Bu fazda çalışacak ajanlar"
      tablosu (ajan, yeri, ajan dosyası, karar sayısı, skill'ler, MCP) ve varsa "Sorumlusu belirsiz kararlar" listesi; Ek A için de liste.
      Fazın bölümleri "### KOD — Ad" başlıklarından bulunur (prMd'nin iç yapısına dokunulmaz).
   2) agMd sarmalanır (zip'teki .claude/agents/*.md): ajanın departmanı projede seçilmiş ve .mcp.json'a yazılan (uzak / yerel) bir
      MCP bağlantısının departmanlarındaysa, araç listesi tanımlı ajana `mcp__<anahtar>__*` eklenir (Claude Code belgesi: araç listesi
      kısıtlı alt ajan yalnız listedeki araçları kullanır; bütün sunucu için `mcp__<sunucu>__*`) ve gövdeye "## MCP bağlantıları" yazılır.
   3) Sorumlusu belirsiz: verilmiş ve görünür olup projede açık sorumlu ajanı olmayan kararlar (naList ile aynı ölçüt).
   Yalnız talimat dosyası ve ajan dosyaları değişir; Claude promptu, kurallar, JSON ve kayıt değişmez. */
(function(){
const on=f=>faGet(f).map(agGet).filter(a=>a&&a.on);
const okF=f=>{try{return f&&navF(f)&&shown(f)&&isset(f)}catch(e){return false}};
const num=f=>(window.NAV_NUM&&NAV_NUM.fld&&NAV_NUM.fld[f.id])||"";
const pth=f=>{let n=num(f);return (n?n+" ":"")+SI[f.section].name+" › "+f.label};
const cell=t=>String(t==null?"":t).replace(/\|/g,"/").replace(/\s*\n\s*/g," ");
function mcList(){try{return typeof mcOn==="function"?mcOn():[]}catch(e){return []}}
function mcKey(id){return String(id).replace(/[^A-Za-z0-9_-]/g,"_")}
function mcInFile(x){try{return typeof mcCfg==="function"&&!!mcCfg(x)}catch(e){return false}}
function agMcps(a){return mcList().filter(x=>(x.depts||[]).includes(a.dept))}
function skNames(a){return (a.skills||[]).map(k=>{let x=typeof skGet==="function"&&skGet(k);return x&&x.on?x.name:""}).filter(Boolean)}
function place(a){let p=typeof agPlace==="function"?agPlace(a):"",t=" › "+a.name;return p.endsWith(t)?p.slice(0,-t.length):p}
function short(L,n){return L.length>n?L.slice(0,n).join(", ")+" +"+(L.length-n):L.join(", ")}
function agData(secIds){let F=DATA.fields.filter(f=>secIds.includes(f.section)&&okF(f)),M=new Map(),none=[];
 F.forEach(f=>{let A=on(f);if(!A.length){none.push(f);return}A.forEach(a=>{let r=M.get(a.id)||{a,n:0};r.n++;M.set(a.id,r)})});
 return {rows:[...M.values()].sort((x,y)=>y.n-x.n),none}}
function block(secIds,title){let D=agData(secIds),none=D.none,M={size:D.rows.length};
 let hasMc=mcList().length>0,out="";
 if(M.size){let rows=D.rows;
  out+=`**${title} (${rows.length})** — kuralları bu alt ajanlara devret; ajan başlarken skill'leri yüklenir${hasMc?", MCP bağlantılarını kullanır":""}.\n\n| Ajan | Yeri | Ajan dosyası | Karar | Skill'ler${hasMc?" | MCP":""} |\n|---|---|---|---|---|${hasMc?"---|":""}\n`+
   rows.map(({a,n})=>{let sk=skNames(a),mc=agMcps(a).map(x=>x.name);return `| ${cell(a.name)} | ${cell(place(a))} | \`.claude/agents/${cell(agSlug(a))}.md\` | ${n} | ${cell(sk.length?short(sk,6):"—")}${hasMc?" | "+cell(mc.length?mc.join(", "):"—"):""} |`}).join("\n")+"\n"}
 if(none.length)out+=(out?"\n":"")+`**Sorumlusu belirsiz kararlar (${none.length})** — bu kararların kuralında sorumlu ajan yok (karara ajan atanmamış ya da atanan ajan projede değil). Bunları ana asistan kendisi uygular; uzmanlık gerektiren ya da emin olunamayan kararda kullanıcıya sorar ve raporda “sorumlusu belirsiz” diye belirtir.\n\n`+none.map(f=>"- "+pth(f)).join("\n")+"\n";
 return out}
const CODE={};DATA.sections.forEach(s=>{CODE[s.code]=s.id});
function decorate(md){let L=md.split("\n"),out=[],i=0;
 while(i<L.length){let l=L[i];
  let ph=/^## Faz \d+ — /.test(l),ek=/^## Ek A — /.test(l);
  if(ph||ek){let j=i+1;while(j<L.length&&!/^## /.test(L[j]))j++;let seg=L.slice(i,j),ids=[];
   seg.forEach(x=>{let m=/^### (\S+) — /.exec(x);if(m&&CODE[m[1]])ids.push(CODE[m[1]])});
   let b=ids.length?block(ids,ek?"Bu bilgileri kullanan ajanlar":"Bu fazda çalışacak ajanlar"):"";
   if(b){let k=ek?0:seg.findIndex(x=>/^\*\*Kapsam:\*\*/.test(x));if(k<0)k=0;seg.splice(k+1,0,"",b.replace(/\n$/,""))}
   out.push(...seg);i=j;continue}
  out.push(l);i++}
 let s=out.join("\n");
 const A="Alt ajanlar birbirini çağıramaz, işi ana asistan dağıtır.";
 if(s.includes(A))s=s.replace(A,A+" Her fazın başındaki “Bu fazda çalışacak ajanlar” tablosu o fazdaki ajanları, ajan dosyalarını, skill'lerini ve MCP bağlantılarını; “Sorumlusu belirsiz kararlar” listesi sorumlu ajanı olmayan kararları gösterir — bunları ana asistan uygular, emin olamadığında kullanıcıya sorar.");
 return s}
if(typeof window.prMd==="function"){const _pr=window.prMd;window.prMd=function(){let md=_pr.apply(this,arguments);try{return decorate(md)}catch(e){return md}};try{prMd=window.prMd}catch(e){}}
/* 2) Ajan dosyalarına MCP */
if(typeof agMd==="function"){const _am=agMd;agMd=function(a,slug){let md=_am.apply(this,arguments);try{let X=agMcps(a);if(!X.length)return md;
 let F=X.filter(mcInFile),C=X.filter(x=>!mcInFile(x));
 if(F.length&&(a.tools||[]).length)md=md.replace(/^tools: (.*)$/m,(m0,t)=>"tools: "+t+", "+F.map(x=>"mcp__"+mcKey(x.id)+"__*").join(", "));
 let body="\n\n## MCP bağlantıları\nBu ajanın departmanıyla ilgili, projede seçilmiş bağlantılar. Bağlantıyı yalnız işin gerektirdiği yerde ve yalnız okuma / öneri için kullan; veri değiştiren ya da dışarıya gönderen işlemde önce ana asistan aracılığıyla kullanıcı onayı al.\n"+
  F.map(x=>`- ${x.name} — proje kökündeki \`.mcp.json\`'da \`${x.id}\` (araçlar \`mcp__${mcKey(x.id)}__…\`)`).concat(C.map(x=>`- ${x.name} — Claude hesabına bağlayıcı olarak eklenir; araç adları hesaptaki bağlayıcıya göre değişir`)).join("\n");
 let k=md.indexOf("\n## Skill'ler");return k>0?md.slice(0,k)+body+md.slice(k):md.replace(/\s*$/,"")+body+"\n"}catch(e){return md}};window.agMd=agMd}
/* Google / Meta / Yapay Zekâ kurulum talimatları (2026-12-01, kullanıcı isteği: "yapay zekâ ve dışa aktara da ajan tablosunu ekle" — kararlar: üç talimata da; Dışa Aktar'da sayfada görünür tablo) */
const secOf=areas=>DATA.sections.filter(s=>areas.includes(KIND(s))).map(s=>s.id);
[["ggSetupMd",["google"]],["mtSetupMd",["meta"]],["yzSetupMd",["ai"]]].forEach(([n,ar])=>{let o=window[n];if(typeof o!=="function")return;
 window[n]=function(){let md=o.apply(this,arguments);try{let b=block(secOf(ar),"Bu talimattaki işleri yapacak ajanlar");if(!b)return md;let k=md.indexOf("\n## ");let ins="\n## Sorumlu ajanlar\nClaude Code'da bu talimatın işleri aşağıdaki alt ajanlara devredilir (ajan dosyaları Claude Code paketindeki `.claude/agents/` klasöründedir); claude.ai'da tablo yalnız hangi uzmanlığın gerektiğini gösterir.\n\n"+b;return k<0?md.replace(/\s*$/,"")+"\n"+ins:md.slice(0,k)+"\n"+ins+md.slice(k)}catch(e){return md}}});
/* Dışa Aktar sayfası: seçili paketin kartında ajan tablosu (yalnız görünüm) */
const DLX_AR={claude:["project","common","marketing","creative","rivals","sales","linkedin","dataplan","report"],prompts:["project","common","marketing","google","meta","ai","creative","rivals","sales","linkedin","dataplan","plan","report"],marketing:["marketing","creative","rivals","sales","linkedin","dataplan","plan","report"],google:["google"],meta:["meta"],ai:["ai"]};
function dlxSecs(k){if(k==="design")return DATA.sections.filter(s=>(KIND(s)==="project"&&s.group==="Tasarım & Arayüz")||KIND(s)==="creative").map(s=>s.id);let a=DLX_AR[k];return a?secOf(a):null}
function dlxAgH(k){let ids=dlxSecs(k);if(!ids)return "";let D=agData(ids),hasMc=mcList().length>0;if(!D.rows.length&&!D.none.length)return "";
 return `<details class="dlxAg" open><summary>Bu paketteki işleri yapacak ajanlar <span class="dlxAgN">${D.rows.length}</span>${D.none.length?` <span class="dlxAgU">${D.none.length} karar sorumlusu belirsiz</span>`:""}</summary>
<p class="dlxAgP">Claude Code'da kararların kuralları bu alt ajanlara devredilir; ajan başlarken skill'leri yüklenir${hasMc?", ilgili MCP bağlantılarını kullanır":""}. Ajan ve skill dosyaları Claude Code paketindedir.</p>
${D.rows.length?`<div class="dlxAgW"><table class="dlxAgT"><thead><tr><th>Ajan</th><th>Yeri</th><th>Karar</th><th>Skill'ler</th>${hasMc?"<th>MCP</th>":""}</tr></thead><tbody>${D.rows.map(({a,n})=>{let sk=skNames(a),mc=agMcps(a).map(x=>x.name);return `<tr><td><button type="button" class="linkBtn" onclick="amOpen(${E(JSON.stringify(a.id))})">${E(a.name)}</button></td><td>${E(place(a))}</td><td>${n}</td><td>${sk.length?E(short(sk,4)):"—"}</td>${hasMc?`<td>${mc.length?E(mc.join(", ")):"—"}</td>`:""}</tr>`}).join("")}</tbody></table></div>`:""}
${D.none.length?`<p class="dlxAgP">Sorumlusu belirsiz ${D.none.length} karar var; Claude bunları kendisi uygular ya da size sorar. <button type="button" class="linkBtn" onclick="typeof naToggle==='function'&&naToggle()">Listeyi aç</button></p>`:""}</details>`}
(function(){let pg=document.getElementById("dlxPage");if(!pg)return;let busy=false;const put=()=>{if(busy)return;let c=pg.querySelector(".dlxCard"),sel=pg.querySelector(".dlxPk.on");if(!c||!sel)return;let k=sel.dataset.p,old=c.querySelector(".dlxAg");
 if(old&&old.dataset.k===k)return;busy=true;try{if(old)old.remove();let h=dlxAgH(k);if(h){let at=c.querySelector(".dlxPkMiss")||c.querySelector(".dlxCardH");at.insertAdjacentHTML("afterend",h);let d=c.querySelector(".dlxAg");if(d)d.dataset.k=k}}finally{busy=false}};
 new MutationObserver(put).observe(pg,{childList:true,subtree:true});put()})();
window.phaseAgents={decorate,block,agMcps,agData,dlxAgH};
})();
