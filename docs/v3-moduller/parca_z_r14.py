"""Yapısal Veri Formatı geliştirmesi (2026-12-03, kullanıcı isteği: "cortex te seo alanında yapısal veri ile ilgili alanlar var mı"
→ "evet hepsini yap"). field_set schema_format: seçeneklere ruleDetail (önceden prompta yalnız "Structured data formatı JSON-LD
olacaktır." gidiyordu), kural kalıbı Türkçe ("Yapısal veri formatı: {label}."), öneri SEO Standardı'ndan (JSON-LD — Google'ın önerdiği
biçim: developers.google.com/search/docs/appearance/structured-data/intro-structured-data). Seçenek değer / etiket / açıklamaları aynı.
Uyarılar ve eşleme tablosu yardımı docs/v26/v26-p1.js (S14_CORE).
"""
OPTS = [
 {
  "value": "JSON-LD",
  "label": "JSON-LD",
  "rule": "JSON-LD kullanılacaktır.",
  "scenario": "Yeni kurulan hemen her sitede, özellikle sayfa şablonları sık değişen bir e-ticaret ya da haber projesinde.",
  "example": "Restoran sayfasının kodunda adres, açılış saatleri ve menü bağlantısı tek bir veri bloğunda durur; tasarım yenilense de bu blok etkilenmez.",
  "explanation": "Yapısal verinin sayfa içeriğinden ayrı, tek bir kod bloğu olarak eklenmesidir. Google'ın önerdiği formattır; tasarım değişse bile bozulmaz ve bakımı kolaydır. Bloktaki bilgiler sayfada görünen içerikle tutarlı tutulmalıdır.",
  "ruleDetail": "Yapısal veri sunucu tarafında üretilen <script type=\"application/ld+json\"> bloklarıyla verilir (Google'ın önerdiği biçim); bloklar ilk HTML yanıtında bulunur, sayfada görünen bilgiyle birebir aynıdır, türler @id ile birbirine bağlanır (Yapısal Verinin Üretimi ve Denetimi kararı). Aynı sayfada aynı varlık hem JSON-LD hem Microdata ile tekrar işaretlenmez."
 },
 {
  "value": "Microdata",
  "label": "Microdata",
  "rule": "Microdata kullanılacaktır.",
  "scenario": "Eski bir sitenin şablonlarında bu işaretlemeler zaten varsa ve yeniden yapılandırma için bütçe ayrılmıyorsa.",
  "example": "Ürün adının ve fiyatının yazdığı satırların kodunda, bunun ürün adı, bunun fiyat olduğunu belirten ek etiketler bulunur.",
  "explanation": "Yapısal verinin sayfadaki görünür metinlerin etiketlerine tek tek işlenmesidir. Veri ile görünen içerik aynı yerde durduğu için tutarlılık kendiliğinden sağlanır. Tasarım değiştikçe işaretlemeler kolayca bozulabilir ve bakımı zordur.",
  "ruleDetail": "Yapısal veri HTML öğelerine itemscope, itemtype ve itemprop öznitelikleriyle işlenir; şablon değiştiğinde işaretleme de birlikte güncellenir ve her şablon değişikliğinden sonra Zengin Sonuç Testi'yle denetlenir. Aynı varlık ayrıca JSON-LD ile tekrar işaretlenmez; yeni şablonlarda JSON-LD'ye geçiş değerlendirilir."
 },
 {
  "value": "RDFa",
  "label": "RDFa",
  "rule": "RDFa kullanılacaktır.",
  "scenario": "Bir üniversite kütüphanesi ya da kamu veri portalı, kayıtlarını başka kurumların veri sistemleriyle uyumlu yayınlamak istiyorsa.",
  "example": "Arşivdeki her kitabın yazar, yayın yılı ve konu bilgisi, sayfadaki metinlerin etiketlerine standart sözlük terimleriyle işlenir.",
  "explanation": "Yapısal veriyi Microdata'ya benzer şekilde HTML etiketlerinin içine işleyen, anlamsal web standartlarına dayalı bir yöntemdir. Kütüphane ve kamu arşivi gibi bağlantılı veri projelerinde kullanılır. Genel siteler için kurulumu ve bakımı daha zordur.",
  "ruleDetail": "Yapısal veri HTML öğelerine vocab, typeof ve property öznitelikleriyle (schema.org sözlüğü) işlenir; bağlantılı veri sözlükleri gerekiyorsa prefix ile eklenir. Her şablon değişikliğinden sonra Zengin Sonuç Testi'yle denetlenir; aynı varlık başka biçimle tekrar işaretlenmez."
 },
 {
  "value": "None",
  "label": "Yok",
  "rule": "Yok kullanılacaktır.",
  "explanation": "Sayfalara yapılandırılmış veri (schema.org) eklenmez. Arama motorları ve AI aramaları içeriği yalnızca sayfa metninden yorumlar; yıldız puanı, breadcrumb veya ürün bilgisi gibi zengin sonuç gösterimleri beklenmemelidir.",
  "scenario": "Arama görünürlüğünün önemsiz olduğu, girişle çalışan bir iç sistem ya da kısa ömürlü bir test sayfası için.",
  "example": "Sayfaların kodunda yapısal veri bloğu bulunmaz; arama motoru şirket adını ve adresini yalnız sayfadaki metinden çıkarmaya çalışır.",
  "ruleDetail": "Sayfalara yapısal veri (JSON-LD, Microdata, RDFa) eklenmez; Schema Türleri kararında seçim yapılmaz. Zengin sonuç (ürün, değerlendirme, sayfa yolu, etkinlik …) ve yapay zekâ aramalarında yapısal veriye dayalı doğru tanıtım beklenmez."
 }
]

FIELD_SET = [{'field': 'schema_format', 'set': {
    'rule': 'Yapısal veri formatı: {label}.',
    'options': OPTS,
    'recommend': {'field': 'seo_level', 'map': {'Advanced': ['JSON-LD'], 'Standard': ['JSON-LD'], 'Basic': ['JSON-LD']}},
}}]

PART = {'field_set': FIELD_SET}
