# 13. Yıllık İçerik & Reklam Planı — modül planı (taslak)

> Durum: dört faz da uygulandı (2026-12-14): 13.1–13.8 (30 karar), 13.9 Fırsat Havuzu, 13.10 Uygulama Promptları (6 aşama, plan JSON içe aktarma), MCP önerileri (GA4, Google Ads, Semrush, Ahrefs), beklenen içerik iş yükü ve 8.13 kapasite uyarısı; 8.9 P-Max tema sınırı 50.
> İstek: geçmiş dönemin Search Console, Google Ads ve Google Analytics verisine dayanarak yıllık (ör. 2027) blog, sosyal medya ve reklam planı kurgulayan bir menü; seçimlerden uygulama promptları üretilsin. Satın almayı tetikleyen kelimelere öncelik verilsin; rakip içerik açığı ve “aranıyor ama sıralamada yokum / gerideyim” kelimeleri raporlansın; haftalık ve aylık içerik ve reklam planı çıksın.

## 1. Verilen kararlar

| Konu | Karar |
|---|---|
| Yer | Yeni ana menü **13. Yıllık İçerik & Reklam Planı** (kullanıcı kararı; dar şeritte iki satıra kırılırsa kısa etiket “13. İçerik & Reklam Planı”) (modül şeridinde 12. LinkedIn'den sonra, Dışa Aktar'dan önce) |
| Veri erişimi | MCP varsa MCP (GA4, Google Ads, Semrush / Ahrefs); yoksa prompt, hangi CSV raporunun hangi süzgeç ve dönemle indirileceğini adım adım yazar (Search Console için hazır MCP yok) |
| Çıktı | Markdown analiz raporu + 8. İçerik Planlama'nın mevcut “İçe aktar (JSON)” biçimlerinde blog, sosyal, Google Ads, Meta Ads kayıtları |
| Rakip / kelime kaynağı | Semrush / Ahrefs + Search Console sorguları + rakip sitelerin taranması + Google Ads Anahtar Kelime Planlayıcı (hepsi) |
| Dönem | Plan dönemi 8.1 Plan & Dönem'den (tek kaynak); geçmiş veri son 16 ay, aynı aylar önceki yılla kıyaslanır |
| Satın alma niyeti | Niyet sınıfı (işlem / ticari / bilgi / navigasyon) + dönüşüm verisiyle doğrulama (Ads'te dönüşüm getiren arama terimleri, GA4'te dönüşüme giden giriş sayfaları); puan = niyet + dönüşüm + hacim + mevcut sıra |
| İçerik ritmi | Pazarlama'daki sıklık kararlarından; 8.13 İş Gücü kapasitesi aşılırsa uyarı; veri yalnız hangi konunun hangi haftaya gireceğini belirler |
| Bütçe | Toplam Google Ads / Meta Ads Aylık Bütçe kararlarından; aylara mevsimselliğe göre ağırlık, yıllık toplam korunur |
| Meta rakip | Rakip mesajına karşı konumlama, rakip marka ilgi alanı (mevcutsa), benzer kitle + Advantage+, karşılaştırmalı reklam (hukuk onayı zorunlu) |
| Google rakip | Rakip URL özel segmenti, P-Max kitle sinyali, rakip marka arama kampanyası, karşılaştırma açılış sayfaları |
| P-Max | Tek kampanya, kategori başına varlık grubu |
| Promptlar | Aşamalı set, her aşama sonunda onay |
| Fırsat havuzu | Cortex'te durum takipli kayıt alanı (4.11 Denetim Bulguları gibi) |
| Eşikler | Düzenlenebilir sayı alanları, önerilen değerlerle |
| Rakip listesi | 10.1 Rakip Listesi + araçların bulduğu organik rakipler raporda ayrı öneri |
| Güncelleme | Aylık kontrol + çeyreklik yeniden plan; Yapılacaklar'da yinelenen görev ve .ics |

## 2. Menü yapısı

Menü alanı `"dataplan"` (bölümler `area:"marketing"`, `sub:"dataplan"`, grup “Yıllık İçerik & Reklam Planı”, alan öneki `vp_`). Var olan kararlar tekrar sorulmaz; bölüm başında “Bu bölümün kullandığı kararlar” kartı (refs) gösterilir.

### 13.1 Kapsam & Hedefler `vp_scope`
- `vp_channels` **Planlanacak Kanallar** (multiselect, kapı): blog, sosyal medya, Google Ads, Meta Ads. Öneri: Pazarlama › Mecralar, Reklam Kanalları, Blog Yayın Sıklığı.
- `vp_goals` **Planın Hedefi** (multiselect): lead, satış, randevu / rezervasyon, teklif talebi, kayıt. Öneri: Pazarlama › Dönüşüm Olayları.
- `vp_targets` **Yıllık Hedefler** (sütunlu matris, sayı): organik tıklama, organik dönüşüm, reklam dönüşümü, hedef CPA / ROAS. Boş bırakılabilir; prompt “veriden öner, uydurma” der.
- Bilgi kartı: plan dönemi (8.1), 8.1 boşsa eksik uyarısı.

### 13.2 Veri Kaynakları `vp_data`
- `vp_sources` **Kullanılacak Kaynaklar** (multiselect): Search Console, GA4, Google Ads, Semrush, Ahrefs, Anahtar Kelime Planlayıcı, rakip site taraması.
- `vp_access` **Erişim Yolu** (seçenekli matris: kaynak × MCP / CSV / API): varsayılanlar MCP kataloğuna göre önerilir; Search Console CSV / API.
- `vp_quality` **Veri Kalite Kontrolleri** (multiselect): marka / marka dışı sorgu ayrımı, Consent Mode modellemesi notu, (not set) ve bot trafiği, dönem eşitliği (aynı ay karşılaştırması), Search Console anonimleştirilmiş sorgu payı, Ads'te arama terimi raporunun görünmeyen payı, para birimi ve KDV.
- Prompta: her CSV için rapor yolu, süzgeç, boyut / metrik, dosya adı (`veri/gsc-sorgular-16ay.csv` gibi).

### 13.3 Niyet & Puanlama `vp_intent`
- `vp_intent_rules` **Niyet Sınıflandırma Kuralları** (multiselect): araç niyet etiketi, kalıp listesi (fiyat, satın al, teklif, en iyi, karşılaştırma, alternatif, yakınımda …), SERP özelliklerine göre (alışveriş, yerel paket), dönüşüm verisiyle doğrulama.
- `vp_triggers` **Sektöre Özel Tetikleyici Kalıplar** (metin, isteğe bağlı).
- `vp_score` **Fırsat Puanı Ağırlıkları** (sütunlu matris, sayı; toplam 100): niyet, dönüşüm kanıtı, hacim, sıra fırsatı, zorluk (ters), mevsimsellik. Toplam ≠ 100 uyarısı.
- `vp_brand_terms` **Marka Sorgularının Ayrılması** (boolean; marka adı Ortak Bilgiler'den).

### 13.4 Kelime Fırsatları `vp_kw`
- Eşikler (sayı): `vp_min_volume` en düşük aylık hacim (öneri 100), `vp_behind_range` “geride” sıra aralığı (öneri 4–20, iki sütunlu matris), `vp_not_ranking` “giremediğim” sınırı (öneri 20'den sonra ya da yok), `vp_max_kd` en yüksek zorluk (öneri 60; yalnız Semrush / Ahrefs seçiliyse).
- `vp_kw_types` **Aranacak Fırsat Türleri** (multiselect): yakın sıra (4–20), yüksek gösterim / düşük tıklama oranı, hiç sıralanmayan yüksek hacim, kanibalizasyon (aynı sorguda birden çok sayfa), düşen sayfalar (yıl karşılaştırması), Ads'te dönüşüm getiren ama organikte zayıf kelimeler, SERP özelliği fırsatları.
- Rapor: `firsatlar.json` (havuz biçimi, bkz. 13.9) + Markdown tablo.

### 13.5 Rakip İçerik Açığı `vp_gap`
- Bilgi kartı: 10.1 Rakip Listesi (tek kaynak).
- `vp_gap_methods` **Açık Analizi Yöntemleri** (multiselect): araçla kelime açığı (rakipte var / bizde yok, rakipte üstün / bizde zayıf), rakiplerin en çok trafik alan sayfaları, site haritası ve blog taraması (konu listesi), içerik türü açığı (rehber, karşılaştırma, fiyat sayfası, araç, SSS), organik rakip keşfi (10.1'de olmayanlar ayrı öneri).
- `vp_gap_limit` **Rakip Başına İncelenecek Sayfa** (sayı, öneri 200) — API birimi harcamasını sınırlar.

### 13.6 İçerik Planı `vp_content`
- Bilgi kartı: Pazarlama'daki blog ve sosyal sıklık kararları → haftalık / aylık adet; 8.13 kapasitesi ve aşım uyarısı.
- `vp_mix` **Huni Dağılımı** (sütunlu matris, %): ticari / karar içerikleri, bilgi içerikleri, marka / güven içerikleri. Öneri: satın alma niyeti önceliğine göre ticari ağırlıklı.
- `vp_new_vs_refresh` **Yeni İçerik / Güncelleme Oranı** (select).
- `vp_clusters` **Konu Kümesi Yaklaşımı** (select: ana sayfa + küme, yalnız tekil yazılar).
- `vp_social_from_blog` **Sosyal Paylaşımlar Blogdan Türesin** (boolean; 8.4'teki türetme kuralıyla).
- `vp_seasonality` **Mevsimsellik ve Özel Günler** (multiselect): veriden zirve aylar, 8.6 Özel Günler, yayın zirveden 6–8 hafta önce.
- Çıktı: haftalık takvim (ISO hafta), aylık özet; 8.3 / 8.4 JSON.

### 13.7 Meta Reklam Planı `vp_meta` (kanal seçiliyse)
- `vp_meta_comp` **Rakibe Göre Reklam** (multiselect, seçilenler): konumlama kreatifleri (10.3 rakip reklam kayıtlarından açı analizi), rakip marka ilgi alanı (her rakip için Reklam Yöneticisi'nde varlık kontrolü), benzer kitle + Advantage+, karşılaştırmalı reklam — **rakip adı, markası, logosu kullanılmadan** (Ticari Reklam Yönetmeliği m. 8, 2018 değişikliği; kullanıcı kararı 2026-12-14): adsız kıyas (“piyasadaki benzer hizmetlere göre”), objektif ve ölçülebilir özellik, iddia m. 9'a göre bağımsız raporla ispat, hukuk onayı zorunlu (8.13 hukuk listesine düşer).
- `vp_meta_cat` **Kategori Reklamları** (select: kategori başına kampanya / kategori başına reklam seti / tek kampanya + katalog).
- `vp_meta_refresh` **Kreatif Yenileme Sıklığı** (select).
- Çıktı: 8.10 JSON (kampanya, set, kreatif), aylık bütçe dağılımı.

### 13.8 Google Reklam Planı `vp_google` (kanal seçiliyse)
- `vp_search` **Arama Reklamları** (multiselect): fırsat havuzundan ticari / işlem niyetli kelimelerle reklam grupları, Ads'te dönüşüm getiren terimlerin genişletilmesi, organikte zaten 1–3. sıradaki kelimelerde test (ölçülerek), negatif liste (bilgi niyeti, iş ilanı …).
- `vp_g_comp` **Rakip Hedeflemesi** (multiselect, seçilenler): rakip URL özel segmenti — rakip sitelere benzeyen siteleri gezen kitle, rakibin ziyaretçisi değil (Demand Gen / YouTube / Display / Gmail; arama kampanyasında yok), P-Max kitle sinyali (sinyal sınır değildir), rakip marka arama kampanyası (8.9 Rakip kampanyasıyla birleşir, metinde rakip adı yok), karşılaştırma açılış sayfaları — rakip adı geçmeden “… nasıl seçilir / nelere bakılmalı” niyetine yönelik (hukuk onayı).
- `vp_pmax` **P-Max Yapısı**: kategori başına varlık grubu; her grupta en çok 50 arama teması, kitle sinyali, metin ve görsel ihtiyacı.
- Çıktı: 8.9 JSON (kampanya, grup, metin, anahtar kelime, tema), Editor CSV, aylık bütçe dağılımı.

### 13.9 Fırsat Havuzu `vp_pool` (kayıt alanı, `REC`)
- Kayıt `state.vp_pool = {v, runs[], items{FR-001: {kw, vol, pos, url, intent, conv, kd, score, type (yakın sıra / açık / kanibalizasyon …), rival, proposal (içerik önerisi), channel (blog / reklam / ikisi), st (aday / planlandı / yayınlandı / sıralamaya girdi / vazgeçildi), blog (8.3 kimliği), hist{YYYY-AA: pos}}}}`.
- İçe aktarma: `firsatlar.json` (dosyadan / yapıştırarak); aynı kimlik güncellenir; aylık kontrolde sıra geçmişi eklenir.
- Görünüm: süzgeçler (tür, niyet, durum, kanal), puana göre sıralama, “8.3'te blog taslağı aç”, “8.9'a reklam grubu ekle”.
- Sınırlar: en çok 2.000 kayıt; metinler kırpılır; bütün metin `E()` ile.

### 13.10 Uygulama Promptları `vp_report` (kararsız bölüm, dışa aktarım kartı)
Aşamalı set; her prompt bağımsız kopyalanır / indirilir, her aşama sonunda Claude rapor verir ve onay bekler:
1. **Veri toplama ve kalite kontrolü** — erişim (MCP / CSV adımları), 16 ay, kalite kontrolleri, `veri-kalite-raporu.md`.
2. **Kelime fırsatları ve rakip açığı raporu** — eşikler, puanlama, organik rakip önerisi, `firsat-raporu.md` + `firsatlar.json`.
3. **İçerik planı** — haftalık / aylık takvim, kümeler, huni dağılımı, kapasite kontrolü, 8.3 ve 8.4 JSON.
4. **Reklam planı** — Meta ve Google kurguları, mevsimsel bütçe, 8.9 ve 8.10 JSON, hukuk onayı gereken kalemler listesi.
5. **Birleştirme ve kontrol** — takvim çakışmaları, bütçe toplamı, kapasite, JSON doğrulaması.
6. **Aylık kontrol / çeyreklik yeniden plan** — sıra değişimi, dönüşüm, bütçe sapması, havuz güncellemesi.

Ortak çalışma kuralları: veri yoksa tahmin etme, araç verisi tahmindir diye işaretle, API birimi bütçesi, kişisel veri yok, rakip içerik kopyalanmaz, karşılaştırmalı ifade hukuk onayı olmadan yayınlanmaz, eskimiş bilgi resmî belgeden kontrol edilir.

## 3. Bağlantılar

- 8.1 dönem, Pazarlama sıklıkları, 8.13 kapasite, 10.1 rakipler, 10.3 rakip reklam kayıtları, Google / Meta Aylık Bütçe, Dönüşüm Olayları, Ortak Bilgiler (marka, ürün / hizmet listesi, hedef sorgular).
- Çıktı: Proje Kuralları'nda `h2.areaHead` “Yıllık İçerik & Reklam Planı”, Claude ve pazarlama promptunda bölüm, talimat dosyasında faz, Pazarlama Kararları JSON'u, Dışa Aktar (Pazarlama ve Promptlar paketleri), alan dashboard'u, Adım Adım Kılavuz, Yapılacaklar (aylık kontrol, çeyreklik plan), MCP önerisi (Semrush, Ahrefs, Google Analytics, Google Ads).
- Uyarılar (`GR_EXTRA`): dönem yok, kaynak seçili ama erişim yok, puan ağırlıkları ≠ 100, kapasite aşımı, karşılaştırmalı reklam + hukuk akışı yok, rakip listesi boş, bütçe kararı yok.

## 4. Doğrulama sonuçları (2026-12-14)

| Konu | Bulgu | Kaynak | Plana etkisi |
|---|---|---|---|
| Google özel segment | Display, Gmail, Demand Gen ve Video kampanyalarında kurulur. URL ile kurulan segment, verilen sitelere *benzeyen* siteleri gezenlere ulaşır; reklam o sitelerde çıkmaz, o sitenin ziyaretçisi hedeflenmez. Arama kampanyaları listede yok. | [About custom segments](https://support.google.com/google-ads/answer/9805516?hl=en) | “Rakip siteleri ziyaret edenlere reklam” metni: “rakip sitelere benzeyen siteleri gezen kitle”. Arama kampanyasında özel segment kullanılmaz. |
| P-Max | Geleneksel kitle hedeflemesi yok; özel segment doğrudan uygulanamaz, yalnız kitle sinyali olarak verilir (sinyal sınır değildir). Varlık grubu başına en çok 50 arama teması. Tema karakter sınırı Google Ads yardım sayfasında yazmıyor (Search Ads 360 sayfasında 80, ama o sayfa eski 25 tema sınırını yazıyor). | [About custom segments](https://support.google.com/google-ads/answer/9805516?hl=en), [Search themes in PMax](https://support.google.com/google-ads/answer/14767319?hl=en) | 13.8: P-Max'te “sinyal”, 50 tema. 8.9'daki “en çok 25 tema” kuralı Faz 1 ile birlikte 50'ye düzeltilir (kullanıcı kararı). |
| Search Console | Performans verisi 16 ay saklanır. Arayüzden dışa aktarım 1.000 satırla sınırlı; API'de günlük 50.000 satır / tür / mülk, istek başına 25.000 satır. | [Dışa aktarım](https://support.google.com/webmasters/answer/12919797?hl=en), [API ile dışa aktarım](https://support.google.com/webmasters/answer/12919192?hl=en), [Getting all your data](https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data) | CSV yolu yalnız küçük sitelerde yeterli; prompt 1.000 satır sınırını yazar ve büyük sitede API'yi (ya da Looker Studio / BigQuery toplu dışa aktarımı) önerir. |
| Meta ilgi alanları | 8 Ekim 2025'ten itibaren bazı ilgi alanları birleştirildi; etkilenen seçenekler yeni kampanyada kullanılamıyor, eski kampanyalar 15 Ocak 2026'dan sonra yayından kalktı. Marka ilgi alanlarının topluca kaldırıldığına dair resmî kayıt bulunamadı. | [Marketing API v24.0](https://developers.facebook.com/blog/post/2025/10/08/introducing-graph-api-v24-and-marketing-api-v24/) | Rakip marka ilgi alanı: her rakip için Reklam Yöneticisi'nde varlık kontrolü adımı korunur. |
| Karşılaştırmalı reklam (TR) | Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 8: 28.12.2018 değişikliğiyle (RG 30639) “rakiplere ait ürün adı, marka, logo, ticaret unvanı, işletme adı veya diğer ayırt edici unsurlara yer verilmemesi” koşulu eklendi; rakip adına izin veren 2. fıkra kaldırıldı. Diğer koşullar: yanıltıcı olmamak, haksız rekabete yol açmamak, aynı nitelik / aynı ihtiyaç, tüketiciye fayda, objektif ve doğrulanabilir özellik, kötülememek, karışıklık yaratmamak. m. 9: iddia üniversite, akredite ya da bağımsız kuruluş raporuyla ispatlanır. Takviye edici gıdada karşılaştırmalı reklam yasak. | [RG 10.01.2015](https://resmigazete.gov.tr/eskiler/2015/01/20150110-5.htm), [RG 28.12.2018](https://www.resmigazete.gov.tr/eskiler/2018/12/20181228-10.htm) — mevzuat.gov.tr'deki güncel birleşik metin açılmadı; 2018 sonrası değişiklik yapılıp yapılmadığı doğrulanamadı | Kullanıcı kararı: karşılaştırmalı reklam ve karşılaştırma sayfaları rakip adı **kullanılmadan** kurgulanır. Rakip marka kelimesine teklif vermenin hukuki durumu (marka hakkı, haksız rekabet) bu yönetmelikte düzenlenmiyor: hukuk teyidi adımı. |

## 5. Uygulama fazları

1. **Veri ve menü** — `docs/veri-plan/kaynak.py` → `veri-plan.json` → `python3 -I docs/veri-plan/vp_ekle.py <html> [--undo]` (`linkedin_ekle.py` kalıbı; en son veri betiği, `linkedin_ekle.py`'den sonra); menü alanı, numara (`MT_NUM.dataplan = 13`), kurallar, prompt bölümü, talimat fazı, JSON.
2. **Promptlar** — `v26-dataplan-core.js` + `v26-dataplan.{js,css}` → `docs/veri-plan/arayuz_ekle.py`; 13.10 kartı, aşamalı promptlar, eksik listesi.
3. **Fırsat havuzu** — kayıt alanı, içe aktarma, 8.3 / 8.9 köprüsü, aylık sıra geçmişi.
4. **Bağlantılar ve doğrulama** — Yapılacaklar, Dışa Aktar, dashboard, MCP önerisi, uyarılar; üretilen JSON'ların 8. menüye ve şablonun `dogrula.mjs`'ine girişi; başsız Chrome testleri, boş projede promptların eski sürümle bayt bayt aynılığı.

Kısıt: kaynak sayfa 25 MiB sınırına yakın; yayın kopyası `sikistir.py` ile küçülüyor, ama yeni veri küçük tutulmalı.
