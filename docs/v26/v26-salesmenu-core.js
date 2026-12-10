/* 11. Satış İstihbaratı — kural ve prompt üreticileri (2026-12-10, kullanıcı isteği: "sol menüde yeni bir bölüm numarası ile Satış
   İstihbaratı bölümü aç ve bunu birlikte geliştirelim"). Ana betikte, mkRuleGroups'tan önce durur. Bölümler DATA'da area:"marketing",
   sub:"sales" → AREA "sales" (docs/satis-istihbarati/satis.json → satis_ekle.py). Kaynak docs/v26/v26-salesmenu-core.js →
   docs/satis-istihbarati/arayuz_ekle.py */
var SAL_HEAD="Aşağıdaki kurallar dışa dönük (outbound) B2B satışın nasıl yapılacağını belirler: ideal müşteri profili ve hedef hesaplar, izlenecek satın alma sinyalleri, aday bulma araçları, veri zenginleştirme ve doğrulama, soğuk erişim dizileri ve ölçüm, potansiyel müşteri adayları ve firmanın şirket / dizin profilleri. Aday araçlarından gelen kişi verisi kişisel veridir: ilk temasta aydınlatma yapılır, ticari elektronik ileti kuralları (tacir / esnaf, İYS, ret) uygulanır, ret veren kişi bütün araçlarda bastırılır, LinkedIn'de kazıma ve otomasyon yapılmaz.";
var SAL_MOVED=["oc_companydbs","oc_b2bdirs"];
function salRuleGroups(){return areaS("sales").map(s=>({s,rs:F.filter(f=>f.section===s.id&&isset(f)&&shown(f)).map(ruleAg).filter(Boolean)})).filter(g=>g.rs.length)}
function salPrompt(g){return g&&g.length?"\n\nSATIŞ İSTİHBARATI VE DIŞA DÖNÜK SATIŞ\n"+SAL_HEAD+"\n"+mkRuleText(g):""}
