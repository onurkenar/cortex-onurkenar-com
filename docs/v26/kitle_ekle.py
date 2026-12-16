#!/usr/bin/env python3
"""10. Satış — B2C Tüketici Hedef Profili ve kitleye göre görünürlük (2026-12-16, kullanıcı kararları; VERİ tarafı).
Kod tarafı: docs/v26/kitle_kod.py (<script id="v26-kitle"> + v26-overlap.js / v26-sales.js / v26-rivals.js).

1) Yeni bölüm si_b2c_icp "Tüketici Hedef Profili (B2C)" — Hedef Müşteri & Segmentler grubunda si_icp'nin hemen arkasında
   (DATA sırası = menü / kural / prompt sırası; kodlar sıradan yeniden üretilir). Bütün alanlar si_audiences ∋ b2c:
   si_b2c_criteria (Hedef Tüketici Ölçütleri, mk_income'dan öneri), si_b2c_segments (Tüketici Segmentleri, kayıt),
   si_b2c_exclude (Hedef Dışı Tüketiciler), si_b2c_priority (Segment Önceliği Kuralı), si_b2c_target (Aylık Yeni Müşteri Hedefi).
2) Hedef hesaplar: si_accounts, si_contacts, si_icp_exclude koşulundan nonprofit çıkar (b2b, b2g, channel; bağışçı hedefi
   si_donors'ta). si_icp ve si_leads hideEmpty (hiçbir kararı görünmeyen bölüm menüden düşer).
3) Sinyal ayrımı: si_signals / si_signal_sources / si_signal_sla etiketleri "(B2B)"; si_b2c_signals si_b2c'den si_signals
   bölümüne taşınır (kimlik ve kayıt aynı), yeni etiket ve 6 yeni seçenek, yanında si_b2c_signal_sources ve si_b2c_signal_sla.
4) Görünürlük: oc_b2bdirs yalnız b2b / b2g / channel'da; si_target_meetings koşulundan b2c çıkar; ip_leads ve üç seçenek
   (si_channels.linkedin, si_metrics.meetings, si_playbook_parts.accounts) "audHide" taşır — kitle seçimi boş değilse ve
   yalnız bu değerlerden oluşuyorsa gizlenir (v26-kitle.js; boş projede davranış aynı). Kayıtlı değerler silinmez (§34).

Kullanım:  python3 -I docs/v26/kitle_ekle.py <html> [--undo]
Zincirde platform_bolum_ekle.py'den sonra. Kayıt: DATA.kitleKit = {"before": {codes, hideEmpty, fields: değişen alanların
özgün hali, sigIndex}} — geri alma yeni bölüm / alanları siler, değişen alanları, kodları ve si_b2c_signals'ın yerini birebir geri yükler.
"""
import json, sys

KIT = "kitleKit"
AUD = "si_audiences"
B2C = [{"field": AUD, "in": ["b2c"]}]
REG = "docs/ajan-kaydi/AGENT_REGISTRY.json"
SEG = "poz:pazarlama:market_research_analytics/musteri-icgoruleri-muduru/segmentasyon-uzmani"
ANL = "poz:satis:08.01/gelir-operasyonlari/satis-surecleri-analisti"
KVK = "poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani"
EPM = "poz:pazarlama:marketing_operations_crm_martech/crm-ve-lead-yonetimi-muduru/e-posta-pazarlama-uzmani"
LRT = "poz:satis:08.01/gelir-operasyonlari/lead-yonlendirme-uzmani"
D_ = "2026-12-16"
TRIG = "taşınma, düğün, doğum, mezuniyet…"
LAW = ("Özel nitelikli kişisel veri (sağlık, din, mezhep, etnik köken, siyasi düşünce, cinsel hayat, biyometrik ve genetik veri vb.) "
       "hedefleme ölçütü olarak kullanılmaz; reşit olmayanlara doğrudan satış hedefi konmaz.")


def o(v, l, ex, sc, eg, rd):
    return {"value": v, "label": l, "explanation": ex, "scenario": sc, "example": eg, "ruleDetail": rd}


SECTION = {"id": "si_b2c_icp", "code": "", "name": "Tüketici Hedef Profili (B2C)",
           "desc": "Tüketicilere (B2C) satışta hedef tüketicinin hangi ölçütlerle tanımlanacağını, tüketici segmentlerini, ulaşılmayacak tüketicileri, segment öncelik kuralını ve aylık yeni müşteri hedefini belirler",
           "en": "B2C Consumer Target Profile", "icon": "◍", "group": "Satış", "area": "marketing", "sub": "sales",
           "navGroup": "Hedef Müşteri & Segmentler", "hideEmpty": True}

GUIDE = {"purpose": "İdeal Müşteri Profili firmalar (B2B) içindir; tüketiciye satışta hedef kişi yaş, yaşam evresi, gelir, konum ve tetikleyici olaylarla tanımlanır. Bu bölüm tüketici segmentlerini, hiç ulaşılmayacak tüketicileri ve segmentlerin hangi ölçüye göre önceliklendirileceğini belirler. Kitle notları, persona sayısı ve gelir segmenti Pazarlama › Hedef Kitle'den gelir; segment adları persona adlarıyla aynı yazılır.",
         "criteria": ["Segmentler gerçek müşteri ve sipariş verisine mi dayanıyor, yoksa varsayıma mı? Veri varsa ölçütler ondan çıkarılmalıdır.",
                      "Her segmentin bir tetikleyici olayı ve ulaşılacağı izinli bir kanalı var mı?",
                      "Hedef dışı tüketiciler (18 yaş altı, izin vermemiş ya da İYS'de ret vermiş kişiler) bütün kampanya listelerinden otomatik çıkarılıyor mu?"],
         "pitfalls": ["Sağlık, din, etnik köken gibi özel nitelikli verilerle hedefleme yapmak (KVKK m. 6; reklam platformları da yasaklar).",
                      "Reşit olmayanları doğrudan satış hedefi yapmak.",
                      "Segment adlarını pazarlamadaki persona adlarından farklı yazmak: plan, reklam ve satış raporları birbirini tutmaz."],
         "resources": [{"title": "İYS — İleti Yönetim Sistemi", "url": "https://iys.org.tr/", "note": "Tüketiciye e-posta, SMS ve arama ile ticari ileti için onayın kaydedildiği resmî sistem."},
                       {"title": "Ticaret Bakanlığı — Ticari Elektronik İletiler", "url": "https://ticaret.gov.tr/ic-ticaret/ticari-elektronik-iletiler/genel-bilgiler", "note": "Telefon, çağrı merkezi, otomatik arama, e-posta ve SMS ticari elektronik ileti kapsamındadır."},
                       {"title": "KVKK — Üçüncü kişilerden elde edilen kişisel verilerin reklam ve pazarlama amaçlı kullanılması (21.07.2026)", "url": "https://www.kvkk.gov.tr/Icerik/8830/ucuncu-kisilerden-elde-edilen-kisisel-verilerin-reklam-ve-pazarlama-amacli-kullanilmasina-iliskin-kamuoyu-duyurusu", "note": "Üçüncü kişiden alınan iletişim bilgisi pazarlamada tek başına hukuki dayanak değildir."}]}

CRIT_OPTS = [
    o("age", "Yaş aralığı", "Hedef tüketicinin yaş aralığı (yalnız 18 yaş ve üstü).", "Ürün belirli yaş grubuna hitap ediyorsa.", "25–40 yaş.",
      "Hedef yaş aralığı segmentlerde yazılır; 18 yaş altı hedeflenmez."),
    o("life_stage", "Yaşam evresi", "Öğrenci, yeni evli, ebeveyn, emekli gibi yaşam evresi.", "İhtiyaç yaşam evresine göre değişiyorsa.", "Yeni ebeveynler.",
      "Yaşam evresi segment tanımında kullanılır; evre kişinin kendi beyanından ya da izinli veriden çıkarılır."),
    o("income", "Gelir düzeyi", "Fiyat segmentine uygun gelir düzeyi; Pazarlama › Gelir / Fiyat Segmenti ile aynı.", "Fiyat seviyesi satın almayı belirliyorsa.", "Üst-orta gelir.",
      "Gelir düzeyi Pazarlama › Gelir / Fiyat Segmenti ile tutarlı yazılır; gelir tahmini için özel nitelikli veri kullanılmaz."),
    o("location", "Bölge / konum", "Hizmet verilen il, ilçe ya da bölge.", "Teslimat ya da hizmet bölgesi sınırlıysa.", "İstanbul Avrupa yakası.",
      "Konum hedefi Ortak Bilgiler › Hizmet Coğrafyası ile aynıdır; hizmet bölgesi dışı hedeflenmez."),
    o("trigger_event", f"Tetikleyici olay ({TRIG})", "Satın alma ihtiyacını doğuran yaşam olayları.", "Ürün belirli olaylarda alınıyorsa.", "Taşınan aileler için ev tekstili.",
      "Tetikleyici olaylar segment kartında yazılır; olay yalnız kişinin kendi verdiği ya da izinli bilgiden çıkarılır."),
    o("frequency", "Satın alma sıklığı", "Tüketicinin ne sıklıkla alışveriş yaptığı.", "Tekrar satın alma önemliyse.", "Ayda bir sipariş veren müşteriler.",
      "Satın alma sıklığı sipariş geçmişinden ölçülür ve segment önceliğinde kullanılır."),
    o("channel_device", "Kanal / cihaz alışkanlığı", "Tüketicinin alışveriş yaptığı kanal ve cihaz.", "Kanal yatırımı seçilecekse.", "Mobil uygulamadan sipariş verenler.",
      "Kanal ve cihaz alışkanlığı analitik ve sipariş verisinden çıkarılır; ölçüm çerez rızasına bağlıdır."),
    o("interests", "İlgi alanları", "Ürünle ilgili hobi ve ilgi alanları.", "Ürün bir ilgi alanına hitap ediyorsa.", "Outdoor ve kamp.",
      "İlgi alanı yalnız ürünle ilgili, özel nitelikli olmayan konularla tanımlanır."),
]

SEG_COLS = [{"id": "ad", "label": "Segment adı", "type": "text", "placeholder": "Persona adıyla aynı"},
            {"id": "kim", "label": "Kim", "type": "text", "placeholder": "Yaş, yaşam evresi, konum"},
            {"id": "ihtiyac", "label": "İhtiyacı", "type": "text"},
            {"id": "tetik", "label": "Tetikleyici olay", "type": "text", "placeholder": TRIG},
            {"id": "kanal", "label": "Kanal", "type": "text", "placeholder": "Site, uygulama, mağaza …"},
            {"id": "sepet", "label": "Ortalama sepet", "type": "text", "placeholder": "₺"},
            {"id": "oncelik", "label": "Öncelik", "type": "select", "options": [{"value": "high", "label": "Yüksek"}, {"value": "mid", "label": "Orta"}, {"value": "low", "label": "Düşük"}]}]

NEW_FIELDS = [
    {"id": "si_b2c_criteria", "label": "Hedef Tüketici Ölçütleri", "en": "Consumer Targeting Criteria", "type": "multiselect", "agents": [SEG, EPM],
     "showIf": B2C, "explanation": "Hedef tüketicinin hangi ölçütlerle tanımlanacağını belirler. Firma ölçütleri (ICP) burada değil İdeal Müşteri Profili'ndedir.",
     "rule": "Hedef tüketici şu ölçütlerle tanımlanır: {labels}. " + LAW, "scenario": "Tüketicilere satış yapılıyorsa.",
     "example": "Yaş aralığı, yaşam evresi, konum ve tetikleyici olay.", "options": CRIT_OPTS,
     "recommend": {"field": "mk_income", "map": {"budget": ["income", "frequency"], "mid": ["income"], "upper": ["income", "interests"], "premium": ["income", "interests", "life_stage"]}}},
    {"id": "si_b2c_segments", "label": "Tüketici Segmentleri", "en": "Consumer Segments", "type": "records", "agents": [SEG, ANL], "showIf": B2C,
     "explanation": "Satışın hedeflediği tüketici segmentleri: kim oldukları, ihtiyaçları, tetikleyici olay, kanal, ortalama sepet ve öncelik. Segment adı Pazarlama'daki persona adıyla aynıdır.",
     "rule": "Tüketici segmentleri: {rows}. Segment adları Pazarlama › Hedef Kitle'deki persona adlarıyla aynı yazılır.",
     "scenario": "Birden çok tüketici grubuna satış yapılıyorsa.", "example": "Yeni ebeveynler | 28–38 yaş, büyükşehir | güvenli ürün | doğum | mobil uygulama | 1.200 ₺ | Yüksek.",
     "addLabel": "Segment ekle", "layout": "cards", "summaryCols": ["kim", "tetik", "oncelik"], "columns": SEG_COLS},
    {"id": "si_b2c_exclude", "label": "Hedef Dışı Tüketiciler", "en": "Excluded Consumers", "type": "multiselect", "agents": [KVK, SEG], "showIf": B2C,
     "explanation": "Satış ve kampanya listelerinden her zaman çıkarılacak tüketicileri belirler.", "rule": "Şu tüketiciler hedeflenmez ve listelerden çıkarılır: {labels}.",
     "scenario": "Tüketicilere satış yapılıyorsa.", "example": "18 yaş altı, İYS'de ret vermiş kişiler ve hizmet bölgesi dışı.",
     "options": [
         o("minors", "18 yaş altı", "Reşit olmayanlar doğrudan satış hedefi olamaz.", "Her tüketici satışında.", "Yaş beyanı 18'den küçükse kayıt kampanyaya alınmaz.",
           "18 yaş altı kişiler doğrudan satış ve kampanya hedefi yapılmaz; yaş bilgisi biliniyorsa listelerden çıkarılır."),
         o("no_consent", "İzin vermemiş / İYS'de ret", "Ticari ileti onayı olmayan ya da İYS'de ret veren kişiler.", "E-posta, SMS ya da arama yapılıyorsa.", "Gönderimden önce İYS sorgusu.",
           "İzin vermemiş ya da İYS'de ret vermiş kişiye ticari ileti gönderilmez; ret bütün araçlarda bastırılır."),
         o("out_of_area", "Hizmet bölgesi dışı", "Teslimat ya da hizmet verilmeyen bölgedeki kişiler.", "Hizmet bölgesi sınırlıysa.", "Teslimat yapılmayan ildeki kişiler reklamda hariç tutulur.",
           "Hizmet bölgesi dışındaki kişiler reklam ve kampanya hedefinden çıkarılır."),
         o("abuse", "Suistimal / iade geçmişi", "Kötüye kullanım ya da olağan dışı iade geçmişi olan müşteriler.", "İade ya da kampanya suistimali yaşanıyorsa.", "Kupon suistimali yapan hesaplara kampanya gösterilmez.",
           "Suistimal ya da olağan dışı iade geçmişi olan müşteriler kampanya hedefinden çıkarılır; karar belgelenir ve itiraz yolu açık tutulur."),
         o("payment_risk", "Ödeme riski", "Ödeme sorunu ya da geri ödeme (chargeback) geçmişi olanlar.", "Kapıda ödeme ya da taksit varsa.", "Geri ödeme talebi açan hesaplara kapıda ödeme kapatılır.",
           "Ödeme riski taşıyan müşteriler riskli ödeme yöntemleri ve kampanyalardan çıkarılır; değerlendirme yalnız sipariş ve ödeme kaydına dayanır.")]},
    {"id": "si_b2c_priority", "label": "Segment Önceliği Kuralı", "en": "Segment Priority Rule", "type": "select", "agents": [ANL, SEG], "showIf": B2C,
     "explanation": "Tüketici segmentlerinin hangi ölçüye göre sıralanacağını belirler.", "rule": "Tüketici segmentleri şu ölçüye göre önceliklendirilir: {label}.",
     "scenario": "Birden çok segment varsa ve bütçe sınırlıysa.", "example": "Yaşam boyu değeri en yüksek segment önce.",
     "options": [
         o("ltv", "Yaşam boyu değer (LTV)", "Müşterinin ilişki boyunca bıraktığı toplam kâr.", "Tekrar satın alma yüksekse.", "Abonelik ve tekrar siparişli ürünler.",
           "Segmentler yaşam boyu değere göre sıralanır; değer sipariş geçmişinden hesaplanır."),
         o("first_order", "İlk sipariş değeri", "İlk siparişin ortalama tutarı.", "Tekrar satın alma düşükse.", "Mobilya, beyaz eşya.",
           "Segmentler ilk sipariş değerine göre sıralanır."),
         o("conversion", "Dönüşüm oranı", "Ziyaret ya da talepten satışa dönme oranı.", "Trafik bol, dönüşüm düşükse.", "Kampanya sayfası dönüşümleri.",
           "Segmentler dönüşüm oranına göre sıralanır; oran aynı ölçüm tanımıyla karşılaştırılır."),
         o("cac", "Müşteri kazanma maliyeti (CAC)", "Bir müşteriyi kazanmanın ortalama maliyeti; düşük olan önce.", "Reklam bütçesi sınırlıysa.", "Kazanma maliyeti en düşük segment önce.",
           "Segmentler müşteri kazanma maliyetine göre (düşükten yükseğe) sıralanır.")]},
    {"id": "si_b2c_target", "label": "Aylık Yeni Müşteri Hedefi", "en": "Monthly New Customer Target", "type": "number", "unit": "müşteri", "min": 0, "max": 10000000,
     "agents": [ANL], "showIf": B2C, "explanation": "Tüketici satışından her ay kazanılması hedeflenen yeni müşteri sayısı.",
     "rule": "Aylık yeni müşteri hedefi: {value}; hedef segment önceliğine ve müşteri kazanma maliyetine göre her çeyrek güncellenir.",
     "scenario": "Satış hedefleri belirlenmişse.", "example": "Ayda 400 yeni müşteri."},
]

B2C_SIG_NEW = [
    o("checkout_abandon", "Ödeme sayfasında terk", "Ödeme adımına gelip satın almayı tamamlamama.", "E-ticarette.", "Ödeme adımında çıkan izinli müşteriye hatırlatma.",
      "Ödeme sayfasında terk sinyali yalnız izinli müşteriye hatırlatmaya çevrilir."),
    o("wishlist", "Favori / istek listesine ekleme", "Ürünü favoriye ya da istek listesine ekleme.", "Sitede favori listesi varsa.", "Favorideki ürün indirime girince bildirim.",
      "Favori / istek listesi sinyali fiyat ya da stok değişiminde izinli bildirime çevrilir."),
    o("compare", "Ürün karşılaştırma", "Ürün karşılaştırma aracını kullanma.", "Sitede karşılaştırma varsa.", "Karşılaştırılan ürünlerle ilgili rehber içerik.",
      "Ürün karşılaştırma sinyali bilgi içeriği ya da canlı destek teklifine çevrilir."),
    o("campaign_click", "Kampanya ileti tıklaması (izinli)", "İzinli e-posta ya da SMS kampanyasındaki bağlantıya tıklama.", "İzinli ileti gönderiliyorsa.", "Tıklayıp satın almayanlara ikinci ileti.",
      "Kampanya ileti tıklaması yalnız izinli iletilerde ölçülür; tıklama sonrası ileti sıklık sınırına uyar."),
    o("live_chat", "Canlı destek / WhatsApp sorusu", "Canlı destek ya da WhatsApp'tan ürün sorusu.", "Canlı destek ya da WhatsApp varsa.", "Soru soran müşteriye aynı gün dönüş.",
      "Canlı destek ve WhatsApp soruları satış fırsatı olarak işaretlenir; yanıt kişinin başlattığı kanaldan verilir."),
    o("life_event", f"Yaşam olayı tetikleyicisi ({TRIG})", "Kişinin kendi beyan ettiği yaşam olayı.", "Ürün yaşam olaylarında alınıyorsa.", "Taşındığını formda belirten müşteriye ev paketi.",
      "Yaşam olayı tetikleyicisi yalnız kişinin kendi beyanından ya da izinli veriden alınır; olay adları Tüketici Hedef Profili'ndeki tetikleyici olaylarla aynıdır."),
]

B2C_SRC = {"id": "si_b2c_signal_sources", "label": "Tüketici Sinyal Kaynakları (B2C)", "en": "Consumer Signal Sources (B2C)", "type": "multiselect", "agents": [EPM, LRT],
           "explanation": "Tüketici satın alma sinyallerinin hangi kaynaklardan toplanacağını belirler.", "rule": "Tüketici sinyalleri şu kaynaklardan toplanır: {labels}.",
           "scenario": "Tüketici satın alma sinyalleri izlenecekse.", "example": "Site analitiği, CRM ve sipariş geçmişi, canlı destek.",
           "options": [
               o("analytics", "Site / uygulama analitiği", "Site ve uygulamadaki davranış ölçümü.", "Analitik kurulu ise.", "Sepet ve ödeme adımı olayları.",
                 "Site ve uygulama analitiği sinyalleri yalnız çerez rızası veren ziyaretçilerden toplanır."),
               o("email_sms", "E-posta ve SMS etkileşimi (izinli)", "İzinli e-posta ve SMS iletilerindeki açma ve tıklamalar.", "İzinli ileti gönderiliyorsa.", "Kampanya tıklamaları.",
                 "E-posta ve SMS etkileşimi yalnız İYS'de izni olan alıcılardan ölçülür."),
               o("crm_orders", "CRM ve sipariş geçmişi", "Müşteri kaydı ve geçmiş siparişler.", "CRM ya da sipariş verisi varsa.", "Son siparişten bu yana geçen süre.",
                 "CRM ve sipariş geçmişi sinyalleri mevcut müşteri ilişkisi kapsamında kullanılır."),
               o("loyalty", "Sadakat programı", "Puan, seviye ve kampanya katılımı.", "Sadakat programı varsa.", "Puanı dolmak üzere olan üyeler.",
                 "Sadakat programı sinyalleri üyelik şartlarında açıklanan amaçlarla kullanılır."),
               o("pos", "Mağaza / POS", "Fiziksel mağaza satış kayıtları.", "Fiziksel mağaza varsa.", "Mağazadan alıp çevrim içi dönmeyenler.",
                 "Mağaza / POS verisi müşteri kimliğiyle yalnız aydınlatma yapılmış ve izin alınmışsa eşleştirilir."),
               o("chat", "Canlı destek ve WhatsApp", "Canlı destek ve WhatsApp konuşmaları.", "Canlı destek ya da WhatsApp varsa.", "Ürün ve fiyat soruları.",
                 "Canlı destek ve WhatsApp konuşmaları satış sinyali olarak etiketlenir; konuşma içeriği saklama kurallarına göre tutulur.")]}

B2C_SLA = {"id": "si_b2c_signal_sla", "label": "Tüketici Sinyalinden Temasa Süre (B2C)", "en": "Consumer Signal-to-Contact Time (B2C)", "type": "select", "agents": [LRT, EPM],
           "explanation": "Tüketici sinyali geldikten sonra ne kadar sürede temas kurulacağını belirler.", "rule": "Tüketici sinyalinden temasa süre: {label}.",
           "scenario": "Tüketici satın alma sinyalleri izlenecekse.", "example": "Sepet terkinde 1 saat içinde izinli hatırlatma.",
           "options": [
               o("instant", "Anında otomatik", "Sinyal gelir gelmez otomatik ileti.", "Pazarlama otomasyonu varsa.", "Ödeme terkinde anında e-posta.",
                 "Tüketici sinyalleri pazarlama otomasyonuyla anında, izinli kanaldan ve sıklık sınırına uyularak ele alınır."),
               o("1h", "1 saat", "Bir saat içinde temas.", "Sinyal sayısı ekip kapasitesine uygunsa.", "Canlı destek sorusuna 1 saat içinde dönüş.",
                 "Tüketici sinyallerine 1 saat içinde, izinli kanaldan dönülür."),
               o("24h", "24 saat", "Bir gün içinde temas.", "Satın alma kararı uzun sürüyorsa.", "Fiyat alarmı sonrası ertesi gün ileti.",
                 "Tüketici sinyallerine 24 saat içinde, izinli kanaldan dönülür.")]}

SIG_RULE = " Davranış sinyali yalnız çerez rızası ve İYS izni varsa temasa çevrilir; özel nitelikli veri sinyal olarak kullanılmaz."
LABELS = {"si_signals": "Kurumsal Satın Alma Sinyalleri (B2B)", "si_signal_sources": "Kurumsal Sinyal Kaynakları (B2B)",
          "si_signal_sla": "Kurumsal Sinyalden Temasa Süre (B2B)", "si_b2c_signals": "Tüketici Satın Alma Sinyalleri (B2C)"}
NO_NP = ["si_accounts", "si_contacts", "si_icp_exclude"]
AUDHIDE_OPT = {"si_channels": "linkedin", "si_metrics": "meetings", "si_playbook_parts": "accounts"}
TOUCH = ["si_accounts", "si_contacts", "si_icp_exclude", "si_signals", "si_signal_sources", "si_signal_sla", "si_b2c_signals",
         "oc_b2bdirs", "ip_leads", "si_target_meetings", "si_channels", "si_metrics", "si_playbook_parts"]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path, undo = sys.argv[1], "--undo" in sys.argv[2:]
    h = open(path, encoding="utf-8").read()
    i = h.index("const DATA=") + len("const DATA=")
    D, j = json.JSONDecoder().raw_decode(h, i)

    if KIT in D:  # önceki uygulamayı birebir geri al
        b = D[KIT]["before"]
        D["sections"] = [s for s in D["sections"] if s["id"] != "si_b2c_icp"]
        for s, c in zip(D["sections"], b["codes"]):
            s["code"] = c
        for s in D["sections"]:
            if s["id"] in b["hideEmpty"]:
                s.pop("hideEmpty", None)
        new = {f["id"] for f in NEW_FIELDS} | {B2C_SRC["id"], B2C_SLA["id"]}
        F = [f for f in D["fields"] if f["id"] not in new]
        old = b["fields"]
        F = [old.get(f["id"], f) for f in F]
        mv = next(f for f in F if f["id"] == "si_b2c_signals")
        F.remove(mv)
        F.insert(b["sigIndex"], mv)
        D["fields"] = F
        D["sectionGuides"].pop("si_b2c_icp", None)
        del D[KIT]
    if undo:
        open(path, "w", encoding="utf-8").write(h[:i] + json.dumps(D, ensure_ascii=False) + h[j:])
        print("geri alındı")
        return

    assert "si_b2c_icp" not in D["sectionGuides"]
    S, F = D["sections"], D["fields"]
    SI = {s["id"]: s for s in S}
    FI = {f["id"]: f for f in F}
    before = {"codes": [s["code"] for s in S], "hideEmpty": [k for k in ("si_icp", "si_leads") if not SI[k].get("hideEmpty")],
              "fields": {k: json.loads(json.dumps(FI[k])) for k in TOUCH if k in FI},
              "sigIndex": [f["id"] for f in F].index("si_b2c_signals")}
    for k in ("si_b2c_icp",):
        assert k not in SI
    for f in NEW_FIELDS + [B2C_SRC, B2C_SLA]:
        assert f["id"] not in FI, f["id"]
    for t in TOUCH:
        assert t in FI, t
    aud = {o["value"] for o in FI[AUD]["options"]}
    assert aud == {"b2b", "b2c", "b2g", "channel", "marketplace", "nonprofit"}, aud

    # ajanlar kayıtta var mı
    R = json.load(open(REG, encoding="utf-8"))
    ims = {x for d in R["definitions"] for x in (d.get("implementations") or [])}
    for f in NEW_FIELDS + [B2C_SRC, B2C_SLA]:
        for a in f["agents"]:
            assert a in ims, (f["id"], a)
        for k in ("label", "en", "explanation", "rule", "scenario", "example"):
            assert f.get(k), (f["id"], k)
        for op in f.get("options", []):
            for k in ("value", "label", "explanation", "scenario", "example", "ruleDetail"):
                assert op.get(k), (f["id"], op.get("value"), k)
    mi = {o["value"] for o in FI["mk_income"]["options"]}
    rec = NEW_FIELDS[0]["recommend"]
    assert set(rec["map"]) == mi and all(set(v) <= {o["value"] for o in CRIT_OPTS} for v in rec["map"].values())

    # 1) bölüm + alanlar
    sec = dict(SECTION)
    S.insert([s["id"] for s in S].index("si_icp") + 1, sec)
    last = max(k for k, f in enumerate(F) if f["section"] == "si_icp")
    for n, f in enumerate(NEW_FIELDS):
        g = json.loads(json.dumps(f))
        g["section"] = "si_b2c_icp"
        F.insert(last + 1 + n, g)
    D["sectionGuides"]["si_b2c_icp"] = GUIDE
    SI["si_icp"]["hideEmpty"] = True
    SI["si_leads"]["hideEmpty"] = True

    # 2) hedef hesaplar
    for k in NO_NP:
        c = FI[k]["showIf"]
        assert c == [{"field": AUD, "in": ["b2b", "b2g", "channel", "nonprofit"]}], (k, c)
        FI[k]["showIf"] = [{"field": AUD, "in": ["b2b", "b2g", "channel"]}]

    # 3) sinyaller
    for k, v in LABELS.items():
        FI[k]["label"] = v
    bs = FI["si_b2c_signals"]
    assert bs["section"] == "si_b2c" and bs["showIf"] == B2C
    assert not ({o["value"] for o in bs["options"]} & {o["value"] for o in B2C_SIG_NEW})
    bs["options"] += json.loads(json.dumps(B2C_SIG_NEW))
    bs["rule"] = bs["rule"] + SIG_RULE
    bs["explanation"] = "Tüketicinin satın almaya yakın olduğunu gösteren davranışlar. Kurumsal (B2B) sinyaller bu bölümün üstündeki kararlardadır."
    F.remove(bs)
    bs["section"] = "si_signals"
    sla = [k for k, f in enumerate(F) if f["id"] == "si_signal_sla"][0]
    allv = [o["value"] for o in bs["options"]]
    extra = []
    for f in (B2C_SRC, B2C_SLA):
        g = json.loads(json.dumps(f))
        g["showIf"] = B2C + [{"field": "si_b2c_signals", "in": allv}]
        g["section"] = "si_signals"
        extra.append(g)
    F[sla + 1:sla + 1] = [bs] + extra

    # 4) görünürlük
    assert "showIf" not in FI["oc_b2bdirs"]
    FI["oc_b2bdirs"]["showIf"] = [{"field": AUD, "in": ["b2b", "b2g", "channel"]}]
    assert "showIf" not in FI["ip_leads"] and "audHide" not in FI["ip_leads"]
    FI["ip_leads"]["audHide"] = ["b2c", "nonprofit"]
    tm = FI["si_target_meetings"]["showIf"]
    assert tm == [{"field": AUD, "in": ["b2b", "b2c", "channel", "marketplace", "nonprofit"]}], tm
    FI["si_target_meetings"]["showIf"] = [{"field": AUD, "in": ["b2b", "channel", "marketplace", "nonprofit"]}]
    for fid, v in AUDHIDE_OPT.items():
        op = next(x for x in FI[fid]["options"] if x["value"] == v)
        assert "audHide" not in op and "showIf" not in op and "showIfAny" not in op
        op["audHide"] = ["b2c"]

    # kodlar sıradan; aynı (area, group, navGroup) bitişikliği
    for n, s in enumerate(S):
        s["code"] = "%02d" % n
    seen, prev = set(), None
    for s in S:
        key = (s.get("area"), s.get("group"))
        if key != prev:
            assert key not in seen, ("grup bitişik değil", key, s["id"])
            seen.add(key)
            prev = key
    ids = [f["id"] for f in F]
    assert len(ids) == len(set(ids))
    secs = {s["id"] for s in S}
    assert all(f["section"] in secs for f in F)

    D[KIT] = {"before": before}
    js = json.dumps(D, ensure_ascii=False)
    assert "</script" not in js.lower() and "<!--" not in js
    open(path, "w", encoding="utf-8").write(h[:i] + js + h[j:])
    print("uygulandı: si_b2c_icp (5 karar), sinyal ayrımı (+2 karar, si_b2c_signals taşındı), görünürlük kuralları")


if __name__ == "__main__":
    main()
