# -*- coding: utf-8 -*-
"""Başlık Etiketi (H1–H6) Kuralları (2026-12-02, kullanıcı isteği: "cortex te SEO alanında 'H' etiket kullanımı ile ilgili bir alan var mı?"
→ yoktu (kural SEO Standardı'nın "tek H1" cümlesine, Tipografi Kuralları'na ve SEO Denetimi kontrolüne dağılmıştı) → "evet ekle").
Kararlar › SEO / Semantik bölümünde SEO Standardı'ndan sonra tek multiselect karar.
Doğrulanan (2026-12-02, resmî kaynaklar):
- W3C WAI Page Structure › Headings: başlıklar seviyelerine göre iç içe; seviye atlamak kafa karıştırır ve mümkünse kaçınılır (h2'den
  doğrudan h4'e geçilmez), alt bölüm kapanırken atlamak serbest; sabit bölgelerde (kenar çubuğu) seviye içerik alanına göre değişmez.
- MDN <h1>–<h6>: tek H1 önerilir (birden çok H1 HTML'de geçerli ama en iyi uygulama değil), seviye atlanmaz, başlık etiketi yazı
  boyutu için kullanılmaz; belge anahat algoritması (outline) yoktur — section içinde H1 yeniden başlatılmaz.
- Google Search Central › Title links: Google başlık bağlantısını <title>, H1 ve öne çıkan başlıklardan üretebilir; birden çok büyük
  başlık varsa ilkini kullanabilir — ana başlık açık ve tek olmalı. Birden çok H1 Google için tek başına hata değildir (SEO Denetimi
  kontrolü de böyle sayar).
- WCAG 2.2: 1.3.1 Bilgi ve İlişkiler (A), 2.4.6 Başlıklar ve Etiketler (AA)."""


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


A_SEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru'
A_TSEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani'
A_DEV = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/uygulama-gelistirme-uzmani'

ALL = ['single_h1', 'no_skip', 'semantic_not_style', 'no_chrome_headings', 'component_level', 'cms_h1', 'editor_levels',
       'descriptive', 'panel_headings', 'auto_check']
CORE = ['single_h1', 'no_skip', 'semantic_not_style', 'no_chrome_headings', 'cms_h1', 'descriptive', 'auto_check']
BASIC = ['single_h1', 'no_skip', 'semantic_not_style']

FIELDS_INTO = [
    {'id': 'heading_rules', 'section': 'seo', 'after': 'seo_level', 'type': 'multiselect',
     'label': 'Başlık Etiketi (H1–H6) Kuralları', 'en': 'Heading Tag (H1–H6) Rules',
     'agents': [A_TSEO, A_SEO, A_DEV],
     'explanation': "Sayfalardaki başlık etiketlerinin (H1–H6) nasıl kullanılacağı. Başlıklar arama motorlarına ve ekran okuyucu kullananlara "
                    "sayfanın ana konusunu ve bölümlerini anlatır; Google sayfanın arama sonucundaki başlığını üretirken ana başlığa da bakar. "
                    "Yazı boyutu ve görünüm başlık seviyesinden bağımsız olarak CSS ile ayarlanır.",
     'scenario': "Herkese açık sayfası olan her projede; özellikle birden çok editörün içerik girdiği, hazır bileşen ya da tema kullanılan sitelerde.",
     'example': "Hizmet sayfasında tek H1 “Kurumsal Web Tasarımı”, altında H2 “Süreç”, “Fiyatlandırma”, “Sık sorulan sorular”; logo ve "
                "alt bilgideki “Kurumsal” yazısı başlık etiketi değil.",
     'rule': "Başlık etiketleri (H1–H6) şu kurallarla kullanılır: {labels}. Başlık seviyesi içeriğin yapısını gösterir, görünüm CSS "
             "sınıflarıyla verilir; kurallar Tipografi Kuralları'ndaki başlık ölçeğiyle ve SEO Standardı'ndaki başlık uzunluğu ve odak "
             "anahtar kelime kurallarıyla birlikte uygulanır.",
     'recommend': {'field': 'seo_level', 'map': {'Advanced': ALL, 'Standard': CORE, 'Basic': BASIC}},
     'options': [
         o('single_h1', 'Her sayfada tek ve görünür H1', "Her sayfada sayfanın ana konusunu anlatan tek bir H1 bulunur ve ekranda görünür.",
           "Bütün herkese açık sayfalar.", "Blog yazısında H1 = yazının başlığı; site adı H1 değil.",
           "Her herkese açık sayfa şablonunda tek bir görünür H1 bulunur ve sayfanın ana konusunu anlatır (ürün, hizmet, yazı ya da ilan adı); "
           "H1 gizlenmez, görsel içine gömülmez, meta başlıkla aynı konuyu anlatır ama birebir kopyası olmak zorunda değildir. HTML birden çok "
           "H1'e izin verse de tek H1 en iyi uygulamadır (MDN)."),
         o('no_skip', 'Seviye atlanmaz (H2 → H3 → H4)', "Alt başlıklar bir önceki seviyenin hemen altından devam eder; H2'den doğrudan H4'e geçilmez.",
           "İçerik yoğun sayfalar, blog ve rehberler.", "“Süreç” (H2) altında “Keşif” ve “Tasarım” H3; ardından yeni bölüm “Fiyatlar” yine H2.",
           "Başlıklar seviye atlamadan iç içe kurulur (H2'den H4'e geçilmez); bir alt bölüm kapanırken üst seviyeye dönmek serbesttir "
           "(H4'ten sonra yeni bölüm H2 olabilir). section / article içinde H1 yeniden başlatılmaz — HTML'de belge anahat algoritması yoktur."),
         o('semantic_not_style', 'Başlık etiketi görünüm için kullanılmaz', "Bir metni büyük ya da kalın göstermek için başlık etiketi kullanılmaz; "
           "başlık görünümündeki her metin de başlık etiketi olmak zorunda değildir.",
           "Tasarımda çok sayıda büyük yazı, slogan ve vurgu kutusu varsa.", "Hero'daki “%30 indirim” vurgusu <p class=\"text-display\">, H2 değil.",
           "Görünüm ile seviye ayrılır: başlık stilleri .h1–.h6 / .text-display gibi sınıflarla verilir, etiket seviyesi yalnız içerik "
           "yapısına göre seçilir; slogan, rakam, fiyat ve vurgu metinleri başlık etiketiyle işaretlenmez, boş başlık etiketi bırakılmaz."),
         o('no_chrome_headings', 'Logo, menü ve alt bilgide başlık etiketi yok', "Site genelindeki sabit alanlarda (üst bilgi, menü, alt bilgi, "
           "çerez çubuğu) H etiketleri sayfanın içerik başlıklarıyla karışmaz.",
           "Hazır tema ya da şablon kullanılan sitelerde; temalar logoyu çoğu zaman H1 yapar.", "Alt bilgideki “Hızlı Bağlantılar” bir <p> ya da "
           "aria-labelledby ile bağlanmış görünmez etiket; logo <a><img alt=\"Marka\"></a>.",
           "Logo ve site adı başlık etiketi değildir; menü, alt bilgi, çerez çubuğu ve kenar çubuğu başlıkları H1 olamaz — gerekirse bütün "
           "sayfalarda aynı seviyede (W3C: sabit bölgelerde seviye içerik alanına göre değişmez) ve içerik başlıklarından sonra gelecek biçimde "
           "kullanılır ya da nav / footer'a aria-label verilir."),
         o('component_level', 'Bileşen başlıklarının seviyesi parametreyle', "Kart, sekme, SSS ve özellik kutusu gibi tekrar kullanılan bileşenlerin "
           "başlık seviyesi sabit yazılmaz; bileşenin konduğu yere göre seçilir.",
           "Bileşen kütüphanesi (React, Vue, Blade bileşenleri) kullanılan projeler.", "<Card headingLevel={3}> — aynı kart ana sayfada H3, "
           "kategori sayfasında H2.",
           "Tekrar kullanılan bileşenler başlık seviyesini parametre olarak alır (ör. headingLevel / as=\"h3\"); varsayılan seviye bileşenin "
           "en sık kullanıldığı yere göre belgelenir, sayfada üst başlığın bir altından devam eder."),
         o('cms_h1', "CMS'te H1 başlık alanından otomatik", "Editör içerik gövdesine H1 ekleyemez; sayfanın H1'i içerik kaydının başlık alanından "
           "şablon tarafından üretilir.",
           "İçerik yönetim paneli (CMS) olan sitelerde.", "Blog editörünün başlık açılır listesinde yalnız “Başlık 2, 3, 4” var.",
           "Sayfa H1'i içerik kaydının başlık alanından şablonda üretilir; zengin metin düzenleyicide H1 seçeneği kapatılır, gövdeye "
           "yapıştırılan H1 kaydedilirken H2'ye çevrilir. CMS Yok seçildiyse kural statik şablonlarda aynı biçimde uygulanır."),
         o('editor_levels', 'Editörde yalnız H2–H4', "İçerik gövdesinde H5 ve H6 kullanılmaz; uzun içerik daha derin başlık yerine bölünür ya da liste olur.",
           "Çok editörlü blog, haber ve rehber siteleri.", "Rehberde en derin başlık H4; daha fazla ayrıntı numaralı listeyle anlatılıyor.",
           "Zengin metin düzenleyicide yalnız H2, H3 ve H4 sunulur; daha derin yapı gerekiyorsa içerik ayrı sayfaya bölünür ya da liste ve "
           "tabloyla anlatılır. Blog İçindekiler listesi H2 başlıklarından üretilir."),
         o('descriptive', 'Başlıklar açıklayıcı ve tekil', "Her başlık altındaki bölümü tek başına okununca anlatır; aynı sayfada aynı başlık tekrar etmez.",
           "Ekran okuyucuyla başlıktan başlığa atlayan kullanıcılar ve öne çıkan snippet hedeflenen içerikler.", "“Detaylar” yerine “Paket "
           "içeriği ve teslim süresi”.",
           "Başlıklar bölümün konusunu açıkça anlatır (WCAG 2.4.6); “Detaylar”, “Devamı”, “Bölüm 1” gibi genel başlıklar ve aynı sayfada "
           "birebir tekrar eden başlıklar kullanılmaz; anahtar kelime doğal geçer, doldurulmaz. Soru biçimindeki başlığın hemen altında "
           "kısa ve doğrudan bir cevap paragrafı bulunur."),
         o('panel_headings', 'Panel sayfalarında da başlık düzeni', "Yönetim ve kullanıcı panellerinde her ekranın bir H1'i ve bölüm başlıkları vardır; "
           "SEO değil erişilebilirlik içindir.",
           "Paneli olan projeler (Panel & Portal Mimarisi).", "“Siparişlerim” ekranında H1 “Siparişlerim”, filtre ve liste bölümleri H2.",
           "Panel ve portal ekranları da tek H1 (ekran adı) ve bölüm başlıklarıyla kurulur; modal pencerede başlık aria-labelledby ile "
           "bağlanır, sekme ve akordeon başlıkları seviye atlamaz."),
         o('auto_check', 'Yayın öncesi otomatik başlık denetimi', "Testlerde ve yayın öncesinde başlık yapısı otomatik denetlenir.",
           "CI / CD hattı ya da yayın öncesi kalite kapısı olan projeler.", "Pull request'te “heading-order” uyarısı çıktı, H4 H3'e çevrildi.",
           "Otomatik testlerde (axe-core: page-has-heading-one, heading-order, empty-heading kuralları; Lighthouse erişilebilirlik) her sayfa "
           "şablonu denetlenir; H1 yokluğu ve boş başlık yayını engeller, seviye atlama uyarıdır. CMS yayın öncesi SEO kontrol listesinde "
           "de H1 ve başlık sırası denetlenir."),
         o('none', 'Ayrı başlık kuralı uygulanmayacak', "Başlık etiketleri için bu bölümde ayrı kural konmaz; yalnız SEO Standardı'ndaki tek H1 kuralı geçerlidir.",
           "Tek sayfalık geçici kampanya ya da yalnız panelden oluşan, aramada görünmeyecek projeler.", "Kampanya sayfasında tek H1 var, başka kural yok.",
           "Başlık etiketleri için ek kural uygulanmaz; SEO Standardı kararındaki tek H1 kuralı dışında başlık yapısı geliştiricinin "
           "takdirindedir.", exclusive=True),
     ]},
]

GUIDE_ADD = {'seo': [
    {'title': 'W3C WAI – Headings (Page Structure Tutorial)', 'url': 'https://www.w3.org/WAI/tutorials/page-structure/headings/',
     'note': 'Başlık seviyelerinin iç içe kurulması, seviye atlamamak ve sabit bölgelerde (kenar çubuğu, alt bilgi) başlık kullanımı.'},
    {'title': 'MDN – <h1>–<h6>: The HTML Section Heading elements', 'url': 'https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/Heading_Elements',
     'note': 'Tek H1 önerisi, seviye atlamama, başlığı yazı boyutu için kullanmama; belge anahat algoritmasının olmadığı.'},
    {'title': 'WCAG 2.2 – Understanding 2.4.6 Headings and Labels', 'url': 'https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels.html',
     'note': 'Başlıkların konuyu ya da amacı açıkça anlatması (AA).'},
    {'title': 'Google Search Central – Title links', 'url': 'https://developers.google.com/search/docs/appearance/title-link',
     'note': 'Google arama sonucundaki başlığı <title> ile birlikte H1 ve öne çıkan başlıklardan üretebilir; ana başlık açık ve tek olmalı.'},
]}

PART = {'fields_into': FIELDS_INTO, 'guide_add': GUIDE_ADD}
