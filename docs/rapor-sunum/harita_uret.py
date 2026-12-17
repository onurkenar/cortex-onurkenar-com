#!/usr/bin/env python3
"""Rapor & Sunum Modülü — tam içerik haritası üreticisi (2026-12-16).

Cortex DATA'sındaki bütün bölüm ve kararları belgelere / slaytlara eşler ve
docs/rapor-sunum/ICERIK-HARITASI.md + icerik-haritasi.json üretir.
Bir kararın açıkta kalıp kalmadığını denetler (BELGE_DISI dışında hepsi en az bir slayta bağlı olmalı).

Kaynak gösterimi (slayt 'src' listesi):
  "bolum_id"            → bölümün bütün kararları
  "bolum_id:f1,f2"      → yalnız bu kararlar
  "~bolum_id"           → yalnız atıf (kararları listelenmez, kapsama sayılmaz)
Çalıştırma: python3 -I docs/rapor-sunum/harita_uret.py
"""
import json, math, os, sys
from collections import defaultdict

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HTML = os.path.join(KOK, "web-proje-gelistirme.html")
CIKTI = os.path.dirname(os.path.abspath(__file__))

s = open(HTML, encoding="utf-8").read()
i = s.index("const DATA=") + len("const DATA=")
D, _ = json.JSONDecoder().raw_decode(s[i:])
SEC = {x["id"]: x for x in D["sections"]}
SEC_ORDER = [x["id"] for x in D["sections"]]
FLD = defaultdict(list)
for f in D["fields"]:
    FLD[f.get("section")].append(f)
FBYID = {f["id"]: f for f in D["fields"]}


def S(t, amac, src, veri=None, tekrar=None):
    return {"baslik": t, "amac": amac, "src": src, "veri": veri or [], "tekrar": tekrar}


def P(ad):  # bölüm ayracı (belgenin içindeki kısım)
    return {"kisim": ad}


def auto(sid, t=None, amac=None):
    n = len(FLD[sid])
    a = amac or "Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”)."
    if n > 14:
        a += f" {n} karar: {math.ceil(n / 12)} slayta bölünür."
    return S(t or SEC[sid]["name"], a, [sid])


def multi(t, sids, amac=None):
    return S(t, amac or "Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.", sids)


def platform(t, giris, sids, amac):
    return S(t, amac, [giris] + sids, tekrar="Seçili (aktif / planlanan) her platform için bir slayt")


# ---------------------------------------------------------------- belgeler
DOCS = []

# 1. Web Projesi Sunumu --------------------------------------------------
w = [
    S("Kapak", "Proje adı, müşteri, tarih, sürüm ve gizlilik notu.", ["~project_brief", "~oc_identity"]),
    S("Proje özü", "Projenin tanımı, nedeni, çözeceği problemler, hedefler, başarı ölçütleri, tür, sektör, iş modeli ve hizmet coğrafyası.", ["project_brief"]),
    S("Proje tanımı ve ortam", "Proje adı, modül profili, ortamlar, faaliyet alanı, sektöre özel düzenlemeler, işletme büyüklüğü, sayfa türleri.", ["project"]),
    S("Proje geneli kurallar", "Bütün işlerde geçerli bağlayıcı kurallar ve çelişki çözüm yöntemi.", ["global_rules"]),
    S("Kapsam bir bakışta", "Seçilen modüller, paneller, entegrasyonlar ve dış hizmetlerin tek sayfalık haritası.", ["~biz_core", "~panels", "~cms", "~service_registry"]),
    P("Tasarım ve arayüz"),
    auto("brand"), auto("design_style"), auto("design_params"), auto("design_approach"), auto("public"), auto("accessibility"),
    P("İçerik ve yönetim"),
    auto("cms"), auto("media"), auto("i18n"),
    P("İş modülleri (yalnız seçili modüller)"),
    auto("biz_core"), auto("biz_marketplace"), auto("biz_listings"), auto("biz_crm"), auto("biz_ticket"), auto("biz_survey"),
    auto("biz_subscription"), auto("biz_consulting"), auto("biz_einvoice"), auto("biz_certificates"), auto("biz_notify"),
    auto("biz_mailing"), auto("biz_social"), auto("biz_automation"),
    P("SEO, görünürlük ve ölçüm altyapısı"),
    S("SEO altyapısı özeti", "Sitenin teknik SEO, yapısal veri, yerel SEO ve yapay zekâ araması için hazır gelecek altyapısı. Ayrıntı SEO ve Görünürlük Sunumu’nda.", ["~seo", "~schema", "~local", "~geo"]),
    auto("analytics", "Analitik ve ölçüm altyapısı"),
    P("Teknik mimari"),
    auto("stack"),
    multi("Programlama dili, mimari ve kod standardı", ["languages", "architecture", "code_standards"]),
    auto("panels"), auto("approvals"),
    multi("Ön yüz, arka uç ve API", ["frontend_arch", "backend_arch", "api_standards"]),
    auto("mobile_app"),
    multi("Veritabanı", ["database", "db_engineering"]),
    auto("error_logging"),
    P("Sunucu ve altyapı"),
    multi("Alan adı, DNS ve barındırma", ["domain", "hosting", "oc_identity:oc_domains,staging_url,mk_shortlink_domain"]),
    multi("CDN, önbellek ve Cloudflare", ["cdn", "cloudflare"]),
    auto("mail"), auto("storage"),
    multi("Ortamlar ve arka plan işleri", ["env_config", "jobs"]),
    auto("service_registry", "Üçüncü taraf hizmet ve veri işleyen kaydı"),
    P("Güvenlik ve gizlilik"),
    auto("membership"),
    multi("Kimlik doğrulama ve güvenlik mühendisliği", ["auth", "security_eng"]),
    auto("pentest"), auto("privacy"),
    P("Kalite, süreç ve yayın"),
    auto("performance"), auto("testing"), auto("source"), auto("documentation"),
    auto("golive"), auto("observability"), auto("backup_recovery"),
    P("Kapanış"),
    S("Fazlar, takvim ve kabul kriterleri", "Geliştirme fazları, teslimler, her fazın kabul kriterleri.", ["~source", "~testing", "~golive"]),
    S("Karar bekleyenler ve çelişkiler", "Cortex’te boş kalan, yarım kalan ya da çelişen kararlar (Çelişkiler, Yarım kalan ve Onay bekleyenler sayfalarından).", []),
    S("Onay istenen kapsam ve sonraki adımlar", "Müşteriden / yönetimden istenen onaylar, teklifin özeti ve teklifi veren firmanın bilgileri.", ["~mk_quote", "oc_identity:oc_tax_ids"]),
]
DOCS.append({"id": "web", "ad": "Web Projesi Sunumu (kapsam ve teklif)", "okuyucu": "Müşteri, yönetim, geliştirme ekibi",
             "siklik": "Proje başında; kapsam değişince yeni sürüm", "gizlilik": "Müşteri / iç kullanım", "slaytlar": w})

# 2. Marka Sunumu ----------------------------------------------------------
m = [
    S("Kapak", "Marka adı, logo, kısa tanıtım.", ["oc_identity:mk_brand_name,oc_tagline,oc_logo,oc_logo_files,oc_assets_url,oc_share_image"]),
    S("Biz kimiz", "Kurum hakkında metni, vizyon ve misyon, ana marka mesajı, marka sözü.", ["oc_identity:oc_boilerplate,oc_mission,oc_key_message,mk_slogan,oc_legal_name"]),
    S("Marka kişiliği ve ses tonu", "Kişilik, ses tonu, hitap şekli, okunuş listesi.", ["oc_identity:brand_tone,brand_personality,brand_address,oc_pronounce"]),
    S("Pazar ve hizmet bölgesi", "Hizmet bölgesi, diller, kitlenin cihaz kullanımı.", ["oc_market:mk_geo_detail,mk_languages,mk_device", "~project_brief"]),
    S("Kime hizmet veriyoruz", "Hedef kitle, personalar, satın alma motivasyonu ve kanalı.", ["mk_target"]),
    S("Çözdüğümüz problemler", "Proje Özü’ndeki problemler ve hedef kitlenin ihtiyacıyla eşlemesi.", ["~project_brief", "~mk_target"]),
    S("Ürün ve hizmetler", "Ana ürün listesi; her biri için tek cümle ve bağlantı.", ["oc_market:oc_services", "~mk_prod"]),
    S("Bizi farklı kılanlar", "Fark yaratan yanlar ve her birinin kanıtı; rakip analizine göre konum.", ["mk_message", "~mk_comp"]),
    S("Sayılarla biz", "Başarı metrikleri ve bağlı araçlardan otomatik sayılar.", ["oc_market:oc_metrics"],
      veri=["CRM (müşteri sayısı, tekrar satın alma)", "GA4 (yıllık ziyaret)", "Google İşletme Profili (puan, yorum)"]),
    S("Referanslar ve vaka örnekleri", "Referans müşteriler, izinli alıntılar, vaka özetleri.", ["oc_market:oc_proof"]),
    S("Sertifikalar ve belgeler", "Sertifikalar, üyelikler, ödüller.", ["oc_market:oc_certs", "~biz_certificates"]),
    S("Marka renkleri ve yazı tipleri", "Renk kartları (ad, HEX, CMYK, kullanım rolü), başlık ve metin fontu örnek metinle, ofis yedek fontu. Sunumun tamamı bu renk ve fontlarla hazırlanır (Kurumsal Kimlik Paketi).", ["oc_brand"]),
    S("Logo ve kimlik kuralları", "Logo varyasyonları, kullanım kuralları, kimlik durumu (Kurumsal Kimlik bölümünün logo ve renk kısmı).", ["~brand"]),
    S("Görsel dil", "Grafik dil, fotoğraf yönetimi ve kreatif tipografi özetleri.", ["~kt_graphic", "~kt_photo", "~kt_typecolor"]),
    S("Dijital hesaplarımız", "Sosyal medya ve platform hesapları.", ["oc_accounts"]),
    S("İletişim ve çalışma saatleri", "Adres, telefon, e-posta, çalışma saatleri, site adresi.", ["oc_contact", "oc_identity:oc_hours,domain_name"]),
    S("Eylem çağrısı", "Kapanıştaki birincil ve ikincil eylem çağrıları.", ["oc_cta"]),
]
DOCS.append({"id": "marka", "ad": "Marka Sunumu", "okuyucu": "Müşteri adayı, iş ortağı, basın, yeni çalışan",
             "siklik": "Değişiklik olunca (marka, ürün, referans, sertifika) + yılda bir gözden geçirme", "gizlilik": "Kamu / dışa dönük",
             "turevler": "Uzun (15–20 slayt), kısa (7 slayt), tek sayfa; basın kiti", "slaytlar": m})

# 3. Marka ve Kreatif Kılavuzu ----------------------------------------------
k = [
    S("Kapsam ve marka çizgisi", "Kılavuzun kapsamı ve markanın görsel çizgisi.", ["kt_scope"]),
    S("Kurumsal kimlik sistemi", "Logo, renk ton skalası, tipografi ölçeği, köşe, boşluk, gölge, ikon (Kurumsal Kimlik bölümünün tamamı).", ["~brand"]),
    auto("kt_layout"), auto("kt_typecolor"), auto("kt_graphic"), auto("kt_photo"), auto("kt_motion"), auto("mk_video"),
    auto("kt_social"), auto("kt_digital"), auto("kt_print"), auto("mk_production"), auto("mk_creative"), auto("kt_gov"),
    auto("kt_report", "Kılavuz çıktıları"),
]
DOCS.append({"id": "kreatif", "ad": "Marka ve Kreatif Kılavuzu", "okuyucu": "Tasarımcı, ajans, içerik ekibi",
             "siklik": "Kimlik değişince; yılda bir", "gizlilik": "İç kullanım / tedarikçi", "slaytlar": k})

# 4. Ürün ve Hizmet Tanıtımı ------------------------------------------------
u = [
    S("Kapak", "Katalog adı, dönem, marka.", ["~oc_identity"]),
    S("Ürün ve hizmet portföyü", "Bütün ürünler bir bakışta: tür, kime, öncelik.", ["~oc_market", "vp_products", "ip_products"]),
    S("Ürün / hizmet sayfası", "Problem, kime, faydalar, özellikler, paketler, fiyat gösterimi, kanıt, eylem çağrısı.", ["mk_prod"],
      tekrar="Her ürün / hizmet için 1–2 slayt"),
    S("Paketler ve fiyatlandırma", "Paket kademeleri, abonelik planları, fiyat gösterim kuralı.", ["biz_subscription", "~mk_prod"]),
    S("Hizmet tanıtım föyü", "Tek sayfalık föy biçimi (PDF / basılı).", ["mk_flyer"]),
    S("Nereden satın alınır", "Site, pazar yerleri, portallar, teklif; satın alma kanalları.", ["~si_sellers", "~si_portals", "~biz_core", "~oc_cta"]),
    S("Kanıt", "Referanslar, sertifikalar, puan ve yorumlar.", ["~oc_market", "~biz_certificates"]),
    S("Sık sorulan sorular", "Ürün sayfalarındaki SSS’lerden derlenir.", ["~seo_content", "~mk_prod"]),
    S("İletişim ve teklif", "Teklif formu alanları ve iletişim.", ["~oc_contact", "~mk_quote"]),
]
DOCS.append({"id": "urun", "ad": "Ürün ve Hizmet Tanıtımı", "okuyucu": "Müşteri adayı, satış ekibi",
             "siklik": "Ürün / fiyat / referans değişince", "gizlilik": "Dışa dönük", "turevler": "Tam katalog, ürün başına tek sayfa, satış ekibi kısa sürümü", "slaytlar": u})

# 5. Dijital Pazarlama Sunumu -----------------------------------------------
dp = [
    S("Kapak", "Sunumun amacı: ürüne göre mecra ve reklam türü önerisi.", ["~oc_identity"]),
    P("Strateji"),
    S("Durum ve hedefler", "Plan dönemi, pazarlama hedefleri, kuzey yıldızı metriği, plan belgeleri, marka yapısı.", ["mk_plan"]),
    S("Yıllık hedefler ve döngü", "Plana girecek kanallar, iş hedefi, sayısal hedefler, dönüşüm değeri, lead kapasitesi, bütçe dağılımı, enflasyon.", ["vp_scope"]),
    S("Hedef kitle ve personalar", "Hedef kitle ve persona kartları.", ["~mk_target", "~si_b2c_icp", "~si_icp"]),
    S("Müşteri yolculuğu ve mecra haritası", "Farkındalık, değerlendirme, karar, sadakat aşamalarında mecralar.", ["~mk_ads", "~mk_social", "~mk_mail"]),
    S("Ürün profilleri", "Her ürünün pazarlama profili: tür, fiyat, marj, arama talebi, görsellik, müşteri, satış yeri, kapasite, sezon.", ["~vp_products"]),
    S("Ürün bazında strateji", "Önerilen mecralar ve reklam türleri, neden, bütçe payı, başarı ölçütü, kreatif ihtiyacı.", ["~vp_products", "~mk_prod"],
      veri=["Google Ads Anahtar Kelime Planlayıcı (arama talebi)"], tekrar="Her ürün / ürün grubu için bir slayt"),
    P("Ücretli mecralar"),
    auto("mk_ads", "Reklam ortak kuralları"),
    multi("Google Ads", ["mk_gads", "vp_google"]),
    multi("Meta Ads", ["mk_meta", "vp_meta"]),
    S("LinkedIn reklamları", "Kampanya hedefleri, hedefleme, reklam türleri, lead formu, test.", ["ln_campaign", "ln_targeting", "mk_li", "ln_leadgen", "ln_optimize"]),
    multi("TikTok, LinkedIn ve TikTok reklam planı", ["mk_tt", "vp_social_ads"]),
    auto("vp_other_ch", "Diğer reklam kanalları ve YouTube"),
    S("Pazar yeri ve ilan portalı reklamları", "Seçili pazar yerlerinde reklam türleri (ayrıntı Satış Kanalları sunumunda).", ["~mk_mp_trendyol", "~mk_amazon", "~si_sellers"]),
    S("ChatGPT reklamları ve yapay zekâ ile alışveriş", "ChatGPT reklamları, ürün beslemeleri ve yapay zekâ alışveriş kanalları.", ["yz_ads", "yz_shop"]),
    P("Organik ve sahip olunan kanallar"),
    auto("mk_social", "Sosyal medya"),
    S("Facebook, Instagram ve WhatsApp", "Sayfa, profesyonel hesap ve WhatsApp Business kurgusu.", ["mt_page", "mt_ig", "mt_wa"]),
    S("LinkedIn sayfası", "Şirket sayfası, ürün sayfaları, çalışan paylaşımı.", ["ln_page"]),
    S("İçerik ve SEO özeti", "İçerik stratejisi ve SEO’nun pazarlamadaki rolü (ayrıntı ilgili sunumlarda).", ["~mk_content", "~seo", "~vp_content"]),
    S("Yapay zekâ platformlarında görünürlük", "ChatGPT Business Hub, Google / Microsoft / Apple / Perplexity / Meta platformları, sitedeki asistan.", ["yz_scope", "yz_chatgpt", "yz_platforms", "yz_assistant"]),
    multi("E-posta pazarlaması", ["mk_mail", "biz_mailing"]),
    S("SMS ve ticari ileti izni", "SMS kuralları, İYS, rıza.", ["mk_sms", "mt_consent"]),
    auto("biz_automation", "Pazarlama otomasyonu ve müşteri yolculukları"),
    multi("Podcast, etkinlik, basın ve özel günler", ["mk_podcast", "mk_events", "mk_pr", "mk_days"]),
    P("Kampanyalar"),
    S("Marka bilinirliği kampanyası", "Hedef, mesaj, bütçe, dönemler, video ve erişim reklamları, PR / influencer / etkinlik, bilinirlik ölçümü.",
      ["vp_aw_scope", "vp_aw_periods", "vp_aw_ads", "vp_aw_content", "vp_aw_measure"]),
    multi("Yeniden pazarlama ve mevcut müşteriler", ["vp_retarget", "vp_customers"]),
    auto("vp_partners", "Ortaklık ve tavsiye programı"),
    auto("vp_promos", "Kampanya, indirim ve lansman takvimi"),
    S("Reklam türleri kataloğu", "Seçili mecralardaki reklam türleri: ne zaman, hangi aşama, başarı ölçütü, kreatif.", ["~mk_ads", "~mk_gads", "~mk_meta", "~mk_li", "~mk_tt"]),
    multi("Kreatif ihtiyaç ve üretim planı", ["vp_creative"]),
    P("Ölçüm, bütçe ve yönetim"),
    multi("Açılış sayfaları ve testler", ["vp_lp", "vp_lift"]),
    S("Ölçüm ön koşulları", "Dönüşüm olayları, UTM, piksel ve sunucu taraflı aktarım, onay modu (kurulum ayrıntısı Kurulum Raporu’nda).", ["~mk_measure", "~gg_consent", "~mt_pixel", "~ln_measure"]),
    multi("Bütçe ve senaryolar", ["vp_geo_budget", "vp_realloc"]),
    auto("vp_i18n", "Çok dilli ve uluslararası plan"),
    auto("vp_risk", "Riskler ve B planı"),
    multi("Sorumlular, ekip ve dış kaynak", ["vp_owners", "mk_labor"]),
    multi("İş akışı, onay ve hukuk", ["mk_flow", "mk_legal"]),
    S("İlk 90 gün", "0–30 / 31–60 / 61–90 gün planı; onaylanınca Aktivite Planı’na geçer.", []),
    S("Onay istenen kararlar", "Bütçe, yeni mecralar, durdurulacak işler.", []),
]
DOCS.append({"id": "dijital", "ad": "Dijital Pazarlama Sunumu", "okuyucu": "Yönetim (onay), müşteri (teklif), ekip (brief)",
             "siklik": "Yılda bir + büyük değişiklikte", "gizlilik": "İç kullanım / müşteri", "slaytlar": dp})

# 6. SEO ve Görünürlük Sunumu ------------------------------------------------
seo = [
    S("Kapak", "SEO stratejisi ve durum.", ["~oc_identity"]),
    S("Hedef sorgular ve hedefler", "Hedef sorgular, ürün sayfası anahtar kelimeleri.", ["oc_search", "~oc_market"]),
    multi("Hedef arama motorları", ["se_scope", "se_bing", "se_yandex", "se_other"]),
    auto("seo", "Teknik SEO"), auto("seo_content", "İçerik ve semantik SEO"), auto("schema", "Yapısal veri"),
    multi("Yerel SEO ve İşletme Profili", ["local", "gg_gbp"]),
    S("Yapay zekâ araması (GEO / AIO)", "Yapay zekâ cevaplarında görünme, bot izinleri, ölçüm.", ["geo", "yz_crawlers", "yz_monitor"]),
    S("Çok dilli SEO", "hreflang ve uluslararası yapı (Çok Dillilik kararlarından).", ["~i18n"]),
    S("Hız ve sayfa deneyimi", "Core Web Vitals hedefleri (Performans kararlarından).", ["~performance"]),
    P("Araçlar ve araştırma"),
    multi("SEO araçları ve hesaplar", ["mk_st_scope", "mk_st_setup"]),
    auto("mk_st_rank", "Sıralama takibi"),
    auto("mk_st_research", "Anahtar kelime, rakip ve bağlantı analizi"),
    multi("Veri kaynakları ve satın alma niyeti", ["vp_data", "vp_intent"]),
    auto("vp_kw", "Kelime fırsatları ve eşikler"),
    multi("Rakip içerik açığı ve SEO’da rakip", ["vp_gap", "rv_seo"]),
    auto("vp_links", "Bağlantı ve dijital PR planı"),
    auto("vp_prune", "İçerik budama ve birleştirme"),
    P("Denetim"),
    auto("au_scope", "Denetim kapsamı"),
    multi("Denetim alanları", ["au_crawl", "au_onpage", "au_serp", "au_perf", "au_intl", "au_geo", "au_offpage", "au_data"],
          "Her alan için bulgu sayısı, önem (P0–P3) ve düzeltme önerisi; Denetim Bulguları kayıtlarından."),
    S("Denetim bulguları", "Önem sırasıyla bulgular ve düzeltme planı.", ["~au_findings"], tekrar="Her P0 / P1 bulgu için bir satır ya da slayt"),
    auto("mk_st_audit", "Site denetimi (tarama) ayarları"),
    multi("Raporlama ve Claude bağlantısı", ["mk_st_report", "au_report"]),
    auto("gg_gsc", "Search Console"),
    S("SEO yol haritası", "Önümüzdeki 3 / 6 / 12 ay; Aktivite Planı’na aktarılır.", []),
]
DOCS.append({"id": "seo", "ad": "SEO ve Görünürlük Sunumu", "okuyucu": "Yönetim, pazarlama, geliştirme ekibi",
             "siklik": "Çeyreklik (durum) + denetim sonrası", "gizlilik": "İç kullanım / müşteri", "slaytlar": seo})

# 7. İçerik Stratejisi Sunumu -------------------------------------------------
ic = [
    auto("mk_content", "İçerik stratejisi"), auto("mk_message", "Mesaj ve metin standardı"), auto("mk_blog", "Blog yazı standardı"),
    auto("vp_content", "İçerik planı kuralları"),
    S("Plan dönemi ve takvim", "Dönem, seri numarası, plan görünümü, veri girişi, yedek, takvim.", ["ip_plan", "~ip_calendar"]),
    multi("Özel günler", ["ip_days"]),
    multi("Blog ve sosyal paylaşım planı", ["ip_blog", "ip_social"]),
    multi("E-posta ve etkinlik planı", ["ip_mail", "ip_events"]),
    multi("Reklam kampanya kayıtları", ["ip_gads", "ip_meta"]),
    auto("mk_dist", "Yayım ve dağıtım"),
    multi("Hukuk ve iş gücü", ["ip_legal"]),
    auto("ip_measure", "İçerik ölçümü"),
    S("Plan dosyası ve dışa aktarım", "İçerik planının dışa aktarım biçimi.", ["~mk_planfile"]),
]
DOCS.append({"id": "icerik", "ad": "İçerik Stratejisi Sunumu", "okuyucu": "İçerik ekibi, ajans, yönetim",
             "siklik": "Dönem başında (çeyreklik / yıllık)", "gizlilik": "İç kullanım", "slaytlar": ic})

# 8. Satış Stratejisi ve Satış Kanalları ---------------------------------------
mp = ["mk_mp_trendyol", "mk_mp_hepsiburada", "mk_mp_n11", "mk_mp_ciceksepeti", "mk_mp_pazarama", "mk_mp_pttavm", "mk_mp_idefix",
      "mk_mp_dolap", "mk_amazon", "mk_etsy", "mk_mp_ebay"]
edu = [x for x in SEC_ORDER if x.startswith("mk_edu_")]
fl = [x for x in SEC_ORDER if x.startswith("mk_fl_")]
tut = [x for x in SEC_ORDER if x.startswith("mk_tut_")]
job = [x for x in SEC_ORDER if x.startswith("mk_job_")]
sa = [
    S("Kapak", "Satış stratejisi ve kanallar.", ["~oc_identity"]),
    P("Hedef müşteri"),
    auto("si_scope", "Satış hedef kitleleri"), auto("si_icp", "İdeal müşteri profili ve hedef hesaplar"), auto("si_b2c_icp", "Tüketici hedef profili"),
    P("Satış istihbaratı"),
    auto("si_signals", "Satın alma sinyalleri"), auto("mk_prospect", "Aday bulma ve soğuk erişim kuralları"), auto("si_enrich", "Veri zenginleştirme ve doğrulama"),
    P("Kitleye özel satış kanalları"),
    auto("si_b2c", "Tüketici satışı ve izinli veri"), auto("si_b2g", "Kamu satışı ve ihale"), auto("si_channel", "Bayi ve iş ortağı kanalı"), auto("si_donors", "Bağışçı geliştirme"),
    P("Pazar yerleri ve portallar"),
    platform("Pazar yeri mağazaları", "si_sellers", mp, "Mağaza durumu, listeleme kuralları, fiyat-stok eşitleme, reklam; platform başına."),
    platform("İlan ve hizmet portalları", "si_portals", ["mk_sales_portals", "mk_mp_letgo"], "Portal hesapları, ilan kuralları, doğrulama."),
    S("İlan portalı modülü ve EİDS", "Kendi sitesinde ilan modülü varsa doğrulama kuralları (ayrıntı Web Projesi Sunumu’nda).", ["~biz_listings"]),
    platform("Freelancer platformları", "si_freelance", fl, "Profil, satış ve işe alım kuralları."),
    platform("Online eğitim platformları", "si_edu", edu, "Eğitmen hesabı, kurs, fiyat ve gelir kuralları."),
    platform("Özel ders ve mentorluk platformları", "si_tutoring", tut, "Profil ve ders kuralları."),
    platform("İşe alım platformları", "si_hiring", job, "İşveren hesabı ve ilan kuralları (işveren markası)."),
    P("Satış operasyonu"),
    S("CRM ve satış süreci", "Huni aşamaları, CRM katmanları, dış CRM senkronu (Web Projesi’ndeki CRM modülü).", ["~biz_crm"]),
    auto("si_outreach", "Soğuk erişim dizileri ve ölçüm"), auto("si_leads", "Potansiyel müşteri adayları"),
    auto("mk_quote", "Fiyat teklifi"), auto("mk_deck", "Sunum standardı (bütün sunumlar için ortak)"),
    multi("LinkedIn hesabı ve erişim", ["ln_account"]),
    auto("si_playbook", "Satış oyun kitabı ve Claude talimatları"), auto("si_profiles", "Şirket ve dizin profilleri"),
    S("Rakibe karşı satış kartları", "Her doğrudan rakip için satış kartı (Rakip Analizi’nden).", ["~mk_comp"], tekrar="Her doğrudan rakip için bir slayt"),
]
DOCS.append({"id": "satis", "ad": "Satış Stratejisi ve Satış Kanalları", "okuyucu": "Satış ekibi, yönetim",
             "siklik": "Yılda bir + kanal eklenince", "gizlilik": "İç kullanım", "slaytlar": sa})

# 9. Rakip Analizi ------------------------------------------------------------
rk = [
    S("Ne değişti", "Son analizden bu yana rakip hamleleri ve tehdit seviyesindeki değişim.", ["~mk_comp"],
      veri=["Rakip Analizi kayıtları (önceki dönem)", "Meta Reklam Kütüphanesi", "Google Reklam Şeffaflık Merkezi", "Ahrefs / Semrush"]),
    S("Rakip evreni", "Rakip listesi: doğrudan, dolaylı, alternatif, yeni giren.", ["oc_rivals"]),
    S("Analiz kuralları", "Rakip evreni, toplanacak bilgiler, kanıt kuralı, öncelik, yöntem, sıklık.", ["mk_comp"]),
    S("Konum haritası", "Seçilen iki eksende rakiplerin ve markanın yeri.", ["~mk_comp", "~oc_rivals"]),
    S("Rakip profil kartı", "Kimler, hedef kitle, ürünler, fiyat, kanallar, mesaj, güçlü / zayıf yanlar, son 90 gün, tehdit.", ["~mk_comp"],
      tekrar="Her doğrudan rakip için bir slayt"),
    S("Ürün, özellik ve fiyat karşılaştırması", "Bizim ürünlerimiz ile rakiplerinki; tarihli ve kaynaklı.", ["~oc_market", "~vp_products"]),
    S("Organik arama görünürlüğü", "Sıralama, görünürlük payı, trafik tahmini, otorite, kelime ve bağlantı açığı.", ["rv_seo", "vp_gap", "mk_st_research"],
      veri=["Ahrefs / Semrush / Similarweb (tahmin etiketiyle)", "Search Console (bizim trafik)"]),
    S("Ücretli reklamlar ve sosyal medya", "Rakip reklam takibi kuralları ve bulgular.", ["rv_ads"],
      veri=["Meta Reklam Kütüphanesi", "Google Reklam Şeffaflık Merkezi", "LinkedIn Reklam Kütüphanesi", "TikTok Creative Center"]),
    S("Yapay zekâ cevaplarında görünürlük", "Rakiplerin yapay zekâ cevaplarında bahsedilme ve kaynak gösterilme payı.", ["yz_monitor", "mk_st_rank:mk_st_ai_vis"],
      veri=["Ahrefs Brand Radar / Semrush AI Visibility"]),
    S("İtibar ve marka dinleme", "Yorum puanları, şikâyetler, bahsedilme ve duygu.", ["mk_listen"], veri=["Google İşletme Profili", "Şikayetvar", "dinleme aracı"]),
    S("Kaybedilen satışlar", "Hangi fırsat hangi rakibe, hangi nedenle kaybedildi.", ["~biz_crm"], veri=["CRM: kaybedilen rakip, kaybetme nedeni (yeni alan)"]),
    S("SWOT", "Analizin özeti olarak güçlü / zayıf yanlar, fırsatlar, tehditler.", []),
    S("Karşı aksiyonlar", "Öncelik, sorumlu, termin; Aktivite Planı’na aktarılır.", ["ip_rivals"]),
    S("Satış kartı", "Rakibe karşı satış kartı (Satış sunumunda da kullanılır).", ["~mk_comp"], tekrar="Her doğrudan rakip için bir sayfa"),
]
DOCS.append({"id": "rakip", "ad": "Rekabet ve Rakip Analizi", "okuyucu": "Yönetim, pazarlama, satış",
             "siklik": "Rakip Analizi’ndeki güncelleme sıklığı kararına göre (çeyreklik önerilir); aylık rapora 1–2 sayfalık bülten",
             "gizlilik": "İç kullanım", "turevler": "Tam analiz, aylık bülten, tek rakip derin inceleme, satış kartı", "slaytlar": rk})

# 10. Google, Meta, LinkedIn ve Yapay Zekâ Kurulum Raporu ---------------------
kr = [
    P("Google"),
    auto("gg_scope", "Kapsam, hesaplar ve erişim"), auto("gg_cloud", "Google Cloud projesi, faturalandırma ve API’ler"),
    multi("Onay modu ve Tag Manager", ["gg_consent", "gg_gtm"]), auto("gg_ga4", "Google Analytics 4"),
    multi("Google Ads hesabı ve Merchant Center", ["gg_ads", "gg_mc"]), auto("gg_looker", "Looker Studio"),
    auto("gg_report", "Google kurulum planı ve doğrulama"),
    P("Meta"),
    multi("Kapsam, rıza ve ölçüm", ["mt_scope", "mt_pixel"]), multi("Reklam hesabı ve katalog", ["mt_ads", "mt_catalog"]),
    auto("mt_report", "Meta kurulum planı ve doğrulama"),
    P("LinkedIn ve yapay zekâ"),
    multi("LinkedIn ölçümü ve uygulama promptu", ["ln_measure", "ln_report"]),
    auto("yz_report", "Yapay zekâ kurulum planı"),
    P("Ölçüm sözlüğü"),
    S("Ölçüm ve raporlama kuralları", "Ölçülecek veriler, rapor ritmi, dönüşüm olayları, reklam KPI’ları, metrik sözlüğü, UTM, rapor çıktıları.", ["mk_measure"]),
    S("Kurulum doğrulama kontrol listesi", "Her servisin doğrulama adımı ve durumu.", ["~gg_report", "~mt_report"]),
]
DOCS.append({"id": "kurulum", "ad": "Google, Meta ve Ölçüm Kurulum Raporu", "okuyucu": "Pazarlama ve geliştirme ekibi, ajans",
             "siklik": "Kurulumda + değişiklikte", "gizlilik": "İç kullanım", "slaytlar": kr})

# 11. Aktivite Planı ------------------------------------------------------------
ap = [
    S("Kapak ve plan dönemi", "Planın dönemi ve son güncelleme.", ["~vp_scope", "~mk_plan"]),
    S("Kısa vade: 0–90 gün", "Haftalık aksiyonlar, sorumlu, termin; her ay bir ay ileri kayar.", ["vp_owners", "ip_rivals"]),
    S("Orta vade: 3–12 ay", "Çeyreklik hedefler, kampanya takvimi, bütçe.", ["vp_promos", "vp_aw_periods", "vp_geo_budget"]),
    S("Uzun vade: 1–3 yıl", "Stratejik yön, yeni pazar ve ürünler, marka konumu.", ["mk_plan", "vp_i18n"]),
    S("Kanal planları", "Google, Meta, LinkedIn / TikTok, diğer kanallar, içerik ve bağlantı planlarının dönemlere yayılmış hâli.", ["vp_google", "vp_meta", "vp_social_ads", "vp_other_ch", "vp_content", "vp_links"]),
    S("Riskler ve B planı", "Planı bozabilecek riskler ve karşılıkları.", ["vp_risk"]),
    S("Plan takibi: hedef ve gerçekleşen", "Dönüşümün tek doğru kaynağı, ilişkilendirme kuralları, aylık performans kaydı.", ["vp_results"]),
    S("Plan onayı ve değişiklik kaydı", "Onay akışı, değişiklik kayıtları.", ["vp_governance"]),
    S("Fırsat havuzu", "Henüz plana alınmamış fikirler.", ["vp_pool"]),
    S("Uygulama promptları", "Planın her bölümünü uygulatan promptlar.", ["vp_report"]),
]
DOCS.append({"id": "aktivite", "ad": "Pazarlama ve Satış Aktivite Planı", "okuyucu": "Ekip, yönetim",
             "siklik": "Kısa vade her ay, orta vade çeyreklik, uzun vade yıllık", "gizlilik": "İç kullanım", "slaytlar": ap})

# 12. Aylık Faaliyet Raporu ------------------------------------------------------
GA = "GA4 (Google Analytics MCP)"
ar = [
    S("Kapak", "Dönem, karşılaştırma dönemleri, veri kesim ve teslim tarihi, hazırlayan / onaylayan.", ["mk_measure:mk_report_rhythm,mk_report_outputs", "~vp_scope"]),
    S("Yönetici özeti", "Dört ana sayı + olumlu / dikkat / risk maddeleri.", [], veri=["sipariş sistemi", "CRM", "reklam faturaları"]),
    S("Hedef ve gerçekleşen", "Yıllık hedeflerin aylık payı ile gerçekleşen; durum eşikleri.", ["vp_scope:vp_targets,vp_values,vp_value_basis", "vp_results"], veri=["sipariş sistemi", "CRM", "Search Console"]),
    S("Ciro ve satış", "Ciro (KDV hariç), sipariş, ortalama sepet; iade ve iptal.", [], veri=["sipariş sistemi / muhasebe"]),
    S("Web trafiği ve davranış", "Oturum, kullanıcı, etkileşim, kanal dağılımı, açılış sayfaları; ısı haritası bulguları.", ["analytics"], veri=[GA, "Microsoft Clarity / Hotjar"]),
    S("Organik arama", "Tıklama, gösterim, tıklama oranı, konum; kazanan / kaybeden sorgu ve sayfalar; dizine ekleme sorunları.", ["mk_st_report:mk_st_report_set", "~gg_gsc"],
      veri=["Search Console (BigQuery toplu aktarım)", "Bing Webmaster", "Yandex Webmaster"]),
    S("SEO görünürlüğü ve otorite", "Takip edilen kelimeler, görünürlük payı, bağlantılar, teknik sağlık.", ["mk_st_rank", "mk_st_scope:mk_st_primary"], veri=["Ahrefs / Semrush (esas araç)"]),
    S("Yapay zekâ görünürlüğü", "Bahsedilme ve kaynak gösterilme; rakiplerle pay.", ["yz_monitor"], veri=["Ahrefs Brand Radar / Semrush AI Visibility", "Bing AI Performance"]),
    S("Ücretli reklamlar özeti", "Kanal bazında harcama, sonuç, reklam getirisi.", ["mk_measure:mk_measure_scope,mk_ads_kpis", "~mk_ads"], veri=["Google Ads MCP", "Meta (Windsor.ai / Supermetrics)", "LinkedIn", "TikTok"]),
    S("Kanal ayrıntısı", "Kampanya, reklam grubu, arama terimi, kreatif ayrıntısı.", ["ip_gads", "ip_meta"], tekrar="Seçili her reklam kanalı için bir slayt",
      veri=["ilgili reklam platformu"]),
    S("Pazar yeri satışları ve reklamları", "Pazar yeri bazında satış, ciro, reklam.", ["~si_sellers"], veri=["pazar yeri satıcı paneli dışa aktarımı"]),
    S("Organik sosyal medya", "Takipçi, erişim, etkileşim, en iyi gönderiler.", ["~mk_social"], veri=["Metricool", "platform panelleri"]),
    S("E-posta ve SMS", "Gönderim, tıklama, abonelikten çıkma, ciro.", ["~mk_mail", "~mk_sms"], veri=["Mailchimp / Brevo / Klaviyo / HubSpot"]),
    S("İçerik üretimi", "Planlanan ve yayımlanan içerikler, performansları.", ["ip_measure", "~ip_blog", "~ip_social"]),
    S("Satış hunisi", "Talep → nitelikli → teklif → kazanılan; kaybedilen rakip ve neden; talep ayına göre görünüm.", ["biz_crm", "mk_measure:mk_metric_dict"], veri=["CRM MCP (yalnız toplu sayılar)"]),
    S("Marka dinleme", "Bahsedilme, duygu, öne çıkan haberler.", ["mk_listen"], veri=["Brand24 / Mention / Meltwater"]),
    S("Rakip bülteni", "Ayın rakip hamleleri (Rakip Analizi’nden kısa).", ["~rv_ads", "~mk_comp"]),
    S("Bütçe: plan ve harcanan", "Kanal bazında bütçe kullanımı, yeniden dağıtma önerisi.", ["vp_realloc", "~vp_geo_budget"], veri=["reklam faturaları"]),
    S("Kampanyalar ve özel günler", "Ay içindeki kampanyaların sonuçları.", ["~vp_promos", "~ip_days"]),
    S("Bilinirlik ölçümü", "Marka araması, doğrudan trafik, erişim (bilinirlik kampanyası varsa).", ["vp_aw_measure"], veri=["Search Console (marka sorguları)", GA]),
    S("Geçen ayın sözleri", "Önceki raporun “gelecek ay” maddeleri: yapıldı / kısmen / yapılmadı ve nedeni.", [], veri=["Rapor Kaydı"]),
    S("Öğrenilenler", "Testlerin ve değişikliklerin sonuçları.", ["vp_lift", "~vp_lp"]),
    S("Gelecek ay planı", "Taahhütler; Rapor Kaydı’na yazılır.", []),
    S("Onay bekleyen kararlar", "Bütçe, kanal, kampanya kararları.", []),
    S("Eksik veri ve notlar", "[VERİ YOK] bölümleri, modellenmiş veri, araçlar arası farklar.", []),
    S("Ek: metrik sözlüğü", "Bu raporda geçen metriklerin tanımı ve formülü.", ["mk_measure:mk_metric_dict,mk_utm,mk_utm_campaign,mk_conversions"]),
]
DOCS.append({"id": "aylik", "ad": "Aylık Faaliyet Raporu", "okuyucu": "Yönetim, ekip",
             "siklik": "Her ay; bir önceki takvim ayını raporlar (veri kesim + teslim günü kararıyla)", "gizlilik": "İç kullanım", "slaytlar": ar})

# 13. Ürün Performans Raporu ------------------------------------------------------
up = [
    S("Özet", "Toplam ciro, en iyi ve en zayıf 5 ürün, ürün hedeflerine göre durum.", ["vp_products"]),
    S("Ürün portföy tablosu", "Gösterim → görüntüleme → sepet / talep → ödeme / teklif → satış → ciro; değişimler.", ["oc_market:oc_services", "ip_products"],
      veri=["Search Console + Merchant Center", "GA4 e-ticaret olayları", "CRM", "sipariş sistemi"]),
    S("Ürün hunisi", "Adımlar arası dönüşüm, en büyük kayıp, olası nedenler, aksiyon.", [], tekrar="A önceliğindeki her ürün için bir slayt",
      veri=["GA4 e-ticaret olayları (ürün kimliğiyle)", "sipariş sistemi"]),
    S("Ürün konumu matrisi", "Görüntüleme × dönüşüm; dört bölgede öneri.", []),
    S("Kanal × ürün", "Hangi kanal hangi ürünü sattı.", [], veri=["sipariş sistemi (UTM)", "CRM (ilk temas)"]),
    S("Ciro yoğunlaşması", "Cironun %80’ini getiren ürünler.", []),
    S("Ürün bazında reklam verimliliği", "Harcama, reklam getirisi, katkı payı (marjla).", ["~vp_products"], veri=["Google Ads ürün raporu", "Meta katalog kırılımı", "pazar yeri reklam paneli"]),
    S("Kapasite, stok ve sezon uyarıları", "Kapasitesi dolu ürünün reklamı, sezon dışı ürünler.", ["~vp_products"]),
    S("Ürün bazında aksiyonlar", "Dijital Pazarlama Sunumu ve Aktivite Planı’na aktarılır.", []),
]
DOCS.append({"id": "urunperf", "ad": "Ürün Performans Raporu", "okuyucu": "Yönetim, pazarlama, satış",
             "siklik": "Her ay (aylık raporla aynı veri kaydı)", "gizlilik": "İç kullanım", "slaytlar": up})

# 14. Yatırımcı Sunumu ------------------------------------------------------------
yt = [
    S("Kapak ve tek cümlelik özet", "Ne yapıyoruz, kime, neden şimdi.", ["project_brief:project_summary,sector,operating_region"]),
    S("Problem", "Çözülen problem ve büyüklüğü.", ["project_brief:project_purpose,project_problems"]),
    S("Çözüm ve ürün", "Ürün / hizmetler, nasıl çalışır.", ["~oc_market", "~mk_prod"]),
    S("Pazar büyüklüğü", "Toplam, ulaşılabilir ve hedeflenen pazar; yöntem ve kaynak.", [], veri=["yeni karar: pazar büyüklüğü yöntemi"]),
    S("İş modeli", "Gelir modeli, fiyatlama, birim ekonomisi.", ["project_brief:business_model", "biz_subscription"]),
    S("Büyüme göstergeleri", "Ciro, büyüme, müşteri, müşteri edinme maliyeti, yaşam boyu değer.", [], veri=["muhasebe / sipariş sistemi", "CRM", "reklam faturaları"]),
    S("Rekabet", "Konum haritası ve fark (Rakip Analizi’nden).", ["~mk_comp"]),
    S("Pazara giriş planı", "Kanallar ve büyüme planı (Dijital Pazarlama Sunumu’ndan).", ["~mk_plan"]),
    S("Ekip", "Kurucular ve kilit roller.", ["mk_labor"]),
    S("Finansal projeksiyon", "3–5 yıl gelir ve gider varsayımları.", [], veri=["yeni karar: finansal projeksiyon"]),
    S("Yatırım talebi ve kullanımı", "Tutar, aşama, fonların kullanımı, kilometre taşları.", [], veri=["yeni karar: yatırım aşaması, tutar, kullanım"]),
    S("Kapanış ve iletişim", "", ["~oc_contact"]),
]
DOCS.append({"id": "yatirimci", "ad": "Yatırımcı Sunumu", "okuyucu": "Yatırımcı", "siklik": "Gerektiğinde; yatırım sonrası aylık / çeyreklik bilgilendirme notu",
             "gizlilik": "Gizli", "slaytlar": yt})

# Kurumsal Kimlik Paketi (2026-12-16, kullanıcı isteği: "marka sunumu marka kurumsal kimliğindeki renk kodu ve marka
# fontu ile hazırlanmalı, promptlarda bu bilgi de olmalı") — bütün belgeler bu kararlarla biçimlenir, her prompta KİMLİK bloğu girer.
KIMLIK = [
    ("Renk kodları (HEX)", ["brand_color_primary", "brand_color_secondary", "brand_color_accent", "brand_color_dark", "brand_color_light",
                            "brand_color_neutral", "brand_color_success", "brand_color_warning", "brand_color_error", "brand_color_info"]),
    ("Palet, ton skalası ve baskı renkleri", ["oc_palette", "brand_palette_scale", "brand_neutral", "brand_status_colors", "oc_color_print"]),
    ("Fontlar ve tipografi", ["brand_font_heading", "brand_font_body", "oc_font_office", "brand_font_style", "brand_font_source",
                              "brand_type_scale", "brand_type_rules", "font_cyrillic", "font_arabic"]),
    ("Logo", ["oc_logo", "oc_logo_files", "oc_assets_url", "brand_logo_variants", "brand_logo_rules", "brand_logo_specs", "kt_logo_scale"]),
    ("Biçim öğeleri", ["brand_radius", "brand_spacing", "brand_shadow", "brand_border_width", "brand_icons"]),
    ("Kreatif kurallar", ["kt_color_ratio", "kt_backgrounds", "kt_text_on_image", "kt_type_rules", "kt_grid", "kt_hierarchy",
                          "kt_text_amount", "kt_devices", "kt_illustration", "kt_icons", "kt_dataviz"]),
    ("Sunum standardı", ["mk_deck_ratio", "mk_deck_outputs", "mk_deck_notes"]),
    ("Dil ve ses", ["brand_tone", "brand_address", "oc_pronounce"]),
]
for _, ids in KIMLIK:
    for x in ids:
        if x not in FBYID:
            sys.exit(f"Kimlik paketinde bilinmeyen karar: {x}")
KIMLIK_DUZEY = {  # zorunlu: kimlik eksikse belge üretilmez · uygulanır: eksikse nötr yedek + kapakta uyarı
    "web": "zorunlu", "marka": "zorunlu", "kreatif": "zorunlu", "urun": "zorunlu", "dijital": "zorunlu", "yatirimci": "zorunlu",
    "seo": "uygulanır", "icerik": "uygulanır", "satis": "uygulanır", "rakip": "uygulanır", "kurulum": "uygulanır",
    "aktivite": "uygulanır", "aylik": "uygulanır", "urunperf": "uygulanır",
}
RENK_ROLLERI = [
    ("Kapak, bölüm ayracı zemini", "Ana renk (ya da Koyu renk); üstündeki metin Açık renk"),
    ("İçerik slaytı zemini", "Açık renk; kart / blok zemini Açık rengin bir tonu"),
    ("Başlık ve gövde metni", "Koyu renk; ikincil metin Nötr grinin koyu tonu"),
    ("Önemli sayı, eylem çağrısı, vurgu", "Vurgu (CTA) rengi"),
    ("Grafik serileri", "Sırasıyla Ana, İkincil, Vurgu, sonra palet tonları; aynı metrik bütün belgelerde aynı renk"),
    ("Durum etiketleri (raporlar)", "Başarı = hedefte / olumlu, Uyarı = dikkat / hedefe yakın, Hata = risk / hedefin altında, Bilgi = not; renk yanında her zaman yazı"),
    ("Çizgi, ayırıcı, pasif öğe", "Nötr gri"),
    ("Baskı / basılı PDF", "Baskı Renk Kodları (CMYK)"),
]
PROMPT_KIMLIK = """KURUMSAL KİMLİK — Cortex’ten (Ortak Bilgiler › Marka Görünümü, Kurumsal Kimlik, Kreatif Tasarım). Bu değerlerin dışında renk ya da font kullanma.
Renk kodları (HEX): Ana {brand_color_primary} · İkincil {brand_color_secondary} · Vurgu (CTA) {brand_color_accent}
  Koyu {brand_color_dark} · Açık {brand_color_light} · Nötr {brand_color_neutral}
  Durum: Başarı {brand_color_success} · Uyarı {brand_color_warning} · Hata {brand_color_error} · Bilgi {brand_color_info}
  Ton skalası: {brand_palette_scale} · Baskı (CMYK): {oc_color_print}
Renk rolleri: kapak ve bölüm ayracı zemini Ana (metin Açık) · içerik zemini Açık · başlık ve metin Koyu · önemli sayı ve eylem çağrısı Vurgu ·
  grafik serileri Ana → İkincil → Vurgu → palet tonları · durum etiketleri durum renkleriyle ve her zaman yazıyla · çizgiler Nötr.
Fontlar: başlık {brand_font_heading} · metin {brand_font_body} · PPTX / Google Slides’ta font yoksa ya da gömülemiyorsa {oc_font_office}
  Kaynak / yükleme: {brand_font_source} · tipografi ölçeği: {brand_type_scale} · kurallar: {brand_type_rules}
Logo: {oc_logo} · varyasyon dosyaları: {oc_logo_files} · kullanım kuralları: {brand_logo_rules} · ölçüler: {brand_logo_specs}
  Koyu zeminde koyu zemin versiyonu; logo yeniden renklendirilmez, efekt eklenmez.
Biçim: köşe {brand_radius} · boşluk {brand_spacing} · gölge {brand_shadow} · ikon {brand_icons} · renk oranı {kt_color_ratio} · veri görselleştirme {kt_dataviz}
Slayt: oran {mk_deck_ratio} · çıktılar {mk_deck_outputs} · konuşmacı notu {mk_deck_notes} · ses tonu {brand_tone}, hitap {brand_address}
Kurallar: metin / zemin kontrastı en az 4,5:1 (büyük başlıkta 3:1); tutmayan renk çiftini kullanma, raporun sonunda bildir.
  Bir kimlik değeri boşsa yerine [KİMLİK EKSİK: <karar adı>] yaz; {kimlik_duzeyi}"""

# Belge dışı: slayt üretmeyen, modülün ayar / veri katmanını besleyen kararlar
BELGE_DISI = {
    # kayıt / görünüm bölümleri (karar içermez)
}

# ---------------------------------------------------------------- çözümleme
def parse(src):
    ref = src.startswith("~")
    src = src.lstrip("~")
    if ":" in src:
        sid, fl = src.split(":", 1)
        ids = fl.split(",")
    else:
        sid, ids = src, None
    if sid not in SEC:
        sys.exit(f"Bilinmeyen bölüm: {sid}")
    fields = FLD[sid] if ids is None else [FBYID[x] for x in ids]
    for f in fields:
        if f.get("section") != sid:
            sys.exit(f"{f['id']} {sid} bölümünde değil")
    return sid, fields, ref


cover = defaultdict(list)       # field id -> [(doc, slide no)]
seccover = defaultdict(set)     # section id -> {doc ids}
seccover_ref = defaultdict(set)
for doc in DOCS:
    n = 0
    for sl in doc["slaytlar"]:
        if "kisim" in sl:
            continue
        n += 1
        sl["no"] = n
        sl["kaynak"] = []
        for src in sl["src"]:
            sid, fields, ref = parse(src)
            (seccover_ref if ref else seccover)[sid].add(doc["id"])
            sl["kaynak"].append({"bolum": sid, "ad": SEC[sid]["name"], "atif": ref,
                                 "kararlar": [] if ref else [{"id": f["id"], "etiket": f.get("label", "")} for f in fields]})
            if not ref:
                for f in fields:
                    cover[f["id"]].append((doc["id"], n))
        k = sum(len(x["kararlar"]) for x in sl["kaynak"])
        sl["tahmini_slayt"] = max(1, math.ceil(k / 12)) if k else 1

# Rapor menüsünün kendi bölümleri (sub "report") modül ayarıdır: belgeye slayt olarak girmez, kapsama sayılmaz.
MODUL = [sid for sid in SEC_ORDER if SEC[sid].get("sub") == "report"]
for doc in DOCS:
    for sl in doc["slaytlar"]:
        for x in sl.get("src", []):
            if x.lstrip("~").split(":")[0] in MODUL:
                sys.exit(f"Rapor menüsü bölümü belgeye bağlanamaz: {x}")
all_f = [f["id"] for f in D["fields"] if f.get("section") not in MODUL]
acik = [f for f in D["fields"] if f["id"] not in cover and f.get("section") not in MODUL]
bos_bolum = [sid for sid in SEC_ORDER if not FLD[sid] and sid not in MODUL]
acik_bolum = [sid for sid in SEC_ORDER if FLD[sid] and sid not in seccover and sid not in MODUL]

# ---------------------------------------------------------------- çıktı
def md():
    L = []
    A = L.append
    A("# Rapor & Sunum Modülü — Tam İçerik Haritası")
    A("")
    A("> Üretildi: `python3 -I docs/rapor-sunum/harita_uret.py` (elle düzenleme; betiği değiştir ve yeniden çalıştır). "
      "Kaynak: `web-proje-gelistirme.html` DATA. Tasarım ve açık kararlar: [README.md](README.md).")
    A("")
    tot_sl = sum(sum(s.get("tahmini_slayt", 0) for s in d["slaytlar"] if "kisim" not in s) for d in DOCS)
    A(f"Cortex: **{len(SEC_ORDER) - len(MODUL)} bölüm, {len(all_f)} karar.** Haritada {len(DOCS)} belge, "
      f"{sum(1 for d in DOCS for s in d['slaytlar'] if 'kisim' not in s)} slayt tanımı (tekrarlananlar hariç tahmini **{tot_sl}** slayt).")
    A("")
    A(f"**Kapsama:** {len(all_f) - len(acik)} / {len(all_f)} karar en az bir slayta bağlı"
      + (f"; açıkta kalan {len(acik)} karar aşağıda." if acik else "; açıkta kalan karar yok.")
      + f" Karar içermeyen kayıt / görünüm bölümleri ({len(bos_bolum)}): " + ", ".join(f"`{x}`" for x in bos_bolum) + ".")
    A("")
    A("Okuma: her slaytta **Kararlar** = slaytı besleyen Cortex kararları (bölüm › karar etiketleri; kimlikler JSON’da). "
      "*Atıf* = bölüme yalnız değinilir, kararları başka slaytta listelenir. **Veri** = bağlı araçlardan gelen dönem verisi. "
      "Gizli (showIf koşulu sağlanmayan) ya da boş kararlar slayta girmez; boşlar “karar bekliyor” listesine düşer. "
      "Her kararın slayttaki metni: seçilen değer + “ne zaman doğru seçim” (`scenario`) + “nasıl görünür” (`example`).")
    A("")
    A("## Belgeler")
    A("")
    A("| # | Belge | Okuyucu | Sıklık | Slayt tanımı | Tahmini slayt | Bağlı karar |")
    A("|---|---|---|---|---|---|---|")
    for j, d in enumerate(DOCS, 1):
        sls = [s for s in d["slaytlar"] if "kisim" not in s]
        kk = len({k["id"] for s in sls for x in s["kaynak"] for k in x["kararlar"]})
        A(f"| {j} | [{d['ad']}](#{j}-{d['id']}) | {d['okuyucu']} | {d['siklik']} | {len(sls)} | {sum(s['tahmini_slayt'] for s in sls)} | {kk} |")
    A("")
    A("## Ortak: Kurumsal Kimlik Paketi")
    A("")
    A("Bütün belgeler Cortex’teki kurumsal kimlik kararlarıyla biçimlenir; her belgenin promptuna aşağıdaki **KİMLİK** bloğu girer. "
      "Dışa dönük belgelerde **zorunlu** (kimlik eksikse belge üretilmez, hazırlık panelinde eksik karar olarak görünür); "
      "iç belgelerde **uygulanır** (eksikse nötr yedek görünüm + kapakta “kurumsal kimlik eksik” uyarısı).")
    A("")
    for g, ids in KIMLIK:
        A(f"- **{g}:** " + ", ".join(f"{FBYID[x].get('label')} (`{x}`)" for x in ids))
    A("")
    A("| Öğe | Kullanılacak kimlik değeri |")
    A("|---|---|")
    for r, v in RENK_ROLLERI:
        A(f"| {r} | {v} |")
    A("")
    A("Promptlardaki kimlik bloğu (süslü parantezler Cortex değerleriyle dolar):")
    A("")
    A("```text")
    A(PROMPT_KIMLIK)
    A("```")
    A("")
    A("`{kimlik_duzeyi}` zorunlu belgelerde: “Ana renk, başlık fontu, metin fontu ya da logo boşsa belgeyi üretme; eksikleri listele.” "
      "Diğerlerinde: “Eksik değer için nötr yedek kullan ve kapağa ‘kurumsal kimlik eksik’ notu koy.”")
    A("")
    for j, d in enumerate(DOCS, 1):
        A(f"## {j}. {d['ad']} <a id=\"{j}-{d['id']}\"></a>")
        A("")
        A(f"- **Okuyucu:** {d['okuyucu']} · **Sıklık:** {d['siklik']} · **Gizlilik:** {d['gizlilik']}"
          f" · **Kurumsal kimlik:** [{KIMLIK_DUZEY[d['id']]}](#ortak-kurumsal-kimlik-paketi)")
        if d.get("turevler"):
            A(f"- **Türevler:** {d['turevler']}")
        A("")
        for sl in d["slaytlar"]:
            if "kisim" in sl:
                A(f"#### — {sl['kisim']} —")
                A("")
                continue
            ek = f" · ≈{sl['tahmini_slayt']} slayt" if sl["tahmini_slayt"] > 1 else ""
            A(f"**{j}.{sl['no']} {sl['baslik']}**{ek}" + (f" · *{sl['tekrar']}*" if sl["tekrar"] else ""))
            if sl["amac"]:
                A(f"- Amaç: {sl['amac']}")
            kar = [x for x in sl["kaynak"] if not x["atif"]]
            atf = [x for x in sl["kaynak"] if x["atif"]]
            for x in kar:
                A(f"- Kararlar — **{x['ad']}** (`{x['bolum']}`, {len(x['kararlar'])}): " + ", ".join(k["etiket"] for k in x["kararlar"]))
            if atf:
                A("- Atıf: " + ", ".join(f"{x['ad']} (`{x['bolum']}`)" for x in atf))
            if sl["veri"]:
                A("- Veri: " + " · ".join(sl["veri"]))
            A("")
    A("## Ters dizin: bölüm → belgeler")
    A("")
    A("| Bölüm | Karar | Kararları listeleyen belgeler | Atıf yapan belgeler |")
    A("|---|---|---|---|")
    for sid in [x for x in SEC_ORDER if x not in MODUL]:  # Rapor menüsünün kendi bölümleri kapsam tablosuna girmez
        A(f"| {SEC[sid]['name']} (`{sid}`) | {len(FLD[sid])} | {', '.join(sorted(seccover[sid])) or '—'} | {', '.join(sorted(seccover_ref[sid] - seccover[sid])) or '—'} |")
    A("")
    if acik:
        A("## Açıkta kalan kararlar")
        A("")
        for f in acik:
            A(f"- `{f['id']}` {f.get('label')} — {SEC[f['section']]['name']}")
        A("")
    return "\n".join(L) + "\n"


open(os.path.join(CIKTI, "ICERIK-HARITASI.md"), "w", encoding="utf-8").write(md())
out = {"uretildi": "2026-12-16", "bolum": len(SEC_ORDER) - len(MODUL), "karar": len(all_f), "acik": [f["id"] for f in acik],
       "kimlik_paketi": [{"grup": g, "kararlar": ids} for g, ids in KIMLIK], "kimlik_duzeyi": KIMLIK_DUZEY,
       "renk_rolleri": RENK_ROLLERI, "prompt_kimlik": PROMPT_KIMLIK,
       "belgeler": [{k: v for k, v in d.items()} for d in DOCS]}
for d in out["belgeler"]:
    for s in d["slaytlar"]:
        s.pop("src", None)
json.dump(out, open(os.path.join(CIKTI, "icerik-haritasi.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# Arayüz için sıkıştırılmış harita (docs/rapor-sunum/arayuz_ekle.py v26-report.js'e yazar):
# belge = {id, ad, ok(uyucu), sk(sıklık), gz(gizlilik), km(kimlik düzeyi), sl:[[başlık, amaç, [karar], [atıf bölümü], [veri], tekrar] | ["§", kısım]]}
mini = {"kimlik": [[g, ids] for g, ids in KIMLIK], "roller": RENK_ROLLERI, "belgeler": []}
for d in DOCS:
    sl = []
    for x in d["slaytlar"]:
        if "kisim" in x:
            sl.append(["§", x["kisim"]])
            continue
        sl.append([x["baslik"], x["amac"], [k["id"] for y in x["kaynak"] if not y["atif"] for k in y["kararlar"]],
                   [y["bolum"] for y in x["kaynak"] if y["atif"]], x.get("veri") or [], x.get("tekrar") or ""])
    mini["belgeler"].append({"id": d["id"], "ad": d["ad"], "ok": d["okuyucu"], "sk": d["siklik"], "gz": d["gizlilik"],
                             "km": KIMLIK_DUZEY[d["id"]], "sl": sl})
json.dump(mini, open(os.path.join(CIKTI, "rapor-haritasi.min.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(f"belge {len(DOCS)} · karar {len(all_f)} · bağlı {len(all_f) - len(acik)} · açık {len(acik)} · açık bölüm {len(acik_bolum)}")
for sid in acik_bolum:
    print("  açık bölüm:", sid, SEC[sid]["name"], len(FLD[sid]))
for f in acik:
    if f["section"] not in acik_bolum:
        print("  açık karar:", f["section"], f["id"], f.get("label"))
