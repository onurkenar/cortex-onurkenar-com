# 14. Rapor menü alanı

## Rapor menüsü — kurulum ve yapı (2026-12-16)

Kullanıcı isteği: "şimdi tüm bu süreci sistematik bir şekilde (doğru sıralama ile) cortexte yeni "Rapor" modülü açarak oluşturalım". Tasarım, ilkeler ve belge kataloğu: [docs/rapor-sunum/README.md](../rapor-sunum/README.md); tam içerik haritası `ICERIK-HARITASI.md`.

- **Menü:** ana menü 14 "Rapor" (`MT_NUM.report = 14`, İçerik Planlama'dan sonra, Dışa Aktar'dan önce). Bölümler veride `area:"marketing"` + `sub:"report"` → `KIND` / `AREA` "report"; 20 bölüm, 77 karar, 5 grup (`navGroup`): Kapsam & Standartlar (`rp_scope`, `rp_identity`), Veri & Dönem (`rp_data`, `rp_period`, `rp_products`), Sunumlar (10 `rp_d_*`), Raporlar & Planlar (`rp_d_kurulum`, `rp_d_aktivite`, `rp_d_aylik`, `rp_d_urunperf`), Promptlar & Kayıt (`rp_output`). Bölümler DATA'da Yıllık plan bölümlerinden sonra, Ortak Bilgiler'den önce (Ortak Bilgiler'in kodları 20 kaydı).
- **Uygulanan varsayılanlar** (README'deki açık kararlar, önerilen seçenekler): ayrı ana menü; `mk_deck` ve ürün listeleri ilk sürümde taşınmadı (2026-12-21'de bağlandı, aşağıda); Cortex yalnız prompt üretir (önizleme yok); 14 belgenin hepsi seçilebilir; vadeler 0–90 gün / 3–12 ay / 1–3 yıl (`rp_horizons`); varsayılan erişim sırası resmî MCP → toplayıcı → BigQuery → dosya → elle (`rp_access`), Search Console → BigQuery, reklamlar → toplayıcı; ham veri proje klasöründe; ana ürün listesi `oc_services` (2026-12-21: `rp_prod_master` kararı kaldırıldı); yeni izleme kararları `rp_tracking`'de.
- **Belge kapısı:** her `rp_d_<belge>` bölümünün alanları `showIf rp_docs ∋ <belge>`. Alanlar: `rp_<b>_parts` (slayt seçimi; seçenek etiketi = haritadaki slayt başlığı, boş = hepsi, Kapak her zaman), `rp_<b>_depth` (özet / standart / tam), `rp_<b>_freq` (aylik'te yok); ek: `rp_aylik_kpis`, `rp_aylik_promises`, `rp_rakip_format`, `rp_yatirimci_stage`, `rp_yatirimci_update`.
- **Kurumsal kimlik:** prompttaki KURUMSAL KİMLİK bloğu haritadaki 53 kimlik kararından (Ortak Bilgiler › Marka Görünümü, Kimlik, Kreatif kurallar, Sunum standardı) `rule(f)` ile; zorunlu altılı `ID_REQ` (ana / koyu / açık renk, başlık / metin fontu, logo). `rp_id_level`: outward (varsayılan; haritada `km:"zorunlu"` olan belgelerde eksik kimlikle belge üretilmez) / all / warn; zorunlu değilse nötr yedek + kapakta uyarı.
- **Prompt (`RP.md(id)`):** ROL VE GÖREV · BAĞLAM · KURUMSAL KİMLİK · DÖNEM (aylık ve ürün performansında bir önceki takvim ayı + `rp_compare`; `RP.now` testte tarihi sabitler) · VERİ (belgenin olası kaynakları + `TOOLS` listesindeki Cortex araç kararları + `rp_data` kuralları; yalnız okuma, `[VERİ YOK]`) · BELGE AYARLARI · GEÇEN AYIN SÖZLERİ (yalnız aylik; `rp_log`'da önceki döneme ait son satırın `promises`'i) · İSKELET (haritadaki kısımlar ve slaytlar; görünen + dolu kararların `rule(f)`'i, boşlar `[KARAR YOK: …]` — özet derinlikte yazılmaz, tam derinlikte satır satır) · BİÇİM VE TESLİM · KONTROL · ADIMLAR (`rp_steps`, yoksa topla / taslak / özet / eleştirel okuma; `rp_exec`). `RP.all()` seçili belgelerin hepsi.
- **Arayüz:** rehber kartları `guideHtml` sarmalanarak — `rp_scope` "Çalışma sırası" (7 adım, karara bağlantılı), `rp_d_*` belge kartı (okuyucu, sıklık, gizlilik, kimlik düzeyi, hazırlık, Kopyala / İndir / Önizle; seçilmemişse Belgeler'e bağlantı), `rp_output` "Belge promptları" (`rpOutBox`; belge başına durum rozeti Hazır / Eksikler var / Kimlik eksik, hepsi tek dosya `<marka>-rapor-promptlari.md`). `FT_TOOLS.rp_prod_map` ana listeden doldurur (`rpProdFill`, aynı adı tekrar eklemez). Uyarılar `GR_EXTRA` (t:"Rapor"): zorunlu belgede kimlik eksik, aylık raporda araç kararı yok, Ürün Performans'ta eşleme boş, aylık raporda sorumlu yok. Çekmecede `#sideReportBtn`. CSS `v26-report` (kendi `rp*` sınıfları + Yıllık plan'ın `.vpStage` / `.mkExport`).
- **Kural / prompt:** `rpRuleGroups()` / `rpPrompt()` (`RP_HEAD`, başlık "RAPOR VE SUNUM") — Proje Kuralları'nda "Rapor" başlığı İçerik Planlama'dan sonra, Claude promptunda `ipPrompt`'tan sonra, pazarlama promptunun sonunda, talimat dosyasında "Rapor ve sunum" fazı; JSON'da Pazarlama Kararları (`exOwn`); Dışa Aktar'da `rpmd` (Promptlar ve Pazarlama paketleri). Rapor kararı yokken prompt, kurallar, pazarlama promptu ve talimat dosyası öncekiyle aynı (yalnız Ortak Bilgiler kodları kaydı).
- **Betikler** (sıra önemli):
  1. `python3 -I docs/rapor-sunum/harita_uret.py` → `ICERIK-HARITASI.md`, `icerik-haritasi.json`, `rapor-haritasi.min.json` (rapor bölümlerini kapsam hesabından çıkarır; 1527 karar kapsandı).
  2. `python3 -I docs/rapor-sunum/kaynak.py` → `rapor.json` (bölüm ve alanlar; parça seçenekleri haritadan).
  3. `python3 -I docs/rapor-sunum/rapor_ekle.py <html> [--undo]` — veri zincirinin EN SONU (`eko_kod.py`'den sonra); `--undo` zincirde İLK geri alınır. Kit `DATA.reportKit`.
  4. `python3 -I docs/rapor-sunum/arayuz_ekle.py <html>` — kancalar + `/*V26-REPORT*/` çekirdek + `<script id="v26-report">` (RP_MAP yer tutucusuna `rapor-haritasi.min.json`) + `<style id="v26-report">`; v26 kaynaklarını da yamar, idempotent.
  DATA'da bir bölüm / alan eklenir ya da taşınırsa: 1 → (gerekirse 2 ve 3'ü `--undo` sonrası) → 4 yeniden; harita betiği yeni kararı bir slayda bağlamadan "açık" sayar.
- **Bölüm adı değişince (2026-12-17):** parça seçeneklerinin etiketi haritadaki slayt başlığından (çoğu zaman bölüm adı) gelir. Ad değişirse `kaynak.py`'deki `ESKI_AD`'a {yeni ad: (eski değer, eski ad)} ekle: değer korunur (kayıtlı seçim kaybolmaz), eski ad metinde gösterilmez (2026-12-30, kullanıcı isteği: önceki "(eski adı: …)" örnek eki kaldırıldı). İlk örnek Kararlar › `public` "Herkese Açık Site" → "Site İçerik Standartları". Uygulama: harita_uret → kaynak → (test kopyasında) kararlar_menu `--undo --no-src` → rapor_ekle → arayuz_ekle → kararlar_menu `--no-src`. `harita_uret.py` Rapor'un kendi bölümlerini bölüm sayısına ve kapsam tablosuna katmaz.
- **Test kancası:** `window.RP` = {md, all, ready, idMissing, period, warns, docs, map, now}. Senaryo testi 44/44 (2026-12-16).
- **Sonraki faz (açık):** önizleme, zamanlanmış aylık rapor, Hazır Prompt Kütüphanesi'nde canlı kart, pazar büyüklüğü / finansal projeksiyon / yatırım talebi için yeni kararlar (Yatırımcı Sunumu'nda şimdilik `[VERİ YOK]`).

## Rapor promptları — uçtan uca deneme düzeltmeleri (2026-12-21)

- Kaynak `docs/v26/v26-report.js`, HTML'e `arayuz_ekle.py` ile. Gerçek bir projede denenen aylık rapor promptundaki yedi eksik kapatıldı: (1) hesap kimlikleri ve rakip adları VERİ'de (`accBlock`, `rivalBlock`), girilmeyen kimlik "Kimliği Cortex'te girilmemiş" satırında; (2) kaynak dönemi kapsamıyorsa ne yapılacağı; (3) teslim tarihinde DÖNEM bloğu geçerli, tek klasör `raporlar/<dönem>/` (`folder`); (4) kaynaklar ve pazar yeri slaytları kararlara göre süzülür, çıkanlar "Kapsam dışı" satırında (`SRC`, `scopeOut`); kullanıcının parçalarda seçtiği slayt çıkmaz; (5) verisi olmayan slaytlar tek tabloda; (6) grafik serileri için tekrarsız HEX sırası (`chartSeq`); (7) kurallar özet ve bir kez (`brief`, `once`); web ve kurulum belgelerinde tam metin kalır.
- Test kancasına `RP.out` (kapsam dışı slaytlar) ve `RP.seq` (seri renkleri) eklendi.
- Rapor Ritmi (`mk_report_rhythm`) aylık seçeneklerinin kural metni "ayın ilk iş günü" der; 2026-12-21'den beri devamında Rapor'daki Veri Kesim Günü ve Teslim Günü seçildiyse o günlerin geçerli olduğu yazar. Rapor promptunda DÖNEM bloğu önceliklidir. Bu alanın kaynak betiği yoktur, metin doğrudan DATA'dadır.

## Sunum bölümü Rapor'da (2026-12-21)

- `docs/v26/sunum_rapor_ekle.py` (+ `v26-deck-related.js`; kayıt `DATA.deckNavKit`): `mk_deck` menüde Rapor › Kapsam & Standartlar'da (`nav`, `navAfter: rp_identity`), yalnız görünüm; KIND, kod, kural ve prompt sırası aynı (Yapılacaklar menü sırasını izler). Pazarlama › Satış Dokümanları'nda "İlgili kararlar" kartı.
- Sunum Türleri seçenekleri duruyor; Üretilecek Belgeler'e `recommend` ile öneri verir (corporate → marka, service → urun, sales → satis, pitch → yatirimci, management → aylik, report → aylik + urunperf; training ve webinar karşılıksız). Belge seçiliyken Sunum Standardı boş ya da "Hayır" ise öneri uyarısı çıkar.
- Sıra: `urun_ana_liste_ekle.py`'den sonra; geri alırken önce bu.

## Sunum ↔ Kreatif Tasarım bağlantısı (2026-12-23)

- `docs/v26/sunum_kreatif_ekle.py` (kaynak `docs/v26/sunum-kreatif.json`, kart `v26-deck-creative.js`, kayıt `DATA.deckCreativeKit`, `--undo`). Sunum bölümüne iki yeni karar, `mk_deck_short_flow`'dan sonra, `mk_deck_outputs`'tan önce, `mk_deck_on` kapısıyla:
  - **Sunum Şablonu Düzeni** `mk_deck_layout` (multiselect: kapak, bölüm ayracı, içerik, grafik / veri, tablo, görsel ağırlıklı, alıntı / referans, ekip, kapanış / çağrı). Sunum Türleri'nden `recommend` verir; "Öneriyi uygula" yalnız ekler.
  - **Sunumda Marka Kullanımı** `mk_deck_brand` (select: Dengeli (önerilen) / Bantlı / Sade). Seçenekler yalnız logonun, bandın, altbilginin ve slayt numarasının yerinde ayrışır. Renk rolleri, Rapor promptundaki sabit "Renk rolleri" tablosuyla aynıdır (`rapor-haritasi.min.json` › `roller`: kapak ve bölüm ayracı ana renk zeminli, içerik slaytı açık zeminli); biri değişirse öteki de değişmeli.
  - Kapak içeriği, grafik renk sırası, kontrast ve şablon dosyası Kurumsal Kimlik Uygulaması'nda (`rp_id_*`) kalır; yeni karar bunları tekrarlamaz.
- Sade kutuları sade-dil.json'da değil, bu katmanın JSON'undadır; sebebi, sade_dil zincirde önce çalışır ve o anda alanlar yoktur.
- Bölüm açıklaması, Sunum Standardı açıklaması ve rehber metni (criteria / pitfalls) yalnız metin olarak genişledi. Bu metinler kural / prompt çıktısına girmiyor (denendi).
- "İlgili kararlar" kartı, `ocRefBox` sarmalanarak gösterilir:
  - Sunum rehberinde dört grup: kimlik dosyaları ve şablon sistemi; renk, tipografi ve grafik dili; tasarım teslim standardı; Rapor › Kurumsal Kimlik Uygulaması.
  - Kreatif Tasarım'ın altı bölümünde (`brand`, `kt_scope`, `kt_typecolor`, `kt_graphic`, `mk_production`, `kt_gov`) ilgili Sunum kararları gösterilir.
  - Hangi kararın geçerli olduğu notu, kararların kendi metnine değil, kartın nedenine (`srWhy`) yazılır. İki örnek:
    - Sunum dosyası tesliminde Sunum Teslim Çıktıları geçerlidir.
    - Punto için Slayt Oranı geçerlidir (dipnot ve kaynak dışındaki metinler en az 16 pt); Kreatif Tipografi'nin 1080 px ölçüleri sosyal kreatif içindir.
- `v26-overlap.js`'te `/*sunum-kreatif+*/ … /*sunum-kreatif-*/` parçası, `/*sunum-rapor-*/`'dan sonra: çakışan beş çift (`mk_deck_outputs` ↔ `mk_export_formats` / `mk_source_file`, `mk_deck_ratio` ↔ `mk_sizes`, `mk_deck_layout` ↔ `brand_deliverables`, `mk_deck_brand` ↔ `mk_logo_use`) iki kararda da "İlgili karar" kutusu alır. Çelişki uyarısı ve sayaç yok.
- Yeni alanlar boşken mevcut kararların kural / prompt / JSON çıktısı birebir aynıdır.
- Rapor belgelerinin KURUMSAL KİMLİK bloğundaki "Sunum standardı" listesi (`rapor-haritasi.min.json` › `kimlik`) yeni iki kararı içermez. Eklemek ayrı bir karar konusu; liste `harita_uret.py` ile üretiliyor.
- Sıra: `ornek_genel_ekle.py`'den sonra, `ust_tarih_ekle.py`'den önce; geri alırken `ust_tarih`'ten sonra, `ornek_genel`'den önce.
- **Türe Göre Fark (2026-12-25, kullanıcı kararı seçenek C — bilinçli kural eklemesi):**
  - Betik `docs/v26/sunum_tur_fark_ekle.py`: kaynak `docs/v26/sunum-tur-fark.json`, blok `v26-deck-type.js`, kayıt `DATA.deckTypeKit`, `--undo`, `--no-src`.
  - Karar: `mk_deck_by_type`, genel `matrix` tipi; `mk_deck_brand`'den sonra, `mk_deck_outputs`'tan önce.
  - Satırlar Sunum Türleri'nde seçilenlerden gelir (`rowsFrom: mk_deck_types`).
  - Sütunlar: `layout` (çoklu seçim, `mk_deck_layout` seçenekleri) ve `brand` (seçim, `mk_deck_brand` seçenekleri kısa etiketle). Sütundaki `empty: "Ortak ayarı kullan"` boş seçeneğin adıdır.
  - showIf: `mk_deck_on` = true ve `mk_deck_types` dolu. Gizlenince ya da tür seçimden çıkınca değer silinmez, satır gizlenir.
  - Kayıt `{tür: {layout: [...], brand: "..."}}`. Kural cümlesi: ortak ayardan farklı seçilen türde o türün ayarı geçerlidir, seçilmeyen tür ortak ayarı kullanır.
  - `v26-deck-type.js` `one(f)`'i sarmalar ve iki iş yapar:
    - Matris seçim sütununda `empty` adını yazar (genel; her matrix için geçerli).
    - `typeRec` önerisini gösterir; yalnız "Öneriyi uygula" (`deckTypeRec()`) ile uygulanır. Boş düzen hücresine ortak düzen + önerilen düzenler gelir, dolu hücreye yalnız eksikler eklenir; marka yalnız boşsa doldurulur.
    - Öneri yalnız ortak ayardan farklıysa görünür. Uygulanınca aynı yükseklikte "Öneri uygulandı" onayı kalır (sayfa kısalıp kaymasın).
  - İşaretli parçalar:
    - `v26-overlap.js` `/*sunum-tur-fark±*/` (`/*sunum-kreatif-*/`'dan sonra): Türe Göre Fark ↔ Sunum Şablonu Düzeni / Sunumda Marka Kullanımı.
    - `v26-deck-creative.js` `/*sunum-tur-fark±*/`: Kreatif'in `brand`, `kt_typecolor`, `kt_graphic`, `kt_gov` kartlarına yeni karar ve bir cümle (yalnız görünüm).
  - Yeni karar boşken kurallar, pazarlama promptu (RAPOR VE SUNUM), master / proje / tam prompt, JSON, proje dosyası ve `RP.all()` aynıdır. Kaçınılmaz farklar:
    - Sonraki Sunum kararlarının numarası bir kayar (14.1.3.7 → .8).
    - Rapor'un toplu karar promptunda karar açık madde olarak listelenir.
  - `RP.all()`'a girmez (Sunum Şablonu Düzeni ve Marka Kullanımı da girmez; Rapor belgelerinin karar listesi kapsam dışı).
  - Sıra: `freshsignal_ekle.py`'den sonra, `ust_tarih_ekle.py`'den önce. Geri alırken `ust_tarih`'ten sonra, `freshsignal`'dan önce. `sunum_kreatif --undo`'dan önce mutlaka geri alınır.

## Slayt sayısı açıklama notu (2026-12-23)

- Sorun: Sunum standardında (mk_deck_types kuralı, sectionGuides.mk_deck purpose) kısa sürüm 5–10, uzun sürüm 15–35 slayttır; 11–14 slayt hiçbir sürüme girmez. Rapor menüsündeki 14 belgenin Ayrıntı Düzeyi kararındaki (rp_web_depth … rp_urunperf_depth) "Özet (≈ 10–15 slayt)" seçeneği bu boşluktadır; rp_yatirimci_depth'te bu seçenek önerilendir, oysa Sunum standardı yatırımcı sunumunu kısa sürümle hazırlar.
- Çözüm yalnız açıklama metnidir (§42: seçenek etiketi, değeri, kural, ruleDetail ve sade kutusu değişmedi): 14 "summary" seçeneğinin explanation'ının sonuna "Bu sayı Sunum standardındaki kısa (5–10) ve uzun (15–35) sürümün arasındadır; Rapor belgesinde bu sayı geçerlidir."; slayt sayısı yazmayan Kurulum Raporu'nda önce "Rapor yaklaşık 10–15 slayt olur."; Yatırımcı Sunumu'nda ek cümle (Sunum standardı kısa sürüm, Rapor'daki özet belgenin kendi uzunluğu). sectionGuides.mk_deck.pitfalls'a tek madde: Rapor'daki özet ↔ Sunum standardı ↔ Pazarlama'daki 5–8 slaytlık yönetici özeti (mk_quote_delivery › Toplantı sunumu, vp_summary_format › Sunum taslağı; bu iki seçenek kısa sürümün içinde, dokunulmadı).
- Betik `docs/v26/slayt_sayisi_not_ekle.py` (kaynak `docs/v26/slayt-sayisi-not.json`, kayıt `DATA.slideCountKit`, HTML bloğu yok). Zincirde tipografi_baglanti'dan sonra, ust_tarih'ten önce; geri almada ust_tarih'ten sonra, tipografi_baglanti'dan önce. Yalnız DATA'ya dokunduğu için tek başına geri alınıp yeniden uygulanabilir.
- Explanation ve sectionGuides kurala, Claude promptuna, pazarlama / denetim promptuna, proje dosyasına, karar promptlarına ve Rapor belgelerine (`RP.all()`) girmez: 10 rastgele durum + 14 belgenin hepsi "Özet" seçili bir durumda bayt bayt aynı.

## Slayt Oranı kuralında 16 pt tabanı (2026-12-23, kullanıcı kararı)

- `mk_deck_ratio.rule` "dipnot ve kaynak 9–11 pt" ile "hiçbir sunum metni 16 pt'nin altına inmez" diyerek çelişiyordu.
  Karar: dipnot ve kaynak 9–11 pt kalır; 16 pt tabanı başlık, alt başlık ve gövde içindir. Katman
  `docs/v26/slayt_oran_kural_ekle.py` + `slayt-oran-kural.json` (kayıt `DATA.slideRatioRuleKit`, `--undo`; parça tam 1 kez geçmezse
  yazmaz) kuraldaki ifadeyi "dipnot ve kaynak dışındaki hiçbir sunum metni 16 pt'nin altına inmez" yapar. Tablo ve grafik ayrıca
  sayılmadı: onları 16 pt'ye bağlayan bir sunum kuralı yok.
- **Bilinçli çıktı değişikliği:** Slayt Oranı seçiliyken kurallar, Claude promptu, pazarlama promptu, proje dosyası (×2) ve
  dolu Rapor belgeleri (Sunum kuralını taşıdıkları için) yalnız bu ifadede değişir (+27 karakter / geçiş); seçili değilken
  çıktı bayt bayt aynı.
- Sunum ↔ Kreatif kartındaki aynı cümle kaynakta düzeltildi (`v26-deck-creative.js` › `PT`; `sunum_kreatif_ekle.py` bloğu
  kaynaktan yeniden yazar). `mk_deck_layout` › content ruleDetail ve `sectionGuides.mk_deck` tuzak maddesi yalnız gövdeyi
  söylediği için değişmedi.
- Zincir: uygulamada `tipografi_ornek`'ten sonra, `ust_tarih`'ten önce; geri almada `ust_tarih`'ten sonra, `tipografi_ornek`'ten önce.

## Sıklık önerileri ve rapor takvimi (2026-12-21)

- **Güncelleme Sıklığı "(önerilen)":** Dijital Pazarlama ve Satış → Yıllık, Ürün ve Hizmet Tanıtımı → Karar değişince yeni sürüm. Kaynak `docs/rapor-sunum/kaynak.py` (`FREQ_DEF`, belgeye özel senaryolar `FREQ_SC`). Seçenek `value`'ları ve kayıtlı seçimler aynı. Seçenek açıklamalarının bir kısmı `docs/sade-dil/sade-dil.json`'dadır; öneri değişirse ikisi birlikte güncellenir.
- **Teslim Günü → İçerik Planlama › Rapor Takvimi:** `rp_delivery` (`wd3` … `wd10`) seçiliyse aylık raporlar ayın o iş gününe yazılır (hafta sonu ve resmî tatil sayılmaz); seçili değilse ayın ilk iş günü. Dönemdeki rapor sayısı değişmez. Kaynak `docs/v26/v26-measure.js` (`delN`, `reps`); takvim, ICS, kural ve plan çıktısı aynı hesabı kullanır.
