#!/usr/bin/env python3
"""9. Kreatif Tasarım menüsünün kaynağı (2026-12-03). Elle yazılır; çıktı kreatif-tasarim.json → kt_ekle.py.

Kullanım: python3 -I docs/kreatif-tasarim/kaynak.py docs/kreatif-tasarim/kreatif-tasarim.json

Kullanıcı isteği (2026-12-03): "Kreatif tasarım ile ilgili (ortak bilgiler, kararlar gibi) bir bölüm oluştur, markanın çizgisini
oluşturan bir yapı kurmalıyız, örneğin bir reels videosu, instagram postu, broşür vb. Tüm görsel tasarım kural setlerini içeren
bir bölüm olmalı."

Pazarlama'daki Tasarım Teslim Standardı (mk_production), Video Üretimi (mk_video) ve Brief & Görsel Üretimi (mk_creative)
bölümleri 2026-12-03'te kullanıcı kararıyla bu menüye taşındı (MOVE; karar kimlikleri aynı).
Kapsam: markanın bütün kreatif çıktılarında (sosyal medya, video, reklam, e-posta, web görselleri, basılı ve mekân uygulamaları)
ortak görsel dili. Var olan kararlar tekrar edilmez, öneri ya da bağlamla bağlanır: renkler, fontlar, CMYK kodları, logo dosyaları
Ortak Bilgiler'de; logo varyasyonları / kullanım kuralları, ikon stili, görsel ve fotoğraf dili, ses tonu Kreatif Tasarım ›
Kurumsal Kimlik'te; platform ölçü tablosu, logo kullanımı, CTA konumu, F / Z deseni, teslim formatları ve dosya adlandırma bu menünün
Tasarım Teslim Standardı bölümünde; video türleri, altyazı dosyası, seslendirme ve video onayı Video Üretimi bölümünde.
Kaynak adresleri 2026-12-03'te açılarak doğrulandı (YouTube özel küçük resim önerisi 3840×2160, en az 640 px; Google Ads yüklenen
görüntülü reklam: GIF / JPG / PNG en çok 150 KB, animasyon en çok 30 sn, döngü 30 sn'de durur, GIF 5 FPS'den yavaş).
Platform arayüzünün kapladığı güvenli alan oranları resmî değil, başlangıç önerisidir; metinlerde öyle yazılır.
"""
import json
import sys

GROUP = "Kreatif Tasarım"
T = "poz:tasarim:"
AGENTS = {
    "CS": T + "19.01",
    "ST": T + "19.01/tasarim-yonetisimi-ve-standartlar/tasarim-standartlari-uzmani",
    "QA": T + "19.01/tasarim-yonetisimi-ve-standartlar/tasarim-kalite-analisti",
    "KS": T + "19.01/yaratici-strateji-ve-konsept-gelistirme/konsept-gelistirme-uzmani",
    "MB": T + "19.02/marka-kimligi-tasarimi/kidemli-marka-tasarimcisi",
    "GK": T + "19.02/marka-kimligi-tasarimi/gorsel-kimlik-uzmani",
    "RH": T + "19.02/marka-rehberi-ve-varlik-yonetimi/kidemli-marka-rehberi-uzmani",
    "MV": T + "19.02/marka-rehberi-ve-varlik-yonetimi/marka-varliklari-koordinatoru",
    "AD": T + "19.03/kampanya-ve-reklam-tasarimi/kidemli-art-direktor",
    "RT": T + "19.03/kampanya-ve-reklam-tasarimi/reklam-tasarimcisi",
    "SM": T + "19.03/dijital-ve-sosyal-medya-tasarimi/sosyal-medya-tasarimcisi",
    "DT": T + "19.03/dijital-ve-sosyal-medya-tasarimi/kidemli-dijital-tasarimci",
    "GT": T + "19.03/basili-materyal-ve-yayin-tasarimi/kidemli-grafik-tasarimci",
    "MZ": T + "19.03/basili-materyal-ve-yayin-tasarimi/mizanpaj-ve-baski-uzmani",
    "FO": T + "19.05/fotograf-ve-gorsel-icerik/kidemli-fotografci",
    "VE": T + "19.05/kurgu-post-produksiyon-ve-ses/kidemli-video-editoru",
    "SE": T + "19.05/kurgu-post-produksiyon-ve-ses/ses-tasarimi-ve-post-produksiyon-uzmani",
    "MO": T + "19.06/motion-graphics-ve-animasyon/kidemli-motion-designer",
    "AI": T + "19.06/yaratici-teknoloji-ve-uretken-yapay-zeka/uretken-yapay-zeka-tasarim-uzmani",
    "EV": T + "19.07/etkinlik-fuar-ve-mekansal-tasarim/fuar-ve-mekan-tasarimcisi",
    "TL": T + "19.08/yaratici-varlik-telif-ve-arsiv-yonetimi/telif-ve-lisans-koordinatoru",
    "KV": "poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani",
    "MK": "poz:pazarlama:marketing_strategy_brand/marka-yonetimi-muduru",
}


def o(value, label, explanation, scenario, example, rd=None, **kw):
    x = {"value": value, "label": label, "explanation": explanation, "scenario": scenario, "example": example}
    if rd:
        x["ruleDetail"] = rd
    x.update(kw)
    return x


def r(title, url, note):
    return {"title": title, "url": url, "note": note}


SOC = ["ig_post", "carousel", "story", "reels", "social_ads"]
VID = ["reels", "youtube"]
DIG = ["display", "email", "web", "social_ads"]
PRINT = ["brochure", "poster", "ooh", "event", "stationery", "packaging", "merch"]
F = lambda *v: [{"field": "kt_formats", "in": list(v)}]

W3 = "https://www.w3.org/WAI/"
CONTRAST = r("WCAG 2.2 — 1.4.3 Kontrast (Asgari)", W3 + "WCAG22/Understanding/contrast-minimum.html",
             "Metin ile zemin arasında en az 4,5:1, büyük yazıda (18 pt ya da 14 pt kalın) en az 3:1 kontrast; fotoğraf üzerindeki yazı da buna tabidir.")
IMGTEXT = r("WCAG 2.2 — 1.4.5 Metin Görselleri", W3 + "WCAG22/Understanding/images-of-text.html",
            "Web sayfasında bilgi metin olarak verilir; görsele gömülü metin yalnız logo gibi zorunlu durumlarda kullanılır.")
ALT = r("W3C WAI — Görsel eğitimleri (alternatif metin)", W3 + "tutorials/images/",
        "Bilgi taşıyan, işlevsel, süs ve karmaşık görsellerde alternatif metnin nasıl yazılacağı.")
FLASH = r("WCAG 2.2 — 2.3.1 Üç Yanıp Sönme", W3 + "WCAG22/Understanding/three-flashes-or-below-threshold.html",
          "Saniyede üçten fazla yanıp sönen içerik ışığa duyarlı epilepsi nöbetini tetikleyebilir; videoda ve animasyonda kaçınılır.")
CAPS = r("WCAG 2.2 — 1.2.2 Altyazılar (Önceden Kaydedilmiş)", W3 + "WCAG22/Understanding/captions-prerecorded.html",
         "Sesli videoda konuşma ve anlamlı seslerin altyazıyla verilmesi.")
YTTHUMB = r("YouTube Yardım — Özel küçük resim ekleme", "https://support.google.com/youtube/answer/72431",
            "Önerilen çözünürlük videoda 3840×2160, Shorts'ta 2160×3840; en az 640 px; JPG ya da PNG.")
YTCAP = r("YouTube Yardım — Altyazı ekleme", "https://support.google.com/youtube/answer/2734796",
          "Altyazı dosyası yükleme ve otomatik altyazıyı düzeltme.")
GADS = r("Google Ads Yardım — Yüklenen görüntülü reklam özellikleri", "https://support.google.com/google-ads/answer/1722096",
         "GIF / JPG / PNG en çok 150 KB; boyut listesi; animasyon en çok 30 sn, döngü 30 sn'de durur, GIF 5 FPS'den yavaş.")
IAB = r("IAB — New Ad Portfolio (Reklam Kreatifi Kılavuzu)", "https://www.iab.com/guidelines/iab-new-ad-portfolio/",
        "Görüntülü reklamlar için esnek oran tabanlı ölçüler, dosya ağırlığı ve kullanıcı deneyimi ilkeleri.")
TIKTOK = r("TikTok Ads Manager — In-Feed reklamlar", "https://ads.tiktok.com/help/article/video-ads-specifications",
           "Akış içi video reklamların biçim ve ölçü özellikleri; güncel değerleri reklam vermeden önce bu sayfadan kontrol edin.")
METAAI = r("Meta — Yapay zekâ ile üretilmiş içerik etiketleme yaklaşımı", "https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/",
           "Facebook, Instagram ve Threads'te yapay zekâ ile üretilmiş ya da değiştirilmiş gerçekçi görsel ve videoların etiketlenmesi.")
FIGMA = r("Figma — Kütüphane yayımlama", "https://help.figma.com/hc/en-us/articles/360025508373-Publish-a-library",
          "Renk, yazı, bileşen ve şablonların ekip kütüphanesi olarak yayımlanması ve güncellenmesi.")
FSEK = r("5846 sayılı Fikir ve Sanat Eserleri Kanunu", "https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=5846&MevzuatTur=1&MevzuatTertip=5",
         "Fotoğraf, illüstrasyon, müzik ve videonun kullanım hakları; lisanssız eser kullanılmaz.")
KVKK = r("6698 sayılı Kişisel Verilerin Korunması Kanunu", "https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=6698&MevzuatTur=1&MevzuatTertip=5",
         "Tanınabilir kişi görüntüsü kişisel veridir; görüntünün tanıtımda kullanımı için hukuki dayanak ve aydınlatma gerekir.")

SECTIONS = []

# 1 — Kapsam & Marka Çizgisi
SECTIONS.append({
 "id": "kt_scope", "name": "Kapsam & Marka Çizgisi", "en": "Creative Scope & Brand Line", "icon": "✎", "agents": ["CS", "KS", "MK"],
 "refs": ["mk_brand_name", "mk_slogan", "oc_tagline", "oc_logo", "brand_color_primary", "brand_color_secondary", "brand_color_accent", "brand_font_heading", "brand_font_body"],
 "desc": "Markanın hangi kreatif çıktıları üreteceğini seçer ve bütün çıktıları birbirine bağlayan marka çizgisini (konsept, görsel karakter, tutarlılık düzeyi) tanımlar; sonraki bölümler buradaki seçime göre açılır",
 "guide": {
  "purpose": "Bir Reels videosu, bir Instagram gönderisi, bir broşür ve bir billboard farklı ölçülerde ve farklı ortamlarda görülür; marka çizgisi bunların aynı markadan çıktığının ilk bakışta anlaşılmasını sağlar. Bu menü markanın bütün kreatif çıktılarında geçerli görsel kuralları tek yerde toplar: kompozisyon ve güvenli alanlar, kreatif tipografi ve renk kullanımı, grafik öğeler, fotoğraf yönetimi, hareket ve ses kimliği, sosyal medya şablonları, dijital reklam ve basılı uygulamalar, şablon sistemi ve kalite kontrol. Renkler, fontlar ve logo Ortak Bilgiler'den, logo kuralları ve ikon stili Kurumsal Kimlik'ten gelir; burada yeniden sorulmaz. Platform ölçü tablosu, logo ve CTA konumu, teslim formatları ve dosya adlandırma bu menünün Tasarım Teslim Standardı bölümünde, video türleri, senaryo, altyazı dosyası, seslendirme ve video onayı Video Üretimi bölümünde, brief biçimi, görsel kaynağı ve görsel bilgileri Brief & Görsel Üretimi bölümündedir (2026-12-03'te Pazarlama'dan taşındı).",
  "criteria": [
   "Logo, renk ve font kararları Ortak Bilgiler'de ve Kurumsal Kimlik'te tamamdır; kreatif kurallar bunların üstüne kurulur.",
   "Marka çizgisi tek cümleyle anlatılabilir ve her yeni kreatif bu cümleye göre değerlendirilir.",
   "Yalnız gerçekten üretilecek çıktılar seçilir; seçilmeyen format için kural yazılmaz, ekip boşuna şablon hazırlamaz.",
   "Tutarlılık düzeyi ekibin büyüklüğüne ve dış ajans kullanımına göre seçilir."],
  "pitfalls": [
   "Her kampanyada yeni bir görsel dil kurmak: takipçi gönderinin hangi markaya ait olduğunu adını okumadan anlayamaz.",
   "Kuralları yalnız web sitesi için yazıp sosyal medya, video ve basılı işleri tasarımcının yorumuna bırakmak.",
   "Referans markanın görselini ya da şablonunu birebir kopyalamak: hem telif hem marka karışıklığı riski.",
   "Konsepti soyut sıfatlarla bırakmak (“modern ve dinamik”): somut kurala çevrilmeyen konsept uygulanamaz."],
  "resources": [FIGMA, FSEK, CONTRAST]},
 "fields": [
  {"id": "kt_formats", "label": "Üretilecek Kreatif Çıktılar", "en": "Creative Outputs", "type": "multiselect",
   "explanation": "Markanın düzenli olarak üreteceği kreatif türleri. Sonraki bölümlerdeki kararlar yalnız seçilen çıktılar için açılır.",
   "scenario": "Pazarlama planında kullanılacak kanallara ve basılı ihtiyaçlara göre seçin; ileride eklemek mümkündür.",
   "example": "Instagram tek görsel, carousel, story ve Reels ile broşür seçilirse sosyal medya, video ve basılı bölümleri açılır; billboard kuralları sorulmaz.",
   "rule": "Markanın kreatif çıktıları: {labels}. Bu çıktıların hepsi aynı marka çizgisine, kompozisyon, tipografi, renk ve fotoğraf kurallarına uyar; listede olmayan bir format üretilecekse önce kural seti eklenir.",
   "recommend": [
    {"field": "mk_formats", "map": {"R": ["reels"], "C": ["carousel"], "T": ["ig_post"], "S": ["story"], "V": ["youtube"], "E": ["ig_post"]}},
    {"field": "mk_platforms", "map": {"youtube": ["youtube"], "instagram": ["ig_post"], "linkedin": ["ig_post"], "facebook": ["ig_post"], "tiktok": ["reels"]}},
    {"field": "mk_ads_channels", "map": {"meta": ["social_ads"], "tiktok": ["social_ads"], "linkedin": ["social_ads"], "pinterest": ["social_ads"], "x": ["social_ads"], "google": ["display"], "programmatic": ["display"], "microsoft": ["display"]}},
    {"field": "mk_mail_on", "map": {"true": ["email"]}},
    {"field": "mk_flyer_on", "map": {"true": ["brochure"]}},
    {"field": "mk_deck_on", "map": {"true": ["presentation"]}},
    {"field": "mk_video_on", "map": {"true": ["reels", "youtube"]}}],
   "options": [
    o("ig_post", "Sosyal medya tek görsel gönderi (Instagram, Facebook, LinkedIn)", "Akışta tek kare görünen gönderi; ölçü Tasarım Teslim Standardı › Platform Ölçü Tablosu'ndan.", "Düzenli sosyal medya paylaşımı yapılacaksa.", "Ürün duyurusu, ipucu ya da alıntı kartı."),
    o("carousel", "Carousel / kaydırmalı gönderi", "Birden çok kartın kaydırılarak okunduğu gönderi.", "Adım adım anlatım, liste ya da ürün serisi için.", "“5 adımda doğru ürün seçimi” başlıklı 7 kartlık gönderi."),
    o("story", "Story (Instagram, Facebook, WhatsApp durum)", "24 saatlik dikey tam ekran içerik.", "Günlük duyuru, anket ve kısa kampanya hatırlatmaları için.", "Bağlantı çıkartmalı “Yeni ürün” story serisi."),
    o("reels", "Reels / Shorts / TikTok dikey video", "Dikey (9:16) kısa video; sesli ve sessiz izlemeye uygun kurgulanır.", "Erişim ve keşfet hedefi olan markalar için.", "15 saniyelik ürün kullanımı videosu, altyazılı."),
    o("youtube", "YouTube yatay video ve küçük resim", "Yatay (16:9) uzun video, bölüm kapağı ve küçük resim (thumbnail).", "Eğitim, tanıtım ya da webinar videosu yayımlanacaksa.", "Aynı düzende tasarlanmış küçük resimleri olan eğitim serisi."),
    o("social_ads", "Sosyal medya reklam kreatifleri (Meta, TikTok, LinkedIn)", "Ücretli dağıtılan görsel ve video kreatifler; organik gönderiden farklı kuralları vardır.", "Sosyal medya reklamı verilecekse.", "Aynı mesajın üç farklı görselle test edilen reklam seti."),
    o("display", "Görüntülü reklam bannerları (Google Display, programatik)", "Sitelerde ve uygulamalarda gösterilen standart ölçülü bannerlar.", "Google Display ya da programatik reklam kullanılacaksa.", "300×250, 728×90 ve 320×50 ölçülerinde kampanya seti."),
    o("email", "E-posta bülteni ve kampanya görselleri", "Bülten başlığı, ürün görselleri ve kampanya bantları.", "Mailing yapılacaksa.", "Aylık bültenin üst görseli ve ürün kartları."),
    o("web", "Web sitesi görselleri (hero, banner, blog kapağı, paylaşım görseli)", "Sitede kullanılan kreatif görseller ve sosyal medyada bağlantı paylaşılınca görünen paylaşım görseli.", "Sitede kampanya bannerı, blog kapağı ya da paylaşım görseli üretilecekse.", "Her blog yazısı için aynı şablonda kapak ve 1200×630 paylaşım görseli."),
    o("presentation", "Sunum ve rapor görselleri", "Sunum ve raporların görsel dili; slayt akışı Pazarlama › Sunum'da.", "Satış, kurumsal tanıtım ya da rapor sunumu hazırlanacaksa.", "Kapak, bölüm ayırıcı ve grafik slaytları marka dilinde."),
    o("infographic", "İnfografik ve veri görselleştirme", "Rakam, süreç ya da karşılaştırmayı görselle anlatan içerik.", "Veri, istatistik ya da süreç anlatılacaksa.", "Hizmet sürecini 4 adımda anlatan infografik."),
    o("brochure", "Broşür, föy ve katalog", "Basılı ya da PDF olarak dağıtılan tanıtım dokümanları.", "Satış görüşmesi, fuar ya da mağazada dağıtım yapılacaksa.", "A4 üç kırımlı hizmet broşürü."),
    o("poster", "Afiş, poster ve el ilanı", "Tek sayfalık duyuru materyalleri.", "Etkinlik, mağaza içi ya da yerel duyuru yapılacaksa.", "Mağaza vitrini için A2 kampanya afişi."),
    o("ooh", "Açık hava (billboard, raket, durak, dijital ekran)", "Uzaktan ve kısa sürede okunan büyük format reklamlar.", "Açık hava reklamı planlanıyorsa.", "Otoyol billboardu: logo, tek cümle, kısa adres."),
    o("event", "Roll-up, fuar standı ve etkinlik materyalleri", "Etkinlik ve fuarlarda kullanılan büyük format ve mekân uygulamaları.", "Fuara katılım ya da etkinlik düzenlenecekse.", "85×200 cm roll-up ve fuar standı arka duvarı."),
    o("stationery", "Kurumsal kırtasiye (kartvizit, antetli kâğıt, zarf, dosya)", "Günlük yazışma ve tanışmada kullanılan kurumsal materyaller.", "Kurumsal kimlik uygulamaları hazırlanacaksa.", "Kartvizit, antetli kâğıt ve Word şablonu aynı dilde."),
    o("packaging", "Ambalaj, etiket ve ürün üstü uygulamalar", "Fiziksel ürünün kutusu, etiketi ve ürün üstü baskıları.", "Fiziksel ürün satılıyorsa.", "Ürün ailesinin renk kodlu etiketleri."),
    o("merch", "Promosyon ürünleri ve giyim", "Tişört, kupa, çanta, defter gibi marka uygulamaları.", "Etkinlik ve çalışan materyali üretilecekse.", "Tek renk logolu bez çanta ve ekip tişörtü.")]},
  {"id": "kt_concept", "label": "Kreatif Konsept (Marka Çizgisi)", "en": "Creative Concept", "type": "textarea", "words": 60,
   "placeholder": "Örnek: Sade beyaz zemin, bol boşluk ve tek vurgu rengiyle sakin bir uzmanlık hissi. Gerçek ekip ve müşteri fotoğrafları, kısa ve net başlıklar. Her kreatifte sağ altta logo ve marka şeklinden türeyen köşe öğesi bulunur.",
   "explanation": "Markanın bütün kreatiflerinde ortak olan görsel fikrin kısa tarifi. Tasarımcıya, ajansa ve yapay zekâ araçlarına verilecek ana cümledir.",
   "scenario": "Her zaman doldurun; soyut sıfatlar yerine görülebilir öğeler yazın (zemin, renk oranı, fotoğraf türü, sabit marka öğesi).",
   "example": "“Gece mavisi zemin, altın vurgu, tek ürün yakın planı, büyük serif başlık” — bu cümleyi okuyan her tasarımcı benzer bir kreatif üretir.",
   "rule": "Marka çizgisi (kreatif konsept): {value} Bütün kreatifler bu tarife göre tasarlanır ve değerlendirilir; bu tariften sapan kampanya fikri önce marka sorumlusunun onayına sunulur."},
  {"id": "kt_character", "label": "Görsel Karakter", "en": "Visual Character", "type": "multiselect",
   "explanation": "Kreatiflerin ilk bakışta vermesi gereken his. En çok üç seçim önerilir; çok seçim karakteri bulanıklaştırır.",
   "scenario": "Kurumsal Kimlik › Marka Kişiliği ve Ses Tonu ile uyumlu seçin.",
   "example": "“Sade + güven veren + sıcak” seçilirse bol boşluk, yumuşak ışıklı insan fotoğrafları ve sakin renk kullanımı beklenir.",
   "rule": "Kreatiflerin görsel karakteri: {labels}. Renk, fotoğraf, tipografi ve hareket seçimleri bu karakteri destekler; karakterle çelişen öğe (ör. sade markada kalabalık kolaj) kullanılmaz.",
   "options": [
    o("calm", "Sade ve sakin", "Az öğe, bol boşluk, yumuşak renk geçişleri.", "Uzmanlık, sağlık, danışmanlık ve prestij markalarında.", "Beyaz zeminde tek ürün ve tek satır başlık.", "Her kreatifte en çok bir ana görsel ve bir başlık bulunur; süs öğesi en aza indirilir."),
    o("bold", "Cesur ve dikkat çekici", "Büyük tipografi, güçlü renk blokları, yüksek kontrast.", "Akışta öne çıkmak isteyen tüketici markalarında.", "Ekranın yarısını kaplayan tek kelimelik başlık.", "Başlık yüzeyin en az üçte birini kaplar; renk blokları düz ve keskin kenarlıdır."),
    o("warm", "Sıcak ve samimi", "İnsan odaklı fotoğraflar, yuvarlak formlar, sıcak tonlar.", "Yerel işletme, hizmet ve topluluk markalarında.", "Gülümseyen ekip fotoğrafı ve el yazısı vurgu.", "İnsan ve gerçek an fotoğrafları önceliklidir; köşeler yumuşak, renkler sıcak tonludur."),
    o("tech", "Teknolojik ve yenilikçi", "Ekran görüntüleri, ızgara çizgileri, soğuk tonlar, net geometri.", "Yazılım, SaaS ve teknoloji markalarında.", "Ürün arayüzü maketi ve ince ızgara arka planı.", "Ürün arayüzü görselleri gerçek ekrandan alınır; dekoratif teknoloji klişeleri (devre, ikili sayı) kullanılmaz."),
    o("premium", "Prestijli ve seçkin", "Koyu ya da nötr zemin, ince tipografi, az renk, malzeme dokusu.", "Lüks ürün, gayrimenkul, butik hizmet markalarında.", "Siyah zeminde altın ince çizgi ve ürün detayı.", "Renk paleti en çok iki renkle sınırlıdır; indirim dili ve kalabalık rozetler kullanılmaz."),
    o("playful", "Eğlenceli ve enerjik", "Canlı renkler, illüstrasyon, hareketli kompozisyon.", "Genç kitleye, yiyecek-içecek ve eğlence markalarına.", "Renkli çıkartmalar ve eğik yerleştirilmiş başlık.", "Eğlenceli öğeler okunurluğu bozmaz; metin her zaman düz satırda ve kontrastlı kalır."),
    o("natural", "Doğal ve organik", "Toprak tonları, doğal ışık, doku, el yapımı hissi.", "Gıda, kozmetik, ev ve sürdürülebilir ürün markalarında.", "Ahşap masa üzerinde gün ışığında ürün.", "Fotoğraflarda doğal ışık ve gerçek malzeme kullanılır; aşırı parlak dijital efekt kullanılmaz."),
    o("editorial", "Editoryal ve bilgilendirici", "Dergi düzeni, güçlü başlık hiyerarşisi, bilgi yoğun ama düzenli.", "İçerik pazarlaması, yayın ve eğitim markalarında.", "Büyük başlık, kısa giriş ve rakam vurgusu olan kart.", "Başlık–spot–metin hiyerarşisi korunur; bilgi yoğun kreatifte de ızgara dışına çıkılmaz."),
    o("trust", "Güven veren ve kurumsal", "Düzenli ızgara, kurumsal renkler, gerçek kanıt öğeleri.", "Finans, hukuk, B2B ve kamu ile çalışan markalarda.", "Müşteri logosu ve rakam vurgulu referans kartı.", "Kanıt öğeleri (rakam, sertifika, referans) yalnız Ortak Bilgiler'de kaydı ve izni olanlardan kullanılır.")]},
  {"id": "kt_flex", "label": "Tutarlılık Düzeyi", "en": "Consistency Level", "type": "select",
   "explanation": "Kreatiflerin şablona ne kadar bağlı kalacağı. Sıkı düzey tutarlılığı, esnek düzey yaratıcılığı artırır.",
   "scenario": "Çok kişinin ve dış ajansların kreatif ürettiği markalarda sıkı ya da çerçeve; küçük ve deneyimli ekipte çerçeve önerilir.",
   "example": "Çerçeve düzeyinde logo, renk, font ve köşe öğesi sabittir; kampanya görsel fikri her seferinde değişebilir.",
   "rule": "Kreatif tutarlılık düzeyi: {label}.",
   "options": [
    o("strict", "Sıkı — şablona bağlı", "Her format için kilitli şablon; yalnız metin ve görsel alanı değişir.", "Çok şubeli, bayili ya da çok sayıda kişinin içerik ürettiği markalarda.", "Bütün şubeler aynı Canva şablonundan duyuru üretir.", "Kreatifler yalnız onaylı şablonlardan üretilir; şablon dışı tasarım marka sorumlusunun onayıyla yapılır."),
    o("framework", "Çerçeve — çekirdek sabit, kampanyada esnek (önerilen)", "Logo, renk, font, ızgara ve sabit marka öğesi değişmez; kampanya fikri ve görsel kurgu serbesttir.", "Çoğu marka için dengeli seçenek.", "Bayram kampanyası farklı illüstrasyonla yapılır ama köşe öğesi ve logo yeri aynıdır.", "Çekirdek öğeler (logo, renk, font, ızgara, sabit marka öğesi) her kreatifte korunur; kampanya görsel fikri bu çekirdeğin içinde serbesttir."),
    o("campaign", "Kampanya bazlı — serbest yaratıcılık", "Her kampanya kendi görsel dilini kurar; yalnız logo ve ana renk sabittir.", "Kreatif ajansla kampanya odaklı çalışan, bilinirliği yüksek markalarda.", "Yaz kampanyası tamamen farklı bir illüstrasyon diliyle tasarlanır.", "Her kampanyanın görsel dili kampanya başında kılavuz sayfası olarak yazılır ve kampanya boyunca değişmez; logo ve ana marka rengi her zaman korunur.")]},
  {"id": "kt_moodboard", "label": "Referans ve İlham Kaynakları", "en": "Moodboard & References", "type": "textarea", "words": 40,
   "placeholder": "Ad | adres | neden beğenildi\nÖrnek Marka | https://ornek.com | sade ürün fotoğrafları ve büyük başlık",
   "explanation": "Görsel dili anlatmaya yardım eden örnek markalar, kampanyalar ya da moodboard adresi. Kopyalanacak değil, yön gösterecek kaynaklardır.",
   "scenario": "Ajans ya da yeni tasarımcıyla çalışmaya başlarken doldurun.",
   "example": "Bir Pinterest panosu ve iki örnek marka hesabı; her birinin yanına neyin beğenildiği yazılır.",
   "rule": "Kreatif referanslar ve ilham kaynakları: {value}. Referanslar yalnız yön gösterir; başka markanın görseli, şablonu, fotoğrafı ya da kurgusu birebir kopyalanmaz."}]})

# 2 — Kompozisyon, Izgara & Güvenli Alan
SECTIONS.append({
 "id": "kt_layout", "name": "Kompozisyon, Izgara & Güvenli Alan", "en": "Composition, Grid & Safe Zones", "icon": "▦", "agents": ["AD", "ST", "GK"],
 "refs": ["oc_logo"],
 "desc": "Kreatiflerin iskeleti: ızgara, görsel hiyerarşi, platform güvenli alanları, görsel üzerindeki metin miktarı ve logonun kreatifteki boyutu",
 "guide": {
  "purpose": "Aynı ızgara ve hiyerarşi kuralları farklı ölçülerdeki kreatiflerin aynı aileden olduğunu gösterir. Logonun konumu ve CTA yeri Kreatif Tasarım › Tasarım Teslim Standardı'nda, F / Z okuma deseni aynı bölümde sorulur; burada ızgara, odak, boş alan, platform arayüzünün kapladığı güvenli alanlar ve metin miktarı belirlenir.",
  "criteria": [
   "Her kreatifte tek bir ana odak ve tek bir okuma yolu vardır.",
   "Metin ve logo platform arayüzünün (beğen düğmeleri, açıklama metni, profil adı) altında kalmaz.",
   "Kenar boşlukları bütün formatlarda aynı orandadır; öğeler kenara yapışmaz.",
   "Kreatif telefonda gerçek boyutunda kontrol edilir."],
  "pitfalls": [
   "Dikey videoda başlığı alt kısma koymak: açıklama metni ve düğmeler yazıyı kapatır.",
   "Her boşluğu doldurmak: boş alan, mesajın okunmasını sağlayan öğedir.",
   "Logoyu her ölçüde aynı piksel boyutunda bırakmak: küçük bannerda okunmaz, büyük afişte baskın olur.",
   "Platform güvenli alan oranlarını kesin değer sanmak: arayüz değişir, yayından önce önizlemede kontrol edilir."],
  "resources": [CONTRAST, TIKTOK, YTTHUMB]},
 "fields": [
  {"id": "kt_grid", "label": "Kreatif Izgara Sistemi", "en": "Creative Grid", "type": "select",
   "explanation": "Kreatif yüzeyinin nasıl bölüneceği. Aynı ızgara her ölçüde orantılı uygulanır.",
   "scenario": "Çoğu marka için kenar boşluklu 12 kolon önerilir; tek ürün ve tek mesajlı markalarda merkezi düzen yeterlidir.",
   "example": "1080 px genişlikteki gönderide her yandan 72 px boşluk ve 12 kolonluk ızgara.",
   "rule": "Kreatif ızgarası: {label}.",
   "options": [
    o("col12", "12 kolon + kenar boşluğu (önerilen)", "Genişliğin %6–8'i kenar boşluğu, iç alan 12 eşit kolon.", "Esnek ve farklı ölçülere kolay uyarlanan düzen isteyen markalar için.", "Başlık 8 kolon, görsel 12 kolon, CTA 4 kolon genişliğinde.", "Kenar boşluğu yüzey genişliğinin %6–8'idir; metin ve logo bu boşluğun içine girmez; öğeler 12 kolonluk ızgaraya hizalanır."),
    o("modular", "Modüler ızgara (4×4 / 3×3)", "Yüzey eşit karelere bölünür; öğeler modüllere yerleşir.", "Bilgi yoğun, ürün kataloğu ya da infografik ağırlıklı içeriklerde.", "Dört ürünün eşit karelerde gösterildiği kart.", "Yüzey eşit modüllere bölünür; her öğe bir ya da birden çok modülü tam kaplar, modül aralıkları sabittir."),
    o("center", "Merkez eksenli tek odak", "Bütün öğeler dikey eksende ortalanır.", "Tek ürün, tek mesaj ve sade kreatiflerde.", "Ortada ürün, üstünde başlık, altında CTA.", "Öğeler dikey merkez eksende hizalanır; kenar boşluğu genişliğin en az %8'idir."),
    o("asym", "Asimetrik / editoryal düzen", "Bilinçli dengesizlik, büyük tipografi ve görselin kenardan taşması.", "Editoryal, moda ve sanat yönetimi güçlü markalarda.", "Görsel sağdan taşar, başlık sol üçte birde.", "Asimetrik düzen de tanımlı ızgaraya dayanır; metin bloğu her zaman kenar boşluğunun içinde kalır.")]},
  {"id": "kt_hierarchy", "label": "Görsel Hiyerarşi Kuralları", "en": "Visual Hierarchy Rules", "type": "multiselect",
   "explanation": "Göze ilk neyin, sonra neyin çarpacağını belirleyen kurallar.",
   "scenario": "Tek odak ve üç seviyeli hiyerarşi her kreatif için önerilir.",
   "example": "Önce büyük başlık, sonra destek metni, en son CTA düğmesi okunur.",
   "rule": "Kreatiflerde görsel hiyerarşi: {labels}.",
   "options": [
    o("one_focus", "Tek ana odak", "Her kreatifte gözün ilk gittiği tek bir öğe vardır.", "Her zaman önerilir.", "Ya ürün ya başlık baskındır, ikisi yarışmaz.", "Her kreatifte tek ana odak bulunur; ürün görseli ve başlık aynı büyüklükte yarışmaz."),
    o("three_levels", "Üç seviye: başlık › destek › CTA", "Metin en çok üç seviyede verilir.", "Her zaman önerilir.", "Başlık, tek satır destek metni ve düğme.", "Metin en çok üç seviyededir: başlık, destek metni, CTA; dördüncü bir metin katmanı (dipnot hariç) eklenmez."),
    o("ratio", "Başlık destek metninin en az iki katı", "Boyut farkı hiyerarşiyi tek bakışta gösterir.", "Telefonda okunan kreatiflerde.", "Destek metni 32 px ise başlık en az 64 px.", "Başlık punto boyutu destek metninin en az iki katıdır."),
    o("cta_last", "CTA okuma yolunun sonunda", "Eylem çağrısı okunan son öğedir.", "Dönüşüm hedefli kreatiflerde.", "Z deseninde CTA sağ altta.", "CTA okuma yolunun sonunda yer alır; konumu Tasarım Teslim Standardı › Görselde CTA Konumu kararına göredir."),
    o("whitespace", "Yüzeyin en az %30'u boş alan", "Boş alan mesajın okunmasını sağlar.", "Sade, prestijli ve kurumsal markalarda.", "Ürünün etrafında geniş beyaz alan.", "Kreatif yüzeyinin en az %30'u boş alan (metin ve görsel içermeyen) olarak kalır."),
    o("one_axis", "Tek hizalama ekseni", "Metinler aynı kenara hizalanır.", "Düzenli ve kurumsal görünüm için.", "Bütün metinler sola hizalı.", "Bir kreatifteki metinler tek bir eksene (sol ya da orta) hizalanır; iki yana yaslı metin kullanılmaz.")]},
  {"id": "kt_safezone", "label": "Platform Güvenli Alanları", "en": "Platform Safe Zones", "type": "multiselect",
   "explanation": "Platform arayüzünün (düğmeler, açıklama, profil adı) ya da kırpmanın kapattığı alanlara metin ve logo konmaması. Oranlar resmî değil, başlangıç önerisidir; yayından önce platform önizlemesinde kontrol edilir.",
   "scenario": "Dikey video, story ve profil ızgarası kullanan her marka için.",
   "example": "Reels'te başlık ekranın üst üçte birinin altına, alt %35'in üstüne yerleştirilir.",
   "rule": "Platform güvenli alanları: {labels}. Oranlar başlangıç önerisidir; her yeni şablon yayından önce ilgili platformun önizlemesinde kontrol edilir.",
   "options": [
    o("vertical", "Dikey videoda üst ~%14 ve alt ~%35 boş", "Reels, Shorts ve TikTok'ta üstte hesap / ses bilgisi, altta açıklama ve düğmeler bulunur; sağ kenarda düğme sütunu vardır.", "Dikey video üretiliyorsa.", "1080×1920 videoda yazılar 270–1250 px yükseklik aralığında ve sağdan 150 px içeride.", "Dikey videoda (9:16) metin ve logo üstten yaklaşık %14, alttan yaklaşık %35 ve sağdan yaklaşık %14'lük alana konmaz.", showIf=F("reels", "social_ads")),
    o("story", "Story'de üst ve alt 250 px boş", "Story'de üstte profil ve ilerleme çubuğu, altta yanıt alanı bulunur.", "Story üretiliyorsa.", "1080×1920 story'de bağlantı çıkartması 1300 px yüksekliğin üstünde.", "Story'de (1080×1920) üst ve alt yaklaşık 250 px'e metin, logo ve bağlantı çıkartması konmaz.", showIf=F("story")),
    o("grid", "Profil ızgarasında kırpılmaya karşı merkez", "Profil ızgarası gönderiyi kırparak gösterebilir; önemli öğeler merkezde tutulur.", "Instagram profil görünümü önemliyse.", "4:5 gönderinin başlığı ortadaki kare alanda.", "Akış gönderilerinde başlık ve ana görsel merkezdeki kare alanın içinde kalır; profil ızgarasında kırpılınca anlam kaybolmaz.", showIf=F("ig_post", "carousel", "reels")),
    o("thumb", "Küçük resim ve kapakta sağ alt köşe boş", "YouTube küçük resminde sağ altta süre etiketi görünür.", "YouTube videosu yayımlanıyorsa.", "Süre etiketinin altında yazı kalmaz.", "YouTube küçük resminde sağ alt köşeye metin ve logo konmaz (süre etiketi alanı).", showIf=F("youtube")),
    o("margin", "Her formatta aynı oranda kenar boşluğu", "Kenar boşluğu piksel değil oran olarak tanımlanır.", "Birden çok ölçü üretiliyorsa.", "Kare, dikey ve yatay sürümde boşluk genişliğin %7'si.", "Kenar boşluğu bütün formatlarda kısa kenarın aynı oranıdır (kreatif ızgara kararındaki oran).")]},
  {"id": "kt_text_amount", "label": "Görsel Üzerinde Metin Miktarı", "en": "Text on Creative", "type": "select",
   "explanation": "Görselin içine yazılan metnin üst sınırı (gönderi açıklaması hariç).",
   "scenario": "Sosyal medya ve reklamda kısa metin önerilir; broşür ve infografikte bilgi yoğun düzen seçilebilir.",
   "example": "“En çok 12 kelime”de başlık ve destek metni toplamı 12 kelimeyi geçmez; ayrıntı gönderi açıklamasına yazılır.",
   "rule": "Görsel üzerindeki metin miktarı: {label}. Ayrıntı görselin içine değil gönderi açıklamasına, sayfa metnine ya da alternatif metne yazılır.",
   "options": [
    o("min", "En çok 7 kelime", "Tek güçlü cümle.", "Açık hava, banner ve marka bilinirliği kreatiflerinde.", "“Yaz boyunca serin kal.”", "Görsel üzerindeki metin (logo hariç) en çok 7 kelimedir."),
    o("short", "En çok 12 kelime (önerilen)", "Başlık + kısa destek metni.", "Sosyal medya gönderisi ve reklamlarda.", "Başlık 6 kelime, destek metni 6 kelime.", "Görsel üzerindeki metin (logo ve CTA hariç) en çok 12 kelimedir; başlık en çok 7 kelimedir."),
    o("medium", "En çok 20 kelime", "Başlık, destek metni ve kısa liste.", "Carousel kartları ve eğitim içeriklerinde.", "Başlık + üç maddelik kısa liste.", "Görsel üzerindeki metin en çok 20 kelimedir; madde sayısı en çok üçtür."),
    o("dense", "Bilgi yoğun (infografik, broşür)", "Kelime sınırı yerine ızgara ve hiyerarşi kuralı uygulanır.", "Broşür, infografik ve rapor sayfalarında.", "Başlıklı bölümlere ayrılmış broşür iç sayfası.", "Bilgi yoğun kreatiflerde kelime sınırı yerine başlık hiyerarşisi uygulanır; paragraflar en çok 4 satırdır.")]},
  {"id": "kt_logo_scale", "label": "Kreatiflerde Logo Boyutu", "en": "Logo Size in Creatives", "type": "select",
   "explanation": "Logonun kreatifteki boyutu, kısa kenarın oranı olarak. Logo konumu Tasarım Teslim Standardı › Görsellerde Logo Kullanımı'nda, koruma alanı ve en küçük boyut Kurumsal Kimlik › Logo Kullanım Kuralları'nda belirlenir.",
   "scenario": "Çoğu kreatif için orta boyut; marka bilinirliği kampanyasında büyük boyut önerilir.",
   "example": "1080×1350 gönderide orta boyut: logo genişliği 108–160 px.",
   "rule": "Kreatiflerde logo boyutu: {label}. Logo her zaman koruma alanıyla ve Kurumsal Kimlik'teki en küçük boyutun üstünde kullanılır.",
   "options": [
    o("small", "Küçük — kısa kenarın %8–10'u", "Logo imza gibi durur, içerik öne çıkar.", "İçerik ve eğitim ağırlıklı gönderilerde.", "Köşede küçük logo.", "Logo genişliği kreatifin kısa kenarının %8–10'udur."),
    o("medium", "Orta — kısa kenarın %10–15'i (önerilen)", "Okunur ama baskın olmayan boyut.", "Çoğu sosyal medya ve reklam kreatifinde.", "1080 px genişlikte 120–160 px logo.", "Logo genişliği kreatifin kısa kenarının %10–15'idir."),
    o("large", "Büyük — kısa kenarın %15–25'i", "Marka adı mesajın parçasıdır.", "Yeni marka, bilinirlik kampanyası ve açık hava reklamında.", "Billboardda logo yüksekliğin dörtte biri.", "Logo genişliği kreatifin kısa kenarının %15–25'idir; kapanış karelerinde ve açık havada büyük boyut kullanılır.")]}]})

# 3 — Kreatif Tipografi & Renk
SECTIONS.append({
 "id": "kt_typecolor", "name": "Kreatif Tipografi & Renk Kullanımı", "en": "Creative Typography & Color Use", "icon": "Aa", "agents": ["GK", "AD", "MB"],
 "refs": ["brand_color_primary", "brand_color_secondary", "brand_color_accent", "brand_color_dark", "brand_color_light", "oc_palette", "brand_font_heading", "brand_font_body"],
 "desc": "Ortak Bilgiler'deki renk ve fontların kreatiflerde nasıl kullanılacağı: renk oranı, zeminler, fotoğraf üzerinde yazı ve kreatif tipografi kuralları",
 "guide": {
  "purpose": "Renkler ve fontlar Ortak Bilgiler'de tanımlıdır; bu bölüm onların kreatifte nasıl kullanılacağını belirler. Aynı renklerle çok farklı görünen kreatifler üretilebilir; renk oranı, zemin seçenekleri ve tipografi kuralları marka çizgisini sabitler. Kontrast kuralı (WCAG 4,5:1 / 3:1) fotoğraf üzerindeki yazı dahil bütün metinlerde geçerlidir.",
  "criteria": [
   "Her kreatifte marka renkleri tanımlı oranda kullanılır; dışarıdan renk eklenmez.",
   "Fotoğraf üzerindeki yazı katman ya da panelle okunur hâle getirilir.",
   "Kreatifte en çok iki font ailesi ve sınırlı ağırlık kullanılır.",
   "Metin telefonda gerçek boyutta okunur."],
  "pitfalls": [
   "Vurgu rengini zemin rengi gibi geniş alanda kullanmak: vurgunun gücü kaybolur.",
   "Okunmayan yazıyı gölge ya da kontur efektiyle kurtarmaya çalışmak.",
   "Büyük harfle yazarken Türkçe İ / ı harflerini yanlış çevirmek (ör. “ISTANBUL”).",
   "Her kampanyaya yeni bir font eklemek."],
  "resources": [CONTRAST, IMGTEXT]},
 "fields": [
  {"id": "kt_color_ratio", "label": "Kreatiflerde Renk Oranı", "en": "Color Ratio", "type": "select",
   "explanation": "Marka renklerinin kreatif yüzeyinde kaplayacağı oran.",
   "scenario": "Çoğu marka için 60-30-10 önerilir; marka rengi çok güçlü ve tanınmışsa marka rengi baskın düzen seçilebilir.",
   "example": "60-30-10: zeminin %60'ı açık / nötr, %30'u ana marka rengi, %10'u CTA ve vurgular için vurgu rengi.",
   "rule": "Kreatiflerde renk oranı: {label}. Paletin dışında renk yalnız fotoğrafın kendi renklerinde bulunur; grafik öğe, metin ve zemin yalnız Ortak Bilgiler'deki marka renklerinden seçilir.",
   "options": [
    o("r603010", "60-30-10 — nötr zemin, ana renk, vurgu (önerilen)", "Nötr / açık renk %60, ana marka rengi %30, vurgu rengi %10.", "Dengeli ve uzun süre yorulmadan izlenen bir akış için.", "Açık zemin, mavi başlık bandı, turuncu CTA.", "Yüzeyin yaklaşık %60'ı açık ya da nötr renk, %30'u ana marka rengi, %10'u vurgu rengidir; vurgu rengi yalnız CTA ve tek bir vurgu öğesinde kullanılır."),
    o("brand_bg", "Marka rengi baskın zemin", "Kreatiflerin çoğunda zemin ana marka rengidir.", "Rengi tanınan ve akışta renkle ayırt edilmek isteyen markalarda.", "Bütün gönderiler koyu yeşil zeminde.", "Kreatiflerin çoğunda zemin ana marka rengidir; metin bu zeminde kontrastı yeterli açık ya da koyu renktir."),
    o("mono", "Monokrom + tek vurgu", "Siyah, beyaz ve gri tonlarının yanında tek vurgu rengi.", "Prestijli, editoryal ve sade markalarda.", "Siyah-beyaz fotoğraf ve sarı vurgu çizgisi.", "Kreatifler siyah, beyaz ve gri tonlarla tasarlanır; tek bir vurgu rengi yalnız odak öğede kullanılır."),
    o("campaign", "Kampanya paleti + marka imzası", "Her kampanya kendi paletini kullanır; logo ve ana renk imza olarak kalır.", "Kampanya bazlı tutarlılık seçen markalarda.", "Yılbaşı kampanyasında kırmızı-yeşil palet, köşede marka rengi bant.", "Kampanya paleti kampanya başında tanımlanır; logo ve ana marka rengi her kreatifte imza olarak bulunur.")]},
  {"id": "kt_backgrounds", "label": "Zemin Seçenekleri", "en": "Backgrounds", "type": "multiselect",
   "explanation": "Kreatiflerde kullanılabilecek zemin türleri. Liste dışındaki zemin kullanılmaz.",
   "scenario": "İki-üç zemin türü seçmek akışa çeşitlilik verirken tutarlılığı korur.",
   "example": "Açık zemin + tam fotoğraf + marka deseni seçilirse akışta bu üç türün dönüşümlü kullanıldığı görülür.",
   "rule": "Kreatiflerde kullanılabilecek zeminler: {labels}.",
   "options": [
    o("light", "Açık / nötr zemin", "Ortak Bilgiler › Açık Renk ya da beyaz.", "Sade ve bilgilendirici içeriklerde.", "Beyaz zeminde ürün.", "Açık zemin Ortak Bilgiler › Açık Renk'tir; yoksa beyaz kullanılır."),
    o("solid", "Düz marka rengi", "Ana ya da ikincil marka renginde düz zemin.", "Duyuru ve alıntı kartlarında.", "Lacivert zeminde beyaz başlık."),
    o("dark", "Koyu zemin", "Ortak Bilgiler › Koyu Renk.", "Prestijli ve gece temalı içeriklerde.", "Koyu zeminde parlak ürün fotoğrafı."),
    o("photo", "Tam ekran fotoğraf", "Fotoğraf yüzeyin tamamını kaplar; metin katman ya da panelle okunur.", "İnsan ve mekân odaklı içeriklerde.", "Ekip fotoğrafı üzerinde koyu katmanla başlık."),
    o("gradient", "Marka renklerinden degrade", "Yalnız marka renkleri arasında yumuşak geçiş.", "Teknoloji ve enerjik markalarda.", "Mavi-mor degrade zemin.", "Degrade yalnız iki marka rengi arasındadır; metin altındaki bölgede kontrast her noktada yeterlidir."),
    o("pattern", "Marka deseni / doku", "Marka şeklinden türeyen desen ya da doku.", "Tanınırlığı artırmak için.", "Logodaki formdan üretilmiş soluk desen.", "Desen metnin altında kalıyorsa düşük opaklıkta (en çok %10–15) kullanılır ve okunurluğu bozmaz.")]},
  {"id": "kt_text_on_image", "label": "Fotoğraf Üzerinde Yazı", "en": "Text on Photos", "type": "multiselect",
   "explanation": "Fotoğraf üzerine yazı konduğunda okunurluğun nasıl sağlanacağı. Metin ile zemin kontrastı en az 4,5:1, büyük yazıda 3:1 olmalıdır.",
   "scenario": "Fotoğraf üzerine yazı konan her kreatifte en az bir yöntem seçin.",
   "example": "Koyu katman yöntemiyle fotoğrafın alt yarısına %50 opak siyah degrade, üstüne beyaz başlık.",
   "rule": "Fotoğraf üzerindeki yazının okunurluğu şu yöntemlerle sağlanır: {labels}. Metin ile arkasındaki zemin arasında en az 4,5:1 (büyük yazıda 3:1) kontrast bulunur; gölge ya da kontur efekti tek başına okunurluk yöntemi sayılmaz.",
   "options": [
    o("overlay", "Renk katmanı (%40–60 opaklık)", "Fotoğrafın tamamına ya da yazı bölgesine yarı saydam koyu / marka rengi katman.", "Hareketli ve detaylı fotoğraflarda.", "Alt yarıda siyahtan saydama degrade."),
    o("panel", "Metin paneli / kutu", "Yazı düz renkli bir kutunun içinde.", "Detaylı fotoğrafı bozmak istenmediğinde.", "Sol altta marka renginde metin kutusu."),
    o("clean_area", "Fotoğrafın sade alanı", "Çekimde metin için boş alan (gökyüzü, duvar) bırakılır.", "Çekimi planlanan kampanya fotoğraflarında.", "Modelin solundaki boş duvara başlık."),
    o("split", "Bölünmüş düzen", "Fotoğraf ve metin ayrı alanlarda; yazı fotoğrafın üstüne binmez.", "Bilgi yoğun ve kurumsal içeriklerde.", "Üst yarı fotoğraf, alt yarı düz zeminde metin.")]},
  {"id": "kt_type_rules", "label": "Kreatif Tipografi Kuralları", "en": "Creative Typography Rules", "type": "multiselect",
   "explanation": "Kreatiflerde yazının kullanım kuralları. Font aileleri Ortak Bilgiler › Başlık / Metin Fontu'ndan gelir. Site tipografi kuralından (Kreatif Tasarım › Kurumsal Kimlik › Tipografi Kuralları) bilerek daha sıkıdır; kreatiflerde en çok üç ağırlık kullanılır.",
   "scenario": "En az iki fonta sınır, Türkçe karakter ve telefonda okunur boyut her marka için önerilir.",
   "example": "1080 px genişlikteki gönderide başlık 64 px kalın, destek metni 32 px normal ağırlıkta.",
   "rule": "Kreatif tipografi kuralları: {labels}.",
   "options": [
    o("two_fonts", "En çok iki font ailesi (marka fontları)", "Başlık ve metin fontu dışında font kullanılmaz.", "Her zaman önerilir.", "Başlık serif, metin sans-serif.", "Kreatiflerde yalnız Ortak Bilgiler'deki başlık ve metin fontu kullanılır; kampanya için yeni font eklenmez."),
    o("weights", "En çok üç ağırlık", "Örneğin normal, orta ve kalın. Sitedeki en fazla 4 ağırlık sınırından (Kreatif Tasarım › Kurumsal Kimlik › Tipografi Kuralları) bilerek daha sıkıdır.", "Tutarlı hiyerarşi için.", "Başlık kalın, destek normal, CTA orta.", "Bir kreatifte en çok üç font ağırlığı kullanılır; bu sınır site tipografi kuralındaki en fazla dört ağırlıktan bilerek daha sıkıdır."),
    o("lines", "Başlık en çok üç satır", "Uzun başlık bölünür ya da kısaltılır.", "Sosyal medya ve reklam kreatiflerinde.", "İki satırlık başlık.", "Başlık en çok üç satırdır; satır sonu anlam birimlerine göre kırılır, tek kelime satırda yalnız bırakılmaz."),
    o("min_size", "Telefonda okunur en küçük boyut", "1080 px genişlikte gövde en az 28 px, başlık en az 56 px (başlangıç önerisi).", "Telefonda görülen bütün kreatiflerde.", "Dipnot dahil hiçbir yazı 24 px'in altında değil.", "1080 px genişlikteki kreatifte gövde metni en az 28 px, başlık en az 56 px, dipnot en az 24 px'tir; diğer ölçülerde aynı oran uygulanır."),
    o("caps", "Büyük harf yalnız kısa metinde, Türkçe kurala uygun", "Büyük harf etiket ve 3 kelimeye kadar başlıkta; İ / ı doğru.", "Türkçe kreatif üreten herkes için.", "“İSTANBUL” — “ISTANBUL” değil.", "Tamamı büyük harf yalnız etiketlerde ve en çok üç kelimelik başlıklarda kullanılır; Türkçe büyük harf dönüşümü (i → İ, ı → I) doğru yapılır."),
    o("highlight", "Vurgu yalnız renk ya da ağırlıkla", "Bir kelime ya da kelime grubu vurgulanır; altı çizili, italik ve renkli bir arada kullanılmaz.", "Mesajı keskinleştirmek için.", "Başlıkta yalnız “ücretsiz” kelimesi vurgu renginde.", "Başlıkta en çok bir kelime grubu vurgulanır; vurgu renk ya da ağırlıkla yapılır, birden çok vurgu yöntemi bir arada kullanılmaz."),
    o("no_effects", "Yazıya efekt yok", "Esnetme, kontur, gölge, 3D yazı efekti kullanılmaz.", "Her zaman önerilir.", "Düz ve net yazı.", "Yazı esnetilmez, eğilmez; kontur, gölge, parlama ve 3D efekt eklenmez (kampanya kılavuzunda ayrıca tanımlanmadıkça)."),
    o("turkish", "Türkçe karakter kontrolü", "Seçilen fontta ç, ğ, ı, İ, ö, ş, ü ve şapkalı harfler var; yedek fonta düşen harf yok.", "Türkçe içerik üretilen her markada.", "“Şubat” kelimesindeki Ş farklı fontta görünmüyor.", "Kreatif dışa aktarılmadan önce Türkçe karakterlerin marka fontuyla çizildiği kontrol edilir.")]}]})

# 4 — Grafik Dil & Marka Öğeleri
SECTIONS.append({
 "id": "kt_graphic", "name": "Grafik Dil & Marka Öğeleri", "en": "Graphic Language & Brand Devices", "icon": "◆", "agents": ["MB", "GK", "AD"],
 "refs": ["oc_logo"],
 "desc": "Markayı logosuz da tanınır kılan grafik öğeler (marka şekli, desen, çerçeve, rozet), illüstrasyon stili, kreatiflerde ikon kullanımı ve infografik kuralları",
 "guide": {
  "purpose": "Grafik öğeler (marka şeklinden türeyen form, desen, çerçeve, rozet) kreatifin logo görünmeden de tanınmasını sağlar. İkon stili Kurumsal Kimlik › İkon Stili'nde, medya sunum yaklaşımı Sayfa Tasarım Stili'nde belirlenir; burada kreatiflere özgü grafik dil ve infografik kuralları yazılır.",
  "criteria": [
   "En az bir sabit marka öğesi her kreatifte bulunur.",
   "İllüstrasyonlar tek stilde ve aynı çizgi / renk kurallarıyla üretilir.",
   "İnfografikte veri kaynağı ve tarihi yazılır, grafik veriyi çarpıtmaz.",
   "Grafik öğeler metnin okunurluğunu bozmaz."],
  "pitfalls": [
   "Her tasarımcının farklı stok illüstrasyon setinden öğe kullanması.",
   "Marka öğesini her kreatifte farklı boyut ve renkte kullanmak.",
   "Çubuk grafiği sıfırdan başlatmayarak farkı abartmak.",
   "Rozet ve etiketleri çoğaltıp kreatifi kalabalıklaştırmak."],
  "resources": [ALT, CONTRAST]},
 "fields": [
  {"id": "kt_devices", "label": "Marka Grafik Öğeleri", "en": "Brand Devices", "type": "multiselect",
   "explanation": "Kreatiflerde tekrar eden ve markayı tanıtan grafik öğeler.",
   "scenario": "Bir ya da iki sabit öğe yeterlidir; çok öğe tanınırlığı azaltır.",
   "example": "Logodaki yay formundan türeyen köşe öğesi her gönderinin sol üst köşesinde.",
   "rule": "Marka grafik öğeleri: {labels}. Bu öğeler her kreatifte aynı oran, renk ve konumda kullanılır; dışarıdan hazır öğe (stok çerçeve, sticker paketi) eklenmez.",
   "options": [
    o("shape", "Marka şekli (logodan / sembolden türeyen form)", "Logonun bir parçasından türetilen geometrik form.", "Tanınırlığı en güçlü öğe; çoğu marka için önerilir.", "Sembolün yayı kırpılarak kreatif köşesinde kullanılır."),
    o("frame", "Çerçeve / köşe işaretleri", "Kreatifin kenarında sabit çerçeve ya da köşe işareti.", "Şablon tutarlılığı istenen markalarda.", "Dört köşede ince marka rengi işaretler."),
    o("pattern", "Marka deseni", "Marka şeklinin tekrarıyla oluşan desen.", "Zemin ve ambalajda.", "Soluk desenli zemin."),
    o("line", "Çizgi, ok ve yön işaretleri", "İnce çizgiler, oklar ve ayırıcılar.", "Süreç ve adım anlatan içeriklerde.", "Adımları birleştiren kesik çizgi."),
    o("badge", "Rozet / etiket", "“Yeni”, “Sınırlı süre”, “%20” gibi kısa etiketler.", "Kampanya ve ürün duyurularında.", "Sağ üstte yuvarlak “Yeni” rozeti.", "Bir kreatifte en çok bir rozet kullanılır; rozet metni en çok üç kelimedir."),
    o("handdrawn", "El yazısı / çizim vurgular", "El çizimi daire, ok ya da altı çizgi.", "Samimi ve eğlenceli markalarda.", "Fiyatın etrafında el çizimi daire."),
    o("texture", "Doku (kâğıt, gren, kumaş)", "Yüzeye malzeme hissi veren hafif doku.", "Doğal, el yapımı ve prestijli markalarda.", "Hafif gren dokulu zemin."),
    o("mascot", "Maskot / karakter", "Markayı temsil eden karakter.", "Çocuk, eğlence ve topluluk markalarında.", "Her eğitim gönderisinde aynı karakter.", "Maskot yalnız onaylı pozlardan ve karakter kılavuzuna göre kullanılır; başka stilde yeniden çizilmez."),
    o("none", "Ek grafik öğe yok — yalnız tipografi ve görsel", "Marka çizgisini tipografi, renk ve fotoğraf taşır.", "Çok sade ve editoryal markalarda.", "Yalnız büyük başlık ve fotoğraf.", exclusive=True)]},
  {"id": "kt_illustration", "label": "İllüstrasyon Stili", "en": "Illustration Style", "type": "select",
   "explanation": "Kreatiflerde illüstrasyon kullanılacaksa tek stil. Stiller karıştırılmaz.",
   "scenario": "Sayfa Tasarım Stili › Medya Sunum Yaklaşımı ve Kurumsal Kimlik › Görsel ve Fotoğraf Dili ile uyumlu seçin.",
   "example": "Düz vektör stilinde her illüstrasyon marka renkleriyle, gölgesiz ve aynı çizgi kalınlığında çizilir.",
   "rule": "İllüstrasyon stili: {label}.",
   "recommend": [{"field": "design_media", "map": {"Illustration-Led": ["flat", "line"], "3D-Led": ["3d"], "Isometric": ["iso"], "Collage": ["collage"], "Photography-Led": ["none"]}},
                 {"field": "brand_imagery", "map": {"Illustration": ["flat", "line"], "3D": ["3d"]}}],
   "options": [
    o("none", "İllüstrasyon kullanılmaz", "Kreatifler fotoğraf ve tipografiyle üretilir.", "Fotoğraf odaklı markalarda.", "Bütün gönderiler fotoğraflı.", "Kreatiflerde illüstrasyon kullanılmaz; görsel dil fotoğraf ve tipografiyle kurulur."),
    o("flat", "Düz vektör", "Gölgesiz, düz renkli, basit formlar.", "Anlatım ve eğitim içeriklerinde; çoğu marka için kolay ölçeklenir.", "Marka renklerinde düz karakter illüstrasyonu.", "İllüstrasyonlar düz vektördür: yalnız marka renkleri, gölge ve degrade yok, köşe yuvarlaklığı Kurumsal Kimlik'tekiyle uyumlu."),
    o("line", "Çizgi illüstrasyon", "Tek kalınlıkta çizgilerle çizim.", "Sade, teknik ve kurumsal markalarda.", "2 px çizgiyle çizilmiş süreç görseli.", "İllüstrasyonlar tek çizgi kalınlığındadır (İkon Çizgi Kalınlığı ile orantılı); dolgu en çok bir vurgu rengindedir."),
    o("iso", "İzometrik", "30° açılı, üç boyut hissi veren teknik çizim.", "Teknoloji, lojistik ve süreç anlatımında.", "Depo sürecinin izometrik çizimi.", "İzometrik illüstrasyonlar aynı açı, ışık yönü ve renk paletiyle çizilir."),
    o("3d", "3D render", "Üç boyutlu modellenmiş nesne ve karakterler.", "Ürün ve teknoloji markalarında.", "Yumuşak ışıklı 3D ikon seti.", "3D görseller aynı ışık yönü, malzeme ve kamera açısıyla üretilir; gerçek ürün yerine kullanıldığında bu belirtilir."),
    o("hand", "El çizimi / organik", "Fırça, kalem ya da el çizimi hissi.", "Samimi, doğal ve butik markalarda.", "Suluboya dokulu bitki çizimleri.", "El çizimi illüstrasyonlar aynı araç ve doku hissiyle üretilir; dijital düz vektörle karıştırılmaz."),
    o("collage", "Kolaj / karma medya", "Fotoğraf kesitleri, doku ve çizimin birleşimi.", "Editoryal ve sanat yönetimi güçlü markalarda.", "Kesilmiş fotoğraf ve el yazısı notlardan kolaj.", "Kolajda kullanılan her fotoğraf parçasının lisansı kaydedilir; kolaj öğeleri tek palete indirgenir.")]},
  {"id": "kt_icons", "label": "Kreatiflerde İkon Kullanımı", "en": "Icons in Creatives", "type": "select",
   "explanation": "Sosyal medya, sunum ve broşürde kullanılacak ikonların sitedeki ikon setiyle ilişkisi. İkon stili ve çizgi kalınlığı Kurumsal Kimlik'te belirlenir.",
   "scenario": "Çoğu marka için sitedeki setle aynı ikonlar önerilir.",
   "example": "Sitede kullanılan çizgi ikonlar broşürde de aynı çizgi kalınlığıyla kullanılır.",
   "rule": "Kreatiflerde ikon kullanımı: {label}.",
   "options": [
    o("same", "Sitedeki ikon setiyle aynı (önerilen)", "Kurumsal Kimlik › İkon Stili ve İkon Çizgi Kalınlığı kreatiflerde de geçerlidir.", "Tutarlılık için.", "Sitedeki “telefon” ikonu kartvizitte de aynı.", "Kreatiflerde yalnız sitedeki ikon seti kullanılır; çizgi kalınlığı büyük boyutta orantılı artırılır."),
    o("bolder", "Aynı set, kreatifte daha belirgin", "Aynı ikonlar daha kalın çizgi ya da dolgulu sürümle.", "Küçük ekranda ve uzaktan okunacak kreatiflerde.", "Billboardda dolgulu sürüm.", "Kreatiflerde sitedeki setin dolgulu ya da kalın sürümü kullanılır; farklı bir ikon seti eklenmez."),
    o("illustrative", "Kreatife özel illüstratif ikonlar", "Kreatiflerde illüstrasyon stiline uygun ayrı ikon seti.", "İllüstrasyon ağırlıklı markalarda.", "Eğitim kartlarında renkli illüstratif ikonlar.", "Kreatif ikon seti illüstrasyon stiliyle aynı kurallarla üretilir ve tek kütüphanede tutulur."),
    o("none", "İkon kullanılmaz", "Kreatiflerde ikon yerine metin ya da fotoğraf.", "Sade ve fotoğraf odaklı markalarda.", "Madde işaretleri yalnız tipografik.", "Kreatiflerde ikon kullanılmaz.")]},
  {"id": "kt_dataviz", "label": "İnfografik ve Veri Görselleştirme", "en": "Infographics & Data Visualization", "type": "multiselect",
   "showIf": F("infographic", "presentation", "brochure"),
   "explanation": "Rakam, süreç ve karşılaştırma görsellerinin kuralları.",
   "scenario": "İnfografik, sunum ya da broşür üretiliyorsa.",
   "example": "Çubuk grafik sıfırdan başlar, değerler çubuğun üstünde yazılır, altta “Kaynak: …, 2026” notu bulunur.",
   "rule": "İnfografik ve veri görselleştirme kuralları: {labels}.",
   "options": [
    o("palette", "Sıralı marka paleti", "Grafik renkleri marka renklerinden belirli sırayla.", "Birden çok seri gösterilen grafiklerde.", "1. seri ana renk, 2. seri ikincil, 3. seri nötr.", "Grafik serileri marka renklerinden sabit sırayla renklendirilir; renk tek başına anlam taşımaz (etiket ya da desenle de ayrılır)."),
    o("source", "Kaynak ve tarih", "Her rakamın kaynağı ve tarihi grafiğin altında.", "Her zaman önerilir.", "“Kaynak: TÜİK, 2026”.", "Her grafik ve rakamın altında kaynak ve tarih yazılır; kaynaksız rakam kullanılmaz (Ortak Bilgiler › Başarı Metrikleri)."),
    o("zero", "Çubuk grafik sıfırdan başlar", "Eksen kesilerek fark abartılmaz.", "Karşılaştırma grafiklerinde.", "0–100 arası eksen.", "Çubuk ve alan grafiklerde eksen sıfırdan başlar; ölçek değiştirilerek fark abartılmaz."),
    o("direct", "Doğrudan etiket", "Değer ve seri adı grafiğin üstünde; lejant en aza indirilir.", "Telefonda okunan grafiklerde.", "Her çubuğun üstünde değer.", "Değerler ve seri adları doğrudan grafiğin üzerine yazılır; lejanta bakmadan okunur."),
    o("one_message", "Tek grafikte tek mesaj", "Grafik başlığı mesajı söyler.", "Sosyal medya ve sunumda.", "Başlık: “Teslim süresi yarıya indi”.", "Her grafik tek mesaj verir ve başlığı bu mesajdır."),
    o("alt", "Metin alternatifi", "Grafiğin özeti açıklamada ya da alternatif metinde.", "Erişilebilirlik için her zaman.", "“2024'te 12 gün, 2026'da 6 gün.”", "Her grafiğin verisi ya da özeti metin olarak da verilir (alternatif metin, açıklama ya da tablo).")]}]})

# 5 — Fotoğraf & Görsel Yönetimi
SECTIONS.append({
 "id": "kt_photo", "name": "Fotoğraf & Görsel Yönetimi", "en": "Photography & Art Direction", "icon": "◉", "agents": ["FO", "AD", "TL"],
 "desc": "Fotoğraf konuları, ışık ve renk tonu, kadraj, insan görselleri ve izinler, stok ve yapay zekâ görsellerinin kuralları",
 "guide": {
  "purpose": "Fotoğraf markanın en güçlü taşıyıcısıdır; aynı ışık, renk tonu ve kadraj dili farklı fotoğrafçıların çekimlerini aynı markaya bağlar. Görsel kaynak türleri (gerçek fotoğraf, stok, yapay zekâ) Kurumsal Kimlik › Görsel ve Fotoğraf Dili'nde seçilir; burada çekim ve seçim kuralları, kişi izinleri ve lisans kaydı yazılır. Tanınabilir kişi görüntüsü kişisel veridir (6698); fotoğraf, müzik ve illüstrasyon lisansı 5846 sayılı Kanun kapsamındadır.",
  "criteria": [
   "Bütün fotoğraflar aynı renk tonu ayarından (preset / LUT) geçer.",
   "Metin konacak kreatifler için çekimde boş alan bırakılır.",
   "Her kişi görüntüsünün yazılı izni ve izin süresi kayıtlıdır.",
   "Stok ve yapay zekâ görsellerinin kaynağı ve lisansı kayıtlıdır."],
  "pitfalls": [
   "Her fotoğrafçının kendi renk ayarıyla teslim etmesi: akış renk renk görünür.",
   "Ayrılan çalışanın ya da izni biten modelin fotoğrafını kullanmaya devam etmek.",
   "Gerçek ürün sonucu yerine yapay zekâ ya da aşırı rötuşlu görsel kullanmak (yanıltıcı reklam riski).",
   "İnternetten bulunan görseli “kaynak gösterdik” diyerek kullanmak: kaynak göstermek lisans yerine geçmez."],
  "resources": [KVKK, FSEK, METAAI, ALT]},
 "fields": [
  {"id": "kt_photo_subject", "label": "Fotoğraf Konuları", "en": "Photo Subjects", "type": "multiselect",
   "explanation": "Kreatiflerde öncelikli kullanılacak fotoğraf türleri.",
   "scenario": "Ürün, hizmet ve kitleye göre iki-dört konu seçin.",
   "example": "Hizmet markası “gerçek ekip + kullanım anı + mekân” seçerse çekim planı bu üç konuya göre yapılır.",
   "rule": "Kreatiflerde öncelikli fotoğraf konuları: {labels}.",
   "recommend": [{"field": "brand_imagery", "map": {"RealPhotos": ["people", "moment", "place"], "Product": ["product", "detail"]}}],
   "options": [
    o("people", "Gerçek ekip ve müşteriler", "Markanın kendi çalışanları ve izin veren müşterileri.", "Güven ve samimiyet isteyen hizmet markalarında.", "Ekibin ofisteki doğal çalışma anı."),
    o("product", "Ürün yakın planı", "Ürünün sade zeminde net çekimi.", "Ürün satan markalarda.", "Beyaz zeminde ürün, üç açıdan."),
    o("moment", "Kullanım anı", "Ürünün ya da hizmetin gerçek kullanımı.", "Faydayı göstermek için.", "Müşterinin ürünü kullanırken çekilmiş fotoğrafı."),
    o("place", "Mekân ve ortam", "Mağaza, ofis, üretim alanı.", "Yerel işletme ve üretici markalarda.", "Atölyenin geniş açı fotoğrafı."),
    o("detail", "Detay ve doku", "Malzeme, el işçiliği, yakın detay.", "Kalite ve özen anlatmak için.", "Dikiş detayının makro çekimi."),
    o("flatlay", "Yukarıdan düzenleme (flat lay)", "Nesnelerin yukarıdan düzenli yerleşimi.", "Ürün setleri ve sosyal medya içeriklerinde.", "Masa üzerinde ürün ve aksesuarlar."),
    o("lifestyle", "Yaşam tarzı", "Hedef kitlenin yaşamından sahneler.", "Tüketici markalarında.", "Sabah kahvaltısında ürün.")]},
  {"id": "kt_photo_grade", "label": "Işık ve Renk Tonu", "en": "Lighting & Color Grading", "type": "select",
   "explanation": "Fotoğrafların ortak ışık ve renk düzenleme (color grading) dili. Bütün fotoğraflar aynı ayarla teslim edilir.",
   "scenario": "Görsel karakterle uyumlu seçin; kararsızsanız doğal ışık önerilir.",
   "example": "“Sıcak ton” seçildiyse bütün fotoğraflar aynı sıcaklık ve kontrast ayarıyla (preset / LUT) düzenlenir.",
   "rule": "Fotoğraf ışık ve renk tonu: {label}. Bütün fotoğraflar markanın tek renk düzenleme ayarından (preset / LUT) geçer; ayar dosyası varlık kütüphanesinde tutulur.",
   "options": [
    o("natural", "Doğal ışık, gerçekçi renk (önerilen)", "Gün ışığı, gerçek renkler, hafif kontrast.", "Çoğu marka için.", "Pencere ışığında doğal renkli ürün.", "Fotoğraflar doğal ışıkla çekilir; renkler gerçeğe yakın, cilt tonları doğal kalır."),
    o("warm", "Sıcak ton", "Altın ve turuncuya kayan sıcak renkler.", "Samimi, gıda ve yaşam tarzı markalarında.", "Gün batımı tonlarında sahne."),
    o("cool", "Soğuk ve temiz", "Mavi-gri tonlar, beyaz zemin, net ışık.", "Teknoloji, sağlık ve temizlik markalarında.", "Soğuk beyaz ışıkta laboratuvar."),
    o("contrast", "Yüksek kontrast", "Belirgin gölgeler, derin siyahlar.", "Cesur, spor ve moda markalarında.", "Sert yan ışıkla portre."),
    o("soft", "Yumuşak / pastel", "Düşük kontrast, açık tonlar.", "Kozmetik, bebek ve butik markalarda.", "Pastel zeminde yumuşak ışıklı ürün."),
    o("tinted", "Marka rengine bürünmüş ton / duotone", "Fotoğraflar marka rengine kaydırılır ya da iki renge indirgenir.", "Güçlü renk kimliği olan markalarda.", "Mavi-beyaz duotone ekip fotoğrafları.", "Fotoğraflar ana marka rengine bürünmüş ton ya da iki marka rengiyle duotone olarak düzenlenir; ürün renginin önemli olduğu görsellerde ürün rengi değiştirilmez.")]},
  {"id": "kt_photo_comp", "label": "Kadraj ve Çekim Kuralları", "en": "Framing Rules", "type": "multiselect",
   "explanation": "Çekimde ve fotoğraf seçiminde uygulanacak kadraj kuralları.",
   "scenario": "Çekim planlanan bütün içeriklerde.",
   "example": "Kampanya çekiminde modelin bakışı sağa, metin alanı sağda boş bırakılır.",
   "rule": "Fotoğraf kadraj ve çekim kuralları: {labels}.",
   "options": [
    o("space", "Metin için boş alan", "Kadrajda başlık ve logo için sade alan bırakılır.", "Kreatifte kullanılacak her çekimde.", "Ürünün üstünde boş gökyüzü."),
    o("formats", "Her çekimde dikey ve yatay", "Aynı sahne 9:16, 4:5 ve 16:9'a uygun çekilir.", "Birden çok format üretiliyorsa.", "Geniş kadraj; kırpınca üç format çıkar.", "Kampanya çekimleri dikey, kare ve yatay kırpmaya yetecek genişlikte yapılır; ana öğe merkezde kalır."),
    o("eye_level", "Göz hizası ve doğal açı", "Abartılı açı yerine göz hizası.", "Samimi ve güvenilir anlatımda.", "Konuşan kişi göz hizasından."),
    o("gaze", "Bakış yönü mesaja", "Fotoğraftaki kişinin bakışı başlığa ya da CTA'ya yönelir.", "İnsan fotoğraflı reklamlarda.", "Model sağa bakar, başlık sağda."),
    o("real", "Sahnelenmemiş gerçek an", "Poz verilmiş stok hissi yerine doğal an.", "Gerçek ekip ve müşteri çekimlerinde.", "Toplantıda kahkaha anı."),
    o("clean", "Sade arka plan", "Dikkat dağıtan nesne, başka marka logosu ve karışık arka plan yok.", "Her çekimde.", "Arka plandaki rakip ürün kaldırılır.", "Fotoğrafta başka markanın logosu, rakip ürünü ve dikkat dağıtan nesne bulunmaz.")]},
  {"id": "kt_people", "label": "İnsan Görselleri ve İzinler", "en": "People in Visuals & Consent", "type": "multiselect",
   "explanation": "Tanınabilir kişi görüntüsü kişisel veridir; tanıtımda kullanımı için hukuki dayanak (genellikle açık rıza) ve aydınlatma gerekir. Hukuki ayrıntılar hukuk / KVKK sorumlusuyla teyit edilir.",
   "scenario": "Kreatiflerde insan görseli kullanan her marka için.",
   "example": "Müşteri fotoğrafı için yazılı izin formu: kullanım yerleri, süre ve geri alma yolu yazılı.",
   "rule": "İnsan görselleri ve izinler: {labels}. Hukuki dayanak ve aydınlatma metni hukuk / KVKK sorumlusunun teyidiyle hazırlanır.",
   "agents": ["KV", "FO", "TL"],
   "options": [
    o("release", "Yazılı kullanım izni", "Kullanım yeri, süresi ve geri alma yolu yazılı izin.", "Tanınabilir her kişi için.", "Çekim günü imzalanan izin formu.", "Tanınabilir her kişi için kullanım yerlerini, süresini ve iznin geri alınma yolunu gösteren yazılı izin alınır ve kaydedilir; izin süresi dolan görsel yayından kaldırılır."),
    o("children", "Çocuk görsellerinde veli izni", "18 yaş altı için veli izni; mümkünse yüz gösterilmez.", "Çocuk görseli kullanılıyorsa.", "Arkadan çekilmiş çocuk fotoğrafı.", "18 yaş altı kişilerin görselleri yalnız veli / vasi izniyle kullanılır; tercihen yüz gösterilmez, ad ve okul bilgisi yazılmaz."),
    o("employees", "Ayrılan çalışanın görselleri", "Çalışan ayrılınca izni ve görselleri gözden geçirilir.", "Ekip fotoğrafı kullanan markalarda.", "Ayrılan çalışanın fotoğrafı kariyer sayfasından kaldırılır.", "Çalışan ayrıldığında görselleri yeni kreatiflerde kullanılmaz; yayındaki görsellerin durumu izin metnine göre gözden geçirilir."),
    o("diversity", "Gerçekçi çeşitlilik", "Yaş, cinsiyet ve görünüm çeşitliliği kitleyi yansıtır.", "Geniş kitleye hitap eden markalarda.", "Farklı yaşlardan müşteriler."),
    o("no_stereotype", "Kalıp yargı ve ayrımcı temsil yok", "Meslek, cinsiyet ve yaş klişeleri kullanılmaz.", "Her zaman önerilir.", "Mühendis rolünde yalnız erkek gösterilmez.", "Kreatiflerde cinsiyet, yaş, köken ve engellilik üzerinden kalıp yargı ve aşağılayıcı temsil kullanılmaz."),
    o("retouch", "Doğal rötuş sınırı", "Leke ve toz temizliği yapılır; beden ve ürün sonucu değiştirilmez.", "Kozmetik, sağlık ve ürün sonucu gösteren markalarda.", "Öncesi-sonrası görselinde rötuş yok.", "Rötuş geçici kusurlarla (toz, leke, ışık) sınırlıdır; beden, yüz hatları ve ürünün sağladığı sonuç değiştirilmez.")]},
  {"id": "kt_stock_ai", "label": "Stok ve Yapay Zekâ Görselleri", "en": "Stock & AI Imagery", "type": "multiselect",
   "explanation": "Lisanslı stok görsellerin ve yapay zekâ ile üretilen görsellerin kuralları. Görsel kaynak türleri Kurumsal Kimlik › Görsel ve Fotoğraf Dili'nde seçilir.",
   "scenario": "Stok ya da yapay zekâ görseli kullanılıyorsa.",
   "example": "Her stok görsel için kaynak, lisans türü ve indirme tarihi tabloya yazılır; yapay zekâ ile üretilmiş gerçekçi görsel platformda etiketlenir.",
   "rule": "Stok ve yapay zekâ görselleri: {labels}.",
   "agents": ["AI", "TL", "AD"],
   "recommend": [{"field": "brand_imagery", "map": {"Stock": ["license", "adapt"], "AI": ["license", "ai_label", "ai_not_real", "ai_people", "ai_library"]}}],
   "options": [
    o("license", "Lisans kaydı", "Kaynak, lisans türü, tarih ve kullanım sınırı kaydedilir.", "Stok ya da satın alınmış görsel kullanılıyorsa.", "Varlık tablosunda lisans sütunu.", "Her stok, satın alınmış ve yapay zekâ görseli için kaynak, lisans türü, tarih ve kullanım sınırı varlık kütüphanesinde kaydedilir; lisansı belirsiz görsel kullanılmaz."),
    o("adapt", "Stok görsel marka tonuna uyarlanır", "Renk tonu marka ayarına çekilir, kadraj ızgaraya uyarlanır.", "Stok görsel kullanan markalarda.", "Stok fotoğrafa marka preset'i uygulanır."),
    o("ai_label", "Gerçekçi yapay zekâ görseli etiketlenir", "Platformun yapay zekâ etiketi ya da açıklama notu kullanılır.", "Yapay zekâ ile gerçekçi görsel üretiliyorsa.", "Instagram'da yapay zekâ etiketi açık.", "Yapay zekâ ile üretilmiş ya da önemli ölçüde değiştirilmiş gerçekçi görsel ve videolar yayımlanırken platformun etiketi ya da açıklamada not kullanılır."),
    o("ai_not_real", "Gerçek ürün ve sonuç yerine kullanılmaz", "Ürünün kendisi, sonucu ve gerçek mekân yapay zekâ ile gösterilmez.", "Yapay zekâ görseli kullanılıyorsa.", "Ürün fotoğrafı gerçek çekimdir; arka plan yapay zekâ olabilir.", "Ürünün kendisi, ürün / hizmet sonucu, gerçek mekân ve gerçek müşteri yapay zekâ görseliyle temsil edilmez; yapay zekâ yalnız kavramsal ve dekoratif öğelerde kullanılır."),
    o("ai_people", "Gerçek kişiye benzeyen yüz üretilmez", "Tanınmış ya da gerçek bir kişiye benzeyen görsel üretilmez.", "Yapay zekâ ile insan görseli üretiliyorsa.", "Ünlüye benzeyen yapay zekâ modeli kullanılmaz.", "Gerçek ya da tanınmış bir kişiye benzeyen yüz, ses ve görüntü yapay zekâ ile üretilmez."),
    o("ai_library", "Onaylı stil promptu kütüphanesi", "Marka stilini veren onaylı prompt ve referanslar.", "Yapay zekâ görsel üretimi düzenli yapılacaksa.", "“Marka stili v2” prompt şablonu.", "Yapay zekâ görselleri onaylı stil promptu ve referans görsellerle üretilir; prompt kütüphanesi sürümlenir.")]}]})

# 6 — Hareket, Video & Ses Kimliği
SECTIONS.append({
 "id": "kt_motion", "name": "Hareket, Video & Ses Kimliği", "en": "Motion, Video & Sonic Identity", "icon": "▶", "agents": ["MO", "VE", "SE"],
 "desc": "Reels, Shorts, TikTok ve YouTube videolarının kreatif dili: akış, kurgu temposu, hareket dili, ekran yazısı ve altyazı, ses kimliği, kapak ve küçük resim",
 "guide": {
  "purpose": "Video kreatiflerinde marka çizgisi yalnız logoyla değil; tempo, geçişler, ekran yazısı stili ve sesle kurulur. Video türleri, teslim paketi, seslendirme ve video onay aşamaları Kreatif Tasarım › Video Üretimi'nde; burada bütün videolarda ortak hareket ve ses dili belirlenir. Videoların çoğu sessiz izlendiği için anlam ekran yazısı ve altyazıyla da verilir; saniyede üçten fazla yanıp sönme kullanılmaz (WCAG 2.3.1).",
  "criteria": [
   "İlk 2 saniye ne izleneceğini gösterir.",
   "Her videoda okunur altyazı / ekran yazısı vardır.",
   "Geçişler, yazı animasyonları ve logo kapanışı her videoda aynıdır.",
   "Müzik ve ses efektlerinin lisansı kayıtlıdır."],
  "pitfalls": [
   "Logoyla açılan uzun girişler: izleyici ilk saniyelerde ayrılır.",
   "Her videoda farklı geçiş efekti ve yazı animasyonu kullanmak.",
   "Kişisel hesapta kullanılabilen popüler müziği işletme hesabında kullanmak (ticari kullanım lisansı farklıdır).",
   "Altyazıyı platform arayüzünün altına yerleştirmek."],
  "resources": [CAPS, FLASH, YTCAP, YTTHUMB, TIKTOK, FSEK]},
 "fields": [
  {"id": "kt_video_flow", "label": "Dikey Video Akışı", "en": "Short Video Structure", "type": "select", "showIf": F("reels", "social_ads"),
   "explanation": "Kısa dikey videoların temel kurgu şablonu.",
   "scenario": "Erişim hedefli Reels / TikTok için kanca ile başlayan akış önerilir.",
   "example": "0–2 sn: “Faturanız neden yüksek?” yazılı kanca; 3–5 sn: çözüm vaadi; gövde: üç ipucu; son 2 sn: CTA ve logo.",
   "rule": "Dikey video akışı: {label}.",
   "options": [
    o("hook", "Kanca → değer → gövde → CTA (önerilen)", "İlk 2 saniyede kanca, 3–5 saniyede değer vaadi, sonra içerik, sonda CTA.", "Erişim ve izlenme süresi hedefli videolarda.", "Soruyla açılan ve CTA ile biten 20 saniyelik video.", "İlk 2 saniyede görsel ve yazılı kanca, ilk 5 saniyede değer vaadi verilir; video logo animasyonuyla başlamaz, CTA ve logo son 2–3 saniyededir."),
    o("problem", "Sorun → çözüm → sonuç", "Bir sorunu gösterip ürün / hizmetle çözümünü anlatır.", "Ürün ve hizmet tanıtımında.", "Dağınık masa → düzenleyici ürün → düzenli masa.", "Video sorunla açılır, çözüm ortada, sonuç ve CTA sonda gösterilir; sonuç abartılmaz."),
    o("tutorial", "Adım adım anlatım", "Numaralı adımlarla nasıl yapılır videosu.", "Eğitim ve ipucu içeriklerinde.", "“3 adımda kurulum”.", "Adımlar ekranda numarayla yazılır; her adım en çok 5 saniyedir."),
    o("loop", "Tek sahne / döngü", "Başı ve sonu birleşen kısa döngü.", "Ürün vitrini ve atmosfer videolarında.", "Ürünün dönen 6 saniyelik döngüsü.", "Döngü videolarında son kare ilk kareye kesintisiz bağlanır; metin tek ve sabittir.")]},
  {"id": "kt_pace", "label": "Kurgu Temposu", "en": "Editing Pace", "type": "select", "showIf": F(*VID, "social_ads"),
   "explanation": "Kesmeler arasındaki ortalama süre.",
   "scenario": "Görsel karakterle uyumlu seçin.",
   "example": "Orta tempoda planlar ortalama 2–4 saniye sürer.",
   "rule": "Kurgu temposu: {label}.",
   "options": [
    o("fast", "Hızlı (1–2 sn)", "Sık kesme, enerjik müzik.", "Genç kitle ve eğlenceli markalarda.", "Ritme göre kesilen ürün kurgusu."),
    o("medium", "Orta (2–4 sn) (önerilen)", "Okunmaya ve anlaşılmaya zaman tanıyan tempo.", "Çoğu marka için.", "Her ipucu 3 saniye ekranda."),
    o("calm", "Sakin (4 sn ve üstü)", "Uzun planlar, yavaş kamera hareketi.", "Prestijli, doğal ve sağlık markalarında.", "Yavaş kaydırmalı mekân videosu.")]},
  {"id": "kt_motion_lang", "label": "Hareket Dili", "en": "Motion Language", "type": "multiselect", "showIf": F(*VID, "social_ads", "display", "web"),
   "explanation": "Animasyon ve geçişlerin ortak kuralları.",
   "scenario": "Video ve animasyonlu kreatif üretiliyorsa.",
   "example": "Bütün yazılar aynı yönden 0,4 saniyede kayarak gelir; logo kapanışı her videoda aynı 1,5 saniyelik animasyondur.",
   "rule": "Hareket dili: {labels}.",
   "options": [
    o("logo_anim", "Standart logo animasyonu (1–2 sn)", "Kapanışta ya da köşede kullanılan tek logo animasyonu.", "Video üreten her marka için.", "1,5 saniyelik logo çizim animasyonu.", "Videolar aynı 1–2 saniyelik logo animasyonuyla kapanır; logo animasyonu açılışta kullanılmaz."),
    o("kinetic", "Kinetik tipografi", "Yazının hareketle anlam kazanması.", "Mesaj odaklı ve sessiz izlenen videolarda.", "Kelimelerin konuşma ritmiyle belirmesi.", "Kinetik tipografi okunma süresini kısaltmaz; her yazı en az okunması kadar ekranda kalır."),
    o("transitions", "Tek tip geçiş", "Bütün videolarda aynı geçiş (kesme, kayma ya da marka şekliyle maske).", "Tutarlılık için.", "Marka şeklinin ekranı kaplayıp açılmasıyla geçiş.", "Videolarda tek tip geçiş kullanılır; hazır efekt paketlerinden rastgele geçiş eklenmez."),
    o("easing", "Ortak süre ve yumuşatma", "Animasyonlar aynı süre aralığında ve aynı yumuşatma eğrisiyle.", "Animasyonlu her kreatifte.", "Bütün girişler 0,3–0,5 sn, ease-out.", "Kreatif animasyonlarında giriş-çıkış süresi 0,3–0,6 saniyedir ve aynı yumuşatma eğrisi (ease-out) kullanılır."),
    o("no_flash", "Yanıp sönme sınırı", "Saniyede üçten fazla yanıp sönme yok.", "Her zaman önerilir.", "Flaş efekti kullanılmaz.", "Hiçbir kreatifte saniyede üçten fazla yanıp sönme ve sert parlaklık değişimi kullanılmaz (WCAG 2.3.1)."),
    o("purposeful", "Hareket mesajı destekler", "Süs için değil, dikkat yönlendirmek için hareket.", "Her zaman önerilir.", "Yalnız CTA hafifçe büyür.", "Hareket yalnız dikkati mesaja ya da CTA'ya yönlendirmek için kullanılır; aynı anda birden çok öğe hareket etmez.")]},
  {"id": "kt_subtitles", "label": "Ekran Yazısı ve Altyazı Stili", "en": "On-screen Text & Captions", "type": "multiselect", "showIf": F(*VID, "social_ads"),
   "explanation": "Videolardaki altyazı ve ekran yazısının görünümü. Altyazı dosyası ve dil sürümleri Kreatif Tasarım › Video Üretimi › Altyazı ve Metin Dökümü'nde belirlenir.",
   "scenario": "Video üreten her marka için; sessiz izleme yaygındır.",
   "example": "Beyaz, kalın marka fontunda, en çok iki satır, anahtar kelime vurgu renginde altyazı.",
   "rule": "Ekran yazısı ve altyazı: {labels}.",
   "options": [
    o("always", "Her videoda altyazı", "Konuşma ve önemli sesler yazıyla verilir.", "Her zaman önerilir.", "Sessiz izleyen de anlar.", "Konuşmalı her videoda altyazı bulunur; anlamlı sesler köşeli parantezle yazılır."),
    o("brand_font", "Marka fontu ve sabit stil", "Altyazı marka fontu, sabit renk ve kutu stiliyle.", "Tutarlılık için.", "Beyaz yazı, yarı saydam koyu kutu."),
    o("safe", "Güvenli alanda", "Altyazı platform arayüzünün altında kalmaz.", "Dikey videolarda.", "Altyazı ekranın ortasının biraz altında.", "Altyazı dikey videoda güvenli alanın içinde, ekranın orta-alt bölümündedir."),
    o("lines", "En çok iki satır, satır başına 32–42 karakter", "Uzun cümle bölünür.", "Okunurluk için.", "İki satırlık kısa altyazı.", "Altyazı en çok iki satırdır, satır başına 32–42 karakter; her altyazı en az 1 saniye ekranda kalır."),
    o("highlight", "Anahtar kelime vurgusu", "Her altyazıda en çok bir kelime vurgu renginde.", "Kısa video ve reklamlarda.", "“ücretsiz” kelimesi turuncu.", "Her altyazı satırında en çok bir anahtar kelime vurgu renginde gösterilir."),
    o("check", "Otomatik altyazı düzeltilir", "Platformun otomatik altyazısı yayından önce kontrol edilir.", "Otomatik altyazı kullanılıyorsa.", "Marka adı ve Türkçe karakterler düzeltilir.", "Otomatik altyazı yayından önce okunur; marka adı, ürün adları, rakamlar ve Türkçe karakterler düzeltilir.")]},
  {"id": "kt_sound", "label": "Ses Kimliği", "en": "Sonic Identity", "type": "multiselect", "showIf": F(*VID, "social_ads"),
   "explanation": "Videolarda markayı tanıtan ses öğeleri ve müzik kuralları. Seslendirme sesi Kreatif Tasarım › Video Üretimi › Seslendirme'de belirlenir.",
   "scenario": "Video üreten her marka için en azından müzik lisansı kuralı önerilir.",
   "example": "Her videonun son 2 saniyesinde markanın 1,5 saniyelik ses logosu çalar.",
   "rule": "Ses kimliği: {labels}.",
   "options": [
    o("sonic_logo", "Ses logosu / jingle", "Logo animasyonuyla birlikte çalan kısa ses imzası.", "Video ve reklam yoğun markalarda.", "Üç notalık ses logosu.", "Videolar markanın ses logosuyla kapanır; ses logosu değiştirilmez ve başka müzikle üst üste bindirilmez."),
    o("licensed", "Lisanslı müzik ve kayıt", "Müzik lisansı (kaynak, lisans türü, süre) kaydedilir.", "Her zaman önerilir.", "Lisans kütüphanesinden satın alınmış parça.", "Videolarda yalnız ticari kullanım lisansı olan müzik ve ses efekti kullanılır; lisans kaydı varlık kütüphanesinde tutulur."),
    o("platform_lib", "Platformun ticari müzik kütüphanesi", "İşletme hesabında platformun ticari kullanıma açık kütüphanesi.", "Sosyal medyada trend müzik kullanmak isteyen markalarda.", "İşletme hesabında ticari ses kütüphanesinden parça.", "İşletme hesaplarında yalnız platformun ticari kullanıma açık müzik kütüphanesi kullanılır; kişisel hesaplara açık popüler müzik reklam ve tanıtım videosunda kullanılmaz."),
    o("music_mood", "Müzik karakteri tanımlı", "Müzik türü ve temposu marka karakterine göre.", "Tutarlı his için.", "Sakin akustik altyapı.", "Müzik seçimi görsel karakterle uyumlu tanımlı türden yapılır; her videoda farklı tür kullanılmaz."),
    o("sfx", "Tutarlı ses efektleri", "Geçiş ve vurgu için aynı efekt seti.", "Kurgu yoğun videolarda.", "Aynı “whoosh” efekti.", "Geçiş ve vurgu sesleri tek bir efekt setinden seçilir; ses seviyesi konuşmayı bastırmaz."),
    o("silent_ok", "Sessiz izlemede de anlaşılır", "Mesaj sesi açmadan da anlaşılır.", "Her zaman önerilir.", "Ekran yazısıyla anlatılan video.", "Videonun ana mesajı ses kapalıyken de ekran yazısı ve görüntüyle anlaşılır.")]},
  {"id": "kt_cover", "label": "Kapak ve Küçük Resim", "en": "Covers & Thumbnails", "type": "multiselect", "showIf": F(*VID),
   "explanation": "Reels kapağı ve YouTube küçük resminin kuralları. YouTube özel küçük resimde videoda 3840×2160, Shorts'ta 2160×3840 önerir; en az 640 px, JPG ya da PNG.",
   "scenario": "Video yayımlanan her hesap için.",
   "example": "Her eğitim videosunun küçük resminde solda konuşmacı yüzü, sağda en çok 4 kelimelik başlık, köşede seri numarası.",
   "rule": "Video kapak ve küçük resim kuralları: {labels}.",
   "options": [
    o("reels_cover", "Reels kapak şablonu", "Profil ızgarasında görünen kapak için başlık ve marka öğesi.", "Reels yayımlanıyorsa.", "Kapakta konu başlığı ve köşe öğesi.", "Reels kapakları şablondan üretilir: konu başlığı ve marka öğesi merkezdeki kare alanda bulunur.", showIf=F("reels")),
    o("yt_thumb", "YouTube küçük resmi: yüz / ürün + en çok 5 kelime", "Net bir odak ve kısa başlık.", "YouTube videosu yayımlanıyorsa.", "Konuşmacı yüzü ve “3 hata” başlığı.", "YouTube küçük resmi tek odak (yüz ya da ürün) ve en çok 5 kelimelik başlıktan oluşur; videoda 3840×2160 (en az 640 px genişlik), JPG ya da PNG olarak hazırlanır.", showIf=F("youtube")),
    o("series", "Seri kapakları aynı düzende", "Bir serinin bütün kapakları aynı şablonla.", "Video serisi yayımlanıyorsa.", "“Bölüm 4” etiketiyle aynı düzen."),
    o("honest", "Kapak içeriği yansıtır", "Videoda olmayan bir şeyi vaat eden kapak kullanılmaz.", "Her zaman önerilir.", "Kapaktaki ürün videoda gösterilir.", "Kapak ve küçük resim videoda gerçekten bulunan içeriği gösterir; yanıltıcı görsel ya da abartılı başlık kullanılmaz.")]}]})

# 7 — Sosyal Medya Kreatif Şablonları
SECTIONS.append({
 "id": "kt_social", "name": "Sosyal Medya Kreatif Şablonları", "en": "Social Media Creative Templates", "icon": "▣", "agents": ["SM", "DT", "AD"],
 "desc": "Tek görsel, carousel ve story için şablon türleri ve kuralları ile profil ızgarasının görünümü",
 "guide": {
  "purpose": "Sosyal medyada en çok tekrar eden içerik türleri için hazır şablonlar hem üretimi hızlandırır hem marka çizgisini korur. Mecralar, içerik formatları, gönderi metni ve etiket politikası Pazarlama › Sosyal Medya'da; ölçü tablosu Kreatif Tasarım › Tasarım Teslim Standardı'nda belirlenir. Burada her içerik türünün görsel şablonu ve carousel / story kuralları yazılır.",
  "criteria": [
   "En sık kullanılan içerik türlerinin her biri için onaylı şablon vardır.",
   "Carousel'in ilk kartı tek başına anlaşılır ve kaydırmaya davet eder.",
   "Story'lerde metin ve çıkartmalar güvenli alandadır.",
   "Profil ızgarası bütün olarak düzenli görünür."],
  "pitfalls": [
   "Her gönderiyi sıfırdan tasarlamak: üretim yavaşlar, akış dağınıklaşır.",
   "Carousel'de bütün bilgiyi ilk karta sığdırmak.",
   "Özel gün gönderilerinde marka çizgisini tamamen bırakmak.",
   "Önce-sonra görsellerinde ışık ve açıyı değiştirerek farkı abartmak."],
  "resources": [CONTRAST, ALT]},
 "fields": [
  {"id": "kt_templates", "label": "Şablon Türleri", "en": "Template Types", "type": "multiselect", "showIf": F("ig_post", "carousel", "story"),
   "explanation": "Hazır görsel şablonu bulunacak içerik türleri.",
   "scenario": "Pazarlama › İçerik Kategorileri'ndeki en sık türleri seçin; 5–8 şablon çoğu marka için yeterlidir.",
   "example": "Duyuru, ipucu, müşteri yorumu ve kampanya şablonları: her biri tek görsel ve story sürümüyle.",
   "rule": "Sosyal medya şablon türleri: {labels}. Her şablonun tek görsel ve (story kullanılıyorsa) story sürümü bulunur.",
   "options": [
    o("announce", "Duyuru / haber", "Yenilik, açılış ve haber duyurusu.", "Düzenli duyuru yapan markalarda.", "“Yeni şubemiz açıldı” kartı."),
    o("product", "Ürün / hizmet tanıtımı", "Tek ürün ya da hizmetin faydasıyla tanıtımı.", "Satış odaklı hesaplarda.", "Ürün görseli + fayda başlığı + fiyat."),
    o("tip", "İpucu / bilgi kartı", "Kısa eğitici bilgi.", "Uzmanlık gösteren markalarda.", "“Bilmeniz gereken 1 şey” kartı."),
    o("quote", "Alıntı / müşteri yorumu", "Müşteri ya da uzman sözü.", "Sosyal kanıt için.", "Tırnak işareti, yorum ve müşteri adı.", "Müşteri yorumları yalnız izinli ve gerçek yorumlardan alınır; ad ve fotoğraf izinle kullanılır."),
    o("stat", "Rakam / istatistik", "Tek büyük rakam ve açıklaması.", "Başarı ve veri anlatan içeriklerde.", "“%98 müşteri memnuniyeti” — kaynaklı.", "Rakam kartlarında kaynak ve dönem yazılır (Ortak Bilgiler › Başarı Metrikleri)."),
    o("event", "Etkinlik / webinar", "Tarih, saat, yer ve kayıt bağlantısı.", "Etkinlik düzenleyen markalarda.", "Konuşmacı fotoğraflı webinar kartı."),
    o("campaign", "Kampanya / indirim", "Teklif, süre ve koşul.", "Kampanya yapan markalarda.", "“%20 indirim · 30 Haziran'a kadar”.", "Kampanya kartlarında teklif, süre ve temel koşul okunur boyutta yazılır; yıldızlı dipnotla koşul gizlenmez."),
    o("special_day", "Özel gün", "Bayram, anma ve özel günler.", "Özel gün paylaşımı yapan markalarda.", "Marka renklerinde bayram kartı.", "Özel gün kreatiflerinde de logo, marka renkleri ve sabit marka öğesi korunur; anma günlerinde satış dili kullanılmaz."),
    o("team", "Ekip tanıtımı", "Çalışan tanıtımı ve kurum kültürü.", "İşveren markası çalışan markalarda.", "“Ekibimizle tanışın” kartı."),
    o("before_after", "Önce / sonra", "Değişimin karşılaştırması.", "Hizmet sonucu gösterilebilen markalarda.", "Yenilenen mutfağın önce-sonra görseli.", "Önce / sonra görselleri aynı açı, ışık ve kadrajla çekilir; rötuşla sonuç değiştirilmez ve gerçek bir işe aittir."),
    o("hiring", "İş ilanı", "Açık pozisyon duyurusu.", "İşe alım yapan markalarda.", "“Ekibimize katıl” kartı.")]},
  {"id": "kt_carousel", "label": "Carousel Kuralları", "en": "Carousel Rules", "type": "multiselect", "showIf": F("carousel"),
   "explanation": "Kaydırmalı gönderilerin tasarım kuralları.",
   "scenario": "Carousel üretiliyorsa.",
   "example": "1. kart kanca başlığı ve kaydırma oku, 2–6. kartlar numaralı içerik, 7. kart özet ve CTA.",
   "rule": "Carousel kuralları: {labels}.",
   "options": [
    o("hook", "İlk kart kanca", "İlk kart tek mesajla merak uyandırır.", "Her carousel'de.", "“Bu 5 hatayı yapıyor musunuz?”", "Carousel'in ilk kartı tek bir kanca cümlesi ve ana görselden oluşur; içerik ilk karta sıkıştırılmaz."),
    o("numbering", "Kart numarası / ilerleme", "Okuyucu kaçıncı kartta olduğunu görür.", "Liste ve adım içeriklerinde.", "Sağ üstte “3/7”.", "Kartlarda sabit konumda numara ya da ilerleme göstergesi bulunur."),
    o("cue", "Kaydırma işareti", "İlk kartlarda kaydırmaya davet eden ok ya da taşan öğe.", "Her carousel'de önerilir.", "Sağ kenardan taşan görsel."),
    o("continuity", "Kartlar arası devam eden öğe", "Bir çizgi ya da görsel kartlar boyunca devam eder.", "Bütünlük hissi için.", "Kartları birleştiren yatay çizgi."),
    o("last_cta", "Son kart CTA", "Son kartta özet ve eylem çağrısı.", "Her carousel'de.", "“Kaydet ve paylaş” + web adresi.", "Son kart özet ve tek bir CTA içerir."),
    o("same_grid", "Bütün kartlarda aynı ızgara", "Başlık, metin ve numara her kartta aynı yerde.", "Her carousel'de.", "Başlık her kartta üstte aynı satırda."),
    o("words", "Kart başına en çok 25 kelime", "Kart metni kısa tutulur.", "Okunurluk için.", "Başlık + iki kısa satır.", "Carousel kartı başına metin en çok 25 kelimedir.")]},
  {"id": "kt_story", "label": "Story Kuralları", "en": "Story Rules", "type": "multiselect", "showIf": F("story"),
   "explanation": "Story kreatiflerinin kuralları. Story kullanımı ve saati Pazarlama › Sosyal Medya'da belirlenir.",
   "scenario": "Story üretiliyorsa.",
   "example": "3 karelik seri: bağlam, içerik, bağlantı çıkartmalı CTA; her karede köşe öğesi.",
   "rule": "Story kuralları: {labels}.",
   "options": [
    o("series", "3–5 karelik seri", "İlk kare bağlamı verir, son kare eylem çağırır.", "Story ile anlatım yapılıyorsa.", "Duyuru → ayrıntı → bağlantı.", "Story serileri 3–5 karedir; ilk kare konuyu, son kare eylemi verir."),
    o("interactive", "Etkileşim çıkartmaları", "Anket, soru, test çıkartmaları.", "Etkileşim hedefli hesaplarda.", "“Hangisini tercih edersin?” anketi.", "Etkileşim çıkartmaları marka renklerine uygun seçilir ve güvenli alanda yerleştirilir."),
    o("link", "UTM'li bağlantı çıkartması", "Bağlantı çıkartması ve UTM parametresi.", "Siteye trafik isteniyorsa.", "“Ürünü incele” bağlantısı.", "Bağlantı çıkartmaları UTM parametreli adrese gider ve güvenli alanda yer alır."),
    o("frame", "Story marka çerçevesi", "Sabit köşe öğesi ya da üst bant.", "Tutarlılık için.", "Üstte ince marka rengi bant."),
    o("repost", "Paylaşılan gönderi düzeni", "Akış gönderisi story'de paylaşılırken şablonlu zeminle.", "Akış gönderilerini story'de duyuran hesaplarda.", "Marka renginde zemin ve “Yeni gönderi” etiketi.")]},
  {"id": "kt_feed", "label": "Profil Izgarası Görünümü", "en": "Profile Grid Look", "type": "select", "showIf": F("ig_post", "carousel", "reels"),
   "explanation": "Instagram profilinde gönderilerin bir arada nasıl görüneceği.",
   "scenario": "Profil ziyaretinin önemli olduğu markalarda renk ritmi önerilir.",
   "example": "Renk ritminde açık, koyu ve fotoğraflı gönderiler sırayla paylaşılır.",
   "rule": "Profil ızgarası görünümü: {label}.",
   "options": [
    o("rhythm", "Renk ritmi (önerilen)", "Zemin türleri belirli bir sırayla dönüşümlü kullanılır.", "Düzenli ama esnek bir profil için.", "Açık – fotoğraf – marka rengi sırası.", "Akış gönderileri seçili zemin türleri arasında dönüşümlü paylaşılır; aynı zemin üst üste üç kez kullanılmaz."),
    o("checker", "Dama düzeni", "Fotoğraflı ve düz zeminli gönderiler sırayla.", "Profil görünümünü önemseyen markalarda.", "Bir fotoğraf, bir düz renk.", "Fotoğraflı ve düz zeminli gönderiler sırayla paylaşılır; plan profil ızgarası önizlemesinde kontrol edilir."),
    o("row", "Satır bazlı seri", "Her satır (3 gönderi) bir konu ya da panorama.", "Kampanya dönemlerinde.", "Üç gönderiden oluşan panorama.", "Satır serileri tek seferde ve doğru sırayla paylaşılır; her gönderi tek başına da anlaşılır."),
    o("free", "Serbest", "Her gönderi bağımsız tasarlanır; ortaklık yalnız marka öğeleriyle sağlanır.", "Yoğun ve gündem odaklı paylaşım yapan hesaplarda.", "Gündeme göre değişen gönderiler.", "Profil ızgarası için ayrı düzen uygulanmaz; her gönderi marka çekirdek öğelerini taşır.")]}]})

# 8 — Dijital Reklam, E-posta & Web Görselleri
SECTIONS.append({
 "id": "kt_digital", "name": "Dijital Reklam, E-posta & Web Görselleri", "en": "Digital Ads, Email & Web Visuals", "icon": "⊡", "agents": ["RT", "DT", "AD"],
 "desc": "Reklam kreatiflerinin kuralları, görüntülü reklam ölçüleri ve banner kuralları, e-posta görselleri, web ve paylaşım görselleri",
 "guide": {
  "purpose": "Reklam kreatifleri organik gönderiden daha hızlı karar ister: ilk karede ürün ve marka görünür, teklif okunur, sahte arayüz öğesi kullanılmaz. Reklam kanalları, kampanya yapısı ve kreatif varyasyon sayısı Pazarlama › Reklam bölümlerinde; burada kreatifin görsel kuralları, banner ölçüleri ve dosya sınırları belirlenir. Google Ads yüklenen görüntülü reklamlarda GIF / JPG / PNG en çok 150 KB, animasyon en çok 30 saniye (döngü 30 saniyede durur) ve GIF 5 FPS'den yavaş olmalıdır.",
  "criteria": [
   "Her reklam boyutunda logo, tek mesaj ve CTA düğmesi bulunur.",
   "Banner dosyaları platform sınırlarının altındadır.",
   "E-postada bilgi görsele gömülmez; görseller kapalıyken de e-posta anlaşılır.",
   "Her sayfa türünün paylaşım görseli şablondan üretilir."],
  "pitfalls": [
   "Büyük banner tasarımını küçültüp 320×50'ye sığdırmaya çalışmak.",
   "Sahte “oynat” düğmesi, bildirim balonu ya da sistem uyarısı taklidi kullanmak (platformlar reddeder).",
   "E-postayı tek büyük görsel olarak göndermek.",
   "Görsele gömülü yazıyla web sayfası başlığı yapmak (erişilebilirlik ve SEO kaybı)."],
  "resources": [GADS, IAB, TIKTOK, IMGTEXT, ALT]},
 "fields": [
  {"id": "kt_ad_rules", "label": "Reklam Kreatifi Kuralları", "en": "Ad Creative Rules", "type": "multiselect", "showIf": F("social_ads", "display"),
   "explanation": "Ücretli dağıtılan bütün kreatiflerde geçerli kurallar. Varyasyon sayısı ve test değişkenleri Pazarlama › Reklam Ortak Kuralları'nda belirlenir.",
   "scenario": "Reklam verilecekse.",
   "example": "Video reklamın ilk 2 saniyesinde ürün ve logo görünür; teklif ve süresi okunur boyutta yazılıdır.",
   "rule": "Reklam kreatifi kuralları: {labels}.",
   "options": [
    o("first_frame", "İlk karede ürün ve marka", "Video ve animasyonun ilk 1–3 saniyesinde ürün ya da marka görünür.", "Video ve animasyonlu reklamlarda.", "İlk karede ürün elde.", "Video ve animasyonlu reklamlarda ürün ya da marka ilk 3 saniyede görünür."),
    o("native", "Platform yerlisi görünüm", "Akışta reklam gibi değil içerik gibi duran kurgu; izinli kullanıcı içeriği (UGC) kullanılabilir.", "Sosyal medya reklamlarında.", "Telefonla çekilmiş müşteri anlatımı.", "Kullanıcı içeriği yalnız yazılı izinle kullanılır; iş birliği / reklam ilişkisi platform aracıyla belirtilir."),
    o("offer", "Teklif ve koşul açık", "Fiyat, indirim, süre ve temel koşul okunur.", "Kampanya reklamlarında.", "“%20 · 30 Haziran'a kadar · tüm ürünlerde”.", "Teklif, süre ve temel koşul görselde okunur boyutta yazılır; yanıltıcı fiyat ve gizlenmiş koşul kullanılmaz."),
    o("no_fake_ui", "Sahte arayüz öğesi yok", "Sahte düğme, bildirim, sistem uyarısı ya da oynat simgesi kullanılmaz.", "Her zaman önerilir.", "Statik görselde “oynat” simgesi yok.", "Reklam kreatiflerinde sahte düğme, bildirim balonu, sistem uyarısı ya da tıklanamayan oynat simgesi kullanılmaz."),
    o("disclosure", "İş birliği / reklam etiketi", "Etkileyici iş birliğinde ve sponsorlu içerikte reklam olduğu açıkça belirtilir.", "Etkileyici (influencer) ve iş birliği içeriklerinde.", "Platformun “Ücretli ortaklık” etiketi açık.", "İş birliği ve sponsorlu içeriklerde reklam ilişkisi platformun etiket aracıyla ve açıkça belirtilir; hukuk sorumlusunun güncel kılavuza göre teyidi alınır."),
    o("set", "Aynı mesajla tüm ölçüler", "Bir kampanyanın bütün ölçüleri aynı görsel ve mesajla.", "Çok ölçülü kampanyalarda.", "Kare, dikey ve yatay sürüm aynı kurguda.", "Bir reklam setindeki bütün ölçüler aynı görsel kurgu ve mesajla, her ölçüye ayrı uyarlanarak üretilir (küçültme değil yeniden yerleşim).")]},
  {"id": "kt_banner_sizes", "label": "Görüntülü Reklam Ölçüleri", "en": "Display Ad Sizes", "type": "multiselect", "showIf": F("display"),
   "explanation": "Üretilecek standart banner ölçüleri. Liste Google Ads'in yüklenen görüntülü reklam boyutlarından seçildi.",
   "scenario": "Kapsama için en az kare / dikdörtgen, leaderboard ve mobil banner önerilir.",
   "example": "300×250, 728×90, 300×600 ve 320×50 ile masaüstü ve mobil sitelerin çoğu kapsanır.",
   "rule": "Görüntülü reklam ölçüleri: {labels}.",
   "options": [
    o("300x250", "300×250 — orta dikdörtgen", "En yaygın ölçü.", "Her kampanyada önerilir.", "Haber sitesinde metin içi reklam."),
    o("336x280", "336×280 — büyük dikdörtgen", "300×250'nin büyük sürümü.", "Masaüstü içerik sitelerinde.", "Makale ortasında reklam."),
    o("728x90", "728×90 — leaderboard", "Sayfa üstünde yatay bant.", "Masaüstü kapsaması için.", "Site başlığının altında bant."),
    o("970x250", "970×250 — billboard", "Geniş ve dikkat çekici yatay alan.", "Marka bilinirliği kampanyalarında.", "Ana sayfa üst geniş reklam."),
    o("160x600", "160×600 — geniş gökdelen", "Kenar sütun dikey reklam.", "Masaüstü kenar alanları için.", "Sağ sütunda dikey reklam."),
    o("300x600", "300×600 — yarım sayfa", "Büyük dikey alan; yüksek görünürlük.", "Görsel ağırlıklı kampanyalarda.", "Kenar sütunda büyük ürün görseli."),
    o("320x50", "320×50 — mobil banner", "Mobilde alt / üst bant.", "Mobil kapsaması için.", "Mobil sitede alt bant.", "320×50 bannerda yalnız logo, tek kısa cümle ve CTA bulunur."),
    o("320x100", "320×100 — büyük mobil banner", "Mobilde biraz daha geniş alan.", "Mobil kampanyalarda.", "Mobil makale arası reklam.")]},
  {"id": "kt_banner_rules", "label": "Banner Kuralları", "en": "Banner Rules", "type": "multiselect", "showIf": F("display"),
   "explanation": "Banner dosyalarının teknik ve tasarım kuralları.",
   "scenario": "Görüntülü reklam üretiliyorsa.",
   "example": "Animasyonlu banner 15 saniye sürer, iki kez döner ve son karede tam mesajda durur; dosya 120 KB.",
   "rule": "Banner kuralları: {labels}.",
   "options": [
    o("weight", "Dosya en çok 150 KB", "Google Ads yüklenen görüntülü reklam sınırı.", "Google Display kullanılıyorsa.", "PNG optimize edilerek 140 KB'a indirilir.", "Banner dosyaları (GIF / JPG / PNG) en çok 150 KB'tır."),
    o("anim", "Animasyon en çok 30 sn, son karede tam mesaj", "Döngü 30 saniyede durur; GIF 5 FPS'den yavaş; son kare tam mesajdır.", "Animasyonlu banner üretiliyorsa.", "15 sn'lik animasyon, iki döngü.", "Animasyon en çok 30 saniye sürer, döngü 30 saniyede durur, GIF 5 FPS'den yavaştır; animasyon logo, mesaj ve CTA'nın birlikte göründüğü son karede durur."),
    o("border", "Açık zeminde 1 px çerçeve", "Beyaz zeminli banner sayfadan ayrışır.", "Açık zeminli bannerlarda.", "Gri 1 px kenar.", "Açık zeminli bannerlarda 1 px nötr çerçeve kullanılır."),
    o("logo_cta", "Her ölçüde logo ve CTA düğmesi", "Düğme görünümlü net CTA.", "Her bannerda.", "Sağ altta “İncele” düğmesi.", "Her banner ölçüsünde logo ve düğme görünümlü CTA bulunur."),
    o("relayout", "Her ölçü için ayrı yerleşim", "Büyük tasarım küçültülmez, her ölçüye yeniden yerleştirilir.", "Çok ölçülü setlerde.", "320×50'de görsel çıkarılır.", "Her banner ölçüsü ayrı yerleştirilir; küçük ölçülerde öğe azaltılır, yazı küçültülmez.")]},
  {"id": "kt_email_visual", "label": "E-posta Görselleri", "en": "Email Visuals", "type": "multiselect", "showIf": F("email"),
   "explanation": "Bülten ve kampanya e-postalarındaki görsel kurallar. Şablon genişliği ve CTA bloğu Pazarlama › Mailing'de belirlenir.",
   "scenario": "Mailing yapılacaksa.",
   "example": "Başlık görseli 2× çözünürlükte, alternatif metinli; CTA HTML düğme, metin görsele gömülü değil.",
   "rule": "E-posta görselleri: {labels}.",
   "options": [
    o("retina", "2× çözünürlük", "Görseller gösterim boyutunun iki katı çözünürlükte hazırlanır.", "Yüksek çözünürlüklü ekranlarda net görünüm için.", "600 px alan için 1200 px görsel."),
    o("no_image_only", "Bilgi görsele gömülmez", "Başlık, metin ve CTA HTML metindir; tek görsel e-posta gönderilmez.", "Her zaman önerilir.", "Görseller kapalıyken de mesaj okunur.", "E-postada başlık, metin ve CTA HTML metin olarak yazılır; e-posta tek görselden oluşmaz."),
    o("alt", "Her görselde alternatif metin", "Görseller kapalıyken ve ekran okuyucuda anlam verir.", "Her zaman önerilir.", "“%20 indirimli yaz koleksiyonu” alt metni.", "Bilgi taşıyan her e-posta görselinin alternatif metni vardır; süs görsellerinin alternatif metni boştur."),
    o("dark", "Koyu mod kontrolü", "Logo ve şeffaf PNG koyu modda kaybolmaz.", "Koyu mod kullanan okuyucular için.", "Logoya ince açık çerçeve.", "E-posta görselleri koyu modda test edilir; koyu zeminde kaybolan logo için açık sürüm ya da zemin eklenir."),
    o("weight", "Toplam görsel ağırlığı sınırlı", "Görseller sıkıştırılır.", "Mobil okuyucular için.", "Toplam 800 KB.", "Bir e-postadaki görsellerin toplam boyutu 1 MB'ın altındadır.")]},
  {"id": "kt_web_visual", "label": "Web ve Paylaşım Görselleri", "en": "Web & Share Images", "type": "multiselect", "showIf": F("web"),
   "explanation": "Sitedeki kreatif görsellerin ve bağlantı paylaşılınca görünen paylaşım görselinin (Open Graph) kuralları.",
   "scenario": "Sitede kampanya bannerı, blog kapağı ya da paylaşım görseli üretiliyorsa.",
   "example": "Her blog yazısının kapağı ve 1200×630 paylaşım görseli aynı şablondan, başlık otomatik yazılarak üretilir.",
   "rule": "Web ve paylaşım görselleri: {labels}.",
   "options": [
    o("og", "Sayfa türü başına paylaşım görseli şablonu", "1200×630 paylaşım görseli her sayfa türü için şablondan.", "Bağlantıların sosyal medyada paylaşıldığı siteler için.", "Blog, ürün ve kampanya paylaşım görselleri.", "Her sayfa türünün 1200×630 paylaşım görseli (Open Graph) şablondan üretilir; önemli öğeler merkezde kalır."),
    o("blog_cover", "Blog kapak şablonu", "Blog kapakları aynı düzende.", "Blog yayımlanıyorsa.", "Renkli zemin ve kategori etiketi."),
    o("hero", "Kampanya bannerları marka diliyle", "Site üstündeki kampanya alanları kreatif kurallarla tasarlanır.", "Sitede kampanya duyurusu yapılıyorsa.", "Ana sayfa kampanya bandı.", "Site kampanya görselleri sosyal medya kreatifleriyle aynı kampanya kurgusunu kullanır."),
    o("no_text", "Görsele gömülü metin yok", "Başlık ve CTA HTML metindir.", "Erişilebilirlik ve SEO için her zaman.", "Banner metni görselin üstünde HTML.", "Web sayfalarında başlık, metin ve CTA görsele gömülmez; HTML metin olarak verilir (WCAG 1.4.5)."),
    o("format", "Modern format ve boyut sınırı", "WebP / AVIF, sıkıştırma ve gösterim boyutunda.", "Performans için.", "Hero görseli WebP 180 KB.", "Web görselleri WebP ya da AVIF formatında, gösterim boyutuna uygun ve sıkıştırılmış olarak yayımlanır.")]}]})

# 9 — Basılı Materyaller & Mekân
SECTIONS.append({
 "id": "kt_print", "name": "Basılı Materyaller & Mekân Uygulamaları", "en": "Print & Environmental", "icon": "⎙", "agents": ["GT", "MZ", "EV"],
 "refs": ["oc_color_print"],
 "desc": "Broşür, afiş, açık hava, roll-up / fuar, kurumsal kırtasiye ve ambalaj için baskı teknik standardı ve tasarım kuralları",
 "guide": {
  "purpose": "Basılı işler ekranda iyi görünüp baskıda bozulabilir: RGB renkler soluklaşır, taşma payı olmayan işin kenarında beyaz çizgi kalır, düşük çözünürlüklü görsel pikselleşir. Bu bölüm baskı teknik standardını ve basılı formatların tasarım kurallarını belirler. CMYK / Pantone kodları Ortak Bilgiler › Baskı Renk Kodları'ndan, föy sürümleri ve sayfa ölçüleri Pazarlama › Hizmet Tanıtım Föyü'nden gelir. Matbaanın istediği teknik değerler (renk profili, PDF standardı) her iş öncesi matbaayla teyit edilir.",
  "criteria": [
   "Baskı dosyaları CMYK, 300 dpi ve taşma paylıdır.",
   "Logo ve kurumsal renk baskıda Pantone / CMYK karşılığıyla basılır.",
   "Her baskı işi prova onayından geçer.",
   "Büyük formatta mesaj uzaktan ve birkaç saniyede okunur."],
  "pitfalls": [
   "Sosyal medya görselini (RGB, 72 dpi) baskıya göndermek.",
   "Kesim çizgisine yakın metin: kesimde kayar.",
   "Billboarda broşür kadar metin yazmak.",
   "QR kodu test etmeden ya da çok küçük basmak."],
  "resources": [CONTRAST, FSEK]},
 "fields": [
  {"id": "kt_print_tech", "label": "Baskı Teknik Standardı", "en": "Print Technical Standard", "type": "multiselect", "showIf": F(*PRINT),
   "explanation": "Bütün baskı dosyalarında geçerli teknik kurallar. Değerler matbaayla teyit edilir.",
   "scenario": "Basılı iş üretilen her marka için.",
   "example": "A4 broşür: 216×303 mm (3 mm taşma), metinler kesimden 5 mm içeride, CMYK, 300 dpi, PDF/X-4.",
   "rule": "Baskı teknik standardı: {labels}. Renk profili, PDF standardı ve kâğıt seçimi her iş öncesi matbaayla teyit edilir.",
   "options": [
    o("cmyk", "CMYK ve matbaa renk profili", "Dosya matbaanın istediği CMYK profiliyle hazırlanır.", "Her baskı işinde.", "Matbaanın verdiği renk profili dosyaya gömülür.", "Baskı dosyaları CMYK'dır; renk profili matbaadan alınır, marka renkleri Ortak Bilgiler › Baskı Renk Kodları'ndaki değerlerle kullanılır."),
    o("dpi", "300 dpi görsel (büyük formatta mesafeye göre)", "Basılı boyutta 300 dpi; billboard ve roll-up'ta 100–150 dpi yeterli olabilir.", "Her baskı işinde.", "A4 broşürde 2480×3508 px görsel.", "Görseller basılı boyutunda 300 dpi'dır; büyük formatta çözünürlük okuma mesafesine göre matbaayla belirlenir."),
    o("bleed", "3 mm taşma, 5 mm güvenli alan", "Kesime kadar giden zemin 3 mm taşar; metin kesimden 5 mm içeride.", "Her baskı işinde.", "A4 için 216×303 mm belge.", "Kenara kadar giden zemin ve görseller 3 mm taşma payıyla hazırlanır; metin ve logo kesim çizgisinden en az 5 mm içeridedir."),
    o("pdfx", "PDF/X standardında baskı dosyası", "PDF/X-1a ya da PDF/X-4 (matbaa ile).", "Baskıya dosya gönderilirken.", "Kesim işaretli PDF/X-4.", "Baskı dosyası matbaanın istediği PDF/X standardında, kesim işaretleriyle gönderilir."),
    o("fonts", "Font gömülür", "Fontlar PDF'e gömülür ya da dönüştürülür.", "Her baskı işinde.", "Matbaada font eksik uyarısı çıkmaz.", "Baskı dosyasındaki fontlar gömülür; lisansı gömmeye izin vermiyorsa çizgiye dönüştürülür."),
    o("spot", "Logoda Pantone / spot renk", "Kurumsal renk ofset baskıda spot renkle basılır.", "Kartvizit, ambalaj ve kurumsal işlerde.", "Logo Pantone ile basılır.", "Logo ve kurumsal renk, spot renk kullanılan işlerde Ortak Bilgiler'deki Pantone karşılığıyla basılır."),
    o("black", "Siyah kullanımı", "Küçük metin %100 K, büyük siyah alan zengin siyah.", "Siyah metin ve zemin içeren işlerde.", "Gövde metni %100 K.", "Küçük metin yalnız %100 siyah (K) ile, büyük siyah alanlar matbaanın önerdiği zengin siyahla hazırlanır."),
    o("proof", "Prova onayı", "Baskı öncesi dijital ya da ıslak prova.", "Her baskı işinde; büyük adetlerde ıslak prova.", "Renk provası marka sorumlusuna imzalatılır.", "Her baskı işi provası marka sorumlusu tarafından onaylanmadan basılmaz.")]},
  {"id": "kt_brochure", "label": "Broşür ve Föy Düzeni", "en": "Brochure Format", "type": "select", "showIf": F("brochure"),
   "explanation": "Broşürün kırım ve sayfa düzeni. Föy sürümleri (kısa / uzun) Pazarlama › Hizmet Tanıtım Föyü'nde belirlenir.",
   "scenario": "Dağıtım yerine ve içerik miktarına göre seçin.",
   "example": "A4 üç kırımlı broşürde kapak, arka kapak ve dört iç panel.",
   "rule": "Broşür düzeni: {label}.",
   "options": [
    o("tri", "A4 üç kırımlı", "Altı panelli, cebe ve standa uygun.", "Hizmet ve ürün tanıtımında.", "Kapakta ana mesaj, içte üç hizmet.", "Üç kırımlı broşürde kapak paneli tek mesaj ve logo içerir; panel genişlikleri kırım için matbaanın verdiği ölçülerle hazırlanır."),
    o("bi", "A4 / A5 iki kırımlı", "Dört sayfalı, kitapçık hissi.", "Kısa kurumsal tanıtımlarda.", "A5 dört sayfalık tanıtım."),
    o("sheet", "Tek yaprak çift yüz", "Ön yüz mesaj, arka yüz ayrıntı.", "El ilanı ve hızlı dağıtımda.", "A5 el ilanı."),
    o("catalog", "Çok sayfalı katalog", "4'ün katı sayfa; içindekiler ve bölüm sayfaları.", "Geniş ürün yelpazesi olan markalarda.", "24 sayfalık ürün kataloğu.", "Katalog sayfa sayısı 4'ün katıdır; her bölüm aynı ızgarada, bölüm açılışları aynı düzendedir."),
    o("digital", "Yalnız dijital PDF", "Basılmayan, ekranda okunan doküman.", "Web'den indirme ve e-posta ekinde.", "Yatay 1920×1080 PDF.", "Dijital broşür RGB ve ekran ölçüsünde hazırlanır; bağlantılar tıklanabilir, dosya boyutu küçüktür.")]},
  {"id": "kt_ooh", "label": "Açık Hava ve Büyük Format", "en": "Out-of-Home & Large Format", "type": "multiselect", "showIf": F("ooh", "event", "poster"),
   "explanation": "Uzaktan ve kısa sürede okunan büyük format işlerin kuralları.",
   "scenario": "Billboard, afiş, roll-up ya da fuar standı üretiliyorsa.",
   "example": "Billboard: büyük logo, 6 kelimelik başlık, tek iletişim kanalı (kısa web adresi).",
   "rule": "Açık hava ve büyük format kuralları: {labels}.",
   "options": [
    o("seven", "En çok 7 kelime", "Geçerken birkaç saniyede okunur.", "Billboard ve yol kenarı reklamlarında.", "“Kışa hazır mısın?” + logo.", "Açık hava reklamında başlık en çok 7 kelimedir; ek metin kullanılmaz."),
    o("contrast", "Yüksek kontrast, ince font yok", "Uzaktan okunurluk için kalın font ve güçlü kontrast.", "Bütün büyük formatlarda.", "Koyu zeminde kalın beyaz başlık.", "Büyük formatta ince ve el yazısı fontlar başlıkta kullanılmaz; metin-zemin kontrastı yüksektir."),
    o("one_contact", "Tek iletişim kanalı", "Kısa web adresi ya da QR; birden çok kanal yazılmaz.", "Açık hava reklamında.", "Yalnız “marka.com”.", "Büyük formatta tek iletişim kanalı (kısa web adresi ya da QR kod) yazılır."),
    o("qr", "Test edilmiş QR kod", "En az 2×2 cm (uzaklıkla orantılı), UTM'li ve basılmadan önce test edilmiş.", "QR kullanılıyorsa.", "Roll-up'ta 8×8 cm QR.", "QR kodlar okuma mesafesine göre boyutlandırılır (yakın okumada en az 2×2 cm), UTM'li adrese gider ve basılmadan önce farklı telefonlarla test edilir."),
    o("eye_level", "Mesaj göz hizasında", "Roll-up ve standda alt kısım görünmez kabul edilir.", "Roll-up ve fuar standında.", "Roll-up'ta başlık üst üçte birde.", "Roll-up ve stand görsellerinde ana mesaj ve logo göz hizasında (üst yarıda) yer alır; alt 30 cm'e önemli bilgi konmaz."),
    o("permits", "İzin ve yönetmelik kontrolü", "Belediye, AVM ve mekân kuralları ve izinleri.", "Açık hava ve mekân uygulamalarında.", "Belediyeden reklam izni alındı.", "Açık hava ve mekân uygulamaları ilgili belediye ve mekân yönetiminin kurallarına ve izinlerine göre yapılır.")]},
  {"id": "kt_stationery", "label": "Kurumsal Kırtasiye", "en": "Stationery", "type": "multiselect", "showIf": F("stationery"),
   "explanation": "Kurumsal kırtasiye setinde bulunacak ürünler. Hepsi aynı ızgara ve logo yerleşimiyle tasarlanır.",
   "scenario": "Kurumsal kimlik uygulaması yapılacaksa.",
   "example": "Kartvizit, antetli kâğıt (Word şablonuyla) ve zarf aynı köşe öğesini taşır.",
   "rule": "Kurumsal kırtasiye seti: {labels}. Kırtasiye ürünleri aynı ızgara, logo yerleşimi ve Ortak Bilgiler'deki iletişim bilgileriyle hazırlanır.",
   "options": [
    o("card", "Kartvizit (85×55 mm)", "Ön yüz logo, arka yüz iletişim.", "Her kurumda.", "İki yüzlü kartvizit.", "Kartvizitte ad, unvan ve iletişim bilgileri Ortak Bilgiler'deki biçimle yazılır; kişisel cep telefonu yalnız çalışanın onayıyla yazılır."),
    o("letterhead", "Antetli kâğıt + Word şablonu", "Basılı antet ve düzenlenebilir ofis şablonu.", "Resmî yazışma yapan kurumlarda.", "A4 antet ve aynı düzende DOCX.", "Antetli kâğıdın düzenlenebilir ofis şablonu da hazırlanır; şablonda Ortak Bilgiler › Ofis Belgelerinde Yedek Font kullanılır."),
    o("envelope", "Zarf (DL / C4)", "Mektup ve evrak zarfları.", "Posta yazışması yapan kurumlarda.", "DL zarfta sol üst logo."),
    o("folder", "Sunum dosyası", "Teklif ve evrak dosyası.", "Yüz yüze teklif veren kurumlarda.", "Cepli A4 dosya."),
    o("email_sig", "E-posta imzası", "Kırtasiye diliyle uyumlu HTML imza.", "Her kurumda.", "Ad, unvan, telefon ve logo.", "E-posta imzası HTML metin ve küçük logodan oluşur; tek görsel imza kullanılmaz."),
    o("badge", "Yaka kartı ve kimlik", "Çalışan ve ziyaretçi kartları.", "Ofis ve etkinliklerde.", "Fotoğraflı çalışan kartı.")]},
  {"id": "kt_packaging", "label": "Ambalaj ve Etiket", "en": "Packaging & Labels", "type": "multiselect", "showIf": F("packaging"),
   "explanation": "Ambalaj ve etiket tasarımının kuralları. Zorunlu etiket bilgileri ürün türüne göre değişir; mevzuat hukuk / kalite sorumlusuyla teyit edilir.",
   "scenario": "Fiziksel ürün satılıyorsa.",
   "example": "Raf önünde marka > ürün adı > varyant sırası okunur; arka yüzde zorunlu bilgiler ve barkod.",
   "rule": "Ambalaj ve etiket kuralları: {labels}.",
   "options": [
    o("dieline", "Bıçak izi matbaadan", "Kesim ve katlama çizimi üreticiden alınır.", "Kutu ve özel kesim ambalajlarda.", "Matbaanın gönderdiği bıçak izi dosyası.", "Ambalaj tasarımı üreticinin bıçak izi (dieline) dosyası üzerinde yapılır; katlama ve yapıştırma alanlarına önemli bilgi konmaz."),
    o("hierarchy", "Raf okunurluğu", "Marka, ürün adı ve varyant raftan okunur.", "Perakendede satılan ürünlerde.", "Varyantlar renk koduyla ayrılır.", "Ambalaj ön yüzünde okuma sırası marka › ürün adı › varyant'tır; ürün ailesinde varyantlar sabit renk koduyla ayrılır."),
    o("legal", "Zorunlu bilgiler", "Üretici, içerik, menşe, uyarılar; ürün türüne göre.", "Her ambalajda.", "Arka yüzde zorunlu bilgi bloğu.", "Ürün türüne göre zorunlu etiket bilgileri (üretici, içerik, menşe, uyarılar, tarih) hukuk / kalite sorumlusunun listesine göre ve okunur boyutta yazılır."),
    o("barcode", "Barkod ölçü ve tarama testi", "Barkod yeterli boyut ve kontrastta, basılmadan test edilir.", "Perakendede satılan ürünlerde.", "Siyah barkod beyaz zeminde.", "Barkod önerilen boyutta, koyu çizgi açık zeminde basılır ve prova üzerinde taranarak test edilir."),
    o("recycling", "Geri dönüşüm işaretleri", "Malzemeye uygun işaretler.", "Ambalaj üreten markalarda.", "Karton ambalajda geri dönüşüm işareti."),
    o("mockup", "Fiziksel maket", "Seri üretimden önce gerçek boyutta maket.", "Yeni ambalaj tasarımlarında.", "Dijital baskı maket kutu.", "Yeni ambalaj seri üretimden önce gerçek boyutta fiziksel maketle kontrol edilir.")]}]})

# 10 — Şablon Sistemi, Onay & Kalite Kontrol
SECTIONS.append({
 "id": "kt_gov", "name": "Şablon Sistemi, Onay & Kalite Kontrol", "en": "Templates, Approval & QA", "icon": "✓", "agents": ["ST", "QA", "MV"],
 "desc": "Kreatif şablonların hangi araçta tutulacağı, şablon ve varlık kütüphanesi kuralları, yayın öncesi kontrol listesi, onay akışı, yapılmayacaklar, ortak marka kullanımı ve kılavuzun gözden geçirilmesi",
 "guide": {
  "purpose": "Kurallar ancak şablonlara, kütüphaneye ve kontrol listesine dönüşünce uygulanır. Bu bölüm kreatif sistemin işletimini belirler: şablon aracı, kilitli alanlar, merkezi varlık kütüphanesi, yayın öncesi kontrol listesi ve onay. Kaynak dosya türü ve dosya adlandırması Kreatif Tasarım › Tasarım Teslim Standardı'nda, içerik onay akışı Pazarlama › Onay Akışı'nda belirlenir.",
  "criteria": [
   "Bütün onaylı şablonlar ve marka varlıkları tek bir kütüphanededir.",
   "Şablonlarda logo, renk, font ve ızgara kilitlidir.",
   "Her kreatif yayından önce kontrol listesinden geçer.",
   "Kılavuz belirli aralıklarla gözden geçirilir ve sürümlenir."],
  "pitfalls": [
   "Şablonların ekip üyelerinin kişisel hesaplarında dağınık durması.",
   "Eski logonun ya da eski renklerin kütüphanede kalması.",
   "Ajans ve serbest tasarımcı erişimlerini iş bitince kapatmamak.",
   "Kontrol listesini yalnız büyük kampanyalarda uygulamak."],
  "resources": [FIGMA, CONTRAST, ALT, FSEK]},
 "fields": [
  {"id": "kt_tool", "label": "Şablon Aracı", "en": "Template Tool", "type": "select",
   "explanation": "Kreatif şablonların ve marka kitinin tutulacağı araç.",
   "scenario": "Tasarım ekibi Figma'da, pazarlama ekibi Canva'da çalışıyorsa karma model önerilir.",
   "example": "Ana tasarımlar Figma kütüphanesinde; günlük sosyal medya şablonları Canva Marka Kiti'nde, kilitli alanlarla.",
   "rule": "Kreatif şablon aracı: {label}.",
   "options": [
    o("figma", "Figma kütüphanesi", "Renk, yazı stilleri, bileşenler ve şablonlar yayımlanmış ekip kütüphanesinde.", "Tasarım ekibi olan markalarda.", "Sosyal medya şablonları Figma bileşeni olarak.", "Şablonlar ve marka stilleri yayımlanmış Figma kütüphanesinde tutulur; kütüphane güncellemesi sürüm notuyla yayımlanır."),
    o("canva", "Canva Marka Kiti ve şablonları", "Logo, renk, font ve kilitli şablonlar Canva'da.", "Tasarımcı olmayan ekip üyelerinin de içerik ürettiği markalarda.", "Şube çalışanları duyuru şablonunu doldurur.", "Şablonlar ve marka kiti Canva'da tutulur; şablonlarda logo, renk ve font öğeleri kilitlenir."),
    o("adobe", "Adobe Creative Cloud kitaplıkları", "Renk, karakter stili ve öğeler Adobe kitaplıklarında.", "Basılı iş ve ajans ağırlıklı markalarda.", "InDesign broşür şablonu ve kitaplık.", "Şablonlar ve marka öğeleri paylaşılan Adobe kitaplıklarında tutulur."),
    o("mixed", "Karma: ana kaynak + ekip şablonları (önerilen)", "Ana tasarım sistemi Figma / Adobe'de, günlük şablonlar Canva'da; ana kaynak tektir.", "Hem tasarım ekibi hem içerik ekibi olan markalarda.", "Figma'da güncellenen şablon Canva'ya aktarılır.", "Ana kaynak tek araçtadır (tasarım ekibinin aracı); günlük üretim şablonları bu kaynaktan türetilir ve ana kaynak değişince güncellenir."),
    o("none", "Şablon aracı kullanılmaz", "Her kreatif tasarımcı tarafından ayrı hazırlanır.", "Çok az kreatif üreten markalarda.", "Ajans her işi ayrı teslim eder.", "Ayrı şablon aracı kullanılmaz; kreatifler bu kılavuza göre her seferinde hazırlanır ve kaynak dosyalarıyla arşivlenir.")]},
  {"id": "kt_template_rules", "label": "Şablon ve Varlık Kütüphanesi Kuralları", "en": "Template & Asset Library Rules", "type": "multiselect",
   "explanation": "Şablonların ve marka varlıklarının nasıl yönetileceği.",
   "scenario": "Birden çok kişinin kreatif ürettiği her markada.",
   "example": "Logo, ikon, fotoğraf ve şablonlar tek klasörde; eski sürümler “arşiv” klasöründe, kullanımdan kaldırılmış.",
   "rule": "Şablon ve varlık kütüphanesi kuralları: {labels}.",
   "options": [
    o("locked", "Kilitli şablon alanları", "Logo, renk, font ve ızgara kilitli; yalnız metin ve görsel alanı açık.", "Tasarımcı olmayanların da şablon kullandığı markalarda.", "Canva'da kilitli logo.", "Şablonlarda logo, renk, font ve ızgara öğeleri kilitlidir; yalnız metin ve görsel alanları düzenlenebilir."),
    o("library", "Tek merkezi varlık kütüphanesi", "Logo, ikon, fotoğraf, müzik, şablon ve lisans kayıtları tek adreste.", "Her marka için önerilir.", "Paylaşılan “Marka Varlıkları” klasörü.", "Bütün marka varlıkları (logo, ikon, fotoğraf, müzik, şablon, renk ayarı) ve lisans kayıtları tek merkezi kütüphanededir; adresi Ortak Bilgiler › Marka Varlıkları Klasörü'ndedir."),
    o("versioned", "Şablon sürümü ve değişiklik notu", "Şablon değişince sürüm numarası ve not.", "Şablon sistemi kullanan markalarda.", "“Gönderi şablonu v1.3 — CTA düğmesi büyütüldü”.", "Şablonlar sürüm numarası taşır; her değişiklik kısa notla kaydedilir ve eski sürüm kullanımdan kaldırılır."),
    o("deprecate", "Eski varlıklar kaldırılır", "Eski logo, renk ve şablonlar arşive taşınır.", "Kimlik güncellemesinden sonra.", "Eski logo “arşiv” klasöründe.", "Kullanımdan kalkan logo, renk ve şablonlar aktif kütüphaneden çıkarılıp arşivlenir."),
    o("archive", "Yayımlanan kreatif arşivi", "Yayımlanan kreatifler kaynak dosyası ve yayın tarihiyle saklanır.", "Her marka için önerilir.", "Ay / kampanya klasörlerinde kaynak + çıktı.", "Yayımlanan her kreatif kaynak dosyası, çıktısı ve yayın tarihiyle arşivlenir (adlandırma Tasarım Teslim Standardı › Teslim Dosyası Adlandırma'ya göre)."),
    o("access", "Rol bazlı erişim", "Ajans ve serbest tasarımcı erişimi iş süresince; iş bitince kapatılır.", "Dış ekiple çalışan markalarda.", "Ajans hesabı proje bitince kaldırılır.", "Kütüphane ve şablon erişimi rol bazlıdır; dış ekiplerin erişimi iş bitince kapatılır.")]},
  {"id": "kt_qa", "label": "Yayın Öncesi Kreatif Kontrol Listesi", "en": "Pre-publish Creative Checklist", "type": "multiselect",
   "explanation": "Her kreatifin yayından ya da baskıdan önce geçeceği kontroller.",
   "scenario": "Her marka için; en azından marka, yazım, kontrast, haklar ve ölçü kontrolü önerilir.",
   "example": "Kreatif telefonda gerçek boyutta açılır, yazım ve Türkçe karakterler okunur, alternatif metin hazır, müzik lisansı kayıtlı.",
   "rule": "Yayın öncesi kreatif kontrol listesi: {labels}. Kontrolden geçmeyen kreatif yayımlanmaz ve basılmaz.",
   "agents": ["QA", "ST", "TL"],
   "options": [
    o("brand", "Marka kuralları", "Logo, renk, font ve marka öğeleri kurala uygun.", "Her kreatifte.", "Logo koruma alanı korunmuş."),
    o("spelling", "Yazım ve Türkçe karakter", "İmla, noktalama ve Türkçe karakterler.", "Her kreatifte.", "“Şubat” doğru fontta."),
    o("contrast", "Kontrast", "Metin 4,5:1, büyük yazı 3:1.", "Her kreatifte.", "Fotoğraf üzerindeki yazı kontrastı ölçüldü.", "Metin kontrastı en az 4,5:1, büyük yazıda 3:1'dir; fotoğraf üzerindeki yazı en açık / koyu noktaya göre ölçülür."),
    o("safe", "Güvenli alan ve kırpılma", "Platform arayüzü ve kırpma altında öğe yok.", "Sosyal medya ve dikey videoda.", "Önizlemede açıklama metni başlığı kapatmıyor."),
    o("a11y", "Alternatif metin ve altyazı", "Görselin alternatif metni ve videonun altyazısı hazır.", "Her kreatifte.", "Gönderi alt metni yazıldı.", "Yayından önce görsellerin alternatif metni ve videoların altyazısı hazırlanır."),
    o("rights", "Telif, lisans ve kişi izinleri", "Görsel, müzik, font lisansları ve kişi izinleri kayıtlı.", "Her kreatifte.", "Model izni ve müzik lisansı kayıtlı.", "Kreatifteki her fotoğraf, illüstrasyon, müzik ve fontun lisansı ile tanınabilir kişilerin izni kayıtlıdır."),
    o("claims", "İddia, fiyat ve koşullar", "Rakam, iddia, fiyat ve kampanya koşulu doğru ve kaynaklı.", "Reklam ve kampanya kreatiflerinde.", "“En hızlı” iddiası kaldırıldı.", "Kreatifteki rakam, iddia, fiyat ve kampanya koşulları doğrulanmış ve kaynaklıdır; kanıtlanamayan üstünlük iddiası kullanılmaz."),
    o("links", "CTA bağlantısı ve UTM", "Bağlantı doğru sayfaya ve UTM'li gider.", "Bağlantılı kreatiflerde.", "Story bağlantısı test edildi."),
    o("specs", "Ölçü, format ve dosya boyutu", "Platform ve matbaa özelliklerine uygun.", "Her kreatifte.", "Banner 150 KB'ın altında."),
    o("device", "Telefonda gerçek boyutta önizleme", "Kreatif telefonda gerçek boyutunda kontrol edilir.", "Dijital kreatiflerde.", "Gönderi telefona gönderilip bakıldı.", "Dijital kreatifler yayından önce telefonda gerçek boyutunda kontrol edilir.")]},
  {"id": "kt_approval", "label": "Kreatif Onay Akışı", "en": "Creative Approval", "type": "select",
   "explanation": "Kreatifin yayından önce kimlerin onayından geçeceği. İçerik metni onayı Pazarlama › Onay Akışı'ndadır; bu karar görsel onayı belirler.",
   "scenario": "İddia ve kampanya içeren kreatiflerde hukuk / uyum onayı eklenmesi önerilir.",
   "example": "Tasarımcı hazırlar, marka sorumlusu görsel kurallara uygunluğu onaylar; kampanya kreatiflerinde hukuk da onaylar.",
   "rule": "Kreatif onay akışı: {label}. Onaylayan kreatifin kendisini hazırlayan kişi olamaz (ekip tek kişiyse Proje Geneli Kurallar › Tek Kişilik Dönem kontrolleri uygulanır).",
   "options": [
    o("two", "Tasarımcı + marka sorumlusu (önerilen)", "Hazırlayan ve görsel kurallara uygunluğu onaylayan farklı kişi.", "Çoğu marka için.", "Sosyal medya tasarımcısı hazırlar, marka yöneticisi onaylar.", "Kreatif tasarımcı tarafından hazırlanır, marka sorumlusu tarafından kontrol listesine göre onaylanır."),
    o("three", "Tasarımcı + marka sorumlusu + hukuk / uyum", "İddia, fiyat, kampanya ve kişisel veri içeren kreatiflerde hukuk onayı da.", "Düzenlemeye tabi sektörlerde ve yoğun kampanya yapan markalarda.", "Kampanya kreatifi hukuk onayından geçer.", "İddia, fiyat, kampanya koşulu, kişi görüntüsü ya da düzenlemeye tabi bilgi içeren kreatifler marka sorumlusundan sonra hukuk / uyum onayından geçer."),
    o("single", "Tek kişi onayı", "Hazırlayan kendisi kontrol listesiyle onaylar.", "Tek kişilik ekiplerde.", "Kurucu kendi hazırladığı gönderiyi kontrol eder.", "Kreatif hazırlayan kişi tarafından kontrol listesi doldurularak yayımlanır; kampanya kreatiflerinde ikinci bir göz aranır."),
    o("flow", "Pazarlama › Onay Akışı'na göre", "Görsel onay içerik onayıyla aynı akışta.", "İçerik ve görselin birlikte onaylandığı ekiplerde.", "Brief → tasarım → aynı onaylayanlar.", "Kreatifin görsel onayı Pazarlama › Onay Akışı kararındaki aşamalarla birlikte yapılır.")]},
  {"id": "kt_cobrand", "label": "Ortak Marka (Co-branding) Kullanımı", "en": "Co-branding", "type": "select",
   "explanation": "İş ortağı, sponsor ya da müşteriyle ortak kreatiflerde logoların birlikte kullanımı.",
   "scenario": "İş birliği, sponsorluk ya da bayi kreatifi üretiliyorsa.",
   "example": "Eşit kullanımda iki logo aynı görsel ağırlıkta, aralarında ince dikey çizgi ve logo yüksekliği kadar boşluk.",
   "rule": "Ortak marka kullanımı: {label}. İş ortağının logosu ve marka kuralları yazılı izinle ve kendi kılavuzuna göre kullanılır.",
   "options": [
    o("none", "Ortak marka kullanımı yok", "Kreatiflerde yalnız kendi logomuz.", "İş birliği yapmayan markalarda.", "Yalnız marka logosu.", "Kreatiflerde başka markanın logosu kullanılmaz."),
    o("equal", "Eşit ağırlıkta yan yana", "İki logo aynı görsel ağırlıkta, ayırıcıyla.", "Eşit ortaklıklarda.", "İki logo arasında ince çizgi.", "Ortak kreatifte logolar aynı görsel ağırlıkta, aralarında ince ayırıcı ve logo yüksekliği kadar boşlukla kullanılır."),
    o("host", "Ev sahibi marka baskın", "Kreatif bizim çizgimizde, ortak logo destekleyici boyutta.", "Sponsor ve tedarikçi iş birliklerinde.", "“İş ortağımız” alanında küçük logo.", "Ortak kreatif kendi marka çizgimizle tasarlanır; iş ortağı logosu ayrı bir “iş ortağı” alanında daha küçük kullanılır."),
    o("partner", "İş ortağının kılavuzuna göre", "Kreatif ortağın kurallarıyla, bizim logomuz destekleyici.", "Bayi, distribütör ya da ana markanın kampanyasında.", "Ana marka kampanyasında bayi logosu altta.", "Ana marka / iş ortağı kılavuzu uygulanır; kendi logomuz o kılavuzun bayi / ortak alanında kullanılır.")]},
  {"id": "kt_dont", "label": "Yapılmayacaklar Listesi", "en": "Don'ts", "type": "textarea", "words": 40,
   "placeholder": "Logoyu döndürmek ya da renklendirmek\nFotoğraf üzerine kontrastsız yazı\nRakip markanın görsel diline benzeyen kreatif\nStok fotoğrafta abartılı gülümseyen ofis klişeleri",
   "explanation": "Markaya özgü kesin yasaklar. Kurallarda olmayan ama sık yapılan hatalar buraya yazılır.",
   "scenario": "Geçmişte yaşanmış hataları ve rakiplerle karışma risklerini yazın.",
   "example": "“Kırmızı kullanılmaz (rakibin rengi)”, “İndirim rozetleri üst üste konmaz”.",
   "rule": "Kreatiflerde yapılmayacaklar: {value}"},
  {"id": "kt_review", "label": "Kreatif Kılavuzun Gözden Geçirilmesi", "en": "Guideline Review", "type": "select",
   "explanation": "Kreatif kuralların ve şablonların ne sıklıkla gözden geçirileceği.",
   "scenario": "Çoğu marka için yılda bir; yoğun kampanya yapan markalarda altı ayda bir.",
   "example": "Altı ayda bir şablonların performansı, platform ölçü değişiklikleri ve yeni ihtiyaçlar değerlendirilir.",
   "rule": "Kreatif kılavuz ve şablonlar {label} gözden geçirilir; platform ölçü ve arayüz değişiklikleri, şablon performansı ve yeni ihtiyaçlar değerlendirilir, değişiklikler sürüm notuyla yayımlanır.",
   "options": [
    o("6m", "Altı ayda bir", "Yılda iki gözden geçirme.", "Sosyal medya ve reklam yoğun markalarda.", "Ocak ve Temmuz'da gözden geçirme."),
    o("12m", "Yılda bir (önerilen)", "Yıllık gözden geçirme.", "Çoğu marka için.", "Her yıl Ocak'ta gözden geçirme."),
    o("campaign", "Her büyük kampanyadan önce", "Kampanya başlangıcında kurallar ve şablonlar güncellenir.", "Kampanya bazlı çalışan markalarda.", "Yaz kampanyası öncesi şablon güncellemesi.")]}]})

# 11 — Kreatif Kılavuz & Çıktılar
SECTIONS.append({
 "id": "kt_report", "name": "Kreatif Kılavuz & Çıktılar", "en": "Creative Guideline & Outputs", "icon": "⇩", "agents": ["RH", "CS", "AI"],
 "refs": ["mk_brand_name", "oc_logo", "oc_palette"],
 "desc": "Kreatif kararların tek bir marka kreatif kılavuzu olarak alınması ve kılavuzdan üretilecek çıktılar (şablon seti, örnekler, brief, yapay zekâ stil promptu)",
 "guide": {
  "purpose": "Bu menüdeki kararlar Proje Kuralları'na, Claude promptuna ve pazarlama promptuna “Kreatif Tasarım” başlığıyla eklenir. Aynı kurallar ilgili Ortak Bilgiler ve Kurumsal Kimlik kararlarıyla birlikte tek bir marka kreatif kılavuzu (.md) olarak da alınabilir: tasarımcıya, ajansa, içerik üreten Claude oturumuna ya da yapay zekâ görsel araçlarına verilir.",
  "criteria": [
   "Renk, font ve logo bilgileri Ortak Bilgiler'de doludur.",
   "Üretilecek çıktılar seçilmiş ve her çıktı için kural seti tamamdır.",
   "Kılavuz her güncellemede yeniden alınır ve kütüphanedeki eski sürüm kaldırılır.",
   "Her format için en az bir onaylı örnek kılavuza eklenir."],
  "pitfalls": [
   "Kılavuzu bir kez hazırlayıp güncellememek.",
   "Kılavuzu yalnız tasarım ekibinde tutmak: içerik üreten herkes erişebilmelidir.",
   "Yapay zekâ araçlarına marka kuralı vermeden görsel ürettirmek.",
   "Örnek görselleri kılavuza eklemeyi unutmak: kural metni tek başına yetmez."],
  "resources": [FIGMA, METAAI, CONTRAST]},
 "fields": [
  {"id": "kt_outputs", "label": "Kılavuzdan Üretilecek Çıktılar", "en": "Guideline Deliverables", "type": "multiselect",
   "explanation": "Kreatif kılavuz hazırlandıktan sonra üretilecek uygulama çıktıları.",
   "scenario": "En azından şablon seti ve onaylı örnekler önerilir.",
   "example": "Kılavuz sayfası + her format için şablon + her format için iki onaylı örnek + yapay zekâ stil promptu.",
   "rule": "Kreatif kılavuzdan üretilecek çıktılar: {labels}.",
   "options": [
    o("guide_page", "Marka kreatif kılavuzu (PDF / web sayfası)", "Kuralların örneklerle anlatıldığı kılavuz dokümanı.", "Her marka için önerilir.", "20 sayfalık kreatif kılavuz PDF'i.", "Kreatif kılavuz örnek görsellerle doküman (PDF ya da web sayfası) olarak hazırlanır ve varlık kütüphanesinde tutulur."),
    o("templates", "Format başına şablon seti", "Seçilen her çıktı için düzenlenebilir şablon.", "Düzenli kreatif üretilen markalarda.", "Gönderi, story, carousel ve banner şablonları.", "Seçilen her kreatif çıktı için onaylı ve kilitli alanlı şablon hazırlanır."),
    o("examples", "Format başına onaylı örnekler", "Her format için 2–3 onaylı “doğru” ve 1–2 “yanlış” örnek.", "Yeni tasarımcı ve ajans çalışan markalarda.", "Doğru / yanlış örnek sayfası.", "Her kreatif çıktı için en az iki onaylı doğru örnek ve bir yanlış örnek kılavuza eklenir."),
    o("brief", "Kreatif brief şablonu", "Her kreatif iş için doldurulan brief.", "Ajans ya da serbest tasarımcıyla çalışılıyorsa.", "Amaç, kitle, mesaj, format, teslim tarihi.", "Kreatif işler marka çizgisini ve ilgili kural setini anan brief şablonuyla istenir."),
    o("ai_style", "Yapay zekâ görsel üretimi için stil promptu", "Marka çizgisini yapay zekâ araçlarına anlatan onaylı prompt.", "Yapay zekâ ile görsel üretilen markalarda.", "“Marka stili” prompt şablonu ve olumsuz prompt listesi.", "Yapay zekâ görsel araçları için marka çizgisini, renkleri, fotoğraf dilini ve yasakları içeren onaylı stil promptu hazırlanır ve sürümlenir."),
    o("agency_pack", "Ajans / tasarımcı teslim paketi", "Kılavuz, logo paketi, fontlar (lisansa uygun), şablonlar ve renk ayarı.", "Dış ekiple çalışan markalarda.", "Tek zip: kılavuz + varlıklar.", "Dış ekiplere kılavuz, logo paketi, renk ayarı ve şablonlar tek paket olarak verilir; font dosyaları yalnız lisans izin veriyorsa paylaşılır.")]}]})


# Pazarlama'dan taşınan bölümler: [bölüm, hangi kt_ bölümünden sonra]. Karar kimlikleri ve kayıtlı seçimler değişmez.
MOVE = [["mk_video", "kt_motion"], ["mk_production", "kt_print"], ["mk_creative", "mk_production"]]


def main():
    if len(sys.argv) != 2:
        sys.exit("kullanım: kaynak.py <çıktı.json>")
    out = {"version": "1.1", "group": GROUP, "agents": AGENTS, "sections": SECTIONS, "move": MOVE}
    json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    nf = sum(len(s["fields"]) for s in SECTIONS)
    print(f"tamam: {len(SECTIONS)} bölüm, {nf} karar")


if __name__ == "__main__":
    main()
