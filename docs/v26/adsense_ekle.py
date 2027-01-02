# -*- coding: utf-8 -*-
"""Google › AdSense (2026-01-02, kullanıcı isteği: "Google AdSense ile ilgili bölümleri ekle"; yapı kullanıcı onaylı).

Kaynak: docs/google/adsense_kaynak.py → docs/google/adsense.json (elle yazılmaz; doğrulama notu adsense-dogrulama.md).
Yalnız DATA:
  - Google Servisleri Kapsamı (gg_services) seçeneklerine "Google AdSense" (adsense) — kapı; seçilmezse AdSense kararları
    menüden, ilerlemeden ve kurallardan düşer (seçim silinmez).
  - 3 bölüm (Google Servisleri › Ads & Merchant Center, Merchant Center'dan sonra), 16 karar, 3 rehber.
  - Onay Modu kararlarının (gg_cm_mode / gg_cm_defaults / gg_cm_checks) showIf'ine "adsense" eklenir: AdSense seçilince
    Onay Modu bölümü de açılır (reklam kodu onaya bağlanır).
Geri alma kaydı DATA.adsenseKit; --undo DATA'yı birebir geri alır; tekrar çalıştırınca önce geri alır.
Kullanım: python3 -I docs/v26/adsense_ekle.py <html> [--undo]
SIRA: veri zincirinin sonunda; geri almada en başta (sonradan gg_* sırasına dokunan katman varsa önce onu geri al)."""
import copy, json, os, sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
PATH = args[0] if args else "web-proje-gelistirme.html"
KIT = "adsenseKit"
MARK = "const DATA="
HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(HERE)
SPEC = os.path.join(DOCS, "google", "adsense.json")
CONS_FIELDS = ("gg_cm_mode", "gg_cm_defaults", "gg_cm_checks")


def main():
    html = open(PATH, encoding="utf-8").read()
    i = html.index(MARK) + len(MARK)
    D, end = json.JSONDecoder().raw_decode(html[i:])
    assert json.dumps(D, ensure_ascii=False) == html[i:i + end], "DATA serileştirmesi birebir değil"
    S, Fl, G = D["sections"], D["fields"], D["sectionGuides"]
    FI = {f["id"]: f for f in Fl}
    kit = D.pop(KIT, None)
    if kit:
        cs, cf = {s["id"]: s for s in S}, {f["id"]: f for f in Fl}
        S[:] = [cs[x] for x in kit["sec_order"]]
        Fl[:] = [cf[x] for x in kit["fld_order"]]
        for s in S:
            s["code"] = kit["codes"][s["id"]]
        for gid in kit["guides"]:
            G.pop(gid, None)
        FI = {f["id"]: f for f in Fl}
        opts = FI["gg_services"]["options"]
        opts[:] = [o for o in opts if o["value"] != "adsense"]
        for fid, w in kit["orig_show"].items():
            FI[fid]["showIf"] = copy.deepcopy(w)
    if UNDO:
        open(PATH, "w", encoding="utf-8").write(html[:i] + json.dumps(D, ensure_ascii=False) + html[i + end:])
        print("geri alındı")
        return
    spec = json.load(open(SPEC, encoding="utf-8"))
    SI = {s["id"]: s for s in S}
    FI = {f["id"]: f for f in Fl}
    assert "googleKit" in D, "önce Google bölümleri"
    kit = {"version": spec["version"], "sec_order": [s["id"] for s in S], "fld_order": [f["id"] for f in Fl],
           "codes": {s["id"]: s["code"] for s in S}, "guides": [], "orig_show": {}}
    agents = {x for d in json.load(open(os.path.join(DOCS, "ajan-kaydi", "AGENT_REGISTRY.json"), encoding="utf-8"))["definitions"]
              for x in d.get("implementations", [])}
    # kapı seçeneği
    gate = copy.deepcopy(spec["gate"])
    assert gate["value"] not in [o["value"] for o in FI["gg_services"]["options"]]
    for k in ("value", "label", "explanation", "scenario", "example", "ruleDetail"):
        assert gate.get(k), ("kapı", k)
    at = [o["value"] for o in FI["gg_services"]["options"]].index("merchant")
    FI["gg_services"]["options"].insert(at + 1, gate)
    # Onay Modu bölümü AdSense seçilince de açılsın
    for fid in CONS_FIELDS:
        w = FI[fid]["showIf"]
        assert len(w) == 1 and w[0]["field"] == "gg_services", fid
        kit["orig_show"][fid] = copy.deepcopy(w)
        assert "adsense" not in w[0]["in"], fid
        w[0]["in"] = w[0]["in"] + ["adsense"]
    newS, newF = [], []
    for sp in spec["sections"]:
        assert sp["id"] not in SI and sp["id"] not in G, sp["id"]
        sec = {"id": sp["id"], "code": "", "name": sp["name"], "desc": sp["desc"], "en": sp["en"], "group": "Google Servisleri",
               "area": "marketing", "sub": "google", "icon": sp["icon"], "refs": ["domain_name", "mk_brand_name", "mk_ids"],
               "navGroup": "Ads & Merchant Center", "hideEmpty": True}
        for r in sec["refs"]:
            assert r in FI, r
        newS.append(sec)
        gd = sp["guide"]
        for k in ("purpose", "criteria", "pitfalls", "resources"):
            assert gd.get(k), (sp["id"], k)
        for r in gd["resources"]:
            assert r.get("title") and r.get("url", "").startswith("https://") and r.get("note"), (sp["id"], r)
        G[sp["id"]] = copy.deepcopy(gd)
        kit["guides"].append(sp["id"])
        assert sp["fields"], sp["id"]
        for f0 in sp["fields"]:
            f = copy.deepcopy(f0)
            assert f["id"] not in FI and f["id"] not in [x["id"] for x in newF], f["id"]
            f["section"] = sp["id"]
            for k in ("label", "en", "type", "explanation", "rule", "scenario", "example", "agents", "sd", "showIf"):
                assert f.get(k), (f["id"], k)
            assert f["type"] in ("select", "multiselect", "text"), f["id"]
            for a in f["agents"]:
                assert a in agents, (f["id"], a)
            assert f["sd"]["w"] in ("u", "b", "t") and f["sd"].get("s") and f["sd"].get("u"), f["id"]
            if f["type"] == "text":
                assert "{value}" in f["rule"] and f.get("placeholder"), f["id"]
            else:
                assert len(f["options"]) >= 2 and ("{label}" in f["rule"] or "{labels}" in f["rule"]), f["id"]
                assert len({o["value"] for o in f["options"]}) == len(f["options"]), f["id"]
                for o in f["options"]:
                    for k in ("value", "label", "explanation", "scenario", "example", "ruleDetail"):
                        assert o.get(k), (f["id"], o.get("value"), k)
            newF.append(f)
    # veride: Merchant Center bölümünün ve son alanının arkasına
    k = next(n for n, s in enumerate(S) if s["id"] == "gg_mc")
    S[k + 1:k + 1] = newS
    fk = max(n for n, f in enumerate(Fl) if f["section"] == "gg_mc")
    Fl[fk + 1:fk + 1] = newF
    for n, s in enumerate(S):
        s["code"] = "%02d" % n
    seen, prv = set(), None
    for s in S:
        kk = (s.get("area"), s.get("group"))
        assert not (kk != prv and kk in seen), ("grup bölünmüş", kk, s["id"])
        seen.add(kk)
        prv = kk
    D[KIT] = kit
    out = json.dumps(D, ensure_ascii=False)
    assert "</script" not in out.lower() and "<!--" not in out
    assert not any("\u0400" <= c <= "\u04ff" for c in json.dumps(spec, ensure_ascii=False)), "Kiril harf var"
    open(PATH, "w", encoding="utf-8").write(html[:i] + out + html[i + end:])
    print(f"uygulandı: {len(newS)} bölüm, {len(newF)} karar, kapı seçeneği + Onay Modu koşulu")


if __name__ == "__main__":
    main()
