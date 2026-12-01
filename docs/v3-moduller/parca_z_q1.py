# -*- coding: utf-8 -*-
"""Etiketsiz B maddeleri — 1. parti (2026-12-01, Cortex Geliştirme Talimatı §2: B8, B11, B23, B25; B16, B17, B19, B20 iş modülü
parçalarında — parca_is_1.py, parca_is_2.py). Var olan bölümlere alan ekler; adı "z" ile başladığı için parca_cms_mobil.py'nin eklediği
cms_publishing'den sonra işlenir.
Dokümandan farklar:
- B11 admin_template eklenmedi: seçenekleri G12 design_references listesinden gelecek, o liste henüz yok (G12'de eklenecek).
- B25 gbp ve location_pages boolean'dan select'e çevrilmedi: iki alan şema türleri, sosyal paylaşım, SEO denetimi, Google / Yapay Zekâ
  servisleri ve şube adresleri dahil on karara koşul ve öneri kaynağı. Bunun yerine "Evet" iken açılan ikinci karar eklendi
  (gbp_timing, location_pages_type); "Hayır" dokümandaki `no` / `none` seçeneğinin karşılığıdır.
- B8 dark_mode_phase yalnız tema Açık ya da Özel iken görünür (Light + Dark, System ve Dark'ta koyu mod zaten şimdi)."""


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


A_UI = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/uygulama-gelistirme-uzmani'
A_SWE = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'
A_SEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru'
A_TSEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani'
A_KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'

FIELDS_INTO = [
    # ---------------- B8 ----------------
    {'id': 'dark_mode_phase', 'section': 'design_approach', 'after': 'color_theme', 'type': 'select', 'label': 'Koyu Mod Zamanı', 'en': 'Dark Mode Phase',
     'showIf': [{'field': 'color_theme', 'in': ['Light', 'Custom']}],
     'explanation': "Tema şimdilik açık (ya da özel) ise koyu modun ne zaman ekleneceğini belirler. “Sonraki aşamada” seçilirse renkler şimdiden rol adlı token'larla tanımlanır; koyu mod sonradan yalnız token değerleri değiştirilerek eklenir.",
     'scenario': "İlk sürümde yalnız açık tema yapılacaksa.", 'example': "Sonraki aşamada: bileşenler --color-surface, --color-text gibi token'ları kullanır, sabit HEX yazılmaz.",
     'rule': "Koyu mod: {label}.", 'agents': [A_UI],
     'options': [
         o('now', 'Şimdi (ilk sürümde)', "Koyu mod ilk sürümde gelir.", "Koyu mod hemen isteniyorsa — bu durumda Renk / Yüzey Teması “Light + Dark Mode” seçilmeli.", "Tema seçici ilk sürümde.",
           "Koyu mod ilk sürümde yapılır; Renk / Yüzey Teması kararı buna göre “Light + Dark” ya da “System” olarak güncellenir."),
         o('later', 'Sonraki aşamada (önerilen)', "İlk sürüm açık tema; koyu mod sonra eklenir.", "Zaman kısıtı varsa ama koyu mod planlanıyorsa.", "Token'lar rol adıyla tanımlı; koyu mod sonra tek dosyada.",
           "Renkler şimdiden rol adlı token'larla tanımlanır (yüzey, metin, kenarlık, vurgu …); bileşenlerde sabit HEX ya da açık temaya özgü renk adı kullanılmaz, koyu mod sonradan yalnız token değerleriyle eklenir."),
         o('never', 'Planlanmıyor', "Koyu mod yapılmayacak.", "Marka ya da kullanım bağlamı yalnız açık temayı gerektiriyorsa.", "Yalnız açık tema.",
           "Koyu mod planlanmaz; işletim sistemi koyu modda olsa da site açık temada kalır (color-scheme: light)."),
     ]},
    # ---------------- B11 ----------------
    {'id': 'preview_link_ttl_days', 'section': 'cms', 'after': 'cms_publishing', 'type': 'number', 'label': 'Önizleme Bağlantısının Süresi', 'en': 'Preview Link Lifetime',
     'showIf': [{'field': 'cms_publishing', 'in': ['preview']}], 'unit': 'gün', 'min': 1, 'max': 90, 'default': 7,
     'explanation': "Paylaşılabilir önizleme bağlantısının kaç gün geçerli olacağını belirler. Süre dolunca bağlantı çalışmaz; gerekirse panelden yeniden üretilir.",
     'scenario': "İçerik yönetiminde paylaşılabilir önizleme seçiliyse.", 'example': "7 gün: müşteriye gönderilen taslak bağlantısı bir hafta sonra açılmaz.",
     'rule': "Önizleme bağlantısı {value} geçerlidir; süre dolunca bağlantı çalışmaz, panelden iptal edilebilir ve yeniden üretilebilir.", 'agents': [A_SWE]},
    # ---------------- B23 ----------------
    {'id': 'news_source_policy', 'section': 'seo', 'after': 'sitemap_policy', 'type': 'multiselect', 'label': 'Haber İçeriğinin Kaynağı', 'en': 'News Source Policy',
     'showIf': [{'field': 'sitemap_policy', 'in': ['News']}],
     'explanation': "Haber site haritasına girecek içeriğin nereden geldiğini ve başka kaynaklardan alınan haberlerin nasıl kullanılacağını belirler.",
     'scenario': "Site haritasında haber site haritası seçiliyse.", 'example': "Yalnız kendi içerik: haber site haritasında yalnız ekibin yazdığı haberler yer alır.",
     'rule': "Haber içeriğinin kaynağı: {labels}.", 'agents': [A_SEO, A_TSEO],
     'options': [
         o('own_content_only', 'Yalnız kendi ürettiğimiz haberler (önerilen)', "Haber site haritasında yalnız kendi yazdığımız haberler.", "Haber ekibi ya da editör varsa.", "Sektör haberleri ekip tarafından yazılıyor.",
           "Haber site haritasına yalnız kendi ürettiğimiz, yazarı ve yayın tarihi belli haberler girer."),
         o('third_party_summary_noindex', 'Başka kaynaktan özet — dizine eklenmez', "Başka sitelerdeki haberlerin kısa özeti, kaynak bağlantısıyla; sayfa noindex.", "Sektör haberleri derleniyorsa.", "“Kaynak: … ” bağlantılı kısa özet.",
           "Başka kaynaklardan derlenen haber özetleri kısa tutulur, kaynağa bağlantı verir, noindex taşır ve haber site haritasına girmez."),
         o('licensed_api_or_permitted_rss', 'Lisanslı API ya da izinli RSS', "Haber ajansı API'si ya da yayıncının izin verdiği RSS akışı.", "Haber akışı lisanslı kaynaktan geliyorsa.", "Ajans haberleri lisansla yayımlanıyor.",
           "Lisanslı API ya da izinli RSS'ten gelen haberler lisans koşullarına göre yayımlanır; lisansın kapsamı ve süresi hukuk birimiyle teyit edilir, kaynak sayfada belirtilir."),
     ]},
    # ---------------- B25 ----------------
    {'id': 'gbp_timing', 'section': 'local', 'after': 'gbp', 'type': 'select', 'label': 'İşletme Profili Ne Zaman Açılır', 'en': 'Business Profile Timing',
     'showIf': [{'field': 'gbp', 'in': [True]}],
     'explanation': "Google İşletme Profili'nin hemen mi, yoksa şirket kuruluşu (unvan, adres, telefon) tamamlandıktan sonra mı açılacağını belirler. Profil doğrulaması gerçek adres ve iletişim bilgisi ister.",
     'scenario': "İşletme Profili kullanılacaksa.", 'example': "Şirket kurulduktan sonra: adres ve telefon kesinleşince profil açılır, sitedeki iletişim bilgileriyle aynı yazılır.",
     'rule': "Google İşletme Profili: {label}.", 'agents': [A_SEO],
     'options': [
         o('now', 'Şimdi', "Şirket bilgileri hazır, profil hemen açılır.", "Adres ve telefon kesinse.", "Profil açılıp doğrulanır.",
           "Google İşletme Profili şimdi açılır ve doğrulanır; ad, adres ve telefon sitedeki iletişim bilgileriyle birebir aynı yazılır."),
         o('after_company_setup', 'Şirket kuruluşu tamamlanınca', "Unvan, adres ve telefon kesinleşince açılır.", "Şirket kuruluş aşamasındaysa.", "Yapılacaklar'da görev olarak bekler.",
           "Google İşletme Profili şirket kuruluşu (unvan, adres, telefon) tamamlanınca açılır; o zamana kadar sosyal paylaşım planındaki İşletme Profili gönderileri de bekler."),
     ]},
    {'id': 'location_pages_type', 'section': 'local', 'after': 'location_pages', 'type': 'select', 'label': 'Lokasyon Sayfası Türü', 'en': 'Location Page Type',
     'showIf': [{'field': 'location_pages', 'in': [True]}],
     'explanation': "Lokasyon sayfalarının ilan / ürün listeleme sayfası olarak mı (ör. “Kadıköy kiralık daire”), yoksa şube ya da hizmet bölgesi için ayrı içerik sayfası olarak mı yapılacağını belirler.",
     'scenario': "Lokasyon sayfaları yapılacaksa.", 'example': "Listeleme: /kiralik/istanbul/kadikoy/ sayfası o bölgedeki ilanları listeler, üstte kısa özgün bölge metni vardır.",
     'rule': "Lokasyon sayfaları: {label}.", 'agents': [A_SEO, A_TSEO],
     'options': [
         o('listing_based', 'Listeleme sayfası (ilan / ürün)', "Lokasyon sayfası o bölgedeki kayıtları listeler.", "İlan, emlak, rezervasyon gibi bölgeye göre süzülen içerik varsa.", "/kiralik/istanbul/kadikoy/",
           "Lokasyon sayfaları bölgedeki kayıtları listeler; sayfanın üstünde bölgeye özgü kısa metin bulunur, kaydı olmayan bölge sayfası dizine eklenmez (noindex) ya da üretilmez."),
         o('standalone_content', 'Ayrı içerik sayfası (şube / hizmet bölgesi)', "Her şube ya da hizmet bölgesi için özgün içerikli sayfa.", "Şubeleri ya da bölgesel hizmeti olan işletmeler.", "/subeler/izmir-alsancak/",
           "Her lokasyon sayfası özgün içerik taşır (adres, çalışma saatleri, ekip, bölgeye özgü bilgi); yalnız şehir adı değiştirilmiş kopya sayfa üretilmez."),
     ]},
]

PART = {'fields_into': FIELDS_INTO}
