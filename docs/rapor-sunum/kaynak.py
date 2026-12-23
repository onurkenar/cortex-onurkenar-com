#!/usr/bin/env python3
"""14. Rapor menüsü — veri kaynağı (2026-12-16, kullanıcı isteği: "tüm bu süreci sistematik bir şekilde (doğru sıralama ile)
cortexte yeni "Rapor" modülü açarak oluşturalım"). Tasarım: README.md; belge / bölüm eşlemesi: icerik-haritasi.json (harita_uret.py).

Üretir: docs/rapor-sunum/rapor.json → rapor_ekle.py DATA'ya yazar.
Çalıştırma sırası: harita_uret.py → kaynak.py → rapor_ekle.py <html> → arayuz_ekle.py <html>.

Menü sırası = iş sırası: (1) Kapsam & Standartlar → (2) Veri & Dönem → (3) Sunumlar → (4) Raporlar & Planlar → (5) Promptlar & Kayıt.
Rapor menüsünün kararları belgeye slayt olarak girmez; belgelerin içeriği öteki menülerin kararlarından gelir (harita)."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
HARITA = json.load(open(os.path.join(HERE, "icerik-haritasi.json"), encoding="utf-8"))
DOCS = {d["id"]: d for d in HARITA["belgeler"]}
DOC_ORDER = [d["id"] for d in HARITA["belgeler"]]

# ---------------------------------------------------------------- ajanlar
A = {
    "rapor": "poz:pazarlama:marketing_operations_crm_martech/pazarlama-verisi-ve-raporlama-muduru",
    "bi": "poz:pazarlama:marketing_operations_crm_martech/pazarlama-verisi-ve-raporlama-muduru/bi-ve-dashboard-uzmani",
    "veri": "poz:pazarlama:marketing_operations_crm_martech/pazarlama-verisi-ve-raporlama-muduru/pazarlama-veri-analisti",
    "kalite": "poz:pazarlama:marketing_operations_crm_martech/pazarlama-verisi-ve-raporlama-muduru/veri-kalitesi-uzmani",
    "yonetim": "poz:ust-yonetim:karar-yonetimi-ve-yonetim-raporlama-mudurlugu/yonetim-raporlama-yoneticisi",
    "sunum": "poz:tasarim:19.07/sunum-tasarimi-ve-yonetici-iletisimi/kidemli-sunum-tasarimcisi",
    "kimlik": "poz:tasarim:19.02/kurumsal-kimlik-uygulamalari/kurumsal-kimlik-uygulama-uzmani",
    "marka": "poz:pazarlama:marketing_strategy_brand/marka-yonetimi-muduru/marka-yoneticisi",
    "yatirimci": "poz:finans:03.08/yatirimci-iletisimi-ve-bilgilendirme/yatirimci-sunum-ve-raporlama-uzmani",
    "rekabet": "poz:pazarlama:product_solution_marketing/rekabet-istihbarati-yoneticisi/rekabet-analisti",
    "urun": "poz:pazarlama:product_solution_marketing/urun-pazarlamasi-muduru/urun-pazarlama-yoneticisi",
    "satis": "poz:satis:08.06/satis-icerigi-ve-araclari/satis-sunumlari-uzmani",
    "crm": "poz:satis:08.01/crm-ve-pipeline-yonetimi/crm-surec-uzmani",
    "olcum": "poz:pazarlama:digital_demand_generation/web-pazarlama-muduru/dijital-olcumleme-uzmani",
    "medya": "poz:pazarlama:digital_demand_generation/performans-pazarlama-muduru/medya-planlama-uzmani",
    "seo": "poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/seo-yoneticisi",
    "kvkk": "poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani",
    "roi": "poz:pazarlama:market_research_analytics/pazarlama-analitigi-muduru/roi-ve-gelir-analisti",
    "kampanya": "poz:pazarlama:campaign_event_marketing/entegre-kampanya-yoneticisi/kampanya-takvimi-uzmani",
    "icerik": "poz:pazarlama:content_marketing/icerik-uretimi-muduru",
    "konusma": "poz:kurumsal-iletisim:10.04/konusma-ve-mesaj-gelistirme/yonetici-sunum-icerigi-uzmani",
    "proje": "poz:ust-yonetim:stratejik-projeler-ve-donusum-ofisi/stratejik-proje-yoneticisi",
}
DOC_AG = {
    "web": ["proje", "sunum"], "marka": ["marka", "kimlik"], "kreatif": ["kimlik", "sunum"], "urun": ["urun", "sunum"],
    "dijital": ["medya", "sunum"], "seo": ["seo", "bi"], "icerik": ["icerik", "sunum"], "satis": ["satis", "crm"],
    "rakip": ["rekabet", "sunum"], "kurulum": ["olcum", "rapor"], "aktivite": ["kampanya", "medya"],
    "aylik": ["rapor", "yonetim"], "urunperf": ["roi", "veri"], "yatirimci": ["yatirimci", "sunum"],
}
ag = lambda *k: [A[x] for x in k]

# ---------------------------------------------------------------- kaynaklar (Cortex'te daha önce doğrulanmış bağlantılar)
RES = {
    "wcag": {"title": "WCAG 2.2 — Kontrast (en az)", "url": "https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html",
             "note": "Metin ile zemin arasında en az 4,5:1; büyük metinde 3:1 (İngilizce)."},
    "webaim": {"title": "WebAIM — Contrast Checker", "url": "https://webaim.org/resources/contrastchecker/",
               "note": "Metin ve zemin renginin HEX kodlarını girerek kontrast oranını ölçer."},
    "pptx": {"title": "PowerPoint sunularınızı engelli kişiler için erişilebilir hale getirme",
             "url": "https://support.microsoft.com/tr-tr/office/powerpoint-sunumlar%C4%B1n%C4%B1z%C4%B1-engelli-bireyler-i%C3%A7in-eri%C5%9Filebilir-yapma-6f7772b2-2f33-4bd2-8ca7-dae3b2b3ef25",
             "note": "Benzersiz slayt başlıkları, alternatif metin, okuma sırası, kontrast; bilgiyi yalnız renkle vermemek."},
    "pdf": {"title": "W3C — WCAG 2.2 PDF Teknikleri", "url": "https://www.w3.org/WAI/WCAG22/Techniques/#pdf",
            "note": "PDF'te alternatif metin, okuma sırası ve başlık etiketleri."},
    "ga4bq": {"title": "GA4 — BigQuery dışa aktarımı", "url": "https://support.google.com/analytics/answer/9358801?hl=tr",
              "note": "Günlük ve akış dışa aktarımı, sınırlar ve maliyet."},
    "gscbq": {"title": "Search Console — Toplu veri dışa aktarımı", "url": "https://support.google.com/webmasters/answer/12918484?hl=tr",
              "note": "Search Console verisinin BigQuery'ye günlük aktarımı."},
    "gscperf": {"title": "Search Console — Performans raporu", "url": "https://support.google.com/webmasters/answer/7576553?hl=tr",
                "note": "Sorgu, sayfa, tıklama, gösterim ve konum ölçümlerinin tanımı."},
    "ga4keep": {"title": "GA4 — Veri saklama", "url": "https://support.google.com/analytics/answer/7667196?hl=tr",
                "note": "2 / 14 ay seçenekleri; saklama süresinin keşif ve huni raporlarına etkisi."},
    "ga4attr": {"title": "GA4 — İlişkilendirmeye başlarken", "url": "https://support.google.com/analytics/answer/10596866",
                "note": "İlişkilendirme modelleri ve dönüşüm pencerelerinin metrik tanımına etkisi."},
    "ga4ecom": {"title": "GA4 e-ticaret ölçümü", "url": "https://developers.google.com/analytics/devguides/collection/ga4/ecommerce",
                "note": "view_item … purchase olayları, items dizisi, item_id, currency ve transaction_id kuralları."},
    "looker": {"title": "Looker Studio — Veri tazeliğini yönetme", "url": "https://docs.cloud.google.com/looker/docs/studio/manage-data-freshness",
               "note": "Bağlayıcılara göre önbellek ve yenileme süreleri; verinin ne zaman oturduğunu gösterir."},
    "ahrefs": {"title": "Ahrefs MCP — Giriş", "url": "https://docs.ahrefs.com/mcp/docs/introduction.md",
               "note": "Ahrefs MCP adresi, kimlik doğrulama ve birim kullanımı."},
    "semrush": {"title": "Semrush MCP", "url": "https://developer.semrush.com/api/introduction/semrush-mcp",
                "note": "Semrush MCP adresi, OAuth / API anahtarı ve API birimleri."},
    "simweb": {"title": "Similarweb — Claude MCP entegrasyonu", "url": "https://developers.similarweb.com/docs/claude-mcp-integration.md",
               "note": "Rakip trafik tahminleri için Similarweb MCP bağlantısı."},
    "tcmb": {"title": "TCMB — Günlük gösterge niteliğindeki döviz kurları", "url": "https://www.tcmb.gov.tr/kurlar/today.xml",
             "note": "Dövizli satışları TL'ye çevirirken kur kaynağı."},
    "kvkk": {"title": "KVKK Rehberleri", "url": "https://www.kvkk.gov.tr/Icerik/2030/rehberler",
             "note": "Kişisel veri güvenliği ve aydınlatma rehberleri; raporlarda yalnız toplu sayı kullanmanın dayanağı."},
    "hubspot": {"title": "HubSpot — Understanding the CRM APIs", "url": "https://developers.hubspot.com/docs/api-reference/latest/crm/understanding-the-crm",
                "note": "Kişi, şirket ve fırsat nesneleri; kazanılan / kaybedilen fırsat alanları."},
    "ccbest": {"title": "Claude Code — En iyi uygulamalar", "url": "https://docs.claude.com/en/docs/claude-code/best-practices",
               "note": "Ajana adım adım iş ve kontrol noktası vermek."},
    "ccperm": {"title": "Claude Code — İzinleri yapılandırma", "url": "https://docs.claude.com/en/docs/claude-code/permissions",
               "note": "Rapor oturumunu yalnız okuma izniyle sınırlamak."},
    "li_rev": {"title": "LinkedIn — Revenue Attribution Report", "url": "https://business.linkedin.com/marketing-solutions/revenue-attribution-report",
               "note": "CRM bağlanarak gelir ve pipeline raporu."},
}
r = lambda *k: [RES[x] for x in k]


def O(value, label, explanation, scenario, example, rd=""):
    o = {"value": value, "label": label, "explanation": explanation, "scenario": scenario, "example": example}
    if rd:
        o["ruleDetail"] = rd
    return o


def F(fid, label, en, typ, explanation, scenario, example, rule, agents, **kw):
    f = {"id": fid, "label": label, "en": en, "type": typ, "explanation": explanation, "scenario": scenario,
         "example": example, "rule": rule, "agents": agents}
    f.update(kw)
    return f


def G(purpose, criteria, pitfalls, resources):
    return {"purpose": purpose, "criteria": criteria, "pitfalls": pitfalls, "resources": resources}


def slug(t):
    t = t.replace("İ", "i").replace("I", "ı").lower().translate(str.maketrans("çğıöşüâîû", "cgiosuaiu"))
    return re.sub(r"[^a-z0-9]+", "_", t).strip("_")[:48]


# Bölüm adı değişen slaytlar: kayıtlı seçim korunsun diye değer eski addan kalır, eski ad örnekte durur (seçenek araması bulur).
# 2026-12-17: Kararlar › public "Herkese Açık Site" → "Site İçerik Standartları" (docs/v26/kararlar_menu_ekle.py).
ESKI_AD = {"Site İçerik Standartları": ("herkese_acik_site", "Herkese Açık Site")}

SECTIONS, FIELDS = [], {}


def SEC(sid, name, en, icon, desc, nav_group, guide, fields):
    SECTIONS.append({"id": sid, "name": name, "en": en, "icon": icon, "desc": desc, "navGroup": nav_group, "guide": guide})
    FIELDS[sid] = fields


DOCSEL = lambda d: [{"field": "rp_docs", "in": [d]}]

# =========================================================================================== 1. Kapsam & Standartlar
DOC_INFO = {
    "web": ("Web projesinin kapsamı, mimarisi, tasarımı, güvenliği, yayını ve teklifi; Kararlar menüsünün tamamından.", "Proje başında, teklif ya da kapsam toplantısında."),
    "marka": ("Markanın kim olduğu, ne sunduğu, kime ve nasıl konuştuğu; kurumsal kimlik renkleri, fontları ve logosuyla.", "Müşteri adayı, iş ortağı, basın ya da yeni çalışan için."),
    "kreatif": ("Logo, renk, tipografi, ızgara, fotoğraf ve kreatif kuralları; tasarımcı ve ajans için uygulama kılavuzu.", "Ajansla ya da yeni tasarımcıyla çalışmaya başlarken."),
    "urun": ("Ürün / hizmet başına değer önerisi, kitle, fiyat, kanıt ve sık sorular.", "Satış görüşmesi ve teklif öncesi."),
    "dijital": ("Ürüne göre hangi mecraların, hangi reklam türlerinin neden ve nasıl kullanılacağı (rapor değil, öneri sunumu).", "Pazarlama planı onayı ya da ajans brifinginde."),
    "seo": ("SEO ve yapay zekâ aramasında görünürlük kurulumu, hedef sorgular, teknik durum ve denetim bulguları.", "SEO çalışmasının başında ve çeyrek değerlendirmelerinde."),
    "icerik": ("İçerik stratejisi: konu kümeleri, formatlar, takvim, sorumlular ve ölçüm.", "İçerik ekibi ya da ajansla dönem planlarken."),
    "satis": ("Hedef müşteri, satış kanalları, pazar yerleri, satış operasyonu ve satış destek materyalleri.", "Satış ekibinin dönem başlangıcında."),
    "rakip": ("Rakip listesi, konumlandırma, fiyat, kanal, SEO ve reklam karşılaştırması; karşı aksiyonlar.", "Strateji toplantısında ya da rakip hamlesinden sonra."),
    "kurulum": ("Google, Meta, LinkedIn ve ölçüm kurulumunun durumu; eksik etiket ve bağlantılar.", "Kurulum bitince ve her büyük değişiklikte."),
    "aktivite": ("Kısa, orta ve uzun vadeli pazarlama ve satış aktiviteleri: ne zaman, kim, ne kadar bütçeyle.", "Dönem başında ve plan güncellemelerinde."),
    "aylik": ("Bir önceki ayın faaliyet raporu: hedefe göre sonuçlar, kanallar, ürünler, yapılanlar ve gelecek ay sözleri.", "Her ay, veri kesim gününden sonra."),
    "urunperf": ("Ürün bazında aylık akış: görüntülemeden sepete, talebe, satışa ve ciroya.", "Her ay ya da çeyrekte, ürün kararları öncesi."),
    "yatirimci": ("Problem, çözüm, pazar, iş modeli, büyüme, rekabet, ekip ve yatırım talebi.", "Yatırım görüşmesi ve yatırım sonrası bilgilendirme."),
}
doc_opts = []
for d in DOC_ORDER:
    x = DOCS[d]
    n = sum(1 for s in x["slaytlar"] if "kisim" not in s)
    e, sc = DOC_INFO[d]
    doc_opts.append(O(d, x["ad"], e + " Okuyucu: " + x["okuyucu"] + ".", sc,
                      f"{n} bölüm; sıklık: {x['siklik']}; gizlilik: {x['gizlilik']}."))

SEC("rp_scope", "Belgeler, Okuyucular ve Sorumlular", "Documents, Audiences & Owners", "▤",
    "Modülün hangi sunum, rapor ve planları üreteceğini, kimin hazırlayıp kimin onaylayacağını, belge dilini ve dışa dönük belgelerde gizlenecek bilgileri belirler",
    "Kapsam & Standartlar",
    G("Rapor menüsü Cortex'teki kararlardan ve seçtiğiniz araçların verisinden düzenli sunum, rapor ve planlar üretir. Belgelerin içeriği öteki menülerin kararlarından gelir; bu menüde yalnız hangi belgelerin, kim için, hangi kurallarla üretileceği seçilir. Menüyü yukarıdan aşağı sırayla doldurun: önce belgeler ve standartlar, sonra veri ve dönem, sonra belge ayarları, en sonda promptlar.",
      ["Her belgenin okuyucusu belli mi? Aynı içerik yönetim, müşteri ve yatırımcı için farklı ayrıntıda anlatılır.",
       "Hazırlayan ile onaylayan ayrı kişi mi? Dışa giden her belgede ikinci göz hatayı yakalar.",
       "Ciro, marj, bütçe ve müşteri adları dışa dönük belgede görünmeli mi?",
       "Belge hangi dilde ya da dillerde hazırlanacak?",
       "Dosya adı ve sürüm kuralı arşivde aramayı kolaylaştırıyor mu?"],
      ["Bütün belgeleri ilk ayda istemek: önce marka sunumu, aylık rapor ve aktivite planıyla başlamak daha sağlıklıdır.",
       "Müşteriye giden sunumda iç rakamları (marj, maliyet) unutmak.",
       "Sürüm numarası olmayan dosyaların e-postada çoğalması."],
      r("ccbest", "kvkk")),
    [F("rp_docs", "Üretilecek Belgeler", "Documents", "multiselect",
       "Modülün üreteceği belgeleri seçer. Her seçilen belge için Sunumlar ya da Raporlar & Planlar grubunda ayar bölümü açılır ve Promptlar bölümünde belge promptu üretilir. Belgelerin bölümleri ve dayandığı kararlar içerik haritasından gelir.",
       "Modülü kullanmaya başlarken; ihtiyaç değiştikçe belge eklenir ya da çıkarılır.",
       "Marka Sunumu + Aylık Faaliyet Raporu + Pazarlama ve Satış Aktivite Planı.",
       "Rapor modülü şu belgeleri üretir: {labels}.", ag("rapor", "yonetim"), options=doc_opts),
     F("rp_owner", "Rapor Sorumlusu", "Report Owner", "text",
       "Belgeleri hazırlayan, takvimi tutan ve verinin doğruluğundan sorumlu kişi ya da rol. Kişi adı yerine rol yazmak ekip değiştiğinde kararı geçerli tutar.",
       "Her projede; birden fazla kişi varsa ana sorumlu yazılır.",
       "Pazarlama müdürü (yedek: pazarlama veri analisti).",
       "Raporları hazırlayan ve takvimi tutan sorumlu: {value}.", ag("rapor")),
     F("rp_approval", "Belge Onayı", "Approval", "select",
       "Belgenin gönderilmeden önce kimden geçeceğini belirler. Onay kaydı Promptlar & Kayıt › Rapor Kaydı'nda tutulur.",
       "Dışa giden ya da yönetime sunulan her belgede.",
       "Hazırlayan pazarlama veri analisti, onaylayan pazarlama müdürü.",
       "Belge onayı: {label}.", ag("yonetim", "rapor"),
       options=[O("two_eyes", "Hazırlayan + onaylayan (4 göz) (önerilen)", "Belgeyi hazırlayan dışında bir kişi rakamları ve metni kontrol edip onaylar.", "Çoğu ekipte; dışa giden her belgede.", "Analist hazırlar, müdür onaylar.", "Onaylanmamış belge gönderilmez; onaylayan rakamları kaynağıyla karşılaştırır."),
                O("single", "Yalnız hazırlayan", "Belgeyi hazırlayan kendisi kontrol edip gönderir.", "Tek kişilik ekiplerde ya da yalnız iç kullanımda.", "Kurucu kendi aylık raporunu hazırlar.", "Gönderimden önce Claude'un eleştirel okuma adımı zorunludur."),
                O("mgmt_legal", "Yönetim + hukuk / finans onayı", "Yatırımcıya, kamuya ya da basına giden belgede yönetim onayına ek olarak finans ya da hukuk kontrolü.", "Yatırımcı sunumu, kamuya açık rakam içeren belge.", "Yatırımcı sunumu CFO ve hukuk onayından sonra gönderilir.", "Yatırımcıya ve kamuya giden belgede finansal rakamlar finans, iddialar hukuk onayından geçer.")]),
     F("rp_language", "Belge Dili", "Document Language", "multiselect",
       "Belgelerin hazırlanacağı dili ya da dilleri seçer. İki dil seçilirse her belge iki ayrı dosya olarak üretilir; terimler Ortak Bilgiler › Okunuş ve Kısaltma Listesi'ne uyar.",
       "Yabancı müşteri ya da yatırımcı varsa İngilizce eklenir.",
       "Türkçe; yatırımcı sunumu ayrıca İngilizce.",
       "Belgeler şu dillerde hazırlanır: {labels}.", ag("konusma"),
       options=[O("tr", "Türkçe", "Bütün belgeler Türkçe.", "Yurt içi okuyucu için.", "Aylık rapor Türkçe."),
                O("en", "İngilizce", "Belgeler İngilizce de üretilir; rakam biçimi okuyucunun diline göre.", "Yabancı yatırımcı, müşteri ya da iş ortağı varsa.", "Yatırımcı sunumunun İngilizce sürümü.")]),
     F("rp_privacy", "Dışa Dönük Belgelerde Gizlenecek Bilgiler", "Confidential Information", "multiselect",
       "Müşteriye, iş ortağına, basına ya da kamuya giden belgelerde gösterilmeyecek bilgileri seçer. İç belgelerde (aylık rapor, aktivite planı) bu bilgiler görünür; yatırımcı sunumunda yalnız onaylanan rakamlar kullanılır.",
       "Dışa dönük belge üretilecekse.",
       "Ciro ve marj + reklam bütçesi + izinsiz müşteri adları gizli.",
       "Dışa dönük belgelerde şu bilgiler gösterilmez (yerine oran, aralık ya da “gizli” yazılır): {labels}.", ag("kvkk", "yonetim"),
       options=[O("revenue", "Ciro, kâr ve marj", "Mutlak ciro ve marj rakamları; yerine büyüme oranı verilir.", "Müşteri ve basın belgelerinde.", "“Ciro +%31” yazılır, tutar yazılmaz."),
                O("budget", "Reklam bütçesi ve maliyetler", "Kanal bütçeleri, tıklama ve edinme maliyetleri.", "Rakibin eline geçebilecek belgelerde.", "Bütçe tablosu yerine kanal payı yüzdesi."),
                O("customers", "İzinsiz müşteri adları ve logoları", "Yalnız yazılı izin alınmış referanslar gösterilir (Ortak Bilgiler › Referanslar).", "Her dışa dönük belgede.", "Logo duvarında yalnız izinli müşteriler."),
                O("pipeline", "Satış hunisi ve teklif rakamları", "Açık teklif, fırsat ve kazanma oranı rakamları.", "Müşteri ve iş ortağı belgelerinde.", "Huni grafiği yalnız iç rapora girer."),
                O("people", "Çalışan adları ve iletişim bilgileri", "Ekip sayfasında yalnız izin veren kişiler; kişisel telefon ve e-posta yok.", "Kamuya açık belgelerde.", "Ekip sayfasında unvanlar, adlar izinle."),
                O("investor", "Yatırım, değerleme ve ortaklık bilgileri", "Değerleme, hisse yapısı ve yatırım koşulları yalnız yatırımcı sunumuna girer.", "Yatırım süreci gizliyse.", "Marka sunumunda yatırım bilgisi yok.")]),
     F("rp_filename", "Dosya Adı ve Sürüm", "File Naming", "select",
       "Üretilen dosyaların adlandırma kuralı. Dönem YYYY-AA biçimindedir; her düzeltmede sürüm numarası artar.",
       "Belgeler arşivlenecek ve paylaşılacaksa.",
       "marka-aylik-faaliyet-raporu-2026-11-v2.pptx",
       "Dosya adları şu kurala uyar: {label}; her düzeltmede sürüm numarası bir artar, eski sürüm silinmez.", ag("rapor"),
       options=[O("brand_doc_period", "{marka}-{belge}-{dönem}-v{n} (önerilen)", "Marka, belge türü, dönem ve sürüm.", "Birden fazla marka ya da müşteri için rapor üretiliyorsa.", "ornek-marka-aylik-faaliyet-raporu-2026-11-v1.pdf"),
                O("period_doc", "{dönem}-{belge}-v{n}", "Dönemle başlayan ad; klasörde tarih sırasına dizilir.", "Tek markalı iç arşivde.", "2026-11-aylik-faaliyet-raporu-v1.pdf"),
                O("doc_version", "{belge}-v{n}", "Dönemsiz ad; dönemi olmayan sunumlar için.", "Yalnız marka ya da yatırımcı sunumu üretiliyorsa.", "marka-sunumu-v3.pptx")])])

SEC("rp_identity", "Kurumsal Kimlik Uygulaması", "Brand Identity Application", "◐",
    "Belgelerin markanın renk kodları, fontları ve logosuyla nasıl hazırlanacağını, kimlik eksikken ne olacağını, kontrast ve grafik renk kurallarını belirler",
    "Kapsam & Standartlar",
    G("Belgeler markanın kendi kurumsal kimliğiyle hazırlanır: renk kodları, başlık ve metin fontu, logo ve kullanım kuralları Ortak Bilgiler › Marka Görünümü, Kurumsal Kimlik ve Kreatif Tasarım kararlarından birebir alınır; model renk ya da font seçmez. Bu bölüm kimliğin belgelere nasıl uygulanacağını ve eksik kimlikte ne olacağını belirler. Kimlik değerlerinin kendisi burada değil, kendi menülerinde girilir.",
      ["Ana renk, başlık fontu, metin fontu ve logo girildi mi? Dışa dönük belgeler bunlar olmadan üretilmez.",
       "Durum renkleri (başarı, uyarı, hata, bilgi) tanımlı mı? Raporlardaki “hedefte / riskli” etiketleri bu renklerle gösterilir.",
       "Metin ile zemin rengi kontrastı yeterli mi? Marka rengi açık bir tonsa üzerine beyaz metin okunmaz.",
       "Sunum PowerPoint'te açılacaksa fontlar gömülebiliyor mu? Gömülemiyorsa ofis yedek fontu kullanılır.",
       "Hazır bir sunum şablonu dosyası varsa bağlantısı girildi mi?"],
      ["Marka rengini her yerde zemin olarak kullanıp metni okunmaz hâle getirmek.",
       "Grafik serilerini rastgele renklendirip aynı metriği her belgede başka renkte göstermek.",
       "Durumu yalnız renkle anlatmak: renk körü okuyucu için yanına yazı gerekir."],
      r("wcag", "webaim", "pptx", "pdf")),
    [F("rp_id_level", "Kimlik Zorunluluğu", "Identity Requirement", "select",
       "Kurumsal kimlik değerleri (ana renk, başlık ve metin fontu, logo) eksikken belgenin üretilip üretilmeyeceğini belirler. Eksikler Promptlar & Kayıt bölümündeki hazırlık tablosunda karar bağlantısıyla listelenir.",
       "Her projede.",
       "Marka sunumu kimlik eksikken üretilmez; aylık rapor nötr görünümle üretilir ve kapakta uyarı taşır.",
       "Kurumsal kimlik zorunluluğu: {label}.", ag("kimlik", "marka"),
       options=[O("outward", "Dışa dönük belgelerde zorunlu, iç belgelerde uyarı (önerilen)", "Marka sunumu, web projesi, kreatif kılavuz, ürün tanıtımı, dijital pazarlama ve yatırımcı sunumu kimlik eksikken üretilmez; iç belgeler nötr yedek görünümle ve kapakta “kurumsal kimlik eksik” notuyla üretilir.", "Çoğu projede.", "Aylık rapor gri tonlarla, kapakta uyarıyla.", "Dışa dönük belgede ana renk, başlık fontu, metin fontu ya da logo boşsa belge üretilmez ve eksikler listelenir; iç belgede nötr yedek görünüm kullanılır ve kapağa “kurumsal kimlik eksik” yazılır."),
                O("all", "Bütün belgelerde zorunlu", "Kimlik eksikken hiçbir belge üretilmez.", "Kurumsal kimliği oturmuş, iç raporları da yönetim kuruluna giden şirketlerde.", "Aylık rapor da kimlik tamamlanmadan üretilmez.", "Kimlik değerlerinden biri boşsa hiçbir belge üretilmez; eksikler listelenir."),
                O("warn", "Hiçbirinde durdurma, yalnız uyar", "Belgeler her durumda üretilir; eksik kimlik değerinin yerine [KİMLİK EKSİK] yazılır.", "Kimlik henüz tasarlanmıyorsa, taslak aşamasında.", "Taslak marka sunumu nötr renklerle.", "Kimlik eksikse belge nötr yedek görünümle üretilir, eksik değerin yerine [KİMLİK EKSİK: karar adı] yazılır.")]),
     F("rp_id_contrast", "Kontrast Kuralı", "Contrast Rule", "select",
       "Metin ile zemin rengi arasındaki en düşük kontrast oranı. Kuralı tutmayan renk çifti kullanılmaz; prompt Claude'dan tutmayan çiftleri raporun sonunda listelemesini ister.",
       "Her projede; kamu ve erişilebilirlik yükümlülüğü olan kurumlarda AAA.",
       "Beyaz metin #F5A623 zeminde 2,1:1 — kullanılmaz, koyu metin seçilir.",
       "Metin ile zemin kontrastı: {label}; tutmayan renk çifti kullanılmaz ve belgenin sonunda bildirilir.", ag("kimlik"),
       options=[O("aa", "WCAG AA — 4,5:1, büyük başlıkta 3:1 (önerilen)", "Web ve belge erişilebilirliğinde yaygın en düşük düzey.", "Çoğu projede.", "Gövde metni 4,5:1, 24 pt başlık 3:1."),
                O("aaa", "WCAG AAA — 7:1, büyük başlıkta 4,5:1", "Daha yüksek okunabilirlik; renk seçimini daraltır.", "Kamu, sağlık, eğitim ya da yaşlı okuyucu kitlesinde.", "Gövde metni 7:1.")]),
     F("rp_id_chart", "Grafik Renk Sırası", "Chart Colors", "select",
       "Grafik serilerinin hangi marka renkleriyle ve hangi sırayla boyanacağını belirler. Aynı metrik bütün belgelerde aynı renkte gösterilir; durum renkleri yalnız durum için kullanılır.",
       "Grafik içeren her belgede.",
       "Ciro ana renk, sipariş ikincil renk, reklam harcaması vurgu rengi — her ay aynı.",
       "Grafik renkleri: {label}. Aynı metrik bütün belgelerde aynı renkte gösterilir; başarı / uyarı / hata renkleri yalnız durum için kullanılır.", ag("bi", "kimlik"),
       options=[O("brand_seq", "Ana → İkincil → Vurgu → palet tonları (önerilen)", "İlk seri ana renk, sonra ikincil ve vurgu, sonra Renk Ton Skalası'nın tonları.", "Çoğu markada.", "3 kanallı grafik: ana, ikincil, vurgu."),
                O("mono", "Ana rengin tonları", "Bütün seriler ana rengin açık-koyu tonları; tek renkli, sade görünüm.", "Marka tek renge dayanıyorsa ya da seriler sıralıysa (ay, yıl).", "12 ay trendi ana rengin tonlarıyla."),
                O("focus", "Nötr seriler + vurgu yalnız öne çıkan seride", "Bütün seriler nötr gri, anlatılan tek seri vurgu renginde.", "Yönetim sunumunda tek mesaj anlatılacaksa.", "Bütün kanallar gri, büyüyen kanal turuncu.")]),
     F("rp_id_cover", "Kapakta Yer Alacaklar", "Cover Elements", "multiselect",
       "Her belgenin kapak slaytında ya da sayfasında gösterilecek bilgileri seçer.",
       "Her projede.",
       "Logo + belge adı + dönem + gizlilik etiketi + sürüm.",
       "Belge kapağında şunlar yer alır: {labels}.", ag("sunum"),
       options=[O("logo", "Logo", "Zemine uygun logo varyasyonu (Logo Dosyaları).", "Her belgede.", "Koyu zeminde açık logo."),
                O("title", "Belge adı", "Belgenin türü ve varsa alt başlığı.", "Her belgede.", "Aylık Faaliyet Raporu"),
                O("period", "Dönem", "Raporlanan dönem ya da sunum tarihi.", "Dönemli belgelerde.", "Kasım 2026"),
                O("privacy", "Gizlilik etiketi", "İç kullanım / müşteriye özel / yatırımcıya özel / kamuya açık.", "Dışa dönük ve gizli belgelerde.", "YATIRIMCIYA ÖZEL — dağıtılamaz"),
                O("author", "Hazırlayan ve onaylayan", "Rapor sorumlusu ve onaylayanın unvanı.", "Onaylı belgelerde.", "Hazırlayan: Pazarlama · Onay: Genel Müdür"),
                O("version", "Sürüm ve tarih", "Sürüm numarası ve hazırlanma tarihi.", "Birden çok sürümü dolaşan belgelerde.", "v2 · 05.12.2026")]),
     F("rp_id_template", "Sunum Şablonu Dosyası", "Template File", "url",
       "Markanın hazır sunum şablonu varsa (PowerPoint .potx / Google Slides) bağlantısı. Girilirse belgeler bu şablonun ana slaytları üzerine kurulur; renk ve font yine kimlik kararlarından denetlenir.",
       "Kurumsal şablon dosyası varsa.",
       "https://docs.google.com/presentation/d/…",
       "Belgeler şu şablonun ana slaytları üzerine kurulur: {value}. Şablonla kimlik kararları çelişirse kimlik kararları geçerlidir.", ag("sunum", "kimlik"))])

# =========================================================================================== 2. Veri & Dönem
SEC("rp_data", "Veri Kaynakları ve Erişim", "Data Sources & Access", "⇄",
    "Raporların sayılarının hangi araçtan, hangi yolla (MCP, toplayıcı, BigQuery, dosya) ve hangi kurallarla okunacağını belirler; araç seçimleri yeniden sorulmaz",
    "Veri & Dönem",
    G("Raporlar Cortex'te zaten seçtiğiniz araçları kullanır: Analitik, Google, Meta, SEO Araçları, reklam kanalları, e-posta ve CRM kararları burada yeniden sorulmaz. Bu bölüm yalnız verinin hangi yolla okunacağını ve hangi kaynağın tek doğru kaynak sayılacağını belirler. Promptlar bölümündeki hazırlık tablosu seçili her aracın erişim yolunu ve eksik bağlantıyı gösterir.",
      ["Her metriğin tek bir doğru kaynağı var mı? Ciro sipariş sisteminden, organik trafik Search Console ve GA4'ten, sıralama SEO aracından gelir.",
       "Resmî MCP'si olmayan araçlar (Search Console, Meta Ads, LinkedIn Ads, İşletme Profili, Merchant Center, pazar yerleri) için yol seçildi mi?",
       "Claude'un erişimi yalnız okuma mı? Rapor oturumunda veri değiştiren araç izni verilmez.",
       "Ücretli API birimleri (Ahrefs, Semrush, Similarweb) için sınır ya da onay kuralı var mı?",
       "Çekilen ham veri bir sonraki ay karşılaştırma için saklanıyor mu?"],
      ["Aynı metriği iki araçtan alıp iki farklı rakam göstermek.",
       "SEO araçlarının trafik tahminini ölçülmüş trafik gibi sunmak.",
       "Her ay geçmiş ayları yeniden sorgulayıp birim harcamak ve rakamın değişmesine şaşırmak (GA4 verisi sonradan oturur)."],
      r("ga4bq", "gscbq", "ahrefs", "semrush", "ccperm", "kvkk")),
    [F("rp_access", "Erişim Yolu Önceliği", "Access Path Priority", "select",
       "Bir aracın verisine hangi sırayla ulaşılacağını belirler. Promptlar seçili her araç için bu sırayla ilk uygun yolu yazar; hiçbiri yoksa veriyi [VERİ YOK] olarak işaretler.",
       "Her projede.",
       "GA4 → Google Analytics MCP; Search Console → BigQuery toplu aktarım; Meta Ads → Windsor.ai.",
       "Veriye erişim yolu önceliği: {label}. Erişim yalnız okuma iznidir; anahtar ve jeton prompta yazılmaz.", ag("veri", "olcum"),
       options=[O("mcp_first", "Resmî MCP → toplayıcı → BigQuery → dosya → elle (önerilen)", "Aracın resmî MCP sunucusu varsa o; yoksa toplayıcı MCP (Windsor.ai, Supermetrics, Funnel); yoksa BigQuery aktarımı; yoksa dışa aktarılan dosya; en son elle giriş.", "Çoğu projede.", "GA4 ve Google Ads MCP'den, Search Console BigQuery'den, pazar yeri panel dosyasından.", "Her araç için sırayla resmî MCP, toplayıcı MCP, BigQuery aktarımı, dışa aktarılan dosya ve elle giriş denenir; ilk uygun yol kullanılır ve raporda belirtilir."),
                O("aggregator_first", "Toplayıcı önce (tek bağlantı)", "Bütün reklam ve analitik verisi tek toplayıcıdan; yalnız toplayıcının desteklemediği araçlar için başka yol.", "Çok kanallı reklam hesabı yöneten ajans ve ekiplerde.", "Windsor.ai'den GA4, Google Ads, Meta Ads, LinkedIn Ads.", "Önce toplayıcı MCP kullanılır; desteklemediği araçta resmî MCP, BigQuery ve dosya yolu denenir."),
                O("files_only", "Yalnız dışa aktarılan dosyalar", "Claude araçlara bağlanmaz; ekip her ay CSV / XLSX dosyalarını klasöre koyar.", "Araç bağlantısına izin verilmeyen kurumlarda.", "raporlar/2026-11/veri/ga4.csv, ads.csv …", "Claude hiçbir araca bağlanmaz; yalnız dönem klasöründeki dışa aktarılmış dosyaları okur, eksik dosyayı listeler.")]),
     F("rp_aggregator", "Toplayıcı Bağlantı", "Data Aggregator", "select",
       "Resmî MCP'si olmayan reklam ve analitik araçlarının verisini tek yerden sağlayan toplayıcı. Cortex MCP kataloğunda Windsor.ai, Supermetrics ve Funnel'ın MCP sunucusu vardır; abonelik ve bağlantılar toplayıcıda kurulur.",
       "Meta Ads, LinkedIn Ads, TikTok Ads ya da birden çok reklam hesabı raporlanacaksa.",
       "Windsor.ai: Meta Ads, LinkedIn Ads ve Search Console bağlı.",
       "Toplayıcı bağlantı: {label}.", ag("veri", "bi"),
       options=[O("none", "Toplayıcı yok", "Yalnız resmî MCP, BigQuery ve dosya yolları kullanılır.", "Raporlanacak reklam kanalı yalnız Google Ads ise.", "Meta Ads verisi aylık CSV ile."),
                O("windsor", "Windsor.ai", "Çok sayıda pazarlama kaynağını tek MCP'den okutan toplayıcı.", "Küçük ve orta ekiplerde, çok kanallı reklamda.", "Meta, LinkedIn, TikTok Ads tek bağlantıdan."),
                O("supermetrics", "Supermetrics", "Pazarlama verisini MCP ve hedef depolara (BigQuery, Sheets) aktaran toplayıcı.", "Looker Studio / BigQuery kullanan ekiplerde.", "Reklam verisi Supermetrics'ten BigQuery'ye, oradan rapora."),
                O("funnel", "Funnel", "Pazarlama verisini toplayıp normalleştiren veri platformu (MCP sunucusu var).", "Çok markalı, büyük reklam bütçeli yapılarda.", "Bütün reklam harcaması tek para biriminde.")]),
     F("rp_gsc_path", "Search Console Verisi", "Search Console Data", "select",
       "Search Console'un resmî MCP sunucusu yoktur; organik arama verisinin rapora hangi yolla geleceğini belirler.",
       "Organik arama raporlanacaksa.",
       "Search Console toplu aktarımı BigQuery'ye; Claude BigQuery MCP ile sorgular.",
       "Search Console verisi şu yolla okunur: {label}.", ag("seo", "veri"),
       options=[O("bigquery", "BigQuery toplu aktarım (önerilen)", "Search Console verisi her gün BigQuery'ye aktarılır; Claude BigQuery MCP ile sorgular. Aktarım kurulduğu günden itibaren veri biriktirir.", "Organik trafiği önemli her projede.", "searchconsole.searchdata_url_impression tablosu.", "Search Console verisi BigQuery toplu aktarım tablolarından okunur; aktarım başlamadan önceki aylar için arayüzden dışa aktarılan dosya kullanılır."),
                O("aggregator", "Toplayıcı MCP", "Search Console toplayıcı üzerinden okunur.", "Toplayıcı zaten kullanılıyorsa.", "Windsor.ai Search Console bağlayıcısı."),
                O("csv", "Aylık dışa aktarım dosyası", "Performans raporu her ay dışa aktarılıp dönem klasörüne konur (arayüz en çok 1.000 satır verir).", "Küçük sitelerde, aktarım kurulamıyorsa.", "raporlar/2026-11/veri/search-console.csv")]),
     F("rp_ads_path", "MCP'si Olmayan Reklam ve Pazar Yeri Verisi", "Non-MCP Ad & Marketplace Data", "select",
       "Meta Ads, LinkedIn Ads, Merchant Center, İşletme Profili ve pazar yeri panellerinin verisinin rapora hangi yolla geleceğini belirler.",
       "Bu kanallardan biri raporlanacaksa.",
       "Meta ve LinkedIn Ads toplayıcıdan, pazar yeri satışları panel dosyasından.",
       "Resmî MCP'si olmayan reklam ve pazar yeri verisi şu yolla okunur: {label}.", ag("medya", "veri"),
       options=[O("aggregator", "Toplayıcı MCP (önerilen)", "Toplayıcının desteklediği platformlar ondan, desteklemeyenler dosyadan.", "Toplayıcı seçildiyse.", "Meta Ads Windsor.ai'den."),
                O("csv", "Aylık dışa aktarım dosyası", "Her platformun raporu dönem klasörüne CSV / XLSX olarak konur.", "Toplayıcı yoksa.", "raporlar/2026-11/veri/meta-ads.csv"),
                O("manual", "Elle özet giriş", "Sorumlu kişi platform panelinden özet rakamları bir tabloya yazar.", "Kanal küçükse ve birkaç rakam yetiyorsa.", "Pazar yeri: sipariş, ciro, iade — elle.")]),
     F("rp_sales_source", "Satış ve Ciro Kaynağı", "Sales Source of Truth", "select",
       "Satış adedi, ciro ve iadenin tek doğru kaynağı. GA4'ün satın alma verisi reklam engelleyici, rıza ve iadeler yüzünden gerçek satıştan farklıdır; fark yüzde olarak raporda gösterilir.",
       "Satış ve ciro raporlanacaksa.",
       "Ciro e-ticaret altyapısının sipariş kayıtlarından; GA4 farkı %7.",
       "Satış ve ciroda tek doğru kaynak: {label}. GA4 satın alma verisiyle fark yüzde olarak raporlanır.", ag("roi", "kalite"),
       options=[O("shop", "E-ticaret altyapısının siparişleri", "Sitedeki sipariş kayıtları (iade ve iptal düşülmüş).", "Satış sitede oluyorsa.", "Shopify / WooCommerce / özel altyapı sipariş tablosu."),
                O("erp", "Muhasebe / ERP", "Faturalanmış satış; bütün kanalları kapsar.", "Satış birden çok kanaldan geliyorsa ya da hizmet satılıyorsa.", "e-Fatura kayıtları."),
                O("crm", "CRM'de kazanılan fırsatlar", "Hizmet ve B2B satışta kazanılan teklifler.", "Satış teklif ve görüşmeyle kapanıyorsa.", "HubSpot'ta “Kazanıldı” aşamasındaki fırsatlar."),
                O("mixed", "Kanal başına kendi kaynağı", "Site siparişleri altyapıdan, pazar yeri satışları panelden, B2B satışlar CRM'den; toplam ayrıca muhasebeyle karşılaştırılır.", "Çok kanallı satışta.", "Site + Trendyol + bayi satışları ayrı satırlarda.")]),
     F("rp_cost", "Ücretli Sorgu Kuralı", "Paid Query Rule", "select",
       "Ahrefs, Semrush, Similarweb gibi birimle ücretlendirilen araçların rapor sırasında nasıl kullanılacağını belirler.",
       "Ücretli API birimi olan araç seçildiyse.",
       "Rakip analizi 1.200 Semrush birimi tutacak — onay istenir.",
       "Ücretli sorgu kuralı: {label}.", ag("veri", "rapor"),
       options=[O("ask", "Tahmini birimi bildir, onay al (önerilen)", "Claude sorgudan önce tahmini birim / maliyeti yazar ve onay bekler.", "Çoğu projede.", "“Bu ay rakip analizi ≈ 900 birim; onaylıyor musunuz?”", "Ücretli API sorgusundan önce tahmini birim ya da maliyet yazılır ve onay beklenir."),
                O("cap", "Aylık sınır içinde onaysız", "Belirlenen aylık birim sınırı aşılmadıkça onay istenmez; sınır raporda yazılır.", "Düzenli ve tahmin edilebilir sorgularda.", "Aylık 5.000 Ahrefs birimi.", "Aylık birim sınırı içinde onay istenmez; sınıra yaklaşınca durulur ve bildirilir."),
                O("free_only", "Ücretli sorgu yok", "Yalnız ölçülmüş kaynaklar (GA4, Search Console, reklam hesapları) ve dosyalar; tahmin araçları kullanılmaz.", "Bütçe yoksa.", "Rakip trafiği bölümü [VERİ YOK].", "Ücretli API sorgusu yapılmaz; ilgili bölümler [VERİ YOK] olarak işaretlenir.")]),
     F("rp_raw_store", "Ham Veri Kaydı", "Raw Data Archive", "select",
       "Her dönem çekilen verinin nerede saklanacağını belirler. Karşılaştırma bu kayıttan yapılır; araçlar geçmiş aylar için yeniden sorgulanmaz.",
       "Her projede.",
       "raporlar/2026-11/veri/ga4.json, ads.json, search-console.csv",
       "Her dönemin ham verisi şurada saklanır: {label}. Karşılaştırma bu kayıttan yapılır; verinin çekildiği tarih dosyaya yazılır.", ag("kalite", "kvkk"),
       options=[O("project_folder", "Proje klasörü: raporlar/YYYY-AA/veri/ (önerilen)", "Proje dosyasının yanındaki klasörde, ay başına alt klasör.", "Claude Code ile çalışılıyorsa.", "raporlar/2026-11/veri/"),
                O("drive", "Google Drive klasörü", "Ekip paylaşımlı Drive klasöründe ay başına alt klasör.", "claude.ai ve bağlayıcılarla çalışılıyorsa.", "Drive › Raporlar › 2026-11"),
                O("bigquery", "BigQuery tablosu", "Aylık özetler BigQuery'de dönem sütunlu tabloda.", "Veri ekibi ve BigQuery varsa.", "rapor.aylik_ozet (donem, metrik, kaynak, deger)")])])

SEC("rp_period", "Dönem, Takvim ve Karşılaştırma", "Period, Calendar & Comparison", "◷",
    "Raporlanan dönemi, verinin kesildiği ve raporun teslim edildiği günü, karşılaştırmaları, para / KDV / kur kuralını ve aktivite planının vadelerini belirler",
    "Veri & Dönem",
    G("Aylık rapor bir önceki takvim ayını anlatır. Reklam ve analitik verisi birkaç gün içinde oturduğu için rapor ay biter bitmez değil, veri kesim gününden sonra hazırlanır. Bu bölüm her raporun aynı kurallarla, karşılaştırılabilir biçimde hazırlanmasını sağlar.",
      ["Veri kesim günü verinin oturmasına yetiyor mu? GA4 ve reklam dönüşümleri ilk günlerde değişebilir.",
       "Teslim günü onay akışına zaman bırakıyor mu?",
       "Her rakam önceki ay, geçen yılın aynı ayı ve hedefle karşılaştırılıyor mu?",
       "Ciro KDV dahil mi hariç mi; dövizli satışlar hangi kurla çevriliyor?",
       "Aktivite planının kısa, orta ve uzun vadesi ekibin planlama döngüsüyle uyumlu mu?"],
      ["Ayın 1'inde rapor hazırlayıp sonra rakamların değiştiğini görmek.",
       "Bir ay KDV dahil, öteki ay hariç rakam vermek.",
       "Geçen yılın aynı ayıyla karşılaştırmayı unutup mevsimselliği büyüme sanmak."],
      r("ga4keep", "ga4attr", "looker", "tcmb")),
    [F("rp_cutoff", "Veri Kesim Günü", "Data Cutoff Day", "select",
       "Bir önceki ayın verisinin çekileceği gün. Bu günden sonra değişen rakam o ayın raporuna girmez; bir sonraki raporda düzeltme notu olarak yazılır.",
       "Aylık rapor üretilecekse.",
       "Kasım raporunun verisi 3 Aralık'ta (3. iş günü) çekilir.",
       "Aylık raporun verisi {label} çekilir; bu tarihten sonra değişen rakamlar bir sonraki raporda düzeltme notu olur.", ag("veri", "rapor"),
       options=[O("wd1", "Ayın 1. iş günü", "En hızlı; dönüşüm gecikmeleri yüzünden rakamlar biraz eksik kalabilir.", "Hız önemliyse ve dönüşümler anlık oluyorsa.", "1 Aralık."),
                O("wd3", "Ayın 3. iş günü (önerilen)", "Reklam ve analitik dönüşümlerinin büyük kısmı oturur.", "Çoğu projede.", "3 Aralık."),
                O("wd5", "Ayın 5. iş günü", "Uzun dönüşüm penceresi, iadeler ve fatura kesimi için.", "B2B, hizmet ya da iadesi yüksek e-ticarette.", "5 Aralık.")]),
     F("rp_delivery", "Teslim Günü", "Delivery Day", "select",
       "Aylık raporun onaylanmış olarak teslim edileceği gün. Yapılacaklar'da aylık görev bu güne göre hatırlatılır.",
       "Aylık rapor üretilecekse.",
       "Kasım raporu 7 Aralık'ta yönetime gönderilir.",
       "Aylık rapor her ayın {label} onaylanmış olarak teslim edilir.", ag("rapor", "yonetim"),
       options=[O("wd3", "3. iş günü", "Kesim günüyle aynı ya da hemen sonrası; hızlı ama onaya az zaman kalır.", "Kesim 1. iş günüyse.", "3 Aralık."),
                O("wd5", "5. iş günü (önerilen)", "Kesimden sonra iki iş günü hazırlık ve onay.", "Çoğu projede.", "5 Aralık."),
                O("wd7", "7. iş günü", "Uzun onay akışı ya da çok kanallı veri için.", "Yönetim + finans onayı varsa.", "9 Aralık."),
                O("wd10", "10. iş günü", "Muhasebe kapanışını bekleyen raporlar.", "Ciro muhasebe / ERP'den geliyorsa.", "12 Aralık.")]),
     F("rp_compare", "Karşılaştırmalar", "Comparisons", "multiselect",
       "Her rakamın neyle karşılaştırılacağını seçer. Hedefler Pazarlama ve Yıllık plan kararlarından gelir; hedef yoksa yalnız dönem karşılaştırması yapılır.",
       "Her dönemli raporda.",
       "Önceki ay + geçen yılın aynı ayı + hedef.",
       "Rakamlar şunlarla karşılaştırılır: {labels}.", ag("roi", "rapor"),
       options=[O("prev", "Önceki ay", "Kısa dönem değişim.", "Her ay.", "Kasım / Ekim: +%12,4"),
                O("yoy", "Geçen yılın aynı ayı", "Mevsimselliği ayıklar.", "En az 13 aylık veri varsa.", "Kasım 2026 / Kasım 2025: +%31"),
                O("ytd", "Yılbaşından bugüne", "Yıllık hedefe göre ilerleme.", "Yıllık hedef varsa.", "Ocak–Kasım: hedefin %88'i"),
                O("target", "Hedef", "Ay hedefi ve sapma; durum etiketi (hedefte / yakın / altında).", "Aylık hedef varsa.", "Talep hedefi 400, gerçekleşen 372 — yakın."),
                O("trend12", "Son 12 ay eğilimi", "Aylık seri grafik.", "Yönetim sunumunda.", "12 aylık ciro çizgisi.")]),
     F("rp_money", "Para, KDV ve Kur", "Currency, VAT & FX", "select",
       "Rakamların hangi para biriminde, KDV dahil mi hariç mi ve dövizli satışların hangi kurla gösterileceğini belirler. Para birimi biçimi Ortak Bilgiler'deki para birimi kararına uyar.",
       "Ciro, bütçe ya da maliyet raporlanacaksa.",
       "KDV hariç TL; dövizli satış ayın TCMB ortalama kuruyla.",
       "Parasal rakamlar: {label}.", ag("roi"),
       options=[O("net_try", "KDV hariç TL; döviz TCMB aylık ortalama kuruyla (önerilen)", "Satış ve maliyetler KDV hariç; dövizli kalemler ayın TCMB döviz alış ortalamasıyla TL'ye çevrilir.", "Çoğu projede.", "Ciro 1.284.000 ₺ (KDV hariç)."),
                O("gross_try", "KDV dahil TL", "Tahsilat tutarları; ekip KDV dahil düşünüyorsa.", "Perakende ve tüketici odaklı raporlarda.", "Ciro 1.540.800 ₺ (KDV dahil)."),
                O("multi", "Para birimi başına ayrı sütun", "TL ve döviz satışları ayrı gösterilir, toplam TL karşılığıyla.", "İhracat payı yüksekse.", "TL 900.000 · EUR 9.800 · toplam ≈ 1.250.000 ₺")]),
     F("rp_horizons", "Aktivite Planı Vadeleri", "Activity Plan Horizons", "select",
       "Pazarlama ve satış aktivite planının kısa, orta ve uzun vade aralıkları.",
       "Aktivite planı üretilecekse.",
       "Kısa 0–90 gün, orta 3–12 ay, uzun 1–3 yıl.",
       "Aktivite planının vadeleri: {label}.", ag("kampanya", "medya"), showIf=[{"field": "rp_docs", "in": ["aktivite"]}],
       options=[O("std", "Kısa 0–90 gün · orta 3–12 ay · uzun 1–3 yıl (önerilen)", "Çeyreklik iş, yıllık plan ve stratejik hedef ayrımı.", "Çoğu projede.", "Kısa: kampanyalar; orta: yıllık plan; uzun: yeni pazar."),
                O("fast", "Kısa 0–30 gün · orta 1–6 ay · uzun 6–18 ay", "Hızlı değişen pazarlar ve yeni kurulan markalar.", "Girişim ve lansman döneminde.", "Kısa: bu ayın işleri; uzun: 18 aylık büyüme.")])])

SEC("rp_products", "Ürün Listesi ve Kimlik Eşlemesi", "Product List & ID Mapping", "▦",
    "Raporlarda kullanılacak ana ürün listesini, ürün akışı kalıbını, ürünlerin araçlardaki kimliklerini ve rapor için kurulması gereken ölçümleri belirler",
    "Veri & Dönem",
    G("Ürün performans raporu ve ürün tanıtımı her ürünü araçlarda aynı kimlikle bulmalıdır: sitedeki ürün kodu, GA4 item_id, katalog kimliği, barkod, kampanya adı ve CRM değeri. Cortex'te üç ürün listesi vardır (Ortak Bilgiler, İçerik Planlama, Yıllık plan); raporlar biri ana liste seçilerek ondan beslenir. Eşleme tablosu olmadan ürün bazında görüntülemeden satışa akış kurulamaz.",
      ["Ana ürün listesi güncel mi? Satıştan kalkan ürün listede kalmamalı.",
       "Her ürünün GA4 item_id'si sitedeki ürün koduyla aynı mı?",
       "Reklam kampanyaları ya da ürün grupları ürünle eşleşecek biçimde adlandırılmış mı?",
       "Hizmet satışında CRM'de “ilgilenilen hizmet” alanı var mı?",
       "Raporun ihtiyaç duyduğu ölçümler (e-ticaret olayları, kaybedilen rakip) kurulu mu?"],
      ["Ürün adlarını araçlarda farklı yazıp (“Model A”, “A Model”) eşleşmeyi elle yapmak.",
       "GA4 e-ticaret olaylarında item_id göndermeyip yalnız ürün adıyla raporlamak.",
       "Hizmet raporunda talep ayı ile satış ayını karıştırmak (kohort yerine aynı ay)."],
      r("ga4ecom", "ga4bq", "hubspot")),
    [F("rp_prod_master", "Ana Ürün Listesi", "Master Product List", "select",
       "Raporların ürün sırasını ve adlarını aldığı liste. Öteki listeler bu listeyle eşleştirilir; listelerin kendisi değişmez.",
       "Ürün tanıtımı ya da ürün performans raporu üretilecekse.",
       "Ortak Bilgiler › Ürün / Hizmet Listesi.",
       "Raporlarda ana ürün listesi: {label}.", ag("urun", "kalite"),
       showIf=[{"field": "rp_docs", "in": ["urun", "urunperf", "dijital", "aylik", "yatirimci"]}],
       options=[O("oc_services", "Ortak Bilgiler › Ürün / Hizmet Listesi (önerilen)", "Bütün menülerin ortak kaynağı; site, satış ve pazarlama aynı adları kullanır.", "Çoğu projede.", "Ürün A, Ürün B, Hizmet D."),
                O("ip_products", "İçerik Planlama › ürün listesi", "İçerik ve kampanya planında kullanılan liste.", "Raporlar içerik planıyla birebir eşleşecekse.", "Kampanyalı ürünler."),
                O("vp_prod_list", "Yıllık plan › ürün listesi", "Öncelik ve marj bilgisi olan liste.", "Yıllık planla birlikte raporlanacaksa.", "Öncelikli 5 ürün.")]),
     F("rp_funnel", "Ürün Akışı Kalıbı", "Product Funnel Pattern", "select",
       "Ürün bazında aylık akışın hangi adımlarla ölçüleceğini belirler.",
       "Ürün performans raporu üretilecekse.",
       "E-ticaret: görüntüleme → sepet → ödeme → satın alma → iade.",
       "Ürün akışı kalıbı: {label}.", ag("roi", "olcum"), showIf=[{"field": "rp_docs", "in": ["urunperf"]}],
       options=[O("ecommerce", "E-ticaret", "GA4: view_item → add_to_cart → begin_checkout → purchase → refund; ciro sipariş sisteminden.", "Satış sitede oluyorsa.", "Ürün A: 18.400 görüntüleme → 1.120 sepet → 412 satış → 205.000 ₺.", "Akış GA4 e-ticaret olaylarıyla item_id bazında kurulur: view_item, add_to_cart, begin_checkout, purchase, refund; ciro satış kaynağından."),
                O("service", "Hizmet (talep → teklif → kazanılan)", "Hizmet sayfası görüntüleme → talep → nitelikli talep → teklif → kazanılan; talep ayına göre (kohort).", "Satış teklif ve görüşmeyle kapanıyorsa.", "Hizmet D: 2.100 görüntüleme → 64 talep → 21 teklif → 7 kazanılan.", "Akış sayfa görüntüleme, talep, nitelikli talep, teklif ve kazanılan adımlarıyla kurulur; satış talep ayına göre izlenir."),
                O("marketplace", "Pazar yeri", "Panel verisi: görüntülenme → sepet / favori → sipariş → iade.", "Satışın çoğu pazar yerindeyse.", "Trendyol paneli ürün raporu.", "Akış pazar yeri panellerinin ürün raporlarıyla kurulur."),
                O("mixed", "Ürüne göre karma", "Her ürün kendi satış kanalının kalıbıyla; toplam ciro tek tabloda.", "Hem ürün hem hizmet satılıyorsa.", "Ürünler e-ticaret, Hizmet D hizmet kalıbıyla.")]),
     F("rp_prod_map", "Ürün Kimliği Eşlemesi", "Product ID Mapping", "records",
       "Her ürünün araçlardaki kimliklerini tutar. Raporlar ürünü bu tabloyla eşleştirir; boş hücreler hazırlık tablosunda eksik olarak görünür. Satırları ana ürün listesinden doldurabilirsiniz.",
       "Ürün bazında rapor üretilecekse.",
       "Ürün A — item_id A-100 — /urunler/a — GTIN 869… — kampanya “PMAX-A”.",
       "Ürün kimliği eşlemesi: {rows}.", ag("kalite", "olcum"),
       showIf=[{"field": "rp_docs", "in": ["urun", "urunperf"]}],
       columns=[{"id": "name", "label": "Ürün / hizmet", "type": "text", "placeholder": "ör. Ürün A"},
                {"id": "item_id", "label": "Site / GA4 item_id", "type": "text", "placeholder": "ör. A-100"},
                {"id": "url", "label": "Sayfa adresi", "type": "url"},
                {"id": "catalog", "label": "Merchant / Meta katalog kimliği", "type": "text"},
                {"id": "gtin", "label": "Barkod (GTIN) / pazar yeri kodu", "type": "text"},
                {"id": "sku", "label": "Stok kodu (sipariş sistemi)", "type": "text"},
                {"id": "campaign", "label": "Kampanya / ürün grubu / UTM içerik", "type": "text", "placeholder": "ör. pmax-urun-a"},
                {"id": "crm", "label": "CRM “ilgilenilen ürün” değeri", "type": "text"}],
       layout="cards", summaryCols=["name", "item_id", "sku"], addLabel="Ürün ekle"),
     F("rp_tracking", "Rapor İçin Kurulacak Ölçümler", "Tracking Needed for Reports", "multiselect",
       "Raporların ihtiyaç duyduğu ama henüz kurulu olmayabilecek ölçümleri seçer. Seçilenler Claude promptuna kurulum görevi olarak girer; kurulana kadar ilgili rapor bölümleri [VERİ YOK] gösterir.",
       "Ürün akışı ya da kaybedilen satış analizi yapılacaksa.",
       "GA4 e-ticaret olayları item_id ile + CRM'de kaybedilen rakip ve neden.",
       "Raporlar için şu ölçümler kurulur: {labels}.", ag("olcum", "crm"),
       options=[O("ga4_items", "GA4 e-ticaret olayları ürün kimliğiyle", "view_item, add_to_cart, begin_checkout, purchase ve refund olaylarında items dizisi ve item_id.", "E-ticaret akışı raporlanacaksa.", "purchase olayında items[].item_id = A-100.", "GA4 e-ticaret olayları (view_item, add_to_cart, begin_checkout, purchase, refund) items dizisinde Ürün Kimliği Eşlemesi'ndeki item_id ile gönderilir."),
                O("crm_lost", "CRM: kaybedilen rakip ve kaybetme nedeni", "Kaybedilen fırsatta hangi rakibe ve neden kaybedildiği (seçmeli liste).", "Rakip analizi ve satış raporu üretilecekse.", "Kaybedildi → Rakip: X · Neden: fiyat.", "CRM'de kaybedilen fırsat için “kaybedilen rakip” (Rakip Listesi'nden) ve “kaybetme nedeni” (fiyat, özellik, zamanlama, ilişki, diğer) alanları zorunlu olur."),
                O("order_source", "Siparişte kaynak / UTM alanı", "Sipariş kaydına ilk ve son kaynak (UTM) yazılır.", "Ciro kanal bazında raporlanacaksa.", "Sipariş #1042: kaynak google / cpc."),
                O("call_source", "Telefon ve WhatsApp talep kaynağı", "Arama ve mesaj taleplerinin hangi kanaldan geldiği (çağrı izleme ya da talep formu alanı).", "Talep telefonla geliyorsa.", "Arama: Google Ads arama uzantısı."),
                O("offline_conv", "Çevrimdışı satışların reklam platformlarına aktarımı", "CRM'de kazanılan satışların Google Ads / Meta'ya geri gönderilmesi.", "Satış teklifle kapanıyor ve reklam optimize edilecekse.", "Kazanılan fırsat Google Ads'e dönüşüm olarak.")])])

# =========================================================================================== 3–4. Belgeler
SUNUM = ["web", "marka", "kreatif", "urun", "dijital", "seo", "icerik", "satis", "rakip", "yatirimci"]
RAPOR = ["kurulum", "aktivite", "aylik", "urunperf"]
ICON = {"web": "▭", "marka": "◆", "kreatif": "✎", "urun": "▣", "dijital": "◎", "seo": "⌕", "icerik": "☰", "satis": "↗",
        "rakip": "⚔", "yatirimci": "€", "kurulum": "⚙", "aktivite": "▦", "aylik": "▤", "urunperf": "▥"}
EN = {"web": "Web Project Deck", "marka": "Brand Deck", "kreatif": "Brand & Creative Guidelines", "urun": "Product & Service Deck",
      "dijital": "Digital Marketing Deck", "seo": "SEO & Visibility Deck", "icerik": "Content Strategy Deck", "satis": "Sales Strategy Deck",
      "rakip": "Competitor Analysis", "yatirimci": "Investor Deck", "kurulum": "Tracking Setup Report", "aktivite": "Activity Plan",
      "aylik": "Monthly Activity Report", "urunperf": "Product Performance Report"}
FREQ_DEF = {"web": "on_change", "marka": "yearly", "kreatif": "on_change", "urun": "on_change", "dijital": "yearly", "seo": "quarterly",
            "icerik": "quarterly", "satis": "yearly", "rakip": "quarterly", "yatirimci": "on_demand", "kurulum": "on_change",
            "aktivite": "quarterly", "urunperf": "monthly"}
# Belgeye özel "ne zaman seçilir" metni (öneri genel metinle çelişmesin)
FREQ_SC = {("urun", "on_change"): "Ürün, fiyat ya da referans bilgileri değiştikçe.",
           ("dijital", "yearly"): "Yıllık pazarlama planı hazırlanırken; büyük bir değişiklikte ayrıca.",
           ("dijital", "quarterly"): "Kanallar ya da reklam bütçesi yıl içinde sık değişiyorsa.",
           ("satis", "yearly"): "Yıllık satış planı hazırlanırken; yeni kanal eklenince ayrıca.",
           ("satis", "quarterly"): "Satış hedefleri ya da kanalları yıl içinde sık değişiyorsa."}
DEPTH_DEF = {"web": "full", "marka": "standard", "kreatif": "full", "urun": "standard", "dijital": "standard", "seo": "standard",
             "icerik": "standard", "satis": "standard", "rakip": "standard", "yatirimci": "summary", "kurulum": "full",
             "aktivite": "standard", "aylik": "standard", "urunperf": "standard"}
FREQ = [("on_change", "Karar değişince yeni sürüm", "Belge kararlar değiştikçe yeniden üretilir; sürüm numarası artar.", "Kapsam ve kurulum belgelerinde."),
        ("monthly", "Aylık", "Her ay veri kesim gününden sonra.", "Performans raporlarında."),
        ("quarterly", "Çeyreklik", "Üç ayda bir güncellenir.", "Strateji ve plan sunumlarında."),
        ("yearly", "Yıllık", "Yılda bir ya da marka değişikliğinde.", "Marka sunumunda."),
        ("on_demand", "Gerektiğinde", "Takvimsiz; görüşme ya da başvuru öncesi.", "Yatırımcı ve teklif sunumlarında.")]
DEPTH = [("summary", "Özet (≈ 10–15 slayt)", "Her bölüm tek slayt; ayrıntılar ekte.", "Üst yönetim ve yatırımcı için."),
         ("standard", "Standart", "Önemli bölümler birden çok slayt; kararlar özetlenir.", "Çoğu okuyucu için."),
         ("full", "Tam (bütün kararlar ayrıntılı)", "Bölümlerin bütün kararları tek tek; kılavuz ve kapsam belgesi gibi.", "Uygulayıcı ekip ve ajans için.")]

for grp, ids in (("Sunumlar", SUNUM), ("Raporlar & Planlar", RAPOR)):
    for d in ids:
        x = DOCS[d]
        sl = [s for s in x["slaytlar"] if "kisim" not in s and s["baslik"] != "Kapak"]
        n_karar = len({k["id"] for s in x["slaytlar"] if "kisim" not in s for y in s["kaynak"] if not y["atif"] for k in y["kararlar"]})
        name = x["ad"]
        parts_opts = []
        for s in sl:
            secs = []
            for y in s["kaynak"]:
                if y["ad"] not in secs:
                    secs.append(y["ad"])
            nk = sum(len(y["kararlar"]) for y in s["kaynak"] if not y["atif"])
            ex = "Dayandığı yer: " + ", ".join(secs[:4]) + (f" (+{len(secs) - 4})" if len(secs) > 4 else "") if secs else "Dönem verisinden."
            if s.get("veri"):
                ex += " · Veri: " + ", ".join(s["veri"][:3])
            amac = s["amac"] or ("Teşekkür, iletişim bilgileri ve sonraki adım." if s["baslik"].startswith("Kapanış") else s["baslik"] + " bölümü.")
            val = slug(s["baslik"])
            if s["baslik"] in ESKI_AD:
                val, eski = ESKI_AD[s["baslik"]]
                ex += f" (eski adı: {eski})"
            parts_opts.append(O(val, s["baslik"], amac,
                                (s["tekrar"] + ". " if s.get("tekrar") else "") + (f"{nk} karara dayanır." if nk else "Kararlardan değil, dönem verisinden ya da serbest metinden hazırlanır."),
                                ex))
        if len({o["value"] for o in parts_opts}) != len(parts_opts):
            sys.exit("bölüm değeri tekrarı: " + d)
        fl = [F(f"rp_{d}_parts", "Belgeye Girecek Bölümler", "Sections", "multiselect",
                f"{name} belgesinin bölümlerini seçer; seçilmeyen bölüm belgeye girmez. Boş bırakılırsa bütün bölümler ({len(sl)}) girer. Bölümlerin içeriği öteki menülerin kararlarından gelir ({n_karar} karar); Promptlar bölümündeki hazırlık tablosu verilmemiş kararları gösterir.",
                "Belgeyi okuyucusuna göre kısaltmak için.",
                ", ".join(o["label"] for o in parts_opts[:3]) + " …",
                f"{name} şu bölümlerle hazırlanır: {{labels}}. Seçilmeyen bölümler belgeye girmez.",
                ag(*DOC_AG[d]), showIf=DOCSEL(d), options=parts_opts),
              F(f"rp_{d}_depth", "Ayrıntı Düzeyi", "Detail Level", "select",
                "Bölümlerin kaç slayta ve ne ayrıntıda anlatılacağını belirler.",
                f"Okuyucu: {x['okuyucu']}.",
                f"{name}: {dict((k, l) for k, l, _, _ in DEPTH)[DEPTH_DEF[d]]}.",
                f"{name} ayrıntı düzeyi: {{label}}.", ag(*DOC_AG[d]), showIf=DOCSEL(d),
                options=[O(k, l + (" (önerilen)" if k == DEPTH_DEF[d] else ""), e, sc, f"{name} — {l.split(' (')[0].lower()}.") for k, l, e, sc in DEPTH])]
        if d != "aylik":
            fl.append(F(f"rp_{d}_freq", "Sıklık", "Frequency", "select",
                        f"{name} belgesinin ne sıklıkla yeniden üretileceğini belirler. Haritadaki öneri: {x['siklik']}.",
                        "Belge düzenli güncellenecekse.",
                        f"{name}: {dict((k, l) for k, l, _, _ in FREQ)[FREQ_DEF[d]]}.",
                        f"{name} şu sıklıkla güncellenir: {{label}}.", ag("rapor", *DOC_AG[d][:1]), showIf=DOCSEL(d),
                        options=[O(k, l + (" (önerilen)" if k == FREQ_DEF[d] else ""), e, FREQ_SC.get((d, k), sc), f"{name} — {l.lower()}.") for k, l, e, sc in FREQ]))
        if d == "aylik":
            fl += [F("rp_aylik_kpis", "Yönetici Özetindeki Göstergeler", "Headline KPIs", "multiselect",
                     "Aylık raporun ilk sayfasındaki ana göstergeleri seçer (en çok 6 önerilir). Her gösterge karşılaştırmalar ve durum etiketiyle gösterilir.",
                     "Aylık rapor üretilecekse.",
                     "Ciro + sipariş + talep + dönüşüm oranı + ROAS + organik tıklama.",
                     "Aylık raporun yönetici özetinde şu göstergeler yer alır: {labels}.", ag("rapor", "roi"), showIf=DOCSEL(d),
                     options=[O("revenue", "Ciro", "Satış kaynağından ciro.", "Satış varsa.", "1.284.000 ₺ (+%12,4)"),
                              O("orders", "Sipariş / satış adedi", "Tamamlanan sipariş ya da kazanılan satış.", "Satış varsa.", "412 sipariş"),
                              O("leads", "Talep (lead)", "Form, telefon ve mesaj talepleri.", "Hizmet ve B2B'de.", "372 talep"),
                              O("conv_rate", "Dönüşüm oranı", "Oturum başına dönüşüm.", "Site satışında.", "%2,4"),
                              O("aov", "Ortalama sepet / satış tutarı", "Ciro / sipariş.", "E-ticarette.", "3.116 ₺"),
                              O("roas", "Reklam getirisi (ROAS)", "Reklam cirosu / reklam harcaması.", "Reklam satışa bağlıysa.", "4,8"),
                              O("cpa", "Edinme maliyeti (CPA)", "Reklam harcaması / dönüşüm.", "Talep toplanıyorsa.", "384 ₺"),
                              O("organic", "Organik arama tıklaması", "Search Console tıklaması.", "SEO çalışması varsa.", "18.200 tıklama"),
                              O("ai_vis", "Yapay zekâ görünürlüğü", "Test sorularında markanın anılma oranı.", "GEO çalışması varsa.", "12 sorunun 5'inde anıldı."),
                              O("email", "E-posta tıklaması", "Kampanya tıklaması (açılma değil).", "E-posta pazarlaması varsa.", "1.940 tıklama")]),
                   F("rp_aylik_promises", "Gelecek Ay Sözleri", "Next-Month Commitments", "boolean",
                     "Raporun sonunda bir sonraki ay için verilen sözlerin (yapılacak işler, hedefler) kaydedilip bir sonraki raporda “geçen ayın sözleri” kontrol listesi olarak açılıp açılmayacağını belirler. Sözler Rapor Kaydı'nda tutulur.",
                     "Aylık rapor üretilecekse.",
                     "Ekim sözleri: “3 blog yazısı”, “Meta katalog kampanyası” → Kasım raporunda tamamlandı / ertelendi.",
                     "Gelecek ay sözlerinin bir sonraki raporda kontrol edilmesi {booltext}.", ag("rapor", "yonetim"), showIf=DOCSEL(d),
                     yes={"scenario": "Ekip her ay hedef ve iş sözü veriyorsa.", "example": "Raporun sonunda sözler; bir sonraki raporun başında geçen ayın sözleri ve durumları."},
                     no={"scenario": "Rapor yalnız bilgi amaçlıysa.", "example": "Sözler bölümü yok."})]
        if d == "rakip":
            fl.append(F("rp_rakip_format", "Rakip Analizi Biçimleri", "Competitor Formats", "multiselect",
                        "Rakip analizinin hangi biçimlerde üretileceğini seçer. Rakipler Rakipler › Rakip Listesi'nden gelir.",
                        "Rakip analizi üretilecekse.", "Tam analiz (çeyreklik) + aylık değişim notu.",
                        "Rakip analizi şu biçimlerde üretilir: {labels}.", ag("rekabet"), showIf=DOCSEL(d),
                        options=[O("full", "Tam analiz sunumu", "Bütün rakipler, bütün boyutlar.", "Çeyrekte bir.", "14 bölümlük sunum."),
                                 O("profile", "Tek rakip profili", "Bir rakibin ayrıntılı kartı.", "Yeni rakip çıkınca.", "Rakip X profil kartı."),
                                 O("compare", "Karşılaştırma tablosu", "Fiyat, özellik, kanal ve görünürlük tek tabloda.", "Satış ekibi için.", "5 rakip × 12 ölçüt."),
                                 O("monthly", "Aylık değişim notu", "Rakiplerin ay içindeki hamleleri ve karşı aksiyonlar.", "Aylık rapora ek.", "Rakip Y fiyat indirdi; karşı aksiyon önerisi.")]))
        if d == "yatirimci":
            fl += [F("rp_yatirimci_stage", "Yatırım Aşaması", "Funding Stage", "select",
                     "Sunumun hangi yatırım aşaması için hazırlandığını belirler; aşama, anlatının ağırlığını (fikir, çekiş, büyüme) değiştirir.",
                     "Yatırımcı sunumu üretilecekse.", "Tohum: problem, çözüm, ilk çekiş ve ekip ağırlıklı.",
                     "Yatırımcı sunumu şu aşama için hazırlanır: {label}.", ag("yatirimci"), showIf=DOCSEL(d),
                     options=[O("pre_seed", "Tohum öncesi", "Fikir, problem doğrulaması ve ekip.", "Ürün henüz yoksa.", "Görüşmeler ve ilk prototip."),
                              O("seed", "Tohum", "İlk çekiş, ürün-pazar uyumu sinyalleri.", "İlk müşteriler varsa.", "Aylık %20 büyüme, 40 müşteri."),
                              O("series_a", "A serisi ve sonrası", "Ölçeklenebilir büyüme, birim ekonomisi.", "Tekrarlanabilir satış varsa.", "LTV/CAC 3,4; yıllık ciro 12 M ₺."),
                              O("grant", "Hibe / teşvik başvurusu", "Destek programı kriterlerine göre.", "KOSGEB, TÜBİTAK, kalkınma ajansı başvurusunda.", "Proje bütçesi ve istihdam etkisi.")]),
                   F("rp_yatirimci_update", "Yatırım Sonrası Bilgilendirme", "Investor Updates", "select",
                     "Yatırım sonrasında yatırımcılara düzenli bilgilendirme notu hazırlanıp hazırlanmayacağını belirler; not aylık raporun yatırımcıya uygun özetidir.",
                     "Yatırım alındıysa.", "Çeyreklik bilgilendirme notu.",
                     "Yatırımcı bilgilendirme notu: {label}.", ag("yatirimci", "yonetim"), showIf=DOCSEL(d),
                     options=[O("none", "Yok", "Düzenli bilgilendirme yapılmaz.", "Yatırım süreci sürüyorsa.", "—"),
                              O("monthly", "Aylık", "Aylık raporun özeti: ana göstergeler, nakit, önemli gelişmeler, istekler.", "Erken aşamada, aktif yatırımcılarla.", "1 sayfa, her ayın 10'u."),
                              O("quarterly", "Çeyreklik (önerilen)", "Çeyrek sonuçları ve sonraki çeyreğin planı.", "Çoğu yatırımda.", "Çeyrek sonrası ilk 15 gün.")])]
        km = HARITA["kimlik_duzeyi"].get(d, "uygulanır")
        SEC(f"rp_d_{d}", name, EN[d], ICON[d],
            f"{name}: hangi bölümlerle, hangi ayrıntıda ve ne sıklıkla hazırlanacağı. Okuyucu: {x['okuyucu']}",
            grp,
            G(f"{name} — {DOC_INFO[d][0]} Belgenin bölümleri ve her bölümün dayandığı kararlar içerik haritasından gelir; bu bölümde yalnız hangi bölümlerin gireceği, ayrıntı düzeyi ve sıklık seçilir. Kurumsal kimlik bu belgede {km}.",
              [f"Okuyucu belli mi? ({x['okuyucu']})",
               f"Gizlilik düzeyi doğru mu? ({x['gizlilik']})",
               "Bölümlerin dayandığı kararlar verildi mi? Promptlar bölümündeki hazırlık tablosu verilmemiş kararları gösterir.",
               "Okuyucunun ihtiyacı olmayan bölümler çıkarıldı mı?"],
              ["Bütün bölümleri her okuyucuya göndermek: yönetim özet, ekip ayrıntı ister.",
               "Kararı verilmemiş bölümü tahminle doldurmak: prompt bu bölümleri [KARAR YOK] olarak işaretler."],
              r("pptx", "wcag") if d in SUNUM else r("ga4bq", "looker")),
            fl)

# =========================================================================================== 5. Promptlar & Kayıt
SEC("rp_output", "Promptlar, Teslim ve Rapor Kaydı", "Prompts, Delivery & Report Log", "✓",
    "Belge promptlarının çalışma ortamını, adım promptlarını, aylık raporun zamanlamasını ve üretilen belgelerin kaydını (dönem, durum, onay, gelecek ay sözleri) tutar",
    "Promptlar & Kayıt",
    G("Bu bölüm Rapor menüsünün çıktısını verir: seçili her belge için hazır prompt (kopyala, indir, önizle) ve hazırlık tablosu (verilmiş / verilmemiş kararlar, kimlik eksikleri, veri bağlantıları). Prompt belgeyi Claude'a ROL, BAĞLAM, KİMLİK, DÖNEM, VERİ, İSKELET, BİÇİM ve KONTROL bloklarıyla anlatır; kararların metni Cortex'ten otomatik girer. Üretilen belgeler Rapor Kaydı'na işlenir.",
      ["Hazırlık tablosunda kırmızı satır var mı? Kimlik ya da kritik kararlar eksikse belge eksik çıkar.",
       "Claude'un veri araçlarına yalnız okuma izniyle bağlı olduğu doğrulandı mı?",
       "Aylık rapor için ham veri klasörü oluşturuldu mu?",
       "Onaylanan belge Rapor Kaydı'na işlendi mi? Gelecek ay sözleri bir sonraki raporda buradan gelir.",
       "Belgeyi göndermeden önce eleştirel okuma adımı çalıştırıldı mı?"],
      ["Promptu bir kez kopyalayıp aylarca kullanmak: kararlar değişince prompt da değişir, her ay yeniden alın.",
       "Rakamları Claude'un tahminine bırakmak: veri yoksa [VERİ YOK] yazılır, sayı uydurulmaz.",
       "Onaylanmamış taslağı göndermek."],
      r("ccbest", "ccperm", "kvkk")),
    [F("rp_exec", "Çalışma Ortamı", "Execution Environment", "select",
       "Promptların hangi ortamda çalıştırılacağını belirler; prompt dosya ve araç talimatlarını buna göre yazar.",
       "Her projede.",
       "Claude Code: proje klasöründe çalışır, MCP'lerle veriyi çeker, dosyayı raporlar/2026-11/ klasörüne yazar.",
       "Belge promptları şu ortamda çalıştırılır: {label}.", ag("rapor"),
       options=[O("claude_code", "Claude Code (önerilen)", "Klasöre erişir, MCP sunucularını kullanır, PPTX / PDF / HTML dosyasını üretip ham veriyi saklar.", "Düzenli aylık raporda.", "claude komutuyla proje klasöründe.", "Prompt Claude Code içindir: dönem klasörünü oluştur, veriyi MCP ve dosyalardan oku, ham veriyi kaydet, belgeyi üret ve dosya yolunu bildir."),
                O("claude_ai", "claude.ai (bağlayıcılarla)", "Sohbette bağlayıcılar (Google Drive, Analytics vb.) ve dosya yüklemeyle çalışır.", "Tek seferlik sunumlarda.", "Prompt sohbete yapıştırılır, dosyalar yüklenir.", "Prompt claude.ai içindir: bağlayıcıları ve yüklenen dosyaları kullan, belgeyi indirilebilir dosya olarak ver."),
                O("prompt_only", "Yalnız metin", "Araç bağlantısı yok; rakamlar prompta elle eklenir.", "Bağlantı kurulamayan ortamlarda.", "Rakam tablosu prompta yapıştırılır.", "Araç bağlantısı yoktur; yalnız prompta eklenen rakamları kullan, eksikleri [VERİ YOK] olarak işaretle.")]),
     F("rp_steps", "Adım Promptları", "Step Prompts", "multiselect",
       "Ana prompta ek olarak üretilecek adım promptlarını seçer. Adımlar sırayla çalıştırılır; her adımın sonunda Claude onay bekler.",
       "Belgeyi parça parça kontrol ederek üretmek için.",
       "Veri topla → taslak → yönetici özeti → eleştirel okuma.",
       "Belgeler şu adımlarla üretilir: {labels}.", ag("rapor", "konusma"),
       options=[O("collect", "Veriyi topla ve doğrula", "Kaynakları okur, ham veriyi kaydeder, kaynak ve tarihleri listeler, eksikleri bildirir.", "Dönemli raporlarda.", "veri-ozeti.md"),
                O("draft", "Taslağı oluştur", "İskelete göre belgeyi kimlik kurallarıyla üretir.", "Her belgede.", "aylik-faaliyet-raporu-2026-11-v1.pptx"),
                O("exec_summary", "Yönetici özeti", "Bir sayfalık özet: ne oldu, neden, ne yapacağız.", "Yönetim okuyucusu varsa.", "5 madde + 3 karar talebi."),
                O("notes", "Konuşmacı notları", "Her slayt için anlatım notu.", "Belge sunulacaksa.", "Slayt başına 3–5 cümle."),
                O("critique", "Eleştirel okuma", "Rakamları kaynakla karşılaştırır, kimlik / kontrast / gizlilik kurallarını denetler, düzeltme listesi verir.", "Göndermeden önce her belgede.", "7 bulgu: 2 rakam farkı, 1 kontrast sorunu …"),
                O("email", "Gönderim e-postası", "Belgeyle gönderilecek kısa e-posta.", "Belge e-postayla gidecekse.", "Konu + 4 satır özet + ek.")]),
     F("rp_schedule", "Aylık Raporun Zamanlanması", "Monthly Schedule", "select",
       "Aylık raporun nasıl tetikleneceğini belirler. Hatırlatma seçilirse Yapılacaklar'da her ay görev açılır.",
       "Aylık rapor üretilecekse.",
       "Her ayın 3. iş günü Yapılacaklar'da “Kasım raporu” görevi.",
       "Aylık rapor: {label}.", ag("rapor"), showIf=[{"field": "rp_docs", "in": ["aylik", "urunperf"]}],
       options=[O("reminder", "Yapılacaklar'da aylık hatırlatma (önerilen)", "Her ay görev açılır; sorumlu promptu çalıştırır.", "Çoğu projede.", "Aylık görev: “Aylık rapor — veri kesimi ve teslim”."),
                O("scheduled", "Claude zamanlanmış görevi", "Rapor oturumu her ay kesim gününde kendiliğinden başlar, taslağı onaya bırakır.", "Veri bağlantıları oturmuşsa.", "Her ayın 3'ünde 09:00 taslak hazır."),
                O("manual", "Elle", "Hatırlatma yok.", "Düzensiz raporlamada.", "—")]),
     F("rp_log", "Rapor Kaydı", "Report Log", "records",
       "Üretilen her belgenin kaydı: dönem, belge, durum, sürüm, dosya, onaylayan ve gelecek ay sözleri. Bir sonraki aylık raporun prompt'u “geçen ayın sözleri”ni buradan alır.",
       "Belge her üretildiğinde.",
       "2026-11 · Aylık Faaliyet Raporu · Onaylandı · v2 · onay: Genel Müdür · sözler: 3 blog, Meta katalog.",
       "Rapor kaydı: {rows}.", ag("rapor", "yonetim"),
       columns=[{"id": "period", "label": "Dönem", "type": "text", "placeholder": "ör. 2026-11"},
                {"id": "doc", "label": "Belge", "type": "select", "options": [{"value": d, "label": DOCS[d]["ad"]} for d in DOC_ORDER]},
                {"id": "status", "label": "Durum", "type": "select", "options": [{"value": "draft", "label": "Taslak"}, {"value": "review", "label": "Onayda"}, {"value": "approved", "label": "Onaylandı"}, {"value": "sent", "label": "Gönderildi"}]},
                {"id": "version", "label": "Sürüm", "type": "text", "placeholder": "ör. v1"},
                {"id": "file", "label": "Dosya", "type": "url"},
                {"id": "approver", "label": "Onaylayan", "type": "text"},
                {"id": "date", "label": "Tarih", "type": "date"},
                {"id": "promises", "label": "Gelecek ay sözleri", "type": "text", "placeholder": "ör. 3 blog yazısı; Meta katalog kampanyası"}],
       layout="cards", summaryCols=["period", "doc", "status"], addLabel="Kayıt ekle")])

# ---------------------------------------------------------------- yaz
order = [s["id"] for s in SECTIONS]
out = {"version": "2026-12-16", "area": "marketing", "sub": "report", "group": "Rapor", "afterSub": "dataplan",
       "order": order, "sectionAdd": SECTIONS, "fields": FIELDS}
json.dump(out, open(os.path.join(HERE, "rapor.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
nf = sum(len(v) for v in FIELDS.values())
print(f"rapor.json: {len(SECTIONS)} bölüm, {nf} karar, {sum(len(f.get('options') or []) for v in FIELDS.values() for f in v)} seçenek")
