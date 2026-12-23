# Sade Dil katmanı

## Sade Dil — Faz 1, Faz 2 ve Pazarlama kategori paketi (2026-12-18)

Görev "Sade Dil" (Genel Soru Cevap oturumundan, kullanıcı onaylı). Amaç: kategori ve teknik terim bilgisi olmayan
kişinin kararları anlayabilmesi. **Yalnız görünüm:** alan kimlikleri, seçenek değerleri ve etiketleri (etiket kurala
girer), `rule` / `ruleDetail`, Proje Kuralları, Claude promptu, pazarlama promptu, `auPrompt`, alan promptları
(`ftPrompt`) ve JSON dışa aktarımı değişmez — 10 rastgele durumda karma eşitliğiyle doğrulandı.

- **Tek kaynak:** `docs/sade-dil/sade-dil.json` (`glossary`, `fields`, `nav`). Elle düzenlenir, sonra katman yeniden
  uygulanır. Metin içinde `</script` / `<!--` olmamalı (betik denetler).
- **Betik:** `python3 -I docs/v26/sade_dil_ekle.py <html> [--undo] [--src <json>]` — zincirin en sonu (kararlar_menu'den
  sonra), geri alınırken ilk `--undo`. Her çalıştırmada önce kendini geri alır. Geri alma kaydı `DATA.sadeDilKit`
  (yayın kopyasına girmez; `veri_bol.py` çıkarır). `DATA.glossary` kodda adıyla geçtiği için yayında kalır.
- **Görünüm blokları:** `docs/v26/v26-sade-dil.css` → `<style id="v26-sade-dil">` (v26-mobile'dan önce),
  `docs/v26/v26-sade-dil.js` → `<script id="v26-sade-dil">` (v26-area-dash'ten önce). Koyu tema v17 değişkenleriyle.

### Sözlük (`glossary`, 235 terim)

Anahtarlar: `id`, `t` (ad), `a` (eş adlar), `d` (sade tanım), `w` (neden önemli), `x` (örnek), `c` (kategori),
`ar` / `nar` (yalnız bu menü alanlarında / bu alanlar dışında işaretle — `AREA()` değerleri), `nt:1` (ad `t` eş ad
olarak eşleşmez; genel kelimeler için, ör. Oturum, İzleme, Tarama, Kütüphane, Birleştirme).
- Sonu `~` olan eş ad Türkçe ek alabilir (`sunucu~` → sunucuda, sunucuya). Küçük harfle başlayan eş adın büyük harfli
  hâli de eşleşir. Yanlış eşleşme görülürse eş adı daraltın (ör. `server` → "SQL Server" eşleştiği için çıkarıldı;
  `lead` / `hash` / `session` eş adları daraltıldı).
- İşaretleme: açıklama / senaryo / örnek / sade kutu metinlerinde **her metinde ilk geçiş** noktalı alt çizgi
  (`.sdT`); seçenek etiketi ve karar başlığında asla. Üzerine gelince, dokununca ya da Enter ile açılır tanım
  (`.sdTip`, "Sözlükte aç"); Escape kapatır, odak terimde kalır; terime tıklamak seçim yapmaz. Pencere boyutu
  değişince açılır tanım kapanır.
- "Bu nedir?" panelinde "Bu kararda geçen terimler" listesi.
- **Terimler Sözlüğü sayfası:** `showPage("glossary")`; `norm()` ile arama; sorgu varken önce "Adı ya da kısaltması
  eşleşenler", sonra "Açıklamasında geçenler"; kategori çipleri ve A–Z.
- Olgusal ifadeler (süre, sınır, standart adı) emin olunmayan yerde genel tutulur; tahmin yazılmaz.

### Karar sade kutusu (`fields`, Faz 2: 254 karar)

Kapsam: Kararlar › Teknik Mimari, Sunucu & Altyapı, Güvenlik & Gizlilik, Performans & Test, Geliştirme Süreci,
Yayın & Operasyon (menüde görünen gruba göre). Anahtarlar `s` (Basitçe), `u` (Emin değilseniz — "(önerilen)" ve
`recommend` ile tutarlı; betik ilk seçenek adını denetler), `w` (`u` Siz / `b` Siz + teknik ekip / `t` Teknik
ekibiniz) → `f.sd`. `t` kararlarında "Bu kararı geliştiricinize bırakabilirsiniz…" notu + toplu Claude promptuna
düğme (`.ftBulk`). Ayrıca zayıf metinler yeniden yazıldı: 31 kararın açıklama / senaryo / örneği, 160 seçenek
açıklaması; 152 seçenekte `sdTr` (İngilizce etiketin yanına Türkçe görünen ad notu; etiket değişmez). Bu 6 grubun
menü başlığında "Teknik" rozeti.

### Pazarlama kategori paketi (`nav`)

Yalnız görünüm (`navGroup` / `navAfter`): `mk_prod` Ürün & Hizmet Tanıtımı → Satış Dokümanları (mk_deck'ten önce),
`mk_days` Özel Günler → İçerik (mk_content'ten sonra). Kural / prompt sırası değişmedi; SEO Denetimi prompt
numaralarında kayma yok.

### Test kancaları ve ölçümler

- `window.sdDebug` (`terms`, `rx`, `termsIn(text, area)`, `fieldTerms(id)`, `scan`, `show`, `hide`, `tip`, `box`).
- Performans (gerçek zaman, 20 teknik bölüm × 2, medyan, ms; önce → sonra): rehber ~160 → ~157, tüm kararlar
  ~58 → ~63, seçim ~26 → ~33; en kötü ilk çizim 83 → ~109 (boşta önceden derleme ile; eşik 150 ms). Eşik aşılırsa
  işaretleme görünür alana göre ya da `requestIdleCallback` ile parçalanmalı.
- Headless'ta `--virtual-time-budget` `performance.now`'ı dondurur; süre ölçümü sanal zamansız yapılmalı.

### Faz 3 — teknik olmayan menüler (2026-12-18)

Aynı katman ve kaynak (`sade-dil.json`); ölçüt: karar açıklaması < 90 ve senaryosu < 45 karakter ya da seçenek
açıklaması < 40 karakter → hepsi yeniden yazıldı, kalan **0**. Giriş kutusu (s / u / w) Kararlar'ın teknik olmayan
gruplarında (Başlangıç, Tasarım & Arayüz, İçerik & Yönetim, İş Modülleri, Ölçüm & Analitik — 242) ve Ortak
Bilgiler'de (69) bütün kararlara; diğer menülerde yalnız metni yeniden yazılan kararlara (64). Toplam sade kutulu karar
629 (Faz 2'nin 254'ü dahil).

| Menü | Giriş kutusu | Yeniden yazılan karar | Seçenek açıklaması | sdTr |
|---|---|---|---|---|
| Kararlar (teknik olmayan) | 242 | 22 | 95 | 48 |
| Ortak Bilgiler + Pazarlama, Google, Meta, Yapay Zekâ, Rakipler, SEO Denetimi, LinkedIn | 73 | 4 | 112 | 1 |
| Yıllık İçerik & Reklam Planı | 26 | 26 | 250 | 0 |
| Satış + Rapor | 27 | 27 | 223 | 0 |
| Kreatif Tasarım | 7 | 7 | 100 | 6 |

- Yöntem: hedef listesi test kopyasından betikle çıkarıldı, menü gruplarına göre parçalar halinde yazıldı, her parça
  biçim / uzunluk / "(önerilen)" tutarlılığı denetiminden geçti; olgusal sayı ve yasa ifadeleri seçenek etiketlerinden ya
  da özgün açıklamalardan geldi.
- Çizim hızı: işaretleme bir taramada ilk ~8 ms'de (sayfanın üstü) hemen, kalanı boşta ≤ 12 ms dilimlerle
  (`sdDebug.pending()` / `sdDebug.flush()` test kancaları). Ölçüm (ms, Faz 1–2 → Faz 3): teknik olmayan bölümlerde
  tüm kararlar medyan 33 → 32–36, seçim 46 → 47–54; en ağır bölüm Tasarım Stili (200 seçenek) en kötü 175–196 →
  150–170 — sade dil öncesi özgün sayfada da 140–148, kalan süre ana çizimin; teknik bölümler değişmedi.
- Eşitlik testi saat sabitlenerek yapılmalı: SEO denetim promptu o anki saati (örnek klasör adı) yazar.

### Faz 4 — sade dil denetimi (2026-12-18)

- `python3 -I docs/sade-dil/denetle.py [<html>] [--json] [--max N]` — **salt okur** (DATA'yı `raw_decode` ile alır,
  hiçbir dosyaya yazmaz), ~0,4 sn. Çıkış kodu: hata varsa 1, yalnız uyarı / bilgi varsa 0, dosya okunamazsa 2.
  Bulgu satırı: `[tür] Menü › Grup › Bölüm › Karar (alan_id[seçenek değeri]): neden`.
- **Hata:** `bos` (karar ya da seçenekte açıklama / senaryo / örnek boş; seçenek açıklaması uygulamadaki öncelikle:
  `option.explanation` → `descs[label]` → `descs[value]`), `zayif` (Faz 3 ölçütü: karar açıklaması < 90 ve senaryosu
  < 45; seçenek açıklaması < 40), `kutu` (Kararlar'ın bütün grupları ve Ortak Bilgiler'de `f.sd` yok; her yerde verilmiş
  kutu eksiksiz: s / u dolu, w ∈ u b t), `html` (DATA'nın herhangi bir metninde `</script` ya da `<!--`), `sozluk`
  (kimlik boş / tekrar, ad / tanım boş).
- **Uyarı:** `oneri` (Emin değilseniz "(önerilen)" seçeneği anmıyor), `uzun` (karar açıklaması > 1000, senaryo /
  örnek / seçenek açıklaması > 500, Basitçe > 300, Emin değilseniz > 220), `sdtr` (genel İngilizce görünen seçenek
  adında `sdTr` yok — sezgisel; marka adları arada uyarı verebilir). **Bilgi:** sözlükte olmayan büyük harfli
  kısaltmalar (sözlük adayı; TL, KDV gibi genel kısaltmalar `ACR_SKIP`'te).
- `sade_dil_ekle.py` uygulamadan sonra denetimi bilgi amaçlı çalıştırır (ilk 10 satır); sonucu ve çıkış kodunu
  etkilemez, çalışamazsa yalnız not düşer. `yayinla.sh` yalnız özet satırını
  gösterir, yayını durdurmaz (kullanıcı kararı "Yalnız göstersin", 2026-12-18).
- 2026-12-18 durumu (v26.103): 0 hata, 10 uyarı (uzun 7 — çoğu Satış / Ortak Bilgiler'deki platform listesi
  açıklamaları; sdtr 3 — "for SaaS", "All in One SEO", "Premium"), 113 kısaltma adayı (SMS, PDF, HEX, SSS…).
- Bozuk kopya testi: boş senaryo, sd'siz teknik karar, geçersiz `w`, 5 karakterlik seçenek açıklaması, zayıf karar,
  `</script` ve `<!--` içeren metin, tekrar eden sözlük kimliği → hepsi hata (çıkış 1); aşırı uzun Basitçe → uyarı.

### Temizlik partisi (2026-12-19) — 0 hata, 0 uyarı

- 7 uzun metin sınırın altına indi: `oc_b2bdirs`, `oc_companydbs` (ayrıntının bir bölümü aynı kararın senaryo / örneğine
  taşındı: G2 ve Capterra koşulları, ortak yasaklar, startups.watch, Owler), `oc_eduplatforms`, `mk_yt_listing`, `mk_x_listing`,
  `seo_bing[indexnow]` (anahtar biçimi ve `keyLocation` örnekte), `mk_emlakjet[package]`. `brand_personality[premium]` → `sdTr`.
- Sözlüğe 6 terim (241): SMS, PDF, HEX, SSS, PNG, CMYK. "kısa mesaj" bilerek eş ad değil: tasarım kararındaki "Kısa mesajlar ve
  açılışlar" ifadesini SMS diye işaretliyordu.
- `denetle.py` › `SDTR_OK`: elle incelenmiş (alan, seçenek değeri) → etiket istisnaları (`cf_products[for SaaS]`,
  `cms_seo_plugin[aioseo]`); etiket değişirse istisna düşer, genel kural aynı.
- `perf_tasarim_ekle.py` `--no-src` verilmezse `v26-sade-dil.js` ve `v26-fieldtools.js` kaynaklarını da değiştirir. Test için
  `docs/v26` ve `docs/sade-dil` klasörlerini proje dışına kopyalayıp zinciri orada çalıştır.

### Google, Meta, SEO Denetimi ve Yapay Zekâ kutuları (2026-12-21) — 822 kutu

- Dört menüde kutusu olmayan 193 karara `s` / `u` / `w` yazıldı (Google 45, Meta 34, SEO Denetimi 89, Yapay Zekâ 25); bu
  menülerde kutusuz karar kalmadı. Yalnız `f.sd` eklendi: açıklama, seçenek, kural, prompt ve JSON aynı. Kaynak yine
  `docs/sade-dil/sade-dil.json`.
- `u` metninde “…” içindeki seçenek adı seçeneğin gerçek etiketidir; etiket değişirse metin de güncellenir. Uzun etiketlerde
  yalnız baş kısmı anılır ("ile başlayan seçenek"). Evet / Hayır kararlarında "açın (Evet)" yazılır.
- `denetle.py` › `BOX_MENUS` bu dört menüyü de içerir: buraya kutusuz karar eklenirse `kutu` hatası verir.
- Zincir testi: geri alma perf_onizleme → perf_menu → perf_tasarim → sade_dil, uygulama ters sırayla. Değişiklik yapmadan
  geri al + uygula birebir aynı md5'i verir (kontrol olarak önce bunu çalıştır).

### Pazarlama ve Satış kutuları (2026-12-21) — 1238 kutu

- İki menüde kutusu olmayan 416 karara `s` / `u` / `w` yazıldı (Pazarlama 197, Satış 219); bu menülerde kutusuz karar
  kalmadı. Yalnız `f.sd` eklendi; açıklama, seçenek, kural, prompt ve JSON aynı.
- Pazar yerlerinde (Trendyol, Hepsiburada, N11, Çiçeksepeti, Pazarama, PttAVM, İdefix, eBay) hesap / listeleme / eşitleme /
  kargo kararlarının metni ortak kalıptandır: birini değiştirince diğerlerine de bakın. eBay'in hesap, listeleme ve kargo
  metinleri ayrıdır.
- `denetle.py` › `BOX_MENUS` artık Pazarlama ve Satış'ı da içerir. Kutusuz karar kalan menüler: Proje, Rakipler, Kreatif
  Tasarım, LinkedIn, Yıllık İçerik & Reklam Planı, İçerik Planlama, Rapor.
- Zincir testi sırası (v26.108'den beri): geri alma sunum_rapor → urun_ana_liste → perf_onizleme → perf_menu →
  perf_tasarim → sade_dil, uygulama ters sırayla.

### Proje Özü ve Rapor kutuları (2026-12-21) — 1318 kutu

- Kutusu olmayan 80 karara `s` / `u` / `w` yazıldı (Proje Özü 10, Rapor 70; Rapor'un 7'si Sunum Kapsam & Standartlar).
  Yalnız `f.sd` eklendi; kural, prompt ve JSON aynı.
- Proje Özü'nün beş serbest metin alanında "Emin değilseniz" satırı kısa ve sektörsüz bir örnek cümle taşır.
- "Belgeye Girecek Bölümler" kutularında bölüm sayısı yazılıdır (57, 16, 15 …); `rp_*_parts` seçenekleri değişirse metni
  güncelleyin.
- Veri Kesim Günü ve Teslim Günü kutuları Rapor Ritmi kuralına bağlıdır: ikisi seçilince "ayın ilk iş günü" yerine geçer.
- `denetle.py` › `BOX_MENUS` Proje ve Rapor'u da içerir (`NAVN`'da `report` = Rapor). Kutusuz karar kalan menüler (285): Rakipler, Kreatif Tasarım,
  LinkedIn, Yıllık İçerik & Reklam Planı, İçerik Planlama.
- Zincir testi sırası (v26.109'dan beri): geri almada en önce, uygulamada en sonda `ust_tarih`; `v26-ust-sigar` bloğu
  `v26-perf-ds` ile `v26-area-dash` arasına girdiği için o geri alınmadan perf_tasarim geri alınamaz.
- Aynı gün, ikinci adım: `rp_dijital_freq` ve `rp_satis_freq` kutuları "Yıllık", `rp_urun_freq` kutusu "Karar değişince yeni
  sürüm" önerisine göre yenilendi. 00.1–00.5'in `placeholder` ve `example` metinleri belirli bir işletme / semt yerine genel
  "işletmemiz" örneği taşır (DATA'da doğrudan; üreten betik yok). 00.3–00.5'in ekrandaki gri örnekleri `v26-plist.js`'tedir.
- `docs/v26/menu_ad_ekle.py` eklendikten sonra zincir testi: geri alma ust_tarih → menu_ad → sunum_rapor → …, uygulama
  … → sunum_rapor → menu_ad → ust_tarih.

### Kalan beş menünün kutuları (2026-12-23) — 1605 kutu

- Kutusu olmayan 285 karara `s` / `u` / `w` yazıldı: Yıllık İçerik & Reklam Planı 136, Kreatif Tasarım 72, LinkedIn 29,
  İçerik Planlama 28, Rakipler 20. Artık bütün kararlar kutulu (1605 / 1605). Yalnız `f.sd` eklendi; kural, prompt, pazarlama
  promptu, Rapor ve JSON çıktıları 11 durumda aynı.
- 103'ü `sade-dil.json`'da zaten yalnız `options` (seçenek çevirisi) taşıyan kayda eklendi; 182 kayıt yeni.
- Sayı önerisi veren kutular alanın `default` değerine göre yazıldı (ör. `vp_cr_due` 7 gün, `vp_min_volume` 100,
  `vp_max_kd` 60, `vp_cr_alert` %30, `vp_promo_lead` 21 gün). Varsayılan değişirse kutuyu da güncelleyin. Varsayılanı olmayan
  sayılarda (`vp_score`, `vp_mix`, `vp_cr_need`) öneri genel tutuldu.
- `denetle.py`: `NAVN`'a `creative` = Kreatif Tasarım (kreatif_menu'nün taşıdığı 66 Kararlar alanı daha önce "creative"
  adıyla zorunluluk dışında kalıyordu), `SUBN`'a `plan` = İçerik Planlama; `BOX_MENUS` bütün menüleri içerir. Yeni karar
  eklenince kutusu yazılmazsa denetim hata verir.

### Genel örnekler — diş kliniği örnekleri kaldırıldı (2026-12-23)

- Katman `docs/v26/ornek_genel_ekle.py` + `docs/v26/ornek-genel.json` (146 metin; her madde `p` yol, `d` [eski parça, yeni
  parça], `r` gerekçe). Eşleşmeyen parça hata verir, hiçbir şey yazılmaz. Kayıt `DATA.exampleNeutralKit`, `--undo` birebir.
  Yalnız örnek / yer tutucu / senaryo / açıklama / rehber metni; kurallar, ruleDetail, kimlik ve değerler aynı.
- Zincir sırası: uygulama … → menu_ad → kreatif_menu → **ornek_genel** → ust_tarih → tik_sabit; geri alma tik_sabit →
  ust_tarih → **ornek_genel** → kreatif_menu → menu_ad → ….
- İlke: önce nötr ifade (bir işletme, Örnek Marka, ornekmarka.com, @ornekmarka); somut işletme türü yalnız kararın konusu
  gerektirince, sektörler çeşitlendirilerek. Ortak Bilgiler örnek işletmesi mobilya atölyesidir (oc_services, oc_keywords,
  ip_products ve kod yer tutucuları birbiriyle tutarlı).
- Kod içindeki örnekler doğrudan kaynakta: `v26-svc.js`, `v26-rivlist.js`, `v26-keywords.js`, `v26-cats.js` (mk_categories
  örneğini çalışırken yazar); Sade Dil kutusundaki `mk_ads_split` örneği `sade-dil.json`'da.
- Bilerek dokunulmayanlar: `schema_types` › BreadcrumbList `ruleDetail` ("Emlak › Satılık › Daire › Kadıköy"; kural çıktısı
  değişmesin diye) ve onunla aynı yolu gösteren `schema_types.example`; Özel Günler'deki gerçek gün adları; MCP / skill
  katalogları; `*Kit` kayıtları; sağlık sektörünün kendi metinleri ve "klinik"in birçok işletme türünden biri olduğu listeler;
  diş kliniğiyle ilgisi olmayan yer adı örnekleri (Kadıköy, Bornova, Şişli: ilan, adres, vergi dairesi, ilçe sorguları).
