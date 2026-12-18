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

### Faz 3 — kalan zayıf metinler (2026-12-18 sayımı)

Ölçüt: karar açıklaması < 90 ve senaryosu < 45 karakter; seçenek açıklaması < 40 karakter. Kalan: 86 karar, 780
seçenek — Kararlar'ın diğer grupları 22 / 95, Ortak Bilgiler 0 / 22, Pazarlama 0 / 12, SEO Denetimi 2 / 21,
Google 0 / 12, Meta 0 / 8, Yapay Zekâ 0 / 10, Kreatif Tasarım 7 / 100, Rakipler 0 / 1, Satış 14 / 112,
LinkedIn 2 / 26, Yıllık İçerik & Reklam Planı 26 / 250, Rapor 13 / 111.
