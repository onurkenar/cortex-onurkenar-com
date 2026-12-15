#!/usr/bin/env python3
"""SEO / Semantik bölümünü ikiye böler (2026-12-15, kullanıcı isteği: "SEO / Semantik bölümünü teknik ve içerik olarak ikiye böl").

  seo          → "Teknik SEO" (kimlik korunur): tarama, dizine ekleme, adres ve site haritası kararları + SEO Standardı ve kalite kapısı
  seo_content  → "İçerik & Semantik SEO" (yeni, seo'nun hemen arkasında): başlık, meta açıklama, paylaşım önizlemesi,
                 tanıtım sayfaları, semantik SEO, sameAs, iç linkleme, video SEO

Alan kimlikleri değişmez (kayıtlı seçimler korunur); yalnız alanların `section`'ı, bölüm adları / açıklamaları, rehberler
(sectionGuides) ve "SEO / Semantik" adını anan metinler değişir. Bölüm kodları sıradan yeniden üretilir (seo_content'ten sonraki
bütün kodlar +1). Geri alma bilgisi DATA.seoSplitKit'te. Tekrar çalıştırılırsa önce geri alır, sonra yeniden uygular.
Zincir: v3 parçaları alanları `seo`'ya yazar → bu betik v3 / veri zincirinden SONRA, seo_menu_ekle.py'den ÖNCE çalışır
(seo_menu_ekle.py seo_content'e de nav verir).
Kullanım: python3 -I docs/v26/seo_bol_ekle.py web-proje-gelistirme.html [--undo]
"""
import copy, json, sys

NEW = "seo_content"
CONTENT = ["heading_rules", "og_rules", "meta_desc_rules", "landing_pages", "semantic_seo", "semantic_rules",
           "entity_profiles", "internal_links", "video_seo"]
SEO_SET = {"name": "Teknik SEO", "en": "Technical SEO",
           "desc": "Sitenin arama motorlarınca nasıl taranacağını ve dizine ekleneceğini belirler: SEO seviyesi, kanonik adres, robots etiketi ve robots.txt, dizine kapatılacak sayfalar, sayfalama ve filtre adresleri, site haritası ve yayın öncesi SEO kalite kapısı"}
NEW_SEC = {"id": NEW, "code": "", "name": "İçerik & Semantik SEO", "en": "Content & Semantic SEO",
           "desc": "Sayfa içeriğinin arama motorlarına ve paylaşım platformlarına nasıl sunulacağını belirler: başlık etiketleri, meta açıklama, paylaşım önizlemesi, tanıtım sayfaları, konu odaklı (semantik) içerik yapısı, varlık kimliği bağlantıları, iç linkleme ve video SEO",
           "group": "SEO & Görünürlük", "icon": "✎",
           "refs": ["oc_keywords"]}  # 2026-12-15: Ortak Bilgiler › Hedef Sorgular (ocRefBox)
# rehber: mevcut seo rehberinin maddeleri iki bölüme dağıtılır (yeni madde yok; amaçlar yeniden yazıldı)
SEO_PURPOSE = ("Bu bölüm, sitenin arama motorlarınca nasıl taranacağını, hangi sayfaların dizine ekleneceğini, adreslerin ve "
               "site haritasının nasıl kurulacağını ve yayın öncesi hangi kontrollerin şart olacağını belirler. Teknik kurallar "
               "baştan doğru kurulmazsa içerik ne kadar iyi olursa olsun sayfalar aramada görünmez.")
NEW_PURPOSE = ("Bu bölüm, sayfaların başlık, açıklama ve paylaşım önizlemesiyle arama motorlarına ve sosyal platformlara nasıl "
               "sunulacağını, içeriklerin konu ve alt konulara göre nasıl kurgulanacağını ve sayfaların birbirine nasıl "
               "bağlanacağını belirler. Reklamsız (organik) ziyaretçi sayısını doğrudan etkiler.")
CRIT_NEW = [1, 2]        # mevcut criteria indisleri → içerik (konular, iç linkleme); 0, 3, 4 teknikte kalır
PIT_NEW = [1]            # mevcut pitfalls: anahtar kelime doldurma → içerik; 0, 2 teknikte
RES_NEW_KEYS = ["creating-helpful-content", "links-crawlable", "page-structure/headings", "Heading_Elements",
                "headings-and-labels", "title-link", "ogp.me", "sharing/webmasters", "linkedin.com", "publication-dates",
                "using-gen-ai-content", "structured-data/organization", "schema.org/sameAs", "wikidata", "Conflict_of_interest",
                "appearance/snippet"]
RES_BOTH_KEYS = ["seo-starter-guide"]
# "SEO / Semantik" adını anan metinler: (tür, kimlik, yol, eski, yeni)
TEXTS = [
    ("section", "media", ["desc"], "video SEO, SEO / Semantik bölümündedir", "video SEO, İçerik & Semantik SEO bölümündedir"),
    ("field", "seo_level", ["options", "*", "ruleDetail"], "SEO / Semantik › Meta Açıklama Kuralları", "İçerik & Semantik SEO › Meta Açıklama Kuralları"),
    ("field", "mk_blog_fieldset", ["rule"], "SEO / Semantik bölümündeki SEO Standardı", "Teknik SEO bölümündeki SEO Standardı"),
    ("field", "au_crawl_checks", ["options", "*", "ruleDetail"], "Kararlar › SEO / Semantik › Sayfalama Yöntemi", "SEO › Teknik SEO › Liste Sayfalama Biçimi"),
    ("field", "au_onpage_checks", ["options", "*", "scenario"], "Kararlar › SEO / Semantik › Semantik SEO Uygulamaları", "SEO › İçerik & Semantik SEO › Semantik SEO Uygulamaları"),
    ("guide", "mk_prod", ["criteria", "*"], "SEO / Semantik bölümündeki standarda", "Teknik SEO bölümündeki standarda"),
    ("guideKitAdded", "mk_prod", ["criteria", "*"], "SEO / Semantik bölümündeki standarda", "Teknik SEO bölümündeki standarda"),
    ("guide", "mk_blog", ["purpose"], "SEO / Semantik ve Yapısal Veri (Schema) bölümlerinde", "Teknik SEO, İçerik & Semantik SEO ve Yapısal Veri (Schema) bölümlerinde"),
    ("guide", "yz_crawlers", ["purpose"], "Proje › SEO / Semantik › robots.txt Standardı", "SEO › Teknik SEO › robots.txt Standardı"),
]


def root(D, kind, ident):
    if kind == "section":
        return next(s for s in D["sections"] if s["id"] == ident)
    if kind == "field":
        return next(f for f in D["fields"] if f["id"] == ident)
    if kind == "guide":
        return D["sectionGuides"][ident]
    if kind == "guideKitAdded":
        return D["guideKit"]["added"]["guide"][ident]
    raise KeyError(kind)


def edit(obj, path, old, new):
    """yoldaki metinlerde old → new; değişen sayısını döndürür ("*" = listedeki her öğe)"""
    k, rest = path[0], path[1:]
    keys = range(len(obj)) if k == "*" else [k]
    n = 0
    for key in keys:
        try:
            v = obj[key]
        except (KeyError, IndexError, TypeError):
            continue
        if rest:
            n += edit(v, rest, old, new)
        elif isinstance(v, str) and old in v:
            obj[key] = v.replace(old, new)
            n += 1
    return n


def undo(D):
    kit = D.pop("seoSplitKit", None)
    if not kit:
        return False
    for f in D["fields"]:
        if f["section"] == NEW:
            f["section"] = "seo"
    D["sections"] = [s for s in D["sections"] if s["id"] != NEW]
    seo = root(D, "section", "seo")
    for k, v in kit["seo"].items():
        seo[k] = v
    D["sectionGuides"]["seo"] = kit["guide"]
    D["sectionGuides"].pop(NEW, None)
    for kind, ident, path, old, new in TEXTS:
        edit(root(D, kind, ident), path, new, old)
    return True


def apply(D):
    secs = D["sections"]
    ids = [s["id"] for s in secs]
    assert "seo" in ids and NEW not in ids
    seo = secs[ids.index("seo")]
    FI = {f["id"]: f for f in D["fields"]}
    for fid in CONTENT:
        assert fid in FI and FI[fid]["section"] == "seo", f"alan seo'da değil: {fid}"
    g = D["sectionGuides"]["seo"]
    D["seoSplitKit"] = {"seo": {k: seo[k] for k in ("name", "en", "desc")}, "guide": copy.deepcopy(g)}
    seo.update(SEO_SET)
    new = dict(NEW_SEC)
    if "nav" in seo:  # menü katmanı uygulanmışsa yeni bölüm de aynı yerde görünsün (seo_menu_ekle.py yeniden yazar)
        new["nav"], new["navGroup"] = seo["nav"], seo.get("navGroup")
    secs.insert(ids.index("seo") + 1, new)
    for fid in CONTENT:
        FI[fid]["section"] = NEW
    res = g.get("resources", [])
    isnew = lambda r: any(k in r.get("url", "") for k in RES_NEW_KEYS)
    both = lambda r: any(k in r.get("url", "") for k in RES_BOTH_KEYS)
    gn = {"purpose": NEW_PURPOSE,
          "criteria": [c for n, c in enumerate(g.get("criteria", [])) if n in CRIT_NEW],
          "pitfalls": [c for n, c in enumerate(g.get("pitfalls", [])) if n in PIT_NEW],
          "resources": [r for r in res if isnew(r) or both(r)]}
    gs = {"purpose": SEO_PURPOSE,
          "criteria": [c for n, c in enumerate(g.get("criteria", [])) if n not in CRIT_NEW],
          "pitfalls": [c for n, c in enumerate(g.get("pitfalls", [])) if n not in PIT_NEW],
          "resources": [r for r in res if not isnew(r)]}
    assert len(gn["resources"]) + len(gs["resources"]) == len(res) + sum(1 for r in res if both(r))
    for k, v in g.items():
        if k not in gs:
            gs[k] = v
    D["sectionGuides"]["seo"] = gs
    D["sectionGuides"][NEW] = gn
    for kind, ident, path, old, new_t in TEXTS:
        assert edit(root(D, kind, ident), path, old, new_t) >= 1, f"metin yok: {ident} {old}"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    path = args[0] if args else "web-proje-gelistirme.html"
    html = open(path, encoding="utf-8").read()
    key = "const DATA="
    i = html.index(key) + len(key)
    D, end = json.JSONDecoder().raw_decode(html[i:])
    assert json.dumps(D, ensure_ascii=False) == html[i:i + end], "DATA serileştirmesi birebir değil"
    was = undo(D)
    if "--undo" not in sys.argv:
        apply(D)
    for n, s in enumerate(D["sections"]):
        s["code"] = "%02d" % n
    out = json.dumps(D, ensure_ascii=False)
    assert "</script" not in out.lower() and "<!--" not in out
    open(path, "w", encoding="utf-8").write(html[:i] + out + html[i + end:])
    print(("geri alındı" if "--undo" in sys.argv else ("yeniden uygulandı" if was else "uygulandı"))
          + f": {len(D['sections'])} bölüm")


if __name__ == "__main__":
    main()
