/* Blog ve Sosyal Paylaşım Kayıtları — dışa aktarma (2026-12-30, kullanıcı isteği): kayıtların bütün alanları JSON, Excel (.xlsx,
   kütüphanesiz), CSV, HTML, Markdown ve panoya kopyalama. Araç çubuğu kayıt listesinin üstünde; kapsam: tümü, açık kayıtlar,
   ay, (sosyalde) onay / yayın durumu. Yalnız okuma: state değişmez. JSON saklanan değerleri olduğu gibi (ISO tarih) verir ve
   "İçe aktar (JSON)" kutusundan eksiksiz geri yüklenir ("format" işareti; işaretsiz planlar eski yoldan içe aktarılır).
   Diğer biçimlerde tarih GG.AA.YYYY, saat SS:DD ve seçimler adlarıyla yazılır.
   Kaynak docs/v26/v26-kayit-dis.{js,css} → docs/v26/kayit_dis_ekle.py */
(function(){
if(!window.REC||!window.BL)return;
const MARK="cortex-icerik-kayitlari",BF="ip_blogs",PF="ip_posts";
const K={blog:{fid:BF,box:".blBox",attr:"data-bid",list:"bloglar",ad:"Blog yazıları",file:"blog-yazilari",tx:"#blImpTx",pre:"BLG",idp:"B"},
 social:{fid:PF,box:".spBox",attr:"data-pid",list:"paylasimlar",ad:"Sosyal paylaşımlar",file:"sosyal-paylasimlar",tx:"#spImpTx",pre:"SM",idp:"P"}};
const DRE=/^(\d{4})-(\d{2})-(\d{2})$/,TRE=/^([01]\d|2[0-3]):([0-5]\d)$/;
const AY=["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"];
const SCOPE={blog:"all",social:"all"};
const sv=id=>{let f=FI[id];return f&&shown(f)?state[id]:undefined};
const str=v=>v==null?"":String(v);
const clean=s=>str(s).replace(/\s*\(önerilen\)/g,"").trim();
const obj=v=>v&&typeof v==="object"&&!Array.isArray(v)?v:{};
const store=kind=>obj(state[K[kind].fid]);
const mod=kind=>kind==="blog"?window.BL:window.SP;
const sorted=kind=>mod(kind)?mod(kind).sorted():[];
const on=kind=>!!(FI[K[kind].fid]&&mod(kind));
const d2=s=>DRE.test(s)?TRD.fmt(s):s;
const pairs=L=>Object.fromEntries(L||[]);
const KWF=["k","tur","niyet","oncelik","durum","hacim","zorluk","cpc","guven"];
/* anahtar kelime tablosu (r.kw) → okunur metin; her kelime ayrı satır (kayit_dis_kelime_ekle.py) */
function kwText(L){return (Array.isArray(L)?L:[]).filter(x=>x&&str(x.k).trim()).map(x=>{let a=[x.tur,x.niyet,x.oncelik,x.durum].filter(Boolean),b=[["hacim","Hacim"],["zorluk","KD"],["cpc","TBM"]].filter(([f])=>str(x[f]).trim()).map(([f,l])=>l+" "+str(x[f]).trim());if(x.guven)b.push("Güven: "+x.guven);a=a.concat(b);return str(x.k).trim()+(a.length?" — "+a.join(" · "):"")}).join("\n")}
/* ---- alanlar (form sırası) ---- */
/* [anahtar, başlık, tür] — tür: date, time, long, html, bool */
const BR_F=[["br.amac","Amaç","long"],["br.fikir","Ana fikir","long"],["br.mesaj","Ana mesaj"],["br.kitle","Hedef kitle"],["br.gerekce","Format gerekçesi"],["br.teslim","Tasarım teslim tarihi (elle)","date"],["br.ozelOnay","Özel onay"],["br.slogan","Slogan"],["br.gbaslik","Görsel başlık"],["br.logo","Logo yeri"],["br.yasak","Kullanılmayacaklar","long"],
 ["br.sahip","İş sahibi"],["br.tasarimci","Tasarım sahibi"],["br.oncelik","Öncelik"],["br.sahne","Sahne kartları","long"],["br.slayt","Carousel slaytları","long"],["br.ana","Tek görsel ana başlık"],["br.destek","Destek metni"],["br.fayda","Fayda mesajları","long"],["br.vurgu","Vurgu alanı"],["br.dipnot","Alt bilgi / dipnot"],
 ["br.persona","Persona içgörüsü","long"],["br.problem","Kullanıcı problemi"],["br.cozum","Marka çözümü"],["br.algi","Algı hedefi"],["br.tetik","Karar tetikleyici"],["br.kanit","Destekleyici kanıt","long"],["br.kampanya","Kampanya ana fikri"],["br.dil","Dil seviyesi"],["br.emoji","Emoji"],["br.sertlik","Satış sertliği"],["br.kacin","Kaçınılacak dil"],
 ["br.altacik","Alt açıklama"],["br.altbaslik","Alternatif başlıklar","long"],["br.his","Görsel hissi"],["br.konsept","Görsel konsept","long"],["br.komp","Kompozisyon"],["br.patern","Yerleşim paterni"],["br.ikon","İkon stili"],["br.foto","Fotoğraf / illüstrasyon stili"],["br.stok","Stok arama kelimeleri","long"],["br.canva","Canva / ikon arama","long"],["br.prompt","Yapay zekâ promptu","long"],["br.ref","Referans görseller","long"],["br.asset","Zorunlu assetler","long"],
 ["br.kaynak","Ana tasarım dosyası"],["br.export","Export formatları"],["br.boyut","Boyutlar"],["br.rev","Revizyon notu","long"],["br.onay","Onay aşamaları","long"],["br.reklam","Reklam kapsamı"]].map(([k,l,t])=>[k,"Brief: "+l,t]);
const BR_SEL={"br.oncelik":{dusuk:"Düşük",normal:"Normal",yuksek:"Yüksek"},"br.sertlik":{dusuk:"Düşük",orta:"Orta",yuksek:"Yüksek"},"br.patern":{f:"F düzeni",z:"Z düzeni",diger:"Diğer"},"br.reklam":{organik:"Organik paylaşım",reklam:"Reklama çıkacak"}};
const BR_SOCIAL=["br.kitle","br.sahne","br.slayt","br.ana","br.destek","br.fayda","br.vurgu","br.dipnot"];
const IMG_F=[["gorselUrl","Görsel bağlantısı"],["gorselDosya","Görsel dosya adı"],["gorselAlt","Görsel alternatif metni"],["gorselBaslik","Görsel başlığı (title)"],["gorselAltyazi","Görsel altyazısı"],["gorselAciklama","Görsel açıklama metni","long"]];
const BLOG_F=[["tarih","Yayın tarihi","date"],["saat","Saat","time"],["kategori","Kategori"],["huni","Huni"],["grup","Başlık grubu"],["baslik","Başlık"],["anahtar","Odak anahtar kelime"],["kw","Anahtar kelimeler","long"],["h2","H2 planı","long"],["kitle","Hedef kitle"],["ton","Ton"],["link","Hedef sayfa (CTA)"],
 ["slug","Adres (slug)"],["yayinAdres","Yayındaki adres"],["metaTitle","Meta title"],["metaDesc","Meta description","long"],["ozet","Sayfa özeti","long"],["cta","CTA önerisi"],["html","İçerik (HTML)","html"],["toc","İçindekiler","long"],...IMG_F,
 ["tur","Yazı türü"],["urun","İlgili ürün / hizmet"],["ozelGun","Özel gün"],["yardimci","Yardımcı anahtar kelimeler","long"],["etiketler","Etiketler","long"],["dl","İndirilebilir içerik","bool"]];
const SOCIAL_F=[["tarih","Yayın tarihi","date"],["saat","Saat","time"],["f","Format"],["kategori","Kategori"],["huni","Huni"],["sure","Süre (saniye)"],["title","Başlık (konu)"],["hook","Kanca","long"],["konu","Bağlı blog yazısı"],["cta","CTA"],["link","Bağlantı (hedef sayfa)"],
 ["plan","Görsel / içerik planı","long"],["cap","Ortak metin","long"],["tags","Ortak etiketler"],["note","Üretim notu","long"],...IMG_F,["dosyalar","Dosyalar","long"],["kw","Anahtar kelimeler","long"],["onay","Onaylı","bool"],["yayinlandi","Yayınlandı","bool"],["hukuk","Hukuk görüşü"],["hukukNot","Hukuk notu"],
 ["urun","İlgili ürün / hizmet"],["ozelGun","Özel gün"],["ref","Referans firma"],["dl","İndirilebilir içeriğe yönlendirir","bool"]];
function platforms(){let f=FI.mk_platforms,v=sv("mk_platforms");return f&&Array.isArray(v)?v:[]}
function platName(k){let f=FI.mk_platforms,o=f&&opts(f).find(x=>x.value===k),m=((typeof MKT!=="undefined"&&MKT.mecralar)||[]).find(x=>x.k===k)||(o&&o.mecra)||{};return m.ad||(o&&o.label)||k}
function platKeys(ids){let S=store("social"),o=[...platforms()];ids.forEach(id=>Object.keys(S[id]||{}).forEach(k=>{let m=k.match(/^(?:cap|tags)_(.+)$/);if(m&&!o.includes(m[1]))o.push(m[1])}));return o}
function account(k){let f=FI.mk_accounts;if(!f||!shown(f)||typeof accVal!=="function")return "";return str(accVal(f)[k]).trim()}
/* ---- seçim adları ve hesaplanan alanlar ---- */
function names(kind){let BL=window.BL,n={kategori:pairs(BL.cats()),huni:pairs(BL.hunis()||[]),ozelGun:pairs(BL.days()),urun:{},tur:pairs(BL.types()),konu:{},f:{},hukuk:{}};
 if(typeof window.prItems==="function")window.prItems().forEach(x=>n.urun[x.k]=x.ad+(x.sku?" ("+x.sku+")":""));
 if(kind==="social"){let B=BL.store();Object.keys(B).forEach(id=>n.konu[id]=id+" · "+(B[id].baslik||"Başlıksız"))}
 return n}
function label(n,kind,k,v){if(!v)return "";if(BR_SEL[k])return BR_SEL[k][v]||v;if(k==="f")return window.SP?SP.fmtAd(v):v;if(k==="hukuk")return window.SPX&&SPX.legalLabel?SPX.legalLabel(v):v;return (n[k]&&Object.prototype.hasOwnProperty.call(n[k],v))?n[k][v]:v}
const legalOn=()=>state.mk_legal_on===true||state.mk_flow==="legal";
function legalMap(){let m={};if(!window.LG||!legalOn())return m;try{LG.items().forEach(x=>m[x.key]=x.why.map(w=>w[1]+(w[2].length?" ("+w[2].join(", ")+")":"")).join("; "))}catch(e){console.error("Dışa aktarma: hukuk listesi",e)}return m}
const briefOn=()=>!!window.BR&&sv("mk_brief_format")!=="none";
/* bir kaydın hesaplanan (saklanmayan) bilgileri: [anahtar, başlık, değer, tür] */
function derived(kind,id,r,serial,LM){let o=[];
 if(kind==="social")platKeys([id]).forEach(k=>{let a=account(k);if(a)o.push(["hesap_"+k,platName(k)+" hesap adresi",a])});
 if(briefOn()){let m=BR.missing(kind,r);o.push(["briefNo","Brief no",BR.briefNo(kind,id,r)],["briefDosya","Brief dosya adı önerisi",BR.fileName(kind,id,r)],["teslim","Geçerli tasarım teslim tarihi",BR.teslimOf(r),"date"],["briefEksik","Brief eksik zorunlu alanlar",m.join(", ")])}
 if(window.LG&&legalOn()){let key=(kind==="blog"?"blog:"+id:"sosyal:"+serial),rv=obj(obj(state.ip_lg_review)[key]);
  o.push(["hukukNeden","Hukuk incelemesi nedenleri",LM[key]||""],["hukukKisi","Hukuk incelemesi: inceleyecek kişi",str(rv.kisi)],["hukukInot","Hukuk incelemesi: not",str(rv.not)],["hukukCikti","Hukuk incelemesi: listeden çıkarıldı",rv.x?"1":"","bool"])}
 return o}
/* ---- kapsam ---- */
function openIds(kind){return [...document.querySelectorAll(K[kind].box+" details.prRec["+K[kind].attr+"]")].filter(d=>d.open).map(d=>d.getAttribute(K[kind].attr))}
function scopes(kind){let S=store(kind),ids=sorted(kind),o=[["all","Tüm kayıtlar",ids]],op=openIds(kind);
 o.push(["open","Açık (genişletilmiş) kayıtlar",ids.filter(i=>op.includes(i))]);
 let M={};ids.forEach(i=>{let t=str(S[i].tarih),m=DRE.test(t)?t.slice(0,7):"";(M[m]=M[m]||[]).push(i)});
 Object.keys(M).filter(Boolean).sort().forEach(m=>o.push(["m:"+m,AY[+m.slice(5)-1]+" "+m.slice(0,4),M[m]]));
 if(M[""])o.push(["nodate","Tarihi olmayanlar",M[""]]);
 if(kind==="social")o.push(["ok","Onaylı olanlar",ids.filter(i=>S[i].onay)],["pub","Yayınlananlar",ids.filter(i=>S[i].yayinlandi)],["unpub","Yayınlanmayanlar",ids.filter(i=>!S[i].yayinlandi)]);
 return o}
function pick(kind,key){let L=scopes(kind);return L.find(x=>x[0]===key)||L[0]}
/* ---- tablo ---- */
const serialOf=(kind,id,ids)=>String(mkT("mk_prefix")||"ÖNEK").toUpperCase()+"-"+K[kind].pre+"-"+String(ids.indexOf(id)+1).padStart(3,"0");
function table(kind,sel){let S=store(kind),all=sorted(kind),ids=sel||all,n=names(kind),LM=legalMap();
 let base=(kind==="blog"?BLOG_F:SOCIAL_F).slice(),br=BR_F.filter(c=>kind==="social"||!BR_SOCIAL.includes(c[0]));
 if(kind==="social"){let at=base.findIndex(c=>c[0]==="onay"),pl=[];platKeys(ids).forEach(k=>pl.push(["cap_"+k,platName(k)+" gönderi metni","long"],["tags_"+k,platName(k)+" etiketleri"]));base.splice(at,0,...pl)}
 let cols=base.concat(br),known=new Set(cols.map(c=>c[0]));
 ids.forEach(id=>Object.keys(S[id]||{}).forEach(k=>{if(!known.has(k)){known.add(k);cols.push([k,"Diğer: "+k,"long"])}}));
 let rows=ids.map(id=>{let r=S[id]||{},serial=serialOf(kind,id,all),vals={};
  cols.forEach(([k,,t])=>{if(k==="kw"){vals[k]=kwText(r.kw);return}let v=r[k];v=v==null?"":typeof v==="object"?JSON.stringify(v):String(v);
   if(t==="bool")vals[k]=v?"Evet":"";else if(t==="date"||t==="time")vals[k]=v;else vals[k]=label(n,kind,k,v)});
  return {id,serial,vals,der:derived(kind,id,r,serial,LM)}});
 let dk=[];rows.forEach(x=>x.der.forEach(([k,l,,t])=>{if(!dk.some(c=>c[0]==="~"+k))dk.push(["~"+k,l,t])}));
 rows.forEach(x=>x.der.forEach(([k,,v,t])=>x.vals["~"+k]=t==="bool"?(v?"Evet":""):str(v)));
 return {cols:[["~seri","Seri no"],["~id","Kimlik"],...cols,...dk],rows:rows.map(x=>(x.vals["~seri"]=x.serial,x.vals["~id"]=x.id,x))}}
const shownVal=(c,v)=>c[2]==="date"?d2(v):v;
/* ---- biçimler ---- */
function json(kind,sel){let S=store(kind),T=table(kind,sel),o={format:MARK,surum:1,tur:kind,olusturma:new Date().toISOString()};
 o[K[kind].list]=T.rows.map(x=>Object.assign({id:x.id},S[x.id]));
 o.turetilen={};T.rows.forEach(x=>{let e={seriNo:x.serial};x.der.forEach(([k,,v])=>{if(v)e[k]=v});o.turetilen[x.id]=e});
 return JSON.stringify(o,null,1)}
const csvCell=v=>{v=str(v);if(/^[=+\-@\t\r\n]/.test(v))v="'"+v;return '"'+v.split('"').join('""')+'"'};
function csv(kind,sel){let T=table(kind,sel);return "\uFEFF"+[T.cols.map(c=>c[1]),...T.rows.map(x=>T.cols.map(c=>shownVal(c,x.vals[c[0]]||"")))].map(r=>r.map(csvCell).join(";")).join("\r\n")+"\r\n"}
/* xlsx: hücre sınırı 32 767 karakter; uzun değer ek sütunlara bölünür */
const MAX=32000,BAD=/[^\t\n\r\x20-\uD7FF\uE000-\uFFFD\u{10000}-\u{10FFFF}]/gu;
const xml=s=>str(s).replace(/\r\n?/g,"\n").replace(BAD,"").replace(/_x(?=[0-9A-Fa-f]{4}_)/g,"_x005F_x").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
function chunks(v){v=str(v);if(v.length<=MAX)return [v];let o=[],i=0;while(i<v.length){let e=Math.min(i+MAX,v.length),c=v.charCodeAt(e-1);if(e<v.length&&c>=0xD800&&c<=0xDBFF)e--;o.push(v.slice(i,e));i=e}return o}
const colName=i=>{let s="";i++;while(i){let m=(i-1)%26;s=String.fromCharCode(65+m)+s;i=(i-1-m)/26}return s};
function cellXml(ref,t,v){if(v==="")return "";
 let d=t==="date"&&DRE.exec(v);if(d){let ms=Date.UTC(+d[1],+d[2]-1,+d[3]);if(new Date(ms).toISOString().slice(0,10)===v&&+d[1]>1900)return `<c r="${ref}" s="3"><v>${ms/864e5+25569}</v></c>`}
 let h=t==="time"&&TRE.exec(v);if(h)return `<c r="${ref}" s="4"><v>${(+h[1]*60+ +h[2])/1440}</v></c>`;
 return `<c r="${ref}" s="2" t="inlineStr"><is><t xml:space="preserve">${xml(t==="date"?d2(v):v)}</t></is></c>`}
function xlsxFiles(kind,sel){let T=table(kind,sel),cols=[];
 T.cols.forEach(c=>{let n=Math.max(1,...T.rows.map(x=>chunks(x.vals[c[0]]||"").length));for(let i=0;i<n;i++)cols.push({c,i,head:i?`${c[1]} (devam ${i+1})`:c[1]})});
 let w=c=>c[2]==="html"?80:c[2]==="long"?50:c[2]==="date"?14:c[2]==="time"?8:c[0]==="~id"?10:24,last=colName(cols.length-1),nr=T.rows.length+1;
 let head=`<row r="1">${cols.map((x,i)=>`<c r="${colName(i)}1" s="1" t="inlineStr"><is><t xml:space="preserve">${xml(x.head)}</t></is></c>`).join("")}</row>`;
 let body=T.rows.map((row,n)=>`<row r="${n+2}">${cols.map((x,i)=>{let v=row.vals[x.c[0]]||"",p=chunks(v);return cellXml(colName(i)+(n+2),p.length>1||x.i?undefined:x.c[2],p[x.i]||"")}).join("")}</row>`).join("");
 const H='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n',NS="http://schemas.openxmlformats.org/spreadsheetml/2006/main",R="http://schemas.openxmlformats.org/officeDocument/2006/relationships",PR="http://schemas.openxmlformats.org/package/2006/relationships",CT="application/vnd.openxmlformats-officedocument.spreadsheetml.";
 return [
  {name:"[Content_Types].xml",data:`${H}<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="${CT}sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="${CT}worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="${CT}styles+xml"/></Types>`},
  {name:"_rels/.rels",data:`${H}<Relationships xmlns="${PR}"><Relationship Id="rId1" Type="${R}/officeDocument" Target="xl/workbook.xml"/></Relationships>`},
  {name:"xl/workbook.xml",data:`${H}<workbook xmlns="${NS}" xmlns:r="${R}"><sheets><sheet name="${xml(K[kind].ad)}" sheetId="1" r:id="rId1"/></sheets><definedNames><definedName name="_xlnm._FilterDatabase" localSheetId="0" hidden="1">'${xml(K[kind].ad)}'!$A$1:$${last}$${nr}</definedName></definedNames></workbook>`},
  {name:"xl/_rels/workbook.xml.rels",data:`${H}<Relationships xmlns="${PR}"><Relationship Id="rId1" Type="${R}/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="${R}/styles" Target="styles.xml"/></Relationships>`},
  {name:"xl/styles.xml",data:`${H}<styleSheet xmlns="${NS}"><numFmts count="2"><numFmt numFmtId="164" formatCode="dd.mm.yyyy"/><numFmt numFmtId="165" formatCode="hh:mm"/></numFmts><fonts count="2"><font><sz val="11"/><name val="Calibri"/><family val="2"/></font><font><b/><sz val="11"/><name val="Calibri"/><family val="2"/></font></fonts><fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FFE7ECF3"/><bgColor indexed="64"/></patternFill></fill></fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="5"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/><xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFont="1" applyFill="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf numFmtId="164" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1" applyAlignment="1"><alignment vertical="top"/></xf><xf numFmtId="165" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1" applyAlignment="1"><alignment vertical="top"/></xf></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>`},
  {name:"xl/worksheets/sheet1.xml",data:`${H}<worksheet xmlns="${NS}"><dimension ref="A1:${last}${nr}"/><sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/><selection pane="bottomLeft" activeCell="A2" sqref="A2"/></sheetView></sheetViews><sheetFormatPr defaultRowHeight="15"/><cols>${cols.map((x,i)=>`<col min="${i+1}" max="${i+1}" width="${w(x.c)}" customWidth="1"/>`).join("")}</cols><sheetData>${head}${body}</sheetData><autoFilter ref="A1:${last}${nr}"/></worksheet>`}]}
const XLSX="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet";
/* dolu alanlar (HTML ve Markdown) */
const filled=(T,x)=>T.cols.filter(c=>c[0]!=="~seri"&&c[0]!=="~id"&&(x.vals[c[0]]||"")!=="");
const titleOf=(kind,x)=>x.vals[kind==="blog"?"baslik":"title"]||(kind==="blog"?"Başlıksız yazı":"Başlıksız paylaşım");
const stamp=()=>{let d=new Date(),p=n=>String(n).padStart(2,"0");return `${p(d.getDate())}.${p(d.getMonth()+1)}.${d.getFullYear()} ${p(d.getHours())}:${p(d.getMinutes())}`};
const esc=s=>str(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function html(kind,sel){let T=table(kind,sel),name=K[kind].ad;
 let cards=T.rows.map(x=>`<section><h2><span>${esc(x.serial)}</span> ${esc(titleOf(kind,x))}</h2><table><tbody><tr><th scope="row">Kimlik</th><td>${esc(x.id)}</td></tr>${filled(T,x).map(c=>{let v=shownVal(c,x.vals[c[0]]),body=c[2]==="html"?`<pre class="code">${esc(v)}</pre>`:esc(v);return `<tr><th scope="row">${esc(c[1])}</th><td>${body}</td></tr>`}).join("")}</tbody></table></section>`).join("");
 return `<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${esc(name)}</title>
<style>body{margin:0;padding:24px;font:14px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif;color:#111;background:#fff}main{max-width:900px;margin:0 auto}h1{font-size:22px;margin:0 0 4px}.meta{color:#555;margin:0 0 20px}section{border:1px solid #d5dbe3;border-radius:10px;padding:14px 16px;margin:0 0 16px}h2{font-size:16px;margin:0 0 10px;overflow-wrap:anywhere}h2 span{color:#555;font-weight:400}table{width:100%;border-collapse:collapse;table-layout:fixed}th,td{border-top:1px solid #e6e9ee;padding:6px 8px;text-align:left;vertical-align:top;overflow-wrap:anywhere}th{width:30%;font-weight:600;color:#333}td{white-space:pre-wrap}pre.code{margin:0;padding:8px;background:#f4f6f9;border-radius:6px;font-size:12px;white-space:pre-wrap;overflow-wrap:anywhere}@media print{body{padding:0}section{break-inside:avoid-page}pre.code{font-size:10px}}@media (max-width:600px){th,td{display:block;width:auto}td{border-top:0;padding-top:0}}</style></head>
<body><main><h1>${esc(name)}</h1><p class="meta">${T.rows.length} kayıt · ${stamp()} · boş alanlar gösterilmez.</p>${cards}</main></body></html>
`}
const mdIn=s=>str(s).replace(/[&<>]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;"}[c])).replace(/[\\`*_\[\]#|~]/g,"\\$&");
function fence(v,lang){let n=3;(v.match(/`+/g)||[]).forEach(m=>n=Math.max(n,m.length+1));let f="`".repeat(n);return f+(lang||"")+"\n"+v.replace(/\r\n?/g,"\n")+"\n"+f}
function md(kind,sel){let T=table(kind,sel);
 return `# ${K[kind].ad}\n\n${T.rows.length} kayıt · ${stamp()} · boş alanlar gösterilmez.\n\n`+T.rows.map(x=>`## ${mdIn(x.serial)} · ${mdIn(titleOf(kind,x).replace(/\s+/g," "))}\n\n- **Kimlik:** ${mdIn(x.id)}\n`+filled(T,x).map(c=>{let v=str(shownVal(c,x.vals[c[0]]));return c[2]==="html"||/[\r\n]/.test(v)?`- **${mdIn(c[1])}:**\n\n${fence(v,c[2]==="html"?"html":"").replace(/^/gm,"  ")}\n`:`- **${mdIn(c[1])}:** ${mdIn(v)}`}).join("\n")).join("\n\n")+"\n"}
/* ---- indirme ---- */
function fileName(kind,ext){let n=str(mkT("mk_brand_name")||state.project_name),s=norm(n).replace(/[^a-z0-9]+/g,"-").replace(/^-+|-+$/g,"").slice(0,40),d=new Date(),p=x=>String(x).padStart(2,"0");
 return `${K[kind].file}${s?"-"+s:""}-${d.getFullYear()}${p(d.getMonth()+1)}${p(d.getDate())}.${ext}`}
function build(kind,fmt,sel){
 if(fmt==="json")return {name:fileName(kind,"json"),blob:new Blob([json(kind,sel)],{type:"application/json"})};
 if(fmt==="csv")return {name:fileName(kind,"csv"),blob:new Blob([csv(kind,sel)],{type:"text/csv;charset=utf-8"})};
 if(fmt==="xlsx")return {name:fileName(kind,"xlsx"),blob:new Blob([zipStore(xlsxFiles(kind,sel))],{type:XLSX})};
 if(fmt==="html")return {name:fileName(kind,"html"),blob:new Blob([html(kind,sel)],{type:"text/html;charset=utf-8"})};
 if(fmt==="md")return {name:fileName(kind,"md"),blob:new Blob([md(kind,sel)],{type:"text/markdown;charset=utf-8"})};
 return null}
function down(f){let u=URL.createObjectURL(f.blob),a=document.createElement("a");a.href=u;a.download=f.name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),1000)}
/* ---- araç çubuğu ---- */
const BTN=[["json","JSON"],["xlsx","Excel"],["csv","CSV"],["html","HTML"],["md","Markdown"],["copy","Panoya kopyala"]];
const optsHtml=(L,cur)=>L.map(([k,l,ids])=>`<option value="${E(k)}"${k===cur?" selected":""}>${E(l)} (${ids.length})</option>`).join("");
function whyOff(kind,ids){return sorted(kind).length?ids.length?"":"Bu kapsamda kayıt yok.":"Dışa aktarmak için önce kayıt ekleyin."}
function bar(kind){let L=scopes(kind),cur=pick(kind,SCOPE[kind]),w=whyOff(kind,cur[2]),id="rxW-"+kind;
 return `<div class="rxBar" data-rx="${kind}" role="group" aria-label="${K[kind].ad} dışa aktarma"><span class="rxT">Dışa aktar</span><label class="rxScope"><span class="rxSr">Dışa aktarılacak kayıtlar</span><select class="control" data-native data-rxscope>${optsHtml(L,cur[0])}</select></label><div class="rxBtns">${BTN.map(([f,l])=>`<button type="button" class="prAdd" data-rxf="${f}"${w?` disabled aria-describedby="${id}"`:""}${f==="copy"?' title="Markdown olarak panoya kopyalar"':""}>${l}</button>`).join("")}</div><small class="prHint rxWhy" id="${id}"${w?"":" hidden"}>${E(w)}</small><p class="rxMsg" role="status" aria-live="polite"></p></div>`}
function sync(el){let kind=el.dataset.rx,L=scopes(kind),cur=pick(kind,SCOPE[kind]),s=el.querySelector("[data-rxscope]"),h=optsHtml(L,cur[0]),w=whyOff(kind,cur[2]),p=el.querySelector(".rxWhy");
 if(s.innerHTML!==h){s.innerHTML=h;s.value=cur[0]}p.textContent=w;p.hidden=!w;el.querySelectorAll("[data-rxf]").forEach(b=>{b.disabled=!!w;w?b.setAttribute("aria-describedby",p.id):b.removeAttribute("aria-describedby")})}
Object.keys(K).forEach(kind=>{let R=window.REC[K[kind].fid];if(!R||!on(kind))return;const box=R.box;
 R.box=function(){let h=box.apply(this,arguments),i=h.indexOf('<div class="prList">');if(i<0)i=h.indexOf('<p class="prEmpty">');return i<0?h:h.slice(0,i)+bar(kind)+h.slice(i)}});
/* ---- olaylar ---- */
document.addEventListener("toggle",e=>{let d=e.target;if(!(d instanceof HTMLDetailsElement)||!d.matches("details.prRec[data-bid],details.prRec[data-pid]"))return;let b=d.closest(".blBox,.spBox"),el=b&&b.querySelector(".rxBar");if(el)sync(el)},true);
document.addEventListener("focusin",e=>{let t=e.target;if(t.matches&&t.matches(".rxBar [data-rxscope]"))sync(t.closest(".rxBar"))});
document.addEventListener("change",e=>{let t=e.target;if(!t.matches||!t.matches(".rxBar [data-rxscope]"))return;let el=t.closest(".rxBar");SCOPE[el.dataset.rx]=t.value;el.querySelector(".rxMsg").textContent="";sync(el)},true);
function copyText(el,tx,n){let m=el.querySelector(".rxMsg"),ok=()=>{m.textContent=n+" kayıt Markdown olarak panoya kopyalandı."},fail=()=>{m.textContent="Panoya erişilemedi; aşağıdaki metni seçip kopyalayın.";let a=el.querySelector(".rxManual");if(!a){a=document.createElement("textarea");a.className="control rxManual";a.rows=6;a.readOnly=true;a.setAttribute("aria-label","Kopyalanacak metin");el.appendChild(a)}a.value=tx;a.focus();a.select()};
 (navigator.clipboard?navigator.clipboard.writeText(tx):Promise.reject()).then(ok,fail)}
document.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".rxBar [data-rxf]");if(!b)return;let el=b.closest(".rxBar"),kind=el.dataset.rx,f=b.dataset.rxf,cur=pick(kind,SCOPE[kind]),m=el.querySelector(".rxMsg");
 sync(el);if(!cur[2].length)return;
 try{if(f==="copy"){copyText(el,md(kind,cur[2]),cur[2].length);return}let o=build(kind,f,cur[2]);down(o);m.textContent=cur[2].length+" kayıt indirildi: "+o.name}
 catch(err){console.error("Dışa aktarma",err);m.textContent="Dosya oluşturulamadı: "+err.message}},true);
/* ---- geri yükleme: bu katmanın JSON'u "İçe aktar (JSON)" kutusundan eksiksiz okunur ---- */
const KEY_RE=/^[A-Za-z][A-Za-z0-9_.]{0,40}$/,ID_RE=/^[A-Za-z0-9_-]{1,40}$/,NO=["id","constructor","prototype","__proto__"];
function parse(txt){let d;try{d=JSON.parse(txt)}catch(e){return null}return d&&typeof d==="object"&&d.format===MARK?d:null}
function restore(kind,d){let C=K[kind];
 if(d.tur!==kind)return {ok:false,msg:d.tur==="blog"?"Bu dosya blog yazısı kayıtları; İçerik Planlama › Blog Yazıları'nda içe aktarın.":d.tur==="social"?"Bu dosya sosyal paylaşım kayıtları; İçerik Planlama › Sosyal Paylaşımlar'da içe aktarın.":"Dosyanın kayıt türü tanınmadı."};
 let L=d[C.list];if(!Array.isArray(L))return {ok:false,msg:"Dosyada kayıt listesi yok."};
 let snap=JSON.stringify(state[C.fid]||null),S=Object.assign({},store(kind)),add=0,upd=0,skip=0;
 const next=()=>{let n=Object.keys(S).map(k=>+((k.match(new RegExp("^"+C.idp+"-(\\d+)$"))||[])[1]||0)).reduce((a,b)=>Math.max(a,b),0);return C.idp+"-"+String(n+1).padStart(3,"0")};
 L.forEach(x=>{if(!x||typeof x!=="object"||Array.isArray(x)){skip++;return}let r={};Object.keys(x).forEach(k=>{if(NO.includes(k)||!KEY_RE.test(k))return;let v=x[k];if(k==="kw"){let L=(Array.isArray(v)?v:[]).filter(o=>o&&typeof o==="object"&&!Array.isArray(o)).map(o=>{let y={};KWF.forEach(f=>{let z=o[f];if(typeof z==="number")z=String(z);if(typeof z==="string"&&z.trim())y[f]=z});return y}).filter(y=>y.k);if(L.length)r.kw=L;return}if(typeof v==="number"||v===true)v=v===true?"1":String(v);if(typeof v==="string"&&v!=="")r[k]=v});
  if(!Object.keys(r).length){skip++;return}let id=ID_RE.test(str(x.id))&&!NO.includes(x.id)?String(x.id):next();
  if(Object.prototype.hasOwnProperty.call(S,id)){S[id]=Object.assign({},S[id],r);upd++}else{S[id]=r;add++}});
 if(!add&&!upd)return {ok:false,msg:"İçe aktarılacak kayıt bulunamadı."};
 state[C.fid]=S;faAuto(C.fid);
 try{save()}catch(e){let o=JSON.parse(snap);if(o)state[C.fid]=o;else delete state[C.fid];try{save()}catch(_){}console.error("Kayıtlar geri yüklenemedi",e);return {ok:false,msg:"Tarayıcı deposu dolu: hiçbir kayıt içe aktarılmadı."}}
 renderRules();renderProgress();
 return {ok:true,msg:`${add} kayıt eklendi, ${upd} kayıt güncellendi (tam dışa aktarımdan)${skip?`, ${skip} kayıt atlandı`:""}.`}}
/* modüllerin "İçe aktar" dinleyicisinden önce (window, yakalama) */
window.addEventListener("click",e=>{let b=e.target.closest&&e.target.closest(".blBox [data-impgo],.spBox [data-impgo]");if(!b)return;let kind=b.closest(".blBox")?"blog":"social",t=document.querySelector(K[kind].tx),d=parse(t?t.value:"");if(!d)return;
 e.stopImmediatePropagation();e.preventDefault();if(!requireProject())return;
 let res=restore(kind,d),box=b.closest(K[kind].box);
 if(!res.ok){let m=box.querySelector(kind==="blog"?"#blImpMsg":"#spImpMsg");if(m)m.textContent=res.msg;return}
 let x=box.querySelector("[data-impx]");if(x)x.click();else refreshField(K[kind].fid);
 let el=document.querySelector(`.rxBar[data-rx="${kind}"]`);if(el)el.querySelector(".rxMsg").textContent=res.msg},true);
window.RX={bar,table,json,csv,xlsxFiles,html,md,build,scopes,restore,parse};
})();
