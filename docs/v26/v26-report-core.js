/* 14. Rapor — kural ve prompt üreticileri (2026-12-16, kullanıcı isteği: "tüm bu süreci sistematik bir şekilde (doğru sıralama ile)
   cortexte yeni "Rapor" modülü açarak oluşturalım"). Ana betikte, mkRuleGroups'tan önce durur. Bölümler DATA'da area:"marketing",
   sub:"report" → AREA "report" (docs/rapor-sunum/rapor.json → rapor_ekle.py). Kaynak docs/v26/v26-report-core.js → docs/rapor-sunum/arayuz_ekle.py */
var RP_HEAD="Aşağıdaki kurallar Cortex kararlarından üretilecek sunum, rapor ve planların kapsamını, kurumsal kimlik uygulamasını, veri erişimini ve dönem kurallarını belirler. Belge promptları Rapor › Promptlar, Teslim ve Rapor Kaydı'ndan alınır. Renk kodlarını ve fontları yalnız kurumsal kimlik kararlarından al. Veriye yalnız okuma izniyle eriş; veri yoksa sayı uydurma, [VERİ YOK: neden] yaz. Anahtar, şifre ya da erişim jetonu isteme ve belgeye yazma.";
function rpRuleGroups(){return S.filter(s=>KIND(s)==="report").map(s=>({s,rs:F.filter(f=>f.section===s.id&&isset(f)&&shown(f)).map(ruleAg).filter(Boolean)})).filter(g=>g.rs.length)}
function rpPrompt(g){return g&&g.length?"\n\nRAPOR VE SUNUM\n"+RP_HEAD+"\n"+mkRuleText(g):""}
