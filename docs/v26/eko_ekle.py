#!/usr/bin/env python3
"""10. Satış — Kurumsal Ekosistem Kaynakları ve sicil (kuruluş / değişiklik) takibi (2026-12-16, Genel Soru Cevap oturumunun
iki görevi, kullanıcı onaylı; VERİ tarafı). Kod tarafı: docs/v26/eko_kod.py (yalnız v26-overlap.js OV_REL — "İlgili kararlar" kartı).

1) Aday Bulma Araçları ve Soğuk Erişim Kuralları (mk_prospect) bölümünde mk_prospect_tools'un arkasına si_eco_sources
   "Kurumsal Ekosistem Kaynakları" (si_audiences ∋ b2b / b2g / channel). Öneri (yalnız "Öneriyi uygula"): mk_b2b_sectors
   manufacturing → OSB + TİM; operating_region national_intl / international → TİM; si_signal_sources fairs → fuar listeleri.
   si_signal_sources'taki fuar seçeneği "Fuar ve etkinlik takvimi (katılım sinyali)" olur: katılımcı listesini aday kaynağı
   olarak kullanmak yeni karardadır, fuarı zamanlama sinyali olarak izlemek eski seçenekte (iki ayrı soru, kart bağlar).
2) Satın Alma Sinyalleri (si_signals) bölümüne: si_signals +new_company / registry_change, si_signal_sources +chamber_lists,
   si_signal_sources ve si_signal_sla koşul listelerine iki yeni sinyal; si_signal_sla'nın arkasına (B2B ara başlığı altında)
   si_reg_sources, si_reg_events, si_reg_filter (öneri: operating_region, mk_b2b_sectors, si_icp_fit), si_reg_cadence,
   si_reg_flow — hepsi si_audiences ∋ b2b VE si_signals ∋ new_company / registry_change.
3) Bölüm rehberlerine (mk_prospect, si_signals) resmî sayfalardan doğrulanmış kaynaklar.
Doğrulama: docs/pazar-yerleri/dogrulama-2026-12-16-platformlar.md "Kurumsal ekosistem ve sicil kaynakları" başlığı.

Kullanım:  python3 -I docs/v26/eko_ekle.py <html> [--undo]
Zincirde kitle_ekle.py'den sonra. Kayıt: DATA.ekoKit = {"before": {fields: değişen alanların özgün hali, guides: değişen
rehberlerin özgün hali}} — geri alma yeni alanları siler, değişenleri birebir geri yükler.
"""
import json, sys

KIT = "ekoKit"
AUD = "si_audiences"
REG = "docs/ajan-kaydi/AGENT_REGISTRY.json"
SDR = "poz:satis:08.02/kurumsal-musteri-kazanimi/satis-gelistirme-temsilcisi"
RVO = "poz:satis:08.01/gelir-operasyonlari/kidemli-gelir-operasyonlari-uzmani"
KVK = "poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani"
LRT = "poz:satis:08.01/gelir-operasyonlari/lead-yonlendirme-uzmani"
NEWSIG = ["new_company", "registry_change"]
ECO_GATE = [{"field": AUD, "in": ["b2b", "b2g", "channel"]}]
REG_GATE = [{"field": AUD, "in": ["b2b"]}, {"field": "si_signals", "in": NEWSIG}]
TEYIT = "kurumdan teyit edilir"

ECO_LAW = ("Rehber ve listelerden alınan firma bilgisi toplu ileti listesine çevrilmez; firmaya yalnız kendi yayımladığı kurumsal "
           "iletişim kanalından ulaşılır. Ticari elektronik iletide İleti Yönetim Sistemi (İYS) kaydı ve alıcının ret hakkı kuralları "
           "uygulanır. Rehberler otomatik araçla ya da toplu olarak kopyalanmaz; her kurumun kullanım koşuluna uyulur, koşulu "
           "belirsiz kaynak kullanılmadan önce kurumdan teyit edilir.")
REG_LAW = ("Sicil ilanlarındaki ortak ve yönetici kişisel verileri (ad soyad, T.C. kimlik numarası, adres) aday kaydına alınmaz; "
           "yalnız firma bilgisi (unvan, sicil müdürlüğü, il, faaliyet konusu, sermaye, ilan tarihi, kaynak) tutulur. Şahıs "
           "işletmesinde sahibin bilgisi kişisel veridir: en az veri tutulur ve ilk temasta KVKK aydınlatması yapılır. Liste ve "
           "ilanlar otomatik araçla ya da toplu olarak kopyalanmaz; kaynağın kullanım koşuluna uyulur. Firmaya yalnız kendi "
           "yayımladığı kurumsal iletişim kanalından ulaşılır; ticari elektronik iletide İYS kaydı ve alıcının ret hakkı kuralları "
           "uygulanır.")


def o(v, l, ex, sc, eg, rd):
    return {"value": v, "label": l, "explanation": ex, "scenario": sc, "example": eg, "ruleDetail": rd}


ECO = {
    "id": "si_eco_sources", "label": "Kurumsal Ekosistem Kaynakları", "en": "Business Ecosystem Sources", "type": "multiselect",
    "agents": [SDR, KVK], "showIf": ECO_GATE,
    "explanation": ("Kurumsal müşteri adaylarını kamu kurumlarının, meslek kuruluşlarının, sanayi ve teknoloji bölgelerinin "
                    "yayımladığı liste ve rehberlerden bulmak için hangi kaynakların kullanılacağını belirler. Bu kaynaklar firma "
                    "düzeyinde bilgi verir (unvan, sektör, il, kurumsal iletişim); rehberde geçen kişi adları kişisel veridir. Erişim "
                    "yolu ve kullanım koşulu kurumdan kuruma değişir: seçeneklerde yalnız resmî sayfalardan doğrulanan bilgi yazılıdır, "
                    "gerisi kurumdan teyit edilir. Pazar yeri satıcı adaylarının kaynakları ayrı karardadır (Satıcı Adayı Kaynakları)."),
    "rule": "Kurumsal ekosistem kaynakları: {labels}. " + ECO_LAW,
    "scenario": "Firma kurumsal müşterilere, kamuya ya da bayilere satış yapıyor ve hedef firmalar belirli bir sektörde, bölgede ya da kurumsal yapıda toplanıyorsa.",
    "example": "Endüstriyel bakım hizmeti veren firma aday listesini organize sanayi bölgelerinin firma listelerinden ve sektör fuarının sergileyici listesinden kurar; her firmaya kendi sitesindeki kurumsal iletişim adresinden ulaşır.",
    "recommend": [
        {"field": "mk_b2b_sectors", "map": {"manufacturing": ["osb", "tim"]}},
        {"field": "operating_region", "map": {"national_intl": ["tim"], "international": ["tim"]}},
        {"field": "si_signal_sources", "map": {"fairs": ["fairs"]}},
    ],
    "options": [
        o("tim", "TİM ve ihracatçı birlikleri",
          "Türkiye İhracatçılar Meclisi'nin (TİM) sitesinde ihracatçı birliklerinin genel sekreterlikleri kendi sitelerine bağlantıyla "
          "listelenir ve TİM \"Türkiye'nin İlk 1000 İhracatçı Araştırması\"nı yayımlar. Sitedeki üyelik sorgulama tek bir firmanın "
          "üyeliğini vergi ya da T.C. kimlik numarasıyla doğrular; toplu liste vermez. Birliklerin üye ve ödül listelerini yayımlayıp "
          "yayımlamadığı ve kullanım koşulu birlikten teyit edilir.",
          "İhracat yapan üreticilere ya da ihracata yönelik hizmet (lojistik, gümrük, yabancı dil, yurt dışı pazarlama) satılıyorsa.",
          "İhracat lojistiği hizmeti veren firma, araştırmadaki sektör sıralamalarından hedef sektörün firmalarını seçer ve her firmaya kendi sitesindeki kurumsal iletişim adresinden ulaşır.",
          "TİM ve ihracatçı birliklerinin yayınları firma düzeyinde kullanılır; üyelik sorgulama aday bulmak için toplu taranmaz, yalnız tek bir firmanın ihracatçı olduğunu doğrulamak için kullanılır."),
        o("technopark", "Teknokentler ve TEKMER'ler",
          "Sanayi ve Teknoloji Bakanlığı'nın teknopark portalı teknoloji geliştirme bölgelerinin (teknokent) listesini bölge adı, il, "
          "kurumsal e-posta, adres ve telefonla yayımlar; bölgedeki firmaların listesi teknokentin kendi sitesinde yayımlanıyorsa "
          "kullanılır. TEKMER'ler KOSGEB'in TEKMER Destek Programı kapsamındaki teknoloji geliştirme merkezleridir; güncel TEKMER "
          "listesi KOSGEB'in sayfalarında bulunamadı, KOSGEB'den teyit edilir.",
          "Yazılım, Ar-Ge, test, tasarım, finansman ya da hukuk hizmeti teknoloji girişimlerine ve Ar-Ge firmalarına satılıyorsa.",
          "Bulut altyapısı danışmanlığı veren firma, hizmet verdiği ildeki teknokentin firma listesinden yazılım firmalarını seçer ve teknokent yönetiminin düzenlediği tanıtım gününe katılır.",
          "Teknokent ve TEKMER firma listeleri yalnız bölge yönetiminin yayımladığı haliyle, firma düzeyinde kullanılır; yönetimin etkinlik ve duyuru kanalları tercih edilir."),
        o("osb", "Organize sanayi bölgeleri (OSB)",
          "OSB'lerin üst kuruluşu OSBÜK'ün sitesindeki OSB listesi her OSB'nin ilini, unvanını, fiilî durumunu (planlama, altyapı, "
          "işletmede), telefonunu, e-postasını, web adresini ve adresini verir. Bölgedeki firmaların listesi OSB'nin kendi sitesindedir: "
          "bazı OSB'ler faaliyet gösteren firma listesini yayımlar, bazıları yayımlamaz ya da erişimi sınırlar; erişim koşulu OSB "
          "yönetiminden teyit edilir.",
          "Üretim firmalarına makine, bakım, yedek parça, enerji, iş güvenliği, yazılım ya da danışmanlık satılıyorsa.",
          "Endüstriyel bakım hizmeti veren firma hizmet bölgesindeki işletmede olan OSB'leri listeden seçer, OSB'nin yayımladığı firma listesinden hedef sektördeki üreticileri alır.",
          "OSB firma listeleri yalnız OSB'nin yayımladığı haliyle kullanılır; OSB yönetiminin duyuru ve etkinlik kanalları için yönetimle ayrıca görüşülür."),
        o("chambers", "TOBB'a bağlı oda ve borsalar",
          "Türkiye Odalar ve Borsalar Birliği'nin (TOBB) sitesinde ticaret ve sanayi odaları, ticaret odaları, sanayi odaları, deniz "
          "ticaret odaları ve ticaret borsaları için oda / borsa sorgulaması ile web ve e-posta adresleri yer alır. Odaların bir kısmı "
          "sitesinde üye sorgulama sunar ya da yeni üyelerini duyurur; üye rehberinin herkese açık olup olmadığı ve kullanım koşulu "
          "odadan teyit edilir.",
          "Belirli bir il ya da meslek grubundaki firmalara satış yapılıyorsa.",
          "Muhasebe yazılımı satan firma hizmet verdiği ildeki odanın meslek komitesi toplantılarına ve oda etkinliklerine katılır; odanın üye sorgulamasını yalnız tek bir firmanın kaydını doğrulamak için kullanır.",
          "Oda ve borsa üye rehberleri toplu indirilmez; üye bilgisi firma düzeyinde ve odanın izin verdiği kapsamda kullanılır."),
        o("associations", "Sektör dernekleri ve federasyonlar",
          "Sektör derneklerinin ve federasyonların üye listeleri derneğin kendi sitesindedir; yayımlanıp yayımlanmadığı ve kullanım "
          "koşulu dernekten teyit edilir. Faaliyetteki dernek ve üst kuruluşların il bazında listesini Sivil Toplumla İlişkiler Genel "
          "Müdürlüğü yayımlar.",
          "Hedef sektörün etkin bir derneği ya da federasyonu varsa.",
          "Gıda güvenliği yazılımı satan firma, sektör derneğinin yayımladığı üye listesinden firma seçer ve derneğin eğitim etkinliğinde sunum yapar.",
          "Dernek üye listeleri firma düzeyinde kullanılır; derneğe üye olunmadan üyelere özel rehber kullanılmaz."),
        o("clusters", "Kümelenmeler",
          "Kümelenmeler aynı sektör ya da bölgedeki firmaların ortak proje yürüttüğü yapılardır. Ticaret Bakanlığı devam eden UR-GE "
          "(Uluslararası Rekabetçiliğin Geliştirilmesi) projelerinin listesini proje kodu ve adıyla yayımlar (UR-GE mevzuatı bakanlık "
          "sayfasında \"mülga\" olarak gösterilir). Sanayi ve Teknoloji Bakanlığı'nın Kümelenme Destek Programı kapsamındaki kümelerin "
          "güncel listesi otomatik okunamadı, bakanlıktan teyit edilir. Kümenin üye firmaları küme koordinatöründen öğrenilir.",
          "Hedef firmalar bir sektör kümesinde ya da ortak ihracat projesinde birlikte çalışıyorsa.",
          "Endüstriyel tasarım hizmeti veren firma bir makine kümesinin koordinatörüyle görüşür ve kümenin üyelerine ortak eğitim önerir.",
          "Küme üyelerine küme koordinatörü üzerinden ya da her firmanın kendi kurumsal kanalından ulaşılır."),
        o("fairs", "Fuar katılımcı listeleri",
          "TOBB Fuarlar Müdürlüğü'nün fuar takvimi her fuarın tarihini, konusunu, yerini, şehrini ve düzenleyicisini (web ve e-posta) "
          "verir. Katılımcı (sergileyici) listesi düzenleyicinin sitesinde ya da fuar kataloğundadır; yayımlanıp yayımlanmadığı ve "
          "kullanım koşulu düzenleyiciden teyit edilir. Fuarı zamanlama sinyali olarak izlemek Satın Alma Sinyalleri bölümündeki "
          "Kurumsal Sinyal Kaynakları kararındadır.",
          "Hedef sektörün düzenli bir ihtisas fuarı varsa.",
          "Ambalaj makinesi servisi veren firma sektör fuarının sergileyici listesinden firma seçer ve fuardan önce stand görüşmesi talep eder.",
          "Fuar sergileyici listesi firma düzeyinde kullanılır; kişi bilgisi yalnız stand görüşmesinde kişinin onayıyla alınır."),
    ],
}

SIG_NEW = [
    o("new_company", "Yeni kurulan şirket",
      "Hedef sektörde ve bölgede yeni kurulan şirket. Kuruluşun ilk aylarında altyapı, yazılım, muhasebe, sigorta ve tedarikçi kararları verilir.",
      "Yeni kurulan şirketlerin ilk ihtiyaçlarına yönelik bir ürün ya da hizmet satılıyorsa.",
      "Yeni kurulan limited şirkete kuruluşu izleyen haftalarda ön muhasebe ve e-belge kurulumu anlatılır.",
      "Yeni kuruluş sinyali Ticaret Sicili Gazetesi ilanlarından ya da odanın yeni kayıt duyurularından izlenir; yalnız firma bilgisi tutulur, kurucu ortakların kişisel verisi aday kaydına alınmaz."),
    o("registry_change", "Sicil değişikliği (şube, sermaye, adres, faaliyet konusu)",
      "Ticaret siciline tescil edilip ilan edilen değişiklikler: yeni şube, sermaye artırımı, adres ya da il değişikliği, faaliyet konusu değişikliği. Büyümeyi, taşınmayı ya da yeni iş koluna girişi gösterir.",
      "Ürün ya da hizmet büyüme, taşınma veya yeni iş koluna giriş anlarında satın alınıyorsa.",
      "Sermaye artırımı ilan edilen üretim firmasına kapasite artışı için bakım planı önerilir.",
      "Sicil değişikliği sinyali Ticaret Sicili Gazetesi ilanından izlenir; ilandaki ortak ve yönetici kişisel verileri kaydedilmez."),
]
SRC_NEW = o("chamber_lists", "Ticaret ve sanayi odalarının yeni kayıt / üye duyuruları",
            "Bazı odalar yeni üyelerini sitesinde duyurur ya da üye sorgulama sunar; hangi odanın ne yayımladığı ve kullanım koşulu odadan teyit edilir. Yeni kuruluş ve sicil olaylarının ayrıntılı takibi aynı bölümdeki Kuruluş ve Sicil Bilgisi Kaynakları kararındadır.",
            "Yerel ya da bölgesel satış yapılıyorsa ve hizmet verilen ildeki oda yeni üyelerini duyuruyorsa.",
            "Hizmet verilen ildeki odanın sitesinde duyurulan yeni üyeler arasından hedef sektördekiler seçilir.",
            "Oda duyurularında geçen şahıs işletmesi sahibi adı kişisel veridir; aday kaydına yalnız işletme unvanı ve faaliyet konusu alınır.")
FAIR_SIG = {"label": "Fuar ve etkinlik takvimi (katılım sinyali)",
            "explanation": "Hedef firmanın bir fuara ya da etkinliğe katılacak olması temas için zamanlama sinyalidir. Katılımcı listesini aday kaynağı olarak kullanmak Aday Bulma Araçları bölümündeki Kurumsal Ekosistem Kaynakları kararındadır.",
            "example": "Sergileyici olacağı görülen firmaya fuardan iki hafta önce stand görüşmesi önerilir.",
            "ruleDetail": "Fuar katılımı firma düzeyinde zamanlama sinyali olarak kaydedilir; kişi bilgisi yalnız stand görüşmesinde kişinin onayıyla alınır."}

REG_FIELDS = [
    {"id": "si_reg_sources", "label": "Kuruluş ve Sicil Bilgisi Kaynakları", "en": "Company Registry Sources", "type": "multiselect",
     "agents": [SDR, KVK],
     "explanation": ("Yeni kuruluş ve sicil değişikliği sinyallerinin hangi resmî kaynaklardan izleneceğini belirler. Bu kaynaklar firma "
                     "bilgisi verir; ilanlarda geçen ortak, yönetici ve şahıs işletmesi sahibi bilgileri kişisel veridir. Kurumsal Sinyal "
                     "Kaynakları kararındaki Ticaret Sicili Gazetesi ve oda duyuruları seçenekleri genel sinyal izlemeyi, bu karar kuruluş "
                     "ve sicil olaylarının düzenli takibini belirler."),
     "rule": "Kuruluş ve sicil bilgisi kaynakları: {labels}. " + REG_LAW,
     "scenario": "Yeni kurulan ya da sicilinde değişiklik olan firmalar satış hedefiyse.",
     "example": "Satış ekibi hedef ildeki yeni kuruluşları Ticaret Sicili Gazetesi ilanlarından, odanın duyurularından ve ayda bir TOBB istatistiklerinden izler.",
     "options": [
         o("ttsg", "Ticaret Sicili Gazetesi ilanları",
           "Türkiye Ticaret Sicili Gazetesi'nin sitesinde ilan görüntüleme ve unvan sorgulama bulunur; ücretsiz gazete sorgulaması e-Devlet "
           "ile giriş yapılarak yapılır. Toplu ve düzenli veri için gazetenin ücretli veri aboneliği vardır; abonelik türleri ve ücretleri "
           "gazetenin sitesinde yayımlanır. İlan metinleri ortak ve yöneticilerin kişisel verilerini içerebilir.",
           "Yeni kuruluş ve sicil değişikliklerini resmî kaynaktan izlemek isteniyorsa.",
           "Satış geliştirme temsilcisi haftada bir hedef ildeki yeni kuruluş ilanlarına bakar ve listeye yalnız unvan, il ve faaliyet konusunu yazar.",
           "Ticaret Sicili Gazetesi ücretsiz sorgulamada ilan ilan görüntülenir; düzenli toplu kullanım gerekiyorsa gazetenin veri aboneliği değerlendirilir, site otomatik araçla taranmaz."),
         o("chambers", "Ticaret / sanayi odalarının yeni kayıt duyuruları ve üye rehberleri",
           "Bazı odalar yeni üyelerini sitesinde duyurur, bazıları üye sorgulama sunar; içerik ve erişim koşulu odadan odaya değişir ve "
           "odadan teyit edilir. Duyurularda şahıs işletmesi sahiplerinin adı geçebilir.",
           "Hizmet verilen il ya da ilçe belirliyse.",
           "Hizmet verilen ildeki odanın yeni üye duyurusundan hedef faaliyet konusundaki işletmeler seçilir.",
           "Oda duyuruları ve üye rehberleri yalnız odanın yayımladığı kapsamda kullanılır; şahıs işletmesi sahibinin adı aday kaydına alınmaz."),
         o("exchanges", "Ticaret borsaları",
           "Ticaret borsaları TOBB'a bağlı, borsada işlem gören ürünlerin alım satımını yapan tacirlerin kayıtlı olduğu kuruluşlardır ve "
           "TOBB'un oda / borsa sorgulamasında listelenir. Üye listesinin yayımlanıp yayımlanmadığı borsadan teyit edilir.",
           "Tarım, gıda ya da emtia ticareti yapan firmalara satış yapılıyorsa.",
           "Depolama hizmeti veren firma hizmet verdiği ildeki borsanın duyurularını izler.",
           "Borsa duyuruları firma düzeyinde kullanılır; üye listesi borsanın izin verdiği kapsamda kullanılır."),
         o("tobb_stats", "TOBB kurulan / kapanan şirket istatistikleri (yalnız eğilim için)",
           "TOBB kurulan ve kapanan şirket istatistiklerini resmî istatistik olarak aylık yayımlar. Tablolar şirket türü, il, faaliyet kodu "
           "(NACE) ve sermaye kırılımında toplu sayılar verir, firma adı içermez. Pazar büyüklüğünü ve eğilimi (hangi il ve sektörde "
           "kuruluş artıyor) görmek için kullanılır; aday listesi kaynağı değildir.",
           "Hangi il ve sektöre odaklanılacağına karar verilecekse.",
           "Satış ekibi çeyrek planında hedef faaliyet kodunda kuruluşların en çok arttığı illeri seçer.",
           "TOBB istatistikleri yalnız eğilim ve pazar büyüklüğü için kullanılır, firma listesi olarak kullanılmaz."),
         o("firm_lookup", "Firma bazında sicil sorgusu (MERSİS / oda)",
           "Tek bir firmanın sicil bilgisini doğrulamak için kullanılır: Ticaret Sicili Gazetesi'nin unvan sorgulaması ve firmanın kayıtlı "
           "olduğu odanın üye sorgulaması. MERSİS şirket kayıt, değişiklik ve terkin işlemlerinin yürütüldüğü merkezi sistemdir; herkese "
           "açık firma sorgusu sunup sunmadığı Ticaret Bakanlığı'nın sayfasında belirtilmez, bakanlıktan ya da odadan teyit edilir.",
           "Aday listesindeki firmanın faal olduğu ve unvanı doğrulanacaksa.",
           "Teklif göndermeden önce firmanın unvanı ve sicil müdürlüğü sorgulamayla doğrulanır.",
           "Firma bazında sorgu yalnız tek bir firmayı doğrulamak içindir; aday bulmak için toplu sorgu yapılmaz."),
     ]},
    {"id": "si_reg_events", "label": "İzlenecek Sicil Olayları", "en": "Registry Events to Track", "type": "multiselect",
     "agents": [SDR, LRT],
     "explanation": "Ticaret sicilinde tescil ve ilan edilen olaylardan hangilerinin satış sinyali sayılacağını belirler. Tasfiye ve kapanış olumsuz sinyaldir: firma hedef listesinden çıkarılır.",
     "rule": "İzlenecek sicil olayları: {labels}. Her olay firma düzeyinde (unvan, olay, ilan tarihi, kaynak) kaydedilir.",
     "scenario": "Yeni kuruluş ya da sicil değişikliği sinyali izleniyorsa.",
     "example": "Ekip yeni kuruluşları, yeni şubeleri ve sermaye artırımlarını izler; tasfiyeye giren firmaları listeden çıkarır.",
     "options": [
         o("founding", "Yeni kuruluş", "Şirketin ticaret siciline tescil edilip kuruluşunun ilan edilmesi.",
           "Yeni kurulan firmaların ilk ihtiyaçları satılıyorsa.", "Yeni kurulan anonim şirkete kurumsal e-posta ve dosya paylaşım altyapısı önerilir.",
           "Yeni kuruluşta yalnız unvan, il, faaliyet konusu ve ilan tarihi kaydedilir."),
         o("branch", "Yeni şube", "Firmanın başka bir il ya da ilçede şube açması.",
           "Çok lokasyonlu işletmelere hizmet ya da ekipman satılıyorsa.", "Yeni şube açan firmaya şubeler arası stok takibi anlatılır.",
           "Şube olayında şubenin ili ve ilan tarihi kaydedilir."),
         o("capital", "Sermaye artırımı", "Firmanın sermayesini artırması; yatırım ve büyüme planının göstergesi olabilir.",
           "Büyüme döneminde satın alınan ürün ya da hizmet satılıyorsa.", "Sermaye artırımı ilan edilen firmaya kapasite planlaması danışmanlığı önerilir.",
           "Sermaye artırımında yalnız olay ve ilan tarihi kaydedilir; ortakların payları kaydedilmez."),
         o("address", "Adres / il değişikliği", "Firmanın merkezini başka bir adrese ya da ile taşıması.",
           "Taşınma anında ihtiyaç duyulan ürün ya da hizmet satılıyorsa (ofis kurulumu, güvenlik, bağlantı).", "Merkezini taşıyan firmaya yeni ofisin ağ kurulumu önerilir.",
           "Adres değişikliğinde yalnız yeni il ve ilçe kaydedilir."),
         o("nace", "Faaliyet konusu (NACE) değişikliği", "Firmanın faaliyet konusunu değiştirmesi ya da genişletmesi; yeni iş koluna girişi gösterir.",
           "Ürün belirli bir faaliyet koluna yönelikse.", "Faaliyet konusuna e-ticaret ekleyen firmaya e-ticaret altyapısı anlatılır.",
           "Faaliyet konusu değişikliğinde yeni faaliyet kodu kaydedilir."),
         o("title_partners", "Unvan ya da ortaklık yapısı değişikliği", "Firmanın unvanının ya da ortaklık yapısının değişmesi; yeni yönetim yeni tedarikçi kararları verebilir.",
           "Yönetim değişikliğinin satın almayı etkilediği ürünler satılıyorsa.", "Unvanı değişen firmanın kayıtları güncellenir ve hesap sahibi yeni durumu not eder.",
           "Ortaklık yapısı değişikliğinde yalnız değişikliğin olduğu kaydedilir; ortakların adı ve payı kaydedilmez."),
         o("merger", "Birleşme / bölünme", "Firmanın başka bir firmayla birleşmesi ya da bölünmesi; sistem ve tedarikçi birleştirme kararları gündeme gelir.",
           "Kurumsal yazılım, entegrasyon ya da danışmanlık satılıyorsa.", "Birleşme ilan edilen iki firmaya sistem birleştirme danışmanlığı önerilir.",
           "Birleşme ve bölünmede ilgili firmaların unvanları ve ilan tarihi kaydedilir."),
         o("liquidation", "Tasfiye ya da kapanış (hedef dışı bırakma)", "Firmanın tasfiyeye girmesi ya da sicilden terkini. Olumsuz sinyaldir.",
           "Hedef listesi temiz tutulacaksa.", "Tasfiyeye giren firma hedef listesinden ve dizilerden çıkarılır.",
           "Tasfiye ya da kapanış görülen firma hedef listesinden ve bütün dizilerden çıkarılır, yeniden eklenmez."),
     ]},
    {"id": "si_reg_filter", "label": "Liste Süzme Ölçütleri", "en": "List Filter Criteria", "type": "multiselect",
     "agents": [SDR, RVO],
     "explanation": "Kuruluş ve sicil listelerinden hangi firmaların aday sayılacağını süzen ölçütleri belirler. Öneriler Hizmet Coğrafyası, Hedef Sektörler ve Uygun Müşteri Ölçütleri kararlarından gelir; yalnız \"Öneriyi uygula\" ile eklenir.",
     "rule": "Sicil listeleri şu ölçütlerle süzülür: {labels}.",
     "scenario": "Sicil listeleri hedef dışı çok sayıda firma içeriyorsa.",
     "example": "Liste hizmet verilen il, hedef faaliyet kodu ve şirket türüyle süzülür; kalan firmalar uygun müşteri ölçütleriyle karşılaştırılır.",
     "recommend": [
         {"field": "operating_region", "map": {"local": ["location"], "city": ["location"], "region": ["location"]}},
         {"field": "mk_b2b_sectors", "map": None},
         {"field": "si_icp_fit", "map": None},
     ],
     "options": [
         o("location", "İl / ilçe", "Firmanın sicil müdürlüğünün ya da adresinin ili ve ilçesi.",
           "Hizmet belirli bir il ya da bölgede veriliyorsa.", "Yalnız hizmet verilen üç ildeki yeni kuruluşlar alınır.",
           "İl / ilçe süzgeci Hizmet Coğrafyası kararıyla aynı tutulur."),
         o("nace", "Faaliyet kodu (NACE)", "Firmanın faaliyet konusunun kodu; hedef sektörlerle eşleştirilir.",
           "Ürün belirli sektörlere yönelikse.", "Yalnız hedef sektörlere karşılık gelen faaliyet kodları alınır.",
           "Faaliyet kodu listesi Hedef Sektörler kararıyla eşleştirilir."),
         o("company_type", "Şirket türü (AŞ, Ltd., şahıs işletmesi)", "Firmanın hukuki türü. Şahıs işletmesinde sahibin bilgisi kişisel veridir.",
           "Ürün belirli büyüklükteki ya da türdeki firmalara uygunsa.", "Yalnız anonim ve limited şirketler alınır.",
           "Şahıs işletmeleri listeye alınırsa yalnız işletme unvanı ve faaliyet konusu tutulur, KVKK aydınlatması ilk temasta yapılır."),
         o("capital_range", "Sermaye aralığı", "İlandaki sermaye tutarına göre süzme; firma büyüklüğü için kaba bir göstergedir.",
           "Ürün belirli bir yatırım gücü gerektiriyorsa.", "Belirlenen sermaye alt sınırının altındaki yeni kuruluşlar listeye alınmaz.",
           "Sermaye aralığı yalnız kaba süzgeçtir; uygun müşteri değerlendirmesinin yerini tutmaz."),
         o("icp", "Uygun Müşteri Ölçütleri (ICP) ile eşleşme", "Süzülen firmaların Hedef Müşteri bölümündeki Uygun Müşteri Ölçütleri ile karşılaştırılması.",
           "Uygun müşteri ölçütleri tanımlandıysa.", "Kalan firmalar ICP ölçütleriyle puanlanır, eşleşmeyenler listeye alınmaz.",
           "ICP eşleşmesi Uygun Müşteri Ölçütleri kararındaki ölçütlerle yapılır."),
     ]},
    {"id": "si_reg_cadence", "label": "Takip Sıklığı", "en": "Tracking Cadence", "type": "select",
     "agents": [LRT],
     "explanation": "Kuruluş ve sicil kaynaklarının hangi sıklıkla kontrol edileceğini belirler. Sinyalden Temasa Süre kararıyla uyumlu seçilir.",
     "rule": "Kuruluş ve sicil kaynaklarının takip sıklığı: {label}.",
     "scenario": "Kuruluş ya da sicil sinyali izleniyorsa.",
     "example": "Kaynaklar her pazartesi kontrol edilir, uygun firmalar aynı hafta hedef listesine eklenir.",
     "options": [
         o("daily", "Günlük", "Kaynaklar her iş günü kontrol edilir.", "Sinyalden temasa süre 24 saatse ya da rekabet yeni kuruluşlarda yoğunsa.",
           "Yeni kuruluşlar her sabah kontrol edilir.", "Günlük takipte bile kaynaklar elle kontrol edilir, otomatik toplu kopyalama yapılmaz."),
         o("weekly", "Haftalık (önerilen)", "Kaynaklar haftada bir kontrol edilir; çoğu satış ekibi için yeterli denge.", "Çoğu B2B satışta.",
           "Her pazartesi önceki haftanın ilanlarına bakılır.", "Haftalık kontrolde önceki haftanın bütün ilanları tek seferde gözden geçirilir."),
         o("monthly", "Aylık", "Kaynaklar ayda bir kontrol edilir; eğilim takibi için uygundur.", "Sicil sinyali yalnız pazar planlaması için kullanılıyorsa.",
           "Ay başında önceki ayın kuruluşları ve TOBB istatistikleri değerlendirilir.", "Aylık takipte sinyalden temasa süre hedefi aylık döngüye göre yorumlanır."),
     ]},
    {"id": "si_reg_flow", "label": "Listeden Aday Akışı", "en": "Registry-to-Lead Flow", "type": "multiselect",
     "agents": [RVO, SDR],
     "explanation": "Sicil listesinden çıkan firmanın hedef hesap listesine ve erişim dizisine hangi adımlarla taşınacağını belirler. Adımlar Hedef Dışı Firmalar, Hedef Hesap Listesi ve Erişim Dizileri kararlarıyla bağlıdır.",
     "rule": "Sicil listesinden aday akışı: {labels}.",
     "scenario": "Kuruluş ya da sicil sinyali satış hattına aktarılacaksa.",
     "example": "Yeni kurulan firma ICP kontrolünden geçer, mevcut müşteri olmadığı doğrulanır, kurumsal iletişim kanalı bulunur ve karşılama dizisine eklenir.",
     "options": [
         o("icp_check", "ICP eşleşme kontrolü", "Firma uygun müşteri ölçütleriyle karşılaştırılır.", "Her durumda önerilir.",
           "Eşleşmeyen firma listeye alınmaz.", "Her firma hedef listeye eklenmeden önce ICP ölçütleriyle karşılaştırılır."),
         o("exclude", "Mevcut müşteri ve hedef dışı firmaları ayıklama", "Hedef Dışı Firmalar (Negatif ICP) kararındaki dışlama listesi uygulanır.",
           "Her durumda önerilir.", "Mevcut müşteri ve iletişimi reddetmiş firmalar ayıklanır.",
           "Hedef Dışı Firmalar kararındaki dışlama listesi sicil listesine de uygulanır."),
         o("accounts", "Hedef Hesap Listesi'ne ekleme", "Uygun firma Hedef Hesap Listesi'ne kaynak (sicil olayı ve ilan tarihi) etiketiyle eklenir.",
           "Hesap bazlı satış yapılıyorsa.", "Yeni şube açan firma kaynak etiketiyle hedef hesaplara eklenir.",
           "Hedef Hesap Listesi'ne eklenen firmada kaynak olarak sicil olayı ve ilan tarihi yazılır."),
         o("channel_verify", "Firmanın kurumsal iletişim kanalını doğrulama", "Firmanın kendi sitesinde ya da resmî kanalında yayımladığı kurumsal iletişim adresi bulunur ve doğrulanır.",
           "Her durumda önerilir.", "Yeni kurulan firmanın sitesindeki kurumsal e-posta adresi kullanılır.",
           "Temas yalnız firmanın kendi yayımladığı kurumsal kanaldan kurulur; ilandaki kişisel adres ya da telefon kullanılmaz."),
         o("welcome", "Yeni kurulan firmaya karşılama / tanışma dizisi", "Yeni kurulan firmaya Erişim Dizileri bölümündeki adımlarla kısa bir tanışma dizisi gönderilir.",
           "Yeni kuruluş sinyali izleniyorsa.", "Kuruluşu izleyen ilk ay iki adımlı bir tanışma dizisi gönderilir.",
           "Karşılama dizisi Erişim Dizileri kurallarına, İYS kaydına ve alıcının ret hakkına uyar."),
         o("remove_closed", "Kapanan firmayı listeden çıkarma", "Tasfiyeye giren ya da kapanan firma hedef listesinden ve dizilerden çıkarılır.",
           "Her durumda önerilir.", "Tasfiye ilanı görülen firma dizilerden çıkarılır.",
           "Kapanan firma bütün listelerden ve dizilerden çıkarılır."),
     ]},
]

GUIDE_ADD = {
    "mk_prospect": [
        {"title": "TİM — İhracatçı Birlikleri", "url": "https://tim.org.tr/tr/kurumsal-birliklerimiz-ihracatci-birlikleri", "note": "İhracatçı birliklerinin genel sekreterlikleri ve siteleri; üyelik sorgulama tek firma içindir."},
        {"title": "TİM — Türkiye'nin İlk 1000 İhracatçı Araştırması", "url": "https://tim.org.tr/tr/turkiyenin-ilk-1000-ihracatci-arastirmasi", "note": "İhracatçı sıralaması yayını."},
        {"title": "Sanayi ve Teknoloji Bakanlığı — TGB Listesi", "url": "https://teknopark.sanayi.gov.tr/Home/TgbListesi", "note": "Teknoloji geliştirme bölgeleri: bölge adı, il, kurumsal e-posta, adres, telefon."},
        {"title": "KOSGEB — TEKMER Destek Programı", "url": "https://www.kosgeb.gov.tr/site/tr/genel/destekdetay/9102/tekmer-destek-programi", "note": "TEKMER'lerin güncel listesi KOSGEB'den teyit edilir."},
        {"title": "OSBÜK — OSB Listesi", "url": "https://www.osbuk.org/view/osb/osbliste.php", "note": "OSB'lerin il, unvan, fiilî durum ve iletişim bilgileri; firma listeleri OSB'lerin kendi sitelerinde."},
        {"title": "TOBB — Odalar ve Borsalar Dairesi", "url": "https://www.tobb.org.tr/OdaveBorsalarDB/Sayfalar/AnaSayfa.php", "note": "Oda / borsa sorgulama, web ve e-posta adresleri."},
        {"title": "Sivil Toplumla İlişkiler Genel Müdürlüğü — İllere Göre Faal Kuruluş Listesi", "url": "https://www.siviltoplum.gov.tr/illere-gore-faal-kurulus-sayi-liste", "note": "Faaliyetteki dernek ve üst kuruluşlar."},
        {"title": "Ticaret Bakanlığı — Devam Eden UR-GE Projeleri Listesi", "url": "https://ticaret.gov.tr/data/5d6d849c13b876102c1388f6/Devam%20Eden%20URGE%20Projeleri%20Listesi.xlsx", "note": "Kümelenme ve UR-GE projeleri (proje kodu ve adı)."},
        {"title": "TOBB — Fuar Takvimi", "url": "https://fuarlar.tobb.org.tr/FuarTakvimi/2026", "note": "Fuar tarihi, konusu, yeri ve düzenleyicisi; katılımcı listesi düzenleyicide."},
    ],
    "si_signals": [
        {"title": "Türkiye Ticaret Sicili Gazetesi — Abonelik", "url": "https://www.ticaretsicil.gov.tr/view/hizlierisim/goster.php?Guid=4fb204d4-8b72-11e9-a292-54e058904e0d", "note": "Ücretli veri aboneliği türleri."},
        {"title": "TOBB — Kurulan / Kapanan Şirket İstatistikleri", "url": "https://www.tobb.org.tr/BilgiErisimMudurlugu/Sayfalar/KurulanKapananSirketistatistikleri.php", "note": "Aylık resmî istatistik; toplu sayılar, firma listesi değil."},
        {"title": "Ticaret Bakanlığı — Merkezi Sicil Kayıt Sistemi (MERSİS)", "url": "https://ticaret.gov.tr/ic-ticaret/ticaret-sicili/merkezi-sicil-kayit-sistemi-mersis", "note": "Şirket kayıt, değişiklik ve terkin işlemlerinin merkezi sistemi."},
    ],
}
TOUCH = ["si_signals", "si_signal_sources", "si_signal_sla"]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path, undo = sys.argv[1], "--undo" in sys.argv[2:]
    h = open(path, encoding="utf-8").read()
    i = h.index("const DATA=") + len("const DATA=")
    D, j = json.JSONDecoder().raw_decode(h, i)
    new_ids = {ECO["id"]} | {f["id"] for f in REG_FIELDS}

    if KIT in D:  # önceki uygulamayı birebir geri al
        b = D[KIT]["before"]
        D["fields"] = [b["fields"].get(f["id"], f) for f in D["fields"] if f["id"] not in new_ids]
        for k, g in b["guides"].items():
            D["sectionGuides"][k] = g
        del D[KIT]
    if undo:
        open(path, "w", encoding="utf-8").write(h[:i] + json.dumps(D, ensure_ascii=False) + h[j:])
        print("geri alındı")
        return

    F = D["fields"]
    FI = {f["id"]: f for f in F}
    G = D["sectionGuides"]
    for k in new_ids:
        assert k not in FI, k
    for t in TOUCH + ["mk_prospect_tools", "mk_b2b_sectors", "operating_region", "si_icp_fit", "si_icp_exclude", "si_accounts"]:
        assert t in FI, t
    assert FI["mk_prospect_tools"]["section"] == "mk_prospect"
    assert {o["value"] for o in FI[AUD]["options"]} == {"b2b", "b2c", "b2g", "channel", "marketplace", "nonprofit"}
    before = {"fields": {k: json.loads(json.dumps(FI[k])) for k in TOUCH},
              "guides": {k: json.loads(json.dumps(G[k])) for k in GUIDE_ADD}}

    # öneri haritalarını tamamla (bütün sektörler → NACE, bütün ICP ölçütleri → ICP eşleşmesi) ve denetle
    reg = [json.loads(json.dumps(f)) for f in REG_FIELDS]
    flt = next(f for f in reg if f["id"] == "si_reg_filter")
    for r in flt["recommend"]:
        if r["map"] is None:
            r["map"] = {o["value"]: (["nace"] if r["field"] == "mk_b2b_sectors" else ["icp"]) for o in FI[r["field"]]["options"]}
    eco = json.loads(json.dumps(ECO))
    for f in [eco] + reg:
        for r in f.get("recommend", []):
            src = {o["value"] for o in FI[r["field"]]["options"]}
            assert set(r["map"]) <= src, (f["id"], r["field"], set(r["map"]) - src)
            assert all(set(v) <= {o["value"] for o in f["options"]} for v in r["map"].values()), f["id"]

    # ajanlar kayıtta var mı, metinler dolu mu
    R = json.load(open(REG, encoding="utf-8"))
    ims = {x for d in R["definitions"] for x in (d.get("implementations") or [])}
    for f in [eco] + reg:
        for a in f["agents"]:
            assert a in ims, (f["id"], a)
        for k in ("label", "en", "explanation", "rule", "scenario", "example"):
            assert f.get(k), (f["id"], k)
        for op in f["options"]:
            for k in ("value", "label", "explanation", "scenario", "example", "ruleDetail"):
                assert op.get(k), (f["id"], op.get("value"), k)
        assert len({op["value"] for op in f["options"]}) == len(f["options"])
    for op in SIG_NEW + [SRC_NEW]:
        for k in ("value", "label", "explanation", "scenario", "example", "ruleDetail"):
            assert op.get(k), (op["value"], k)

    # 1) Kurumsal Ekosistem Kaynakları — mk_prospect_tools'un arkası
    eco["section"] = "mk_prospect"
    F.insert([f["id"] for f in F].index("mk_prospect_tools") + 1, eco)
    fair = next(x for x in FI["si_signal_sources"]["options"] if x["value"] == "fairs")
    assert fair["label"] == "Fuar ve etkinlik katılımcı listeleri", fair["label"]
    fair.update(FAIR_SIG)

    # 2) sinyaller: yeni seçenekler ve koşul listeleri
    sig = FI["si_signals"]
    assert not ({o["value"] for o in sig["options"]} & set(NEWSIG))
    sig["options"] += json.loads(json.dumps(SIG_NEW))
    allsig = [o["value"] for o in sig["options"]]
    src = FI["si_signal_sources"]
    assert "chamber_lists" not in {o["value"] for o in src["options"]}
    gi = [o["value"] for o in src["options"]].index("gazette")
    src["options"].insert(gi + 1, json.loads(json.dumps(SRC_NEW)))
    for k in ("si_signal_sources", "si_signal_sla"):
        c = FI[k]["showIf"]
        assert c[0] == {"field": AUD, "in": ["b2b"]} and c[1]["field"] == "si_signals", (k, c)
        assert c[1]["in"] == allsig[:-2], (k, c[1]["in"])
        c[1]["in"] = allsig
    sla = [k for k, f in enumerate(F) if f["id"] == "si_signal_sla"][0]
    assert F[sla + 1]["id"] == "si_b2c_signals", F[sla + 1]["id"]
    for n, f in enumerate(reg):
        f["section"] = "si_signals"
        f["showIf"] = json.loads(json.dumps(REG_GATE))
        F.insert(sla + 1 + n, f)

    # 3) rehber kaynakları
    for k, add in GUIDE_ADD.items():
        have = {r["url"] for r in G[k]["resources"]}
        assert not (have & {r["url"] for r in add}), k
        G[k]["resources"] = G[k]["resources"] + add

    ids = [f["id"] for f in F]
    assert len(ids) == len(set(ids))
    D[KIT] = {"before": before}
    js = json.dumps(D, ensure_ascii=False)
    assert "</script" not in js.lower() and "<!--" not in js
    open(path, "w", encoding="utf-8").write(h[:i] + js + h[j:])
    print("uygulandı: si_eco_sources (7 seçenek), si_signals +2, si_signal_sources +1, si_reg_* (5 karar), rehber kaynakları")


if __name__ == "__main__":
    main()
