# -*- coding: utf-8 -*-
"""Ek Alan Adları kararı (oc_domains, 2026-12-02): Ortak Bilgiler › Kimlik & Kurum'da Canlı Site Adresi'nin hemen arkasına.
Kullanım: python3 -I docs/v26/alan_adlari_ekle.py web-proje-gelistirme.html [docs/ortak-bilgiler/ortak-bilgiler.json]
Tanım DATA'ya ve verilirse ortak-bilgiler.json'a ({"id","new"}) aynı biçimde yazılır (ortak_bilgiler_ekle.py önceden var olan bir
denetimde durduğu için — kanit_ayir_ekle.py ile aynı yol). Sorumlu ajan Canlı Site Adresi'ninkiyle aynı. Davranış docs/v26/v26-domains.js
(kimlik_ekle.py kurar). Tekrar çalıştırılabilir: tanım yerinde yenilenir."""
import json, sys
H = sys.argv[1]; OJ = sys.argv[2] if len(sys.argv) > 2 else None
s = open(H, encoding="utf-8").read()
M = "const DATA="
i = s.index(M) + len(M)
D, end = json.JSONDecoder().raw_decode(s, i)
F = {f["id"]: f for f in D["fields"]}
NEW = {
 "label": "Ek Alan Adları",
 "en": "Additional Domains / Redirect Domains",
 "type": "textarea",
 "placeholder": "Her satıra: alanadi.net | rol | hedef | not — örn. ornekfirma.net | redirect | https://www.ornekfirma.com",
 "explanation": "Markanın Canlı Site Adresi dışındaki alan adları: ana adrese yönlendirilen alan adları (ör. .net, .com.tr, eski marka adı, yaygın yazım hataları), aynı markanın ayrı siteleri, ülke ya da dil siteleri, kampanya siteleri, yalnız e-posta için kullanılan ve savunma amaçlı kaydedilip kullanılmayan alan adları. Her satıra bir alan adı ve rolü yazılır; yönlendirme, site haritası, Search Console, DMARC, DNS, sertifika ve HSTS kuralları buna göre yazılır.",
 "rule": "Markanın ek alan adları: {value}.",
 "scenario": "Markanın birden çok alan adı varsa doldurulur: ör. ana adres ornekfirma.com, ornekfirma.net ve ornekfirma.com.tr ona yönlendirilir; ornekfirma.de Almanca sitedir; kampanya için ayrı bir alan adı kullanılır. Tek alan adı varsa boş bırakılır.",
 "example": "ornekfirma.net ve ornekfirma.com.tr yazan ziyaretçi tek adımda https://www.ornekfirma.com'a gider; bu iki alan adından e-posta gönderilemez (DMARC p=reject); Search Console'da her biri ayrı mülk olarak izlenir.",
 "agents": list(F["domain_name"].get("agents") or []),
}
f = F.get("oc_domains")
if f:
    f.update(NEW); f["section"] = "oc_identity"
else:
    k = next(n for n, x in enumerate(D["fields"]) if x["id"] == "domain_name")
    D["fields"].insert(k + 1, dict({"id": "oc_domains", "section": "oc_identity"}, **NEW))
# Ortak Bilgiler kartı: bu bilgiyi kullanan bölümlerin refs listesine (domain_name'in arkasına ya da sona)
SECS = ["domain", "seo", "i18n", "mail_service", "gg_gsc", "mt_pixel", "au_scope", "mk_st_setup"]
SI = {x["id"]: x for x in D["sections"]}
SEC_OF = {k: F[k]["section"] for k in ["dmarc_rollout", "sitemap_policy", "locales"] if k in F}
for sid in dict.fromkeys(["domain", SEC_OF.get("sitemap_policy"), SEC_OF.get("locales"), SEC_OF.get("dmarc_rollout"), "gg_gsc", "mt_pixel", "au_scope", "mk_st_setup"]):
    x = SI.get(sid)
    if not x: continue
    r = x.setdefault("refs", [])
    if "oc_domains" in r: continue
    r.insert(r.index("domain_name") + 1 if "domain_name" in r else len(r), "oc_domains")
js = json.dumps(D, ensure_ascii=False)
assert "</script" not in js and "<!--" not in js
s = s[:i] + js + s[end:]
open(H, "w", encoding="utf-8").write(s)
if OJ:
    j = json.load(open(OJ, encoding="utf-8"))
    sec = next(x for x in j["sections"] if x["id"] == "oc_identity")
    fl = sec["fields"]
    fl[:] = [x for x in fl if x.get("id") != "oc_domains"]
    k = next(n for n, x in enumerate(fl) if x.get("id") == "domain_name")
    fl.insert(k + 1, {"id": "oc_domains", "new": NEW})
    for key, L in j.get("refs", {}).items():
        if "domain_name" in L and "oc_domains" not in L:
            L.insert(L.index("domain_name") + 1, "oc_domains")
    open(OJ, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=1) + "\n")
print("tamam", len(s.encode("utf-8")))
