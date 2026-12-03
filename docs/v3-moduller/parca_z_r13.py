"""Dosya adı "r" ile başlar: parçalar ada göre işlenir ve bu parça parca_z_q8.py'nin eklediği hreflang_rules'tan sonra gelmelidir
(q13 adı q8'den önce sıralanıyordu).

hreflang Kodları tablosu (2026-12-03, kullanıcı isteği: "cortex te seo alanında hreflang ile ilgili alanlar var mı" → dil başına kod
tutulmuyor (ör. en mi en-GB mi) → "evet ekle").

Yeni karar hreflang_codes (genel tablo, Çok Dillilik bölümünde hreflang Kuralları'ndan sonra; yalnız Dil Yapısı çok dilli / dile hazır
iken): dil, hreflang kodu, adres öneki ya da alan adı, x-default hedefi, not. Kodların denetimi ve tutarlılık uyarıları
docs/v26/v26-p1.js (H13_CORE): biçim (ISO 639-1 dil + isteğe bağlı ISO 15924 yazı sistemi + ISO 3166-1 Alpha 2 bölge), ayrılmış /
desteklenmeyen kodlar (UK → GB, EU, UN, es-419 gibi sayısal bölge), tekrar eden kod, birden çok x-default, Diller'de olup tabloda
olmayan dil, Dil sütunuyla uyuşmayan kod, Ek Alan Adları'ndaki ülke / dil sitesi kodunun tabloda olmaması.
Kod kuralları hreflang Kuralları › Geçerli dil ve bölge kodları seçeneğiyle aynı kaynaktan (Google "Tell Google about localized
versions of your page"; 2026-12-02'de doğrulanmıştı).
"""
A = ['poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani',
     'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/uygulama-gelistirme-uzmani',
     'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru']

LANGS = [('tr', 'Türkçe'), ('en', 'İngilizce'), ('ar', 'Arapça'), ('de', 'Almanca'), ('ru', 'Rusça'), ('fr', 'Fransızca'),
         ('es', 'İspanyolca'), ('it', 'İtalyanca'), ('nl', 'Felemenkçe'), ('fa', 'Farsça'), ('az', 'Azerbaycan Türkçesi'),
         ('zh', 'Çince'), ('other', 'Diğer')]

FIELDS_INTO = [
    {'id': 'hreflang_codes', 'section': 'i18n', 'after': 'hreflang_rules', 'type': 'records',
     'label': 'hreflang Kodları', 'en': 'hreflang Codes',
     'agents': A,
     'showIf': [{'field': 'locales', 'in': ['Multi Language', 'Locale Ready']}],
     'explanation': "Her dil sürümünün hreflang kodu ve adresi tek tabloda tutulur: İngilizce yalnız “en” mi, yoksa İngiltere ve ABD için "
                    "ayrı “en-GB” ve “en-US” mi? Kod ISO 639-1 dil kodu ve isteğe bağlı ISO 3166-1 Alpha 2 bölge kodudur (Birleşik "
                    "Krallık GB, UK değil). Aynı kod <html lang> özniteliğinde, site haritasında ve Ek Alan Adları'nda kullanılır. Bölgeye "
                    "özel sürüm yoksa yalnız dil kodu yeterlidir. Yazarken biçim ve tutarlılık denetlenir.",
     'scenario': "Birden çok dilde yayın yapan ya da aynı dili farklı ülkeler için ayrı sürümlerle sunan siteler.",
     'example': "Türkçe — tr — / — x-default · İngilizce (İngiltere) — en-GB — /en-gb/ · İngilizce (ABD) — en-US — /en-us/ · Almanca — de — ornekfirma.de",
     'rule': "Dil sürümlerinin hreflang kodları ve adresleri: {rows}. hreflang, <html lang>, site haritası ve dil seçici yalnız bu "
             "tablodaki kodları kullanır; tabloda olmayan dil ya da bölge kodu üretilmez. x-default işaretli satırın sürümü (dil "
             "seçici sayfası varsa o) x-default hedefidir; aynı grupta tek x-default bulunur. Aynı dilin bölge sürümleri (ör. en-GB, "
             "en-US) varsa bölgesi belirtilmeyen ziyaretçiler için genel dil kodu (en) da bir sürüme bağlanır.",
     'columns': [
         {'id': 'lang', 'label': 'Dil', 'type': 'select', 'options': [{'value': v, 'label': l} for v, l in LANGS]},
         {'id': 'code', 'label': 'hreflang kodu', 'type': 'text', 'placeholder': 'ör. tr, en, en-GB, zh-Hant'},
         {'id': 'path', 'label': 'Adres öneki ya da alan adı', 'type': 'text', 'placeholder': 'ör. /en/, /en-gb/ ya da ornekfirma.de'},
         {'id': 'xdef', 'label': 'x-default hedefi', 'type': 'boolean'},
         {'id': 'note', 'label': 'Not', 'type': 'text', 'placeholder': 'ör. yalnız İngiltere fiyatları, GBP'},
     ],
     'addLabel': 'Dil sürümü ekle'},
]

PART = {'fields_into': FIELDS_INTO}
