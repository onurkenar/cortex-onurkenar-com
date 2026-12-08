/* 10. Rakipler — kural ve prompt üreticileri (2026-12-08, kullanıcı isteği: "Rakipler ile ilgili maddeleri tek bir ana başlık altında
   topla"). Ana betikte, mkRuleGroups'tan önce durur (renderRules ilk açılışta bunları çağırır). Bölümler DATA'da area:"marketing",
   sub:"rivals" → AREA "rivals" (docs/rakipler/rakipler.json → rakipler_ekle.py). SEO Denetimi seçimi au_rival_checks kural değildir:
   kurallara girmez, denetim promptunda Otorite & Bağlantı bölümünde yazılır. Kaynak docs/v26/v26-rivalmenu-core.js →
   docs/rakipler/arayuz_ekle.py */
var RVA_HEAD="Aşağıdaki kurallar rakiplerin nasıl belirleneceğini, hangi bilgilerin hangi kaynaktan ve hangi kanıt kuralıyla toplanacağını, rakip reklamlarının, sosyal medya hesaplarının ve arama görünürlüğünün nasıl izleneceğini ve bulguların hangi karşı aksiyonlara dönüşeceğini belirler. Rakip listesi tek kaynaktır (Rakipler › Rakip Listesi). Rakip içeriği, kreatifi ve reklamı kopyalanmaz; rakip reklamına tıklanmaz; herkese açık olmayan veriye erişilmez; karşılaştırmalı reklam ve rakip adının kullanımı hukuk kontrolünden geçer.";
var RVA_AU=["competitors","gap","serp"],RVA_MOVED=["oc_competitors"];
function rvaRuleGroups(){return areaS("rivals").map(s=>({s,rs:F.filter(f=>f.section===s.id&&isset(f)&&shown(f)&&!/^au_/.test(f.id)).map(ruleAg).filter(Boolean)})).filter(g=>g.rs.length)}
function rvaPrompt(g){return g&&g.length?"\n\nRAKİP ANALİZİ VE TAKİBİ\n"+RVA_HEAD+"\n"+mkRuleText(g):""}
/* eski kayıt: SEO Denetimi › Otorite, Bağlantı ve Rakip Kontrolleri'ndeki rakip seçenekleri yeni karara (bir kez; içe aktarılan eski
   denetim JSON'u ve proje dosyası için de — ocSync her kayıtta çağırır) */
function rvaMig(){let v=state.au_off_checks;if(!Array.isArray(v)||!FI.au_rival_checks)return false;let mv=v.filter(x=>RVA_AU.includes(x));if(!mv.length)return false;let rest=v.filter(x=>!RVA_AU.includes(x));if(rest.length)state.au_off_checks=rest;else delete state.au_off_checks;let t=Array.isArray(state.au_rival_checks)?state.au_rival_checks:[];state.au_rival_checks=t.concat(mv.filter(x=>!t.includes(x)));return true}
