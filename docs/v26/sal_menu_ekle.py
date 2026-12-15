#!/usr/bin/env python3
"""10. Satış menüsü — gruplar ve ad, veri katmanı (2026-12-15, kullanıcı isteği: ""10. Satış İstihbaratı" bölümünü "10 Satış" olarak
isimlendirelim ve içerisindeki maddeleri kategorize edelim"). vp_menu_ekle.py'nin eşi; kod tarafı sal_menu_kod.py.

Yalnız GÖRÜNÜM ve metin:
  navGroup  — sol menüdeki grup başlığı (GRP()).
  navAfter  — menüde bu bölümün hemen arkasında gösterilir (NAVS()); DATA'daki bölüm sırası, kodları ve kural / prompt sırası
              (salRuleGroups, S sırası — sal_menu_kod.py) değişmez.
  group     — satış bölümlerinin veri grubu "Satış İstihbaratı" → "Satış".
  metin     — DATA'daki menü yolları: "Satış İstihbaratı › …" → "Satış › …", "10. Satış İstihbaratı'ndaki" → "Satış menüsündeki" …
              (kavram olarak geçen "satış istihbaratı" ve "Aday Bulma ve Satış İstihbaratı Araçları" etiketi değişmez).
Alan kimlikleri, seçimler ve kurallar değişmez. Geri alma kaydı DATA.salMenuKit (özgün değerler); her çalıştırmada önce geri alır,
--undo yalnız geri alır.

Hedef Müşteri & Segmentler       : si_scope, si_icp
Satış İstihbaratı                : si_signals, mk_prospect, si_enrich
Kitleye Özel Satış Kanalları     : si_b2c, si_b2g, si_channel, si_donors
Pazar Yerleri                    : si_sellers "Pazaryeri Mağazalarım" (menüde Bağışçı Geliştirme'nin arkasında; 2026-12-15 kullanıcı kararı —
                                   grubun pazar yeri bölümlerini ve İlan ve Hizmet Portalları grubunu mp_ekle.py ekler)
Satış Operasyonu                 : si_outreach, si_leads (menüde Soğuk Erişim Dizileri'nin arkasında)
Satış Destek & Firma Profilleri  : si_playbook, si_profiles

Zincirde en sonda (ozu_ekle.py'den sonra); önceki bir betik yeniden çalışacaksa önce bunu --undo edin.
Yeni bir satış bölümü eklenirse GROUPS'a yazılmadan betik durur.
Kullanım: python3 -I docs/v26/sal_menu_ekle.py web-proje-gelistirme.html [--undo]
"""
import json, sys

GROUPS = [
    ("Hedef Müşteri & Segmentler", ["si_scope", "si_icp"]),
    ("Satış İstihbaratı", ["si_signals", "mk_prospect", "si_enrich"]),
    ("Kitleye Özel Satış Kanalları", ["si_b2c", "si_b2g", "si_channel", "si_donors"]),
    ("Pazar Yerleri", ["si_sellers"]),
    ("Satış Operasyonu", ["si_outreach", "si_leads"]),
    ("Satış Destek & Firma Profilleri", ["si_playbook", "si_profiles"]),
]
REORDER = {"si_sellers": "si_donors", "si_leads": "si_outreach"}
OLD_GROUP, NEW_GROUP = "Satış İstihbaratı", "Satış"
TR = [
    ("10. Satış İstihbaratı'ndaki", "Satış menüsündeki"),
    ("10. Satış İstihbaratı › ", "Satış › "),
    ("Satış İstihbaratı › ", "Satış › "),
    ("Satış İstihbaratı menüsünü", "Satış menüsünü"),
    ("Satış İstihbaratı menüsündeki", "Satış menüsündeki"),
    ("Satış İstihbaratı kararlarından", "Satış kararlarından"),
]
KIT = "salMenuKit"


def rep(s):
    for a, b in TR:
        s = s.replace(a, b)
    return s


def walk(o, path, out):
    """o içindeki değişecek metinleri (yol, eski, yeni) olarak toplar."""
    if isinstance(o, str):
        n = rep(o)
        if n != o:
            out.append((path, o, n))
    elif isinstance(o, list):
        for k, x in enumerate(o):
            walk(x, path + [k], out)
    elif isinstance(o, dict):
        for k, x in o.items():
            walk(x, path + [k], out)


def get_root(data, kind, key):
    if kind == "sectionGuides":
        return data["sectionGuides"]
    L = data[kind]
    return next(x for x in L if x["id"] == key)


def setp(o, path, v):
    for p in path[:-1]:
        o = o[p]
    o[path[-1]] = v


def getp(o, path):
    for p in path:
        o = o[p]
    return o


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    undo = "--undo" in sys.argv
    path = args[0] if args else "web-proje-gelistirme.html"
    html = open(path, encoding="utf-8").read()
    key = "const DATA="
    i = html.index(key) + len(key)
    data, end = json.JSONDecoder().raw_decode(html[i:])
    old = html[i:i + end]
    assert json.dumps(data, ensure_ascii=False) == old, "DATA serileştirmesi birebir değil"
    secs = data["sections"]
    SI = {s["id"]: s for s in secs}
    # 1) önce geri al
    kit = data.pop(KIT, None)
    if kit:
        for sid, o in kit["sec"].items():
            s = SI[sid]
            for k in ("navGroup", "navAfter"):
                s.pop(k, None)
            s["group"] = o["group"]  # yerinde: anahtar sırası korunur
        for kind, k, p, v in kit["text"]:
            root = data["sectionGuides"][k] if kind == "sectionGuides" else get_root(data, kind, k)
            setp(root, p, v)
    want = [x for _, L in GROUPS for x in L]
    assert len(set(want)) == len(want), "aynı bölüm iki grupta"
    sal = [s["id"] for s in secs if s.get("sub") == "sales"]
    assert sorted(sal) == sorted(want), f"Satış bölümleri değişmiş: eksik {sorted(set(sal) - set(want))}, fazla {sorted(set(want) - set(sal))}"
    assert not any(SI[x].get("nav") or SI[x].get("navGroup") or SI[x].get("navAfter") for x in want), "nav / navGroup taşıyan satış bölümü var"
    nt = 0
    if not undo:
        kit = {"version": "2026-12-15", "sec": {}, "text": []}
        for g, L in GROUPS:
            for x in L:
                s = SI[x]
                kit["sec"][x] = {"group": s["group"]}
                assert s["group"] == OLD_GROUP, (x, s["group"])
                s["group"] = NEW_GROUP
                s["navGroup"] = g
                if x in REORDER:
                    s["navAfter"] = REORDER[x]
        nav = []
        for s in secs:
            x = s["id"]
            if x in want and x not in REORDER:
                nav.append(x)
                nav += [y for y, t in REORDER.items() if t == x]
        assert nav == want, f"menü sırası gruplarla tutmuyor: {nav}"
        # metin: bölümler, alanlar, rehberler (*Kit kayıtlarına dokunulmaz)
        for kind in ("sections", "fields"):
            for o in data[kind]:
                ch = []
                walk(o, [], ch)
                for p, a, b in ch:
                    setp(o, p, b)
                    kit["text"].append([kind, o["id"], p, a])
        for gid, g in data["sectionGuides"].items():
            ch = []
            walk(g, [], ch)
            for p, a, b in ch:
                setp(g, p, b)
                kit["text"].append(["sectionGuides", gid, p, a])
        nt = len(kit["text"])
        data[KIT] = kit
    new = json.dumps(data, ensure_ascii=False)
    assert "</script" not in new.lower() and "<!--" not in new
    open(path, "w", encoding="utf-8").write(html[:i] + new + html[i + end:])
    print(("geri alındı" if undo else f"uygulandı: {len(want)} bölüm, {nt} metin"))


if __name__ == "__main__":
    main()
