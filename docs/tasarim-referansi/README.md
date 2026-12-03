# Tasarım referansı — cortex.onurkenar.com

**Karar (2026-11-29, kullanıcı):** cortex.onurkenar.com (bu uygulama, `web-proje-gelistirme.html`) için bu tasarım kullanılacak:

- Referans: **https://shadcn-nextjs-promptly-app-template.vercel.app/**
- Şablon: "Promptly — Shadcn UI AI Chat App Template", Shadcn Studio (shadcnstudio.com). Next.js + Tailwind v4 + shadcn/ui.
- Durum: **yalnız referans kaydedildi, uygulama başlamadı.** Kapsam ve açık kararlar aşağıda.

## Lisans notu

Şablon ücretlidir (sayfada "Buy Now" → shadcnstudio.com/pricing). Satın alınmadıkça şablonun **kodu, logosu, orb animasyonu ve görselleri kopyalanmaz**; yalnız görsel dil (renk sistemi, yerleşim, ölçüler, bileşen biçimleri) kendi kodumuzla yeniden kurulur. Repo herkese açık olduğu için şablonun dosyaları repoya girmez.

## Ekran görüntüleri (2026-11-29, 1440 × 900)

Şablonun ekran görüntüleri (`promptly-acik.png` açık tema, `promptly-koyu.png` koyu tema) lisans gereği repoya girmez; yalnız yerel çalışma klasöründe, bu dosyanın yanında durur. Görmek için referans adresi açın.

## Görsel dil

**Yerleşim**
- Sayfa zemini (`--sidebar` / koyu `#1f1f1f`) üzerinde iki ayrı yüzen panel: solda ~264 px kenar çubuğu, sağda içerik paneli. İkisi de büyük köşe yarıçaplı (≈ 16 px), ince kenarlıklı ve hafif gölgeli; panellerin çevresinde ~16 px boşluk.
- Kenar çubuğu: üstte logo + ad, birincil eylemler (ikon + metin satırları, etkin satır `--accent` zeminli yuvarlak dikdörtgen), ince ayırıcılarla gruplar ("Projects", "Pinned chats", "Your chats" — küçük, soluk grup başlıkları), "Show more" metin bağlantısı, en altta kullanıcı kartı (avatar, ad, e-posta, açılır ok).
- İçerik paneli: sol üstte kenar çubuğunu daralt düğmesi, sağ üstte birincil renkli küçük hap düğme + ikon düğmeler (dil, tema / palet).
- Ortada karşılama: büyük başlık (≈ 44 px, kalın, iki satır; ilk satırda ad birincil renkte), altında geniş giriş kutusu (yuvarlak, içinde araç çipleri ve gönder düğmesi), altında "Explore new ideas" başlıklı 3 sütunlu kart ızgarası (ikon kutusu, başlık, soluk açıklama) ve sağda "Show all ›" birincil renkli bağlantı.

**Renk (açık tema, `:root`)**

| Token | Değer | Token | Değer |
|---|---|---|---|
| background / card | `#faf8f1` | foreground | `#3d3826` |
| primary | `#cb6441` (terrakota) | primary-foreground | `#fff` |
| secondary / accent | `#e7e4dd` | secondary-foreground | `#525044` |
| muted | `#f3f0e7` | muted-foreground | `#85837d` |
| border | `#e1e1da` | input | `#b4b1a3` |
| ring | `#1b7ede` | destructive | `#dc2626` |
| sidebar | `#f7f5ee` | sidebar-foreground | `#3e3e38` |
| popover | `#fff` | radius | `0.625rem` (10 px) |
| chart-1…5 | `#b2572f` `#9c87f6` `#ded7c2` `#dad2ef` `#b25630` | | |

**Renk (koyu tema, `.dark`)**

| Token | Değer | Token | Değer |
|---|---|---|---|
| background / card | `#262626` | foreground | `#c3c1ba` |
| primary | `#d87757` | primary-foreground | `#fff` |
| secondary | `#faf8f1` | secondary-foreground | `#303030` |
| accent | `#1a1813` | accent-foreground | `#f7f5ee` |
| muted | `#1b1b1b` | muted-foreground | `#b7b5a6` |
| border | `#3e3e38` | input | `#51504a` |
| popover | `#303030` | sidebar | `#1f1f1f` |
| sidebar-accent | `#383838` | ring | `#1b7ede` |

Genel his: sıcak krem / kâğıt zemin, kahverengimsi koyu metin, tek vurgu rengi terrakota; koyu temada nötr antrasit.

**Yazı**
- Şablon başlık ve gövdede Geist Sans kullanıyor (`--font-sans: var(--font-heading)` → `--font-geist-sans`), kod için sistem monospace.
- Başlıklar sıkı harf aralığı (`tracking-tight`), kalın; gövde 14–15 px; grup başlıkları ≈ 12 px soluk.

**Bileşenler** — shadcn/ui biçimleri: ince kenarlıklı düğmeler (outline), hap biçimli birincil düğme, odakta `ring/50` halkası, `aria-invalid` için `destructive` kenarlık, kartlarda ikon kutusu (küçük kenarlıklı kare içinde birincil renkli ikon), 1 px kenarlıklar, büyük boşluklar.

## Bu uygulamaya uyarlarken açık kararlar

1. **Yazı tipi:** CLAUDE.md "arayüzde tek aile Urbanist, base64 gömülü, dış bağlantı yok" diyor. Geist Sans'a geçilecek mi (gömülü olarak), yoksa Urbanist korunup yalnız renk / yerleşim mi alınacak?
2. **Kapsam:** yalnız renk ve token'lar (en küçük değişiklik) mı; yerleşim (yüzen kenar çubuğu + içerik paneli, kullanıcı kartı) de mi; yoksa Dashboard karşılama ekranı (büyük başlık + kart ızgarası) dahil tam görünüm mü?
3. **Modül şeridi:** şablonda ayrı ikon şeridi yok; mevcut `#modRail` (1. Ortak Bilgiler … Dışa Aktar) korunacak mı, kenar çubuğunun üst bölümüne mi taşınacak?
4. **Vurgu rengi çakışması:** uygulamada açık karar kırmızı (`v26-active-red`), tamamlanan yeşil (`v26-done-items`); terrakota birincil renkle birlikte nasıl ayrışacağı.

## Uygulama kuralları (karar verilince)

- Yeni görünüm yeni bir `vNN-…` stil bloğu olarak eklenir (ör. `<style id="v27-promptly-theme">`), eski bloklar yeniden yazılmaz; renkler `v17-dark-mode` değişkenlerine eşlenir (`--bg`, `--surface`, `--text`, `--muted` …).
- Seçim, kural, prompt, kayıt ve dışa aktarma çıktıları değişmez (karşılaştırmalı test); açık / koyu, 1440 / 1000 / 500 / 390 px ekran görüntüsü; MASTER-PROMPT §41 regresyon listesi, §42 (onaylı arayüzü izinsiz kaldırmama).
- Kontrast WCAG 2.2 AA ile denetlenir. Şablonun açık temasında ölçülen (2026-11-29): soluk metin `#85837d` / `#faf8f1` zemin 3,56:1, birincil düğme beyaz yazı / `#cb6441` 3,86:1, birincil renkli bağlantı `#cb6441` / `#faf8f1` 3,63:1 — üçü de küçük metin için 4,5:1'in altında; uyarlamada bu tonlar koyulaştırılmalı (Renk Paleti'ndeki `palFix` mantığıyla).
