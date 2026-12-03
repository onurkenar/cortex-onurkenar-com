"""Meta açıklama (meta description) kuralları (2026-12-03, kullanıcı isteği: "cortex te seo alanında meta description ile ilgili
alanlar var mı" → ayrı karar yok, yalnız SEO Standardı'nın ölçü cümlesinde, Blog › Meta Alan ve Başlık Ölçüleri'nde, SEO Eklentisi'nde,
Paylaşım Önizlemesi'nin geri düşmesinde ve SEO Denetimi'nde geçiyor → "evet hepsini yap").

- Yeni karar meta_desc_rules "Meta Açıklama Kuralları" (SEO / Semantik, Paylaşım Önizlemesi'nden sonra).
- field_set seo_level: seçeneklerin ölçü cümlesinde meta açıklama "hedef" olarak yazılır, sonuna Google'ın tutumu ve "piksel değerleri
  araç tahminidir" notu eklenir (kimlik, değer, etiket, açıklama, senaryo, örnek aynı; SEO Standardı seçilmiş projelerde kural uzar).
  Blog › Meta Alan ve Başlık Ölçüleri'nin açıklamasında aynı not zaten var (değişmedi).
- v26-p1.js (M18_CORE): SEO Standardı her sayfada meta açıklama istiyor ama kural "uygulanmayacak"; şablonlu çok sayfalı modül var ama
  programatik üretim seçilmemiş; çok dilli ama dil sürümü seçeneği yok; Blog › Yapay Zekâ Kullanımı serbest / destekli ama yapay zekâ
  metninin gözden geçirilmesi seçilmemiş.
- Yapılacaklar: meta_desc_rules|monitor aylık (v26-todo.js RO).

Doğrulanan (2026-12-03): Google Search Central "Control your snippets in search results" (son güncelleme 2026-04-20,
developers.google.com/search/docs/appearance/snippet) — snippet'ler öncelikle sayfa içeriğinden üretilir, meta açıklama daha doğru
tarif ediyorsa kullanılır, aramaya göre farklı snippet çıkabilir; meta açıklamanın uzunluk sınırı yoktur, sonuçta cihaz genişliğine göre
kırpılır; her sayfaya özgü açıklama, ana sayfa ve toplama sayfalarında site düzeyi, diğerlerinde sayfa düzeyi; hepsine yazılamıyorsa
önce ana sayfa ve popüler sayfalar; yazar, yayın tarihi, fiyat, üretici gibi bilgiler etiketlenip ayrılarak yazılabilir; büyük veritabanlı
sitelerde programatik üretim uygundur ve önerilir, açıklamalar okunabilir ve çeşitli olmalı; uzun anahtar kelime dizileri snippet olarak
daha az gösterilir; nosnippet, max-snippet ve data-nosnippet ile snippet sınırlanır.
"""
A = ['poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani',
     'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru',
     'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi']

SEO_LEVEL_OPTS = [{'value': 'Advanced', 'label': 'Gelişmiş', 'rule': 'Gelişmiş kullanılacaktır.', 'scenario': 'Organik aramanın ana müşteri kaynağı olduğu ve rakiplerin güçlü olduğu bir online eğitim platformu veya sigorta karşılaştırma sitesi için.', 'example': 'Her kurs sayfası konu planına göre yazılır ve ilgili rehberlere bağlanır; aylık raporda dizine eklenmeyen sayfalar ayrıca listelenir.', 'explanation': 'Teknik altyapı, sayfa içi içerik, konu ve varlık ilişkileri, iç bağlantılar, taranma ve dizine eklenme kontrollerinin kapsamlı uygulanmasıdır. Rekabetçi aramalarda güçlü zemin sağlar. Daha fazla zaman, içerik emeği ve uzmanlık ister.', 'ruleDetail': 'Meta başlık boşluklar dahil 35–60 karakter (285–580 px), meta açıklama hedefi 120–160 karakter (araç tahminiyle 680–920 px); adres (slug) en çok 75 karakter (ideal 30–60), küçük harf, tireli, Türkçe karakter, boşluk, alt çizgi ve özel karakter içermez; sayfada tek H1, başlıklar en çok 64 karakter; odak anahtar kelime en çok 3 kelime ve H1, giriş paragrafı, meta başlık, meta açıklama ve ilgili alt başlıklarda doğal geçer. Pazarlama › Blog Yazı Standardı › Meta Alan ve Başlık Ölçüleri kararı verildiyse blog, ürün / hizmet tanıtım ve web haber sayfalarında o karardaki ölçüler geçerlidir. Bu ölçüler hedeftir, katı sınır değildir: Google meta açıklama için uzunluk sınırı koymaz, arama sonucunda açıklamayı cihaz genişliğine göre kırpar ve sorguya göre sayfa içeriğinden kendi açıklamasını üretebilir; piksel değerleri SEO araçlarının tahminidir. Bu yüzden en önemli bilgi açıklamanın başına yazılır. Meta açıklamanın yazım, üretim ve denetim kuralları SEO / Semantik › Meta Açıklama Kuralları kararındadır.'}, {'value': 'Standard', 'label': 'Standart', 'rule': 'Standart kullanılacaktır.', 'scenario': "Bir veteriner kliniği ya da yerel muhasebe ofisi aramada bulunmak istiyor ama SEO'ya ayrı bütçe ayırmıyorsa yeterli olur.", 'example': 'Her hizmet sayfası anlamlı bir adresle yayınlanır, site haritasına eklenir ve görsellerin alternatif metinleri doldurulur.', 'explanation': 'Başlık, açıklama, başlık hiyerarşisi, temiz adresler, site haritası ve görsel alternatif metni gibi yaygın gereksinimlerin tüm sayfalarda düzenli uygulanmasıdır. Çoğu işletme sitesi için dengelidir; derin içerik stratejisi içermez.', 'ruleDetail': 'Meta başlık boşluklar dahil 35–60 karakter (285–580 px), meta açıklama hedefi 120–160 karakter (araç tahminiyle 680–920 px); adres (slug) en çok 75 karakter (ideal 30–60), küçük harf, tireli, Türkçe karakter, boşluk, alt çizgi ve özel karakter içermez; sayfada tek H1, başlıklar en çok 64 karakter; odak anahtar kelime en çok 3 kelime ve H1, giriş paragrafı, meta başlık, meta açıklama ve ilgili alt başlıklarda doğal geçer. Pazarlama › Blog Yazı Standardı › Meta Alan ve Başlık Ölçüleri kararı verildiyse blog, ürün / hizmet tanıtım ve web haber sayfalarında o karardaki ölçüler geçerlidir. Bu ölçüler hedeftir, katı sınır değildir: Google meta açıklama için uzunluk sınırı koymaz, arama sonucunda açıklamayı cihaz genişliğine göre kırpar ve sorguya göre sayfa içeriğinden kendi açıklamasını üretebilir; piksel değerleri SEO araçlarının tahminidir. Bu yüzden en önemli bilgi açıklamanın başına yazılır. Meta açıklamanın yazım, üretim ve denetim kuralları SEO / Semantik › Meta Açıklama Kuralları kararındadır.'}, {'value': 'Basic', 'label': 'Temel', 'rule': 'Temel kullanılacaktır.', 'scenario': 'Kısa süreli bir kampanya sitesi ya da aramadan çok reklam ve sosyal medyadan ziyaretçi alan bir etkinlik sayfası için.', 'example': 'Sayfanın arama sonucundaki başlığı ve iki satırlık açıklaması yazılır, sayfa dizine açılır; ek içerik çalışması yapılmaz.', 'explanation': 'Sayfa başlığı, açıklama, başlık yapısı, tekil sayfa adresi (canonical) ve sayfanın dizine eklenebilir olması gibi asgari gereksinimleri kapsar. Hızlı ve düşük maliyetlidir; rekabetçi aramalarda tek başına yeterli olmaz.', 'ruleDetail': 'Her public sayfada benzersiz meta başlık (35–60 karakter) ve meta açıklama (hedef 120–160 karakter) yazılır; adres (slug) en çok 75 karakter, küçük harfli ve tireli; sayfada tek H1 bulunur. Pazarlama › Blog Yazı Standardı › Meta Alan ve Başlık Ölçüleri kararı verildiyse blog, ürün / hizmet tanıtım ve web haber sayfalarında o karardaki ölçüler geçerlidir. Bu ölçüler hedeftir, katı sınır değildir: Google meta açıklama için uzunluk sınırı koymaz, arama sonucunda açıklamayı cihaz genişliğine göre kırpar ve sorguya göre sayfa içeriğinden kendi açıklamasını üretebilir; piksel değerleri SEO araçlarının tahminidir. Bu yüzden en önemli bilgi açıklamanın başına yazılır. Meta açıklamanın yazım, üretim ve denetim kuralları SEO / Semantik › Meta Açıklama Kuralları kararındadır.'}, {'value': 'Disabled', 'label': 'Uygulanmayacak', 'rule': 'Uygulanmayacak kullanılacaktır.', 'scenario': 'Yalnız çalışanların giriş yaptığı bir intranette ya da davetli kullanıcılara açık bir bayi portalında anlamlıdır.', 'example': 'Çalışan portalının sayfaları için arama başlığı veya site haritası hazırlanmaz; ekip zamanını giriş güvenliğine ve iç süreçlere ayırır.', 'explanation': 'Projede SEO çalışmasının zorunlu tutulmamasıdır. Arama motorundan ziyaretçi beklenmeyen, giriş gerektiren sistemlerde zaman kazandırır. Herkese açık bir sitede seçilirse arama görünürlüğü ciddi biçimde zayıflar.'}]


def o(v, l, ex, sc, eg, rd, **kw):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg, 'ruleDetail': rd}
    x.update(kw)
    return x


OPTS = [
    o('unique', 'Her sayfaya özgü açıklama', "Dizine açık her sayfanın açıklaması o sayfanın içeriğini özetler; ana sayfa ve liste "
      "(toplama) sayfalarında site ya da kategori düzeyinde, diğer sayfalarda sayfa düzeyinde yazılır.",
      "Herkese açık, aramadan ziyaretçi bekleyen her site.",
      "İmplant hizmet sayfası: “Tek seansta geçici diş, 3D tomografiyle planlama; tedavi süresi ve fiyat aralığı sayfada.” — Ana sayfa "
      "ise kliniğin tamamını anlatır.",
      "Dizine açık her sayfanın <meta name=\"description\"> etiketi o sayfanın içeriğini doğru özetler; ana sayfa ve kategori / liste gibi "
      "toplama sayfalarında site ya da kategori düzeyinde, diğer bütün sayfalarda sayfa düzeyinde açıklama yazılır; birden çok sayfada "
      "aynı ya da çok benzer açıklama kullanılmaz; açıklamada sayfada bulunmayan bilgi ve vaat yer almaz."),
    o('priority', 'Önce kritik sayfalar', "Hepsine elle yazılamıyorsa önce ana sayfa, hizmet / ürün kategorileri ve en çok ziyaret alan "
      "sayfalar yazılır.",
      "Çok sayfalı, içeriği zamanla büyüyen siteler; yayına sınırlı sürede çıkan projeler.",
      "Yayın öncesi 20 kritik sayfanın açıklaması elle yazılır, kalan 400 sayfa şablondan üretilir.",
      "Açıklamalar öncelik sırasıyla yazılır: ana sayfa, hizmet ve ürün kategorileri, iletişim ve en çok ziyaret alan sayfalar elle; "
      "kalan sayfalar şablonla üretilir ya da sonraki sürümde tamamlanır. Öncelik listesi analitik verisiyle yılda iki kez güncellenir."),
    o('facts', 'Sayfaya özgü bilgiler', "Açıklamaya sayfanın türüne göre kullanıcıya yararlı bilgiler eklenir: blogda yazar ve tarih, "
      "üründe fiyat ve marka, hizmette bölge ve çalışma saatleri, ilanda konum ve temel özellikler.",
      "Ürün, ilan, etkinlik, blog ya da yerel hizmet sayfaları olan siteler.",
      "“Kadıköy, 3+1, 120 m², 2. kat, asansörlü. Satılık daire — 6.450.000 TL.”",
      "Açıklama sayfa türüne göre bilgileri açık ve ayrılmış biçimde toplar: blog ve haberde yazar ve yayın tarihi; üründe marka, fiyat "
      "ve stok durumu; hizmette bölge, süre ve çalışma saatleri; ilanda il / ilçe, metrekare, oda sayısı ve fiyat; etkinlikte tarih ve yer. "
      "Fiyat ve stok gibi değişen bilgiler sayfadaki değerle aynı kaynaktan okunur, değişince açıklama da güncellenir."),
    o('length', 'Uzunluk: hedef, sınır değil', "SEO Standardı'ndaki aralık (blog, ürün / hizmet ve haber sayfalarında Blog › Meta Alan ve "
      "Başlık Ölçüleri) hedeftir; Google uzunluk sınırı koymaz, arama sonucunda kırpar. En önemli bilgi başa yazılır.",
      "Her site.",
      "Açıklama 170 karakter olsa da kabul edilir; ilk 120 karakter tek başına anlamlıdır, fiyat ve konum baştadır.",
      "Meta açıklama uzunluğu bir hedeftir, katı sınır değildir: blog, ürün / hizmet tanıtım ve haber sayfalarında Pazarlama › Blog Yazı "
      "Standardı › Meta Alan ve Başlık Ölçüleri'ndeki aralık, diğer sayfalarda SEO Standardı'ndaki aralık (120–160 karakter) uygulanır. "
      "Google meta açıklama için uzunluk sınırı koymaz, arama sonucunda açıklamayı cihaz genişliğine göre kırpar; piksel değerleri SEO "
      "araçlarının tahminidir. Bu yüzden en önemli bilgi (ne, nerede, fiyat, fark) açıklamanın başına yazılır ve açıklama kırpılsa da "
      "anlamlı kalır; aralık dışı açıklama gerekçesiyle kabul edilebilir. Robots meta etiketinde max-snippet sınırı verilirse açıklama da "
      "bu sınırla kırpılabilir."),
    o('cms_field', 'Panelde sayaçlı açıklama alanı', "Yönetim panelinde her içerik için meta açıklama alanı, karakter sayacı ve arama "
      "sonucu önizlemesi olur; alanı SEO yetkili rol düzenler.",
      "İçeriği yönetim panelinden girilen her site.",
      "Editör açıklamayı yazarken “142 karakter” sayacı ve Google sonucuna benzeyen önizleme görür.",
      "Yönetim panelinde her içerik türünde meta açıklama alanı bulunur: karakter sayacı (hedef aralık renkle gösterilir), arama sonucu "
      "önizlemesi, boşken uyarı; alanı SEO yetkili rol ya da içerik editörü düzenler, değişiklik sürüm geçmişine yazılır. WordPress'te "
      "alan SEO Eklentisi kararındaki eklentinin alanıdır."),
    o('template', 'Şablonlu sayfalarda programatik üretim', "Ürün, ilan, kategori, lokasyon, etkinlik ve profil gibi çok sayıdaki sayfanın "
      "açıklaması sayfanın kendi verisinden okunabilir bir kalıpla üretilir; elle yazılan açıklama kalıbın önüne geçer.",
      "E-ticaret, pazar yeri, ilan, rehber, rezervasyon, etkinlik ya da eğitim platformu gibi veritabanından üretilen çok sayfalı siteler.",
      "Ürün kalıbı: “{marka} {ürün adı} — {öne çıkan özellik}. {fiyat}, {kargo bilgisi}.” → “Philips Airfryer XL — 6,2 L hazne, "
      "dijital ekran. 4.299 TL, yarın kargoda.”",
      "Veritabanından üretilen sayfa türleri (ürün, ilan, kategori, lokasyon, etkinlik, kurs, profil) için sayfa türü başına açıklama kalıbı "
      "tanımlanır ve açıklama o sayfanın kendi verisinden üretilir (Google büyük veritabanlı sitelerde programatik üretimi uygun bulur); "
      "kalıp okunabilir bir cümle kurar, anahtar kelime dizisi değildir, boş kalan alan cümleden çıkarılır (“{fiyat}” boşsa fiyat kısmı "
      "yazılmaz); aynı kalıp sayfalar arasında aynı metni üretmeyecek kadar sayfaya özgü alan içerir; elle yazılmış açıklama varsa kalıbın "
      "önüne geçer. Kategori ve lokasyon sayfalarında sayfadaki kayıt sayısı ya da öne çıkan seçenekler eklenir."),
    o('fallback', 'Boş kalınca: etiket yazılmaz', "Elle yazılmış açıklama ya da kalıp yoksa meta açıklama etiketi hiç yazılmaz; Google "
      "sayfa içeriğinden kendi açıklamasını üretir. Site geneli sabit bir açıklama bütün sayfalara kopyalanmaz.",
      "Her site; özellikle sayfalarının bir kısmı açıklamasız yayına çıkabilecek projeler.",
      "Açıklaması girilmemiş yasal metin sayfasında description etiketi yok; ana sayfanın açıklaması bu sayfaya kopyalanmıyor.",
      "Sırayla: elle yazılmış açıklama → sayfa türünün kalıbı → yoksa <meta name=\"description\"> etiketi yazılmaz (Google snippet'i "
      "sayfa içeriğinden üretir). Ana sayfanın ya da sitenin genel açıklaması boş sayfalara kopyalanmaz; içeriğin ilk cümlesini kesip "
      "açıklama yapmak yalnız özet alanı olan içerik türlerinde (blog, haber) yapılır."),
    o('no_stuffing', 'Anahtar kelime dizisi yok', "Açıklama doğal bir cümledir; anahtar kelime virgülle sıralanmaz, odak kelime bir kez "
      "doğal biçimde geçer.",
      "Her site.",
      "Kötü: “diş implantı, implant fiyatları, implant İstanbul”. İyi: “İstanbul Şişli'de implant tedavisi: tek seansta geçici diş, "
      "fiyat aralığı ve tedavi süresi.”",
      "Açıklama okunabilir doğal cümlelerden oluşur; anahtar kelimeler virgülle sıralanmaz (Google uzun anahtar kelime dizilerini snippet "
      "olarak daha az gösterir), odak anahtar kelime en çok bir kez ve doğal biçimde geçer; büyük harfle bağırma, aşırı ünlem ve emoji "
      "kullanılmaz; en çok bir kısa eylem çağrısı (Randevu alın, İnceleyin) eklenir."),
    o('duplicates', 'Tekrar ve boşluk denetimi', "Yayından önce aynı açıklamayı kullanan, açıklaması boş ya da çok kısa sayfalar "
      "listelenir; sayfalama ve filtre sayfalarında tekrar önlenir.",
      "Sayfa sayısı yüzlerle ölçülen, şablonla üretilen siteler.",
      "Panel 12 ürünün aynı açıklamayı kullandığını uyarır; kategori sayfasının 2. sayfası “— Sayfa 2” ekiyle ayrışır.",
      "Yayından önce (ve her içerik yayımlanırken) aynı ya da çok benzer açıklamayı kullanan, açıklaması boş ya da çok kısa dizine açık "
      "sayfalar listelenir ve düzeltilir; sayfalamanın 2. ve sonraki sayfalarında açıklamaya sayfa numarası eklenir ya da sayfa kendi "
      "kanonik / dizine kapatma kuralına göre işlenir (Sayfalama Yöntemi, Filtre Sayfaları kararları); dizine kapatılan (noindex) "
      "sayfalar bu denetimin dışında kalır."),
    o('i18n', 'Dil sürümleri', "Her dil sürümünün açıklaması o dilde yazılır; çeviri yayınlanmadan açıklama başka dilde bırakılmaz.",
      "Birden çok dilde yayın yapan siteler.",
      "İngilizce sayfanın açıklaması İngilizce; Türkçe açıklama İngilizce sayfada kalmıyor.",
      "Her dil sürümünün meta açıklaması o dildedir ve o dilin arama alışkanlığına göre yazılır; açıklaması çevrilmemiş dil sürümü Çeviri "
      "Yayın Politikası'na göre yayımlanmaz ya da açıklama etiketi yazılmaz; makine çevirisi kullanılıyorsa açıklama da aynı onay "
      "sürecinden geçer.",
      showIfAny=[[{'field': 'locales', 'in': ['Multi Language', 'Locale Ready']}]]),
    o('og_sync', 'Paylaşım açıklamasıyla ilişki', "Paylaşım açıklaması (og:description) ayrı yazılmamışsa meta açıklama kullanılır; meta "
      "açıklama boşsa paylaşım açıklaması da sayfanın özetinden gelir.",
      "Sosyal medyada ve mesajlaşma uygulamalarında paylaşılan sayfaları olan siteler.",
      "Paylaşım açıklaması boş bırakılan blog yazısında og:description meta açıklamayla aynı.",
      "og:description ayrı yazılmamışsa meta açıklamayla aynıdır; meta açıklama da yoksa içeriğin özet alanı kullanılır (Paylaşım "
      "Önizlemesi › Panel alanları ve geri düşme); iki metin farklı yazılırsa ikisi de aynı sayfayı anlatır, biri diğeriyle çelişen bilgi "
      "(fiyat, tarih) taşımaz."),
    o('ai_review', 'Yapay zekâ metni gözden geçirilir', "Yapay zekâyla yazılan ya da üretilen açıklamalar yayından önce bir editör "
      "tarafından okunur; sayfada olmayan iddia, fiyat ve vaat çıkarılır.",
      "Açıklamaları yapay zekâ ya da toplu üretim aracıyla hazırlanan siteler.",
      "Yapay zekâ “Türkiye'nin en ucuz implantı” yazdı; sayfada dayanağı olmadığı için editör ifadeyi çıkardı.",
      "Yapay zekâyla yazılan ya da toplu üretilen açıklamalar yayından önce editör tarafından okunur: sayfada bulunmayan iddia, fiyat, "
      "garanti ve üstünlük ifadesi (“en iyi”, “en ucuz”) çıkarılır, marka adı ve ses tonu kurallarına uyulur; toplu üretimde örneklem "
      "(her şablondan en az 10 sayfa) elle kontrol edilir."),
    o('monitor', 'Aylık izleme', "Site denetimi aracıyla eksik, tekrar eden ve çok kısa açıklamalar; Search Console'da gösterimi yüksek, "
      "tıklama oranı düşük sayfalar her ay gözden geçirilir.",
      "Aramadan düzenli ziyaretçi alan siteler.",
      "Search Console'da 12.000 gösterim ve %0,8 tıklama oranı olan sayfanın açıklaması yeniden yazıldı, sonuç bir ay sonra karşılaştırıldı.",
      "Her ay: site denetimi aracıyla (SEO Araçları kararındaki araç ya da tarayıcı) açıklaması eksik, tekrar eden ya da çok kısa dizine "
      "açık sayfalar listelenir; Search Console Performans raporunda gösterimi yüksek, tıklama oranı benzer sayfalara göre düşük sayfaların "
      "açıklaması yeniden yazılır ve değişiklik tarihi not edilerek sonraki ay karşılaştırılır. Google açıklamayı sorguya göre sayfa "
      "içeriğinden yeniden yazabildiği için arama sonucunda görünen metin örnek sorgularla kontrol edilir."),
    o('none', 'Ayrı meta açıklama kuralı uygulanmayacak', "Meta açıklama için ayrı kural yazılmaz; Google snippet'i sayfa içeriğinden "
      "üretir.",
      "Aramadan ziyaretçi beklenmeyen, giriş gerektiren iç sistemler.",
      "İç sistem sayfalarında description etiketi yok.",
      "Meta açıklama için ayrı kural uygulanmaz; yalnız aramadan ziyaretçi beklenmeyen, giriş gerektiren sistemlerde kabul edilir.",
      exclusive=True),
]

ALL = ['unique', 'priority', 'facts', 'length', 'cms_field', 'template', 'fallback', 'no_stuffing', 'duplicates', 'og_sync', 'monitor']
STD = ['unique', 'priority', 'facts', 'length', 'cms_field', 'fallback', 'no_stuffing', 'duplicates']
BASIC = ['unique', 'priority', 'length', 'no_stuffing']
TPL = ['template', 'facts', 'duplicates']

FIELDS_INTO = [
    {'id': 'meta_desc_rules', 'section': 'seo', 'after': 'og_rules', 'type': 'multiselect',
     'label': 'Meta Açıklama Kuralları', 'en': 'Meta Description Rules',
     'agents': A,
     'explanation': "Arama sonucunda sayfa başlığının altında görünebilen kısa açıklamanın (<meta name=\"description\">) nasıl yazılacağı, "
                    "şablonlu sayfalarda nasıl üretileceği, boş kalınca ne olacağı ve nasıl denetleneceği. Google snippet'i çoğunlukla sayfa "
                    "içeriğinden üretir, meta açıklamayı sayfayı daha doğru anlatıyorsa kullanır; uzunluk sınırı koymaz, sonucu cihaz "
                    "genişliğine göre kırpar. İyi açıklama sıralamadan çok tıklanmayı etkiler.",
     'scenario': "Aramadan ziyaretçi bekleyen her site; özellikle yüzlerce ürün, ilan ya da kategori sayfası şablonla üretilen projeler.",
     'example': "Hizmet sayfalarının açıklaması elle yazılır; 800 ürün sayfasının açıklaması “{marka} {ürün} — {özellik}. {fiyat}” "
                "kalıbıyla üretilir; açıklaması girilmemiş yasal metin sayfasında etiket yazılmaz, ana sayfanın açıklaması kopyalanmaz.",
     'rule': "Meta açıklama (<meta name=\"description\">) şu kurallarla yazılır ve üretilir: {labels}. Açıklama yalnız dizine açık herkese "
             "açık sayfalarda zorunludur; giriş gerektiren panel ve hesap sayfalarında yazılmaz.",
     'recommend': [
         {'field': 'seo_level', 'map': {'Advanced': ALL, 'Standard': STD, 'Basic': BASIC, 'Disabled': ['none']}},
         {'field': 'locales', 'map': {'Multi Language': ['i18n'], 'Locale Ready': ['i18n']}},
         {'field': 'project_type', 'map': {'E-commerce': TPL, 'Marketplace': TPL, 'Classifieds': TPL, 'Directory': TPL, 'Booking': TPL,
                                           'Event': TPL, 'LMS': TPL, 'Blog': ['facts'], 'News Media': ['facts'], 'Intranet': ['none']}},
         {'field': 'modules_extra', 'map': {'ecommerce': TPL, 'marketplace': TPL, 'listings': TPL, 'booking': TPL, 'events': TPL,
                                            'lms': TPL, 'career': TPL}},
         {'field': 'cms_mode', 'map': {'Custom Admin': ['cms_field'], 'Headless CMS': ['cms_field'], 'WordPress': ['cms_field']}},
         {'field': 'mk_ai_content', 'map': {'assisted': ['ai_review'], 'free': ['ai_review']}},
         {'field': 'og_rules', 'map': {'cms_fields': ['og_sync']}},
     ],
     'options': OPTS},
]

FIELD_SET = [{'field': 'seo_level', 'set': {'options': SEO_LEVEL_OPTS}}]

GUIDE_ADD = {'seo': [
    {'title': 'Google — Arama sonuçlarında snippet\'leri kontrol etme', 'url': 'https://developers.google.com/search/docs/appearance/snippet',
     'note': 'Snippet çoğunlukla içerikten üretilir; meta açıklamanın uzunluk sınırı yok, cihaz genişliğine göre kırpılır; sayfaya özgü '
             'açıklama, büyük sitelerde programatik üretim, anahtar kelime dizisi yok; nosnippet, max-snippet, data-nosnippet.'},
]}

PART = {'fields_into': FIELDS_INTO, 'field_set': FIELD_SET, 'guide_add': GUIDE_ADD}
