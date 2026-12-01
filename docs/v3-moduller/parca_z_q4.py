# -*- coding: utf-8 -*-
"""G4 + G12 (2026-12-01, Cortex Geliştirme Talimatı §2): proje düzeyinde sayfa türü listesi ve tasarım referansları.
Davranış v26-p1.js'nin dokuzuncu bloğunda (G4_CORE): seçili seçeneğe sayfa türü kapsamı, yoğunluk / ritim / tema için sayfa türüne göre
istisna değer (state.optScope, state.pageExc — alan dışı anahtarlar, JSON'da Proje Kararları parçası), kural cümleleri; G12 referans
satırlarından yönetim paneli şablonu (B11) ve ücretli şablon kopyalama yasağı cümlesi.
Dokümandan farklar: B11 admin_template ayrı karar değil — Tasarım Referansları'nda "Kullanım" sütunu "Yönetim paneli şablonu" olan satır
CMS Yaklaşımı (Özel CMS / Admin Panel) kuralına yazılır; G4'te page_layout_approach için kapsam eklenmedi (sayfa bazlı düzen zaten
Sayfa Tasarım Stili'ndeki sayfa tablosunda: state.layout_pages); notlardaki "Sayfa eşleştirmesi" paragrafları otomatik taşınmaz."""

A_UI = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/uygulama-gelistirme-uzmani'
SEL = lambda L: [{'value': v, 'label': l} for v, l in L]

FIELDS_INTO = [
    {'id': 'page_types', 'section': 'project', 'after': 'sector_notes', 'type': 'records', 'label': 'Sayfa Türleri', 'en': 'Page Types', 'addLabel': 'Sayfa türü ekle',
     'agents': [A_UI],
     'explanation': "Projedeki sayfa türlerinin listesi (ana sayfa, listeleme, detay, panel, e-posta …). Tasarım kararlarında bir seçeneğin yalnız bazı sayfalarda kullanılacağını ya da sayfa türüne göre farklı değer alacağını bu listeden seçersiniz. Liste boşsa varsayılan 10 sayfa türü kullanılır.",
     'scenario': "Sayfa türleri tasarım ya da düzen bakımından birbirinden ayrışıyorsa.", 'example': "Ana sayfa, Tanıtım, Listeleme / arama, İlan detayı, Üye paneli, Yönetim paneli, E-posta.",
     'rule': "Projenin sayfa türleri: {rows}.",
     'columns': [
         {'id': 'name', 'label': 'Sayfa türü', 'type': 'text', 'placeholder': 'ör. İlan detayı'},
         {'id': 'kind', 'label': 'Alan', 'type': 'select', 'options': SEL([('public', 'Herkese açık site'), ('panel', 'Panel'), ('email', 'E-posta'), ('other', 'Diğer')])},
     ]},
    {'id': 'design_references', 'section': 'design_style', 'after': 'design_style_constraints', 'type': 'records', 'label': 'Tasarım Referansları', 'en': 'Design References',
     'addLabel': 'Referans ekle', 'layout': 'cards', 'summaryCols': ['use', 'license'], 'agents': [A_UI],
     'explanation': "Örnek alınacak şablon ve siteler: adresi, kaynak kodu, lisansı, hangi sayfa türlerinde kullanılacağı ve kopyalanmayacak öğeler. Ücretli şablonlarda kod, logo ve görsel kopyalanmaz; görsel dil kendi kodumuzla kurulur.",
     'scenario': "Tasarım ya da yönetim paneli için referans şablon varsa.", 'example': "Admincn — https://… — Yönetim paneli şablonu — MIT — Yönetim paneli — logo ve demo verisi kopyalanmaz.",
     'rule': "Tasarım referansları: {rows}.",
     'columns': [
         {'id': 'name', 'label': 'Ad', 'type': 'text', 'placeholder': 'ör. Promptly'},
         {'id': 'url', 'label': 'Adres', 'type': 'url'},
         {'id': 'source', 'label': 'Kaynak kod adresi', 'type': 'url'},
         {'id': 'use', 'label': 'Kullanım', 'type': 'select', 'options': SEL([('style', 'Görsel dil'), ('layout', 'Sayfa düzeni'), ('admin_template', 'Yönetim paneli şablonu'), ('components', 'Bileşen kütüphanesi'), ('other', 'Diğer')])},
         {'id': 'license', 'label': 'Lisans', 'type': 'select', 'options': SEL([('open', 'Açık kaynak (MIT vb.)'), ('paid', 'Ücretli / ticari'), ('own', 'Kendimize ait'), ('inspiration', 'Yalnız ilham (kod kullanılmaz)'), ('unknown', 'Bilinmiyor')])},
         {'id': 'pages', 'label': 'Kullanılacağı sayfa türleri', 'type': 'text', 'placeholder': 'ör. Ana sayfa, Tanıtım'},
         {'id': 'avoid', 'label': 'Kopyalanmayacak öğeler', 'type': 'text', 'placeholder': 'ör. logo, görseller, metinler'},
     ]},
]

PART = {'fields_into': FIELDS_INTO}
