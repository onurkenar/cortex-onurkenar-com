/* 12. LinkedIn — kural ve prompt üreticileri (2026-12-10, kullanıcı isteği: "linkedin reklam türleri ve reklam oluşturma ile ilgili
   talimatların olduğu bir bölüm … seçimlere göre otomatik bir prompt da oluşmalı"). Ana betikte, mkRuleGroups'tan önce durur.
   Bölümler DATA'da area:"marketing", sub:"linkedin" → AREA "linkedin" (docs/linkedin/linkedin.json → linkedin_ekle.py).
   Kaynak docs/v26/v26-linkedin-core.js → docs/linkedin/arayuz_ekle.py */
var LN_HEAD="Aşağıdaki kurallar LinkedIn reklamlarının (Campaign Manager hesabı, kampanya hedefleri ve yapısı, teklif ve bütçe, hedefleme, reklam türleri ve kreatif, Lead Gen Form, Insight Tag ve Conversions API, test ve optimizasyon) nasıl kurulacağını ve yürütüleceğini belirler. Sitede kodla yapılan işleri (Insight Tag'in onaya bağlı yüklenmesi, dönüşüm olayları, Conversions API, Lead Gen Form verisinin CRM'e aktarımı) sen uygula; Campaign Manager'da yapılacak ayarları, panele erişimin yoksa kullanıcıya menü yoluyla adım adım kontrol listesi olarak ver. Şifre, doğrulama kodu ya da erişim jetonu isteme.";
function lnRuleGroups(){return areaS("linkedin").map(s=>({s,rs:F.filter(f=>f.section===s.id&&isset(f)&&shown(f)).map(ruleAg).filter(Boolean)})).filter(g=>g.rs.length)}
function lnPrompt(g){return g&&g.length?"\n\nLINKEDIN REKLAMLARI\n"+LN_HEAD+"\n"+mkRuleText(g):""}
