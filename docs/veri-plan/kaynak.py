# -*- coding: utf-8 -*-
"""12. Yıllık İçerik & Reklam Planı — veri kaynağı, Faz 1 (2026-12-14, kullanıcı isteği: geçmiş dönemin Search Console, Google Ads
ve Google Analytics verisine dayanarak yıllık blog, sosyal medya ve reklam planı kurgulayan bir menü; satın almayı tetikleyen
kelimeler öncelikli; rakip içerik açığı ve sıralamaya giremeyen / geride kalınan kelimeler; haftalık ve aylık içerik ve reklam
planı; Meta rakibe göre ve kategori reklamları, Google arama, rakip siteleri ziyaret edenlere benzer kitle, P-Max).
Kararlar soru-cevapla alındı: docs/veri-plan/MODUL-PLANI.md. Faz 1: 12.1–12.8; Faz 2: Uygulama Promptları; Faz 3: Fırsat Havuzu (12.9, kayıt alanı — davranışı v26-dataplan.js).
Bilgiler 2026-12-14'te doğrulandı (MODUL-PLANI.md §4). Markadan bağımsız yazılır.
Çalıştırma: python3 -I docs/veri-plan/kaynak.py → veri-plan.json → vp_ekle.py. Elle JSON yazılmaz."""
import json, os

P = 'poz:pazarlama:'
SEOM = P + 'digital_demand_generation/seo-ve-geo-muduru'
SEOY = SEOM + '/seo-yoneticisi'
CSEO = SEOM + '/icerik-seo-uzmani'
RIVAL = P + 'market_research_analytics/rekabet-ve-sektor-istihbarati-muduru/rekabet-analisti'
ANAL = P + 'market_research_analytics/pazarlama-analitigi-muduru/pazarlama-veri-analisti'
FCST = P + 'market_research_analytics/pazarlama-analitigi-muduru/talep-tahminleme-analisti'
ROI = P + 'market_research_analytics/pazarlama-analitigi-muduru/roi-ve-gelir-analisti'
MEAS = P + 'digital_demand_generation/web-pazarlama-muduru/dijital-olcumleme-uzmani'
PERF = P + 'digital_demand_generation/performans-pazarlama-muduru'
SEM = PERF + '/arama-motoru-reklamlari-uzmani'
PAID = PERF + '/ucretli-sosyal-medya-uzmani'
PLAN = PERF + '/medya-planlama-uzmani'
CPROD = P + 'content_marketing/icerik-uretimi-muduru'
WRITER = CPROD + '/icerik-yazari'
EDIT = P + 'content_marketing/editoryal-yonetim-muduru'
CAL = P + 'campaign_event_marketing/entegre-kampanya-yoneticisi/kampanya-takvimi-uzmani'
SOCIAL = P + 'social_media_marketing/kanal-yonetimi-yoneticisi'
LAW = 'poz:hukuk:05.05/rekabet-hukuku-ekibi/rekabet-hukuku-musaviri'
REG = 'poz:uyum-risk:06.01/mevzuat-izleme-ve-etki-analizi/mevzuat-uyum-uzmani'

ALL = ['blog', 'social', 'google_ads', 'meta_ads']
GATE = [{'field': 'vp_channels', 'in': ALL}]


def O(v, l, e, s, x, r='', **k):
    d = {'value': v, 'label': l, 'explanation': e, 'scenario': s, 'example': x, 'ruleDetail': r}
    d.update(k)
    return d


def M(fid, label, en, typ, expl, scen, ex, rule, agents, options=None, gate=None, **k):
    d = {'id': fid, 'label': label, 'en': en, 'type': typ, 'explanation': expl, 'scenario': scen, 'example': ex, 'rule': rule,
         'agents': agents}
    sh = GATE if gate is None else gate
    if sh:
        d['showIf'] = [dict(c) for c in sh]
    if options is not None:
        d['options'] = options
    d.update(k)
    return d


R = lambda t, u, n: {'title': t, 'url': u, 'note': n}
SRC_SEG = R('Google Ads — Özel segmentler', 'https://support.google.com/google-ads/answer/9805516?hl=en',
            'Display, Gmail, Demand Gen ve Video kampanyalarında; URL ile kurulan segment benzer siteleri gezenlere ulaşır, reklam o sitelerde çıkmaz. Performance Max\'te yalnız kitle sinyali.')
SRC_THEME = R('Google Ads — Performance Max arama temaları', 'https://support.google.com/google-ads/answer/14767319?hl=en',
              'Varlık grubu başına en çok 50 arama teması.')
SRC_GSCEXP = R('Search Console — Rapordan veri dışa aktarma', 'https://support.google.com/webmasters/answer/12919797?hl=en',
               'Arayüzden dışa aktarım en çok 1.000 satır.')
SRC_GSCAPI = R('Search Console — API ile veri dışa aktarma', 'https://support.google.com/webmasters/answer/12919192?hl=en',
               'Performans verisi 16 ay; API\'de günlük 50.000 satır / tür / mülk.')
SRC_GSCALL = R('Search Console API — Bütün veriyi alma', 'https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data',
               'İstek başına en çok 25.000 satır; startRow ile sayfalama.')
SRC_GSCDEEP = R('Google Search Central — Performans verisi süzme ve sınırlar', 'https://developers.google.com/search/blog/2022/10/performance-data-deep-dive',
                'Anonimleştirilmiş sorgular ve satır sınırları neden toplamla tutmaz.')
SRC_HELP = R('Google — Faydalı, güvenilir, insan odaklı içerik', 'https://developers.google.com/search/docs/fundamentals/creating-helpful-content',
             'İçeriği arama motoru için değil kullanıcı için üretme ölçütleri.')
SRC_META24 = R('Meta — Marketing API v24.0 (ilgi alanı birleştirme)', 'https://developers.facebook.com/blog/post/2025/10/08/introducing-graph-api-v24-and-marketing-api-v24/',
               '8 Ekim 2025\'ten itibaren bazı ayrıntılı hedefleme ilgi alanları birleştirildi; etkilenen seçenekler yeni kampanyada kullanılamaz.')
SRC_RG15 = R('Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği (RG 10.01.2015)', 'https://resmigazete.gov.tr/eskiler/2015/01/20150110-5.htm',
             'm. 8 karşılaştırmalı reklam koşulları, m. 9 ispat külfeti.')
SRC_RG18 = R('Yönetmelik değişikliği (RG 28.12.2018)', 'https://www.resmigazete.gov.tr/eskiler/2018/12/20181228-10.htm',
             'Karşılaştırmalı reklamda rakibin ürün adı, markası, logosu ve unvanına yer verilemez.')

SECTIONS = [
 {'id': 'vp_scope', 'name': 'Kapsam, Hedefler ve Döngü', 'en': 'Annual Plan Scope & Goals', 'icon': '◎',
  'desc': 'Yıllık plana girecek kanalları, planın iş hedefini, sayısal yıllık hedefleri, reklam bütçesinin aylara dağıtımını ve planın yıl içinde nasıl güncelleneceğini belirler',
  'guide': {'purpose': 'Bu menü geçmiş dönemin arama, ziyaret ve reklam verisine dayanarak bir yıllık içerik ve reklam planı kurdurur. Plan dönemi 13. İçerik Planlama › Plan & Dönem\'den, içerik sıklığı Pazarlama\'daki blog ve sosyal medya sıklığı kararlarından, reklam bütçesi Google Ads ve Meta Ads aylık bütçelerinden gelir; burada yalnız planın kapsamı, hedefi ve güncelleme döngüsü seçilir.',
            'criteria': ['Plan dönemi İçerik Planlama › Plan & Dönem\'de girildi mi? Menünün bütün çıktıları bu döneme göre haftalara ve aylara bölünür.',
                         'Hedef ölçülebilir mi? Lead, satış, randevu gibi bir dönüşüm olayına bağlanmayan hedef plan önceliğini belirleyemez.',
                         'Sayısal hedefler geçmiş veriyle tutarlı mı? Boş bırakılırsa prompt Claude\'dan geçmiş veriye dayanan öneri ister, rakam uydurulmaz.'],
            'pitfalls': ['Yıllık planı bir kez yapıp yıl boyunca güncellememek: sıralar, rakipler ve maliyetler değişir.',
                         'Reklam bütçesini her aya eşit bölüp talebin yoğun olduğu aylarda bütçesiz kalmak.'],
            'resources': [SRC_GSCAPI, SRC_HELP]}},
 {'id': 'vp_data', 'name': 'Veri Kaynakları ve Kalite', 'en': 'Data Sources & Quality', 'icon': '▤',
  'desc': 'Analizde kullanılacak veri kaynaklarını (Search Console, GA4, Google Ads, SEO araçları, Anahtar Kelime Planlayıcı, rakip site taraması), her kaynağa erişim yolunu (MCP, CSV, API) ve veri kalite kontrollerini belirler',
  'guide': {'purpose': 'Cortex verinizi kendisi okumaz; bu bölüm Claude\'un veriye nasıl ulaşacağını belirler. MCP bağlantısı olan kaynaklar canlı okunur, olmayanlar için prompt hangi raporun hangi süzgeç ve dönemle dışa aktarılacağını adım adım yazar. Search Console performans verisini 16 ay tutar; analiz bu pencereyle ve aynı ayların önceki yılla karşılaştırmasıyla yapılır.',
            'criteria': ['Her seçili kaynağın erişim yolu belli mi?',
                         'Search Console\'da arayüzden dışa aktarım 1.000 satırla sınırlıdır; büyük sitede API ya da toplu dışa aktarım gerekir.',
                         'Marka ve marka dışı sorgular ayrılıyor mu? Marka sorguları fırsat analizini şişirir.'],
            'pitfalls': ['Arayüzden indirilen 1.000 satırı bütün veri sanmak.',
                         'Search Console toplamlarının satır toplamıyla tutmamasını hata saymak: anonimleştirilmiş sorgular tabloda görünmez.',
                         'SEO aracı tahminlerini (hacim, trafik) kesin veri gibi raporlamak.'],
            'resources': [SRC_GSCEXP, SRC_GSCAPI, SRC_GSCALL, SRC_GSCDEEP]}},
 {'id': 'vp_intent', 'name': 'Satın Alma Niyeti ve Puanlama', 'en': 'Purchase Intent & Scoring', 'icon': '◇',
  'desc': 'Satın almayı tetikleyen kelimelerin nasıl belirleneceğini (niyet sınıfı, kalıplar, arama sonucu özellikleri, dönüşüm kanıtı) ve fırsatların hangi ağırlıklarla puanlanacağını belirler',
  'guide': {'purpose': 'Planın önceliği satın almaya yakın kelimelerdir. Kelimeler işlem, ticari, bilgi ve navigasyon niyetine ayrılır; Google Ads\'te dönüşüm getiren arama terimleri ve GA4\'te dönüşüme giden giriş sayfalarıyla doğrulanır. Fırsat puanı burada seçilen ağırlıklarla hesaplanır ve içerik ile reklam sırası bu puana göre kurulur.',
            'criteria': ['Ağırlıkların toplamı 100 mü?',
                         'Dönüşüm kanıtı gerçek veriden mi geliyor (Ads arama terimi raporu, GA4 giriş sayfası)?',
                         'Sektöre özgü satın alma kalıpları (randevu, teklif al, fiyat …) yazıldı mı?'],
            'pitfalls': ['Yalnız aranma hacmine bakıp satın alma niyeti düşük kelimelere içerik yığmak.',
                         'Marka sorgularını fırsat listesine katmak.'],
            'resources': [SRC_GSCDEEP, SRC_HELP]}},
 {'id': 'vp_kw', 'name': 'Kelime Fırsatları ve Eşikler', 'en': 'Keyword Opportunities & Thresholds', 'icon': '↗',
  'desc': 'Aranma trafiği yüksek ama sıralamaya giremediğiniz ya da geride kaldığınız kelimelerin eşiklerini (hacim, sıra aralığı, zorluk) ve aranacak fırsat türlerini belirler',
  'guide': {'purpose': 'Bu bölüm “fırsat” sayılan kelimenin ölçütlerini sayıyla tanımlar. Önerilen değerler başlangıçtır; sektörün arama hacmine göre değiştirilir ve prompta aynen yazılır. Claude bu eşiklerle bir fırsat listesi ve analiz raporu üretir.',
            'criteria': ['En düşük hacim sektöre uygun mu? Niş B2B konularda 30–50 aramalık kelime de değerlidir.',
                         '“Geride” aralığı gerçekçi mi? 4–20. sıra çoğu sitede en hızlı kazanılan bölgedir.',
                         'Zorluk eşiği sitenin otoritesine uygun mu?'],
            'pitfalls': ['Eşikleri çok gevşek bırakıp yönetilemeyecek uzunlukta liste üretmek.',
                         'Kanibalizasyonu (aynı sorguda birden çok sayfa) yeni içerik açarak büyütmek.'],
            'resources': [SRC_GSCAPI, SRC_GSCDEEP]}},
 {'id': 'vp_gap', 'name': 'Rakip İçerik Açığı', 'en': 'Competitor Content Gap', 'icon': '⇄',
  'desc': 'Rakiplerde olup sizde olmayan ya da zayıf kalan konuların hangi yöntemlerle bulunacağını ve rakip başına incelenecek sayfa sınırını belirler; rakipler 9.1 Rakip Listesi\'nden gelir',
  'guide': {'purpose': 'Rakip içerik açığı; rakiplerin sıralandığı ama sizin sıralanmadığınız ya da zayıf kaldığınız konuları bulur ve bunları içerik planına çevirir. Rakip listesi 9. Rakipler › Rakip Listesi\'nden alınır; araçların bulduğu ama listede olmayan organik rakipler raporda ayrı önerilir.',
            'criteria': ['9.1 Rakip Listesi dolu mu?',
                         'Rakip başına sayfa sınırı API birimi bütçesine uygun mu?',
                         'Açık konular satın alma niyetine göre önceliklendiriliyor mu?'],
            'pitfalls': ['Rakip içeriğini kopyalamak ya da yalnız yeniden yazmak: içerik kendi uzmanlığınız ve verinizle özgün üretilir.',
                         'Rakibin her konusunu açık saymak: sizin hizmetinizle ilgisiz konular plana girmez.'],
            'resources': [SRC_HELP]}},
 {'id': 'vp_content', 'name': 'İçerik Planı Kuralları', 'en': 'Content Plan Rules', 'icon': '✎',
  'desc': 'Blog ve sosyal medya planının huni dağılımını, yeni içerik / güncelleme oranını, konu kümesi yaklaşımını, sosyal paylaşımların blogdan türetilmesini ve mevsimselliği belirler; yayın sıklığı Pazarlama kararlarından gelir',
  'guide': {'purpose': 'Haftalık ve aylık içerik planı bu kurallarla kurulur. Kaç içerik çıkacağı Pazarlama\'daki blog ve sosyal medya sıklığı kararlarından, hangi konunun hangi haftaya gireceği fırsat puanı ve mevsimsellikten gelir. Plan İçerik Planlama › Blog Yazıları ve Sosyal Paylaşımlar\'a içe aktarılabilecek biçimde üretilir; İçerik Planlama › Hukuk & İş Gücü\'ndeki kapasite aşılırsa uyarı verilir.',
            'criteria': ['Huni dağılımının toplamı 100 mü?',
                         'Zirve aylar için içerik zirveden 6–8 hafta önce yayımlanıyor mu?',
                         'Mevcut sayfaların güncellenmesi planda yer alıyor mu?'],
            'pitfalls': ['Sıklığı kapasitenin üstünde planlamak.',
                         'Sosyal paylaşımı blogdan bağımsız kurup aynı konuyu iki kez araştırmak.'],
            'resources': [SRC_HELP]}},
 {'id': 'vp_meta', 'name': 'Meta Reklam Planı', 'en': 'Meta Ads Annual Plan', 'icon': '◉',
  'desc': 'Meta\'da rakibe göre reklam kurgusunu (konumlama, rakip marka ilgi alanı, benzer kitle ve Advantage+, rakip adı kullanılmadan karşılaştırma), ürün / hizmet kategorisi reklamlarının yapısını ve kreatif yenileme sıklığını belirler',
  'guide': {'purpose': 'Meta reklam planı rakip reklamlarının açılarına karşı konumlama ve ürün / hizmet kategorisi kampanyalarından oluşur. Plan İçerik Planlama › Meta Ads Kampanyaları\'na içe aktarılabilecek biçimde üretilir. Türkiye\'de karşılaştırmalı reklamda rakibin ürün adı, markası, logosu ve unvanı kullanılamaz (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 8, 2018 değişikliği); kıyas adsız ve ispatlanabilir yapılır.',
            'criteria': ['Rakip reklam kayıtları (9.3) güncel mi?',
                         'Her rakip marka ilgi alanı Reklam Yöneticisi\'nde gerçekten seçilebiliyor mu? Meta 2025\'te bazı ilgi alanlarını birleştirdi.',
                         'Karşılaştırma iddiaları bağımsız raporla ispatlanabiliyor mu?'],
            'pitfalls': ['Reklam metninde ya da görselde rakibin adını, markasını, logosunu kullanmak.',
                         'Rakibin müşterilerine doğrudan ulaşılabileceğini sanmak: Meta rakibin kitlesini vermez.'],
            'resources': [SRC_META24, SRC_RG15, SRC_RG18]}},
 {'id': 'vp_google', 'name': 'Google Reklam Planı', 'en': 'Google Ads Annual Plan', 'icon': '▣',
  'desc': 'Google arama reklamlarının fırsat havuzundan nasıl kurulacağını, rakip siteleri gezenlere benzer kitle hedeflemesini, rakip marka aramalarını ve Performance Max yapısını belirler',
  'guide': {'purpose': 'Google reklam planı arama kampanyaları, rakip odaklı kitle kampanyaları ve Performance Max\'ten oluşur ve İçerik Planlama › Google Ads Kampanyaları\'na içe aktarılabilecek biçimde üretilir. Rakibin ziyaretçisi doğrudan hedeflenemez: rakip site adresleriyle kurulan özel segment, o sitelere benzeyen siteleri gezen kitleye ulaşır ve Display, Gmail, Demand Gen ve Video kampanyalarında kullanılır; Performance Max\'te yalnız kitle sinyali olur.',
            'criteria': ['Arama reklam grupları satın alma niyetli fırsatlardan mı kuruluyor?',
                         'Performance Max\'te her varlık grubunun arama temaları (en çok 50) ve kitle sinyali belli mi?',
                         'Rakip marka aramalarında reklam metni rakip adı içermiyor mu?'],
            'pitfalls': ['Özel segmenti arama kampanyasında hedefleme sanmak.',
                         'Kitle sinyalini sınır sanmak: Performance Max sinyalin dışına da gösterir.',
                         'Organikte zaten ilk sıralarda olunan kelimeye ölçmeden bütçe ayırmak.'],
            'resources': [SRC_SEG, SRC_THEME, SRC_RG18]}},
 {'id': 'vp_pool', 'name': 'Fırsat Havuzu', 'en': 'Opportunity Pool', 'icon': '◆',
  'desc': 'Claude\'un fırsat raporundaki kelime fırsatlarını ve rakip içerik açıklarını kayıt olarak tutar: durum (aday, planlandı, yayımlandı, sıralamaya girdi, vazgeçildi), aylık sıra geçmişi ve bağlı blog yazısı / reklam grubu',
  'guide': {'purpose': 'Fırsat Havuzu yıllık planın dayanağıdır. Claude\'un Aşama 2\'de ürettiği firsatlar.json buraya içe aktarılır; her fırsatın puanı, sırası, niyeti ve önerisi tutulur. Fırsattan İçerik Planlama › Blog Yazıları\'nda blog taslağı ya da Google Ads Kampanyaları\'nda reklam grubu açılabilir; aylık kontrolde güncellenen firsatlar.json yeniden içe aktarılınca sıra geçmişine o ayın sırası eklenir, sizin girdiğiniz durum ve notlar korunur.',
            'criteria': ['Fırsatların puanı ve kaynağı (araç tahmini mi, gerçek veri mi) belli mi?',
                         'Planlanan her içerik ya da reklam grubu bir fırsata bağlı mı?',
                         'Yayımlanan fırsatların sırası her ay güncelleniyor mu?'],
            'pitfalls': ['Havuzdaki bütün fırsatları aynı anda plana almak: kapasite ve yayın sıklığı sınırı aşılır.',
                         'Vazgeçilen fırsatları silmek: aynı kelime sonraki raporda yeniden önerilir; “vazgeçildi” durumu bunu gösterir.'],
            'resources': [SRC_GSCAPI, SRC_GSCDEEP]}},
 {'id': 'vp_report', 'name': 'Uygulama Promptları', 'en': 'Annual Plan Implementation Prompts', 'icon': '▶',
  'desc': 'Menüdeki kararlardan Claude\'a verilecek aşamalı uygulama promptlarını üretir (veri toplama, fırsat ve rakip açığı raporu, içerik planı, reklam planı, marka bilinirliği planı, birleştirme ve kontrol, aylık güncelleme) ve Claude\'un ürettiği plan JSON\'unu 13. İçerik Planlama\'ya aktarır',
  'guide': {'purpose': 'Bu bölüm menüdeki bütün kararları sırayla çalıştırılacak en çok yedi prompta çevirir (marka bilinirliği aşaması yalnız 12.1\'de “Marka bilinirliği” seçiliyse). Her aşama ayrı kopyalanır ya da indirilir; Claude her aşamanın sonunda rapor verir ve onayınızı bekler. İçerik ve reklam aşamaları planı hem Markdown rapor hem JSON olarak verir; JSON bu bölümün başındaki kutudan içe aktarılınca blog ve sosyal paylaşımlar İçerik Planlama › Blog Yazıları / Sosyal Paylaşımlar\'a, Google Ads ve Meta Ads kampanyaları Google Ads / Meta Ads Kampanyaları\'na yazılır ve haftalık / aylık görünüm Takvim\'de oluşur. Marka bilinirliği aşamasının JSON\'undaki kampanya dönemleri 12.10\'a, aylık bilinirlik değerleri 12.13 takip tablosuna, etkinlikler Etkinlik Kayıtları\'na yazılır; YouTube, Demand Gen, LinkedIn ve TikTok kampanyaları 13. menüde kayıt yeri olmadığı için yalnız raporda kalır.',
            'criteria': ['Promptu almadan önce eksik listesi boş mu? Eksik karar promptta boş kalır.',
                         'Veriye erişim yolu hazır mı? MCP bağlantıları projeye eklendi mi, CSV dosyaları indirildi mi?',
                         'Aşamalar sırayla mı yürütülüyor? Fırsat raporu veri toplama aşamasının çıktılarını, içerik ve reklam planı fırsat raporunu kullanır.'],
            'pitfalls': ['Bütün aşamaları tek seferde yaptırmak: hata ayıklama ve onay noktası kalmaz.',
                         'Claude\'a şifre ya da erişim jetonu vermek: MCP bağlantısı ya da kullanıcının indirdiği dosya kullanılır.',
                         'İçe aktarmadan önce JSON\'u denetlememek: içe aktarma aynı kimlikteki kaydı günceller.'],
            'resources': [SRC_GSCAPI, SRC_GSCEXP, SRC_SEG, SRC_RG18]}},
]

F_SCOPE = [
 M('vp_channels', 'Plana Girecek Kanallar', 'Planned Channels', 'multiselect',
   'Yıllık plana girecek kanalları belirler. Bu menünün öteki kararları en az bir kanal seçilince açılır; içerik kuralları blog ya da sosyal medyada, Meta ve Google bölümleri ilgili reklam kanalında, marka bilinirliği bölümleri “Marka bilinirliği” seçilince görünür.',
   'Planlamaya başlarken.', 'Blog + sosyal medya + Google Ads + Meta Ads.',
   'Yıllık içerik ve reklam planı şu kanalları kapsar: {labels}.', [PLAN, SEOM],
   [O('blog', 'Blog', 'Arama niyetine göre blog ve rehber içerikleri.', 'Organik arama trafiği hedefleniyorsa.', 'Haftada 1 rehber yazısı.', ''),
    O('social', 'Sosyal medya', 'Instagram, LinkedIn, Facebook vb. paylaşımlar.', 'Sosyal mecralar Pazarlama › Mecralar\'da seçiliyse.', 'Blogdan türetilen carousel ve Reels.', ''),
    O('google_ads', 'Google Ads', 'Arama, rakip odaklı kitle ve Performance Max.', 'Reklam Kanalları\'nda Google seçiliyse.', 'Kategori başına arama kampanyası.', ''),
    O('meta_ads', 'Meta Ads', 'Rakibe göre ve kategori reklamları.', 'Reklam Kanalları\'nda Meta seçiliyse.', 'Kategori başına reklam seti.', ''),
    O('awareness', 'Marka bilinirliği', 'Farkındalık, ürün bilinirliği ve marka tanıtımı: video ve erişim reklamları, marka içerikleri, PR ve influencer, etkinlik ve açık hava.', 'Markayı henüz aramayan kitleye tanıtmak gerekiyorsa.', 'Yıl boyu görünürlük + üç kampanya dönemi.', '')], gate=[],
   recommend=[{'field': 'mk_ads_channels', 'map': {'google': ['google_ads'], 'meta': ['meta_ads']}},
              {'field': 'mk_goals', 'map': {'awareness': ['awareness']}},
              {'field': 'mk_blog_cadence', 'map': {'w2_3': ['blog'], 'w1': ['blog'], 'm2': ['blog'], 'm1': ['blog']}},
              {'field': 'mk_social_cadence', 'map': {'w1_2': ['social'], 'w3_4': ['social'], 'w5': ['social'], 'daily': ['social']}}]),
 M('vp_goals', 'Planın İş Hedefi', 'Plan Business Goal', 'multiselect',
   'Planın hangi dönüşüme hizmet ettiğini belirler. Fırsat puanındaki dönüşüm kanıtı ve reklam optimizasyonu bu hedeflere göre kurulur. Öneri 3. Pazarlama › Pazarlama Hedefleri ve Dönüşüm Olayları kararlarından gelir.',
   'Hedefi belirlerken.', 'Teklif talebi + randevu.',
   'Yıllık planın iş hedefi: {labels}. İçerik ve reklam önceliği bu dönüşümlere yakınlığa göre belirlenir.', [ROI, PERF],
   [O('lead', 'Lead / iletişim talebi', 'Form, telefon, WhatsApp ya da e-posta ile talep.', 'Hizmet satan işletmeler.', 'İletişim formu gönderimi.', ''),
    O('quote', 'Teklif talebi', 'Fiyat ya da teklif isteği.', 'B2B ve proje bazlı hizmetler.', 'Teklif al formu.', ''),
    O('booking', 'Randevu / rezervasyon', 'Takvimden randevu.', 'Klinik, danışmanlık, ofis kiralama vb.', 'Online randevu.', ''),
    O('sale', 'Online satış', 'Sitede ödeme.', 'E-ticaret.', 'Satın alma.', ''),
    O('signup', 'Kayıt / üyelik', 'Etkinlik, deneme ya da üyelik kaydı.', 'SaaS, eğitim, etkinlik.', 'Ücretsiz deneme kaydı.', '')],
   recommend=[{'field': 'mk_conversions', 'map': {'form': ['lead', 'quote'], 'phone': ['lead'], 'whatsapp': ['lead'], 'email': ['lead'],
                                                  'download': ['lead'], 'purchase': ['sale'], 'event_register': ['signup']}},
              {'field': 'mk_goals', 'map': {'leads': ['lead'], 'requests': ['quote', 'booking'], 'sales': ['sale']}}]),
 M('vp_targets', 'Yıllık Sayısal Hedefler', 'Annual Numeric Targets', 'matrix',
   'Plan döneminin sayısal hedeflerini belirler. Boş bırakılan hedef için Claude geçmiş veriye dayanan bir öneri yapar ve gerekçesini yazar; rakam uydurulmaz.',
   'Hedefler yönetimle konuşulduysa.', 'Organik tıklama 120.000, organik dönüşüm 900, reklam dönüşümü 1.500, ROAS 4.',
   'Plan döneminin sayısal hedefleri: {rows}. Boş bırakılan hedefler için geçmiş 16 aylık veriye dayanan öneri yapılır ve gerekçesi yazılır.', [ROI, FCST],
   rows=[{'id': 'target', 'label': 'Yıllık hedef'}], rowHead='Hedef',
   cols=[{'id': 'org_clicks', 'label': 'Organik tıklama', 'type': 'number', 'min': 0, 'decimals': 0, 'unit': 'adet'},
         {'id': 'org_conv', 'label': 'Organik dönüşüm', 'type': 'number', 'min': 0, 'decimals': 0, 'unit': 'adet'},
         {'id': 'ad_conv', 'label': 'Reklam dönüşümü', 'type': 'number', 'min': 0, 'decimals': 0, 'unit': 'adet'},
         {'id': 'roas', 'label': 'Reklam ROAS', 'type': 'number', 'min': 0, 'max': 100, 'decimals': 1}]),
 M('vp_budget_split', 'Reklam Bütçesinin Aylara Dağıtımı', 'Ad Budget Monthly Split', 'select',
   'Google Ads ve Meta Ads aylık bütçelerinin yıl içinde nasıl dağıtılacağını belirler. Toplam bütçe Google › Google Ads ve Meta Ads\'teki Aylık Bütçe kararlarından gelir.',
   'Reklam kanalı seçiliyse.', 'Talebin yoğun olduğu eylül–kasımda bütçe %20 artırılır, durgun aylarda azaltılır.',
   'Reklam bütçesinin aylara dağıtımı: {label}.', [PLAN, ROI],
   [O('season', 'Mevsimselliğe göre (önerilen)', 'Geçmiş aranma ve dönüşüm eğrisine göre aylara ağırlık verilir; yıllık toplam korunur.', 'Talebi aylara göre değişen işler.', 'Yoğun ay +%20, durgun ay −%20.',
      'Aylık reklam bütçeleri geçmiş 16 aylık aranma hacmi ve dönüşüm eğrisine göre aylara ağırlıklandırılır; yıllık toplam Aylık Bütçe kararlarının 12 katını geçmez, bir ayın bütçesi ortalamanın %50\'sinin altına ya da %150\'sinin üstüne çıkmaz (gerekçesiz).'),
    O('equal', 'Eşit aylık', 'Her ay aynı bütçe; plan yalnız kampanyalar arasında böler.', 'Talebi yıl boyu sabit işler.', 'Her ay aynı tutar.',
      'Aylık reklam bütçesi her ay aynıdır; plan bütçeyi yalnız kampanyalar arasında böler.')],
   gate=[{'field': 'vp_channels', 'in': ['google_ads', 'meta_ads']}]),
 M('vp_review', 'Planın Güncellenmesi', 'Plan Review Cycle', 'select',
   'Planın yıl içinde ne sıklıkla gözden geçirileceğini belirler. Seçilen döngü Yapılacaklar\'a yinelenen görev olarak girer.',
   'Planı yürütecek ekip belliyse.', 'Her ay sıra ve dönüşüm kontrolü, her çeyrek sonraki çeyreğin planı.',
   'Yıllık plan şu döngüyle güncellenir: {label}.', [PLAN, ANAL],
   [O('monthly_quarterly', 'Aylık kontrol + çeyreklik yeniden plan (önerilen)', 'Her ay sıra değişimi, dönüşüm ve bütçe sapması; her çeyrek yeni fırsatlarla sonraki çeyreğin planı.', 'Çoğu proje.', 'Her ayın ilk haftası kontrol.',
      'Her ayın ilk haftasında sıra değişimi, organik ve reklam dönüşümleri ve bütçe sapması raporlanır; her çeyreğin son ayında yeni fırsatlarla sonraki çeyreğin planı yenilenir.'),
    O('quarterly', 'Yalnız çeyreklik', 'Her çeyrek başında tam analiz.', 'Küçük ekipler.', 'Ocak, nisan, temmuz, ekim.',
      'Her çeyrek başında tam analiz yapılır ve çeyreğin planı yenilenir.'),
    O('yearly', 'Yılda bir', 'Plan bir kez yapılır.', 'Çok küçük bütçeli projeler.', 'Aralıkta yıllık plan.',
      'Plan yılda bir kez yapılır; yıl içinde yalnız bütçe ve yayın takvimi izlenir.')]),
]

F_DATA = [
 M('vp_sources', 'Kullanılacak Veri Kaynakları', 'Data Sources', 'multiselect',
   'Analizde kullanılacak kaynakları belirler. Search Console kendi sorgularınızı, GA4 dönüşüme giden sayfaları, Google Ads dönüşüm getiren arama terimlerini, SEO araçları rakip ve hacim verisini verir.',
   'Analize başlamadan önce.', 'Search Console + GA4 + Google Ads + Semrush + rakip site taraması.',
   'Yıllık plan analizinde kullanılacak veri kaynakları: {labels}.', [ANAL, SEOY],
   [O('gsc', 'Google Search Console', 'Sorgu, sayfa, gösterim, tıklama, sıra; 16 ay.', 'Her sitede.', 'Son 16 ayın sorgu–sayfa verisi.',
      'Search Console\'dan son 16 ayın sorgu ve sayfa bazında gösterim, tıklama, tıklama oranı ve ortalama sıra verisi alınır.'),
    O('ga4', 'Google Analytics 4', 'Giriş sayfaları, dönüşümler, kanal kırılımı.', 'GA4 kuruluysa.', 'Organik giriş sayfası → dönüşüm.',
      'GA4\'ten organik ve ücretli trafiğin giriş sayfası bazında oturum, anahtar etkinlik (dönüşüm) ve gelir verisi alınır.'),
    O('gads', 'Google Ads', 'Arama terimleri, dönüşüm, maliyet.', 'Google Ads hesabı varsa.', 'Dönüşüm getiren arama terimleri.',
      'Google Ads\'ten arama terimi, anahtar kelime ve kampanya bazında tıklama, maliyet, dönüşüm ve dönüşüm değeri alınır.'),
    O('semrush', 'Semrush', 'Kelime açığı, rakip sayfaları, hacim, zorluk.', 'Semrush hesabı / MCP varsa.', 'Keyword Gap.',
      'Semrush\'tan kelime açığı, rakiplerin en çok trafik alan sayfaları, aranma hacmi ve zorluk alınır; değerler tahmindir.'),
    O('ahrefs', 'Ahrefs', 'Content Gap, Top Pages, hacim, KD.', 'Ahrefs hesabı / MCP varsa.', 'Content Gap.',
      'Ahrefs\'ten içerik açığı, rakiplerin en iyi sayfaları, aranma hacmi ve KD alınır; değerler tahmindir.'),
    O('kwplanner', 'Google Ads Anahtar Kelime Planlayıcı', 'Hacim aralığı, teklif aralığı, rakip URL\'den kelime önerisi.', 'Google Ads hesabı varsa.', 'Rakip URL\'den kelime fikirleri.',
      'Anahtar Kelime Planlayıcı\'dan aylık arama aralığı, sayfa üstü teklif aralığı ve rakip adresinden kelime önerileri alınır.'),
    O('crawl', 'Rakip sitelerin taranması', 'Site haritası ve blog sayfalarından konu listesi.', 'Ücretsiz rakip içerik analizi.', 'Rakibin blog konu listesi.',
      'Rakiplerin site haritası ve blog sayfaları yalnız okunarak (robots.txt\'e uyarak, düşük hızla) taranır ve konu listesi çıkarılır; içerik kopyalanmaz.')],
   recommend=[{'field': 'mk_st_tools', 'map': {'semrush': ['semrush'], 'ahrefs': ['ahrefs']}},
              {'field': 'gg_services', 'map': {'gsc': ['gsc'], 'ga4': ['ga4'], 'ads': ['gads', 'kwplanner']}}]),
 M('vp_access', 'Kaynaklara Erişim Yolu', 'Data Access Mode', 'matrix',
   'Claude\'un her kaynağa nasıl ulaşacağını belirler. MCP bağlantısı varsa canlı okunur; CSV seçilirse prompt hangi raporun hangi süzgeç ve dönemle dışa aktarılacağını adım adım yazar.',
   'Veri kaynakları seçildikten sonra.', 'GA4 ve Google Ads MCP, Search Console CSV, Semrush MCP.',
   'Veri kaynaklarına erişim yolu: {rows}. Erişilemeyen kaynak için tahmin yapılmaz, raporda eksik olarak yazılır.', [MEAS, ANAL],
   rows=[{'id': 'gsc', 'label': 'Search Console'}, {'id': 'ga4', 'label': 'GA4'}, {'id': 'gads', 'label': 'Google Ads'},
         {'id': 'seo_tool', 'label': 'SEO aracı (Semrush / Ahrefs)'}, {'id': 'kwplanner', 'label': 'Anahtar Kelime Planlayıcı'}],
   rowHead='Kaynak',
   mxNote='Search Console için katalogda hazır MCP yoktur; arayüzden dışa aktarım 1.000 satırla sınırlıdır, büyük sitede API seçin.',
   options=[O('mcp', 'MCP bağlantısı', 'Claude veriyi bağlı MCP sunucusundan okur.', 'Bağlantı projeye eklenmişse.', 'Google Analytics MCP.',
              'MCP bağlantısından yalnız okuma yapılır; veri değiştiren işlem yapılmaz.'),
            O('csv', 'CSV dışa aktarımı', 'Kullanıcı raporu indirir, Claude dosyayı okur.', 'Bağlantı yoksa.', 'Search Console › Performans › Dışa aktar.',
              'Prompt raporun yolunu, süzgeçlerini, dönemini ve dosya adını yazar; kullanıcı dosyayı veri klasörüne koyar.'),
            O('api', 'API', 'Claude Code resmî API ile okur; kimlik bilgisi gizli değer olarak tutulur.', 'Büyük sitelerde Search Console.', 'Search Analytics API, startRow ile sayfalama.',
              'API kimlik bilgisi yalnız ortam değişkeninde tutulur; koda ve rapora yazılmaz.')]),
 M('vp_quality', 'Veri Kalite Kontrolleri', 'Data Quality Checks', 'multiselect',
   'Analizden önce verinin nasıl temizleneceğini ve hangi sınırlamaların raporda belirtileceğini belirler.',
   'Her analizde.', 'Marka sorguları ayrıldı, aynı aylar önceki yılla karşılaştırıldı.',
   'Analizden önce şu veri kalite kontrolleri yapılır: {labels}.', [ANAL, MEAS],
   [O('brand_split', 'Marka / marka dışı sorgu ayrımı (önerilen)', 'Marka adını içeren sorgular ayrı raporlanır.', 'Her sitede.', 'Marka adı ve yazım varyantları süzüldü.',
      'Marka adı ve yazım varyantlarını içeren sorgular ayrılır; fırsat analizi marka dışı sorgularla yapılır.'),
    O('yoy', 'Aynı ay önceki yılla karşılaştırma (önerilen)', 'Mevsimsellik ayın kendisiyle kıyaslanır.', 'Mevsimsel talep.', 'Kasım 2026 ↔ Kasım 2025.',
      'Değişimler aynı ayın önceki yılıyla karşılaştırılır; ardışık ay karşılaştırması mevsimsellik içerdiği için tek başına kullanılmaz.'),
    O('gsc_limits', 'Search Console satır sınırları ve anonim sorgular (önerilen)', 'Arayüz 1.000 satır verir; anonimleştirilmiş sorgular tabloda görünmez.', 'Search Console kullanılıyorsa.', 'Toplamla tablo farkı raporda.',
      'Search Console verisinin hangi yolla ve kaç satır alındığı, anonimleştirilmiş sorgular yüzünden tablonun toplamla tutmadığı raporda belirtilir.'),
    O('consent', 'Onay modu ve eksik ölçüm notu', 'Çerez reddeden ziyaretçiler GA4\'te eksik ya da modellenmiş görünür.', 'Çerez onayı kullanılıyorsa.', 'Rapor notu.',
      'GA4 ve reklam dönüşümlerinde onay vermeyen ziyaretçilerin eksik ya da modellenmiş olduğu raporda belirtilir.'),
    O('not_set', '(not set) ve bot trafiği', 'Tanımsız sayfa ve şüpheli trafik ayıklanır.', 'GA4 kullanılıyorsa.', '(not set) giriş sayfaları ayrı.',
      '(not set) giriş sayfaları ve şüpheli bot trafiği ayrılır, analizden çıkarılır ve sayısı raporlanır.'),
    O('ads_hidden', 'Ads arama terimi raporunun görünmeyen payı', 'Google bazı arama terimlerini göstermez.', 'Google Ads kullanılıyorsa.', 'Gösterilmeyen tıklama payı raporda.',
      'Google Ads arama terimi raporunda gösterilmeyen terimlerin tıklama ve maliyet payı ayrıca yazılır.'),
    O('tool_estimate', 'Araç tahmini işareti', 'SEO araçlarının hacim ve trafik değerleri tahmindir.', 'SEO aracı kullanılıyorsa.', 'Sütun başlığında “(tahmin)”.',
      'SEO araçlarından gelen hacim, trafik ve zorluk değerleri raporda “tahmin” olarak işaretlenir.')]),
]

F_INTENT = [
 M('vp_intent_rules', 'Niyet Sınıflandırma Yöntemi', 'Intent Classification', 'multiselect',
   'Kelimelerin işlem, ticari, bilgi ve navigasyon niyetine nasıl ayrılacağını belirler.',
   'Fırsat listesi oluşturulmadan önce.', 'Araç etiketi + kalıp listesi + dönüşüm verisiyle doğrulama.',
   'Kelimeler işlem, ticari, bilgi ve navigasyon niyetine şu yöntemlerle ayrılır: {labels}.', [SEOY, ANAL],
   [O('patterns', 'Kalıp listesi (önerilen)', '“fiyat, satın al, teklif, randevu, en iyi, karşılaştırma, nasıl seçilir, yakınımda” gibi kalıplar.', 'Her projede.', '“… fiyatları” → işlem.',
      'Kelimeler satın alma kalıplarına (fiyat, ücret, satın al, sipariş, teklif, randevu, kirala, en iyi, karşılaştırma, nasıl seçilir, yakınımda ve sektöre özel kalıplar) göre sınıflandırılır.'),
    O('conv_check', 'Dönüşüm verisiyle doğrulama (önerilen)', 'Ads\'te dönüşüm getiren arama terimleri ve GA4\'te dönüşüme giden giriş sayfaları niyeti doğrular.', 'Ads ya da GA4 verisi varsa.', 'Dönüşüm getiren terim işlem niyetine yükseltilir.',
      'Google Ads\'te dönüşüm getiren arama terimleri ve GA4\'te dönüşüme giden organik giriş sayfalarının sorguları “dönüşüm kanıtlı” işaretlenir ve niyet sınıfı buna göre düzeltilir.'),
    O('tool_label', 'SEO aracının niyet etiketi', 'Semrush / Ahrefs niyet etiketi.', 'Araç kullanılıyorsa.', 'Commercial, Transactional.',
      'SEO aracının niyet etiketi başlangıç olarak alınır; kalıp ve dönüşüm verisiyle çelişirse onlar esas alınır.'),
    O('serp', 'Arama sonucu özellikleri', 'Alışveriş sonuçları, yerel paket, reklam yoğunluğu ticari niyeti gösterir.', 'Araç SERP verisi veriyorsa.', 'Yerel paket → yakın hizmet niyeti.',
      'Arama sonucunda alışveriş reklamı, yerel paket ya da yoğun reklam bulunan kelimeler ticari / işlem niyetli kabul edilir.')]),
 M('vp_triggers', 'Sektöre Özel Satın Alma Kalıpları', 'Industry Purchase Triggers', 'textarea',
   'Sektörünüze özgü satın alma kalıplarını yazın (her satıra bir kalıp). Analiz bu kalıpları içeren kelimelere öncelik verir.',
   'Genel kalıplar sektörü yeterince anlatmıyorsa.', 'kiralık, aylık ücret, hemen başla, deneme dersi, keşif',
   'Sektöre özel satın alma kalıpları (bu kalıpları içeren kelimeler işlem niyetli sayılır): {value}.', [SEOY],
   placeholder='Her satıra bir kalıp: ör. kiralık, randevu al, teklif iste'),
 M('vp_score', 'Fırsat Puanı Ağırlıkları', 'Opportunity Score Weights', 'matrix',
   'Her fırsatın 0–100 puanını hangi etkenlerin hangi ağırlıkla oluşturacağını belirler. Ağırlıkların toplamı 100 olmalıdır.',
   'Fırsat listesi sıralanmadan önce.', 'Niyet 30, dönüşüm 25, hacim 15, sıra 15, zorluk 10, mevsimsellik 5.',
   'Fırsat puanı ağırlıkları (toplam 100): {rows}. Her etken 0–1 arasına ölçeklenir, ağırlıkla çarpılıp toplanır; puan ve etken değerleri fırsat listesinde ayrı sütunlarda yazılır.', [ANAL, SEOY],
   rows=[{'id': 'intent', 'label': 'Satın alma niyeti'}, {'id': 'conv', 'label': 'Dönüşüm kanıtı'}, {'id': 'volume', 'label': 'Aranma hacmi'},
         {'id': 'position', 'label': 'Sıra fırsatı (yakınlık)'}, {'id': 'difficulty', 'label': 'Zorluk (ters)'}, {'id': 'season', 'label': 'Mevsimsellik'}],
   rowHead='Etken',
   cols=[{'id': 'w', 'label': 'Ağırlık', 'type': 'number', 'min': 0, 'max': 100, 'decimals': 0, 'unit': '%'}]),
 M('vp_brand_terms', 'Marka Sorgularını Fırsatlardan Ayır', 'Exclude Brand Queries', 'boolean',
   'Marka adını içeren sorguların fırsat listesinden çıkarılıp ayrı raporlanıp raporlanmayacağını belirler. Marka adı Ortak Bilgiler › Marka Adı\'ndan alınır.',
   'Markanın aranma hacmi varsa.', 'Marka sorguları ayrı tabloda.',
   'Marka sorgularının fırsat listesinden ayrılıp ayrı raporlanması {booltext}.', [SEOY],
   yes={'scenario': 'Markası aranan hemen her projede; marka sorguları fırsat analizini şişirmesin diye.', 'example': 'Marka adını içeren sorgular ayrı tabloda; fırsat listesi yalnız marka dışı sorgulardan.'},
   no={'scenario': 'Marka henüz hiç aranmıyorsa fark yaratmaz.', 'example': 'Tek liste.'}),
]

F_KW = [
 M('vp_min_volume', 'En Düşük Aylık Aranma Hacmi', 'Minimum Monthly Volume', 'number',
   'Fırsat sayılacak kelimenin en düşük aylık aranma hacmini belirler. Dönüşüm kanıtı olan kelimeler bu eşiğin altında kalsa da listeye alınır.',
   'Eşikleri belirlerken.', '100 (niş B2B için 30).',
   'Fırsat sayılacak kelimelerin en düşük aylık aranma hacmi {value}; dönüşüm kanıtı olan kelimeler bu eşiğin altında da listeye alınır.', [SEOY],
   unit='adet', min=0, max=100000, default=100),
 M('vp_behind_range', '“Geride Olduğum” Sıra Aralığı', 'Behind Rank Range', 'matrix',
   'Sıralamada geride kalınan kelimeler için ortalama sıra aralığını belirler. Bu aralıktaki kelimeler içerik güncellemesi ve iç bağlantıyla en hızlı kazanılanlardır.',
   'Eşikleri belirlerken.', '4–20.',
   '“Geride olunan” kelimeler şu ortalama sıra aralığındadır: {rows}.', [SEOY],
   rows=[{'id': 'range', 'label': 'Sıra aralığı'}], rowHead='Aralık',
   cols=[{'id': 'from', 'label': 'En iyi sıra', 'type': 'number', 'min': 1, 'max': 100, 'decimals': 0, 'default': 4},
         {'id': 'to', 'label': 'En kötü sıra', 'type': 'number', 'min': 1, 'max': 100, 'decimals': 0, 'default': 20}]),
 M('vp_not_ranking', '“Sıralamaya Giremediğim” Sınırı', 'Not Ranking Threshold', 'number',
   'Hangi ortalama sıranın sonrasının “sıralamaya giremedi” sayılacağını belirler. Hiç gösterimi olmayan kelimeler de bu gruba girer.',
   'Eşikleri belirlerken.', '20.',
   'Ortalama sırası {value}\'den sonra olan ya da hiç gösterim almayan kelimeler “sıralamaya giremediği” kelimeler sayılır.', [SEOY],
   min=3, max=100, default=20),
 M('vp_max_kd', 'En Yüksek Kelime Zorluğu', 'Maximum Keyword Difficulty', 'number',
   'SEO aracının zorluk puanına (0–100) göre plana alınacak en zor kelimeyi belirler. Daha zor kelimeler raporda “uzun vadeli” olarak ayrılır.',
   'SEO aracı kullanılıyorsa.', '60.',
   'Zorluk puanı {value}\'ın üstündeki kelimeler bu yılın planına değil “uzun vadeli” listesine alınır.', [SEOY],
   min=0, max=100, default=60, gate=[{'field': 'vp_sources', 'in': ['semrush', 'ahrefs']}]),
 M('vp_kw_types', 'Aranacak Fırsat Türleri', 'Opportunity Types', 'multiselect',
   'Fırsat raporunda hangi türlerin aranacağını belirler.',
   'Fırsat analizi yapılırken.', 'Yakın sıra, yüksek gösterim düşük tıklama, kanibalizasyon.',
   'Fırsat raporu şu türleri arar: {labels}.', [SEOY, CSEO],
   [O('striking', 'Yakın sıra (önerilen)', '“Geride” aralığındaki kelimeler.', 'Her sitede.', '8. sıradaki ticari kelime.',
      'Geride aralığındaki kelimeler için mevcut sayfanın güncellenmesi, iç bağlantı ve başlık / açıklama iyileştirmesi önerilir.'),
    O('unranked', 'Hacmi yüksek, sıralamada yok (önerilen)', 'Hiç sıralanmayan ya da sınırın sonrasındaki kelimeler.', 'Yeni içerik açılacaksa.', 'Yüksek hacimli rehber konusu.',
      'Sıralamaya giremeyen yüksek hacimli kelimeler için yeni içerik ya da yeni açılış sayfası önerilir.'),
    O('low_ctr', 'Yüksek gösterim, düşük tıklama oranı', 'Görünen ama tıklanmayan sayfalar.', 'Search Console varsa.', 'İlk sayfada %1 tıklama oranı.',
      'Gösterimi yüksek, tıklama oranı aynı sıradaki ortalamanın altında kalan sayfalar için başlık ve meta açıklama yenilemesi önerilir.'),
    O('cannibal', 'Kanibalizasyon', 'Aynı sorguda birden çok sayfa.', 'Çok içerikli siteler.', 'İki yazı aynı kelimede yer değiştiriyor.',
      'Aynı sorguda birden çok sayfası sıralanan durumlarda birleştirme, yönlendirme ya da odak ayrımı önerilir; yeni içerik açılmaz.'),
    O('decay', 'Düşen sayfalar', 'Önceki yılın aynı dönemine göre tıklaması düşen sayfalar.', '16 aylık veri varsa.', 'Tıklaması %40 düşen rehber.',
      'Önceki yılın aynı dönemine göre tıklaması belirgin düşen sayfalar güncelleme listesine alınır.'),
    O('ads_proven', 'Reklamda dönüşüm getiren, organikte zayıf', 'Ads\'te kanıtlanmış ama organikte geride kalan kelimeler.', 'Google Ads verisi varsa.', 'Reklamda dönüşüm getiren hizmet kelimesi 25. sırada.',
      'Google Ads\'te dönüşüm getiren ama organikte geride ya da sıralamada olmayan kelimeler en yüksek öncelikli içerik fırsatı olarak işaretlenir.'),
    O('serp_feat', 'Arama sonucu özelliği fırsatları', 'Öne çıkan snippet, “Diğer kullanıcılar şunları da sordu” vb.', 'SEO aracı SERP verisi veriyorsa.', 'Soru kutusunda görünmeyen SSS.',
      'Arama sonucu özelliği bulunan kelimelerde ilgili özelliğe uygun içerik yapısı (kısa yanıt, liste, tablo) önerilir.')]),
]

F_GAP = [
 M('vp_gap_methods', 'Rakip Açığı Yöntemleri', 'Content Gap Methods', 'multiselect',
   'Rakiplerde olup sizde olmayan içeriklerin hangi yöntemlerle bulunacağını belirler. Rakipler 9.1 Rakip Listesi\'nden alınır.',
   'Rakip listesi dolduysa.', 'Araçla kelime açığı + rakiplerin en iyi sayfaları + organik rakip keşfi.',
   'Rakip içerik açığı şu yöntemlerle bulunur: {labels}. Rakip içerikleri kopyalanmaz; açık konular sizin uzmanlığınız ve verinizle özgün işlenir.', [RIVAL, SEOY],
   [O('kw_gap', 'Araçla kelime açığı (önerilen)', 'Rakiplerin sıralandığı, sizin sıralanmadığınız ya da geride kaldığınız kelimeler.', 'Semrush / Ahrefs varsa.', 'Rakipte var, bizde yok.',
      'SEO aracının kelime / içerik açığı raporuyla “rakipte var, bizde yok” ve “rakipte üstün, bizde zayıf” kelimeler çıkarılır.'),
    O('top_pages', 'Rakiplerin en çok trafik alan sayfaları (önerilen)', 'Rakibin trafik getiren konuları.', 'SEO aracı varsa.', 'Rakibin ilk 50 sayfası.',
      'Rakiplerin en çok organik trafik alan sayfaları konu bazında gruplanır; sizde karşılığı olmayanlar açık sayılır.'),
    O('crawl', 'Site haritası ve blog taraması', 'Rakibin konu listesi.', 'Araç yoksa ya da ek olarak.', 'Rakip blog başlıkları.',
      'Rakiplerin site haritası ve blog sayfaları taranarak konu listesi çıkarılır; aranma hacmi araçtan ya da Anahtar Kelime Planlayıcı\'dan eklenir.'),
    O('content_type', 'İçerik türü açığı', 'Rehber, karşılaştırma, fiyat sayfası, araç, SSS gibi tür farkları.', 'Her projede.', 'Rakiplerde fiyat hesaplayıcı var.',
      'Rakiplerde bulunan ama sizde olmayan içerik türleri (rehber, fiyat sayfası, hesaplayıcı, SSS, vaka çalışması) ayrıca listelenir.'),
    O('organic_rivals', 'Organik rakip keşfi', 'Aramada karşılaşılan ama 9.1\'de olmayan siteler.', 'SEO aracı varsa.', 'Listede olmayan bir rehber sitesi.',
      'SEO aracının bulduğu ve 9.1 Rakip Listesi\'nde olmayan organik rakipler raporda ayrı önerilir; listeye eklemek kullanıcıya bırakılır.')]),
 M('vp_gap_limit', 'Rakip Başına İncelenecek Sayfa', 'Pages per Competitor', 'number',
   'Her rakip için incelenecek en çok sayfa sayısını belirler; SEO aracının API birimi harcamasını ve tarama süresini sınırlar.',
   'Ücretli araç kullanılıyorsa.', '200.',
   'Her rakip için en çok {value} sayfa incelenir.', [RIVAL],
   unit='adet', min=20, max=2000, default=200),
]

F_CONTENT_GATE = [{'field': 'vp_channels', 'in': ['blog', 'social']}]
F_CONTENT = [
 M('vp_mix', 'Huni Dağılımı', 'Funnel Mix', 'matrix',
   'İçeriklerin satın alma niyetine göre dağılımını belirler. Satın almaya yakın içerikler önceliklidir. Satırlar 3. Pazarlama › İçerik Stratejisi › Huni Modeli\'nin aşamalarıdır (ör. F / D / K); model seçilmemişse ticari, bilgi ve marka / güven içerikleri.',
   'İçerik planı kurulurken.', 'K — Karar %50, F — Farkındalık %30, D — Değerlendirme %20.',
   'İçerik planının huni dağılımı: {rows}.', [CPROD, SEOY],
   rows=[{'id': 'commercial', 'label': 'Ticari / karar içerikleri'}, {'id': 'info', 'label': 'Bilgi içerikleri'}, {'id': 'brand', 'label': 'Marka / güven içerikleri'}],
   rowHead='İçerik türü',
   cols=[{'id': 'share', 'label': 'Pay', 'type': 'number', 'min': 0, 'max': 100, 'decimals': 0, 'unit': '%'}], gate=F_CONTENT_GATE),
 M('vp_new_vs_refresh', 'Yeni İçerik ve Güncelleme Dengesi', 'New vs Refresh', 'select',
   'Planda yeni içerik ile mevcut sayfaların güncellenmesi arasındaki dengeyi belirler.',
   'İçerik planı kurulurken.', '%70 yeni, %30 güncelleme.',
   'Yeni içerik ve güncelleme dengesi: {label}.', [CPROD, CSEO],
   [O('balanced', 'Dengeli: %70 yeni, %30 güncelleme (önerilen)', 'Düşen ve yakın sıradaki sayfalar düzenli güncellenir.', 'Çoğu site.', 'Ayda 1 güncelleme.',
      'Planlanan içeriklerin yaklaşık %70\'i yeni, %30\'u mevcut sayfa güncellemesidir; güncellemeler yakın sıra ve düşen sayfa listesinden seçilir.'),
    O('new_first', 'Yeni içerik ağırlıklı', 'Az sayfalı yeni siteler.', 'Yeni site.', '%90 yeni.',
      'Plan yeni içerik ağırlıklıdır; güncelleme yalnız düşen ya da kanibalize sayfalarda yapılır.'),
    O('refresh_first', 'Güncelleme ağırlıklı', 'Çok içerikli ama düşen siteler.', 'Eski blog arşivi.', '%60 güncelleme.',
      'Plan önce mevcut sayfaların güncellenmesine ayrılır; yeni içerik yalnız açık konularda açılır.')], gate=F_CONTENT_GATE),
 M('vp_clusters', 'Konu Kümesi Yaklaşımı', 'Topic Clusters', 'select',
   'İçeriklerin konu kümeleri (ana sayfa + destek yazıları) hâlinde mi, tekil yazılar olarak mı planlanacağını belirler. 2. Kararlar › Semantik SEO Uygulamaları\'nda “Konu kümeleri” seçiliyse bu karar oradan gelir.',
   'İçerik planı kurulurken.', 'Her hizmet için bir ana rehber ve 4–6 destek yazısı.',
   'İçerikler şu yaklaşımla planlanır: {label}.', [CSEO, EDIT],
   [O('pillar', 'Ana sayfa + destek yazıları (önerilen)', 'Her hizmet / kategori için kapsamlı ana sayfa ve ona bağlanan destek yazıları.', 'Birden çok hizmeti olan siteler.', 'Hizmet rehberi + SSS + karşılaştırma yazıları.',
      'Her ürün / hizmet kategorisi için bir ana içerik ve ona iç bağlantı veren destek yazıları planlanır; destek yazıları ana içerikten ve hizmet sayfasından bağlantı alır.'),
    O('single', 'Tekil yazılar', 'Her fırsat ayrı yazı.', 'Az içerikli projeler.', 'Fırsat başına bir yazı.',
      'Her fırsat ayrı yazı olarak planlanır; ilgili yazılar arasında iç bağlantı verilir.')], gate=F_CONTENT_GATE,
   derive={'from': 'semantic_rules', 'map': {'clusters': 'pillar'}}),
 M('vp_social_from_blog', 'Sosyal Paylaşımlar Blogdan Türesin', 'Derive Social from Blog', 'boolean',
   'Sosyal medya paylaşımlarının blog yazılarından türetilip türetilmeyeceğini belirler (İçerik Planlama › Sosyal Paylaşımlar\'daki “Paylaşım taslakları oluştur” kuralıyla). 3. Pazarlama › İçerik Türetme Modeli verilmişse bu karar oradan gelir.',
   'Blog ve sosyal medya birlikte planlanıyorsa.', 'Her yazıdan bir carousel ve bir Reels.',
   'Sosyal medya paylaşımlarının blog yazılarından türetilmesi {booltext}.', [SOCIAL, WRITER],
   gate=[{'field': 'vp_channels', 'in': ['blog']}, {'field': 'vp_channels', 'in': ['social']}],
   yes={'scenario': 'Blog ve sosyal medya birlikte planlanıyorsa; aynı araştırma iki kanalda kullanılır.', 'example': 'Her yazıdan sonraki günlerde bir carousel ve bir Reels taslağı.'},
   no={'scenario': 'Sosyal medyanın dili ve konuları blogdan çok farklıysa.', 'example': 'Ayrı sosyal medya takvimi.'},
   derive={'from': 'mk_derive', 'map': {'hub': True, 'mixed': True, 'independent': False}}),
 M('vp_seasonality', 'Mevsimsellik ve Takvim', 'Seasonality', 'multiselect',
   'Konuların haftalara yerleştirilmesinde mevsimselliğin nasıl kullanılacağını belirler.',
   'Takvim kurulurken.', 'Zirve aydan 6–8 hafta önce yayın, Özel Gün Listesi\'ndeki günler.',
   'Takvim şu mevsimsellik kurallarıyla kurulur: {labels}.', [CAL, FCST],
   [O('data_peaks', 'Veriden zirve aylar (önerilen)', '16 aylık veriden kelime / kategori bazında zirve aylar.', 'Her projede.', 'Kasım zirvesi.',
      'Her kategori için geçmiş veriden zirve aylar bulunur ve konu takvimi buna göre kurulur.'),
    O('lead_time', 'Zirveden 6–8 hafta önce yayın (önerilen)', 'Yeni içeriğin sıralamaya girmesi zaman alır.', 'Mevsimsel konular.', 'Kasım konusu eylül ortasında.',
      'Mevsimsel konuların içerikleri zirve ayından 6–8 hafta önce yayımlanır; güncellemeler 3–4 hafta önce yapılır.'),
    O('special_days', '13.6 Özel Günler', 'Plan dönemindeki özel günler takvime eklenir.', 'Özel Gün Takvimi açıksa.', 'Ramazan Bayramı paylaşımı.',
      'Özel Gün Listesi\'ndeki yüksek önemli günler sosyal medya takvimine ve gerekiyorsa reklam takvimine eklenir.'),
    O('quarter_themes', 'Çeyrek temaları', 'Her çeyreğe bir ana tema.', 'Kampanya odaklı planlar.', 'Q1 bütçe planlama teması.',
      'Her çeyreğe bir ana tema verilir; içerik ve reklamlar bu temayla uyumlu kurulur.')], gate=F_CONTENT_GATE),
]

META_GATE = [{'field': 'vp_channels', 'in': ['meta_ads']}]
F_META = [
 M('vp_meta_comp', 'Meta\'da Rakibe Göre Reklam', 'Meta Competitor-Based Ads', 'multiselect',
   'Meta\'da rakip odaklı reklam kurgusunu belirler. Türkiye\'de karşılaştırmalı reklamda rakibin ürün adı, markası, logosu ve unvanı kullanılamaz; Meta da rakibin müşteri kitlesini vermez.',
   'Rakip reklamları izleniyorsa.', 'Rakip açılarına karşı konumlama + benzer kitle + adsız karşılaştırma.',
   'Meta\'da rakibe göre reklam kurgusu: {labels}. Hiçbir reklamda rakibin ürün adı, markası, logosu ya da unvanı kullanılmaz (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 8).', [PAID, RIVAL],
   [O('positioning', 'Rakip mesajına karşı konumlama (önerilen)', '9.3 rakip reklam kayıtları ve Meta Reklam Kütüphanesi incelenir, sizin farklarınız öne çıkarılır.', 'Rakip reklamları kaydediliyorsa.', 'Rakipler fiyatla konuşuyor, siz hız ve garantiyle.',
      'Rakiplerin reklam açıları (fiyat, hız, kalite, garanti …) 9.3 kayıtlarından ve Meta Reklam Kütüphanesi\'nden çıkarılır; her açıya karşı sizin ispatlanabilir farkınızı öne çıkaran kreatif üretilir, rakip anılmaz.'),
    O('brand_interest', 'Rakip marka ilgi alanı hedeflemesi', 'Rakip markanın Meta\'da ilgi alanı olarak seçilebildiği durumlarda.', 'Rakip tanınmış bir markaysa.', 'İlgi alanı olarak rakip marka.',
      'Her rakip için Reklam Yöneticisi\'nde ilgi alanı olarak seçilebilir olup olmadığı kontrol edilir (Meta 2025\'te bazı ilgi alanlarını birleştirdi); seçilemiyorsa bu hedefleme atlanır ve raporda belirtilir.'),
    O('lookalike', 'Benzer kitle + Advantage+ kitle', 'Kendi müşteri listeniz ve piksel dönüşümleri tohum kitle olur.', 'Müşteri listesi ya da yeterli piksel verisi varsa.', '%1 benzer kitle.',
      'Tohum kitle kendi müşteri listesi (KVKK\'ya uygun, karmalanmış) ve piksel dönüşümleridir; Advantage+ kitle bu sinyallerle kurulur.'),
    O('comparative', 'Karşılaştırmalı reklam — rakip adı olmadan', 'Adsız kıyas (“piyasadaki benzer hizmetlere göre”), objektif ve ölçülebilir özellik, bağımsız raporla ispat.', 'Ölçülebilir üstünlüğünüz varsa.', '“Benzer hizmetlere göre 2 kat hızlı kurulum” (raporlu).',
      'Karşılaştırma rakip adı, markası, logosu ya da unvanı kullanılmadan, aynı ihtiyaca yönelik hizmetlerin objektif ve doğrulanabilir özelliği üzerinden yapılır; iddia üniversite, akredite ya da bağımsız kuruluş raporuyla ispatlanır (m. 9), rakip kötülenmez; yayın öncesi hukuk onayı zorunludur.')], gate=META_GATE),
 M('vp_meta_cat', 'Kategori Reklamlarının Yapısı', 'Meta Category Ads Structure', 'select',
   'Ürün / hizmet kategorisi reklamlarının Meta\'da nasıl yapılandırılacağını belirler.',
   'Birden çok kategori varsa.', 'Tek kampanyada kategori başına reklam seti.',
   'Meta kategori reklamları şu yapıyla kurulur: {label}.', [PAID, PLAN],
   [O('set_per_cat', 'Tek kampanya, kategori başına reklam seti (önerilen)', 'Bütçe tek kampanyada toplanır, öğrenme verisi bölünmez.', 'Çoğu proje.', '“Hizmetler” kampanyasında 4 set.',
      'Kategori reklamları tek kampanyada kategori başına reklam seti olarak kurulur; her setin kreatifleri ve açılış sayfası kategoriye özeldir.'),
    O('campaign_per_cat', 'Kategori başına kampanya', 'Bütçe kategori bazında kontrol edilir.', 'Kategorilerin bütçesi ayrı yönetiliyorsa.', '4 kampanya.',
      'Her kategori ayrı kampanyadır; her kampanyanın haftada yeterli dönüşüm alacak bütçesi olmalıdır.'),
    O('catalog', 'Katalog reklamları', 'Ürün kataloğuyla dinamik reklam.', 'E-ticaret ve katalog kuruluysa.', 'Advantage+ katalog reklamı.',
      'Kategori reklamları Meta kataloğundan ürün setleriyle dinamik olarak kurulur.')], gate=META_GATE),
 M('vp_meta_refresh', 'Kreatif Yenileme Sıklığı', 'Creative Refresh', 'select',
   'Meta kreatiflerinin ne sıklıkla yenileneceğini belirler.',
   'Reklam planı kurulurken.', '4 haftada bir.',
   'Meta kreatifleri {label} yenilenir.', [PAID],
   [O('2w', '2 haftada bir', 'Küçük kitleler, yüksek sıklık.', 'Dar hedef kitle.', '—', ''),
    O('4w', '4 haftada bir (önerilen)', 'Çoğu kampanya.', 'Orta büyüklükte kitle.', '—', ''),
    O('8w', '8 haftada bir', 'Geniş kitle, düşük sıklık.', 'Geniş kitle.', '—', '')], gate=META_GATE),
]

G_GATE = [{'field': 'vp_channels', 'in': ['google_ads']}]
F_GOOGLE = [
 M('vp_search', 'Arama Reklamları', 'Google Search Ads Plan', 'multiselect',
   'Arama reklamlarının fırsat analizinden nasıl kurulacağını belirler.',
   'Google Ads planlanıyorsa.', 'Ticari fırsatlardan reklam grupları + dönüşüm getiren terimlerin genişletilmesi + negatif liste.',
   'Google arama reklamları şu kurallarla planlanır: {labels}.', [SEM, PERF],
   [O('from_pool', 'Ticari fırsatlardan reklam grupları (önerilen)', 'İşlem ve ticari niyetli fırsatlar kategoriye göre reklam gruplarına ayrılır.', 'Her projede.', 'Hizmet başına reklam grubu.',
      'İşlem ve ticari niyetli fırsatlar ürün / hizmet kategorisine göre reklam gruplarına ayrılır; her grubun açılış sayfası kategorinin hizmet sayfasıdır.'),
    O('ads_proven', 'Dönüşüm getiren terimleri genişletme (önerilen)', 'Arama terimi raporundaki dönüşüm getiren terimler anahtar kelimeye alınır.', 'Ads geçmişi varsa.', 'Yeni tam eşleme kelimeler.',
      'Arama terimi raporunda dönüşüm getiren terimler anahtar kelime olarak eklenir; dönüşümsüz harcayan terimler negatife alınır.'),
    O('organic_gap', 'Organikte zayıf kelimelerde reklam', 'İçerik sıralamaya girene kadar reklam boşluğu kapatır.', 'Yeni içerik açılan konular.', 'Yeni hizmet sayfası için geçici reklam.',
      'Organikte sıralamaya giremeyen yüksek niyetli kelimelerde, içerik sıralamaya girene kadar arama reklamı verilir; organik sıra 3\'ün içine girince bütçe ölçülerek azaltılır.'),
    O('brand_overlap_test', 'Organikte ilk sıradaki kelimelerde ölçülü test', 'Organik zaten iyiyken reklamın ek dönüşüm getirip getirmediği ölçülür.', 'Bütçe büyükse.', '4 haftalık aç / kapat testi.',
      'Organikte ilk 3 sırada olunan kelimelerde reklam yalnız ölçülü testle (aç / kapat dönemleri karşılaştırılarak) sürdürülür.'),
    O('negatives', 'Negatif liste (önerilen)', 'Bilgi niyeti, iş ilanı, ücretsiz, staj vb.', 'Her projede.', '“iş ilanı”, “maaş” negatif.',
      'Bilgi niyetli ve ilgisiz aramalar (iş ilanı, maaş, staj, ücretsiz indir, pdf …) hesap düzeyinde negatif listeye alınır.')], gate=G_GATE),
 M('vp_g_comp', 'Google\'da Rakip Hedeflemesi', 'Google Competitor Targeting', 'multiselect',
   'Rakip odaklı Google reklamlarını belirler. Rakibin ziyaretçisi doğrudan hedeflenemez: rakip site adresleriyle kurulan özel segment, o sitelere benzeyen siteleri gezen kitleye ulaşır; reklam rakip sitede çıkmaz.',
   'Rakip listesi dolduysa.', 'Rakip URL özel segmenti Demand Gen\'de, aynı segment P-Max\'te sinyal.',
   'Google\'da rakip hedeflemesi: {labels}. Reklam metinlerinde rakibin ürün adı, markası, logosu ya da unvanı kullanılmaz.', [SEM, RIVAL],
   [O('url_segment', 'Rakip URL özel segmenti (önerilen)', 'Rakip site adresleri ve rakip marka aramalarıyla kurulan segment; Display, Gmail, Demand Gen ve Video kampanyalarında hedefleme.', 'Rakipler biliniyorsa.', 'Demand Gen kampanyası.',
      'Rakip site adresleri (9.1) ve rakip marka arama terimleriyle özel segment kurulur; segment Display, Gmail, Demand Gen ya da Video kampanyasında hedefleme olarak kullanılır. Segment rakibin ziyaretçilerine değil, o sitelere benzeyen siteleri gezen kitleye ulaşır; arama kampanyasında kullanılmaz.'),
    O('pmax_signal', 'Performance Max kitle sinyali', 'Aynı segment P-Max\'e sinyal olarak verilir.', 'P-Max kullanılıyorsa.', 'Varlık grubuna sinyal.',
      'Rakip URL özel segmenti Performance Max varlık gruplarına kitle sinyali olarak eklenir; sinyal sınır değildir, P-Max dışına da gösterir.'),
    O('brand_search', 'Rakip marka arama kampanyası', 'Rakip markayı arayanlara arama reklamı; İçerik Planlama › Google Ads Kampanyaları\'ndaki Rakip kampanyasıyla birleşir.', 'Rakip marka aranıyorsa.', 'Ayrı, düşük bütçeli kampanya.',
      'Rakip marka adları ayrı bir arama kampanyasında anahtar kelime olarak hedeflenir; reklam metninde rakip adı geçmez; marka hakkı ve haksız rekabet riski yayından önce hukuk birimiyle değerlendirilir.'),
    O('guide_pages', 'Karar rehberi açılış sayfaları — rakip adı olmadan', '“… nasıl seçilir / nelere bakılmalı” niyetine yönelik sayfalar.', 'Karşılaştırma niyetli aramalar varsa.', '“Ofis kiralarken nelere bakılmalı” sayfası.',
      'Karşılaştırma niyetli aramalar için rakip adı geçmeyen karar rehberi sayfaları planlanır; objektif ölçütler ve ispatlanabilir bilgiler kullanılır, yayın öncesi hukuk onayı alınır.')], gate=G_GATE),
 M('vp_pmax', 'Performance Max Yapısı', 'Performance Max Structure', 'select',
   'Performance Max kampanyalarının yapısını belirler. Her varlık grubunda en çok 50 arama teması olabilir.',
   'P-Max planlanıyorsa.', 'Tek kampanya, kategori başına varlık grubu.',
   'Performance Max yapısı: {label}.', [SEM, PLAN],
   [O('asset_group', 'Kategori başına varlık grubu (önerilen)', 'Tek kampanyada her kategori için ayrı varlık grubu; bütçe tek havuzda.', 'Çoğu proje.', '4 kategori, 4 varlık grubu.',
      'Tek Performance Max kampanyasında her ürün / hizmet kategorisi için ayrı varlık grubu kurulur; her grubun kendi metinleri, görselleri, en çok 50 arama teması ve kitle sinyali vardır.'),
    O('campaign', 'Kategori başına kampanya', 'Bütçe kategori bazında kontrol edilir.', 'Kategorilerin bütçesi ayrı yönetiliyorsa.', '4 kampanya.',
      'Her kategori ayrı Performance Max kampanyasıdır; her kampanyanın yeterli dönüşüm verisi alacak bütçesi olmalıdır.'),
    O('single_feed', 'Tek kampanya + ürün feed\'i', 'Merchant Center feed\'iyle tek kampanya.', 'E-ticaret.', 'Feed + tek varlık grubu.',
      'Tek Performance Max kampanyası Merchant Center feed\'iyle kurulur; ürün grupları kategoriye göre ayrılır.')], gate=G_GATE),
]

F_POOL = [
 M('vp_pool', 'Fırsat Havuzu', 'Opportunity Pool', 'records',
   'Claude\'un fırsat raporundaki fırsatların kayıtları. firsatlar.json içe aktarılır; durum, not ve bağlı blog / reklam grubu sizin girişinizdir ve yeniden içe aktarmada korunur.',
   'Aşama 2 bittikten sonra ve her aylık kontrolde.', 'FR-014 “… fiyatları”: puan 82, sıra 14 → 9, planlandı, Blog Yazıları B-012.',
   'Fırsat havuzu: {rows}.', [SEOY, ANAL]),
]

F_REP = [
 M('vp_stages', 'Promptu Üretilecek Aşamalar', 'Prompt Stages', 'multiselect',
   'Uygulama promptlarının hangi aşamaları içereceğini belirler. Seçilmezse uygun aşamaların hepsi üretilir. Her aşamanın sonunda Claude rapor verir ve onay bekler.',
   'Promptları almadan önce.', 'Veri toplama, fırsat raporu, içerik planı, reklam planı, marka bilinirliği planı, birleştirme, aylık güncelleme.',
   'Yıllık plan uygulama promptu şu aşamaları içerir: {labels}. Her aşamanın sonunda Claude rapor verir ve kullanıcı onayı olmadan sonraki aşamaya geçmez.', [PLAN, ANAL],
   [O('collect', 'Veri toplama ve kalite kontrolü (önerilen)', 'Seçilen kaynaklardan 16 aylık veri; CSV adımları, kalite raporu.', 'Her plan.', 'veri/ klasörü + veri-kalite-raporu.md.', ''),
    O('report', 'Fırsat ve rakip açığı raporu (önerilen)', 'Eşikler ve puanla fırsat listesi, rakip içerik açığı, organik rakip önerisi.', 'Her plan.', 'firsat-raporu.md + firsatlar.json.', ''),
    O('content', 'İçerik planı (önerilen)', 'Haftalık ve aylık blog / sosyal medya planı; 13.3 / 13.4 JSON.', 'Blog ya da sosyal medya planlanıyorsa.', 'icerik-plani.md + plan JSON.', '',
      showIf=[{'field': 'vp_channels', 'in': ['blog', 'social']}]),
    O('ads', 'Reklam planı (önerilen)', 'Meta ve Google kampanyaları, haftalık / aylık reklam ve bütçe planı; 13.9 / 13.10 JSON.', 'Reklam kanalı seçiliyse.', 'reklam-plani.md + plan JSON.', '',
      showIf=[{'field': 'vp_channels', 'in': ['google_ads', 'meta_ads']}]),
    O('awareness', 'Marka bilinirliği planı (önerilen)', 'Kampanya dönemleri, aylık farkındalık takvimi, video / PR / influencer / etkinlik planı, başlangıç değerleri ve brand lift uygunluğu.', 'Marka bilinirliği planlanıyorsa.', 'marka-bilinirligi-plani.md + plan-bilinirlik.json.', '',
      showIf=[{'field': 'vp_channels', 'in': ['awareness']}]),
    O('merge', 'Birleştirme ve kontrol (önerilen)', 'Tek plan JSON\'u; tarih, sayı, bütçe, metin sınırı ve hukuk kontrolleri.', 'İçerik ya da reklam planı varsa.', 'plan.json + kontrol-raporu.md.', ''),
    O('review', 'Aylık kontrol ve çeyreklik yeniden plan', 'Sıra değişimi, dönüşüm, bütçe sapması; çeyrek sonunda yeni plan.', 'Plan yürürlüğe girince her ay.', 'aylik-kontrol-YYYY-AA.md.', '')]),
 M('vp_env', 'Promptların Kullanılacağı Ortam', 'Prompt Environment', 'select',
   'Promptların Claude Code\'da mı, claude.ai projesinde mi çalıştırılacağını belirler. Dosya yolları ve veri yükleme adımları buna göre yazılır.',
   'Promptları almadan önce.', 'Claude Code: dosyalar proje klasöründe, MCP bağlantıları açık.',
   'Yıllık plan promptları şu ortamda çalıştırılır: {label}.', [PLAN],
   [O('claude_code', 'Claude Code (önerilen)', 'Dosyalar proje klasörüne yazılır; MCP bağlantıları ve CSV dosyaları yerelden okunur.', 'Veri dosyaları büyükse ve MCP kullanılıyorsa.', 'yillik-plan/ klasörü.',
      'Çıktılar proje kökünde yillik-plan/ klasörüne, ham veri yillik-plan/veri/ klasörüne yazılır.'),
    O('claude_ai', 'claude.ai projesi', 'CSV dosyaları sohbete ya da projeye yüklenir; çıktılar dosya olarak verilir.', 'Kod ortamı yoksa.', 'Projeye yüklenen CSV\'ler.',
      'CSV dosyaları sohbete yüklenir; Claude çıktıları indirilebilir dosya olarak verir.')]),
 M('vp_unit_budget', 'Aşama Başına SEO Aracı Birim Bütçesi', 'SEO Tool Unit Budget', 'number',
   'Semrush / Ahrefs gibi ücretli araçların API birimi harcamasını aşama başına sınırlar. Claude sınıra yaklaşınca durur ve sorar.',
   'SEO aracı MCP ya da API ile kullanılıyorsa.', '20.000 birim.',
   'SEO aracı API birimi harcaması aşama başına en çok {value}; sınıra yaklaşınca Claude durur, harcamayı raporlar ve devam için onay ister.', [ANAL, SEOY],
   unit='adet', min=0, max=10000000, gate=[{'field': 'vp_sources', 'in': ['semrush', 'ahrefs']}]),
]


# ---------- Marka bilinirliği eklentisi (2026-12-14) ----------
# Kullanıcı isteği: aramaya ve rakip taktiklerine dayanan plana farkındalık, ürün bilinirliği ve marka tanıtımı eklenir.
# Kararlar ve doğrulama: docs/veri-plan/MODUL-PLANI.md §6–§7. Kapı: vp_channels ∋ awareness.
BRANDM = P + 'marketing_strategy_brand/marka-yonetimi-muduru'
BRAND = BRANDM + '/marka-yoneticisi'
VIDEO = P + 'content_marketing/multimedya-icerik-muduru/video-icerik-yapimcisi'
INFL = P + 'social_media_marketing/influencer-ve-icerik-ureticileri-yoneticisi/influencer-pazarlama-uzmani'
LISTEN = P + 'social_media_marketing/sosyal-dinleme-ve-analitik-yoneticisi/sosyal-dinleme-uzmani'
EVENT = P + 'campaign_event_marketing/etkinlik-pazarlamasi-yoneticisi'
MEDIA = 'poz:kurumsal-iletisim:10.02/basin-ve-medya-iliskileri/kidemli-medya-iliskileri-uzmani'
SPONS = 'poz:kurumsal-iletisim:10.07/sponsorluk-yonetimi'
AW = [{'field': 'vp_channels', 'in': ['awareness']}]
AWL = lambda *v: AW + [{'field': 'vp_aw_levers', 'in': list(v)}]

SRC_VREACH = R('Google Ads — Video erişim kampanyaları', 'https://support.google.com/google-ads/answer/10581234?hl=en',
               'Verimli erişim (bumper + atlanabilir), atlanamaz erişim (15 sn; 30 sn ağırlıkla bağlı TV) ve hedef sıklık alt türleri.')
SRC_VFMT = R('Google Ads — Video reklam biçimleri', 'https://support.google.com/google-ads/answer/2375464?hl=en',
             'Bumper 6 sn; atlanabilir reklam 5 sn sonra geçilir; atlanamaz reklam 15–60 sn.')
SRC_TFREQ = R('Google Ads — Hedef sıklık', 'https://support.google.com/google-ads/answer/12400225?hl=en',
              'Haftalık 2–7, aylık 4–12 hedef; sıklık sınırı değildir.')
SRC_FCAP = R('Google Ads — Sıklık sınırı', 'https://support.google.com/google-ads/answer/6034106?hl=en',
             'Video kampanyalarında kampanya düzeyinde; Demand Gen kampanyalarında desteklenmez.')
SRC_DG = R('Google Ads — Demand Gen kampanyaları', 'https://support.google.com/google-ads/answer/13695777?hl=en',
           'YouTube, Discover, Gmail ve Görüntülü Reklam Ağı; teklif tıklama, dönüşüm ya da dönüşüm değeri — erişim hedefi yok.')
SRC_GBL = R('Google Ads — Brand Lift', 'https://support.google.com/google-ads/answer/9049825?hl=en',
            'Ücretsiz; her hesapta açık değil (hesap temsilcisi). En çok 3 ölçüt: reklam hatırlanması, bilinirlik, değerlendirme, beğeni, satın alma niyeti.')
SRC_GBLMIN = R('Google Ads — Brand Lift bütçe şartları', 'https://support.google.com/google-ads/answer/9049373?hl=en',
               '10 günlük en az bütçe ülke grubuna göre; Türkiye için tek soru 5.000 $, iki soru 10.000 $, üç soru 20.000 $ karşılığı.')
SRC_SLIFT = R('Google Ads — Search Lift', 'https://support.google.com/google-ads/answer/14716878?hl=en',
              'Reklamların YouTube ve Google aramasında marka / ürün aranma olasılığına etkisi; her hesapta açık değil.')
SRC_MGOAL = R('Meta — Kampanya amaçları ve performans hedefleri', 'https://www.facebook.com/business/help/1438417719786914',
              'Marka bilinirliği → reklam hatırlanma artışı; erişim → erişim ya da gösterim; video → ThruPlay ya da 2 sn sürekli izlenme.')
SRC_MRES = R('Meta — Rezervasyon (eski erişim ve sıklık)', 'https://www.facebook.com/business/help/251123081984768',
             '200.000 kişiden büyük kitle; 6 aya kadar önceden, sabit BGM ile; teslim %100 garanti değil.')
SRC_MBL = R('Meta — Brand Lift testleri', 'https://www.facebook.com/business/help/1693381447650068',
            'Test ve kontrol grubu; hesap temsilcisiyle ya da Deneyler\'de marka anketi testi olarak kurulur.')
SRC_MBLMIN = R('Meta — Brand Lift asgari bütçeleri', 'https://www.facebook.com/business/help/417527072254206',
               '15 Eylül 2026 itibarıyla; listede olmayan ülkeler (Türkiye dahil) için en az 15.000 $.')
SRC_LIBA = R('LinkedIn — Marka bilinirliği amacı', 'https://www.linkedin.com/help/lms/answer/a424570',
             'Erişim için optimize edilir.')
SRC_LITL = R('LinkedIn — Thought Leader reklamları', 'https://www.linkedin.com/help/lms/answer/a1399568',
             'Çalışan, üye ya da içerik üreticisi gönderisi, gönderi sahibinin izniyle tanıtılır.')
SRC_LIBL = R('LinkedIn — Brand Lift testleri', 'https://www.linkedin.com/help/lms/answer/a461474',
             'Tek soru için 60.000 $, iki soru 90.000 $, her ek soru +45.000 $; 14–90 gün.')
SRC_TTRF = R('TikTok — Erişim ve Sıklık', 'https://ads.tiktok.com/help/article/reach-frequency-ad-buying-type?lang=en',
             'Önceden rezervasyon; sıklık sınırı ya da hedef sıklık; hesapta yoksa satış temsilcisi.')
SRC_TTBL = R('TikTok — Brand Lift çalışmaları', 'https://ads.tiktok.com/resources/help/article/tiktok-brand-lift-studies?lang=en',
             'Yalnız hesap yöneticisi kurar; asgari tutar yayımlanmıyor.')
SRC_TTSPARK = R('TikTok — Spark Ads', 'https://ads.tiktok.com/help/article/spark-ads',
                'Kendi organik gönderileri ya da izinle içerik üreticisi gönderileri reklam olarak.')
SRC_RG2026 = R('Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliğinde Değişiklik (RG 1.7.2026, 33297)',
               'https://www.resmigazete.gov.tr/eskiler/2026/07/20260701-9.htm',
               'm. 23/A sosyal medya etkileyicileri (“Reklam” ya da “Tanıtım” zorunlu), m. 25/A hedefli reklamcılık, m. 18/8 yapay zekâ karakterleri; 1.8.2026\'da yürürlüğe girdi.')
SRC_KILAVUZ = R('Ticaret Bakanlığı — Sosyal medya etkileyicileri kılavuzu (2021)',
                'https://ticaret.gov.tr/haberler/ticaret-bakanligi-sosyal-medya-etkileyicileri-icin-kilavuz-yayimladi',
                'Reklam Kurulu ilke kararı (4.5.2021): reklam veren, ajans ve etkileyici ayrı ayrı sorumlu. 1.8.2026\'dan beri yönetmeliğin 23/A maddesi esas.')
SRC_SOS = R('IPA — Share of Search', 'https://ipa.co.uk/news/binet-presents-fast-cheap-predictive-share-of-search-metric',
            'Markanın organik aramalarının kategorideki bütün marka aramalarına oranı; pazar payının öncü göstergesi.')

AW_SECTIONS = [
 {'id': 'vp_aw_scope', 'name': 'Marka Bilinirliği: Hedef, Mesaj ve Bütçe', 'en': 'Brand Awareness: Goals, Message & Budget', 'icon': '✦',
  'refs': ['mk_brand_name', 'oc_tagline', 'oc_key_message', 'brand_tone', 'brand_personality', 'brand_address'],
  'desc': 'Farkındalık çalışmalarının hedefini, kullanılacak kaldıraçları (video ve erişim reklamları, marka içerikleri, PR ve influencer, etkinlik ve açık hava), reklam bütçesindeki farkındalık payını, yıl içindeki ritmi ve mesajın kaynağını belirler',
  'guide': {'purpose': 'Menünün öteki bölümleri müşterinin aradığı ve rakibin yaptığı üzerine kuruludur; bu bölüm talebi yaratan tarafı ekler: markayı ve ürünü henüz aramayan kitleye tanıtmak. Mesaj Ortak Bilgiler\'deki ana marka mesajı, ses tonu ve kişilikten gelir; burada yalnız hedef, kaldıraçlar, bütçe payı ve ritim seçilir.',
            'criteria': ['Farkındalık hedefi ölçülebilir mi? Marka araması, ses payı ya da brand lift gibi bir göstergeye bağlanmayan hedef yıl sonunda değerlendirilemez.',
                         'Bütçe payı bilinçli mi? Farkındalık reklamları kısa vadede satış getirmez; payı performans kampanyalarından ayrı izlenir.',
                         'Ana marka mesajı Ortak Bilgiler\'de yazılı mı? Bütün dönemler aynı ana mesaja bağlanır.'],
            'pitfalls': ['Farkındalık kampanyasını satış ya da tıklama sayısıyla değerlendirip erken kapatmak.',
                         'Her dönemde farklı bir ana mesaj kullanmak: hatırlanma tekrarla oluşur.',
                         'Farkındalık bütçesini performans bütçesinden ayırmadan aynı kampanyada karıştırmak.'],
            'resources': [SRC_SOS, SRC_VREACH, SRC_MGOAL]}},
 {'id': 'vp_aw_periods', 'name': 'Kampanya Dönemleri ve Temalar', 'en': 'Awareness Campaign Periods & Themes', 'icon': '◷',
  'desc': 'Yıl boyu süren görünürlüğün yanında yılda 2–4 büyük farkındalık kampanyasının dönemini, temasını, ana fikrini, kaldıraçlarını ve bütçe payını tutar',
  'guide': {'purpose': 'Sürekli görünürlük yıl boyu düşük yoğunlukta sürer; büyük kampanya dönemleri lansman, sezon ya da marka için önemli tarihlere yerleştirilir. Her dönemin bir teması ve tek bir ana fikri olur; bütün kaldıraçlar (video, içerik, PR, influencer, etkinlik) o temayla aynı dönemde çalışır.',
            'criteria': ['Dönemler talebin zirvesinden önce mi? Farkındalık, satın alma döneminden birkaç hafta önce başlar.',
                         'Her dönemin ölçülebilir bir hedefi var mı?',
                         'Dönem payları toplamı farkındalık bütçesini aşmıyor mu?'],
            'pitfalls': ['Kampanya dönemini zirve satış haftasına koymak: farkındalık geç kalır.',
                         'Bir dönemde bütün kaldıraçları açıp ölçümü ayıramamak.'],
            'resources': [SRC_TFREQ, SRC_MRES]}},
 {'id': 'vp_aw_ads', 'name': 'Video ve Erişim Reklamları', 'en': 'Video & Reach Ads', 'icon': '▷',
  'desc': 'Farkındalık reklamlarının platformlarını (YouTube, Demand Gen, Meta, LinkedIn, TikTok), sıklık yönetimini, kreatif kurallarını ve hedeflemesini belirler',
  'guide': {'purpose': 'Farkındalık reklamı satışa değil, kitlenin markayı görmesine ve hatırlamasına göre kurulur: erişim, sıklık, video izlenme ve reklam hatırlanması ölçülür. Google\'da YouTube video erişim kampanyaları farkındalık içindir; Demand Gen ise erişim hedefi sunmaz, ilgi ve değerlendirme adımına girer. Meta\'da Bilinirlik amacı, LinkedIn\'de Marka bilinirliği, TikTok\'ta Erişim amacı kullanılır.',
            'criteria': ['Her platformda farkındalık amacı mı seçili? Trafik ya da dönüşüm amaçlı kampanya farkındalık değildir.',
                         'Sıklık yönetimi belli mi? Aynı kişiye haftada birkaç kez ulaşmak hatırlanmayı artırır, çok fazlası bıktırır.',
                         'Videoda marka ve ana mesaj ilk saniyelerde mi?',
                         'Hedefli reklamda tüketiciye hedefleme ölçütleri sunuluyor mu, çocuklara profillemeyle reklam yapılmıyor mu (Yönetmelik m. 25/A)?'],
            'pitfalls': ['Demand Gen\'i erişim kampanyası sanmak: teklif yalnız tıklama ve dönüşüme göredir, sıklık sınırı yoktur.',
                         'Hedef sıklığı sıklık sınırı sanmak: hedef sıklık ortalamayı hedefler, üst sınır koymaz.',
                         'Yatay tek videoyu dikey yerleşimlerde (Shorts, Reels, TikTok) kırpılmış göstermek.'],
            'resources': [SRC_VREACH, SRC_VFMT, SRC_TFREQ, SRC_FCAP, SRC_DG, SRC_MGOAL, SRC_MRES, SRC_LIBA, SRC_LITL, SRC_TTRF, SRC_TTSPARK, SRC_RG2026]}},
 {'id': 'vp_aw_content', 'name': 'Marka İçerikleri, PR, Influencer ve Etkinlik', 'en': 'Brand Content, PR, Influencers & Events', 'icon': '❖',
  'refs': ['oc_proof', 'oc_metrics'],
  'desc': 'Blog ve sosyal medya takviminde marka içeriklerinin temalarını ve payını, PR ve medya çalışmalarını, influencer ve içerik üretici iş birliklerini ve etkinlik, sponsorluk ve açık hava çalışmalarını belirler',
  'guide': {'purpose': 'Arama odaklı içerik planına marka içerikleri eklenir: marka hikâyesi, uzmanlık, ekip, müşteri hikâyeleri. PR, influencer ve etkinlikler aynı kampanya dönemlerine bağlanır. Influencer paylaşımlarında 1 Ağustos 2026\'dan beri Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 23/A geçerlidir: “Reklam” ya da “Tanıtım” ifadesi ve reklam verenin adı zorunludur.',
            'criteria': ['Marka içeriklerinin payı takvimde belli mi?',
                         'Her influencer iş birliğinde yazılı sözleşme ve reklam etiketi yükümlülüğü var mı?',
                         'Etkinlik, sponsorluk ve açık hava çalışmalarında ölçüm (QR, UTM, kişiye özel kod) kurulu mu?'],
            'pitfalls': ['Influencer paylaşımında yalnız #işbirliği ya da #sponsor gibi etiket kullanmak: yönetmelik “Reklam” ya da “Tanıtım” ifadesini ister.',
                         'Hediye ürünü reklam saymamak: ücretsiz ürün de reklam ilişkisidir.',
                         'Müşteri hikâyesini izinsiz yayımlamak.'],
            'resources': [SRC_RG2026, SRC_KILAVUZ, SRC_LITL, SRC_TTSPARK]}},
 {'id': 'vp_aw_measure', 'name': 'Bilinirlik Ölçümü ve Takip', 'en': 'Awareness Measurement & Tracking', 'icon': '◔',
  'desc': 'Bilinirliğin nasıl ölçüleceğini (marka araması, ses payı, erişim, brand lift, anma, doğrudan trafik), yıllık bilinirlik hedeflerini ve aylık takip tablosunu tutar',
  'guide': {'purpose': 'Bilinirlik satışla değil öncü göstergelerle ölçülür. Marka araması Search Console ve Google Ads\'te, ses payı markanın aramalarının kategorideki bütün marka aramalarına oranıyla (share of search), erişim ve sıklık reklam panellerinden, anmalar sosyal dinlemeyle izlenir. Brand lift çalışmaları ücretsiz ama asgari harcama ister ve her hesapta açık değildir.',
            'criteria': ['Başlangıç değerleri (kampanya öncesi marka araması ve ses payı) kayıtlı mı?',
                         'Ses payı hesabında aynı rakip ve aynı kategori kelimeleri her ay kullanılıyor mu?',
                         'Brand lift için bütçe platformun asgari tutarını karşılıyor mu?'],
            'pitfalls': ['Kampanya öncesi ölçüm almadan kampanyayı başlatmak: artış ölçülemez.',
                         'Marka aramasındaki mevsimsel değişimi kampanya etkisi sanmak: önceki yılın aynı ayıyla karşılaştırılır.',
                         'Brand lift asgari bütçesini karşılamayan çalışmayı planlamak.'],
            'resources': [SRC_SOS, SRC_GBL, SRC_GBLMIN, SRC_SLIFT, SRC_MBL, SRC_MBLMIN, SRC_LIBL, SRC_TTBL]}},
]

LEVERS = [O('video_reach', 'Video ve erişim reklamları (önerilen)', 'YouTube, Meta, LinkedIn ve TikTok\'ta erişim, sıklık ve video izlenme amaçlı reklamlar.', 'Farkındalık için reklam bütçesi ayrılıyorsa.', 'Çeyrek başında YouTube ve Reels video erişim kampanyası.', ''),
          O('brand_content', 'Marka içerikleri (organik)', 'Blog ve sosyal medya takvimine marka hikâyesi, uzmanlık ve ekip içerikleri.', 'Her projede.', 'Ayda iki uzmanlık yazısı ve bir kurucu videosu.', ''),
          O('pr_influencer', 'PR, medya ve influencer', 'Basın, röportaj, influencer ve içerik üretici iş birlikleri.', 'Haber değeri olan gelişmeler ya da güven gerektiren kategoriler.', 'Lansman haftasında basın bülteni ve üç mikro influencer paylaşımı.', ''),
          O('offline', 'Etkinlik, sponsorluk, açık hava', 'Fuar, webinar, sponsorluk, açık hava ve topluluk etkinlikleri.', 'Yerel ya da sektörel görünürlük önemliyse.', 'Sektör fuarına stand + şehir içi açık hava.', '')]

F_AW_SCOPE = [
 M('vp_aw_goal', 'Farkındalık Hedefi', 'Awareness Goal', 'multiselect',
   'Farkındalık çalışmalarının neyi amaçladığını belirler. Ölçüm ve kreatif bu hedefe göre kurulur.',
   'Farkındalık planına başlarken.', 'Yeni ürünün lansmanı + kategori içinde akla gelen marka olmak.',
   'Farkındalık çalışmalarının hedefi: {labels}.', [BRANDM, BRAND],
   [O('brand_intro', 'Markayı tanıtmak (yeni ya da az bilinen marka)', 'Marka adının ve ne yaptığının bilinmesi.', 'Yeni marka ya da yeni pazar.', 'Marka adı ve tek cümlelik vaat.',
      'Ölçüm marka araması ve reklam hatırlanmasıyla yapılır; her içerikte marka adı ve ne yaptığı tek cümleyle yer alır.'),
    O('product', 'Ürün / hizmet bilinirliği', 'Belirli bir ürün ya da hizmetin tanınması.', 'Marka biliniyor ama ürün bilinmiyorsa.', 'Yeni hizmetin tanıtım serisi.',
      'Her dönemde öne çıkarılacak ürün / hizmet Ortak Bilgiler › Ürün / Hizmet Listesi\'nden seçilir; ölçüm ürün adıyla yapılan aramalarla da yapılır.'),
    O('launch', 'Lansman', 'Belirli bir tarihte yeni ürün, şube ya da marka.', 'Lansman takvimi varsa.', 'Lansmandan 4 hafta önce başlayan kampanya.',
      'Lansman dönemi kampanya dönemleri tablosunda ayrı satırdır; lansmandan önce merak, lansman haftasında yoğun erişim, sonrasında hatırlatma planlanır.'),
    O('top_of_mind', 'Kategoride akla gelen ilk marka olmak', 'Kategori aramalarında ve ihtiyaç anında hatırlanma.', 'Rekabetin yoğun olduğu kategoriler.', 'Ses payının yıllık artışı.',
      'Ana gösterge ses payıdır (markanın aramalarının kategorideki bütün marka aramalarına oranı); aynı mesaj yıl boyu tekrar edilir.'),
    O('reposition', 'Yeniden konumlama', 'Markanın algısını yeni bir yöne taşımak.', 'Hizmet kapsamı ya da hedef kitle değiştiyse.', 'Kurumsal hizmet algısından KOBİ\'lere açılma.',
      'Yeni konum Ortak Bilgiler › Ana Marka Mesajı\'na yazılır; eski mesajla çelişen içerikler güncellenir; ölçüm brand lift ya da anket ile yapılır.')], gate=AW,
   recommend=[{'field': 'mk_goals', 'map': {'awareness': ['brand_intro', 'top_of_mind']}}]),
 M('vp_aw_levers', 'Farkındalık Kaldıraçları', 'Awareness Levers', 'multiselect',
   'Farkındalık planına girecek kaldıraçları belirler. Bu bölümdeki ayrıntı kararları seçilen kaldıraçlara göre açılır.',
   'Farkındalık planına başlarken.', 'Video erişim reklamları + marka içerikleri + mikro influencer.',
   'Farkındalık planı şu kaldıraçlarla kurulur: {labels}.', [BRANDM, PLAN], LEVERS, gate=AW,
   recommend=[{'field': 'mk_pr_on', 'map': {True: ['pr_influencer']}}, {'field': 'mk_evt_on', 'map': {True: ['offline']}}]),
 M('vp_aw_split', 'Reklam Bütçesinde Farkındalık Payı', 'Awareness Share of Ad Budget', 'number',
   'Reklam bütçesinin yüzde kaçının farkındalık kampanyalarına ayrılacağını belirler. Toplam bütçe Pazarlama\'daki Google Ads, Meta Ads, LinkedIn ve TikTok aylık bütçelerinden gelir; plan aylara dağıtırken bu oranı korur.',
   'Video ve erişim reklamları seçiliyse.', '%30 farkındalık, %70 performans.',
   'Reklam bütçesinin {value} kadarı farkındalık kampanyalarına, kalanı performans kampanyalarına ayrılır; oran aylara dağıtımda da korunur ve iki bütçe ayrı raporlanır.', [PLAN, ROI],
   unit='%', min=0, max=100, default=30, gate=AWL('video_reach')),
 M('vp_aw_rhythm', 'Farkındalık Ritmi', 'Awareness Rhythm', 'select',
   'Farkındalık çalışmalarının yıl içinde nasıl dağılacağını belirler.',
   'Farkındalık planına başlarken.', 'Yıl boyu düşük yoğunlukta görünürlük + yılda üç kampanya dönemi.',
   'Farkındalık ritmi: {label}.', [PLAN, CAL],
   [O('always_on_bursts', 'Sürekli görünürlük + dönemsel kampanyalar (önerilen)', 'Yıl boyu düşük yoğunluk; yılda 2–4 yoğun dönem.', 'Çoğu marka.', 'Her ay küçük erişim bütçesi + üç büyük dönem.',
      'Farkındalık bütçesinin yaklaşık %40\'ı yıl boyu sürekli görünürlüğe, %60\'ı kampanya dönemlerine ayrılır; dönemler Kampanya Dönemleri tablosundan alınır.'),
    O('bursts_only', 'Yalnız dönemsel kampanyalar', 'Lansman, sezon ya da özel günlerde yoğun dönemler.', 'Bütçe sınırlı ya da sezonluk iş.', 'Yılda iki lansman kampanyası.',
      'Farkındalık bütçesi yalnız kampanya dönemlerinde harcanır; dönemler arasında marka içerikleri organik olarak sürer.'),
    O('always_on', 'Yalnız sürekli görünürlük', 'Bütçe yıl boyu eşit dağılır.', 'Sezonsuz işler.', 'Her ay aynı erişim bütçesi.',
      'Farkındalık bütçesi aylara eşit dağıtılır; içerik temaları aylık değişir.')], gate=AW),
 M('vp_aw_message', 'Mesajın Kaynağı', 'Message Source', 'multiselect',
   'Farkındalık içeriklerinin ve reklamlarının mesajının nereden alınacağını belirler. Ana mesaj, ses tonu ve kişilik Ortak Bilgiler\'den gelir; burada yalnız kullanılacak kaynaklar seçilir.',
   'Kreatif üretiminden önce.', 'Ana marka mesajı + ses tonu + dönem teması.',
   'Farkındalık mesajı şu kaynaklardan alınır: {labels}.', [BRAND, WRITER],
   [O('key_message', 'Ortak Bilgiler › Ana Marka Mesajı (önerilen)', 'Bütün dönemlerde aynı ana mesaj.', 'Her projede.', 'Tek cümlelik marka vaadi.',
      'Bütün farkındalık içerikleri Ortak Bilgiler › Ana Marka Mesajı\'na bağlanır; mesaj dönemden döneme değişmez, yalnız anlatım değişir.'),
    O('tone', 'Ses tonu, kişilik ve hitap (önerilen)', 'Ortak Bilgiler\'deki marka ses tonu, kişilik ve hitap şekli.', 'Her projede.', 'Samimi, uzman, “siz” hitabı.',
      'Metinler Ortak Bilgiler › Marka Ses Tonu, Marka Kişiliği ve Hitap Şekli\'ne uyar.'),
    O('period_theme', 'Dönem teması (önerilen)', 'Her kampanya döneminin teması ve ana fikri.', 'Dönemsel kampanya varsa.', 'Q2 teması: “yeni başlayanlar için”.',
      'Her kampanya döneminin teması ve ana fikri Kampanya Dönemleri tablosundan alınır; tema ana marka mesajıyla çelişmez.'),
    O('proof', 'Kanıtlar (referanslar ve başarı metrikleri)', 'Ortak Bilgiler › Referanslar ve Başarı Metrikleri.', 'Güven gerektiren kategoriler.', '“500+ işletme” gibi kaynaklı rakam.',
      'Kanıt olarak yalnız Ortak Bilgiler › Referanslar (logo izni “Var” olanlar) ve Başarı Metrikleri (kaynağıyla) kullanılır.')], gate=AW),
]

F_AW_PERIODS = [
 M('vp_aw_campaigns', 'Kampanya Dönemleri', 'Campaign Periods', 'records',
   'Yıl içindeki büyük farkındalık kampanyalarını tutar: dönem, tarih, tema ve ana fikir, kaldıraçlar, bütçe payı ve dönemin hedefi. Boş bırakılırsa Claude geçmiş veriden zirve aylarını bulup dönem önerir.',
   'Dönemsel kampanya planlanıyorsa.', 'Q1 Lansman — 1 Şubat–15 Mart — “ilk adım” — video + PR — %35.',
   'Farkındalık kampanya dönemleri: {rows}. Boş bırakılan dönemler için Claude geçmiş 16 aylık veriden zirve aylarını bulup öneri yapar.', [CAL, BRANDM],
   columns=[{'id': 'name', 'label': 'Dönem', 'type': 'text', 'placeholder': 'ör. Bahar lansmanı'},
            {'id': 'start', 'label': 'Başlangıç', 'type': 'date'},
            {'id': 'end', 'label': 'Bitiş', 'type': 'date'},
            {'id': 'theme', 'label': 'Tema / ana fikir', 'type': 'text', 'placeholder': 'ör. Yeni başlayanlar için kolaylık'},
            {'id': 'levers', 'label': 'Kaldıraçlar', 'type': 'multiselect', 'options': [{'value': o['value'], 'label': o['label'].replace(' (önerilen)', '')} for o in LEVERS]},
            {'id': 'share', 'label': 'Bütçe payı', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100},
            {'id': 'goal', 'label': 'Dönemin hedefi', 'type': 'text', 'placeholder': 'ör. Marka araması +%20'}],
   layout='cards', summaryCols=['start', 'end', 'theme'], addLabel='Dönem ekle',
   gate=AW + [{'field': 'vp_aw_rhythm', 'in': ['always_on_bursts', 'bursts_only']}]),
]

F_AW_ADS = [
 M('vp_aw_platforms', 'Farkındalık Reklam Platformları', 'Awareness Ad Platforms', 'multiselect',
   'Farkındalık reklamlarının hangi platformlarda ve hangi kampanya türüyle verileceğini belirler. LinkedIn ve TikTok ayrıntıları 11. LinkedIn ve Pazarlama › TikTok Ads kararlarındadır.',
   'Video ve erişim reklamları seçiliyse.', 'YouTube video erişim + Meta Bilinirlik.',
   'Farkındalık reklamları şu platformlarda verilir: {labels}.', [PLAN, PAID, SEM],
   [O('youtube', 'Google: YouTube video erişim (önerilen)', 'Verimli erişim, atlanamaz erişim ya da hedef sıklık kampanyası.', 'Video kreatifi varsa.', 'Bumper + atlanabilir reklam, haftada 3 hedef sıklık.',
      'YouTube video erişim kampanyası kurulur: verimli erişim (6 sn bumper + atlanabilir reklam; çoklu biçimde akış ve Shorts), atlanamaz erişim (15 sn; 30 sn ağırlıkla bağlı TV) ya da hedef sıklık (haftada 2–7 ya da ayda 4–12). Video görüntüleme kampanyası (hedef görüntüleme başı maliyet) yalnız izlenme hedefinde kullanılır.'),
    O('demand_gen', 'Google: Demand Gen (ilgi ve değerlendirme)', 'YouTube, Discover, Gmail ve Görüntülü Reklam Ağı.', 'Farkındalıktan sonraki adım için.', 'Video izleyenlere Demand Gen.',
      'Demand Gen erişim hedefi sunmaz (teklif tıklama, dönüşüm ya da dönüşüm değeri) ve sıklık sınırı desteklemez; farkındalık kampanyasının ikinci adımı olarak video izleyen ve siteyi ziyaret eden kitleye ilgi / değerlendirme amacıyla kullanılır.'),
    O('meta', 'Meta: Bilinirlik (önerilen)', 'Facebook, Instagram ve Threads\'te erişim, reklam hatırlanması ve video izlenme.', 'Meta kullanılıyorsa.', 'Reels ağırlıklı erişim kampanyası.',
      'Meta\'da Bilinirlik amacı kullanılır: performans hedefi reklam hatırlanma artışı, erişim ya da video (ThruPlay / 2 sn sürekli izlenme). Sıklık sınırı yalnız erişim ve ThruPlay hedeflerinde verilir. 200.000 kişiden büyük kitlede sabit BGM ile önceden Rezervasyon yapılabilir.'),
    O('linkedin', 'LinkedIn: Marka bilinirliği', 'Erişim için optimize edilen B2B kampanyası; Thought Leader reklamları.', 'B2B ve işveren markası.', 'Kurucunun gönderisi Thought Leader reklamı.',
      'LinkedIn\'de Marka bilinirliği amacı (erişime göre optimize) kullanılır; çalışan ya da uzman gönderileri sahibinin izniyle Thought Leader reklamı olarak tanıtılır. Ayrıntılar 11. LinkedIn menüsündeki kararlara uyar.'),
    O('tiktok', 'TikTok: Erişim', 'Erişim amacı ya da Erişim ve Sıklık rezervasyonu; Spark Ads.', 'Genç kitle ve kısa video.', 'İçerik üreticisi videosu Spark Ads ile.',
      'TikTok\'ta Erişim amacı (açık artırma) kullanılır; Erişim ve Sıklık rezervasyonu hesapta yoksa satış temsilcisiyle açılır. Organik ya da izinli içerik üreticisi videoları Spark Ads olarak tanıtılır.')],
   gate=AWL('video_reach'),
   recommend=[{'field': 'mk_ads_channels', 'map': {'google': ['youtube'], 'meta': ['meta'], 'linkedin': ['linkedin'], 'tiktok': ['tiktok']}}]),
 M('vp_aw_freq', 'Sıklık Yönetimi', 'Frequency Management', 'select',
   'Aynı kişiye ne sıklıkla ulaşılacağını belirler. Hatırlanma tekrarla oluşur, ama fazla tekrar bıktırır.',
   'Video ve erişim reklamları seçiliyse.', 'Haftada 2–3 gösterim hedefi.',
   'Farkındalık reklamlarında sıklık: {label}.', [PLAN, PAID],
   [O('target', 'Hedef sıklık: haftada 2–3 (önerilen)', 'Ortalama haftalık gösterim hedefi.', 'Çoğu farkındalık kampanyası.', 'YouTube hedef sıklık 3.',
      'YouTube\'da hedef sıklık kampanyası haftada 2–3 hedefle kurulur (hedef sıklık sıklık sınırı değildir); öteki platformlarda haftada 3 gösterim üst sınırı uygulanır.'),
    O('cap', 'Sıklık sınırı: haftada en çok 5', 'Kişi başına üst sınır.', 'Küçük kitle ya da uzun kampanya.', 'Haftada en çok 5 gösterim.',
      'Video kampanyalarında, Meta erişim / ThruPlay hedeflerinde, LinkedIn ve TikTok\'ta kişi başına haftada en çok 5 gösterim sınırı konur; Demand Gen\'de sıklık sınırı yoktur.'),
    O('platform', 'Platform yönetsin', 'Sıklık platformun otomatik ayarına bırakılır.', 'Kısa süreli kampanya.', 'Varsayılan ayar.',
      'Sıklık platformların otomatik ayarına bırakılır; ortalama sıklık haftalık raporlanır, haftada 7\'yi aşarsa kreatif yenilenir ya da kitle genişletilir.')], gate=AWL('video_reach')),
 M('vp_aw_creative', 'Farkındalık Kreatif Kuralları', 'Awareness Creative Rules', 'multiselect',
   'Farkındalık videolarının ve görsellerinin nasıl hazırlanacağını belirler. Genel video reklam standardı Pazarlama › Reklam Ortak Kuralları\'ndadır.',
   'Video ve erişim reklamları seçiliyse.', 'Marka ilk 5 saniyede, altyazılı, dikey sürüm.',
   'Farkındalık kreatiflerinde şu kurallar uygulanır: {labels}.', [VIDEO, BRAND],
   [O('brand_first', 'Marka ve ana mesaj ilk 5 saniyede (önerilen)', 'Atlanabilir reklam 5 saniyeden sonra geçilebilir.', 'Her video.', 'Logo ve vaat ilk sahnede.',
      'Marka adı ya da logosu ve ana mesaj videonun ilk 5 saniyesinde görünür; atlanabilir reklam 5 saniye sonra geçilebildiği için asıl mesaj sona bırakılmaz.'),
    O('sound_off', 'Sesi kapalı izlemeye uygun (önerilen)', 'Altyazı ve ekran yazısı.', 'Sosyal akış videoları.', 'Altyazılı Reels.',
      'Videolar sessiz izlemeye uygun hazırlanır: altyazı ve ana mesajı taşıyan ekran yazısı bulunur.'),
    O('vertical', 'Dikey (9:16) sürüm (önerilen)', 'Shorts, Reels ve TikTok için ayrı sürüm.', 'Dikey yerleşimler kullanılıyorsa.', '16:9 ve 9:16 ayrı kurgu.',
      'Her video için dikey 9:16 sürüm ayrı kurgulanır; yatay video dikey yerleşimde kırpılarak kullanılmaz.'),
    O('bumper', '6 saniyelik kısa kesim', 'Bumper reklam için.', 'YouTube verimli erişim ve hedef sıklık.', 'Ana videodan 6 sn kesim.',
      'Ana videodan tek mesajlı 6 saniyelik bumper kesimi hazırlanır.'),
    O('series', 'Seri ve tekrar eden format', 'Aynı formatın farklı bölümleri.', 'Sürekli görünürlük.', '“60 saniyede ipucu” serisi.',
      'Sürekli görünürlük içerikleri tanınır bir seri formatında (aynı açılış, aynı görsel dil) üretilir.'),
    O('ai_label', 'Yapay zekâ karakteri etiketlenir (önerilen)', 'Ticari Reklam Yönetmeliği m. 18/8 (1.8.2026).', 'Yapay zekâ ile üretilen insan benzeri karakter ya da ses varsa.', '“Bu videodaki karakter yapay zekâ ile üretilmiştir.”',
      'Reklamda yapay zekâ ile üretilmiş, insandan ayırt edilemeyen dijital karakter ya da yazılım kullanılıyorsa bu durum açık, anlaşılır ve ayırt edilebilir biçimde belirtilir (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 18/8, 1.8.2026; uygulaması hukuk birimiyle teyit edilir).')],
   gate=AWL('video_reach')),
 M('vp_aw_targeting', 'Farkındalık Hedeflemesi', 'Awareness Targeting', 'multiselect',
   'Farkındalık reklamlarının kime gösterileceğini belirler. Farkındalık için geniş kitle esastır; dar hedefleme maliyeti artırır.',
   'Video ve erişim reklamları seçiliyse.', 'Geniş kitle + mevcut müşteriler hariç + video izleyenlere ikinci adım.',
   'Farkındalık hedeflemesi: {labels}.', [PAID, PLAN],
   [O('broad', 'Geniş kitle: konum ve yaş (önerilen)', 'Ayrıntılı hedefleme olmadan.', 'Çoğu farkındalık kampanyası.', 'Türkiye, 25–54.',
      'Farkındalık kampanyaları konum ve yaşla sınırlanan geniş kitleye verilir; ayrıntılı ilgi alanı hedeflemesi yalnız kategori net değilse eklenir.'),
    O('interests', 'İlgi alanı ve yaşam olayları', 'Kategoriyle ilgili ilgi alanları.', 'Niş kategoriler.', 'Yeni iş kuranlar.',
      'İlgi alanı ve yaşam olayı hedeflemesi kategoriyle doğrudan ilgili seçeneklerle sınırlanır; her platformda seçeneğin hâlâ geçerli olduğu kampanya kurulurken kontrol edilir.'),
    O('lookalike', 'Benzer kitle', 'Mevcut müşterilere benzeyen kitle.', 'Rızalı müşteri listesi ya da onaylı piksel olayı varsa.', 'Müşteri listesinden benzer kitle.',
      'Benzer kitle kaynağı olarak yalnız hukuki dayanağı olan müşteri listeleri ya da onaylı piksel olayları kullanılır.'),
    O('exclude_customers', 'Mevcut müşteriler hariç (önerilen)', 'Farkındalık bütçesi yeni kitleye harcanır.', 'Müşteri listesi varsa.', 'Satın alanlar hariç.',
      'Mevcut müşteri listesi ve son 90 günde dönüşen ziyaretçiler farkındalık kampanyalarından hariç tutulur.'),
    O('next_step', 'Video izleyenlere ikinci adım (önerilen)', 'İzleyenler ilgi / değerlendirme kampanyasına alınır.', 'Video erişim kampanyası varsa.', 'Videonun %50\'sini izleyenlere Demand Gen.',
      'Farkındalık videolarını izleyenler (YouTube\'da izleyici, Meta\'da ThruPlay kitlesi) ilgi / değerlendirme kampanyasına ve Meta / Google reklam planlarına girdi olur; kitleler yalnız çerez onayı veren ziyaretçilerden oluşur.'),
    O('targeted_ad_law', 'Hedefli reklam bilgilendirmesi ve çocuk koruması (önerilen)', 'Ticari Reklam Yönetmeliği m. 25/A (1.8.2026).', 'Kişisel veriye dayalı hedefleme yapılıyorsa.', 'Sitedeki kişiselleştirilmiş reklam alanında “Bu reklamı neden görüyorum” bilgisi.',
      'Kişisel veriye dayalı hedefli reklamda reklamın hangi ölçütlerle gösterildiği ve bunların nasıl değiştirilebileceği tüketiciye doğrudan ve kolay erişilebilir biçimde sunulur (platformların “bu reklamı neden görüyorum” bilgisi açık tutulur, sitedeki kişiselleştirilmiş alanlarda ayrıca açıklanır); çocuk olduğu bilinen ya da makul olarak bilinmesi gereken kişilere profillemeyle hedefli reklam yapılmaz (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 25/A, 1.8.2026; hukuk birimiyle teyit edilir).')],
   gate=AWL('video_reach')),
]

F_AW_CONTENT = [
 M('vp_aw_pillars', 'Marka İçerik Temaları', 'Brand Content Pillars', 'multiselect',
   'Blog ve sosyal medya takvimine girecek marka içeriklerinin temalarını belirler. Bu içerikler arama fırsatından değil marka tanıtımından gelir.',
   'Marka içerikleri seçiliyse.', 'Uzmanlık + ekip + müşteri hikâyeleri.',
   'Marka içerikleri şu temalardan oluşur: {labels}.', [BRAND, CPROD, SOCIAL],
   [O('story', 'Marka hikâyesi ve değerler', 'Neden kurulduğu, neye inandığı.', 'Yeni markalar.', 'Kuruluş hikâyesi videosu.', ''),
    O('expertise', 'Uzmanlık ve düşünce liderliği (önerilen)', 'Sektöre dair görüş, rehber ve öngörü.', 'B2B ve uzmanlık gerektiren hizmetler.', 'Sektör raporu yorumu.', ''),
    O('people', 'Kurucu ve ekip', 'İnsan yüzü; çalışan ve kurucu içerikleri.', 'Güven gerektiren kategoriler.', 'Ekipten bir gün.', ''),
    O('customers', 'Müşteri hikâyeleri', 'İzinli müşteri deneyimleri.', 'Referansı olan işletmeler.', 'Müşteri röportajı.',
      'Müşteri hikâyeleri yalnız yazılı izinle ve Ortak Bilgiler › Referanslar\'daki izin durumuna göre yayımlanır.'),
    O('product_education', 'Ürün / hizmet tanıtımı ve kullanım', 'Ürünün ne işe yaradığı ve nasıl kullanıldığı.', 'Ürün bilinirliği hedefi varsa.', '60 saniyede kullanım.', ''),
    O('behind', 'Kamera arkası', 'Üretim, hazırlık, süreç.', 'Süreci ilgi çeken işler.', 'Üretim hattından kısa video.', ''),
    O('impact', 'Sosyal sorumluluk', 'Topluluğa ve çevreye katkı.', 'Somut bir çalışma varsa.', 'Gönüllülük günü.',
      'Sosyal sorumluluk ve çevre beyanları yalnız belgelenebilen çalışmalar için yapılır; çevresel beyanlarda Ticari Reklam Yönetmeliği\'ndeki kurallara uyulur.'),
    O('community', 'Topluluk ve kullanıcı içeriği', 'Kullanıcıların paylaşımları.', 'Aktif topluluk varsa.', 'Kullanıcı paylaşımlarının derlemesi.',
      'Kullanıcı içerikleri yalnız sahibinin izniyle ve kaynağı belirtilerek paylaşılır.')], gate=AWL('brand_content')),
 M('vp_aw_brand_share', 'Takvimde Marka İçeriklerinin Payı', 'Brand Content Share', 'number',
   'Blog ve sosyal medya takviminde marka içeriklerinin yüzde kaç yer alacağını belirler. Kalan pay arama fırsatlarından gelen içeriklerdir.',
   'Marka içerikleri seçiliyse.', '%25.',
   'Blog ve sosyal medya takviminde içeriklerin {value} kadarı marka içeriği, kalanı arama fırsatlarından gelen içeriktir; oran haftalık plana uygulanır.', [CPROD, PLAN],
   unit='%', min=0, max=100, default=25, gate=AWL('brand_content')),
 M('vp_aw_pr', 'PR ve Medya Çalışmaları', 'PR & Media', 'multiselect',
   'Farkındalık için yapılacak PR ve medya çalışmalarını belirler. Basın bülteni biçimi ve basın iletişimi Pazarlama › Basın Bülteni & Medya İlişkileri\'ndedir.',
   'PR, medya ve influencer seçiliyse.', 'Lansman bülteni + uzman yorumu + sektör podcast konukluğu.',
   'PR ve medya çalışmaları: {labels}; her çalışma bir kampanya dönemine bağlanır.', [MEDIA, BRANDM],
   [O('releases', 'Basın bültenleri (önerilen)', 'Lansman, yatırım, ortaklık, rakam.', 'Haber değeri olan gelişme varsa.', 'Lansman bülteni.',
      'Basın bültenleri kampanya dönemlerinin başında yayımlanır; biçim ve dağıtım Pazarlama › Basın Bülteni & Medya İlişkileri kararlarına uyar.'),
    O('expert', 'Uzman yorumu ve röportaj', 'Gazetecilere uzman görüşü sunmak.', 'Uzmanlık markası.', 'Sektör haberine yorum.', ''),
    O('data_story', 'Veri ya da araştırma haberi', 'Kendi verisinden ya da anketinden haber.', 'Veri sahibi işletmeler.', 'Yıllık sektör anketi.',
      'Araştırma haberlerinde yöntem, örneklem ve tarih açıkça yazılır; kişisel veri paylaşılmaz.'),
    O('awards', 'Ödül başvuruları', 'Sektör ödülleri.', 'Başarı hikâyesi varsa.', 'Yılın girişimi başvurusu.', ''),
    O('guest', 'Podcast ve etkinlik konukluğu', 'Başka yayınlarda konuşmacılık.', 'Uzmanlık markası.', 'Sektör podcastine konukluk.', '')],
   gate=AWL('pr_influencer'), recommend=[{'field': 'mk_pr_on', 'map': {True: ['releases']}}]),
 M('vp_aw_influencer', 'Influencer ve İçerik Üretici İş Birlikleri', 'Influencer & Creator Partnerships', 'multiselect',
   'Influencer ve içerik üretici iş birliklerinin biçimini belirler. Bütün iş birliklerinde Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 23/A geçerlidir.',
   'PR, medya ve influencer seçiliyse.', 'Mikro influencer + UGC içerik üreticileri.',
   'Influencer ve içerik üretici iş birlikleri: {labels}.', [INFL, BRANDM],
   [O('micro', 'Mikro / niş influencer (önerilen)', 'Sektöre özgü, görece küçük ama ilgili kitle.', 'Çoğu marka.', 'Sektörde güvenilen beş hesap.',
      'Mikro influencer seçiminde kitle uyumu, etkileşim oranı ve takipçi kalitesi kontrol edilir; her dönem birden çok hesapla çalışılır.'),
    O('macro', 'Makro / ünlü', 'Geniş erişimli hesaplar.', 'Büyük kampanya dönemleri.', 'Lansman yüzü.',
      'Makro influencer yalnız büyük kampanya dönemlerinde, yazılı sözleşme ve hukuk onayıyla çalışılır.'),
    O('ugc', 'İçerik üretici (UGC) ve uzmanlar', 'Marka hesabında ya da reklamda kullanılacak içerik üretimi; B2B\'de sektör uzmanları.', 'Reklam kreatifi gerekiyorsa.', 'UGC videoları reklamda.',
      'Üretilen içeriğin marka hesabında ve reklamda kullanım hakkı, süresi ve kanalları sözleşmede yazılır.'),
    O('none', 'Influencer kullanılmayacak', 'PR ve medya ilişkileriyle sınırlı.', 'Kategori ya da bütçe uygun değilse.', '—',
      'Influencer ve içerik üretici iş birliği yapılmaz.', exclusive=True)],
   gate=AWL('pr_influencer')),
 M('vp_aw_influencer_rules', 'Influencer İş Birliği Kuralları', 'Influencer Rules', 'multiselect',
   'Influencer iş birliklerinde uygulanacak kuralları belirler. Reklam etiketi 1 Ağustos 2026\'dan beri yönetmelikle zorunludur.',
   'Influencer ile çalışılıyorsa.', 'Reklam etiketi + yazılı sözleşme + reklam yetkisi.',
   'Influencer iş birliklerinde şu kurallar uygulanır: {labels}.', [INFL, REG],
   [O('ad_label', '“Reklam” ya da “Tanıtım” etiketi (önerilen)', 'Ticari Reklam Yönetmeliği m. 23/A (1.8.2026).', 'Her iş birliği.', '“Reklam · @marka tarafından sağlandı.”',
      'Her paylaşımda “Reklam” ya da “Tanıtım” ifadesi ve reklam verenin adı / ticaret unvanı ya da “@[reklam veren] tarafından sağlandı.” gibi açıklama yer alır; etiket ilk karşılaşmada, ekranı kaydırmadan görülür, öteki etiketlerden önce gelir, renk ve fondan ayırt edilir; içerik birden çok paylaşıma yayılırsa her birinde bulunur; yalnız sesli paylaşımda yayının başında ve reklamdan önce “[reklam veren] hakkında reklam/tanıtım içerir.” denir (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 23/A). #işbirliği, #sponsor gibi etiketler tek başına yetmez.'),
    O('contract', 'Yazılı sözleşme (önerilen)', 'Etiket yükümlülüğü, içerik onayı, kullanım hakkı.', 'Her iş birliği.', 'Standart iş birliği sözleşmesi.',
      'Her iş birliği yazılı sözleşmeyle yapılır: reklam etiketi yükümlülüğü, içerik onay süreci, yasak ifadeler, kullanım hakkı ve süresi, ödeme ve iptal şartları yazılır. Reklam veren, ajans ve influencer ayrı ayrı sorumludur; reklam veren uyumu denetler.'),
    O('gifts', 'Hediye ürün de reklamdır (önerilen)', 'Ücretsiz ya da indirimli ürün karşılığı paylaşım.', 'Ürün gönderimi yapılıyorsa.', '“Ürünleri gönderdiği için @markaya teşekkürler.”',
      'Ücretsiz ya da indirimli ürün, çekiliş, etkinlik daveti karşılığı yapılan paylaşımlar da reklam etiketi taşır; hediye ürün kendi satın alınmış gibi gösterilmez.'),
    O('ad_rights', 'Reklam yetkisi (Spark Ads, iş ortaklığı reklamı, Thought Leader)', 'Influencer gönderisinin reklam olarak tanıtılması.', 'Başarılı paylaşımlar reklamda kullanılacaksa.', 'TikTok Spark Ads kodu.',
      'Influencer gönderileri yalnız yazılı izinle reklam olarak tanıtılır (TikTok Spark Ads, Meta iş ortaklığı reklamı, LinkedIn Thought Leader); izin süresi sözleşmede yazılır.'),
    O('tracking', 'Kişiye özel UTM ya da kod', 'Her influencer için ayrı ölçüm.', 'Etkiyi karşılaştırmak için.', 'utm_content=influencer-adi.',
      'Her influencer için ayrı UTM ve gerekiyorsa ayrı indirim kodu kullanılır; erişim, etkileşim ve marka araması değişimi dönem sonunda karşılaştırılır.'),
    O('vetting', 'Kitle uyumu ve sahte takipçi kontrolü', 'Seçim ölçütleri.', 'Her yeni influencer.', 'Etkileşim oranı ve kitle ülkesi kontrolü.',
      'Influencer seçilmeden önce kitlenin ülkesi, yaşı, etkileşim oranı ve geçmiş iş birlikleri kontrol edilir; rakip markayla eş zamanlı iş birliği sözleşmede düzenlenir.')],
   gate=AWL('pr_influencer') + [{'field': 'vp_aw_influencer', 'in': ['micro', 'macro', 'ugc']}]),
 M('vp_aw_offline', 'Etkinlik, Sponsorluk ve Açık Hava', 'Events, Sponsorship & OOH', 'multiselect',
   'Çevrim dışı farkındalık çalışmalarını belirler. Etkinlik ayrıntıları İçerik Planlama › Etkinlik Kayıtları\'nda, açık hava kreatifleri 8. Kreatif Tasarım › Açık Hava\'dadır.',
   'Etkinlik, sponsorluk, açık hava seçiliyse.', 'Sektör fuarı + webinar serisi + şehir içi açık hava.',
   'Çevrim dışı farkındalık çalışmaları: {labels}; hepsinde QR kod ve UTM ile ölçüm yapılır.', [EVENT, SPONS],
   [O('events', 'Webinar ve kendi etkinlikleri (önerilen)', 'Markanın düzenlediği etkinlikler.', 'Uzmanlık markası.', 'Çeyrekte bir webinar.',
      'Kendi etkinlikleri kampanya dönemlerine yerleştirilir ve İçerik Planlama › Etkinlik Kayıtları\'na kayıt olarak girer.'),
    O('fairs', 'Fuar ve konferans', 'Sektör fuarlarında stand ya da konuşmacılık.', 'B2B ve sektörel ürünler.', 'Yıllık sektör fuarı.',
      'Fuar ve konferans katılımında ziyaretçi verisi yalnız aydınlatma yapılmış ve izin alınmış formla toplanır.'),
    O('sponsorship', 'Sponsorluk', 'Etkinlik, takım, yayın ya da topluluk sponsorluğu.', 'Hedef kitlenin toplandığı bir alan varsa.', 'Sektör ödül törenine sponsorluk.',
      'Sponsorluk anlaşmasında marka görünürlüğü (logo, konuşma, stand), ölçüm yöntemi ve hak süresi yazılır.'),
    O('ooh', 'Açık hava (outdoor)', 'Billboard, raket, toplu taşıma, dijital ekran.', 'Yerel ya da şehir odaklı işler.', 'Şehir içi dijital ekranlar.',
      'Açık hava kreatifleri 8. Kreatif Tasarım › Açık Hava ve Büyük Format kurallarına uyar; ölçüm QR kod, kısa adres ve bölgesel marka araması değişimiyle yapılır.'),
    O('local', 'Topluluk ve yerel etkinlikler', 'Mahalle, okul, dernek etkinlikleri.', 'Yerel işletmeler.', 'Yerel festivalde stand.', '')],
   gate=AWL('offline'), recommend=[{'field': 'mk_evt_on', 'map': {True: ['events']}}]),
]

F_AW_MEASURE = [
 M('vp_aw_metrics', 'Bilinirlik Göstergeleri', 'Awareness Metrics', 'multiselect',
   'Bilinirliğin hangi göstergelerle ölçüleceğini belirler. Aylık takip tablosu ve aylık kontrol promptu bu göstergeleri kullanır.',
   'Farkındalık planı kurulurken.', 'Marka araması + ses payı + erişim + brand lift.',
   'Bilinirlik şu göstergelerle ölçülür: {labels}; her gösterge kampanya öncesi başlangıç değeriyle ve önceki yılın aynı ayıyla karşılaştırılır.', [ANAL, LISTEN],
   [O('brand_search', 'Marka araması (önerilen)', 'Search Console ve Google Ads\'te marka adı içeren sorgular.', 'Her projede.', 'Aylık marka sorgusu gösterimi.',
      'Marka araması Search Console\'da marka adını içeren sorguların aylık gösterimi ve Google Ads\'te marka kelimelerinin aranma hacmiyle ölçülür; marka sorguları 12.3\'teki marka ayrımıyla aynı listeden alınır.'),
    O('share_of_search', 'Ses payı — share of search (önerilen)', 'Marka aramalarının kategorideki bütün marka aramalarına oranı.', 'Rakipler biliniyorsa.', 'Marka %12, üç rakip toplam %88.',
      'Ses payı, markanın aylık aranma hacminin kendisi ve 9.1 Rakip Listesi\'ndeki markaların toplam aranma hacmine oranıdır; her ay aynı rakip listesi ve aynı kaynakla (Anahtar Kelime Planlayıcı ya da Google Trends) hesaplanır.'),
    O('reach', 'Erişim, sıklık ve video izlenme', 'Reklam ve organik erişim, ortalama sıklık, izlenme oranları.', 'Video ve erişim reklamları varsa.', 'Aylık tekil erişim ve %75 izlenme.',
      'Erişim tekil kişi olarak raporlanır ve dönemler arasında toplanmaz; video izlenme %25 / %50 / %75 / %100 ile raporlanır.'),
    O('brand_lift', 'Brand lift çalışması', 'Reklam hatırlanması ve bilinirlik artışı anketi.', 'Bütçe platformun asgarisini karşılıyorsa.', 'Q2 kampanyasında Brand Lift.',
      'Brand lift çalışmaları büyük kampanya dönemlerinde, Brand Lift Çalışmaları kararındaki platformlarda yapılır; sonuç kontrol grubuna göre artış olarak raporlanır.'),
    O('mentions', 'Marka anmaları', 'Sosyal medyada ve basında marka adının geçtiği içerikler.', 'PR ve influencer çalışılıyorsa.', 'Aylık anma sayısı ve duygu.',
      'Marka anmaları sosyal dinleme ve basın takibiyle aylık sayılır; olumlu / olumsuz dağılımı ayrıca yazılır.'),
    O('direct', 'Doğrudan ve marka kaynaklı trafik', 'GA4\'te doğrudan trafik ve marka aramasından gelen ziyaretler.', 'Her projede.', 'Aylık doğrudan oturum.',
      'GA4\'te doğrudan trafik ve organik marka aramasından gelen oturumlar aylık izlenir; kampanya dönemlerinde önceki yılın aynı dönemiyle karşılaştırılır.')], gate=AW),
 M('vp_aw_lift', 'Brand Lift Çalışmaları', 'Brand Lift Studies', 'multiselect',
   'Brand lift çalışmasının hangi platformlarda yapılacağını belirler. Çalışmalar ücretsizdir ama asgari harcama ister ve her hesapta açık değildir.',
   'Brand lift göstergesi seçiliyse.', 'YouTube kampanyasında Google Brand Lift.',
   'Brand lift çalışmaları: {labels}; çalışma bütçesi platformun asgari tutarını karşılamıyorsa yapılmaz ve yerine marka araması ile ses payı esas alınır.', [ANAL, PLAN],
   [O('google', 'Google Brand Lift / Search Lift', 'Video ve Demand Gen kampanyalarında; hesap temsilcisiyle.', 'YouTube erişim kampanyası varsa.', 'Reklam hatırlanması + bilinirlik.',
      'Google Brand Lift en çok 3 soruyla (reklam hatırlanması, bilinirlik, değerlendirme, beğeni, satın alma niyeti) kurulur; Türkiye için 10 günlük en az bütçe tek soruda 5.000 $, iki soruda 10.000 $, üç soruda 20.000 $ karşılığıdır ve gerçekleşen harcama da bunu tutmalıdır. Search Lift reklamın marka aramasına etkisini ölçer; ikisi de her hesapta açık değildir (hesap temsilcisi).'),
    O('meta', 'Meta Brand Lift', 'Hesap temsilcisiyle ya da Deneyler\'de marka anketi testi.', 'Meta Bilinirlik kampanyası varsa.', 'Reklam hatırlanması sorusu.',
      'Meta Brand Lift en çok 3 soruyla, reklam hatırlanması sorusu zorunlu olarak ve tek dilde (Türkçe destekli) kurulur; Türkiye için en az bütçe 15.000 $ karşılığıdır (15 Eylül 2026 itibarıyla). Test süresince aynı marka için başka kampanya çalışmaz, kreatif ve bütçe değiştirilmez.'),
    O('linkedin', 'LinkedIn Brand Lift', 'Kendi kurulum; 14–90 gün.', 'LinkedIn marka bilinirliği kampanyası varsa.', 'Bilinirlik sorusu.',
      'LinkedIn Brand Lift testi kampanya yöneticisi yetkisiyle kurulur; tek soru için en az 60.000 $, iki soru için 90.000 $, her ek soru için 45.000 $ bütçe ve 14–90 gün süre gerekir.'),
    O('tiktok', 'TikTok Brand Lift', 'Yalnız hesap yöneticisiyle.', 'TikTok erişim kampanyası varsa.', 'Reklam hatırlanması.',
      'TikTok Brand Lift yalnız hesap yöneticisiyle kurulur; asgari tutar yayımlanmadığı için kampanya planlanırken hesap yöneticisinden alınır.')],
   gate=AW + [{'field': 'vp_aw_metrics', 'in': ['brand_lift']}]),
 M('vp_aw_targets', 'Yıllık Bilinirlik Hedefleri', 'Annual Awareness Targets', 'matrix',
   'Plan döneminin bilinirlik hedeflerini belirler. Boş bırakılan hedef için Claude başlangıç değerine ve geçmiş veriye dayanan öneri yapar; rakam uydurulmaz.',
   'Farkındalık planı kurulurken.', 'Marka araması +%25, ses payı %15, aylık tekil erişim 400.000.',
   'Plan döneminin bilinirlik hedefleri: {rows}. Boş bırakılan hedefler için başlangıç değerine ve geçmiş veriye dayanan öneri yapılır ve gerekçesi yazılır.', [ANAL, BRANDM],
   rows=[{'id': 'target', 'label': 'Yıllık hedef'}], rowHead='Hedef',
   cols=[{'id': 'brand_search', 'label': 'Marka araması artışı', 'type': 'number', 'min': 0, 'max': 1000, 'decimals': 0, 'unit': '%'},
         {'id': 'sos', 'label': 'Ses payı', 'type': 'number', 'min': 0, 'max': 100, 'decimals': 1, 'unit': '%'},
         {'id': 'reach', 'label': 'Aylık tekil erişim', 'type': 'number', 'min': 0, 'decimals': 0, 'unit': 'adet'},
         {'id': 'lift', 'label': 'Reklam hatırlanma artışı', 'type': 'number', 'min': 0, 'max': 100, 'decimals': 1, 'unit': '%'}],
   gate=AW),
 M('vp_aw_track', 'Aylık Bilinirlik Takibi', 'Monthly Awareness Tracking', 'records',
   'Her ayın bilinirlik göstergelerini tutar. Kampanya öncesi ay başlangıç değeridir. Aylık kontrol promptu bu tabloyu okur ve yeni ayın değerlerini önerir.',
   'Plan yürürlüğe girince her ay.', '2027-03 — marka araması 4.200 — ses payı %13,5 — erişim 380.000.',
   'Aylık bilinirlik takibi: {rows}.', [ANAL, LISTEN],
   columns=[{'id': 'month', 'label': 'Ay', 'type': 'text', 'placeholder': 'YYYY-AA'},
            {'id': 'brand_search', 'label': 'Marka araması', 'type': 'number', 'unit': 'adet', 'min': 0},
            {'id': 'sos', 'label': 'Ses payı', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100, 'decimals': 1},
            {'id': 'reach', 'label': 'Tekil erişim', 'type': 'number', 'unit': 'adet', 'min': 0},
            {'id': 'freq', 'label': 'Ortalama sıklık', 'type': 'number', 'min': 0, 'decimals': 1},
            {'id': 'mentions', 'label': 'Marka anması', 'type': 'number', 'unit': 'adet', 'min': 0},
            {'id': 'direct', 'label': 'Doğrudan oturum', 'type': 'number', 'unit': 'adet', 'min': 0},
            {'id': 'note', 'label': 'Not', 'type': 'text', 'placeholder': 'ör. Lansman ayı; başlangıç değeri'}],
   layout='cards', summaryCols=['brand_search', 'sos', 'reach'], addLabel='Ay ekle', gate=AW),
]


# ---------- 2026-12-14: menü 13 geliştirmeleri (kullanıcı isteği: altı madde) ----------
# 1 Fırsat Havuzu'nda sayfa güncelleme görevi (davranışı v26-dataplan.js), 2 Plan Takibi (vp_results / vp_perf),
# 3 Dönüşüm Değeri (vp_values), 4 yapay zekâ görünürlüğü (kaynak + fırsat türü), 5 e-posta / LinkedIn / TikTok kanalları,
# 6 yeniden pazarlama (vp_retarget). Doğrulama: MODUL-PLANI.md §9.
LI = P + 'social_media_marketing/kanal-yonetimi-yoneticisi/linkedin-uzmani'
TT = P + 'social_media_marketing/kanal-yonetimi-yoneticisi/tiktok-uzmani'
KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'
SRC_GSEGM = R('Google Ads — Veri segmentleri nasıl çalışır', 'https://support.google.com/google-ads/answer/2472738?hl=en',
              'Ziyaretçi segmentinde üyelik süresi en çok 540 gün, varsayılan 30 gün.')
SRC_CMATCH = R('Google Ads — Müşteri Eşleştirme politikası', 'https://support.google.com/adspolicy/answer/6299717?hl=en',
               'Yalnız birinci taraf veri; gizlilik politikasında açıklama ve gerekli onay; 13 yaş altı veri yasak; üyelik en çok 540 gün.')
SRC_MWCA = R('Meta — Web sitesi özel hedef kitleleri', 'https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/website-custom-audiences',
             'retention_days 1–180 gün.')
SRC_LIRT = R('LinkedIn — Eşleşen kitlelerde veri toplama ve saklama', 'https://www.linkedin.com/help/lms/answer/a420297',
             'Site kitlesinde süre 30–180 gün.')
SRC_LIRT2 = R('LinkedIn — Eşleşen kitlelerle yeniden hedefleme', 'https://www.linkedin.com/help/lms/answer/a427551', 'Site, video, form ve şirket sayfası kitleleri.')
SRC_BINGAI = R('Bing Webmaster Tools — AI Performance', 'https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview',
               'Copilot ve Bing yapay zekâ yanıtlarında kaynak gösterilme.')
SRC_AIFEAT = R('Google — Yapay zekâ özellikleri ve siteniz', 'https://developers.google.com/search/docs/appearance/ai-features',
               'Search Console\'da Generative AI performance raporu ve Insights raporundaki AI Overviews / AI Mode sorgu grupları ile gösterim payı (sayfa güncellemesi 2026-12-02).')

ALL.extend(['email', 'linkedin_ads', 'tiktok_ads'])
_F = lambda L, fid: [f for f in L if f['id'] == fid][0]

# 5) kanallar
_ch = _F(F_SCOPE, 'vp_channels')
_k = [k for k, o in enumerate(_ch['options']) if o['value'] == 'awareness'][0]
_ch['options'][_k:_k] = [
    O('linkedin_ads', 'LinkedIn Ads', 'B2B lead ve hedef hesap reklamları.', 'Reklam Kanalları\'nda LinkedIn seçiliyse.', 'Hedef hesaplara Lead Gen Form kampanyası.', ''),
    O('tiktok_ads', 'TikTok Ads', 'Kısa video reklamları ve Spark Ads.', 'Reklam Kanalları\'nda TikTok seçiliyse.', 'Organik paylaşımdan Spark Ads.', ''),
    O('email', 'E-posta bülteni', 'İzinli abonelere bülten, içerik özeti ve kampanya e-postaları.', 'Pazarlama › Mailing\'de gönderim sıklığı seçiliyse.', 'Blog yazılarından türetilen iki haftalık bülten.', '')]
_ch['explanation'] = ('Yıllık plana girecek kanalları belirler. Bu menünün öteki kararları en az bir kanal seçilince açılır; içerik kuralları blog ya da sosyal medyada, '
                      'e-posta kuralları e-posta bülteninde, Meta, Google, LinkedIn ve TikTok bölümleri ilgili reklam kanalında, marka bilinirliği bölümleri “Marka bilinirliği” seçilince görünür.')
_ch['recommend'][0]['map'].update({'linkedin': ['linkedin_ads'], 'tiktok': ['tiktok_ads']})
_ch['recommend'].append({'field': 'mk_mail_freq', 'map': {'weekly': ['email'], 'biweekly': ['email'], 'monthly': ['email'], 'campaign': ['email']}})
_F(F_SCOPE, 'vp_budget_split')['showIf'] = [{'field': 'vp_channels', 'in': ['google_ads', 'meta_ads', 'linkedin_ads', 'tiktok_ads']}]
_F(F_SCOPE, 'vp_budget_split')['explanation'] = ('Reklam kanallarının aylık bütçelerinin yıl içinde nasıl dağıtılacağını belirler. Toplam bütçe Google › Google Ads, Meta › Meta Ads, LinkedIn › Kampanya Hedefleri, Yapısı ve Bütçe ve Pazarlama › TikTok Ads\'teki Aylık Bütçe kararlarından gelir.')

# 3) dönüşüm değeri
GOALS = [{'id': o['value'], 'label': o['label']} for o in _F(F_SCOPE, 'vp_goals')['options']]
_k = [k for k, f in enumerate(F_SCOPE) if f['id'] == 'vp_targets'][0]
F_SCOPE.insert(_k + 1, M('vp_values', 'Dönüşüm Değeri', 'Conversion Value', 'matrix',
   'Her iş hedefinde bir dönüşümün işletmeye ortalama ne kazandırdığını belirler: değer = ortalama satış / sipariş tutarı × satışa dönüşme oranı. Claude fırsatları ve reklam bütçesini bu değere göre sıralar; brüt kâr marjı girilirse başa baş ROAS hesaplanır ve yıllık ROAS hedefiyle karşılaştırılır. Satırlar Planın İş Hedefi\'nde seçilenlerdir.',
   'Satış ekibinden ya da muhasebeden ortalama tutar ve kapanma oranı alınabiliyorsa.',
   'Teklif talebi: ortalama satış 40.000, satışa dönüşme %20 → teklif başına değer 8.000; brüt kâr marjı %35 → başa baş ROAS 2,9.',
   'Dönüşüm değerleri: {rows}. Fırsat puanında ve reklam bütçesinin dağıtımında beklenen değer (tahmini dönüşüm × dönüşüm değeri) kullanılır; değeri bilinmeyen hedefte yalnız dönüşüm sayısı kullanılır ve bu raporda belirtilir.',
   [ROI, ANAL], rows=GOALS, rowsFrom='vp_goals', rowHead='İş hedefi',
   cols=[{'id': 'amount', 'label': 'Ortalama satış / sipariş tutarı', 'type': 'number', 'min': 0, 'decimals': 0},
         {'id': 'currency', 'label': 'Para birimi', 'type': 'select',
          'options': [{'value': 'TL', 'label': 'TL'}, {'value': 'USD', 'label': 'USD'}, {'value': 'EUR', 'label': 'EUR'}]},
         {'id': 'close', 'label': 'Satışa dönüşme oranı', 'type': 'number', 'min': 0, 'max': 100, 'decimals': 1, 'unit': '%'},
         {'id': 'margin', 'label': 'Brüt kâr marjı', 'type': 'number', 'min': 0, 'max': 100, 'decimals': 1, 'unit': '%'}],
   mxNote='Online satışta satışa dönüşme oranı %100 yazılır (sipariş zaten satıştır). Para birimi boşsa TL kabul edilir. Rakamlar işletmenin kendi kayıtlarından gelir; bilinmiyorsa boş bırakın.'))

# 4) yapay zekâ görünürlüğü
_src = _F(F_DATA, 'vp_sources')
_src['options'] += [
    O('bing_wmt', 'Bing Webmaster Tools (AI Performance)', 'Bing aramasının sorgu verisi ve Copilot / Bing yapay zekâ yanıtlarında kaynak gösterilme raporu.', 'Site Bing Webmaster Tools\'ta doğrulanmışsa.', 'Copilot yanıtlarında kaynak gösterilen sayfalar.',
      'Bing Webmaster Tools\'tan sorgu verisi ve AI Performance raporundaki yapay zekâ yanıtlarında kaynak gösterilme verisi alınır.'),
    O('ai_vis', 'Yapay zekâ görünürlük aracı', 'Semrush AI Visibility, Ahrefs Brand Radar, Peec AI, Profound gibi araçlardan marka ve rakiplerin yapay zekâ yanıtlarında anılma verisi.', 'Böyle bir aracın hesabı ya da MCP bağlantısı varsa.', 'Kategori sorularında marka ve rakiplerin anılma payı.',
      'Yapay zekâ görünürlük aracından marka ve rakiplerin belirlenen sorulardaki anılma ve kaynak gösterilme verisi alınır; değerler aracın soru örneklemine dayanan tahmindir.')]
_src['recommend'] += [{'field': 'yz_monitor_set', 'map': {'bing_ai': ['bing_wmt']}},
                      {'field': 'mk_st_ai_vis', 'map': {'brandradar': ['ai_vis'], 'semrushai': ['ai_vis'], 'aio': ['ai_vis']}}]
_F(F_DATA, 'vp_access')['rows'] += [{'id': 'bing', 'label': 'Bing Webmaster Tools'}, {'id': 'ai_tool', 'label': 'Yapay zekâ görünürlük aracı'}]
_F(F_KW, 'vp_kw_types')['options'].append(
    O('ai_answers', 'Yapay zekâ yanıtlarında görünürlük', 'Yapay zekâ yanıtlarının (Google AI Overviews ve AI Mode, Copilot, ChatGPT) siteye bağlantı vermediği ya da rakipleri kaynak gösterdiği konular.', 'Search Console, Bing Webmaster Tools ya da yapay zekâ görünürlük aracı verisi varsa.', '“… nasıl seçilir” sorusunda rakip kaynak gösteriliyor, site yok.',
      'Yapay zekâ yanıtlarında sitenin bağlantı almadığı ya da rakiplerin kaynak gösterildiği konular için soruya ilk paragrafta net yanıt veren, kaynaklı ve güncel içerik ya da mevcut sayfanın güncellenmesi önerilir. Google için Search Console\'un Generative AI performance ve Insights raporlarındaki AI Overviews / AI Mode sorgu grupları ve gösterim payı (yapay zekâ yanıtlarının siteye bağlantı verme oranı), Copilot için Bing Webmaster Tools AI Performance, ChatGPT ve diğerleri için görünürlük aracı kullanılır; gösterim payı işletmenin ana konularında düşük olan gruplar önceliklidir.'))

# 5) e-posta kuralları
F_CONTENT.append(M('vp_email', 'E-posta Planı Kuralları', 'Email Plan Rules', 'multiselect',
   'E-posta bülteninin yıllık plana nasıl gireceğini belirler. Gönderim sıklığı, izin ve teslim edilebilirlik kuralları 3. Pazarlama › Mailing\'den gelir; e-postalar İçerik Planlama › Mail Kayıtları\'na aktarılır.',
   'E-posta bülteni plana alınıyorsa.', 'Her blog yazısından iki e-posta, ayda bir içerik özeti, kampanya dönemlerinde duyuru.',
   'E-posta planı şu kurallarla kurulur: {labels}. Gönderim sıklığı Pazarlama › Mailing › Gönderim Sıklığı kararını aşmaz; yalnız izinli alıcılara gönderilir ve her e-postada ret bağlantısı bulunur.',
   [WRITER, CAL],
   [O('from_blog', 'Blog yazılarından türetme (önerilen)', 'İçerik Planlama › Mail Kayıtları\'ndaki “Mailing taslakları oluştur” kuralıyla: başlık grubundan tanıtım ve karar e-postası.', 'Blog planlanıyorsa.', 'Rehber yazısından tanıtım, karar yazısından teklif e-postası.',
      'E-postalar İçerik Planlama › Mail Kayıtları\'nın blogdan türetme kuralıyla kurulur: başlık grubunun bilgi yazısından tanıtım, karar yazısından karar e-postası.'),
    O('digest', 'Dönemsel içerik özeti', 'Dönemin yayımlanan içeriklerinden kısa özet bülten.', 'Düzenli yayın yapılıyorsa.', 'Ayın üç yazısı ve bir vaka.',
      'Gönderim sıklığına göre dönemin içeriklerinden özet bülten hazırlanır; her yazı tek cümle ve bağlantıyla verilir.'),
    O('nurture', 'Lead besleme dizisi', 'Form ya da indirilebilir içerikten gelen kişiye kısa, sıralı e-posta dizisi.', 'Lead hedefi varsa.', 'Rehberi indirene üç e-postalık dizi.',
      'Form ya da indirilebilir içerikten gelen kişiye huni sırasıyla kısa bir dizi gönderilir (bilgi → kanıt → teklif); dizi kişi dönüşünce ya da reddedince durur.'),
    O('promo', 'Kampanya dönemleriyle hizalı duyuru', 'Reklam ve bilinirlik kampanya dönemleriyle aynı mesaj.', 'Kampanya dönemleri varsa.', 'Bahar döneminin açılış e-postası.',
      'Kampanya ve bilinirlik dönemlerinin açılışında aynı mesaj ve teklifle duyuru e-postası planlanır; reklam ve e-posta takvimi çakışmaz.'),
    O('segment', 'Huni aşamasına göre segment', 'Abone listesi ilgi ve aşamaya göre bölünür.', 'Liste büyükse.', 'Teklif isteyenlere ayrı segment.',
      'Aboneler ilgi alanına ve huni aşamasına göre segmentlenir; karar aşamasındakilere teklif, diğerlerine içerik gönderilir.'),
    O('reengage', 'Pasif abonelerle yeniden etkileşim', 'Uzun süre tıklamayan abonelere geri kazanım e-postası, ardından liste temizliği.', 'Liste eskiyse.', 'Altı aydır tıklamayanlara tek e-posta.',
      'Uzun süre tıklamayan abonelere geri kazanım e-postası gönderilir, yanıt vermeyenler listeden çıkarılır; açılma oranı e-posta istemcilerinin gizlilik korumaları yüzünden güvenilir olmadığı için tıklama esas alınır.')],
   gate=[{'field': 'vp_channels', 'in': ['email']}],
   recommend=[{'field': 'mk_mail_types', 'map': {'blog_digest': ['from_blog', 'digest'], 'newsletter': ['digest'], 'automation': ['nurture'], 'lead_magnet': ['nurture'], 'campaign': ['promo']}}]))

# 5) LinkedIn ve TikTok reklam planı
F_SOCIAL_ADS = [
 M('vp_li_plan', 'LinkedIn Reklam Planı', 'LinkedIn Ads Plan', 'multiselect',
   'LinkedIn reklamlarının yıllık plana nasıl gireceğini belirler. Kampanya hedefleri, reklam türleri ve ölçüler 11. LinkedIn menüsünden gelir; LinkedIn kampanyaları 13. menüde kayıt yeri olmadığı için yalnız raporda ve 11.8 Uygulama Promptu\'yla kurulur.',
   'LinkedIn Ads plana alınıyorsa.', 'Hedef hesaplara Lead Gen Form kampanyası + site ziyaretçilerine vaka reklamı.',
   'LinkedIn reklam planı: {labels}. Kampanyalar 11. LinkedIn kararlarıyla ve 11.8 Uygulama Promptu\'yla kurulur; bütçe Pazarlama › LinkedIn Ads › Aylık Bütçe kararından gelir.',
   [LI, PAID],
   [O('icp', 'ICP ve hedef hesaplarla hedefleme (önerilen)', '10. Satış İstihbaratı\'ndaki uygun müşteri ölçütleri ve hedef hesap listesi.', 'B2B satış.', 'Hedef hesap listesinden şirket kitlesi.',
      'Kampanya kitlesi 10. Satış İstihbaratı\'ndaki uygun müşteri ölçütlerinden ve hedef hesap listesinden (şirket listesi) kurulur.'),
    O('leadgen', 'Lead Gen Form ve CRM aktarımı (önerilen)', 'Form LinkedIn içinde doldurulur, lead CRM\'e aktarılır.', 'Lead hedefi varsa.', 'Teklif formu.',
      'Lead kampanyaları LinkedIn Lead Gen Form ile kurulur ve 11.5\'teki kurallarla CRM\'e aktarılır.'),
    O('gated', 'Rehber ve doküman reklamları', 'Fırsat havuzundaki bilgi içeriklerinden indirilebilir doküman.', 'Uzun satış döngüsü.', 'Sektör rehberi doküman reklamı.',
      'Fırsat havuzundaki yüksek puanlı bilgi içeriklerinden doküman reklamı hazırlanır; indirme Lead Gen Form ile alınır.'),
    O('thought', 'Uzman gönderileri (Thought Leader)', 'Ekip üyelerinin gönderileri reklam olarak öne çıkarılır.', 'Kişisel marka güçlü ekip.', 'Kurucunun gönderisi.',
      'Ekip üyelerinin izinli gönderileri Thought Leader reklamı olarak öne çıkarılır; bilinirlik planıyla birlikte planlanır.'),
    O('retarget', 'Ziyaretçi ve video izleyicisine yeniden hedefleme', 'Site ziyaretçisi, video izleyicisi ve form açanlar.', 'Insight Tag kuruluysa.', 'Fiyat sayfası ziyaretçisine vaka reklamı.',
      'Site ziyaretçisi ve video izleyicisi kitleleri yeniden pazarlama kurallarıyla (Yıllık İçerik & Reklam Planı › Yeniden Pazarlama ve Mevcut Müşteriler) kurulur; site kitlesinde süre 30–180 gün seçilir.')],
   gate=[{'field': 'vp_channels', 'in': ['linkedin_ads']}],
   recommend=[{'field': 'ln_objectives', 'map': {'lead_generation': ['leadgen'], 'brand_awareness': ['thought']}},
              {'field': 'ln_matched', 'map': {'website': ['retarget'], 'company_list': ['icp']}}]),
 M('vp_tt_plan', 'TikTok Reklam Planı', 'TikTok Ads Plan', 'multiselect',
   'TikTok reklamlarının yıllık plana nasıl gireceğini belirler. Reklam biçimleri 3. Pazarlama › TikTok Ads\'ten gelir; TikTok kampanyaları 13. menüde kayıt yeri olmadığı için yalnız raporda yer alır.',
   'TikTok Ads plana alınıyorsa.', 'İyi performans gösteren organik videolar Spark Ads olarak öne çıkarılır.',
   'TikTok reklam planı: {labels}. Bütçe Pazarlama › TikTok Ads › Aylık Bütçe kararından gelir; kampanyalar raporda yer alır.',
   [TT, PAID],
   [O('spark', 'Organik paylaşımlardan Spark Ads (önerilen)', 'İçerik Planlama › Sosyal Paylaşımlar\'daki TikTok paylaşımlarından iyi performans gösterenler öne çıkarılır.', 'Organik TikTok hesabı varsa.', 'En çok izlenen üç video.',
      'İçerik Planlama › Sosyal Paylaşımlar\'daki TikTok paylaşımlarından iyi performans gösterenler Spark Ads olarak öne çıkarılır; içerik üreticinin gönderisi yalnız izniyle kullanılır.'),
    O('creators', 'İçerik üretici iş birlikleri', 'Üretici videoları reklam olarak.', 'Ürün tanıtımı.', 'İki mikro üretici videosu.',
      'İçerik üretici videoları reklamda kullanılır; paylaşımda “Reklam” ya da “Tanıtım” etiketi ve reklam verenin adı bulunur (Yönetmelik m. 23/A).'),
    O('leadform', 'Anlık form (lead)', 'Form TikTok içinde doldurulur.', 'Lead hedefi varsa.', 'Randevu formu.',
      'Lead kampanyaları TikTok anlık formuyla kurulur; formdaki kişisel veri için aydınlatma bağlantısı verilir ve lead CRM\'e aktarılır.'),
    O('search', 'TikTok aramasında görünme', 'Reklamın TikTok arama sonuçlarında da gösterilmesi.', 'Ürün araması yapılan kategoriler.', 'Kategori aramalarında görünme.',
      'Reklamların TikTok arama sonuçlarında da gösterilmesi açılır; fırsat havuzundaki ticari kelimeler raporda arama terimi önerisi olarak verilir.'),
    O('refresh', 'Kreatif yenileme takvimi', 'Performansı düşen videolar düzenli yenilenir.', 'Her TikTok planı.', 'Her ay iki yeni video.',
      'Kreatif yorgunluğu izlenir; performansı belirgin düşen videolar yenisiyle değiştirilir ve yenileme takvimi reklam planında haftalara yazılır.')],
   gate=[{'field': 'vp_channels', 'in': ['tiktok_ads']}],
   recommend=[{'field': 'mk_tt_formats', 'map': {'spark': ['spark'], 'lead': ['leadform'], 'search_smart': ['search']}}]),
]

# 6) yeniden pazarlama
RT = [{'field': 'vp_channels', 'in': ['google_ads', 'meta_ads', 'linkedin_ads', 'tiktok_ads']}]
F_RETARGET = [
 M('vp_rt_audiences', 'Yeniden Pazarlama Kitleleri', 'Remarketing Audiences', 'multiselect',
   'Kendi sitenizi ziyaret eden, içeriğinizle etkileşen ve mevcut müşterilerinizden hangi kitlelere reklam gösterileceğini belirler. Rakibe ve kategoriye göre reklamlar 12.7 / 12.8\'de, burada yalnız kendi kitleniz planlanır.',
   'Reklam kanalı seçiliyse.', 'Fiyat sayfası ziyaretçisi, form terk eden, blog okuru, mevcut müşteriye üst satış.',
   'Yeniden pazarlama kitleleri: {labels}.', [PAID, SEM],
   [O('commercial', 'Ticari sayfa ziyaretçileri (önerilen)', 'Hizmet, fiyat ya da ürün sayfasını görüp dönüşmeyenler.', 'Her reklam planı.', 'Fiyat sayfası ziyaretçisine teklif.',
      'Ticari sayfaları (hizmet, fiyat, ürün) ziyaret edip dönüşmeyenlere teklif ve kanıt mesajı gösterilir.'),
    O('abandon', 'Form ya da sepet terk edenler (önerilen)', 'İşlemi başlatıp bitirmeyenler.', 'Form ya da sepet varsa.', 'Sepeti terk edene ürün hatırlatması.',
      'Formu ya da sepeti başlatıp tamamlamayanlara kısa süreli ve engeli kaldıran mesaj gösterilir (kargo, güvence, sık sorulan soru).'),
    O('readers', 'Blog ve içerik okurları', 'Bilgi içeriği okuyup ticari sayfaya geçmeyenler.', 'Blog planlanıyorsa.', 'Rehber okuruna vaka.',
      'Bilgi içeriklerini okuyup ticari sayfaya geçmeyenlere bir sonraki huni aşamasının içeriği (karşılaştırma, vaka) gösterilir.'),
    O('engagers', 'Video izleyenler ve sosyal etkileşenler', 'Video izleyen ya da sayfayla etkileşen kişiler.', 'Video ya da sosyal medya varsa.', 'Videonun yarısını izleyenlere teklif.',
      'Video izleyen ve sosyal medya hesabıyla etkileşen kişilere bir sonraki aşamanın mesajı gösterilir.'),
    O('customers', 'Mevcut müşterilere çapraz / üst satış', 'Müşteri listesiyle tamamlayıcı ürün ya da üst paket.', 'Tekrar satın alma ya da paket yükseltme varsa.', 'Temel paket müşterisine üst paket.',
      'Mevcut müşterilere yalnız çapraz ya da üst satış mesajı gösterilir; müşteri listesi yükleme kurallarına uyulur.'),
    O('lapsed', 'Eski müşterileri geri kazanma', 'Uzun süredir alım yapmayan müşteriler.', 'Tekrar eden alım modeli.', 'Bir yıldır sipariş vermeyene geri dönüş teklifi.',
      'Uzun süredir alım yapmayan müşterilere geri kazanım mesajı gösterilir; müşteri listesi yükleme kurallarına uyulur.')],
   gate=RT, recommend=[{'field': 'mk_meta_audience', 'map': {'visitors': ['commercial'], 'customer_list': ['customers']}},
                       {'field': 'vp_goals', 'map': {'sale': ['abandon'], 'lead': ['commercial'], 'quote': ['commercial']}}]),
 M('vp_rt_rules', 'Yeniden Pazarlama Kuralları', 'Remarketing Rules', 'multiselect',
   'Kitlelerin süresini, hariç tutmayı, sıklığı, mesaj sırasını ve hukuki kuralları belirler.',
   'Yeniden pazarlama kitlesi seçildiyse.', 'Dönüşenler hariç, sepet terk 14 gün, içerik okuru 90 gün, çerez onayı şart.',
   'Yeniden pazarlama kuralları: {labels}.', [PAID, KVKK],
   [O('windows', 'Huni aşamasına göre üyelik süresi (önerilen)', 'Kitle süresi niyete göre kısa, orta ya da uzun.', 'Her yeniden pazarlama planı.', 'Sepet terk 14 gün, içerik okuru 90 gün.',
      'Kitle süresi niyete göre kurulur (form ve sepet terk kısa, ticari sayfa orta, içerik okuru uzun); platform üst sınırları: Google Ads 540 gün, Meta site ziyaretçisi kitlesi 180 gün, LinkedIn site kitlesi 30–180 gün; TikTok\'ta süre Reklam Yöneticisi\'nde kontrol edilir.'),
    O('exclude', 'Dönüşenleri hariç tutma (önerilen)', 'Dönüşüm yapan kişi edinim reklamlarından çıkarılır.', 'Her plan.', 'Teklif isteyen kişi teklif reklamı görmez.',
      'Dönüşüm yapan ziyaretçiler ve mevcut müşteriler edinim kampanyalarından hariç tutulur.'),
    O('freq', 'Sıklık sınırı', 'Aynı kişiye gösterim sayısı sınırlanır.', 'Küçük kitlelerde.', 'Haftada en çok birkaç gösterim.',
      'Yeniden pazarlama reklamlarında platformun sıklık sınırı kullanılır; sınır yoksa kitle küçüldüğünde bütçe düşürülür.'),
    O('sequence', 'Aşamaya göre mesaj sırası', 'Kitleye göre farklı mesaj; aynı reklam haftalarca gösterilmez.', 'Birden çok kitle varsa.', 'Okura vaka, terk edene güvence.',
      'Kitle aşamasına göre mesaj verilir: içerik okuruna kanıt ve vaka, ticari sayfa ziyaretçisine teklif, terk edene engeli kaldıran mesaj; kreatifler düzenli yenilenir.'),
    O('consent', 'Çerez onayı ve hedefli reklam bilgilendirmesi (önerilen)', 'Etiketler yalnız onayla; hedefleme ölçütü kullanıcıya gösterilir.', 'Türkiye\'deki tüketicilere reklamda.', 'Reklamda “Bu reklamı neden görüyorum?” bağlantısı.',
      'Yeniden pazarlama etiketleri yalnız pazarlama çerezine onay verilince çalışır; hedefli reklamda reklamın hangi ölçütlerle gösterildiği ve bunların nasıl değiştirilebileceği tüketiciye sunulur, çocuk olduğu bilinen kişiye profillemeyle hedefli reklam yapılmaz (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 25/A, RG 1.7.2026).'),
    O('customer_list', 'Müşteri listesi yükleme kuralları', 'Müşteri e-posta / telefon listesinin reklam platformuna yüklenmesi.', 'Müşteri kitlesi kullanılıyorsa.', 'Karma (hash) e-posta listesi.',
      'Yalnız işletmenin kendi topladığı müşteri verisi yüklenir; pazarlama amaçlı işleme ve yurt dışına aktarım için hukuki dayanak (çoğunlukla açık rıza) bulunur — hukuk biriminin teyidiyle; gizlilik politikasında reklam platformlarıyla paylaşım açıklanır; veri platformun arayüzü ya da resmî API\'siyle yüklenir; Google Müşteri Eşleştirme 13 yaş altı kişilerin verisini kabul etmez; ret ya da silme talebi gelen kişi listeden çıkarılır.'),
    O('sensitive', 'Hassas konularda yeniden pazarlama yok', 'Sağlık, finansal sıkıntı, din gibi konularda kitle kurulmaz.', 'Hassas hizmetler.', 'Tedavi sayfası ziyaretçisi kitleye alınmaz.',
      'Sağlık, finansal sıkıntı, din ve benzeri hassas konulardaki sayfa ziyaretleri yeniden pazarlama kitlesine alınmaz; reklam metni kişinin hassas bir bilgisini bildiğini ima etmez.')],
   gate=RT, recommend=[{'field': 'vp_rt_audiences', 'map': {'commercial': ['windows', 'exclude', 'consent'], 'abandon': ['windows', 'exclude', 'consent'], 'customers': ['customer_list'], 'lapsed': ['customer_list']}}]),
]

# 2) plan takibi
F_RESULTS = [
 M('vp_perf', 'Aylık Performans Takibi', 'Monthly Performance Tracking', 'records',
   'Planın her ay gerçekleşen değerlerini tutar: organik tıklama ve dönüşüm, reklam harcaması, dönüşümü ve dönüşüm değeri. Yıllık hedeflerle karşılaştırma bu tablodan hesaplanır; aylık kontrol aşamasının JSON\'u (performans) içe aktarılınca dolar.',
   'Plan yürürlüğe girince her ay.', '2027-03 — organik tıklama 9.800 — organik dönüşüm 74 — reklam harcaması 60.000 — reklam dönüşümü 120 — dönüşüm değeri 310.000.',
   'Aylık performans takibi: {rows}.', [ANAL, ROI],
   columns=[{'id': 'month', 'label': 'Ay', 'type': 'text', 'placeholder': 'YYYY-AA'},
            {'id': 'org_clicks', 'label': 'Organik tıklama', 'type': 'number', 'unit': 'adet', 'min': 0},
            {'id': 'org_conv', 'label': 'Organik dönüşüm', 'type': 'number', 'unit': 'adet', 'min': 0},
            {'id': 'ad_spend', 'label': 'Reklam harcaması', 'type': 'number', 'min': 0},
            {'id': 'ad_conv', 'label': 'Reklam dönüşümü', 'type': 'number', 'unit': 'adet', 'min': 0},
            {'id': 'ad_value', 'label': 'Reklam dönüşüm değeri', 'type': 'number', 'min': 0},
            {'id': 'note', 'label': 'Not', 'type': 'text', 'placeholder': 'ör. Kasım indirimi; site taşıma ayı'}],
   layout='cards', summaryCols=['org_clicks', 'org_conv', 'ad_conv'], addLabel='Ay ekle'),
]

NEW_SECTIONS = [
 {'id': 'vp_social_ads', 'name': 'LinkedIn ve TikTok Reklam Planı', 'en': 'LinkedIn & TikTok Ads Plan', 'icon': '▤',
  'desc': 'LinkedIn ve TikTok reklamlarının yıllık plana nasıl gireceğini belirler: hedef hesaplar, Lead Gen Form, doküman ve uzman reklamları; Spark Ads, içerik üretici, anlık form ve kreatif yenileme',
  'guide': {'purpose': 'LinkedIn ve TikTok reklamları yıllık planın aylık bütçe tablosuna ve haftalık reklam takvimine girer. Kampanya ayrıntıları 11. LinkedIn menüsünden ve 3. Pazarlama › TikTok Ads\'ten gelir; 13. menüde bu kanalların kayıt yeri olmadığı için kampanyalar raporda yazılır.',
            'criteria': ['LinkedIn kitlesi 10. Satış İstihbaratı\'ndaki ICP ve hedef hesaplarla tutarlı mı?',
                         'TikTok kreatiflerinin yenileme takvimi haftalara yazıldı mı?',
                         'İçerik üretici paylaşımlarında “Reklam” ya da “Tanıtım” etiketi planlandı mı?'],
            'pitfalls': ['LinkedIn\'de geniş kitleye düşük bütçeyle başlamak: B2B kitlede bütçe hedef hesaplara odaklanmalıdır.',
                         'TikTok\'ta aynı videoyu haftalarca göstermek.'],
            'resources': [SRC_LIRT2, SRC_TTSPARK, SRC_RG2026]}},
 {'id': 'vp_retarget', 'name': 'Yeniden Pazarlama ve Mevcut Müşteriler', 'en': 'Remarketing & Existing Customers', 'icon': '↺',
  'desc': 'Kendi site ziyaretçilerine, içerik okurlarına ve mevcut müşterilere yönelik reklamları planlar: kitleler, üyelik süresi, hariç tutma, sıklık, mesaj sırası, çerez onayı ve müşteri listesi kuralları',
  'guide': {'purpose': 'Yeniden pazarlama, siteyi ziyaret etmiş ya da içerikle etkileşmiş kişilere bir sonraki adımın mesajını gösterir; mevcut müşterilere yalnız çapraz ve üst satış yapılır. Kitleler çerez onayına ve platformun süre sınırlarına bağlıdır; müşteri listesi yüklemek kişisel verinin reklam platformuna (çoğunlukla yurt dışına) aktarılması demektir.',
            'criteria': ['Dönüşüm yapanlar edinim reklamlarından hariç tutuluyor mu?',
                         'Kitle süreleri niyete göre farklı mı ve platform sınırları içinde mi?',
                         'Müşteri listesi için hukuki dayanak ve gizlilik politikası açıklaması var mı?'],
            'pitfalls': ['Aynı kişiye haftalarca aynı reklamı göstermek.',
                         'Hassas konulardaki sayfa ziyaretlerinden kitle kurmak.',
                         'Onay vermeyen ziyaretçiyi etiketlerle izlemek.'],
            'resources': [SRC_GSEGM, SRC_CMATCH, SRC_MWCA, SRC_LIRT, SRC_RG2026]}},
]
RESULTS_SECTION = {'id': 'vp_results', 'name': 'Plan Takibi: Hedef ve Gerçekleşen', 'en': 'Plan Tracking: Target vs Actual', 'icon': '◑',
  'desc': 'Planın her ay gerçekleşen organik ve reklam sonuçlarını tutar; yıllık hedeflerle ve dönüşüm değerleriyle karşılaştırır, 12. menü dashboard\'unda özetler',
  'guide': {'purpose': 'Plan, sonuçlar her ay ölçülüp hedefle karşılaştırılmadıkça düzeltilemez. Aylık kontrol aşaması Claude\'a son ayın organik tıklama ve dönüşümünü, reklam harcamasını, dönüşümünü ve dönüşüm değerini çıkarttırır; sonuç bu tabloya içe aktarılır. Yıllık hedefe göre ilerleme, gerçekleşen ROAS ve başa baş ROAS buradan hesaplanır.',
            'criteria': ['Her ay aynı kaynaklardan ve aynı tanımlarla mı ölçülüyor (ör. organik dönüşüm GA4 anahtar etkinlikleri)?',
                         'Hedefe göre ilerleme kaydedilen ay sayısıyla orantılı mı?',
                         'Reklam dönüşüm değeri reklam paneliyle tutarlı mı?'],
            'pitfalls': ['Mevsimsel ayları yıl ortalamasıyla karşılaştırmak: önceki yılın aynı ayına da bakılır.',
                         'Onay vermeyen ziyaretçilerin eksik ölçüldüğünü unutmak.'],
            'resources': [SRC_GSCDEEP, SRC_AIFEAT]}}

_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_google'][0]
SECTIONS[_k + 1:_k + 1] = NEW_SECTIONS
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_pool'][0]
SECTIONS.insert(_k, RESULTS_SECTION)
_pool = [x for x in SECTIONS if x['id'] == 'vp_pool'][0]
_pool['desc'] = ('Claude\'un fırsat raporundaki kelime fırsatlarını ve rakip içerik açıklarını kayıt olarak tutar: durum (aday, planlandı, yayımlandı, sıralamaya girdi, vazgeçildi), '
                 'aylık sıra geçmişi, bağlı blog yazısı / reklam grubu ve mevcut sayfa için güncelleme görevi')
_pool['guide']['purpose'] += (' Yakın sıra, düşen sayfa, düşük tıklama oranı ve kanibalizasyon fırsatlarında iş çoğu zaman mevcut sayfanın güncellenmesidir: '
                              'fırsattan güncelleme görevi açılır (yapılacak değişiklik ve hedef tarih), görev Yapılacaklar\'a düşer ve tamamlanınca fırsat “Yayımlandı” olur.')
_rep = [x for x in SECTIONS if x['id'] == 'vp_report'][0]
_rep['guide']['purpose'] += (' LinkedIn ve TikTok kampanyaları da raporda kalır; aylık kontrolün performans değerleri Plan Takibi\'ne, e-postalar İçerik Planlama › Mail Kayıtları\'na aktarılır.')
_kw = [x for x in SECTIONS if x['id'] == 'vp_kw'][0]
_kw['guide']['resources'] = _kw['guide'].get('resources', []) + [SRC_BINGAI, SRC_AIFEAT]

# ---------- 2026-12-14: bölgeye göre plan ve bütçe senaryoları (kullanıcı isteği) ----------
SRC_BIDADJ = R('Google Ads — Teklif stratejileri ve desteklenen teklif ayarları', 'https://support.google.com/google-ads/faq/10286469?hl=en',
               'Akıllı teklif stratejileri konum teklif ayarlarını kullanmaz; yalnız -%100 cihaz ayarı geçerlidir.')
SRC_GSCQ = R('Search Console API — searchanalytics.query', 'https://developers.google.com/webmaster-tools/v1/searchanalytics/query',
             'Konum boyutu yalnız ülke (country); şehir boyutu yok.')
SRC_PPLAN = R('Google Ads — Performans Planlayıcı önerilen planlar', 'https://support.google.com/google-ads/answer/16527742',
              'Geçmiş veriyle bütçe ve hedef senaryoları; yalnız tahmine uygun kampanyalarda.')
SRC_SPAM = R('Google — Spam politikaları (kapı sayfaları)', 'https://developers.google.com/search/docs/essentials/spam-policies',
             'Yalnız yer adı değiştirilmiş benzer sayfalar kapı sayfası sayılır.')
GEO_GATE = GATE + [{'field': 'operating_region', 'in': ['local', 'city', 'region', 'national', 'national_intl']}]
ADS4 = ['google_ads', 'meta_ads', 'linkedin_ads', 'tiktok_ads']
SC_GATE = [{'field': 'vp_channels', 'in': ADS4}]
F_GEO = [
 M('vp_regions', 'Bölgeye Göre Plan', 'Regional Planning', 'multiselect',
   'Planın bölge (il, ilçe, bölge) kırılımıyla nasıl kurulacağını belirler. Hizmet bölgeleri 1. Ortak Bilgiler › Hizmet Coğrafyası ve Hizmet Bölgesi Ayrıntısı\'ndan gelir; bölgeler ve payları aşağıdaki Plan Bölgeleri tablosuna yazılır.',
   'Birden çok il / ilçede hizmet veriliyor ya da talep bölgeye göre farklıysa.', 'İstanbul ve Ankara ayrı: fırsatlar, lokasyon sayfaları ve reklam bütçesi bölgeye göre.',
   'Plan bölgeye göre şu kurallarla kurulur: {labels}.', [PLAN, SEOY],
   [O('kw_split', 'Fırsatları bölgeye göre ayır (önerilen)', 'Yer adı içeren ve “yakınımda” aramaları bölgelere göre gruplanır.', 'Birden çok bölgede hizmet.', '“… kadıköy” ve “… çankaya” ayrı fırsat.',
      'Fırsat raporunda yer adı içeren sorgular ve “yakınımda” aramaları Plan Bölgeleri\'ne göre gruplanır. Search Console konum olarak yalnız ülke verdiği için şehir ve ilçe kırılımı sorgudaki yer adlarından, GA4\'ün şehir boyutundan ve Google Ads kullanıcı konumu raporundan çıkarılır.'),
    O('location_pages', 'Lokasyon sayfası fırsatları', 'Hizmet × bölge kombinasyonları için ayrı sayfa.', 'Bölgeye özgü bilgisi (adres, ekip, referans) olan işletmeler.', '“Kadıköy … hizmeti” sayfası.',
      'Arama hacmi ya da dönüşüm kanıtı olan hizmet × bölge kombinasyonlarında lokasyon sayfası önerilir (Fırsat Havuzu\'nda yeni sayfa görevi, tür “Lokasyon sayfası”). Yalnız yer adı değiştirilmiş benzer sayfalar üretilmez (Google spam politikası: kapı sayfaları); her sayfada o bölgeye özgü bilgi (adres, ekip, referans, ulaşım, bölgesel fiyat ya da süre) bulunur.'),
    O('budget_split', 'Reklam bütçesini bölgelere böl', 'Aylık reklam bütçesi bölge paylarına göre.', 'Bölgelerin bütçesi ayrı yönetilecekse.', 'İstanbul %60, Ankara %40.',
      'Aylık reklam bütçesi Plan Bölgeleri\'ndeki paylara göre bölünür. Akıllı teklif stratejileri (hedef EBM, hedef ROAS, dönüşüm / değer en üst düzeye) konum teklif ayarlarını kullanmadığı için bölge bütçesi ayrı kampanya (Google) ya da ayrı reklam seti (Meta) ile yönetilir.'),
    O('local_search', 'Yerel arama ve harita sonuçları', 'İşletme Profili ve yerel sıralama plana girer.', 'Fiziksel konumu ya da hizmet bölgesi olan işletmeler.', 'Her şube için profil ve yorum planı.',
      'Yerel niyetli kelimelerde Google İşletme Profili, yorumlar ve ad-adres-telefon tutarlılığı planın parçasıdır (2. Kararlar › Yerel SEO kararları); her bölgenin profili aylık kontrol edilir.'),
    O('region_report', 'Bölge bazında raporlama', 'Aylık kontrolde sonuçlar bölgeye göre.', 'Bölge bütçesi ayrıysa.', 'İstanbul ROAS 3,4 · Ankara 2,1.',
      'Aylık kontrolde dönüşüm, harcama ve ROAS bölgeye göre raporlanır (GA4 şehir, Google Ads kullanıcı konumu, Meta bölge kırılımı); payı hedefin altında kalan bölgenin bütçesi gerekçeyle değiştirilir.')],
   gate=GEO_GATE,
   recommend=[{'field': 'operating_region', 'map': {'local': ['kw_split', 'local_search'], 'city': ['kw_split', 'local_search'], 'region': ['kw_split', 'location_pages', 'budget_split', 'region_report'], 'national': ['kw_split'], 'national_intl': ['kw_split']}},
              {'field': 'mk_gads_structure', 'map': {'location_service': ['budget_split', 'region_report']}}]),
 M('vp_region_list', 'Plan Bölgeleri', 'Plan Regions', 'records',
   'Planın bölgeleri, öncelikleri ve reklam bütçesi payları. “Hizmet Bölgesi Ayrıntısı\'ndan doldur” düğmesi 1. Ortak Bilgiler\'deki bölge listesini satırlara çevirir.',
   'Bölgeye göre plan seçildiyse.', 'İstanbul — A — %60 · Ankara — B — %40.',
   'Plan bölgeleri: {rows}.', [PLAN, ANAL],
   columns=[{'id': 'name', 'label': 'Bölge (il / ilçe)', 'type': 'text', 'placeholder': 'ör. İstanbul Anadolu Yakası'},
            {'id': 'priority', 'label': 'Öncelik', 'type': 'select', 'options': [{'value': 'A', 'label': 'A — öncelikli'}, {'value': 'B', 'label': 'B — orta'}, {'value': 'C', 'label': 'C — düşük'}]},
            {'id': 'share', 'label': 'Reklam bütçesi payı', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100, 'decimals': 0},
            {'id': 'note', 'label': 'Not', 'type': 'text', 'placeholder': 'ör. şube açılışı mart'}],
   layout='cards', summaryCols=['priority', 'share'], addLabel='Bölge ekle', gate=GEO_GATE + [{'field': 'vp_regions', 'in': ['kw_split', 'location_pages', 'budget_split', 'local_search', 'region_report']}]),
 M('vp_scenarios', 'Bütçe Senaryoları', 'Budget Scenarios', 'select',
   'Claude\'un reklam planında farklı bütçelerle beklenen sonucu tahmin edip etmeyeceğini belirler. Tahminler geçmiş veriye dayanır ve aralık olarak verilir; kesin sonuç değildir.',
   'Bütçe kararı verilmeden önce ya da yönetime seçenek sunulacaksa.', 'Düşük (−%30), mevcut ve yüksek (+%30) bütçe; her birinde tahmini dönüşüm ve değer.',
   'Bütçe senaryoları: {label}.', [ROI, FCST],
   [O('three', 'Düşük, mevcut ve yüksek bütçe (önerilen)', 'Mevcut aylık bütçe ve iki yönde aynı oranda değiştirilmiş iki senaryo.', 'Bütçe görüşmesi yapılacaksa.', '7.000 / 10.000 / 13.000.',
      'Reklam planında üç senaryo verilir: mevcut aylık bütçe ve Senaryo Aralığı kadar düşük ve yüksek bütçe; her birinde tahmini tıklama, dönüşüm, dönüşüm değeri ve ROAS aralık olarak (alt–üst) yazılır.'),
    O('three_goal', 'Üç senaryo + hedefe ulaştıran bütçe', 'Ayrıca yıllık sayısal hedefe ulaşmak için gereken bütçe.', 'Yıllık hedefler girildiyse.', 'Hedef 1.500 dönüşüm için tahmini aylık bütçe.',
      'Üç senaryoya ek olarak yıllık sayısal hedeflere (reklam dönüşümü, ROAS) ulaşmak için gereken aylık bütçe tahmin edilir; hedefe makul bütçeyle ulaşılamıyorsa bu açıkça yazılır.'),
    O('none', 'Senaryo yok', 'Yalnız mevcut bütçeyle plan.', 'Bütçe sabitse.', 'Tek bütçe.',
      'Reklam planı yalnız mevcut aylık bütçeyle kurulur; senaryo hesaplanmaz.')], gate=SC_GATE),
 M('vp_scenario_step', 'Senaryo Aralığı', 'Scenario Step', 'number',
   'Düşük ve yüksek senaryonun mevcut bütçeden ne kadar uzak olacağını belirler.',
   'Bütçe senaryosu seçildiyse.', '%30 — 10.000 TL için 7.000 ve 13.000 TL.',
   'Bütçe senaryoları mevcut aylık bütçenin {value} altı ve üstüyle kurulur.', [ROI],
   unit='%', min=5, max=200, decimals=0, default=30, gate=SC_GATE + [{'field': 'vp_scenarios', 'in': ['three', 'three_goal']}]),
 M('vp_forecast_basis', 'Tahminin Dayanağı', 'Forecast Basis', 'multiselect',
   'Senaryo tahminlerinin hangi veriye ve varsayımlara dayanacağını belirler.',
   'Bütçe senaryosu seçildiyse.', 'Geçmiş 16 ay + Performans Planlayıcı + azalan getiri.',
   'Senaryo tahminleri şunlara dayanır: {labels}. Tahminler aralık olarak verilir ve varsayımlar yazılır; geçmiş veri yetersizse senaryo kurulmaz ve nedeni belirtilir.', [ROI, FCST],
   [O('history', 'Geçmiş 16 ayın verisi (önerilen)', 'Kanal bazında tıklama başına maliyet, dönüşüm oranı ve değer.', 'Reklam geçmişi varsa.', 'Son 16 ayın aylık ortalaması.',
      'Tahminler geçmiş 16 ayın kanal bazında tıklama başına maliyeti, dönüşüm oranı ve dönüşüm değerinden hesaplanır.'),
    O('planner', 'Google Ads Performans Planlayıcı', 'Google\'ın geçmiş veriyle bütçe ve hedef tahmini (18 aya kadar).', 'Tahmine uygun Google Ads kampanyaları varsa.', 'Planlayıcının bütçe eğrisi.',
      'Google Ads için Performans Planlayıcı\'nın tahmini kullanılır; planlayıcı yalnız tahmine uygun kampanyaları kapsar, kapsamadığı kampanyalar geçmiş veriyle tahmin edilir.'),
    O('kwp', 'Anahtar Kelime Planlayıcı tahminleri', 'Yeni kelimeler için tıklama ve maliyet tahmini.', 'Yeni kampanya ya da kelime açılacaksa.', 'Yeni hizmet kelimelerinin tahmini.',
      'Geçmişi olmayan yeni kelimeler için Anahtar Kelime Planlayıcı\'nın tıklama ve maliyet tahmini kullanılır ve bu tahminler ayrıca işaretlenir.'),
    O('diminishing', 'Azalan getiri (önerilen)', 'Bütçe arttıkça tıklama başına maliyet de artar.', 'Yüksek bütçe senaryosunda.', '+%30 bütçe ≠ +%30 dönüşüm.',
      'Bütçe arttıkça ek dönüşümün maliyetinin yükseldiği varsayılır; yüksek senaryoda dönüşüm bütçeyle aynı oranda artırılmaz, varsayılan oran yazılır.'),
    O('seasonality', 'Mevsimsellik', 'Ay bazında talep farkı.', 'Talebi aylara göre değişen işler.', 'Kasım zirvesi.',
      'Senaryolar aylara mevsimsellikle dağıtılır (Reklam Bütçesinin Aylara Dağıtımı kararıyla aynı eğri).'),
    O('values', 'Dönüşüm değeriyle gelir ve ROAS', 'Dönüşüm Değeri girilmişse tahmini değer ve ROAS.', 'Dönüşüm Değeri girildiyse.', 'Tahmini ROAS 3,2 (başa baş 2,9).',
      'Dönüşüm Değeri\'nden her senaryonun tahmini dönüşüm değeri, ROAS\'ı ve başa baş ROAS\'a göre durumu hesaplanır.')],
   gate=SC_GATE + [{'field': 'vp_scenarios', 'in': ['three', 'three_goal']}]),
 M('vp_scen_table', 'Senaryo Sonuçları', 'Scenario Results', 'records',
   'Claude\'un reklam planındaki bütçe senaryoları. Plan JSON\'undaki “senaryolar” içe aktarılınca dolar; uygulanacak senaryoyu işaretleyin — Plan Takibi gerçekleşen sonuçları bu senaryoyla karşılaştırır.',
   'Reklam planı aşamasından sonra.', 'Mevcut — 10.000 — 210 dönüşüm — ROAS 3,1 — seçilen.',
   'Bütçe senaryoları: {rows}.', [ROI, PLAN],
   columns=[{'id': 'name', 'label': 'Senaryo', 'type': 'text', 'placeholder': 'ör. Mevcut bütçe'},
            {'id': 'budget', 'label': 'Aylık bütçe', 'type': 'number', 'min': 0},
            {'id': 'clicks', 'label': 'Tahmini tıklama / ay', 'type': 'number', 'unit': 'adet', 'min': 0},
            {'id': 'conv', 'label': 'Tahmini dönüşüm / ay', 'type': 'number', 'unit': 'adet', 'min': 0},
            {'id': 'value', 'label': 'Tahmini dönüşüm değeri / ay', 'type': 'number', 'min': 0},
            {'id': 'roas', 'label': 'Tahmini ROAS', 'type': 'number', 'min': 0, 'decimals': 2},
            {'id': 'pick', 'label': 'Uygulanacak senaryo', 'type': 'boolean'},
            {'id': 'note', 'label': 'Varsayımlar', 'type': 'text', 'placeholder': 'ör. TBM +%12, dönüşüm oranı %4,1'}],
   layout='cards', summaryCols=['budget', 'conv', 'roas'], addLabel='Senaryo ekle',
   gate=SC_GATE + [{'field': 'vp_scenarios', 'in': ['three', 'three_goal']}]),
]
GEO_SECTION = {'id': 'vp_geo_budget', 'name': 'Bölgeler ve Bütçe Senaryoları', 'en': 'Regions & Budget Scenarios', 'icon': '◩',
  'desc': 'Planın bölgeye göre kırılımını (fırsatlar, lokasyon sayfaları, bölge bütçesi, yerel arama, bölge raporu) ve farklı bütçelerle beklenen sonucu tahmin eden bütçe senaryolarını belirler',
  'guide': {'purpose': 'Birden çok bölgede hizmet veren işletmede talep, maliyet ve dönüşüm bölgeye göre değişir; plan bu kırılımla kurulmazsa bütçe güçlü bölgeye yığılır ya da zayıf bölgede boşa gider. Bütçe senaryoları ise “bu bütçeyle ne beklenir, daha fazlası ne getirir” sorusunu geçmiş veriyle yanıtlar; tahmin olduğu ve aralık olarak verildiği açıkça yazılır.',
            'criteria': ['Bölge bütçe payları toplamı %100 mü?',
                         'Lokasyon sayfaları bölgeye özgü bilgi taşıyor mu, yoksa yalnız yer adı mı değişiyor?',
                         'Senaryolarda varsayımlar (maliyet artışı, dönüşüm oranı) yazılı mı?',
                         'Uygulanacak senaryo işaretli mi ve Plan Takibi onunla karşılaştırılıyor mu?'],
            'pitfalls': ['Akıllı teklifli kampanyada konum teklif ayarıyla bölge bütçesi yönetmeye çalışmak: ayar kullanılmaz.',
                         'Yüksek bütçe senaryosunda dönüşümü bütçeyle aynı oranda artırmak.',
                         'Search Console\'dan şehir verisi beklemek: konum yalnız ülke düzeyindedir.'],
            'resources': [SRC_BIDADJ, SRC_GSCQ, SRC_PPLAN, SRC_SPAM]}}
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_retarget'][0]
SECTIONS.insert(_k + 1, GEO_SECTION)

# ---------- 2026-12-14: dönüşümün tek doğru kaynağı ve kanal sütunları (kullanıcı isteği) ----------
SRC_GA4ATTR = R('Google Analytics — İlişkilendirmeye başlarken', 'https://support.google.com/analytics/answer/10596866?hl=en',
                'GA4 modelleri: veriye dayalı (önerilen), ücretli ve organik son tıklama, Google ücretli kanallarda son tıklama; diğer modeller Kasım 2023\'te kaldırıldı.')
SRC_GAWIN = R('Google Ads — Dönüşüm pencereleri', 'https://support.google.com/google-ads/answer/3123169?hl=en',
              'Tıklama sonrası dönüşüm penceresi varsayılan 30 gün (1–90), görüntüleme sonrası varsayılan 1 gün.')
F_ATTR = [
 M('vp_conv_source', 'Dönüşümün Tek Doğru Kaynağı', 'Conversion Source of Truth', 'select',
   'Plan Takibi\'ndeki dönüşüm ve dönüşüm değerinin hangi kaynaktan sayılacağını belirler. Google, Meta, LinkedIn ve TikTok aynı müşteriyi ayrı ayrı sahiplenebildiği için platform raporları toplanınca gerçek dönüşümden fazla çıkar.',
   'Birden çok reklam kanalı ya da lead hedefi varsa.', 'CRM: aylık 46 teklif talebi, 9 satış; platform raporlarının toplamı 71 dönüşüm.',
   'Plan Takibi\'nin dönüşüm kaynağı: {label}.', [ANAL, MEAS],
   [O('crm', 'CRM\'deki lead ve satışlar (önerilen, lead hedefinde)', 'Gerçek lead ve satış CRM\'den; kanal UTM ve tıklama kimliğinden.', 'Lead, teklif ya da randevu hedefi ve CRM varsa.', 'CRM raporu: kanal başına lead ve kapanan satış.',
      'Plan Takibi\'ndeki dönüşüm ve değer CRM\'den alınır; her kayıt bir kez sayılır, kanalı UTM ve tıklama kimliğinden (gclid, fbclid, li_fat_id, ttclid) okunur. “Reklam dönüşümü / değeri” sütunları CRM\'de reklam kanallarına düşen kısımdır; platform rakamları yalnız kanal içi optimizasyon için kullanılır.'),
    O('ga4', 'GA4 anahtar etkinlikleri', 'Tek sayım, kanal dağılımı GA4 ilişkilendirmesinden.', 'E-ticaret ya da CRM\'siz projeler.', 'GA4 › Reklamcılık › ilişkilendirme raporu.',
      'Plan Takibi\'ndeki dönüşüm ve değer GA4 anahtar etkinliklerinden alınır; her dönüşüm bir kez sayılır, kanal dağılımı GA4 ilişkilendirme modeliyle (veriye dayalı ya da ücretli ve organik son tıklama) yapılır. Onay vermeyen ziyaretçiler eksik ya da modellenmiş olduğu için rapora not düşülür.'),
    O('platform', 'Her platformun kendi raporu', 'Google, Meta, LinkedIn, TikTok raporları ayrı ayrı.', 'Tek reklam kanalı varsa.', 'Yalnız Google Ads raporu.',
      'Plan Takibi\'nde her platformun kendi raporu kullanılır; birden çok platformun dönüşümleri toplanınca aynı dönüşüm birden çok kez sayılabileceği için toplam gerçek dönüşüm sayısı olarak yazılmaz ve raporda belirtilir.')],
   gate=GATE),
 M('vp_attr_rules', 'İlişkilendirme Kuralları', 'Attribution Rules', 'multiselect',
   'Tek doğru kaynağın güvenilir olması için gereken ölçüm kurallarını belirler.',
   'Dönüşüm kaynağı seçildiyse.', 'Bütün bağlantılarda UTM, CRM\'de tıklama kimlikleri, pencereler raporda.',
   'İlişkilendirme kuralları: {labels}.', [MEAS, ANAL],
   [O('utm', 'Bütün kampanya bağlantılarında UTM (önerilen)', 'Kaynak / ortam / kampanya her bağlantıda.', 'Her plan.', 'utm_source=meta&utm_medium=paid_social.',
      'Bütün reklam, e-posta ve sosyal bağlantıları Pazarlama › UTM şemasına göre etiketlenir; etiketsiz trafik raporda ayrıca belirtilir.'),
    O('click_ids', 'Tıklama kimliklerinin CRM\'e yazılması', 'gclid, fbclid, li_fat_id, ttclid lead kaydında saklanır.', 'CRM kaynağı seçildiyse.', 'Form gizli alanında gclid.',
      'Form gönderiminde tıklama kimlikleri (gclid, fbclid, li_fat_id, ttclid) ve UTM değerleri gizli alanlarla CRM kaydına yazılır; çevrimdışı dönüşüm aktarımı bu kimliklerle yapılır.'),
    O('windows', 'İlişkilendirme pencerelerinin rapora yazılması (önerilen)', 'Platformların süreleri farklıdır.', 'Birden çok platform.', 'Google 30 gün tıklama + 1 gün görüntüleme.',
      'Her platformun ilişkilendirme ayarı rapora yazılır (Google Ads varsayılanı tıklamada 30 gün, görüntülemede 1 gün; Meta\'da reklam setindeki ilişkilendirme ayarı) ve platform rakamları bu farkla yorumlanır.'),
    O('dedupe', 'Yinelenen lead\'lerin birleştirilmesi', 'Aynı kişinin birden çok formu tek lead.', 'Lead hedefi.', 'Aynı telefonla iki form tek kayıt.',
      'Aynı kişinin (e-posta ya da telefon) kısa sürede gönderdiği formlar CRM\'de tek lead olarak sayılır.'),
    O('lag', 'Satışa dönüş gecikmesi', 'Lead\'in satışa dönmesi haftalar sürebilir.', 'Uzun satış döngüsü.', 'Ocak lead\'lerinin satışı mart raporunda güncellenir.',
      'Lead\'in satışa dönüş süresi kadar önceki ayların satış ve değeri sonraki aylık kontrollerde güncellenir; son ayların değeri eksik olduğu raporda belirtilir.'),
    O('consent', 'Onay modu ve eksik ölçüm notu', 'Çerez reddeden ziyaretçi eksik ölçülür.', 'Çerez onayı varsa.', 'Rapor notu.',
      'Onay vermeyen ziyaretçilerin dönüşümleri eksik ya da modellenmiş olduğu için kaynaklar arasındaki fark raporda bu nedenle açıklanır.')],
   gate=GATE + [{'field': 'vp_conv_source', 'in': ['crm', 'ga4', 'platform']}],
   recommend=[{'field': 'vp_conv_source', 'map': {'crm': ['utm', 'click_ids', 'windows', 'dedupe', 'lag'], 'ga4': ['utm', 'windows', 'consent'], 'platform': ['utm', 'windows']}}]),
]
_pf = F_RESULTS[0]
_ix = [k for k, c in enumerate(_pf['columns']) if c['id'] == 'note'][0]
_ch = lambda v: [{'field': 'vp_channels', 'in': v}]
_pf['columns'][_ix:_ix] = [
    {'id': 'email_clicks', 'label': 'E-posta tıklaması', 'type': 'number', 'unit': 'adet', 'min': 0, 'showIf': _ch(['email'])},
    {'id': 'email_conv', 'label': 'E-posta kaynaklı dönüşüm', 'type': 'number', 'unit': 'adet', 'min': 0, 'showIf': _ch(['email'])},
    {'id': 'social_reach', 'label': 'Sosyal medya erişimi', 'type': 'number', 'unit': 'adet', 'min': 0, 'showIf': _ch(['social'])},
    {'id': 'social_sessions', 'label': 'Sosyal medyadan gelen oturum', 'type': 'number', 'unit': 'adet', 'min': 0, 'showIf': _ch(['social'])},
    {'id': 'li_conv', 'label': 'LinkedIn dönüşümü', 'type': 'number', 'unit': 'adet', 'min': 0, 'showIf': _ch(['linkedin_ads'])},
    {'id': 'tt_conv', 'label': 'TikTok dönüşümü', 'type': 'number', 'unit': 'adet', 'min': 0, 'showIf': _ch(['tiktok_ads'])},
    {'id': 'conv_total', 'label': 'Toplam dönüşüm (tek kaynak)', 'type': 'number', 'unit': 'adet', 'min': 0, 'showIf': [{'field': 'vp_conv_source', 'in': ['crm', 'ga4']}]},
    {'id': 'value_total', 'label': 'Toplam dönüşüm değeri (tek kaynak)', 'type': 'number', 'min': 0, 'showIf': [{'field': 'vp_conv_source', 'in': ['crm', 'ga4']}]}]
_pf['explanation'] = ('Planın her ay gerçekleşen değerlerini tutar: organik tıklama ve dönüşüm, reklam harcaması, dönüşümü ve dönüşüm değeri; plana alınan kanallara göre '
                      'e-posta, sosyal medya, LinkedIn ve TikTok sütunları, dönüşüm kaynağı CRM ya da GA4 ise toplam dönüşüm ve değer. Yıllık hedeflerle karşılaştırma bu tablodan '
                      'hesaplanır; aylık kontrol aşamasının JSON\'u (performans) içe aktarılınca dolar.')
F_RESULTS[0:0] = F_ATTR
_rs = [x for x in SECTIONS if x['id'] == 'vp_results'][0]
_rs['guide']['resources'] = _rs['guide']['resources'] + [SRC_GA4ATTR, SRC_GAWIN]
_rs['guide']['criteria'] = _rs['guide']['criteria'] + ['Dönüşümler tek bir kaynaktan mı sayılıyor; platform raporları toplanıyorsa çift sayım belirtiliyor mu?']

# ---------- 2026-12-14: Aylık Bilinirlik — hedef ve gerçekleşen (kullanıcı isteği) ----------
_at = [f for f in F_AW_MEASURE if f['id'] == 'vp_aw_track'][0]
_at['label'] = 'Aylık Bilinirlik: Hedef ve Gerçekleşen'
_at['en'] = 'Monthly Awareness: Target vs Actual'
_at['explanation'] = ('Her ayın bilinirlik hedefini ve gerçekleşen değerini yan yana tutar: marka araması, ses payı, tekil erişim ve marka anması için hedef ve gerçekleşen; ortalama sıklık ve doğrudan oturum yalnız gerçekleşen. '
                      'Kampanya öncesi ay başlangıç değeridir. “Yıllık hedeflerden aylık hedefleri doldur” Yıllık Bilinirlik Hedefleri\'ni başlangıç ayından itibaren aylara doğrusal dağıtır (yalnız boş hedef hücrelerini doldurur); Claude\'un bilinirlik planı aylık hedefleri mevsimsellik ve kampanya dönemlerine göre de verebilir. Aylık kontrol yalnız gerçekleşen değerleri yazar.')
_at['example'] = '2027-03 — marka araması hedef 4.000 / gerçekleşen 4.200 — ses payı hedef %13 / gerçekleşen %13,5 — erişim hedef 400.000 / gerçekleşen 380.000.'
_at['rule'] = 'Aylık bilinirlik hedef ve gerçekleşen: {rows}.'
_at['columns'] = [
    {'id': 'month', 'label': 'Ay', 'type': 'text', 'placeholder': 'YYYY-AA'},
    {'id': 'brand_search_t', 'label': 'Marka araması — hedef', 'type': 'number', 'unit': 'adet', 'min': 0},
    {'id': 'brand_search', 'label': 'Marka araması — gerçekleşen', 'type': 'number', 'unit': 'adet', 'min': 0},
    {'id': 'sos_t', 'label': 'Ses payı — hedef', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100, 'decimals': 1},
    {'id': 'sos', 'label': 'Ses payı — gerçekleşen', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100, 'decimals': 1},
    {'id': 'reach_t', 'label': 'Tekil erişim — hedef', 'type': 'number', 'unit': 'adet', 'min': 0},
    {'id': 'reach', 'label': 'Tekil erişim — gerçekleşen', 'type': 'number', 'unit': 'adet', 'min': 0},
    {'id': 'mentions_t', 'label': 'Marka anması — hedef', 'type': 'number', 'unit': 'adet', 'min': 0},
    {'id': 'mentions', 'label': 'Marka anması — gerçekleşen', 'type': 'number', 'unit': 'adet', 'min': 0},
    {'id': 'freq', 'label': 'Ortalama sıklık', 'type': 'number', 'min': 0, 'decimals': 1},
    {'id': 'direct', 'label': 'Doğrudan oturum', 'type': 'number', 'unit': 'adet', 'min': 0},
    {'id': 'note', 'label': 'Not', 'type': 'text', 'placeholder': 'ör. Lansman ayı; başlangıç değeri'}]
_at['summaryCols'] = ['brand_search', 'sos', 'reach']

_i = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_geo_budget'][0]
SECTIONS[_i + 1:_i + 1] = AW_SECTIONS

# ---------- 2026-12-14: eksik kanallar ve bütçe yeniden dağıtma kuralları (kullanıcı isteği) ----------
# Doğrulama (2026-12-14): Microsoft Advertising Google Import (help.ads.microsoft.com 51050), Türkiye pazarı (Şubat 2022 duyurusu),
# web sitesi dışlamaları (14061), LinkedIn profil hedeflemesi pazarları (about.ads.microsoft.com); Google Ads akıllı teklif öğrenmesi
# (13020501: “Öğreniyor” en çok 7 gün, bütçe / hedef değişikliği öğrenmeyi başlatmaz, değerlendirme 2 dönüşüm döngüsü ya da 2 hafta);
# Meta son önemli düzenleme (942374239243867: bütçe değişikliği büyüklüğüne göre önemli sayılabilir) ve öğrenme sınırlı (269269737396981);
# YouTube Shorts 3 dakika (15424877), bölümler (9884579).
SRC_MSIMP = R('Microsoft Advertising — Google Ads\'ten kampanya içe aktarma', 'https://help.ads.microsoft.com/apex/index/3/en/51050',
              'Hızlı / gelişmiş içe aktarma, günlük-haftalık-aylık zamanlanmış içe aktarma; Microsoft\'un en düşük teklif ve bütçesinin altındakiler varsayılan olarak yükseltilir.')
SRC_MSMKT = R('Microsoft Advertising — 29 yeni pazar (Türkiye dahil)', 'https://about.ads.microsoft.com/en-ca/blog/post/february-2022/microsoft-advertising-launches-in-29-new-countries',
              'Türkiye Şubat 2022\'den beri pazar; Türkçe reklam dili.')
SRC_MSEXCL = R('Microsoft Advertising — Reklamın belirli sitelerde çıkmasını engelleme', 'https://help.ads.microsoft.com/apex/index/22/en/14061',
               'Arama kampanyasında Bing, Yahoo ve AOL arama trafiği engellenemez; MSN, Microsoft Edge ve Outlook.com gibi kitle trafiği engellenebilir.')
SRC_MSLI = R('Microsoft Advertising — LinkedIn profil hedeflemesi', 'https://about.ads.microsoft.com/en-ca/solutions/audience-targeting/linkedin-profile-targeting',
             'Şirket, sektör, iş işlevi; yalnız sayfada listelenen pazarları hedefleyen kampanyalarda.')
SRC_SBLEARN = R('Google Ads — Akıllı teklif öğrenmesi', 'https://support.google.com/google-ads/answer/13020501?hl=en',
                '“Öğreniyor” en çok 7 gün; bütçe, hedef, kreatif ve hedefleme değişikliği öğrenmeyi başlatmaz; sonuç 2 dönüşüm döngüsü ya da 2 hafta (uzun olan) değerlendirilir.')
SRC_METAEDIT = R('Meta — Son önemli düzenleme', 'https://www.facebook.com/business/help/942374239243867',
                 'Bütçe ve teklif değişikliği büyüklüğüne göre önemli düzenleme sayılabilir ve öğrenme aşamasını yeniden başlatır.')
SRC_METALL = R('Meta — Öğrenme sınırlı', 'https://www.facebook.com/business/help/269269737396981',
               'Son önemli düzenlemeden sonraki hafta içinde yaklaşık 50 optimizasyon olayına ulaşamayacak reklam seti.')
SRC_SHORTS = R('YouTube — Üç dakikalık Shorts', 'https://support.google.com/youtube/answer/15424877?hl=en',
               '15 Ekim 2024\'ten beri kare ya da dikey, en çok 3 dakikalık videolar Shorts sayılır.')
SRC_CHAP = R('YouTube — Video bölümleri', 'https://support.google.com/youtube/answer/9884579?hl=en',
             'İlk zaman damgası 00:00, artan sırada en az üç zaman damgası, her bölüm en az 10 saniye.')

ADX = ['microsoft_ads', 'marketplace_ads', 'other_ads']
ADS7 = ADS4 + ADX
ALL.extend(ADX + ['youtube'])
_ch = _F(F_SCOPE, 'vp_channels')
_k = [k for k, o in enumerate(_ch['options']) if o['value'] == 'email'][0]
_ch['options'][_k:_k] = [
    O('microsoft_ads', 'Microsoft Ads (Bing)', 'Bing, Copilot ve Microsoft sitelerinde arama ve alışveriş reklamları.', 'Reklam Kanalları\'nda Microsoft Ads seçiliyse.', 'Google arama kampanyalarının içe aktarılmış kopyası, ayrı bütçeyle.', ''),
    O('marketplace_ads', 'Pazar yeri ve ilan portalı reklamları', 'Amazon, Trendyol, Hepsiburada, N11 ve benzeri pazar yerlerinde ya da ilan portallarında ürün / mağaza reklamları.', 'Reklam Kanalları\'nda bir pazar yeri ya da ilan portalı seçiliyse.', 'En çok satan ürünlerde ürün reklamı, kampanya günlerinde bütçe artışı.', ''),
    O('other_ads', 'Diğer reklam kanalları (X, Pinterest, programatik)', 'X Ads, Pinterest Ads, görüntülü / native / programatik reklam.', 'Reklam Kanalları\'nda bunlardan biri seçiliyse.', 'Pinterest\'te katalog reklamı.', ''),
    O('youtube', 'YouTube (organik video)', 'Kanaldaki video ve Shorts içerikleri; reklam değil.', 'Mecralar\'da YouTube seçiliyse.', 'Ayda iki rehber videosu, her yazıdan bir Short.', '')]
_ch['recommend'][0]['map'].update({'microsoft': ['microsoft_ads'], 'x': ['other_ads'], 'pinterest': ['other_ads'], 'programmatic': ['other_ads'],
    **{v: ['marketplace_ads'] for v in ['amazon', 'etsy', 'trendyol', 'hepsiburada', 'n11', 'ciceksepeti', 'pazarama', 'pttavm', 'idefix', 'classifieds', 'dolap', 'armut']}})
_ch['recommend'].append({'field': 'mk_platforms', 'map': {'youtube': ['youtube']}})
_ch['explanation'] = (_ch['explanation'].rstrip('.') + '; Microsoft Ads, pazar yeri, diğer reklam kanalları ve YouTube kuralları “Diğer Reklam Kanalları ve YouTube” bölümünde görünür.')

def _ext(fields, extra):
    for f in fields:
        for c in f.get('showIf', []):
            if c['field'] == 'vp_channels' and set(ADS4) <= set(c['in']):
                c['in'] = c['in'] + [x for x in extra if x not in c['in']]
_ext([_F(F_SCOPE, 'vp_budget_split')] + [f for f in F_GEO if f['id'] in ('vp_scenarios', 'vp_scenario_step', 'vp_forecast_basis', 'vp_scen_table')], ADX)
_ext(F_RETARGET, ['microsoft_ads', 'other_ads'])
_F(F_SCOPE, 'vp_budget_split')['explanation'] = ('Reklam kanallarının aylık bütçelerinin yıl içinde nasıl dağıtılacağını belirler. Toplam bütçe Google › Google Ads, Meta › Meta Ads, LinkedIn › Kampanya Hedefleri, Yapısı ve Bütçe ve Pazarlama › TikTok Ads\'teki Aylık Bütçe kararlarından, '
                                                 'Microsoft Ads, pazar yeri ve diğer kanalların bütçesi 12. menüdeki Diğer Reklam Kanallarının Bütçesi\'nden gelir.')

_cur = [{'value': 'TL', 'label': 'TL'}, {'value': 'USD', 'label': 'USD'}, {'value': 'EUR', 'label': 'EUR'}]
F_OTHER = [
 M('vp_extra_budget', 'Diğer Reklam Kanallarının Bütçesi', 'Other Ad Channels Budget', 'matrix',
   'Pazarlama menüsünde aylık bütçe kararı olmayan reklam kanallarının (Microsoft Ads, pazar yeri ve ilan portalı reklamları, X / Pinterest / programatik) aylık bütçesi. Satırlar Plana Girecek Kanallar\'da seçilenlerden gelir; '
   'yıllık bütçe tablosuna ve senaryolara Google, Meta, LinkedIn ve TikTok bütçeleriyle birlikte girer.',
   'Bu kanallardan biri plana alındıysa.', 'Microsoft Ads 3.000 TL · pazar yeri reklamları 5.000 TL.',
   'Diğer reklam kanallarının aylık bütçesi: {rows}. Yıllık reklam bütçesi tablosunda bu kanallar ayrı sütun olarak yer alır ve toplam bütçeye eklenir.', [PLAN, ROI],
   rows=[{'id': 'microsoft_ads', 'label': 'Microsoft Ads'}, {'id': 'marketplace_ads', 'label': 'Pazar yeri ve ilan portalı reklamları'}, {'id': 'other_ads', 'label': 'Diğer reklam kanalları'}],
   rowsFrom='vp_channels', rowHead='Kanal',
   cols=[{'id': 'budget', 'label': 'Aylık bütçe', 'type': 'number', 'min': 0, 'decimals': 0},
         {'id': 'currency', 'label': 'Para birimi', 'type': 'select', 'options': _cur},
         {'id': 'note', 'label': 'Not', 'type': 'text', 'placeholder': 'ör. Trendyol 3.000 + Hepsiburada 2.000'}],
   mxNote='Para birimi boşsa TL kabul edilir. Pazar yerinde birden çok platform varsa toplamı yazın, dağılımı nota yazın.',
   gate=[{'field': 'vp_channels', 'in': ADX}]),
 M('vp_ms_plan', 'Microsoft Ads Planı', 'Microsoft Ads Plan', 'multiselect',
   'Microsoft Ads\'in yıllık plana nasıl gireceğini belirler. Microsoft Ads Türkiye\'de Şubat 2022\'den beri açıktır (Türkçe reklam dili); arama kampanyaları Google Ads\'ten içe aktarılabilir.',
   'Microsoft Ads plana alınıyorsa.', 'Google arama kampanyaları haftalık zamanlanmış içe aktarmayla taşınır, bütçe 12. menüden, UET etiketi ve aynı dönüşümler.',
   'Microsoft Ads şu kurallarla planlanır: {labels}.', [SEM, MEAS],
   [O('import', 'Google Ads kampanyalarını içe aktarma (önerilen)', 'Microsoft Advertising\'in Google içe aktarma aracı; günlük, haftalık ya da aylık zamanlanabilir.', 'Google arama kampanyaları varsa.', 'Haftalık zamanlanmış içe aktarma.',
      'Google Ads arama kampanyaları Microsoft Advertising\'in Google içe aktarma aracıyla taşınır (gelişmiş içe aktarmada yalnız seçilen kampanyalar); içe aktarma sonrası atlanan ve değiştirilen öğeler özetten kontrol edilir. Microsoft\'un en düşük teklif ve bütçesinin altındaki değerler varsayılan olarak yükseltildiği için bütçe içe aktarmadan sonra 12. menüdeki tutara göre düzeltilir.'),
    O('separate', 'Ayrı bütçe, negatifler ve teklif (önerilen)', 'İçe aktarılan kampanyanın bütçesi Google\'ınkinin kopyası değildir.', 'İçe aktarma kullanılıyorsa.', 'Google 30.000, Microsoft 3.000.',
      'Microsoft Ads bütçesi Diğer Reklam Kanallarının Bütçesi\'nden gelir; zamanlanmış içe aktarmada bütçe ve teklif içe aktarılmaz (ayar kapatılır) ya da her içe aktarmadan sonra düzeltilir. Arama terimi raporundan Microsoft\'a özgü negatifler eklenir.'),
    O('uet', 'UET etiketi ve dönüşüm hedefleri (önerilen)', 'Microsoft\'un site etiketi; dönüşümler Google Ads\'tekiyle aynı olaylar.', 'Her Microsoft Ads kurulumunda.', 'Form gönderimi ve teklif talebi UET dönüşüm hedefi.',
      'Sitede Microsoft UET etiketi (Ortak Bilgiler › Hesap ve Etiket Kimlikleri › Microsoft Ads UET) çerez onayına bağlı yüklenir; dönüşüm hedefleri Google Ads dönüşümleriyle aynı olaylardır ve dönüşüm sayımı Plan Takibi\'nin esas kaynağıyla karşılaştırılır.'),
    O('network', 'Arama dışı yerleşimlerin denetimi', 'Arama kampanyaları MSN, Microsoft Edge ve Outlook.com gibi kitle yerleşimlerinde de görünebilir.', 'Arama kampanyası varsa.', 'Yerleşim raporunda düşük kaliteli siteler dışlanır.',
      'Arama kampanyalarının arama dışı (kitle) yerleşimlerdeki gösterimleri ayrı raporlanır; dönüşüm getirmeyen yerleşimler site dışlamalarıyla kapatılır (Bing, Yahoo ve AOL arama trafiği dışlanamaz).'),
    O('shopping', 'Microsoft Shopping kampanyaları', 'Microsoft Merchant Center ürün beslemesiyle alışveriş reklamları.', 'E-ticaret varsa.', 'Google Merchant Center beslemesinin içe aktarılması.',
      'Ürünler Microsoft Merchant Center\'a (Ortak Bilgiler › Microsoft Merchant Center mağaza kimliği) Google Merchant Center\'dan içe aktarılır; alışveriş kampanyası Google\'daki ürün gruplarıyla kurulur.'),
    O('linkedin', 'LinkedIn profil hedeflemesi (yalnız desteklenen pazarlar)', 'Şirket, sektör ve iş işlevine göre hedefleme.', 'Yurt dışındaki desteklenen pazarları hedefleyen B2B kampanyası varsa.', 'Almanya hedefli kampanyada sektör hedeflemesi.',
      'LinkedIn profil hedeflemesi (şirket, sektör, iş işlevi) yalnız Microsoft\'un listelediği pazarları hedefleyen kampanyalarda kullanılır; Türkiye\'yi hedefleyen kampanyada kullanılabilirliği hesapta kontrol edilir, kullanılamıyorsa seçenek uygulanmaz.')],
   gate=[{'field': 'vp_channels', 'in': ['microsoft_ads']}],
   recommend=[{'field': 'vp_channels', 'map': {'microsoft_ads': ['import', 'separate', 'uet']}}]),
 M('vp_mp_plan', 'Pazar Yeri Reklam Planı', 'Marketplace Ads Plan', 'multiselect',
   'Pazar yeri ve ilan portalı reklamlarının yıllık plana nasıl gireceğini belirler. Platforma özgü reklam türleri ve ayarlar 3. Pazarlama › Reklam › Pazar Yeri ve İlan Portalı Reklamları kararlarından gelir.',
   'Pazar yeri ya da ilan portalı reklamı plana alınıyorsa.', 'Stoklu ve en çok satan 20 üründe ürün reklamı, ürün başına reklam maliyeti oranı sınırı, kampanya günlerinde bütçe artışı.',
   'Pazar yeri reklamları şu kurallarla planlanır: {labels}.', [PERF, 'poz:satis:08.04/kanal-satislari/kanal-satis-yoneticisi'],
   [O('bestsellers', 'Stoklu ve çok satan ürünlerle başlama (önerilen)', 'Bütçe önce satış geçmişi ve stoğu olan ürünlere.', 'Her pazar yeri planında.', 'Son 90 günde en çok satan 20 ürün.',
      'Reklam bütçesi önce stoğu yeterli ve satış geçmişi olan ürünlere ayrılır; yeni ürünler küçük test bütçesiyle eklenir.'),
    O('acos', 'Ürün bazında reklam maliyeti oranı (ACoS) sınırı (önerilen)', 'Reklam harcaması ÷ reklamdan gelen satış.', 'Satış hedefi varsa.', 'Brüt kâr marjı %30 → ACoS en çok %30.',
      'Her ürünün reklam maliyeti oranı (reklam harcaması ÷ reklam kaynaklı satış) izlenir; sınır Dönüşüm Değeri\'ndeki brüt kâr marjından türetilir (başa baş ACoS = brüt kâr marjı) ve sınırı aşan ürünün teklifi düşürülür ya da reklamı durdurulur.'),
    O('events', 'Pazar yeri kampanya dönemlerinde bütçe artışı', 'Platformun indirim günleri ve özel günler.', 'Pazar yeri kampanyalarına katılınıyorsa.', 'İndirim haftasında bütçe +%50.',
      'Pazar yerinin kampanya takvimindeki dönemler yıllık planda işaretlenir; bu dönemlerde bütçe artışı ve indirimli ürünler önceden planlanır, artış toplam yıllık bütçe içinde kalır.'),
    O('stock', 'Stok bitince reklamı durdurma (önerilen)', 'Stoksuz ürüne harcama yapılmaz.', 'Her pazar yeri planında.', 'Stok 5\'in altına düşünce reklam duraklatılır.',
      'Stoğu biten ya da kritik seviyeye düşen ürünün reklamı durdurulur; haftalık reklam takviminde stok kontrolü yer alır.'),
    O('brand', 'Mağaza ve marka reklamları', 'Platform destekliyorsa mağaza / marka görünürlüğü reklamları.', 'Marka bilinirliği hedefi varsa.', 'Mağaza reklamı kategori sayfasında.',
      'Platform destekliyorsa mağaza ve marka reklamları ürün reklamlarından ayrı bütçeyle planlanır ve dönüşüm yerine görünürlük göstergeleriyle değerlendirilir.'),
    O('fees', 'Reklam bedelinin hak edişten düşülmesinin takibi', 'Bazı platformlar reklam bedelini satış hak edişinden düşer.', 'Reklam bedeli hak edişten ödeniyorsa.', 'Aylık ekstrede reklam kesintisi.',
      'Reklam bedeli hak edişten düşülüyorsa harcama pazar yeri ekstresinden alınır ve Plan Takibi\'ne reklam harcaması olarak yazılır; muhasebe kaydı ayrıca yapılır.'),
    O('organic', 'Reklam ve organik satış ayrımı', 'Toplam satıştaki reklam payı.', 'Raporlamada.', 'Reklam payı %35.',
      'Aylık kontrolde reklam kaynaklı satış ile toplam satış ayrı raporlanır; reklam durdurulan ürünlerin organik satışı izlenir.')],
   gate=[{'field': 'vp_channels', 'in': ['marketplace_ads']}],
   recommend=[{'field': 'vp_channels', 'map': {'marketplace_ads': ['bestsellers', 'acos', 'stock']}}]),
 M('vp_yt_freq', 'YouTube Yayın Sıklığı', 'YouTube Publishing Frequency', 'select',
   'Kanala yüklenecek uzun videoların sıklığını belirler; Shorts bu sayıya dahil değildir. Beklenen içerik iş yükü bu sıklıkla hesaplanır.',
   'YouTube plana alındıysa.', 'Ayda iki rehber videosu.',
   'YouTube\'a {label} uzun video yüklenir.', [VIDEO, CAL],
   [O('w1', 'haftada bir', 'Düzenli üretim ekibi varsa.', 'Video ekibi.', 'Her hafta bir video.', ''),
    O('m2', 'ayda iki (önerilen)', 'İki haftada bir.', 'Çoğu işletme.', 'Ayda iki rehber.', ''),
    O('m1', 'ayda bir', 'Az kaynak.', 'Küçük ekip.', 'Ayda bir vaka videosu.', ''),
    O('q', 'üç ayda bir', 'Yalnız önemli konular.', 'Video ikincil kanal.', 'Çeyreklik ürün tanıtımı.', '')],
   gate=[{'field': 'vp_channels', 'in': ['youtube']}]),
 M('vp_yt_plan', 'YouTube İçerik Kuralları', 'YouTube Content Rules', 'multiselect',
   'Organik YouTube içeriğinin yıllık plana nasıl gireceğini belirler. Videolar içerik planında ayrı satır olarak yer alır; 13. İçerik Planlama\'da video kaydı olmadığı için yalnız raporda ve takvimde tutulur.',
   'YouTube plana alındıysa.', 'Her rehber yazısından bir video, her videodan iki Short, bölümlü açıklama, konu kümesine göre oynatma listesi.',
   'YouTube içeriği şu kurallarla planlanır: {labels}.', [VIDEO, P + 'social_media_marketing/kanal-yonetimi-yoneticisi/youtube-uzmani'],
   [O('from_blog', 'Blog yazılarından video türetme (önerilen)', 'Arama hacmi yüksek rehber yazıları videoya çevrilir.', 'Blog planlanıyorsa.', '“Nasıl seçilir?” yazısından video.',
      'Uzun videolar fırsat havuzundaki bilgi ve karşılaştırma niyetli konulardan ve blog planındaki rehber yazılarından seçilir; video ve yazı birbirine bağlantı verir.'),
    O('shorts', 'Shorts', 'Kare ya da dikey, en çok 3 dakikalık kısa videolar.', 'Sosyal medya içeriği üretiliyorsa.', 'Her uzun videodan iki Short.',
      'Her uzun videodan ve sosyal paylaşımdan Shorts türetilir; kare ya da dikey, en çok 3 dakikalık videolar Shorts sayılır.'),
    O('seo', 'Başlık, açıklama ve bölümler (önerilen)', 'Arama niyetine uygun başlık; açıklamada zaman damgalı bölümler.', 'Her uzun videoda.', '00:00 Giriş · 01:20 Fiyatı ne belirler …',
      'Video başlığı hedef kelimeyle başlar; açıklamanın ilk iki satırı videonun sorusunu yanıtlar ve ilgili sayfaya UTM\'li bağlantı verir; açıklamada 00:00 ile başlayan, artan sırada en az üç zaman damgası (her bölüm en az 10 saniye) bulunur.'),
    O('playlists', 'Konu kümelerine göre oynatma listeleri', 'İçerik planındaki kümeler oynatma listesi olur.', 'Birden çok konu varsa.', 'Her hizmet için bir liste.',
      'Videolar içerik planındaki konu kümelerine göre oynatma listelerinde toplanır.'),
    O('embed', 'Videoları ilgili sayfalara yerleştirme', 'Video blog ve hizmet sayfalarına gömülür.', 'Sitede ilgili sayfa varsa.', 'Rehber yazısının başında video.',
      'Her video ilgili blog ya da hizmet sayfasına yerleştirilir; sayfada video yapısal verisi (VideoObject) proje kararlarına göre eklenir.'),
    O('ad_reuse', 'Reklam kreatif havuzu', 'İyi performans gösteren videolar reklamda kullanılır.', 'Video reklam varsa.', 'İzlenme oranı yüksek Short reklama alınır.',
      'İzlenme süresi ve etkileşimi yüksek videolar reklam ve bilinirlik kampanyalarının kreatif havuzuna eklenir.')],
   gate=[{'field': 'vp_channels', 'in': ['youtube']}],
   recommend=[{'field': 'vp_channels', 'map': {'youtube': ['from_blog', 'seo']}}]),
]
OTHER_SECTION = {'id': 'vp_other_ch', 'name': 'Diğer Reklam Kanalları ve YouTube', 'en': 'Other Ad Channels & YouTube', 'icon': '◫',
  'desc': 'Microsoft Ads, pazar yeri ve ilan portalı reklamları, X / Pinterest / programatik reklamların bütçesi ve kuralları ile organik YouTube içerik planı',
  'guide': {'purpose': 'Pazarlama › Reklam Kanalları\'nda seçilen her kanal yıllık bütçeye ve plana girmelidir; girmezse toplam bütçe eksik görünür, bu kanallar ne bütçe senaryosunda ne aylık kontrolde yer alır. YouTube ise blog ve sosyal medyadan ayrı bir arama kanalıdır.',
            'criteria': ['Reklam Kanalları\'nda seçilen her kanalın aylık bütçesi var mı?',
                         'Microsoft Ads\'e içe aktarılan kampanyaların bütçesi Google\'ınkinin kopyası mı, yoksa planlanan tutar mı?',
                         'Pazar yeri reklamlarında ürün başına reklam maliyeti oranı brüt kâr marjını aşıyor mu?',
                         'YouTube videoları içerik planındaki konularla ve sayfalarla bağlantılı mı?'],
            'pitfalls': ['Microsoft\'un zamanlanmış içe aktarmasının Google bütçesini her seferinde geri yazması.',
                         'Pazar yeri reklam bedelinin hak edişten düşülüp reklam harcaması olarak hiç kaydedilmemesi.',
                         'YouTube açıklamasında 00:00 ile başlamayan ya da üçten az zaman damgası: bölümler görünmez.'],
            'resources': [SRC_MSIMP, SRC_MSMKT, SRC_MSEXCL, SRC_MSLI, SRC_SHORTS, SRC_CHAP]}}

RLG = [{'field': 'vp_channels', 'in': ADS7}]
RLR = RLG + [{'field': 'vp_rl_mode', 'in': ['rules']}]
F_REALLOC = [
 M('vp_rl_mode', 'Bütçe Yeniden Dağıtma', 'Budget Reallocation', 'select',
   'Yıl içinde hedefin altında kalan kanalın ya da kampanyanın bütçesinin başka bir kanala kaydırılıp kaydırılmayacağını belirler. Claude aylık kontrolde kurallara göre öneri yazar; kaydırma kullanıcı onayıyla reklam panellerinde yapılır.',
   'Birden çok reklam kanalı ya da kampanya varsa.', 'İki ay üst üste hedef ROAS\'ın %20 altında kalan Meta kampanyasından Google aramaya bütçenin %20\'si.',
   'Reklam bütçesinin yıl içinde yeniden dağıtılması: {label}.', [ROI, PLAN],
   [O('rules', 'Kurallara göre aylık öneri (önerilen)', 'Aylık kontrol aşaması kurallara uyan kaydırmaları önerir.', 'Çok kanallı planlar.', 'Aylık rapor: “Meta\'dan Google\'a 2.000 TL”.',
      'Aylık kontrol aşaması kanal ve kampanya sonuçlarını aşağıdaki eşik ve kurallarla değerlendirir; kurala uyan kaydırmaları gerekçesiyle önerir ve Bütçe Kaydırma Kaydı\'na “önerildi” olarak yazar. Kaydırma onay verilmeden reklam panelinde yapılmaz.'),
    O('quarterly', 'Yalnız çeyreklik yeniden planda', 'Ay içinde kaydırma yok; çeyrek sonunda planla birlikte.', 'Bütçesi küçük ya da tek kanallı planlar.', 'Nisan başında yeniden plan.',
      'Bütçe yalnız çeyreklik yeniden planda kanal ve kampanyalar arasında yeniden dağıtılır; ay içinde kaydırma önerilmez.'),
    O('none', 'Kaydırma yok', 'Planlanan dağılım yıl boyu korunur.', 'Bütçesi kanal başına bağlıysa.', 'Sabit kanal bütçeleri.',
      'Kanal bütçeleri yıl boyunca planlandığı gibi kalır; sonuçlar yalnız raporlanır.')],
   gate=RLG),
 M('vp_rl_metric', 'Kaydırmanın Ölçütü', 'Reallocation Metric', 'select',
   'Kanalın ya da kampanyanın hedefin altında kalıp kalmadığının hangi göstergeyle ölçüleceğini belirler.',
   'Kurallara göre kaydırma seçildiyse.', 'Teklif hedefinde dönüşüm başı maliyet, satış hedefinde ROAS.',
   'Bütçe kaydırma ölçütü: {label}.', [ROI],
   [O('auto', 'Hedef türüne göre (önerilen)', 'Dönüşüm değeri bilinen hedefte ROAS, diğerlerinde dönüşüm başı maliyet.', 'Değer ve adet hedefleri birlikte varsa.', 'Satış: ROAS; teklif talebi: dönüşüm başı maliyet.',
      'Dönüşüm değeri bilinen kampanyalar ROAS\'a, bilinmeyenler dönüşüm başı maliyete göre değerlendirilir.'),
    O('roas', 'ROAS', 'Dönüşüm değeri ÷ harcama.', 'Satış ya da değer hedefi.', 'Hedef ROAS 3.',
      'Kanal ve kampanyalar ROAS\'a göre değerlendirilir; hedef Kanal Hedefleri\'nden, yoksa Google / Meta hedef ROAS kararlarından, o da yoksa Yıllık Sayısal Hedefler\'deki ROAS\'tan alınır.'),
    O('cpa', 'Dönüşüm başı maliyet', 'Harcama ÷ dönüşüm.', 'Lead ya da teklif hedefi.', 'Hedef 400 TL.',
      'Kanal ve kampanyalar dönüşüm başı maliyete göre değerlendirilir; hedef Kanal Hedefleri\'nden alınır.')],
   gate=RLR),
 M('vp_rl_targets', 'Kanal Hedefleri', 'Channel Targets', 'matrix',
   'Kaydırma kararında her reklam kanalının ROAS ya da dönüşüm başı maliyet hedefi. Satırlar Plana Girecek Kanallar\'daki reklam kanallarından gelir; boş bırakılan hedefte Google / Meta hedef ROAS kararları ve Yıllık Sayısal Hedefler kullanılır.',
   'Kurallara göre kaydırma seçildiyse.', 'Google Ads ROAS 4 · Meta Ads dönüşüm başı maliyet 350.',
   'Kanal hedefleri: {rows}.', [ROI, PLAN],
   rows=[{'id': x, 'label': l} for x, l in [('google_ads', 'Google Ads'), ('meta_ads', 'Meta Ads'), ('linkedin_ads', 'LinkedIn Ads'), ('tiktok_ads', 'TikTok Ads'),
                                         ('microsoft_ads', 'Microsoft Ads'), ('marketplace_ads', 'Pazar yeri reklamları'), ('other_ads', 'Diğer reklam kanalları')]],
   rowsFrom='vp_channels', rowHead='Kanal',
   cols=[{'id': 'roas', 'label': 'Hedef ROAS', 'type': 'number', 'min': 0, 'max': 100, 'decimals': 2},
         {'id': 'cpa', 'label': 'Hedef dönüşüm başı maliyet', 'type': 'number', 'min': 0, 'decimals': 0}],
   mxNote='ROAS oran olarak yazılır (3 = harcanan her 1 TL\'ye 3 TL değer). Google Ads hedef ROAS kararı yüzde olarak girilir (%300 = 3).',
   gate=RLR),
 M('vp_rl_drop', 'Kesinti Eşiği', 'Cut Threshold', 'number',
   'Kanalın ya da kampanyanın sonucunun hedefin ne kadar altında kalınca bütçesinden kaydırma önerileceğini belirler.',
   'Kurallara göre kaydırma seçildiyse.', '%20 — hedef ROAS 3 iken 2,4\'ün altı.',
   'Sonucu hedefin {value} altında kalan kanal ya da kampanyadan kaydırma önerilir.', [ROI],
   unit='%', min=5, max=100, decimals=0, default=20, gate=RLR),
 M('vp_rl_months', 'Üst Üste Kaç Ay', 'Consecutive Months', 'number',
   'Tek kötü ay yerine kaç ay üst üste eşiğin altında kalınca kaydırma önerileceğini belirler.',
   'Kurallara göre kaydırma seçildiyse.', '2 ay.',
   'Kaydırma, sonuç {value} üst üste kesinti eşiğinin altında kalınca önerilir.', [ROI],
   unit='ay', min=1, max=6, decimals=0, default=2, gate=RLR),
 M('vp_rl_max', 'Bir Seferde En Çok Kaydırma', 'Max Shift per Step', 'number',
   'Bir aylık kontrolde kaynak kanalın aylık bütçesinin en çok ne kadarının kaydırılabileceğini belirler. Büyük ve ani değişiklik Meta\'da öğrenme aşamasını yeniden başlatabilir.',
   'Kurallara göre kaydırma seçildiyse.', '%20 — 10.000 TL\'lik kanaldan en çok 2.000 TL.',
   'Bir aylık kontrolde kaynak kanalın aylık bütçesinin en çok {value} kadarı kaydırılır.', [ROI, PAID],
   unit='%', min=5, max=100, decimals=0, default=20, gate=RLR),
 M('vp_rl_rules', 'Kaydırma Kuralları', 'Reallocation Rules', 'multiselect',
   'Kaydırma önerisinin hangi durumlarda yapılmayacağını ve nasıl sınırlanacağını belirler.',
   'Kurallara göre kaydırma seçildiyse.', 'Öğrenmedeki kampanyaya dokunulmaz, değerlendirme en az iki hafta, toplam bütçe aşılmaz, her kaydırma kaydedilir.',
   'Bütçe kaydırma kuralları: {labels}.', [ROI, PAID, SEM],
   [O('learning', 'Öğrenme aşamasındakilere dokunma (önerilen)', 'Yeni ya da yapısı değişen kampanyalar henüz değerlendirilemez.', 'Akıllı teklif ya da Meta optimizasyonu varsa.', '“Öğreniyor” durumundaki kampanya hariç.',
      'Google\'da “Öğreniyor” durumundaki teklif stratejileri (en çok 7 gün) ve yapısı ya da dönüşüm hedefi yeni değişen kampanyalar, Meta\'da son önemli düzenlemeden bu yana yaklaşık 50 optimizasyon olayına ulaşmamış reklam setleri kaydırmada kaynak ya da hedef olmaz. Google\'da bütçe değişikliği öğrenmeyi başlatmaz; Meta\'da büyük bütçe değişikliği önemli düzenleme sayılabileceği için Meta\'ya yapılan artış kademeli uygulanır.'),
    O('window', 'Yeterli değerlendirme süresi (önerilen)', 'Tamamlanmış ve dönüşüm gecikmesi kapanmış veri.', 'Her planda.', 'Son 2 hafta değil, kapanmış önceki ay.',
      'Değerlendirme en az iki dönüşüm döngüsü ya da iki hafta (hangisi uzunsa) ve dönüşüm gecikmesi kapanmış veriyle yapılır; içinde bulunulan ayın eksik verisi kullanılmaz.'),
    O('cap', 'Toplam bütçe aşılmaz (önerilen)', 'Kaydırma yalnız kanallar ve kampanyalar arasında.', 'Her planda.', 'Toplam 50.000 sabit.',
      'Kaydırma toplam aylık reklam bütçesini (uygulanan senaryo ya da aylık bütçe kararları) değiştirmez; yalnız kanallar ve kampanyalar arasında yapılır.'),
    O('floor', 'Kanal sıfırlanmaz', 'Her kanalda öğrenmeye yetecek en düşük bütçe kalır.', 'Kanal kapatmak ayrı karar ise.', 'Meta\'da haftada ~50 sonuç için gereken bütçe korunur.',
      'Hiçbir kanalın bütçesi sıfırlanmaz; kanalın optimizasyonuna yetecek en düşük bütçe (Meta\'da haftada yaklaşık 50 optimizasyon olayını karşılayacak tutar) korunur. Kanalı kapatmak çeyreklik yeniden planda ayrı karardır.'),
    O('season', 'Mevsimsel zirve öncesi kesinti yok', 'Zirveden önceki haftalarda bütçe azaltılmaz.', 'Mevsimsel talep varsa.', 'Kasım zirvesi öncesi eylül-ekimde kesinti yok.',
      'Mevsimsel zirveye 6–8 hafta kala ve zirve boyunca kesinti önerilmez; zirve sonrası değerlendirme yapılır.'),
    O('awareness', 'Bilinirlik bütçesi dönüşümle kesilmez', 'Farkındalık kampanyaları kendi göstergeleriyle değerlendirilir.', 'Marka bilinirliği plana alındıysa.', 'YouTube erişim kampanyası ROAS\'la değerlendirilmez.',
      'Marka bilinirliği kampanyaları ROAS ya da dönüşüm başı maliyetle değil 12. menüdeki bilinirlik göstergeleriyle değerlendirilir ve kaydırmanın kaynağı olmaz.'),
    O('reserve', 'Test ve fırsat rezervi', 'Yıllık bütçenin küçük bir payı yeni kanal ve kampanya denemelerine.', 'Deneme yapılacaksa.', 'Rezervden yeni kampanya testi.',
      'Yıllık reklam bütçesinin küçük bir payı test ve fırsat rezervi olarak ayrılır (oranı reklam planında yazılır); rezerv kullanımı da Bütçe Kaydırma Kaydı\'na yazılır.'),
    O('regions', 'Bölge payları da aynı kuralla', 'Bölge bütçesi ayrıysa.', 'Bölgeye göre bütçe seçildiyse.', 'Ankara\'dan İstanbul\'a pay.',
      'Plan Bölgeleri\'ndeki bütçe payları da aynı eşik ve sınırlarla yeniden dağıtılır.', showIf=[{'field': 'vp_regions', 'in': ['budget_split']}]),
    O('log', 'Her kaydırma kaydedilir (önerilen)', 'Bütçe Kaydırma Kaydı.', 'Her planda.', '2027-05: Meta → Google 2.000 TL, gerekçe, onaylayan.',
      'Her kaydırma ay, kaynak, hedef, tutar, gerekçe, durum ve onaylayanla Bütçe Kaydırma Kaydı\'na yazılır; aylık kontrol önceki kaydırmaların sonucunu da raporlar.')],
   gate=RLR,
   recommend=[{'field': 'vp_rl_mode', 'map': {'rules': ['learning', 'window', 'cap', 'log']}},
              {'field': 'vp_channels', 'map': {'awareness': ['awareness']}},
              {'field': 'vp_seasonality', 'map': {'data_peaks': ['season'], 'lead_time': ['season']}}]),
 M('vp_rl_approval', 'Kaydırmayı Kim Onaylar', 'Reallocation Approval', 'select',
   'Önerilen bütçe kaydırmasının reklam panelinde uygulanmadan önce kimin onayına gideceğini belirler.',
   'Kaydırma kurallara göre ya da çeyreklik yapılıyorsa.', 'İşletme sahibi onaylar.',
   'Bütçe kaydırmasını {label} onaylar; onaysız kaydırma reklam panelinde yapılmaz.', [ROI],
   [O('owner', 'işletme sahibi / kullanıcı (önerilen)', 'Küçük ve orta işletmeler.', 'Bütçe kararını işletme sahibi veriyorsa.', 'Kullanıcı onayı.', ''),
    O('manager', 'pazarlama yöneticisi (kullanıcı bilgilendirilir)', 'Pazarlama ekibi olan işletmeler.', 'Ekip varsa.', 'Yönetici onayı + bilgi e-postası.', ''),
    O('workflow', 'onay akışındaki yetkili (Kararlar › İş Akışları ve Onay Mekanizmaları)', 'Dört göz onay akışı kullanılıyorsa.', 'Onay modülü etkinse.', 'Hazırlayan ve onaylayan ayrı.', '')],
   gate=RLG + [{'field': 'vp_rl_mode', 'in': ['rules', 'quarterly']}]),
 M('vp_rl_log', 'Bütçe Kaydırma Kaydı', 'Budget Reallocation Log', 'records',
   'Önerilen ve uygulanan bütçe kaydırmaları. Aylık kontrol aşamasının JSON\'undaki “butceKaydirma” içe aktarılınca “Önerildi” olarak dolar; onay ve uygulamadan sonra durumu güncelleyin.',
   'Kaydırma yapılıyorsa.', '2027-05 — Meta Ads → Google Ads — 2.000 — iki ay ROAS 2,1 (hedef 3) — Uygulandı — işletme sahibi.',
   'Bütçe kaydırma kaydı: {rows}.', [ROI, PLAN],
   columns=[{'id': 'month', 'label': 'Ay', 'type': 'text', 'placeholder': 'YYYY-AA'},
            {'id': 'from', 'label': 'Kaynak (kanal / kampanya)', 'type': 'text', 'placeholder': 'ör. Meta Ads — Bilinirlik dışı lead kampanyası'},
            {'id': 'to', 'label': 'Hedef (kanal / kampanya)', 'type': 'text', 'placeholder': 'ör. Google Ads — Hizmet araması'},
            {'id': 'amount', 'label': 'Aylık tutar', 'type': 'number', 'min': 0, 'decimals': 0},
            {'id': 'reason', 'label': 'Gerekçe', 'type': 'text', 'placeholder': 'ör. iki ay ROAS 2,1 (hedef 3)'},
            {'id': 'status', 'label': 'Durum', 'type': 'select', 'options': [{'value': 'proposed', 'label': 'Önerildi'}, {'value': 'approved', 'label': 'Onaylandı'},
                                                                                {'value': 'applied', 'label': 'Uygulandı'}, {'value': 'rejected', 'label': 'Reddedildi'}]},
            {'id': 'approver', 'label': 'Onaylayan', 'type': 'text', 'placeholder': 'ör. İşletme sahibi'},
            {'id': 'result', 'label': 'Sonuç', 'type': 'text', 'placeholder': 'ör. Sonraki ay Google ROAS 4,2'}],
   layout='cards', summaryCols=['month', 'amount', 'status'], addLabel='Kaydırma ekle',
   gate=RLG + [{'field': 'vp_rl_mode', 'in': ['rules', 'quarterly']}]),
]
REALLOC_SECTION = {'id': 'vp_realloc', 'name': 'Bütçe Yeniden Dağıtma Kuralları', 'en': 'Budget Reallocation Rules', 'icon': '⇄',
  'desc': 'Yıl içinde hedefin altında kalan kanal ya da kampanyadan bütçenin ne zaman, ne kadar ve kimin onayıyla kaydırılacağı; kanal hedefleri ve kaydırma kaydı',
  'guide': {'purpose': 'Yıllık plan bütçeyi kanallara dağıtır, ama sonuçlar ay ay değişir. Kural yoksa bütçe ya hiç kaydırılmaz ya da tek kötü haftaya bakılarak öğrenme aşamasındaki kampanyalar bozulur. Bu bölüm kaydırmayı ölçülebilir eşiklere, yeterli değerlendirme süresine ve onaya bağlar.',
            'criteria': ['Her reklam kanalının ROAS ya da dönüşüm başı maliyet hedefi belli mi?',
                         'Değerlendirme tamamlanmış ve dönüşüm gecikmesi kapanmış veriyle mi yapılıyor?',
                         'Öğrenme aşamasındaki kampanyalar kaydırmanın dışında mı?',
                         'Her kaydırma gerekçesi, onaylayanı ve sonucuyla kaydediliyor mu?'],
            'pitfalls': ['Tek kötü haftaya bakarak bütçe kesmek.',
                         'Meta\'da bütçeyi bir anda büyük oranda artırmak: önemli düzenleme sayılıp öğrenme aşaması yeniden başlayabilir.',
                         'Marka bilinirliği kampanyasını dönüşüm ROAS\'ıyla değerlendirip kesmek.',
                         'Platform raporlarındaki dönüşümleri toplayıp kanalları karşılaştırmak: aynı dönüşüm birden çok platformda sayılabilir (Plan Takibi › Dönüşüm Verisinin Esas Kaynağı).'],
            'resources': [SRC_SBLEARN, SRC_METAEDIT, SRC_METALL]}}

_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_social_ads'][0]
SECTIONS.insert(_k + 1, OTHER_SECTION)
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_geo_budget'][0]
SECTIONS.insert(_k + 1, REALLOC_SECTION)

# ---------- 2026-12-14: reklam katkısı (artış) testleri ve açılış sayfası test planı (kullanıcı isteği) ----------
# Doğrulama (2026-12-14): Google Ads Conversion Lift (12005564: en az 5.000 ABD doları ve ayda en az 1.000 gözlenen dönüşüm; kampanya
# aynı anda tek lift çalışmasında; Video / Demand Gen doğrudan, diğer türlerde hesap temsilcisi), lift türleri (14097991),
# Google Ads özel deneyler (6261395: önerilen %50, çerez bazlı bölme, aynı anda tek deney, bölme sonradan değişmez),
# Meta test ve öğren holdout (1575448755848995: ölçülen her olay için en az 100 olay), Meta Conversion Lift (Conversions API şartı,
# kampanya henüz yayında olmamalı, erişim hesap temsilcisiyle), GeoLift (facebookincubator.github.io/GeoLift: sentetik kontrol),
# Google Ads açılış sayfası deneyimi (6167130, 156066).
SRC_GLIFT = R('Google Ads — Kullanıcı bazlı Conversion Lift', 'https://support.google.com/google-ads/answer/12005564?hl=en',
              'En az 5.000 ABD doları kampanya bütçesi ve ayda en az 1.000 gözlenen dönüşüm; kampanya aynı anda tek lift çalışmasında.')
SRC_GLTYP = R('Google Ads — Lift türlerinin karşılaştırılması', 'https://support.google.com/google-ads/answer/14097991?hl=en',
              'Brand Lift, Search Lift ve Conversion Lift farkları.')
SRC_GEXP = R('Google Ads — Özel deney kurma', 'https://support.google.com/google-ads/answer/6261395?hl=en',
             'Trafik ve bütçe paylaşılır; %50 bölme önerilir; çerez bazlı bölme; aynı anda tek deney; bölme oranı sonradan değiştirilemez.')
SRC_MHOLD = R('Meta — Test ve öğren holdout testleri', 'https://www.facebook.com/business/help/1575448755848995',
              'Ölçülecek her standart ya da özel olay için en az 100 olay sağlayacak bütçe.')
SRC_MLIFT = R('Meta — Lift çalışmaları (Marketing API)', 'https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lift-studies.md/',
              'Test ve kontrol payları toplamı %100; başlangıç gelecekte olmalı; erişim sınırlı olabilir.')
SRC_GEOLIFT = R('GeoLift — Bölge bazlı artış deneyi', 'https://facebookincubator.github.io/GeoLift/docs/About',
                'Açık kaynak; test ve kontrol bölgeleri sentetik kontrolle karşılaştırılır.')
SRC_LPX = R('Google Ads — Kalite puanıyla performansı iyileştirme', 'https://support.google.com/google-ads/answer/6167130?hl=en',
            'Açılış sayfası deneyimi: arama niyetine uygunluk, reklamdaki teklif ve çağrının sayfada karşılığı, mobil uyum ve hız; dönüşüm oranı vekil ölçüt.')
SRC_ADQ = R('Google Ads — Reklam kalitesi hakkında', 'https://support.google.com/google-ads/answer/156066?hl=en',
            'Açılış sayfası deneyimi reklam kalitesini, reklam sırasını ve tıklama başına maliyeti etkiler.')

LIFTG = [{'field': 'vp_channels', 'in': ADS7}]
LIFT_TYPES = [
    O('google_lift', 'Google Ads Conversion Lift (kullanıcı bazlı)', 'Google kullanıcıları test ve kontrol grubuna böler; kontrol grubu reklamı görmez.', 'Google bütçesi ve dönüşüm hacmi yüksekse.', 'Demand Gen kampanyasının artımlı dönüşümü.',
      'Google Ads Conversion Lift yalnız şartları sağlanan kampanyada kurulur: en az 5.000 ABD doları bütçe ve ayda en az 1.000 gözlenen dönüşüm; Video ve Demand Gen kampanyalarında doğrudan, diğer kampanya türlerinde hesap temsilcisiyle. Kurulumdan önce fizibilite (güç) tahmini %90\'a ulaşmıyorsa test başlatılmaz; kampanya aynı anda yalnız bir lift çalışmasında olur.'),
    O('meta_lift', 'Meta Conversion Lift / holdout testi', 'Meta kitlenin bir bölümünü reklamdan uzak tutar ve farkı ölçer.', 'Meta bütçesi yüksek ve Conversions API kuruluysa.', 'Lead kampanyasının artımlı lead sayısı.',
      'Meta\'da Conversion Lift ya da test ve öğren holdout testi kurulur: web olayları Conversions API ile de gönderilir, kampanya test başlamadan yayına alınmaz, ölçülen her olay için en az 100 olay sağlayacak bütçe ayrılır; Ads Manager\'da gösterilen harcama alt sınırına uyulur, test erişimi yoksa hesap temsilcisine başvurulur.'),
    O('geo', 'Bölgeye göre açma-kapama deneyi', 'Bazı bölgelerde reklam kapatılır ya da artırılır; diğer bölgeler kontrol olur.', 'Birden çok bölgede satış ve bölge bazında ölçüm varsa.', 'İki ilde Meta kapalı, benzer üç il kontrol.',
      'Test ve kontrol bölgeleri geçmiş veriye göre benzer seçilir (GeoLift gibi sentetik kontrol yöntemi), test bölgelerinde kanal kapatılır ya da bütçe artırılır, sonuç CRM ya da GA4\'ün bölge kırılımıyla ölçülür (Search Console bölge vermez). Test boyunca kontrol bölgelerinde değişiklik yapılmaz.'),
    O('brand_pause', 'Marka araması kampanyasını kısa süreli durdurma', 'Marka kelimesine reklamın, organik sonuçların zaten getireceği trafiği ne kadar artırdığı.', 'Marka araması kampanyası varsa.', 'Bir ilde iki hafta marka kampanyası kapalı.',
      'Marka araması kampanyası belirli bölgede ya da sürede durdurulur ve toplam marka trafiği (ücretli + organik) ile dönüşüm karşılaştırılır; rakipler marka kelimesinde reklam veriyorsa ya da marka kampanyası rakibe karşı koruma amaçlıysa test yapılmaz.'),
    O('rt_holdout', 'Yeniden pazarlamada dışarıda tutulan grup', 'Yeniden pazarlama kitlesinin bir bölümü reklam görmez.', 'Yeniden pazarlama bütçesi büyükse.', 'Site ziyaretçilerinin %10\'u kontrol.',
      'Yeniden pazarlama kitlesinin rastgele bir bölümü reklamdan dışlanır; iki grubun dönüşüm oranı farkı yeniden pazarlamanın artımlı katkısıdır (zaten dönecek kişilere harcama ayrıca raporlanır).'),
    O('ab_platform', 'Platform içi A/B deneyleri (artış ölçmez)', 'Google Ads deneyleri ve Meta A/B testi iki ayarı karşılaştırır.', 'Teklif stratejisi, kitle ya da kreatif karşılaştırması.', 'Hedef ROAS ile dönüşüm değerini en üst düzeye çıkar karşılaştırması.',
      'Google Ads özel deneyi (önerilen %50 bölme, aramada çerez bazlı bölme, kampanyada aynı anda tek deney, bölme oranı sonradan değişmez) ya da Meta A/B testi iki ayarı karşılaştırır; reklamın toplam katkısını değil hangi ayarın daha iyi olduğunu gösterir ve raporda böyle adlandırılır.')]
F_LIFT = [
 M('vp_lift_tests', 'Artış Testi Türleri', 'Incrementality Test Types', 'multiselect',
   'Reklamın, reklam olmasa da gerçekleşecek satışlara göre ne kadar ek sonuç getirdiğini ölçen testlerden hangilerinin plana gireceğini belirler. Platform raporundaki dönüşüm, reklamı görmeden de dönüşecek kişileri içerebilir; artış testi bu farkı ölçer.',
   'Reklam bütçesi büyükse ya da marka kampanyası ve yeniden pazarlama gerçekten katkı veriyor mu sorusu varsa.', 'Yılda bir Meta holdout testi, bir bölge deneyi ve marka kampanyası durdurma testi.',
   'Reklamın artımlı katkısı şu testlerle ölçülür: {labels}.', [ROI, ANAL, PERF],
   LIFT_TYPES, gate=LIFTG,
   recommend=[{'field': 'vp_channels', 'map': {'meta_ads': ['meta_lift'], 'google_ads': ['ab_platform']}},
              {'field': 'vp_regions', 'map': {'budget_split': ['geo'], 'region_report': ['geo']}},
              {'field': 'vp_rt_audiences', 'map': {'commercial': ['rt_holdout'], 'abandon': ['rt_holdout']}}]),
 M('vp_lift_rules', 'Artış Testi Kuralları', 'Incrementality Test Rules', 'multiselect',
   'Artış testlerinin nasıl planlanacağını ve sonuçlarının nasıl kullanılacağını belirler.',
   'Artış testi seçildiyse.', 'Önce güç hesabı, ana ölçüt önceden, test süresince yapı değişmez, sonuç kanal hedeflerine yansır.',
   'Artış testleri şu kurallarla yapılır: {labels}.', [ROI, ANAL],
   [O('power', 'Önce fizibilite hesabı (önerilen)', 'Beklenen etki, gereken dönüşüm ve bütçe testten önce hesaplanır.', 'Her testte.', 'Gereken 1.200 dönüşüm, 4 hafta.',
      'Test başlamadan beklenen en küçük etki, gereken dönüşüm sayısı, süre ve bütçe hesaplanır (platformun fizibilite aracı varsa onunla); güç yetersizse test yapılmaz, nedeni raporda yazılır.'),
    O('metric', 'Ana ölçüt önceden yazılır (önerilen)', 'Artımlı dönüşüm, artımlı değer, artımlı dönüşüm başı maliyet (iCPA) ya da artımlı ROAS (iROAS).', 'Her testte.', 'Ana ölçüt iROAS.',
      'Her testin tek ana ölçütü (artımlı dönüşüm, artımlı değer, iCPA ya da iROAS) ve karar eşiği test başlamadan yazılır; sonuç geldikten sonra ölçüt değiştirilmez.'),
    O('one_at_time', 'Aynı kanalda aynı anda tek test (önerilen)', 'Testler birbirini etkilemesin.', 'Birden çok test planlanıyorsa.', 'Meta testi bitmeden Meta deneyi başlamaz.',
      'Aynı kanalda ve aynı kampanyada aynı anda yalnız bir test (lift, deney ya da bölge testi) yürütülür; testler takvimde sıralanır.'),
    O('freeze', 'Test süresince yapı ve bütçe değişmez (önerilen)', 'Test kampanyasında bütçe kaydırma, kreatif ve kitle değişikliği yapılmaz.', 'Bütçe kaydırma kuralları varsa.', 'Test ayında Meta bütçesi sabit.',
      'Test süresince test kampanyalarında bütçe kaydırma, teklif, kitle ve kreatif değişikliği yapılmaz; Bütçe Yeniden Dağıtma Kuralları bu kampanyalara uygulanmaz.'),
    O('apply', 'Sonuç kanal hedeflerine ve bütçeye yansır', 'Artımlı ROAS / iCPA, kanal hedeflerinin ve kaydırmanın dayanağı olur.', 'Test sonucu anlamlıysa.', 'Marka kampanyasının iROAS\'ı 0,8 → bütçe azaltıldı.',
      'Anlamlı test sonucu platform raporundaki değerin yerine ya da yanında kullanılır: artımlı ROAS ve iCPA Kanal Hedefleri\'ne ve bütçe kaydırma önerisine yansıtılır, karar Artış Testi Planı\'nda yazılır.'),
    O('yearly', 'Ana kanallarda yılda en az bir test', 'Her büyük kanalın katkısı yılda bir kez sınanır.', 'Birden çok büyük kanal varsa.', 'Google ve Meta için yılda birer test.',
      'Bütçesi en büyük iki reklam kanalında yılda en az bir artış testi planlanır; test yapılamıyorsa (bütçe, dönüşüm hacmi) nedeni yazılır.')],
   gate=LIFTG + [{'field': 'vp_lift_tests', 'in': [o['value'] for o in LIFT_TYPES]}],
   recommend=[{'field': 'vp_lift_tests', 'map': {o['value']: ['power', 'metric', 'one_at_time', 'freeze'] for o in LIFT_TYPES}}]),
 M('vp_lift_plan', 'Artış Testi Planı', 'Incrementality Test Plan', 'records',
   'Yıl içinde yapılacak artış testleri ve sonuçları. Claude\'un reklam planındaki “artisTestleri” içe aktarılınca dolar; test bitince sonuç ve kararı yazın.',
   'Artış testi seçildiyse.', 'Meta holdout — Meta Ads lead kampanyası — mart — 4 hafta — kontrol %10 — iCPA — sonuç: +%18 artımlı lead — bütçe korunur.',
   'Artış testi planı: {rows}.', [ROI, ANAL],
   columns=[{'id': 'name', 'label': 'Test', 'type': 'text', 'placeholder': 'ör. Meta lead kampanyası holdout'},
            {'id': 'type', 'label': 'Tür', 'type': 'select', 'options': [{'value': o['value'], 'label': o['label']} for o in LIFT_TYPES]},
            {'id': 'scope', 'label': 'Kanal / kampanya', 'type': 'text', 'placeholder': 'ör. Meta Ads — Lead'},
            {'id': 'hypothesis', 'label': 'Hipotez', 'type': 'text', 'placeholder': 'ör. Kampanya, kontrole göre en az %10 ek lead getirir'},
            {'id': 'metric', 'label': 'Ana ölçüt', 'type': 'select', 'options': [{'value': 'conv', 'label': 'Artımlı dönüşüm'}, {'value': 'value', 'label': 'Artımlı değer'},
                                                                                   {'value': 'icpa', 'label': 'Artımlı dönüşüm başı maliyet (iCPA)'}, {'value': 'iroas', 'label': 'Artımlı ROAS (iROAS)'}]},
            {'id': 'month', 'label': 'Başlangıç ayı', 'type': 'text', 'placeholder': 'YYYY-AA'},
            {'id': 'weeks', 'label': 'Süre', 'type': 'number', 'unit': 'hafta', 'min': 1, 'max': 26, 'decimals': 0},
            {'id': 'holdout', 'label': 'Kontrol payı', 'type': 'number', 'unit': '%', 'min': 1, 'max': 90, 'decimals': 0},
            {'id': 'budget', 'label': 'Test bütçesi', 'type': 'number', 'min': 0, 'decimals': 0},
            {'id': 'result', 'label': 'Sonuç', 'type': 'text', 'placeholder': 'ör. +%18 artımlı lead, iCPA 420'},
            {'id': 'decision', 'label': 'Karar', 'type': 'select', 'options': [{'value': 'planned', 'label': 'Planlandı'}, {'value': 'running', 'label': 'Sürüyor'},
                                                                                  {'value': 'scale', 'label': 'Bütçe artırılır'}, {'value': 'keep', 'label': 'Bütçe korunur'},
                                                                                  {'value': 'cut', 'label': 'Bütçe azaltılır'}, {'value': 'inconclusive', 'label': 'Sonuçsuz'}]}],
   layout='cards', summaryCols=['type', 'month', 'decision'], addLabel='Test ekle',
   gate=LIFTG + [{'field': 'vp_lift_tests', 'in': [o['value'] for o in LIFT_TYPES]}]),
]
LIFT_SECTION = {'id': 'vp_lift', 'name': 'Reklam Katkısı (Artış) Testleri', 'en': 'Incrementality Tests', 'icon': '⊿',
  'desc': 'Reklamın, reklam olmasa da gerçekleşecek satışlara göre ne kadar ek sonuç getirdiğini ölçen testler: Google ve Meta lift, bölge deneyi, marka kampanyası durdurma, yeniden pazarlama kontrol grubu; plan ve sonuçlar',
  'guide': {'purpose': 'Platform raporları reklamı gören ve sonra dönüşen herkesi reklama yazar; bunların bir kısmı reklam olmasa da dönüşecekti (özellikle marka araması ve yeniden pazarlama). Artış testi kontrol grubuyla reklamın gerçek ek katkısını ölçer; bütçe kararları bu sonuçla daha sağlam olur.',
            'criteria': ['Test, şartlarını (bütçe, dönüşüm hacmi, Conversions API) sağlayan kampanyada mı?',
                         'Ana ölçüt ve karar eşiği test başlamadan yazıldı mı?',
                         'Test süresince test kampanyasında değişiklik yapılmıyor mu?',
                         'Sonuç kanal hedeflerine ve bütçeye yansıtılıyor mu?'],
            'pitfalls': ['Platform içi A/B deneyini artış testi sanmak: iki ayarı karşılaştırır, reklamın toplam katkısını ölçmez.',
                         'Gücü yetersiz testten “etki yok” sonucu çıkarmak.',
                         'Test sürerken bütçe kaydırmak ya da kreatif değiştirmek.',
                         'Rakipler marka kelimesinde reklam verirken marka kampanyasını durdurup trafiği rakibe bırakmak.'],
            'resources': [SRC_GLIFT, SRC_GLTYP, SRC_GEXP, SRC_MHOLD, SRC_MLIFT, SRC_GEOLIFT]}}

LPG = [{'field': 'vp_channels', 'in': ADS7}]
F_LP = [
 M('vp_lp_rules', 'Açılış Sayfası Kuralları', 'Landing Page Rules', 'multiselect',
   'Reklam trafiğinin gittiği sayfaların uyacağı kuralları belirler. Google, açılış sayfası deneyimini reklam kalitesinin bir parçası sayar; bu da reklam sırasını ve tıklama başına maliyeti etkiler.',
   'Reklam kanalı seçiliyse.', 'Her reklam grubu ilgili hizmet sayfasına gider, sayfada reklamdaki teklif var, form 4 alan, mobilde hızlı.',
   'Açılış sayfaları şu kurallara uyar: {labels}.', [P + 'digital_demand_generation/web-pazarlama-muduru', SEM, MEAS],
   [O('match', 'Reklamla aynı vaat ve çağrı (önerilen)', 'Reklamdaki teklif, fiyat ve harekete geçirici mesaj sayfada karşılığını bulur.', 'Her açılış sayfasında.', 'Reklamda “ücretsiz keşif” → sayfanın başında ücretsiz keşif formu.',
      'Reklamdaki teklif, fiyat ve harekete geçirici mesaj açılış sayfasının ilk ekranında karşılık bulur; sayfa arama niyetine ve reklam grubunun konusuna uygundur (aranan kelimenin sayfada birebir geçmesi gerekmez).'),
    O('dedicated', 'Reklam grubu başına uygun sayfa (önerilen)', 'Trafik ana sayfaya değil konunun sayfasına gider.', 'Birden çok hizmet ya da ürün varsa.', 'Her hizmetin reklam grubu kendi sayfasına.',
      'Her kampanya ya da reklam grubu konusunun sayfasına yönlenir; uygun sayfa yoksa Fırsat Havuzu\'nda yeni sayfa görevi (tür: reklam açılış sayfası) açılır.'),
    O('speed', 'Mobil uyum ve hız (önerilen)', 'Sayfa mobilde hızlı açılır ve kullanılır.', 'Her açılış sayfasında.', 'Mobilde ilk ekran 2,5 sn içinde.',
      'Açılış sayfaları mobilde Core Web Vitals “iyi” eşiklerini karşılar (Kararlar › Performans hedefleri); reklam trafiği yavaş sayfaya yönlendirilmez.'),
    O('form', 'Kısa form', 'Yalnız gerekli alanlar.', 'Lead ya da teklif hedefi varsa.', 'Ad, telefon, hizmet — 3 alan.',
      'Formda yalnız satış için gerekli alanlar bulunur; isteğe bağlı alanlar işaretlenir, ek alanın tamamlanma oranına etkisi test edilir.'),
    O('trust', 'Güven öğeleri', 'Referans, sertifika, yorum ve iletişim bilgisi.', 'Karar aşamasındaki trafik.', 'Form yanında üç referans logosu.',
      'Açılış sayfasında yalnız kullanım izni olan referanslar, geçerli sertifikalar ve kaynaklı metrikler (Ortak Bilgiler) gösterilir; iletişim bilgisi görünür.'),
    O('tracking', 'Ölçüm ve tıklama kimliği', 'Dönüşüm olayı ve kaynak bilgisi sayfadan doğru çıkar.', 'Her açılış sayfasında.', 'Form gizli alanında UTM ve gclid.',
      'Sayfada dönüşüm olayları test edilir; UTM ve tıklama kimlikleri gizli form alanlarıyla CRM\'e yazılır (Plan Takibi › İlişkilendirme Kuralları).'),
    O('noindex', 'Yalnız reklam için yapılan sayfalar dizine kapalı', 'Kampanya sayfaları organik aramada yinelenen içerik oluşturmaz.', 'Ayrı kampanya sayfası varsa.', 'Kampanya varyantı noindex.',
      'Yalnız reklam için yapılan sayfalar ve test varyantları dizine kapatılır (Kararlar › Dizine Kapatılacak Sayfa Türleri › reklam açılış ve kampanya sayfaları); organik sıralaması olan sayfa reklamda da kullanılıyorsa dizinde kalır.')],
   gate=LPG,
   recommend=[{'field': 'vp_channels', 'map': {'google_ads': ['match', 'dedicated', 'speed', 'tracking'], 'meta_ads': ['match', 'speed', 'tracking']}}]),
 M('vp_lp_pages', 'Açılış Sayfaları', 'Landing Pages', 'records',
   'Reklam trafiğinin gittiği sayfalar, mevcut ve hedef dönüşüm oranı. Claude\'un reklam planındaki “acilisSayfalari” içe aktarılınca dolar.',
   'Reklam kanalı seçiliyse.', '/hizmet-a/ — Google Arama — dönüşüm %2,1 → hedef %3 — güncellenecek.',
   'Açılış sayfaları: {rows}.', [P + 'digital_demand_generation/web-pazarlama-muduru', ANAL],
   columns=[{'id': 'url', 'label': 'Sayfa', 'type': 'text', 'placeholder': 'ör. /hizmet-a/'},
            {'id': 'campaign', 'label': 'Kanal / kampanya', 'type': 'text', 'placeholder': 'ör. Google Ads — Hizmet A araması'},
            {'id': 'cr', 'label': 'Mevcut dönüşüm oranı', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100, 'decimals': 2},
            {'id': 'cr_t', 'label': 'Hedef dönüşüm oranı', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100, 'decimals': 2},
            {'id': 'fields', 'label': 'Form alanı', 'type': 'number', 'unit': 'adet', 'min': 0, 'max': 40, 'decimals': 0},
            {'id': 'status', 'label': 'Durum', 'type': 'select', 'options': [{'value': 'ok', 'label': 'Uygun'}, {'value': 'update', 'label': 'Güncellenecek'}, {'value': 'new', 'label': 'Yeni sayfa gerekli'}]},
            {'id': 'note', 'label': 'Not', 'type': 'text', 'placeholder': 'ör. Reklamdaki fiyat sayfada yok'}],
   layout='cards', summaryCols=['cr', 'cr_t', 'status'], addLabel='Sayfa ekle', gate=LPG),
 M('vp_lp_method', 'Açılış Sayfası Test Yöntemi', 'Landing Page Test Method', 'select',
   'Açılış sayfası varyantlarının nasıl karşılaştırılacağını belirler.',
   'Açılış sayfası testi yapılacaksa.', 'Yeni sayfa ayrı adreste, Google Ads deneyiyle trafik %50 bölünür.',
   'Açılış sayfası testleri şu yöntemle yapılır: {label}.', [ANAL, SEM],
   [O('ad_split', 'Ayrı adresli varyant + reklam platformunun deneyi (önerilen)', 'Trafik Google Ads deneyi ya da Meta A/B testiyle bölünür; sitede ek araç gerekmez.', 'Reklam trafiği yeterliyse.', 'Hedef URL deneyi.',
      'Varyant ayrı adreste yayımlanır (dizine kapalı) ve trafik reklam platformunun deneyiyle bölünür (Google Ads özel deneyinde son URL değişikliği, Meta\'da A/B testi); sonuç platformun deney raporu ve Plan Takibi\'nin esas dönüşüm kaynağıyla değerlendirilir.'),
    O('site_tool', 'Sitede A/B test aracı', 'Özellik bayrağı ya da test aracıyla aynı adreste varyant.', 'Organik ve reklam trafiği birlikte test edilecekse.', 'Başlık varyantı özellik bayrağıyla.',
      'Varyantlar sitede A/B test aracıyla ya da özellik bayrağıyla (Kararlar › Özellik Bayrağı Aracı) aynı adreste gösterilir; atama ziyaretçi başına sabittir, test aracı çerez onayına bağlı çalışır.'),
    O('before_after', 'Önce / sonra karşılaştırma (yalnız trafik azsa)', 'Değişiklikten önceki ve sonraki dönem karşılaştırılır.', 'Trafik A/B testine yetmiyorsa.', 'Değişiklik öncesi 4 hafta / sonrası 4 hafta.',
      'Trafik A/B testine yetmiyorsa değişiklik öncesi ve sonrası eşit süreli dönemler karşılaştırılır; mevsimsellik, kampanya ve bütçe farkları raporda yazılır ve sonuç “kesin değil” olarak işaretlenir.')],
   gate=LPG),
 M('vp_lp_test_rules', 'Açılış Sayfası Test Kuralları', 'Landing Page Test Rules', 'multiselect',
   'Açılış sayfası testlerinin istatistik ve süreç kurallarını belirler.',
   'Açılış sayfası testi yapılacaksa.', 'Örneklem önceden, en az iki tam hafta, tek değişiklik, erken bitirme yok.',
   'Açılış sayfası testleri şu kurallarla yapılır: {labels}.', [ANAL],
   [O('sample', 'Örneklem önceden hesaplanır (önerilen)', 'Gereken ziyaret ve dönüşüm sayısı testten önce.', 'Her testte.', 'Dönüşüm %2 → %2,5 için varyant başına gereken ziyaret.',
      'Test başlamadan mevcut dönüşüm oranı, beklenen en küçük iyileşme, %95 güven ve %80 güçle varyant başına gereken ziyaret hesaplanır; trafik bu sayıya makul sürede ulaşmıyorsa test yapılmaz.'),
    O('duration', 'En az iki tam hafta (önerilen)', 'Hafta içi ve hafta sonu davranışı ikisinde de yer alır.', 'Her testte.', 'Pazartesi başlar, iki hafta sonra pazar biter.',
      'Test en az iki tam hafta ve tam haftalar hâlinde sürer; kampanya dönemi, tatil ve bütçe değişikliği olan haftalar raporda belirtilir.'),
    O('one_change', 'Varyantta tek değişiklik', 'Sonucun nedeni anlaşılsın.', 'Küçük iyileştirmelerde.', 'Yalnız başlık.',
      'Bir varyantta tek değişiklik (başlık, form, teklif, görsel ya da düzen) test edilir; birden çok değişiklik birlikte test edilecekse sonuç tek tek değişikliklere atfedilmez.'),
    O('no_peek', 'Erken bitirme yok (önerilen)', 'Sonuç iyi görünse de hesaplanan süre dolmadan karar verilmez.', 'Her testte.', 'Üçüncü gün “kazandı” denmez.',
      'Test, hesaplanan örnekleme ya da süreye ulaşmadan bitirilmez; ara sonuçlara bakılarak karar verilmez.'),
    O('srm', 'Trafik dağılımı kontrolü', 'Varyantlara düşen trafik planlanan orana uyuyor mu.', 'Her testte.', '%50 / %50 yerine %58 / %42 → test geçersiz.',
      'Varyantlara düşen ziyaret planlanan orandan belirgin saparsa (örneklem oranı uyumsuzluğu) test geçersiz sayılır ve nedeni (yönlendirme, bot, ölçüm) bulunur.'),
    O('log', 'Sonuç kaydı (önerilen)', 'Kazanan, kaybeden ve sonuçsuz testler kaydedilir.', 'Her testte.', 'Test planında sonuç ve karar.',
      'Her testin hipotezi, sonucu ve kararı Açılış Sayfası Test Planı\'na yazılır; kazanan varyant uygulanır, sonuçsuz testler de kaydedilir.')],
   gate=LPG,
   recommend=[{'field': 'vp_lp_method', 'map': {'ad_split': ['sample', 'duration', 'no_peek', 'log'], 'site_tool': ['sample', 'duration', 'no_peek', 'srm', 'log'], 'before_after': ['duration', 'one_change', 'log']}}]),
 M('vp_lp_tests', 'Açılış Sayfası Test Planı', 'Landing Page Test Plan', 'records',
   'Yıl içinde yapılacak açılış sayfası testleri ve sonuçları. Claude\'un reklam planındaki “sayfaTestleri” içe aktarılınca dolar; test bitince sonuç ve kararı yazın.',
   'Açılış sayfası testi yapılacaksa.', '/hizmet-a/ — form 6 → 3 alan — ana ölçüt form gönderimi — nisan — 3 hafta — kazandı, uygulandı.',
   'Açılış sayfası test planı: {rows}.', [ANAL, P + 'digital_demand_generation/web-pazarlama-muduru'],
   columns=[{'id': 'page', 'label': 'Sayfa', 'type': 'text', 'placeholder': 'ör. /hizmet-a/'},
            {'id': 'hypothesis', 'label': 'Hipotez', 'type': 'text', 'placeholder': 'ör. Kısa form tamamlanma oranını artırır'},
            {'id': 'change', 'label': 'Değişiklik', 'type': 'text', 'placeholder': 'ör. Form 6 alandan 3 alana'},
            {'id': 'metric', 'label': 'Ana ölçüt', 'type': 'text', 'placeholder': 'ör. Form gönderim oranı'},
            {'id': 'month', 'label': 'Başlangıç ayı', 'type': 'text', 'placeholder': 'YYYY-AA'},
            {'id': 'weeks', 'label': 'Süre', 'type': 'number', 'unit': 'hafta', 'min': 1, 'max': 26, 'decimals': 0},
            {'id': 'sample', 'label': 'Varyant başına gereken ziyaret', 'type': 'number', 'unit': 'adet', 'min': 0, 'decimals': 0},
            {'id': 'result', 'label': 'Sonuç', 'type': 'text', 'placeholder': 'ör. %2,1 → %2,9'},
            {'id': 'decision', 'label': 'Karar', 'type': 'select', 'options': [{'value': 'planned', 'label': 'Planlandı'}, {'value': 'running', 'label': 'Sürüyor'},
                                                                                  {'value': 'win', 'label': 'Kazandı — uygulanır'}, {'value': 'lose', 'label': 'Kaybetti'},
                                                                                  {'value': 'inconclusive', 'label': 'Sonuçsuz'}]}],
   layout='cards', summaryCols=['page', 'month', 'decision'], addLabel='Test ekle', gate=LPG),
]
LP_SECTION = {'id': 'vp_lp', 'name': 'Açılış Sayfaları ve Test Planı', 'en': 'Landing Pages & Test Plan', 'icon': '▤',
  'desc': 'Reklam trafiğinin gittiği sayfaların kuralları, mevcut ve hedef dönüşüm oranları, test yöntemi, istatistik kuralları ve yıllık test planı',
  'guide': {'purpose': 'Reklam bütçesinin sonucu yalnız kampanyaya değil, tıklamanın indiği sayfaya da bağlıdır. Dönüşüm oranındaki küçük bir artış aynı bütçeyle daha fazla sonuç demektir; Google açılış sayfası deneyimini reklam kalitesinde de değerlendirir.',
            'criteria': ['Her reklam grubu konusunun sayfasına mı gidiyor?',
                         'Reklamdaki teklif ve çağrı sayfanın ilk ekranında var mı?',
                         'Test öncesi gereken ziyaret ve süre hesaplandı mı?',
                         'Test sonuçları ve kararları kaydediliyor mu?'],
            'pitfalls': ['Tüm reklam trafiğini ana sayfaya göndermek.',
                         'İyi görünen sonucu birkaç gün sonra “kazandı” sayıp testi bitirmek.',
                         'Bir varyantta başlığı, formu ve görseli birlikte değiştirip sonucu tek değişikliğe atfetmek.',
                         'Test varyantlarını dizinde bırakıp yinelenen içerik oluşturmak.'],
            'resources': [SRC_LPX, SRC_ADQ, SRC_GEXP]}}

_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_realloc'][0]
SECTIONS[_k + 1:_k + 1] = [LIFT_SECTION, LP_SECTION]

# ---------- 2026-12-14: müşteri yaşam boyu değeri ve lead karşılama kapasitesi (kullanıcı isteği) ----------
# Doğrulama (2026-12-14): Google Ads müşteri yaşam döngüsü hedefleri (12080169: yeni müşteri değeri — ek değer + ilk satın alma ≈ yeni
# müşterinin yaşam boyu getirisi; yalnız değere göre teklif ve satın alma hedefiyle; lead hedefinde “yalnız yeni müşteri” modu),
# dönüşüm değeri kuralları (10520348), reklam zamanlaması (6372656: hesap saat dilimi, kampanya başına günde en çok 6 zaman aralığı).
SRC_CLG = R('Google Ads — Müşteri yaşam döngüsü hedefleri', 'https://support.google.com/google-ads/answer/12080169?hl=en',
            'Yeni müşteri değeri: eklenen değer + tipik ilk satın alma ≈ yeni müşterinin yaşam boyu getirisi; değere göre teklif ve satın alma hedefi gerekir.')
SRC_CVR = R('Google Ads — Dönüşüm değeri kuralları', 'https://support.google.com/google-ads/answer/10520348?hl=en',
            'Değer konum, cihaz ve kitleye göre açık artırma anında ayarlanır; hedef ROAS ve dönüşüm değerini en üst düzeye çıkar bunu kullanır.')
SRC_SCHED = R('Google Ads — Reklam zamanlaması', 'https://support.google.com/google-ads/answer/6372656?hl=en',
              'Reklamlar yalnız seçilen gün ve saatlerde gösterilir; hesap saat dilimi; kampanya başına günde en çok 6 zaman aralığı.')

_v = _F(F_SCOPE, 'vp_values')
_ix = [k for k, c in enumerate(_v['cols']) if c['id'] == 'margin'][0]
_v['cols'][_ix:_ix] = [
    {'id': 'freq', 'label': 'Yılda satın alma sayısı', 'type': 'number', 'min': 0, 'max': 365, 'decimals': 1},
    {'id': 'life', 'label': 'Müşteri olarak kalma süresi', 'type': 'number', 'unit': 'yıl', 'min': 0, 'max': 50, 'decimals': 1}]
_v['mxNote'] = (_v['mxNote'] + ' Yılda satın alma sayısı ilk satışı da içerir (tek satış = 1). Müşteri olarak kalma süresi bilinmiyorsa yıllık elde tutma oranından tahmin edilir: 1 ÷ (1 − oran); %60 elde tutma ≈ 2,5 yıl. '
               'Bu iki sütun yalnız Değerin Esası “ilk yıl” ya da “yaşam boyu” iken kullanılır.')
LEADG = [{'field': 'vp_goals', 'in': ['lead', 'quote', 'booking', 'signup']}]
_k = [k for k, f in enumerate(F_SCOPE) if f['id'] == 'vp_values'][0]
F_SCOPE[_k + 1:_k + 1] = [
 M('vp_value_basis', 'Değerin Esası', 'Value Basis', 'select',
   'Dönüşüm değerinin yalnız ilk satışa mı, ilk yılın satışlarına mı, müşterinin bütün ilişkisine mi dayanacağını belirler. Tekrar satış, abonelik ya da sözleşme yenilemesi varsa ilk satış değeri müşterinin gerçek değerini düşük gösterir; reklam hedefleri gereğinden sıkı çıkar.',
   'Müşteriler tekrar satın alıyor ya da sözleşme yeniliyorsa.', 'Ortalama sipariş 1.500, yılda 3 sipariş, müşteri 2 yıl kalıyor: ilk satış 1.500 · ilk yıl 4.500 · yaşam boyu 9.000.',
   'Dönüşüm değerinin esası: {label}.', [ROI, ANAL],
   [O('first', 'İlk satış', 'Yalnız ilk satış tutarı.', 'Tek seferlik satış ya da tekrar satış verisi yoksa.', 'Tek seferlik proje.',
      'Değer ve başa baş ROAS yalnız ilk satış tutarıyla hesaplanır.'),
    O('year1', 'İlk yılın değeri (önerilen, tekrar satış varsa)', 'İlk 12 ayın satışları: tutar × yılda satın alma sayısı.', 'Tekrar satış var ama uzun vadeli veri güvenilir değilse.', 'Yılda 3 sipariş → ilk yıl 4.500.',
      'Değer ilk 12 ayın satışlarıyla hesaplanır (tutar × yılda satın alma sayısı; kalma süresi 1 yıldan kısaysa onunla oranlanır). Başa baş ROAS reklam panellerine ilk satış değeri gönderildiği varsayımıyla bu değere göre düşürülür; varsayım raporda yazılır.'),
    O('ltv', 'Yaşam boyu değer', 'Tutar × yılda satın alma sayısı × müşteri olarak kalma süresi.', 'Abonelik, sözleşme yenilemesi ve güvenilir elde tutma verisi varsa.', 'Yaşam boyu 9.000.',
      'Değer yaşam boyu değerle hesaplanır (tutar × yılda satın alma sayısı × kalma süresi). Başa baş ROAS ilk satış değeri gönderildiği varsayımıyla buna göre düşürülür; geri dönüş süresi uzadığı için nakit akışı ve elde tutma verisinin güncelliği raporda ayrıca belirtilir.')],
   recommend=[{'field': 'modules_extra', 'map': {'subscription': ['year1'], 'ecommerce': ['year1']}},
              {'field': 'business_model', 'map': {'b2b': ['year1']}}]),
 M('vp_lead_cap', 'Lead Karşılama Kapasitesi', 'Lead Handling Capacity', 'matrix',
   'Satış ekibinin ayda kaç lead, teklif ya da randevu talebini karşılayabileceğini ve ilk dönüş süresi hedefini belirler. Plan bu kapasiteyi aşan hedef koymaz; kapasite aşılırsa aşağıdaki kurallar uygulanır.',
   'Lead, teklif ya da randevu hedefi varsa.', 'Lead: ayda 200, ilk dönüş 4 saat · teklif: ayda 40, ilk dönüş 1 iş günü (24 saat).',
   'Lead karşılama kapasitesi: {rows}. Aylık lead hedefi bu kapasiteyi aşmaz.', [ROI, 'poz:satis:08.01/gelir-operasyonlari/lead-yonlendirme-uzmani'],
   rows=[g for g in GOALS if g['id'] in ('lead', 'quote', 'booking', 'signup')], rowsFrom='vp_goals', rowHead='İş hedefi',
   cols=[{'id': 'cap', 'label': 'Aylık karşılanabilecek', 'type': 'number', 'unit': 'adet', 'min': 0, 'decimals': 0},
         {'id': 'sla', 'label': 'İlk dönüş süresi hedefi', 'type': 'number', 'unit': 'saat', 'min': 0, 'max': 720, 'decimals': 0}],
   mxNote='Kapasite satış ekibinin gerçekten arayıp dönüş yapabileceği sayıdır (kişi sayısı × kişi başı aylık görüşme). İlk dönüş süresi çalışma saatleri içinde sayılır.',
   gate=GATE + LEADG),
 M('vp_lead_overflow', 'Kapasite Aşılırsa', 'When Capacity Is Exceeded', 'multiselect',
   'Gelen lead sayısı kapasiteye yaklaşınca ya da aşınca ne yapılacağını belirler.',
   'Lead karşılama kapasitesi girildiyse.', 'Lead kampanyalarının bütçesi düşürülür, A öncelikli lead\'ler önce aranır, reklamlar çalışma saatlerinde gösterilir.',
   'Lead kapasitesi aşılınca: {labels}.', [ROI, PAID, SEM],
   [O('throttle', 'Lead kampanyalarında bütçeyi düşürme (önerilen)', 'Kapasite dolarken lead kampanyalarının bütçesi azaltılır; marka ve bilinirlik kampanyalarına dokunulmaz.', 'Kapasite sık aşılıyorsa.', 'İki hafta üst üste kapasitenin üstünde → bütçe −%20.',
      'Aylık lead hedefi kapasiteyle sınırlıdır; gelen lead sayısı iki hafta üst üste kapasitenin üstündeyse lead kampanyalarının bütçesi düşürülür (Bütçe Yeniden Dağıtma Kuralları\'nın onayıyla), marka ve bilinirlik kampanyaları bu kesintinin dışındadır.'),
    O('prioritize', 'Lead\'leri önceliğe göre sıralama (önerilen)', 'Önce en uygun lead\'ler aranır.', 'Lead puanlaması varsa.', 'A öncelikli lead 1 saat, C öncelikli 2 iş günü.',
      'Lead\'ler 10. Satış İstihbaratı\'ndaki öncelik puanına ya da CRM lead puanlamasına göre sıralanır; ilk dönüş süresi hedefi önce yüksek öncelikliler için tutulur.'),
    O('schedule', 'Reklamları çalışma saatlerinde gösterme', 'Kimsenin dönemeyeceği saatlerde lead toplanmaz.', 'Telefon ya da hızlı dönüş önemliyse.', 'Hafta içi 09:00–18:00.',
      'Lead kampanyalarının reklamları Ortak Bilgiler › Çalışma Saatleri\'ne göre zamanlanır (Google Ads reklam zamanlaması hesap saat dilimine göredir ve kampanya başına günde en çok 6 zaman aralığı alır); telefon araması reklamları yalnız açık saatlerde gösterilir.'),
    O('qualify', 'Formda nitelendirme sorusu', 'Hizmet bölgesi, bütçe ya da zamanlama sorusu düşük nitelikli lead\'i azaltır.', 'Lead çok ama satışa dönüş düşükse.', '“Ne zaman başlamayı düşünüyorsunuz?” sorusu.',
      'Lead formuna bir ya da iki nitelendirme sorusu eklenir (hizmet bölgesi, bütçe aralığı, zamanlama); etkisi Açılış Sayfası Test Planı\'nda test edilir.'),
    O('auto_reply', 'Otomatik ilk yanıt', 'Lead\'e hemen otomatik e-posta ya da mesaj; ardından ekip döner.', 'İlk dönüş süresi uzun olabiliyorsa.', 'Form sonrası “en geç 4 saat içinde arıyoruz” e-postası.',
      'Her lead\'e form gönderiminden hemen sonra otomatik ilk yanıt gider (yalnız izin verilen kanaldan); yanıtta ekibin döneceği süre yazılır ve ilk gerçek dönüş süresi CRM\'de ölçülür.'),
    O('quality_value', 'Nitelikli lead\'e göre değer', 'Reklam platformlarına yalnız nitelikli lead ya da satış değeri bildirilir.', 'Lead çok, kalite düşükse.', 'CRM\'de nitelikli işaretlenen lead çevrimdışı dönüşüm olarak gönderilir.',
      'Reklam platformlarının optimizasyonu ham form yerine nitelikli lead ve satış üzerinden yapılır: CRM\'deki nitelikli lead ve satışlar çevrimdışı dönüşüm olarak gönderilir, lead dönüşümünün değeri niteliğe göre ayarlanır.')],
   gate=GATE + LEADG,
   recommend=[{'field': 'vp_goals', 'map': {'lead': ['throttle', 'prioritize'], 'quote': ['throttle', 'prioritize'], 'booking': ['schedule']}}]),
]
_sc = [x for x in SECTIONS if x['id'] == 'vp_scope'][0]
_sc['guide']['resources'] = _sc['guide'].get('resources', []) + [SRC_CLG, SRC_CVR, SRC_SCHED]
_sc['guide']['criteria'] = _sc['guide']['criteria'] + ['Tekrar satış varsa dönüşüm değeri ilk satışla mı, ilk yılla mı, yaşam boyu değerle mi hesaplanıyor?',
                                                       'Aylık lead hedefi satış ekibinin karşılayabileceği sayıyı aşıyor mu?']

# ---------- 2026-12-14: bütçe kesintisi önceliği ve plan onayı / değişiklik kaydı (kullanıcı isteği) ----------
CUT_ITEMS = [{'value': 'brand', 'label': 'Marka araması (koruma)'}, {'value': 'search_top', 'label': 'En kârlı arama kampanyaları'},
             {'value': 'retarget', 'label': 'Yeniden pazarlama'}, {'value': 'perf_other', 'label': 'Diğer lead / satış kampanyaları'},
             {'value': 'prospecting', 'label': 'Yeni kitleye sosyal reklam'}, {'value': 'marketplace', 'label': 'Pazar yeri reklamları'},
             {'value': 'other_ch', 'label': 'Microsoft ve diğer reklam kanalları'}, {'value': 'awareness', 'label': 'Marka bilinirliği'},
             {'value': 'tests', 'label': 'Artış testleri ve yeni denemeler'}]
F_REALLOC += [
 M('vp_cut_mode', 'Bütçe Kesilirse', 'If the Budget Is Cut', 'select',
   'Yıl içinde reklam bütçesi azaltılırsa kesintinin nasıl dağıtılacağını belirler. Kesinti anında karar vermek yerine sıra önceden yazılır; böylece en kârlı ve en savunmasız kampanyalar korunur.',
   'Reklam bütçesi yıl içinde değişebilecekse.', 'Önce denemeler ve bilinirlik, en son marka araması kesilir.',
   'Reklam bütçesi kesilirse: {label}.', [ROI, PLAN],
   [O('priority', 'Öncelik sırasına göre (önerilen)', 'Kesinti, öncelik sırasının en altından başlar; üstteki kalemler en son kesilir.', 'Kampanyaların değeri farklıysa.', '−%20: denemeler ve bilinirlik durur; −%40: yeni kitle sosyal de azalır.',
      'Kesinti Kesinti Öncelik Sırası\'nın en altındaki kalemden başlar; bir kalem en düşük bütçesine inmeden ya da durmadan üstteki kaleme geçilmez. Reklam planı %20 ve %40 kesinti için hangi kalemlerin azaltılacağını ya da duracağını önceden tablo olarak yazar.'),
    O('proportional', 'Bütün kanallarda orantılı', 'Her kanal aynı oranda azalır.', 'Kanalların değeri birbirine yakınsa.', 'Her kanal −%20.',
      'Kesinti bütün kanallara bütçe paylarıyla orantılı dağıtılır; en düşük çalışma bütçesinin altına inen kanal durdurulur ve payı diğerlerine bölünür.'),
    O('performance', 'Son sonuçlara göre', 'Son üç ayda hedefin en çok altında kalandan başlanır.', 'Güvenilir kanal sonuçları varsa.', 'ROAS\'ı en düşük kanal önce azalır.',
      'Kesinti son üç ayın sonuçlarına göre (artış testi sonucu varsa artımlı ROAS / iCPA, yoksa esas dönüşüm kaynağındaki ROAS / dönüşüm başı maliyet) hedefin en çok altında kalan kanaldan başlar; marka araması ve bilinirlik ayrı değerlendirilir.')],
   gate=RLG),
 M('vp_cut_order', 'Kesinti Öncelik Sırası', 'Budget Cut Priority', 'records',
   'Bütçe kesilirse en son kesilecek kalem 1. sırada olacak biçimde öncelik sırası ve kalem başına en düşük aylık bütçe. “Önerilen sırayı doldur” düğmesi plandaki kanallara göre başlangıç sırası yazar; işletmeye göre değiştirin.',
   'Öncelik sırasına göre kesinti seçildiyse.', '1 Marka araması — en az 2.000 · 2 En kârlı arama · … · 9 Artış testleri ve yeni denemeler.',
   'Kesinti öncelik sırası (1 = en son kesilir): {rows}.', [ROI, PLAN],
   columns=[{'id': 'rank', 'label': 'Sıra', 'type': 'number', 'min': 1, 'max': 30, 'decimals': 0},
            {'id': 'item', 'label': 'Kalem', 'type': 'select', 'options': CUT_ITEMS},
            {'id': 'min', 'label': 'En düşük aylık bütçe', 'type': 'number', 'min': 0, 'decimals': 0},
            {'id': 'note', 'label': 'Gerekçe', 'type': 'text', 'placeholder': 'ör. Rakipler marka kelimesinde reklam veriyor'}],
   layout='cards', summaryCols=['rank', 'item', 'min'], addLabel='Kalem ekle',
   gate=RLG + [{'field': 'vp_cut_mode', 'in': ['priority']}]),
 M('vp_cut_floor', 'En Düşük Çalışma Bütçesi', 'Minimum Working Budget', 'number',
   'Toplam aylık reklam bütçesinin altına inince ücretli reklamların anlamını yitirdiği tutar. Bunun altına inilirse reklamlar marka koruması dışında durdurulur ve organik kanallara ağırlık verilir.',
   'Bütçe kesintisi olasılığı varsa.', 'Toplam en az 15.000 TL; altına inilirse yalnız marka araması kalır.',
   'Toplam aylık reklam bütçesi {value} altına inerse ücretli reklamlar marka koruması dışında durdurulur ve organik içerik ile e-postaya ağırlık verilir.', [ROI],
   min=0, decimals=0, gate=RLG + [{'field': 'vp_cut_mode', 'in': ['priority', 'proportional', 'performance']}]),
]

F_GOV = [
 M('vp_plan_approver', 'Planı Kim Onaylar', 'Plan Approver', 'select',
   'Yıllık planın ve sonraki sürümlerinin kimin onayıyla yürürlüğe gireceğini belirler. Claude planı ve değişiklik önerilerini hazırlar; onay vermez.',
   'Her yıllık planda.', 'İşletme sahibi onaylar; bütçe değişikliği yönetimle görüşülür.',
   'Yıllık plan ve sürümleri {label} onayıyla yürürlüğe girer; onaylanmamış sürüm uygulanmaz.', [PLAN, ROI],
   [O('owner', 'işletme sahibi / kullanıcı (önerilen)', 'Küçük ve orta işletmeler.', 'Karar tek kişideyse.', 'Kullanıcı onayı.', ''),
    O('manager', 'pazarlama yöneticisi', 'Pazarlama ekibi olan işletmeler.', 'Ekip varsa.', 'Yönetici onayı.', ''),
    O('board', 'yönetim ekibi', 'Bütçe yönetim kararıysa.', 'Büyük bütçeler.', 'Aylık yönetim toplantısında onay.', ''),
    O('workflow', 'onay akışındaki yetkili (Kararlar › İş Akışları ve Onay Mekanizmaları)', 'Dört göz onay akışı kullanılıyorsa.', 'Onay modülü etkinse.', 'Hazırlayan ve onaylayan ayrı.', '')]),
 M('vp_plan_change_rules', 'Değişiklik Kuralları', 'Plan Change Rules', 'multiselect',
   'Plan değişikliklerinin hangi durumda yeni sürüm sayılacağını ve nasıl kaydedileceğini belirler.',
   'Plan yıl içinde güncellenecekse.', 'Çeyreklik revizyon yeni sürüm, bütçenin %10\'undan büyük değişiklik onay ister, önceki sürüm dosyaları saklanır.',
   'Plan değişiklikleri şu kurallarla yönetilir: {labels}.', [PLAN],
   [O('quarterly', 'Çeyreklik revizyon yeni sürümdür (önerilen)', 'Her çeyrek yeniden planı yeni sürüm numarası alır.', 'Çeyreklik güncelleme varsa.', 'v1.0 → v1.1.',
      'Çeyreklik yeniden plan yeni sürüm numarası alır (v1.0, v1.1 …) ve Plan Sürümleri\'ne taslak olarak yazılır; onaylanınca yürürlüğe girer.'),
    O('threshold', 'Büyük değişiklik onay ister (önerilen)', 'Eşiği aşan bütçe ya da hedef değişikliği sürüm ve onay gerektirir.', 'Ay içi kaydırmalar da varsa.', 'Yıllık bütçenin %10\'undan büyük değişiklik.',
      'Yıllık reklam bütçesini Onay Eşiği\'nden fazla değiştiren ya da yıllık hedefleri değiştiren her karar yeni sürüm açar ve onay ister; eşiğin altındaki kaydırmalar Bütçe Kaydırma Kaydı\'nda kalır.'),
    O('log_all', 'Her değişikliğin gerekçesi yazılır (önerilen)', 'Ne değişti, neden, bütçeye etkisi.', 'Her planda.', '“Meta bütçesi −%15: iki ay ROAS 2,1”.',
      'Her sürümde değişen kalemler, gerekçe, bütçe etkisi ve dayandığı veri (aylık kontrol raporu, test sonucu) yazılır.'),
    O('keep_files', 'Önceki sürüm dosyaları saklanır', 'Eski plan dosyaları silinmez.', 'Claude Code ile çalışılıyorsa.', 'yillik-plan/surumler/v1.0/.',
      'Yeni sürüm üretilince önceki plan dosyaları sürüm klasörüne (ör. yillik-plan/surumler/v1.0/) taşınır; silinmez.'),
    O('notify', 'Onaylanan sürümün özeti paylaşılır', 'Ekip ve paydaşlar neyin değiştiğini bilir.', 'Ekip varsa.', 'Bir sayfalık değişiklik özeti.',
      'Onaylanan her sürümün bir sayfalık özeti (ne değişti, neden, bütçe ve hedef etkisi) ilgili kişilere paylaşılır.'),
    O('peak_freeze', 'Zirve döneminde değişiklik dondurma', 'Yoğun sezonda yapı değişikliği yapılmaz.', 'Mevsimsel talep varsa.', 'Kasım zirvesinde yalnız acil değişiklik.',
      'Mevsimsel zirve döneminde planın yapısı değiştirilmez; yalnız bütçe kaydırma kuralları ve acil durumlar uygulanır.')],
   recommend=[{'field': 'vp_review', 'map': {'monthly_quarterly': ['quarterly', 'threshold', 'log_all'], 'quarterly': ['quarterly', 'log_all']}}]),
 M('vp_plan_threshold', 'Onay Eşiği', 'Approval Threshold', 'number',
   'Yıllık reklam bütçesinin yüzde kaçından büyük değişikliğin yeni sürüm ve onay gerektireceğini belirler.',
   'Büyük değişiklik onay ister kuralı seçildiyse.', '%10 — 600.000 TL yıllık bütçede 60.000 TL.',
   'Yıllık reklam bütçesinin {value} kadarından büyük değişiklik yeni sürüm ve onay gerektirir.', [ROI],
   unit='%', min=1, max=100, decimals=0, default=10, gate=GATE + [{'field': 'vp_plan_change_rules', 'in': ['threshold']}]),
 M('vp_plan_versions', 'Plan Sürümleri', 'Plan Versions', 'records',
   'Yıllık planın sürümleri ve değişiklik kaydı. Claude\'un birleştirme ve aylık kontrol aşamalarının “planSurumleri” içe aktarılınca taslak olarak dolar; onaylayınca durumu ve onaylayanı yazın.',
   'Her yıllık planda.', 'v1.0 — 2027-01-05 — ilk yıllık plan — onaylandı — işletme sahibi · v1.1 — 2027-04-02 — çeyreklik revizyon: Meta −%15, Google +%10.',
   'Plan sürümleri: {rows}.', [PLAN, ROI],
   columns=[{'id': 'version', 'label': 'Sürüm', 'type': 'text', 'placeholder': 'ör. v1.1'},
            {'id': 'date', 'label': 'Tarih', 'type': 'text', 'placeholder': 'YYYY-AA-GG'},
            {'id': 'kind', 'label': 'Tür', 'type': 'select', 'options': [{'value': 'initial', 'label': 'İlk yıllık plan'}, {'value': 'quarterly', 'label': 'Çeyreklik revizyon'},
                                                                             {'value': 'adjust', 'label': 'Ara düzeltme'}, {'value': 'urgent', 'label': 'Acil değişiklik'}]},
            {'id': 'summary', 'label': 'Ne değişti', 'type': 'text', 'placeholder': 'ör. Meta bütçesi −%15, Google aramaya +%10'},
            {'id': 'reason', 'label': 'Gerekçe', 'type': 'text', 'placeholder': 'ör. İki ay Meta ROAS 2,1 (hedef 3)'},
            {'id': 'budget', 'label': 'Bütçe etkisi', 'type': 'text', 'placeholder': 'ör. Toplam değişmedi; kanallar arası 6.000'},
            {'id': 'status', 'label': 'Durum', 'type': 'select', 'options': [{'value': 'draft', 'label': 'Taslak'}, {'value': 'approved', 'label': 'Onaylandı'}, {'value': 'rejected', 'label': 'Reddedildi'}]},
            {'id': 'approver', 'label': 'Onaylayan', 'type': 'text', 'placeholder': 'ör. İşletme sahibi'}],
   layout='cards', summaryCols=['version', 'date', 'status'], addLabel='Sürüm ekle'),
]
GOV_SECTION = {'id': 'vp_governance', 'name': 'Plan Onayı ve Değişiklik Kaydı', 'en': 'Plan Approval & Change Log', 'icon': '✓',
  'desc': 'Yıllık planı kimin onayladığı, hangi değişikliklerin yeni sürüm ve onay gerektirdiği ve plan sürümlerinin kaydı',
  'guide': {'purpose': 'Yıllık plan yıl içinde aylık kontrollerle ve çeyreklik revizyonlarla değişir. Kimin onayladığı ve neyin neden değiştiği kaydedilmezse yıl sonunda hangi kararın sonuç verdiği anlaşılmaz; onaysız değişiklikler bütçeyi kontrolsüz kaydırır.',
            'criteria': ['Planın ve her sürümün onaylayanı belli mi?',
                         'Hangi büyüklükteki değişikliğin onay istediği yazılı mı?',
                         'Her sürümde ne değiştiği, gerekçesi ve bütçe etkisi kayıtlı mı?'],
            'pitfalls': ['Plan dosyasının üzerine yazıp önceki sürümü kaybetmek.',
                         'Aylık kontrolün önerilerini onaysız uygulamak.',
                         'Zirve döneminde planın yapısını değiştirmek.'],
            'resources': [R('Google Ads — Hesap geçmişini inceleme', 'https://support.google.com/google-ads/answer/2454137?hl=en',
                            'Değişiklik geçmişi son iki yılı gösterir: bütçe, teklif, hedefleme, dönüşüm değişiklikleri, kimin yaptığı; bazı değişiklikler geri alınabilir.'),
                          R('Meta — Reklamların etkinlik geçmişi', 'https://www.facebook.com/business/help/289211751238030',
                            'Ads Manager\'da kampanya, reklam seti ve reklam değişikliklerinin kim tarafından ne zaman yapıldığı.')]}}
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_results'][0]
SECTIONS.insert(_k + 1, GOV_SECTION)

# ---------- 2026-12-14: ürün / hizmet öncelikleri ve enflasyon / kur ayarlaması (kullanıcı isteği) ----------
# Doğrulama (2026-12-14): TÜİK TÜFE haber bülteni her ayın 3'ünde 10:00'da (hafta sonuysa sonraki iş günü), 2026'dan beri 2025=100;
# TCMB Piyasa Katılımcıları Anketi yıl sonu ve 12 / 24 ay sonrası TÜFE beklentisi. Oranlar metne yazılmaz (değişir).
SRC_TUFE = R('TÜİK — Tüketici Fiyat Endeksi', 'https://www.tuik.gov.tr/',
             'Aylık TÜFE bülteni her ayın 3\'ünde 10:00\'da yayımlanır (hafta sonuysa sonraki iş günü); 2026\'dan beri 2025=100.')
SRC_PKA = R('TCMB — Piyasa Katılımcıları Anketi', 'https://www.tcmb.gov.tr/wps/wcm/connect/085d78c0-9809-4b33-a6b6-21e0a22a6405/PKA_Rapor.pdf?MOD=AJPERES',
            'Yıl sonu, 12 ay ve 24 ay sonrası TÜFE beklentileri; plan varsayımının dayanağı olarak.')
F_INFL = [
 M('vp_infl_mode', 'Enflasyon Ayarlaması', 'Inflation Adjustment', 'select',
   'Yıl içinde fiyatlar ve reklam maliyetleri arttıkça TL bütçenin nasıl ayarlanacağını belirler. Sabit TL bütçe yüksek enflasyonda yılın ikinci yarısında daha az tıklama ve gösterim getirir.',
   'Plan dönemi boyunca maliyetlerin artması bekleniyorsa.', 'Beklenen yıllık %25 ile ocak 40.000 TL, aralık ~47.700 TL.',
   'Reklam bütçesinin enflasyon ayarlaması: {label}.', [ROI, PLAN],
   [O('planned', 'Beklenen orana göre aylık artış (önerilen)', 'Aylık bütçe beklenen yıllık orana göre ay ay artırılır.', 'Enflasyon yüksek ve öngörülebilirse.', 'Ay i bütçesi = ilk ay × (1 + oran)^(i/12).',
      'Pazarlama\'daki aylık bütçeler plan döneminin ilk ayının tutarıdır; sonraki aylar Beklenen Yıllık Maliyet Artışı\'na göre (1 + oran)^(ay / 12) ile artırılır ve yıllık toplam buna göre hesaplanır. Varsayım planda yazılır.'),
    O('quarterly', 'Çeyreklik TÜFE güncellemesi', 'Her çeyrek başında bütçe son çeyreğin gerçekleşen TÜFE\'siyle güncellenir.', 'Önceden oran varsaymak istenmiyorsa.', 'Nisan başında son üç ayın TÜFE artışı kadar.',
      'Bütçe her çeyrek başında son çeyreğin gerçekleşen TÜFE artışı (TÜİK) kadar güncellenir; güncelleme Plan Sürümleri\'ne yazılır.'),
    O('fx', 'Döviz cinsinden planlama', 'Bütçe döviz olarak planlanır, TL karşılığı aylık kurla.', 'Bütçe döviz bazlı onaylanıyorsa ya da harcamanın çoğu dövizliyse.', 'Ayda 1.000 USD, TL o ayın kuruyla.',
      'Reklam bütçesi Planlama Kuru\'yla döviz cinsinden planlanır; her ayın TL bütçesi o ayın kuruyla hesaplanır ve kur sapması raporlanır.'),
    O('none', 'Ayarlama yok', 'TL bütçe yıl boyu sabit.', 'Plan dönemi kısa ya da enflasyon düşükse.', 'Her ay 40.000 TL.',
      'Aylık TL bütçe yıl boyu sabittir; maliyet artışı nedeniyle düşen tıklama ve gösterim aylık kontrolde ayrıca belirtilir.')]),
 M('vp_infl_rate', 'Beklenen Yıllık Maliyet Artışı', 'Expected Annual Cost Increase', 'number',
   'Plan döneminde beklenen yıllık fiyat / maliyet artışı. Kaynak olarak TCMB Piyasa Katılımcıları Anketi\'ndeki 12 ay sonrası TÜFE beklentisi ya da geçmiş 16 ayda ölçülen tıklama başı maliyet artışı kullanılabilir; oran sizin varsayımınızdır.',
   'Beklenen orana göre artış seçildiyse.', '%25.',
   'Plan döneminde beklenen yıllık maliyet artışı {value}; aylık bütçe ve maliyet tahminleri bu varsayımla hesaplanır.', [ROI, FCST],
   unit='%', min=0, max=500, decimals=1, gate=GATE + [{'field': 'vp_infl_mode', 'in': ['planned']}]),
 M('vp_fx_rate', 'Planlama Kuru', 'Planning Exchange Rate', 'number',
   'Döviz cinsinden planlamada ya da dövizle faturalanan reklam hesabı ve araçlarda kullanılacak varsayılan kur (1 birim döviz = ? TL).',
   'Bütçe dövizle planlanıyor ya da dövizli harcama varsa.', '1 USD = 45 TL.',
   'Planlama kuru: 1 birim döviz = {value} TL; gerçek kur bu varsayımdan saparsa aylık kontrolde TL karşılığı ve sapma raporlanır.', [ROI],
   min=0, decimals=2, gate=GATE + [{'field': 'vp_infl_mode', 'in': ['fx']}]),
 M('vp_infl_rules', 'Enflasyon ve Kur Kuralları', 'Inflation & FX Rules', 'multiselect',
   'Enflasyon ve kurun hedeflere ve raporlamaya nasıl yansıyacağını belirler.',
   'Enflasyon ayarlaması seçildiyse.', 'Değer hedefleri reel, TBM artışı geçmiş veriden ölçülür, aylık kontrolde gerçek TÜFE ile sapma.',
   'Enflasyon ve kur: {labels}.', [ROI, ANAL],
   [O('real_targets', 'Değer hedefleri reel izlenir (önerilen)', 'TL dönüşüm değeri hedefi enflasyondan arındırılarak da raporlanır.', 'Değer ya da gelir hedefi varsa.', 'Nominal +%30, reel +%2.',
      'TL cinsinden değer ve gelir hedefleri hem nominal hem TÜFE ile arındırılmış (reel) olarak raporlanır; dönüşüm adedi ve ROAS hedefleri enflasyondan etkilenmez.'),
    O('cpc_trend', 'Tıklama başı maliyet artışı ölçülür (önerilen)', 'Geçmiş 16 ayın aylık TBM değişimi plan varsayımına girer.', 'Reklam geçmişi varsa.', 'Arama TBM yıllık +%38.',
      'Geçmiş 16 ayın kanal bazında tıklama başı maliyet artışı ölçülür; genel enflasyondan hızlı artıyorsa senaryolar ve dönüşüm tahminleri bu artışla hesaplanır.'),
    O('fx_billing', 'Dövizli harcamalar ayrı izlenir', 'Dövizle faturalanan reklam hesapları, araç abonelikleri.', 'Dövizli fatura varsa.', 'SEO aracı aboneliği USD.',
      'Dövizle faturalanan reklam hesapları ve araç abonelikleri ayrı listelenir; TL bütçesi Planlama Kuru\'yla hesaplanır, kur sapması aylık kontrolde raporlanır.'),
    O('price_update', 'Ürün fiyat güncellemeleri dönüşüm değerine yansır', 'Fiyat artınca Dönüşüm Değeri güncellenir.', 'Satış fiyatları yıl içinde değişiyorsa.', 'Nisan fiyat artışı → ortalama sipariş 1.500 → 1.800.',
      'Satış fiyatları değiştiğinde Dönüşüm Değeri\'ndeki ortalama tutar güncellenir; başa baş ROAS ve hedefler yeni değerle hesaplanır.'),
    O('monthly_check', 'Aylık kontrolde gerçek TÜFE ve kur', 'Varsayım gerçekleşenle karşılaştırılır.', 'Her ayarlama türünde.', 'Varsayım %25, gerçekleşen yıllık %30 → bütçe güncellemesi önerisi.',
      'Aylık kontrolde son TÜFE (TÜİK, her ayın 3\'ünde yayımlanır) ve kur gerçekleşmesi plan varsayımıyla karşılaştırılır; sapma büyükse bütçe ya da hedef güncellemesi önerilir.')],
   gate=GATE + [{'field': 'vp_infl_mode', 'in': ['planned', 'quarterly', 'fx']}],
   recommend=[{'field': 'vp_infl_mode', 'map': {'planned': ['real_targets', 'cpc_trend', 'monthly_check'], 'quarterly': ['real_targets', 'monthly_check'], 'fx': ['fx_billing', 'monthly_check']}}]),
]
_k = [k for k, f in enumerate(F_SCOPE) if f['id'] == 'vp_budget_split'][0]
F_SCOPE[_k + 1:_k + 1] = F_INFL
_sc = [x for x in SECTIONS if x['id'] == 'vp_scope'][0]
_sc['guide']['resources'] = _sc['guide'].get('resources', []) + [SRC_TUFE, SRC_PKA]
_sc['guide']['pitfalls'] = _sc['guide'].get('pitfalls', []) + ['Yüksek enflasyonda TL bütçeyi yıl boyu sabit tutup ikinci yarıdaki düşük sonucu kampanyaya bağlamak.']

PRIO = [{'value': 'A', 'label': 'A — öncelikli'}, {'value': 'B', 'label': 'B — orta'}, {'value': 'C', 'label': 'C — düşük'}]
F_PROD = [
 M('vp_prod_list', 'Ürün / Hizmet Öncelikleri', 'Product / Service Priorities', 'records',
   'Planın hangi ürün ve hizmetleri öne çıkaracağı: öncelik, brüt kâr marjı, kapasite ve sezon. “Ürün / Hizmet Listesi\'nden doldur” düğmesi 1. Ortak Bilgiler\'deki listeyi satırlara çevirir; önceliği ve marjı siz girersiniz.',
   'Birden çok ürün ya da hizmet varsa.', 'Hizmet A — A — marj %45 — kapasite açık — sezon mart–haziran · Hizmet B — C — marj %15 — kapasite dolu.',
   'Ürün / hizmet öncelikleri: {rows}.', [ROI, P + 'product_solution_marketing/urun-pazarlamasi-muduru/urun-pazarlama-yoneticisi'],
   columns=[{'id': 'name', 'label': 'Ürün / hizmet', 'type': 'text', 'placeholder': 'ör. Hizmet A'},
            {'id': 'priority', 'label': 'Öncelik', 'type': 'select', 'options': PRIO},
            {'id': 'margin', 'label': 'Brüt kâr marjı', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100, 'decimals': 1},
            {'id': 'capacity', 'label': 'Kapasite', 'type': 'select', 'options': [{'value': 'open', 'label': 'Açık'}, {'value': 'limited', 'label': 'Sınırlı'}, {'value': 'full', 'label': 'Dolu'}]},
            {'id': 'season', 'label': 'Sezon', 'type': 'text', 'placeholder': 'ör. mart–haziran'},
            {'id': 'note', 'label': 'Not', 'type': 'text', 'placeholder': 'ör. Yeni lansman, stratejik'}],
   layout='cards', summaryCols=['priority', 'margin', 'capacity'], addLabel='Ürün / hizmet ekle'),
 M('vp_prod_rules', 'Önceliğin Plana Yansıması', 'How Priorities Shape the Plan', 'multiselect',
   'Ürün / hizmet önceliğinin fırsatlara, içeriğe ve bütçeye nasıl yansıyacağını belirler.',
   'Ürün / hizmet öncelikleri girildiyse.', 'A ürünlerinin fırsatları önce, bütçenin çoğu A\'ya, kapasitesi dolu ürünün reklamı durur, sezon dışında azaltılır.',
   'Ürün / hizmet öncelikleri plana şöyle yansır: {labels}.', [ROI, PLAN],
   [O('score', 'Fırsatlar ürüne göre etiketlenir ve ağırlıklandırılır (önerilen)', 'Her fırsat bir ürün / hizmete bağlanır; puan önceliğe göre ağırlıklanır.', 'Her planda.', 'A ürününün fırsatı aynı puanda önce.',
      'firsatlar.json\'da her fırsat ilgili ürün / hizmetle etiketlenir (urun); fırsat puanı önceliğe göre ağırlıklandırılır (A > B > C) ve C öncelikli ürünün fırsatı yalnız puanı yüksekse plana girer.'),
    O('budget', 'Reklam bütçesi önceliğe göre (önerilen)', 'Bütçenin büyük kısmı A ürünlerine.', 'Reklam varsa.', 'A %60, B %30, C %10.',
      'Reklam bütçesi ürün önceliğine göre dağıtılır: önce A, sonra B; C öncelikli ürünler yalnız ROAS hedefini tutturuyorsa reklam alır. Dağılım reklam planında ürün bazında tablo olarak yazılır.'),
    O('content', 'İçerik takvimi önceliğe göre', 'Rehber ve vaka içerikleri önce A ürünleri için.', 'İçerik planlanıyorsa.', 'Her ay en az iki A ürünü içeriği.',
      'İçerik takviminde A öncelikli ürünlerin konuları önce ve daha sık planlanır; C ürünleri yalnız arama talebi yüksekse yer alır.'),
    O('capacity', 'Kapasitesi dolu ürünün reklamı durur (önerilen)', 'Teslim edilemeyecek ürüne talep toplanmaz.', 'Kapasite sınırlı ürün varsa.', 'Kapasite dolu → reklam durur, içerik devam eder.',
      'Kapasitesi “dolu” ürünün reklamı durdurulur, “sınırlı” ürünün bütçesi azaltılır; organik içerik devam eder ve kapasite açılınca reklam yeniden başlar.'),
    O('season', 'Sezon dışında azaltma', 'Ürünün sezonu dışında bütçe ve içerik azalır.', 'Sezonluk ürün varsa.', 'Mart–haziran dışında %30 bütçe.',
      'Sezonu yazılı ürünün reklam bütçesi ve içerik sıklığı sezon dışında azaltılır; sezondan 6–8 hafta önce içerik yayına alınır (Mevsimsellik kararıyla).'),
    O('margin', 'Ürün bazında başa baş ROAS', 'Marjı düşük ürünün ROAS hedefi daha yüksek.', 'Marjları farklı ürünler varsa.', 'Marj %15 → başa baş ROAS 6,7.',
      'Her ürünün başa baş ROAS\'ı kendi brüt kâr marjından hesaplanır (1 ÷ marj); ürün kampanyalarının hedefi bunun altına inmez.')],
   recommend=[{'field': 'vp_channels', 'map': {'google_ads': ['score', 'budget', 'capacity'], 'meta_ads': ['score', 'budget', 'capacity'], 'blog': ['score', 'content']}}]),
]
PROD_SECTION = {'id': 'vp_products', 'name': 'Ürün ve Hizmet Öncelikleri', 'en': 'Product & Service Priorities', 'icon': '★',
  'desc': 'Planın hangi ürün ve hizmetleri öne çıkaracağı: öncelik, marj, kapasite ve sezon; fırsatlara, içeriğe ve bütçeye yansıması',
  'guide': {'purpose': 'Kelime ve kanal bazlı plan, bütçeyi en çok aranan ürüne yönlendirir; bu ürün en kârlı ya da teslim edilebilir olan olmayabilir. Ürün önceliği, kâr marjı ve kapasite planın neyi satmaya çalıştığını belirler.',
            'criteria': ['A öncelikli ürünler ve marjları belli mi?',
                         'Kapasitesi dolu ürüne reklam harcanıyor mu?',
                         'Fırsatlar ürünlere bağlanıyor mu?'],
            'pitfalls': ['En çok aranan ürünü en öncelikli saymak.',
                         'Marjı düşük ürüne yüksek marjlı ürünle aynı ROAS hedefini vermek.'],
            'resources': [SRC_CVR]}}
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_scope'][0]
SECTIONS.insert(_k + 1, PROD_SECTION)

# ---------- 2026-12-14: ham veride kişisel veri kuralları ve geleneksel medya bütçesi (kullanıcı isteği) ----------
# Dayanak: 6698 sayılı KVKK m. 4/2 (amaçla bağlantılı, sınırlı ve ölçülü işleme), m. 7 (amacı ortadan kalkan verinin silinmesi), m. 12 (veri güvenliği tedbirleri).
SRC_KVKK = R('6698 sayılı Kişisel Verilerin Korunması Kanunu', 'https://www.mevzuat.gov.tr/mevzuatmetin/1.5.6698.pdf',
             'm. 4/2 amaçla bağlantılı, sınırlı ve ölçülü işleme; m. 7 amacı ortadan kalkan verinin silinmesi; m. 12 veri güvenliği tedbirleri.')
_fd = [x for x in SECTIONS if x['id'] == 'vp_data'][0]
_fd['guide']['resources'] = _fd['guide'].get('resources', []) + [SRC_KVKK]
_fd['guide']['pitfalls'] = _fd['guide'].get('pitfalls', []) + ['CRM ya da müşteri listesi dışa aktarımını ad, telefon ve e-postayla birlikte plan klasörüne indirip unutmak.']
F_DATA.append(M('vp_data_privacy', 'Ham Veride Kişisel Veri', 'Personal Data in Raw Files', 'multiselect',
   'Planın indirdiği ham dosyalarda (CRM dışa aktarımı, müşteri listesi, form kayıtları) kişisel verinin nasıl ele alınacağını belirler. Search Console, GA4 ve reklam raporları çoğunlukla toplu veridir; CRM ve müşteri listeleri ise ad, telefon ve e-posta içerebilir.',
   'Plan CRM, form ya da müşteri listesi verisi kullanacaksa.', 'CRM\'den yalnız ay × kaynak × durum sayıları; kişi düzeyi gerekirse e-posta karma değerle, dosyalar ay sonunda silinir.',
   'Ham veride kişisel veri şu kurallarla ele alınır: {labels}.', [ANAL, KVKK],
   [O('aggregate', 'Yalnız toplu veri (önerilen)', 'Kişi düzeyi yerine ay, kanal, kaynak ve durum toplamları.', 'Her planda.', 'CRM\'den “ay | kaynak | lead | satış | değer” tablosu.',
      'Plan için yalnız toplu veri indirilir (ay, kanal, kaynak, kampanya, durum bazında sayı ve tutar); kişi düzeyinde kayıt yalnız analiz başka yolla yapılamıyorsa ve gerekçesi yazılarak alınır.'),
    O('minimize', 'Yalnız gereken sütunlar (önerilen)', 'Analizde kullanılmayan alan indirilmez.', 'Kişi düzeyi veri gerekiyorsa.', 'Not, adres ve doğum tarihi sütunları çıkarılır.',
      'Kişi düzeyi dosyada yalnız analizde kullanılan sütunlar bulunur; serbest metin notları, adres, doğum tarihi gibi alanlar indirilmez.'),
    O('mask', 'Kimlikler maskelenir (önerilen)', 'Ad, e-posta ve telefon çıkarılır ya da tek yönlü karma değere çevrilir.', 'Kişi düzeyi veri gerekiyorsa.', 'E-posta yerine SHA-256 karma değer.',
      'Ad, e-posta ve telefon dosyaya alınmaz; birleştirme gerekiyorsa küçük harfe çevrilip boşlukları atılmış değerin SHA-256 karması ya da CRM\'in kendi kayıt numarası kullanılır.'),
    O('no_sensitive', 'Özel nitelikli veri hiç indirilmez (önerilen)', 'Sağlık, din, etnik köken gibi veriler.', 'Her planda.', 'Hasta adayı formundaki şikâyet alanı indirilmez.',
      'Özel nitelikli kişisel veri (sağlık, din, etnik köken, biyometrik vb.) içeren alanlar hiçbir koşulda plan dosyalarına alınmaz.'),
    O('local_only', 'Ham dosyalar yalnız yerel klasörde (önerilen)', 'Depoya, paylaşılan klasöre ve sohbete konmaz.', 'Claude Code ile çalışılıyorsa.', 'yillik-plan/veri/ .gitignore\'da.',
      'Ham veri yalnız yillik-plan/veri/ klasöründe tutulur; klasör .gitignore\'a eklenir, paylaşılan klasöre, e-postaya ya da sohbete kişisel veri içeren dosya konmaz; raporlara yalnız toplu sonuç yazılır.'),
    O('retention', 'Ham dosyalar iş bitince silinir', 'Aylık kontrol ya da aşama bitince kişisel veri içeren dosyalar silinir.', 'Kişi düzeyi veri indirildiyse.', 'Ay sonu kontrolünden sonra silme.',
      'Kişisel veri içeren ham dosyalar ilgili aşama ya da aylık kontrol bitince silinir; silme tarihi veri-kalite-raporu.md\'ye yazılır, yalnız toplu sonuçlar saklanır.'),
    O('log', 'İndirme kaydı', 'Hangi dosya, hangi kaynaktan, ne zaman, hangi sütunlarla.', 'Her planda.', 'veri-kalite-raporu.md\'de indirme tablosu.',
      'Her indirilen dosyanın kaynağı, tarihi, satır sayısı, sütunları ve kişisel veri içerip içermediği veri-kalite-raporu.md\'ye yazılır.')],
   recommend=[{'field': 'vp_channels', 'map': {c: ['aggregate', 'minimize', 'mask', 'no_sensitive', 'local_only'] for c in ['blog', 'google_ads', 'meta_ads', 'email', 'linkedin_ads', 'tiktok_ads']}}]))

AWG = [{'field': 'vp_channels', 'in': ['awareness']}, {'field': 'vp_aw_levers', 'in': ['offline']}]
_ix = [k for k, f in enumerate(F_AW_CONTENT) if f['id'] == 'vp_aw_offline'][0]
F_AW_CONTENT.insert(_ix + 1, M('vp_offline_budget', 'Geleneksel Medya, Etkinlik ve Sponsorluk Bütçesi', 'Offline Media, Events & Sponsorship Budget', 'matrix',
   'Reklam panelleri dışındaki bilinirlik harcamalarının yıllık bütçesi ve ayları. Bu tutarlar yıllık pazarlama bütçesi tablosunda ayrı sütun olarak yer alır; reklam kanallarının aylık bütçesine ve bütçe kaydırma kurallarına karışmaz.',
   'Açık hava, etkinlik, fuar ya da sponsorluk planlanıyorsa.', 'Fuar 150.000 TL (ekim) · açık hava 60.000 TL (mart–mayıs) · sponsorluk 40.000 TL (yıl boyu).',
   'Geleneksel medya, etkinlik ve sponsorluk bütçesi: {rows}. Bu harcamalar yıllık pazarlama bütçesi tablosunda ayrı yazılır ve bilinirlik göstergeleriyle (marka araması, ses payı, anma) değerlendirilir.', [PLAN, SPONS],
   rows=[{'id': 'events', 'label': 'Etkinlik ve fuar'}, {'id': 'sponsorship', 'label': 'Sponsorluk'}, {'id': 'ooh', 'label': 'Açık hava'},
         {'id': 'print_broadcast', 'label': 'Basılı yayın, radyo, TV'}, {'id': 'local', 'label': 'Yerel tanıtım ve basılı materyal'}],
   rowHead='Kalem',
   cols=[{'id': 'budget', 'label': 'Yıllık bütçe', 'type': 'number', 'min': 0, 'decimals': 0},
         {'id': 'currency', 'label': 'Para birimi', 'type': 'select', 'options': [{'value': 'TL', 'label': 'TL'}, {'value': 'USD', 'label': 'USD'}, {'value': 'EUR', 'label': 'EUR'}]},
         {'id': 'months', 'label': 'Aylar', 'type': 'text', 'placeholder': 'ör. mart–mayıs ya da ekim'},
         {'id': 'note', 'label': 'Not', 'type': 'text', 'placeholder': 'ör. Sektör fuarı stand'}],
   mxNote='Kullanmayacağınız kalemleri boş bırakın. Para birimi boşsa TL kabul edilir. Ölçüm için her kalemde kampanya dönemine özel kod, kısa bağlantı ya da QR ile UTM önerilir.',
   gate=AWG))
_aws = [x for x in SECTIONS if x['id'] == 'vp_aw_content'][0]
_aws['guide']['criteria'] = _aws['guide']['criteria'] + ['Açık hava, etkinlik ve sponsorluk harcamaları yıllık bütçede yazılı mı ve dönemleri kampanya takvimiyle uyumlu mu?']

# ---------- 2026-12-14: kampanya, indirim ve lansman takvimi (kullanıcı isteği) ----------
# Doğrulanan (2026-12-14): Ticaret Bakanlığı duyurusu 02.09.2026 — Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği değişikliği
# 1 Ağustos 2026'da yürürlüğe girdi: indirimden önceki fiyat = indirimli satışın başlangıcından önceki son 10 gün içinde uygulanan en düşük
# fiyat (çabuk bozulan ürünlerde ve hizmetlerde indirimden bir önceki fiyat); şartlı satış reklamları da indirim hükümlerine tabi; ürünler,
# başlangıç / bitiş tarihleri, stok bilgisi gösterilmeli. Google Ads dönemlik ayarlamalar (10369906): 1–7 günlük kısa etkinlikler için ideal,
# 14 günü geçen dönemde aynı verim alınmayabilir; hedef ROAS / hedef EBM kullanan Arama, Alışveriş, Talep Yaratma, Görüntülü ve P-Max.
# Merchant Center sale_price (6324471) ve sale_price_effective_date (6324460).
SRC_PROMO_LAW = R('Ticaret Bakanlığı — İndirimli satış reklamları (02.09.2026)', 'https://ticaret.gov.tr/haberler/ticaret-bakanligi-tuketicilerin-ekonomik-menfaatlerinin-korunmasi-amaciyla-indirimli-satis-reklamlarina-yonelik-kapsamli-inceleme-ve-denetimlerini-kararlilikla-surduruyor',
                  '1 Ağustos 2026\'dan beri indirimden önceki fiyat, indirimin başlangıcından önceki son 10 günün en düşük fiyatıdır; şartlı satış reklamları da kapsamda; ürünler, tarihler ve stok gösterilir.')
SRC_SEASONADJ = R('Google Ads — Dönemlik ayarlamalar', 'https://support.google.com/google-ads/answer/10369906?hl=tr',
                  '1–7 günlük kısa etkinlikler için idealdir; 14 günü geçen dönemde aynı verim alınmayabilir. Hedef ROAS / hedef EBM kullanan kampanyalarda.')
SRC_SALEPRICE = R('Google Merchant Center — İndirimli fiyat ve geçerlilik tarihi', 'https://support.google.com/merchants/answer/6324460?hl=tr',
                  'sale_price ve sale_price_effective_date ile indirim tarihleri ürün beslemesinde önceden tanımlanır.')
PROMO_TYPES = [{'value': 'discount', 'label': 'İndirim'}, {'value': 'conditional', 'label': 'Şartlı kampanya (sepette, kuponla, al–öde)'},
               {'value': 'gift', 'label': 'Ücretsiz kargo / hediye'}, {'value': 'launch', 'label': 'Yeni ürün / hizmet lansmanı'},
               {'value': 'season', 'label': 'Sezon / özel gün kampanyası'}, {'value': 'price_up', 'label': 'Fiyat artışı'},
               {'value': 'price_down', 'label': 'Kalıcı fiyat düşüşü'}]
PROMO_CH = [{'value': 'blog', 'label': 'Blog'}, {'value': 'social', 'label': 'Sosyal medya'}, {'value': 'email', 'label': 'E-posta'},
            {'value': 'google_ads', 'label': 'Google Ads'}, {'value': 'meta_ads', 'label': 'Meta Ads'}, {'value': 'other', 'label': 'Diğer'}]
PROMO_ST = [{'value': 'planned', 'label': 'Planlandı'}, {'value': 'ready', 'label': 'Hazır'}, {'value': 'live', 'label': 'Yayında'},
            {'value': 'done', 'label': 'Bitti'}, {'value': 'cancelled', 'label': 'İptal'}]
F_PROMO = [
 M('vp_promo_list', 'Kampanya Takvimi', 'Promotion Calendar', 'records',
   'Yıl içindeki indirim dönemleri, şartlı kampanyalar, lansmanlar ve fiyat değişiklikleri. Ürün / hizmet adı Ürün ve Hizmet Öncelikleri\'ndekiyle aynı yazılırsa indirimli dönemin kâr marjı ve başa baş ROAS\'ı kendiliğinden hesaplanır; boş bırakılan hazırlık süresi için Standart Hazırlık Süresi kullanılır.',
   'Yıl içinde indirim, kampanya, lansman ya da fiyat değişikliği planlanıyorsa.', 'Sezon sonu — İndirim — Hizmet A — 20–26 Kasım — %20 — Google, Meta, e-posta · Yeni paket — Lansman — 3 Mart.',
   'Kampanya takvimi: {rows}.', [CAL, ROI, PLAN],
   columns=[{'id': 'name', 'label': 'Kampanya', 'type': 'text', 'placeholder': 'ör. Sezon sonu indirimi'},
            {'id': 'type', 'label': 'Tür', 'type': 'select', 'options': PROMO_TYPES},
            {'id': 'product', 'label': 'Ürün / hizmet', 'type': 'text', 'placeholder': 'ör. Hizmet A ya da tümü'},
            {'id': 'start', 'label': 'Başlangıç', 'type': 'date'},
            {'id': 'end', 'label': 'Bitiş', 'type': 'date'},
            {'id': 'discount', 'label': 'İndirim', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100, 'decimals': 1},
            {'id': 'channels', 'label': 'Kanallar', 'type': 'multiselect', 'options': PROMO_CH},
            {'id': 'lead', 'label': 'Hazırlık', 'type': 'number', 'unit': 'gün', 'min': 0, 'max': 180},
            {'id': 'status', 'label': 'Durum', 'type': 'select', 'options': PROMO_ST},
            {'id': 'note', 'label': 'Not', 'type': 'text', 'placeholder': 'ör. Stok 300 adet, kupon kodu'}],
   layout='cards', summaryCols=['type', 'start', 'discount', 'status'], addLabel='Kampanya ekle'),
 M('vp_promo_lead', 'Standart Hazırlık Süresi', 'Standard Lead Time', 'number',
   'Bir kampanyanın içeriği, kreatifi, açılış sayfası, e-postası ve reklam kurulumu için başlangıçtan kaç gün önce işe başlanacağı. Kampanya satırında ayrı hazırlık süresi yazılırsa o geçerlidir.',
   'Kampanya takvimi varsa.', '21 gün: 1 Kasım\'da başlayan kampanyanın hazırlığı 11 Ekim\'de başlar.',
   'Kampanyaların standart hazırlık süresi {value}: içerik, kreatif, açılış sayfası, e-posta ve reklam kurulumu başlangıçtan bu kadar önce başlar.', [CAL, PLAN],
   unit='gün', min=0, max=120, default=21),
 M('vp_promo_rules', 'Kampanyaların Plana Yansıması', 'How Promotions Shape the Plan', 'multiselect',
   'Kampanyaların kâr marjına, reklam hedeflerine, içerik takvimine ve mevzuata nasıl yansıyacağını belirler.',
   'Kampanya takvimi varsa.', 'İndirimli dönemde başa baş ROAS yeniden hesaplanır, kısa kampanyada dönemlik ayarlama, indirim reklamı son 10 günün en düşük fiyatıyla.',
   'Kampanyalar plana şöyle yansır: {labels}.', [ROI, PLAN, REG],
   [O('margin', 'İndirimli dönemde başa baş ROAS yeniden hesaplanır (önerilen)', 'İndirim kâr marjını düşürür; aynı ROAS hedefi zarar ettirebilir.', 'İndirimli kampanya varsa.', 'Marj %40, indirim %20 → indirimli marj %25, başa baş ROAS 2,5 → 4.',
      'İndirimli dönemde kâr marjı (marj − indirim) ÷ (1 − indirim) ile yeniden hesaplanır ve kampanyanın başa baş ROAS\'ı 1 ÷ indirimli marj olur; indirim marjdan büyük ya da eşitse kampanya zararına satıştır ve yalnız bilinçli bir kararla (stok eritme, müşteri kazanımı) yapılır, gerekçesi yazılır.'),
    O('target_adjust', 'Reklam hedefi kampanya dönemine göre ayarlanır (önerilen)', 'Kısa kampanyada dönemlik ayarlama, uzun kampanyada geçici hedef.', 'Google ya da Meta reklamı varsa.', '3 günlük kampanya → dönemlik ayarlama; 4 haftalık sezon → geçici hedef ROAS.',
      'Google Ads\'te 1–7 günlük kampanyalarda dönemlik ayarlama (beklenen dönüşüm oranı değişimi) kullanılır; 14 günü geçen kampanyada dönemlik ayarlama yerine hedef ROAS / hedef EBM geçici olarak değiştirilir ve kampanya bitince eski hedefe dönülür. Meta\'da büyük bütçe değişikliği öğrenmeyi yeniden başlatabileceği için bütçe kampanyadan birkaç gün önce kademeli artırılır. Her değişiklik Bütçe Kaydırma Kaydı\'na ya da Plan Sürümleri\'ne yazılır.'),
    O('lead_time', 'Hazırlık takvimi içerik ve reklam planına girer (önerilen)', 'Hazırlık işleri kampanyadan geriye doğru planlanır.', 'Her kampanyada.', '21 gün önce brief, 14 gün önce kreatif, 7 gün önce sayfa ve e-posta, 2 iş günü önce reklam kurulumu.',
      'Her kampanya için hazırlık işleri başlangıçtan geriye doğru planlanır: brief ve teklif metni, kreatif, açılış sayfası, e-posta ve sosyal içerik; reklamlar incelemeye pay bırakmak için başlangıçtan en az 2 iş günü önce kurulup zamanlanır. Hazırlık işleri icerik-plani.md ve haftalık reklam takviminde ayrı satırdır.'),
    O('price_law', 'İndirim reklamı mevzuata uygun (önerilen)', 'İndirimden önceki fiyat, ürünler, tarihler ve stok.', 'İndirim ya da şartlı kampanya varsa.', '“%20 indirim” → önceki fiyat son 10 günün en düşük fiyatı, 20–26 Kasım, stokla sınırlı.',
      'İndirim reklamında indirimden önceki fiyat, indirimli satışın başlangıcından önceki son 10 gün içinde uygulanan en düşük fiyattır (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği, 1 Ağustos 2026\'dan beri; çabuk bozulan ürünlerde ve hizmetlerde indirimden bir önceki fiyat); indirimin kapsadığı ürünler, başlangıç ve bitiş tarihleri ve stok sınırı açıkça yazılır; sepette, kuponla ya da al–öde gibi şartlı kampanyalar da aynı kurallara uyar; fiyat geçmişi ispat için saklanır. Metinler yayından önce hukuk birimine gösterilir.'),
    O('stock', 'Stok ve kapasite kontrolü', 'Talep artışı karşılanabiliyor mu?', 'Stoklu ürün ya da sınırlı kapasite varsa.', 'Stok biterse reklam durur, sayfaya “tükendi” yazılır.',
      'Kampanya ürününün stoğu ya da hizmet kapasitesi beklenen talebe göre önceden kontrol edilir; stok biterse reklam aynı gün durdurulur ve sayfada belirtilir.'),
    O('feed', 'Fiyat beslemesi ve sayfa aynı anda güncellenir', 'Site, ürün beslemesi, yapısal veri ve pazar yerleri.', 'Ürün beslemesi ya da pazar yeri varsa.', 'Merchant Center\'da sale_price ve sale_price_effective_date önceden.',
      'İndirimli fiyat sitede, yapısal veride, Google Merchant Center beslemesinde (sale_price ve sale_price_effective_date ile tarihleri önceden tanımlanarak), Meta kataloğunda ve pazar yerlerinde aynı anda başlar ve biter; reklam metnindeki fiyat sayfadakiyle aynıdır.'),
    O('no_overlap', 'Aynı ürüne çakışan kampanya yok', 'İki indirim üst üste binmez.', 'Birden çok kampanya varsa.', 'Sezon indirimi ile kupon aynı hafta aynı üründe değil.',
      'Aynı ürün / hizmete aynı tarihlerde iki kampanya planlanmaz; zorunluysa birleşik indirim oranı marj hesabına yazılır.'),
    O('launch', 'Lansman sırası', 'Duyuru, lansman günü, sonrası.', 'Lansman varsa.', 'Önce bekleme listesi, lansman günü e-posta + sosyal + reklam, sonra 4 hafta yeniden pazarlama.',
      'Lansmanlarda önce duyuru içeriği ve bekleme listesi, lansman günü e-posta, sosyal medya ve reklam birlikte, sonra 4 hafta yeniden pazarlama planlanır; yeni ürünün dönüşüm geçmişi olmadığı için ilk haftalarda hedef ROAS / EBM yerine dönüşüm sayısı ya da değeri en üst düzeye çıkarılır, hedef veri birikince eklenir.'),
    O('price_change', 'Fiyat değişikliği plana yansır', 'Fiyat artışı ya da kalıcı düşüş.', 'Yıl içinde fiyat değişecekse.', 'Nisan\'da %15 artış → ortalama sipariş tutarı ve başa baş ROAS güncellenir.',
      'Fiyat artışı ya da kalıcı fiyat düşüşü tarihinden itibaren Dönüşüm Değeri\'ndeki ortalama tutar ve başa baş ROAS güncellenir; fiyat artışından önce mevcut müşterilere ve sayfada duyuru yapılır.'),
    O('post_review', 'Kampanya sonrası değerlendirme (önerilen)', 'Satış, marj, ROAS ve kampanya sonrası düşüş.', 'Her kampanyada.', 'Kampanya sonrası 2 hafta satış normalin %15 altında → öne çekilen talep.',
      'Her kampanya bitince satış, ortalama sepet, gerçekleşen marj, ROAS ve kampanyadan sonraki 2 haftadaki satış düşüşü (öne çekilen talep) raporlanır; sonuç kampanya satırının notuna ve sonraki yılın planına yazılır.')],
   recommend=[{'field': 'vp_channels', 'map': {'google_ads': ['margin', 'target_adjust', 'lead_time', 'price_law', 'post_review'], 'meta_ads': ['margin', 'target_adjust', 'lead_time', 'price_law', 'post_review'], 'blog': ['lead_time', 'post_review'], 'social': ['lead_time', 'post_review'], 'email': ['lead_time', 'price_law', 'post_review']}}]),
]
PROMO_SECTION = {'id': 'vp_promos', 'name': 'Kampanya, İndirim ve Lansman Takvimi', 'en': 'Promotion, Discount & Launch Calendar', 'icon': '%',
  'desc': 'Yıl içindeki indirim dönemleri, şartlı kampanyalar, lansmanlar ve fiyat değişiklikleri; kâr marjına, reklam hedeflerine, hazırlık takvimine ve mevzuata yansıması',
  'guide': {'purpose': 'Mevsimsellik talebin ne zaman arttığını söyler; kampanya takvimi işletmenin o dönemde ne teklif edeceğini söyler. İndirim kâr marjını düşürdüğü için aynı reklam hedefi zarar ettirebilir; kampanya içerik ve reklam planına hazırlık süresiyle girmezse kreatif ve sayfa geç kalır.',
            'criteria': ['Yıl içindeki indirim, lansman ve fiyat değişikliği tarihleri yazılı mı?',
                         'İndirimli dönemin kâr marjı ve başa baş ROAS\'ı hesaplandı mı; zararına satış bilinçli mi?',
                         'Hazırlık işleri (kreatif, sayfa, e-posta, reklam kurulumu) kampanyadan geriye doğru planlandı mı?',
                         'İndirim reklamındaki önceki fiyat son 10 günün en düşük fiyatı mı; tarihler ve stok yazılı mı?'],
            'pitfalls': ['İndirimli dönemde normal dönemin ROAS hedefini korumak.',
                         'Kampanyadan bir gün önce kreatif ve açılış sayfası hazırlamak.',
                         'Uzun (14 günü geçen) kampanyalarda dönemlik ayarlamaya güvenmek.',
                         'Kampanyadan önce fiyatı yükseltip yüksek indirim göstermek.'],
            'resources': [SRC_PROMO_LAW, SRC_SEASONADJ, SRC_SALEPRICE]}}
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_products'][0]
SECTIONS.insert(_k + 1, PROMO_SECTION)

# ---------- 2026-12-14: riskler ve B planı (kullanıcı isteği) ----------
# Doğrulanan (2026-12-14): Google Arama temel güncellemeleri — Arama Durum Kontrol Paneli'nde başlangıç / bitiş, güncelleme tamamlandıktan
# sonra en az bir hafta bekleyip önceki haftayla karşılaştırma, iyileşme aylar sürebilir (developers.google.com/search/updates/core-updates).
# Google Ads hesap askıya alma (2375414): itirazlar tek tek gönderilir, çok sayıda itiraz işlenmeyebilir; askıya alınan hesap yeniden
# etkinleştirilmeden yeni hesap açılmamalı — yeni hesaplar da askıya alınabilir; sistemleri atlatma ağır ihlaldir.
SRC_CORE = R('Google Arama — Temel güncellemeler', 'https://developers.google.com/search/updates/core-updates?hl=tr',
             'Güncelleme tamamlandıktan sonra en az bir hafta bekleyip önceki haftayla karşılaştırın; iyileşmenin görünmesi aylar sürebilir.')
SRC_STATUS = R('Google Search Status Dashboard', 'https://status.search.google.com/', 'Temel güncellemelerin ve arama kesintilerinin başlangıç ve bitiş tarihleri.')
SRC_SUSP = R('Google Ads — Hesabın askıya alınması', 'https://support.google.com/google-ads/answer/2375414?hl=tr',
             'İtirazlar tek tek gönderilir; askıya alınan hesap yeniden etkinleştirilmeden açılan yeni hesaplar da askıya alınabilir.')
def RK(v, l, e, s_, x, trig, first, planb):
    return O(v, l, e, s_, x, f'{l}: tetik — {trig}; ilk 48 saat — {first}; B planı — {planb}', trig=trig, first=first, planb=planb)
RISKS = [
 RK('organic_drop', 'Organik trafik düşüşü (Google temel güncellemesi dahil)', 'Organik tıklamanın beklenmedik düşüşü.', 'Blog ya da SEO planı varsa.', 'Haftalık organik tıklama geçen yılın aynı haftasından %25 düşük.',
    'haftalık organik tıklama önceki yılın aynı haftasına göre Risk Eşikleri\'ndeki orandan fazla düşer',
    'Search Console ve GA4\'te düşüş sayfa, sorgu, cihaz ve ülkeye göre ayrılır; Google Search Status Dashboard\'da güncelleme ya da kesinti var mı bakılır; teknik kontrol (robots.txt, noindex, yönlendirme, sunucu hataları, son site yayını) yapılır',
    'teknik hata varsa hemen düzeltilir; yoksa temel güncelleme tamamlanıp en az bir hafta geçene kadar büyük içerik ve site değişikliği yapılmaz, sonra önceki haftayla karşılaştırılır; kaybedilen ticari sorgularda arama reklamı geçici olarak artırılabilir ve düşen sayfalar Fırsat Havuzu\'nda güncelleme görevi olur'),
 RK('ad_suspension', 'Reklam hesabının askıya alınması ya da reklam reddi', 'Hesap ya da önemli reklamlar durur.', 'Google, Meta ya da diğer reklam kanalı varsa.', 'Google Ads hesabı politika gerekçesiyle askıya alındı.',
    'reklam hesabı askıya alınır, ödeme ya da doğrulama nedeniyle kısıtlanır veya bir kampanyanın reklamlarının çoğu reddedilir',
    'bildirimdeki politika okunur, sorun düzeltilir ve tek bir itiraz gönderilir (Google çok sayıda itirazı işlemeyebilir); reddedilen reklam ve açılış sayfası politikaya uygun hâle getirilir',
    'askıya alma kaldırılmadan yeni hesap açılmaz (Google yeni hesapları da askıya alabilir); bütçe Bütçe Yeniden Dağıtma onayıyla diğer kanallara kaydırılır, e-posta ve organik içerik öne çekilir'),
 RK('tracking_break', 'Ölçüm kopması (etiket, onay modu, Conversions API)', 'Dönüşümler kaydedilmez ya da çift sayılır.', 'Reklam ya da dönüşüm hedefi varsa.', 'Site yayınından sonra dönüşümler 24 saattir sıfır.',
    'dönüşüm sayısı Risk Eşikleri\'ndeki süre boyunca sıfırdır ya da günlük ortalamanın yarısının altına iner / iki katına çıkar',
    'son site yayını, Google etiketi / Etiket Yöneticisi önizlemesi, Meta Test Olayları ve onay penceresi kontrol edilir; reklam panelindeki dönüşümler CRM ya da sipariş kayıtlarıyla karşılaştırılır',
    'sorun sürerken dönüşüme ya da değere göre teklif veren kampanyalarda büyük bütçe ve hedef değişikliği yapılmaz; Google Ads\'te sorunlu günler için veri hariç tutma değerlendirilir; düzeltme sonrası eksik dönem raporda işaretlenir'),
 RK('stock_out', 'Stok ya da kapasitenin bitmesi', 'Talep karşılanamaz.', 'Stoklu ürün ya da sınırlı kapasite varsa.', 'En çok satan ürün tükendi.',
    'öncelikli bir ürünün stoğu biter ya da hizmet kapasitesi dolar',
    'ürünün reklamı aynı gün durdurulur, sayfada “tükendi” ya da bekleme listesi gösterilir, ürün beslemesi güncellenir',
    'bütçe aynı ihtiyacı karşılayan diğer A öncelikli ürünlere kaydırılır; içerik ve e-posta planında ürünün yerine alternatif konur'),
 RK('competitor_price', 'Rakibin fiyat kırması ya da agresif teklif', 'Rekabet aniden sertleşir.', 'Fiyat hassas pazar ya da arama reklamı varsa.', 'Rakip %30 indirim başlattı, gösterim payımız düştü.',
    'gösterim payı ya da tıklama başı maliyet Risk Eşikleri\'nden fazla değişir veya açık artırma bilgilerinde yeni bir rakip öne çıkar',
    'Google Ads Açık Artırma Bilgileri, Reklam Şeffaflık Merkezi ve Meta Reklam Kütüphanesi\'nden rakibin teklifi ve süresi doğrulanır',
    'fiyat savaşına girilmez, hedef ROAS korunur; yanıt değer önerisiyle verilir (garanti, hizmet, teslim süresi); marj izin veriyorsa Kampanya Takvimi\'ne kısa süreli kampanya eklenir'),
 RK('cpc_spike', 'Reklam maliyetinin ani artışı', 'Aynı bütçeyle daha az tıklama.', 'Reklam varsa.', 'Arama TBM bir haftada %40 arttı.',
    'tıklama başı maliyet önceki dört haftanın ortalamasına göre Risk Eşikleri\'ndeki orandan fazla artar',
    'artışın kampanya, kelime ve cihaz kırılımı, açık artırma rakipleri ve kalite puanı incelenir',
    'düşük dönüşümlü kelimeler ve yerleşimler daraltılır, bütçe en kârlı kampanyalarda toplanır; artış kalıcıysa senaryolar ve hedefler Plan Sürümleri\'yle güncellenir'),
 RK('site_down', 'Site kesintisi ya da ciddi yavaşlama', 'Ziyaretçi siteye ulaşamaz.', 'Her planda.', 'Ödeme sayfası 30 dakikadır hata veriyor.',
    'site ya da ödeme / form sayfası Risk Eşikleri\'ndeki süreden uzun erişilemez ya da ciddi yavaşlar',
    'çalışma süresi izleme aracı ve sunucu kayıtlarıyla kesintinin kapsamı belirlenir, yazılım ekibine bildirilir',
    'kesinti sürerken açılış sayfası çalışmayan reklamlar duraklatılır, planlı paylaşım ve e-postalar ertelenir; kesinti bitince reklamlar yeniden açılır ve kayıp dönem raporda işaretlenir'),
 RK('social_reach', 'Sosyal medya erişiminin düşmesi (algoritma ya da politika)', 'Paylaşımlar eskisi kadar görünmez.', 'Sosyal medya planı varsa.', 'Instagram erişimi bir ayda yarıya indi.',
    'aylık sosyal erişim ya da etkileşim önceki üç ayın ortalamasına göre belirgin düşer',
    'hesapta kısıtlama ya da topluluk kuralı uyarısı var mı, hangi format düştü kontrol edilir',
    'erişimi koruyan formatlara ağırlık verilir, en iyi paylaşımlar ücretli tanıtımla desteklenir, kitle e-posta listesine taşınır'),
 RK('reputation', 'İtibar krizi ya da olumsuz yorum dalgası', 'Marka hakkında olumsuz gündem.', 'Her planda.', 'Bir ürün sorunu sosyal medyada yayıldı.',
    'olumsuz anma ya da yorum sayısı olağan düzeyin belirgin üstüne çıkar',
    'planlı paylaşım, e-posta ve reklamlar durdurulur; olay doğrulanır, onaylı sözcü ve açıklama metni hazırlanır',
    'yanıtlar onaylı açıklamaya göre verilir, kriz bitene kadar kampanya ve tanıtım içerikleri ertelenir; kriz sonrası değerlendirme yapılır'),
 RK('payment', 'Ödeme sorunu nedeniyle reklamların durması', 'Kart limiti ya da süresi dolar.', 'Reklam varsa.', 'Kartın süresi doldu, Meta reklamları durdu.',
    'reklam hesabında ödeme başarısız olur',
    'ödeme yöntemi güncellenir, borç kapatılır',
    'reklam hesaplarına yedek ödeme yöntemi tanımlanır; ödeme bilgisi yalnız yetkili kişide tutulur'),
]
F_RISK = [
 M('vp_risks', 'İzlenecek Riskler', 'Risks to Monitor', 'multiselect',
   'Planı bozabilecek olaylardan hangilerinin izleneceğini belirler. Her riskin tetik eşiği, ilk 48 saatte yapılacaklar ve B planı kurala yazılır; Risk Planı tablosunda sorumlu ve kontrol sıklığı girilir.',
   'Her planda.', 'Organik düşüş, reklam hesabının askıya alınması, ölçüm kopması, stok.',
   'Plan şu risklere karşı izlenir: {labels}.', [ROI, PERF, MEAS],
   RISKS,
   recommend=[{'field': 'vp_channels', 'map': {'blog': ['organic_drop', 'tracking_break', 'site_down', 'reputation'], 'social': ['social_reach', 'reputation'], 'google_ads': ['ad_suspension', 'tracking_break', 'cpc_spike', 'competitor_price', 'payment', 'site_down'], 'meta_ads': ['ad_suspension', 'tracking_break', 'cpc_spike', 'payment', 'site_down']}}]),
 M('vp_risk_limits', 'Risk Eşikleri', 'Risk Thresholds', 'matrix',
   'Riskin “olay” sayılacağı eşikler. Aylık kontrol ve uyarılar bu sayılarla çalışır; boş bırakılan eşik için önerilen değer kullanılır.',
   'Riskler seçildiyse.', 'Organik düşüş %25, dönüşüm düşüşü %30, TBM artışı %30, dönüşüm sıfır 24 saat, kesinti 15 dakika.',
   'Risk eşikleri: {rows}.', [ROI, MEAS],
   rows=[{'id': 'limit', 'label': 'Eşik'}], rowHead='Eşik',
   cols=[{'id': 'org_drop', 'label': 'Organik tıklama düşüşü', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100, 'decimals': 0, 'default': 25},
         {'id': 'conv_drop', 'label': 'Dönüşüm düşüşü', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100, 'decimals': 0, 'default': 30},
         {'id': 'cpc_up', 'label': 'TBM artışı', 'type': 'number', 'unit': '%', 'min': 0, 'max': 500, 'decimals': 0, 'default': 30},
         {'id': 'zero_h', 'label': 'Dönüşümsüz süre', 'type': 'number', 'unit': 'saat', 'min': 1, 'max': 720, 'decimals': 0, 'default': 24},
         {'id': 'down_min', 'label': 'Kesinti süresi', 'type': 'number', 'unit': 'dk', 'min': 1, 'max': 1440, 'decimals': 0, 'default': 15}],
   mxNote='Organik düşüş önceki yılın aynı haftasına, dönüşüm düşüşü ve TBM artışı önceki dört haftanın ortalamasına göre ölçülür. Boş hücrede önerilen değer (gri) kullanılır.',
   gate=GATE + [{'field': 'vp_risks', 'in': [o['value'] for o in RISKS]}]),
 M('vp_risk_plan', 'Risk Planı', 'Risk Plan', 'records',
   'Her risk için sorumlu, kontrol sıklığı ve son kontrol tarihi; tetik, ilk 48 saat ve B planı metni projeye göre düzenlenebilir. “Önerilen risk planını doldur” seçili risklerin eksik satırlarını hazır metinlerle ekler.',
   'Riskler seçildiyse.', 'Ölçüm kopması — sorumlu: dijital ölçümleme — günlük — son kontrol 10.12.',
   'Risk planı: {rows}.', [ROI, PERF, MEAS],
   columns=[{'id': 'risk', 'label': 'Risk', 'type': 'select', 'options': [{'value': o['value'], 'label': o['label']} for o in RISKS] + [{'value': 'other', 'label': 'Diğer'}]},
            {'id': 'trigger', 'label': 'Tetik', 'type': 'text', 'placeholder': 'ör. Dönüşüm 24 saat sıfır'},
            {'id': 'first48', 'label': 'İlk 48 saat', 'type': 'text', 'placeholder': 'ör. Etiket ve son yayın kontrolü'},
            {'id': 'planb', 'label': 'B planı', 'type': 'text', 'placeholder': 'ör. Bütçe değişikliği dondurulur'},
            {'id': 'owner', 'label': 'Sorumlu', 'type': 'text', 'placeholder': 'ör. Dijital ölçümleme sorumlusu'},
            {'id': 'check', 'label': 'Kontrol', 'type': 'select', 'options': [{'value': 'daily', 'label': 'Günlük'}, {'value': 'weekly', 'label': 'Haftalık'}, {'value': 'monthly', 'label': 'Aylık'}]},
            {'id': 'last', 'label': 'Son kontrol', 'type': 'date'}],
   layout='cards', summaryCols=['owner', 'check', 'last'], addLabel='Risk ekle',
   gate=GATE + [{'field': 'vp_risks', 'in': [o['value'] for o in RISKS]}]),
 M('vp_risk_rules', 'Olay Yönetimi Kuralları', 'Incident Handling Rules', 'multiselect',
   'Bir risk gerçekleştiğinde ekibin nasıl çalışacağını belirler.',
   'Riskler seçildiyse.', 'Panel uyarıları açık, olay kaydı tutulur, temel güncellemede bir hafta beklenir, reklam hesaplarında iki yönetici ve yedek ödeme.',
   'Olay yönetimi: {labels}.', [ROI, PERF],
   [O('alerts', 'Otomatik uyarılar açık (önerilen)', 'Eşik aşılınca e-posta ya da bildirim gelir.', 'Her planda.', 'Google Ads otomatik kuralları, GA4 özel analizleri, çalışma süresi izleme.',
      'Risk Eşikleri\'ne göre panel uyarıları kurulur (Google Ads kuralları ve uyarıları, GA4 özel analizleri, Meta otomatik kuralları, çalışma süresi izleme); uyarı Risk Planı\'ndaki sorumluya gider.'),
    O('wait_core', 'Temel güncellemede acele değişiklik yok (önerilen)', 'Güncelleme bitip bir hafta geçmeden büyük değişiklik yapılmaz.', 'Organik trafik izleniyorsa.', 'Düşüş güncelleme sırasında başladı → bekle, sonra karşılaştır.',
      'Organik düşüş bir Google temel güncellemesine denk geliyorsa güncelleme tamamlanıp en az bir hafta geçene kadar büyük içerik ve site değişikliği yapılmaz; sonra güncellemeden önceki haftayla sayfa ve sorgu bazında karşılaştırılır (Google Arama Merkezi önerisi).'),
    O('one_appeal', 'Askıya almada tek itiraz, yeni hesap yok (önerilen)', 'Google\'ın itiraz kuralı.', 'Reklam varsa.', 'Önce sorun düzeltilir, sonra tek itiraz.',
      'Reklam hesabı askıya alınırsa önce sorun düzeltilir, sonra tek itiraz gönderilir; askıya alma kaldırılmadan yeni reklam hesabı açılmaz (Google yeni hesapları da askıya alabilir).'),
    O('access', 'Reklam hesaplarında en az iki yönetici ve yedek ödeme (önerilen)', 'Tek kişiye bağlı erişim ve ödeme riski.', 'Reklam varsa.', 'İşletme sahibi + pazarlama sorumlusu yönetici; ikinci kart tanımlı.',
      'Her reklam hesabında ve İşletme Portföyü\'nde en az iki yönetici (biri işletmeden) ve yedek ödeme yöntemi bulunur; ayrılan çalışanın erişimi aynı gün kaldırılır.'),
    O('freeze', 'Olay sürerken bütçe ve hedef dondurulur', 'Ölçüm ya da site sorunu çözülmeden büyük değişiklik yok.', 'Akıllı teklif kullanılıyorsa.', 'Ölçüm kopukken hedef ROAS değiştirilmez.',
      'Ölçüm ya da site olayı sürerken bütçe ve hedeflerde büyük değişiklik yapılmaz; yalnız çalışmayan açılış sayfasına giden reklamlar duraklatılır.'),
    O('log', 'Olay kaydı tutulur (önerilen)', 'Her olay tarih, etki ve yapılanlarla yazılır.', 'Her planda.', 'Olay Kaydı tablosu.',
      'Her olay Olay Kaydı\'na tarih, risk, ne olduğu, etkisi, yapılanlar ve durumuyla yazılır; kapanışta öğrenilen ders eklenir.'),
    O('comms', 'İletişim şablonu hazır', 'Müşteri, ekip ve yönetim için hazır metin.', 'Site, ödeme ya da itibar riski varsa.', 'Kesinti duyurusu, gecikme e-postası.',
      'Kesinti, gecikme ve kriz için müşteri, ekip ve yönetim iletişim şablonları önceden hazırlanır ve onaylanır.'),
    O('review', 'Olay sonrası değerlendirme', 'Kök neden ve önlem.', 'Olay yaşandıysa.', 'Ölçüm kopması → yayın öncesi etiket kontrol listesi.',
      'Kapanan her olay için kök neden ve tekrarını önleyecek önlem yazılır; gerekiyorsa Risk Planı ve eşikler güncellenir.'),
    O('drill', 'Yılda bir masa başı tatbikat', 'B planları kâğıt üzerinde denenir.', 'Büyük reklam bütçesi ya da kritik kanal varsa.', 'Senaryo: Google Ads hesabı askıya alındı.',
      'Yılda bir kez seçilen bir risk senaryosu ekiple masa başında denenir; eksik görülen adımlar Risk Planı\'na yazılır.')],
   gate=GATE + [{'field': 'vp_risks', 'in': [o['value'] for o in RISKS]}],
   recommend=[{'field': 'vp_risks', 'map': {'organic_drop': ['alerts', 'wait_core', 'log'], 'ad_suspension': ['one_appeal', 'access', 'log'], 'tracking_break': ['alerts', 'freeze', 'log'], 'payment': ['access'], 'site_down': ['alerts', 'freeze', 'comms'], 'reputation': ['comms', 'log', 'review']}}]),
 M('vp_risk_log', 'Olay Kaydı', 'Incident Log', 'records',
   'Gerçekleşen risk olayları: tarih, risk, ne oldu, etkisi, yapılanlar ve durum. Aylık kontrol promptu tetiklenen riskleri “riskOlaylari” olarak verir; Plan JSON\'unu içe aktar bunları buraya ekler.',
   'Bir risk gerçekleştiyse.', '05.03 — Ölçüm kopması — site yayınından sonra form dönüşümü sıfır — 2 gün veri yok — etiket düzeltildi, veri hariç tutma — Kapandı.',
   'Olay kaydı: {rows}.', [ROI, MEAS],
   columns=[{'id': 'date', 'label': 'Tarih', 'type': 'date'},
            {'id': 'risk', 'label': 'Risk', 'type': 'select', 'options': [{'value': o['value'], 'label': o['label']} for o in RISKS] + [{'value': 'other', 'label': 'Diğer'}]},
            {'id': 'what', 'label': 'Ne oldu', 'type': 'text', 'placeholder': 'ör. Form dönüşümü sıfıra indi'},
            {'id': 'impact', 'label': 'Etki', 'type': 'text', 'placeholder': 'ör. 2 gün veri yok'},
            {'id': 'actions', 'label': 'Yapılanlar', 'type': 'text', 'placeholder': 'ör. Etiket düzeltildi'},
            {'id': 'status', 'label': 'Durum', 'type': 'select', 'options': [{'value': 'open', 'label': 'Açık'}, {'value': 'closed', 'label': 'Kapandı'}]},
            {'id': 'lesson', 'label': 'Öğrenilen', 'type': 'text', 'placeholder': 'ör. Yayın öncesi etiket kontrolü'}],
   layout='cards', summaryCols=['date', 'risk', 'status'], addLabel='Olay ekle',
   gate=GATE + [{'field': 'vp_risks', 'in': [o['value'] for o in RISKS]}]),
]
RISK_SECTION = {'id': 'vp_risk', 'name': 'Riskler ve B Planı', 'en': 'Risks & Contingency Plans', 'icon': '⚠',
  'desc': 'Planı bozabilecek olaylar: tetik eşikleri, ilk 48 saatte yapılacaklar, B planları, sorumlular ve olay kaydı',
  'guide': {'purpose': 'Yıllık plan normal koşullar için yazılır; organik trafiğin bir güncellemeyle düşmesi, reklam hesabının askıya alınması ya da ölçümün kopması planı haftalarca yanlış yöne götürebilir. Riskleri önceden tanımlamak, olay anında panik değişiklik yerine hazır adımlarla hareket etmeyi sağlar.',
            'criteria': ['Planı en çok etkileyebilecek riskler seçildi mi?',
                         'Her riskin tetik eşiği, ilk 48 saatte yapılacaklar, B planı ve sorumlusu yazılı mı?',
                         'Olay anında bütçe ve hedef değişikliği için kural var mı?',
                         'Reklam hesaplarında birden çok yönetici ve yedek ödeme yöntemi var mı?'],
            'pitfalls': ['Google temel güncellemesi sırasında sitede büyük değişiklik yapmak.',
                         'Askıya alınan reklam hesabının yerine yeni hesap açmak.',
                         'Ölçüm koptuğunda akıllı teklif kampanyalarının hedefini değiştirmek.'],
            'resources': [SRC_CORE, SRC_STATUS, SRC_SUSP]}}
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_governance'][0]
SECTIONS.insert(_k + 1, RISK_SECTION)

# ---------- 2026-12-14: kanal sorumluları ve dış kaynak (kullanıcı isteği) ----------
# Doğrulanan (2026-12-14): Google Ads yönetici hesapları (6139186) — reklam hesabında yönetim erişimi olan kullanıcı yönetici hesabıyla
# (ajans MM) bağlantıyı istediği zaman kaldırabilir; erişim düzeyleri 7476552. KVKK m. 12/2: veri sorumlusu, verileri kendi adına işleyenlerle
# güvenlik tedbirlerinden müştereken sorumludur (SRC_KVKK).
SRC_MCC = R('Google Ads — Yönetici hesapları (MM)', 'https://support.google.com/google-ads/answer/6139186?hl=tr',
            'Reklam hesabında yönetim erişimi olan kullanıcı, ajansın yönetici hesabıyla bağlantıyı istediği zaman kaldırabilir.')
SRC_GAUSER = R('Google Analytics — Kullanıcı ekleme ve rolleri', 'https://support.google.com/analytics/answer/9305788?hl=tr',
               'Ajans ve çalışanlar mülke kendi kullanıcı hesabıyla, gereken en düşük rolle eklenir.')
EXEC = [{'value': 'internal', 'label': 'İç ekip'}, {'value': 'agency', 'label': 'Ajans'}, {'value': 'freelancer', 'label': 'Serbest çalışan'},
        {'value': 'claude', 'label': 'Claude ile üretim + iç onay'}]
OWN_COLS = [{'id': 'exec', 'label': 'Kim yürütür', 'type': 'select', 'options': EXEC},
            {'id': 'who', 'label': 'Yürüten (kişi / rol)', 'type': 'text', 'placeholder': 'ör. İçerik sorumlusu'},
            {'id': 'approver', 'label': 'Onaylayan', 'type': 'text', 'placeholder': 'ör. Pazarlama yöneticisi'},
            {'id': 'informed', 'label': 'Haber verilen', 'type': 'text', 'placeholder': 'ör. Satış ekibi'},
            {'id': 'deputy', 'label': 'Yedek kişi', 'type': 'text', 'placeholder': 'ör. Sosyal medya sorumlusu'}]
_ch = [f for f in F_SCOPE if f['id'] == 'vp_channels'][0]
CH_ROWS = [{'id': o['value'], 'label': o['label'].replace(' (önerilen)', '')} for o in _ch['options']]
OUTS = ['agency', 'freelancer', 'mixed']
F_OWN = [
 M('vp_channel_owners', 'Kanal Sorumluları', 'Channel Owners', 'matrix',
   'Plana giren her kanalı kimin yürüteceğini (iç ekip, ajans, serbest çalışan ya da Claude ile üretip iç onay), kimin onaylayacağını, kime haber verileceğini ve yedek kişiyi belirler. Satırlar Plana Girecek Kanallar\'dan gelir.',
   'Plana kanal seçildiyse.', 'Blog — İç ekip — içerik sorumlusu — pazarlama yöneticisi · Google Ads — Ajans — ajans hesap yöneticisi — işletme sahibi.',
   'Kanal sorumluları: {rows}.', [PLAN, ROI],
   rows=CH_ROWS, rowsFrom='vp_channels', rowHead='Kanal', cols=OWN_COLS,
   mxNote='Kişi adı yerine rol yazabilirsiniz (ör. pazarlama yöneticisi). Ücretli reklamda yürüten ile onaylayan farklı kişi olmalıdır.'),
 M('vp_core_owners', 'Ortak İşlerin Sorumluları', 'Shared Task Owners', 'matrix',
   'Kanallardan bağımsız işlerin sorumluları: ölçüm ve etiketler, aylık rapor, bütçe onayı, hukuk onayı, veri ve CRM.',
   'Plana kanal seçildiyse.', 'Ölçüm — Serbest çalışan — analitik uzmanı · Aylık rapor — Claude ile üretim + iç onay — pazarlama yöneticisi.',
   'Ortak işlerin sorumluları: {rows}.', [PLAN, MEAS],
   rows=[{'id': 'measurement', 'label': 'Ölçüm ve etiketler'}, {'id': 'reporting', 'label': 'Aylık rapor'}, {'id': 'budget', 'label': 'Bütçe onayı'},
         {'id': 'legal', 'label': 'Hukuk onayı (iddia, indirim, karşılaştırma)'}, {'id': 'data', 'label': 'Veri ve CRM'}],
   rowHead='İş', cols=OWN_COLS),
 M('vp_owner_rules', 'Sorumluluk Kuralları', 'Ownership Rules', 'multiselect',
   'Ekibin birlikte nasıl çalışacağını belirler.',
   'Plana kanal seçildiyse.', 'Her kanalın tek sorumlusu, yedek kişi, haftalık kısa toplantı, aylık değerlendirme.',
   'Sorumluluk kuralları: {labels}.', [PLAN],
   [O('one_owner', 'Her kanalın tek sorumlusu (önerilen)', 'Bir kanalın sonucundan tek kişi sorumludur.', 'Her planda.', 'Google Ads sonucu ajans hesap yöneticisinde, onay işletme sahibinde.',
      'Her kanalın sonucundan Kanal Sorumluları\'nda “Yürüten” olarak yazılan tek kişi ya da rol sorumludur; birden çok kişi çalışsa da hesap verecek kişi tektir.'),
    O('four_eyes', 'Ücretli reklamda yürüten ve onaylayan farklı (önerilen)', 'Bütçe ve kampanya değişikliği ikinci göz ister.', 'Reklam varsa.', 'Ajans kurar, işletme sahibi onaylar.',
      'Ücretli reklam kanallarında kampanya açma, bütçe ve hedef değişikliğini yürüten ile onaylayan farklı kişidir; onay Plan Onayı ve Bütçe Yeniden Dağıtma kurallarıyla verilir.'),
    O('deputy', 'Her kanalın yedek kişisi', 'İzin ve ayrılışta iş durmaz.', 'Ekip birden çok kişiyse.', 'Yedek kişi hesaplara erişebilir ve haftalık işleri bilir.',
      'Her kanalın yedek kişisi vardır; yedek, kanalın hesaplarına erişebilir ve haftalık işleri bilir; sorumlu ayrılınca devir yazılı yapılır.'),
    O('weekly_sync', 'Haftalık kısa toplantı', 'Bu haftanın içerik, reklam ve sorunları.', 'Birden çok kişi ya da ajans varsa.', 'Pazartesi 30 dakika.',
      'Haftada bir kısa toplantıda bu haftanın içerik ve reklam işleri, açık risk olayları ve onay bekleyen işler konuşulur; kararlar yazılır.'),
    O('monthly_review', 'Aylık değerlendirme (önerilen)', 'Aylık kontrol raporu sorumlularla birlikte okunur.', 'Her planda.', 'Ayın ilk haftası, aylık kontrol raporu üzerinden.',
      'Aylık kontrol raporu her kanalın sorumlusuyla birlikte değerlendirilir; her sorumluya o kanalın yapılacaklar listesi verilir.'),
    O('access_review', 'Erişimler 3 ayda bir gözden geçirilir', 'Kim hangi hesaba erişiyor?', 'Birden çok kişi ya da dış kaynak varsa.', 'Ayrılan çalışan ve bitmiş ajans erişimi kaldırılır.',
      'Reklam, analitik, Search Console, etiket yöneticisi, sosyal medya ve CRM erişimleri 3 ayda bir gözden geçirilir; ayrılan kişinin ve sözleşmesi biten dış kaynağın erişimi aynı gün kaldırılır.'),
    O('capacity', 'İş yükü kapasiteyle karşılaştırılır', 'İçerik Planlama › Hukuk & İş Gücü\'ndeki saatlerle.', 'İç ekip yürütüyorsa.', 'Haftalık iş yükü rol kapasitesini aşıyorsa iş dış kaynağa ya da sonraki haftaya.',
      'İç ekibin yürüttüğü kanalların iş yükü İçerik Planlama › Hukuk & İş Gücü\'ndeki kapasiteyle karşılaştırılır; aşılıyorsa iş dış kaynağa verilir ya da plan sıklığı düşürülür.')],
   recommend=[{'field': 'vp_channels', 'map': {c: ['one_owner', 'monthly_review'] for c in ['blog', 'social', 'email', 'youtube']}},
              {'field': 'vp_channels', 'map': {c: ['one_owner', 'four_eyes', 'monthly_review', 'access_review'] for c in ['google_ads', 'meta_ads', 'linkedin_ads', 'tiktok_ads', 'microsoft_ads']}}]),
 M('vp_outsource', 'Dış Kaynak Kullanımı', 'Outsourcing', 'select',
   'Planın bir kısmının ajans ya da serbest çalışanlara verilip verilmeyeceği. Dış kaynak seçilirse sözleşme ve erişim kuralları açılır.',
   'Plana kanal seçildiyse.', 'Reklamlar ajansta, içerik serbest çalışanda.',
   'Dış kaynak kullanımı: {label}.', [PLAN],
   [O('none', 'Kullanılmayacak', 'Bütün işler iç ekipte.', 'Ekip yeterliyse.', 'Bütün kanallar iç ekipte.', 'Planın bütün işleri iç ekip tarafından yürütülür.'),
    O('agency', 'Ajans', 'Bir ya da birden çok kanal ajansa verilir.', 'Reklam ya da içerik ajansla yürütülecekse.', 'Google ve Meta reklamları ajansta.', 'Planın bazı kanalları ajans tarafından yürütülür; ajans yalnız Kanal Sorumluları\'nda “Ajans” yazan işleri yapar.'),
    O('freelancer', 'Serbest çalışan', 'Tek tek işler serbest çalışanlara.', 'İçerik, tasarım ya da ölçüm işi dışarıdan alınacaksa.', 'Blog yazıları serbest yazarda.', 'Planın bazı işleri serbest çalışanlar tarafından yürütülür.'),
    O('mixed', 'Ajans ve serbest çalışan', 'İkisi birlikte.', 'Birden çok dış kaynak varsa.', 'Reklam ajansta, tasarım serbest çalışanda.', 'Planın bazı kanalları ajans, bazı işleri serbest çalışanlar tarafından yürütülür; iş bölümü Kanal Sorumluları\'ndadır.')]),
 M('vp_agency_rules', 'Dış Kaynak Sözleşmesi ve Erişim Kuralları', 'Outsourcing Contract & Access Rules', 'multiselect',
   'Ajans ya da serbest çalışanla yapılacak sözleşmede ve hesap erişiminde uyulacak kurallar. Hukuki metin değildir; sözleşme hukuk birimiyle yazılır.',
   'Ajans ya da serbest çalışan kullanılacaksa.', 'Hesaplar işletmede, ajans kullanıcı olarak eklenir; sözleşme bitince veri ve kaynak dosyalar iade.',
   'Dış kaynakla çalışırken: {labels}.', [PLAN, REG],
   [O('ownership', 'Hesaplar işletmenin (önerilen)', 'Reklam, analitik, Search Console, etiket ve sosyal hesaplar işletme adına.', 'Her dış kaynakta.', 'Google Ads hesabı işletmenin, ajans yönetici hesabıyla bağlı.',
      'Reklam hesapları, Google Analytics, Search Console, etiket yöneticisi, Meta İşletme Portföyü ve sosyal medya hesapları işletme adına açılır ve işletmede kalır; dış kaynak bunlara kendi kullanıcısıyla, iş ortağı ya da Google Ads yönetici hesabı (MM) bağlantısıyla erişir. İşletmede yönetici erişimi olan kişi bağlantıyı istediği zaman kaldırabilir.'),
    O('least_access', 'Gereken en düşük yetki (önerilen)', 'Dış kaynak yalnız işine yetecek rolle eklenir.', 'Her dış kaynakta.', 'İçerik yazarı yalnız CMS\'te yazar rolünde.',
      'Dış kaynak her hesaba yalnız işini yapmaya yetecek en düşük rolle eklenir; yönetici yetkisi ve ödeme bilgisi işletmede kalır.'),
    O('separate_billing', 'Hizmet ücreti ve reklam harcaması ayrı', 'Reklam harcaması doğrudan işletmenin ödeme yöntemiyle.', 'Ajans reklam yönetiyorsa.', 'Ajans faturası yalnız hizmet bedeli.',
      'Reklam harcaması işletmenin reklam hesabındaki ödeme yönteminden ödenir; ajans hizmet bedeli ayrı faturalanır ve aylık raporda harcama ile hizmet bedeli ayrı gösterilir.'),
    O('budget_approval', 'Bütçe ve hedef değişikliği yazılı onayla (önerilen)', 'Dış kaynak bütçeyi kendi başına artırmaz.', 'Ajans reklam yönetiyorsa.', 'Plan Onayı eşiğini aşan değişiklik onaysız yapılmaz.',
      'Dış kaynak bütçe, hedef ROAS / EBM ve yeni kampanya kararlarını Plan Onayı ve Bütçe Yeniden Dağıtma kurallarına göre yazılı onayla uygular.'),
    O('reporting', 'Aylık rapor biçimi ve tarihi', 'Rapor aylık kontrol biçiminde ve günde gelir.', 'Her dış kaynakta.', 'Her ayın 5\'ine kadar, plan-performans.json alanlarıyla.',
      'Dış kaynak her ayın belirlenen gününe kadar bu menünün aylık kontrol biçiminde (plan-performans.json alanları dahil) rapor verir; ham veri işletmenin hesaplarında kalır.'),
    O('ip', 'İçerik ve kreatif hakları işletmede', 'Telif ve kullanım hakları, kaynak dosyalar.', 'İçerik ya da kreatif dışarıda üretilecekse.', 'Tasarımların açık kaynak dosyaları teslim edilir.',
      'Dış kaynağın ürettiği metin, görsel, video ve kreatiflerin kullanım hakları işletmeye geçer; kaynak dosyalar teslim edilir; lisanslı içerikte (stok görsel, müzik, yazı tipi) lisans sahibi ve süresi yazılır.'),
    O('data_return', 'Sözleşme bitince devir', 'Veri, rapor, besleme ve erişim devri.', 'Her dış kaynakta.', 'Kampanya yapısı, negatif listeler, raporlar ve kaynak dosyalar teslim.',
      'Sözleşme bitince kampanya yapısı, negatif listeler, ürün beslemesi, raporlar, içerik ve kaynak dosyalar teslim edilir; dış kaynağın erişimleri aynı gün kaldırılır.'),
    O('kvkk', 'Kişisel veri işleme sözleşmesi', 'Dış kaynak kişisel veri görüyorsa.', 'CRM, müşteri listesi ya da form verisi paylaşılacaksa.', 'Müşteri listesi yükleyen ajansla veri işleme sözleşmesi.',
      'Dış kaynak kişisel veriye erişiyorsa veri işleyen olarak sözleşme yapılır; işletme, verinin kendi adına işlenmesinde güvenlik tedbirlerinden dış kaynakla birlikte sorumludur (KVKK m. 12/2); dış kaynak yurt dışındaysa aktarım kuralları uygulanır.'),
    O('sla', 'Yanıt süresi', 'Normal işte ve olay anında.', 'Ajans reklam ya da site yönetiyorsa.', 'Olay anında 4 saat, normal işte 1 iş günü.',
      'Dış kaynağın normal işlerde ve risk olaylarında yanıt süresi sözleşmede yazılır; Riskler ve B Planı\'ndaki ilk 48 saat adımlarına dış kaynak da uyar.'),
    O('no_subcontract', 'Onaysız alt yüklenici yok', 'İş başka kişiye devredilmez.', 'Her dış kaynakta.', 'Ajans içeriği başka bir serbest yazara veremez.',
      'Dış kaynak işletmenin yazılı onayı olmadan işi başkasına devretmez; devrederse aynı kurallar alt yükleniciye de uygulanır.')],
   gate=GATE + [{'field': 'vp_outsource', 'in': OUTS}],
   recommend=[{'field': 'vp_outsource', 'map': {'agency': ['ownership', 'least_access', 'separate_billing', 'budget_approval', 'reporting', 'data_return'], 'freelancer': ['ownership', 'least_access', 'ip', 'data_return'], 'mixed': ['ownership', 'least_access', 'separate_billing', 'budget_approval', 'reporting', 'ip', 'data_return']}}]),
]
OWN_SECTION = {'id': 'vp_owners', 'name': 'Kanal Sorumluları ve Dış Kaynak', 'en': 'Channel Owners & Outsourcing', 'icon': '☺',
  'desc': 'Her kanalı kimin yürüteceği, kimin onaylayacağı, kime haber verileceği; ajans ya da serbest çalışanla sözleşme ve erişim kuralları',
  'guide': {'purpose': 'Plan, her işin bir sahibi olduğunda uygulanır. Kanalın sorumlusu, onaylayanı ve yedeği yazılı değilse işler araya düşer; ajans kullanılıyorsa hesapların ve verinin kimde kalacağı baştan belirlenmezse ayrılıkta kampanya geçmişi ve erişim kaybedilir.',
            'criteria': ['Plana giren her kanalın yürüteni ve onaylayanı yazılı mı?',
                         'Ücretli reklamda yürüten ile onaylayan farklı kişi mi?',
                         'Reklam, analitik ve sosyal hesaplar işletmenin adına mı, dış kaynak kendi kullanıcısıyla mı erişiyor?',
                         'Sözleşme bitince veri, kaynak dosya ve erişim devri tanımlı mı?'],
            'pitfalls': ['Reklam hesabının ajansın adına açılması.',
                         'Bütün kanalları tek kişiye verip kapasiteyi hesaba katmamak.',
                         'Ayrılan çalışanın ya da bitmiş ajansın erişimini kaldırmayı unutmak.'],
            'resources': [SRC_MCC, SRC_GAUSER, SRC_KVKK]}}
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_risk'][0]
SECTIONS.insert(_k + 1, OWN_SECTION)

# ---------- 2026-12-14: Google reklam metinlerinin yenilenmesi (kullanıcı isteği) ----------
# Doğrulanan (2026-12-14, Türkçe Google Ads yardım sayfaları): duyarlı arama reklamında en çok 15 başlık ve 4 açıklama (7684791, 9921843);
# her reklamda görünmesi gereken metin Başlık 1, Başlık 2 ya da Açıklama 1'e sabitlenir (7684791); öğe raporunda “Performans etiketi” sütununun
# desteği sonlandırıldı, yerine tam istatistikler var; performans öğe düzeyinde değil öğe grubu / kampanya düzeyinde değerlendirilir, öğe
# düzeyindeki TO / TBM / EBM / ROAS yalnız yön gösterir; öğeleri değiştirmeden önce en çok sayıda çeşitli öğeyle “Mükemmel” reklam gücü hedeflenir (9564897).
SRC_RSA = R('Google Ads — Duyarlı arama ağı reklamları', 'https://support.google.com/google-ads/answer/7684791?hl=tr',
            'En çok 15 başlık ve 4 açıklama; her reklamda görünmesi gereken metin Başlık 1, Başlık 2 ya da Açıklama 1\'e sabitlenir.')
SRC_ASSETREP = R('Google Ads — Reklam düzeyinde öğe raporu', 'https://support.google.com/google-ads/answer/9564897?hl=tr',
                 '“Performans etiketi” sütunu kalktı; öğe grubu / kampanya düzeyinde değerlendirin, öğe düzeyindeki oranlar yalnız yön gösterir; önce “Mükemmel” reklam gücü.')
SRC_ADSTR = R('Google Ads — Duyarlı arama reklamlarında reklam gücü', 'https://support.google.com/google-ads/answer/9921843?hl=tr',
              'Reklam gücü öğe çeşitliliğini, anahtar kelime alaka düzeyini ve başlık / açıklama sayısını değerlendirir.')
F_GREFRESH = [
 M('vp_g_refresh', 'Reklam Metni Yenileme Sıklığı', 'Ad Copy Refresh', 'select',
   'Google arama ve Performance Max reklamlarının başlık, açıklama ve görsellerinin ne sıklıkla gözden geçirilip yenileneceğini belirler. Meta\'daki Kreatif Yenileme Sıklığı\'nın Google karşılığıdır.',
   'Google Ads planlanıyorsa.', 'Üç ayda bir gözden geçirme; kampanya dönemlerinde dönemsel başlıklar.',
   'Google reklam metinlerinin gözden geçirilme sıklığı: {label}.', [SEM, PERF],
   [O('monthly', 'Ayda bir', 'Yüksek bütçe, çok kampanya ya da hızlı değişen teklifler.', 'Aylık harcama yüksek, teklifler sık değişiyor.', 'Her ayın ilk haftası.',
      'Her ay öğe grubu ve kampanya düzeyindeki sonuçlar gözden geçirilir; değişiklik yalnız yeterli veri birikmiş reklamlarda yapılır.'),
    O('quarterly', 'Üç ayda bir (önerilen)', 'Çoğu hesap için.', 'Orta bütçe, sabit teklif.', 'Ocak, nisan, temmuz, ekim.',
      'Üç ayda bir öğe grubu ve kampanya düzeyindeki sonuçlar gözden geçirilir; en zayıf öğeler değiştirilir, yeni teklif ve kanıtlar eklenir.'),
    O('on_change', 'Yalnız teklif, fiyat ya da sayfa değişince', 'Düzenli yenileme yok.', 'Küçük bütçe, az veri.', 'Fiyat değişince başlıklar güncellenir.',
      'Reklam metinleri düzenli yenilenmez; fiyat, teklif, ürün ya da açılış sayfası değişince aynı gün güncellenir.')],
   gate=G_GATE),
 M('vp_g_refresh_rules', 'Reklam Metni Yenileme Kuralları', 'Ad Copy Refresh Rules', 'multiselect',
   'Google reklam metinlerinin nasıl değerlendirilip yenileneceğini belirler. Google öğe raporundaki “Performans etiketi” (Düşük / İyi / En iyi) sütununu kaldırdı; değerlendirme tam istatistiklerle ve reklam / kampanya düzeyinde yapılır.',
   'Google Ads planlanıyorsa.', 'Önce 15 başlık ve 4 açıklamaya tamamla, kampanya düzeyinde değerlendir, bir seferde en çok 2–3 öğe değiştir.',
   'Google reklam metinleri şu kurallarla yenilenir: {labels}.', [SEM, PERF],
   [O('fill_max', 'Önce öğe sayısı tamamlanır (önerilen)', '15 başlık ve 4 açıklama, “Mükemmel” reklam gücü.', 'Her arama kampanyasında.', '9 başlıklı reklama 6 yeni ve farklı başlık eklenir.',
      'Öğe değiştirmeden önce duyarlı arama reklamı en çok 15 başlık ve 4 açıklamaya, birbirinden farklı mesajlarla tamamlanır ve “Mükemmel” reklam gücü hedeflenir (Google önerisi).'),
    O('group_level', 'Değerlendirme reklam ve kampanya düzeyinde (önerilen)', 'Öğe düzeyindeki oranlar yalnız yön gösterir.', 'Her kampanyada.', 'Başlık değişikliğinin etkisi reklam grubunun dönüşümüne bakılarak ölçülür.',
      'Yenileme kararı öğe tek başına değil reklam, öğe grubu ve kampanya düzeyindeki dönüşüm ve değere bakılarak verilir; öğe düzeyindeki tıklama oranı, TBM, EBM ve ROAS yalnız yön gösterir çünkü öğeler birlikte gösterilir.'),
    O('few_at_once', 'Bir seferde en çok 2–3 öğe', 'Değişikliğin etkisi ölçülebilsin.', 'Her yenilemede.', 'Aynı ay içinde en çok 3 başlık değişir.',
      'Bir yenilemede bir reklamda en çok 2–3 öğe değiştirilir; değişiklik tarihi kaydedilir ve etkisi en az iki hafta sonra önceki dönemle karşılaştırılır.'),
    O('pin_min', 'Sabitleme yalnız zorunlu metinde', 'Marka adı, yasal ifade gibi.', 'Zorunlu ifade varsa.', 'Yasal uyarı Açıklama 1\'e sabitlenir, diğerleri serbest.',
      'Yalnız her reklamda görünmesi zorunlu metin (yasal ifade, zorunlu marka adı) Başlık 1, Başlık 2 ya da Açıklama 1\'e sabitlenir; diğer başlık ve açıklamalar serbest bırakılır.'),
    O('seasonal', 'Dönemsel başlıklar kampanya takvimine göre', 'Kampanya ve özel gün başlıkları eklenir, bitince kaldırılır.', 'Kampanya takvimi ya da özel gün varsa.', 'Sezon indirimi başlığı 20–26 Kasım arası.',
      'Kampanya Takvimi ve özel günler için dönemsel başlık ve açıklamalar kampanya başlamadan eklenir (gerekirse geri sayım ya da dönemsel reklam), kampanya bitince aynı gün kaldırılır; indirim ifadeleri indirim reklamı kurallarına uyar.'),
    O('pmax_assets', 'Performance Max görselleri ve videoları da yenilenir', 'Öğe gruplarının görsel ve videoları aynı sıklıkla.', 'Performance Max varsa.', 'Her çeyrek yeni ürün görseli ve kısa video.',
      'Performance Max öğe gruplarının metin, görsel ve videoları aynı sıklıkla gözden geçirilir; değerlendirme öğe grubu düzeyindeki dönüşüm ve değere göre yapılır.'),
    O('from_winners', 'Yeni metinler kazanan mesajlardan türetilir', 'Arama terimleri, en iyi açılış sayfası ve sosyal kanıttan.', 'Reklam geçmişi varsa.', 'Dönüşüm getiren arama terimi başlığa alınır.',
      'Yeni başlık ve açıklamalar dönüşüm getiren arama terimlerinden, en iyi çalışan açılış sayfası mesajından, yorum ve kanıtlardan türetilir; rakip adı ve kanıtsız üstünlük iddiası kullanılmaz.')],
   gate=G_GATE,
   recommend=[{'field': 'vp_g_refresh', 'map': {'monthly': ['fill_max', 'group_level', 'few_at_once', 'seasonal'], 'quarterly': ['fill_max', 'group_level', 'few_at_once', 'seasonal'], 'on_change': ['fill_max', 'group_level']}}]),
]
_ix = [k for k, f in enumerate(F_GOOGLE) if f['id'] == 'vp_pmax'][0]
F_GOOGLE[_ix + 1:_ix + 1] = F_GREFRESH
_gs = [x for x in SECTIONS if x['id'] == 'vp_google'][0]
_gs['guide']['resources'] = _gs['guide'].get('resources', []) + [SRC_RSA, SRC_ASSETREP, SRC_ADSTR]
_gs['guide']['pitfalls'] = _gs['guide'].get('pitfalls', []) + ['Reklam metnini öğe düzeyindeki tıklama oranına bakarak sık sık değiştirmek; öğeler birlikte gösterildiği için bu oranlar yalnız yön gösterir.']

# ---------- 2026-12-14: organikte üst sıradaki kelimelerde reklam (kullanıcı isteği) ----------
# Doğrulanan (2026-12-14): Google Ads “Ücretli ve organik arama raporu” Search Console hesabının Google Ads'e bağlanmasını gerektirir
# (support.google.com/google-ads/answer/3097241). Karar ölçümü 12. menü › Reklam Katkısı Testleri'ndeki “marka kampanyasını durdurma”
# ve bölge deneyi testlerine bağlanır.
SRC_PAIDORG = R('Google Ads — Ücretli ve organik arama sonuçlarını ölçme', 'https://support.google.com/google-ads/answer/3097241?hl=tr',
                'Ücretli ve organik arama raporu için Search Console hesabı Google Ads\'e bağlanmalıdır.')
F_PAIDORG = [
 M('vp_paid_organic', 'Organikte Üst Sıradaki Kelimelerde Reklam', 'Paid Ads on Top Organic Keywords', 'select',
   'Organik sonuçlarda zaten üst sırada olan kelimelerde (özellikle marka aramalarında) arama reklamının sürüp sürmeyeceğini belirler. Reklam, organik tıklamanın bir kısmını üstlenebilir; ama rakip aynı kelimede reklam veriyorsa ya da sonuç sayfası reklam ve alışveriş bloklarıyla doluysa organik sonuç aşağıda kalır.',
   'Google arama reklamı ve organik görünürlük birlikteyse.', 'Marka aramasında organik 1. sıra; rakip markamızda reklam vermiyor → bölge deneyiyle test, sonuca göre bütçe azaltılır.',
   'Organikte üst sıradaki kelimelerde arama reklamı: {label}.', [SEM, SEOM, ROI],
   [O('test', 'Teste göre karar (önerilen)', 'Reklamın katkısı ölçülmeden kesilmez de sürdürülmez de.', 'Marka ve üst sıradaki ticari kelimelerde harcama belirginse.', 'Marka kampanyası iki hafta bazı bölgelerde durdurulur, toplam tıklama karşılaştırılır.',
      'Organik sırası eşiğin içindeki kelimelerde reklamın katkısı Reklam Katkısı Testleri\'ndeki marka kampanyasını durdurma ya da bölge deneyiyle ölçülür; reklam ve organik toplam tıklama ve dönüşümde anlamlı kayıp yoksa reklam bütçesi azaltılır, kayıp varsa reklam sürer.'),
    O('brand_keep', 'Marka kelimelerinde sürer, diğerlerinde azaltılır', 'Marka koruması.', 'Rakipler marka adında reklam veriyorsa ya da marka sonuç sayfası kalabalıksa.', 'Marka kampanyası açık; organik 1. sıradaki ticari kelimede teklif düşürülür.',
      'Marka kelimelerinde reklam sürer (rakip reklamlarına karşı ve sayfanın üstünü korumak için); organik sırası eşiğin içindeki marka dışı kelimelerde reklam bütçesi ya da teklif kademeli azaltılır.'),
    O('reduce', 'Organikte üst sıradaysa reklam azaltılır', 'Organik zaten tıklama getiriyor.', 'Bütçe kısıtlıysa ve rakip reklamı yoksa.', 'Organik sıra 1–3 → teklif %50 düşürülür.',
      'Organik sırası eşiğin içindeki kelimelerde reklam bütçesi ya da teklifi kademeli azaltılır; toplam tıklama ve dönüşüm düşerse eski düzeye dönülür.'),
    O('keep_all', 'Reklam sürer (sonuç sayfasını kaplama)', 'Hem reklam hem organik sonuç.', 'Rekabet yoğun, kâr marjı reklamı karşılıyor.', 'Reklam ve organik sonuç aynı sayfada.',
      'Organik sırası ne olursa olsun reklam sürer; amaç sonuç sayfasında hem reklam hem organik sonuçla görünmektir; karar yılda bir test ya da ücretli ve organik raporuyla gözden geçirilir.')],
   gate=G_GATE),
 M('vp_paid_org_rank', 'Üst Sıra Eşiği', 'Top Organic Rank Threshold', 'number',
   'Organik ortalama sırası bu sayı ve daha iyi olan kelimeler “üst sırada” sayılır. Ortalama sıra Search Console\'dan, mobil ve masaüstü ayrı bakılarak alınır.',
   'Organikte Üst Sıradaki Kelimelerde Reklam kararı verildiyse.', '3: ortalama sırası 1–3 olan kelimeler.',
   'Organik ortalama sırası {value} ve daha iyi olan kelimeler üst sırada sayılır.', [SEOM, SEM],
   min=1, max=10, decimals=0, default=3, gate=G_GATE + [{'field': 'vp_paid_organic', 'in': ['test', 'brand_keep', 'reduce']}]),
 M('vp_paid_organic_rules', 'Ücretli ve Organik Birlikte Değerlendirme', 'Paid & Organic Evaluation Rules', 'multiselect',
   'Organikte üst sıradaki kelimelerde reklam kararının nasıl verilip izleneceğini belirler.',
   'Organikte Üst Sıradaki Kelimelerde Reklam kararı verildiyse.', 'Ücretli ve organik raporu, toplam tıklamayla değerlendirme, rakip kontrolü, kademeli azaltma.',
   'Ücretli ve organik birlikte şöyle değerlendirilir: {labels}.', [SEM, SEOM, ROI],
   [O('report', 'Ücretli ve organik arama raporu (önerilen)', 'Search Console Google Ads\'e bağlanır.', 'Her planda.', 'Aynı sorguda reklam ve organik tıklamalar yan yana.',
      'Search Console Google Ads\'e bağlanır ve “Ücretli ve organik arama” raporuyla aynı sorgularda reklam ve organik tıklamalar birlikte izlenir.'),
    O('total', 'Karar toplam tıklama ve dönüşümle (önerilen)', 'Yalnız reklam tıklamasına bakılmaz.', 'Her planda.', 'Reklam kapandı, organik tıklama arttı, toplam aynı → reklam gereksiz.',
      'Reklamı azaltma ya da sürdürme kararı reklam ve organik toplam tıklama, dönüşüm ve değere göre verilir; yalnız reklam tıklamasının düşmesi kayıp sayılmaz.'),
    O('competitors', 'Rakip reklamı kontrol edilir (önerilen)', 'Rakip markamızda ya da kelimemizde reklam veriyor mu?', 'Rekabet varsa.', 'Açık Artırma Bilgileri\'nde rakip marka aramasında görünüyor → marka reklamı sürer.',
      'Azaltmadan önce Açık Artırma Bilgileri ve Reklam Şeffaflık Merkezi\'yle rakiplerin aynı kelimede reklam verip vermediği kontrol edilir; rakip reklamı varsa marka kelimelerinde reklam sürer.'),
    O('serp', 'Sonuç sayfasının görünümü kontrol edilir', 'Reklam, alışveriş ve yapay zekâ blokları organiği aşağı itiyor mu?', 'Ticari kelimelerde.', 'Organik 1. sonuç ekranın altında kalıyor → reklam sürer.',
      'Kelimenin sonuç sayfasında reklam, alışveriş, harita ya da yapay zekâ yanıtı blokları organik sonucu aşağı itiyorsa üst sıra eşiği içinde olsa da reklam sürer; kontrol mobil ve masaüstünde ayrı yapılır.'),
    O('step_down', 'Azaltma kademeli ve geri alınabilir (önerilen)', 'Önce teklif ya da bütçe yarıya, sonra izleme.', 'Azaltma seçildiyse.', '%50 azalt, 3 hafta izle, toplam düşmediyse devam.',
      'Azaltma kademeli yapılır (önce teklif ya da bütçe %50), en az 3 hafta toplam tıklama ve dönüşüm izlenir; düşüş varsa eski düzeye dönülür, yoksa bir sonraki adıma geçilir; değişiklik Bütçe Kaydırma Kaydı\'na yazılır.'),
    O('brand_floor', 'Marka kampanyası düşük bütçeyle açık kalır', 'Rakip saldırısında hızlı açılmak için.', 'Marka reklamı azaltılıyorsa.', 'Günlük küçük bütçe, yalnız tam eşleme.',
      'Marka reklamı azaltılsa da kampanya düşük bütçeyle ve yalnız tam eşlemeyle açık kalır; rakip reklamı görülünce aynı gün eski düzeye döner.'),
    O('organic_drop', 'Organik sıra düşerse reklam geri gelir', 'Eşiğin dışına çıkan kelimede.', 'Azaltma yapıldıysa.', 'Ortalama sıra 2 → 6 → reklam eski düzeyine döner.',
      'Organik ortalama sırası eşiğin dışına çıkan kelimede reklam eski düzeyine döndürülür; aylık kontrol bu kelimeleri listeler.')],
   gate=G_GATE + [{'field': 'vp_paid_organic', 'in': ['test', 'brand_keep', 'reduce', 'keep_all']}],
   recommend=[{'field': 'vp_paid_organic', 'map': {'test': ['report', 'total', 'competitors', 'step_down'], 'brand_keep': ['report', 'total', 'competitors', 'step_down', 'organic_drop'], 'reduce': ['report', 'total', 'competitors', 'step_down', 'brand_floor', 'organic_drop'], 'keep_all': ['report', 'serp']}}]),
]
_ix = [k for k, f in enumerate(F_GOOGLE) if f['id'] == 'vp_g_refresh_rules'][0]
F_GOOGLE[_ix + 1:_ix + 1] = F_PAIDORG
_gs = [x for x in SECTIONS if x['id'] == 'vp_google'][0]
_gs['guide']['resources'] = _gs['guide'].get('resources', []) + [SRC_PAIDORG]
_gs['guide']['pitfalls'] = _gs['guide'].get('pitfalls', []) + ['Organikte 1. sıradayız diye marka reklamını rakip reklamlarını kontrol etmeden ve toplam tıklamayı ölçmeden kapatmak.']

# ---------- 2026-12-15: yönetici özeti (kullanıcı isteği) ----------
_st = [f for f in F_REP if f['id'] == 'vp_stages'][0]
_im = [k for k, o in enumerate(_st['options']) if o['value'] == 'merge'][0]
_st['options'].insert(_im + 1, O('summary', 'Yönetici özeti (önerilen)', 'Planı onaylayacak kişi için tek sayfalık özet: hedefler, bütçe, kampanyalar, en büyük fırsatlar ve riskler, karar bekleyenler.', 'Planı onaylayacak biri varsa.', 'yonetici-ozeti.md.', ''))
SUM_PARTS = [
 O('goals', 'Hedefler ve beklenen sonuç (önerilen)', 'Yıllık sayısal hedefler ve plan sonunda beklenen.', 'Her özette.', 'Organik dönüşüm 900, reklam ROAS 4.', 'Yıllık hedefler ve planın beklenen sonucu (tahminse aralık ve varsayım).'),
 O('budget', 'Yıllık bütçe ve dağılımı (önerilen)', 'Kanal ve ay bazında toplam.', 'Her özette.', 'Yıllık 540.000 TL: Google %55, Meta %35, etkinlik %10.', 'Yıllık toplam bütçe, kanal payları ve en yoğun aylar; enflasyon ayarı varsa ayarlı toplam.'),
 O('channels', 'Kanalların rolü', 'Her kanalın planda ne işe yaradığı.', 'Birden çok kanal varsa.', 'Blog: ticari aramalarda görünürlük; Meta: kategori talebi.', 'Kanal başına bir cümlelik rol ve beklenen katkı.'),
 O('products', 'Öne çıkan ürün ve hizmetler', 'A öncelikli ürünler.', 'Ürün öncelikleri girildiyse.', 'Hizmet A ve Hizmet B öncelikli.', 'Planın öne çıkardığı A öncelikli ürün / hizmetler ve gerekçesi.'),
 O('campaigns', 'Önemli kampanya ve lansmanlar (önerilen)', 'Kampanya takvimindeki büyük dönemler.', 'Kampanya takvimi varsa.', 'Kasım sezon sonu indirimi, mart lansmanı.', 'Yılın önemli kampanya, indirim ve lansman tarihleri ve beklenen etkisi.'),
 O('opportunities', 'En büyük 5 fırsat', 'Fırsat raporundaki en yüksek puanlılar.', 'Fırsat raporu üretildiyse.', '“… fiyatları” kelimesinde 4. sıradan ilk 3\'e.', 'Fırsat raporundaki en yüksek puanlı 5 fırsat ve tahmini aylık değeri.'),
 O('risks', 'En büyük 3 risk ve B planı (önerilen)', 'Riskler ve B Planı\'ndan.', 'Riskler seçildiyse.', 'Ölçüm kopması → bütçe dondurulur.', 'En büyük 3 risk, tetiği ve B planı.'),
 O('owners', 'Sorumlular', 'Kanal ve ortak iş sorumluları.', 'Sorumlular girildiyse.', 'Google Ads: ajans, onay: işletme sahibi.', 'Kanal ve ortak işlerin sorumluları ve onaylayanları.'),
 O('decisions', 'Karar bekleyenler (önerilen)', 'Onay ya da bilgi bekleyen konular.', 'Her özette.', 'Planlama kuru girilmedi; hukuk onayı bekleyen 2 reklam metni.', 'Yöneticinin karar vermesi ya da bilgi vermesi gereken konular, son tarih önerisiyle.'),
 O('kpis', 'Aylık takip göstergeleri', 'Her ay bakılacak 5–7 sayı.', 'Plan yürürlüğe girecekse.', 'Organik dönüşüm, reklam ROAS, lead sayısı.', 'Her ay izlenecek 5–7 gösterge ve hedefleri.'),
 O('scenarios', 'Bütçe senaryoları', 'Düşük / orta / yüksek bütçe ve tahmini sonuç.', 'Senaryolar seçildiyse.', 'Orta senaryo: aylık 45.000 TL, ~120 dönüşüm.', 'Bütçe senaryoları ve önerilen senaryo.'),
]
F_SUMMARY = [
 M('vp_summary_parts', 'Yönetici Özetinin İçeriği', 'Executive Summary Contents', 'multiselect',
   'Yönetici özetinde hangi başlıkların yer alacağını belirler. Seçilmezse önerilen başlıklar kullanılır. Cortex kararlardan hemen bir özet üretir; Claude ise plan dosyaları hazır olunca sayılarla tamamlar.',
   'Planı onaylayacak biri varsa.', 'Hedefler, bütçe, önemli kampanyalar, en büyük 3 risk, karar bekleyenler.',
   'Yönetici özeti şu başlıkları içerir: {labels}.', [PLAN, ROI],
   SUM_PARTS,
   recommend=[{'field': 'vp_channels', 'map': {c: ['goals', 'budget', 'campaigns', 'risks', 'decisions'] for c in ALL}}]),
 M('vp_summary_format', 'Yönetici Özetinin Biçimi', 'Executive Summary Format', 'select',
   'Özetin hangi biçimde hazırlanacağını belirler.',
   'Planı onaylayacak biri varsa.', 'Tek sayfalık doküman.',
   'Yönetici özetinin biçimi: {label}.', [PLAN],
   [O('one_page', 'Tek sayfalık doküman (önerilen)', 'Okunması 3–5 dakika.', 'Çoğu durumda.', 'yonetici-ozeti.md, 400–600 kelime.',
      'Özet tek sayfalık bir Markdown dokümanıdır (400–600 kelime); her sayının kaynağı parantez içinde yazılır.'),
    O('slides', 'Sunum taslağı (5–8 slayt)', 'Toplantıda gösterilecek.', 'Plan bir toplantıda sunulacaksa.', 'yonetici-sunumu.md, slayt başına başlık + 3 madde.',
      'Özet 5–8 slaytlık bir sunum taslağıdır: her slaytta başlık, en çok 3 madde ve konuşmacı notu; slaytlar Markdown\'da “---” ile ayrılır.'),
    O('email', 'E-posta metni', 'Onaylayana gönderilecek.', 'Onay e-postayla alınacaksa.', 'yonetici-epostasi.md: konu satırı + 200–300 kelime.',
      'Özet onaylayana gönderilecek bir e-posta metnidir: konu satırı, 200–300 kelimelik gövde, karar bekleyenler maddeler hâlinde ve yanıt istenen tarih.')]),
]
_ie = [k for k, f in enumerate(F_REP) if f['id'] == 'vp_env'][0]
F_REP[_ie + 1:_ie + 1] = F_SUMMARY

# ---------- 2026-12-15: SMS ve WhatsApp duyuruları yıllık planda (kullanıcı isteği) ----------
# Sıklık, gönderim zamanı, uzunluk ve izin kuralları Pazarlama › SMS'te (mk_sms_*), WhatsApp mesaj ve şablon kuralları Meta Servisleri › WhatsApp'ta
# (mt_wa_*) kalır; 12. menü yalnız yıllık takvimdeki yerini ve bağlantıları belirler. Proje Geneli Kurallar › SMS Kullanımı “yasak” ise SMS kanalı çelişkidir.
_ch = [f for f in F_SCOPE if f['id'] == 'vp_channels'][0]
_iy = [k for k, o in enumerate(_ch['options']) if o['value'] == 'email'][0]
_ch['options'][_iy + 1:_iy + 1] = [
 O('sms', 'SMS duyuruları', 'Kampanya, özel gün ve hatırlatma SMS\'leri yıllık takvime girer.', 'Pazarlama › SMS açıksa ve izinli liste varsa.', 'Kasım kampanyasının duyurusu ve son gün hatırlatması.',
   'SMS duyuruları yıllık takvime girer; sıklık, gönderim zamanı, uzunluk ve izin kuralları Pazarlama › SMS kararlarından alınır, ticari SMS yalnız İYS\'de onayı olan alıcılara gönderilir.'),
 O('whatsapp', 'WhatsApp duyuruları', 'WhatsApp şablon mesajları ve WhatsApp Kanalı duyuruları yıllık takvime girer.', 'Meta Servisleri\'nde WhatsApp kuruluysa.', 'Lansman duyurusu WhatsApp Kanalı\'nda, kampanya şablon mesajı izinli müşterilere.',
   'WhatsApp duyuruları yıllık takvime girer; şablon, 24 saat penceresi, kişi başı sınır ve ret kuralları Meta Servisleri › WhatsApp kararlarından alınır, pazarlama şablonu yalnız onay veren alıcılara gönderilir.')]
_ch.setdefault('recommend', [])
_ch['recommend'] = (_ch['recommend'] if isinstance(_ch['recommend'], list) else [_ch['recommend']]) + [
 {'field': 'mk_sms_on', 'map': {'true': ['sms']}}, {'field': 'mt_services', 'map': {'whatsapp': ['whatsapp']}}]
ALL.extend(['sms', 'whatsapp'])
MSG_GATE = [{'field': 'vp_channels', 'in': ['sms', 'whatsapp']}]
_ie = [k for k, f in enumerate(F_CONTENT) if f['id'] == 'vp_email'][0]
F_CONTENT.insert(_ie + 1, M('vp_msg_plan', 'SMS ve WhatsApp Planı', 'SMS & WhatsApp Plan Rules', 'multiselect',
   'SMS ve WhatsApp duyurularının yıllık takvimde nasıl planlanacağını belirler. Sıklık, gönderim zamanı, uzunluk ve izin kuralları Pazarlama › SMS ile Meta Servisleri › WhatsApp kararlarındadır; burada tekrar sorulmaz.',
   'SMS ya da WhatsApp duyurusu planlanıyorsa.', 'Kampanyalarda duyuru + son gün hatırlatması, yalnız ilgili segmente, UTM\'li kısa bağlantıyla ölçüm.',
   'SMS ve WhatsApp duyuruları şu kurallarla planlanır: {labels}.', [CAL, PAID],
   [O('campaign', 'Kampanya duyurusu ve son gün hatırlatması (önerilen)', 'Kampanya Takvimi\'ndeki kampanyalar.', 'Kampanya takvimi varsa.', 'Başlangıç günü duyuru, bitişten bir gün önce hatırlatma.',
      'Kampanya Takvimi\'ndeki kampanyalar için başlangıç günü duyuru ve bitişten bir gün önce son gün hatırlatması planlanır; bir kampanya için en çok iki mesaj.'),
    O('seasonal', 'Özel günler', 'Özel Gün Listesi\'ndeki yüksek önemli günler.', 'Özel gün takvimi kullanılıyorsa.', 'Anneler Günü öncesi kutlama ve teklif.',
      'Yalnız Özel Gün Listesi\'nde yüksek önemli işaretlenen günler için mesaj planlanır.'),
    O('reminders', 'Hatırlatmalar ayrı tutulur', 'Randevu, etkinlik, sepet ve sipariş bilgilendirmeleri.', 'Randevu, etkinlik ya da e-ticaret varsa.', 'Etkinlikten bir gün önce hatırlatma.',
      'Randevu, etkinlik, sipariş ve hizmet bilgilendirmeleri tanıtım mesajlarından ayrı planlanır ve tanıtım içermez; içerik tanıtım içeriyorsa ticari ileti kurallarına tabidir.'),
    O('segment', 'Yalnız ilgili segmente (önerilen)', 'Bütün listeye değil.', 'Listede farklı müşteri grupları varsa.', 'İstanbul kampanyası yalnız İstanbul\'daki alıcılara.',
      'Her mesaj yalnız ilgili segmente (bölge, ürün ilgisi, müşteri / aday) gönderilir; bütün listeye toplu gönderim yalnız büyük kampanyalarda yapılır.'),
    O('cap', 'Frekans sınırı yıllık takvimde korunur (önerilen)', 'Pazarlama › SMS Frekans Sınırı ve WhatsApp kişi başı sınır.', 'Her planda.', 'Ayda en çok 2 SMS kuralı kampanya yoğun aylarda da aşılmaz.',
      'Yıllık takvimde aynı alıcıya giden SMS sayısı Pazarlama › SMS Frekans Sınırı\'nı, WhatsApp pazarlama mesajları Meta\'nın kişi başı sınırını aşmaz; yoğun aylarda öncelik büyük kampanyalara verilir.'),
    O('channel', 'WhatsApp Kanalı duyuruları', 'Takipçilere tek yönlü duyuru.', 'WhatsApp Kanalı varsa.', 'Haftalık kısa duyuru, blog özetleri.',
      'WhatsApp Kanalı\'nda haftalık ya da kampanya bazlı kısa duyurular planlanır; kanal mesajları sosyal içerik takvimiyle uyumlu tutulur.'),
    O('measure', 'UTM\'li kısa bağlantıyla ölçüm (önerilen)', 'Her mesajın sonucu ölçülür.', 'Bağlantılı mesajlarda.', 'utm_source=sms, utm_medium=sms, utm_campaign=kampanya kodu.',
      'Her mesajdaki bağlantı UTM\'li kısa bağlantıdır (Pazarlama › SMS Kısa Link kararıyla); aylık kontrolde mesaj başına tıklama, dönüşüm ve ret sayısı raporlanır.'),
    O('clean', 'Ret ve yanıtsızlar temizlenir', 'Ret verenler hemen, uzun süre yanıtsız kalanlar dönemsel.', 'Her planda.', 'Ret aynı gün işlenir; 12 ay etkileşimsizler ayrı segmente.',
      'Ret talepleri aynı gün işlenir ve İYS ile eşitlenir; uzun süre etkileşimsiz kalan alıcılar ayrı segmente alınır ve gönderim sıklığı düşürülür.')],
   gate=MSG_GATE,
   recommend=[{'field': 'vp_channels', 'map': {'sms': ['campaign', 'segment', 'cap', 'measure', 'clean'], 'whatsapp': ['campaign', 'segment', 'cap', 'channel', 'measure']}}]))

# ---------- 2026-12-15: Google İşletme Profili gönderileri yıllık planda (kullanıcı isteği) ----------
# Doğrulanan (2026-12-15, Türkçe Google İşletme Profili Yardım): duyuru türleri Güncelleme / Teklif (başlık + tarih ve saat zorunlu, “Teklifi
# görüntüle” düğmesi) / Etkinlik (başlık + başlangıç ve bitiş; saat yoksa 24 saat); tarih aralığı olmayan duyurular 6 ay sonra arşivlenir;
# duyuru planlanabilir, yinelenebilir ve birden çok profilde yayınlanabilir; telefon numarası içeren açıklama işletmeyle bağlantısı
# doğrulanamazsa reddedilebilir (7342169). Doğrulanmamış telefon / e-posta / sosyal kullanıcı adı içeren duyuru kaldırılabilir, yerine
# “Şimdi ara” düğmesi; oteller teklif duyurusu açamaz ve fırsat / indirimden söz edemez (7213077).
SRC_GBPPOST = R('Google İşletme Profili — Duyuru oluşturma ve yönetme', 'https://support.google.com/business/answer/7342169?hl=tr',
                'Güncelleme, Teklif ve Etkinlik duyuruları; tarih aralığı olmayan duyurular 6 ay sonra arşivlenir; planlama ve yineleme.')
SRC_GBPPOL = R('Google İşletme Profili — Fotoğraf, video ve duyuru içerik politikası', 'https://support.google.com/business/answer/7213077?hl=tr',
               'Doğrulanmamış iletişim bilgisi içeren duyuru kaldırılabilir (yerine “Şimdi ara” düğmesi); oteller teklif duyurusu açamaz.')
_ch = [f for f in F_SCOPE if f['id'] == 'vp_channels'][0]
_iw = [k for k, o in enumerate(_ch['options']) if o['value'] == 'whatsapp'][0]
_ch['options'].insert(_iw + 1, O('gbp', 'Google İşletme Profili gönderileri', 'Güncelleme, teklif ve etkinlik duyuruları Arama ve Haritalar\'daki profilde yayınlanır.', 'Yerel müşterisi olan ve İşletme Profili doğrulanmış işletmeler.', 'Haftalık güncelleme, kampanya döneminde teklif duyurusu.',
   'Google İşletme Profili duyuruları (güncelleme, teklif, etkinlik) yıllık takvime girer; profil ayarları Google Servisleri › İşletme Profili ve Yerel SEO kararlarından alınır.'))
_ch['recommend'] = _ch['recommend'] + [{'field': 'gbp', 'map': {'true': ['gbp']}}, {'field': 'gg_services', 'map': {'gbp': ['gbp']}}]
ALL.append('gbp')
GBP_GATE = [{'field': 'vp_channels', 'in': ['gbp']}]
F_GBPPOST = [
 M('vp_gbp_freq', 'İşletme Profili Gönderi Sıklığı', 'Business Profile Post Frequency', 'select',
   'İşletme Profili\'nde ne sıklıkla duyuru yayınlanacağını belirler. Tarih aralığı olmayan duyurular 6 ay sonra arşivlendiği için profilde her zaman güncel bir duyuru bulunması önerilir.',
   'İşletme Profili gönderileri planlanıyorsa.', 'Haftada bir güncelleme; kampanya ve etkinliklerde ek duyuru.',
   'İşletme Profili duyuru sıklığı: {label}.', [CAL, SEOM],
   [O('weekly', 'Haftada bir (önerilen)', 'Profil sürekli güncel görünür.', 'Düzenli içerik üreten yerel işletmeler.', 'Her pazartesi bir güncelleme.', ''),
    O('biweekly', 'İki haftada bir', 'Daha az içerik.', 'Küçük ekip.', 'Ayın 1\'i ve 15\'i.', ''),
    O('monthly', 'Ayda bir', 'En az düzen.', 'İçerik kaynağı az.', 'Her ayın ilk haftası.', ''),
    O('campaign', 'Yalnız kampanya ve etkinliklerde', 'Düzenli güncelleme yok.', 'Kampanya dışında duyurulacak bir şey yoksa.', 'Yalnız indirim ve etkinlik duyuruları.',
      'Düzenli güncelleme yayınlanmaz; yalnız Kampanya Takvimi\'ndeki kampanyalar ve etkinlikler için duyuru açılır.')],
   gate=GBP_GATE),
 M('vp_gbp_plan', 'İşletme Profili Gönderi Kuralları', 'Business Profile Post Rules', 'multiselect',
   'İşletme Profili duyurularının neyle ve nasıl hazırlanacağını belirler. Profilin kendisi (doğrulama, kategori, saatler, yorumlar) Google Servisleri › İşletme Profili ve Yerel SEO kararlarındadır.',
   'İşletme Profili gönderileri planlanıyorsa.', 'Blogdan güncelleme, kampanyalar teklif olarak, etkinlikler etkinlik olarak, UTM\'li düğme, telefon yerine “Şimdi ara”.',
   'İşletme Profili duyuruları şu kurallarla hazırlanır: {labels}.', [CAL, SEOM],
   [O('from_blog', 'Blog ve haberlerden güncelleme (önerilen)', 'Yeni yazı ya da haber kısa güncelleme olur.', 'Blog varsa.', 'Yazının özeti + “Daha fazla bilgi” düğmesi.',
      'Yeni blog yazıları ve haberler kısa “Güncelleme” duyurusuna çevrilir; düğme yazının adresine gider.'),
    O('offers', 'Kampanyalar “Teklif” olarak', 'Kampanya Takvimi\'ndeki indirimler.', 'Kampanya takvimi varsa (otel değilse).', '“Sezon sonu %20” teklifi, 20–26 Kasım.',
      'Kampanya Takvimi\'ndeki indirimler başlık, başlangıç ve bitiş tarihiyle “Teklif” duyurusu olarak açılır; kupon kodu ve koşullar eklenir; konaklama işletmeleri (oteller) teklif duyurusu açamaz ve duyuruda indirimden söz edemez.'),
    O('events', 'Etkinlikler “Etkinlik” olarak', 'İçerik Planlama › Etkinlik Kayıtları ve marka etkinlikleri.', 'Etkinlik planlanıyorsa.', 'Seminer: başlık, tarih, saat, kayıt düğmesi.',
      'Etkinlikler başlık, başlangıç ve bitiş tarih / saatiyle “Etkinlik” duyurusu olarak açılır; kayıt düğmesi etkinlik sayfasına gider.'),
    O('seasonal', 'Özel günler', 'Yüksek önemli özel günler.', 'Özel gün takvimi kullanılıyorsa.', 'Bayram çalışma saatleri duyurusu.',
      'Yüksek önemli özel günlerde kısa duyuru yayınlanır; tatil ve özel çalışma saatleri ayrıca profilin özel saatlerine girilir.'),
    O('media', 'Gerçek fotoğraf ve video (önerilen)', 'İşletmenin kendi görselleri.', 'Her duyuruda.', 'Mağaza, ekip, ürün fotoğrafı.',
      'Her duyuruda işletmeye ait gerçek fotoğraf ya da video kullanılır; yazı ağırlıklı görsel ve stok fotoğraftan kaçınılır.'),
    O('cta', 'Düğme UTM\'li, iletişim bilgisi metinde yok (önerilen)', 'Telefon için “Şimdi ara” düğmesi.', 'Her duyuruda.', 'Düğme: “Daha fazla bilgi” + UTM; telefon numarası metne yazılmaz.',
      'Her duyuruda işlem düğmesi bulunur ve bağlantısı UTM\'lidir (utm_source=google, utm_medium=organic, utm_campaign=gbp-…); telefon numarası, e-posta ve sosyal medya kullanıcı adı metne yazılmaz (doğrulanmamış iletişim bilgisi içeren duyuru kaldırılabilir), aranmak için “Şimdi ara” düğmesi kullanılır.'),
    O('schedule', 'Duyurular önceden planlanır', 'Planlama ve yineleme özelliğiyle.', 'Düzenli gönderi varsa.', 'Ayın güncellemeleri ay başında planlanır.',
      'Duyurular İşletme Profili\'nin planlama özelliğiyle önceden zamanlanır; düzenli bilgilendirmeler yineleme seçeneğiyle kurulur.'),
    O('locations', 'Şubelerde konuma özel duyuru', 'Birden çok konum varsa.', 'Şubeli işletmeler.', 'Ortak kampanya tüm profillerde, şube etkinliği yalnız o profilde.',
      'Ortak duyurular birden çok profilde aynı anda yayınlanır; şubeye özel duyuru yalnız o şubenin profilinde açılır.'),
    O('measure', 'Sonuç ölçülür', 'Profil etkileşimleri ve UTM tıklamaları.', 'Her planda.', 'Aylık web sitesi tıklaması, arama, yol tarifi.',
      'Aylık kontrolde İşletme Profili performans raporundaki etkileşimler (web sitesi tıklaması, arama, yol tarifi) ve duyuru düğmelerinin UTM\'li tıklamaları raporlanır.')],
   gate=GBP_GATE,
   recommend=[{'field': 'vp_gbp_freq', 'map': {'weekly': ['from_blog', 'offers', 'events', 'media', 'cta', 'schedule', 'measure'], 'biweekly': ['from_blog', 'offers', 'events', 'media', 'cta', 'measure'], 'monthly': ['offers', 'events', 'media', 'cta', 'measure'], 'campaign': ['offers', 'events', 'cta', 'measure']}}]),
]
_im = [k for k, f in enumerate(F_CONTENT) if f['id'] == 'vp_msg_plan'][0]
F_CONTENT[_im + 1:_im + 1] = F_GBPPOST
_cs = [x for x in SECTIONS if x['id'] == 'vp_content'][0]
_cs['guide']['resources'] = _cs['guide'].get('resources', []) + [SRC_GBPPOST, SRC_GBPPOL]

# ---------- 2026-12-15: ortaklık (affiliate) ve tavsiye programı (kullanıcı isteği) ----------
# Komisyonla tanıtım yapan ortak ve içerik üreticilerin paylaşımlarında Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 23/A
# (“Reklam” ya da “Tanıtım” etiketi; RG 1.7.2026 / 33297, yürürlük 1.8.2026 — SRC_RG2026) geçerlidir. Takip çerezleri çerez onayı, tavsiye
# edilen kişiye işletme adına gönderilen davet ticari ileti izni (İYS) kurallarına tabidir. Ödeme ve vergilendirme mali müşavirle belirlenir.
_ch = [f for f in F_SCOPE if f['id'] == 'vp_channels'][0]
_ig = [k for k, o in enumerate(_ch['options']) if o['value'] == 'gbp'][0]
_ch['options'][_ig + 1:_ig + 1] = [
 O('affiliate', 'Ortaklık (affiliate) programı', 'Ortaklar, içerik üreticiler ve iş ortakları satış ya da lead başına komisyonla tanıtım yapar.', 'Ürün ya da hizmet çevrim içi satılıyorsa ya da lead değeri belliyse.', 'Ortak sitelerden gelen satışlara %10 komisyon.',
   'Ortaklık programı yıllık plana girer; komisyon, takip süresi, bütçe ve ortak kuralları Ortaklık ve Tavsiye Programı bölümündedir.'),
 O('referral', 'Müşteri tavsiye programı', 'Mevcut müşteriler yeni müşteri getirir, iki taraf da ödül alır.', 'Memnun müşteri tabanı ve tekrar satın alma varsa.', '“Arkadaşını getir”: iki tarafa 200 TL indirim.',
   'Müşteri tavsiye programı yıllık plana girer; ödül, koşullar ve izin kuralları Ortaklık ve Tavsiye Programı bölümündedir.')]
ALL.extend(['affiliate', 'referral'])
AFF_GATE = [{'field': 'vp_channels', 'in': ['affiliate', 'referral']}]
AFF_MODELS = [
 O('own', 'Kendi ortaklık programı', 'Ortaklar işletmenin kendi panelinden ya da ortaklık yazılımından bağlantı alır.', 'Ortakları kendiniz seçip yönetecekseniz.', 'Ortak başvurusu onaylanır, kişiye özel bağlantı ve kupon verilir.', ''),
 O('network', 'Ortaklık ağı üzerinden', 'Ortaklık ağı ortak bulma, takip ve ödemeyi üstlenir.', 'Çok sayıda yayıncıya hızlı ulaşmak için.', 'Ağ komisyonu + ortak komisyonu.', ''),
 O('creators', 'Komisyonlu içerik üretici (influencer)', 'İçerik üretici satış başına komisyon alır.', 'Sosyal medyada ürün tanıtımı yapılacaksa.', 'Kişiye özel kupon kodu, satış başına %8.', ''),
 O('b2b', 'İş ortağı ve bayi yönlendirmesi', 'İş ortakları müşteri yönlendirir, nitelikli lead ya da satışta ödül.', 'B2B satışta.', 'Yönlendirilen ve imzalanan sözleşmede %5.', ''),
 O('customer', 'Müşteri tavsiyesi (arkadaşını getir)', 'Müşteri kendi bağlantısını ya da kodunu paylaşır.', 'Tüketici ya da tekrar satın alma olan işlerde.', 'İki tarafa indirim.', ''),
 O('coupon_sites', 'Kupon ve indirim siteleri', 'Kupon sitelerinde yer alma.', 'İndirim kampanyası sık yapılıyorsa.', 'Yalnız kampanya dönemlerinde kupon.', '')]
F_AFF = [
 M('vp_aff_models', 'Program Türleri', 'Program Types', 'multiselect',
   'Hangi ortaklık ve tavsiye biçimlerinin kullanılacağını belirler.',
   'Ortaklık ya da tavsiye programı planlanıyorsa.', 'Kendi ortaklık programı + komisyonlu içerik üretici + müşteri tavsiyesi.',
   'Ortaklık ve tavsiye programı türleri: {labels}.', [PERF, ROI],
   AFF_MODELS, gate=AFF_GATE,
   recommend=[{'field': 'vp_channels', 'map': {'affiliate': ['own', 'creators'], 'referral': ['customer']}}]),
 M('vp_aff_terms', 'Komisyon ve Ödül Koşulları', 'Commission & Reward Terms', 'matrix',
   'Her program türü için komisyon ya da ödül, ödemenin ne zaman kesinleştiği ve bağlantının kaç gün takip edileceği. Satırlar Program Türleri\'nden gelir.',
   'Program türü seçildiyse.', 'İçerik üretici — %8 — iade süresi bitince — 30 gün · Müşteri tavsiyesi — iki tarafa 200 TL indirim — ilk satın almada.',
   'Komisyon ve ödül koşulları: {rows}.', [ROI, PERF],
   rows=[{'id': o['value'], 'label': o['label']} for o in AFF_MODELS], rowsFrom='vp_aff_models', rowHead='Program',
   cols=[{'id': 'reward', 'label': 'Komisyon / ödül', 'type': 'text', 'placeholder': 'ör. %10 ya da 200 TL'},
         {'id': 'trigger', 'label': 'Ödeme ne zaman', 'type': 'select', 'options': [{'value': 'sale', 'label': 'Satış anında'}, {'value': 'after_return', 'label': 'İade süresi bitince'}, {'value': 'qualified_lead', 'label': 'Nitelikli lead'}, {'value': 'first_purchase', 'label': 'İlk satın almada'}, {'value': 'contract', 'label': 'Sözleşme imzalanınca'}]},
         {'id': 'window', 'label': 'Takip süresi', 'type': 'number', 'unit': 'gün', 'min': 0, 'max': 365, 'decimals': 0, 'default': 30},
         {'id': 'note', 'label': 'Not', 'type': 'text', 'placeholder': 'ör. Kişi başı en çok 5 tavsiye'}],
   mxNote='Komisyon satış tutarının yüzdesi ya da sabit tutar olabilir. Komisyon ve ödül brüt kâr marjını aşmamalı; 12.1 Dönüşüm Değeri ve Ürün ve Hizmet Öncelikleri\'ndeki marjla karşılaştırılır.',
   gate=AFF_GATE),
 M('vp_aff_budget', 'Program Bütçesi', 'Program Budget', 'matrix',
   'Ortaklık ve tavsiye programının yıllık bütçesi ve aylık ödeme tavanı. Bu tutar reklam kanallarının aylık bütçesine eklenmez; satış başına ödendiği için ayrı izlenir.',
   'Program türü seçildiyse.', 'Yıllık 120.000 TL, ayda en çok 15.000 TL ödeme.',
   'Ortaklık ve tavsiye programı bütçesi: {rows}.', [ROI, PLAN],
   rows=[{'id': 'program', 'label': 'Program'}], rowHead='Bütçe',
   cols=[{'id': 'year', 'label': 'Yıllık bütçe', 'type': 'number', 'min': 0, 'decimals': 0},
         {'id': 'month_cap', 'label': 'Aylık ödeme tavanı', 'type': 'number', 'min': 0, 'decimals': 0},
         {'id': 'currency', 'label': 'Para birimi', 'type': 'select', 'options': [{'value': 'TL', 'label': 'TL'}, {'value': 'USD', 'label': 'USD'}, {'value': 'EUR', 'label': 'EUR'}]}],
   gate=AFF_GATE),
 M('vp_aff_rules', 'Ortak ve Tavsiye Kuralları', 'Partner & Referral Rules', 'multiselect',
   'Ortakların, içerik üreticilerin ve tavsiye eden müşterilerin uyacağı kurallar. Hukuki metin değildir; ortaklık sözleşmesi hukuk birimiyle yazılır.',
   'Program türü seçildiyse.', 'Reklam etiketi zorunlu, ortaklar marka adıyla arama reklamı vermez, iade süresi bitmeden komisyon ödenmez.',
   'Ortaklık ve tavsiye programında: {labels}.', [PERF, ROI, REG],
   [O('ad_label', 'Paylaşımlarda “Reklam” etiketi (önerilen)', 'Komisyonla yapılan tanıtım ticari tanıtımdır.', 'İçerik üretici ya da ortak içerik paylaşıyorsa.', 'Gönderinin başında “Reklam”.',
      'Komisyon ya da ödül karşılığı yapılan her paylaşımda “Reklam” ya da “Tanıtım” ifadesi açıkça yer alır (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 23/A, 1 Ağustos 2026\'dan beri); işletme, ortak ve içerik üretici bundan ayrı ayrı sorumludur.'),
    O('brand_bid', 'Ortaklar marka adıyla arama reklamı vermez (önerilen)', 'Kendi marka trafiğinize komisyon ödememek için.', 'Google ya da Microsoft arama reklamı varsa.', 'Ortak sözleşmesinde marka kelimesi yasak.',
      'Ortaklar işletmenin marka adını ve yazım varyantlarını arama reklamlarında anahtar kelime ya da reklam metni olarak kullanmaz; ihlalde o satışların komisyonu ödenmez.'),
    O('approval', 'Ortak başvurusu onayla', 'Her ortak incelenir.', 'Kendi programında.', 'Site, kitle ve içerik kalitesi kontrolü.',
      'Ortaklar başvuruyla katılır; site, kitle, içerik ve marka uyumu incelenip onaylanır; uygunsuz içerikte ortaklık sonlandırılır.'),
    O('creatives', 'Onaylı metin ve görsel seti', 'İddia ve fiyat ifadeleri kontrol altında.', 'Her programda.', 'Ortak paneli: onaylı banner ve metinler.',
      'Ortaklara onaylı metin, görsel ve teklif seti verilir; kanıtsız üstünlük, sağlık ya da kazanç iddiası ve onaysız indirim kullanılmaz.'),
    O('coupons', 'Kişiye özel kupon, izinsiz kupon sitesi yok', 'Kupon kodu kimin olduğu belli.', 'Kupon kullanılıyorsa.', 'Her ortağa ayrı kod; kupon sitelerine izinsiz paylaşım komisyonsuz.',
      'Her ortak ve içerik üreticiye kişiye özel kupon verilir; kod kupon sitelerinde izinsiz paylaşılırsa o satışların komisyonu ödenmez.'),
    O('returns', 'İade süresi bitmeden komisyon ödenmez (önerilen)', 'İptal ve iadelerde komisyon geri alınır.', 'Satış başına komisyonda.', 'Cayma süresi sonunda kesinleşir.',
      'Komisyon iade ve cayma süresi bittikten sonra kesinleşir; iptal ve iade edilen satışların komisyonu ödenmez.'),
    O('fraud', 'Kötüye kullanım kontrolü', 'Kendi kendine yönlendirme, sahte lead.', 'Her programda.', 'Aynı kişinin kendi bağlantısıyla alışverişi komisyonsuz.',
      'Ortağın kendi bağlantısıyla yaptığı alışveriş, sahte ya da tekrar eden lead ve olağandışı dönüşüm oranı ödeme öncesi kontrol edilir.'),
    O('dedupe', 'Satış tek kanala yazılır (önerilen)', 'Aynı satış hem reklam hem ortak kanalda sayılmaz.', 'Reklam ve ortaklık birlikteyse.', 'Son tıklama ortağınsa komisyon; reklam paneli ayrıca saymaz.',
      'Aynı satış hem reklam hem ortak kanalında sayılmaz; hangi kanala yazılacağı Plan Takibi › İlişkilendirme Kuralları ve dönüşüm verisinin esas kaynağına göre belirlenir.'),
    O('consent', 'Takip ve davet izinli', 'Çerez onayı ve ticari ileti izni.', 'Her programda.', 'Takip çerezi onayla; davet e-postası müşteri kendi gönderir.',
      'Ortak ve tavsiye takip çerezleri çerez onayı kurallarıyla çalışır; tavsiye edilen kişiye işletme adına davet ancak ticari ileti izni (İYS) varsa gönderilir, aksi hâlde davet bağlantısını müşterinin kendisi paylaşır; tavsiye edilen kişinin verisi aydınlatma ile alınır.'),
    O('ask_promoters', 'Tavsiye yalnız memnun müşteriden istenir', 'Olumlu geri bildirimden sonra.', 'Anket ya da NPS varsa.', 'NPS 9–10 verenlere tavsiye daveti.',
      'Tavsiye daveti yalnız satın alma sonrası olumlu geri bildirim veren (ör. NPS 9–10) müşterilere gönderilir; kişi başı ödül sınırı uygulanır.'),
    O('payments', 'Ödeme ve vergi mali müşavirle', 'Fatura / makbuz ve vergilendirme.', 'Ödeme yapılacaksa.', 'Aylık toplu ödeme, belge karşılığında.',
      'Komisyon ödemeleri belge karşılığında ve belirlenen günde yapılır; ödemenin vergilendirmesi ve belge türü mali müşavirle belirlenir.')],
   gate=AFF_GATE,
   recommend=[{'field': 'vp_aff_models', 'map': {'own': ['approval', 'creatives', 'returns', 'fraud', 'dedupe', 'payments'], 'network': ['creatives', 'returns', 'fraud', 'dedupe'], 'creators': ['ad_label', 'coupons', 'creatives', 'returns'], 'b2b': ['approval', 'fraud', 'payments'], 'customer': ['consent', 'ask_promoters', 'fraud'], 'coupon_sites': ['coupons', 'returns']}},
              {'field': 'vp_channels', 'map': {'google_ads': ['brand_bid'], 'microsoft_ads': ['brand_bid']}}]),
]
AFF_SECTION = {'id': 'vp_partners', 'name': 'Ortaklık ve Tavsiye Programı', 'en': 'Affiliate & Referral Program', 'icon': '⇄',
  'desc': 'Ortaklık (affiliate), komisyonlu içerik üretici, iş ortağı ve müşteri tavsiye programları: komisyon, takip süresi, bütçe ve kurallar',
  'guide': {'purpose': 'Ortaklık ve tavsiye programları satış ya da lead başına ödendiği için reklamdan farklı bir maliyet yapısı sunar. Komisyon kâr marjını aşmamalı, aynı satış hem reklama hem ortağa sayılmamalı ve komisyonlu her paylaşım reklam olarak etiketlenmelidir.',
            'criteria': ['Komisyon ve ödüller brüt kâr marjının altında mı?',
                         'Takip süresi ve ödemenin kesinleştiği an belli mi?',
                         'Ortakların marka kelimesiyle reklam vermesi engellendi mi?',
                         'Komisyonlu paylaşımlarda “Reklam” etiketi zorunlu mu?'],
            'pitfalls': ['Aynı satışa hem reklam hem ortak kanalında sonuç saymak.',
                         'İade süresi dolmadan komisyon ödemek.',
                         'Tavsiye edilen kişiye izinsiz işletme adına mesaj göndermek.'],
            'resources': [SRC_RG2026]}}
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_other_ch'][0]
SECTIONS.insert(_k + 1, AFF_SECTION)
_st2 = [f for f in F_REP if f['id'] == 'vp_stages'][0]
_ao = [o for o in _st2['options'] if o['value'] == 'ads'][0]
_ao['showIf'] = [{'field': 'vp_channels', 'in': ['google_ads', 'meta_ads', 'linkedin_ads', 'tiktok_ads', 'microsoft_ads', 'marketplace_ads', 'other_ads', 'affiliate', 'referral']}]
_ao['explanation'] = 'Reklam kanallarının kampanyaları, haftalık / aylık reklam ve bütçe planı, ortaklık ve tavsiye programı; İçerik Planlama › Google Ads / Meta Ads Kampanyaları JSON\'u.'

# ---------- 2026-12-15: bağlantı (backlink) ve dijital PR planı (kullanıcı isteği) ----------
# Google spam politikaları › Bağlantı spam'i (ücretli / takas / otomatik bağlantı, optimize anchor'lu konuk yazı ve bülten, düşük kaliteli dizin);
# ücretli bağlantı rel="sponsored" (ya da nofollow) ile işaretlenirse ihlal değildir. 6502 m. 61/4: reklam olduğu belirtilmeden yazı ve haberde
# tanıtım örtülü reklamdır ve yasaktır (mevzuat.gov.tr, 1.5.6502.pdf). Doğrulama 2026-12-15.
SRC_LINKSPAM = R('Google Arama — Spam politikaları (Bağlantı spam\'i)', 'https://developers.google.com/search/docs/essentials/spam-policies#link-spam',
                 'Sıralamayı etkilemek için bağlantı satın alma / satma, aşırı bağlantı takası, otomatik bağlantı, sözleşmede bağlantı şartı, optimize anchor\'lu konuk yazı ve basın bülteni, düşük kaliteli dizin bağlantıları bağlantı spam\'idir; ücretli bağlantı rel="nofollow" ya da rel="sponsored" ile işaretlenirse ihlal değildir.')
SRC_QUALIFY = R('Google Arama — Giden bağlantıları nitelendirme', 'https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links',
                'Reklam ve ücretli yerleşimler rel="sponsored" (nofollow da kabul edilir), kullanıcı içeriği rel="ugc", diğerleri rel="nofollow".')
SRC_6502 = R('6502 sayılı Tüketicinin Korunması Hakkında Kanun m. 61/4', 'https://www.mevzuat.gov.tr/MevzuatMetin/1.5.6502.pdf',
             'Reklam olduğu açıkça belirtilmeksizin yazı, haber, yayın ve programlarda tanıtıcı biçimde yer alma örtülü reklamdır; her türlü iletişim aracında yasaktır.')
SRC_GSCLINKS = R('Search Console — Bağlantılar raporu', 'https://support.google.com/webmasters/answer/9049606?hl=tr',
                 'Sitenize bağlantı veren siteler, en çok bağlantı alan sayfalar ve bağlantı metinleri.')
_ch = [f for f in F_SCOPE if f['id'] == 'vp_channels'][0]
_ir = [k for k, o in enumerate(_ch['options']) if o['value'] == 'referral'][0]
_ch['options'].insert(_ir + 1, O('links', 'Bağlantı kazanımı ve dijital PR', 'Başka sitelerden editoryal bağlantı ve anılma kazanmak için veri çalışması, uzman görüşü, basın ve iş ortağı çalışmaları.', 'Organik sıralama hedefleniyorsa ve rakiplerin bağlantı profili güçlüyse.', 'Yılda iki veri raporu, ayda 4 yeni referans alan adı.',
  'Bağlantı kazanımı ve dijital PR yıllık plana girer; taktikler, hedefler ve kurallar Bağlantı ve Dijital PR Planı bölümündedir.'))
ALL.append('links')
for _o in _ch['options']:
    pass
_rc = _ch.get('recommend') or []
if isinstance(_rc, dict):
    _rc = [_rc]
_rc.append({'field': 'vp_aw_pr', 'map': {v: ['links'] for v in ['releases', 'expert', 'data_story', 'guest']}})
_ch['recommend'] = _rc
LINK_GATE = [{'field': 'vp_channels', 'in': ['links']}]
LSEO = SEOM + '/teknik-seo-uzmani'
F_LINKS = [
 M('vp_link_targets', 'Bağlantı Hedeflenen Sayfalar', 'Link Target Pages', 'multiselect',
   'Dış bağlantıların hangi sayfalara gelmesinin hedeflendiği. Ticari sayfalar doğal bağlantı az alır; çoğu zaman bağlantı alan içerik sayfasından iç bağlantıyla güç aktarılır.',
   'Bağlantı kazanımı planlanıyorsa.', 'Veri raporu ve rehberler dış bağlantı alır, iç bağlantıyla hizmet sayfalarına bağlanır.',
   'Bağlantı hedeflenen sayfalar: {labels}.', [SEOY, CSEO],
   [O('assets', 'Bağlantı alabilecek içerikler: veri çalışması, rehber, araç (önerilen)', 'Başka sitelerin kaynak olarak göstereceği içerikler.', 'Çoğu projede.', 'Yıllık sektör raporu, hesaplayıcı.', 'Bağlantı öncelikle kaynak gösterilmeye değer içeriklere (veri çalışması, kapsamlı rehber, araç / hesaplayıcı) hedeflenir; bu sayfalardan ilgili ticari sayfalara bağlam içi iç bağlantı verilir.'),
    O('commercial', 'Ticari sayfalar (hizmet, ürün, kategori)', 'Doğrudan dönüşüm getiren sayfalar.', 'İş ortağı, bayi ve dizin bağlantılarında.', 'Hizmet sayfasına iş ortağı bağlantısı.', 'Ticari sayfalara bağlantı yalnız doğal bağlamda (iş ortağı, bayi, referans, dizin) istenir; bağlantı metni marka adı ya da sayfa adı olur.'),
    O('home', 'Ana sayfa ve marka', 'Marka anmaları ve kurumsal bağlantılar.', 'Marka bilinirliği çalışılıyorsa.', 'Haberde marka adı ana sayfaya bağlanır.', 'Marka anmaları ve kurumsal profil bağlantıları ana sayfaya ya da Hakkımızda sayfasına yönlendirilir.'),
    O('opportunities', 'Fırsat Havuzu\'ndaki öncelikli sayfalar', 'Sıralaması 4–20 arasında olan, puanı yüksek sayfalar.', 'Fırsat Havuzu kullanılıyorsa.', '“… fiyatları” sayfası 8. sırada.', 'Fırsat Havuzu\'nda “sıralamada geride” türündeki yüksek puanlı sayfalar bağlantı ve iç bağlantı önceliği alır.')]),
 M('vp_link_tactics', 'Bağlantı ve Dijital PR Taktikleri', 'Link & Digital PR Tactics', 'multiselect',
   'Bağlantı ve anılma kazanmak için kullanılacak yöntemler. Hepsi editoryal kararla verilen bağlantıyı hedefler; ücretli yerleşimler ayrı işaretlenir.',
   'Bağlantı kazanımı planlanıyorsa.', 'Veri çalışması + uzman görüşü + bağlantısız anılmaları bağlantıya çevirme.',
   'Bağlantı ve dijital PR taktikleri: {labels}.', [SEOY, MEDIA],
   [O('data_study', 'Veri çalışması ve araştırma raporu (önerilen)', 'Özgün veri ya da anketle habere konu olacak bulgu.', 'Sektörde paylaşılabilir veri varsa.', 'Yıllık sektör fiyat endeksi.', 'Yılda en az bir özgün veri çalışması yayımlanır; bulgular gazetecilere ve sektör yayınlarına sunulur, veri kaynağı ve yöntemi sayfada açıklanır.'),
    O('expert', 'Uzman görüşü ve gazeteci talepleri', 'Gazetecilerin uzman arayışlarına yanıt.', 'Konuşabilecek uzman varsa.', 'Haberde uzman yorumu.', 'Uzman görüşü yalnız uzmanlık alanında, doğrulanabilir bilgilerle verilir; onaylı sözcüler (Basın Bülteni kararı) dışında kimse kurum adına görüş vermez.'),
    O('press', 'Basın bülteni', 'Haber değeri olan duyurular.', 'Yeni ürün, yatırım, ödül gibi haber varsa.', 'Lansman bülteni.', 'Bülten yalnız haber değeri olan konularda dağıtılır; bülten metnindeki bağlantılar anahtar kelimeyle optimize edilmez (marka adı ya da çıplak adres).'),
    O('guest', 'Sektör yayınlarında konuk yazı', 'Uzman içeriğiyle sektör sitelerinde yazı.', 'Sektör yayınları uzman içerik kabul ediyorsa.', 'Sektör dergisinde rehber yazısı.', 'Konuk yazı okuyucuya değer katan, yayına özgü içeriktir; toplu ve tekrar eden yazı yayımlanmaz, bağlantı metni optimize edilmez, karşılığında ödeme ya da hediye varsa bağlantı rel="sponsored" olur ve yazı “Reklam” olarak belirtilir.'),
    O('partners', 'İş ortağı, tedarikçi ve müşteri referans sayfaları', 'Gerçek iş ilişkisinden doğan bağlantı.', 'İş ortağı ve referans müşteri varsa.', 'Tedarikçinin referans sayfası.', 'İş ortağı ve referans sayfası bağlantıları yalnız gerçek iş ilişkisinde istenir; karşılıklı bağlantı takası yapılmaz.'),
    O('directories', 'Meslek kuruluşları ve sektör dizinleri', 'Kaliteli, sektörle ilgili kayıtlar.', 'Sektör dizinleri ve oda / dernek üyeliği varsa.', 'Meslek odası üye listesi.', 'Yalnız sektörle ilgili, editoryal denetimi olan dizin ve meslek kuruluşlarında kayıt açılır; toplu ve düşük kaliteli dizin / yer imi sitelerine kayıt yapılmaz.'),
    O('unlinked', 'Bağlantısız anılmaları bağlantıya çevirme', 'Markanın anıldığı ama bağlantı verilmeyen sayfalar.', 'Marka anılıyorsa.', 'Haberde marka adı geçiyor, bağlantı yok.', 'Markanın bağlantısız anıldığı sayfaların yazarlarından nazikçe bağlantı istenir; ısrar edilmez, karşılığında ödeme önerilmez.'),
    O('broken', 'Kırık bağlantı ve kaynak sayfası önerisi', 'Başka sitelerdeki kırık bağlantıya alternatif önerme.', 'Konuyla ilgili kaynak sayfaları varsa.', 'Kaynak listesindeki ölü bağlantı yerine rehberimiz.', 'Kırık bağlantı ya da kaynak sayfası önerisi yalnız içeriğimiz gerçekten uygun ve daha iyiyse yapılır.'),
    O('events', 'Etkinlik, konuşma ve sponsorluk', 'Etkinlik sitelerinde konuşmacı / sponsor bağlantısı.', 'Etkinliklere katılım varsa.', 'Konferans sponsor sayfası.', 'Sponsorluk karşılığı verilen bağlantılar ücretli sayılır ve rel="sponsored" olarak işaretlenmesi istenir.'),
    O('sponsored', 'Ücretli sponsorlu içerik ve haber', 'Yayına ücret ödenerek yayımlanan içerik.', 'Ücretli yayın bütçesi varsa.', 'Haber sitesinde sponsorlu içerik.', 'Ücretli yayımlanan her içerik “Reklam” ya da “Sponsorlu içerik” olarak açıkça belirtilir (6502 m. 61/4 örtülü reklam yasağı) ve içindeki bağlantılar rel="sponsored" olur; ücretli içerik sıralama için bağlantı kazanımı sayılmaz.')],
   gate=LINK_GATE,
   recommend=[{'field': 'vp_aw_pr', 'map': {'releases': ['press'], 'expert': ['expert'], 'data_story': ['data_study'], 'guest': ['guest']}},
              {'field': 'mk_st_links', 'map': {'mentions': ['unlinked'], 'reclaim': ['broken']}}]),
 M('vp_link_goals', 'Bağlantı Hedefleri', 'Link Goals', 'matrix',
   'Aylık ve yıllık hedefler. Bağlantı sayısı tek başına hedef değildir; yeni referans veren alan adı ve editoryal yayın sayısı izlenir.',
   'Bağlantı kazanımı planlanıyorsa.', 'Ayda 4 yeni referans alan adı, yılda 12 editoryal haber.',
   'Bağlantı hedefleri: {rows}.', [SEOY, ANAL],
   rows=[{'id': 'ref_domains', 'label': 'Yeni referans veren alan adı'}, {'id': 'editorial', 'label': 'Editoryal haber / yayın'}, {'id': 'unlinked', 'label': 'Bağlantıya çevrilen anılma'}, {'id': 'assets', 'label': 'Yayımlanan bağlantı içeriği (veri çalışması, rehber)'}],
   rowHead='Gösterge',
   cols=[{'id': 'month', 'label': 'Aylık hedef', 'type': 'number', 'unit': 'adet', 'min': 0, 'decimals': 0},
         {'id': 'year', 'label': 'Yıllık hedef', 'type': 'number', 'unit': 'adet', 'min': 0, 'decimals': 0}],
   mxNote='Hedefler gerçekçi tutulur: rakiplerin son 12 aydaki yeni referans alan adı sayısı başlangıç ölçüsüdür (Semrush / Ahrefs).',
   gate=LINK_GATE),
 M('vp_link_rules', 'Bağlantı Kazanımı Kuralları', 'Link Acquisition Rules', 'multiselect',
   'Google\'ın bağlantı spam\'i kurallarına ve örtülü reklam yasağına uyum. Bu kurallar bağlantı kazanımı yapan herkes (ajans dahil) için geçerlidir.',
   'Bağlantı kazanımı planlanıyorsa.', 'Bağlantı satın alma yok, ücretli bağlantı sponsored, bülten ve konuk yazıda optimize anchor yok.',
   'Bağlantı kazanımında: {labels}.', [SEOY, LSEO, REG],
   [O('no_buy', 'Sıralama için bağlantı satın alma ve takas yok (önerilen)', 'Para, ürün ya da hizmet karşılığı bağlantı.', 'Her planda.', 'Bağlantı paketi satın alınmaz.', 'Sıralamayı etkilemek için para, ürün ya da hizmet karşılığı bağlantı alınmaz, aşırı bağlantı takası ve yalnız karşılıklı bağlantı için ortak sayfası yapılmaz (Google spam politikaları › Bağlantı spam\'i).'),
    O('sponsored', 'Ücretli ve hediyeli bağlantılar rel="sponsored" (önerilen)', 'Reklam, sponsorluk, hediye ürün karşılığı yazı.', 'Ücretli yerleşim varsa.', 'Sponsorlu yazıdaki bağlantı sponsored.', 'Ücret, ürün ya da hizmet karşılığı verilen her bağlantı rel="sponsored" (ya da nofollow) ile işaretlenir; yayıncıya bu açıkça yazılır.'),
    O('anchor', 'Bülten ve konuk yazıda optimize bağlantı metni yok (önerilen)', 'Bağlantı metni anahtar kelime değil.', 'Bülten ya da konuk yazı varsa.', '“… hizmeti” yerine marka adı.', 'Basın bülteni, konuk yazı ve dağıtılan içeriklerde bağlantı metni anahtar kelimeyle optimize edilmez; marka adı, sayfa adı ya da çıplak adres kullanılır.'),
    O('no_auto', 'Otomatik ve toplu bağlantı yok', 'Yazılımla bağlantı üretme, toplu dizin.', 'Her planda.', 'Toplu dizin kaydı yapılmaz.', 'Otomatik programla bağlantı üretilmez; forum, yorum ve imza bağlantısı, düşük kaliteli dizin / yer imi ve şablon / alt bilgi bağlantıları kullanılmaz.'),
    O('no_contract', 'Sözleşmede bağlantı şartı koşulmaz', 'İş ortağı, sponsorluk, müşteri sözleşmeleri.', 'Sözleşmeli ilişkilerde.', 'Sponsorluk sözleşmesinde “takip edilen bağlantı” şartı yok.', 'Sözleşme, kullanım koşulu ya da sponsorluk anlaşmasında karşı tarafa bağlantı şartı koşulmaz; koşulursa karşı tarafın bağlantıyı nitelendirme (sponsored / nofollow) hakkı açıkça yazılır.'),
    O('disclosure', 'Ücretli içerik “Reklam” olarak belirtilir (önerilen)', 'Örtülü reklam yasağı.', 'Ücretli yayın ya da hediye karşılığı yazı varsa.', 'Haberin başında “Reklam”.', 'Ücret, ürün ya da hizmet karşılığı yayımlanan yazı, haber ve programlar “Reklam” ya da “Sponsorlu içerik” olarak açıkça belirtilir; belirtilmeden tanıtım örtülü reklamdır ve yasaktır (6502 m. 61/4).'),
    O('reputation', 'Başka sitenin gücüne dayanan içerik yayımlatılmaz', 'Site itibarı politikası.', 'Konuk yazı ve sponsorlu içerikte.', 'Haber sitesinde ilgisiz kupon sayfası açtırılmaz.', 'Başka bir sitede yalnız o sitenin sıralama gücünden yararlanmak için içerik yayımlatılmaz (Google spam politikaları › Site itibarı).'),
    O('outreach', 'İletişim kaydı ve nazik iletişim', 'Kime, ne zaman yazıldı, sonuç.', 'Yayıncı ve gazeteci iletişimi varsa.', 'Tek hatırlatma, ret isteyene tekrar yazılmaz.', 'Yayıncı ve gazeteci iletişimi kayıt altına alınır (kişi, yayın, tarih, konu, sonuç); en çok bir hatırlatma yapılır, istemeyene yeniden yazılmaz, yalnız herkese açık iş iletişim bilgileri kullanılır.'),
    O('quality', 'Bağlantı alınan sitelerin kalite kontrolü', 'Konu uyumu, gerçek okuyucu.', 'Her planda.', 'Trafiği olmayan bağlantı ağı sitesi reddedilir.', 'Bağlantı alınacak siteler konu uyumu, gerçek okuyucu ve editoryal denetim açısından değerlendirilir; bağlantı ağı ve bağlantı satan siteler reddedilir.')],
   gate=LINK_GATE,
   recommend=[{'field': 'vp_channels', 'map': {'links': ['no_buy', 'sponsored', 'anchor', 'disclosure']}},
              {'field': 'vp_link_tactics', 'map': {'guest': ['anchor', 'reputation', 'quality'], 'press': ['anchor'], 'sponsored': ['sponsored', 'disclosure'], 'events': ['sponsored', 'no_contract'], 'unlinked': ['outreach'], 'expert': ['outreach'], 'directories': ['no_auto', 'quality']}}]),
 M('vp_link_tracking', 'Bağlantı Takibi', 'Link Tracking', 'multiselect',
   'Kazanılan ve kaybedilen bağlantıların nasıl izleneceği.', 'Bağlantı kazanımı planlanıyorsa.', 'Search Console Bağlantılar raporu + Ahrefs, aylık.',
   'Bağlantı takibi: {labels}.', [SEOY, ANAL],
   [O('gsc', 'Search Console Bağlantılar raporu (önerilen)', 'Ücretsiz, Google\'ın gördüğü bağlantılar.', 'Search Console bağlıysa.', 'En çok bağlantı alan sayfalar.', 'Search Console Bağlantılar raporu ayda bir dışa aktarılır (bağlantı veren siteler, bağlantı alan sayfalar, bağlantı metinleri).'),
    O('tool', 'SEO aracıyla yeni ve kayıp referans alan adları', 'Semrush / Ahrefs bağlantı raporları.', 'SEO aracı varsa.', 'Ayda 6 yeni, 2 kayıp alan adı.', 'SEO aracından yeni ve kayıp referans veren alan adları ayda bir alınır; kaybedilen değerli bağlantılar için sebep araştırılır.'),
    O('log', 'İletişim ve sonuç kaydı', 'Hangi çalışmadan hangi bağlantı geldi.', 'Her planda.', 'Veri raporu → 9 haber, 7 bağlantı.', 'Her bağlantı ve haber, onu getiren çalışmaya (veri raporu, bülten, uzman görüşü) bağlanarak kaydedilir.'),
    O('referral', 'Bağlantılardan gelen trafik ve dönüşüm', 'GA4 yönlendirme trafiği.', 'GA4 varsa.', 'Haber sitesinden 140 oturum, 3 lead.', 'Bağlantı veren sitelerden gelen oturum ve dönüşüm GA4\'te yönlendirme (referral) kanalında izlenir.'),
    O('mentions', 'Marka anması takibi', 'Bağlantısız anılmaları bulmak.', 'Marka anılıyorsa.', 'Dinleme aracında marka adı uyarısı.', 'Marka anmaları dinleme aracıyla (Pazarlama › Marka ve Sektör Dinleme) izlenir; bağlantısız olanlar bağlantıya çevirme listesine alınır.')],
   gate=LINK_GATE,
   recommend=[{'field': 'vp_sources', 'map': {'gsc': ['gsc'], 'semrush': ['tool'], 'ahrefs': ['tool'], 'ga4': ['referral']}},
              {'field': 'vp_link_tactics', 'map': {'unlinked': ['mentions']}}]),
 M('vp_link_budget', 'Bağlantı ve Dijital PR Bütçesi', 'Link & Digital PR Budget', 'matrix',
   'Veri çalışması, ajans, bülten dağıtımı ve sponsorluk için yıllık bütçe. Bağlantı satın alma bütçesi değildir.',
   'Dış hizmet ya da ücretli yayın kullanılacaksa.', 'Yıllık 90.000 TL: veri çalışması 40.000, dağıtım 20.000, sponsorluk 30.000.',
   'Bağlantı ve dijital PR bütçesi: {rows}.', [SEOY, ROI],
   rows=[{'id': 'program', 'label': 'Program'}], rowHead='Bütçe',
   cols=[{'id': 'year', 'label': 'Yıllık bütçe', 'type': 'number', 'min': 0, 'decimals': 0},
         {'id': 'currency', 'label': 'Para birimi', 'type': 'select', 'options': [{'value': 'TL', 'label': 'TL'}, {'value': 'USD', 'label': 'USD'}, {'value': 'EUR', 'label': 'EUR'}]},
         {'id': 'note', 'label': 'Dağılım', 'type': 'text', 'placeholder': 'ör. veri çalışması, bülten dağıtımı, sponsorluk'}],
   gate=LINK_GATE),
]
LINK_SECTION = {'id': 'vp_links', 'name': 'Bağlantı ve Dijital PR Planı', 'en': 'Link Building & Digital PR Plan', 'icon': '⛓',
  'desc': 'Dış bağlantı ve anılma kazanımı: hedef sayfalar, taktikler, aylık ve yıllık hedefler, bağlantı kazanımı kuralları (Google bağlantı spam politikası ve örtülü reklam), takip ve bütçe',
  'guide': {'purpose': 'Bağlantılar organik sıralamada hâlâ önemli bir sinyaldir, ama yalnız editoryal kararla verilenler. Bu bölüm bağlantı kazanımını içerik ve PR çalışmalarına bağlar; ücretli yerleşimlerin işaretlenmesini ve örtülü reklam yasağını kural olarak yazar.',
            'criteria': ['Bağlantı alacak içerikler (veri çalışması, rehber, araç) planda var mı?',
                         'Hedefler bağlantı sayısı yerine yeni referans alan adı ve editoryal yayın olarak mı yazıldı?',
                         'Ücretli ve hediyeli bağlantılar rel="sponsored" ile işaretleniyor mu?',
                         'Ücretli yayınlar “Reklam” olarak belirtiliyor mu?'],
            'pitfalls': ['Bağlantı paketi satın almak ya da toplu dizin kaydı yaptırmak.',
                         'Basın bülteni ve konuk yazıda anahtar kelimeli bağlantı metni kullanmak.',
                         'Ticari sayfalara doğal olmayan biçimde doğrudan bağlantı istemek.'],
            'resources': [SRC_LINKSPAM, SRC_QUALIFY, SRC_6502, SRC_GSCLINKS]}}
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_gap'][0]
SECTIONS.insert(_k + 1, LINK_SECTION)
_ao['showIf'][0]['in'].append('links')
_co = [o for o in _st2['options'] if o['value'] == 'content'][0]
_co['showIf'] = [{'field': 'vp_channels', 'in': ['blog', 'social', 'email', 'youtube', 'sms', 'whatsapp', 'gbp', 'links']}]
_co['explanation'] = 'Haftalık ve aylık blog, sosyal medya, e-posta, YouTube, SMS / WhatsApp, İşletme Profili ve bağlantı / dijital PR planı; İçerik Planlama › Blog Yazıları / Sosyal Paylaşımlar / Mail Kayıtları JSON\'u.'
_co['scenario'] = 'Blog, sosyal medya ya da başka bir içerik kanalı planlanıyorsa.'

# ---------- 2026-12-15: içerik budama ve birleştirme (kullanıcı isteği) ----------
# Google (2026-12-15 okundu): 301 / 308 kalıcı, 302 / 307 geçici; tarayıcı en çok 10 yönlendirme adımı izler; 4xx dönen adres dizine alınmaz;
# noindex robots.txt ile engellenmemeli; “yalnız siteyi taze göstermek için çok sayıda eski içeriği kaldırmak ya da tarihleri değiştirmek” sıralamaya yardım etmez.
SRC_REDIR = R('Google Arama — Yönlendirmeler ve Google Arama', 'https://developers.google.com/search/docs/crawling-indexing/301-redirects',
              'Kalıcı yönlendirme 301 / 308 (arama sonucunda hedef gösterilir), geçici 302 / 307; sunucu tarafı yönlendirme tercih edilir.')
SRC_HTTPERR = R('Google Arama — HTTP durum kodları ve ağ hataları', 'https://developers.google.com/search/docs/crawling-indexing/http-network-errors',
                'Google tarayıcıları en çok 10 yönlendirme adımı izler; 4xx dönen adresler dizine alınmaz, tarama sıklığı zamanla azalır.')
SRC_HELPFUL = R('Google Arama — Yararlı, güvenilir, kullanıcı odaklı içerik oluşturma', 'https://developers.google.com/search/docs/fundamentals/creating-helpful-content',
                'Yalnız siteyi “taze” göstermek için çok sayıda yeni içerik eklemek ya da eski içeriği kaldırmak sıralamaya yardım etmez; içerik esaslı değişmeden tarih değiştirilmez.')
SRC_NOINDEX = R('Google Arama — noindex ile dizine eklemeyi engelleme', 'https://developers.google.com/search/docs/crawling-indexing/block-indexing',
                'noindex meta etiketi ya da X-Robots-Tag başlığıyla; sayfa robots.txt ile engellenirse noindex görülmez.')
PR_GATE = [{'field': 'vp_channels', 'in': ['blog']}]
F_PRUNE = [
 M('vp_prune_cycle', 'İçerik Denetimi Sıklığı', 'Content Audit Frequency', 'select',
   'Var olan içeriklerin ne sıklıkla taranıp her biri için karar verileceği.', 'Sitede 30\'dan fazla içerik sayfası varsa.', 'Yılda iki kez, ocak ve temmuzda.',
   'Var olan içeriklerin denetim sıklığı: {label}.', [SEOY, CSEO],
   [O('yearly', 'Yılda bir (önerilen)', 'Küçük ve orta siteler için.', 'Yılda 100\'den az yeni içerik.', 'Her ocak.', 'Denetim yılda bir, önceki 12 ayın verisiyle yapılır.'),
    O('half', 'Altı ayda bir', 'Sık içerik yayımlayan siteler.', 'Ayda 10\'dan fazla yeni içerik.', 'Ocak ve temmuz.', 'Denetim altı ayda bir yapılır; karar için yine son 12 ayın verisi kullanılır (mevsimsel sayfalar yanlış değerlendirilmesin).'),
    O('quarterly', 'Üç ayda bir', 'Çok büyük içerik arşivleri.', 'Binlerce sayfa.', 'Her çeyrek başı.', 'Denetim üç ayda bir, her seferinde arşivin bir bölümü için yapılır; karar için son 12 ayın verisi kullanılır.')],
   gate=PR_GATE),
 M('vp_prune_limits', 'Zayıf İçerik Eşikleri', 'Weak Content Thresholds', 'matrix',
   'Bir sayfanın “zayıf” sayılıp karar listesine girmesi için son 12 ayın eşikleri. Eşiğin altında kalmak tek başına silme sebebi değildir; sayfa yalnız incelemeye alınır.',
   'İçerik denetimi yapılacaksa.', 'Son 12 ayda 10\'dan az organik tıklama, 0 dönüşüm, 0 referans alan adı, 12 aydan eski.',
   'Zayıf içerik eşikleri (son 12 ay): {rows}.', [SEOY, ANAL],
   rows=[{'id': 'clicks', 'label': 'Organik tıklama (en çok)'}, {'id': 'impressions', 'label': 'Gösterim (en çok)'}, {'id': 'conversions', 'label': 'Dönüşüm (en çok)'}, {'id': 'ref_domains', 'label': 'Referans veren alan adı (en çok)'}, {'id': 'age', 'label': 'Sayfanın yaşı (en az, ay)'}],
   rowHead='Ölçüt',
   cols=[{'id': 'limit', 'label': 'Eşik', 'type': 'number', 'min': 0, 'decimals': 0}],
   mxNote='Önerilen başlangıç: tıklama 10, gösterim 100, dönüşüm 0, referans alan adı 0, yaş 12 ay. Bütün eşiklerin altında kalan sayfa incelemeye alınır; bir ölçütü aşan sayfa (ör. bağlantı alan ya da dönüşüm getiren) korunur.',
   gate=PR_GATE),
 M('vp_prune_actions', 'Budama Kararları', 'Pruning Decisions', 'multiselect',
   'İncelemeye alınan sayfalar için kullanılacak karar türleri. Her sayfa için tek karar verilir ve gerekçesi yazılır.',
   'İçerik denetimi yapılacaksa.', 'Güncelle, birleştir + 301, noindex, kaldır (410).',
   'Zayıf içerik için kullanılacak kararlar: {labels}.', [SEOY, CSEO, LSEO],
   [O('update', 'Güncelle (önerilen)', 'Konu değerli, içerik eski ya da yetersiz.', 'Arama talebi olan, sıralaması düşen sayfalar.', 'Fiyat rehberi 2027 verileriyle yenilenir.', 'Konusu hâlâ aranan ama içeriği eskimiş sayfa esaslı olarak güncellenir (bilgi, örnek, kaynak); yalnız tarih değiştirilmez.'),
    O('merge', 'Birleştir ve kalıcı yönlendir (301) (önerilen)', 'Aynı niyete yanıt veren birden çok sayfa.', 'Benzer konulu kısa yazılar.', 'Üç kısa yazı tek kapsamlı rehberde.', 'Aynı arama niyetindeki sayfalar en güçlü adreste (en çok tıklama ve bağlantı) birleştirilir; diğerlerinin işe yarar içeriği aktarılır ve eski adresler 301 / 308 ile bu adrese yönlendirilir.'),
    O('redirect', 'Yalnız yönlendir (301)', 'İçeriğin karşılığı başka bir sayfada var.', 'Kaldırılan ürün / hizmetin yerine yenisi.', 'Eski hizmet sayfası yeni hizmete.', 'İçeriğin yerini tutan bir sayfa varsa eski adres doğrudan oraya 301 / 308 ile yönlendirilir; karşılığı olmayan sayfa ilgisiz bir sayfaya ya da ana sayfaya yönlendirilmez.'),
    O('noindex', 'Sitede kalsın, dizine kapat (noindex)', 'Kullanıcıya gerekli ama aramada değersiz.', 'Arşiv, etiket, kampanya şartları.', 'Eski kampanya koşulları sayfası.', 'Kullanıcılar için gerekli ama aramada değeri olmayan sayfa sitede kalır ve noindex ile dizin dışı tutulur; bu sayfa robots.txt ile engellenmez ve site haritasından çıkarılır.'),
    O('remove', 'Kaldır (404 / 410)', 'Değersiz, karşılığı olmayan içerik.', 'Trafiği, bağlantısı ve dönüşümü olmayan eski duyurular.', 'Etkinliği geçmiş kısa duyuru.', 'Hiçbir ölçütte değeri olmayan ve karşılığı bulunmayan sayfa kaldırılır ve 404 ya da 410 döner; iç bağlantıları temizlenir, site haritasından çıkarılır.'),
    O('keep', 'Dokunma (korunan içerik)', 'Ölçütlere takılsa da tutulacak sayfalar.', 'Yasal, mevsimsel, marka sayfaları.', 'KVKK aydınlatma metni.', 'Korunan içerik türlerindeki sayfalar eşiklerin altında kalsa da değiştirilmez.')],
   gate=PR_GATE,
   recommend=[{'field': 'vp_prune_cycle', 'map': {v: ['update', 'merge', 'noindex', 'remove', 'keep'] for v in ['yearly', 'half', 'quarterly']}}]),
 M('vp_prune_protect', 'Korunan İçerik Türleri', 'Protected Content Types', 'multiselect',
   'Eşiklerin altında kalsa da budanmayacak içerik türleri.', 'İçerik denetimi yapılacaksa.', 'Yasal metinler, mevsimsel kampanya sayfaları, bağlantı alan sayfalar.',
   'Budanmayacak içerik türleri: {labels}.', [SEOY, REG],
   [O('legal', 'Yasal ve zorunlu metinler (önerilen)', 'Aydınlatma, sözleşme, iade koşulları.', 'Her sitede.', 'KVKK aydınlatma metni.', 'Yasal ve zorunlu metinler budama kapsamı dışındadır.'),
    O('seasonal', 'Mevsimsel ve özel gün sayfaları (önerilen)', 'Yalnız belli dönemde trafik alan sayfalar.', 'Mevsimsel talep varsa.', 'Sezon kampanyası sayfası.', 'Mevsimsel sayfalar son 12 ayın tamamına bakılarak değerlendirilir; dönem dışı düşük trafik yüzünden budanmaz.'),
    O('linked', 'Dış bağlantı alan sayfalar (önerilen)', 'Referans veren alan adı olan sayfalar.', 'Bağlantı kazanımı yapılıyorsa.', 'Haberde kaynak gösterilen rapor.', 'Dış bağlantı alan sayfa kaldırılmaz; güncellenir ya da birleştirilip 301 ile yönlendirilir.'),
    O('brand', 'Kurumsal ve marka sayfaları', 'Hakkımızda, iletişim, kariyer.', 'Her sitede.', 'Hakkımızda.', 'Kurumsal ve marka sayfaları budama kapsamı dışındadır.'),
    O('docs', 'Ürün belgeleri ve kullanım kılavuzları', 'Mevcut müşterinin ihtiyaç duyduğu içerik.', 'Ürün / hizmet desteği varsa.', 'Kurulum rehberi.', 'Mevcut müşterilerin kullandığı belge ve kılavuzlar organik trafiği düşük olsa da korunur.'),
    O('press', 'Basın ve haber arşivi', 'Şirket tarihçesi ve basın kayıtları.', 'Basın bülteni yayımlanıyorsa.', '2024 yatırım duyurusu.', 'Basın ve haber arşivi korunur; gerekiyorsa noindex ile dizin dışı tutulur.'),
    O('converting', 'Dönüşüm getiren sayfalar', 'Organik trafiği düşük ama satış / lead getiren.', 'Reklam açılış sayfaları, kampanya sayfaları.', 'Reklam açılış sayfası.', 'Herhangi bir kanaldan dönüşüm getiren sayfa budanmaz.')],
   gate=PR_GATE),
 M('vp_prune_rules', 'Budama Kuralları', 'Pruning Rules', 'multiselect',
   'Budamanın güvenli yapılması için kurallar. Budama kullanıcı ve içerik kalitesi için yapılır; Google, yalnız siteyi taze göstermek için eski içerik kaldırmanın sıralamaya yardım etmeyeceğini yazar.',
   'İçerik denetimi yapılacaksa.', 'Karar listesi onaydan geçer, aşamalı uygulanır, 3 ay sonra etkisi ölçülür.',
   'İçerik budamada: {labels}.', [SEOY, LSEO, CSEO],
   [O('approval', 'Karar listesi onaydan geçer (önerilen)', 'Uygulamadan önce kontrol.', 'Her denetimde.', 'İçerik sorumlusu listeyi onaylar.', 'Claude\'un önerdiği karar listesi (sayfa, ölçütler, karar, hedef adres, gerekçe) uygulanmadan önce içerik sorumlusunun onayından geçer.'),
    O('no_chain', 'Yönlendirme zinciri yok, iç bağlantılar güncellenir (önerilen)', 'Eski adres doğrudan son adrese.', 'Birleştirme ve yönlendirmede.', 'A → C (A → B → C değil).', 'Yönlendirmeler doğrudan son adrese gider (zincir yok; Google en çok 10 adım izler); sitedeki iç bağlantılar ve menüler yeni adrese güncellenir.'),
    O('no_home', 'İlgisiz sayfaya ya da ana sayfaya toplu yönlendirme yok (önerilen)', 'Yönlendirme yalnız karşılığı olan sayfaya.', 'Kaldırma ve yönlendirmede.', 'Karşılığı yoksa 404 / 410.', 'Yönlendirme yalnız içeriğin gerçek karşılığına yapılır; karşılığı olmayan sayfa ana sayfaya ya da ilgisiz bir sayfaya yönlendirilmez, 404 / 410 döner.'),
    O('sitemap', 'Site haritası ve iç arama güncellenir', 'Kaldırılan ve noindex sayfalar haritadan çıkar.', 'Her denetimde.', 'Site haritasında yalnız 200 dönen sayfalar.', 'Kaldırılan, yönlendirilen ve noindex yapılan sayfalar site haritasından ve iç arama dizininden çıkarılır.'),
    O('staged', 'Aşamalı uygulama', 'Toplu silme yerine gruplar hâlinde.', 'Çok sayfalı arşivlerde.', 'Ayda en çok 50 sayfa.', 'Kararlar gruplar hâlinde uygulanır; her grubun etkisi görülmeden sonraki gruba geçilmez.'),
    O('backup', 'Yedek ve geri alma kaydı', 'Silinen içerik geri getirilebilir.', 'Kaldırma ve birleştirmede.', 'Eski metin arşivde saklanır.', 'Kaldırılan ve birleştirilen sayfaların metni ve adresi arşivlenir; yönlendirme haritası (eski adres → yeni adres, tarih, karar) saklanır.'),
    O('measure', 'Etki 3 ay sonra ölçülür (önerilen)', 'Önce / sonra karşılaştırma.', 'Her denetimde.', 'Birleştirilen rehberin tıklaması.', 'Budamadan 3 ay sonra birleştirilen ve güncellenen sayfaların ve sitenin organik tıklama ve dönüşümü önceki dönemle karşılaştırılır; olumsuz etki varsa karar geri alınır.'),
    O('no_fresh', 'Taze görünmek için silme ve tarih değiştirme yok', 'Google\'ın yararlı içerik ilkesi.', 'Her denetimde.', 'Yalnız tarih güncellemesi yapılmaz.', 'İçerik yalnız siteyi taze göstermek için toplu olarak kaldırılmaz; esaslı değişiklik yapılmadan güncelleme tarihi değiştirilmez.')],
   gate=PR_GATE,
   recommend=[{'field': 'vp_prune_actions', 'map': {'merge': ['no_chain', 'backup'], 'redirect': ['no_chain', 'no_home'], 'remove': ['no_home', 'sitemap', 'backup'], 'noindex': ['sitemap'], 'update': ['no_fresh']}},
              {'field': 'vp_prune_cycle', 'map': {v: ['approval', 'measure'] for v in ['yearly', 'half', 'quarterly']}}]),
]
PRUNE_SECTION = {'id': 'vp_prune', 'name': 'İçerik Budama ve Birleştirme', 'en': 'Content Pruning & Consolidation', 'icon': '✂',
  'desc': 'Var olan içeriklerin düzenli denetimi: zayıf içerik eşikleri, güncelle / birleştir / yönlendir / noindex / kaldır kararları, korunan içerikler ve güvenli uygulama kuralları',
  'guide': {'purpose': 'Zamanla eskiyen, birbirini tekrar eden ya da hiç okunmayan içerikler sitenin kalitesini düşürür. Bu bölüm her içeriğe gerekçeli bir karar verdirir: çoğu güncellenir ya da birleştirilir, yalnız gerçekten değersiz olanlar kaldırılır.',
            'criteria': ['Denetim sıklığı ve eşikler belli mi?',
                         'Mevsimsel, yasal ve bağlantı alan sayfalar korunuyor mu?',
                         'Birleştirmede eski adresler doğrudan yeni adrese 301 ile yönleniyor mu?',
                         'Etki 3 ay sonra ölçülüyor mu?'],
            'pitfalls': ['Yalnız siteyi “taze” göstermek için toplu içerik silmek ya da tarihleri değiştirmek.',
                         'Kaldırılan sayfaları ana sayfaya yönlendirmek.',
                         'Mevsimsel sayfaları dönem dışı düşük trafik yüzünden silmek.'],
            'resources': [SRC_HELPFUL, SRC_REDIR, SRC_HTTPERR, SRC_NOINDEX]}}
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_content'][0]
SECTIONS.insert(_k + 1, PRUNE_SECTION)

# ---------- 2026-12-15: mevcut müşteri ve sadakat planı (kullanıcı isteği) ----------
# Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelik (RG 15.7.2015 / 29417; değişiklik RG 4.1.2020 / 30998), 2026-12-15 okundu:
# m. 6/1 alınan mal / hizmetin değişiklik, kullanım ve bakımına yönelik iletilere ayrıca onay gerekmez; m. 6/2 abonelik, tahsilat, teslimat gibi
# bilgilendirmelerde onay gerekmez ama tanıtım yapılamaz; m. 10 ret talebinden sonra gönderim 3 iş günü içinde durur; m. 9/6 (2020) ret 3 iş günü içinde İYS'ye bildirilir.
SRC_TEI = R('Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelik (RG 15.7.2015 / 29417)', 'https://resmigazete.gov.tr/eskiler/2015/07/20150715-4.htm',
            'm. 6/1: alınan mal / hizmetin değişiklik, kullanım ve bakımına yönelik iletilere ayrıca onay gerekmez; m. 6/2: abonelik, tahsilat, teslimat gibi bilgilendirmelerde onay gerekmez ama tanıtım yapılamaz; m. 10: ret sonrası gönderim 3 iş günü içinde durur.')
SRC_TEI20 = R('Ticari İletişim ve Ticari Elektronik İletiler Hakkında Yönetmelikte Değişiklik (RG 4.1.2020 / 30998)', 'https://www.resmigazete.gov.tr/eskiler/2020/01/20200104-2.htm',
              'İYS düzenlemeleri; ret bildirimleri 3 iş günü içinde İYS\'ye bildirilir (m. 9/6).')
_ch = [f for f in F_SCOPE if f['id'] == 'vp_channels'][0]
_il = [k for k, o in enumerate(_ch['options']) if o['value'] == 'links'][0]
_ch['options'].insert(_il + 1, O('customers', 'Mevcut müşteri ve sadakat', 'Var olan müşterilerle tekrar satın alma, çapraz satış, yenileme ve sadakat çalışmaları.', 'Tekrar satın alma, abonelik ya da sözleşme yenilemesi varsa.', 'Yeniden satın alma hatırlatması, sadakat programı.',
  'Mevcut müşteri ve sadakat çalışmaları yıllık plana girer; hedefler, programlar ve izin kuralları Mevcut Müşteri ve Sadakat Planı bölümündedir.'))
ALL.append('customers')
_rc = _ch.get('recommend') or []
if isinstance(_rc, dict):
    _rc = [_rc]
_rc.append({'field': 'vp_value_basis', 'map': {'ltv': ['customers'], 'year1': ['customers']}})
_ch['recommend'] = _rc
CU_GATE = [{'field': 'vp_channels', 'in': ['customers']}]
CRMM = 'poz:pazarlama:product_solution_marketing/musteri-pazarlamasi-yoneticisi/musteri-referans-programlari-uzmani'
F_CUST = [
 M('vp_cust_goals', 'Mevcut Müşteri Hedefleri', 'Existing Customer Goals', 'matrix',
   'Başlangıç değeri ve yıl sonu hedefi. Veri CRM, e-ticaret ya da muhasebe sisteminden gelir; Search Console ya da GA4 bu göstergeleri vermez.',
   'Mevcut müşteri çalışmaları planlanıyorsa.', 'Elde tutma %55 → %62, tekrar satın alma %28 → %35.',
   'Mevcut müşteri hedefleri: {rows}.', [ROI, ANAL],
   rows=[{'id': 'retention', 'label': 'Yıllık elde tutma oranı (%)'}, {'id': 'repeat', 'label': 'Tekrar satın alma oranı (%)'}, {'id': 'freq', 'label': 'Müşteri başına yılda satın alma'}, {'id': 'churn', 'label': 'Aylık kayıp (churn) oranı (%) — abonelikte'}, {'id': 'nps', 'label': 'NPS'}],
   rowHead='Gösterge',
   cols=[{'id': 'base', 'label': 'Başlangıç', 'type': 'number', 'decimals': 1},
         {'id': 'target', 'label': 'Yıl sonu hedefi', 'type': 'number', 'decimals': 1}],
   mxNote='Başlangıç bilinmiyorsa boş bırakın; Claude son 12 ayın müşteri verisinden (toplu ya da maskeli) hesaplar. Dönüşüm Değeri\'ndeki yılda satın alma sayısı ve müşteri olarak kalma süresi bu hedeflerle tutarlı olmalı.',
   gate=CU_GATE),
 M('vp_cust_segments', 'Müşteri Segmentleri', 'Customer Segments', 'multiselect',
   'Mevcut müşterilerin hangi ölçütlerle gruplanacağı.', 'Mevcut müşteri çalışmaları planlanıyorsa.', 'Yaşam döngüsü + son alım / sıklık / tutar.',
   'Mevcut müşteri segmentleri: {labels}.', [ANAL, CRMM],
   [O('lifecycle', 'Yaşam döngüsü: yeni, aktif, riskli, kayıp (önerilen)', 'Son alımdan geçen süreye göre.', 'Her işte.', '90 gündür alım yapmayan “riskli”.', 'Müşteriler son satın alma ya da kullanımdan geçen süreye göre yeni, aktif, riskli ve kayıp olarak gruplanır; süreler ürünün doğal satın alma aralığına göre belirlenir.'),
    O('rfm', 'Son alım, sıklık ve tutar (RFM)', 'Değere göre sıralama.', 'Yeterli satış geçmişi varsa.', 'En değerli %20.', 'Müşteriler son alım, satın alma sıklığı ve toplam tutara göre puanlanır; en değerli grup ayrıca izlenir.'),
    O('product', 'Satın aldığı ürün / hizmet', 'Çapraz satış için.', 'Birden çok ürün varsa.', 'Ürün A alanlara ürün B.', 'Müşteriler aldıkları ürün / hizmete göre gruplanır; çapraz satış önerileri bu gruplara göre yapılır.'),
    O('tier', 'Değer katmanı / sadakat seviyesi', 'Sadakat programı seviyeleri.', 'Sadakat programı varsa.', 'Gümüş, altın, platin.', 'Müşteriler sadakat programı seviyesine ya da yıllık harcamaya göre katmanlanır.'),
    O('accounts', 'Kurumsal hesaplar ve sözleşme dönemi', 'B2B müşteriler.', 'Sözleşmeli kurumsal müşteriler varsa.', 'Sözleşmesi 90 gün içinde bitenler.', 'Kurumsal müşteriler sözleşme bitiş tarihine ve hesap büyüklüğüne göre gruplanır; yenileme çalışması bitişten önce başlar.')],
   gate=CU_GATE,
   recommend=[{'field': 'business_model', 'map': {'b2b': ['lifecycle', 'accounts', 'product'], 'b2c': ['lifecycle', 'rfm', 'product'], 'b2b2c': ['lifecycle', 'rfm', 'accounts']}}]),
 M('vp_cust_programs', 'Mevcut Müşteri Programları', 'Existing Customer Programs', 'multiselect',
   'Yıl boyunca mevcut müşterilere yönelik çalışmalar. Tanıtım içerenler ticari ileti iznine tabidir; kullanım ve bilgilendirme iletileri ayrıdır.',
   'Mevcut müşteri çalışmaları planlanıyorsa.', 'Hoş geldin serisi, yeniden satın alma hatırlatması, çapraz satış, kayıp müşteriyi geri kazanma.',
   'Mevcut müşteri programları: {labels}.', [CRMM, ROI],
   [O('onboarding', 'Hoş geldin ve ilk kullanım serisi (önerilen)', 'Satın almadan sonra kullanım rehberi.', 'Her işte.', 'Kurulum rehberi, ipuçları.', 'Satın almadan sonra ürün / hizmetin kullanımına yönelik bir ileti serisi gönderilir; bu iletiler kullanım odaklıdır, tanıtım içerirse ticari ileti izni aranır.'),
    O('repurchase', 'Yeniden satın alma hatırlatması', 'Tüketim süresine göre.', 'Tekrar alınan ürünlerde.', 'Ürün bitmeden 1 hafta önce hatırlatma.', 'Tekrar alınan ürünlerde tahmini bitiş zamanına göre hatırlatma gönderilir; teklif içeriyorsa ticari ileti izni aranır.'),
    O('cross_sell', 'Çapraz ve üst satış', 'Tamamlayıcı ürün ya da üst paket.', 'Birden çok ürün / paket varsa.', 'Temel paketten profesyonel pakete.', 'Satın alınanı tamamlayan ürün ya da üst paket önerilir; öneri yalnız ticari ileti izni olan müşterilere iletiyle, diğerlerine site / panel içinde gösterilir.'),
    O('renewal', 'Yenileme ve abonelik bitiş hatırlatması', 'Sözleşme / abonelik bitmeden önce.', 'Abonelik ya da süreli sözleşme varsa.', 'Bitişten 30 gün önce.', 'Abonelik ve sözleşme bitişinden önce yenileme hatırlatması gönderilir; yalnız bilgilendirme içeren hatırlatma tanıtım içermez.'),
    O('winback', 'Riskli ve kayıp müşteriyi geri kazanma', 'Uzun süredir alım yapmayanlar.', 'Kayıp oranı yüksekse.', '180 gündür alım yok → geri dönüş teklifi.', 'Riskli ve kayıp müşterilere geri kazanma teklifi yalnız ticari ileti izni varsa gönderilir; yanıt vermeyenler bir süre sonra listeden çıkarılır.'),
    O('loyalty', 'Sadakat / puan programı', 'Puan, seviye, ayrıcalık.', 'Tekrar satın alma sıksa.', 'Her 100 TL\'ye 5 puan.', 'Sadakat programının koşulları (puan kazanma ve kullanma, değeri, son kullanma süresi, programın değiştirilmesi ve sona ermesi) yazılı olarak yayımlanır.'),
    O('vip', 'En değerli müşteri ayrıcalıkları', 'Öncelikli destek, erken erişim.', 'Değer katmanı varsa.', 'Yeni ürüne erken erişim.', 'En değerli müşteri grubuna öncelikli destek ve erken erişim gibi ayrıcalıklar tanınır.'),
    O('feedback', 'Memnuniyet anketi ve yorum isteme', 'NPS, değerlendirme.', 'Anket ya da yorum toplanıyorsa.', 'Teslimattan 7 gün sonra anket.', 'Satın almadan sonra memnuniyet anketi gönderilir; yorum isteme karşılığında ödül verilmez ve olumlu yorum seçilerek istenmez.'),
    O('content', 'Müşteri içerikleri ve bülten', 'Kullanım rehberi, ipuçları, yenilikler.', 'Her işte.', 'Aylık müşteri bülteni.', 'Mevcut müşterilere kullanım rehberi, ipucu ve yenilik içerikleri hazırlanır; bülten tanıtım içeriyorsa ticari ileti izni aranır.'),
    O('community', 'Müşteri topluluğu ve etkinlikleri', 'Kullanıcı grubu, webinar.', 'Kullanıcı topluluğu kurulabiliyorsa.', 'Çeyreklik kullanıcı buluşması.', 'Müşteri topluluğu ve etkinlikleri yıllık takvime yerleştirilir (İçerik Planlama › Etkinlik Kayıtları).')],
   gate=CU_GATE,
   recommend=[{'field': 'vp_cust_segments', 'map': {'lifecycle': ['onboarding', 'winback'], 'rfm': ['vip'], 'product': ['cross_sell'], 'tier': ['loyalty', 'vip'], 'accounts': ['renewal']}}]),
 M('vp_cust_rules', 'İleti ve İzin Kuralları', 'Message & Consent Rules', 'multiselect',
   'Mevcut müşterilere gönderilen iletilerde tanıtım ile bilgilendirme ayrımı, ret ve kişisel veri kuralları. Hukuki metin değildir; hukuk birimiyle teyit edilir.',
   'Mevcut müşteri çalışmaları planlanıyorsa.', 'Tanıtım izinli, bilgilendirmede tanıtım yok, ret 3 iş günü içinde.',
   'Mevcut müşteri iletilerinde: {labels}.', [CRMM, REG, KVKK],
   [O('promo_consent', 'Tanıtım içeren ileti yalnız ticari ileti izniyle (önerilen)', 'Çapraz satış, teklif, geri kazanma.', 'Tanıtım içeren program varsa.', 'İYS\'de izni olmayan müşteriye teklif gönderilmez.', 'Tanıtım içeren iletiler (teklif, çapraz satış, geri kazanma, sadakat kampanyası) yalnız ticari elektronik ileti izni olan ve İYS\'de reddetmemiş müşterilere gönderilir; tacir / esnaf alıcılarda önceden onay gerekmez ama ret hakkı geçerlidir.'),
    O('info_no_promo', 'Bilgilendirme iletilerinde tanıtım yok (önerilen)', 'Sipariş, teslimat, abonelik, tahsilat.', 'Her işte.', 'Kargo bildirimine indirim eklenmez.', 'Abonelik, tahsilat, sipariş ve teslimat gibi bilgilendirme iletileri izin gerektirmez ama bunlarda ürün / hizmet tanıtımı yapılmaz (Yönetmelik m. 6/2).'),
    O('usage_ok', 'Kullanım ve bakım iletileri kullanım odaklı', 'Alınan ürünün değişiklik, kullanım ve bakımı.', 'Hoş geldin ve rehber iletilerinde.', 'Kurulum ipuçları.', 'Alınan mal / hizmetin değişiklik, kullanım ve bakımına yönelik iletiler (Yönetmelik m. 6/1) yalnız bu konuyla sınırlı tutulur; yeni ürün tanıtımı eklenmez.'),
    O('optout', 'Ret 3 iş günü içinde uygulanır (önerilen)', 'Ret talebinin işlenmesi.', 'Ticari ileti gönderiliyorsa.', 'Ret → İYS\'ye bildirim ve gönderim durur.', 'Ret talebinden sonra en geç 3 iş günü içinde ticari ileti gönderimi durdurulur ve ret İYS\'ye bildirilir (Yönetmelik m. 10, m. 9/6).'),
    O('frequency', 'Ortak frekans sınırı', 'Bütün kanallarda toplam.', 'Birden çok kanal varsa.', 'Haftada en çok 2 tanıtım iletisi.', 'Bir müşteriye bütün kanallardan (e-posta, SMS, WhatsApp, bildirim) giden tanıtım iletilerinin toplamı ortak bir sınırla tutulur.'),
    O('privacy', 'Segmentlemede kişisel veri kuralları', 'Aydınlatma, en az veri, özel nitelikli veri yok.', 'Kişisel veriyle segmentleme yapılıyorsa.', 'Sağlık verisiyle hedefleme yapılmaz.', 'Segmentleme ve kişiselleştirme aydınlatma metninde anlatılan amaçlarla sınırlı tutulur; özel nitelikli kişisel veri kullanılmaz; profilleme için açık rıza gerekip gerekmediği hukuk birimiyle teyit edilir.'),
    O('loyalty_terms', 'Sadakat ve ödül koşulları yazılı', 'Puan, ödül ve çekiliş koşulları.', 'Sadakat programı ya da ödüllü kampanya varsa.', 'Puanlar 12 ay geçerli.', 'Sadakat programı ve ödüllü kampanyaların koşulları önceden yazılı yayımlanır; çekiliş ya da ikramiyeli kampanya yapılacaksa mevzuattaki izin şartı hukuk birimiyle teyit edilir.')],
   gate=CU_GATE,
   recommend=[{'field': 'vp_cust_programs', 'map': {'cross_sell': ['promo_consent'], 'winback': ['promo_consent', 'optout'], 'repurchase': ['promo_consent'], 'renewal': ['info_no_promo'], 'onboarding': ['usage_ok'], 'loyalty': ['loyalty_terms', 'promo_consent'], 'content': ['promo_consent']}},
              {'field': 'vp_channels', 'map': {'customers': ['promo_consent', 'info_no_promo', 'optout']}}]),
]
CUST_SECTION = {'id': 'vp_customers', 'name': 'Mevcut Müşteri ve Sadakat Planı', 'en': 'Existing Customer & Loyalty Plan', 'icon': '♡',
  'desc': 'Mevcut müşterilerle yıllık çalışma: elde tutma ve tekrar satın alma hedefleri, segmentler, hoş geldin / yeniden satın alma / çapraz satış / yenileme / geri kazanma / sadakat programları ve ileti izin kuralları',
  'guide': {'purpose': 'Yeni müşteri kazanmak çoğu işte mevcut müşteriyi tutmaktan pahalıdır. Bu bölüm mevcut müşteriye yönelik çalışmaları yıllık takvime bağlar ve tanıtım ile bilgilendirme iletileri arasındaki yasal ayrımı kural olarak yazar.',
            'criteria': ['Elde tutma ve tekrar satın alma için başlangıç ve hedef var mı?',
                         'Tanıtım içeren iletiler yalnız izinli müşterilere mi gidiyor?',
                         'Bilgilendirme iletileri tanıtımdan ayrı mı?',
                         'Dönüşüm Değeri\'ndeki yaşam boyu değer varsayımları bu hedeflerle tutarlı mı?'],
            'pitfalls': ['Kargo ya da fatura bildirimine indirim, yeni ürün tanıtımı eklemek.',
                         'Ret talebini sistemde geç işlemek.',
                         'Bütün müşterilere aynı teklifi göndermek.'],
            'resources': [SRC_TEI, SRC_TEI20]}}
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_retarget'][0]
SECTIONS.insert(_k + 1, CUST_SECTION)
_co['showIf'][0]['in'].append('customers')

# ---------- 2026-12-15: çok dilli ve uluslararası plan (kullanıcı isteği) ----------
# Google (2026-12-15 okundu): her dil sürümü ayrı adreste; dile ya da IP'ye göre otomatik yönlendirme yapılmaz; dil sayfanın görünür içeriğinden
# anlaşılır (lang ve hreflang dil tespitinde kullanılmaz); her sürüm kendini ve diğerlerini listeler, karşılıklı değilse etiketler yok sayılır;
# otomatik dönüştürme (çeviri dahil) ile değer katmadan çok sayfa üretmek ölçekli içerik kötüye kullanımı örneğidir.
SRC_MULTI = R('Google Arama — Çok bölgeli ve çok dilli siteler', 'https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites',
              'Her dil sürümü için ayrı adres; dile ya da IP\'ye göre otomatik yönlendirme yapılmaz; Google sayfanın dilini görünür içerikten belirler, lang özelliğini ve adresi kullanmaz.')
SRC_LOCALIZED = R('Google Arama — Sayfanızın yerelleştirilmiş sürümleri', 'https://developers.google.com/search/docs/specialty/international/localized-versions',
                  'Her dil sürümü kendini ve diğer bütün sürümleri listeler; iki sayfa karşılıklı işaret etmezse etiketler yok sayılır; x-default yedek sayfa içindir.')
SRC_SCALED = R('Google Arama — Spam politikaları (Ölçekli içerik kötüye kullanımı)', 'https://developers.google.com/search/docs/essentials/spam-policies#scaled-content',
               'Kullanıcıya değer katmadan otomatik dönüşümlerle (eş anlamlılaştırma, çeviri) çok sayıda sayfa üretmek ölçekli içerik kötüye kullanımı örneğidir.')
LANGS = [('tr', 'Türkçe'), ('en', 'İngilizce'), ('ar', 'Arapça'), ('de', 'Almanca'), ('ru', 'Rusça'), ('other', 'Diğer dil')]
I18N_GATE = [dict(c) for c in GATE] + [{'field': 'locales', 'in': ['Multi Language', 'Locale Ready']}]
F_I18N = [
 M('vp_lang_plan', 'Dil ve Pazar Dağılımı', 'Language & Market Split', 'matrix',
   'Her dil için hedef pazar, içerik payı, reklam bütçesi payı, içerik yaklaşımı ve öncelik. Satırlar Ortak Bilgiler › Diller\'den gelir.',
   'Site birden çok dilde yayımlanıyorsa.', 'Türkçe — Türkiye — içerik %70, reklam %60 · İngilizce — Almanya, Birleşik Krallık — içerik %30, reklam %40, yerelleştirme.',
   'Dil ve pazar dağılımı: {rows}.', [SEOY, PLAN],
   rows=[{'id': v, 'label': l} for v, l in LANGS], rowsFrom='mk_languages', rowHead='Dil',
   cols=[{'id': 'market', 'label': 'Hedef ülke / pazar', 'type': 'text', 'placeholder': 'ör. Almanya, Avusturya'},
         {'id': 'content', 'label': 'İçerik payı', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100, 'decimals': 0},
         {'id': 'ads', 'label': 'Reklam bütçesi payı', 'type': 'number', 'unit': '%', 'min': 0, 'max': 100, 'decimals': 0},
         {'id': 'approach', 'label': 'İçerik yaklaşımı', 'type': 'select', 'options': [{'value': 'translate', 'label': 'Çeviri (aynı içerik)'}, {'value': 'localize', 'label': 'Yerelleştirme (uyarlanmış)'}, {'value': 'original', 'label': 'Pazara özgü içerik'}]},
         {'id': 'priority', 'label': 'Öncelik', 'type': 'select', 'options': [{'value': 'A', 'label': 'A'}, {'value': 'B', 'label': 'B'}, {'value': 'C', 'label': 'C'}]}],
   mxNote='İçerik ve reklam payları ayrı ayrı toplamda %100 olmalı. Pazar boşsa dil bütün ülkelerde aynı kabul edilir.',
   gate=I18N_GATE),
 M('vp_lang_rules', 'Çok Dilli Plan Kuralları', 'Multilingual Plan Rules', 'multiselect',
   'Dil sürümlerinin planlanma, araştırma, yayın ve ölçüm kuralları. Teknik kurallar (hreflang, adres yapısı, çeviri yayın politikası) Kararlar › Çok Dillilik\'tedir.',
   'Site birden çok dilde yayımlanıyorsa.', 'Her dil için ayrı anahtar kelime araştırması, dil sürümleri birlikte yayımlanır, reklamlar dil ve ülkeye göre ayrı.',
   'Çok dilli planda: {labels}.', [SEOY, CSEO, PLAN],
   [O('kw_per_lang', 'Her dil için ayrı anahtar kelime araştırması (önerilen)', 'Çeviri kelime değil, o dilde aranan kelime.', 'Her çok dilli planda.', 'İngilizce rehber için İngilizce arama hacmi.', 'Her dil ve pazar için anahtar kelimeler o dilde ve o ülkenin verisiyle ayrıca araştırılır; Türkçe kelimelerin çevirisi hedef kelime sayılmaz.'),
    O('localize', 'Yerelleştirme: para birimi, ölçü, örnek, yasal bilgi', 'Metnin pazara uyarlanması.', 'Yerelleştirme yaklaşımında.', 'Fiyatlar euro, telefon ülke koduyla.', 'Yerelleştirilen içerikte para birimi, ölçü birimleri, tarih biçimi, örnekler, iletişim bilgileri ve yasal metinler hedef pazara uyarlanır.'),
    O('full_translation', 'Sayfa bütünüyle çevrilir (önerilen)', 'Yalnız menü ve kalıp metin değil.', 'Her dil sürümünde.', 'Gövde metni de çevrilmiş.', 'Dil sürümünde sayfanın ana içeriği de o dilde olur; yalnız menü ve kalıp metni çevrilip içeriği başka dilde bırakılan sayfa yayımlanmaz.'),
    O('no_scaled', 'Değer katmayan toplu çeviri sayfası üretilmez (önerilen)', 'Ölçekli içerik kötüye kullanımı.', 'Makine çevirisi kullanılıyorsa.', 'Yalnız talebi olan sayfalar çevrilir.', 'Bütün siteyi otomatik çeviriyle çoğaltmak yerine hedef pazarda talebi olan sayfalar çevrilir; makine çevirisi yayımlanmadan önce o dili bilen biri tarafından kontrol edilir.'),
    O('release_together', 'Dil sürümleri birlikte ya da belirli gecikmeyle yayımlanır', 'Yayın takvimi.', 'İçerik planında.', 'İngilizce sürüm Türkçeden en geç 2 hafta sonra.', 'Her içeriğin dil sürümleri içerik takviminde ayrı satır olarak planlanır; ana dilden sonra en geç belirlenen süre içinde yayımlanır ve yayımlanınca hreflang bağlantıları her iki tarafta da güncellenir.'),
    O('no_auto_redirect', 'Dile ya da konuma göre otomatik yönlendirme yok', 'Kullanıcı dili kendi seçer.', 'Her çok dilli sitede.', 'Dil seçici, yönlendirme yok.', 'Ziyaretçi tarayıcı diline ya da IP\'ye göre başka dil sürümüne otomatik yönlendirilmez; dil seçici her sayfada görünür.'),
    O('ads_per_lang', 'Reklamlar dil ve ülkeye göre ayrı', 'Kampanya başına tek dil.', 'Reklam kanalı varsa.', 'Almanya kampanyası Almanca reklamla.', 'Reklam kampanyaları dil ve hedef ülke başına ayrı kurulur; reklam metni ve açılış sayfası hedeflenen dilde olur; bütçe Dil ve Pazar Dağılımı\'ndaki paylara göre dağıtılır.'),
    O('local_days', 'Her pazarın özel günleri ve mevsimleri', 'Pazara göre takvim.', 'Birden çok ülke hedefleniyorsa.', 'Almanya için farklı tatil ve sezonlar.', 'Her hedef pazarın resmî tatilleri, özel günleri ve sezonları ayrı takvim olarak planlanır; Türkiye takvimi diğer pazarlara uygulanmaz.'),
    O('local_law', 'Her pazarın mevzuatı ayrıca kontrol edilir', 'Gizlilik, tüketici, reklam kuralları.', 'Yurt dışı pazar hedefleniyorsa.', 'AB pazarında GDPR ve tüketici kuralları.', 'Hedef pazarın kişisel veri, tüketici ve reklam mevzuatı ayrıca kontrol edilir (hukuk birimiyle); Türkiye için yazılan kurallar diğer pazarlara otomatik uygulanmaz.'),
    O('owner_per_lang', 'Her dilin sorumlusu', 'Editör ya da çevirmen.', 'Her çok dilli planda.', 'İngilizce: dışarıdan editör.', 'Her dil sürümünün içerik ve kalite sorumlusu belirlenir; o dili bilmeyen kişi içerik onaylamaz.'),
    O('measure_per_lang', 'Sonuçlar dil ve ülkeye göre ölçülür', 'Search Console ve GA4 kırılımı.', 'Her çok dilli planda.', 'İngilizce sürüm: Almanya\'dan tıklama.', 'Organik ve reklam sonuçları dil sürümüne (adres öneki ya da alan adı) ve ülkeye göre ayrı raporlanır.')],
   gate=I18N_GATE,
   recommend=[{'field': 'locales', 'map': {'Multi Language': ['kw_per_lang', 'full_translation', 'no_scaled', 'release_together', 'no_auto_redirect', 'measure_per_lang'], 'Locale Ready': ['kw_per_lang', 'no_scaled']}},
              {'field': 'operating_region', 'map': {'national_intl': ['local_days', 'local_law', 'ads_per_lang'], 'international': ['local_days', 'local_law', 'ads_per_lang', 'localize']}}]),
 M('vp_lang_delay', 'Dil Sürümü Yayın Gecikmesi', 'Translation Release Delay', 'number',
   'Ana dildeki içerik yayımlandıktan sonra diğer dil sürümlerinin en geç kaç gün içinde yayımlanacağı.', 'Dil sürümleri ayrı yayımlanıyorsa.', '14 gün.',
   'Dil sürümleri ana dilden en geç {value} sonra yayımlanır.', [CSEO],
   unit='gün', min=0, max=180, default=14,
   gate=I18N_GATE + [{'field': 'vp_lang_rules', 'in': ['release_together']}]),
]
I18N_SECTION = {'id': 'vp_i18n', 'name': 'Çok Dilli ve Uluslararası Plan', 'en': 'Multilingual & International Plan', 'icon': '◎',
  'desc': 'Birden çok dilde yayımlanan sitelerde dil ve pazar başına içerik ve reklam payı, içerik yaklaşımı, anahtar kelime araştırması, yayın takvimi ve ölçüm kuralları',
  'guide': {'purpose': 'Çok dilli bir site, her dilde ayrı bir pazar demektir. Bu bölüm dil sürümlerini yıllık plana bağlar: hangi dile ne kadar içerik ve bütçe ayrılacağı, içeriğin çevrilip çevrilmeyeceği ya da uyarlanacağı ve sonuçların nasıl ölçüleceği.',
            'criteria': ['Her dil için hedef pazar ve içerik / reklam payı belli mi?',
                         'Anahtar kelimeler her dilde ayrıca araştırılıyor mu?',
                         'Dil sürümlerinin yayın gecikmesi ve sorumlusu belli mi?',
                         'Hreflang ve çeviri yayın kararları (Kararlar › Çok Dillilik) bu planla tutarlı mı?'],
            'pitfalls': ['Türkçe anahtar kelimeleri çevirip hedef kelime saymak.',
                         'Bütün siteyi makine çevirisiyle kontrol etmeden çoğaltmak.',
                         'Ziyaretçiyi tarayıcı diline göre otomatik yönlendirmek.'],
            'resources': [SRC_MULTI, SRC_LOCALIZED, SRC_SCALED]}}
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_geo_budget'][0]
SECTIONS.insert(_k + 1, I18N_SECTION)

# ---------- 2026-12-15: kreatif üretim planı (kullanıcı isteği; 12. menü oturumundan devir) ----------
# Yıllık plan içerik sayısını sayıyordu, reklam kreatiflerinin üretimini planlamıyordu. Bu bölüm kanal başına kreatif ihtiyacını
# yenileme sıklığıyla (Meta Kreatif Yenileme Sıklığı, Google Reklam Metni Yenileme Sıklığı) çarpar, üreticiyi, yapay zekâ kurallarını,
# kampanya öncesi teslim tarihini ve süreli hakları (lisans, kişi izni, içerik üreticisi) bağlar. Kaynaklar daha önce doğrulanmış olanlardır
# (Kreatif Tasarım 2026-12-03, bu dosya 2026-12-14 / 15); Meta önemli düzenleme sayfasının gövdesi 2026-12-15'te okunamadı, ondan yeni iddia yazılmadı.
SRC_METAAI = R('Meta — Yapay zekâ ile üretilmiş içerik etiketleme yaklaşımı', 'https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/',
               'Facebook, Instagram ve Threads\'te yapay zekâ ile üretilmiş ya da değiştirilmiş gerçekçi görsel ve videoların etiketlenmesi.')
SRC_FSEK = R('5846 sayılı Fikir ve Sanat Eserleri Kanunu', 'https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=5846&MevzuatTur=1&MevzuatTertip=5',
             'Fotoğraf, illüstrasyon, müzik ve videonun kullanım hakları; lisanssız eser kullanılmaz.')
ARTD = 'poz:tasarim:19.03/kampanya-ve-reklam-tasarimi/art-direktor'
ADDES = 'poz:tasarim:19.03/kampanya-ve-reklam-tasarimi/reklam-tasarimcisi'
CRPM = 'poz:tasarim:19.08/yaratici-proje-ve-kaynak-yonetimi/yaratici-proje-yoneticisi'
GENAI = 'poz:tasarim:19.06/yaratici-teknoloji-ve-uretken-yapay-zeka/uretken-yapay-zeka-tasarim-uzmani'
LICN = 'poz:tasarim:19.08/yaratici-varlik-telif-ve-arsiv-yonetimi/telif-ve-lisans-koordinatoru'
ARCHV = 'poz:tasarim:19.08/yaratici-varlik-telif-ve-arsiv-yonetimi/dijital-arsiv-uzmani'
COPYR = 'poz:hukuk:05.07/fikri-mulkiyet-haklari-ekibi/telif-haklari-uzmani'
CR_CH = ['google_ads', 'meta_ads', 'linkedin_ads', 'tiktok_ads', 'microsoft_ads', 'marketplace_ads', 'other_ads', 'awareness']
CR_GATE = [{'field': 'vp_channels', 'in': CR_CH}]
_ch = _F(F_SCOPE, 'vp_channels')
CR_ROWS = [{'id': o['value'], 'label': o['label'].replace(' (önerilen)', '')} for o in _ch['options'] if o['value'] in CR_CH]
CR_REFRESH = [{'value': 'channel', 'label': 'Kanal kararına göre (Meta / Google)'}, {'value': '2w', 'label': '2 haftada bir'}, {'value': '4w', 'label': '4 haftada bir'},
              {'value': '8w', 'label': '8 haftada bir'}, {'value': 'quarterly', 'label': 'Üç ayda bir'}, {'value': 'none', 'label': 'Yenilenmez (yalnız ilk set)'}]
CR_EXEC = [{'value': 'internal', 'label': 'İç ekip'}, {'value': 'agency', 'label': 'Ajans'}, {'value': 'freelancer', 'label': 'Serbest çalışan'},
           {'value': 'ai', 'label': 'Yapay zekâ destekli + iç onay'}]
CR_KIND = [{'value': 'stock', 'label': 'Stok görsel / video'}, {'value': 'music', 'label': 'Müzik / ses'}, {'value': 'person', 'label': 'Kişi izni (model, çalışan, müşteri)'},
           {'value': 'creator', 'label': 'İçerik üreticisi / influencer kullanım hakkı'}, {'value': 'ai_tool', 'label': 'Yapay zekâ aracı lisansı'},
           {'value': 'font', 'label': 'Yazı tipi lisansı'}, {'value': 'other', 'label': 'Diğer'}]
CR_RCH = [{'value': v['id'], 'label': v['label']} for v in CR_ROWS] + [{'value': 'social', 'label': 'Organik sosyal medya'}, {'value': 'web', 'label': 'Web sitesi'}, {'value': 'print', 'label': 'Basılı / açık hava'}]
CR_RST = [{'value': 'active', 'label': 'Kullanımda'}, {'value': 'paused', 'label': 'Durduruldu'}, {'value': 'retired', 'label': 'Arşivde'}]
F_CREATIVE = [
 M('vp_cr_need', 'Kanal Başına Kreatif İhtiyacı', 'Creative Need per Channel', 'matrix',
   'Her reklam kanalında aynı anda yayında olacak reklam seti / grubu sayısı, set başına video, tek görsel, carousel ve metin varyasyonu sayısı ve yenileme sıklığı. Cortex bunları plan dönemiyle çarpıp yıllık kreatif ihtiyacını ve iş yükünü hesaplar. Satırlar Plana Girecek Kanallar\'dan gelir.',
   'Plana reklam kanalı ya da marka bilinirliği alındıysa.', 'Meta Ads — 3 reklam seti — set başına 1 video, 2 görsel, 1 carousel, 3 metin — kanal kararına göre (4 haftada bir) → yılda ~156 görsel / video.',
   'Kanal başına kreatif ihtiyacı: {rows}.', [ARTD, PAID, SEM],
   rows=CR_ROWS, rowsFrom='vp_channels', rowHead='Kanal',
   cols=[{'id': 'sets', 'label': 'Eş zamanlı reklam seti / grubu', 'type': 'number', 'min': 0, 'max': 200, 'decimals': 0},
         {'id': 'video', 'label': 'Video / set', 'type': 'number', 'min': 0, 'max': 50, 'decimals': 0},
         {'id': 'image', 'label': 'Tek görsel / set', 'type': 'number', 'min': 0, 'max': 50, 'decimals': 0},
         {'id': 'carousel', 'label': 'Carousel / set', 'type': 'number', 'min': 0, 'max': 50, 'decimals': 0},
         {'id': 'copy', 'label': 'Metin varyasyonu / set', 'type': 'number', 'min': 0, 'max': 50, 'decimals': 0},
         {'id': 'refresh', 'label': 'Yenileme', 'type': 'select', 'options': CR_REFRESH}],
   mxNote='Boş yenileme: Meta\'da Kreatif Yenileme Sıklığı, Google\'da Reklam Metni Yenileme Sıklığı, diğer kanallarda üç ayda bir kabul edilir. Bir kreatifin farklı ölçüleri (kare, dikey) ayrı sayılmaz.',
   gate=CR_GATE),
 M('vp_cr_makers', 'Kreatifleri Kim Üretir', 'Creative Production Owners', 'matrix',
   'Kreatif türü başına üreten (iç ekip, ajans, serbest çalışan ya da yapay zekâ destekli üretim + iç onay), bir adedin iç ekipte süresi ve teslim süresi. İç ekip ve yapay zekâ destekli üretim İçerik Planlama › İş Gücü kapasitesine sayılır; ajans ve serbest çalışan sayılmaz.',
   'Kanal başına kreatif ihtiyacı girildiyse.', 'Video — Ajans — 10 gün · Tek görsel — İç ekip — 45 dk — 2 gün · Metin varyasyonu — Yapay zekâ destekli + iç onay — 10 dk — 1 gün.',
   'Kreatif üretimi: {rows}.', [CRPM, ARTD],
   rows=[{'id': 'video', 'label': 'Video'}, {'id': 'image', 'label': 'Tek görsel'}, {'id': 'carousel', 'label': 'Carousel'}, {'id': 'copy', 'label': 'Reklam metni varyasyonu'}],
   rowHead='Kreatif türü',
   cols=[{'id': 'exec', 'label': 'Kim üretir', 'type': 'select', 'options': CR_EXEC},
         {'id': 'who', 'label': 'Yürüten (rol)', 'type': 'text', 'placeholder': 'ör. Grafik tasarımcı'},
         {'id': 'min', 'label': 'Bir adet (iç ekip)', 'type': 'number', 'unit': 'dk', 'min': 0, 'max': 6000, 'decimals': 0},
         {'id': 'days', 'label': 'Teslim süresi', 'type': 'number', 'unit': 'gün', 'min': 0, 'max': 90, 'decimals': 0}],
   mxNote='Süre boşsa video 240, tek görsel 45, carousel 90, metin varyasyonu 10 dk kabul edilir. Rol Pazarlama › Roller\'den seçilen rollerle eşleşir.',
   gate=CR_GATE),
 M('vp_cr_ai', 'Yapay Zekâ Destekli Kreatif Kuralları', 'AI-Assisted Creative Rules', 'multiselect',
   'Yapay zekâ ile üretilen ya da değiştirilen reklam kreatiflerinin etiket, kontrol ve kayıt kuralları. Görsel üslup kuralları Kreatif Tasarım › Stok ve Yapay Zekâ Görselleri\'ndedir.',
   'Kreatiflerden biri yapay zekâ destekli üretiliyorsa.', 'Gerçekçi yapay zekâ görseli etiketlenir, gerçek kişiye benzeyen yüz üretilmez, yayın öncesi insan kontrolü.',
   'Yapay zekâ destekli kreatiflerde: {labels}.', [GENAI, LAW],
   [O('label', 'Gerçekçi yapay zekâ görseli, karakteri ve sesi etiketlenir (önerilen)', 'Platform etiketi ve reklam mevzuatı.', 'Gerçekçi insan, mekân ya da ses üretiliyorsa.', '“Bu görsel yapay zekâ ile üretilmiştir.”',
      'Yapay zekâ ile üretilmiş ya da değiştirilmiş gerçekçi görsel, video, karakter ve ses platformun yapay zekâ bilgisi işaretiyle ve gerekiyorsa reklamın kendisinde açıkça belirtilir; insandan ayırt edilemeyen dijital karakter kullanılan reklamda bu durum açık, anlaşılır ve ayırt edilebilir biçimde yazılır (Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği m. 18/8, 1.8.2026; uygulaması hukuk birimiyle teyit edilir).'),
    O('no_real_person', 'Gerçek ya da tanınmış kişiye benzeyen yüz ve ses üretilmez (önerilen)', 'Kişilik hakkı ve yanıltma riski.', 'İnsan görseli üretiliyorsa.', 'Ünlüye benzeyen model kullanılmaz.',
      'Gerçek ya da tanınmış bir kişiye benzeyen yüz, ses ya da beden yapay zekâ ile üretilmez; çalışan ya da müşteri görüntüsü izinsiz yapay zekâ ile değiştirilmez.'),
    O('no_fake_result', 'Ürün, sonuç ve önce / sonra görseli yerine kullanılmaz (önerilen)', 'Yanıltıcı reklam riski.', 'Ürün ya da hizmet sonucu gösteriliyorsa.', 'Ürün fotoğrafı gerçek çekim.',
      'Yapay zekâ görseli gerçek ürünün, hizmet sonucunun, müşteri yorumunun ya da önce / sonra karşılaştırmasının yerine kullanılmaz; yalnız kavramsal sahne, arka plan ve varyasyon üretiminde kullanılır.'),
    O('human_review', 'Yayın öncesi insan kontrolü (önerilen)', 'Hata, marka uyumu ve hak kontrolü.', 'Her yapay zekâ destekli kreatifte.', 'Tasarımcı ve marka sorumlusu onayı.',
      'Yapay zekâ destekli her kreatif yayından önce bir kişi tarafından metin hatası, el / yüz bozulması, marka renkleri ve logo, iddia ve hak açısından kontrol edilir; kontrol eden kişi kreatif kaydına yazılır.'),
    O('tool_terms', 'Aracın ticari kullanım koşulu kontrol edilir', 'Lisans ve çıktı hakkı.', 'Yeni bir yapay zekâ aracı kullanılacaksa.', 'Ücretli plan, ticari kullanım izni.',
      'Kullanılan yapay zekâ aracının ticari kullanım koşulu ve üretilen çıktının hakları kullanım öncesinde kontrol edilir; araç ve plan Süreli Kreatif Hakları\'na kaydedilir.'),
    O('prompt_log', 'Prompt, araç ve tarih kaydı tutulur', 'Tekrar üretim ve ispat.', 'Yapay zekâ ile düzenli üretim yapılıyorsa.', 'Kreatif kaydında araç, sürüm, prompt.',
      'Her yapay zekâ destekli kreatif için araç, model sürümü, kullanılan prompt ve üretim tarihi kreatif arşivinde saklanır.'),
    O('no_personal_data', 'Prompta kişisel veri ve gizli bilgi yazılmaz', 'KVKK ve ticari sır.', 'Müşteri ya da çalışan bilgisiyle üretim yapılıyorsa.', 'Müşteri adı yerine “müşteri”.',
      'Yapay zekâ aracına müşteri, çalışan ya da başvuran kişiye ait kişisel veri, fotoğraf ve ticari sır yüklenmez; gerekiyorsa veriler anonimleştirilir.')],
   gate=CR_GATE,
   recommend=[{'field': 'mk_visual_source', 'map': {'ai': ['label', 'no_real_person', 'no_fake_result', 'human_review', 'tool_terms']}},
              {'field': 'kt_stock_ai', 'map': {'ai_label': ['label'], 'ai_people': ['no_real_person'], 'ai_not_real': ['no_fake_result'], 'ai_library': ['prompt_log']}},
              {'field': 'mk_video_ai', 'map': {'broll': ['label', 'human_review'], 'full': ['label', 'no_real_person', 'human_review', 'prompt_log']}}],
   recNote='Kreatif Tasarım ve Brief & Görsel Üretimi kararlarından'),
 M('vp_cr_due', 'Kampanya Kreatifi Teslim Süresi', 'Campaign Creative Deadline', 'number',
   'Kampanya Takvimi\'ndeki her kampanyanın kreatiflerinin başlangıçtan en geç kaç gün önce onaylanıp reklam hesabına yüklenmiş olacağı. Üretim, kampanyanın hazırlık başlangıcında (Standart Hazırlık Süresi ya da satırdaki süre) başlar; arada kalan süre üretim penceresidir.',
   'Kampanya takvimi ve reklam kanalı varsa.', '7 gün: 1 Kasım\'da başlayan kampanyanın kreatifleri 25 Ekim\'de hazır; 21 günlük hazırlıkla üretim 11–25 Ekim.',
   'Kampanya kreatifleri başlangıçtan en geç {value} önce onaylanmış ve yüklenmiş olur.', [CRPM, CAL],
   unit='gün', min=0, max=60, default=7, gate=CR_GATE),
 M('vp_cr_rules', 'Kreatif Üretim Kuralları', 'Creative Production Rules', 'multiselect',
   'Kreatiflerin hangi düzenle üretileceği, test edileceği ve onaylanacağı. Görsel kurallar Kreatif Tasarım menüsündedir; burada yalnız üretim takvimi ve süreç kuralları seçilir.',
   'Plana reklam kanalı alındıysa.', 'Ayda bir toplu üretim günü, her yenilemede en az iki yeni varyasyon, bir dönem yedek kreatif.',
   'Kreatif üretiminde: {labels}.', [CRPM, ARTD, PAID],
   [O('batch', 'Toplu üretim günleri (önerilen)', 'Çekim ve tasarım tek seferde.', 'Kreatif ihtiyacı düzenliyse.', 'Her ayın ilk haftası çekim ve tasarım günü.',
      'Kreatifler yenileme takvimine göre toplu üretilir: bir sonraki yenilemenin bütün kanalları için çekim, tasarım ve metin aynı üretim gününde hazırlanır; tek tek, son dakika üretim yapılmaz.'),
    O('brief', 'Her üretim brief ile başlar (önerilen)', 'Amaç, kitle, mesaj, ölçü.', 'Her kreatif işinde.', 'Brief numarası kreatif adında.',
      'Her kreatif üretimi Brief & Görsel Üretimi\'ndeki biçimde bir brief ile başlar: kampanya, kanal, amaç, kitle, ana mesaj, teklif, ölçüler ve teslim tarihi.'),
    O('variants', 'Her yenilemede en az iki yeni varyasyon test edilir', 'Tek kreatife bağlı kalmamak.', 'Yeterli bütçe ve dönüşüm varsa.', 'Yeni açı + yeni görsel.',
      'Her yenilemede eski kreatiflerin yanına en az iki yeni varyasyon (farklı açı, ilk kare ya da teklif) eklenir; sonuç kampanya / öğe grubu düzeyinde değerlendirilir.'),
    O('iterate_winner', 'Kazanan kreatifin varyasyonları üretilir', 'Çalışan açıyı büyütmek.', 'Belirgin kazanan kreatif varsa.', 'Kazanan videonun 3 farklı ilk karesi.',
      'Önceki dönemde en iyi sonuç veren kreatifin açısı korunarak yeni görsel, ilk kare, metin ve ölçü varyasyonları üretilir.'),
    O('fatigue', 'Yorgunlukta erken yenileme', 'Takvimi beklemeden.', 'Sıklık yüksek, tıklama oranı düşüyorsa.', 'Sıklık 4\'ü geçti, TO %30 düştü.',
      'Bir kreatifte sıklık artar ve tıklama ya da dönüşüm oranı belirgin düşerse yenileme takvimi beklenmeden yedek kreatif devreye alınır; değişiklik plan kaydına yazılır.'),
    O('buffer', 'Bir dönem yedek kreatif stoku', 'Hazır bekleyen set.', 'Sık yenilenen kanallarda.', 'Meta için onaylanmış bir set hazırda.',
      'Her kanal için bir yenileme dönemine yetecek onaylı yedek kreatif hazır tutulur; reddedilen ya da hızla yorulan kreatif bununla değiştirilir.'),
    O('batch_upload', 'Yeni kreatifler toplu yüklenir', 'Öğrenme aşamasını sık bozmamak.', 'Otomatik teklif kullanılıyorsa.', 'Yenileme günü tek seferde.',
      'Yeni kreatifler reklam hesabına yenileme gününde toplu eklenir; reklam setlerinde gün aşırı küçük değişiklik yapılmaz (önemli düzenlemeler öğrenme aşamasını yeniden başlatabilir).'),
    O('all_sizes', 'Her kreatif kanalın bütün ölçülerinde teslim edilir', 'Kare, dikey, yatay.', 'Birden çok yerleşim kullanılıyorsa.', '1:1, 4:5, 9:16.',
      'Her kreatif kullanılacağı yerleşimlerin bütün ölçülerinde (Kreatif Tasarım › Platform Güvenli Alanları ve Tasarım Teslim Standardı) aynı mesajla teslim edilir.'),
    O('approval', 'Kreatif onay akışına göre onaylanır', 'Kreatif Tasarım › Kreatif Onay Akışı.', 'Her kreatifte.', 'Tasarımcı + marka sorumlusu.',
      'Kreatifler yayından önce Kreatif Tasarım › Kreatif Onay Akışı\'ndaki kişilerce onaylanır; iddia, indirim ya da karşılaştırma içeren kreatifte hukuk onayı da alınır.')],
   gate=CR_GATE),
 M('vp_cr_archive', 'Kreatif Arşivi ve Hak Takibi', 'Creative Archive & Rights Tracking', 'multiselect',
   'Yayımlanan kreatiflerin nasıl arşivleneceği ve süreli hakların (stok lisansı, müzik, kişi izni, içerik üreticisi kullanım hakkı) nasıl izleneceği.',
   'Plana reklam kanalı alındıysa.', 'Her kreatif kimlikle arşivlenir; lisans ve izin bitişleri tabloda; süresi dolan kreatif bütün kanallardan kaldırılır.',
   'Kreatif arşivi ve haklar: {labels}.', [ARCHV, LICN, COPYR],
   [O('archive', 'Yayımlanan her kreatif arşivlenir (önerilen)', 'Kanal, tarih, sonuç.', 'Her planda.', 'Kreatif kimliği, kanal, yayın aralığı, sonuç özeti.',
      'Yayımlanan her kreatif kaynak dosyası, dışa aktarılmış ölçüleri, kanalı, yayın aralığı ve sonuç özetiyle merkezi arşive konur; kazanan ve kaybeden kreatifler etiketlenir.'),
    O('creative_id', 'Kreatif kimliği reklam adında (önerilen)', 'Arşivle reklam hesabını eşleştirmek.', 'Birden çok kanal varsa.', 'KR-2027-014-meta-9x16.',
      'Her kreatife tekil bir kimlik verilir (Tasarım Teslim Standardı › Teslim Dosyası Adlandırma); aynı kimlik reklam hesabındaki reklam adında ve arşivde kullanılır.'),
    O('license_log', 'Lisans kaydı: kaynak, lisans türü, bitiş (önerilen)', 'Stok, müzik, yazı tipi.', 'Stok görsel, müzik ya da ücretli yazı tipi kullanılıyorsa.', 'Stok sitesi, standart lisans, süresiz.',
      'Her lisanslı varlık için kaynak, lisans türü, lisans belgesi, kullanım kapsamı ve bitiş tarihi Süreli Kreatif Hakları\'na yazılır; kapsamı dışındaki kullanım (ör. basılı, açık hava) yapılmaz.'),
    O('release_log', 'Kişi izinleri belge ve süreyle kaydedilir (önerilen)', 'Model, çalışan, müşteri.', 'Tanınabilir kişi görüntüsü varsa.', 'Yazılı izin, 2 yıl, yalnız dijital.',
      'Tanınabilir kişi görüntüsü kullanılan her kreatif için yazılı kullanım izni, kapsamı ve süresi kaydedilir; ayrılan çalışanın ve izni geri alınan kişinin görüntüsü yeni kreatifte kullanılmaz.'),
    O('creator_rights', 'İçerik üreticisi kullanım hakkı süresi izlenir', 'Influencer içeriğinin reklamda kullanımı.', 'İçerik üreticisi iş birliği varsa.', 'Reklamda kullanım hakkı 6 ay.',
      'İçerik üreticisinin içeriğinin reklamda kullanım hakkı, süresi ve kanalları sözleşmeyle belirlenir ve kaydedilir; süre bitince içerik reklamlardan kaldırılır.'),
    O('expiry_alert', 'Süre bitmeden uyarı', 'Son gün beklenmez.', 'Süreli hak varsa.', 'Bitişten 30 gün önce uyarı.',
      'Süreli hakların bitişinden belirlenen gün kadar önce sorumluya uyarı verilir; uzatılmayacaksa yerine kullanılacak kreatif üretim takvimine alınır.'),
    O('retire', 'Süresi dolan kreatif bütün kanallardan kaldırılır (önerilen)', 'Reklam, web, sosyal medya.', 'Süreli hak varsa.', 'Bitiş günü reklamlar durdurulur.',
      'Hakkı biten kreatif reklam hesaplarından, web sitesinden, e-posta şablonlarından ve sabitlenmiş sosyal medya gönderilerinden kaldırılır; arşivde “kullanılamaz” olarak işaretlenir.')],
   gate=CR_GATE,
   recommend=[{'field': 'kt_template_rules', 'map': {'archive': ['archive', 'creative_id']}},
              {'field': 'kt_stock_ai', 'map': {'license': ['license_log', 'retire']}},
              {'field': 'kt_people', 'map': {'release': ['release_log', 'retire'], 'employees': ['release_log']}}],
   recNote='Kreatif Tasarım kararlarından'),
 M('vp_cr_alert', 'Hak Bitişi Uyarı Süresi', 'Rights Expiry Alert', 'number',
   'Süreli bir hakkın (lisans, kişi izni, içerik üreticisi kullanım hakkı) bitişinden kaç gün önce uyarı verileceği. Cortex süresi yaklaşan ve dolan hakları uyarı listesinde gösterir.',
   'Süre bitmeden uyarı seçildiyse.', '30 gün.',
   'Süreli kreatif haklarının bitişinden {value} önce uyarı verilir.', [LICN],
   unit='gün', min=0, max=180, default=30, gate=CR_GATE + [{'field': 'vp_cr_archive', 'in': ['expiry_alert']}]),
 M('vp_cr_rights', 'Süreli Kreatif Hakları', 'Time-Limited Creative Rights', 'records',
   'Kullanım süresi ya da kapsamı sınırlı varlıklar: stok görsel ve video, müzik, kişi izinleri, içerik üreticisi kullanım hakları, yapay zekâ aracı ve yazı tipi lisansları. Bitiş tarihi geçen ya da yaklaşan kayıtlar uyarı listesinde çıkar.',
   'Lisanslı ya da izinli varlık kullanılıyorsa.', 'Bahar videosu müziği — Müzik — Meta, YouTube — 1.3.2027–28.2.2028 — lisans no · Müşteri röportajı — Kişi izni — 2 yıl.',
   'Süreli kreatif hakları: {rows}.', [LICN, ARCHV],
   columns=[{'id': 'name', 'label': 'Kreatif / varlık', 'type': 'text', 'placeholder': 'ör. Bahar videosu müziği'},
            {'id': 'kind', 'label': 'Tür', 'type': 'select', 'options': CR_KIND},
            {'id': 'channels', 'label': 'Kullanıldığı yer', 'type': 'multiselect', 'options': CR_RCH},
            {'id': 'start', 'label': 'Başlangıç', 'type': 'date'},
            {'id': 'end', 'label': 'Bitiş', 'type': 'date'},
            {'id': 'doc', 'label': 'Belge / lisans no', 'type': 'text', 'placeholder': 'ör. Lisans no, sözleşme tarihi'},
            {'id': 'status', 'label': 'Durum', 'type': 'select', 'options': CR_RST},
            {'id': 'note', 'label': 'Not', 'type': 'text', 'placeholder': 'ör. Yalnız dijital, basılı kullanım yok'}],
   layout='cards', summaryCols=['kind', 'end', 'status'], addLabel='Hak ekle', gate=CR_GATE),
]
CREATIVE_SECTION = {'id': 'vp_creative', 'name': 'Kreatif Üretim Planı', 'en': 'Creative Production Plan', 'icon': '▣',
  'desc': 'Reklam kanallarının yıllık kreatif ihtiyacı (video, görsel, carousel, metin varyasyonu), yenileme sıklığına göre üretim takvimi, kreatifleri kimin ürettiği, yapay zekâ kuralları, kampanya öncesi teslim tarihleri, kreatif arşivi ve süreli haklar',
  'guide': {'purpose': 'Yıllık plan ne kadar içerik yayımlanacağını sayar; bu bölüm reklam kreatiflerinin üretimini planlar. Kanal başına aynı anda yayında olacak set sayısı ve set başına kreatif, yenileme sıklığıyla (Meta Kreatif Yenileme Sıklığı, Google Reklam Metni Yenileme Sıklığı) çarpılır; çıkan adetler üreticiye göre İş Gücü kapasitesine, kampanyaların teslim tarihleri Kampanya Takvimi\'ne bağlanır. Görsel kurallar Kreatif Tasarım menüsündedir.',
            'criteria': ['Her reklam kanalı için set sayısı ve set başına kreatif belli mi?',
                         'Yenileme sıklığı kanal kararlarıyla (Meta, Google) tutarlı mı?',
                         'Kreatifi kim üretiyor; iç ekipteki üretim saati kapasiteyi aşıyor mu?',
                         'Kampanya kreatifleri başlangıçtan önce onaylanmış ve yüklenmiş olacak mı?',
                         'Stok, müzik, kişi izni ve içerik üreticisi haklarının bitiş tarihleri kayıtlı mı?'],
            'pitfalls': ['Yalnız ilk seti planlayıp yenilemeleri son dakikaya bırakmak.',
                         'Yapay zekâ ile üretilmiş gerçekçi görseli etiketlemeden yayımlamak.',
                         'Lisansı ya da izni biten görseli reklamda çalışır bırakmak.',
                         'Kampanya kreatiflerini kampanya başladıktan sonra yüklemek.'],
            'resources': [SRC_RG2026, SRC_METAAI, SRC_FSEK, SRC_ASSETREP, SRC_METAEDIT]}}
_k = [k for k, x in enumerate(SECTIONS) if x['id'] == 'vp_retarget'][0]
SECTIONS.insert(_k + 1, CREATIVE_SECTION)

FIELDS = {'vp_scope': F_SCOPE, 'vp_data': F_DATA, 'vp_intent': F_INTENT, 'vp_kw': F_KW, 'vp_gap': F_GAP,
          'vp_content': F_CONTENT, 'vp_meta': F_META, 'vp_google': F_GOOGLE,
          'vp_aw_scope': F_AW_SCOPE, 'vp_aw_periods': F_AW_PERIODS, 'vp_aw_ads': F_AW_ADS, 'vp_aw_content': F_AW_CONTENT, 'vp_aw_measure': F_AW_MEASURE,
          'vp_pool': F_POOL, 'vp_report': F_REP}
FIELDS.update({'vp_social_ads': F_SOCIAL_ADS, 'vp_retarget': F_RETARGET, 'vp_results': F_RESULTS, 'vp_geo_budget': F_GEO})
FIELDS.update({'vp_other_ch': F_OTHER, 'vp_realloc': F_REALLOC})
FIELDS.update({'vp_lift': F_LIFT, 'vp_lp': F_LP})
FIELDS.update({'vp_governance': F_GOV})
FIELDS.update({'vp_products': F_PROD})
FIELDS.update({'vp_promos': F_PROMO})
FIELDS.update({'vp_risk': F_RISK})
FIELDS.update({'vp_owners': F_OWN})
FIELDS.update({'vp_partners': F_AFF})
FIELDS.update({'vp_links': F_LINKS})
FIELDS.update({'vp_prune': F_PRUNE})
FIELDS.update({'vp_customers': F_CUST})
FIELDS.update({'vp_i18n': F_I18N})
FIELDS.update({'vp_creative': F_CREATIVE})
ORDER = [s['id'] for s in SECTIONS]

src = {'version': '2026-12-14', 'area': 'marketing', 'sub': 'dataplan', 'group': 'Yıllık İçerik & Reklam Planı', 'afterSub': 'linkedin',
       'order': ORDER, 'sectionAdd': SECTIONS, 'fields': FIELDS}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'veri-plan.json')
open(out, 'w', encoding='utf-8').write(json.dumps(src, ensure_ascii=False, indent=1) + '\n')
print('yazıldı', out, sum(len(v) for v in FIELDS.values()), 'alan')
