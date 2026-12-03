#!/usr/bin/env python3
"""SEO Denetimi verisini yerinde günceller (2026-12-03).

Kullanım:
    python3 -I docs/seo-denetimi/denetim_guncelle.py web-proje-gelistirme.html docs/seo-denetimi/seo-denetimi.json

Neden ayrı betik: seo_denetimi_ekle.py au_* bölümlerini silip "pazarlama alanının sonuna" yeniden ekler;
SEO Denetimi'nden sonra Google, Meta, Yapay Zekâ, İçerik Planlama ve Kreatif Tasarım bölümleri geldiği için
o betik bugün bölüm sırasını bozar. Bu betik var olan bölümlerin yerine dokunmaz:
  - kaynaktaki her au_* bölümünün adını, açıklamasını ve rehberini (sectionGuides) yazar;
  - kaynakta yeni olan au_* bölümünü kaynaktaki bir önceki bölümün arkasına ekler, kaynakta olmayan au_* bölümünü
    (rehberiyle) siler; bölüm listesi değişirse bütün bölüm kodları sıradan yeniden üretilir ('%02d');
    bölümsüz (kararsız) bölüm olabilir — ör. au_findings Denetim Bulguları (2026-12-03);
  - var olan au_* alanını aynı sırada kaynaktaki tanımla değiştirir (ajan kısaltmaları kimliğe çevrilir);
  - yeni alanı kaynaktaki bir önceki alanın arkasına ekler, kaynakta olmayan au_* alanını siler;
  - DATA.seoAudit = {version, access}.
Denetimler seo_denetimi_ekle.py ile aynıdır (zorunlu metinler, seçenek değerleri, needs, showIf ve recommend
başvuruları, ajan kimlikleri, https kaynaklar, </script ve <!-- yok, Kiril harf yok); ayrıca seçenek
düzeyindeki ruleDetail kontrol listelerinde zorunludur. Tutmazsa betik durur, dosyaya yazmaz.
Tekrar çalıştırılabilir; geri almak için eski kaynak JSON'la çalıştırın
(_yedek/seo-denetimi.2026-12-03-geri-alma.json — 2026-12-03 öncesi kaynak, adları tutarlılık katmanıyla eşitlenmiş; bununla çalıştırınca DATA birebir eski hâline döner).
"""
import hashlib
import json
import re
import sys

PREFIX = "au_"
TYPES = {"select", "multiselect", "boolean", "text", "textarea", "url"}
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


def walk(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from walk(v)
    elif isinstance(x, list):
        for v in x:
            yield from walk(v)


def main():
    if len(sys.argv) != 3:
        fail("kullanım: denetim_guncelle.py <html> <seo-denetimi.json>")
    html_path, src_path = sys.argv[1], sys.argv[2]
    src = json.load(open(src_path, encoding="utf-8"))
    s = open(html_path, encoding="utf-8").read()
    if s.count(MARKER) != 1:
        fail("DATA satırı bulunamadı ya da birden çok")
    i = s.index(MARKER) + len(MARKER)
    d, end = json.JSONDecoder().raw_decode(s, i)

    for t in walk(src):
        if "</script" in t.lower() or "<!--" in t:
            fail("metinde </script ya da <!-- var: " + t[:60])
        if re.search(r"[Ѐ-ӿ]", t):
            fail("metinde Kiril harf var: " + t[:80])

    agents, access = src["agents"], src["access"]
    depts = {x["id"]: positions(x) for x in d["departments"] if x.get("org")}

    def agent_id(code):
        if code not in agents:
            fail("tanımsız ajan kısaltması: " + code)
        aid = agents[code]
        m = re.fullmatch(r"poz:([^:]+):(.+)", aid)
        if not m or m.group(1) not in depts or m.group(2) not in depts[m.group(1)]:
            fail("ajan kimliği şemada yok: " + aid)
        return aid

    SI = {x["id"]: x for x in d["sections"]}
    seen, built, order = set(), {}, []
    for sec in src["sections"]:
        sid = sec["id"]
        if not sid.startswith(PREFIX) or sid in seen:
            fail("bölüm kimliği hatalı ya da tekrar: " + sid)
        if sid not in SI and not src["sections"].index(sec):
            fail(f"{sid}: ilk bölüm yeni olamaz")
        seen.add(sid)
        for k in ("name", "en", "desc", "icon"):
            if not str(sec.get(k, "")).strip():
                fail(f"{sid}: {k} boş")
        g = sec["guide"]
        if not g.get("purpose") or len(g.get("criteria", [])) < 3 or len(g.get("pitfalls", [])) < 3 or not g.get("resources"):
            fail(f"{sid}: rehber eksik")
        urls = [r.get("url") for r in g["resources"]]
        if len(urls) != len(set(urls)):
            fail(f"{sid}: tekrar eden kaynak adresi")
        for r in g["resources"]:
            if not r.get("title") or not r.get("note") or not str(r.get("url", "")).startswith("https://"):
                fail(f"{sid}: kaynak hatalı: {r}")
        sec_agents = [agent_id(c) for c in sec.get("agents", [])]
        if not sec_agents:
            fail(f"{sid}: varsayılan ajan yok")
        for f in sec["fields"]:
            fid = f["id"]
            if not fid.startswith(PREFIX) or fid in seen:
                fail("alan kimliği hatalı ya da tekrar: " + fid)
            seen.add(fid)
            if f["type"] not in TYPES:
                fail(f"{fid}: tür {f['type']}")
            for k in ("label", "en", "explanation", "scenario", "example", "rule"):
                if not str(f.get(k, "")).strip():
                    fail(f"{fid}: {k} boş")
            if f["type"] in ("text", "textarea", "url") and not f.get("placeholder"):
                fail(f"{fid}: placeholder yok")
            if f["type"] == "boolean":
                for k in ("yes", "no"):
                    if not (f.get(k) or {}).get("scenario") or not (f.get(k) or {}).get("example"):
                        fail(f"{fid}: {k} eksik")
                if "promptYes" not in f or "promptNo" not in f:
                    fail(f"{fid}: promptYes / promptNo yok")
            if f.get("auList") and f["type"] != "multiselect":
                fail(f"{fid}: auList yalnız multiselect")
            if f["type"] in ("select", "multiselect"):
                vals = [o["value"] for o in f.get("options", [])]
                if not vals or len(vals) != len(set(vals)):
                    fail(f"{fid}: seçenek yok ya da değer tekrarı")
                for o in f["options"]:
                    for k in ("label", "explanation", "scenario", "example"):
                        if not str(o.get(k, "")).strip():
                            fail(f"{fid}.{o['value']}: {k} boş")
                    if f.get("auList") and not o.get("ruleDetail"):
                        fail(f"{fid}.{o['value']}: kontrol ayrıntısı (ruleDetail) yok")
                    for n in o.get("needs", []):
                        if n not in access:
                            fail(f"{fid}.{o['value']}: needs {n} tanımsız")
            out = dict(f)
            out["section"] = sid
            out["agents"] = [agent_id(c) for c in f["agents"]] if f.get("agents") else list(sec_agents)
            head = ["id", "section", "label", "en", "type"]
            built[fid] = {k: out[k] for k in head} | {k: v for k, v in out.items() if k not in head}
            order.append(fid)

    allf = {f["id"]: f for f in d["fields"] if not f["id"].startswith(PREFIX)} | built

    def values_of(f):
        if f["type"] == "boolean":
            return {"true", "false"}
        return {str(o["value"]) for o in f.get("options", [])}

    for f in built.values():
        for c in f.get("showIf", []):
            sf = allf.get(c["field"])
            if not sf or not {str(x) for x in c["in"]} <= values_of(sf):
                fail(f"{f['id']}: showIf hatalı {c}")
        recs = [f["recommend"]] if isinstance(f.get("recommend"), dict) else f.get("recommend", [])
        if len({m["field"] for m in recs}) != len(recs):
            fail(f"{f['id']}: recommend kaynağı tekrar ediyor")
        for m in recs:
            sf = allf.get(m["field"])
            if not sf:
                fail(f"{f['id']}: recommend alanı yok {m['field']}")
            mine = values_of(f)
            for k, v in m["map"].items():
                if str(k) not in values_of(sf):
                    fail(f"{f['id']}: recommend anahtarı {k} {m['field']}'de yok")
                if not {str(x) for x in v} <= mine:
                    fail(f"{f['id']}: recommend değeri yok {set(v) - mine}")

    # bölümler: kaynakta olmayan au_* silinir, yeni olan önceki kaynak bölümünün arkasına eklenir
    S = d["sections"]
    src_ids = [sec["id"] for sec in src["sections"]]
    sec_removed = [x["id"] for x in S if x["id"].startswith(PREFIX) and x["id"] not in src_ids]
    if sec_removed:
        S[:] = [x for x in S if x["id"] not in sec_removed]
        for k in sec_removed:
            d["sectionGuides"].pop(k, None)
    tmpl = next(x for x in S if x["id"] == src_ids[0])
    sec_added = []
    for k, sec in enumerate(src["sections"]):
        if any(x["id"] == sec["id"] for x in S):
            continue
        prev = next(j for j, x in enumerate(S) if x["id"] == src_ids[k - 1])
        S.insert(prev + 1, {"id": sec["id"], "code": "", "name": "", "desc": "", "en": "",
                            "group": tmpl["group"], "area": tmpl["area"], "sub": tmpl["sub"], "icon": ""})
        sec_added.append(sec["id"])
    if [x["id"] for x in S if x["id"].startswith(PREFIX)] != src_ids:
        fail("au_* bölüm sırası kaynakla tutmuyor")
    if sec_added or sec_removed:
        for k, x in enumerate(S):
            x["code"] = "%02d" % k
    SI = {x["id"]: x for x in S}
    for sec in src["sections"]:
        x = SI[sec["id"]]
        for k in ("name", "en", "desc", "icon"):
            x[k] = sec[k]
        d["sectionGuides"][sec["id"]] = sec["guide"]

    # alanlar: var olan yerinde, yeni olan önceki alanın arkasına, kaynakta olmayan silinir
    fields = d["fields"]
    removed = [f["id"] for f in fields if f["id"].startswith(PREFIX) and f["id"] not in built]
    fields[:] = [f for f in fields if not (f["id"].startswith(PREFIX) and f["id"] not in built)]
    added, changed = [], 0
    for k, fid in enumerate(order):
        idx = next((j for j, f in enumerate(fields) if f["id"] == fid), None)
        if idx is not None:
            if fields[idx] != built[fid]:
                changed += 1
            fields[idx] = built[fid]
            continue
        if k == 0:
            fail(f"{fid}: ilk alan yeni olamaz")
        prev = next(j for j, f in enumerate(fields) if f["id"] == order[k - 1])
        fields.insert(prev + 1, built[fid])
        added.append(fid)
    # aynı bölümdeki au alanlarının kaynak sırasında olduğunu denetle
    au_now = [f["id"] for f in fields if f["id"].startswith(PREFIX)]
    if au_now != order:
        fail("au_* alan sırası kaynakla tutmuyor")
    d["seoAudit"] = {"version": src["version"], "access": access}

    out = s[:i] + json.dumps(d, ensure_ascii=False) + s[end:]
    if out.count(MARKER) != 1:
        fail("çıktı doğrulanamadı")
    if out != s:
        open(html_path, "w", encoding="utf-8").write(out)
    nchk = sum(len(f.get("options", [])) for f in built.values() if f.get("auList"))
    if sec_added or sec_removed:
        print(f"bölüm eklenen: {', '.join(sec_added) or '-'}, silinen: {', '.join(sec_removed) or '-'} (kodlar yeniden üretildi)")
    print(f"{len(order)} alan ({changed} güncellendi, eklenen: {', '.join(added) or '-'}, silinen: {', '.join(removed) or '-'}), {nchk} kontrol")
    print("md5", hashlib.md5(out.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
