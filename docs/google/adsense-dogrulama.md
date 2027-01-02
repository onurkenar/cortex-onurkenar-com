# AdSense olgularının doğrulama notu (2026-01-02)

`docs/google/adsense_kaynak.py` içindeki Google'a atfedilen her olgu, aşağıdaki resmî Google AdSense sayfalarından
okunarak doğrulandı. Doğrulanamayan hiçbir Google iddiası metne yazılmadı; "proje ilkesi" etiketli maddeler
(düzen koruması, reklam gösterilmeyecek sayfalar vb.) Google belgesi değil, bu aracın önerdiği çalışma biçimidir.

| Olgu | Durum | Kaynak |
|---|---|---|
| ads.txt satırı `google.com, pub-…, DIRECT, f08c47fec0942fa0`; kök dizinde `/ads.txt`; zorunlu değil, yüksek öncelikle önerilir | doğrulandı | support.google.com/adsense/answer/7532444 |
| Kök alan adı ads.txt'yi döndürmeli ya da yönlendirmeli | doğrulandı | answer/7679060 |
| Alt alan adında satıcı / yayıncı kimliği farklıysa kök dosyada `subdomain=` satırı | doğrulandı | answer/9785052 |
| Yayıncı kimliği `pub-1234567890123456`; reklam kodunda `ca-pub-…` | doğrulandı (16 hane örnekten) | answer/105516 |
| AB ve Birleşik Krallık için 16 Ocak 2024, İsviçre için 31 Temmuz 2024'ten itibaren kişiselleştirilmiş reklamda Google sertifikalı, IAB TCF uyumlu CMP; Google'ın kendi aracı "Gizlilik ve mesajlaşma" | doğrulandı | answer/13554116, answer/7666366 |
| Otomatik reklamlar ve reklam birimleri iki yöntem; görüntülü birimde duyarlı boyut önerilir | doğrulandı | answer/7037624, answer/9274025 |
| Birim türleri menüsü: görüntülü, yerel, akış içi, makale içi, çoklu (multiplex), AMP | doğrulandı (yan menü) | answer/9274025 |
| Kendi reklamına tıklama, tıklama teşviki, yapay tıklama / gösterim, kayan kutu, pop-up içinde reklam, reklamın içerikten ayırt edilememesi yasak | doğrulandı | answer/48182 |
| Aşırı engellemeden kaçının; kodu her sayfaya koyun | doğrulandı | answer/10568458 |
| Site durumu etiketleri, sayfa başına reklam sınırı, gizlilik sayfası şartı, CLS önerisi, GA4 bağlantısı | **doğrulanamadı — metne Google ifadesi olarak yazılmadı** | — |
