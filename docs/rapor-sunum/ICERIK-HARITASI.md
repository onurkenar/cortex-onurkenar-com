# Rapor & Sunum Modülü — Tam İçerik Haritası

> Üretildi: `python3 -I docs/rapor-sunum/harita_uret.py` (elle düzenleme; betiği değiştir ve yeniden çalıştır). Kaynak: `web-proje-gelistirme.html` DATA. Tasarım ve açık kararlar: [README.md](README.md).

Cortex: **290 bölüm, 1527 karar.** Haritada 14 belge, 288 slayt tanımı (tekrarlananlar hariç tahmini **327** slayt).

**Kapsama:** 1527 / 1527 karar en az bir slayta bağlı; açıkta kalan karar yok. Karar içermeyen kayıt / görünüm bölümleri (3): `au_findings`, `ip_calendar`, `mk_planfile`.

Okuma: her slaytta **Kararlar** = slaytı besleyen Cortex kararları (bölüm › karar etiketleri; kimlikler JSON’da). *Atıf* = bölüme yalnız değinilir, kararları başka slaytta listelenir. **Veri** = bağlı araçlardan gelen dönem verisi. Gizli (showIf koşulu sağlanmayan) ya da boş kararlar slayta girmez; boşlar “karar bekliyor” listesine düşer. Her kararın slayttaki metni: seçilen değer + “ne zaman doğru seçim” (`scenario`) + “nasıl görünür” (`example`).

## Belgeler

| # | Belge | Okuyucu | Sıklık | Slayt tanımı | Tahmini slayt | Bağlı karar |
|---|---|---|---|---|---|---|
| 1 | [Web Projesi Sunumu (kapsam ve teklif)](#1-web) | Müşteri, yönetim, geliştirme ekibi | Proje başında; kapsam değişince yeni sürüm | 58 | 70 | 510 |
| 2 | [Marka Sunumu](#2-marka) | Müşteri adayı, iş ortağı, basın, yeni çalışan | Değişiklik olunca (marka, ürün, referans, sertifika) + yılda bir gözden geçirme | 17 | 20 | 82 |
| 3 | [Marka ve Kreatif Kılavuzu](#3-kreatif) | Tasarımcı, ajans, içerik ekibi | Kimlik değişince; yılda bir | 15 | 15 | 79 |
| 4 | [Ürün ve Hizmet Tanıtımı](#4-urun) | Müşteri adayı, satış ekibi | Ürün / fiyat / referans değişince | 9 | 9 | 27 |
| 5 | [Dijital Pazarlama Sunumu](#5-dijital) | Yönetim (onay), müşteri (teklif), ekip (brief) | Yılda bir + büyük değişiklikte | 39 | 50 | 304 |
| 6 | [SEO ve Görünürlük Sunumu](#6-seo) | Yönetim, pazarlama, geliştirme ekibi | Çeyreklik (durum) + denetim sonrası | 25 | 25 | 131 |
| 7 | [İçerik Stratejisi Sunumu](#7-icerik) | İçerik ekibi, ajans, yönetim | Dönem başında (çeyreklik / yıllık) | 13 | 13 | 63 |
| 8 | [Satış Stratejisi ve Satış Kanalları](#8-satis) | Satış ekibi, yönetim | Yılda bir + kanal eklenince | 27 | 38 | 254 |
| 9 | [Rekabet ve Rakip Analizi](#9-rakip) | Yönetim, pazarlama, satış | Rakip Analizi’ndeki güncelleme sıklığı kararına göre (çeyreklik önerilir); aylık rapora 1–2 sayfalık bülten | 14 | 14 | 33 |
| 10 | [Google, Meta ve Ölçüm Kurulum Raporu](#10-kurulum) | Pazarlama ve geliştirme ekibi, ajans | Kurulumda + değişiklikte | 14 | 14 | 60 |
| 11 | [Pazarlama ve Satış Aktivite Planı](#11-aktivite) | Ekip, yönetim | Kısa vade her ay, orta vade çeyreklik, uzun vade yıllık | 10 | 12 | 76 |
| 12 | [Aylık Faaliyet Raporu](#12-aylik) | Yönetim, ekip | Her ay; bir önceki takvim ayını raporlar (veri kesim + teslim günü kararıyla) | 26 | 26 | 70 |
| 13 | [Ürün Performans Raporu](#13-urunperf) | Yönetim, pazarlama, satış | Her ay (aylık raporla aynı veri kaydı) | 9 | 9 | 4 |
| 14 | [Yatırımcı Sunumu](#14-yatirimci) | Yatırımcı | Gerektiğinde; yatırım sonrası aylık / çeyreklik bilgilendirme notu | 12 | 12 | 17 |

## Ortak: Kurumsal Kimlik Paketi

Bütün belgeler Cortex’teki kurumsal kimlik kararlarıyla biçimlenir; her belgenin promptuna aşağıdaki **KİMLİK** bloğu girer. Dışa dönük belgelerde **zorunlu** (kimlik eksikse belge üretilmez, hazırlık panelinde eksik karar olarak görünür); iç belgelerde **uygulanır** (eksikse nötr yedek görünüm + kapakta “kurumsal kimlik eksik” uyarısı).

- **Renk kodları (HEX):** Ana Marka Rengi (`brand_color_primary`), İkincil Renk (`brand_color_secondary`), Vurgu (CTA) Rengi (`brand_color_accent`), Koyu Renk (Metin, Alt Bilgi, Koyu Zemin) (`brand_color_dark`), Açık Renk (Zemin, Kart, Blok Alan) (`brand_color_light`), Nötr Gri (Çizgi, Pasif Alan) (`brand_color_neutral`), Başarı Rengi (`brand_color_success`), Uyarı Rengi (`brand_color_warning`), Hata Rengi (`brand_color_error`), Bilgi Rengi (`brand_color_info`)
- **Palet, ton skalası ve baskı renkleri:** Renk Paleti (`oc_palette`), Renk Ton Skalası (`brand_palette_scale`), Nötr Renk Karakteri (Metin, Zemin, Kenarlık) (`brand_neutral`), Durum Renkleri (Başarı, Uyarı, Hata, Bilgi) (`brand_status_colors`), Baskı Renk Kodları (CMYK) (`oc_color_print`)
- **Fontlar ve tipografi:** Başlık Fontu (`brand_font_heading`), Metin Fontu (`brand_font_body`), Ofis Belgelerinde Yedek Font (`oc_font_office`), Font Karakteri (`brand_font_style`), Font Kaynağı ve Yükleme (`brand_font_source`), Tipografi Ölçeği (`brand_type_scale`), Tipografi Kuralları (`brand_type_rules`), Kiril Yazı Tipi (`font_cyrillic`), Arapça Yazı Tipi (`font_arabic`)
- **Logo:** Logo Dosyası Adresi (`oc_logo`), Logo Dosyaları (Varyasyon Başına) (`oc_logo_files`), Marka Varlıkları Klasörü (`oc_assets_url`), Logo Varyasyonları (`brand_logo_variants`), Logo Kullanım Kuralları (`brand_logo_rules`), Logo Ölçü Değerleri (`brand_logo_specs`), Kreatiflerde Logo Boyutu (`kt_logo_scale`)
- **Biçim öğeleri:** Köşe Yuvarlaklığı (`brand_radius`), Boşluk Sistemi (`brand_spacing`), Gölge ve Derinlik (`brand_shadow`), Kart Kenarlık Kalınlığı (`brand_border_width`), İkon Stili (`brand_icons`)
- **Kreatif kurallar:** Kreatiflerde Renk Oranı (`kt_color_ratio`), Zemin Seçenekleri (`kt_backgrounds`), Fotoğraf Üzerinde Yazı (`kt_text_on_image`), Kreatif Tipografi Kuralları (`kt_type_rules`), Kreatif Izgara Sistemi (`kt_grid`), Görsel Hiyerarşi Kuralları (`kt_hierarchy`), Görsel Üzerinde Metin Miktarı (`kt_text_amount`), Marka Grafik Öğeleri (`kt_devices`), İllüstrasyon Stili (`kt_illustration`), Kreatiflerde İkon Kullanımı (`kt_icons`), İnfografik ve Veri Görselleştirme (`kt_dataviz`)
- **Sunum standardı:** Slayt Oranı (`mk_deck_ratio`), Sunum Teslim Çıktıları (`mk_deck_outputs`), Konuşmacı Notları (`mk_deck_notes`)
- **Dil ve ses:** Marka Ses Tonu (`brand_tone`), Hitap Şekli (`brand_address`), Okunuş ve Kısaltma Listesi (`oc_pronounce`)

| Öğe | Kullanılacak kimlik değeri |
|---|---|
| Kapak, bölüm ayracı zemini | Ana renk (ya da Koyu renk); üstündeki metin Açık renk |
| İçerik slaytı zemini | Açık renk; kart / blok zemini Açık rengin bir tonu |
| Başlık ve gövde metni | Koyu renk; ikincil metin Nötr grinin koyu tonu |
| Önemli sayı, eylem çağrısı, vurgu | Vurgu (CTA) rengi |
| Grafik serileri | Sırasıyla Ana, İkincil, Vurgu, sonra palet tonları; aynı metrik bütün belgelerde aynı renk |
| Durum etiketleri (raporlar) | Başarı = hedefte / olumlu, Uyarı = dikkat / hedefe yakın, Hata = risk / hedefin altında, Bilgi = not; renk yanında her zaman yazı |
| Çizgi, ayırıcı, pasif öğe | Nötr gri |
| Baskı / basılı PDF | Baskı Renk Kodları (CMYK) |

Promptlardaki kimlik bloğu (süslü parantezler Cortex değerleriyle dolar):

```text
KURUMSAL KİMLİK — Cortex’ten (Ortak Bilgiler › Marka Görünümü, Kurumsal Kimlik, Kreatif Tasarım). Bu değerlerin dışında renk ya da font kullanma.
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
  Bir kimlik değeri boşsa yerine [KİMLİK EKSİK: <karar adı>] yaz; {kimlik_duzeyi}
```

`{kimlik_duzeyi}` zorunlu belgelerde: “Ana renk, başlık fontu, metin fontu ya da logo boşsa belgeyi üretme; eksikleri listele.” Diğerlerinde: “Eksik değer için nötr yedek kullan ve kapağa ‘kurumsal kimlik eksik’ notu koy.”

## 1. Web Projesi Sunumu (kapsam ve teklif) <a id="1-web"></a>

- **Okuyucu:** Müşteri, yönetim, geliştirme ekibi · **Sıklık:** Proje başında; kapsam değişince yeni sürüm · **Gizlilik:** Müşteri / iç kullanım · **Kurumsal kimlik:** [zorunlu](#ortak-kurumsal-kimlik-paketi)

**1.1 Kapak**
- Amaç: Proje adı, müşteri, tarih, sürüm ve gizlilik notu.
- Atıf: Proje Özü (`project_brief`), Kimlik & Kurum (`oc_identity`)

**1.2 Proje özü**
- Amaç: Projenin tanımı, nedeni, çözeceği problemler, hedefler, başarı ölçütleri, tür, sektör, iş modeli ve hizmet coğrafyası.
- Kararlar — **Proje Özü** (`project_brief`, 10): Proje Tanımı, Projenin Nedeni, Çözülecek Problemler, Proje Hedefleri, Başarı Ölçütleri, Proje Türü, Ek Modüller, Sektör, İş Modeli, Hizmet Coğrafyası

**1.3 Proje tanımı ve ortam**
- Amaç: Proje adı, modül profili, ortamlar, faaliyet alanı, sektöre özel düzenlemeler, işletme büyüklüğü, sayfa türleri.
- Kararlar — **Proje** (`project`, 8): Proje Adı, Modül Profili, Ortamlar, Faaliyet Alanı, Sektöre Özel Düzenlemeler, İşletmenizin Büyüklüğü, Sektöre Özgü Notlar, Sayfa Türleri

**1.4 Proje geneli kurallar**
- Amaç: Bütün işlerde geçerli bağlayıcı kurallar ve çelişki çözüm yöntemi.
- Kararlar — **Proje Geneli Kurallar** (`global_rules`, 10): SMS Kullanımı, Tek Kullanımlık Kod Kanalı, Veri Dışa Aktarma, Dışa Aktarma İstisnaları, Kiracılar (Şirketler) Arası Yalıtım, Yalıtım Katmanları, T.C. Kimlik Numarası, Ticari İleti ve Pazarlama İzinleri, Ekip Aşaması, Tek Kişilik Dönemde Yerine Geçen Kontroller

**1.5 Kapsam bir bakışta**
- Amaç: Seçilen modüller, paneller, entegrasyonlar ve dış hizmetlerin tek sayfalık haritası.
- Atıf: E-Ticaret, Rezervasyon ve Eğitim Modülleri (`biz_core`), Panel & Portal Mimarisi (`panels`), CMS Yönetim Paneli (`cms`), Hizmet ve Veri İşleyen Kaydı (`service_registry`)

#### — Tasarım ve arayüz —

**1.6 Kurumsal Kimlik** · ≈3 slayt
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”). 31 karar: 3 slayta bölünür.
- Kararlar — **Kurumsal Kimlik** (`brand`, 31): Kurumsal Kimlik Durumu, Kılavuz Bağlantısı ve Kimlik Notları, Logo Varyasyonları, Logo Kullanım Kuralları, Logo Ölçü Değerleri, Nötr Renk Karakteri (Metin, Zemin, Kenarlık), Durum Renkleri (Başarı, Uyarı, Hata, Bilgi), Renk Ton Skalası, Font Karakteri, Font Kaynağı ve Yükleme, Tipografi Ölçeği, Gövde Metni Boyutu ve Satır Aralığı, Tipografi Kuralları, Kiril Yazı Tipi, Arapça Yazı Tipi, Yazı Boyutu Birimi, Tasarım Tipografi Tablosu, Köşe Yuvarlaklığı, Boşluk Sistemi, Gölge ve Derinlik, Kart Kenarlık Kalınlığı, İkon Stili, İkon Çizgi Kalınlığı, İkon Boyut Ölçeği, Özel İkon Boyutları, İkon Rengi, Özel İkon Rengi, İkon Renk Kuralları, Görsel ve Fotoğraf Dili, Kimlik Teslim Dosyaları, Tasarım Token'ları Zorunlu

**1.7 Sayfa Tasarım Stili**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Sayfa Tasarım Stili** (`design_style`, 10): Ana Sayfa / Site Tasarım Stili, Sayfa Düzeni / Layout Yaklaşımı, Destekleyici Layout Yaklaşımları, Destekleyici Tasarım Yaklaşımları, Yüzey / Derinlik Efekti, Medya Sunum Yaklaşımı, Tema ve Etkileşim Yaklaşımı, Tasarım Güvenlik / Kullanılabilirlik Kuralları, Tasarım Referansları, Tasarım Sistemi

**1.8 Tasarım Parametreleri**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Tasarım Parametreleri** (`design_params`, 10): Görsel Yoğunluk, Izgara Sistemi, Kart ve Panel Yüzey Karakteri, Görsel İşleme, İçerik Hizalaması, Açılış (Hero) Kompozisyonu, Bölüm Ritmi, Kapsayıcı Genişliği, Etkileşim Yoğunluğu, Gezinme Kalıbı

**1.9 Tema, Hareket & Tasarım**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Tema, Hareket & Tasarım** (`design_approach`, 9): Renk / Yüzey Teması, Koyu Mod Zamanı, Responsive Tasarım Stratejisi, Hareket & Etkileşim Teknikleri, İleri Görsel / 3D Teknolojileri, Dönüşüm Odaklı Tasarım, F / Z Okuma Deseni, Erişilebilir / Kapsayıcı Tasarım, Sürdürülebilir Web Tasarımı

**1.10 Site İçerik Standartları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Site İçerik Standartları** (`public`, 8): Marka Değerlerinin Kaynağı, Marka Yönetimi Denetimleri, Marka Yönetiminin Paneldeki Yeri, Kurumların Özelleştirebileceği Marka Öğeleri, FAQ Standardı, Hizmet Sayfalarında Sosyal Kanıt, Pop-up ve Duyuru Şeridi Politikası, Pop-up ve Şerit Kuralları

**1.11 Erişilebilirlik**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Erişilebilirlik** (`accessibility`, 6): WCAG Seviyesi, Klavye & Odak Yönetimi, İçerik ve Medya Erişilebilirliği, Etkileşim, Form ve Hareket Erişilebilirliği, Erişilebilirlik Testi, Erişilebilirlik Beyanı ve Geri Bildirim

#### — İçerik ve yönetim —

**1.12 CMS Yönetim Paneli**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **CMS Yönetim Paneli** (`cms`, 10): CMS Yaklaşımı, SEO Eklentisi, CMS Modülleri, İçerik Modeli ve URL Kuralları, Ayrılmış Adlar, Sürümleme, Zamanlama ve Yayın Takibi, Önizleme Bağlantısının Süresi, Form Oluşturucu ve Form Standardı, Form Gönderimlerinin Saklanması, Genel Arama / Komut Merkezi

**1.13 Medya**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Medya** (`media`, 1): Görsel Formatı

**1.14 Çok Dillilik**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Çok Dillilik** (`i18n`, 10): Dil Yapısı, Yerelleştirme Kuralları, hreflang Yöntemi, hreflang Kuralları, hreflang Kodları, Varsayılan Dilin Adresi, Panellerde Dil Seçimi, Çeviri Yayın Politikası, Sağdan Sola (RTL) Destek, Alt Alan Adlarında Dil

#### — İş modülleri (yalnız seçili modüller) —

**1.15 E-Ticaret, Rezervasyon ve Eğitim Modülleri**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **E-Ticaret, Rezervasyon ve Eğitim Modülleri** (`biz_core`, 7): E-Ticaret Modülü, Satılacak Ürün Türleri, Rezervasyon / Randevu Modülü, Rezervasyonda Ödeme, Eğitim (LMS) Modülü, Eğitim Özellikleri, ETBİS Kaydı ve Bildirimleri

**1.16 Pazar Yeri (Çok Satıcılı) Modülü** · ≈2 slayt
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Pazar Yeri (Çok Satıcılı) Modülü** (`biz_marketplace`, 14): Pazar Yeri Modeli, Satıcı Başvurusu ve Doğrulaması, Komisyon ve Ücret Modeli, Ödemenin Satıcılara Dağıtılması, Hak Ediş, Kesinti ve Mutabakat, Fatura Sorumluluğu, Ürün, İlan ve İçerik Denetimi, Kargo ve İade Sorumluluğu, Uyuşmazlık, İletişim ve Satıcı Performansı, Ürün ve Satıcı Değerlendirmeleri, Aracı Hizmet Sağlayıcı Yükümlülükleri, Hizmet Kategorileri, Hizmetin İfası, Yinelenen Ödemeyi Kim Alır

**1.17 İlan Portalı ve EİDS Doğrulaması**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **İlan Portalı ve EİDS Doğrulaması** (`biz_listings`, 10): İlan Kategorileri, EİDS Kimlik ve Yetki Doğrulaması, EİDS Doğrulaması Olumsuz ya da Erişilemezse, EİDS Entegrasyon Yöntemi, Emlak ve Taşıt İlanında Zorunlu Bilgiler ve Yayın Kuralları, Doğrulama Verisinin Korunması, EİDS Doğrulamasının Kapsamı, EİDS İstisna Türleri, Satılan / Kiralanan İlanın Yayından Kalkışı, Yayından Kaldırılan İlanın Adresi

**1.18 CRM ve Satış Süreci**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **CRM ve Satış Süreci** (`biz_crm`, 10): CRM — Ücretsiz Katman Özellikleri, CRM — Ücretli Katman Özellikleri, Lead Kaynakları, Toplu İçe Aktarma Kuralları, Satış Hunisi (Pipeline) Modeli, Lead Atama ve Dağıtım Kuralı, Lead Puanlama, Mükerrer ve Spam Kontrolü, Aktivite, Teklif ve Müşteri Zaman Çizelgesi, Dış CRM Senkronu, Senkron Yönü ve Çakışma Kuralı

**1.19 Destek Talebi ve Bilgi Bankası**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Destek Talebi ve Bilgi Bankası** (`biz_ticket`, 5): Talep Açma Kanalları, Kategori, Öncelik, Durum ve Yanıt Yapısı, SLA ve Üst Kademeye Aktarma (Eskalasyon), Talep Atama Kuralı, Bilgi Bankası, Portal ve Bağlantılar

**1.20 Anket, NPS ve Geri Bildirim**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Anket, NPS ve Geri Bildirim** (`biz_survey`, 5): Anket Türleri, Anket Dağıtım Kanalları, Tetikleyiciler ve Sıklık Sınırı, Düşük Puan ve Geri Bildirim Aksiyonları, Yanıtların Kimliği ve KVKK

**1.21 Abonelik, Paket ve Üyelik Planları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Abonelik, Paket ve Üyelik Planları** (`biz_subscription`, 6): Plan ve Hak Modeli, Deneme Süresi, Tahsilat, Başarısız Ödeme ve Faturalama, Plan Değişikliği, İptal ve Askıya Alma, Abonelik Sözleşmesi, Yenileme ve Bildirimler, Tekrarlayan Ödeme Sağlayıcısı

**1.22 Online Danışmanlık Satışı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Online Danışmanlık Satışı** (`biz_consulting`, 10): Danışmanlık Satış Modeli, Danışman ve Takvim Yönetimi, Görüntülü Görüşme Altyapısı, Görüntülü Görüşme Hesap Modeli, Elle Bağlantı Yedeği, Görüşme Kaydı, Davetli E-postasının Takvime Eklenmesi, İstenecek Google İzinleri, Ödeme Zamanı ve İptal / İade Kuralı, Hatırlatma, Görüşme Notu ve Kayıt

**1.23 E-Fatura ve E-Arşiv Entegrasyonu**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **E-Fatura ve E-Arşiv Entegrasyonu** (`biz_einvoice`, 12): Şirketin e-Belge Durumu, Düzenlenecek e-Belgeler, Entegrasyon Yöntemi, Entegratör Seçim ve Sözleşme Ölçütleri, Faturanın Düzenlenme Anı, Alıcı Bilgileri ve e-Fatura / e-Arşiv Yönlendirmesi, Fatura İçeriği ve Vergi Hesabı, e-Fatura Senaryosu, İptal, İade ve Düzeltme, Alıcıya İletim ve Müşteri Paneli, Güvenilirlik, Mutabakat ve Saklama, Muhasebe Aktarımı

**1.24 Kurum Sertifikaları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Kurum Sertifikaları** (`biz_certificates`, 5): Sertifikaların Sitede Gösterimi, Mevzuatın İstediği Belgelerin Gösterimi, Mevzuatın İstediği Belgeler, Geçerlilik Takibi ve Doğrulama, Sertifikanın Bağlandığı Varlıklar

**1.25 Bildirim Merkezi**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Bildirim Merkezi** (`biz_notify`, 9): Bildirim Kanalları, WhatsApp Erişim Yolu, WhatsApp Şablon Kategorileri, Bildirim Kategorileri ve İzin Kuralları, Kategori Başına Tercih ve Kanallar, İlan Olayı Bildirimleri, Gönderim Altyapısı (Kuyruk, Yeniden Deneme, Teslim Takibi), Tercih Merkezi ve Baskı Kontrolü, Şablon Yönetimi

**1.26 E-posta Aboneliği ve Toplu Gönderim**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **E-posta Aboneliği ve Toplu Gönderim** (`biz_mailing`, 5): E-posta Servis Sağlayıcısı (ESP), Abonelik, Onay ve İYS, Abonelikten Çıkış ve Gönderilmeyecekler Listesi, Alan Adı Kimlik Doğrulama ve Teslim Edilebilirlik, Toplu Gönderim Kontrolleri

**1.27 Sosyal Medya Paylaşım Modülü**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Sosyal Medya Paylaşım Modülü** (`biz_social`, 3): API ile Paylaşım Yapılacak Platformlar, Hesap Bağlantısı ve Belirteç Güvenliği, Gönderi Hazırlama, Onay ve Yayın

**1.28 Pazarlama Otomasyonu ve Müşteri Yolculukları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Pazarlama Otomasyonu ve Müşteri Yolculukları** (`biz_automation`, 6): Otomasyon Aracı, Tetikleyiciler, Otomatik Aksiyonlar, Webhook Yükü, İzin ve Baskı Korumaları, Deney ve Raporlama

#### — SEO, görünürlük ve ölçüm altyapısı —

**1.29 SEO altyapısı özeti**
- Amaç: Sitenin teknik SEO, yapısal veri, yerel SEO ve yapay zekâ araması için hazır gelecek altyapısı. Ayrıntı SEO ve Görünürlük Sunumu’nda.
- Atıf: Teknik SEO (`seo`), Yapısal Veri (Schema) (`schema`), Yerel SEO (`local`), AI Arama (GEO / AIO) (`geo`)

**1.30 Analitik ve ölçüm altyapısı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Analitik** (`analytics`, 5): Analitik Aracı, Ana Ölçüm Aracı, Panellerde Ölçüm, Kurumlara Sunulan İstatistik, Karşılaştırmada Asgari Kurum Sayısı

#### — Teknik mimari —

**1.31 Teknoloji Yığını**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Teknoloji Yığını** (`stack`, 11): Ön Yüz Framework'ü, CSS Yaklaşımı, Bileşen Kütüphanesi, Bileşen Temeli (shadcn/ui), Yardımcı Arayüz Kütüphaneleri, Tasarım Araçları, shadcn/studio Lisansı, Paket Yöneticisi, Kullanılmayacak Teknolojiler, Yapay Zekâ Sağlayıcısı, Yapay Zekâ Veri Kuralları

**1.32 Programlama dili, mimari ve kod standardı**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Programlama Dilleri** (`languages`, 4): Ön Yüz Dili, Arka Uç Dili, TypeScript Strict Modu, SQL Kullanım Politikası
- Kararlar — **Mimari & Kodlama Yaklaşımı** (`architecture`, 3): Uygulama Mimarisi, Kod Organizasyonu, Kodlama Prensipleri
- Kararlar — **Kod Stili & İsimlendirme** (`code_standards`, 3): İsimlendirme Standardı, Klasör Yapısı Kuralı, Kod Yorum Politikası

**1.33 Panel & Portal Mimarisi** · ≈2 slayt
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”). 23 karar: 2 slayta bölünür.
- Kararlar — **Panel & Portal Mimarisi** (`panels`, 23): Panel ve Portal Envanteri, Panel Adres (URL) Yaklaşımı, Müşteri Portalının Yeri, Kurumlara Alt Alan Adı, Alt Alan Adı Ad Alanı, Alt Alan Adı Değişince Yönlendirme, Kurumların Kendi Alan Adı, Kurum Alan Adı Altyapısı, Kurum Sayfasında Platform İbaresi, Ayrılan Danışmanın Sayfasının Saklanması, Panel Uygulama Topolojisi, Panel Dağıtım Topolojisi, Paneller Arası Kimlik Doğrulama, Organizasyon ve Kiracı Modeli, Veri İzolasyon Yöntemi, Panel Yetkilendirme Modeli, Rol Tablosu, İzin Düzeyleri, Kayıt Görünürlük Kapsamları, İlan Veren Türleri, Oturum ve Çerez Stratejisi, Panel API Erişim Modeli, Yönetim Panellerinde Zorunlu Önlemler

**1.34 İş Akışları ve Onay Mekanizmaları** · ≈2 slayt
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”). 17 karar: 2 slayta bölünür.
- Kararlar — **İş Akışları ve Onay Mekanizmaları** (`approvals`, 17): 4 Göz Onay Akışı, Onaya Tabi İşlemler, Onay Matrisi, Onay Seviyesi (4 Göz / 6 Göz / Çok Aşamalı), Birden Çok Onayın Sırası, Roller ve Görevler Ayrılığı (SoD), Acil Durum Erişimi (Break-Glass), Dinamik Onay Kuralları, Ek Durumlar, Onay Bildirimleri, Onay Bildirim Kanalları, Onay Süresi (SLA), Sürüm Kontrolü ve Yeniden Onay, Denetim Kaydı (Audit Log), Onay Yönetim Paneli ve Raporlar, Onay Arayüzü Bileşenleri, Onay Modülü Mimarisi

**1.35 Ön yüz, arka uç ve API**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Ön Yüz (Frontend) Mimarisi** (`frontend_arch`, 3): Rendering Stratejisi, Durum (State) Yönetimi, Arayüz Durum Standardı
- Kararlar — **Arka Uç (Backend) Mimarisi** (`backend_arch`, 2): Arka Uç Katmanları, Veri Doğrulama
- Kararlar — **API Standartları** (`api_standards`, 2): API Yaklaşımı, API Standartları

**1.36 Mobil Uygulama**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Mobil Uygulama** (`mobile_app`, 8): Mobil Uygulama Yaklaşımı, Mobil Uygulamanın Kullanıcıları, Mobil Uygulama Özellikleri, Mobil Uygulama Güvenliği, Kurum Adına Uygulama (Beyaz Etiket), Uygulama Bütünlüğü Doğrulaması, Mağaza Yayını ve Sürüm Yönetimi, Mobil Ölçüm ve Kullanıcı Yolculuğu

**1.37 Veritabanı** · ≈2 slayt
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Veritabanı** (`database`, 9): Veritabanı Türü, Veritabanı Sağlayıcı, ORM / Sorgu Katmanı, PostgreSQL Eklentileri ve Özellikleri, Veritabanı Bölgesi, Veritabanı Planı, Veritabanı Dalları, Veritabanı Erişim Kuralları, Bağlantı Havuzu
- Kararlar — **Veritabanı Mühendisliği** (`db_engineering`, 13): Birincil Anahtar / ID Stratejisi, Veri Modeli Standartları, Tablo Grupları ve Veri Dağılımı, Tablo Tasarım İlkeleri, Projeye Özel Tablolar, Tablo Listesi, Veritabanında Şifreleme, Şifrelenecek Veri Türleri, Şifreleme Anahtarı Yönetimi, Anahtar ve Erişim Uygulamaları, Anahtar Yönetim Hizmeti (KMS), Anahtarların Tutulduğu Bölge, Anahtarlar Ayrı Hesapta

**1.38 Hata Yönetimi, Loglama & Hata İzleme**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Hata Yönetimi, Loglama & Hata İzleme** (`error_logging`, 4): Hata Yönetimi, Loglama Standardı, Hata İzleme Aracı, Hata Verisinin Bölgesi

#### — Sunucu ve altyapı —

**1.39 Alan adı, DNS ve barındırma**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Alan Adı & DNS** (`domain`, 6): Esas Adres Biçimi (www), DNS Sağlayıcı, SSL / TLS, HSTS Süresi, HSTS Alt Alan Adlarını Kapsar, HSTS Ön Yükleme Listesi
- Kararlar — **Barındırma & Yayın** (`hosting`, 3): Yayın Platformu, Çalışma Ortamı (Runtime), Önizleme Yayını
- Kararlar — **Kimlik & Kurum** (`oc_identity`, 3): Ek Alan Adları, Test (Staging) Adresi, Kısa Bağlantı Alan Adı

**1.40 CDN, önbellek ve Cloudflare** · ≈2 slayt
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **CDN & Önbellek** (`cdn`, 11): CDN Kullanımı, CDN Sağlayıcı, CDN Üzerinden Sunulacak İçerik, Önbellek Kuralları, Önbellek Temizleme (Purge), CDN Katmanında Güvenlik, Açık (Üçüncü Taraf) CDN Kaynakları, CDN ve Kişisel Veri, CDN İzleme ve Doğrulama, Önbellek İsabet Oranı Hedefi, Kaynak Hatasında Bayat İçerik Süresi
- Kararlar — **Cloudflare** (`cloudflare`, 8): WAF, OWASP Kural Seti Paranoya Düzeyi, WAF Kurallarının Devreye Alınması, Next.js Çalıştırma Yolu (Cloudflare), Workers Planı, Alan Adı (Zone) Planı, Kullanılan Cloudflare Ürünleri, Worker Dağılımı

**1.41 E-posta Altyapısı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **E-posta Altyapısı** (`mail`, 11): İşlemsel E-posta, Gönderici Alan Adı, E-posta Gönderim Akışları, DMARC Geçişi, DMARC Rapor Adresi, Alt Alan Adı Politikası (sp), Var Olmayan Alt Alan Adı Politikası (np), DMARC Hizalama Modu, Alt Alan Adları ve Gönderim Yapmayan Alan Adları, Kurumların Gönderici Alan Adı, Kurum Gönderim Denetimleri

**1.42 Dosya & Depolama Mimarisi**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Dosya & Depolama Mimarisi** (`storage`, 7): Nesne Depolama, Dosya Yükleme Standardı, Dosya Boyutu Sınırları, İzin Verilen Dosya Türleri, Kullanıcılar SVG Yükleyebilir, Virüs Tarama Motoru, Karantina Akışı

**1.43 Ortamlar ve arka plan işleri**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Ortam & Yapılandırma** (`env_config`, 2): Ortam / Gizli Anahtar Standardı, Özellik Bayrağı Aracı
- Kararlar — **Arka Plan İşleri & Otomasyon** (`jobs`, 5): Arka Plan İşleri, Kuyruklar, Zamanlanmış Görevler, En Çok Deneme Sayısı, Deneme Aralıkları

**1.44 Üçüncü taraf hizmet ve veri işleyen kaydı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Hizmet ve Veri İşleyen Kaydı** (`service_registry`, 1): Üçüncü Taraf Hizmet Kaydı

#### — Güvenlik ve gizlilik —

**1.45 Üyelik & Giriş** · ≈3 slayt
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”). 29 karar: 3 slayta bölünür.
- Kararlar — **Üyelik & Giriş** (`membership`, 29): Ziyaretçi Üyeliği, Giriş Yöntemleri, Sosyal Hesap Sağlayıcıları, Kayıtta İstenecek Bilgiler, Bilgiler Ne Zaman Alınır, Hesap Yükseltme Kontrolleri, Hesap Doğrulama, Parola Uzunluğu, Parola Kuralları, En Kısa Parola Uzunluğu, Hatırlanan Eski Parola Sayısı, Parola Saklama (Hash) Yöntemi, Parola Sıfırlama, Giriş Koruması, Üyelerde İki Adımlı Doğrulama, İkinci Adım Yöntemleri, Yeniden Doğrulama İstenen İşlemler, Yeniden Doğrulama Geçerlilik Süresi, Güvenilir Cihazı Hatırlama Süresi, Oturum Süreleri, Üye Hesap Paneli, “Verilerimi İndir” Kuralları, İndirme Kapsamı Dışında Kalanlar, Hesap Silme, Silme Bekleme Süresi, Silmeden Önce Yapılacaklar, Kayıtta Onay ve Bilgilendirme Metinleri, Açık Rıza Amaçları, Üyelik Seviyeleri

**1.46 Kimlik doğrulama ve güvenlik mühendisliği** · ≈2 slayt
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Kimlik Doğrulama & Güvenlik** (`auth`, 9): Kimlik Doğrulama Yöntemi, Better Auth Eklentileri, Kimlik Alanları (Üye ve Personel), Personel Erişim Ağ Geçidi, Rol Bazlı Yetki (RBAC), MFA / 2FA, Panel Kullanıcı ve Yetki Yönetimi, Bot Koruması, Tek Kullanımlık Kod Gönderim Sınırları
- Kararlar — **Güvenlik Mühendisliği** (`security_eng`, 4): Uygulama Güvenlik Kontrolleri, CSP Yayın Modu, İstek Sınırları, Zafiyet Sınıfları ve Savunmaları

**1.47 Penetrasyon (Sızma) Testi** · ≈2 slayt
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Penetrasyon (Sızma) Testi** (`pentest`, 13): Test Kapsamı, Test Yaklaşımı, Test Standardı ve Metodoloji, ASVS Doğrulama Seviyesi, Test Zamanlaması, Testi Yapan, Test Ortamı, Otomatik Güvenlik Taramaları, Gizli Anahtar Tarama Aracı, Test Kuralları (Rules of Engagement), Rapor İçeriği, Bulgu Düzeltme Süreleri, Kritik Bulguda Canlıya Çıkışı Durdur

**1.48 KVKK, Çerez ve Açık Rıza Yönetimi** · ≈2 slayt
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **KVKK, Çerez ve Açık Rıza Yönetimi** (`privacy`, 14): Gizlilik / Veri Koruma, GDPR Temsilcisi (AB Temsilcisi), Çerez / Onay Platformu, Onay Modu (Consent Mode), Onay Kaydının Kapsamı, Onay Kategorileri, Çerez İzin Davranışı, Yönetilecek Hukuki Metinler, Hukuki Metin Sürümleme ve Onay Kaydı, Kişisel Veri Envanteri ve Uyum Kayıtları, Saklama Süresi Dolan Verilerin İmhası, Saklama Süreleri Tablosu, İlgili Kişi Başvuruları ve Haklar, Veri İhlali Müdahalesi ve Bildirim

#### — Kalite, süreç ve yayın —

**1.49 Performans & Hizmet Seviyesi**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Performans & Hizmet Seviyesi** (`performance`, 9): Core Web Vitals Hedefi, Web Performansı Hedefleri (Sayısal), Performans Bütçesi, Lighthouse Kalite Kapısı, Lighthouse Eşikleri, Performans Standartları, Hizmet Seviyesi Hedefleri (SLO), SLO Sayıları, Ölçeklenebilirlik ve Kapasite Uygulamaları

**1.50 Test, Kalite & Tamamlanma**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Test, Kalite & Tamamlanma** (`testing`, 4): Test Katmanları, Test Kapsamı Hedefi, Kod Kalite Kapısı, Tamamlanma Kontrolleri

**1.51 Kaynak Kontrolü & Git Akışı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Kaynak Kontrolü & Git Akışı** (`source`, 11): Kaynak Kontrolü, GitHub Planı, Repo Adresi, Branch Stratejisi, Pull Request / Kod İnceleme, Commit İmzalama, Commit Standardı, Commit Kapsamları, CI/CD, CI İş Akışları, Sürüm Etiketi Biçimi

**1.52 Geliştirme Kuralları & Dokümantasyon**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Geliştirme Kuralları & Dokümantasyon** (`documentation`, 4): Claude / AI Kodlama Kuralları, Yeni Bağımlılık Politikası, Zorunlu Teknik Dokümanlar, Mimari Karar Kaydı (ADR)

**1.53 Canlıya Çıkış**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Canlıya Çıkış** (`golive`, 4): Canlıya Çıkış Kalite Kapısı, Yayın Sonrası İzleme, Yayın Sonrası İzleme Kapsamı, Kademeli Açılış Adımları

**1.54 Gözlemlenebilirlik & İzleme**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Gözlemlenebilirlik & İzleme** (`observability`, 3): İzleme Kapsamı, Erişilebilirlik İzleme Aracı, Durum Sayfası

**1.55 Yedek & Felaket Kurtarma**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Yedek & Felaket Kurtarma** (`backup_recovery`, 11): Yedekleme Stratejisi, Restore Testi, Felaket Kurtarma Hedefleri (RTO / RPO), Felaket Kurtarma ve Süreklilik Önlemleri, Veritabanı Yedek Sıklığı, Veritabanı Yedek Yöntemi, Yedek Saklama Planı, Yedek Katmanları, Yedeklerin Tutulduğu Ülke, Yurt Dışı Yedek Bölgesi, Yedeğe Erişim ve Geri Yükleme Yetkisi

#### — Kapanış —

**1.56 Fazlar, takvim ve kabul kriterleri**
- Amaç: Geliştirme fazları, teslimler, her fazın kabul kriterleri.
- Atıf: Kaynak Kontrolü & Git Akışı (`source`), Test, Kalite & Tamamlanma (`testing`), Canlıya Çıkış (`golive`)

**1.57 Karar bekleyenler ve çelişkiler**
- Amaç: Cortex’te boş kalan, yarım kalan ya da çelişen kararlar (Çelişkiler, Yarım kalan ve Onay bekleyenler sayfalarından).

**1.58 Onay istenen kapsam ve sonraki adımlar**
- Amaç: Müşteriden / yönetimden istenen onaylar, teklifin özeti ve teklifi veren firmanın bilgileri.
- Kararlar — **Kimlik & Kurum** (`oc_identity`, 1): Firma Bilgileri (Vergi ve Sicil)
- Atıf: Fiyat Teklifi (`mk_quote`)

## 2. Marka Sunumu <a id="2-marka"></a>

- **Okuyucu:** Müşteri adayı, iş ortağı, basın, yeni çalışan · **Sıklık:** Değişiklik olunca (marka, ürün, referans, sertifika) + yılda bir gözden geçirme · **Gizlilik:** Kamu / dışa dönük · **Kurumsal kimlik:** [zorunlu](#ortak-kurumsal-kimlik-paketi)
- **Türevler:** Uzun (15–20 slayt), kısa (7 slayt), tek sayfa; basın kiti

**2.1 Kapak**
- Amaç: Marka adı, logo, kısa tanıtım.
- Kararlar — **Kimlik & Kurum** (`oc_identity`, 6): Marka Adı, Kısa Tanıtım, Logo Dosyası Adresi, Logo Dosyaları (Varyasyon Başına), Marka Varlıkları Klasörü, Varsayılan Paylaşım Görseli

**2.2 Biz kimiz**
- Amaç: Kurum hakkında metni, vizyon ve misyon, ana marka mesajı, marka sözü.
- Kararlar — **Kimlik & Kurum** (`oc_identity`, 5): Kurum Hakkında (Boilerplate), Vizyon ve Misyon, Ana Marka Mesajı, Marka Sözü (Slogan), Ticari Unvan

**2.3 Marka kişiliği ve ses tonu**
- Amaç: Kişilik, ses tonu, hitap şekli, okunuş listesi.
- Kararlar — **Kimlik & Kurum** (`oc_identity`, 4): Marka Ses Tonu, Marka Kişiliği, Hitap Şekli, Okunuş ve Kısaltma Listesi

**2.4 Pazar ve hizmet bölgesi**
- Amaç: Hizmet bölgesi, diller, kitlenin cihaz kullanımı.
- Kararlar — **İşletme & Pazar** (`oc_market`, 3): Hizmet Bölgesi Ayrıntısı, Diller, Kitlenin Cihaz Kullanımı
- Atıf: Proje Özü (`project_brief`)

**2.5 Kime hizmet veriyoruz** · ≈2 slayt
- Amaç: Hedef kitle, personalar, satın alma motivasyonu ve kanalı.
- Kararlar — **Hedef Kitle** (`mk_target`, 14): Yaş Aralığı, Cinsiyet Dağılımı, Yaşam Evresi, Meslek / Çalışma Durumu, İlgi Alanları, Hedef Firma Büyüklüğü, Hedef Sektörler, Karar Verici Rolleri, Satın Alma Süreci, Gelir / Fiyat Segmenti, Satın Alma Motivasyonu, Satın Alma Kanalı, Persona Sayısı, Kitle Notları ve Persona Açıklaması

**2.6 Çözdüğümüz problemler**
- Amaç: Proje Özü’ndeki problemler ve hedef kitlenin ihtiyacıyla eşlemesi.
- Atıf: Proje Özü (`project_brief`), Hedef Kitle (`mk_target`)

**2.7 Ürün ve hizmetler**
- Amaç: Ana ürün listesi; her biri için tek cümle ve bağlantı.
- Kararlar — **İşletme & Pazar** (`oc_market`, 1): Ürün / Hizmet Listesi
- Atıf: Ürün & Hizmet Tanıtımı (`mk_prod`)

**2.8 Bizi farklı kılanlar**
- Amaç: Fark yaratan yanlar ve her birinin kanıtı; rakip analizine göre konum.
- Kararlar — **Mesaj & Metin Standardı** (`mk_message`, 4): Metin Uzunluk Standardı, Özel Uzunluk Ölçüleri, Emoji Kullanımı, Satış Dilinin Sertliği
- Atıf: Rakip Analizi (`mk_comp`)

**2.9 Sayılarla biz**
- Amaç: Başarı metrikleri ve bağlı araçlardan otomatik sayılar.
- Kararlar — **İşletme & Pazar** (`oc_market`, 1): Başarı Metrikleri
- Veri: CRM (müşteri sayısı, tekrar satın alma) · GA4 (yıllık ziyaret) · Google İşletme Profili (puan, yorum)

**2.10 Referanslar ve vaka örnekleri**
- Amaç: Referans müşteriler, izinli alıntılar, vaka özetleri.
- Kararlar — **İşletme & Pazar** (`oc_market`, 1): Referanslar

**2.11 Sertifikalar ve belgeler**
- Amaç: Sertifikalar, üyelikler, ödüller.
- Kararlar — **İşletme & Pazar** (`oc_market`, 1): Sertifikalar ve Belgeler
- Atıf: Kurum Sertifikaları (`biz_certificates`)

**2.12 Marka renkleri ve yazı tipleri** · ≈2 slayt
- Amaç: Renk kartları (ad, HEX, CMYK, kullanım rolü), başlık ve metin fontu örnek metinle, ofis yedek fontu. Sunumun tamamı bu renk ve fontlarla hazırlanır (Kurumsal Kimlik Paketi).
- Kararlar — **Marka Görünümü** (`oc_brand`, 15): Ana Marka Rengi, İkincil Renk, Vurgu (CTA) Rengi, Koyu Renk (Metin, Alt Bilgi, Koyu Zemin), Açık Renk (Zemin, Kart, Blok Alan), Nötr Gri (Çizgi, Pasif Alan), Başarı Rengi, Uyarı Rengi, Hata Rengi, Bilgi Rengi, Renk Paleti, Baskı Renk Kodları (CMYK), Başlık Fontu, Metin Fontu, Ofis Belgelerinde Yedek Font

**2.13 Logo ve kimlik kuralları**
- Amaç: Logo varyasyonları, kullanım kuralları, kimlik durumu (Kurumsal Kimlik bölümünün logo ve renk kısmı).
- Atıf: Kurumsal Kimlik (`brand`)

**2.14 Görsel dil**
- Amaç: Grafik dil, fotoğraf yönetimi ve kreatif tipografi özetleri.
- Atıf: Grafik Dil & Marka Öğeleri (`kt_graphic`), Fotoğraf & Görsel Yönetimi (`kt_photo`), Kreatif Tipografi & Renk Kullanımı (`kt_typecolor`)

**2.15 Dijital hesaplarımız**
- Amaç: Sosyal medya ve platform hesapları.
- Kararlar — **Dijital Hesaplar** (`oc_accounts`, 8): Sosyal Hesap Adresleri, Hesap ve Etiket Kimlikleri, Pazar Yeri Mağazaları, İlan Portalı Mağazaları, İş İlanı Portalı Hesapları, Freelancer Platformu Profilleri, Online Eğitim Platformu Hesapları, Özel Ders ve Mentorluk Platformu Profilleri

**2.16 İletişim ve çalışma saatleri** · ≈2 slayt
- Amaç: Adres, telefon, e-posta, çalışma saatleri, site adresi.
- Kararlar — **İletişim & Adres** (`oc_contact`, 11): Ana Telefon, WhatsApp Hattı, Destek / Çağrı Merkezi Hattı, Kurumsal E-posta, Satış İletişim Bilgileri, Adres Türü, Adres, Konum Koordinatı, Harita Bağlantısı, Diğer Adresler (Şubeler), Ek İletişim Notları
- Kararlar — **Kimlik & Kurum** (`oc_identity`, 2): Çalışma Saatleri, Canlı Site Adresi

**2.17 Eylem çağrısı**
- Amaç: Kapanıştaki birincil ve ikincil eylem çağrıları.
- Kararlar — **Eylem Çağrısı (CTA)** (`oc_cta`, 6): CTA Biçimi, CTA'daki Numara, Varsayılan CTA / Teklif Formu Adresi, Onaylı CTA Metinleri, Ana CTA, Kuruma Özel CTA Metinleri

## 3. Marka ve Kreatif Kılavuzu <a id="3-kreatif"></a>

- **Okuyucu:** Tasarımcı, ajans, içerik ekibi · **Sıklık:** Kimlik değişince; yılda bir · **Gizlilik:** İç kullanım / tedarikçi · **Kurumsal kimlik:** [zorunlu](#ortak-kurumsal-kimlik-paketi)

**3.1 Kapsam ve marka çizgisi**
- Amaç: Kılavuzun kapsamı ve markanın görsel çizgisi.
- Kararlar — **Kapsam & Marka Çizgisi** (`kt_scope`, 5): Üretilecek Kreatif Çıktılar, Kreatif Konsept (Marka Çizgisi), Görsel Karakter, Tutarlılık Düzeyi, Referans ve İlham Kaynakları

**3.2 Kurumsal kimlik sistemi**
- Amaç: Logo, renk ton skalası, tipografi ölçeği, köşe, boşluk, gölge, ikon (Kurumsal Kimlik bölümünün tamamı).
- Atıf: Kurumsal Kimlik (`brand`)

**3.3 Kompozisyon, Izgara & Güvenli Alan**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Kompozisyon, Izgara & Güvenli Alan** (`kt_layout`, 5): Kreatif Izgara Sistemi, Görsel Hiyerarşi Kuralları, Platform Güvenli Alanları, Görsel Üzerinde Metin Miktarı, Kreatiflerde Logo Boyutu

**3.4 Kreatif Tipografi & Renk Kullanımı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Kreatif Tipografi & Renk Kullanımı** (`kt_typecolor`, 4): Kreatiflerde Renk Oranı, Zemin Seçenekleri, Fotoğraf Üzerinde Yazı, Kreatif Tipografi Kuralları

**3.5 Grafik Dil & Marka Öğeleri**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Grafik Dil & Marka Öğeleri** (`kt_graphic`, 4): Marka Grafik Öğeleri, İllüstrasyon Stili, Kreatiflerde İkon Kullanımı, İnfografik ve Veri Görselleştirme

**3.6 Fotoğraf & Görsel Yönetimi**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Fotoğraf & Görsel Yönetimi** (`kt_photo`, 5): Fotoğraf Konuları, Işık ve Renk Tonu, Kadraj ve Çekim Kuralları, İnsan Görselleri ve İzinler, Stok ve Yapay Zekâ Görselleri

**3.7 Hareket, Video & Ses Kimliği**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Hareket, Video & Ses Kimliği** (`kt_motion`, 6): Dikey Video Akışı, Kurgu Temposu, Hareket Dili, Ekran Yazısı ve Altyazı Stili, Ses Kimliği, Kapak ve Küçük Resim

**3.8 Video Üretimi**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Video Üretimi** (`mk_video`, 10): Video Üretimi, Video Türleri, Senaryo ve Storyboard Çıktısı, Altyazı ve Metin Dökümü, Teslim Paketi, Seslendirme, Seslendirme Sesi ve Tonu, Yapay Zekâ ile Video, Videoda Marka Öğeleri, Video Onay Aşamaları

**3.9 Sosyal Medya Kreatif Şablonları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Sosyal Medya Kreatif Şablonları** (`kt_social`, 4): Şablon Türleri, Carousel Kuralları, Story Kuralları, Profil Izgarası Görünümü

**3.10 Dijital Reklam, E-posta & Web Görselleri**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Dijital Reklam, E-posta & Web Görselleri** (`kt_digital`, 5): Reklam Kreatifi Kuralları, Görüntülü Reklam Ölçüleri, Banner Kuralları, E-posta Görselleri, Web ve Paylaşım Görselleri

**3.11 Basılı Materyaller & Mekân Uygulamaları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Basılı Materyaller & Mekân Uygulamaları** (`kt_print`, 5): Baskı Teknik Standardı, Broşür ve Föy Düzeni, Açık Hava ve Büyük Format, Kurumsal Kırtasiye, Ambalaj ve Etiket

**3.12 Tasarım Teslim Standardı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Tasarım Teslim Standardı** (`mk_production`, 10): Platform Ölçü Tablosu, Özel Ölçü Tablosu, Görsellerde Logo Kullanımı, F / Z Okuma Deseni Standardı, Görselde CTA Konumu, Görsel ve Doküman İletişim Alanı, Teslim Dosya Formatları, Düzenlenebilir Kaynak Dosya, Teslim Dosyası Adlandırma, Özel Adlandırma Şablonu

**3.13 Brief & Görsel Üretimi**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Brief & Görsel Üretimi** (`mk_creative`, 8): Brief Biçimi, Brief Numarası, Brief Teslimi, Görsel Kaynağı, Görsel Bilgileri, Görsel Aday Seçimi, Paylaşım Başına ZIP Paketi, Kullanılmayacaklar

**3.14 Şablon Sistemi, Onay & Kalite Kontrol**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Şablon Sistemi, Onay & Kalite Kontrol** (`kt_gov`, 7): Şablon Aracı, Şablon ve Varlık Kütüphanesi Kuralları, Yayın Öncesi Kreatif Kontrol Listesi, Kreatif Onay Akışı, Ortak Marka (Co-branding) Kullanımı, Yapılmayacaklar Listesi, Kreatif Kılavuzun Gözden Geçirilmesi

**3.15 Kılavuz çıktıları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Kreatif Kılavuz & Çıktılar** (`kt_report`, 1): Kılavuzdan Üretilecek Çıktılar

## 4. Ürün ve Hizmet Tanıtımı <a id="4-urun"></a>

- **Okuyucu:** Müşteri adayı, satış ekibi · **Sıklık:** Ürün / fiyat / referans değişince · **Gizlilik:** Dışa dönük · **Kurumsal kimlik:** [zorunlu](#ortak-kurumsal-kimlik-paketi)
- **Türevler:** Tam katalog, ürün başına tek sayfa, satış ekibi kısa sürümü

**4.1 Kapak**
- Amaç: Katalog adı, dönem, marka.
- Atıf: Kimlik & Kurum (`oc_identity`)

**4.2 Ürün ve hizmet portföyü**
- Amaç: Bütün ürünler bir bakışta: tür, kime, öncelik.
- Kararlar — **Ürün ve Hizmet Öncelikleri** (`vp_products`, 2): Ürün / Hizmet Öncelikleri, Önceliğin Plana Yansıması
- Kararlar — **Ürün ve Hizmetler** (`ip_products`, 1): Ürün ve Hizmet Kayıtları
- Atıf: İşletme & Pazar (`oc_market`)

**4.3 Ürün / hizmet sayfası** · *Her ürün / hizmet için 1–2 slayt*
- Amaç: Problem, kime, faydalar, özellikler, paketler, fiyat gösterimi, kanıt, eylem çağrısı.
- Kararlar — **Ürün & Hizmet Tanıtımı** (`mk_prod`, 12): Ürün / Hizmet Tanıtımı, Kayıt Türleri, Paket Kademe Adları, Tanıtım Sayfası Türleri, Tanıtım Sayfası Alanları, Fiyat Gösterimi, CTA Yerleşimi, Teklif / İletişim Formu Alanları, Anahtar Kelime Planı, İlişkili İçerik Bağlantısı, Tanıtım Maili, Tanıtım Sayfası Çıktı Biçimleri

**4.4 Paketler ve fiyatlandırma**
- Amaç: Paket kademeleri, abonelik planları, fiyat gösterim kuralı.
- Kararlar — **Abonelik, Paket ve Üyelik Planları** (`biz_subscription`, 6): Plan ve Hak Modeli, Deneme Süresi, Tahsilat, Başarısız Ödeme ve Faturalama, Plan Değişikliği, İptal ve Askıya Alma, Abonelik Sözleşmesi, Yenileme ve Bildirimler, Tekrarlayan Ödeme Sağlayıcısı
- Atıf: Ürün & Hizmet Tanıtımı (`mk_prod`)

**4.5 Hizmet tanıtım föyü**
- Amaç: Tek sayfalık föy biçimi (PDF / basılı).
- Kararlar — **Hizmet Tanıtım Föyü** (`mk_flyer`, 6): Hizmet Tanıtım Föyü, Föyün Kullanım Yerleri, Föy Sürümleri, Föy Sayfa Ölçüleri, Basılı Föy, Föy Kaynak Dosyası

**4.6 Nereden satın alınır**
- Amaç: Site, pazar yerleri, portallar, teklif; satın alma kanalları.
- Atıf: Pazaryeri Mağazalarım (`si_sellers`), İlan ve Hizmet Portallarım (`si_portals`), E-Ticaret, Rezervasyon ve Eğitim Modülleri (`biz_core`), Eylem Çağrısı (CTA) (`oc_cta`)

**4.7 Kanıt**
- Amaç: Referanslar, sertifikalar, puan ve yorumlar.
- Atıf: İşletme & Pazar (`oc_market`), Kurum Sertifikaları (`biz_certificates`)

**4.8 Sık sorulan sorular**
- Amaç: Ürün sayfalarındaki SSS’lerden derlenir.
- Atıf: İçerik & Semantik SEO (`seo_content`), Ürün & Hizmet Tanıtımı (`mk_prod`)

**4.9 İletişim ve teklif**
- Amaç: Teklif formu alanları ve iletişim.
- Atıf: İletişim & Adres (`oc_contact`), Fiyat Teklifi (`mk_quote`)

## 5. Dijital Pazarlama Sunumu <a id="5-dijital"></a>

- **Okuyucu:** Yönetim (onay), müşteri (teklif), ekip (brief) · **Sıklık:** Yılda bir + büyük değişiklikte · **Gizlilik:** İç kullanım / müşteri · **Kurumsal kimlik:** [zorunlu](#ortak-kurumsal-kimlik-paketi)

**5.1 Kapak**
- Amaç: Sunumun amacı: ürüne göre mecra ve reklam türü önerisi.
- Atıf: Kimlik & Kurum (`oc_identity`)

#### — Strateji —

**5.2 Durum ve hedefler**
- Amaç: Plan dönemi, pazarlama hedefleri, kuzey yıldızı metriği, plan belgeleri, marka yapısı.
- Kararlar — **Pazarlama Planı & Hedefler** (`mk_plan`, 6): Plan Dönemi, Pazarlama Hedefleri, Kuzey Yıldızı Metriği, Plan Belgeleri, Belge Takibi, Marka Yapısı

**5.3 Yıllık hedefler ve döngü** · ≈2 slayt
- Amaç: Plana girecek kanallar, iş hedefi, sayısal hedefler, dönüşüm değeri, lead kapasitesi, bütçe dağılımı, enflasyon.
- Kararlar — **Kapsam, Hedefler ve Döngü** (`vp_scope`, 13): Plana Girecek Kanallar, Planın İş Hedefi, Yıllık Sayısal Hedefler, Dönüşüm Değeri, Değerin Esası, Lead Karşılama Kapasitesi, Kapasite Aşılırsa, Reklam Bütçesinin Aylara Dağıtımı, Enflasyon Ayarlaması, Beklenen Yıllık Maliyet Artışı, Planlama Kuru, Enflasyon ve Kur Kuralları, Planın Güncellenmesi

**5.4 Hedef kitle ve personalar**
- Amaç: Hedef kitle ve persona kartları.
- Atıf: Hedef Kitle (`mk_target`), Tüketici Hedef Profili (B2C) (`si_b2c_icp`), İdeal Müşteri Profili ve Hedef Hesaplar (`si_icp`)

**5.5 Müşteri yolculuğu ve mecra haritası**
- Amaç: Farkındalık, değerlendirme, karar, sadakat aşamalarında mecralar.
- Atıf: Reklam Ortak Kuralları (`mk_ads`), Sosyal Medya (`mk_social`), Mailing (`mk_mail`)

**5.6 Ürün profilleri**
- Amaç: Her ürünün pazarlama profili: tür, fiyat, marj, arama talebi, görsellik, müşteri, satış yeri, kapasite, sezon.
- Atıf: Ürün ve Hizmet Öncelikleri (`vp_products`)

**5.7 Ürün bazında strateji** · *Her ürün / ürün grubu için bir slayt*
- Amaç: Önerilen mecralar ve reklam türleri, neden, bütçe payı, başarı ölçütü, kreatif ihtiyacı.
- Atıf: Ürün ve Hizmet Öncelikleri (`vp_products`), Ürün & Hizmet Tanıtımı (`mk_prod`)
- Veri: Google Ads Anahtar Kelime Planlayıcı (arama talebi)

#### — Ücretli mecralar —

**5.8 Reklam ortak kuralları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Reklam Ortak Kuralları** (`mk_ads`, 10): Reklam Kanalları, Reklam Metni İddia Kuralı, Yayın Günleri, Açılış Sayfası, Bütçe Dağılımı, Tempo Kontrolü, Kreatif Varyasyon Sayısı, Test Edilecek Değişkenler, Video Reklam Standardı, Organik İçerikten Reklam

**5.9 Google Ads** · ≈2 slayt
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Google Ads** (`mk_gads`, 9): Kampanya Türleri, YouTube Video Formatları, Kampanya Yapısı, Marka, Rakip ve Çakışma, Teklif Stratejisi, Hedef ROAS, Öğeler, Reklam Dili, Aylık Bütçe (TL)
- Kararlar — **Google Reklam Planı** (`vp_google`, 8): Arama Reklamları, Google'da Rakip Hedeflemesi, Performance Max Yapısı, Reklam Metni Yenileme Sıklığı, Reklam Metni Yenileme Kuralları, Organikte Üst Sıradaki Kelimelerde Reklam, Üst Sıra Eşiği, Ücretli ve Organik Birlikte Değerlendirme

**5.10 Meta Ads**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Meta Ads** (`mk_meta`, 9): Kampanya Amaçları, Ön Koşullar, Kitle, Kreatif Ölçüleri, Threads Reklam Yerleşimi, Anlık Form Ayarları, Teklif Stratejisi, ROAS Hedefi, Aylık Bütçe (TL)
- Kararlar — **Meta Reklam Planı** (`vp_meta`, 3): Meta'da Rakibe Göre Reklam, Kategori Reklamlarının Yapısı, Kreatif Yenileme Sıklığı

**5.11 LinkedIn reklamları** · ≈2 slayt
- Amaç: Kampanya hedefleri, hedefleme, reklam türleri, lead formu, test.
- Kararlar — **Kampanya Hedefleri, Yapısı ve Bütçe** (`ln_campaign`, 6): Kampanya Hedefleri, Kampanya Yapısı, Adlandırma Kuralı, Teklif Stratejisi, Bütçe Türü ve Takvim, Aylık Bütçe (TL)
- Kararlar — **Hedefleme ve Kitleler** (`ln_targeting`, 5): Konum Hedefleme Türü, Hedefleme Boyutları, Eşleşen ve Tahmine Dayalı Kitleler, Kitle Genişletme ve Audience Network, Hariç Tutulacak Kitleler
- Kararlar — **Reklam Türleri ve Kreatif** (`mk_li`, 4): Reklam Formatları, B2B Mesaj Ekseni, Reklam Metni Kuralları, Varyasyon Sayısı
- Kararlar — **Lead Gen Form ve CRM** (`ln_leadgen`, 3): Lead Gen Form Ayarları, Form Alanları, Taleplerin CRM'e Aktarımı
- Kararlar — **Test ve Optimizasyon** (`ln_optimize`, 1): Optimizasyon Kuralları

**5.12 TikTok, LinkedIn ve TikTok reklam planı**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **TikTok Ads** (`mk_tt`, 8): Reklam Formatları, Spark Ads Kaynağı, TikTok Pixel, Gönderilecek TikTok Olayları, Aylık Bütçe (TL), TikTok Shop, TikTok Shop Pazarları, TikTok Shop Kurulumu
- Kararlar — **LinkedIn ve TikTok Reklam Planı** (`vp_social_ads`, 2): LinkedIn Reklam Planı, TikTok Reklam Planı

**5.13 Diğer reklam kanalları ve YouTube**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Diğer Reklam Kanalları ve YouTube** (`vp_other_ch`, 5): Diğer Reklam Kanallarının Bütçesi, Microsoft Ads Planı, Pazar Yeri Reklam Planı, YouTube Yayın Sıklığı, YouTube İçerik Kuralları

**5.14 Pazar yeri ve ilan portalı reklamları**
- Amaç: Seçili pazar yerlerinde reklam türleri (ayrıntı Satış Kanalları sunumunda).
- Atıf: Trendyol: Satış ve Reklam (`mk_mp_trendyol`), Amazon: Satış ve Reklam (`mk_amazon`), Pazaryeri Mağazalarım (`si_sellers`)

**5.15 ChatGPT reklamları ve yapay zekâ ile alışveriş**
- Amaç: ChatGPT reklamları, ürün beslemeleri ve yapay zekâ alışveriş kanalları.
- Kararlar — **ChatGPT Reklamları** (`yz_ads`, 2): Satın Alma Hedefi, Asgari Reklam Ayarları
- Kararlar — **Yapay Zekâ ile Alışveriş & Ürün Beslemeleri** (`yz_shop`, 2): Alışveriş Kanalları, Ürün Verisi Kuralları

#### — Organik ve sahip olunan kanallar —

**5.16 Sosyal medya** · ≈2 slayt
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”). 23 karar: 2 slayta bölünür.
- Kararlar — **Sosyal Medya** (`mk_social`, 23): Mecralar, İçerik Formatları, Gündem ve Trend Formatları, Story Kullanımı, Story Saati, Gönderi Metni Yapısı, Etiket Politikası, Marka Etiketi, Paylaşımlarda Site Bağlantısı, Paylaşım Saatleri, YouTube'da Ürün ve Hizmet Listeleme, YouTube Alışveriş Ayarları, Instagram'da Ürün ve Hizmet Listeleme, Instagram Mağazası ve Ürün Etiketi Ayarları, TikTok'ta Ürün ve Hizmet Listeleme, TikTok İşletme Hesabı Ayarları, Facebook'ta Ürün ve Hizmet Listeleme, Facebook Mağazası Ayarları, X'te Ürün ve Hizmet Listeleme, X Shopping Ayarları, X Profesyonel Hesap Ayarları, Threads Hesap Kurulumu, Threads'te Ürün ve Hizmet Tanıtımı

**5.17 Facebook, Instagram ve WhatsApp**
- Amaç: Sayfa, profesyonel hesap ve WhatsApp Business kurgusu.
- Kararlar — **Facebook Sayfası** (`mt_page`, 2): Asgari Sayfa Ayarları, Mesaj Yönetimi (Messenger ve Gelen Kutusu)
- Kararlar — **Instagram Profesyonel Hesap** (`mt_ig`, 3): Hesap Türü, Asgari Instagram Ayarları, Sitede Instagram Verisi (API)
- Kararlar — **WhatsApp Business** (`mt_wa`, 4): WhatsApp Platformu, Numara, Profil ve Hesap Ayarları, Mesaj ve Şablon Kuralları, Sitede ve Reklamda WhatsApp

**5.18 LinkedIn sayfası**
- Amaç: Şirket sayfası, ürün sayfaları, çalışan paylaşımı.
- Kararlar — **LinkedIn Sayfası** (`ln_page`, 4): LinkedIn'de Ürün ve Hizmet Listeleme, LinkedIn Ürün Sayfası İçeriği, LinkedIn Hizmet Sayfası Ayarları, Çalışan Paylaşımları

**5.19 İçerik ve SEO özeti**
- Amaç: İçerik stratejisi ve SEO’nun pazarlamadaki rolü (ayrıntı ilgili sunumlarda).
- Atıf: İçerik Stratejisi (`mk_content`), Teknik SEO (`seo`), İçerik Planı Kuralları (`vp_content`)

**5.20 Yapay zekâ platformlarında görünürlük** · ≈2 slayt
- Amaç: ChatGPT Business Hub, Google / Microsoft / Apple / Perplexity / Meta platformları, sitedeki asistan.
- Kararlar — **Kapsam & Hazırlık** (`yz_scope`, 2): Ele Alınacak Başlıklar, Hazırlık
- Kararlar — **ChatGPT'de İşletme (Business Hub)** (`yz_chatgpt`, 4): Kayıt Durumu, Sahiplik Doğrulama Yöntemi, Profil Bilgileri, Yönetim, İstatistik ve Ajan
- Kararlar — **Google, Microsoft, Apple, Perplexity & Meta** (`yz_platforms`, 5): Google AI Mode / Gemini, Microsoft Copilot ve Bing, Apple Business, Perplexity, Meta Business Agent
- Kararlar — **Sitedeki Yapay Zekâ Asistanı** (`yz_assistant`, 2): Bilgi Kaynağı, Şeffaflık, Veri ve Güvenlik Kuralları

**5.21 E-posta pazarlaması** · ≈2 slayt
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Mailing** (`mk_mail`, 12): E-posta Pazarlaması, Mail Türleri, Gönderim Sıklığı, Mail Düzeni, Şablon Genişliği, Gönderen Adı, CTA Bloku, Mail Yazı Tipi, A/B Testi, Mail Biçimleri, İzin, Uyum ve Teslim Edilebilirlik, Gönderim Aracı
- Kararlar — **E-posta Aboneliği ve Toplu Gönderim** (`biz_mailing`, 5): E-posta Servis Sağlayıcısı (ESP), Abonelik, Onay ve İYS, Abonelikten Çıkış ve Gönderilmeyecekler Listesi, Alan Adı Kimlik Doğrulama ve Teslim Edilebilirlik, Toplu Gönderim Kontrolleri

**5.22 SMS ve ticari ileti izni** · ≈2 slayt
- Amaç: SMS kuralları, İYS, rıza.
- Kararlar — **SMS** (`mk_sms`, 11): SMS Pazarlaması, SMS Türleri, Gönderici Adı (SMS Başlığı), Karakter ve Kodlama Politikası, Mesaj Uzunluğu, CTA Yapısı, Kısa Link, Gönderim Zamanı, Frekans Sınırı, İzin ve Uyum, SMS Sağlayıcısı
- Kararlar — **Rıza, KVKK & Ticari İleti** (`mt_consent`, 3): Piksel Onay Yöntemi, Kişisel Veri ve Yurt Dışına Aktarım, Ticari İleti Onayı (WhatsApp, Instagram, Messenger)

**5.23 Pazarlama otomasyonu ve müşteri yolculukları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Pazarlama Otomasyonu ve Müşteri Yolculukları** (`biz_automation`, 6): Otomasyon Aracı, Tetikleyiciler, Otomatik Aksiyonlar, Webhook Yükü, İzin ve Baskı Korumaları, Deney ve Raporlama

**5.24 Podcast, etkinlik, basın ve özel günler** · ≈3 slayt
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Podcast** (`mk_podcast`, 10): Podcast Yayını, Podcast (Seri) Adı, Seri Açıklaması, Platform Kategorisi, Bölüm Formatları, Yayın Biçimi, Yayın Sıklığı, Dağıtım Kanalları, Bölüm Çıktıları, Marka Jingle'ı (Intro / Outro Müziği)
- Kararlar — **Etkinlikler** (`mk_events`, 6): Etkinlik Planlaması, Etkinlik Türleri, Aktivite Planı, Duyuru Kanalları, Kayıt ve Kişisel Veri, Etkinlik Sonrası
- Kararlar — **Basın Bülteni & Medya İlişkileri** (`mk_pr`, 6): Basın Bülteni, Bülten Türleri, Basın İletişim Kişisi, Onaylı Sözcüler, Bülten Çıktıları, Medya Kiti İçeriği
- Kararlar — **Özel Günler** (`mk_days`, 4): Özel Gün Takvimi, Gün Türleri, Mesaj Politikası, Hazırlık Süresi

#### — Kampanyalar —

**5.25 Marka bilinirliği kampanyası** · ≈2 slayt
- Amaç: Hedef, mesaj, bütçe, dönemler, video ve erişim reklamları, PR / influencer / etkinlik, bilinirlik ölçümü.
- Kararlar — **Marka Bilinirliği: Hedef, Mesaj ve Bütçe** (`vp_aw_scope`, 5): Farkındalık Hedefi, Farkındalık Kaldıraçları, Reklam Bütçesinde Farkındalık Payı, Farkındalık Ritmi, Mesajın Kaynağı
- Kararlar — **Kampanya Dönemleri ve Temalar** (`vp_aw_periods`, 1): Kampanya Dönemleri
- Kararlar — **Video ve Erişim Reklamları** (`vp_aw_ads`, 4): Farkındalık Reklam Platformları, Sıklık Yönetimi, Farkındalık Kreatif Kuralları, Farkındalık Hedeflemesi
- Kararlar — **Marka İçerikleri, PR, Influencer ve Etkinlik** (`vp_aw_content`, 7): Marka İçerik Temaları, Takvimde Marka İçeriklerinin Payı, PR ve Medya Çalışmaları, Influencer ve İçerik Üretici İş Birlikleri, Influencer İş Birliği Kuralları, Etkinlik, Sponsorluk ve Açık Hava, Geleneksel Medya, Etkinlik ve Sponsorluk Bütçesi
- Kararlar — **Bilinirlik Ölçümü ve Takip** (`vp_aw_measure`, 4): Bilinirlik Göstergeleri, Brand Lift Çalışmaları, Yıllık Bilinirlik Hedefleri, Aylık Bilinirlik: Hedef ve Gerçekleşen

**5.26 Yeniden pazarlama ve mevcut müşteriler**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Yeniden Pazarlama ve Mevcut Müşteriler** (`vp_retarget`, 2): Yeniden Pazarlama Kitleleri, Yeniden Pazarlama Kuralları
- Kararlar — **Mevcut Müşteri ve Sadakat Planı** (`vp_customers`, 4): Mevcut Müşteri Hedefleri, Müşteri Segmentleri, Mevcut Müşteri Programları, İleti ve İzin Kuralları

**5.27 Ortaklık ve tavsiye programı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Ortaklık ve Tavsiye Programı** (`vp_partners`, 4): Program Türleri, Komisyon ve Ödül Koşulları, Program Bütçesi, Ortak ve Tavsiye Kuralları

**5.28 Kampanya, indirim ve lansman takvimi**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Kampanya, İndirim ve Lansman Takvimi** (`vp_promos`, 3): Kampanya Takvimi, Standart Hazırlık Süresi, Kampanyaların Plana Yansıması

**5.29 Reklam türleri kataloğu**
- Amaç: Seçili mecralardaki reklam türleri: ne zaman, hangi aşama, başarı ölçütü, kreatif.
- Atıf: Reklam Ortak Kuralları (`mk_ads`), Google Ads (`mk_gads`), Meta Ads (`mk_meta`), Reklam Türleri ve Kreatif (`mk_li`), TikTok Ads (`mk_tt`)

**5.30 Kreatif ihtiyaç ve üretim planı**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Kreatif Üretim Planı** (`vp_creative`, 8): Kanal Başına Kreatif İhtiyacı, Kreatifleri Kim Üretir, Yapay Zekâ Destekli Kreatif Kuralları, Kampanya Kreatifi Teslim Süresi, Kreatif Üretim Kuralları, Kreatif Arşivi ve Hak Takibi, Hak Bitişi Uyarı Süresi, Süreli Kreatif Hakları

#### — Ölçüm, bütçe ve yönetim —

**5.31 Açılış sayfaları ve testler**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Açılış Sayfaları ve Test Planı** (`vp_lp`, 5): Açılış Sayfası Kuralları, Açılış Sayfaları, Açılış Sayfası Test Yöntemi, Açılış Sayfası Test Kuralları, Açılış Sayfası Test Planı
- Kararlar — **Reklam Katkısı (Artış) Testleri** (`vp_lift`, 3): Artış Testi Türleri, Artış Testi Kuralları, Artış Testi Planı

**5.32 Ölçüm ön koşulları**
- Amaç: Dönüşüm olayları, UTM, piksel ve sunucu taraflı aktarım, onay modu (kurulum ayrıntısı Kurulum Raporu’nda).
- Atıf: Ölçüm & Raporlama (`mk_measure`), Onay Modu (Consent Mode v2) (`gg_consent`), Meta Pikseli & Conversions API (`mt_pixel`), Ölçüm: Insight Tag ve Conversions API (`ln_measure`)

**5.33 Bütçe ve senaryolar** · ≈2 slayt
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Bölgeler ve Bütçe Senaryoları** (`vp_geo_budget`, 6): Bölgeye Göre Plan, Plan Bölgeleri, Bütçe Senaryoları, Senaryo Aralığı, Tahminin Dayanağı, Senaryo Sonuçları
- Kararlar — **Bütçe Yeniden Dağıtma Kuralları** (`vp_realloc`, 12): Bütçe Yeniden Dağıtma, Kaydırmanın Ölçütü, Kanal Hedefleri, Kesinti Eşiği, Üst Üste Kaç Ay, Bir Seferde En Çok Kaydırma, Kaydırma Kuralları, Kaydırmayı Kim Onaylar, Bütçe Kaydırma Kaydı, Bütçe Kesilirse, Kesinti Öncelik Sırası, En Düşük Çalışma Bütçesi

**5.34 Çok dilli ve uluslararası plan**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Çok Dilli ve Uluslararası Plan** (`vp_i18n`, 3): Dil ve Pazar Dağılımı, Çok Dilli Plan Kuralları, Dil Sürümü Yayın Gecikmesi

**5.35 Riskler ve B planı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Riskler ve B Planı** (`vp_risk`, 5): İzlenecek Riskler, Risk Eşikleri, Risk Planı, Olay Yönetimi Kuralları, Olay Kaydı

**5.36 Sorumlular, ekip ve dış kaynak**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Kanal Sorumluları ve Dış Kaynak** (`vp_owners`, 5): Kanal Sorumluları, Ortak İşlerin Sorumluları, Sorumluluk Kuralları, Dış Kaynak Kullanımı, Dış Kaynak Sözleşmesi ve Erişim Kuralları
- Kararlar — **İş Gücü & Roller** (`mk_labor`, 5): Emek Takibi, Süre Birimi, Maliyet Hesabı, Saat Ücreti (TL), Roller

**5.37 İş akışı, onay ve hukuk**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **İş Akışı & Onay** (`mk_flow`, 5): Onay Akışı, Hukuk Onayı Zorunlu, Yayınlandı İşareti ve “Tarihi Geçti” Uyarısı, Kim / Ne Zaman Geçmişi, Onaylayanlar
- Kararlar — **Hukuk Değerlendirmesi** (`mk_legal`, 5): Hukuk Değerlendirmesi, Hukuka Gidecek İçerikler, Durum Seti, Değerlendirme Dayanakları, Değerlendiren

**5.38 İlk 90 gün**
- Amaç: 0–30 / 31–60 / 61–90 gün planı; onaylanınca Aktivite Planı’na geçer.

**5.39 Onay istenen kararlar**
- Amaç: Bütçe, yeni mecralar, durdurulacak işler.

## 6. SEO ve Görünürlük Sunumu <a id="6-seo"></a>

- **Okuyucu:** Yönetim, pazarlama, geliştirme ekibi · **Sıklık:** Çeyreklik (durum) + denetim sonrası · **Gizlilik:** İç kullanım / müşteri · **Kurumsal kimlik:** [uygulanır](#ortak-kurumsal-kimlik-paketi)

**6.1 Kapak**
- Amaç: SEO stratejisi ve durum.
- Atıf: Kimlik & Kurum (`oc_identity`)

**6.2 Hedef sorgular ve hedefler**
- Amaç: Hedef sorgular, ürün sayfası anahtar kelimeleri.
- Kararlar — **Hedef Sorgular** (`oc_search`, 1): Hedef Sorgular
- Atıf: İşletme & Pazar (`oc_market`)

**6.3 Hedef arama motorları**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Hedef Arama Motorları** (`se_scope`, 1): Hedef Arama Motorları
- Kararlar — **Bing (Microsoft)** (`se_bing`, 1): Bing Webmaster Kurulumu
- Kararlar — **Yandex** (`se_yandex`, 1): Yandex Webmaster Kurulumu
- Kararlar — **Diğer Arama Motorları** (`se_other`, 3): Naver Kurulumu, Baidu Kurulumu, Seznam Kurulumu

**6.4 Teknik SEO**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Teknik SEO** (`seo`, 12): SEO Standardı, Kanonik Adres (Canonical) Kuralları, Robots Meta Etiketi Kuralları, Dizine Kapatılacak Sayfa Türleri, Kurum Alt Alan Adlarında SEO, Liste Sayfalama Biçimi, İndekse Açık Filtre Yolları, Filtre Parametreleri, robots.txt Standardı, Site Haritası (sitemap.xml) Standardı, Haber İçeriğinin Kaynağı, Yayın Öncesi SEO Kalite Kapısı

**6.5 İçerik ve semantik SEO**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **İçerik & Semantik SEO** (`seo_content`, 9): Başlık Etiketi (H1–H6) Kuralları, Paylaşım Önizlemesi (Open Graph ve X Kartları), Meta Açıklama Kuralları, Tanıtım (Landing) Sayfaları, Semantik SEO, Semantik SEO Uygulamaları, Varlık Kimliği Bağlantıları (sameAs), İç Linkleme, Video SEO

**6.6 Yapısal veri**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Yapısal Veri (Schema)** (`schema`, 5): Yapısal Veri Formatı, Schema Türleri, İlan ve Liste Sayfalarında Yapısal Veri, Yapısal Verinin Üretimi ve Denetimi, Sayfa Türü — Schema Eşlemesi

**6.7 Yerel SEO ve İşletme Profili**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Yerel SEO** (`local`, 8): Yerel SEO, Google Business Profile, İşletme Profili Ne Zaman Açılır, Lokasyon Sayfaları, Lokasyon Sayfası Türü, Ad, Adres ve Telefon (NAP) Tutarlılığı, Harita ve Yerel Dizin Kayıtları, Müşteri Yorumları Yönetimi
- Kararlar — **Google İşletme Profili** (`gg_gbp`, 2): İşletme Türü, İşletme Profili Asgari Ayarları

**6.8 Yapay zekâ araması (GEO / AIO)**
- Amaç: Yapay zekâ cevaplarında görünme, bot izinleri, ölçüm.
- Kararlar — **AI Arama (GEO / AIO)** (`geo`, 3): GEO / AIO Standardı, llms.txt, llms.txt İçeriği ve Bakımı
- Kararlar — **Yapay Zekâ Tarayıcıları & İçerik İzinleri** (`yz_crawlers`, 3): Arama / Yanıt Botlarına İzin, Model Eğitimi Botları, Teknik Uygulama
- Kararlar — **Ölçüm & Takip** (`yz_monitor`, 1): İzleme

**6.9 Çok dilli SEO**
- Amaç: hreflang ve uluslararası yapı (Çok Dillilik kararlarından).
- Atıf: Çok Dillilik (`i18n`)

**6.10 Hız ve sayfa deneyimi**
- Amaç: Core Web Vitals hedefleri (Performans kararlarından).
- Atıf: Performans & Hizmet Seviyesi (`performance`)

#### — Araçlar ve araştırma —

**6.11 SEO araçları ve hesaplar**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Araç Seçimi & Hesap Yönetimi** (`mk_st_scope`, 4): Kullanılacak SEO Araçları, Raporlamada Esas Alınacak Araç, Hesap Sahipliği, Erişim, Koltuk ve Kota Kuralları
- Kararlar — **Proje Kurulumu & Doğrulama** (`mk_st_setup`, 3): Proje Kapsamı, Site Sahipliği Doğrulama, Bağlanacak Hizmetler

**6.12 Sıralama takibi**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Sıralama Takibi** (`mk_st_rank`, 4): İzlenecek Sorguların Kaynağı, Sıralama Takibi Ayarları, Sıralama Güncelleme Sıklığı, Yapay Zekâ Aramasında Görünürlük Takibi

**6.13 Anahtar kelime, rakip ve bağlantı analizi**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Anahtar Kelime, Rakip & Backlink Analizi** (`mk_st_research`, 2): Anahtar Kelime Araştırması, Backlink İzleme ve Temizleme

**6.14 Veri kaynakları ve satın alma niyeti**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Veri Kaynakları ve Kalite** (`vp_data`, 4): Kullanılacak Veri Kaynakları, Kaynaklara Erişim Yolu, Veri Kalite Kontrolleri, Ham Veride Kişisel Veri
- Kararlar — **Satın Alma Niyeti ve Puanlama** (`vp_intent`, 4): Niyet Sınıflandırma Yöntemi, Sektöre Özel Satın Alma Kalıpları, Fırsat Puanı Ağırlıkları, Marka Sorgularını Fırsatlardan Ayır

**6.15 Kelime fırsatları ve eşikler**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Kelime Fırsatları ve Eşikler** (`vp_kw`, 5): En Düşük Aylık Aranma Hacmi, “Geride Olduğum” Sıra Aralığı, “Sıralamaya Giremediğim” Sınırı, En Yüksek Kelime Zorluğu, Aranacak Fırsat Türleri

**6.16 Rakip içerik açığı ve SEO’da rakip**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Rakip İçerik Açığı** (`vp_gap`, 2): Rakip Açığı Yöntemleri, Rakip Başına İncelenecek Sayfa
- Kararlar — **SEO'da Rakip Karşılaştırması** (`rv_seo`, 2): Rakip Analizi (Araçla), SEO Denetiminde Rakip Kontrolleri

**6.17 Bağlantı ve dijital PR planı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Bağlantı ve Dijital PR Planı** (`vp_links`, 6): Bağlantı Hedeflenen Sayfalar, Bağlantı ve Dijital PR Taktikleri, Bağlantı Hedefleri, Bağlantı Kazanımı Kuralları, Bağlantı Takibi, Bağlantı ve Dijital PR Bütçesi

**6.18 İçerik budama ve birleştirme**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **İçerik Budama ve Birleştirme** (`vp_prune`, 5): İçerik Denetimi Sıklığı, Zayıf İçerik Eşikleri, Budama Kararları, Korunan İçerik Türleri, Budama Kuralları

#### — Denetim —

**6.19 Denetim kapsamı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Denetim Kapsamı** (`au_scope`, 12): Denetlenecek Site, Başka Sitenin Adresi, Denetimin Amacı, Eski Adresler ve Yönlendirme Haritası, Düşüşün Başladığı Tarih, Sayfa Kapsamı, Tarama Sınırı, Öncelikli Sayfalar, Denetim Derinliği, Denetlenecek Arama Motorları, Erişilebilen Veri ve Araçlar, Denetimin Yapılacağı Ortam

**6.20 Denetim alanları**
- Amaç: Her alan için bulgu sayısı, önem (P0–P3) ve düzeltme önerisi; Denetim Bulguları kayıtlarından.
- Kararlar — **Tarama & Dizine Ekleme** (`au_crawl`, 1): Tarama ve Dizine Ekleme Kontrolleri
- Kararlar — **Sayfa İçi SEO & İçerik** (`au_onpage`, 1): Sayfa İçi ve İçerik Kontrolleri
- Kararlar — **Yapısal Veri & Arama Görünümü** (`au_serp`, 1): Yapısal Veri ve Görünüm Kontrolleri
- Kararlar — **Performans & Sayfa Deneyimi** (`au_perf`, 2): Performans ve Deneyim Kontrolleri, Ölçüm Önceliği
- Kararlar — **Uluslararası & Yerel SEO** (`au_intl`, 1): Uluslararası ve Yerel SEO Kontrolleri
- Kararlar — **AI Arama (GEO / AIO) Görünürlüğü** (`au_geo`, 2): AI Arama Görünürlüğü Kontrolleri, AI Test Sorguları
- Kararlar — **Otorite & Bağlantı** (`au_offpage`, 1): Otorite ve Bağlantı Kontrolleri
- Kararlar — **Ölçüm & Search Console Verisi** (`au_data`, 2): Ölçüm ve Veri Kontrolleri, Veri Dönemi

**6.21 Denetim bulguları** · *Her P0 / P1 bulgu için bir satır ya da slayt*
- Amaç: Önem sırasıyla bulgular ve düzeltme planı.
- Atıf: Denetim Bulguları (`au_findings`)

**6.22 Site denetimi (tarama) ayarları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Site Denetimi (Tarama) Ayarları** (`mk_st_audit`, 3): Tarama Ayarları, Otomatik Tarama Sıklığı, Tarama Bulgularının İş Akışı

**6.23 Raporlama ve Claude bağlantısı**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Raporlama & Claude Bağlantısı (MCP / API)** (`mk_st_report`, 2): SEO Raporu İçeriği, Claude'un Araç Verisine Erişimi (MCP / API)
- Kararlar — **Denetim Raporu & Prompt** (`au_report`, 10): Denetim Raporu Çıktıları, Önceliklendirme Yöntemi, Düzeltme Ayrıntısı, Rapor Okuyucusu, Rapor Dili, Uygulama Yol Haritası, Bölüm Puanı, Proje Kararlarıyla Karşılaştır, Yeniden Denetim, Ek Notlar ve Bilinen Sorunlar

**6.24 Search Console**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Search Console** (`gg_gsc`, 2): Mülk Türü ve Doğrulama, Search Console Asgari Ayarları

**6.25 SEO yol haritası**
- Amaç: Önümüzdeki 3 / 6 / 12 ay; Aktivite Planı’na aktarılır.

## 7. İçerik Stratejisi Sunumu <a id="7-icerik"></a>

- **Okuyucu:** İçerik ekibi, ajans, yönetim · **Sıklık:** Dönem başında (çeyreklik / yıllık) · **Gizlilik:** İç kullanım · **Kurumsal kimlik:** [uygulanır](#ortak-kurumsal-kimlik-paketi)

**7.1 İçerik stratejisi**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **İçerik Stratejisi** (`mk_content`, 8): Blog Yayın Sıklığı, Sosyal Medya Yayın Sıklığı, İçerik Türetme Modeli, Huni Modeli, İçerik Kategorileri, Seri İçerik, İndirilebilir İçerik, Konu Kaynakları

**7.2 Mesaj ve metin standardı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Mesaj & Metin Standardı** (`mk_message`, 4): Metin Uzunluk Standardı, Özel Uzunluk Ölçüleri, Emoji Kullanımı, Satış Dilinin Sertliği

**7.3 Blog yazı standardı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Blog Yazı Standardı** (`mk_blog`, 11): Blog Alan Seti, Yazı Türleri, Hizmet Odaklı Yazı Modülleri, Yazı Uzunluğu, Meta Alan ve Başlık Ölçüleri, Yazı Blokları, Blog Adresi, Kapak Görseli, Blog Çıktı Biçimleri, Yazar Gösterimi, Yapay Zekâ Kullanımı

**7.4 İçerik planı kuralları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **İçerik Planı Kuralları** (`vp_content`, 9): Huni Dağılımı, Yeni İçerik ve Güncelleme Dengesi, Konu Kümesi Yaklaşımı, Sosyal Paylaşımlar Blogdan Türesin, Mevsimsellik ve Takvim, E-posta Planı Kuralları, SMS ve WhatsApp Planı, İşletme Profili Gönderi Sıklığı, İşletme Profili Gönderi Kuralları

**7.5 Plan dönemi ve takvim**
- Amaç: Dönem, seri numarası, plan görünümü, veri girişi, yedek, takvim.
- Kararlar — **Plan & Dönem** (`ip_plan`, 11): Seri No Öneki, Dönem Etiketi, Dönem Başlangıcı, Dönem Açıklaması, Dönem Süzgeci, Takvim Notu, Ek Web Siteleri, Plan Görünümü, Mevcut Yayınları Plana Alma, Veri Girişi, Plan Verisinin Yedeği
- Atıf: Takvim (`ip_calendar`)

**7.6 Özel günler**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Özel Gün Listesi** (`ip_days`, 1): Özel Gün Listesi

**7.7 Blog ve sosyal paylaşım planı**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Blog Yazıları** (`ip_blog`, 1): Blog Yazısı Kayıtları
- Kararlar — **Sosyal Paylaşımlar** (`ip_social`, 1): Sosyal Paylaşım Kayıtları

**7.8 E-posta ve etkinlik planı**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Mail Kayıtları** (`ip_mail`, 1): Mailing Kayıtları
- Kararlar — **Etkinlik Kayıtları** (`ip_events`, 1): Etkinlik Kayıtları

**7.9 Reklam kampanya kayıtları**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Google Ads Kampanyaları** (`ip_gads`, 1): Google Ads Kampanyaları
- Kararlar — **Meta Ads Kampanyaları** (`ip_meta`, 3): Hedef Kitle, Lead Yeri ve Ön Koşullar, Meta Kampanyaları ve Bütçe, Meta Kreatifleri

**7.10 Yayım ve dağıtım**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Yayım & Dağıtım** (`mk_dist`, 4): Çapraz Dağıtım Matrisi, Kısa Bağlantı, Yayım Operasyonu Adımları, İçerik Yayın Sonrası Kontrolü

**7.11 Hukuk ve iş gücü**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Hukuk & İş Gücü** (`ip_legal`, 3): Hukuk Genel Değerlendirmeleri, Hukuk İnceleme Listesi, İş Gücü Kapasite Planı

**7.12 İçerik ölçümü**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Ölçüm** (`ip_measure`, 4): Hedefler ve Başlangıç, Dönüşüm Olayı Eşlemesi, UTM Bağlantıları, Rapor Takvimi

**7.13 Plan dosyası ve dışa aktarım**
- Amaç: İçerik planının dışa aktarım biçimi.
- Atıf: Dışa Aktarım (`mk_planfile`)

## 8. Satış Stratejisi ve Satış Kanalları <a id="8-satis"></a>

- **Okuyucu:** Satış ekibi, yönetim · **Sıklık:** Yılda bir + kanal eklenince · **Gizlilik:** İç kullanım · **Kurumsal kimlik:** [uygulanır](#ortak-kurumsal-kimlik-paketi)

**8.1 Kapak**
- Amaç: Satış stratejisi ve kanallar.
- Atıf: Kimlik & Kurum (`oc_identity`)

#### — Hedef müşteri —

**8.2 Satış hedef kitleleri**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Satış Hedef Kitleleri** (`si_scope`, 1): Satış Hedef Kitleleri

**8.3 İdeal müşteri profili ve hedef hesaplar**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **İdeal Müşteri Profili ve Hedef Hesaplar** (`si_icp`, 9): Uygun Müşteri Ölçütleri (ICP), Hedef Dışı Firmalar (Negatif ICP), Satın Alma Komitesindeki Roller, Hedef Hesap Katmanları, Öncelik Puanı Kuralı, Hedef Hesap Listesi, Hedef Hesaplardaki Karar Vericiler, Hedef Satıcı Ölçütleri (Satıcı ICP), Hedef Dışı Satıcılar (Negatif Satıcı ICP)

**8.4 Tüketici hedef profili**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Tüketici Hedef Profili (B2C)** (`si_b2c_icp`, 5): Hedef Tüketici Ölçütleri, Tüketici Segmentleri, Hedef Dışı Tüketiciler, Segment Önceliği Kuralı, Aylık Yeni Müşteri Hedefi

#### — Satış istihbaratı —

**8.5 Satın alma sinyalleri**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Satın Alma Sinyalleri ve Tetikleyiciler** (`si_signals`, 12): Kurumsal Satın Alma Sinyalleri (B2B), Kurumsal Sinyal Kaynakları (B2B), Kurumsal Sinyalden Temasa Süre (B2B), Kuruluş ve Sicil Bilgisi Kaynakları, İzlenecek Sicil Olayları, Liste Süzme Ölçütleri, Takip Sıklığı, Listeden Aday Akışı, Tüketici Satın Alma Sinyalleri (B2C), Tüketici Sinyal Kaynakları (B2C), Tüketici Sinyalinden Temasa Süre (B2C), Satıcı Geçiş Sinyalleri

**8.6 Aday bulma ve soğuk erişim kuralları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Aday Bulma Araçları ve Soğuk Erişim Kuralları** (`mk_prospect`, 5): Aday Bulma ve Satış İstihbaratı Araçları, Kurumsal Ekosistem Kaynakları, Aday Verisi ve Soğuk Erişim Kuralları, Satıcı Adayı Kaynakları, Satıcı Adaylarına Erişim Kuralları

**8.7 Veri zenginleştirme ve doğrulama**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Veri Zenginleştirme ve Doğrulama** (`si_enrich`, 4): Zenginleştirme Yöntemi, Doğrulama ve Veri Kalitesi Kuralları, Veri Tazeliği, Satıcı Adayı Doğrulama

#### — Kitleye özel satış kanalları —

**8.8 Tüketici satışı ve izinli veri**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Tüketici Satışı ve İzinli Veri** (`si_b2c`, 5): İzin Toplama Noktaları, İlgi Puanı, Geri Kazanım, Tavsiye ve Ek Satış, Tüketicilere Telefonla Satış Ekibi, Telefonla Satış Kuralları

**8.9 Kamu satışı ve ihale**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Kamu Satışı ve İhale Takibi** (`si_b2g`, 4): Hedeflenen Alım Usulleri, Kamu Fırsatı Kaynakları, Hazır Tutulacak Belgeler, Kamu Görevlileriyle Temas Kuralları

**8.10 Bayi ve iş ortağı kanalı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Bayi ve İş Ortağı Kanalı** (`si_channel`, 3): İş Ortağı Türleri, İş Ortağı Seçim Ölçütleri, Kanal Kuralları

**8.11 Bağışçı geliştirme**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Bağışçı Geliştirme** (`si_donors`, 2): Bağışçı Segmentleri, Bağış ve Bağışçı Verisi Kuralları

#### — Pazar yerleri ve portallar —

**8.12 Pazar yeri mağazaları** · ≈5 slayt · *Seçili (aktif / planlanan) her platform için bir slayt*
- Amaç: Mağaza durumu, listeleme kuralları, fiyat-stok eşitleme, reklam; platform başına.
- Kararlar — **Pazaryeri Mağazalarım** (`si_sellers`, 3): Pazar Yerlerinde Satış, Aktif Mağazası Olan Pazar Yerleri, Planlanan Pazar Yerleri
- Kararlar — **Trendyol: Satış ve Reklam** (`mk_mp_trendyol`, 6): Trendyol Satıcı Hesabı ve Mağaza Hazırlığı, Trendyol Ürün Listeleme ve İçerik Kuralları, Trendyol Fiyat ve Stok Eşitleme, Trendyol Kargo, Teslim ve İade Modeli, Trendyol Reklam Türleri, Trendyol Reklam Bütçesi ve Teklif
- Kararlar — **Hepsiburada: Satış ve Reklam** (`mk_mp_hepsiburada`, 5): Hepsiburada Satıcı Hesabı ve Mağaza Hazırlığı, Hepsiburada Ürün Listeleme ve İçerik Kuralları, Hepsiburada Fiyat ve Stok Eşitleme, Hepsiburada Kargo, Teslim ve İade Modeli, HepsiAd Reklam Türleri
- Kararlar — **N11: Satış ve Reklam** (`mk_mp_n11`, 5): N11 Satıcı Hesabı ve Mağaza Hazırlığı, N11 Ürün Listeleme ve İçerik Kuralları, N11 Fiyat ve Stok Eşitleme, N11 Kargo, Teslim ve İade Modeli, N11 Reklam Planı
- Kararlar — **Çiçeksepeti: Satış ve Reklam** (`mk_mp_ciceksepeti`, 5): Çiçeksepeti Satıcı Hesabı ve Mağaza Hazırlığı, Çiçeksepeti Ürün Listeleme ve İçerik Kuralları, Çiçeksepeti Fiyat ve Stok Eşitleme, Çiçeksepeti Kargo, Teslim ve İade Modeli, Çiçeksepeti Reklam Planı
- Kararlar — **Pazarama: Satış ve Reklam** (`mk_mp_pazarama`, 5): Pazarama Satıcı Hesabı ve Mağaza Hazırlığı, Pazarama Ürün Listeleme ve İçerik Kuralları, Pazarama Fiyat ve Stok Eşitleme, Pazarama Kargo, Teslim ve İade Modeli, Pazarama Reklam Planı
- Kararlar — **PttAVM: Satış ve Reklam** (`mk_mp_pttavm`, 5): PttAVM Satıcı Hesabı ve Mağaza Hazırlığı, PttAVM Ürün Listeleme ve İçerik Kuralları, PttAVM Fiyat ve Stok Eşitleme, PttAVM Kargo, Teslim ve İade Modeli, PttAVM Reklam Planı
- Kararlar — **İdefix: Satış ve Reklam** (`mk_mp_idefix`, 5): İdefix Satıcı Hesabı ve Mağaza Hazırlığı, İdefix Ürün Listeleme ve İçerik Kuralları, İdefix Fiyat ve Stok Eşitleme, İdefix Kargo, Teslim ve İade Modeli, İdefix Reklam Planı
- Kararlar — **Dolap: Satış ve Öne Çıkarma** (`mk_mp_dolap`, 3): Dolap Satıcı Hesabı ve Mağaza Hazırlığı, Dolap Ürün Listeleme ve İçerik Kuralları, Dolap Satış ve Öne Çıkarma
- Kararlar — **Amazon: Satış ve Reklam** (`mk_amazon`, 5): Satış Yapılacak Amazon Mağazaları, Amazon Gönderim Modeli, Amazon Marka Kaydı, Amazon Satıcı Hesabı Hazırlığı, Amazon Ads Reklam Türleri
- Kararlar — **Etsy: Satış ve Reklam** (`mk_etsy`, 4): Etsy'de Satılacak Ürün Türleri, Etsy Dükkân ve Ödeme Hazırlığı, Etsy Offsite Ads, Etsy Ads Stratejisi
- Kararlar — **eBay: Satış ve Reklam** (`mk_mp_ebay`, 5): eBay Satıcı Hesabı ve Mağaza Hazırlığı, eBay Ürün Listeleme ve İçerik Kuralları, eBay Fiyat ve Stok Eşitleme, eBay Kargo, Teslim ve İade Modeli, eBay Promoted Listings

**8.13 İlan ve hizmet portalları** · ≈2 slayt · *Seçili (aktif / planlanan) her platform için bir slayt*
- Amaç: Portal hesapları, ilan kuralları, doğrulama.
- Kararlar — **İlan ve Hizmet Portallarım** (`si_portals`, 3): İlan ve Hizmet Portallarında Hesap, Aktif İlan ve Hizmet Portalları, Planlanan İlan ve Hizmet Portalları
- Kararlar — **İlan Portalları ve Hizmet Platformları** (`mk_sales_portals`, 7): Emlak ve Taşıt İlanı Mevzuatı, sahibinden.com Kurumsal Kullanım, Hepsiemlak Kurumsal Kullanım, arabam.com Kurumsal Kullanım, Emlakjet Kurumsal Kullanım, Armut Hizmet Veren Profili ve Teklifler, İlan Portalı Ücretli Görünürlük Politikası
- Kararlar — **letgo: İlan ve Satış** (`mk_mp_letgo`, 3): letgo Hesap ve Profil, letgo İlan Kuralları, letgo Teslim ve Ödeme

**8.14 İlan portalı modülü ve EİDS**
- Amaç: Kendi sitesinde ilan modülü varsa doğrulama kuralları (ayrıntı Web Projesi Sunumu’nda).
- Atıf: İlan Portalı ve EİDS Doğrulaması (`biz_listings`)

**8.15 Freelancer platformları** · ≈2 slayt · *Seçili (aktif / planlanan) her platform için bir slayt*
- Amaç: Profil, satış ve işe alım kuralları.
- Kararlar — **Freelancer Platformlarım** (`si_freelance`, 3): Freelancer Platformlarında Hizmet Satışı, Aktif Freelancer Platformları (Hizmet Satışı), Planlanan Freelancer Platformları (Hizmet Satışı)
- Kararlar — **Upwork: Satış ve İşe Alım** (`mk_fl_upwork`, 2): Upwork: Hizmet Satışı, Upwork: Serbest Çalışan Bulma
- Kararlar — **Fiverr: Satış ve İşe Alım** (`mk_fl_fiverr`, 2): Fiverr: Hizmet Satışı, Fiverr: Serbest Çalışan Bulma
- Kararlar — **Freelancer.com: Satış ve İşe Alım** (`mk_fl_freelancer`, 2): Freelancer.com: Hizmet Satışı, Freelancer.com: Serbest Çalışan Bulma
- Kararlar — **Bionluk: Satış ve İşe Alım** (`mk_fl_bionluk`, 2): Bionluk: Hizmet Satışı, Bionluk: Serbest Çalışan Bulma
- Kararlar — **Toptal: Satış ve İşe Alım** (`mk_fl_toptal`, 2): Toptal: Hizmet Satışı, Toptal: Serbest Çalışan Bulma
- Kararlar — **Malt: Satış ve İşe Alım** (`mk_fl_malt`, 2): Malt: Hizmet Satışı, Malt: Serbest Çalışan Bulma
- Kararlar — **Contra: Satış ve İşe Alım** (`mk_fl_contra`, 2): Contra: Hizmet Satışı, Contra: Serbest Çalışan Bulma
- Kararlar — **PeoplePerHour: Satış ve İşe Alım** (`mk_fl_peopleperhour`, 2): PeoplePerHour: Hizmet Satışı, PeoplePerHour: Serbest Çalışan Bulma
- Kararlar — **Behance: Satış ve İşe Alım** (`mk_fl_behance`, 2): Behance: Hizmet Satışı, Behance: Serbest Çalışan Bulma
- Kararlar — **Dribbble: Satış ve İşe Alım** (`mk_fl_dribbble`, 2): Dribbble: Hizmet Satışı, Dribbble: Serbest Çalışan Bulma

**8.16 Online eğitim platformları** · ≈4 slayt · *Seçili (aktif / planlanan) her platform için bir slayt*
- Amaç: Eğitmen hesabı, kurs, fiyat ve gelir kuralları.
- Kararlar — **Online Eğitim Platformlarım** (`si_edu`, 3): Online Eğitim Platformlarında Satış, Aktif Online Eğitim Platformları, Planlanan Online Eğitim Platformları
- Kararlar — **Udemy: Eğitmen Hesabı ve Satış** (`mk_edu_udemy`, 3): Udemy Eğitmen Hesabı, Udemy Kurs ve Fiyat Kuralları, Udemy Tanıtım ve Öğrenci İletişimi
- Kararlar — **Boenstitü: Eğitmen Başvurusu ve Gelir** (`mk_edu_boenstitu`, 3): Boenstitü Eğitmen Başvurusu, Boenstitü İçerik ve Gelir Modeli, Boenstitü Tanıtım ve Öğrenci İletişimi
- Kararlar — **Unicourse: İş Birliği ve İçerik** (`mk_edu_unicourse`, 3): Unicourse İş Birliği, Unicourse İçerik ve Haklar, Unicourse Tanıtım
- Kararlar — **Youthall Akademi: Eğitmen Başvurusu ve Eğitim** (`mk_edu_youthall_akademi`, 3): Youthall Akademi Eğitmen Başvurusu, Youthall Akademi Eğitim ve Ücret, Youthall Akademi Tanıtım
- Kararlar — **Techcareer.net: Bootcamp Eğitmenliği** (`mk_edu_techcareer`, 2): Techcareer.net Eğitmen Başvurusu, Techcareer.net Bootcamp İçeriği ve Ücret
- Kararlar — **Skillshare: Eğitmen Hesabı ve Telif** (`mk_edu_skillshare`, 3): Skillshare Eğitmen Hesabı, Skillshare Ders ve Gelir Kuralları, Skillshare Tanıtım
- Kararlar — **Domestika: Kurs Önerisi ve Eğitmenlik** (`mk_edu_domestika`, 3): Domestika Kurs Önerisi, Domestika Kurs Yapısı ve Gelir, Domestika Tanıtım
- Kararlar — **Coursera: Kurumsal İçerik Ortaklığı** (`mk_edu_coursera`, 3): Coursera Ortaklık Başvurusu, Coursera Program Türü ve Koşullar, Coursera Tanıtım
- Kararlar — **LinkedIn Learning: Eğitmen Başvurusu** (`mk_edu_linkedinlearning`, 3): LinkedIn Learning Eğitmen Başvurusu, LinkedIn Learning Üretim ve Gelir, LinkedIn Learning Tanıtım
- Kararlar — **Teachable: Okul Hesabı ve Satış** (`mk_edu_teachable`, 3): Teachable Hesap, Plan ve Ödeme, Teachable Fiyat ve Vergi, Teachable Tanıtım ve Öğrenci Verisi
- Kararlar — **Thinkific: Okul Hesabı ve Satış** (`mk_edu_thinkific`, 3): Thinkific Hesap, Plan ve Ödeme, Thinkific Fiyat ve Vergi, Thinkific Tanıtım ve Öğrenci Verisi
- Kararlar — **Kajabi: Okul Hesabı ve Satış** (`mk_edu_kajabi`, 3): Kajabi Hesap, Plan ve Ödeme, Kajabi Fiyat ve Vergi, Kajabi Tanıtım ve Öğrenci Verisi
- Kararlar — **Podia: Okul Hesabı ve Satış** (`mk_edu_podia`, 3): Podia Hesap, Plan ve Ödeme, Podia Fiyat ve Vergi, Podia Tanıtım ve Öğrenci Verisi
- Kararlar — **Gumroad: Okul Hesabı ve Satış** (`mk_edu_gumroad`, 3): Gumroad Hesap, Plan ve Ödeme, Gumroad Fiyat ve Vergi, Gumroad Tanıtım ve Öğrenci Verisi

**8.17 Özel ders ve mentorluk platformları** · *Seçili (aktif / planlanan) her platform için bir slayt*
- Amaç: Profil ve ders kuralları.
- Kararlar — **Özel Ders ve Mentorluk Platformlarım** (`si_tutoring`, 3): Özel Ders ve Mentorluk Platformlarında Profil, Aktif Özel Ders ve Mentorluk Platformları, Planlanan Özel Ders ve Mentorluk Platformları
- Kararlar — **Özel Ders Alanı: Eğitmen Profili ve Dersler** (`mk_tut_ozeldersalani`, 2): Özel Ders Alanı Eğitmen Profili, Özel Ders Alanı Üyelik, Ödeme ve Yorumlar
- Kararlar — **Mentural: Mentor İlanı ve Görüşmeler** (`mk_tut_mentural`, 2): Mentural Mentor İlanı, Mentural Komisyon, Ödeme ve İptal

**8.18 İşe alım platformları** · ≈3 slayt · *Seçili (aktif / planlanan) her platform için bir slayt*
- Amaç: İşveren hesabı ve ilan kuralları (işveren markası).
- Kararlar — **İşe Alım Platformlarım** (`si_hiring`, 6): İş İlanı Portallarında Hesap, Aktif İş İlanı Portalları, Planlanan İş İlanı Portalları, Freelancer Platformlarından Serbest Çalışan Bulma, Aktif Freelancer Platformları (Serbest Çalışan Bulma), Planlanan Freelancer Platformları (Serbest Çalışan Bulma)
- Kararlar — **kariyer.net: İşveren Hesabı ve İlanlar** (`mk_job_kariyernet`, 3): kariyer.net İşveren Hesabı ve Ücretlendirme, kariyer.net İlan Kuralları, kariyer.net Aday Verisi ve İşveren Markası
- Kararlar — **Yenibiris: İşveren Hesabı ve İlanlar** (`mk_job_yenibiris`, 3): Yenibiris İşveren Hesabı ve Ücretlendirme, Yenibiris İlan Kuralları, Yenibiris Aday Verisi ve İşveren Markası
- Kararlar — **Secretcv: İşveren Hesabı ve İlanlar** (`mk_job_secretcv`, 3): Secretcv İşveren Hesabı ve Ücretlendirme, Secretcv İlan Kuralları, Secretcv Aday Verisi ve İşveren Markası
- Kararlar — **Eleman.net: İşveren Hesabı ve İlanlar** (`mk_job_elemannet`, 3): Eleman.net İşveren Hesabı ve Ücretlendirme, Eleman.net İlan Kuralları, Eleman.net Aday Verisi ve İşveren Markası
- Kararlar — **Indeed: İşveren Hesabı ve İlanlar** (`mk_job_indeed`, 3): Indeed İşveren Hesabı ve Ücretlendirme, Indeed İlan Kuralları, Indeed Aday Verisi ve İşveren Markası
- Kararlar — **Glassdoor: İşveren Hesabı ve İlanlar** (`mk_job_glassdoor`, 3): Glassdoor İşveren Hesabı ve Ücretlendirme, Glassdoor İlan Kuralları, Glassdoor Aday Verisi ve İşveren Markası
- Kararlar — **Youthall: İşveren Hesabı ve İlanlar** (`mk_job_youthall`, 3): Youthall İşveren Hesabı ve Ücretlendirme, Youthall İlan Kuralları, Youthall Aday Verisi ve İşveren Markası

#### — Satış operasyonu —

**8.19 CRM ve satış süreci**
- Amaç: Huni aşamaları, CRM katmanları, dış CRM senkronu (Web Projesi’ndeki CRM modülü).
- Atıf: CRM ve Satış Süreci (`biz_crm`)

**8.20 Soğuk erişim dizileri ve ölçüm**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Soğuk Erişim Dizileri ve Ölçüm** (`si_outreach`, 9): Erişim Kanalları, Dizi Yapısı, Kişiselleştirme Düzeyi, Dizi Adımları, Mesaj ve İtiraz Şablonları, Ölçülecek Göstergeler, Aylık Toplantı Hedefi, Satıcıya Teklif, Satıcı Başlangıç Adımları ve Ölçüm

**8.21 Potansiyel müşteri adayları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Potansiyel Müşteri Adayları** (`si_leads`, 1): Potansiyel Müşteri Adayları

**8.22 Fiyat teklifi**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Fiyat Teklifi** (`mk_quote`, 12): Fiyat Teklifi Standardı, Teklif Türleri, Teklif Numarası, Teklif Para Birimleri, Dövizli Teklifte Kur, Kur Kaynağı, KDV Gösterimi, Teklif Geçerlilik Süresi, Teklifin Hukuki Niteliği, Kabul Yöntemi, Teklif İç Onayı, Teklif Teslim Kanalları

**8.23 Sunum standardı (bütün sunumlar için ortak)**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Sunum** (`mk_deck`, 7): Sunum Standardı, Sunum Türleri, Slayt Oranı, Kısa Sunum Akışı, Sunum Teslim Çıktıları, Konuşmacı Notları, Sosyal Medya Uyarlaması

**8.24 LinkedIn hesabı ve erişim**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Hesap, Sayfa ve Erişim** (`ln_account`, 2): Reklam Hesabının Sahibi, Hesap Kurulumu ve Erişim

**8.25 Satış oyun kitabı ve Claude talimatları**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Satış Oyun Kitabı ve Claude Talimatları** (`si_playbook`, 1): Oyun Kitabının Bölümleri

**8.26 Şirket ve dizin profilleri**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Şirket ve Dizin Profilleri** (`si_profiles`, 2): Şirket Veri Tabanı Profilleri, B2B Firma Dizini ve Değerlendirme Profilleri

**8.27 Rakibe karşı satış kartları** · *Her doğrudan rakip için bir slayt*
- Amaç: Her doğrudan rakip için satış kartı (Rakip Analizi’nden).
- Atıf: Rakip Analizi (`mk_comp`)

## 9. Rekabet ve Rakip Analizi <a id="9-rakip"></a>

- **Okuyucu:** Yönetim, pazarlama, satış · **Sıklık:** Rakip Analizi’ndeki güncelleme sıklığı kararına göre (çeyreklik önerilir); aylık rapora 1–2 sayfalık bülten · **Gizlilik:** İç kullanım · **Kurumsal kimlik:** [uygulanır](#ortak-kurumsal-kimlik-paketi)
- **Türevler:** Tam analiz, aylık bülten, tek rakip derin inceleme, satış kartı

**9.1 Ne değişti**
- Amaç: Son analizden bu yana rakip hamleleri ve tehdit seviyesindeki değişim.
- Atıf: Rakip Analizi (`mk_comp`)
- Veri: Rakip Analizi kayıtları (önceki dönem) · Meta Reklam Kütüphanesi · Google Reklam Şeffaflık Merkezi · Ahrefs / Semrush

**9.2 Rakip evreni**
- Amaç: Rakip listesi: doğrudan, dolaylı, alternatif, yeni giren.
- Kararlar — **Rakip Listesi** (`oc_rivals`, 1): Rakip Listesi

**9.3 Analiz kuralları**
- Amaç: Rakip evreni, toplanacak bilgiler, kanıt kuralı, öncelik, yöntem, sıklık.
- Kararlar — **Rakip Analizi** (`mk_comp`, 9): Rakip Analizi, Rakip Evreni, Toplanacak Bilgiler, Rakip Reklam Kaydında Tutulacak Bilgiler, Kanıt Kuralı, Önceliklendirme, Toplama Yöntemi, Güncelleme Sıklığı, Karşı Aksiyon Listesi

**9.4 Konum haritası**
- Amaç: Seçilen iki eksende rakiplerin ve markanın yeri.
- Atıf: Rakip Analizi (`mk_comp`), Rakip Listesi (`oc_rivals`)

**9.5 Rakip profil kartı** · *Her doğrudan rakip için bir slayt*
- Amaç: Kimler, hedef kitle, ürünler, fiyat, kanallar, mesaj, güçlü / zayıf yanlar, son 90 gün, tehdit.
- Atıf: Rakip Analizi (`mk_comp`)

**9.6 Ürün, özellik ve fiyat karşılaştırması**
- Amaç: Bizim ürünlerimiz ile rakiplerinki; tarihli ve kaynaklı.
- Atıf: İşletme & Pazar (`oc_market`), Ürün ve Hizmet Öncelikleri (`vp_products`)

**9.7 Organik arama görünürlüğü**
- Amaç: Sıralama, görünürlük payı, trafik tahmini, otorite, kelime ve bağlantı açığı.
- Kararlar — **SEO'da Rakip Karşılaştırması** (`rv_seo`, 2): Rakip Analizi (Araçla), SEO Denetiminde Rakip Kontrolleri
- Kararlar — **Rakip İçerik Açığı** (`vp_gap`, 2): Rakip Açığı Yöntemleri, Rakip Başına İncelenecek Sayfa
- Kararlar — **Anahtar Kelime, Rakip & Backlink Analizi** (`mk_st_research`, 2): Anahtar Kelime Araştırması, Backlink İzleme ve Temizleme
- Veri: Ahrefs / Semrush / Similarweb (tahmin etiketiyle) · Search Console (bizim trafik)

**9.8 Ücretli reklamlar ve sosyal medya**
- Amaç: Rakip reklam takibi kuralları ve bulgular.
- Kararlar — **Rakip Reklam ve Sosyal Medya Takibi** (`rv_ads`, 7): Google Ads'te Rakip Reklam Takibi, Google Rakip Reklam Kontrol Sıklığı, Meta'da Rakip Reklam Takibi, Meta Rakip Reklam Kontrol Sıklığı, Rakip Meta Reklam Kaydı, LinkedIn Sayfasında Rakip Takibi, Threads'te Rakip Takibi
- Veri: Meta Reklam Kütüphanesi · Google Reklam Şeffaflık Merkezi · LinkedIn Reklam Kütüphanesi · TikTok Creative Center

**9.9 Yapay zekâ cevaplarında görünürlük**
- Amaç: Rakiplerin yapay zekâ cevaplarında bahsedilme ve kaynak gösterilme payı.
- Kararlar — **Ölçüm & Takip** (`yz_monitor`, 1): İzleme
- Kararlar — **Sıralama Takibi** (`mk_st_rank`, 1): Yapay Zekâ Aramasında Görünürlük Takibi
- Veri: Ahrefs Brand Radar / Semrush AI Visibility

**9.10 İtibar ve marka dinleme**
- Amaç: Yorum puanları, şikâyetler, bahsedilme ve duygu.
- Kararlar — **Marka ve Sektör Dinleme** (`mk_listen`, 7): Marka ve Sektör Dinleme, Dinleme Araçları, Dinlenecek Konular, Dinlenecek Kaynaklar, Uyarılar ve Kriz Akışı, Dinleme Raporu, Dinlemede Veri ve Hukuk Kuralları
- Veri: Google İşletme Profili · Şikayetvar · dinleme aracı

**9.11 Kaybedilen satışlar**
- Amaç: Hangi fırsat hangi rakibe, hangi nedenle kaybedildi.
- Atıf: CRM ve Satış Süreci (`biz_crm`)
- Veri: CRM: kaybedilen rakip, kaybetme nedeni (yeni alan)

**9.12 SWOT**
- Amaç: Analizin özeti olarak güçlü / zayıf yanlar, fırsatlar, tehditler.

**9.13 Karşı aksiyonlar**
- Amaç: Öncelik, sorumlu, termin; Aktivite Planı’na aktarılır.
- Kararlar — **Rakip Aksiyonları** (`ip_rivals`, 1): Karşı Aksiyonlar

**9.14 Satış kartı** · *Her doğrudan rakip için bir sayfa*
- Amaç: Rakibe karşı satış kartı (Satış sunumunda da kullanılır).
- Atıf: Rakip Analizi (`mk_comp`)

## 10. Google, Meta ve Ölçüm Kurulum Raporu <a id="10-kurulum"></a>

- **Okuyucu:** Pazarlama ve geliştirme ekibi, ajans · **Sıklık:** Kurulumda + değişiklikte · **Gizlilik:** İç kullanım · **Kurumsal kimlik:** [uygulanır](#ortak-kurumsal-kimlik-paketi)

#### — Google —

**10.1 Kapsam, hesaplar ve erişim**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Kapsam, Hesaplar & Erişim** (`gg_scope`, 3): Kurulacak Google Servisleri, Hesapların Sahipliği, Erişim ve Güvenlik Kuralları

**10.2 Google Cloud projesi, faturalandırma ve API’ler**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Google Cloud Projesi, Faturalandırma & API'ler** (`gg_cloud`, 9): Google Cloud'un Kullanım Amaçları, Kuruluş ve Proje Yapısı, Aylık Harcama Limiti, Limit Aşılınca, Faturalandırma ve Maliyet Kontrolü, Erişim, Kimlik ve Güvenlik, API ve Anahtar Güvenliği, Google ile Giriş (OAuth) Ayarları, Haritalar Platformu Ayarları

**10.3 Onay modu ve Tag Manager**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Onay Modu (Consent Mode v2)** (`gg_consent`, 3): Onay Modu Türü, Varsayılan Onay Ayarları, Onay Doğrulama ve Uyum Kontrolleri
- Kararlar — **Google Tag Manager** (`gg_gtm`, 2): Etiket Yönetimi Yapısı, Tag Manager Asgari Ayarları

**10.4 Google Analytics 4**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Google Analytics 4** (`gg_ga4`, 4): Mülk ve Veri Akışı Yapısı, GA4 Asgari Ayarları, Ölçülecek Olaylar ve Anahtar Etkinlikler, GA4 Ürün Bağlantıları

**10.5 Google Ads hesabı ve Merchant Center**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Google Ads Hesap Kurulumu** (`gg_ads`, 5): Hesap Açılış Biçimi, Google Ads Asgari Hesap Ayarları, Dönüşüm Ölçümünün Kaynağı, Gelişmiş Dönüşümler, Google Ads Bağlantıları
- Kararlar — **Merchant Center** (`gg_mc`, 2): Ürün Verisi Kaynağı, Merchant Center Asgari Ayarları

**10.6 Looker Studio**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Data Studio (Looker Studio)** (`gg_looker`, 2): Rapor Veri Kaynakları, Rapor Sahipliği, Erişim ve Düzeni

**10.7 Google kurulum planı ve doğrulama**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Kurulum Planı & Talimat** (`gg_report`, 2): Kurulum Doğrulaması, Teslim ve Bakım

#### — Meta —

**10.8 Kapsam, rıza ve ölçüm**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Kapsam, İşletme Portföyü & Erişim** (`mt_scope`, 3): Kurulacak Meta Varlıkları, Varlıkların Sahipliği, Erişim ve Güvenlik
- Kararlar — **Meta Pikseli & Conversions API** (`mt_pixel`, 3): Kurulum Yöntemi, Asgari Ölçüm Ayarları, Gönderilecek Standart Olaylar

**10.9 Reklam hesabı ve katalog**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Meta Reklam Hesabı Kurulumu** (`mt_ads`, 3): Para Birimi ve Saat Dilimi, Asgari Reklam Hesabı Ayarları, Reklam Hesabına Bağlanacaklar
- Kararlar — **Katalog & Commerce Manager** (`mt_catalog`, 2): Katalog Veri Kaynağı, Katalog Kalite ve Kullanım Ayarları

**10.10 Meta kurulum planı ve doğrulama**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Kurulum Planı & Talimat** (`mt_report`, 2): Doğrulama Adımları, Teslim ve Bakım

#### — LinkedIn ve yapay zekâ —

**10.11 LinkedIn ölçümü ve uygulama promptu**
- Amaç: Bu bölümlerdeki kararlar tek slaytta özetlenir; ayrıntı ekte.
- Kararlar — **Ölçüm: Insight Tag ve Conversions API** (`ln_measure`, 4): LinkedIn Insight Tag, Takip Edilecek LinkedIn Dönüşümleri, Conversions API, Raporlama
- Kararlar — **Uygulama Promptu** (`ln_report`, 2): Prompt Neleri Yaptırsın, Campaign Manager'a Erişim Yolu

**10.12 Yapay zekâ kurulum planı**
- Amaç: Verilen kararlar, seçimin nedeni (Cortex’teki “ne zaman doğru seçim”) ve uygulamada nasıl görüneceği (“örnek”).
- Kararlar — **Kurulum Planı & Talimat** (`yz_report`, 1): Teslim ve Bakım

#### — Ölçüm sözlüğü —

**10.13 Ölçüm ve raporlama kuralları**
- Amaç: Ölçülecek veriler, rapor ritmi, dönüşüm olayları, reklam KPI’ları, metrik sözlüğü, UTM, rapor çıktıları.
- Kararlar — **Ölçüm & Raporlama** (`mk_measure`, 8): Ölçülecek Veriler, Rapor Ritmi, Dönüşüm Olayları, Reklam KPI Seti, Metrik Sözlüğü, UTM Standardı, UTM Kampanya Adı, Rapor Çıktıları

**10.14 Kurulum doğrulama kontrol listesi**
- Amaç: Her servisin doğrulama adımı ve durumu.
- Atıf: Kurulum Planı & Talimat (`gg_report`), Kurulum Planı & Talimat (`mt_report`)

## 11. Pazarlama ve Satış Aktivite Planı <a id="11-aktivite"></a>

- **Okuyucu:** Ekip, yönetim · **Sıklık:** Kısa vade her ay, orta vade çeyreklik, uzun vade yıllık · **Gizlilik:** İç kullanım · **Kurumsal kimlik:** [uygulanır](#ortak-kurumsal-kimlik-paketi)

**11.1 Kapak ve plan dönemi**
- Amaç: Planın dönemi ve son güncelleme.
- Atıf: Kapsam, Hedefler ve Döngü (`vp_scope`), Pazarlama Planı & Hedefler (`mk_plan`)

**11.2 Kısa vade: 0–90 gün**
- Amaç: Haftalık aksiyonlar, sorumlu, termin; her ay bir ay ileri kayar.
- Kararlar — **Kanal Sorumluları ve Dış Kaynak** (`vp_owners`, 5): Kanal Sorumluları, Ortak İşlerin Sorumluları, Sorumluluk Kuralları, Dış Kaynak Kullanımı, Dış Kaynak Sözleşmesi ve Erişim Kuralları
- Kararlar — **Rakip Aksiyonları** (`ip_rivals`, 1): Karşı Aksiyonlar

**11.3 Orta vade: 3–12 ay**
- Amaç: Çeyreklik hedefler, kampanya takvimi, bütçe.
- Kararlar — **Kampanya, İndirim ve Lansman Takvimi** (`vp_promos`, 3): Kampanya Takvimi, Standart Hazırlık Süresi, Kampanyaların Plana Yansıması
- Kararlar — **Kampanya Dönemleri ve Temalar** (`vp_aw_periods`, 1): Kampanya Dönemleri
- Kararlar — **Bölgeler ve Bütçe Senaryoları** (`vp_geo_budget`, 6): Bölgeye Göre Plan, Plan Bölgeleri, Bütçe Senaryoları, Senaryo Aralığı, Tahminin Dayanağı, Senaryo Sonuçları

**11.4 Uzun vade: 1–3 yıl**
- Amaç: Stratejik yön, yeni pazar ve ürünler, marka konumu.
- Kararlar — **Pazarlama Planı & Hedefler** (`mk_plan`, 6): Plan Dönemi, Pazarlama Hedefleri, Kuzey Yıldızı Metriği, Plan Belgeleri, Belge Takibi, Marka Yapısı
- Kararlar — **Çok Dilli ve Uluslararası Plan** (`vp_i18n`, 3): Dil ve Pazar Dağılımı, Çok Dilli Plan Kuralları, Dil Sürümü Yayın Gecikmesi

**11.5 Kanal planları** · ≈3 slayt
- Amaç: Google, Meta, LinkedIn / TikTok, diğer kanallar, içerik ve bağlantı planlarının dönemlere yayılmış hâli.
- Kararlar — **Google Reklam Planı** (`vp_google`, 8): Arama Reklamları, Google'da Rakip Hedeflemesi, Performance Max Yapısı, Reklam Metni Yenileme Sıklığı, Reklam Metni Yenileme Kuralları, Organikte Üst Sıradaki Kelimelerde Reklam, Üst Sıra Eşiği, Ücretli ve Organik Birlikte Değerlendirme
- Kararlar — **Meta Reklam Planı** (`vp_meta`, 3): Meta'da Rakibe Göre Reklam, Kategori Reklamlarının Yapısı, Kreatif Yenileme Sıklığı
- Kararlar — **LinkedIn ve TikTok Reklam Planı** (`vp_social_ads`, 2): LinkedIn Reklam Planı, TikTok Reklam Planı
- Kararlar — **Diğer Reklam Kanalları ve YouTube** (`vp_other_ch`, 5): Diğer Reklam Kanallarının Bütçesi, Microsoft Ads Planı, Pazar Yeri Reklam Planı, YouTube Yayın Sıklığı, YouTube İçerik Kuralları
- Kararlar — **İçerik Planı Kuralları** (`vp_content`, 9): Huni Dağılımı, Yeni İçerik ve Güncelleme Dengesi, Konu Kümesi Yaklaşımı, Sosyal Paylaşımlar Blogdan Türesin, Mevsimsellik ve Takvim, E-posta Planı Kuralları, SMS ve WhatsApp Planı, İşletme Profili Gönderi Sıklığı, İşletme Profili Gönderi Kuralları
- Kararlar — **Bağlantı ve Dijital PR Planı** (`vp_links`, 6): Bağlantı Hedeflenen Sayfalar, Bağlantı ve Dijital PR Taktikleri, Bağlantı Hedefleri, Bağlantı Kazanımı Kuralları, Bağlantı Takibi, Bağlantı ve Dijital PR Bütçesi

**11.6 Riskler ve B planı**
- Amaç: Planı bozabilecek riskler ve karşılıkları.
- Kararlar — **Riskler ve B Planı** (`vp_risk`, 5): İzlenecek Riskler, Risk Eşikleri, Risk Planı, Olay Yönetimi Kuralları, Olay Kaydı

**11.7 Plan takibi: hedef ve gerçekleşen**
- Amaç: Dönüşümün tek doğru kaynağı, ilişkilendirme kuralları, aylık performans kaydı.
- Kararlar — **Plan Takibi: Hedef ve Gerçekleşen** (`vp_results`, 3): Dönüşümün Tek Doğru Kaynağı, İlişkilendirme Kuralları, Aylık Performans Takibi

**11.8 Plan onayı ve değişiklik kaydı**
- Amaç: Onay akışı, değişiklik kayıtları.
- Kararlar — **Plan Onayı ve Değişiklik Kaydı** (`vp_governance`, 4): Planı Kim Onaylar, Değişiklik Kuralları, Onay Eşiği, Plan Sürümleri

**11.9 Fırsat havuzu**
- Amaç: Henüz plana alınmamış fikirler.
- Kararlar — **Fırsat Havuzu** (`vp_pool`, 1): Fırsat Havuzu

**11.10 Uygulama promptları**
- Amaç: Planın her bölümünü uygulatan promptlar.
- Kararlar — **Uygulama Promptları** (`vp_report`, 5): Promptu Üretilecek Aşamalar, Promptların Kullanılacağı Ortam, Yönetici Özetinin İçeriği, Yönetici Özetinin Biçimi, Aşama Başına SEO Aracı Birim Bütçesi

## 12. Aylık Faaliyet Raporu <a id="12-aylik"></a>

- **Okuyucu:** Yönetim, ekip · **Sıklık:** Her ay; bir önceki takvim ayını raporlar (veri kesim + teslim günü kararıyla) · **Gizlilik:** İç kullanım · **Kurumsal kimlik:** [uygulanır](#ortak-kurumsal-kimlik-paketi)

**12.1 Kapak**
- Amaç: Dönem, karşılaştırma dönemleri, veri kesim ve teslim tarihi, hazırlayan / onaylayan.
- Kararlar — **Ölçüm & Raporlama** (`mk_measure`, 2): Rapor Ritmi, Rapor Çıktıları
- Atıf: Kapsam, Hedefler ve Döngü (`vp_scope`)

**12.2 Yönetici özeti**
- Amaç: Dört ana sayı + olumlu / dikkat / risk maddeleri.
- Veri: sipariş sistemi · CRM · reklam faturaları

**12.3 Hedef ve gerçekleşen**
- Amaç: Yıllık hedeflerin aylık payı ile gerçekleşen; durum eşikleri.
- Kararlar — **Kapsam, Hedefler ve Döngü** (`vp_scope`, 3): Yıllık Sayısal Hedefler, Dönüşüm Değeri, Değerin Esası
- Kararlar — **Plan Takibi: Hedef ve Gerçekleşen** (`vp_results`, 3): Dönüşümün Tek Doğru Kaynağı, İlişkilendirme Kuralları, Aylık Performans Takibi
- Veri: sipariş sistemi · CRM · Search Console

**12.4 Ciro ve satış**
- Amaç: Ciro (KDV hariç), sipariş, ortalama sepet; iade ve iptal.
- Veri: sipariş sistemi / muhasebe

**12.5 Web trafiği ve davranış**
- Amaç: Oturum, kullanıcı, etkileşim, kanal dağılımı, açılış sayfaları; ısı haritası bulguları.
- Kararlar — **Analitik** (`analytics`, 5): Analitik Aracı, Ana Ölçüm Aracı, Panellerde Ölçüm, Kurumlara Sunulan İstatistik, Karşılaştırmada Asgari Kurum Sayısı
- Veri: GA4 (Google Analytics MCP) · Microsoft Clarity / Hotjar

**12.6 Organik arama**
- Amaç: Tıklama, gösterim, tıklama oranı, konum; kazanan / kaybeden sorgu ve sayfalar; dizine ekleme sorunları.
- Kararlar — **Raporlama & Claude Bağlantısı (MCP / API)** (`mk_st_report`, 1): SEO Raporu İçeriği
- Atıf: Search Console (`gg_gsc`)
- Veri: Search Console (BigQuery toplu aktarım) · Bing Webmaster · Yandex Webmaster

**12.7 SEO görünürlüğü ve otorite**
- Amaç: Takip edilen kelimeler, görünürlük payı, bağlantılar, teknik sağlık.
- Kararlar — **Sıralama Takibi** (`mk_st_rank`, 4): İzlenecek Sorguların Kaynağı, Sıralama Takibi Ayarları, Sıralama Güncelleme Sıklığı, Yapay Zekâ Aramasında Görünürlük Takibi
- Kararlar — **Araç Seçimi & Hesap Yönetimi** (`mk_st_scope`, 1): Raporlamada Esas Alınacak Araç
- Veri: Ahrefs / Semrush (esas araç)

**12.8 Yapay zekâ görünürlüğü**
- Amaç: Bahsedilme ve kaynak gösterilme; rakiplerle pay.
- Kararlar — **Ölçüm & Takip** (`yz_monitor`, 1): İzleme
- Veri: Ahrefs Brand Radar / Semrush AI Visibility · Bing AI Performance

**12.9 Ücretli reklamlar özeti**
- Amaç: Kanal bazında harcama, sonuç, reklam getirisi.
- Kararlar — **Ölçüm & Raporlama** (`mk_measure`, 2): Ölçülecek Veriler, Reklam KPI Seti
- Atıf: Reklam Ortak Kuralları (`mk_ads`)
- Veri: Google Ads MCP · Meta (Windsor.ai / Supermetrics) · LinkedIn · TikTok

**12.10 Kanal ayrıntısı** · *Seçili her reklam kanalı için bir slayt*
- Amaç: Kampanya, reklam grubu, arama terimi, kreatif ayrıntısı.
- Kararlar — **Google Ads Kampanyaları** (`ip_gads`, 1): Google Ads Kampanyaları
- Kararlar — **Meta Ads Kampanyaları** (`ip_meta`, 3): Hedef Kitle, Lead Yeri ve Ön Koşullar, Meta Kampanyaları ve Bütçe, Meta Kreatifleri
- Veri: ilgili reklam platformu

**12.11 Pazar yeri satışları ve reklamları**
- Amaç: Pazar yeri bazında satış, ciro, reklam.
- Atıf: Pazaryeri Mağazalarım (`si_sellers`)
- Veri: pazar yeri satıcı paneli dışa aktarımı

**12.12 Organik sosyal medya**
- Amaç: Takipçi, erişim, etkileşim, en iyi gönderiler.
- Atıf: Sosyal Medya (`mk_social`)
- Veri: Metricool · platform panelleri

**12.13 E-posta ve SMS**
- Amaç: Gönderim, tıklama, abonelikten çıkma, ciro.
- Atıf: Mailing (`mk_mail`), SMS (`mk_sms`)
- Veri: Mailchimp / Brevo / Klaviyo / HubSpot

**12.14 İçerik üretimi**
- Amaç: Planlanan ve yayımlanan içerikler, performansları.
- Kararlar — **Ölçüm** (`ip_measure`, 4): Hedefler ve Başlangıç, Dönüşüm Olayı Eşlemesi, UTM Bağlantıları, Rapor Takvimi
- Atıf: Blog Yazıları (`ip_blog`), Sosyal Paylaşımlar (`ip_social`)

**12.15 Satış hunisi**
- Amaç: Talep → nitelikli → teklif → kazanılan; kaybedilen rakip ve neden; talep ayına göre görünüm.
- Kararlar — **CRM ve Satış Süreci** (`biz_crm`, 10): CRM — Ücretsiz Katman Özellikleri, CRM — Ücretli Katman Özellikleri, Lead Kaynakları, Toplu İçe Aktarma Kuralları, Satış Hunisi (Pipeline) Modeli, Lead Atama ve Dağıtım Kuralı, Lead Puanlama, Mükerrer ve Spam Kontrolü, Aktivite, Teklif ve Müşteri Zaman Çizelgesi, Dış CRM Senkronu, Senkron Yönü ve Çakışma Kuralı
- Kararlar — **Ölçüm & Raporlama** (`mk_measure`, 1): Metrik Sözlüğü
- Veri: CRM MCP (yalnız toplu sayılar)

**12.16 Marka dinleme**
- Amaç: Bahsedilme, duygu, öne çıkan haberler.
- Kararlar — **Marka ve Sektör Dinleme** (`mk_listen`, 7): Marka ve Sektör Dinleme, Dinleme Araçları, Dinlenecek Konular, Dinlenecek Kaynaklar, Uyarılar ve Kriz Akışı, Dinleme Raporu, Dinlemede Veri ve Hukuk Kuralları
- Veri: Brand24 / Mention / Meltwater

**12.17 Rakip bülteni**
- Amaç: Ayın rakip hamleleri (Rakip Analizi’nden kısa).
- Atıf: Rakip Reklam ve Sosyal Medya Takibi (`rv_ads`), Rakip Analizi (`mk_comp`)

**12.18 Bütçe: plan ve harcanan**
- Amaç: Kanal bazında bütçe kullanımı, yeniden dağıtma önerisi.
- Kararlar — **Bütçe Yeniden Dağıtma Kuralları** (`vp_realloc`, 12): Bütçe Yeniden Dağıtma, Kaydırmanın Ölçütü, Kanal Hedefleri, Kesinti Eşiği, Üst Üste Kaç Ay, Bir Seferde En Çok Kaydırma, Kaydırma Kuralları, Kaydırmayı Kim Onaylar, Bütçe Kaydırma Kaydı, Bütçe Kesilirse, Kesinti Öncelik Sırası, En Düşük Çalışma Bütçesi
- Atıf: Bölgeler ve Bütçe Senaryoları (`vp_geo_budget`)
- Veri: reklam faturaları

**12.19 Kampanyalar ve özel günler**
- Amaç: Ay içindeki kampanyaların sonuçları.
- Atıf: Kampanya, İndirim ve Lansman Takvimi (`vp_promos`), Özel Gün Listesi (`ip_days`)

**12.20 Bilinirlik ölçümü**
- Amaç: Marka araması, doğrudan trafik, erişim (bilinirlik kampanyası varsa).
- Kararlar — **Bilinirlik Ölçümü ve Takip** (`vp_aw_measure`, 4): Bilinirlik Göstergeleri, Brand Lift Çalışmaları, Yıllık Bilinirlik Hedefleri, Aylık Bilinirlik: Hedef ve Gerçekleşen
- Veri: Search Console (marka sorguları) · GA4 (Google Analytics MCP)

**12.21 Geçen ayın sözleri**
- Amaç: Önceki raporun “gelecek ay” maddeleri: yapıldı / kısmen / yapılmadı ve nedeni.
- Veri: Rapor Kaydı

**12.22 Öğrenilenler**
- Amaç: Testlerin ve değişikliklerin sonuçları.
- Kararlar — **Reklam Katkısı (Artış) Testleri** (`vp_lift`, 3): Artış Testi Türleri, Artış Testi Kuralları, Artış Testi Planı
- Atıf: Açılış Sayfaları ve Test Planı (`vp_lp`)

**12.23 Gelecek ay planı**
- Amaç: Taahhütler; Rapor Kaydı’na yazılır.

**12.24 Onay bekleyen kararlar**
- Amaç: Bütçe, kanal, kampanya kararları.

**12.25 Eksik veri ve notlar**
- Amaç: [VERİ YOK] bölümleri, modellenmiş veri, araçlar arası farklar.

**12.26 Ek: metrik sözlüğü**
- Amaç: Bu raporda geçen metriklerin tanımı ve formülü.
- Kararlar — **Ölçüm & Raporlama** (`mk_measure`, 4): Metrik Sözlüğü, UTM Standardı, UTM Kampanya Adı, Dönüşüm Olayları

## 13. Ürün Performans Raporu <a id="13-urunperf"></a>

- **Okuyucu:** Yönetim, pazarlama, satış · **Sıklık:** Her ay (aylık raporla aynı veri kaydı) · **Gizlilik:** İç kullanım · **Kurumsal kimlik:** [uygulanır](#ortak-kurumsal-kimlik-paketi)

**13.1 Özet**
- Amaç: Toplam ciro, en iyi ve en zayıf 5 ürün, ürün hedeflerine göre durum.
- Kararlar — **Ürün ve Hizmet Öncelikleri** (`vp_products`, 2): Ürün / Hizmet Öncelikleri, Önceliğin Plana Yansıması

**13.2 Ürün portföy tablosu**
- Amaç: Gösterim → görüntüleme → sepet / talep → ödeme / teklif → satış → ciro; değişimler.
- Kararlar — **İşletme & Pazar** (`oc_market`, 1): Ürün / Hizmet Listesi
- Kararlar — **Ürün ve Hizmetler** (`ip_products`, 1): Ürün ve Hizmet Kayıtları
- Veri: Search Console + Merchant Center · GA4 e-ticaret olayları · CRM · sipariş sistemi

**13.3 Ürün hunisi** · *A önceliğindeki her ürün için bir slayt*
- Amaç: Adımlar arası dönüşüm, en büyük kayıp, olası nedenler, aksiyon.
- Veri: GA4 e-ticaret olayları (ürün kimliğiyle) · sipariş sistemi

**13.4 Ürün konumu matrisi**
- Amaç: Görüntüleme × dönüşüm; dört bölgede öneri.

**13.5 Kanal × ürün**
- Amaç: Hangi kanal hangi ürünü sattı.
- Veri: sipariş sistemi (UTM) · CRM (ilk temas)

**13.6 Ciro yoğunlaşması**
- Amaç: Cironun %80’ini getiren ürünler.

**13.7 Ürün bazında reklam verimliliği**
- Amaç: Harcama, reklam getirisi, katkı payı (marjla).
- Atıf: Ürün ve Hizmet Öncelikleri (`vp_products`)
- Veri: Google Ads ürün raporu · Meta katalog kırılımı · pazar yeri reklam paneli

**13.8 Kapasite, stok ve sezon uyarıları**
- Amaç: Kapasitesi dolu ürünün reklamı, sezon dışı ürünler.
- Atıf: Ürün ve Hizmet Öncelikleri (`vp_products`)

**13.9 Ürün bazında aksiyonlar**
- Amaç: Dijital Pazarlama Sunumu ve Aktivite Planı’na aktarılır.

## 14. Yatırımcı Sunumu <a id="14-yatirimci"></a>

- **Okuyucu:** Yatırımcı · **Sıklık:** Gerektiğinde; yatırım sonrası aylık / çeyreklik bilgilendirme notu · **Gizlilik:** Gizli · **Kurumsal kimlik:** [zorunlu](#ortak-kurumsal-kimlik-paketi)

**14.1 Kapak ve tek cümlelik özet**
- Amaç: Ne yapıyoruz, kime, neden şimdi.
- Kararlar — **Proje Özü** (`project_brief`, 3): Proje Tanımı, Sektör, Hizmet Coğrafyası

**14.2 Problem**
- Amaç: Çözülen problem ve büyüklüğü.
- Kararlar — **Proje Özü** (`project_brief`, 2): Projenin Nedeni, Çözülecek Problemler

**14.3 Çözüm ve ürün**
- Amaç: Ürün / hizmetler, nasıl çalışır.
- Atıf: İşletme & Pazar (`oc_market`), Ürün & Hizmet Tanıtımı (`mk_prod`)

**14.4 Pazar büyüklüğü**
- Amaç: Toplam, ulaşılabilir ve hedeflenen pazar; yöntem ve kaynak.
- Veri: yeni karar: pazar büyüklüğü yöntemi

**14.5 İş modeli**
- Amaç: Gelir modeli, fiyatlama, birim ekonomisi.
- Kararlar — **Proje Özü** (`project_brief`, 1): İş Modeli
- Kararlar — **Abonelik, Paket ve Üyelik Planları** (`biz_subscription`, 6): Plan ve Hak Modeli, Deneme Süresi, Tahsilat, Başarısız Ödeme ve Faturalama, Plan Değişikliği, İptal ve Askıya Alma, Abonelik Sözleşmesi, Yenileme ve Bildirimler, Tekrarlayan Ödeme Sağlayıcısı

**14.6 Büyüme göstergeleri**
- Amaç: Ciro, büyüme, müşteri, müşteri edinme maliyeti, yaşam boyu değer.
- Veri: muhasebe / sipariş sistemi · CRM · reklam faturaları

**14.7 Rekabet**
- Amaç: Konum haritası ve fark (Rakip Analizi’nden).
- Atıf: Rakip Analizi (`mk_comp`)

**14.8 Pazara giriş planı**
- Amaç: Kanallar ve büyüme planı (Dijital Pazarlama Sunumu’ndan).
- Atıf: Pazarlama Planı & Hedefler (`mk_plan`)

**14.9 Ekip**
- Amaç: Kurucular ve kilit roller.
- Kararlar — **İş Gücü & Roller** (`mk_labor`, 5): Emek Takibi, Süre Birimi, Maliyet Hesabı, Saat Ücreti (TL), Roller

**14.10 Finansal projeksiyon**
- Amaç: 3–5 yıl gelir ve gider varsayımları.
- Veri: yeni karar: finansal projeksiyon

**14.11 Yatırım talebi ve kullanımı**
- Amaç: Tutar, aşama, fonların kullanımı, kilometre taşları.
- Veri: yeni karar: yatırım aşaması, tutar, kullanım

**14.12 Kapanış ve iletişim**
- Atıf: İletişim & Adres (`oc_contact`)

## Ters dizin: bölüm → belgeler

| Bölüm | Karar | Kararları listeleyen belgeler | Atıf yapan belgeler |
|---|---|---|---|
| Proje Özü (`project_brief`) | 10 | web, yatirimci | marka |
| Proje (`project`) | 8 | web | — |
| Proje Geneli Kurallar (`global_rules`) | 10 | web | — |
| Kurumsal Kimlik (`brand`) | 31 | web | kreatif, marka |
| Sayfa Tasarım Stili (`design_style`) | 10 | web | — |
| Tasarım Parametreleri (`design_params`) | 10 | web | — |
| Tema, Hareket & Tasarım (`design_approach`) | 9 | web | — |
| Site İçerik Standartları (`public`) | 8 | web | — |
| Erişilebilirlik (`accessibility`) | 6 | web | — |
| CMS Yönetim Paneli (`cms`) | 10 | web | — |
| Medya (`media`) | 1 | web | — |
| Çok Dillilik (`i18n`) | 10 | web | seo |
| E-Ticaret, Rezervasyon ve Eğitim Modülleri (`biz_core`) | 7 | web | urun |
| Pazar Yeri (Çok Satıcılı) Modülü (`biz_marketplace`) | 14 | web | — |
| İlan Portalı ve EİDS Doğrulaması (`biz_listings`) | 10 | web | satis |
| CRM ve Satış Süreci (`biz_crm`) | 10 | aylik, web | rakip, satis |
| Destek Talebi ve Bilgi Bankası (`biz_ticket`) | 5 | web | — |
| Anket, NPS ve Geri Bildirim (`biz_survey`) | 5 | web | — |
| Abonelik, Paket ve Üyelik Planları (`biz_subscription`) | 6 | urun, web, yatirimci | — |
| Online Danışmanlık Satışı (`biz_consulting`) | 10 | web | — |
| E-Fatura ve E-Arşiv Entegrasyonu (`biz_einvoice`) | 12 | web | — |
| Kurum Sertifikaları (`biz_certificates`) | 5 | web | marka, urun |
| Bildirim Merkezi (`biz_notify`) | 9 | web | — |
| E-posta Aboneliği ve Toplu Gönderim (`biz_mailing`) | 5 | dijital, web | — |
| Sosyal Medya Paylaşım Modülü (`biz_social`) | 3 | web | — |
| Pazarlama Otomasyonu ve Müşteri Yolculukları (`biz_automation`) | 6 | dijital, web | — |
| Teknik SEO (`seo`) | 12 | seo | dijital, web |
| İçerik & Semantik SEO (`seo_content`) | 9 | seo | urun |
| Yapısal Veri (Schema) (`schema`) | 5 | seo | web |
| AI Arama (GEO / AIO) (`geo`) | 3 | seo | web |
| Yerel SEO (`local`) | 8 | seo | web |
| Hedef Arama Motorları (`se_scope`) | 1 | seo | — |
| Bing (Microsoft) (`se_bing`) | 1 | seo | — |
| Yandex (`se_yandex`) | 1 | seo | — |
| Diğer Arama Motorları (`se_other`) | 3 | seo | — |
| Analitik (`analytics`) | 5 | aylik, web | — |
| Teknoloji Yığını (`stack`) | 11 | web | — |
| Programlama Dilleri (`languages`) | 4 | web | — |
| Mimari & Kodlama Yaklaşımı (`architecture`) | 3 | web | — |
| Panel & Portal Mimarisi (`panels`) | 23 | web | — |
| İş Akışları ve Onay Mekanizmaları (`approvals`) | 17 | web | — |
| Ön Yüz (Frontend) Mimarisi (`frontend_arch`) | 3 | web | — |
| Mobil Uygulama (`mobile_app`) | 8 | web | — |
| Arka Uç (Backend) Mimarisi (`backend_arch`) | 2 | web | — |
| API Standartları (`api_standards`) | 2 | web | — |
| Veritabanı (`database`) | 9 | web | — |
| Veritabanı Mühendisliği (`db_engineering`) | 13 | web | — |
| Hata Yönetimi, Loglama & Hata İzleme (`error_logging`) | 4 | web | — |
| Kod Stili & İsimlendirme (`code_standards`) | 3 | web | — |
| Alan Adı & DNS (`domain`) | 6 | web | — |
| Barındırma & Yayın (`hosting`) | 3 | web | — |
| CDN & Önbellek (`cdn`) | 11 | web | — |
| Cloudflare (`cloudflare`) | 8 | web | — |
| E-posta Altyapısı (`mail`) | 11 | web | — |
| Dosya & Depolama Mimarisi (`storage`) | 7 | web | — |
| Ortam & Yapılandırma (`env_config`) | 2 | web | — |
| Arka Plan İşleri & Otomasyon (`jobs`) | 5 | web | — |
| Hizmet ve Veri İşleyen Kaydı (`service_registry`) | 1 | web | — |
| Üyelik & Giriş (`membership`) | 29 | web | — |
| Kimlik Doğrulama & Güvenlik (`auth`) | 9 | web | — |
| Güvenlik Mühendisliği (`security_eng`) | 4 | web | — |
| Penetrasyon (Sızma) Testi (`pentest`) | 13 | web | — |
| KVKK, Çerez ve Açık Rıza Yönetimi (`privacy`) | 14 | web | — |
| Performans & Hizmet Seviyesi (`performance`) | 9 | web | seo |
| Test, Kalite & Tamamlanma (`testing`) | 4 | web | — |
| Kaynak Kontrolü & Git Akışı (`source`) | 11 | web | — |
| Geliştirme Kuralları & Dokümantasyon (`documentation`) | 4 | web | — |
| Canlıya Çıkış (`golive`) | 4 | web | — |
| Gözlemlenebilirlik & İzleme (`observability`) | 3 | web | — |
| Yedek & Felaket Kurtarma (`backup_recovery`) | 11 | web | — |
| Pazarlama Planı & Hedefler (`mk_plan`) | 6 | aktivite, dijital | yatirimci |
| Hedef Kitle (`mk_target`) | 14 | marka | dijital |
| Ürün & Hizmet Tanıtımı (`mk_prod`) | 12 | urun | dijital, marka, yatirimci |
| İçerik Stratejisi (`mk_content`) | 8 | icerik | dijital |
| Mesaj & Metin Standardı (`mk_message`) | 4 | icerik, marka | — |
| Blog Yazı Standardı (`mk_blog`) | 11 | icerik | — |
| Sosyal Medya (`mk_social`) | 23 | dijital | aylik |
| Sunum (`mk_deck`) | 7 | satis | — |
| Hizmet Tanıtım Föyü (`mk_flyer`) | 6 | urun | — |
| Fiyat Teklifi (`mk_quote`) | 12 | satis | urun, web |
| Özel Günler (`mk_days`) | 4 | dijital | — |
| Mailing (`mk_mail`) | 12 | dijital | aylik |
| SMS (`mk_sms`) | 11 | dijital | aylik |
| Podcast (`mk_podcast`) | 10 | dijital | — |
| Etkinlikler (`mk_events`) | 6 | dijital | — |
| Basın Bülteni & Medya İlişkileri (`mk_pr`) | 6 | dijital | — |
| Trendyol: Satış ve Reklam (`mk_mp_trendyol`) | 6 | satis | dijital |
| Hepsiburada: Satış ve Reklam (`mk_mp_hepsiburada`) | 5 | satis | — |
| N11: Satış ve Reklam (`mk_mp_n11`) | 5 | satis | — |
| Çiçeksepeti: Satış ve Reklam (`mk_mp_ciceksepeti`) | 5 | satis | — |
| Pazarama: Satış ve Reklam (`mk_mp_pazarama`) | 5 | satis | — |
| PttAVM: Satış ve Reklam (`mk_mp_pttavm`) | 5 | satis | — |
| İdefix: Satış ve Reklam (`mk_mp_idefix`) | 5 | satis | — |
| Dolap: Satış ve Öne Çıkarma (`mk_mp_dolap`) | 3 | satis | — |
| Amazon: Satış ve Reklam (`mk_amazon`) | 5 | satis | dijital |
| Etsy: Satış ve Reklam (`mk_etsy`) | 4 | satis | — |
| eBay: Satış ve Reklam (`mk_mp_ebay`) | 5 | satis | — |
| İlan Portalları ve Hizmet Platformları (`mk_sales_portals`) | 7 | satis | — |
| letgo: İlan ve Satış (`mk_mp_letgo`) | 3 | satis | — |
| Udemy: Eğitmen Hesabı ve Satış (`mk_edu_udemy`) | 3 | satis | — |
| Boenstitü: Eğitmen Başvurusu ve Gelir (`mk_edu_boenstitu`) | 3 | satis | — |
| Unicourse: İş Birliği ve İçerik (`mk_edu_unicourse`) | 3 | satis | — |
| Youthall Akademi: Eğitmen Başvurusu ve Eğitim (`mk_edu_youthall_akademi`) | 3 | satis | — |
| Techcareer.net: Bootcamp Eğitmenliği (`mk_edu_techcareer`) | 2 | satis | — |
| Skillshare: Eğitmen Hesabı ve Telif (`mk_edu_skillshare`) | 3 | satis | — |
| Domestika: Kurs Önerisi ve Eğitmenlik (`mk_edu_domestika`) | 3 | satis | — |
| Coursera: Kurumsal İçerik Ortaklığı (`mk_edu_coursera`) | 3 | satis | — |
| LinkedIn Learning: Eğitmen Başvurusu (`mk_edu_linkedinlearning`) | 3 | satis | — |
| Teachable: Okul Hesabı ve Satış (`mk_edu_teachable`) | 3 | satis | — |
| Thinkific: Okul Hesabı ve Satış (`mk_edu_thinkific`) | 3 | satis | — |
| Kajabi: Okul Hesabı ve Satış (`mk_edu_kajabi`) | 3 | satis | — |
| Podia: Okul Hesabı ve Satış (`mk_edu_podia`) | 3 | satis | — |
| Gumroad: Okul Hesabı ve Satış (`mk_edu_gumroad`) | 3 | satis | — |
| Upwork: Satış ve İşe Alım (`mk_fl_upwork`) | 2 | satis | — |
| Fiverr: Satış ve İşe Alım (`mk_fl_fiverr`) | 2 | satis | — |
| Freelancer.com: Satış ve İşe Alım (`mk_fl_freelancer`) | 2 | satis | — |
| Bionluk: Satış ve İşe Alım (`mk_fl_bionluk`) | 2 | satis | — |
| Toptal: Satış ve İşe Alım (`mk_fl_toptal`) | 2 | satis | — |
| Malt: Satış ve İşe Alım (`mk_fl_malt`) | 2 | satis | — |
| Contra: Satış ve İşe Alım (`mk_fl_contra`) | 2 | satis | — |
| PeoplePerHour: Satış ve İşe Alım (`mk_fl_peopleperhour`) | 2 | satis | — |
| Behance: Satış ve İşe Alım (`mk_fl_behance`) | 2 | satis | — |
| Dribbble: Satış ve İşe Alım (`mk_fl_dribbble`) | 2 | satis | — |
| Özel Ders Alanı: Eğitmen Profili ve Dersler (`mk_tut_ozeldersalani`) | 2 | satis | — |
| Mentural: Mentor İlanı ve Görüşmeler (`mk_tut_mentural`) | 2 | satis | — |
| kariyer.net: İşveren Hesabı ve İlanlar (`mk_job_kariyernet`) | 3 | satis | — |
| Yenibiris: İşveren Hesabı ve İlanlar (`mk_job_yenibiris`) | 3 | satis | — |
| Secretcv: İşveren Hesabı ve İlanlar (`mk_job_secretcv`) | 3 | satis | — |
| Eleman.net: İşveren Hesabı ve İlanlar (`mk_job_elemannet`) | 3 | satis | — |
| Indeed: İşveren Hesabı ve İlanlar (`mk_job_indeed`) | 3 | satis | — |
| Glassdoor: İşveren Hesabı ve İlanlar (`mk_job_glassdoor`) | 3 | satis | — |
| Youthall: İşveren Hesabı ve İlanlar (`mk_job_youthall`) | 3 | satis | — |
| Reklam Ortak Kuralları (`mk_ads`) | 10 | dijital | aylik |
| Google Ads (`mk_gads`) | 9 | dijital | — |
| Meta Ads (`mk_meta`) | 9 | dijital | — |
| TikTok Ads (`mk_tt`) | 8 | dijital | — |
| Ölçüm & Raporlama (`mk_measure`) | 8 | aylik, kurulum | dijital |
| Marka ve Sektör Dinleme (`mk_listen`) | 7 | aylik, rakip | — |
| Araç Seçimi & Hesap Yönetimi (`mk_st_scope`) | 4 | aylik, seo | — |
| Proje Kurulumu & Doğrulama (`mk_st_setup`) | 3 | seo | — |
| Site Denetimi (Tarama) Ayarları (`mk_st_audit`) | 3 | seo | — |
| Sıralama Takibi (`mk_st_rank`) | 4 | aylik, rakip, seo | — |
| Anahtar Kelime, Rakip & Backlink Analizi (`mk_st_research`) | 2 | rakip, seo | — |
| Raporlama & Claude Bağlantısı (MCP / API) (`mk_st_report`) | 2 | aylik, seo | — |
| Yayım & Dağıtım (`mk_dist`) | 4 | icerik | — |
| İş Akışı & Onay (`mk_flow`) | 5 | dijital | — |
| Hukuk Değerlendirmesi (`mk_legal`) | 5 | dijital | — |
| İş Gücü & Roller (`mk_labor`) | 5 | dijital, yatirimci | — |
| Denetim Kapsamı (`au_scope`) | 12 | seo | — |
| Tarama & Dizine Ekleme (`au_crawl`) | 1 | seo | — |
| Sayfa İçi SEO & İçerik (`au_onpage`) | 1 | seo | — |
| Yapısal Veri & Arama Görünümü (`au_serp`) | 1 | seo | — |
| Performans & Sayfa Deneyimi (`au_perf`) | 2 | seo | — |
| Uluslararası & Yerel SEO (`au_intl`) | 1 | seo | — |
| AI Arama (GEO / AIO) Görünürlüğü (`au_geo`) | 2 | seo | — |
| Otorite & Bağlantı (`au_offpage`) | 1 | seo | — |
| Ölçüm & Search Console Verisi (`au_data`) | 2 | seo | — |
| Denetim Raporu & Prompt (`au_report`) | 10 | seo | — |
| Denetim Bulguları (`au_findings`) | 0 | — | seo |
| Kapsam, Hesaplar & Erişim (`gg_scope`) | 3 | kurulum | — |
| Google Cloud Projesi, Faturalandırma & API'ler (`gg_cloud`) | 9 | kurulum | — |
| Onay Modu (Consent Mode v2) (`gg_consent`) | 3 | kurulum | dijital |
| Google Tag Manager (`gg_gtm`) | 2 | kurulum | — |
| Google Analytics 4 (`gg_ga4`) | 4 | kurulum | — |
| Search Console (`gg_gsc`) | 2 | seo | aylik |
| Google Ads Hesap Kurulumu (`gg_ads`) | 5 | kurulum | — |
| Merchant Center (`gg_mc`) | 2 | kurulum | — |
| Google İşletme Profili (`gg_gbp`) | 2 | seo | — |
| Data Studio (Looker Studio) (`gg_looker`) | 2 | kurulum | — |
| Kurulum Planı & Talimat (`gg_report`) | 2 | kurulum | — |
| Kapsam, İşletme Portföyü & Erişim (`mt_scope`) | 3 | kurulum | — |
| Rıza, KVKK & Ticari İleti (`mt_consent`) | 3 | dijital | — |
| Meta Pikseli & Conversions API (`mt_pixel`) | 3 | kurulum | dijital |
| Facebook Sayfası (`mt_page`) | 2 | dijital | — |
| Instagram Profesyonel Hesap (`mt_ig`) | 3 | dijital | — |
| WhatsApp Business (`mt_wa`) | 4 | dijital | — |
| Meta Reklam Hesabı Kurulumu (`mt_ads`) | 3 | kurulum | — |
| Katalog & Commerce Manager (`mt_catalog`) | 2 | kurulum | — |
| Kurulum Planı & Talimat (`mt_report`) | 2 | kurulum | — |
| Kapsam & Hazırlık (`yz_scope`) | 2 | dijital | — |
| ChatGPT'de İşletme (Business Hub) (`yz_chatgpt`) | 4 | dijital | — |
| ChatGPT Reklamları (`yz_ads`) | 2 | dijital | — |
| Yapay Zekâ ile Alışveriş & Ürün Beslemeleri (`yz_shop`) | 2 | dijital | — |
| Google, Microsoft, Apple, Perplexity & Meta (`yz_platforms`) | 5 | dijital | — |
| Yapay Zekâ Tarayıcıları & İçerik İzinleri (`yz_crawlers`) | 3 | seo | — |
| Sitedeki Yapay Zekâ Asistanı (`yz_assistant`) | 2 | dijital | — |
| Ölçüm & Takip (`yz_monitor`) | 1 | aylik, rakip, seo | — |
| Kurulum Planı & Talimat (`yz_report`) | 1 | kurulum | — |
| Plan & Dönem (`ip_plan`) | 11 | icerik | — |
| Ürün ve Hizmetler (`ip_products`) | 1 | urun, urunperf | — |
| Blog Yazıları (`ip_blog`) | 1 | icerik | aylik |
| Sosyal Paylaşımlar (`ip_social`) | 1 | icerik | aylik |
| Takvim (`ip_calendar`) | 0 | — | icerik |
| Özel Gün Listesi (`ip_days`) | 1 | icerik | aylik |
| Mail Kayıtları (`ip_mail`) | 1 | icerik | — |
| Etkinlik Kayıtları (`ip_events`) | 1 | icerik | — |
| Google Ads Kampanyaları (`ip_gads`) | 1 | aylik, icerik | — |
| Meta Ads Kampanyaları (`ip_meta`) | 3 | aylik, icerik | — |
| Ölçüm (`ip_measure`) | 4 | aylik, icerik | — |
| Hukuk & İş Gücü (`ip_legal`) | 3 | icerik | — |
| Dışa Aktarım (`mk_planfile`) | 0 | — | icerik |
| Kapsam & Marka Çizgisi (`kt_scope`) | 5 | kreatif | — |
| Kompozisyon, Izgara & Güvenli Alan (`kt_layout`) | 5 | kreatif | — |
| Kreatif Tipografi & Renk Kullanımı (`kt_typecolor`) | 4 | kreatif | marka |
| Grafik Dil & Marka Öğeleri (`kt_graphic`) | 4 | kreatif | marka |
| Fotoğraf & Görsel Yönetimi (`kt_photo`) | 5 | kreatif | marka |
| Hareket, Video & Ses Kimliği (`kt_motion`) | 6 | kreatif | — |
| Video Üretimi (`mk_video`) | 10 | kreatif | — |
| Sosyal Medya Kreatif Şablonları (`kt_social`) | 4 | kreatif | — |
| Dijital Reklam, E-posta & Web Görselleri (`kt_digital`) | 5 | kreatif | — |
| Basılı Materyaller & Mekân Uygulamaları (`kt_print`) | 5 | kreatif | — |
| Tasarım Teslim Standardı (`mk_production`) | 10 | kreatif | — |
| Brief & Görsel Üretimi (`mk_creative`) | 8 | kreatif | — |
| Şablon Sistemi, Onay & Kalite Kontrol (`kt_gov`) | 7 | kreatif | — |
| Kreatif Kılavuz & Çıktılar (`kt_report`) | 1 | kreatif | — |
| Rakip Listesi (`oc_rivals`) | 1 | rakip | — |
| Rakip Analizi (`mk_comp`) | 9 | rakip | aylik, marka, satis, yatirimci |
| Rakip Reklam ve Sosyal Medya Takibi (`rv_ads`) | 7 | rakip | aylik |
| SEO'da Rakip Karşılaştırması (`rv_seo`) | 2 | rakip, seo | — |
| Rakip Aksiyonları (`ip_rivals`) | 1 | aktivite, rakip | — |
| Satış Hedef Kitleleri (`si_scope`) | 1 | satis | — |
| İdeal Müşteri Profili ve Hedef Hesaplar (`si_icp`) | 9 | satis | dijital |
| Tüketici Hedef Profili (B2C) (`si_b2c_icp`) | 5 | satis | dijital |
| Satın Alma Sinyalleri ve Tetikleyiciler (`si_signals`) | 12 | satis | — |
| Aday Bulma Araçları ve Soğuk Erişim Kuralları (`mk_prospect`) | 5 | satis | — |
| Veri Zenginleştirme ve Doğrulama (`si_enrich`) | 4 | satis | — |
| Tüketici Satışı ve İzinli Veri (`si_b2c`) | 5 | satis | — |
| Kamu Satışı ve İhale Takibi (`si_b2g`) | 4 | satis | — |
| Bayi ve İş Ortağı Kanalı (`si_channel`) | 3 | satis | — |
| Pazaryeri Mağazalarım (`si_sellers`) | 3 | satis | aylik, dijital, urun |
| İlan ve Hizmet Portallarım (`si_portals`) | 3 | satis | urun |
| Freelancer Platformlarım (`si_freelance`) | 3 | satis | — |
| Online Eğitim Platformlarım (`si_edu`) | 3 | satis | — |
| Özel Ders ve Mentorluk Platformlarım (`si_tutoring`) | 3 | satis | — |
| İşe Alım Platformlarım (`si_hiring`) | 6 | satis | — |
| Bağışçı Geliştirme (`si_donors`) | 2 | satis | — |
| Soğuk Erişim Dizileri ve Ölçüm (`si_outreach`) | 9 | satis | — |
| Satış Oyun Kitabı ve Claude Talimatları (`si_playbook`) | 1 | satis | — |
| Potansiyel Müşteri Adayları (`si_leads`) | 1 | satis | — |
| Şirket ve Dizin Profilleri (`si_profiles`) | 2 | satis | — |
| LinkedIn Sayfası (`ln_page`) | 4 | dijital | — |
| Hesap, Sayfa ve Erişim (`ln_account`) | 2 | satis | — |
| Kampanya Hedefleri, Yapısı ve Bütçe (`ln_campaign`) | 6 | dijital | — |
| Hedefleme ve Kitleler (`ln_targeting`) | 5 | dijital | — |
| Reklam Türleri ve Kreatif (`mk_li`) | 4 | dijital | — |
| Lead Gen Form ve CRM (`ln_leadgen`) | 3 | dijital | — |
| Ölçüm: Insight Tag ve Conversions API (`ln_measure`) | 4 | kurulum | dijital |
| Test ve Optimizasyon (`ln_optimize`) | 1 | dijital | — |
| Uygulama Promptu (`ln_report`) | 2 | kurulum | — |
| Kapsam, Hedefler ve Döngü (`vp_scope`) | 13 | aylik, dijital | aktivite |
| Ürün ve Hizmet Öncelikleri (`vp_products`) | 2 | urun, urunperf | dijital, rakip |
| Kampanya, İndirim ve Lansman Takvimi (`vp_promos`) | 3 | aktivite, dijital | aylik |
| Veri Kaynakları ve Kalite (`vp_data`) | 4 | seo | — |
| Satın Alma Niyeti ve Puanlama (`vp_intent`) | 4 | seo | — |
| Kelime Fırsatları ve Eşikler (`vp_kw`) | 5 | seo | — |
| Rakip İçerik Açığı (`vp_gap`) | 2 | rakip, seo | — |
| Bağlantı ve Dijital PR Planı (`vp_links`) | 6 | aktivite, seo | — |
| İçerik Planı Kuralları (`vp_content`) | 9 | aktivite, icerik | dijital |
| İçerik Budama ve Birleştirme (`vp_prune`) | 5 | seo | — |
| Meta Reklam Planı (`vp_meta`) | 3 | aktivite, dijital | — |
| Google Reklam Planı (`vp_google`) | 8 | aktivite, dijital | — |
| LinkedIn ve TikTok Reklam Planı (`vp_social_ads`) | 2 | aktivite, dijital | — |
| Diğer Reklam Kanalları ve YouTube (`vp_other_ch`) | 5 | aktivite, dijital | — |
| Ortaklık ve Tavsiye Programı (`vp_partners`) | 4 | dijital | — |
| Yeniden Pazarlama ve Mevcut Müşteriler (`vp_retarget`) | 2 | dijital | — |
| Kreatif Üretim Planı (`vp_creative`) | 8 | dijital | — |
| Mevcut Müşteri ve Sadakat Planı (`vp_customers`) | 4 | dijital | — |
| Bölgeler ve Bütçe Senaryoları (`vp_geo_budget`) | 6 | aktivite, dijital | aylik |
| Çok Dilli ve Uluslararası Plan (`vp_i18n`) | 3 | aktivite, dijital | — |
| Bütçe Yeniden Dağıtma Kuralları (`vp_realloc`) | 12 | aylik, dijital | — |
| Reklam Katkısı (Artış) Testleri (`vp_lift`) | 3 | aylik, dijital | — |
| Açılış Sayfaları ve Test Planı (`vp_lp`) | 5 | dijital | aylik |
| Marka Bilinirliği: Hedef, Mesaj ve Bütçe (`vp_aw_scope`) | 5 | dijital | — |
| Kampanya Dönemleri ve Temalar (`vp_aw_periods`) | 1 | aktivite, dijital | — |
| Video ve Erişim Reklamları (`vp_aw_ads`) | 4 | dijital | — |
| Marka İçerikleri, PR, Influencer ve Etkinlik (`vp_aw_content`) | 7 | dijital | — |
| Bilinirlik Ölçümü ve Takip (`vp_aw_measure`) | 4 | aylik, dijital | — |
| Plan Takibi: Hedef ve Gerçekleşen (`vp_results`) | 3 | aktivite, aylik | — |
| Plan Onayı ve Değişiklik Kaydı (`vp_governance`) | 4 | aktivite | — |
| Riskler ve B Planı (`vp_risk`) | 5 | aktivite, dijital | — |
| Kanal Sorumluları ve Dış Kaynak (`vp_owners`) | 5 | aktivite, dijital | — |
| Fırsat Havuzu (`vp_pool`) | 1 | aktivite | — |
| Uygulama Promptları (`vp_report`) | 5 | aktivite | — |
| Kimlik & Kurum (`oc_identity`) | 21 | marka, web | dijital, satis, seo, urun |
| İletişim & Adres (`oc_contact`) | 11 | marka | urun, yatirimci |
| İşletme & Pazar (`oc_market`) | 7 | marka, urunperf | rakip, seo, urun, yatirimci |
| Marka Görünümü (`oc_brand`) | 15 | marka | — |
| Eylem Çağrısı (CTA) (`oc_cta`) | 6 | marka | urun |
| Dijital Hesaplar (`oc_accounts`) | 8 | marka | — |
| Hedef Sorgular (`oc_search`) | 1 | seo | — |

