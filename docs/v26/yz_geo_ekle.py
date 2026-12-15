#!/usr/bin/env python3
"""7. Yapay Zekâ — GEO / AIO taşıması ve yapay zekâ çakışmaları (2026-12-15, kullanıcı kararı; veri katmanı).
Zincirin SONU (sal_menu_ekle.py'den sonra). Kod tarafı: docs/v26/yz_geo_kod.py.

Faz 1 — çakışmalar:
 1) Yapay zekâ bot izinlerinin tek kaynağı Yapay Zekâ › Yapay Zekâ Tarayıcıları & İçerik İzinleri (yz_bots_search, yz_bots_train):
    robots_policy'den AiSearchAllow ve AiTrainBlock seçenekleri ve bu seçeneklere giden / gelen öneriler kalkar; robots_policy
    kuralına kaynak cümlesi eklenir. Kayıttaki eski değerler silinmez (taşıma ve süzme v26-yz-geo.js'te).
 2) Test sorularının tek kaynağı SEO Denetimi › AI Test Sorguları: yz_monitor_set › prompt_tests açıklama ve kuralına cümle,
    au_geo_checks'e yz_monitor_set › prompt_tests → ai_test önerisi.
 3) yz_monitor_set kuralına görünürlük aracı cümlesi (çelişki kuralı v26-yz-geo.js'te).
Faz 2 — taşıma (yalnız görünüm): geo bölümü nav "ai", navGroup "Yapay Zekâ", navAfter "yz_platforms" (Yapay Zekâ Tarayıcıları'nın
 hemen önü). area / group / code / kural sırası değişmez. Menü yolu geçen metinler güncellenir.
Faz 3 — Bing / IndexNow tekrarı (2026-12-15, kullanıcı onayı "gider"): Bing Webmaster kurulumu ve IndexNow'un tek kaynağı
 SEO › Arama Motorları › Bing (Microsoft) › Bing Webmaster Kurulumu (seo_bing). yz_microsoft'tan indexnow ve indexnow_key kalkar
 (anahtar dosyası ayrıntısı seo_bing › indexnow açıklama ve kuralına geçer; docs/claude-notlar/yayin.md ile aynı), bwt seçeneği
 "Bing Webmaster AI Performance raporu" olur. Bing Places ve Microsoft Merchant Center Yapay Zekâ'da kalır. seo_engines'e
 yz_services › microsoft → bing önerisi. yz_microsoft'a bağlı sitemap_policy önerisi ve mk_ids IndexNow anahtarı koşulu kalkar.
 Kayıttaki eski değerler silinmez; seo_bing görünürken bir kez taşınır (v26-yz-geo.js, state.yzBingMig).

Özgün değerler DATA.aiGeoKit.orig'de (bölüm, alan ve rehber nesnelerinin tamamı); --undo bayt bayt geri alır; tekrar
çalıştırınca önce geri alır. Kullanım: python3 -I docs/v26/yz_geo_ekle.py web-proje-gelistirme.html [--undo]"""
import copy, json, sys

args = [a for a in sys.argv[1:] if a != "--undo"]
UNDO = "--undo" in sys.argv
path = args[0] if args else "web-proje-gelistirme.html"
h = open(path, encoding="utf-8").read()
K = "const DATA="
i = h.index(K) + len(K)
D, e = json.JSONDecoder().raw_decode(h, i)
KIT = "aiGeoKit"

def idx(lst, id_):
    L = [n for n, x in enumerate(lst) if x.get("id") == id_]
    assert len(L) == 1, id_
    return L[0]

def undo():
    kit = D.pop(KIT, None)
    if not kit:
        return False
    o = kit["orig"]
    for sid, obj in o["sections"].items():
        D["sections"][idx(D["sections"], sid)] = obj
    for fid, obj in o["fields"].items():
        D["fields"][idx(D["fields"], fid)] = obj
    for gid, obj in o["guides"].items():
        D["sectionGuides"][gid] = obj
    return True

def apply():
    S, F, G = D["sections"], D["fields"], D["sectionGuides"]
    FI = {f["id"]: f for f in F}
    SI = {s["id"]: s for s in S}
    orig = {"sections": {}, "fields": {}, "guides": {}}
    def keepS(sid):
        orig["sections"].setdefault(sid, copy.deepcopy(SI[sid]))
        return SI[sid]
    def keepF(fid):
        orig["fields"].setdefault(fid, copy.deepcopy(FI[fid]))
        return FI[fid]
    def keepG(gid):
        orig["guides"].setdefault(gid, copy.deepcopy(G[gid]))
        return G[gid]
    def rep(s, old, new):
        assert s.count(old) == 1, old
        return s.replace(old, new)
    def drop_rec(f, src):
        r = f.get("recommend")
        L = r if isinstance(r, list) else ([r] if r else [])
        n = [x for x in L if x.get("field") != src]
        assert len(n) == len(L) - 1, (f["id"], src)
        if n:
            f["recommend"] = n
        else:
            del f["recommend"]

    # --- Faz 2: geo bölümü Yapay Zekâ menüsüne (yalnız görünüm)
    g = keepS("geo")
    assert g.get("nav") == "audit" and "navAfter" not in g, g
    assert not [s for s in S if s.get("navAfter") == "yz_platforms"]
    assert SI["yz_platforms"].get("sub") == "ai" and SI["yz_crawlers"].get("sub") == "ai"
    assert S.index(SI["yz_platforms"]) + 1 == S.index(SI["yz_crawlers"])
    g["nav"] = "ai"
    g["navGroup"] = SI["yz_crawlers"].get("navGroup") or SI["yz_crawlers"]["group"]
    g["navAfter"] = "yz_platforms"

    # --- Faz 1.1: robots_policy'den yapay zekâ bot seçenekleri
    r = keepF("robots_policy")
    vals = [o["value"] for o in r["options"]]
    assert "AiSearchAllow" in vals and "AiTrainBlock" in vals
    r["options"] = [o for o in r["options"] if o["value"] not in ("AiSearchAllow", "AiTrainBlock")]
    drop_rec(r, "yz_bots_search")
    drop_rec(r, "yz_bots_train")
    r["rule"] = r["rule"].rstrip() + " Yapay zekâ botlarına ilişkin satırlar Yapay Zekâ › Yapay Zekâ Tarayıcıları & İçerik İzinleri kararından alınır."
    r["scenario"] = rep(r["scenario"], "; ya da yapay zekâ tarayıcılarına karşı bir tutum belirlemek istiyorsanız.",
                        ". Yapay zekâ tarayıcılarına izinler Yapay Zekâ › Yapay Zekâ Tarayıcıları & İçerik İzinleri'nde belirlenir.")
    for fid in ("yz_bots_search", "yz_bots_train", "yz_services"):
        drop_rec(keepF(fid), "robots_policy")
    t = keepF("yz_bots_tech")
    o = [x for x in t["options"] if "Karar Proje › AI Arama (GEO / AIO) › llms.txt" in (x.get("explanation") or "")]
    assert len(o) == 1
    o[0]["explanation"] = rep(o[0]["explanation"], "Karar Proje › AI Arama", "Karar Yapay Zekâ › AI Arama")

    # --- Faz 1.2: test sorularının tek kaynağı
    m = keepF("yz_monitor_set")
    p = [x for x in m["options"] if x["value"] == "prompt_tests"]
    assert len(p) == 1
    TQ = " Sorular SEO Denetimi › AI Test Sorguları listesinden alınır; ayrı liste tutulmaz."
    p[0]["explanation"] = p[0]["explanation"].rstrip() + TQ
    p[0]["ruleDetail"] = p[0]["ruleDetail"].rstrip() + TQ
    a = keepF("au_geo_checks")
    assert "ai_test" in [x["value"] for x in a["options"]]
    rc = a.get("recommend")
    rc = rc if isinstance(rc, list) else ([rc] if rc else [])
    assert not [x for x in rc if x.get("field") == "yz_monitor_set"]
    a["recommend"] = rc + [{"field": "yz_monitor_set", "map": {"prompt_tests": ["ai_test"]}}]

    # --- Faz 1.3: ölçüm aracı
    m["rule"] = m["rule"].rstrip() + " Görünürlük aracı SEO Araçları › Yapay Zekâ Aramasında Görünürlük Takibi kararındaki araçtır."

    # --- Menü yolu geçen metinler
    gd = keepG("yz_scope")
    gd["purpose"] = rep(gd["purpose"], "Proje Kararları'ndaki robots.txt, GEO / AIO ve llms.txt kararları burada tekrar edilmez, öneriyle bağlanır.",
                        "GEO / AIO ve llms.txt kararları bu menünün AI Arama (GEO / AIO) bölümündedir; robots.txt Standardı SEO menüsünde kalır ve yapay zekâ botlarına ilişkin satırları Yapay Zekâ Tarayıcıları & İçerik İzinleri kararından alır.")

    # --- Faz 3: Bing / IndexNow tekrarı
    WM = "SEO › Arama Motorları › Bing (Microsoft)"
    ym = keepF("yz_microsoft")
    yo = {o["value"]: o for o in ym["options"]}
    assert set(yo) == {"places", "bwt", "indexnow", "indexnow_key", "mmc"}, set(yo)
    ix_ai, key_ai = yo["indexnow"], yo["indexnow_key"]
    ym["options"] = [o for o in ym["options"] if o["value"] not in ("indexnow", "indexnow_key")]
    b = yo["bwt"]
    b["label"] = "Bing Webmaster AI Performance raporu"
    b["explanation"] = "AI Performance raporu sitenin Copilot ve Bing yapay zekâ yanıtlarında kaynak gösterilmesini izler. Webmaster kurulumu (site doğrulama, site haritası, IndexNow) " + WM + "'tedir."
    b["scenario"] = "Her site; raporu görmek için site Bing Webmaster Tools'ta doğrulanmış olmalı."
    b["example"] = "Bing Webmaster Tools'ta AI Performance raporu ayda bir okunur; kaynak gösterilen sayfalar ve sorgular raporlanır."
    b["ruleDetail"] = "Bing Webmaster Tools'taki AI Performance raporu aylık izlenir; site doğrulaması, site haritası ve IndexNow " + WM + " › Bing Webmaster Kurulumu kararındadır."
    ym["explanation"] = rep(ym["explanation"], "Copilot ve Bing yapay zekâ yanıtları için yapılacakları belirler.",
                            "Copilot ve Bing yapay zekâ yanıtları için yapılacakları belirler. Bing Webmaster Tools kurulumu (doğrulama, site haritası) ve IndexNow " + WM + " bölümündedir.")
    ym["scenario"] = rep(ym["scenario"], "Bing Webmaster Tools, IndexNow bildirimi ve anahtar dosyası her site için; Bing Places yerel işletmeler için.",
                         "AI Performance raporu her site için; Bing Places yerel işletmeler için; Microsoft Merchant Center ürün satan siteler için.")
    ym["example"] = rep(ym["example"], "Bing Webmaster Tools'ta AI Performance raporu aylık okunur; yayınlanan her sayfa IndexNow ile bildirilir.",
                        "Bing Webmaster Tools'ta AI Performance raporu aylık okunur; Bing Places kaydı Ortak Bilgiler'le aynı tutulur.")
    sv = [o for o in keepF("yz_services")["options"] if o["value"] == "microsoft"]
    assert len(sv) == 1
    sv[0]["explanation"] = rep(sv[0]["explanation"], "Bing Places for Business, Bing Webmaster Tools'taki AI Performance raporu ve IndexNow; Copilot yanıtları Bing dizinine dayanır.",
                               "Bing Places for Business, Bing Webmaster Tools'taki AI Performance raporu ve Microsoft Merchant Center; Copilot yanıtları Bing dizinine dayanır. Bing Webmaster kurulumu ve IndexNow " + WM + "'tedir.")
    sv[0]["ruleDetail"] = rep(sv[0]["ruleDetail"], "Microsoft tarafında Bing Places kaydı, Bing Webmaster Tools ve IndexNow kurulur.",
                              "Microsoft tarafında Bing Places kaydı ve Bing Webmaster Tools'taki AI Performance raporu ele alınır; Bing Webmaster kurulumu ve IndexNow SEO'daki Bing Webmaster Kurulumu kararından gelir.")
    se = keepF("seo_engines")
    rc = se.get("recommend")
    rc = rc if isinstance(rc, list) else ([rc] if rc else [])
    assert not [x for x in rc if x.get("field") == "yz_services"]
    se["recommend"] = rc + [{"field": "yz_services", "map": {"microsoft": ["bing"]}}]
    sb = keepF("seo_bing")
    so = [o for o in sb["options"] if o["value"] == "indexnow"]
    assert len(so) == 1
    so = so[0]
    assert "Yapay Zekâ › Microsoft Copilot ve Bing'deki IndexNow" in so["explanation"]
    so["label"] = "IndexNow bildirimi ve anahtar dosyası"
    so["explanation"] = ("Yeni, değişen, yönlendirilen ve silinen sayfalar IndexNow ile anında bildirilir; tek bildirim IndexNow'a katılan bütün arama motorlarıyla (Bing, Yandex, Naver, Seznam, Yep) paylaşılır, Google katılmıyor. "
                         + key_ai["explanation"].replace("IndexNow, siteye konan bir anahtar dosyasıyla sahipliği doğrular:", "Sahiplik siteye konan bir anahtar dosyasıyla doğrulanır:")
                         + " Bing Webmaster ve IndexNow kurulumunun tek kaynağı bu karardır; Yapay Zekâ › Microsoft Copilot ve Bing'de yalnız AI Performance raporu, Bing Places ve Microsoft Merchant Center vardır.")
    assert "Sahiplik siteye konan" in so["explanation"]
    so["example"] = so["example"].rstrip() + " Anahtar dosyası https://www.alanadi.com.tr/<anahtar>.txt adresinde açılınca yalnız anahtarı gösterir."
    rd_ai = rep(ix_ai["ruleDetail"], "sayfalar yayın anında IndexNow ile bildirilir:", "sayfalar yayın anında IndexNow ile bildirilecek:")
    so["ruleDetail"] = (rd_ai.rstrip()
                        + " Bildirim IndexNow'a katılan diğer motorlarla paylaşıldığı için her motora ayrıca gönderilmeyecektir. Anahtar Ortak Bilgiler › Hesap ve Etiket Kimlikleri'ndeki IndexNow anahtarıdır. "
                        + key_ai["ruleDetail"])
    sp = keepF("sitemap_policy")
    drop_rec(sp, "yz_microsoft")
    ids = keepF("mk_ids")
    ac = [a for a in ids["accounts"] if a.get("k") == "indexnow_key"]
    assert len(ac) == 1
    n0 = len(ac[0]["when"])
    ac[0]["when"] = [w for w in ac[0]["when"] if w.get("field") != "yz_microsoft"]
    assert len(ac[0]["when"]) == n0 - 1
    ll = [o for o in keepF("local_listings")["options"] if o["value"] == "bing"]
    assert len(ll) == 1
    ll[0]["ruleDetail"] = rep(ll[0]["ruleDetail"], "(7. Yapay Zekâ › Microsoft Copilot ve Bing kararıyla aynı hesap)", "(Yapay Zekâ › Microsoft Copilot ve Bing kararıyla aynı hesap)")
    gp = keepG("yz_platforms")
    cr = [n for n, c in enumerate(gp["criteria"]) if c == "Bing Webmaster Tools'ta AI Performance raporu izlenir; yeni ve değişen sayfalar IndexNow ile bildirilir."]
    assert len(cr) == 1
    gp["criteria"][cr[0]] = "Bing Webmaster Tools'ta AI Performance raporu izlenir; Webmaster kurulumu ve IndexNow " + WM + " bölümündedir."
    ixres = [x for x in gp["resources"] if "indexnow.org" in x.get("url", "")]
    assert len(ixres) == 3
    gp["resources"] = [x for x in gp["resources"] if "indexnow.org" not in x.get("url", "")]
    gb = keepG("se_bing")
    assert not [x for x in gb["resources"] if "indexnow.org" in x.get("url", "")]
    gb["resources"] = gb["resources"] + ixres
    ap = [x for x in gb["resources"] if x.get("note", "").endswith("kurulumu Yapay Zekâ › Microsoft Copilot ve Bing'de.")]
    assert len(ap) == 1
    ap[0]["note"] = rep(ap[0]["note"], "kurulumu Yapay Zekâ › Microsoft Copilot ve Bing'de.", "raporun izlenmesi Yapay Zekâ › Microsoft Copilot ve Bing'de.")

    D[KIT] = {"version": 2, "date": "2026-12-15", "orig": orig}

was = undo()
if not UNDO:
    apply()
out = json.dumps(D, ensure_ascii=False)
assert "</script" not in out.lower() and "<!--" not in out
open(path, "w", encoding="utf-8").write(h[:i] + out + h[e:])
print(("geri alındı" if was else "kayıt yok") if UNDO else ("yeniden uygulandı" if was else "uygulandı"))
