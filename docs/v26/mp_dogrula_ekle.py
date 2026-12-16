#!/usr/bin/env python3
"""Pazar yeri ve ilan / hizmet portalı olguları — birincil kaynak doğrulaması (2026-12-16).

Kullanıcı kararı (2026-12-16, "Pazar yeri mağazaları kategorisi" oturumu, madde 3): platform ve mevzuat
ifadeleri yalnız birincil kaynaktan (platformun satıcı / yardım sayfası, mevzuat.gov.tr) doğrulanır;
yanlış ifade düzeltilir, doğrulanamayan ifade kesin olmayan bir dille yeniden yazılır (tahminle düzeltme
yok). Tablo: docs/pazar-yerleri/dogrulama-2026-12-16.md. Doğrulanmış kaynaklar bölüm rehberlerine eklenir.

Ayrıca: 2026-12-16 ikinci turdan (mp2_ekle.py) sonra portal kararları Pazaryeri Mağazalarım'daki portal
seçimine bağlandığı için portal kararlarının "ne zaman" metinleri buna göre güncellenir.

Kullanım:  python3 -I docs/v26/mp_dogrula_ekle.py <html>          (uygula; tekrar çalıştırılabilir)
           python3 -I docs/v26/mp_dogrula_ekle.py <html> --undo   (geri al)
Zincirde mp2_ekle.py'den sonra gelir. Kayıt: DATA.mpVerifyKit = {"v": [[yol, özgün değer], …]}.
"""
import json, sys

KIT = "mpVerifyKit"
ACC = "2026-12-16"
PL = {"ty": "Trendyol", "hb": "Hepsiburada", "n11": "N11", "cs": "Çiçeksepeti", "pzr": "Pazarama",
      "idx": "İdefix", "eb": "eBay"}
INV = ["ty", "hb", "n11", "cs", "pzr", "idx"]
MP_SECS = ["mk_mp_trendyol", "mk_mp_hepsiburada", "mk_mp_n11", "mk_mp_ciceksepeti", "mk_mp_pazarama",
           "mk_mp_pttavm", "mk_mp_idefix", "mk_mp_ebay"]
MSY = {"title": "Mesafeli Sözleşmeler Yönetmeliği", "url": "https://www.mevzuat.gov.tr/MevzuatMetin/yonetmelik/7.5.20237.pdf",
       "note": "Tüketicinin 14 günlük cayma hakkı (m. 9) ve istisnaları (m. 15); iade kuralının yasal tabanı."}


def R(t, u, n):
    return {"title": t, "url": u, "note": n}


DOLAP = "https://dolap-help.freshdesk.com/support/solutions/articles/"
ADD = {
    "mk_mp_trendyol": [R("Trendyol Reklam Yönetimi", "https://ads.trendyol.com/",
                         "Trendyol'un reklam türleri, bütçe tipleri ve bakiye yükleme yolları; alan adları ve fiyatlar reklam ekibinden.")],
    "mk_mp_dolap": [
        R("Dolap — Alıcı hizmet bedeli ve satıcı komisyonu", DOLAP + "150000041487-dolap-ta-al-c-hizmet-bedeli-sat-c-komisyonu",
          "Satış fiyatı aralığına ve satıcı türüne (bireysel / profesyonel) göre komisyon; alıcı hizmet bedeli."),
        R("Dolap — Tacir katılım koşulları", DOLAP + "150000041594-tacir-kat-l-m-ko%C5%9Fullar-",
          "Butik Programı'na katılım şartları ve istenen belgeler."),
        R("Dolap Platform Kuralları", DOLAP + "150000041501-dolap-platform-kurallar-",
          "Butik başvurusunda en az 10 ürün şartı ve ret gerekçeleri."),
        R("Dolap — Roketle ürün öne çıkarma", DOLAP + "150000041514-roketle-%C3%BCr%C3%BCn-%C3%B6ne-c-karma",
          "Standart / Süper / Mega süreleri, roket sayıları ve otomatik roket iadesi."),
        R("Dolap — Roketsiz ürün öne çıkarma (Satılırsa öde)", DOLAP + "150000192218-roketsiz-%C3%BCr%C3%BCn-%C3%B6ne-c-karma-sat-l-rsa-%C3%B6de-",
          "7 gün içinde satışta %15 kesinti, yalnız Dolap'ın önerdiği ürünler, ayda en çok 5 kullanım."),
        R("Dolap — Kargo seçim modeli", DOLAP + "150000041495-kargo-secim-modeli",
          "Anlaşmalı kargo firmaları, kargo kodu alma ve ek ücretli taşıyıcılar."),
        R("Dolap — Paket boyutları ve kargo ücretleri", DOLAP + "150000041492-paket-boyutlar-ve-kargo-%C3%BCcretleri",
          "Desi dilimlerine göre kargo ücretleri ve büyük paketlerde farkın satıcıdan kesilmesi."),
        R("Dolap — Satışı yasak ürünler listesi", DOLAP + "150000041491-sat-%C5%9F-yasak-%C3%BCr%C3%BCnler-listesi",
          "Dolap'ta satılması yasak ürünlerin güncel listesi.")],
    "mk_amazon": [
        R("Amazon Ads — Sponsorlu Markalar", "https://advertising.amazon.com/tr-tr/solutions/products/sponsored-brands",
          "Marka Kaydı şartı ve fiyatlandırma modelleri."),
        R("Amazon Ads — Görüntülü reklamlar (Sponsored Display)", "https://advertising.amazon.com/tr-tr/solutions/products/sponsored-display",
          "Sponsored Display'in yeni adı ve kapsamı."),
        R("Amazon Ads — Marka Mağazası", "https://advertising.amazon.com/tr-tr/solutions/products/stores",
          "Ücretsiz, çok sayfalı marka mağazası; Marka Kaydı gerektirir."),
        R("Amazon Ads — Amazon DSP", "https://advertising.amazon.com/tr-tr/solutions/products/amazon-dsp",
          "Amazon'da satış yapmayan reklamverenlere de açık programatik reklam platformu.")],
    "mk_etsy": [R("Etsy — How to Open an Etsy Shop", "https://help.etsy.com/hc/en-us/articles/115015672808-How-to-Open-an-Etsy-Shop",
                  "Dükkân açarken banka hesabı, kart, kimlik doğrulama ve satıcı türü.")],
    "mk_mp_ebay": [R("eBay Help — Promoted Listings", "https://www.ebay.com/help/selling/listings/promoted-listings?id=5295",
                     "Promoted Listings stratejileri ve reklam ücretinin hesaplanması.")],
    "mk_sales_portals": [
        R("arabam.com — İlan ver (kurumsal)", "https://www.arabam.com/yardim/ilan-ver-kurumsal",
          "İlan başına en çok 60 fotoğraf, 60 gün yayın süresi, yatay fotoğraf, e-Devlet kimlik doğrulaması."),
        R("arabam.com — Hesabım (kurumsal)", "https://www.arabam.com/yardim/kurumsal",
          "Alt kullanıcıyı yalnız firma yetkilisinin eklemesi ve giriş hareketlerinin Kokpit'te izlenmesi."),
        R("arabam.com — Kurumsal başvuru", "https://www.arabam.com/kurumsal-basvuru",
          "Kurumsal üyelik avantajları (ücretsiz Turbo Hat, pakete dahil ekspertiz); paket listesi panelden."),
        R("Emlakjet — İlan Ver / üyelik paketleri", "https://www.emlakjet.com/ilan-ver",
          "Flex, Pro, Premium, Flex Ofis ve Premium Ofis paketlerinin fiyat modeli ve ilan hakları."),
        R("Emlakjet — Reklam Çözümleri", "https://www.emlakjet.com/reklam-cozumleri",
          "Emlakjet ve Endeksa'daki görüntülü, yerel (native), performans ve sponsorluk reklam seçenekleri.")],
}
for s in MP_SECS:
    ADD.setdefault(s, []).append(MSY)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path, undo = sys.argv[1], "--undo" in sys.argv[2:]
    h = open(path, encoding="utf-8").read()
    i = h.index("const DATA=") + len("const DATA=")
    D, j = json.JSONDecoder().raw_decode(h, i)
    FI = {f["id"]: f for f in D["fields"]}
    G = D["sectionGuides"]

    def node(p):  # yol → (kap, anahtar)
        if p[0] in ("f", "o"):
            o = FI[p[1]]
            if len(p) == 3:
                return o, p[2]
            o = next(x for x in o["options"] if x["value"] == p[2])
            return o, p[3]
        g = G[p[1]]
        if len(p) == 3:
            return g, p[2]
        return g[p[2]], p[3]

    def get(p):
        c, k = node(p)
        return c[k] if isinstance(c, list) else c.get(k)

    def put(p, v):
        c, k = node(p)
        c[k] = v

    if KIT in D:  # önce geri al (tekrar çalıştırılabilir)
        for p, v in reversed(D[KIT]["v"]):
            put(p, v)
        del D[KIT]
    if undo:
        out = h[:i] + json.dumps(D, ensure_ascii=False) + h[j:]
        open(path, "w", encoding="utf-8").write(out)
        print("geri alındı")
        return

    log = []

    def set_(p, v):
        old = get(p)
        assert old is not None, p
        log.append([p, old])
        put(p, v)

    def sub(p, a, b):
        s = get(p)
        assert isinstance(s, str) and s.count(a) == 1, (p, a)
        set_(p, s.replace(a, b))

    # 1 — eBay iadesi
    set_(["o", "mk_eb_ship", "returns", "ruleDetail"],
         "eBay iadelerinde ilanda tanımlanan eBay iade politikası ve alıcının ülkesindeki tüketici kuralları uygulanır; Türkiye'deki tüketiciye satışta Mesafeli Sözleşmeler Yönetmeliği'ndeki 14 günlük cayma hakkı ve istisnaları esas alınır, kapsam hukuk birimiyle teyit edilir; iade adresi ve iade inceleme süresi tanımlıdır.")
    # 2 + 4 — şablon cümleleri (belgeler, sözleşme, fatura)
    for k, n in PL.items():
        f = "mk_%s_setup" % k
        set_(["o", f, "docs", "explanation"],
             "%s satıcı başvurusunda istenen belgeler (vergi levhası, imza sirküleri vb.); liste şirket türüne göre değişir ve başvuru sırasında satıcı panelinde ya da başvuru sayfasında verilir." % n)
        set_(["o", f, "docs", "ruleDetail"],
             "%s başvurusundaki unvan, vergi dairesi, vergi numarası ve iletişim bilgileri Ortak Bilgiler › Firma Bilgileri ile aynıdır; istenen belgeler şirket türüne göre değişir ve güncel listesiyle başvuru sırasında %s satıcı panelinden ya da başvuru sayfasından alınır." % (n, n))
        set_(["o", f, "contract", "label"], "Sözleşme ve komisyon")
        set_(["o", f, "contract", "explanation"],
             "Komisyon oranları ve hizmet bedelleri satıcı sözleşmesinden ve satıcı panelinden alınır; sitede ve içerikte sabit oran yazılmaz.")
        sub(["o", f, "contract", "ruleDetail"], "komisyon oranı kategori bazında satıcı panelindeki",
            "komisyon oranı ve hizmet bedelleri satıcı panelindeki")
    for k in INV:
        set_(["o", "mk_%s_setup" % k, "invoice", "explanation"],
             "Her sipariş için alıcıya fatura satıcı tarafından düzenlenir; komisyon ve hizmet bedellerinin nasıl faturalandığı satıcı sözleşmesinden ve panelden kontrol edilir.")
    # 3 — PttAVM belgeleri
    set_(["o", "mk_ptt_setup", "docs", "explanation"],
         "PttAVM başvurusunda vergi numarası girilir; istenen belgeler satıcı panelindeki Hesap Yönetimi sayfasında listelenir ve oradan yüklenir.")
    set_(["o", "mk_ptt_setup", "docs", "ruleDetail"],
         "PttAVM başvurusundaki unvan, vergi dairesi, vergi numarası ve iletişim bilgileri Ortak Bilgiler › Firma Bilgileri ile aynıdır; istenen belgeler satıcı panelindeki Hesap Yönetimi sayfasındaki güncel listeye göre yüklenir.")
    # 11 — Trendyol tanıtım reklamı
    set_(["o", "mk_ty_ads", "display", "explanation"],
         "Marka bilinirliği için Trendyol'un tanıtım ve görüntülü (display) reklam alanları; alan adları, koşullar ve fiyatlar Trendyol reklam ekibinden ya da Satıcı Paneli'nden öğrenilir.")
    set_(["o", "mk_ty_ads", "display", "example"],
         "Marka kampanyası döneminde reklam ekibinden alınan teklifle bir tanıtım alanı kullanılır.")
    # 13 — Hepsilojistik
    set_(["o", "mk_hb_ship", "fulfillment", "explanation"],
         "Hepsilojistik, Hepsiburada'nın satıcılara sunduğu depolama ve gönderim hizmetidir; hizmet kapsamı (paketleme, iade) ve ücretleri satıcı panelindeki güncel koşullardan kontrol edilir.")
    # 14 — HepsiAd
    set_(["f", "mk_hb_ads", "explanation"],
         "Hepsiburada'nın reklam platformu HepsiAd'de kullanılacak reklam türlerini belirler. HepsiAd'in resmî sayfaları oturumsuz okunamadığı için reklam türleri (ör. sponsorlu ürün reklamları), maliyet modeli ve asgari bütçe burada doğrulanmış olarak verilmez; satıcı panelinden kontrol edilir (%s)." % ACC)
    set_(["o", "mk_hb_ads", "sponsored", "label"], "Sponsorlu ürün reklamları")
    set_(["o", "mk_hb_ads", "sponsored", "explanation"],
         "Ürünlerin Hepsiburada'da ilgili aramalarda ve sayfalarda sponsorlu olarak öne çıkarıldığı reklamlar; reklam türünün paneldeki adı ve koşulları satıcı panelinden kontrol edilir.")
    set_(["o", "mk_hb_ads", "other", "explanation"],
         "Varsa diğer reklam türleri (video, marka ya da görüntülü reklam gibi) satıcı panelinde incelenip uygun olanlar seçilecek.")
    sub(["f", "mk_hb_ads", "example"], "Sponsorlu Ürün reklamı", "sponsorlu ürün reklamı")
    # 15 + 16 — N11
    set_(["f", "mk_n11_ads", "explanation"],
         "N11 satıcı panelindeki reklam bölümünün nasıl kullanılmaya başlanacağını belirler. N11'in reklam sayfaları oturumsuz okunamadığı için reklam ürününün adı, reklam türleri, maliyet modeli ve bütçe kuralları doğrulanamadı (%s); karar önce satıcı panelinde inceleme, sonra küçük bir denemeyle ilerler." % ACC)
    sub(["o", "mk_n11_ads", "review", "explanation"], "Reklam Platformu'ndaki reklam türleri", "Panelin reklam bölümündeki reklam türleri")
    sub(["o", "mk_n11_ads", "review", "ruleDetail"], "N11 satıcı panelindeki Reklam Platformu incelenir", "N11 satıcı panelindeki reklam bölümü incelenir")
    sub(["f", "mk_n11_ads", "example"], "satıcı panelindeki Reklam Platformu'nu inceler", "satıcı panelindeki reklam bölümünü inceler")
    set_(["g", "mk_mp_n11", "resources", 0],
         R("n11 Satıcı Ofisi (giriş)", "https://so.n11.com/", "n11 satıcı paneline giriş sayfası; komisyon ve API bilgileri oturum açınca panelde."))
    # 20 — Pazarama başvuru adresi
    set_(["g", "mk_mp_pazarama", "resources", 0],
         R("Pazarama — Satıcı Başvurusu", "https://isortagim.pazarama.com/auth/seller-application",
           "Pazarama'nın resmî satıcı başvuru adresi (ana sayfadaki “Satıcı Olmak İstiyorum” bağlantısı)."))
    # 22 — PttAVM kargo
    set_(["o", "mk_ptt_ship", "ptt_cargo", "label"], "PTT Kargo ile gönderim")
    set_(["o", "mk_ptt_ship", "ptt_cargo", "explanation"],
         "PttAVM siparişlerinin PTT Kargo ile gönderilmesi; PttAVM'de kullanılabilen kargo firmaları ve ücret koşulları satıcı panelinden kontrol edilir.")
    set_(["o", "mk_ptt_ship", "ptt_cargo", "ruleDetail"],
         "PttAVM siparişlerinin hangi kargo firmasıyla ve hangi ücret koşuluyla gönderileceği satıcı panelindeki güncel koşullardan belirlenir; PttAVM'nin depolama ve gönderim (fulfillment) hizmeti de ayrıca değerlendirilir.")
    # 26 + 27 + 30 — Dolap
    set_(["o", "mk_dlp_setup", "docs", "explanation"],
         "Dolap Butik başvurusunda vergi levhası ve imza sirküleri; şahıs şirketi dışındaki şirketlerde ayrıca faaliyet belgesi ve ticaret sicil belgesi gönderilir.")
    set_(["o", "mk_dlp_setup", "docs", "ruleDetail"],
         "Dolap başvurusundaki unvan, vergi dairesi ve vergi numarası Ortak Bilgiler › Firma Bilgileri ile aynıdır; belgeler (vergi levhası, imza sirküleri; şahıs şirketi dışında faaliyet belgesi ve ticaret sicil belgesi) Dolap yardım merkezindeki tacir katılım koşullarına göre gönderilir.")
    set_(["o", "mk_dlp_setup", "contract", "label"], "Sözleşme ve komisyon")
    set_(["o", "mk_dlp_setup", "contract", "explanation"],
         "Dolap komisyonu satış fiyatı aralığına ve satıcı türüne (bireysel / profesyonel) göre değişir; güncel oranlar Dolap yardım merkezinde yayımlanır.")
    set_(["o", "mk_dlp_setup", "contract", "ruleDetail"],
         "Dolap komisyon oranı satış fiyatı aralığına ve satıcı türüne (bireysel / profesyonel) göre yardım merkezindeki güncel tablodan alınır ve satış fiyatı hesabına (komisyon, kargo, hizmet bedeli, KDV) girer; sitede, teklifte ya da içerikte sabit komisyon oranı yazılmaz, oranlar dönemsel olarak yeniden kontrol edilir.")
    set_(["o", "mk_dolap", "payifsold", "explanation"],
         "Peşin roket harcamadan öne çıkarma; ürün öne çıktıktan sonraki 7 gün içinde satılırsa ürün fiyatının %15'i kazançtan kesilir. Yalnız Dolap'ın önerdiği ürünlerde, ayda en çok 5 kez kullanılabilir.")
    set_(["o", "mk_dolap", "payifsold", "ruleDetail"],
         "“Satılırsa öde” yalnız Dolap'ın önerdiği ürünlerde ve ayda en çok 5 kez kullanılır; ürün öne çıktıktan sonraki 7 gün içinde satılırsa kesilen %15 fiyat hesabına katılır, oran ve koşullar kullanmadan önce uygulamada yeniden kontrol edilir.")
    # 56 — Etsy Offsite Ads
    set_(["g", "mk_etsy", "criteria", 3],
         "Offsite Ads'te kalınacak mı? Herhangi bir ardışık 365 günde hiç 10.000 $ satışa ulaşmamış dükkân çıkabilir; eşiğe bir kez ulaşan dükkân için katılım ömür boyu zorunludur.")
    sub(["g", "mk_etsy", "pitfalls", 1], "(10.000 $ ve üstünde %12)", "(10.000 $ eşiğine ulaşmış dükkânda %12)")
    set_(["f", "mk_etsy_offsite", "explanation"],
         "Offsite Ads'te Etsy, dükkânın ilanlarını Etsy dışındaki sitelerde (arama motorları, sosyal medya) kendi bütçesiyle tanıtır; ücret yalnız reklamdan gelen satışta alınır (30 gün içinde). Herhangi bir ardışık 365 günde hiç 10.000 $ satışa ulaşmamış dükkân %15 öder ve çıkabilir; eşiğe bir kez ulaşan dükkânda ücret %12'dir ve katılım dükkânın ömrü boyunca zorunludur. Sipariş başına ücret en çok 100 $'dır.")
    st = FI["mk_etsy_offsite"]["options"][0]["value"]
    sub(["o", "mk_etsy_offsite", st, "ruleDetail"], "(10.000 $ ve üstünde %12,", "(10.000 $ eşiğine ulaşmış dükkânda %12,")
    set_(["o", "mk_etsy_offsite", "out", "label"], "Offsite Ads'ten çıkılacak (10.000 $ eşiğine hiç ulaşılmadıysa)")
    set_(["o", "mk_etsy_offsite", "out", "explanation"],
         "Herhangi bir ardışık 365 günde hiç 10.000 $ satışa ulaşmamış dükkân Shop Manager › Ayarlar › Offsite Ads'ten çıkabilir; eşiğe bir kez ulaşılınca katılım ömür boyu zorunlu olur.")
    set_(["o", "mk_etsy_offsite", "out", "scenario"], "Marjı düşük ve 10.000 $ eşiğine hiç ulaşmamış dükkânlar.")
    set_(["o", "mk_etsy_offsite", "out", "ruleDetail"],
         "Offsite Ads'ten çıkılır; ardışık 365 günlük satış her ay izlenir, 10.000 $ eşiğine ulaşılınca katılım ömür boyu zorunlu olacağı için %12 ücret fiyatlara katılır.")
    # 59 — Etsy Ads stratejileri
    sub(["f", "mk_etsy_ads", "explanation"],
        "Strateji seçimi günlük bütçe 25 $ ve üstündeyken yapılabilir; daha düşük bütçede bütün ilanlar “Verimli harcama” ile yayınlanır.",
        "Etsy'nin dükkâna tanıdığı en yüksek günlük bütçe sınırı 25 $ ve üstündeyse her ilana ayrı strateji atanabilir; sınır 25 $'ın altındaysa bütün ilanlar “Verimli harcama” stratejisindedir.")
    sub(["f", "mk_etsy_ads", "example"], "satışlar oturunca bütçeyi 25 $'a çıkarıp",
        "Etsy'nin tanıdığı en yüksek günlük bütçe sınırı 25 $'a ulaşınca")
    set_(["o", "mk_etsy_ads", "efficient", "explanation"],
         "Bütçeyi satış getirme olasılığı yüksek tıklamalara yönlendirir; en yüksek günlük bütçe sınırı 25 $'ın altındaki dükkânlarda bütün ilanlar bu stratejidedir.")
    for v, ad, iz in (("visibility", "Daha fazla görünürlük", "tıklama maliyeti artışı"), ("low_cpc", "Daha düşük tıklama maliyeti", "dönüşüm oranı")):
        hd = "Daha çok gösterim ve tıklama hedefler" if v == "visibility" else "Tıklama başına maliyeti düşük tutmayı hedefler"
        set_(["o", "mk_etsy_ads", v, "explanation"],
             "%s; dükkânın en yüksek günlük bütçe sınırı 25 $ ve üstündeyse seçilebilir." % hd)
        set_(["o", "mk_etsy_ads", v, "ruleDetail"],
             "Etsy Ads “%s” stratejisiyle yayınlanır (dükkânın en yüksek günlük bütçe sınırı 25 $ ve üstündeyken); %s haftalık izlenir." % (ad, iz))
    # 60 + 62 — eBay ödeme hesabı
    set_(["o", "mk_eb_setup", "payoneer", "label"], "Ödeme hesabı (ör. Payoneer)")
    set_(["o", "mk_eb_setup", "payoneer", "explanation"],
         "eBay ödemelerinin hangi hesaba aktarılacağı eBay satıcı kaydında gösterilen seçeneklerden kontrol edilir; eBay Export rehberine göre ödemeler Payoneer'e aktarılacaksa eBay ve Payoneer hesaplarının türü (bireysel / işletme) aynı olmalıdır.")
    set_(["o", "mk_eb_setup", "payoneer", "example"],
         "eBay işletme hesabı, kayıtta gösterilen ödeme hesabına (ör. Payoneer işletme hesabı) bağlanır.")
    set_(["o", "mk_eb_setup", "payoneer", "ruleDetail"],
         "eBay ödemeleri için kayıtta gösterilen ödeme hesabı açılır ve eBay satıcı hesabına bağlanır; ödemeler Payoneer'e aktarılacaksa Payoneer hesabının türü eBay hesabınınkiyle (bireysel / işletme) aynıdır; bağlantı onaylanmadan ürün listelenmez; döviz dönüşüm ve uluslararası satış ücretleri fiyat hesabına girer.")
    set_(["g", "mk_mp_ebay", "resources", 0],
         R("eBay Export — Payoneer hesabı", "https://export.ebay.com/en/first-steps/how-to-create-seller-account/payoneer-account/",
           "Ödemeler Payoneer'e aktarılacaksa hesabın bağlanması ve hesap türlerinin eşleşmesi."))
    set_(["g", "mk_mp_ebay", "resources", 1],
         R("Payoneer — eBay ödemeleri", "https://www.payoneer.com/get-paid-by-ebay/",
           "Payoneer'in eBay ödemeleri tanıtım sayfası; koşullar Payoneer hesabında kontrol edilir."))
    # 74 — taşıt ekspertizi
    sub(["o", "mk_listing_law", "vehicle", "ruleDetail"],
        "satıştan önceki on gün içinde ekspertiz raporu alınır — model yılına göre sekiz yaşın ya da 160.000 km'nin üzerindeki taşıtlar hariç (m. 16)",
        "araç sınıfı M1, M1G, N1 ve N1G olan taşıtlarda satıştan önceki on gün içinde TSE hizmet yeterlilik belgeli işletmeden ekspertiz raporu alınır — model yılına göre sekiz yaşın ya da 160.000 km'nin üzerindeki taşıtlar ve TSE belgeli ekspertiz işletmesi olmayan illerdeki işletmeler hariç (m. 16)")
    # 76 — mesleki yeterlilik
    set_(["o", "mk_arabam", "myb", "explanation"],
         "Motorlu Kara Taşıtlarının Ticareti Hakkında Yönetmelik m. 10'a göre alım satım sorumlusu Seviye 5, alım satım danışmanı Seviye 4 mesleki yeterlilik belgesine sahip olmalıdır (ilgili alan mezunları hariç); arabam.com Kokpit'teki Mesleki Yeterlilik Belgesi alanından bilgi ve başvuru imkânı sunar. Kapsam hukuk birimiyle teyit edilir.")
    set_(["o", "mk_arabam", "myb", "ruleDetail"],
         "Alım satım sorumlusunun Seviye 5, alım satım danışmanlarının Seviye 4 mesleki yeterlilik belgesi (ilgili alan mezunları hariç) listelenir ve belge süreleri izlenir; kapsam hukuk birimiyle teyit edilir.")
    # 79 — sahibinden.com öne çıkarma, ortak ücretli görünürlük kuralları
    sub(["f", "mk_sahibinden", "explanation"], "Doping'in", "ilan öne çıkarmanın")
    sub(["f", "mk_sahibinden", "explanation"], "paket, Doping ve reklam ürünlerinin", "paket, ilan öne çıkarma (ör. Doping) ve reklam ürünlerinin")
    sub(["f", "mk_sahibinden", "example"], "yeni gelen araçlara bir hafta Doping alır", "yeni gelen araçları bir hafta öne çıkarır")
    set_(["o", "mk_sahibinden", "doping", "label"], "İlan öne çıkarma (ör. Doping)")
    set_(["o", "mk_sahibinden", "doping", "explanation"],
         "Seçilmiş ilanlar sahibinden.com'un ilan öne çıkarma ürünleriyle (ör. Doping) öne çıkarılır; ürün adları, süreler ve fiyatlar kurumsal panelden kontrol edilir.")
    set_(["o", "mk_sahibinden", "doping", "example"], "Yeni gelen beş araç bir hafta öne çıkarılır.")
    set_(["o", "mk_sahibinden", "doping", "ruleDetail"],
         "İlan öne çıkarma yalnız seçilmiş ilanlarda ve belirli süreyle kullanılır; ürün, süre ve fiyat kurumsal panelden kontrol edilir, öne çıkarma öncesi ve sonrası görüntülenme, mesaj ve arama sayısı karşılaştırılır.")
    sub(["f", "mk_cls_ads", "explanation"], "İlan portallarında (sahibinden.com, Hepsiemlak, Emlakjet, arabam.com …) ücretli", "İlan portallarında ücretli")
    sub(["f", "mk_cls_ads", "explanation"], "(Doping, Turbo, Vitrin, kurumsal paketler, marka reklamları, letgo Vitamin)",
        "(öne çıkarma ve vitrin ürünleri, kurumsal paketler, marka reklamları)")
    # 81–87 — Hepsiemlak
    s = get(["f", "mk_hepsiemlak", "explanation"])
    a, b = "Hepsiemlak'ın Üyelik Sözleşmesi'ne", "herkese açık sayfalarda yazmıyor."
    assert s.count(a) == 1 and s.count(b) == 1 and s.index(a) < s.index(b)
    set_(["f", "mk_hepsiemlak", "explanation"], s[:s.index(a)] +
         "Hepsiemlak'ın resmî sayfaları otomatik erişime kapalı olduğu için (%s) kurumsal üyelik türleri, paketler, öne çıkarma ürünleri (Turbo, vitrin seçenekleri, etiketler), ödeme yöntemleri ve fiyatlar burada doğrulanmış olarak verilmez; imzalanan üyelik sözleşmesinden, panelden ya da satış temsilcisinden kontrol edilir." % ACC
         + s[s.index(b) + len(b):])
    sub(["f", "mk_hepsiemlak", "example"], "bir hafta Kategori Vitrin ile öne çıkarır", "bir hafta vitrin ürünüyle öne çıkarır")
    set_(["o", "mk_hepsiemlak", "boost", "explanation"],
         "Seçilmiş ilanlar Hepsiemlak'ın ilan öne çıkarma ürünleriyle (Turbo ve vitrin seçenekleri, etiketler) daha görünür yapılır; ürünlerin güncel listesi, süreleri ve fiyatları panelden ya da satış temsilcisinden kontrol edilir.")
    set_(["o", "mk_hepsiemlak", "boost", "example"],
         "Yeni portföydeki üç daire bir hafta öne çıkarılır; fiyatı gerçekten düşen ilana uygun etiket eklenir.")
    set_(["o", "mk_hepsiemlak", "boost", "ruleDetail"],
         "Öne çıkarma ürünleri (Turbo ve vitrin seçenekleri) yalnız seçilmiş ilanlarda ve belirli süreyle kullanılır; ilana eklenen etiketler (ör. acil, fırsat, fiyatı düşen) yalnız gerçeğe uygunsa eklenir (fiyatı düşmeyen ilana fiyatı düştü etiketi konmaz); ürün, süre ve ücret panelden kontrol edilir; öncesi ve sonrası görüntülenme, mesaj ve arama sayısı karşılaştırılır.")
    set_(["o", "mk_hepsiemlak", "office", "explanation"],
         "İlanlar kişisel hesap yerine emlak ofisi adına kurumsal üyelikle verilir; başvuru Hepsiemlak'ın kurumsal üyelik sayfasından yapılır. Üyelik türleri, paket ve ödeme yöntemleri imzalanan üyelik sözleşmesinden kontrol edilir. Portal, ofis üyeliğinden önce yetki belgesini Ticaret Bakanlığı sisteminden kontrol eder.")
    sub(["o", "mk_hepsiemlak", "office", "ruleDetail"],
        "paket, ilan hakkı ve Kontör bakiyesi panelden izlenir; ödemeler vadesinde yapılır (Üyelik Sözleşmesi'ne göre tahsil edilemeyen ücrette üyelik dondurulabilir ya da iptal edilebilir)",
        "paket, ilan hakkı ve bakiye panelden izlenir; ödemeler vadesinde yapılır (ödenmeyen ücrette uygulanacak yaptırımlar imzalanan üyelik sözleşmesinden kontrol edilir)")
    set_(["o", "mk_hepsiemlak", "media", "explanation"],
         "Hepsiemlak'ın ilan fotoğraf ve videolarını ne kadar süre sakladığı üyelik sözleşmesinden kontrol edilir; portal arşivi yedek sayılmaz, özgün dosyalar ofiste saklanır.")
    set_(["o", "mk_hepsiemlak", "agents", "explanation"],
         "Danışmanların Hepsiemlak'ta ofis profiline bağlı nasıl gösterildiği ve danışman ekleme adımları panelden kontrol edilir; ilanlar ilgili danışmanla eşleştirilir.")
    set_(["o", "mk_hepsiemlak", "ai_summary", "explanation"],
         "Hepsiemlak ilan bilgilerinden yapay zekâyla özet üretir (HepsiAI); özelliğin güncel adı ve işleyişi sitede ve uygulamada kontrol edilir. Özet ilandaki bilgilerden çıkarıldığı için ilan alanları ve açıklama çelişkisiz tutulur.")
    sub(["o", "mk_hepsiemlak", "ai_summary", "ruleDetail"], "ilan yayımlandıktan sonra HepsiAI İlan Özeti açılıp kontrol edilir",
        "ilan yayımlandıktan sonra portalın yapay zekâ özeti (varsa) açılıp kontrol edilir")
    set_(["o", "mk_hepsiemlak", "valuation", "explanation"],
         "Hepsiemlak Konut Değerleme sonucu tahmini değerdir; resmî değerleme raporu yerine geçmez (aracın yöntemi ve açıklaması sitede kontrol edilir).")
    set_(["o", "mk_hepsiemlak", "brand_ads", "explanation"],
         "Hepsiemlak'ta ilan ürünlerinden ayrı marka reklamı seçenekleri ve kategorileri reklam ekibinden yazılı olarak alınır.")
    # 89–96 — arabam.com
    sub(["o", "mk_arabam", "corporate", "explanation"],
        "Standart, Gold ve Platinum paketlerinden biri seçilir (paketlere göre ilan adedi ve ücretsiz hizmetler değişir)",
        "kurumsal paket seçilir; paket adları, ilan adedi ve pakete dahil hizmetler kurumsal başvuru sayfasından ya da Kokpit'ten kontrol edilir")
    sub(["o", "mk_arabam", "corporate", "example"], "doğrulanınca Gold paketi alır", "doğrulanınca uygun paketi seçer")
    sub(["o", "mk_arabam", "listing_quality", "explanation"],
        "kurumsal üyelere ücretsiz Arabam Kaç Para Premium piyasa fiyatı sorgusu sunulur",
        "kurumsal üyeler Arabam Kaç Para Premium sorgusuyla piyasa fiyat aralığını görebilir (sorgu hakkı ve koşulları pakete göre Kokpit'ten kontrol edilir)")
    set_(["o", "mk_arabam", "turbo", "explanation"],
         "Turbo ürünleri: Tarih Güncelleme (her ilan için en çok 2 hak), Öncelikli Listeleme (1 hafta), Ana Sayfa Vitrin (1 hafta; dik açıyla çekilmiş fotoğraflı ilan alınmaz), Kalın Yazı Renkli Çerçeve ve Acil. Turbolar Kokpit › Turbolar'dan satın alınır; Tarih Güncelleme'nin ücreti Kokpit'ten kontrol edilir.")
    sub(["o", "mk_arabam", "turbo", "ruleDetail"], "her ilanın 2 ücretsiz Tarih Güncelleme hakkı kullanılır",
        "her ilanın en çok 2 Tarih Güncelleme hakkı (ücreti Kokpit'ten kontrol edilir) plana göre kullanılır")
    set_(["o", "mk_arabam", "services", "explanation"],
         "Kurumsal üyeler Kokpit'teki hasar sorgulama ve ekspertiz bölümlerini kullanabilir; sorgu ücreti, bakiye ve pakete dahil ekspertiz hakları Kokpit'ten kontrol edilir.")
    # 98–105 — Emlakjet
    set_(["o", "mk_emlakjet", "package", "explanation"],
         "Emlakjet'te danışmanlar için Flex, Pro ve Premium; ofisler için Flex Ofis ve Premium Ofis paketleri var. Flex ve Flex Ofis'te aylık paket ücretine ek çağrı başına ücret, Pro ve Premium'da sabit aylık ücretle sınırsız çağrı vardır; Premium Ofis'in fiyatlandırması ofise özeldir. Aktif ilan hakkı Flex ve Pro'da danışman başına 30, Premium'da 40, ofis paketlerinde 40 + danışman başına 10'dur. Paket fiyatı, yükseltme ve iptal koşulları Emlakjet satış ekibinden ya da sözleşmeden yazılı alınır; yetki belgesi kaydı olmadan ilan girilemez.")
    set_(["o", "mk_emlakjet", "package", "ruleDetail"],
         "Paket portföy büyüklüğüne ve çağrı hacmine göre seçilir (Flex ve Flex Ofis'te çağrı başına ek ücret / Pro ve Premium'da sabit aylık ücret); aktif ilan hakkı ve ek ilan / rapor ihtiyacı ayda bir kontrol edilir; paket yükseltme ve iptal koşulları satış ekibinden ya da sözleşmeden yazılı alınır.")
    sub(["f", "mk_emlakjet", "explanation"], "paket fiyatları başvurudan sonra paylaşılır, içerikler değişebilir",
        "paket fiyatları ve koşulları satış ekibinden ya da sözleşmeden yazılı alınır, içerikler değişebilir")
    set_(["o", "mk_emlakjet", "showcase", "explanation"],
         "Ana Sayfa Vitrini (Satılık Konut ve Arsa kategorilerinde) ve Listeleme Vitrini (üst sıralar); her vitrin hakkının süresi 1 haftadır. Diğer vitrin seçenekleri ve rozetler Yönetim Paneli › Paketler'den kontrol edilir.")
    # 114 — letgo
    set_(["f", "mk_lg_setup", "explanation"],
         "letgo'da ilan veren hesabın ve profilin nasıl kurulacağını belirler. letgo işletmeler için Plus üyeliği sunar (App Store sürüm notu, %s); üyeliğin koşulları ve ücretli seçenekler uygulamadan kontrol edilir." % ACC)
    set_(["o", "mk_lg_setup", "business", "explanation"],
         "letgo'da işletme olarak ilan verme koşulları, işletmeler için Plus üyeliği ve ücretli seçenekler.")
    # Portal kararlarının "ne zaman" metinleri (2026-12-16'dan beri portal seçimine bağlı)
    for f, n, t in (("mk_sahibinden", "sahibinden.com", "ilan"), ("mk_hepsiemlak", "Hepsiemlak", "ilan"),
                    ("mk_emlakjet", "Emlakjet", "ilan"), ("mk_arabam", "arabam.com", "ilan"), ("mk_armut", "Armut", "hizmet")):
        set_(["f", f, "scenario"],
             "Pazaryeri Mağazalarım'da %s aktif ya da planlanan %s portalı olarak seçildiyse açılır." % (n, t))
    # Kaynaklar
    r = G["mk_sales_portals"]["resources"]
    k7 = r.index(next(x for x in r if x["url"] == "https://www.hepsiemlak.com/uyelik-sozlesmesi"))
    k8 = r.index(next(x for x in r if x["url"] == "https://www.hepsiemlak.com/kullanim-kosullari"))
    set_(["g", "mk_sales_portals", "resources", k7], dict(r[k7], note="Kurumsal üyelik, paketler, ödeme ve görsel saklama koşulları için birincil kaynak; site otomatik erişime kapalı olduğu için içerik %s'da doğrulanamadı, tarayıcıda açılır." % ACC))
    set_(["g", "mk_sales_portals", "resources", k8], dict(r[k8], note="Hepsiemlak kullanım koşulları; site otomatik erişime kapalı olduğu için içerik %s'da doğrulanamadı." % ACC))
    for s, add in ADD.items():
        old = G[s]["resources"]
        new = [x for x in old if not (s == "mk_sales_portals" and "dolap-help" in x["url"])]
        have = {x["url"].rstrip("/") for x in new}
        for x in add:
            if x["url"].rstrip("/") not in have:
                new.append(x)
                have.add(x["url"].rstrip("/"))
        set_(["g", s, "resources"], new)

    D[KIT] = {"v": log}
    js = json.dumps(D, ensure_ascii=False)
    assert "</script" not in js.lower() and "<!--" not in js
    open(path, "w", encoding="utf-8").write(h[:i] + js + h[j:])
    print("uygulandı:", len(log), "değişiklik")


main()
