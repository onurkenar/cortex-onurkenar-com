#!/usr/bin/env python3
"""Google AdSense kararları — kaynak (2026-01-02, kullanıcı isteği: "Google AdSense ile ilgili bölümleri ekle").

docs/google/adsense.json üretir; docs/v26/adsense_ekle.py bunu DATA'ya işler.
Yapı (kullanıcı onayı): Google Servisleri kapsamına "Google AdSense" seçeneği (kapı: gg_services) + 3 bölüm, 16 karar:
  gg_adsense_acc   — Hesap ve Site Onayı            (5)
  gg_adsense_units — Reklam Birimleri ve Yerleşim   (6)
  gg_adsense_cons  — Rıza, Uyum ve Gelir             (5)
Olguların kaynağı ve doğrulama durumu: docs/google/adsense-dogrulama.md. Doğrulanmayan hiçbir Google iddiası yazılmaz;
"proje ilkesi" etiketli maddeler Google belgesi değil, bu araçta önerilen çalışma biçimidir.
Kullanım: python3 -I docs/google/adsense_kaynak.py docs/google/adsense.json
"""
import json
import sys

SHOW = [{"field": "gg_services", "in": ["adsense"]}]
A_ADS = ["poz:pazarlama:digital_demand_generation/performans-pazarlama-muduru/arama-motoru-reklamlari-uzmani",
         "poz:pazarlama:digital_demand_generation/performans-pazarlama-muduru"]
A_CONS = ["poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani",
          "poz:pazarlama:digital_demand_generation/web-pazarlama-muduru/dijital-olcumleme-uzmani"]
A_MEAS = ["poz:pazarlama:digital_demand_generation/web-pazarlama-muduru/dijital-olcumleme-uzmani",
          "poz:pazarlama:digital_demand_generation/performans-pazarlama-muduru"]
HL = "?hl=tr"


def O(value, label, explanation, scenario, example, rule):
    return {"value": value, "label": label, "explanation": explanation, "scenario": scenario, "example": example,
            "ruleDetail": rule}


def F(fid, label, en, typ, explanation, scenario, example, rule, agents, sd, options=None, placeholder=None):
    f = {"id": fid, "label": label, "en": en, "type": typ, "explanation": explanation, "scenario": scenario,
         "example": example, "rule": rule, "agents": agents, "sd": sd}
    if options:
        f["options"] = options
    if placeholder:
        f["placeholder"] = placeholder
    return f


# ---------------------------------------------------------------- gg_services seçeneği (kapı)
GATE = O("adsense", "Google AdSense",
         "Sitenizde üçüncü taraf reklam göstererek gelir elde ettiğiniz Google programıdır; reklamverenler Google üzerinden gelir, siz sayfanıza koyduğunuz reklam alanlarından pay alırsınız.",
         "Blog, haber, rehber, forum ya da portal gibi çok ziyaretçi çeken ve ürün satmaktan çok içerik sunan siteler; site sahibi reklam geliriyle kazanmayı planlıyorsa.",
         "Bir yemek blogu her tarifin altına ve metin arasına reklam alanı koyar; ziyaretçi sayısı arttıkça aylık reklam geliri de artar.",
         "Google AdSense kullanılacak: hesap ve site onayı, reklam birimleri ve yerleşim, rıza ve politika uyumu kararları açılır.")

# ---------------------------------------------------------------- bölüm 1: hesap ve site onayı
ACC = [
    F("gg_as_pub", "AdSense Yayıncı Kimliği", "AdSense Publisher ID", "text",
      "AdSense hesabınızı tanıtan kimliktir; reklam kodunda ca-pub-… ve ads.txt dosyasında pub-… biçiminde geçer. Gizli bir anahtar değildir, sayfa kaynağında herkese açık görünür.",
      "Hesap açıldıktan sonra AdSense panelinde Hesap bölümünde görünen kimlik girilir. Hesap henüz yoksa boş bırakılır ve site onayından sonra doldurulur.",
      "pub-1234567890123456 (ads.txt satırında bu biçimde, reklam kodunda ca-pub-1234567890123456 olarak yazılır).",
      "AdSense yayıncı kimliği: {value}. Reklam kodunda ca-pub- önekiyle, ads.txt satırında pub- önekiyle kullanılır; kimlik gizli anahtar değildir; reklam koduna ve ads.txt dosyasına açık yazılır.",
      A_ADS,
      {"s": "Google'ın reklam gelirinizi hangi hesaba yazacağını bu kimlikten anlar. Yanlış yazılırsa gelir başka hesaba ya da hiçbir hesaba gitmez.",
       "u": "AdSense panelinden kimliği kopyalayıp yapıştırın; elle yazmayın. Hesabınız yoksa boş bırakıp onaydan sonra doldurun.", "w": "u"},
      placeholder="pub-1234567890123456"),
    F("gg_as_owner", "Hesap Sahibi ve Ödeme Sorumlusu", "Account Owner and Payment Owner", "select",
      "AdSense hesabının kimin adına açılacağını ve gelirin kime ödeneceğini belirler. Hesap bilgileri sonradan değişse de vergi ve banka kayıtlarıyla uyumlu olmalıdır.",
      "Şirketli projede gelir kurumun kayıtlarına girmelidir; kişisel hesap açmak ileride muhasebe ve vergi sorunu çıkarır. Ajans hesabı açarsa hesabın sahibi ajans görünür.",
      "Bir şirket AdSense hesabını kurumsal e-posta ve şirket adıyla açar; ödeme şirketin banka hesabına yapılır.",
      "AdSense hesap sahibi: {label}.",
      A_ADS,
      {"s": "Reklam gelirinin kimin adına yazılacağını ve ödemenin kime yapılacağını belirler. Bu bilgi sonradan değişse de vergi kayıtlarınızla tutarlı kalmalıdır.",
       "u": "“Kurumun kendi adına (önerilen)” seçin. Ajansınız hesabı kendi adına açmasın.", "w": "u"},
      [O("company", "Kurumun kendi adına (önerilen)", "Hesap şirketin ticari unvanı, vergi bilgisi ve banka hesabıyla açılır.",
         "Şirketli projeler, gelir faturalandırılacaksa.", "Ticari unvan ve vergi numarası hesaba girilir; ödeme şirket IBAN'ına yapılır.",
         "AdSense hesabı kurumun ticari unvanı, vergi bilgisi ve banka hesabıyla açılır; hesap sahibi kurumdur."),
       O("person", "Site sahibi kişi adına", "Hesap gerçek kişinin kimlik ve banka bilgileriyle açılır.",
         "Şirketi olmayan kişisel blog ve hobi siteleri.", "Blog sahibi hesabı kendi adına ve kendi IBAN'ıyla açar.",
         "AdSense hesabı site sahibinin kişisel bilgileriyle açılır; gelir vergisi yükümlülüğü kişiye aittir."),
       O("agency", "Ajans ya da ortak adına (önerilmez)", "Hesap üçüncü bir tarafın adına açılır; gelir ve hesap erişimi o tarafın elindedir.",
         "Yalnızca kurumun gelirinin bilinçli olarak ajansa bırakıldığı özel sözleşmeler.", "Ajans hesabı kendi şirketi adına açar ve geliri faturayla yansıtır.",
         "AdSense hesabı ajans ya da ortak adına açılır; hesap erişimi ve gelir devri yazılı sözleşmeyle güvenceye alınır.")]),
    F("gg_as_status", "Site Onay Durumu", "Site Approval Status", "select",
      "Sitenin AdSense tarafından reklam göstermeye uygun bulunup bulunmadığını takip eder; reklamlar onaydan önce gösterilmez.",
      "Yeni siteler başvuru ve inceleme sürecinden geçer. Durum, ads.txt, kurulum ve içerik çalışmalarının sırasını belirler.",
      "Site onaylanınca reklam birimleri oluşturulur; reddedilince eksiklikler giderilip yeniden başvurulur.",
      "AdSense site onay durumu: {label}.",
      A_ADS,
      {"s": "Sitenizin reklam göstermeye başlayıp başlayamayacağını gösterir.",
       "u": "Başvurmadıysanız “Henüz başvurulmadı” seçin; önce hazırlık listesini tamamlayın.", "w": "b"},
      [O("none", "Henüz başvurulmadı", "Site henüz AdSense hesabına eklenmemiştir ve başvuru yapılmamıştır.", "Site yapım aşamasındadır ya da içerik yetersizdir.",
         "Önce hazırlık listesi tamamlanır, sonra başvuru yapılır.", "AdSense'e site başvurusu henüz yapılmadı; reklam kodu canlıya alınmaz."),
       O("review", "İncelemede", "Başvuru yapılmıştır, Google siteyi değerlendirmektedir.", "Başvuru yapıldı, sonuç bekleniyor.",
         "İnceleme sürerken site ve ads.txt dosyası aynen korunur.", "AdSense site başvurusu inceleme aşamasında; inceleme bitene kadar siteye yapısal değişiklik yapılmaz."),
       O("ready", "Onaylı, reklamlar yayında", "Site onaylanmıştır ve reklamlar gösterilebilir.", "Sonuç olumlu.",
         "Otomatik reklamlar açılır, gelir raporları izlenir.", "AdSense site onaylıdır; reklamlar politika ve yerleşim kararlarına göre yayındadır."),
       O("rejected", "Reddedildi ya da uyarı var", "Google siteyi uygun bulmamıştır ya da bir düzeltme istemiştir.", "Başvuru sonuçsuz kaldı veya politika uyarısı geldi.",
         "Uyarıdaki madde düzeltilir, yeniden inceleme istenir.", "AdSense site başvurusu reddedildi ya da uyarı aldı; nedeni giderilmeden yeniden başvurulmaz.")]),
    F("gg_as_adstxt", "ads.txt Yayını", "ads.txt Publishing", "select",
      "ads.txt, sitenizin reklam alanlarını hangi şirketlerin satabileceğini ilan eden dosyadır. Google AdSense için zorunlu değildir ama yüksek öncelikle önerilir; dosya alan adının kök dizininden açılabilmelidir.",
      "Tek alan adında /ads.txt yeterlidir. Alt alan adında başka bir satıcı ya da başka bir yayıncı kimliği kullanılıyorsa ana dosyada alt alan adı ayrıca belirtilir.",
      "https://ornek.com.tr/ads.txt adresinde google.com, pub-1234567890123456, DIRECT, f08c47fec0942fa0 satırı görünür.",
      "ads.txt yayını: {label}.",
      A_ADS,
      {"s": "Reklam alanlarınızı kimlerin satabileceğini Google'a ve reklam şirketlerine bildiren küçük bir metin dosyasıdır. Dosya yoksa gelir ve reklam doldurma oranı düşebilir.",
       "u": "“Kök dizinde /ads.txt (önerilen)” seçin. Teknik ekibiniz dosyayı siteye yükler.", "w": "t"},
      [O("root", "Kök dizinde /ads.txt (önerilen)", "Dosya alan adının kökünde yayınlanır ve AdSense satırı yayıncı kimliğiyle eklenir.",
         "Tek alan adıyla çalışan siteler.", "https://ornek.com.tr/ads.txt adresinde dosya açılır.",
         "ads.txt dosyası alan adının kök dizininde yayınlanır; Google satırı google.com, pub-…, DIRECT, f08c47fec0942fa0 biçiminde eklenir; www ve çıplak alan adı aynı dosyaya erişir (ya da yönlendirir)."),
       O("sub", "Kök dizin + alt alan adları için ayrı satır", "Kök dosyaya ek olarak alt alan adlarında ayrı dosya varsa kök dosyada subdomain= satırıyla belirtilir.",
         "blog.ornek.com.tr gibi alt alan adında farklı satıcı ya da yayıncı kimliği kullanan siteler.", "Kök dosyada subdomain=blog.ornek.com.tr satırı bulunur.",
         "Alt alan adında satıcı ya da yayıncı kimliği kökten farklıysa kök ads.txt dosyasına subdomain= satırı eklenir; farklı değilse gerekmez."),
       O("later", "Onay sonrasına bırakıldı", "Dosya site onayı tamamlanınca yayınlanır.", "Site henüz incelemede ya da başvurulmamış.",
         "Onaydan sonra dosya eklenir, AdSense panelinde doğrulanır.", "ads.txt dosyası site onayından sonra yayınlanır ve AdSense panelinde doğrulanır.")]),
    F("gg_as_ready", "Onay Öncesi Site Hazırlığı", "Pre-Approval Site Readiness", "multiselect",
      "Başvurudan önce sitenin yeterli içerik, gezinme ve bilgilendirme sayfalarına sahip olup olmadığını denetleyen proje içi kontrol listesidir. Bu liste Google'ın tam ölçütü değildir; Google'ın ölçütleri program politikalarındadır.",
      "Başvuru öncesi hazırlık, red riskini azaltır ve ilk başvuruyu hızlandırır.",
      "Gizlilik politikası, hakkında ve iletişim sayfaları yayında; her bölümde özgün içerik var; gezinme menüsü sade.",
      "AdSense başvurusu öncesi hazırlık: {labels}.",
      A_ADS,
      {"s": "Başvurmadan önce sitenizde olması gerekenlerin bir kontrol listesidir.",
       "u": "Tümünü işaretleyin; eksik olanı tamamlamadan başvurmayın.", "w": "u"},
      [O("privacy", "Gizlilik ve çerez politikası sayfası yayında", "Reklam ve çerez kullanımını anlatan gizlilik sayfası yayınlanmıştır.", "Her AdSense sitesinde.", "Altbilgide Gizlilik Politikası bağlantısı bulunur.", "Gizlilik ve çerez politikası sayfası başvurudan önce yayınlanır."),
       O("about", "Hakkında ve iletişim sayfaları", "Sitenin kim tarafından yayınlandığı ve nasıl ulaşılacağı açıktır.", "Kişisel ve kurumsal bütün siteler.", "Hakkımızda sayfasında yayıncı ve iletişim bilgisi yazar.", "Hakkında ve iletişim sayfaları başvurudan önce yayınlanır."),
       O("content", "Yeterli ve özgün içerik", "Her ana bölümde kopyalanmamış, ziyaretçiye değer katan içerik vardır.", "Yeni açılan siteler.", "Site başvurudan önce düzenli yayınlanmış özgün yazılarla doludur.", "Başvurudan önce siteye yeterli sayıda özgün içerik eklenir; kopya ya da otomatik üretilmiş boş sayfalar yayınlanmaz."),
       O("nav", "Kolay gezinme", "Ziyaretçi sitede kolay yol bulabilir; ölü bağlantı ve boş sayfa yoktur.", "Bütün siteler.", "Ana menü bölümlere götürür, kırık bağlantı yoktur.", "Site gezinmesi kolay tutulur; kırık bağlantı ve boş sayfa bırakılmaz."),
       O("domain", "Kendi alan adı", "Site kendi alan adında yayınlanır; ücretsiz alt alan adı ya da geçici adres kullanılmaz.", "Yeni siteler.", "ornek.com.tr adresinde yayınlanır.", "Site kendi alan adında yayınlanır.")]),
]

# ---------------------------------------------------------------- bölüm 2: reklam birimleri ve yerleşim
UNITS = [
    F("gg_as_mode", "Reklam Yerleştirme Yöntemi", "Ad Placement Method", "select",
      "Reklamların sayfalara nasıl yerleşeceğini belirler: Google'ın otomatik yerleştirmesi, elle oluşturulan reklam birimleri ya da ikisinin karışımı.",
      "Hızlı başlamak ve bakım yükünü azaltmak için otomatik reklamlar; düzeni sıkı denetlemek gerekiyorsa elle birimler; bazı alanlarda denetim, diğerlerinde kolaylık için karma kullanılır.",
      "Bir blog otomatik reklamları açar ama giriş ve ödeme sayfalarını dışarıda bırakır.",
      "AdSense reklam yerleştirme yöntemi: {label}.",
      A_ADS,
      {"s": "Reklamların sayfada nerede görüneceğini kimin belirleyeceğini seçer.",
       "u": "Yeni başlıyorsanız “Karma: otomatik + belirli alanlarda elle (önerilen)” seçin; düzeni sıkı denetlemek için.", "w": "b"},
      [O("auto", "Otomatik reklamlar", "Google, sayfa içeriğine göre reklam yerlerini kendisi belirler; tek bir kod yeterlidir.", "Az bakım isteyen küçük siteler.",
         "Tek bir kod sayfalara eklenir, yerleşimi Google seçer.", "AdSense otomatik reklamlar açılır; dışarıda bırakılacak sayfa ve alanlar ayrıca tanımlanır."),
       O("manual", "Elle oluşturulan reklam birimleri", "Her reklam alanı AdSense'te ayrı ayrı oluşturulur ve sayfada belirli yere konur.", "Düzeni piksel düzeyinde denetlemek isteyen siteler.",
         "Makale sonuna bir display birimi, kenar çubuğuna bir birim konur.", "AdSense reklam birimleri elle oluşturulur ve şablonda belirlenen yerlere yerleştirilir."),
       O("hybrid", "Karma: otomatik + belirli alanlarda elle (önerilen)", "Genel yerleşim otomatiktir; kritik alanlar elle kontrol edilir.", "Denetim ve kolaylığı dengelemek isteyen siteler.",
         "Otomatik reklamlar açıktır; ana sayfa ve ödeme sayfaları otomatikten hariç tutulur.", "AdSense otomatik reklamlar ile elle reklam birimleri birlikte kullanılır; hariç tutulan sayfalar şablonda tanımlanır.")]),
    F("gg_as_types", "Kullanılacak Reklam Birimi Türleri", "Ad Unit Types", "multiselect",
      "Sitede hangi reklam biçimlerinin kullanılacağını belirler. AdSense panelindeki tür listesinde görüntülü, yerel, akış içi, makale içi ve çoklu (multiplex) reklamlar bulunur.",
      "Türler içerik yapısına göre seçilir: uzun yazıda makale içi, listelerde akış içi, kartlı sayfalarda çoklu reklam.",
      "Bir rehber sitesi makale içi ve görüntülü birimleri kullanır; bir forum akış içi birimi konu listesine koyar.",
      "AdSense reklam birimi türleri: {labels}.",
      A_ADS,
      {"s": "Sitede hangi tür reklam kutularının bulunacağını seçer.",
       "u": "İçeriği uzun metinse “Makale içi” ve “Görüntülü” seçin; gerisini sonraya bırakın.", "w": "b"},
      [O("display", "Görüntülü (display)", "Yatay, dikey ya da kare genel reklam kutusu.", "Her sitede.", "Kenar çubuğu ve makale sonunda.", "Görüntülü reklam birimi kullanılır."),
       O("native", "Yerel (native)", "Sayfanın görünümüne uyacak biçimde tasarlanan reklam.", "Görsel uyumu önemli siteler.", "Kart tasarımlı listeler.", "Yerel reklam birimi kullanılır."),
       O("infeed", "Akış içi (in-feed)", "Liste ve akışların aralarına konan reklam.", "Forum, haber akışı, ürün listesi.", "Her beş yazıdan sonra bir reklam.", "Akış içi reklam birimi kullanılır."),
       O("inarticle", "Makale içi (in-article)", "Uzun yazıların paragrafları arasına giren reklam.", "Blog ve rehber içerikleri.", "Üçüncü paragraftan sonra.", "Makale içi reklam birimi kullanılır."),
       O("multiplex", "Çoklu (multiplex)", "Birden çok içerik kartını bir arada gösteren reklam.", "Kartlı içerik listeleri.", "Makale altında öneri kartları gibi.", "Çoklu (multiplex) reklam birimi kullanılır.")]),
    F("gg_as_size", "Reklam Boyutu Yaklaşımı", "Ad Size Approach", "select",
      "Reklam alanının boyutunun ekrana göre değişip değişmeyeceğini belirler. Google görüntülü birim oluştururken duyarlı (responsive) boyutun seçili kalmasını önerir; sabit boyutta yer önceden ayrılması daha kolaydır.",
      "Duyarlı boyut ekrana uyum sağlar ama yüksekliği değişebilir; sabit boyut sayfa düzeni kaymasını (CLS) denetlemeyi kolaylaştırır.",
      "Mobilde 300x250 sabit kutu ayrılır; masaüstünde yan sütunda 300x600.",
      "AdSense reklam boyutu yaklaşımı: {label}.",
      A_ADS,
      {"s": "Reklam kutusunun her ekranda kendini ayarlayıp ayarlamayacağını belirler.",
       "u": "“Duyarlı (önerilen)” seçin; sayfa kaymasını ayrıca Düzen Koruması kararıyla önleyin.", "w": "t"},
      [O("responsive", "Duyarlı (önerilen)", "Reklam kutusu ekran genişliğine göre boyut değiştirir.", "Çoğu site.", "Telefonda dar, masaüstünde geniş görünür.", "Reklam birimleri duyarlı boyutla oluşturulur; yükseklik sapmaları düzen koruması kararıyla yönetilir."),
       O("fixed", "Sabit boyut", "Her reklam alanı belirli piksel ölçüsündedir.", "Düzen kaymasını en aza indirmek isteyen siteler.", "300x250 ve 728x90 kutular.", "Reklam birimleri sabit ölçüyle oluşturulur; kutu yüksekliği şablonda önceden ayrılır."),
       O("mixed", "Karışık", "Bazı alanlarda sabit, bazılarında duyarlı boyut.", "Masaüstü ve mobil düzeni farklı siteler.", "Masaüstünde sabit, mobilde duyarlı.", "Reklam birimlerinin boyutu alan bazında belirlenir: kritik alanlarda sabit, diğerlerinde duyarlı.")]),
    F("gg_as_cls", "Düzen Kayması ve Hız Koruması", "Layout Shift and Speed Protection", "multiselect",
      "Reklamların sayfa hızını ve düzen kaymasını (CLS) bozmaması için proje olarak alınacak önlemlerdir. Bu maddeler Google belgesinden değil, bu aracın proje ilkesidir; hedefler Performans bölümündeki Core Web Vitals kararlarıyla birlikte okunur.",
      "Reklam içeriği geç yüklenince altındaki metin aşağı kayar; yer ayırma bunu önler.",
      "Reklam kutusuna en az 250 piksel yer ayrılır; sayfanın üst kısmında içerik aşağı itilmez.",
      "AdSense hız ve düzen koruması: {labels}.",
      A_ADS,
      {"s": "Reklam geç yüklendiğinde sayfanın kaymasını ve yavaşlamasını önleyen önlemlerdir.",
       "u": "Tümünü işaretleyin; maliyeti küçük, kazancı büyüktür.", "w": "t"},
      [O("reserve", "Reklam alanına önceden yer ayır", "Reklamdan önce kutunun yüksekliği ayrılır.", "Her sitede.", "Reklam kutusuna en az yükseklik verilir.", "Reklam alanlarına önceden en az yükseklik (min-height) ayrılır; reklam yüklenince içerik kaymaz."),
       O("lazy", "Ekran dışındaki reklamı kaydırınca yükle", "Sayfanın alt kısmındaki reklamlar görünmeden yüklenmez.", "Uzun sayfalar.", "İlk ekran yalnız içerikle açılır.", "Ekran dışındaki reklamlar gecikmeli yüklenir."),
       O("async", "Reklam betiğini eşzamansız yükle", "Reklam betiği sayfanın yüklenmesini engellemez.", "Her sitede.", "Betik async ile eklenir.", "Reklam betiği eşzamansız (async) yüklenir; sayfa çizimini bloklamaz."),
       O("top", "İlk ekranda içeriği iten reklam koyma", "İlk ekranda içeriği aşağı iten reklam kullanılmaz.", "Mobil öncelikli siteler.", "Başlığın altında reklam yok.", "Sayfanın ilk ekranında içeriği aşağı iten reklam bulunmaz."),
       O("measure", "Yayından sonra CLS ve LCP ölç", "Reklamlar açıldıktan sonra Core Web Vitals yeniden ölçülür.", "Yayın sonrası kontrol.", "PageSpeed raporu reklamlı ve reklamsız karşılaştırılır.", "Reklam yayına alındıktan sonra CLS ve LCP yeniden ölçülür; hedefler Core Web Vitals kararlarına göre denetlenir.")]),
    F("gg_as_block", "Engellenecek Reklam İçeriği", "Ad Content Blocking", "multiselect",
      "Sitede görünmesini istemediğiniz reklam kategorilerini ya da reklamverenleri belirler. Çok fazla engelleme gelirinizi düşürebilir.",
      "Marka imajına zarar verecek kategoriler engellenir; rakip reklamlar kararlıysa eklenir.",
      "Sağlık sitesi şüpheli diyet ürünlerini engeller; bir eğitim sitesi kumar reklamlarını engeller.",
      "AdSense engellenecek reklam içeriği: {labels}.",
      A_ADS,
      {"s": "Sitenizde görünmesini istemediğiniz reklamları seçersiniz. Çok fazlası geliri düşürür.",
       "u": "Yalnızca sitenizin konusuna aykırı kategorileri seçin; hepsini engellemeyin.", "w": "u"},
      [O("sensitive", "Hassas kategoriler", "Alkol, kumar, yetişkin içerik gibi hassas kategoriler engellenir.", "Aile, eğitim ve sağlık siteleri.", "Çocuk eğitimi sitesinde kumar reklamı kapatılır.", "Hassas reklam kategorileri AdSense'te engellenir."),
       O("competitor", "Rakip reklamverenler", "Rakip firmaların reklamları gösterilmez.", "Kendi ürünü olan siteler.", "Bir yazılım firması rakip yazılım reklamlarını engeller.", "Rakip reklamverenler engellenir."),
       O("none", "Engelleme yok", "Hiçbir reklam kategorisi ya da reklamveren engellenmez; bütün reklamlar görünebilir.", "Yeni siteler, önce gelir ölçmek isteyenler.", "İlk aylarda engelleme yapılmaz; sonra şikâyete göre eklenir.", "Reklam kategorisi engellemesi yapılmaz; şikâyet gelirse kategori bazlı engel eklenir.")]),
    F("gg_as_pages", "Reklam Gösterilmeyecek Sayfalar", "Pages Without Ads", "multiselect",
      "Reklamın kullanıcı işlemini bozacağı ya da içeriğin olmadığı sayfaları belirler. Bu bir Google kuralı değil, proje ilkesidir.",
      "Ödeme, giriş ve hesap sayfalarında reklam hem güveni hem dönüşümü düşürür.",
      "Sepet ve ödeme sayfalarında reklam kodu yüklenmez.",
      "AdSense reklam gösterilmeyecek sayfalar: {labels}.",
      A_ADS,
      {"s": "Ziyaretçinin işlem yaptığı sayfalarda reklamın bulunmamasını sağlarsınız.",
       "u": "Giriş, ödeme ve hesap sayfalarını işaretleyin.", "w": "u"},
      [O("checkout", "Sepet ve ödeme", "Sepet, teslimat ve ödeme adımlarında reklam gösterilmez; satın alma akışı temiz kalır.", "E-ticaret sayfaları.", "Ödeme sayfası temizdir.", "Sepet ve ödeme sayfalarında reklam kodu yüklenmez."),
       O("account", "Giriş, kayıt ve hesap sayfaları", "Giriş, kayıt ve hesap ayarı sayfalarında reklam gösterilmez; üyelik işlemleri temiz kalır.", "Üyelikli siteler.", "Giriş formunun çevresinde reklam bulunmaz.", "Giriş, kayıt ve hesap sayfalarında reklam kodu yüklenmez."),
       O("legal", "Yasal metin sayfaları", "Gizlilik, KVKK ve sözleşme sayfaları reklamsızdır.", "Bütün siteler.", "Gizlilik sayfasında reklam yoktur.", "Yasal metin sayfalarında reklam kodu yüklenmez."),
       O("error", "Hata ve boş sayfalar", "404 ve içerik olmayan sayfalar reklamsızdır.", "Bütün siteler.", "404 sayfasında reklam yoktur.", "Hata (404) ve içeriksiz sayfalarda reklam kodu yüklenmez.")]),
]

# ---------------------------------------------------------------- bölüm 3: rıza, uyum ve gelir
CONS = [
    F("gg_as_cmp", "Avrupa Rıza Platformu (AB, Birleşik Krallık, İsviçre)", "European Consent Platform", "select",
      "Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre'deki ziyaretçilere kişiselleştirilmiş reklam göstermek için Google sertifikalı, IAB TCF ile uyumlu bir rıza yönetim platformu (CMP) gerekir. Bu kural AB ve Birleşik Krallık için 16 Ocak 2024'ten, İsviçre için 31 Temmuz 2024'ten itibaren geçerlidir. Google'ın kendi aracı AdSense panelindeki Gizlilik ve mesajlaşma bölümündedir.",
      "Bu bölgelerden ziyaretçi alıyorsanız bu karar zorunlu sayılır; yalnızca Türkiye'den trafik alsanız bile rıza altyapısı KVKK açısından ayrıca gerekir.",
      "Site AdSense Gizlilik ve mesajlaşma aracındaki Google rıza iletisini açar.",
      "AdSense Avrupa rıza platformu: {label}.",
      A_CONS,
      {"s": "Avrupa'dan gelen ziyaretçilere çerez izni sorusunun hangi araçla sorulacağını belirler. Yanlış seçim, o ülkelerde kişiselleştirilmiş reklamın durmasına yol açabilir.",
       "u": "“Google'ın Gizlilik ve mesajlaşma aracı (önerilen)” seçin; ayrıca çerez aracınız varsa sertifikalı olup olmadığını kontrol edin.", "w": "b"},
      [O("google", "Google'ın Gizlilik ve mesajlaşma aracı (önerilen)", "AdSense panelindeki Gizlilik ve mesajlaşma bölümünden rıza iletisi yayınlanır; Google CMP'si sertifikalıdır.", "Ayrı bir rıza aracı kullanmayan siteler.",
         "Panelden Avrupa düzenleme mesajı oluşturulur ve yayınlanır.", "AB, Birleşik Krallık ve İsviçre için rıza iletisi AdSense Gizlilik ve mesajlaşma aracıyla yayınlanır."),
       O("third", "Google sertifikalı üçüncü taraf CMP", "Sitedeki mevcut çerez aracı Google sertifikalı ve IAB TCF uyumludur.", "Çerez aracı başka amaçlarla da kullanılan siteler.", "Sertifikalı CMP listesinden bir araç kurulur.", "Rıza yönetimi Google sertifikalı ve IAB TCF uyumlu bir üçüncü taraf CMP ile yapılır; sertifika durumu kurulumda ve her yıl doğrulanır."),
       O("none", "CMP yok (kişiselleştirilmemiş reklam kabul edilir)", "Sertifikalı CMP kullanılmaz; bu bölgelerdeki ziyaretçilere yalnız kişiselleştirilmemiş reklam gösterilebilir.", "Avrupa trafiği çok az olan siteler.", "Gelir düşüşü kabul edilir.", "Sertifikalı CMP kullanılmaz; gelirde düşüş kabul edilir ve bölgelere göre izlenir.")]),
    F("gg_as_gate", "Reklam Kodunun Çerez Onayına Bağlanması", "Gating Ad Code on Consent", "select",
      "Reklam kodunun ne zaman yükleneceğini belirler: ziyaretçi izin verince mi, yoksa izin beklenmeden mi. Reklam çerezleri için açık rıza gerekir; KVKK ve GDPR açısından en temkinli yol onay gelene kadar bekletmektir. Bu karar, Google Onay Modu (Consent Mode v2) kararıyla tutarlı olmalıdır.",
      "Onay Modu bölümündeki karar temel moddaysa AdSense de onaya bağlanır; gelişmiş modda kişiselleştirilmemiş reklam onaydan önce gösterilebilir.",
      "Ziyaretçi çerez iletisini kabul edince reklam kodu çalışır.",
      "AdSense reklam kodunun onaya bağlanması: {label}.",
      A_CONS,
      {"s": "Ziyaretçi çerezlere izin vermeden reklamın yüklenip yüklenmeyeceğini belirler. Bu seçim hukuki uyumu doğrudan etkiler.",
       "u": "“Onaya kadar yüklenmez (önerilen)” seçin.", "w": "b"},
      [O("wait", "Onaya kadar yüklenmez (önerilen)", "Reklam kodu ziyaretçi çerezlere izin verene kadar çalışmaz.", "Hukuki riski azaltmak isteyen siteler.", "Kabul edilene kadar reklam görünmez.", "AdSense reklam kodu çerez onayı gelene kadar yüklenmez; Onay Modu kararıyla aynı mod kullanılır."),
       O("limited", "Onaydan önce kişiselleştirilmemiş reklam", "Onay gelene kadar çerezsiz ve kişiselleştirilmemiş reklam gösterilir.", "Geliri korumak isteyen ve hukuk desteği olan siteler.", "Onay öncesi genel konu reklamı görünür.", "Onay gelmeden yalnız kişiselleştirilmemiş reklam gösterilir; hukuki inceleme yazılı olarak alınır."),
       O("none", "Bağlı değil (önerilmez)", "Reklam kodu, ziyaretçinin çerez tercihine bakmadan her zaman yüklenir.", "Yalnızca çerez kullanılmadığı doğrulanmış özel durumlarda.", "Çerezsiz reklam yapısı kurulmuştur.", "Reklam kodu çerez onayına bağlanmaz; hukuki gerekçe ve risk kararı yazılı olarak kayıt altına alınır.")]),
    F("gg_as_audience", "Kişiselleştirme ve Çocuk İçeriği", "Personalization and Child Content", "select",
      "Reklamların kullanıcıya göre kişiselleştirilip kişiselleştirilmeyeceğini ve sitenin çocuklara yönelik olup olmadığını belirler. Çocuklara yönelik içerik için Google'ın ayrı Aileler politikası vardır ve ayrıca okunmalıdır.",
      "Genel kitleye yönelik sitelerde kişiselleştirme varsayılandır; çocuklara yönelik ya da karma kitleli sitelerde ayrı koşullar sorulur.",
      "Yemek blogu genel kitledir; çocuk oyunları sitesi çocuklara yönelik sayılabilir.",
      "AdSense kişiselleştirme ve çocuk içeriği: {label}.",
      A_CONS,
      {"s": "Reklamların kişiye göre seçilmesine izin verilip verilmediğini ve sitenin çocuklara yönelik olup olmadığını belirler.",
       "u": "Siteniz çocuklara yönelikse hukuk danışmanınıza sorun; değilse “Genel kitle, kişiselleştirme açık (önerilen)” seçin.", "w": "b"},
      [O("general", "Genel kitle, kişiselleştirme açık (önerilen)", "Site yetişkinlere yönelik genel içeriktir; kişiselleştirilmiş reklam kullanılır.", "Çoğu siteler.", "Yemek, teknoloji, haber siteleri.", "Site genel kitleye yöneliktir; kişiselleştirilmiş reklam, rıza kararlarına bağlı olarak kullanılır."),
       O("nonpersonal", "Kişiselleştirilmemiş reklam", "Reklamlar kullanıcı verisine değil sayfa içeriğine göre seçilir.", "Gizlilik öncelikli siteler.", "Reklam yalnızca sayfa konusuna bağlıdır.", "Yalnız kişiselleştirilmemiş reklam gösterilir; gelir farkı izlenir."),
       O("child", "Çocuklara yönelik ya da karma kitle", "Site çocuklara yönelik olabilir; Google'ın Aileler politikası ve ilgili mevzuat incelenir.", "Çocuk oyunları, eğitim ve oyuncak siteleri.", "Hukuk danışmanı sitenin kitle durumunu değerlendirir.", "Site çocuklara yönelik olabileceği için Google Aileler politikası ve ilgili mevzuat hukuk danışmanıyla incelenir; inceleme sonuçlanmadan reklam yayınlanmaz.")]),
    F("gg_as_policy", "Program Politikası Uyum Kontrolleri", "Program Policy Compliance Checks", "multiselect",
      "Google AdSense politikalarının yasakladığı davranışları ekip içinde önleyen kontrol listesidir: kendi reklamınıza tıklamak, tıklamaya teşvik etmek, yapay trafik üretmek, reklamları içerikten ayırt edilemez biçimde göstermek.",
      "Politika ihlalleri reklamların kısıtlanmasına ya da hesabın kapatılmasına yol açabilir; ekip ve ajans bu kuralları bilmelidir.",
      "Ekibe yazılı olarak “reklamlara tıklamayın” bildirilir; sayfadaki hiçbir yerde “reklamlara tıklayın” yazmaz.",
      "AdSense politika uyum kontrolleri: {labels}.",
      A_CONS,
      {"s": "Google'ın kurallarını ekip içinde önceden uygulatan kontroller; ihlal hesabın kapanmasına yol açabilir.",
       "u": "Tümünü işaretleyin ve ekibe yazılı bildirin.", "w": "u"},
      [O("noself", "Kendi reklamına tıklama yasağı ekibe bildirildi", "Site sahibi, ekip ve yakınları kendi reklamlarına tıklamaz.", "Her AdSense sitesi.", "Ekip toplantısında duyurulur.", "Ekip kendi reklamlarına tıklamaz; kural yazılı olarak bildirilir."),
       O("noincentive", "Tıklama teşviki yok", "“Reklama tıklayın” gibi ifadeler ve ödüllü tıklamalar kullanılmaz.", "Her AdSense sitesi.", "Sayfada teşvik cümlesi yoktur.", "Ziyaretçiler reklamlara tıklamaya yönlendirilmez; ödüllü tıklama ya da tıklama karşılığı ödeme yapılmaz."),
       O("notraffic", "Yapay ya da satın alınmış trafik yok", "Tıklama ya da gösterim üreten otomatik yöntemler ve ücretli tıklama programları kullanılmaz.", "Trafik satın alan siteler.", "Trafik yalnız organik ve gerçek reklamla gelir.", "Yapay tıklama ve gösterim üreten yöntemler ya da ücretli tıklama programları kullanılmaz."),
       O("distinct", "Reklam içerikten ayırt edilebilir, kayan kutu ya da pop-up yok", "Reklamlar sayfa içeriğinden ayırt edilebilir; kayan kutu betiği ve pop-up içinde reklam kullanılmaz.", "Tasarımı özel siteler.", "Reklam kutusunda küçük “Reklam” etiketi bulunur.", "Reklamlar içerikten ayırt edilebilir biçimde gösterilir; kayan kutu betiği ve pop-up içinde reklam kullanılmaz."),
       O("watch", "Politika uyarıları düzenli izlenir", "AdSense panelindeki uyarılar belirli aralıklarla kontrol edilir.", "Her AdSense sitesi.", "Her hafta panel kontrol edilir.", "AdSense politika uyarıları haftalık kontrol edilir; uyarı gelince en geç bir hafta içinde düzeltilir.")]),
    F("gg_as_measure", "Gelir Ölçümü ve Raporlama", "Revenue Measurement and Reporting", "multiselect",
      "AdSense gelirinin nasıl izleneceğini ve hangi raporlarla değerlendirileceğini belirler. Gelir tek başına yetmez; sayfa başına gelir ve hız birlikte okunur.",
      "Gelir değişimini sayfa, cihaz ve ülke bazında izlemek, yerleşim kararlarını veriye dayandırır.",
      "Aylık gelir tablosunda sayfa başına gelir ve Core Web Vitals yan yana izlenir.",
      "AdSense gelir ölçümü: {labels}.",
      A_MEAS,
      {"s": "Reklamdan ne kadar kazandığınızı ve bunun sayfa hızından etkilenip etkilenmediğini nasıl izleyeceğinizi belirler.",
       "u": "“AdSense panelindeki gelir raporları” ve “Aylık gelir tablosu” seçeneklerini işaretleyin.", "w": "u"},
      [O("panel", "AdSense panelindeki gelir raporları", "Gelir, gösterim ve tıklama AdSense panelinden izlenir.", "Her AdSense sitesi.", "Haftalık rapor panelden okunur.", "AdSense gelir raporları panelden haftalık izlenir."),
       O("ga4", "GA4 ile birlikte okuma", "AdSense gelirini GA4'teki sayfa ve kullanıcı davranışıyla birlikte değerlendirmek için ayrıca bağlantı kurulur; kurulum Google'ın güncel belgesine göre teyit edilir.", "Sayfa bazlı gelir analizi isteyen siteler.", "Gelir ve oturum süresi yan yana incelenir.", "AdSense geliri GA4 verisiyle birlikte değerlendirilir; bağlantı kurulumu güncel Google belgesine göre doğrulanır."),
       O("sheet", "Aylık gelir tablosu (sayfa başına gelir)", "Aylık gelir, sayfa başına gelir ve tıklama oranı bir tabloda toplanır.", "Düzenli raporlama isteyen siteler.", "Her ay sonu tablo güncellenir.", "Aylık AdSense gelir tablosu tutulur; sayfa başına gelir ve tıklama oranı izlenir."),
       O("alert", "Ani gelir düşüşü uyarısı", "Gelir olağan dışı düşünce ekip bilgilendirilir.", "Geliri önemli olan siteler.", "Günlük gelir yüzde 40 düşünce e-posta gelir.", "AdSense gelirinde olağan dışı düşüş için uyarı tanımlanır; düşüş önce politika uyarısı, ads.txt ve rıza altyapısı açısından kontrol edilir.")]),
]

SECTIONS = [
    {"id": "gg_adsense_acc", "name": "AdSense: Hesap ve Site Onayı", "en": "AdSense: Account and Site Approval",
     "desc": "AdSense yayıncı kimliğini, hesap sahibini, site onay durumunu, ads.txt yayınını ve başvuru öncesi site hazırlığını belirler",
     "icon": "▦", "fields": ACC,
     "guide": {
         "purpose": "Google AdSense, sitenizde üçüncü taraf reklam göstererek gelir elde etmenizi sağlar. Bu bölüm hesabın kim adına açılacağını, yayıncı kimliğinin nereye yazılacağını, sitenin onay sürecini ve reklam alanlarını ilan eden ads.txt dosyasını belirler. ads.txt satırı google.com, pub-…, DIRECT, f08c47fec0942fa0 biçimindedir ve alan adının kök dizininden açılmalıdır.",
         "criteria": ["Hesap kurum adına, vergi ve banka bilgisiyle tutarlı açılmıştır.", "Yayıncı kimliği panelden kopyalanmıştır; reklam kodunda ca-pub-…, ads.txt'de pub-… olarak geçer.", "ads.txt kök dizinden açılır ve AdSense satırını içerir; alt alan adında farklı satıcı ya da kimlik varsa kök dosyada subdomain= satırı bulunur.", "Başvuru öncesi gizlilik, hakkında ve iletişim sayfaları ile özgün içerik hazırdır."],
         "pitfalls": ["Hesabı ajans ya da kişi adına açmak: gelir ve erişim devri sonradan zorlaşır.", "ads.txt'yi yalnız www alan adında yayınlayıp çıplak alan adından erişilemez bırakmak.", "Onay gelmeden reklam kodunu canlıya koymak ya da sayfalara ‘reklam alanı’ kutuları yerleştirmek.", "İçeriği az, kopyalanmış ya da otomatik üretilmiş bir siteyle başvurmak."],
         "resources": [
             {"title": "ads.txt dosyası nedir, nasıl eklenir", "url": "https://support.google.com/adsense/answer/7532444" + HL, "note": "Satır biçimi, kök dizin ve doğrulama."},
             {"title": "ads.txt dosyaları sık sorulan sorular", "url": "https://support.google.com/adsense/answer/9785052" + HL, "note": "Alt alan adlarında subdomain= kullanımı."},
             {"title": "ads.txt dosyalarınızın taranabildiğinden emin olun", "url": "https://support.google.com/adsense/answer/7679060" + HL, "note": "Kök alan adı yönlendirmesi ve tarama."},
             {"title": "AdSense yayıncı kimliğinizi bulma", "url": "https://support.google.com/adsense/answer/105516" + HL, "note": "pub- ve ca-pub- biçimleri."}]}},
    {"id": "gg_adsense_units", "name": "AdSense: Reklam Birimleri ve Yerleşim", "en": "AdSense: Ad Units and Placement",
     "desc": "AdSense reklamlarının nasıl yerleşeceğini, hangi biçimlerin kullanılacağını, düzen kaymasının nasıl önleneceğini ve hangi sayfalarda reklam gösterilmeyeceğini belirler",
     "icon": "▧", "fields": UNITS,
     "guide": {
         "purpose": "Reklamlar iki yolla gösterilir: otomatik reklamlar ve elle oluşturulan reklam birimleri. Bu bölüm yöntemi, kullanılacak birim türlerini, boyut yaklaşımını ve reklamların sayfa hızını ve düzenini bozmaması için alınacak proje önlemlerini belirler. Görüntülü birim oluştururken Google duyarlı (responsive) boyutu önerir.",
         "criteria": ["Yerleştirme yöntemi (otomatik, elle, karma) ve dışarıda kalan sayfalar şablonda tanımlıdır.", "Kullanılan birim türleri sitenin içerik yapısına uygundur.", "Reklam alanlarına önceden yer ayrılmıştır; yayın sonrası CLS ve LCP ölçülmüştür.", "Ödeme, giriş, hesap, yasal metin ve hata sayfalarında reklam kodu yüklenmez."],
         "pitfalls": ["Otomatik reklamları tüm sitede açıp kritik sayfaları dışarıda bırakmamak.", "Reklamı ilk ekranda içeriği aşağı iten biçimde koymak.", "Reklam betiğini senkron yüklemek ve sayfa çizimini bloklamak.", "Her kategoriyi engelleyip geliri gereksiz düşürmek."],
         "resources": [
             {"title": "Görüntülü reklam birimi oluşturma", "url": "https://support.google.com/adsense/answer/9274025" + HL, "note": "Duyarlı ve sabit boyut, birim türleri."},
             {"title": "Otomatik reklamlar ve reklam birimleri", "url": "https://support.google.com/adsense/answer/7037624" + HL, "note": "İki yerleştirme yönteminin farkı."},
             {"title": "AdSense optimizasyon ipuçları", "url": "https://support.google.com/adsense/answer/10568458" + HL, "note": "Kodun her sayfaya konması, aşırı engellemeden kaçınma."}]}},
    {"id": "gg_adsense_cons", "name": "AdSense: Rıza, Uyum ve Gelir", "en": "AdSense: Consent, Compliance and Revenue",
     "desc": "AdSense için Avrupa rıza platformunu, reklam kodunun çerez onayına bağlanmasını, kişiselleştirme ve çocuk içeriği kararını, politika kontrollerini ve gelir ölçümünü belirler",
     "icon": "▥", "fields": CONS,
     "guide": {
         "purpose": "Kişiselleştirilmiş reklam göstermek için AB, Birleşik Krallık ve İsviçre ziyaretçileri açısından Google sertifikalı, IAB TCF ile uyumlu bir rıza platformu gerekir (AB ve Birleşik Krallık için 16 Ocak 2024, İsviçre için 31 Temmuz 2024'ten beri). Türkiye'de reklam amaçlı çerezler için KVKK kapsamında ayrıca rıza gerekir. Bu bölüm rıza, Onay Modu bağı, politika kontrolleri ve gelir ölçümünü belirler.",
         "criteria": ["Avrupa trafiği için sertifikalı bir CMP seçilmiştir (Google'ın Gizlilik ve mesajlaşma aracı ya da sertifikalı üçüncü taraf).", "Reklam kodunun yüklenmesi Onay Modu kararıyla tutarlıdır; onay gelmeden kişiselleştirilmiş reklam çalışmaz.", "Kendi reklama tıklama, tıklama teşviki ve yapay trafik yasaklarını ekip bilir.", "Gelir, politika uyarıları ve Core Web Vitals düzenli izlenir."],
         "pitfalls": ["CMP'yi yalnız Türkiye'ye göre kurup Avrupa trafiğini unutmak.", "Onay Modu ile AdSense kodunun farklı mod kullanması (biri temel, biri gelişmiş).", "Çocuklara yönelik içerikte Aileler politikasını hiç okumadan reklam yayınlamak.", "Politika uyarısını haftalarca görmemek."],
         "resources": [
             {"title": "Avrupa düzenlemeleri için rıza (CMP) gereksinimi", "url": "https://support.google.com/adsense/answer/13554116" + HL, "note": "Sertifikalı CMP ve tarihler."},
             {"title": "Gizlilik ve mesajlaşma", "url": "https://support.google.com/adsense/answer/7666366" + HL, "note": "AdSense'in kendi rıza iletisi aracı."},
             {"title": "AdSense program politikaları", "url": "https://support.google.com/adsense/answer/48182" + HL, "note": "Tıklama, trafik ve yerleşim kuralları."}]}},
]


def main():
    if len(sys.argv) != 2:
        sys.exit("kullanım: adsense_kaynak.py <adsense.json>")
    out = {"version": "2026-01-02", "gate": GATE, "sections": SECTIONS}
    for s in SECTIONS:
        for f in s["fields"]:
            f["showIf"] = SHOW
    json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("yazıldı:", sys.argv[1], sum(len(s["fields"]) for s in SECTIONS), "karar")


if __name__ == "__main__":
    main()
