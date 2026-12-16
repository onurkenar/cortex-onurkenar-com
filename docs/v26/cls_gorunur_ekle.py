#!/usr/bin/env python3
"""İlan ve hizmet portalı giriş kararlarının görünürlük kuralı (2026-12-16, kullanıcı kararı).

"Aktif ilan ve hizmet portallarının kullanılıp kullanılmayacağı bir kurala bağlanmalı; yapı yalnız e-ticaret sitesiyse ilan
portalları burada yer almamalı." Onaylanan kural (showIfAny — biri yeterli): Satış › Pazaryeri Mağazalarım'daki
si_cls_active / si_cls_planned ancak şunlardan biri varsa görünür:
  1) İlan işi: Proje Türü = İlan / Listeleme (Classifieds) ya da Ek Modüller ∋ listings
  2) Emlak / taşıt: Sektör = construction | automotive ya da Sektöre Özel Düzenlemeler ∋ realestate
  3) Hizmet işi: Ek Modüller ∋ consulting | booking, Proje Türü = Booking, Sektör = professional, logistics, education,
     beauty, health, tourism
  4) Sektör = other (belirsiz durumda gizlenmez)
Boş projede gizli. mk_listing_law koşula alınmadı: kendisi portal seçimine bağlı, döngü kurar.
Seçenek düzeyi: Hepsiemlak / Emlakjet emlak, arabam.com taşıt, Armut hizmet, sahibinden.com / letgo ilan + emlak + taşıt
sinyaliyle; sektör "other"da hepsi. Kayıtlı seçili seçenek her durumda görünür (kendi listesindeki ya da karşı listedeki seçim).
Kayıtlı seçimi olan projede karar kuraldan bağımsız görünür kalır (§34) — bu koruma ve notlar docs/v26/v26-mp.js'te.

Kullanım:  python3 -I docs/v26/cls_gorunur_ekle.py <html> [--undo]
Zincirde mp_dogrula_ekle.py'den sonra. Kayıt: DATA.clsVisKit = {"v": [[alan id, seçenek değeri | null, özgün showIfAny | null]]}.
"""
import json, sys

KIT = "clsVisKit"
GATES = ["si_cls_active", "si_cls_planned"]
C = lambda f, *v: [{"field": f, "in": list(v)}]
LISTING = [C("project_type", "Classifieds"), C("modules_extra", "listings")]
ESTATE = [C("sector", "construction"), C("sector_regulations", "realestate")]
VEHICLE = [C("sector", "automotive")]
SERVICE = [C("modules_extra", "consulting", "booking"), C("project_type", "Booking"),
           C("sector", "professional", "logistics", "education", "beauty", "health", "tourism")]
OTHER = [C("sector", "other")]
FIELD = LISTING + ESTATE + VEHICLE + SERVICE + OTHER
OPT = {"hepsiemlak": ESTATE, "emlakjet": ESTATE, "arabam": VEHICLE, "armut": SERVICE,
       "sahibinden": LISTING + ESTATE + VEHICLE, "letgo": LISTING + ESTATE + VEHICLE}


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    path, undo = sys.argv[1], "--undo" in sys.argv[2:]
    h = open(path, encoding="utf-8").read()
    i = h.index("const DATA=") + len("const DATA=")
    D, j = json.JSONDecoder().raw_decode(h, i)
    FI = {f["id"]: f for f in D["fields"]}

    def tgt(fid, ov):
        f = FI[fid]
        return f if ov is None else next(o for o in f["options"] if o["value"] == ov)

    if KIT in D:
        for fid, ov, old in reversed(D[KIT]["v"]):
            t = tgt(fid, ov)
            if old is None:
                t.pop("showIfAny", None)
            else:
                t["showIfAny"] = old
        del D[KIT]
    if undo:
        open(path, "w", encoding="utf-8").write(h[:i] + json.dumps(D, ensure_ascii=False) + h[j:])
        print("geri alındı")
        return

    # koşul alanları ve değerleri gerçekten var mı
    for g in FIELD:
        for c in g:
            vals = {o["value"] for o in FI[c["field"]]["options"]}
            assert set(c["in"]) <= vals, c
    log = []
    for fid in GATES:
        f = FI[fid]
        assert "showIf" not in f and "showIfAny" not in f, fid
        log.append([fid, None, None])
        f["showIfAny"] = json.loads(json.dumps(FIELD))
        vals = {o["value"] for o in f["options"]}
        assert vals == set(OPT), (fid, vals)
        for o in f["options"]:
            assert "showIf" not in o and "showIfAny" not in o, (fid, o["value"])
            log.append([fid, o["value"], None])
            o["showIfAny"] = json.loads(json.dumps(OPT[o["value"]] + OTHER)) + [C(g, o["value"]) for g in GATES]
    D[KIT] = {"v": log}
    js = json.dumps(D, ensure_ascii=False)
    assert "</script" not in js.lower() and "<!--" not in js
    open(path, "w", encoding="utf-8").write(h[:i] + js + h[j:])
    print("uygulandı:", len(log), "kayıt")


main()
