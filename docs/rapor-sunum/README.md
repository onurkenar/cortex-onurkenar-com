# Rapor & Sunum Modülü — tasarım taslağı

> Durum (2026-12-16): **Faz 1–3 kodlandı** — Cortex'te ana menü 14 "Rapor" (20 bölüm, 77 karar, 14 belgenin promptu). Uygulama notu ve betik sırası: [docs/claude-notlar/rapor.md](../claude-notlar/rapor.md). Aşağıdaki açık kararlarda önerilen seçenekler uygulandı (1: ayrı menü; 2 ve 10: §42 gereği taşıma / birleştirme yapılmadı, yalnız okunur; 3: yalnız MCP / dosya; 4: yalnız prompt; 5 ve 14: 14 belgenin hepsi seçilebilir; 6: önerilen vadeler, kısa vade seçeneği de var; 7: `mk_st_mcp` SEO'da, rapor oradan okur; 8: önerilen yollar; 9: proje klasörü; 11: iki ayrı belge, aynı ürün eşlemesi; 12: `rp_tracking` kararı; 13: yalnız prompt metninde). Kullanıcı farklı karar verirse değiştirilir.
> Tam içerik haritası: [ICERIK-HARITASI.md](ICERIK-HARITASI.md) (betikle üretilir: `python3 -I docs/rapor-sunum/harita_uret.py`; makine için `icerik-haritasi.json`).
> Demo veriyle çizilmiş örnek deste (30 slayt, kullanıcıya özel artifact): https://claude.ai/artifact/5hEeqmVw1peqAaCMP9NGe1

## Amaç

Cortex’teki kararlardan ve kullanıcının Cortex’te seçtiği araçların verisinden düzenli rapor ve sunumlar üretmek; her belge için hazır prompt; tek panelden yönetim.
Kullanıcı istekleri (2026-12-16): marka sunumu, aylık faaliyet raporu (bir önceki ay), kısa / orta / uzun vadeli pazarlama ve satış aktiviteleri, yatırımcı sunumu; ürün / hizmet sunumu ve ürün bazında görüntülemeden satışa ve ciroya aylık akış; rekabet ve rakip analizi sunumu; ürüne göre mecra ve reklam türlerini anlatan dijital pazarlama sunumu (rapor değil); “1000’e yakın maddeden” ayrıntılı belgeler.

## Temel ilkeler

1. **İki katman.** Şablon = karar (bir kez verilir: hangi belge, kime, sıklık, bölümler, kaynaklar). Dönem verisi = karar değil; araçlardan çekilir. Cortex yalnız **Rapor Kaydı** tutar: dönem, durum, dosya, onaylayan, **gelecek ay sözleri** (bir sonraki raporda “geçen ayın sözleri” kontrol listesi olur).
2. **Araçlar yeniden sorulmaz.** Rapor, Cortex’teki araç seçimlerini okur: `analytics_tool`, `analytics_primary`, `gg_services`, `gg_ds_sources`, `mk_st_tools`, `mk_st_primary`, `mk_st_ai_vis`, `mk_st_mcp`, `mk_ads_channels`, `mk_measure_scope`, `mk_ads_kpis`, `mk_mail_tool`, `ml_esp`, `mo_engine`, `crm_sync`, `mk_listen_tools`, `vp_sources`, `vp_conv_source`.
3. **Erişim yolu sırası:** resmî MCP → toplayıcı MCP (Supermetrics, Windsor.ai, Funnel) → BigQuery (GA4 / Search Console toplu aktarım, Google Ads aktarımı) → dışa aktarılan dosya → elle giriş. Cortex MCP kataloğunda resmî sunucusu **olmayanlar**: Search Console, Meta Ads, LinkedIn Ads, İşletme Profili, Merchant Center, Bing Webmaster, pazar yeri panelleri.
4. **Tek doğru kaynak:** ölçülen veri tahminden önce gelir; organik trafik = Search Console + GA4 (Ahrefs / Semrush “tahmin” etiketiyle yalnız rakip karşılaştırmasında); dönüşüm = `vp_conv_source`; sıralama / bağlantı = `mk_st_primary`; satış ve ciro = sipariş sistemi / muhasebe (GA4 değil, fark yüzde olarak verilir); e-postada tıklama (Apple MPP açılmayı şişirir). Her rakamın yanında kaynak ve veri tarihi.
5. **Dönem kuralları:** önceki takvim ayı; önceki ay, geçen yılın aynı ayı, yılbaşından bugüne + hedef; veri kesim günü ve teslim günü (iş günü) kararı; tek saat dilimi, para birimi, KDV ve kur kuralı; GA4 eşikleme / modellenmiş veri notu.
6. **Ham veri kaydı:** her dönemin çekilen verisi dosya olarak saklanır (ör. `raporlar/2026-11/veri/`); karşılaştırma bu kayıttan, araçlar tekrar sorgulanmaz (birim maliyeti).
7. **Güvenlik:** yalnız okuma; rapor başına birim bütçesi ve onay eşiği; anahtar prompta girmez; CRM / e-postadan yalnız toplu sayı (KVKK).
8. **Veri yoksa uydurma yok:** `[VERİ YOK: neden]` + raporun sonunda eksik veri listesi; hazırlık panelinde “seçili ama bağlantısı yok” uyarısı.
9. **Tek ürün listesi + ürün kimliği eşlemesi:** site / GA4 `item_id`, sayfa adresi, Merchant ve Meta katalog kimliği, pazar yeri barkodu (GTIN) / stok kodu, reklam kampanyası / ürün grubu / UTM içerik, CRM “ilgilenilen ürün”, sipariş sistemi stok kodu. Şu an üç liste var: `oc_services`, `ip_products`, `vp_prod_list`.
10. **Ortak standartlar:** okuyucu ve gizlilik seviyesi (iç / müşteri / yatırımcı / kamu), tasarım Kurumsal Kimlik Paketi’nden (ilke 11), dil, 4 Göz Onay Akışı, dosya adı `{marka}-{belge}-{dönem}-v{n}`.
11. **Kurumsal kimlik zorunlu (2026-12-16, kullanıcı isteği):** belgeler markanın kendi renk kodları (`brand_color_primary` … `brand_color_info`, palet ve ton skalası, CMYK), başlık / metin fontu (`brand_font_heading`, `brand_font_body`; PPTX’te font yoksa `oc_font_office`), logosu ve kullanım kuralları, köşe / boşluk / ikon dili ve Kreatif Tasarım kurallarıyla hazırlanır. Renkler role göre kullanılır (kapak Ana, vurgu ve önemli sayı CTA, rapor durum etiketleri marka durum renkleri, grafik serileri palet sırası). Her promptta **KİMLİK** bloğu vardır; değerler kararlardan birebir girer, model renk ya da font seçmez. Metin / zemin kontrastı en az 4,5:1. Marka Sunumu, Web Projesi, Kreatif Kılavuz, Ürün Tanıtımı, Dijital Pazarlama ve Yatırımcı Sunumu’nda kimlik **zorunlu** (Ana renk, iki font ya da logo boşsa belge üretilmez, hazırlık panelinde eksik karar listelenir); diğer belgelerde eksikse nötr yedek görünüm ve kapakta uyarı. Paket, renk rolleri ve prompt bloğu: [ICERIK-HARITASI.md](ICERIK-HARITASI.md) › “Ortak: Kurumsal Kimlik Paketi”.

## Belgeler

14 belge, 286 slayt tanımı (≈323 slayt), 1527 / 1527 karar bağlı — ayrıntı [ICERIK-HARITASI.md](ICERIK-HARITASI.md).
Web Projesi Sunumu · Marka Sunumu · Marka ve Kreatif Kılavuzu · Ürün ve Hizmet Tanıtımı · Dijital Pazarlama Sunumu · SEO ve Görünürlük Sunumu · İçerik Stratejisi Sunumu · Satış Stratejisi ve Satış Kanalları · Rekabet ve Rakip Analizi · Google, Meta ve Ölçüm Kurulum Raporu · Aktivite Planı · Aylık Faaliyet Raporu · Ürün Performans Raporu · Yatırımcı Sunumu.
Sonraki fazlar için önerilenler: yatırımcı bilgilendirme notu, çeyreklik iş değerlendirmesi, yıllık faaliyet raporu, kampanya sonu raporu, vaka çalışması, basın kiti, teklif sunumu, hibe / teşvik özeti.

Önemli ayrımlar: Dijital Pazarlama Sunumu = *ne ve neden* (ürüne göre mecra / reklam türü), Aktivite Planı = *ne zaman, kim, ne kadar*, Aylık Rapor = *ne oldu*. Ürün performans akışı satış türüne göre üç kalıp: e-ticaret (`view_item` → `add_to_cart` → `begin_checkout` → `purchase` → `refund`), hizmet (sayfa → talep → nitelikli → teklif → kazanılan; talep ayına göre görünüm), pazar yeri (panel).

## Hazır promptlar

Her belge için ana prompt: ROL · BAĞLAM (kararların özeti, otomatik) · KİMLİK (renk kodları, fontlar, logo, biçim kuralları — ilke 11) · DÖNEM ({DÖNEM}, {ÖNCEKİ_DÖNEM}, {GEÇEN_YIL_AYNI_DÖNEM}) · VERİ (araç → erişim yolu, yalnız okuma, birim sınırı) · İSKELET · BİÇİM · KONTROL (kabul kriterleri). Adım promptları: veri topla → taslak → yönetici özeti → konuşmacı notu → eleştirel okuma → e-posta özeti. Hazır Prompt Kütüphanesi › “Bu projenin promptları”nda canlı kart. İleride aylık rapor zamanlanmış görev olabilir.

## Fazlar (öneri)

1. Ortak kurallar, veri kaynakları katmanı, tek ürün listesi + kimlik eşlemesi, Marka Sunumu, Aylık Faaliyet Raporu, Aktivite Planı.
2. Ürün tanıtımı + Ürün Performans Raporu, Dijital Pazarlama Sunumu, Rapor Kaydı.
3. Rakip Analizi (4 biçim), Yatırımcı Sunumu.
4. Diğer belgeler, modül paneli, takvim, hazırlık puanı, zamanlanmış rapor.
(Web Projesi, SEO, İçerik, Satış, Kurulum, Kreatif Kılavuz belgelerinin faz yeri henüz kararlaştırılmadı.)

## Kullanıcı kararı bekleyenler

1. Menüdeki yer: ayrı ana menü “14. Rapor & Sunum” (öneri) mi, Pazarlama altında grup mu?
2. `mk_deck` (Sunum) yeni modüle yalnız görünümde taşınsın, “Sunum Türleri” belge kataloğuyla tek kaynakta birleşsin mi (§42 onayı)? → Karar 2026-12-21: yalnız görünümde taşındı; Sunum Türleri seçenekleri kaldı ve belge önerisi üretiyor.
3. Dönem rakamları yalnız MCP / dosyadan mı (öneri), Cortex’e elle de girilebilsin mi?
4. Cortex yalnız prompt mu üretsin (öneri), içinde önizleme de olsun mu?
5. Ek belgelerden hangileri girsin?
6. Vadeler: kısa 0–90 gün, orta 3–12 ay, uzun 1–3 yıl uygun mu?
7. `mk_st_mcp` SEO’da kalsın, rapor modülü SEO araçlarını oradan okusun (öneri) mu; bütün araçlar tek tabloda mı?
8. Resmî MCP’si olmayan araçlar için varsayılan yol: Search Console → BigQuery, reklam platformları → Windsor.ai / Supermetrics (öneri)?
9. Ham veri nerede: proje dosyasının yanındaki klasör (öneri) mi, Google Drive mı?
10. Ana ürün listesi `oc_services` (öneri) olsun, diğer iki liste ondan seçsin, kimlik eşlemesi ve pazarlama profili oraya eklensin mi (§42 onayı)?
11. Ürün tanıtımı ile ürün performans raporu tek belgenin iki çıktısı (öneri) mı, ayrı belge mi?
12. Yeni ölçüm kararları: GA4 e-ticaret olayları ürün kimliğiyle; CRM’e “kaybedilen rakip” ve “kaybetme nedeni” alanları?
13. Mecra önerisi ürün profilinden Cortex’te otomatik mi (öneri, “Öneriyi uygula”), yalnız prompt metninde mi?
14. Yeni belgeler (Web Projesi, SEO, İçerik, Satış, Kurulum, Kreatif Kılavuz) kapsama alınsın mı, hangi faza?
