# -*- coding: utf-8 -*-
"""Satış › platform bölümleri — Faz 2–4 (2026-12-16, kullanıcı kararı K4: ayrıntılar PLATFORM BAŞINA BÖLÜM olarak kurulur,
pazar yerlerindeki "X: Satış ve Reklam" modeli).

Kaynak: docs/pazar-yerleri/platform-bolumleri.json — elle yazılır, olgular resmî sayfalardan doğrulanır (tablo
docs/pazar-yerleri/dogrulama-2026-12-16-platformlar.md). Biçim:
  {"groups": {"edu": {"entry": "si_edu", "lists": ["si_edu_active", "si_edu_planned"], "navGroup": "Online Eğitim Platformları",
                       "agents": [...], "purpose": {"sell": [...], "hire": [...]}?}, …},
   "platforms": [{"g": "edu", "v": "udemy", "id": "mk_edu_udemy", "name": "Udemy: Eğitmen Hesabı ve Satış", "en": "…", "desc": "…",
                  "guide": {"purpose", "criteria", "pitfalls", "resources"},
                  "fields": [{"id", "label", "en", "type", "explanation", "rule", "scenario", "example", "options": [...],
                              "for": "sell" | "hire" (yalnız freelancer; yoksa grubun bütün listeleri)}]}]}
Her alan yalnız platform grubun aktif ya da planlanan listesindeyse görünür (showIfAny); freelancer'da "for" amaca göre liste
seçer (sell → si_fl_active / si_fl_planned, hire → si_flh_active / si_flh_planned). Bölümler hideEmpty: hiçbir kararı
görünmüyorsa menüden düşer. Veride "Satış Kanalları" bloğunun sonuna (mk_mp_letgo'dan sonra) eklenir; menüde grubun giriş
bölümünden sonra navAfter zinciriyle. JSON'daki sıra = menü sırası.

Kullanım: python3 -I docs/v26/platform_bolum_ekle.py <html> [--undo]. Geri alma kaydı DATA.platSecKit; --undo DATA'yı birebir
geri alır; tekrar çalıştırınca önce geri alır (JSON'a yeni faz eklenince yeniden çalıştırılır).
SIRA: veri zincirinin sonunda, platform_kapi_ekle.py'den sonra."""
import copy, json, os, sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
UNDO = "--undo" in sys.argv
PATH = args[0] if args else "web-proje-gelistirme.html"
KIT = "platSecKit"
MARK = "const DATA="
HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = os.path.join(os.path.dirname(HERE), "pazar-yerleri", "platform-bolumleri.json")


def main():
    html = open(PATH, encoding="utf-8").read()
    i = html.index(MARK) + len(MARK)
    D, end = json.JSONDecoder().raw_decode(html[i:])
    assert json.dumps(D, ensure_ascii=False) == html[i:i + end], "DATA serileştirmesi birebir değil"
    S, Fl, G = D["sections"], D["fields"], D["sectionGuides"]
    kit = D.pop(KIT, None)
    if kit:
        cs, cf = {s["id"]: s for s in S}, {f["id"]: f for f in Fl}
        S[:] = [cs[x] for x in kit["sec_order"]]
        Fl[:] = [cf[x] for x in kit["fld_order"]]
        for s in S:
            s["code"] = kit["codes"][s["id"]]
        for gid in kit["guides"]:
            G.pop(gid, None)
    if UNDO:
        open(PATH, "w", encoding="utf-8").write(html[:i] + json.dumps(D, ensure_ascii=False) + html[i + end:])
        print("geri alındı")
        return
    spec = json.load(open(SPEC, encoding="utf-8"))
    kit = {"version": "2026-12-16", "sec_order": [s["id"] for s in S], "fld_order": [f["id"] for f in Fl],
           "codes": {s["id"]: s["code"] for s in S}, "guides": []}
    SI = {s["id"]: s for s in S}
    FI = {f["id"]: f for f in Fl}
    assert "platGateKit" in D, "önce platform_kapi_ekle.py"
    agents = {x for d in json.load(open(os.path.join(os.path.dirname(HERE), "ajan-kaydi", "AGENT_REGISTRY.json"), encoding="utf-8"))["definitions"] for x in d.get("implementations", [])}
    prev = {}
    newS, newF = [], []
    for p in spec["platforms"]:
        g = spec["groups"][p["g"]]
        assert p["id"] not in SI and p["id"] not in G, p["id"]
        for L in g["lists"]:
            assert p["v"] in [o["value"] for o in FI[L]["options"]], (p["id"], L)
        sec = {"id": p["id"], "code": "", "name": p["name"], "desc": p["desc"], "en": p["en"], "icon": "⊞", "group": "Satış Kanalları",
               "area": "marketing", "hideEmpty": True, "nav": "sales", "navGroup": g["navGroup"], "navAfter": prev.get(p["g"], g["entry"])}
        prev[p["g"]] = p["id"]
        newS.append(sec)
        gd = p["guide"]
        for k in ("purpose", "criteria", "pitfalls", "resources"):
            assert k in gd, (p["id"], k)
        for r in gd["resources"]:
            assert r.get("title") and r.get("url", "").startswith("https://") and r.get("note"), (p["id"], r)
        G[p["id"]] = copy.deepcopy(gd)
        kit["guides"].append(p["id"])
        assert p["fields"], p["id"]
        for f0 in p["fields"]:
            f = copy.deepcopy(f0)
            lists = g["purpose"][f.pop("for")] if "for" in f0 else g["lists"]
            assert f["id"] not in FI and f["id"] not in [x["id"] for x in newF], f["id"]
            f["section"] = p["id"]
            f.setdefault("agents", list(g["agents"]))
            f["showIfAny"] = [[{"field": L, "in": [p["v"]]}] for L in lists]
            for k in ("label", "en", "type", "explanation", "rule", "scenario", "example"):
                assert f.get(k), (f["id"], k)
            assert f["type"] in ("multiselect", "select"), f["id"]
            assert len(f["options"]) >= 2, f["id"]
            for o in f["options"]:
                for k in ("value", "label", "explanation", "scenario", "example", "ruleDetail"):
                    assert o.get(k), (f["id"], o.get("value"), k)
            for a in f["agents"]:
                assert a in agents, (f["id"], a)
            newF.append(f)
    # veride: Satış Kanalları bloğunun sonuna
    k = next(n for n, s in enumerate(S) if s["id"] == "mk_mp_letgo")
    assert all(s.get("group") == "Satış Kanalları" for s in S[k - 10:k + 1])
    S[k + 1:k + 1] = newS
    fk = max(n for n, f in enumerate(Fl) if f["section"] == "mk_mp_letgo")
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
    open(PATH, "w", encoding="utf-8").write(html[:i] + out + html[i + end:])
    print(f"uygulandı: {len(newS)} platform bölümü, {len(newF)} alan")


if __name__ == "__main__":
    main()
