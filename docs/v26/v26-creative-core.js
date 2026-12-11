/* 9. Kreatif Tasarım — kural, prompt ve kreatif kılavuz üreticileri (2026-12-03, kullanıcı isteği: "Kreatif tasarım ile ilgili
   (ortak bilgiler, kararlar gibi) bir bölüm oluştur, markanın çizgisini oluşturan bir yapı kurmalıyız, örneğin bir reels videosu,
   instagram postu, broşür vb. Tüm görsel tasarım kural setlerini içeren bir bölüm olmalı"). Ana betikte, mkRuleGroups'tan önce
   durur (renderRules ilk açılışta bunları çağırır). Bölümler DATA'da area:"marketing", sub:"creative" → AREA "creative"
   (docs/kreatif-tasarim/kaynak.py → kreatif-tasarim.json → kt_ekle.py). Kaynak docs/v26/v26-creative-core.js →
   docs/kreatif-tasarim/arayuz_ekle.py */
var KT_HEAD="Aşağıdaki kurallar markanın bütün kreatif çıktılarında (sosyal medya gönderisi, carousel, story, Reels / kısa video, YouTube, reklam kreatifleri, banner, e-posta ve web görselleri, sunum, broşür, afiş, açık hava, kırtasiye, ambalaj) ortak görsel dil — marka çizgisi — için bağlayıcıdır. Renkler, fontlar ve logo Ortak Bilgiler'den; logo kullanım kuralları, ikon stili ve görsel dil Kurumsal Kimlik'ten alınır; platform ölçü tablosu, logo ve CTA konumu, teslim formatları ve dosya adlandırma (Tasarım Teslim Standardı) , video üretimi (Video Üretimi) ile brief ve görsel üretimi (Brief & Görsel Üretimi) bu kural setinin parçasıdır. Kreatif üretirken, şablon hazırlarken ya da kreatifi değerlendirirken bu kurallara uy; kurala uymayan bir öneriyi gerekçesiyle kullanıcıya sor.";
var KT_CTX=["mk_brand_name","mk_slogan","oc_tagline","oc_logo","oc_logo_files","oc_assets_url","oc_palette","oc_color_print","brand_font_heading","brand_font_body","brand_logo_variants","brand_logo_rules","brand_logo_specs","brand_icons","brand_icon_stroke","brand_icon_color","brand_imagery","brand_personality","brand_tone","brand_radius","page_design_style","design_media","mk_formats","mk_platforms"];
function ktOn(k){let f=FI[k];return !!f&&shown(f)&&isset(f)}
function ktRuleGroups(){return areaS("creative").map(s=>({s,rs:F.filter(f=>f.section===s.id&&isset(f)&&shown(f)).map(ruleAg).filter(Boolean)})).filter(g=>g.rs.length)}
function ktPrompt(kt){return kt&&kt.length?"\n\nKREATİF TASARIM KURALLARI (MARKA ÇİZGİSİ)\n"+KT_HEAD+"\n"+mkRuleText(kt):""}
function ktBase(){return ktCtxRows().length}
function ktCtxRows(){return KT_CTX.map(k=>FI[k]).filter(f=>f&&shown(f)&&isset(f)).map(f=>{let t="";try{t=rule(f)}catch(e){t=""}return [f,String(t||"").trim()]}).filter(x=>x[1])}
function ktIssues(){let I=[],fm=ktOn("kt_formats")?state.kt_formats:[];
 if(!fm.length){I.push(`Üretilecek kreatif çıktılar seçilmedi — ${auLink("kt_formats")}.`);return I}
 if(!ktOn("kt_concept"))I.push(`Marka çizgisi (kreatif konsept) yazılmadı — ${auLink("kt_concept")}. Tasarımcıya ve yapay zekâ araçlarına verilecek ana cümle budur.`);
 let miss=["brand_color_primary","brand_font_heading","brand_font_body"].filter(k=>FI[k]&&!isset(FI[k]));
 if(miss.length)I.push(`Ortak Bilgiler'de eksik marka bilgisi: ${miss.map(k=>auLink(k,"Ortak Bilgiler › "+FI[k].label)).join(", ")}. Kreatif kurallar bu renk ve fontlara dayanır.`);
 if(FI.oc_logo&&!isset(FI.oc_logo)&&FI.oc_logo_files&&!isset(FI.oc_logo_files))I.push(`Logo dosyası ya da adresi girilmedi — ${auLink("oc_logo","Ortak Bilgiler › Logo")}.`);
 if(fm.some(x=>["brochure","poster","ooh","event","stationery","packaging","merch"].includes(x))&&FI.oc_color_print&&!isset(FI.oc_color_print))I.push(`Basılı çıktı seçildi ama ${auLink("oc_color_print","Ortak Bilgiler › Baskı Renk Kodları (CMYK)")} boş; baskıda marka renkleri bu kodlarla basılır.`);
 if(fm.some(x=>["ig_post","carousel","story","reels","social_ads"].includes(x))&&FI.mk_sizes&&!isset(FI.mk_sizes))I.push(`Sosyal medya çıktısı seçildi ama ${auLink("mk_sizes","Kreatif Tasarım › Platform Ölçü Tablosu")} seçilmedi; kreatif ölçüleri bu tablodan alınır.`);
 if(fm.some(x=>["reels","youtube"].includes(x))&&!ktOn("kt_subtitles"))I.push(`Video çıktısı seçildi ama ${auLink("kt_subtitles")} seçilmedi; videoların çoğu sessiz izlenir.`);
 if(!ktOn("kt_qa"))I.push(`Yayın öncesi kontrol listesi seçilmedi — ${auLink("kt_qa")}.`);
 return I}
function ktName(){return String(state.mk_brand_name||state.project_name||"").trim()||"Marka"}
function ktSetupMd(){renderRules();let kt=ktRuleGroups(),nm=ktName(),n=kt.reduce((a,g)=>a+g.rs.length,0),day=new Date().toLocaleDateString("sv-SE"),nl=a=>a.map((x,i)=>`${i+1}. ${x}`).join("\n");
 let fm=ktOn("kt_formats")?FI.kt_formats.options.filter(o=>state.kt_formats.includes(o.value)).map(o=>o.label):[];
 let cx=ktCtxRows();
 let md=`# ${nm} — Marka kreatif kılavuzu\n\n> Cortex Configurator ile üretildi · ${day} · ${fm.length} kreatif çıktı · ${n} kural.\n> ${KT_HEAD}`;
 if(ktOn("kt_concept"))md+=`\n\n## Marka çizgisi\n${String(state.kt_concept).trim()}`;
 if(fm.length)md+=`\n\n## Kreatif çıktılar\n${fm.map(x=>"- "+x).join("\n")}`;
 if(cx.length)md+=`\n\n## Marka temeli (Ortak Bilgiler, Kurumsal Kimlik, Pazarlama kararları)\nBu bilgiler ilgili menülerde tanımlıdır; değişiklik orada yapılır.\n\n${cx.map(([f,t])=>`- **${f.label}** — ${t}`).join("\n")}`;
 md+=kt.map(g=>`\n\n## ${g.s.code} — ${g.s.name}\n${nl(g.rs)}`).join("");
 md+=`\n\n## Kullanım\n1. Her yeni kreatif önce “Marka çizgisi” ve ilgili format bölümüyle karşılaştırılır.\n2. Kreatif yayından ya da baskıdan önce “Yayın öncesi kreatif kontrol listesi”nden geçer.\n3. Kurala uymayan bir fikir uygulanmadan önce gerekçesiyle marka sorumlusuna sorulur.\n4. Kılavuz değiştiğinde bu dosya yeniden alınır; eski sürüm varlık kütüphanesinden kaldırılır.`;
 return md}
function ktPf(){return ktRuleGroups().length?{creativeGuide:{prompt:ktSetupMd()}}:{}}
function ktFile(){return "kreatif-kilavuz-"+(exSlug(ktName())||"marka")+".md"}
function ktExportBox(){let I=ktIssues(),kt=ktRuleGroups(),fm=ktOn("kt_formats")?state.kt_formats.length:0,ch=[fm+" kreatif çıktı",kt.reduce((a,g)=>a+g.rs.length,0)+" kural",ktBase()+" bağlı marka kararı"];
 return `<section class="gCard mkExport auExport ktExport" id="ktExport"><h3>Marka kreatif kılavuzu</h3><p>Kreatif Tasarım kararlarınız Proje Kuralları'na, ana Claude promptuna ve pazarlama promptuna “Kreatif Tasarım” başlığıyla eklenir. Aynı kurallar renk, font, logo, ikon, görsel dil ve teslim kararlarıyla birlikte tek bir kılavuz dosyası olarak da alınabilir: tasarımcıya, ajansa, içerik üreten Claude oturumuna ya da yapay zekâ görsel araçlarına verilir.</p><ul class="mkMods" aria-label="Özet">${ch.map(x=>`<li>${E(x)}</li>`).join("")}</ul>${I.length?`<ul class="mkIssues">${I.map(x=>`<li>${x}</li>`).join("")}</ul>`:`<p class="mkOk">Eksik bilgi yok.</p>`}<div class="mkBtns"><button type="button" class="btn dark" data-v26="view" onclick="ktCopy(this)">Kılavuzu kopyala</button><button type="button" class="btn" data-v26="view" onclick="ktDownload()">Kılavuzu indir (.md)</button></div><details class="mkHow ktPrev" data-v26="1" ontoggle="ktPrev(this)"><summary data-v26="1">Kılavuzu önizle</summary><textarea class="mkPromptBox" readonly aria-label="Marka kreatif kılavuzu"></textarea></details><details class="mkHow" data-v26="1"><summary data-v26="1">Nasıl kullanılır?</summary><ol><li><b>Tasarımcı / ajans:</b> kılavuzu brief'in ekine koyun; her kreatif kontrol listesine göre teslim edilir.</li><li><b>Claude ile içerik üretimi:</b> kılavuzu sohbetin başına yapıştırın ya da claude.ai Projesi'nin talimatlarına ekleyin; görsel önerileri ve metin yerleşimleri bu kurallara göre yapılır.</li><li><b>Yapay zekâ görsel araçları:</b> “Marka çizgisi” ve “Fotoğraf & Görsel Yönetimi” kuralları stil promptunun temelidir; gerçek ürün ve kişi yerine yapay zekâ görseli kullanılmaz.</li><li>Aynı kurallar Proje Kuralları'nda, Claude promptunda, pazarlama promptunda ve CLAUDE-TALIMATLARI.md'nin “Kreatif tasarım ve marka çizgisi” fazında da vardır.</li></ol></details></section>`}
function ktPrev(d){if(d.open)d.querySelector("textarea").value=ktSetupMd()}
async function ktCopy(btn){let t=ktSetupMd(),ok=true;try{await navigator.clipboard.writeText(t)}catch(e){ok=false}if(!ok){let d=document.querySelector(".ktPrev");if(d){d.open=true;let b=d.querySelector("textarea");b.value=t;b.focus();b.select()}}if(btn){let o="Kılavuzu kopyala";btn.textContent=ok?"Kopyalandı ✓":"Kopyalanamadı — önizlemeden seçip kopyalayın";setTimeout(()=>btn.textContent=o,ok?1200:3500)}}
function ktDownload(){mkSave(ktSetupMd(),ktFile(),"text/markdown")}
