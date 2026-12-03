#!/usr/bin/env python3
"""9. Kreatif Tasarım menüsünün bölümlerini DATA'ya işler (2026-12-03). docs/yapay-zeka/yz_ekle.py'nin uyarlaması.

Kullanım:
    python3 -I docs/kreatif-tasarim/kaynak.py docs/kreatif-tasarim/kreatif-tasarim.json
    python3 -I docs/kreatif-tasarim/kt_ekle.py web-proje-gelistirme.html docs/kreatif-tasarim/kreatif-tasarim.json
    python3 -I docs/kreatif-tasarim/arayuz_ekle.py web-proje-gelistirme.html   # arayüz kancaları (tekrar zararsız)

Bölümler {area:"marketing", sub:"creative"} (menü alanı "creative") SEO Denetimi / Google / Meta / Yapay Zekâ / İçerik
Planlama bölümlerinden sonra, Ortak Bilgiler'den önce; alanlar o bölümlerin alanlarından sonra; rehberler sectionGuides'a;
geri alma kaydı DATA.creativeKit (orig.moved: Pazarlama'dan taşınan bölümlerin özgün grup / konumu — kaynakta "move"). Kodlar bütün bölümler için yeniden üretilir. Tekrar çalıştırılabilir: önce önceki kt_*
eklemeleri geri alınır. `--undo` yalnız geri alır.
Denetimler: kimlik öneki ve tekrar, metin alanları dolu, rehber (≥ 3 ölçüt, ≥ 3 dikkat, https kaynak), ajan kimlikleri şemada,
showIf / seçenek showIf / recommend değerleri, refs alanları, </script ve <!-- yok.
Çalıştırma sırası: diğer veri betikleri (plan_alani_ekle.py dahil) → kt_ekle.py → tutarlilik_ekle.py (en son).
"""
import json
import re
import sys

PREFIX = "kt_"
SUB = "creative"
KIT = "creativeKit"
AFTER_SUBS = ("audit", "google", "meta", "ai", "plan")
TYPES = {"select", "multiselect", "textarea"}
MARKER = "<script>const DATA="


def fail(msg):
    sys.exit("HATA: " + msg)


def positions(dept):
    o = dept.get("org") or {}
    P = set()
    if o.get("board"):
        P.add("kurul")
        for r in o["board"].get("roles", []):
            P.add("kurul/" + r["id"])
    if o.get("office"):
        P.add("ofis")
    P.add("lider")
    for a in o.get("aides", []) or []:
        P.add("lider/" + a["id"])
    for m in o.get("matrix", []) or []:
        P.add("matris/" + m["id"])
    for u in o.get("units", []) or []:
        P.add(u["id"])
        for r in u.get("roles", []) or []:
            P.add(u["id"] + "/" + r["id"])
        for t in u.get("teams", []) or []:
            P.add(u["id"] + "/" + t["id"])
            for r in t.get("roles", []) or []:
                P.add(u["id"] + "/" + t["id"] + "/" + r["id"])
    return P


def walk_strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from walk_strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from walk_strings(v)


def unmove(d):
    """Taşınan bölümleri (creativeKit.orig.moved) özgün grup, sub ve konumlarına döndürür; taşıma sırasının tersiyle
    (bir bölümün özgün öncülü kendisinden önce taşınmış olabilir)."""
    kit = d.get(KIT) or {}
    for m in reversed((kit.get("orig") or {}).get("moved", [])):
        secs = d["sections"]
        x = next((y for y in secs if y["id"] == m["id"]), None)
        if x is None:
            continue
        secs.remove(x)
        x["group"] = m["group"]
        if m.get("sub") is None:
            x.pop("sub", None)
        else:
            x["sub"] = m["sub"]
        ids = [y["id"] for y in secs]
        if m["after"] not in ids:
            fail("taşınan bölümün özgün yeri bulunamadı: " + m["id"] + " (önceki " + m["after"] + ")")
        secs.insert(ids.index(m["after"]) + 1, x)


def undo(d):
    unmove(d)
    d["sections"] = [x for x in d["sections"] if not x["id"].startswith(PREFIX)]
    d["fields"] = [x for x in d["fields"] if not x["id"].startswith(PREFIX)]
    for k in [k for k in d["sectionGuides"] if k.startswith(PREFIX)]:
        del d["sectionGuides"][k]
    d.pop(KIT, None)
    for n, x in enumerate(d["sections"]):
        x["code"] = "%02d" % n


def main():
    args = [a for a in sys.argv[1:] if a != "--undo"]
    only_undo = "--undo" in sys.argv
    if len(args) != (1 if only_undo else 2):
        fail("kullanım: kt_ekle.py <html> <kreatif-tasarim.json> | kt_ekle.py <html> --undo")
    html_path = args[0]
    s = open(html_path, encoding="utf-8").read()
    if s.count(MARKER) != 1:
        fail("DATA satırı bulunamadı ya da birden çok")
    i = s.index(MARKER) + len(MARKER)
    d, end = json.JSONDecoder().raw_decode(s, i)
    undo(d)
    if only_undo:
        open(html_path, "w", encoding="utf-8").write(s[:i] + json.dumps(d, ensure_ascii=False) + s[end:])
        print("geri alındı")
        return

    src = json.load(open(args[1], encoding="utf-8"))
    for t in walk_strings(src):
        if "</script" in t.lower() or "<!--" in t:
            fail("metinde </script ya da <!-- var: " + t[:60])
        if re.search(r"[Ѐ-ӿ]", t):
            fail("metinde Kiril harf var: " + t[:80])

    group, agents = src["group"], src["agents"]
    depts = {x["id"]: positions(x) for x in d["departments"] if x.get("org")}

    def agent_id(code):
        if code not in agents:
            fail("tanımsız ajan kısaltması: " + code)
        aid = agents[code]
        m = re.fullmatch(r"poz:([^:]+):(.+)", aid)
        if not m or m.group(1) not in depts or m.group(2) not in depts[m.group(1)]:
            fail("ajan kimliği şemada yok: " + aid)
        return aid

    existing = {f["id"]: f for f in d["fields"]}
    new_sections, new_fields, ids = [], [], set()
    for sec in src["sections"]:
        sid = sec["id"]
        if not sid.startswith(PREFIX) or sid in ids:
            fail("bölüm kimliği hatalı ya da tekrar: " + sid)
        ids.add(sid)
        for k in ("name", "en", "desc", "icon"):
            if not str(sec.get(k, "")).strip():
                fail(f"{sid}: {k} boş")
        g = sec["guide"]
        if not g.get("purpose") or len(g.get("criteria", [])) < 3 or len(g.get("pitfalls", [])) < 3 or not g.get("resources"):
            fail(f"{sid}: rehber eksik")
        for r in g["resources"]:
            if not r.get("title") or not r.get("note") or not str(r.get("url", "")).startswith("https://"):
                fail(f"{sid}: kaynak hatalı: {r}")
        for r in sec.get("refs", []):
            if r not in existing:
                fail(f"{sid}: refs alanı yok: {r}")
            if existing[r]["section"] not in {x["id"] for x in d["sections"] if x.get("area") == "common"}:
                fail(f"{sid}: refs yalnız Ortak Bilgiler alanı olabilir: {r}")
        sec_agents = [agent_id(c) for c in sec.get("agents", [])]
        if not sec_agents:
            fail(f"{sid}: varsayılan ajan yok")
        out_s = {"id": sid, "code": "", "name": sec["name"], "desc": sec["desc"], "en": sec["en"],
                 "group": group, "area": "marketing", "sub": SUB, "icon": sec["icon"]}
        if sec.get("refs"):
            out_s["refs"] = list(sec["refs"])
        new_sections.append(out_s)
        d["sectionGuides"][sid] = g
        for f in sec["fields"]:
            fid = f["id"]
            if not fid.startswith(PREFIX) or fid in ids or fid in existing:
                fail("alan kimliği hatalı ya da tekrar: " + fid)
            ids.add(fid)
            if f["type"] not in TYPES:
                fail(f"{fid}: tür {f['type']}")
            for k in ("label", "en", "explanation", "scenario", "example", "rule"):
                if not str(f.get(k, "")).strip():
                    fail(f"{fid}: {k} boş")
            if f["type"] == "textarea":
                if not f.get("placeholder"):
                    fail(f"{fid}: placeholder yok")
                if "{value}" not in f["rule"]:
                    fail(f"{fid}: kuralda {{value}} yok")
            if f["type"] in ("select", "multiselect"):
                vals = [o["value"] for o in f.get("options", [])]
                if not vals or len(vals) != len(set(vals)):
                    fail(f"{fid}: seçenek yok ya da değer tekrarı")
                for o in f["options"]:
                    for k in ("label", "explanation", "scenario", "example"):
                        if not str(o.get(k, "")).strip():
                            fail(f"{fid}.{o['value']}: {k} boş")
                    if set(o) - {"value", "label", "explanation", "scenario", "example", "ruleDetail", "showIf", "exclusive"}:
                        fail(f"{fid}.{o['value']}: bilinmeyen anahtar {set(o)}")
                    if o.get("exclusive") and f["type"] != "multiselect":
                        fail(f"{fid}.{o['value']}: exclusive yalnız çoklu seçimde")
                if "{label" not in f["rule"]:
                    fail(f"{fid}: kuralda {{label}} / {{labels}} yok")
            out = dict(f)
            out["section"] = sid
            out["agents"] = [agent_id(c) for c in f["agents"]] if f.get("agents") else list(sec_agents)
            order = ["id", "section", "label", "en", "type"]
            new_fields.append({k: out[k] for k in order} | {k: v for k, v in out.items() if k not in order})

    allf = {f["id"]: f for f in d["fields"]} | {f["id"]: f for f in new_fields}

    def values_of(f):
        if f["type"] == "boolean":
            return {True, False}
        return {o["value"] for o in f.get("options", [])}

    def norm_key(f, k):
        if f["type"] == "boolean":
            return {"true": True, "false": False}.get(str(k).lower(), k)
        return k

    def check_cond(where, conds):
        for c in conds:
            sf = allf.get(c["field"])
            if not sf or not c["in"] or not set(c["in"]) <= values_of(sf):
                fail(f"{where}: showIf hatalı {c}")

    for f in new_fields:
        check_cond(f["id"], f.get("showIf", []))
        for o in f.get("options", []):
            check_cond(f"{f['id']}.{o['value']}", o.get("showIf", []))
        for m in ([f["recommend"]] if isinstance(f.get("recommend"), dict) else f.get("recommend", [])):
            sf = allf.get(m["field"])
            if not sf:
                fail(f"{f['id']}: recommend alanı yok {m['field']}")
            mine = values_of(f)
            for k, v in m["map"].items():
                if norm_key(sf, k) not in values_of(sf):
                    fail(f"{f['id']}: recommend kaynak değeri yok {m['field']}={k}")
                if not set(v) <= mine:
                    fail(f"{f['id']}: recommend hedef değeri yok {v}")

    secs = d["sections"]
    last = max(i for i, x in enumerate(secs) if x.get("sub") in AFTER_SUBS)
    d["sections"] = secs[:last + 1] + new_sections + secs[last + 1:]
    for n, x in enumerate(d["sections"]):
        x["code"] = "%02d" % n
    sub_secs = {x["id"] for x in d["sections"] if x.get("sub") in AFTER_SUBS}
    fl = d["fields"]
    lastf = max(i for i, x in enumerate(fl) if x["section"] in sub_secs)
    d["fields"] = fl[:lastf + 1] + new_fields + fl[lastf + 1:]
    # Pazarlama'dan taşınan bölümler (karar kimlikleri aynı; yalnız grup, sub ve konum değişir)
    moved = []
    for mid, after in src.get("move", []):
        secs = d["sections"]
        x = next((y for y in secs if y["id"] == mid), None)
        if x is None:
            fail("taşınacak bölüm yok: " + mid)
        if x.get("area") != "marketing" or x.get("sub"):
            fail("taşınacak bölüm Pazarlama Kararları'nda değil: " + mid)
        n = secs.index(x)
        moved.append({"id": mid, "after": secs[n - 1]["id"], "group": x["group"], "sub": x.get("sub")})
        secs.remove(x)
        ids = [y["id"] for y in secs]
        if after not in ids or not (after.startswith(PREFIX) or after in [m["id"] for m in moved[:-1]]):
            fail("taşıma hedefi yok: " + after)
        x["group"], x["sub"] = group, SUB
        secs.insert(ids.index(after) + 1, x)
    for n, x in enumerate(d["sections"]):
        x["code"] = "%02d" % n
    d[KIT] = {"version": src.get("version", "1.0"), "orig": {"moved": moved}}

    out = s[:i] + json.dumps(d, ensure_ascii=False) + s[end:]
    open(html_path, "w", encoding="utf-8").write(out)
    print(f"tamam: {len(new_sections)} bölüm, {len(new_fields)} karar, "
          f"{sum(len(o.get('options', [])) for o in new_fields)} seçenek, "
          f"{sum(len(x['guide']['resources']) for x in src['sections'])} kaynak; kodlar {new_sections[0]['code']}–{new_sections[-1]['code']}")


if __name__ == "__main__":
    main()
