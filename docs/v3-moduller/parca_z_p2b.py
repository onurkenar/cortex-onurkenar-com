# -*- coding: utf-8 -*-
"""P2 maddeleri — 2. parti (2026-12-01, Cortex Geliştirme Talimatı §3: B15, B18, B21, B22, B28; B14 parca_is_0.py'de, B22'nin yeni schema
türleri docs/schema/kaynak.py'de). Davranış v26-p1.js'nin dördüncü bloğunda.
Dokümandan farklar:
- B15: sender_domain metin kalır; boşsa E-posta Gönderim Akışları'nın ilk satırından doldurulur (v26-p1.js, ocSync).
- B18: portal_location seçenekleri genel (hesap paneli / ilan veren veya kurum paneli / ayrı portal) — panel listesi projeye göre değişir.
- B21: landing_pages'te dört dil için ayrı slug sütunu (tr, en, ru, ar).
- B22: schema_page_map'te sayfa türü metin (G4 sayfa türü listesi henüz yok); schema türü seçenekleri docs/schema/schema.json'dan.
- B28: consultant_page_retention_months için "ay" birimi v3_ekle'ye eklendi."""
import json, os


def o(v, l, ex, sc, eg, rd=None, exclusive=False):
    x = {'value': v, 'label': l, 'explanation': ex, 'scenario': sc, 'example': eg}
    if rd:
        x['ruleDetail'] = rd
    if exclusive:
        x['exclusive'] = True
    return x


HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = [t['value'] for t in json.load(open(os.path.join(HERE, '..', 'schema', 'schema.json'), encoding='utf-8'))['types']]
A_SWE = 'poz:bilgi-teknolojileri:15.05/kurumsal-yazilim-gelistirme/kidemli-yazilim-muhendisi'
A_DEVOPS = 'poz:bilgi-teknolojileri:15.05/devops-sre-ve-yayin-yonetimi/kidemli-devops-muhendisi'
A_SEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru'
A_TSEO = 'poz:pazarlama:digital_demand_generation/seo-ve-geo-muduru/teknik-seo-uzmani'
A_KVKK = 'poz:uyum-risk:06.06/veri-koruma-uyum-programi/kvkk-uyum-uzmani'
A_APPSEC = 'poz:siber-guvenlik:16.06/guvenli-yazilim-gelistirme-yasam-dongusu/kidemli-uygulama-guvenligi-uzmani'
SEL = lambda L: [{'value': v, 'label': l} for v, l in L]
MULTI = [{'field': 'panel_tenancy', 'in': ['multi_org', 'multi_tenant']}]
MAILING = [{'field': 'modules_extra', 'in': ['mailing']}]
SUBS = [{'field': 'tenant_subdomain_types', 'in': ['company_store', 'consultant_page']}]

FIELDS_INTO = [
    # ---------------- B15 ----------------
    {'id': 'mail_streams', 'section': 'mail', 'after': 'sender_domain', 'type': 'records', 'label': 'E-posta Gönderim Akışları', 'en': 'Mail Streams',
     'explanation': "İşlemsel, platform pazarlama ve kurum (şirket) pazarlama e-postalarının ayrı alt alan adlarından, ayrı gönderen adresleri ve sağlayıcılarla gönderilmesi. Bir akışın itibarı diğerini etkilemez. Alt alan adları Ayrılmış Adlar'a kendiliğinden eklenir.",
     'scenario': "Hem işlemsel hem pazarlama e-postası gönderiliyorsa.", 'example': "İşlemsel — bildirim.ornek.com — Amazon SES; Platform pazarlama — bulten.ornek.com — EuroMsg.",
     'rule': "E-posta gönderim akışları: {rows}. Her akış kendi alt alan adında SPF, DKIM ve DMARC ile doğrulanır; pazarlama itibarı işlemsel akışı etkilemez.",
     'agents': [A_DEVOPS, A_SWE],
     'columns': [
         {'id': 'stream', 'label': 'Akış', 'type': 'select', 'options': SEL([('transactional', 'İşlemsel'), ('platform_marketing', 'Platform pazarlama'), ('tenant_marketing', 'Kurum pazarlama')])},
         {'id': 'subdomain', 'label': 'Alt alan adı', 'type': 'text', 'placeholder': 'ör. bildirim.ornek.com'},
         {'id': 'from', 'label': 'Gönderen adres', 'type': 'text', 'placeholder': 'ör. bildirim@bildirim.ornek.com'},
         {'id': 'display_name', 'label': 'Görünen ad', 'type': 'text', 'placeholder': 'ör. Marka Adı'},
         {'id': 'provider', 'label': 'Sağlayıcı', 'type': 'select', 'options': SEL([(v, v) for v in ['Resend', 'Postmark', 'SendGrid', 'Mailgun', 'Amazon SES', 'EuroMsg', 'SMTP', 'Other']])},
         {'id': 'reply_to', 'label': 'Yanıt adresi (Reply-To)', 'type': 'text', 'placeholder': 'ör. destek@ornek.com'},
     ], 'addLabel': 'Akış ekle'},
    {'id': 'dmarc_rollout', 'section': 'mail', 'after': 'mail_streams', 'type': 'select', 'label': 'DMARC Geçişi', 'en': 'DMARC Rollout',
     'explanation': "DMARC politikasının nasıl sıkılaştırılacağını belirler.", 'scenario': "Alan adından e-posta gönderiliyorsa.",
     'example': "Kademeli: önce p=none ile raporlar izleniyor, sonra quarantine, en son reject.",
     'rule': "DMARC: {label}.", 'agents': [A_DEVOPS, A_APPSEC],
     'options': [
         o('none_only', 'Yalnız izleme (p=none)', "Raporlar toplanır, e-posta engellenmez.", "İlk kurulum.", "Raporlar haftalık inceleniyor.",
           "DMARC p=none ile raporlar toplanır; sıkılaştırma tarihi ayrıca planlanır."),
         o('none_to_quarantine_to_reject', 'Kademeli: none → quarantine → reject', "Raporlar temizlenince adım adım sıkılaştırılır.", "Önerilen.", "6 hafta sonra quarantine, 12 hafta sonra reject.",
           "DMARC önce p=none, raporlarda yetkisiz gönderim kalmayınca p=quarantine, sonra p=reject yapılır; her adım rapor incelemesiyle."),
         o('reject_now', 'Hemen reject', "Doğrudan en sıkı politika.", "Yeni alan adı, başka gönderici yoksa.", "Alan adı ilk günden p=reject.",
           "DMARC doğrudan p=reject ile yayımlanır; bütün meşru göndericiler önceden SPF / DKIM ile doğrulanır."),
     ]},
    {'id': 'tenant_sender_mode', 'section': 'mail', 'after': 'dmarc_rollout', 'type': 'select', 'label': 'Kurumların Gönderici Alan Adı', 'en': 'Tenant Sender Mode',
     'explanation': "Kurumların (şirketlerin) kendi aboneliklerine gönderdiği e-postaların hangi alan adından çıkacağını belirler.",
     'scenario': "E-posta Aboneliği modülünde kurumlar kendi listelerine gönderim yapıyorsa.", 'example': "Kendi alan adı zorunlu: ABC Emlak, abcemlak.com'u doğrulamadan gönderim yapamıyor.",
     'rule': "Kurum gönderimleri: {label}.", 'agents': [A_DEVOPS], 'showIf': MAILING,
     'options': [
         o('own_domain_required', 'Kurumun kendi alan adı zorunlu', "Kurum alan adını doğrulamadan gönderemez.", "İtibar riski yüksekse.", "Gönderim düğmesi alan adı doğrulanınca açılıyor.",
           "Kurumlar yalnız SPF / DKIM ile doğrulanmış kendi alan adlarından gönderir."),
         o('own_domain_with_shared_fallback', 'Kendi alan adı, yoksa ortak alan adı', "Doğrulanmamış kurum ortak gönderim alan adını kullanır.", "Küçük kurumlar da gönderebilsin isteniyorsa.", "Alan adı yoksa kurum adına ortak alan adından.",
           "Kurum kendi alan adını doğruladıysa ondan, doğrulamadıysa platformun ortak kurum pazarlama alt alan adından gönderir; ortak alan adında kota ve itibar denetimi daha sıkıdır."),
         o('shared_only', 'Yalnız ortak alan adı', "Bütün kurumlar platformun ortak alt alan adından.", "Basit kurulum.", "Hepsi kurum.ornek.com'dan.",
           "Kurum gönderimleri platformun kurum pazarlama alt alan adından yapılır; görünen ad kurumun adıdır."),
     ]},
    {'id': 'tenant_sending_controls', 'section': 'mail', 'after': 'tenant_sender_mode', 'type': 'multiselect', 'label': 'Kurum Gönderim Denetimleri', 'en': 'Tenant Sending Controls',
     'explanation': "Bir kurumun gönderimlerinin diğer kurumların ve platformun itibarını bozmaması için denetimler.", 'scenario': "Kurumlar gönderim yapıyorsa.",
     'example': "Kurum başına günlük kota; şikâyet oranı eşiği aşılınca gönderim duruyor.",
     'rule': "Kurum gönderim denetimleri: {labels}.", 'agents': [A_DEVOPS, A_KVKK], 'showIf': MAILING,
     'options': [
         o('per_tenant_quota', 'Kurum başına kota', "Günlük / aylık gönderim sınırı.", "Her zaman.", "Günde 5.000 e-posta.", None),
         o('per_tenant_reputation', 'Kurum başına itibar izleme', "Hemen çıkma ve şikâyet oranı kurum bazında izlenir.", "Her zaman.", "ABC Emlak'ın şikâyet oranı panelde.", None),
         o('two_layer_suppression', 'İki katmanlı engelleme listesi', "Platform geneli ve kurum bazında ayrı engelleme listeleri.", "Her zaman.", "Platformda şikâyet eden adres hiçbir kurumdan e-posta almıyor.",
           "Platform genelindeki engelleme listesi (hemen çıkma, şikâyet) bütün kurumlara uygulanır; kurumun kendi listesi ayrıca uygulanır."),
         o('pause_on_threshold', 'Eşikte gönderimi durdurma', "Şikâyet / hemen çıkma eşiği aşılınca kurumun gönderimi otomatik durur.", "Her zaman.", "Şikâyet %0,1'i geçince gönderim durdu.", None),
     ]},
    # ---------------- B18 ----------------
    {'id': 'portal_location', 'section': 'panels', 'after': 'panel_url_strategy', 'type': 'select', 'label': 'Müşteri Portalının Yeri', 'en': 'Portal Location',
     'explanation': "Destek talebi, anket ya da hizmetlerde “portal” seçildiğinde bu portalın ayrı bir panel mi, var olan panellerin içinde bir bölüm mü olacağını belirler.",
     'scenario': "Destek, anket ya da self servis kararlarında portal seçiliyse.", 'example': "Hesap paneli içinde: “Destek” menüsü üyenin hesap panelinde.",
     'rule': "Müşteri portalı {label}.", 'agents': [A_SWE],
     'showIfAny': [[{'field': 'tk_channels', 'in': ['portal']}], [{'field': 'tk_selfservice', 'in': ['portal']}], [{'field': 'sv_channels', 'in': ['portal']}]],
     'options': [
         o('inside_account', 'üyenin hesap paneli içinde bir bölümdür', "Ayrı panel yok; hesap panelinde Destek bölümü.", "Önerilen başlangıç.", "Hesabım › Destek.", None),
         o('inside_tenant_panel', 'ilan veren / kurum paneli içinde bir bölümdür', "Kurum kullanıcıları için kurum panelinde.", "Müşteriler kurumsa.", "Kurum Paneli › Destek.", None),
         o('separate_portal_panel', 'ayrı bir portal panelidir', "Ayrı adreste ayrı panel (Panel & Portal envanterinde tanımlı).", "Portal kapsamlıysa.", "destek.ornek.com.", None),
     ]},
    # ---------------- B28 ----------------
    {'id': 'tenant_subdomain_types', 'section': 'panels', 'after': 'portal_location', 'type': 'multiselect', 'label': 'Kurumlara Alt Alan Adı', 'en': 'Tenant Subdomain Types',
     'explanation': "Kurumlara ya da danışmanlara kendi alt alan adında sayfa verilip verilmeyeceğini belirler.", 'scenario': "Çok kurumlu / çok kiracılı panellerde.",
     'example': "Şirket mağazası: abcemlak.ornek.com.", 'rule': "Alt alan adı verilen sayfalar: {labels}.", 'agents': [A_SWE, A_SEO], 'showIf': MULTI,
     'options': [o('company_store', 'Şirket mağazası', "Şirketin ilanlarını gösteren mağaza sayfası.", "Kurumsal ilan verenler varsa.", "abcemlak.ornek.com.", None),
                 o('consultant_page', 'Danışman sayfası', "Doğrulanmış gayrimenkul danışmanının kişisel sayfası (bağımsız ya da bir şirkete bağlı).", "Doğrulanmış danışmanlar varsa.", "ahmet-yilmaz.ornek.com.", None)]},
    {'id': 'tenant_subdomain_namespace', 'section': 'panels', 'after': 'tenant_subdomain_types', 'type': 'select', 'label': 'Alt Alan Adı Ad Alanı', 'en': 'Subdomain Namespace',
     'explanation': "Şirket ve danışman alt alan adlarının aynı ad havuzunu mu paylaşacağını belirler.", 'scenario': "Alt alan adı verilen sayfalar seçiliyse.",
     'example': "Ortak: “abc” adını bir şirket aldıysa danışman alamaz.", 'rule': "Alt alan adı ad alanı: {label}.", 'agents': [A_SWE], 'showIf': SUBS,
     'options': [o('shared', 'ortak (bir ad yalnız bir kez)', "Şirket ve danışman aynı ad havuzu.", "Karışıklığı önlemek için.", "abc şirkette, danışman başka ad seçiyor.",
                   "Şirket ve danışman alt alan adları ortak ad havuzundadır; bir ad yalnız bir kez verilir ve Ayrılmış Adlar'daki adlar verilmez."),
                 o('separate', 'ayrı (danışmanlar ayrı ön ekte)', "Danışmanlar ayrı bir yapıda (ör. danisman.ornek.com/ad).", "Çakışma riski azaltılmak isteniyorsa.", "Danışman sayfası yol altında.",
                   "Şirket ve danışman adları ayrı ad alanlarındadır; Ayrılmış Adlar'daki adlar ikisinde de verilmez.")]},
    {'id': 'subdomain_rename_redirect', 'section': 'panels', 'after': 'tenant_subdomain_namespace', 'type': 'boolean', 'label': 'Alt Alan Adı Değişince Yönlendirme', 'en': 'Subdomain Rename Redirect',
     'explanation': "Kurum alt alan adını değiştirince eski adın yeni ada kalıcı yönlendirilmesi.", 'scenario': "Alt alan adı verilen sayfalar seçiliyse.",
     'example': "abcemlak → abc-emlak değişti; eski adres 301 ile yeniye gidiyor.",
     'rule': "Alt alan adı değişince eski adın yeni ada kalıcı (301) yönlendirilmesi {booltext}.", 'agents': [A_TSEO], 'showIf': SUBS,
     'yes': {'scenario': "Arama trafiği korunmak isteniyorsa.", 'example': "Eski ad belirli süre başka kuruma verilmiyor."},
     'no': {'scenario': "Alt alan adları nadiren değişiyorsa.", 'example': "Eski ad 404 veriyor."}},
    {'id': 'custom_domain', 'section': 'panels', 'after': 'subdomain_rename_redirect', 'type': 'select', 'label': 'Kurumların Kendi Alan Adı', 'en': 'Custom Domain',
     'explanation': "Kurumların sayfalarına kendi alan adlarını bağlayıp bağlayamayacağını belirler (white-label).", 'scenario': "Çok kurumlu / çok kiracılı panellerde.",
     'example': "Ücretli pakette: abcemlak.com platformdaki mağaza sayfasını gösteriyor.", 'rule': "Kurumların kendi alan adı: {label}.", 'agents': [A_DEVOPS, A_SEO], 'showIf': MULTI,
     'options': [o('none', 'bağlanamaz', "Yalnız platform alt alan adı.", "İlk sürüm.", "—", None),
                 o('paid_tier', 'ücretli pakette bağlanabilir', "Kendi alan adı ücretli pakette.", "White-label gelir modeli.", "Premium pakette alan adı bağlama.",
                   "Kurumlar ücretli pakette kendi alan adlarını bağlar; alan adı sahipliği DNS kaydıyla doğrulanır ve TLS sertifikası otomatik verilir."),
                 o('all', 'bütün kurumlar bağlayabilir', "Her kurum kendi alan adını bağlar.", "White-label temel özellikse.", "Her kurum alan adı ekleyebiliyor.",
                   "Kurumlar kendi alan adlarını bağlar; alan adı sahipliği DNS kaydıyla doğrulanır ve TLS sertifikası otomatik verilir.")]},
    {'id': 'custom_domain_provider', 'section': 'panels', 'after': 'custom_domain', 'type': 'select', 'label': 'Kurum Alan Adı Altyapısı', 'en': 'Custom Domain Provider',
     'explanation': "Kurum alan adlarının ve sertifikalarının hangi altyapıyla yönetileceği.", 'scenario': "Kurumlar kendi alan adını bağlayabiliyorsa.",
     'example': "Cloudflare for SaaS: kurum CNAME kaydı ekliyor, sertifika otomatik.", 'rule': "Kurum alan adları {label} ile yönetilir.", 'agents': [A_DEVOPS],
     'showIf': [{'field': 'custom_domain', 'in': ['paid_tier', 'all']}],
     'options': [o('cloudflare_for_saas', 'Cloudflare for SaaS', "Özel ana bilgisayar adları ve otomatik sertifika.", "Altyapı Cloudflare'deyse.", "Kurum CNAME ekledi, sertifika verildi.", None),
                 o('vercel_domains', 'Vercel alan adları', "Vercel projesine alan adı ekleme API'si.", "Altyapı Vercel'deyse.", "Alan adı API ile eklendi.", None),
                 o('manual', 'Elle', "Alan adı ve sertifika elle eklenir.", "Az sayıda kurum.", "Destek ekibi alan adını ekliyor.", None)]},
    {'id': 'powered_by_footer', 'section': 'panels', 'after': 'custom_domain_provider', 'type': 'select', 'label': 'Kurum Sayfasında Platform İbaresi', 'en': 'Powered-By Footer',
     'explanation': "Kurum sayfalarında “… ile oluşturuldu” platform ibaresinin kaldırılıp kaldırılamayacağını belirler.", 'scenario': "Kurumlara alt alan adı ya da kendi alan adı veriliyorsa.",
     'example': "Küçültülebilir: ibare alt bilgide küçük yazıyla.", 'rule': "Kurum sayfalarında platform ibaresi {label}.", 'agents': [A_SWE], 'showIf': MULTI,
     'options': [o('required', 'zorunludur', "İbare her zaman görünür.", "Platform markası öne çıkarılacaksa.", "Alt bilgide “Platform Adı ile oluşturuldu”.", None),
                 o('reducible', 'küçültülebilir', "İbare küçük görünür, kaldırılamaz.", "Ara yol.", "Alt bilgide küçük logo.", None),
                 o('removable', 'kaldırılabilir', "Ücretli pakette ibare kaldırılabilir.", "Tam white-label.", "Premium kurumda ibare yok.", None)]},
    {'id': 'consultant_page_retention_months', 'section': 'panels', 'after': 'powered_by_footer', 'type': 'number', 'label': 'Ayrılan Danışmanın Sayfasının Saklanması', 'en': 'Consultant Page Retention',
     'explanation': "Platformdan ayrılan danışmanın sayfasının kaç ay yayında / arşivde tutulacağını belirler; süre sonunda sayfa kaldırılır ve kişisel veri silinir.",
     'scenario': "Danışman sayfası veriliyorsa.", 'example': "12 ay: ayrılan danışmanın sayfası 12 ay “artık aktif değil” notuyla duruyor, sonra kalkıyor.",
     'rule': "Ayrılan danışmanın sayfası {value} saklanır; süre sonunda sayfa kaldırılır, kişisel veri saklama tablosuna göre silinir.", 'agents': [A_KVKK, A_SEO],
     'showIf': [{'field': 'tenant_subdomain_types', 'in': ['consultant_page']}], 'unit': 'ay', 'min': 0, 'max': 60, 'default': 12},
    # ---------------- B21 ----------------
    {'id': 'tenant_subdomain_seo', 'section': 'seo', 'after': 'seo_level', 'type': 'select', 'label': 'Kurum Alt Alan Adlarında SEO', 'en': 'Tenant Subdomain SEO',
     'explanation': "Kurum / danışman alt alan adlarının arama motorlarında nasıl görüneceğini belirler (ana siteyle yinelenen içerik riski).",
     'scenario': "Kurumlara alt alan adı veriliyorsa.", 'example': "Profil indekslenir, ilanlar ana siteye canonical: mağaza sayfası aranabiliyor, ilan sayfaları ana sitedeki kopyaya işaret ediyor.",
     'rule': "Kurum alt alan adlarında SEO: {label}.", 'agents': [A_TSEO], 'showIf': SUBS,
     'options': [o('profile_indexable_content_canonical_main', 'profil indekslenir, ilanlar ana siteye canonical verir', "Profil sayfası indekslenir, içerik ana sitedeki kopyaya işaret eder.", "Önerilen.", "Mağaza aranabilir, ilanlar yinelenmez.",
                   "Kurum profil sayfası indekslenir; alt alan adındaki ilan ve içerik sayfaları ana sitedeki asıl sayfaya canonical verir."),
                 o('all_noindex', 'hepsi noindex', "Alt alan adları arama motorlarına kapalı.", "Yinelenen içerik riski istenmiyorsa.", "Mağaza yalnız bağlantıyla açılıyor.",
                   "Kurum alt alan adlarının bütün sayfaları noindex'tir ve site haritasına girmez."),
                 o('full_copy', 'tam kopya, hepsi indekslenir', "Alt alan adı bağımsız site gibi indekslenir.", "Kurum sayfaları ayrı marka olarak çalışacaksa.", "Her mağaza ayrı site gibi.",
                   "Kurum alt alan adları ayrı site gibi indekslenir; aynı ilanın iki kopyasında canonical tek adresi gösterir.")]},
    {'id': 'pagination_mode', 'section': 'seo', 'after': 'tenant_subdomain_seo', 'type': 'select', 'label': 'Liste Sayfalama Biçimi', 'en': 'Pagination Mode',
     'explanation': "Uzun listelerin (ilan, ürün, blog) nasıl sayfalanacağını belirler.", 'scenario': "Liste sayfaları olan bütün siteler.",
     'example': "Daha fazla göster + bağlantı: düğme sonraki sayfayı yüklüyor, bağlantı ?sayfa=2 adresinde arama motoruna da açık.",
     'rule': "Liste sayfalama: {label}.", 'agents': [A_TSEO, A_SWE],
     'options': [o('numbered', 'numaralı sayfalar', "1, 2, 3 … bağlantıları.", "Klasik listeler.", "Sayfa altında numaralar.", "Liste numaralı sayfalarla, her sayfa kendi adresinde (?sayfa=2) gösterilir."),
                 o('load_more_with_links', '“Daha fazla göster” + sayfa bağlantıları', "Düğme içeriği yükler, aynı zamanda gerçek sayfa bağlantısı vardır.", "Önerilen.", "Düğme ?sayfa=2'yi yüklüyor.",
                   "“Daha fazla göster” düğmesi sonraki sayfayı yükler ve adres çubuğunu günceller; her sayfa ayrı adreste (?sayfa=N) bağlantıyla da erişilebilir."),
                 o('infinite_scroll', 'sonsuz kaydırma', "Kaydırdıkça içerik yüklenir.", "Görsel akış siteleri.", "Kaydırınca yeni ilanlar geliyor.",
                   "Sonsuz kaydırmada her yükleme ayrı sayfa adresine karşılık gelir ve alt bilgiye klavyeyle ulaşılabilir.")]},
    {'id': 'facet_index_policy', 'section': 'seo', 'after': 'pagination_mode', 'type': 'multiselect', 'label': 'İndekse Açık Filtre Yolları', 'en': 'Facet Index Policy',
     'explanation': "Hangi filtre birleşimlerinin kendi adresiyle indekslenecek sayfa olacağını belirler; diğerleri parametre olarak kalır.",
     'scenario': "Kategori / lokasyon filtreli liste sayfaları varsa.", 'example': "Kategori + şehir + ilçe: /kategori/izmir/konak indekslenir.",
     'rule': "İndekse açık filtre yolları: {labels}; diğer filtre birleşimleri Filtre Parametreleri kuralıyla yönetilir.", 'agents': [A_TSEO],
     'options': [o(v, l, "Bu filtre seviyesi kendi adresinde indekslenir.", "Aranan bir sayfa türüyse.", eg, None) for v, l, eg in [
         ('category', 'Kategori', '/kategori'), ('category_city', 'Kategori + şehir', '/kategori/izmir'), ('category_district', 'Kategori + ilçe', '/kategori/izmir/konak'),
         ('category_neighborhood', 'Kategori + mahalle', '/kategori/izmir/konak/alsancak'), ('deal_type', 'İşlem türü (satılık / kiralık)', '/satilik ve /kiralik')]]},
    {'id': 'facet_param_policy', 'section': 'seo', 'after': 'facet_index_policy', 'type': 'select', 'label': 'Filtre Parametreleri', 'en': 'Facet Parameter Policy',
     'explanation': "İndekse açık olmayan filtre ve sıralama parametreli adreslerin nasıl yönetileceği.", 'scenario': "Filtreli liste sayfaları varsa.",
     'example': "noindex, follow: ?fiyat=…&sirala=… sayfaları indekslenmiyor ama bağlantıları izleniyor.",
     'rule': "Filtre parametreli adresler: {label}.", 'agents': [A_TSEO],
     'options': [o('robots_block', 'robots.txt ile engellenir', "Tarama hiç yapılmaz.", "Parametre sayısı çok büyükse.", "Disallow: /*?*sirala=.", None),
                 o('noindex_follow', 'noindex, follow', "Taranır, indekslenmez, bağlantılar izlenir.", "Önerilen.", "<meta name=\"robots\" content=\"noindex, follow\">.", None),
                 o('canonical_only', 'yalnız canonical', "Parametreli sayfa ana listeye canonical verir.", "Az sayıda parametre.", "canonical /kategori.", None)]},
    {'id': 'landing_pages', 'section': 'seo', 'after': 'facet_param_policy', 'type': 'records', 'label': 'Tanıtım (Landing) Sayfaları', 'en': 'Landing Pages',
     'explanation': "Belirli bir konu ya da filtre için hazırlanan tanıtım sayfaları; slug'lar Ayrılmış Adlar'a kendiliğinden eklenir (ilan / sayfa adresi olarak verilmez).",
     'scenario': "Arama hacmi olan konulara özel sayfa yapılacaksa.", 'example': "ucretsiz-kargo / free-shipping — Ücretsiz kargolu ürünler — özellik: ücretsiz kargo — şablon: liste + SSS.",
     'rule': "Tanıtım sayfaları: {rows}.", 'agents': [A_SEO, A_TSEO],
     'columns': [{'id': 'slug', 'label': 'Slug (tr)', 'type': 'text', 'placeholder': 'ör. ucretsiz-kargo'}, {'id': 'slug_en', 'label': 'Slug (en)', 'type': 'text'},
                 {'id': 'slug_ru', 'label': 'Slug (ru)', 'type': 'text'}, {'id': 'slug_ar', 'label': 'Slug (ar)', 'type': 'text'},
                 {'id': 'topic', 'label': 'Konu', 'type': 'text'}, {'id': 'filter', 'label': 'Filtre / özellik', 'type': 'text'}, {'id': 'template', 'label': 'Şablon', 'type': 'text'}],
     'layout': 'cards', 'summaryCols': ['topic', 'template'], 'addLabel': 'Tanıtım sayfası ekle'},
    # ---------------- B22 ----------------
    {'id': 'schema_page_map', 'section': 'schema', 'after': 'schema_types', 'type': 'records', 'label': 'Sayfa Türü — Schema Eşlemesi', 'en': 'Schema Page Map',
     'explanation': "Hangi sayfa türünde hangi schema.org türlerinin kullanılacağı; Schema Türleri'nde seçilenlerin sayfalara dağılımı.",
     'scenario': "Birden çok sayfa türü ve schema türü varsa.", 'example': "Ürün detayı → Product, BreadcrumbList; Blog yazısı → BlogPosting, BreadcrumbList; Kurum profili → Organization, ProfilePage.",
     'rule': "Sayfa türü — schema eşlemesi: {rows}.", 'agents': [A_TSEO],
     'columns': [{'id': 'page', 'label': 'Sayfa türü', 'type': 'text', 'placeholder': 'ör. Ürün detayı'},
                 {'id': 'types', 'label': 'Schema türleri', 'type': 'multiselect', 'options': SEL([(v, v) for v in SCHEMA])}],
     'layout': 'cards', 'addLabel': 'Sayfa türü ekle'},
]

PART = {'fields_into': FIELDS_INTO}
