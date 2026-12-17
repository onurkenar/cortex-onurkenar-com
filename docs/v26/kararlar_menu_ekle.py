#!/usr/bin/env python3
"""2. Kararlar — kategori düzeni (2026-12-17, Genel Soru Cevap oturumundan "02. Kararlar" görevi; kullanıcı onaylı).

Yalnız görünüm: kayıtlar, alan kimlikleri, DATA'daki bölüm sırası / kodları / `group`, kural ve prompt sırası değişmez.

A) Grup taşımaları — 5. Google / 6. Meta / 12. Yıllık plan düzeninin eşi (`navGroup` + `navAfter`, NAVS()):
   approvals → İş Modülleri (biz_automation'dan sonra), error_logging → Yayın & Operasyon (golive'dan sonra),
   code_standards → Geliştirme Süreci (documentation'dan sonra), service_registry → Güvenlik & Gizlilik (privacy'den sonra),
   public → İçerik & Yönetim (cms'ten sonra) ve görünen adı "Site İçerik Standartları" (eski ad `en`'de; menü araması bulur).
B) "İlgili karar" kartları — düzen katmanının OV_REL listesine (docs/v26/v26-overlap.js) işaretli parça olarak eklenir.
C) Görünüm kodu: Kararlar dashboard'u (renderOverview) grupları NAVS sırası ve grup adına göre; toplu uygulama promptunda
   (v26-fieldtools areaSecs, grpOf) bölümler menü sırasıyla; KVKK haritası listesinde Kararlar grup adı GRP(); menü aramasına navGroup.

Kullanım:  python3 -I docs/v26/kararlar_menu_ekle.py <html> [--undo] [--no-src]
Zincirin sonu (docs/rapor-sunum/rapor_ekle.py ve arayuz_ekle.py'den sonra); zincir geri alınırken İLK --undo edilir.
Her çalıştırmada önce kendini geri alır (tekrar çalıştırılabilir). Kayıt `DATA.kararMenuKit` (özgün değerler);
--undo DATA'yı, HTML bloklarını ve docs/v26 kaynaklarını birebir eski hâline döndürür.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = "kararMenuKit"

MOVES = [  # (bölüm, görünen grup, arkasına geleceği bölüm)
    ("approvals", "İş Modülleri", "biz_automation"),
    ("error_logging", "Yayın & Operasyon", "golive"),
    ("code_standards", "Geliştirme Süreci", "documentation"),
    ("service_registry", "Güvenlik & Gizlilik", "privacy"),
    ("public", "İçerik & Yönetim", "cms"),
]
RENAME = {"public": {"name": "Site İçerik Standartları", "en": "Public Site (Herkese Açık Site)"}}

PAIRS = [
    # 5) Site İçerik Standartları › marka yönetimi ↔ Panel & Portal Mimarisi
    ("brand_values_source", "panel_inventory", "Marka değerlerinin yönetildiği panel"),
    ("brand_admin_location", "panel_inventory", "Marka yönetiminin bulunduğu panel"),
    ("brand_admin_controls", "panel_authz", "Marka değişikliğini yapma ve onaylama yetkisi"),
    ("tenant_branding_scope", "panel_tenancy", "Kurum (kiracı) bazında marka özelleştirmesi"),
    ("tenant_branding_scope", "custom_domain", "Kurumların kendi alan adı"),
    # 7) Analitik ↔ Google › Analytics & Raporlama
    ("analytics_tool", "gg_services", "Kurulacak Google ölçüm servisleri (GA4, Tag Manager, Search Console)"),
    ("analytics_primary", "gg_ga4_structure", "GA4 mülk ve veri akışı yapısı"),
    ("tenant_analytics", "gg_ga4_settings", "Kurumlara GA4 erişimi ve GA4 rol / erişim düzeni"),
    # 8) SLO ↔ Gözlemlenebilirlik & İzleme
    ("slo_targets", "monitoring_stack", "SLO'ları ölçen izleme kapsamı (uptime, APM, hata oranı)"),
    ("slo_numbers", "uptime_tool", "Çalışma süresi hedefinin ölçüldüğü araç"),
    # 9) Proje › Ortamlar / Sayfa Türleri
    ("environment", "env_rules", "Ortamlar ve ortam başına yapılandırma"),
    ("environment", "preview_deploy", "Önizleme (test) ortamı"),
    ("page_types", "cms_content_rules", "Sayfa türleri ve içerik modeli"),
    # 10) Proje Geneli Kurallar
    ("gr_national_id", "privacy_inventory", "T.C. kimlik numarası ve kişisel veri envanteri"),
    ("gr_national_id", "db_encrypt_data", "Kimlik numarasının şifrelenmesi"),
    ("gr_consent_marketing", "ml_subscription", "Ticari ileti izni, çift onay ve İYS"),
    ("gr_consent_marketing", "legal_texts", "Ticari elektronik ileti izni metni"),
    ("gr_otp_channel", "otp_limits", "Tek kullanımlık kod kanalları ve gönderim sınırları"),
    ("gr_tenant_isolation", "panel_tenancy", "Kiracı (kurum) modeli"),
    ("gr_tenant_isolation", "panel_data_isolation", "Kiracılar arası veri yalıtımı yöntemi"),
    ("gr_isolation_layers", "db_table_groups", "Kurum / kiracı tabloları ve veritabanında yalıtım"),
    # 11) Örtüşmeler — CRM ↔ Satış
    ("crm_scoring", "si_b2c_scoring", "Aday / tüketici ilgi puanı"),
    ("crm_scoring", "si_priority", "Hedef hesap öncelik puanı"),
    ("crm_lead_sources", "ip_leads", "Satış menüsündeki aday listesi (CRM'e aday kaynağı)"),
    ("import_rules", "mk_prospect_rules", "Aday verisinin içe aktarımı, izin ve kaynak etiketi"),
    ("crm_pipeline", "si_metrics", "Soğuk erişimin toplantı ve fırsat oranları (satış hunisi)"),
    # E-posta Aboneliği ↔ E-posta Altyapısı ↔ Pazarlama › Mailing
    ("ml_esp", "mail_provider", "Pazarlama ve işlemsel e-posta servisi"),
    ("ml_deliverability", "dmarc_rollout", "SPF, DKIM ve DMARC"),
    ("ml_deliverability", "mk_mail_consent", "Teslim edilebilirlik, bounce ve kademeli ısıtma"),
    ("ml_subscription", "mk_mail_consent", "İYS ve çift onay"),
    ("ml_unsub", "mk_mail_consent", "Abonelikten çıkma bağlantısı"),
    # Sosyal Medya Paylaşım Modülü ↔ Pazarlama › Sosyal Medya
    ("sp_platforms", "mk_platforms", "Paylaşım yapılan sosyal medya mecraları"),
    ("sp_publishing", "mk_post_times", "Paylaşım takvimi ve saatleri"),
    # Pazarlama Otomasyonu ↔ Pazarlama › Mailing
    ("mo_engine", "mk_mail_tool", "Otomasyon ve e-posta gönderim aracı (Brevo, HubSpot, Klaviyo ikisini de yapar)"),
    ("mo_triggers", "mk_mail_types", "Otomatik e-posta akışları (hoş geldin, hatırlatma)"),
]

OV_ANCHOR = '["lighthouse","seo_gate","Yayın öncesi kalite kapısı"]'
MK0, MK1 = "/*kararlar-menu+*/", "/*kararlar-menu-*/"

# (kaynak dosya ya da None = yalnız HTML, eski metin, yeni metin)
CODE = [
    ("v26.js",
     'let groups=[];S.filter(s=>AREA(s)==="project").forEach(s=>{let g=groups[groups.length-1];if(!g||g.t!==GRP(s))groups.push(g={t:GRP(s),list:[]});g.list.push(s)});',
     'let groups=[];/* 2026-12-17: Kararlar menü sırası (NAVS) ve görünen grup (GRP) */(typeof NAVS==="function"?NAVS():S).filter(s=>AREA(s)==="project").forEach(s=>{let g=groups.find(x=>x.t===GRP(s));if(!g)groups.push(g={t:GRP(s),list:[]});g.list.push(s)});'),
    ("v26-fieldtools.js",
     'function areaSecs(a){return DATA.sections.filter(',
     'function areaSecs(a){return /* 2026-12-17: menü sırası */(typeof NAVS==="function"?NAVS():DATA.sections).filter('),
    ("v26-kvkk-map.js",
     'grp:areaLb(s)+(a==="project"||a==="marketing"?" › "+(s.group||""):"")',
     'grp:areaLb(s)+(a==="project"||a==="marketing"?" › "+((a==="project"&&typeof GRP==="function"?GRP(s):s.group)||""):"")'),
    ("v26-fieldtools.js",
     ' let secs=DATA.sections.filter(x=>{try{return AREA(x)===a&&snum(x.id)',
     ' let secs=/* 2026-12-17: menü sırası */(typeof NAVS==="function"?NAVS():DATA.sections).filter(x=>{try{return AREA(x)===a&&snum(x.id)'),
    (None,
     'data-search="${E(norm([s.name,s.en,s.group,AREA(s)',
     'data-search="${E(norm([s.name,s.en,s.group,s.navGroup,AREA(s)'),
]


def die(m):
    sys.exit("HATA: " + m)


def one(t, s, what):
    n = t.count(s)
    if n != 1:
        die("%s: %d kez bulundu (1 bekleniyordu)" % (what, n))


def load(t):
    a = t.index("<script>const DATA=") + len("<script>const DATA=")
    d, b = json.JSONDecoder().raw_decode(t, a)
    if json.dumps(d, ensure_ascii=False) != t[a:b]:
        die("DATA serileştirmesi birebir değil")
    return d, a, b


def ov_segment():
    return "," + MK0 + "\n " + ",".join(json.dumps(list(p), ensure_ascii=False) for p in PAIRS) + MK1


def ov_strip(t, what):
    if MK0 not in t:
        return t
    one(t, MK0, what + " işaret başı")
    one(t, MK1, what + " işaret sonu")
    i = t.index("," + MK0)
    j = t.index(MK1) + len(MK1)
    return t[:i] + t[j:]


def ov_add(t, what):
    t = ov_strip(t, what)
    one(t, OV_ANCHOR + "];", what + " OV_REL sonu")
    return t.replace(OV_ANCHOR + "];", OV_ANCHOR + ov_segment() + "];")


def code(t, undo, what, only=None):
    for src, old, new in CODE:
        if only is not None and src != only:
            continue
        a, b = (new, old) if undo else (old, new)
        if t.count(b) == 1 and t.count(a) == 0:
            continue
        one(t, a, "%s: %s" % (what, a[:50]))
        t = t.replace(a, b)
    return t


def data_undo(d):
    kit = d.get(KIT)
    if not kit:
        return False
    SI = {s["id"]: s for s in d["sections"]}
    for sid, keys in kit["orig"].items():
        s = SI[sid]
        for k, (had, v) in keys.items():
            if had:
                s[k] = v
            else:
                s.pop(k, None)
    del d[KIT]
    return True


def data_apply(d):
    SI = {s["id"]: s for s in d["sections"]}
    F = {f["id"]: f for f in d["fields"]}
    orig = {}
    for sid, grp, after in MOVES:
        if sid not in SI or after not in SI:
            die("bölüm yok: %s / %s" % (sid, after))
        s = SI[sid]
        if s.get("area") or s.get("nav") or s.get("sub"):
            die("%s Kararlar bölümü değil" % sid)
        if not any(x.get("group") == grp and not x.get("area") and not x.get("nav") for x in d["sections"]):
            die("grup yok: " + grp)
        new = {"navGroup": grp, "navAfter": after}
        new.update(RENAME.get(sid, {}))
        orig[sid] = {k: [k in s, s.get(k)] for k in new}
        s.update(new)
    for a, b, _ in PAIRS:
        for x in (a, b):
            if x not in F:
                die("alan yok: " + x)
    d[KIT] = {"orig": orig, "note": "docs/v26/kararlar_menu_ekle.py (--undo)"}


def main():
    if len(sys.argv) < 2:
        die("kullanım: kararlar_menu_ekle.py <html> [--undo]")
    path, undo = sys.argv[1], "--undo" in sys.argv[2:]
    t = open(path, encoding="utf-8").read()
    d, a, b = load(t)
    had = data_undo(d)
    if not undo:
        data_apply(d)
    js = json.dumps(d, ensure_ascii=False)
    if "</script" in js or "<!--" in js:
        die("DATA'da </script ya da <!-- var")
    t = t[:a] + js + t[b:]
    # v26-overlap bloğu
    i = t.index('<script id="v26-overlap">')
    j = t.index("</script>", i)
    blk = t[i:j]
    blk = ov_strip(blk, "HTML v26-overlap") if undo else ov_add(blk, "HTML v26-overlap")
    t = t[:i] + blk + t[j:]
    t = code(t, undo, "HTML")
    open(path, "w", encoding="utf-8").write(t)
    # kaynaklar (--no-src: yalnız HTML; test kopyası için)
    for f in [] if "--no-src" in sys.argv[2:] else ["v26-overlap.js", "v26.js", "v26-fieldtools.js", "v26-kvkk-map.js"]:
        p = os.path.join(HERE, f)
        s0 = open(p, encoding="utf-8").read()
        s = s0
        if f == "v26-overlap.js":
            s = ov_strip(s, f) if undo else ov_add(s, f)
        else:
            s = code(s, undo, f, only=f)
        if s != s0:
            open(p, "w", encoding="utf-8").write(s)
    print(("geri alındı" if undo else "uygulandı") + (" (önceki uygulama geri alındı)" if had and not undo else "")
          + ": %d taşıma, %d kart, %d kod yaması" % (0 if undo else len(MOVES), 0 if undo else len(PAIRS), len(CODE)))


if __name__ == "__main__":
    main()
